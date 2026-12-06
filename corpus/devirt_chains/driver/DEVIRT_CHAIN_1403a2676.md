# Devirtualized pseudocode — chain driver_1403a2676

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a2676` |
| seed | `0x11df0ab3c5d72391` |
| insns_emulated | `3287` |
| expected_insns | `920` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2101b73c49d657e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 884 |
| raw mem_writes | 5604 |
| stmts after lifting | 1962 |
| constant-only writes before fold | 1139 |
| constant-only writes after fold  | 1139 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 579 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x2101b73c49d537c
   rcx = 0xffffffffffffffc0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2101b73c49d6580
```

## CSE common sub-expressions

```
    t1 = (v3204 ^ v3202)
    t2 = (v3206 * v3202)
    t3 = (v3217 >> 0x3c)
    t4 = (v3226 >> 0x20)
    t5 = (v3228 >> (zext<64>(extract<7:0>(v3219)) & 0x3f))
    t6 = (v3235 ^ v3213)
    t7 = (v3260 * v3202)
    t8 = (v3275 ^ v3273)
    t9 = (v3277 * v3273)
   t10 = (v3288 >> 0x3c)
   t11 = (v3297 >> 0x20)
   t12 = (v3299 >> (zext<64>(extract<7:0>(v3290)) & 0x3f))
   t13 = (v3306 ^ v3284)
   t14 = (v3322 ^ v3320)
   t15 = (v3324 * v3320)
   t16 = (v3335 >> 0x3c)
   t17 = (v3344 >> 0x20)
   t18 = (v3346 >> (zext<64>(extract<7:0>(v3337)) & 0x3f))
   t19 = (v3313 * v3273)
   t20 = (v3353 ^ v3331)
   t21 = (v3364 * v3320)
   t22 = (v3371 ^ v3360)
   t23 = (v3384 ^ v3382)
   t24 = (v3386 * v3382)
   t25 = (v3397 >> 0x3c)
   t26 = (v3406 >> 0x20)
   t27 = (v3408 >> (zext<64>(extract<7:0>(v3399)) & 0x3f))
   t28 = (v3422 ^ v3375)
   t29 = (v3415 ^ v3393)
   t30 = (v3431 * v3382)
   t31 = (v3438 ^ v3360)
   t32 = (v3449 ^ v3442)
   t33 = (v3271 ^ v3360)
   t34 = (v3476 + v3458)
   t35 = (v3451 | v3424)
   t36 = concat(0x0, ((v3498 == 1) ? 0x1 : 0x0))
   t37 = (v3169 ^ v3502)
   t38 = (v3504 * v3502)
   t39 = (v3515 >> 0x3c)
   t40 = (v3524 >> 0x20)
   t41 = (v3526 >> (zext<64>(extract<7:0>(v3517)) & 0x3f))
   t42 = (v3533 ^ v3511)
   t43 = (v3540 * v3502)
   t44 = (v3547 ^ v3360)
   t45 = concat(0x0, ((v3566 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3572)
   t47 = (v3478 * v3580)
   t48 = (v3974 - v3782)
   t49 = (v3984 + v3976)
   t50 = (v4013 ^ v4011)
   t51 = (v4015 * v4011)
   t52 = (v4026 >> 0x3c)
   t53 = (v4035 >> 0x20)
   t54 = (v4037 >> (zext<64>(extract<7:0>(v4028)) & 0x3f))
   t55 = (v4044 ^ v4022)
   t56 = (v4059 * v4011)
   t57 = (v4072 ^ v4070)
   t58 = (v4074 * v4070)
   t59 = (v4085 >> 0x3c)
   t60 = (v4094 >> 0x20)
   t61 = (v4096 >> (zext<64>(extract<7:0>(v4087)) & 0x3f))
   t62 = (v4103 ^ v4081)
   t63 = (v4110 * v4070)
   t64 = (v4117 ^ v4066)
   t65 = (v4128 ^ v4121)
   t66 = (v4139 ^ v4137)
   t67 = (v4141 * v4137)
   t68 = (v4152 >> 0x3c)
   t69 = (v4161 >> 0x20)
   t70 = (v4163 >> (zext<64>(extract<7:0>(v4154)) & 0x3f))
   t71 = (v4170 ^ v4148)
   t72 = (v4177 * v4137)
   t73 = (v4184 ^ v4066)
   t74 = (v4195 ^ v4188)
   t75 = (v4237 - v4051)
   t76 = (v4197 | v4130)
   t77 = concat(extract<63:8>(v4130), ((v4258 == 1) ? 0x1 : 0x0))
   t78 = (v4264 ^ v4262)
   t79 = (v4266 * v4262)
   t80 = (v4277 >> 0x3c)
   t81 = (v4286 >> 0x20)
   t82 = (v4288 >> (zext<64>(extract<7:0>(v4279)) & 0x3f))
   t83 = (v4295 ^ v4273)
   t84 = (v4302 * v4262)
   t85 = concat(0x0, (0x1 & ((v4258 == 1) ? 0x1 : 0x0)))
   t86 = (v4309 ^ v4066)
   t87 = concat(0x0, ((v4342 == 1) ? 0x1 : 0x0))
   t88 = (v3998 ^ v4348)
   t89 = (v4350 * v4348)
   t90 = (v4361 >> 0x3c)
   t91 = (v4370 >> 0x20)
   t92 = (v4372 >> (zext<64>(extract<7:0>(v4363)) & 0x3f))
   t93 = zext<?>(v4387)
   t94 = zext<?>(v4390)
   t95 = (v4379 ^ v4357)
   t96 = (v4409 * v4348)
   t97 = (v4416 ^ v4066)
   t98 = (v4438 - v4051)
   t99 = (v4440 - v4251)
  t100 = (v4456 + v4448)
  t101 = (v4458 * v4391)
  t102 = (v4251 + v4466)
  t103 = (v4470 + v4051)
  t104 = (v4517 - v4509)
  t105 = (v4910 - v4051)
  t106 = (v4912 - v4496)
  t107 = (v4920 - v4472)
  t108 = (v4944 + v4936)
  t109 = (v5423 - v4051)
  t110 = (v5425 - v4251)
  t111 = (v5433 - v4466)
  t112 = (v5467 + v5459)
  t113 = (v4051 + v5477)
  t114 = (v5479 + v4470)
  t115 = (v5511 + v5503)
  t116 = (v5268 - v5240)
  t117 = (v5557 + v5550)
  t118 = (v5573 + v5565)
  t119 = (v5583 | v4219)
  t120 = (v5575 * v5585)
  t121 = (v5596 - v5240)
  t122 = (v5598 - v5592)
  t123 = (v5240 + v5620)
  t124 = -(v5620)
  t125 = (v5702 - v5695)
  t126 = (v5712 + v5704)
  t127 = (v5732 + v5783)
  t128 = (v5818 * v5808)
  t129 = (v5837 - v5829)
  t130 = (v5839 * v5585)
  t131 = (v5853 - v5829)
  t132 = (v5829 + v5847)
  t133 = (v5825 + v5847)
  t134 = (v5855 - v5847)
  t135 = -(v5865)
  t136 = (v5942 & 0xffffffffffffff00)
  t137 = (v5951 | v5944)
  t138 = (v5940 - v5953)
  t139 = (v5968 + v5953)
  t140 = (v6312 + v5477)
  t141 = (v6314 - v6305)
  t142 = (v6330 + v6322)
  t143 = (v6332 * v4391)
  t144 = (v6340 + v6305)
  t145 = (v6371 - v6344)
  t146 = (v6363 + v6373)
  t147 = (v6766 - v6344)
  t148 = (v6780 + v6773)
  t149 = (v7052 - v7050)
  t150 = (v7062 + v7054)
  t151 = (v7050 + v6835)
  t152 = (v7086 + v7084)
  t153 = (v7115 * v7117)
  t154 = (v7119 + v7123)
  t155 = (v7139 + v7131)
  t156 = (v7131 - v7149)
  t157 = (v7161 + v7153)
  t158 = (v7163 * v4391)
  t159 = (v7153 - v7171)
  t160 = (v7183 + v7175)
  t161 = (v7117 * v7197)
  t162 = (v7197 + v7203)
  t163 = (v7223 + v7123)
  t164 = (v7199 + v6880)
  t165 = (v7251 + v7149)
  t166 = (v7259 + v7171)
  t167 = (v7299 + v7291)
  t168 = (v7301 + v6663)
  t169 = extract<63:56>(v2048)
  t170 = extract<55:48>(v2048)
  t171 = extract<47:40>(v2048)
  t172 = extract<39:32>(v2048)
  t173 = extract<31:24>(v2048)
  t174 = extract<23:16>(v2048)
  t175 = extract<15:8>(v2048)
  t176 = extract<63:56>(v2050)
  t177 = extract<55:48>(v2050)
  t178 = extract<47:40>(v2050)
  t179 = extract<39:32>(v2050)
  t180 = extract<31:24>(v2050)
  t181 = extract<23:16>(v2050)
  t182 = extract<15:8>(v2050)
  t183 = extract<63:56>(v2054)
  t184 = extract<55:48>(v2054)
  t185 = extract<47:40>(v2054)
  t186 = extract<39:32>(v2054)
  t187 = extract<31:24>(v2054)
  t188 = extract<23:16>(v2054)
  t189 = extract<15:8>(v2054)
  t190 = extract<63:56>(v2058)
  t191 = extract<55:48>(v2058)
  t192 = extract<47:40>(v2058)
  t193 = extract<39:32>(v2058)
  t194 = extract<31:24>(v2058)
  t195 = extract<23:16>(v2058)
  t196 = extract<15:8>(v2058)
  t197 = extract<63:56>(v2056)
  t198 = extract<55:48>(v2056)
  t199 = extract<47:40>(v2056)
  t200 = extract<39:32>(v2056)
  t201 = extract<31:24>(v2056)
  t202 = extract<23:16>(v2056)
  t203 = extract<15:8>(v2056)
  t204 = extract<63:56>(v2051)
  t205 = extract<55:48>(v2051)
  t206 = extract<47:40>(v2051)
  t207 = extract<39:32>(v2051)
  t208 = extract<31:24>(v2051)
  t209 = extract<23:16>(v2051)
  t210 = extract<15:8>(v2051)
  t211 = extract<63:56>(v2053)
  t212 = extract<55:48>(v2053)
  t213 = extract<47:40>(v2053)
  t214 = extract<39:32>(v2053)
  t215 = extract<31:24>(v2053)
  t216 = extract<23:16>(v2053)
  t217 = extract<15:8>(v2053)
  t218 = extract<63:56>(v2055)
  t219 = extract<55:48>(v2055)
  t220 = extract<47:40>(v2055)
  t221 = extract<39:32>(v2055)
  t222 = extract<31:24>(v2055)
  t223 = extract<23:16>(v2055)
  t224 = extract<15:8>(v2055)
  t225 = extract<63:56>(v2057)
  t226 = extract<55:48>(v2057)
  t227 = extract<47:40>(v2057)
  t228 = extract<39:32>(v2057)
  t229 = extract<31:24>(v2057)
  t230 = extract<23:16>(v2057)
  t231 = extract<15:8>(v2057)
  t232 = extract<63:56>(v2403)
  t233 = extract<55:48>(v2403)
  t234 = extract<47:40>(v2403)
  t235 = extract<39:32>(v2403)
  t236 = extract<31:24>(v2403)
  t237 = extract<23:16>(v2403)
  t238 = extract<15:8>(v2403)
  t239 = extract<63:56>(v2059)
  t240 = extract<55:48>(v2059)
  t241 = extract<47:40>(v2059)
  t242 = extract<39:32>(v2059)
  t243 = extract<31:24>(v2059)
  t244 = extract<23:16>(v2059)
  t245 = extract<15:8>(v2059)
  t246 = extract<63:56>(v2049)
  t247 = extract<55:48>(v2049)
  t248 = extract<47:40>(v2049)
  t249 = extract<39:32>(v2049)
  t250 = extract<31:24>(v2049)
  t251 = extract<23:16>(v2049)
  t252 = extract<15:8>(v2049)
  t253 = extract<63:56>(v3458)
  t254 = extract<55:48>(v3458)
  t255 = extract<47:40>(v3458)
  t256 = extract<39:32>(v3458)
  t257 = extract<31:24>(v3458)
  t258 = extract<23:16>(v3458)
  t259 = extract<15:8>(v3458)
  t260 = (v3551 - v3558)
  t261 = (extract<31:0>(v3570) & extract<31:0>(v3500))
  t262 = extract<63:56>(v3573)
  t263 = extract<55:48>(v3573)
  t264 = extract<47:40>(v3573)
  t265 = extract<39:32>(v3573)
  t266 = extract<31:24>(v3572)
  t267 = extract<23:16>(v3572)
  t268 = extract<15:8>(v3572)
  t269 = (v4320 - v4327)
  t270 = (0x1 & ((v4258 == 1) ? 0x1 : 0x0))
  t271 = zext<?>(v4386)
  t272 = (extract<31:0>(v4346) & v4387)
  t273 = extract<63:56>(v4391)
  t274 = extract<55:48>(v4391)
  t275 = extract<47:40>(v4391)
  t276 = extract<39:32>(v4391)
  t277 = extract<31:24>(v4390)
  t278 = extract<23:16>(v4390)
  t279 = extract<15:8>(v4390)
  t280 = extract<63:56>(v4420)
  t281 = extract<55:48>(v4420)
  t282 = extract<47:40>(v4420)
  t283 = extract<39:32>(v4420)
  t284 = extract<31:24>(v4420)
  t285 = extract<23:16>(v4420)
  t286 = extract<15:8>(v4420)
  t287 = extract<63:56>(v4466)
  t288 = extract<55:48>(v4466)
  t289 = extract<47:40>(v4466)
  t290 = extract<39:32>(v4466)
  t291 = extract<31:24>(v4466)
  t292 = extract<23:16>(v4466)
  t293 = extract<15:8>(v4466)
  t294 = extract<63:56>(v4470)
  t295 = extract<55:48>(v4470)
  t296 = extract<47:40>(v4470)
  t297 = extract<39:32>(v4470)
  t298 = extract<31:24>(v4470)
  t299 = extract<23:16>(v4470)
  t300 = extract<15:8>(v4470)
  t301 = extract<63:56>(v4251)
  t302 = extract<55:48>(v4251)
  t303 = extract<47:40>(v4251)
  t304 = extract<39:32>(v4251)
  t305 = extract<31:24>(v4251)
  t306 = extract<23:16>(v4251)
  t307 = extract<15:8>(v4251)
  t308 = extract<63:56>(v5242)
  t309 = extract<55:48>(v5242)
  t310 = extract<47:40>(v5242)
  t311 = extract<39:32>(v5242)
  t312 = extract<31:24>(v5242)
  t313 = extract<23:16>(v5242)
  t314 = extract<15:8>(v5242)
  t315 = extract<63:56>(v5270)
  t316 = extract<55:48>(v5270)
  t317 = extract<47:40>(v5270)
  t318 = extract<39:32>(v5270)
  t319 = extract<31:24>(v5270)
  t320 = extract<23:16>(v5270)
  t321 = extract<15:8>(v5270)
  t322 = extract<63:56>(v5527)
  t323 = extract<55:48>(v5527)
  t324 = extract<47:40>(v5527)
  t325 = extract<39:32>(v5527)
  t326 = extract<31:24>(v5527)
  t327 = extract<23:16>(v5527)
  t328 = extract<15:8>(v5527)
  t329 = extract<63:56>(v5787)
  t330 = extract<55:48>(v5787)
  t331 = extract<47:40>(v5787)
  t332 = extract<39:32>(v5787)
  t333 = extract<31:24>(v5787)
  t334 = extract<23:16>(v5787)
  t335 = extract<15:8>(v5787)
  t336 = extract<63:56>(v5972)
  t337 = extract<55:48>(v5972)
  t338 = extract<47:40>(v5972)
  t339 = extract<39:32>(v5972)
  t340 = extract<31:24>(v5972)
  t341 = extract<23:16>(v5972)
  t342 = extract<15:8>(v5972)
  t343 = extract<63:56>(v6663)
  t344 = extract<55:48>(v6663)
  t345 = extract<47:40>(v6663)
  t346 = extract<39:32>(v6663)
  t347 = extract<31:24>(v6663)
  t348 = extract<23:16>(v6663)
  t349 = extract<15:8>(v6663)
  t350 = extract<63:56>(v5683)
  t351 = extract<55:48>(v5683)
  t352 = extract<47:40>(v5683)
  t353 = extract<39:32>(v5683)
  t354 = extract<31:24>(v5683)
  t355 = extract<23:16>(v5683)
  t356 = extract<15:8>(v5683)
  t357 = extract<63:56>(v6687)
  t358 = extract<55:48>(v6687)
  t359 = extract<47:40>(v6687)
  t360 = extract<39:32>(v6687)
  t361 = extract<31:24>(v6687)
  t362 = extract<23:16>(v6687)
  t363 = extract<15:8>(v6687)
  t364 = extract<63:56>(v5913)
  t365 = extract<55:48>(v5913)
  t366 = extract<47:40>(v5913)
  t367 = extract<39:32>(v5913)
  t368 = extract<31:24>(v5913)
  t369 = extract<23:16>(v5913)
  t370 = extract<15:8>(v5913)
  t371 = extract<63:56>(v6711)
  t372 = extract<55:48>(v6711)
  t373 = extract<47:40>(v6711)
  t374 = extract<39:32>(v6711)
  t375 = extract<31:24>(v6711)
  t376 = extract<23:16>(v6711)
  t377 = extract<15:8>(v6711)
  t378 = extract<63:56>(v6816)
  t379 = extract<55:48>(v6816)
  t380 = extract<47:40>(v6816)
  t381 = extract<39:32>(v6816)
  t382 = extract<31:24>(v6816)
  t383 = extract<23:16>(v6816)
  t384 = extract<15:8>(v6816)
  t385 = extract<63:56>(v7096)
  t386 = extract<55:48>(v7096)
  t387 = extract<47:40>(v7096)
  t388 = extract<39:32>(v7096)
  t389 = extract<31:24>(v7096)
  t390 = extract<23:16>(v7096)
  t391 = extract<15:8>(v7096)
  t392 = extract<7:0>(v7375)
  t393 = (0x2 * extract<7:0>(v7375))
  t394 = (0x3 * extract<7:0>(v7375))
  t395 = (0x4 * extract<7:0>(v7375))
  t396 = (0x5 * extract<7:0>(v7375))
  t397 = (0x6 * extract<7:0>(v7375))
  t398 = (0x7 * extract<7:0>(v7375))
  t399 = (0x8 * extract<7:0>(v7375))
  t400 = (0x9 * extract<7:0>(v7375))
  t401 = (0xa * extract<7:0>(v7375))
  t402 = (0xb * extract<7:0>(v7375))
  t403 = (0xc * extract<7:0>(v7375))
  t404 = (0xd * extract<7:0>(v7375))
  t405 = (0xe * extract<7:0>(v7375))
  t406 = (0xf * extract<7:0>(v7375))
  t407 = (0x10 * extract<7:0>(v7375))
  t408 = (0x11 * extract<7:0>(v7375))
  t409 = (0x12 * extract<7:0>(v7375))
  t410 = (0x13 * extract<7:0>(v7375))
  t411 = (0x14 * extract<7:0>(v7375))
  t412 = (0x15 * extract<7:0>(v7375))
  t413 = (0x16 * extract<7:0>(v7375))
  t414 = (0x17 * extract<7:0>(v7375))
  t415 = (0x18 * extract<7:0>(v7375))
  t416 = (0x19 * extract<7:0>(v7375))
  t417 = (0x1a * extract<7:0>(v7375))
  t418 = (0x1b * extract<7:0>(v7375))
  t419 = (0x1c * extract<7:0>(v7375))
  t420 = (0x1d * extract<7:0>(v7375))
  t421 = (0x1e * extract<7:0>(v7375))
  t422 = (0x1f * extract<7:0>(v7375))
  t423 = (0x20 * extract<7:0>(v7375))
  t424 = (0x21 * extract<7:0>(v7375))
  t425 = (0x22 * extract<7:0>(v7375))
  t426 = (0x23 * extract<7:0>(v7375))
  t427 = (0x24 * extract<7:0>(v7375))
  t428 = (0x25 * extract<7:0>(v7375))
  t429 = (0x26 * extract<7:0>(v7375))
  t430 = (0x27 * extract<7:0>(v7375))
  t431 = (0x28 * extract<7:0>(v7375))
  t432 = (0x29 * extract<7:0>(v7375))
  t433 = (0x2a * extract<7:0>(v7375))
  t434 = (0x2b * extract<7:0>(v7375))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414ebe20: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a000a4: mov rbp, rsp
    rbp = v2809;

    // 0x140a000ae: mov r15, r12
    r15 = v2673;

    // 0x140a000b1: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140a000c0: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x140a00116: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140a00153: add rcx, rax
    rcx = v2857;

    // 0x140a00164: mov rsi, r9
    rsi = v2925;

    // 0x140a00175: mov rax, rsi
    rax = v3005;

    // 0x140a0017b: mov rdi, rax
    rdi = v3016;

    // 0x140a0017e: mov r8, rdx
    r8 = v3017;

    // 0x140a00195: mov rax, rcx
    rax = v3025;

    // 0x140a0019e: add rax, rdi
    rax = v3021;

    // 0x140a001ab: lea rsi, [rax + rcx]
    rsi = v3061;

    // 0x140a001bf: add r8, r8
    r8 = v3075;

    // 0x140a001c2: mov rdi, rsi
    rdi = v3063;

    // 0x140a001c5: sub rsi, r8
    rsi = v3063;

    // 0x140a001c8: mov r8, rax
    r8 = v3053;

    // 0x140a001f4: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x140a00212: mov rdi, rbx
    rdi = v3169;

    // 0x140a00215: xor rdi, rax
    rdi = t1;

    // 0x140a00218: imul rdi, rax
    rdi = t2;

    // 0x140a0021c: mov rcx, rdi
    rcx = v3213;

    // 0x140a0021f: shr rcx, 0x3c
    rcx = t3;

    // 0x140a00223: mov r8, rdi
    r8 = v3213;

    // 0x140a00226: shr r8, 0x20
    r8 = t4;

    // 0x140a0022a: shr r8, cl
    r8 = t5;

    // 0x140a00234: xor r8, rdi
    r8 = t6;

    // 0x140a00237: imul r8, rax
    r8 = t7;

    // 0x140a0023b: mov r10, r8
    r10 = v3267;

    // 0x140a00248: mov rdi, rbx
    rdi = v3169;

    // 0x140a0024b: xor rdi, rsi
    rdi = t8;

    // 0x140a0024e: imul rdi, rsi
    rdi = t9;

    // 0x140a00252: mov rcx, rdi
    rcx = v3284;

    // 0x140a00255: shr rcx, 0x3c
    rcx = t10;

    // 0x140a00259: mov rax, rdi
    rax = v3284;

    // 0x140a0025c: shr rax, 0x20
    rax = t11;

    // 0x140a00260: shr rax, cl
    rax = t12;

    // 0x140a00263: xor rax, rdi
    rax = t13;

    // 0x140a00270: mov r9, rbx
    r9 = v3169;

    // 0x140a00273: xor r9, r8
    r9 = t14;

    // 0x140a00276: imul r9, r8
    r9 = t15;

    // 0x140a0027a: mov rcx, r9
    rcx = v3331;

    // 0x140a0027d: shr rcx, 0x3c
    rcx = t16;

    // 0x140a00281: mov rdi, r9
    rdi = v3331;

    // 0x140a00284: shr rdi, 0x20
    rdi = t17;

    // 0x140a00288: shr rdi, cl
    rdi = t18;

    // 0x140a0028b: imul rax, rsi
    rax = t19;

    // 0x140a0028f: xor rdi, r9
    rdi = t20;

    // 0x140a00292: imul rdi, r8
    rdi = t21;

    // 0x140a00296: xor rdi, rax
    rdi = t22;

    // 0x140a002a3: mov r8, rbx
    r8 = v3169;

    // 0x140a002a6: xor r8, rsi
    r8 = t23;

    // 0x140a002a9: imul r8, rsi
    r8 = t24;

    // 0x140a002ad: mov rcx, r8
    rcx = v3393;

    // 0x140a002b0: shr rcx, 0x3c
    rcx = t25;

    // 0x140a002b4: mov r9, r8
    r9 = v3393;

    // 0x140a002b7: shr r9, 0x20
    r9 = t26;

    // 0x140a002bb: shr r9, cl
    r9 = t27;

    // 0x140a002c8: xor rcx, rdi
    rcx = t28;

    // 0x140a002cb: xor r9, r8
    r9 = t29;

    // 0x140a002ce: imul r9, rsi
    r9 = t30;

    // 0x140a002d2: xor r9, rax
    r9 = t31;

    // 0x140a002df: xor r8, r9
    r8 = t32;

    // 0x140a002e2: xor r10, rax
    r10 = t33;

    // 0x140a002f6: add rsi, r10
    rsi = t34;

    // 0x140a002fb: or r8, rcx
    r8 = t35;

    // 0x140a002fe: sete dil
    rdi = t36;

    // 0x140a0030c: xor rbx, r8
    rbx = t37;

    // 0x140a0030f: imul rbx, r8
    rbx = t38;

    // 0x140a00313: mov rcx, rbx
    rcx = v3511;

    // 0x140a00316: shr rcx, 0x3c
    rcx = t39;

    // 0x140a0031a: mov r9, rbx
    r9 = v3511;

    // 0x140a0031d: shr r9, 0x20
    r9 = t40;

    // 0x140a00321: shr r9, cl
    r9 = t41;

    // 0x140a00324: xor r9, rbx
    r9 = t42;

    // 0x140a00327: imul r9, r8
    r9 = t43;

    // 0x140a0032b: xor r9, rax
    r9 = t44;

    // 0x140a00340: sete al
    rax = t45;

    // 0x140a00343: and eax, edi
    rax = t46;

    // 0x140a00345: mov r10, rax
    r10 = v3573;

    // 0x140a0034c: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x140a0035e: mov rdi, rax
    rdi = v3593;

    // 0x140a00361: mov rbx, rax
    rbx = v3593;

    // 0x140a0036b: mov rcx, rdi
    rcx = v3608;

    // 0x140a00372: mov rax, rdi
    rax = v3608;

    // 0x140a00389: mov r9, rbx
    r9 = v3599;

    // 0x140a00393: mov rcx, r9
    rcx = v3655;

    // 0x140a0039a: mov rdi, r9
    rdi = v3655;

    // 0x140a003bc: mov r8, rbx
    r8 = v3599;

    // 0x140a003c6: mov rcx, r8
    rcx = v3717;

    // 0x140a003cd: mov r9, r8
    r9 = v3717;

    // 0x140a003fb: imul rsi, r10
    rsi = t47;

    // 0x140a00411: mov r8, rbx
    r8 = v3599;

    // 0x140a00422: mov rcx, r8
    rcx = v3824;

    // 0x140a00429: mov r9, r8
    r9 = v3824;

    // 0x140a00454: mov r8, rcx
    r8 = v3885;

    // 0x140a00465: mov rdi, rbx
    rdi = v3599;

    // 0x140a0046f: mov rcx, rdi
    rcx = v3916;

    // 0x140a00476: mov r9, rdi
    r9 = v3916;

    // 0x140a00491: mov rax, r9
    rax = v3956;

    // 0x140a00494: sub rax, rsi
    rax = t48;

    // 0x140a004a1: add rbx, rax
    rbx = t49;

    // 0x140a004a8: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140a004be: mov r9, rdx
    r9 = v3998;

    // 0x140a004c1: xor r9, rax
    r9 = t50;

    // 0x140a004c4: imul r9, rax
    r9 = t51;

    // 0x140a004c8: mov rcx, r9
    rcx = v4022;

    // 0x140a004cb: shr rcx, 0x3c
    rcx = t52;

    // 0x140a004cf: mov rdi, r9
    rdi = v4022;

    // 0x140a004d2: shr rdi, 0x20
    rdi = t53;

    // 0x140a004d6: shr rdi, cl
    rdi = t54;

    // 0x140a004d9: add rbx, rsi
    rbx = v3782;

    // 0x140a004dc: xor rdi, r9
    rdi = t55;

    // 0x140a004df: imul rdi, rax
    rdi = t56;

    // 0x140a004ed: mov rsi, rdx
    rsi = v3998;

    // 0x140a004f0: xor rsi, rax
    rsi = t57;

    // 0x140a004f3: imul rsi, rax
    rsi = t58;

    // 0x140a004f7: mov rcx, rsi
    rcx = v4081;

    // 0x140a004fa: shr rcx, 0x3c
    rcx = t59;

    // 0x140a004fe: mov r9, rsi
    r9 = v4081;

    // 0x140a00501: shr r9, 0x20
    r9 = t60;

    // 0x140a00505: shr r9, cl
    r9 = t61;

    // 0x140a00508: xor r9, rsi
    r9 = t62;

    // 0x140a0050b: imul r9, rax
    r9 = t63;

    // 0x140a0050f: xor r9, rdi
    r9 = t64;

    // 0x140a0051c: xor rax, r9
    rax = t65;

    // 0x140a00529: mov r9, rdx
    r9 = v3998;

    // 0x140a0052c: xor r9, rsi
    r9 = t66;

    // 0x140a0052f: imul r9, rsi
    r9 = t67;

    // 0x140a00533: mov rcx, r9
    rcx = v4148;

    // 0x140a00536: shr rcx, 0x3c
    rcx = t68;

    // 0x140a0053a: mov r10, r9
    r10 = v4148;

    // 0x140a0053d: shr r10, 0x20
    r10 = t69;

    // 0x140a00541: shr r10, cl
    r10 = t70;

    // 0x140a00544: xor r10, r9
    r10 = t71;

    // 0x140a00547: imul r10, rsi
    r10 = t72;

    // 0x140a0054b: xor r10, rdi
    r10 = t73;

    // 0x140a00558: xor rcx, r10
    rcx = t74;

    // 0x140a0055b: mov r8, r14
    r8 = v2846;

    // 0x140a00579: sub r9, rbx
    r9 = t75;

    // 0x140a0057c: imul r9, rsi
    r9 = v4239;

    // 0x140a00580: mov r14, r9
    r14 = v4247;

    // 0x140a00583: or rcx, rax
    rcx = t76;

    // 0x140a00586: sete al
    rax = t77;

    // 0x140a00593: mov r9, rdx
    r9 = v3998;

    // 0x140a00596: xor r9, rsi
    r9 = t78;

    // 0x140a00599: imul r9, rsi
    r9 = t79;

    // 0x140a0059d: mov rcx, r9
    rcx = v4273;

    // 0x140a005a0: shr rcx, 0x3c
    rcx = t80;

    // 0x140a005a4: mov r10, r9
    r10 = v4273;

    // 0x140a005a7: shr r10, 0x20
    r10 = t81;

    // 0x140a005ab: shr r10, cl
    r10 = t82;

    // 0x140a005ae: xor r10, r9
    r10 = t83;

    // 0x140a005b1: imul r10, rsi
    r10 = t84;

    // 0x140a005b5: and r11b, al
    r11 = t85;

    // 0x140a005b8: xor r10, rdi
    r10 = t86;

    // 0x140a005ca: sete cl
    rcx = t87;

    // 0x140a005cd: mov rsi, rcx
    rsi = v4344;

    // 0x140a005da: xor rdx, rax
    rdx = t88;

    // 0x140a005dd: imul rdx, rax
    rdx = t89;

    // 0x140a005e1: mov rcx, rdx
    rcx = v4357;

    // 0x140a005e4: shr rcx, 0x3c
    rcx = t90;

    // 0x140a005e8: mov r9, rdx
    r9 = v4357;

    // 0x140a005eb: shr r9, 0x20
    r9 = t91;

    // 0x140a005ef: shr r9, cl
    r9 = t92;

    // 0x140a005f2: movzx ecx, r11b
    rcx = t93;

    // 0x140a005f6: and esi, ecx
    rsi = t94;

    // 0x140a005fc: xor r9, rdx
    r9 = t95;

    // 0x140a005ff: imul r9, rax
    r9 = t96;

    // 0x140a00603: xor r9, rdi
    r9 = t97;

    // 0x140a0060d: mov rax, r9
    rax = v4420;

    // 0x140a00610: sub rax, rbx
    rax = t98;

    // 0x140a00613: sub rax, r14
    rax = t99;

    // 0x140a00620: add rcx, rax
    rcx = t100;

    // 0x140a00623: imul rcx, rsi
    rcx = t101;

    // 0x140a00627: lea rax, [r14 + rcx]
    rax = t102;

    // 0x140a0062b: mov r11, rcx
    r11 = v4466;

    // 0x140a00636: mov r13, r14
    r13 = v4251;

    // 0x140a00640: add rax, rbx
    rax = t103;

    // 0x140a0064d: sub r12, rax
    r12 = t104;

    // 0x140a0065e: mov rdi, rdx
    rdi = v4527;

    // 0x140a00668: mov rcx, rdi
    rcx = v4540;

    // 0x140a0066f: mov rsi, rdi
    rsi = v4540;

    // 0x140a00683: mov r10, rdx
    r10 = v4527;

    // 0x140a0068d: mov rcx, r10
    rcx = v4580;

    // 0x140a00694: mov r14, r10
    r14 = v4580;

    // 0x140a006c6: mov r9, rdx
    r9 = v4527;

    // 0x140a006d0: mov rcx, r9
    rcx = v4658;

    // 0x140a006d7: mov r10, r9
    r10 = v4658;

    // 0x140a006de: shr r10, cl
    r10 = v4673;

    // 0x140a00702: mov r10, rdx
    r10 = v4527;

    // 0x140a0070c: mov rcx, r10
    rcx = v4725;

    // 0x140a00713: mov r14, r10
    r14 = v4725;

    // 0x140a0076e: mov rcx, rdx
    rcx = v4852;

    // 0x140a00775: mov rdi, rdx
    rdi = v4852;

    // 0x140a00790: mov rax, rdi
    rax = v4892;

    // 0x140a00793: sub rax, rbx
    rax = t105;

    // 0x140a00796: sub rax, r13
    rax = t106;

    // 0x140a00799: sub rax, r11
    rax = t107;

    // 0x140a0079c: sub rax, r12
    rax = v4928;

    // 0x140a007a9: add r10, rax
    r10 = t108;

    // 0x140a007ac: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x140a007b0: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x140a007c2: mov rdi, rax
    rdi = v4956;

    // 0x140a007cc: mov rcx, rdi
    rcx = v4969;

    // 0x140a007d3: mov rdx, rdi
    rdx = v4969;

    // 0x140a007e7: mov r14, rax
    r14 = v4956;

    // 0x140a007ea: mov r11, rax
    r11 = v4956;

    // 0x140a007f4: mov rcx, r14
    rcx = v5011;

    // 0x140a007fb: mov rax, r14
    rax = v5011;

    // 0x140a0082d: mov rdi, r11
    rdi = v5002;

    // 0x140a00837: mov rcx, rdi
    rcx = v5089;

    // 0x140a0083e: mov r9, rdi
    r9 = v5089;

    // 0x140a0087b: mov r8, r11
    r8 = v5002;

    // 0x140a0088c: mov rcx, r11
    rcx = v5198;

    // 0x140a00893: mov r15, r11
    r15 = v5198;

    // 0x140a0089d: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140a008a5: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x140a008aa: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140a008b3: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140a008c2: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140a008ca: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140a008d6: mov r12, qword ptr [r12 + 0x198]
    r12 = v2729;

    // 0x140a008e8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3242;

    // 0x140a008ec: mov r13, qword ptr [rbp - 0x20]
    r13 = v2982;

    // 0x140a00920: mov rsi, rdi
    rsi = v5345;

    // 0x140a0092d: mov r11, r8
    r11 = v5178;

    // 0x140a00937: mov rcx, r11
    rcx = v5365;

    // 0x140a0093e: mov r8, r11
    r8 = v5365;

    // 0x140a00945: shr r8, cl
    r8 = v5380;

    // 0x140a00959: mov rax, r8
    rax = v5405;

    // 0x140a0095c: sub rax, rbx
    rax = t109;

    // 0x140a0095f: sub rax, qword ptr [rbp - 0x90]
    rax = t110;

    // 0x140a00966: sub rax, qword ptr [rbp - 0x10]
    rax = t111;

    // 0x140a0096a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4812;

    // 0x140a00971: sub rax, rdi
    rax = v5441;

    // 0x140a00974: sub rax, r10
    rax = v5451;

    // 0x140a00981: add rcx, rax
    rcx = t112;

    // 0x140a00984: mov r13, qword ptr [rbp - 0x48]
    r13 = v5227;

    // 0x140a00988: add rbx, r13
    rbx = t113;

    // 0x140a0098b: add rbx, qword ptr [rbp - 0x18]
    rbx = t114;

    // 0x140a0098f: add rbx, rdi
    rbx = v5487;

    // 0x140a00992: add rbx, r10
    rbx = v5495;

    // 0x140a0099f: add rax, rbx
    rax = t115;

    // 0x140a009a2: mov r11, rsi
    r11 = v5352;

    // 0x140a009a9: add rax, rcx
    rax = v5513;

    // 0x140a009ba: mov r10, qword ptr [rbp - 0x98]
    r10 = v2846;

    // 0x140a009c4: sub rdx, r9
    rdx = t116;

    // 0x140a009c7: add rdx, rax
    rdx = t117;

    // 0x140a009d4: add rdi, rdx
    rdi = t118;

    // 0x140a009d7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4391;

    // 0x140a009db: or rcx, qword ptr [rbp - 0x70]
    rcx = t119;

    // 0x140a009df: imul rdi, rcx
    rdi = t120;

    // 0x140a009e3: mov rsi, r12
    rsi = v5283;

    // 0x140a009e6: sub rsi, r9
    rsi = t121;

    // 0x140a009e9: sub rsi, rdi
    rsi = t122;

    // 0x140a009ec: mov r14, qword ptr [rbp - 0x38]
    r14 = v4799;

    // 0x140a009f4: add rsi, rdi
    rsi = v5592;

    // 0x140a009f7: add r9, rsi
    r9 = t123;

    // 0x140a009fa: mov rax, r11
    rax = v5521;

    // 0x140a00a01: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5145;

    // 0x140a00a05: or rax, rdi
    rax = v5649;

    // 0x140a00a08: neg rsi
    rsi = t124;

    // 0x140a00a0f: mov r15, rax
    r15 = v5651;

    // 0x140a00a16: add rsi, r9
    rsi = v5628;

    // 0x140a00a23: mov rax, r10
    rax = v5548;

    // 0x140a00a29: mov r9, qword ptr [rbp - 0x80]
    r9 = v5242;

    // 0x140a00a2d: sub r9, rdx
    r9 = t125;

    // 0x140a00a3a: add r8, r9
    r8 = t126;

    // 0x140a00a4a: mov r10, r9
    r10 = v5724;

    // 0x140a00a4f: mov r9, rax
    r9 = v5693;

    // 0x140a00a5d: or rax, rdi
    rax = v5749;

    // 0x140a00a64: mov rdx, r11
    rdx = v5521;

    // 0x140a00a67: or rdx, rax
    rdx = v5756;

    // 0x140a00a6a: imul r8, rdx
    r8 = v5714;

    // 0x140a00a6e: add r10, r8
    r10 = t127;

    // 0x140a00a75: mov rax, qword ptr [rbp - 0xd0]
    rax = v2925;

    // 0x140a00a7c: sub r12, rax
    r12 = v5283;

    // 0x140a00a7f: mov r8, qword ptr [rbp - 0x68]
    r8 = v3885;

    // 0x140a00a83: or r8, qword ptr [rbp - 0x78]
    r8 = v3573;

    // 0x140a00a87: imul r8, r12
    r8 = t128;

    // 0x140a00a8b: add rax, r8
    rax = v5825;

    // 0x140a00a8e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3242;

    // 0x140a00a92: sub rdi, rax
    rdi = t129;

    // 0x140a00a95: imul rdi, rcx
    rdi = t130;

    // 0x140a00a99: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3599;

    // 0x140a00aa0: mov rbx, r11
    rbx = v5851;

    // 0x140a00aa3: sub rbx, rax
    rbx = t131;

    // 0x140a00aa6: lea rcx, [rax + rdi]
    rcx = t132;

    // 0x140a00aaa: add r8, rdi
    r8 = t133;

    // 0x140a00aad: sub rbx, rdi
    rbx = t134;

    // 0x140a00ab0: neg r8
    r8 = t135;

    // 0x140a00ab7: add rcx, r8
    rcx = v5863;

    // 0x140a00aba: sub rbx, r8
    rbx = v5873;

    // 0x140a00ac1: add rbx, rcx
    rbx = v5893;

    // 0x140a00ac7: mov r14, r9
    r14 = v5736;

    // 0x140a00ad0: mov rax, qword ptr [rbp - 0x30]
    rax = v5270;

    // 0x140a00ad4: mov rdi, rax
    rdi = v5940;

    // 0x140a00ad7: and rdi, 0xffffffffffffff00
    rdi = t136;

    // 0x140a00ae1: or rcx, rdi
    rcx = t137;

    // 0x140a00ae4: sub rax, rcx
    rax = t138;

    // 0x140a00ae7: imul rax, rdx
    rax = v5960;

    // 0x140a00aeb: add rax, rcx
    rax = t139;

    // 0x140a00afc: mov rax, r11
    rax = v5851;

    // 0x140a00aff: mov rdi, r11
    rdi = v5851;

    // 0x140a00b09: mov rcx, rdi
    rcx = v6004;

    // 0x140a00b10: mov r8, rdi
    r8 = v6004;

    // 0x140a00b32: mov rcx, rax
    rcx = v6053;

    // 0x140a00b39: mov rdi, rax
    rdi = v6053;

    // 0x140a00b73: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5255;

    // 0x140a00b81: mov r9, r10
    r9 = v6130;

    // 0x140a00b88: mov r15, rcx
    r15 = v6111;

    // 0x140a00bae: mov r11, r10
    r11 = v6130;

    // 0x140a00bee: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4420;

    // 0x140a00bf5: add rcx, r13
    rcx = t140;

    // 0x140a00bf8: sub rcx, rax
    rcx = t141;

    // 0x140a00c05: add rdx, rcx
    rdx = t142;

    // 0x140a00c08: imul rdx, qword ptr [rbp - 0x40]
    rdx = t143;

    // 0x140a00c0d: add rdx, rax
    rdx = t144;

    // 0x140a00c2a: mov rax, qword ptr [rbp - 0xe0]
    rax = v2833;

    // 0x140a00c31: sub rax, rdx
    rax = t145;

    // 0x140a00c34: add r8, rax
    r8 = t146;

    // 0x140a00c41: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5002;

    // 0x140a00c48: mov rax, r15
    rax = v6391;

    // 0x140a00c52: mov rcx, rax
    rcx = v6402;

    // 0x140a00c59: mov r9, rax
    r9 = v6402;

    // 0x140a00c77: mov rcx, r15
    rcx = v6447;

    // 0x140a00c7e: mov r11, r15
    r11 = v6447;

    // 0x140a00c85: shr r11, cl
    r11 = v6462;

    // 0x140a00cc8: mov r13, r10
    r13 = v6130;

    // 0x140a00cd5: mov r15, rcx
    r15 = v6509;

    // 0x140a00cf5: mov rax, r10
    rax = v6130;

    // 0x140a00d07: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x140a00d0b: mov r13, qword ptr [rbp - 0x18]
    r13 = v5527;

    // 0x140a00d18: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5787;

    // 0x140a00d29: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5972;

    // 0x140a00d5d: sub rax, rdx
    rax = t147;

    // 0x140a00d60: add rax, rsi
    rax = t148;

    // 0x140a00d63: sub rax, r8
    rax = v6788;

    // 0x140a00d6b: add rax, rdx
    rax = v6344;

    // 0x140a00d6e: add rax, r8
    rax = v6808;

    // 0x140a00d79: mov r15, qword ptr [rbp - 0x48]
    r15 = v5227;

    // 0x140a00da2: mov r9, qword ptr [rbp - 0x68]
    r9 = v3885;

    // 0x140a00dad: mov r14, r10
    r14 = v6130;

    // 0x140a00db0: sub rsi, rdx
    rsi = v6872;

    // 0x140a00dc0: mov r10, qword ptr [rbp - 0x38]
    r10 = v4799;

    // 0x140a00dc8: add rcx, rdx
    rcx = v6868;

    // 0x140a00de5: sub rax, rcx
    rax = v6837;

    // 0x140a00def: mov rdi, rcx
    rdi = v6906;

    // 0x140a00df5: mov r11, qword ptr [rbp - 0x50]
    r11 = v5145;

    // 0x140a00dfd: sub rax, rdi
    rax = v6942;

    // 0x140a00e0d: add rdi, rcx
    rdi = v6906;

    // 0x140a00e1a: add rax, rdi
    rax = v6992;

    // 0x140a00e1d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5521;

    // 0x140a00e25: add rax, r8
    rax = v6994;

    // 0x140a00e30: imul rdx, qword ptr [rbp - 8]
    rdx = v6916;

    // 0x140a00e40: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3458;

    // 0x140a00e47: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4892;

    // 0x140a00e4e: sub rdx, rcx
    rdx = t149;

    // 0x140a00e5b: add rax, rdx
    rax = t150;

    // 0x140a00e62: add rcx, r15
    rcx = t151;

    // 0x140a00e65: mov rdx, rcx
    rdx = v7076;

    // 0x140a00e72: add rcx, rdx
    rcx = t152;

    // 0x140a00e75: add rcx, rax
    rcx = v7088;

    // 0x140a00e8a: mov r8, qword ptr [rbp - 0x78]
    r8 = v3573;

    // 0x140a00e8e: imul rax, r8
    rax = t153;

    // 0x140a00e9c: lea rcx, [rax + rsi]
    rcx = t154;

    // 0x140a00ea4: sub rax, rcx
    rax = v7119;

    // 0x140a00eb1: add rdx, rax
    rdx = t155;

    // 0x140a00eb4: imul rdx, qword ptr [rbp - 0x70]
    rdx = v7141;

    // 0x140a00eb9: sub rax, rdx
    rax = t156;

    // 0x140a00ec6: add rdi, rax
    rdi = t157;

    // 0x140a00ec9: imul rdi, qword ptr [rbp - 0x40]
    rdi = t158;

    // 0x140a00ece: sub rax, rdi
    rax = t159;

    // 0x140a00edb: add r9, rax
    r9 = t160;

    // 0x140a00eec: imul r8, r10
    r8 = t161;

    // 0x140a00ef0: sub rax, r9
    rax = v7175;

    // 0x140a00ef3: add r10, rax
    r10 = t162;

    // 0x140a00efa: sub rax, r10
    rax = v7203;

    // 0x140a00efd: add rax, rsi
    rax = t163;

    // 0x140a00f04: add r8, r14
    r8 = t164;

    // 0x140a00f07: add r8, rcx
    r8 = v7243;

    // 0x140a00f0a: add r8, rdx
    r8 = t165;

    // 0x140a00f0d: add r8, rdi
    r8 = t166;

    // 0x140a00f10: add r8, r9
    r8 = v7267;

    // 0x140a00f13: add r8, r10
    r8 = v7275;

    // 0x140a00f16: add r8, rax
    r8 = v7283;

    // 0x140a00f23: add rax, r8
    rax = t167;

    // 0x140a00f26: add rax, r13
    rax = t168;

    // 0x140a00f30: pop rbp
    rbp = v2057;

    // 0x1403c276c: mov rsp, r12
    rsp = v6661;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5683;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6687;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5913;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v6711;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c277c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t169;
    *(uint8_t*)0x7fff001fee4e = t170;
    *(uint8_t*)0x7fff001fee4d = t171;
    *(uint8_t*)0x7fff001fee4c = t172;
    *(uint8_t*)0x7fff001fee4b = t173;
    *(uint8_t*)0x7fff001fee4a = t174;
    *(uint8_t*)0x7fff001fee49 = t175;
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
    *(uint8_t*)0x7fff001fee77 = t176;
    *(uint8_t*)0x7fff001fee76 = t177;
    *(uint8_t*)0x7fff001fee75 = t178;
    *(uint8_t*)0x7fff001fee74 = t179;
    *(uint8_t*)0x7fff001fee73 = t180;
    *(uint8_t*)0x7fff001fee72 = t181;
    *(uint8_t*)0x7fff001fee71 = t182;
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
    *(uint8_t*)0x7fff001fee97 = t183;
    *(uint8_t*)0x7fff001fee96 = t184;
    *(uint8_t*)0x7fff001fee95 = t185;
    *(uint8_t*)0x7fff001fee94 = t186;
    *(uint8_t*)0x7fff001fee93 = t187;
    *(uint8_t*)0x7fff001fee92 = t188;
    *(uint8_t*)0x7fff001fee91 = t189;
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
    *(uint8_t*)0x7fff001feecf = t190;
    *(uint8_t*)0x7fff001feece = t191;
    *(uint8_t*)0x7fff001feecd = t192;
    *(uint8_t*)0x7fff001feecc = t193;
    *(uint8_t*)0x7fff001feecb = t194;
    *(uint8_t*)0x7fff001feeca = t195;
    *(uint8_t*)0x7fff001feec9 = t196;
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
    *(uint8_t*)0x7fff001fee27 = t197;
    *(uint8_t*)0x7fff001fee26 = t198;
    *(uint8_t*)0x7fff001fee25 = t199;
    *(uint8_t*)0x7fff001fee24 = t200;
    *(uint8_t*)0x7fff001fee23 = t201;
    *(uint8_t*)0x7fff001fee22 = t202;
    *(uint8_t*)0x7fff001fee21 = t203;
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
    *(uint8_t*)0x7fff001fef2f = t204;
    *(uint8_t*)0x7fff001fef2e = t205;
    *(uint8_t*)0x7fff001fef2d = t206;
    *(uint8_t*)0x7fff001fef2c = t207;
    *(uint8_t*)0x7fff001fef2b = t208;
    *(uint8_t*)0x7fff001fef2a = t209;
    *(uint8_t*)0x7fff001fef29 = t210;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t211;
    *(uint8_t*)0x7fff001fef3e = t212;
    *(uint8_t*)0x7fff001fef3d = t213;
    *(uint8_t*)0x7fff001fef3c = t214;
    *(uint8_t*)0x7fff001fef3b = t215;
    *(uint8_t*)0x7fff001fef3a = t216;
    *(uint8_t*)0x7fff001fef39 = t217;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t218;
    *(uint8_t*)0x7fff001fef46 = t219;
    *(uint8_t*)0x7fff001fef45 = t220;
    *(uint8_t*)0x7fff001fef44 = t221;
    *(uint8_t*)0x7fff001fef43 = t222;
    *(uint8_t*)0x7fff001fef42 = t223;
    *(uint8_t*)0x7fff001fef41 = t224;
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
    *(uint8_t*)0x7fff001fef67 = t225;
    *(uint8_t*)0x7fff001fef66 = t226;
    *(uint8_t*)0x7fff001fef65 = t227;
    *(uint8_t*)0x7fff001fef64 = t228;
    *(uint8_t*)0x7fff001fef63 = t229;
    *(uint8_t*)0x7fff001fef62 = t230;
    *(uint8_t*)0x7fff001fef61 = t231;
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
    *(uint8_t*)0x7fff001fef97 = t232;
    *(uint8_t*)0x7fff001fef96 = t233;
    *(uint8_t*)0x7fff001fef95 = t234;
    *(uint8_t*)0x7fff001fef94 = t235;
    *(uint8_t*)0x7fff001fef93 = t236;
    *(uint8_t*)0x7fff001fef92 = t237;
    *(uint8_t*)0x7fff001fef91 = t238;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t239;
    *(uint8_t*)0x7fff001fef9e = t240;
    *(uint8_t*)0x7fff001fef9d = t241;
    *(uint8_t*)0x7fff001fef9c = t242;
    *(uint8_t*)0x7fff001fef9b = t243;
    *(uint8_t*)0x7fff001fef9a = t244;
    *(uint8_t*)0x7fff001fef99 = t245;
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
    *(uint8_t*)0x7fff001fefb7 = t246;
    *(uint8_t*)0x7fff001fefb6 = t247;
    *(uint8_t*)0x7fff001fefb5 = t248;
    *(uint8_t*)0x7fff001fefb4 = t249;
    *(uint8_t*)0x7fff001fefb3 = t250;
    *(uint8_t*)0x7fff001fefb2 = t251;
    *(uint8_t*)0x7fff001fefb1 = t252;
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

    // 0x1403a268d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414ebe31: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414ebe3f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1414ebe51: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1414ebe63: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1414ebe78: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140a000a3: push rbp
    *(uint8_t*)0x7fff001fee37 = t225;
    *(uint8_t*)0x7fff001fee36 = t226;
    *(uint8_t*)0x7fff001fee35 = t227;
    *(uint8_t*)0x7fff001fee34 = t228;
    *(uint8_t*)0x7fff001fee33 = t229;
    *(uint8_t*)0x7fff001fee32 = t230;
    *(uint8_t*)0x7fff001fee31 = t231;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a000b9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2833;

    // 0x140a000f9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfac4c6ab5020a6e1;

    // 0x140a0010c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfac4c6ab5020a6e2;

    // 0x140a00113: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x140a0011e: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2925;

    // 0x140a00132: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcb72af536f697e4;

    // 0x140a00143: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcb72af536f697e3;

    // 0x140a00156: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2982;

    // 0x140a001eb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a001f9: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a00230: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x2;
    *(uint8_t*)0x7fff001fedd6 = 0x10;
    *(uint8_t*)0x7fff001fedd5 = 0x1b;
    *(uint8_t*)0x7fff001fedd4 = 0x73;
    *(uint8_t*)0x7fff001fedd3 = 0xc4;
    *(uint8_t*)0x7fff001fedd2 = 0x9d;
    *(uint8_t*)0x7fff001fedd1 = 0x53;
    *(uint64_t*)0x7fff001fedd0 = v3242;

    // 0x140a002e5: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t253;
    *(uint8_t*)0x7fff001fed4e = t254;
    *(uint8_t*)0x7fff001fed4d = t255;
    *(uint8_t*)0x7fff001fed4c = t256;
    *(uint8_t*)0x7fff001fed4b = t257;
    *(uint8_t*)0x7fff001fed4a = t258;
    *(uint8_t*)0x7fff001fed49 = t259;
    *(uint64_t*)0x7fff001fed48 = v3458;

    // 0x140a00338: cmp r9, rax
    *(bytes<0>*)<sym> = t260;

    // 0x140a00343: and eax, edi
    *(bytes<0>*)<sym> = t261;

    // 0x140a00348: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t262;
    *(uint8_t*)0x7fff001fedbe = t263;
    *(uint8_t*)0x7fff001fedbd = t264;
    *(uint8_t*)0x7fff001fedbc = t265;
    *(uint8_t*)0x7fff001fedbb = t266;
    *(uint8_t*)0x7fff001fedba = t267;
    *(uint8_t*)0x7fff001fedb9 = t268;
    *(uint64_t*)0x7fff001fedb8 = v3573;

    // 0x140a00414: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x53;
    *(uint8_t*)0x7fff001fed76 = 0x1d;
    *(uint8_t*)0x7fff001fed75 = 0xd0;
    *(uint8_t*)0x7fff001fed74 = 0xd1;
    *(uint8_t*)0x7fff001fed73 = 0xad;
    *(uint8_t*)0x7fff001fed72 = 0xc2;
    *(uint8_t*)0x7fff001fed71 = 0x97;
    *(uint64_t*)0x7fff001fed70 = v3599;

    // 0x140a00447: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9bf62ee9f65d5bb5;

    // 0x140a00457: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3885;

    // 0x140a0048a: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0xcc;
    *(uint8_t*)0x7fff001fed5e = 0x73;
    *(uint8_t*)0x7fff001fed5d = 0xab;
    *(uint8_t*)0x7fff001fed5c = 0x14;
    *(uint8_t*)0x7fff001fed5b = 0xdb;
    *(uint8_t*)0x7fff001fed5a = 0x7c;
    *(uint8_t*)0x7fff001fed59 = 0x96;
    *(uint64_t*)0x7fff001fed58 = v3956;

    // 0x140a004b0: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x140a0055e: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x70;
    *(uint8_t*)0x7fff001fed9e = 0x62;
    *(uint8_t*)0x7fff001fed9d = 0x88;
    *(uint8_t*)0x7fff001fed9c = 0x1e;
    *(uint8_t*)0x7fff001fed9b = 0x72;
    *(uint8_t*)0x7fff001fed9a = 0x2d;
    *(uint8_t*)0x7fff001fed99 = 0x3b;
    *(uint64_t*)0x7fff001fed98 = v2846;

    // 0x140a0056b: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4219;

    // 0x140a005c7: cmp r10, rax
    *(bytes<0>*)<sym> = t269;

    // 0x140a005f2: movzx ecx, r11b
    *(bytes<0>*)<sym> = t270;
    *(bytes<0>*)<sym> = t271;

    // 0x140a005f6: and esi, ecx
    *(bytes<0>*)<sym> = t272;

    // 0x140a005f8: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t273;
    *(uint8_t*)0x7fff001fedf6 = t274;
    *(uint8_t*)0x7fff001fedf5 = t275;
    *(uint8_t*)0x7fff001fedf4 = t276;
    *(uint8_t*)0x7fff001fedf3 = t277;
    *(uint8_t*)0x7fff001fedf2 = t278;
    *(uint8_t*)0x7fff001fedf1 = t279;
    *(uint64_t*)0x7fff001fedf0 = v4391;

    // 0x140a00606: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t280;
    *(uint8_t*)0x7fff001fed7e = t281;
    *(uint8_t*)0x7fff001fed7d = t282;
    *(uint8_t*)0x7fff001fed7c = t283;
    *(uint8_t*)0x7fff001fed7b = t284;
    *(uint8_t*)0x7fff001fed7a = t285;
    *(uint8_t*)0x7fff001fed79 = t286;
    *(uint64_t*)0x7fff001fed78 = v4420;

    // 0x140a0062e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t287;
    *(uint8_t*)0x7fff001fee26 = t288;
    *(uint8_t*)0x7fff001fee25 = t289;
    *(uint8_t*)0x7fff001fee24 = t290;
    *(uint8_t*)0x7fff001fee23 = t291;
    *(uint8_t*)0x7fff001fee22 = t292;
    *(uint8_t*)0x7fff001fee21 = t293;
    *(uint64_t*)0x7fff001fee20 = v4466;

    // 0x140a00632: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t294;
    *(uint8_t*)0x7fff001fee1e = t295;
    *(uint8_t*)0x7fff001fee1d = t296;
    *(uint8_t*)0x7fff001fee1c = t297;
    *(uint8_t*)0x7fff001fee1b = t298;
    *(uint8_t*)0x7fff001fee1a = t299;
    *(uint8_t*)0x7fff001fee19 = t300;
    *(uint64_t*)0x7fff001fee18 = v4470;

    // 0x140a00639: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t301;
    *(uint8_t*)0x7fff001feda6 = t302;
    *(uint8_t*)0x7fff001feda5 = t303;
    *(uint8_t*)0x7fff001feda4 = t304;
    *(uint8_t*)0x7fff001feda3 = t305;
    *(uint8_t*)0x7fff001feda2 = t306;
    *(uint8_t*)0x7fff001feda1 = t307;
    *(uint64_t*)0x7fff001feda0 = v4251;

    // 0x140a00744: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4799;

    // 0x140a0074c: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4812;

    // 0x140a00789: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x64;
    *(uint8_t*)0x7fff001fed6e = 0xc1;
    *(uint8_t*)0x7fff001fed6d = 0xb7;
    *(uint8_t*)0x7fff001fed6c = 0xb6;
    *(uint8_t*)0x7fff001fed6b = 0xab;
    *(uint8_t*)0x7fff001fed6a = 0x2f;
    *(uint8_t*)0x7fff001fed69 = 0xea;
    *(uint64_t*)0x7fff001fed68 = v4892;

    // 0x140a00862: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5145;

    // 0x140a0087e: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x15;
    *(uint8_t*)0x7fff001fed8e = 0x9f;
    *(uint8_t*)0x7fff001fed8d = 0x4f;
    *(uint8_t*)0x7fff001fed8c = 0x50;
    *(uint8_t*)0x7fff001fed8b = 0xc;
    *(uint8_t*)0x7fff001fed8a = 0x4;
    *(uint8_t*)0x7fff001fed89 = 0xa1;
    *(uint64_t*)0x7fff001fed88 = v5002;

    // 0x140a008a1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xe8;
    *(uint8_t*)0x7fff001fedee = 0x26;
    *(uint8_t*)0x7fff001feded = 0x37;
    *(uint8_t*)0x7fff001fedec = 0xa8;
    *(uint8_t*)0x7fff001fedeb = 0x37;
    *(uint8_t*)0x7fff001fedea = 0x8b;
    *(uint8_t*)0x7fff001fede9 = 0x62;
    *(uint64_t*)0x7fff001fede8 = v5227;

    // 0x140a008af: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t308;
    *(uint8_t*)0x7fff001fedb6 = t309;
    *(uint8_t*)0x7fff001fedb5 = t310;
    *(uint8_t*)0x7fff001fedb4 = t311;
    *(uint8_t*)0x7fff001fedb3 = t312;
    *(uint8_t*)0x7fff001fedb2 = t313;
    *(uint8_t*)0x7fff001fedb1 = t314;
    *(uint64_t*)0x7fff001fedb0 = v5242;

    // 0x140a008bb: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v5255;

    // 0x140a008d2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t315;
    *(uint8_t*)0x7fff001fee06 = t316;
    *(uint8_t*)0x7fff001fee05 = t317;
    *(uint8_t*)0x7fff001fee04 = t318;
    *(uint8_t*)0x7fff001fee03 = t319;
    *(uint8_t*)0x7fff001fee02 = t320;
    *(uint8_t*)0x7fff001fee01 = t321;
    *(uint64_t*)0x7fff001fee00 = v5270;

    // 0x140a008f0: mov qword ptr [rcx + r13], rsi
    *(uint8_t*)0x7fff001ff00f = 0x2;
    *(uint8_t*)0x7fff001ff00e = 0x10;
    *(uint8_t*)0x7fff001ff00d = 0x1b;
    *(uint8_t*)0x7fff001ff00c = 0x73;
    *(uint8_t*)0x7fff001ff00b = 0xc4;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x53;
    *(uint64_t*)0x7fff001ff008 = v5287;

    // 0x140a0090e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbc7666193c64a234;

    // 0x140a00952: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0xf9;
    *(uint8_t*)0x7fff001fed86 = 0x9e;
    *(uint8_t*)0x7fff001fed85 = 0x3a;
    *(uint8_t*)0x7fff001fed84 = 0x28;
    *(uint8_t*)0x7fff001fed83 = 0xad;
    *(uint8_t*)0x7fff001fed82 = 0x51;
    *(uint8_t*)0x7fff001fed81 = 0x40;
    *(uint64_t*)0x7fff001fed80 = v5405;

    // 0x140a009ac: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t322;
    *(uint8_t*)0x7fff001fee1e = t323;
    *(uint8_t*)0x7fff001fee1d = t324;
    *(uint8_t*)0x7fff001fee1c = t325;
    *(uint8_t*)0x7fff001fee1b = t326;
    *(uint8_t*)0x7fff001fee1a = t327;
    *(uint8_t*)0x7fff001fee19 = t328;
    *(uint64_t*)0x7fff001fee18 = v5527;

    // 0x140a009fd: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5521;

    // 0x140a00a12: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5651;

    // 0x140a00a60: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5756;

    // 0x140a00a71: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t329;
    *(uint8_t*)0x7fff001fee0e = t330;
    *(uint8_t*)0x7fff001fee0d = t331;
    *(uint8_t*)0x7fff001fee0c = t332;
    *(uint8_t*)0x7fff001fee0b = t333;
    *(uint8_t*)0x7fff001fee0a = t334;
    *(uint8_t*)0x7fff001fee09 = t335;
    *(uint64_t*)0x7fff001fee08 = v5787;

    // 0x140a00aee: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t336;
    *(uint8_t*)0x7fff001fee06 = t337;
    *(uint8_t*)0x7fff001fee05 = t338;
    *(uint8_t*)0x7fff001fee04 = t339;
    *(uint8_t*)0x7fff001fee03 = t340;
    *(uint8_t*)0x7fff001fee02 = t341;
    *(uint8_t*)0x7fff001fee01 = t342;
    *(uint64_t*)0x7fff001fee00 = v5972;

    // 0x140a00b97: cmp r11d, edx
    *(bytes<0>*)<sym> = 0xffffc23d;

    // 0x140a00bbc: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xffffffec;

    // 0x140a00bc2: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x14;

    // 0x140a00cdf: cmp eax, edi
    *(bytes<0>*)<sym> = 0xf8e1da38;

    // 0x140a00d04: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0xff7c9d3d;

    // 0x140a00d0f: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t343;
    *(uint8_t*)0x7fff001fee46 = t344;
    *(uint8_t*)0x7fff001fee45 = t345;
    *(uint8_t*)0x7fff001fee44 = t346;
    *(uint8_t*)0x7fff001fee43 = t347;
    *(uint8_t*)0x7fff001fee42 = t348;
    *(uint8_t*)0x7fff001fee41 = t349;
    *(uint64_t*)0x7fff001fee40 = v6663;

    // 0x140a00d13: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t350;
    *(uint8_t*)0x7fff001fee4e = t351;
    *(uint8_t*)0x7fff001fee4d = t352;
    *(uint8_t*)0x7fff001fee4c = t353;
    *(uint8_t*)0x7fff001fee4b = t354;
    *(uint8_t*)0x7fff001fee4a = t355;
    *(uint8_t*)0x7fff001fee49 = t356;
    *(uint64_t*)0x7fff001fee48 = v5683;

    // 0x140a00d1c: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t357;
    *(uint8_t*)0x7fff001fee76 = t358;
    *(uint8_t*)0x7fff001fee75 = t359;
    *(uint8_t*)0x7fff001fee74 = t360;
    *(uint8_t*)0x7fff001fee73 = t361;
    *(uint8_t*)0x7fff001fee72 = t362;
    *(uint8_t*)0x7fff001fee71 = t363;
    *(uint64_t*)0x7fff001fee70 = v6687;

    // 0x140a00d21: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t364;
    *(uint8_t*)0x7fff001fef36 = t365;
    *(uint8_t*)0x7fff001fef35 = t366;
    *(uint8_t*)0x7fff001fef34 = t367;
    *(uint8_t*)0x7fff001fef33 = t368;
    *(uint8_t*)0x7fff001fef32 = t369;
    *(uint8_t*)0x7fff001fef31 = t370;
    *(uint64_t*)0x7fff001fef30 = v5913;

    // 0x140a00d2d: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t371;
    *(uint8_t*)0x7fff001fefb6 = t372;
    *(uint8_t*)0x7fff001fefb5 = t373;
    *(uint8_t*)0x7fff001fefb4 = t374;
    *(uint8_t*)0x7fff001fefb3 = t375;
    *(uint8_t*)0x7fff001fefb2 = t376;
    *(uint8_t*)0x7fff001fefb1 = t377;
    *(uint64_t*)0x7fff001fefb0 = v6711;

    // 0x140a00d3a: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x8362c3;

    // 0x140a00d71: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t378;
    *(uint8_t*)0x7fff001fefde = t379;
    *(uint8_t*)0x7fff001fefdd = t380;
    *(uint8_t*)0x7fff001fefdc = t381;
    *(uint8_t*)0x7fff001fefdb = t382;
    *(uint8_t*)0x7fff001fefda = t383;
    *(uint8_t*)0x7fff001fefd9 = t384;
    *(uint64_t*)0x7fff001fefd8 = v6816;

    // 0x140a00e28: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xf;
    *(uint8_t*)0x7fff001fefe6 = 0xd7;
    *(uint8_t*)0x7fff001fefe5 = 0x9;
    *(uint8_t*)0x7fff001fefe4 = 0x87;
    *(uint8_t*)0x7fff001fefe3 = 0x84;
    *(uint8_t*)0x7fff001fefe2 = 0xb0;
    *(uint8_t*)0x7fff001fefe1 = 0x29;
    *(uint64_t*)0x7fff001fefe0 = v7008;

    // 0x140a00e38: mov qword ptr [r12 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = 0xf5;
    *(uint8_t*)0x7fff001fefee = 0xa0;
    *(uint8_t*)0x7fff001fefed = 0x7c;
    *(uint8_t*)0x7fff001fefec = 0xd1;
    *(uint8_t*)0x7fff001fefeb = 0xc0;
    *(uint8_t*)0x7fff001fefea = 0xb9;
    *(uint8_t*)0x7fff001fefe9 = 0xcb;
    *(uint64_t*)0x7fff001fefe8 = v7031;

    // 0x140a00e78: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t385;
    *(uint8_t*)0x7fff001feff6 = t386;
    *(uint8_t*)0x7fff001feff5 = t387;
    *(uint8_t*)0x7fff001feff4 = t388;
    *(uint8_t*)0x7fff001feff3 = t389;
    *(uint8_t*)0x7fff001feff2 = t390;
    *(uint8_t*)0x7fff001feff1 = t391;
    *(uint64_t*)0x7fff001feff0 = v7096;

    // 0x1403c276f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x27;
    *(uint64_t*)0x7fff001fee38 = 0x1403c2774;

    // 0x1403c277c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x27;
    *(uint64_t*)0x7fff001feff8 = 0x1403c2780;

    // 0x2101b73c49d537c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t392;
    *(uint8_t*)0x2101b73c49d537c = t392;

    // 0x2101b73c49d537e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t393;
    *(uint8_t*)0x2101b73c49d537c = t393;

    // 0x2101b73c49d5380: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t394;
    *(uint8_t*)0x2101b73c49d537c = t394;

    // 0x2101b73c49d5382: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t395;
    *(uint8_t*)0x2101b73c49d537c = t395;

    // 0x2101b73c49d5384: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t396;
    *(uint8_t*)0x2101b73c49d537c = t396;

    // 0x2101b73c49d5386: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t397;
    *(uint8_t*)0x2101b73c49d537c = t397;

    // 0x2101b73c49d5388: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t398;
    *(uint8_t*)0x2101b73c49d537c = t398;

    // 0x2101b73c49d538a: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t399;
    *(uint8_t*)0x2101b73c49d537c = t399;

    // 0x2101b73c49d538c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t400;
    *(uint8_t*)0x2101b73c49d537c = t400;

    // 0x2101b73c49d538e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t401;
    *(uint8_t*)0x2101b73c49d537c = t401;

    // 0x2101b73c49d5390: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t402;
    *(uint8_t*)0x2101b73c49d537c = t402;

    // 0x2101b73c49d5392: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t403;
    *(uint8_t*)0x2101b73c49d537c = t403;

    // 0x2101b73c49d5394: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t404;
    *(uint8_t*)0x2101b73c49d537c = t404;

    // 0x2101b73c49d5396: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t405;
    *(uint8_t*)0x2101b73c49d537c = t405;

    // 0x2101b73c49d5398: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t406;
    *(uint8_t*)0x2101b73c49d537c = t406;

    // 0x2101b73c49d539a: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t407;
    *(uint8_t*)0x2101b73c49d537c = t407;

    // 0x2101b73c49d539c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t408;
    *(uint8_t*)0x2101b73c49d537c = t408;

    // 0x2101b73c49d539e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t409;
    *(uint8_t*)0x2101b73c49d537c = t409;

    // 0x2101b73c49d53a0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t410;
    *(uint8_t*)0x2101b73c49d537c = t410;

    // 0x2101b73c49d53a2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t411;
    *(uint8_t*)0x2101b73c49d537c = t411;

    // 0x2101b73c49d53a4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t412;
    *(uint8_t*)0x2101b73c49d537c = t412;

    // 0x2101b73c49d53a6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t413;
    *(uint8_t*)0x2101b73c49d537c = t413;

    // 0x2101b73c49d53a8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t414;
    *(uint8_t*)0x2101b73c49d537c = t414;

    // 0x2101b73c49d53aa: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t415;
    *(uint8_t*)0x2101b73c49d537c = t415;

    // 0x2101b73c49d53ac: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t416;
    *(uint8_t*)0x2101b73c49d537c = t416;

    // 0x2101b73c49d53ae: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t417;
    *(uint8_t*)0x2101b73c49d537c = t417;

    // 0x2101b73c49d53b0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t418;
    *(uint8_t*)0x2101b73c49d537c = t418;

    // 0x2101b73c49d53b2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t419;
    *(uint8_t*)0x2101b73c49d537c = t419;

    // 0x2101b73c49d53b4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t420;
    *(uint8_t*)0x2101b73c49d537c = t420;

    // 0x2101b73c49d53b6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t421;
    *(uint8_t*)0x2101b73c49d537c = t421;

    // 0x2101b73c49d53b8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t422;
    *(uint8_t*)0x2101b73c49d537c = t422;

    // 0x2101b73c49d53ba: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t423;
    *(uint8_t*)0x2101b73c49d537c = t423;

    // 0x2101b73c49d53bc: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t424;
    *(uint8_t*)0x2101b73c49d537c = t424;

    // 0x2101b73c49d53be: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t425;
    *(uint8_t*)0x2101b73c49d537c = t425;

    // 0x2101b73c49d53c0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t426;
    *(uint8_t*)0x2101b73c49d537c = t426;

    // 0x2101b73c49d53c2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t427;
    *(uint8_t*)0x2101b73c49d537c = t427;

    // 0x2101b73c49d53c4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t428;
    *(uint8_t*)0x2101b73c49d537c = t428;

    // 0x2101b73c49d53c6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t429;
    *(uint8_t*)0x2101b73c49d537c = t429;

    // 0x2101b73c49d53c8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t430;
    *(uint8_t*)0x2101b73c49d537c = t430;

    // 0x2101b73c49d53ca: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t431;
    *(uint8_t*)0x2101b73c49d537c = t431;

    // 0x2101b73c49d53cc: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t432;
    *(uint8_t*)0x2101b73c49d537c = t432;

    // 0x2101b73c49d53ce: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t433;
    *(uint8_t*)0x2101b73c49d537c = t433;

    // 0x2101b73c49d53d0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t434;
    *(uint8_t*)0x2101b73c49d537c = t434;
```
