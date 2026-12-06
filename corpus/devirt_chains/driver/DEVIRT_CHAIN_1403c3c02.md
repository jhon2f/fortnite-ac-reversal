# Devirtualized pseudocode — chain driver_1403c3c02

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c3c02` |
| seed | `0xe2c2de31b5566974` |
| insns_emulated | `4000` |
| expected_insns | `1065` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4b40642f327649` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 993 |
| raw mem_writes | 7003 |
| stmts after lifting | 7996 |
| constant-only writes before fold | 7106 |
| constant-only writes after fold  | 7106 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 6486 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0xeb4b40642f325fd7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb4b40642f32764b
```

## CSE common sub-expressions

```
    t1 = (v3115 ^ v3113)
    t2 = (v3117 * v3113)
    t3 = (v3128 >> 0x3c)
    t4 = (v3154 >> 0x14)
    t5 = zext<?>(v3165)
    t6 = (v3158 >> (zext<64>(extract<7:0>(v3130)) & 0x3f))
    t7 = (v3168 ^ v3124)
    t8 = (v3175 * v3113)
    t9 = (v3188 ^ v3186)
   t10 = (v3190 * v3186)
   t11 = (v3201 >> 0x3c)
   t12 = (v3210 >> 0x14)
   t13 = zext<?>(v3221)
   t14 = (v3214 >> (zext<64>(extract<7:0>(v3203)) & 0x3f))
   t15 = (v3224 ^ v3197)
   t16 = (v3231 * v3186)
   t17 = (v3182 ^ v3238)
   t18 = (v3270 ^ v3263)
   t19 = concat(0x0, ((v3284 == 0) ? 0x1 : 0x0))
   t20 = (v3312 ^ v3310)
   t21 = (v3325 * v3310)
   t22 = (v3336 >> 0x3c)
   t23 = (v3345 >> 0x14)
   t24 = zext<?>(v3360)
   t25 = (v3353 >> (zext<64>(extract<7:0>(v3338)) & 0x3f))
   t26 = (v3363 ^ v3332)
   t27 = (v3370 * v3310)
   t28 = (v3377 ^ v3238)
   t29 = (v3399 ^ v3381)
   t30 = concat(0x0, ((v3413 == 0) ? 0x1 : 0x0))
   t31 = (v3430 ^ v3428)
   t32 = (v3432 * v3428)
   t33 = (v3443 >> 0x3c)
   t34 = (v3452 >> 0x14)
   t35 = zext<?>(v3463)
   t36 = (v3456 >> (zext<64>(extract<7:0>(v3445)) & 0x3f))
   t37 = (v3466 ^ v3439)
   t38 = (v3473 * v3428)
   t39 = (v3480 ^ v3238)
   t40 = concat(0x0, ((v3513 == 1) ? 0x1 : 0x0))
   t41 = concat(0x0, ((v3513 == 0) ? 0x1 : 0x0))
   t42 = (v3556 ^ v3554)
   t43 = (v3558 * v3554)
   t44 = (v3569 >> 0x3c)
   t45 = (v3595 >> 0x2a)
   t46 = zext<?>(v3606)
   t47 = (v3599 >> (zext<64>(extract<7:0>(v3571)) & 0x3f))
   t48 = (v3609 ^ v3565)
   t49 = (v3616 * v3554)
   t50 = (v3629 ^ v3627)
   t51 = (v3631 * v3627)
   t52 = (v3642 >> 0x3c)
   t53 = (v3651 >> 0x2a)
   t54 = zext<?>(v3662)
   t55 = (v3655 >> (zext<64>(extract<7:0>(v3644)) & 0x3f))
   t56 = (v3665 ^ v3638)
   t57 = (v3672 * v3627)
   t58 = (v3679 ^ v3623)
   t59 = (v3690 ^ v3683)
   t60 = (v3701 ^ v3699)
   t61 = (v3716 * v3699)
   t62 = (v3727 >> 0x3c)
   t63 = (v3736 >> 0x2a)
   t64 = zext<?>(v3753)
   t65 = (v3746 >> (zext<64>(extract<7:0>(v3729)) & 0x3f))
   t66 = (v3756 ^ v3723)
   t67 = (v3763 * v3699)
   t68 = (v3770 ^ v3623)
   t69 = (v3792 ^ v3785)
   t70 = (v3794 | v3692)
   t71 = concat(extract<63:8>(v3692), ((v3821 == 1) ? 0x1 : 0x0))
   t72 = (v3703 ^ v3825)
   t73 = (v3827 * v3825)
   t74 = (v3838 >> 0x3c)
   t75 = (v3847 >> 0x2a)
   t76 = zext<?>(v3858)
   t77 = (v3851 >> (zext<64>(extract<7:0>(v3840)) & 0x3f))
   t78 = (v3861 ^ v3834)
   t79 = (v3868 * v3825)
   t80 = concat(extract<63:8>(v3692), 0x0)
   t81 = (v3875 ^ v3623)
   t82 = concat(0x0, ((v3901 == 1) ? 0x1 : 0x0))
   t83 = (v4285 | v3016)
   t84 = (v4294 | v4287)
   t85 = (v3426 | v4296)
   t86 = (v4375 * v4368)
   t87 = (v4381 + v4377)
   t88 = (v4402 * v4368)
   t89 = (v4408 + v4404)
   t90 = (v4803 * 0x600000000400)
   t91 = (v4838 * v2055)
   t92 = (v6284 | v3279)
   t93 = concat(extract<63:8>(v6286), ((v6291 == 1) ? 0x1 : 0x0))
   t94 = (v6306 ^ v6304)
   t95 = (v6308 * v6304)
   t96 = (v6319 >> 0x3c)
   t97 = concat(extract<63:8>(v6286), 0x14)
   t98 = (v6328 >> 0x14)
   t99 = zext<?>(v6339)
  t100 = (v6332 >> (zext<64>(extract<7:0>(v6321)) & 0x3f))
  t101 = (v6342 ^ v6315)
  t102 = (v6358 * v6304)
  t103 = (v6365 ^ v3238)
  t104 = (v6405 + v6397)
  t105 = (v6423 ^ v6421)
  t106 = (v6425 * v6421)
  t107 = (v6436 >> 0x3c)
  t108 = concat(extract<63:8>(v6432), 0xaa)
  t109 = (v6445 >> 0x2a)
  t110 = zext<?>(v6458)
  t111 = (v6451 >> (zext<64>(extract<7:0>(v6438)) & 0x3f))
  t112 = (v6461 ^ v6447)
  t113 = (v6476 * v6421)
  t114 = (v6483 ^ v3623)
  t115 = concat(extract<63:8>(v6459), 0xc8)
  t116 = (v6570 + v6518)
  t117 = (v7034 - v7014)
  t118 = zext<?>(v7123)
  t119 = zext<?>(v7131)
  t120 = zext<?>(v7154)
  t121 = zext<?>(v7157)
  t122 = zext<?>(v7165)
  t123 = (v7180 >> 0x1d)
  t124 = zext<?>(v7189)
  t125 = zext<?>(v7192)
  t126 = zext<?>(v7209)
  t127 = zext<?>(v7212)
  t128 = concat(0x0, (((~(v7246) & ~(v7250)) == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v7264)
  t130 = zext<?>(v7280)
  t131 = zext<?>(v7289)
  t132 = (v7281 << 0x1d)
  t133 = (v7121 >> 0x3a)
  t134 = concat(0x0, extract<7:0>(v7318))
  t135 = concat(extract<63:8>(v7193), 0x0)
  t136 = concat(extract<63:8>(v7420), (((~(v7377) & ~(v7381)) == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v7437)
  t138 = zext<?>(v7446)
  t139 = concat(0x7fff001fee, ((v7460 == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, ((((~(v7246) & ~(v7250)) == 1) ? 0x1 : 0x0) & ((v7460 == 1) ? 0x1 : 0x0)))
  t141 = concat(0x0, (((((~(v7246) & ~(v7250)) == 1) ? 0x1 : 0x0) & ((v7460 == 1) ? 0x1 : 0x0)) | (((~(v7377) & ~(v7381)) == 1) ? 0x1 : 0x0)))
  t142 = concat(0x0, ((((((~(v7246) & ~(v7250)) == 1) ? 0x1 : 0x0) & ((v7460 == 1) ? 0x1 : 0x0)) | (((~(v7377) & ~(v7381)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7318)))
  t143 = concat(0x0, (extract<7:0>(v7318) - ((((((~(v7246) & ~(v7250)) == 1) ? 0x1 : 0x0) & ((v7460 == 1) ? 0x1 : 0x0)) | (((~(v7377) & ~(v7381)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7318))))
  t144 = (v7510 & v7304)
  t145 = (v7512 - v5534)
  t146 = zext<?>(v7536)
  t147 = (v7537 << 0x3a)
  t148 = (v7527 + v7539)
  t149 = -(v7668)
  t150 = (v7716 - v7714)
  t151 = (v7726 + v7718)
  t152 = -(v7786)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2050)
  t161 = extract<55:48>(v2050)
  t162 = extract<47:40>(v2050)
  t163 = extract<39:32>(v2050)
  t164 = extract<31:24>(v2050)
  t165 = extract<23:16>(v2050)
  t166 = extract<15:8>(v2050)
  t167 = extract<63:56>(v2054)
  t168 = extract<55:48>(v2054)
  t169 = extract<47:40>(v2054)
  t170 = extract<39:32>(v2054)
  t171 = extract<31:24>(v2054)
  t172 = extract<23:16>(v2054)
  t173 = extract<15:8>(v2054)
  t174 = extract<63:56>(v2058)
  t175 = extract<55:48>(v2058)
  t176 = extract<47:40>(v2058)
  t177 = extract<39:32>(v2058)
  t178 = extract<31:24>(v2058)
  t179 = extract<23:16>(v2058)
  t180 = extract<15:8>(v2058)
  t181 = extract<63:56>(v2056)
  t182 = extract<55:48>(v2056)
  t183 = extract<47:40>(v2056)
  t184 = extract<39:32>(v2056)
  t185 = extract<31:24>(v2056)
  t186 = extract<23:16>(v2056)
  t187 = extract<15:8>(v2056)
  t188 = extract<63:56>(v2051)
  t189 = extract<55:48>(v2051)
  t190 = extract<47:40>(v2051)
  t191 = extract<39:32>(v2051)
  t192 = extract<31:24>(v2051)
  t193 = extract<23:16>(v2051)
  t194 = extract<15:8>(v2051)
  t195 = extract<63:56>(v2053)
  t196 = extract<55:48>(v2053)
  t197 = extract<47:40>(v2053)
  t198 = extract<39:32>(v2053)
  t199 = extract<31:24>(v2053)
  t200 = extract<23:16>(v2053)
  t201 = extract<15:8>(v2053)
  t202 = extract<63:56>(v2055)
  t203 = extract<55:48>(v2055)
  t204 = extract<47:40>(v2055)
  t205 = extract<39:32>(v2055)
  t206 = extract<31:24>(v2055)
  t207 = extract<23:16>(v2055)
  t208 = extract<15:8>(v2055)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2403)
  t217 = extract<55:48>(v2403)
  t218 = extract<47:40>(v2403)
  t219 = extract<39:32>(v2403)
  t220 = extract<31:24>(v2403)
  t221 = extract<23:16>(v2403)
  t222 = extract<15:8>(v2403)
  t223 = extract<63:56>(v2059)
  t224 = extract<55:48>(v2059)
  t225 = extract<47:40>(v2059)
  t226 = extract<39:32>(v2059)
  t227 = extract<31:24>(v2059)
  t228 = extract<23:16>(v2059)
  t229 = extract<15:8>(v2059)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<31:0>(v3130)
  t238 = extract<31:0>(v3203)
  t239 = extract<63:56>(v3279)
  t240 = extract<55:48>(v3279)
  t241 = extract<47:40>(v3279)
  t242 = extract<39:32>(v3279)
  t243 = extract<31:24>(v3279)
  t244 = extract<23:16>(v3279)
  t245 = extract<15:8>(v3279)
  t246 = extract<63:56>(v3111)
  t247 = extract<55:48>(v3111)
  t248 = extract<47:40>(v3111)
  t249 = extract<39:32>(v3111)
  t250 = extract<31:24>(v3111)
  t251 = extract<23:16>(v3111)
  t252 = extract<15:8>(v3111)
  t253 = extract<31:0>(v3338)
  t254 = extract<63:56>(v3238)
  t255 = extract<55:48>(v3238)
  t256 = extract<47:40>(v3238)
  t257 = extract<39:32>(v3238)
  t258 = extract<31:24>(v3238)
  t259 = extract<23:16>(v3238)
  t260 = extract<15:8>(v3238)
  t261 = extract<63:56>(v3408)
  t262 = extract<55:48>(v3408)
  t263 = extract<47:40>(v3408)
  t264 = extract<39:32>(v3408)
  t265 = extract<31:24>(v3408)
  t266 = extract<23:16>(v3408)
  t267 = extract<15:8>(v3408)
  t268 = extract<31:0>(v3445)
  t269 = (v3484 - v3491)
  t270 = extract<31:0>(v3571)
  t271 = extract<31:0>(v3644)
  t272 = extract<63:56>(v3541)
  t273 = extract<55:48>(v3541)
  t274 = extract<47:40>(v3541)
  t275 = extract<39:32>(v3541)
  t276 = extract<31:24>(v3541)
  t277 = extract<23:16>(v3541)
  t278 = extract<15:8>(v3541)
  t279 = extract<31:0>(v3729)
  t280 = extract<63:56>(v3623)
  t281 = extract<55:48>(v3623)
  t282 = extract<47:40>(v3623)
  t283 = extract<39:32>(v3623)
  t284 = extract<31:24>(v3623)
  t285 = extract<23:16>(v3623)
  t286 = extract<15:8>(v3623)
  t287 = extract<31:0>(v3840)
  t288 = (v3886 - v3893)
  t289 = extract<63:56>(v4383)
  t290 = extract<55:48>(v4383)
  t291 = extract<47:40>(v4383)
  t292 = extract<39:32>(v4383)
  t293 = extract<31:24>(v4383)
  t294 = extract<23:16>(v4383)
  t295 = extract<15:8>(v4383)
  t296 = extract<63:56>(v4410)
  t297 = extract<55:48>(v4410)
  t298 = extract<47:40>(v4410)
  t299 = extract<39:32>(v4410)
  t300 = extract<31:24>(v4410)
  t301 = extract<23:16>(v4410)
  t302 = extract<15:8>(v4410)
  t303 = extract<63:56>(v4807)
  t304 = extract<55:48>(v4807)
  t305 = extract<47:40>(v4807)
  t306 = extract<39:32>(v4807)
  t307 = extract<31:24>(v4807)
  t308 = extract<23:16>(v4807)
  t309 = extract<15:8>(v4807)
  t310 = extract<63:56>(v4840)
  t311 = extract<55:48>(v4840)
  t312 = extract<47:40>(v4840)
  t313 = extract<39:32>(v4840)
  t314 = extract<31:24>(v4840)
  t315 = extract<23:16>(v4840)
  t316 = extract<15:8>(v4840)
  t317 = extract<63:56>(v5521)
  t318 = extract<55:48>(v5521)
  t319 = extract<47:40>(v5521)
  t320 = extract<39:32>(v5521)
  t321 = extract<31:24>(v5521)
  t322 = extract<23:16>(v5521)
  t323 = extract<15:8>(v5521)
  t324 = extract<63:56>(v5534)
  t325 = extract<55:48>(v5534)
  t326 = extract<47:40>(v5534)
  t327 = extract<39:32>(v5534)
  t328 = extract<31:24>(v5534)
  t329 = extract<23:16>(v5534)
  t330 = extract<15:8>(v5534)
  t331 = extract<63:56>(v5547)
  t332 = extract<55:48>(v5547)
  t333 = extract<47:40>(v5547)
  t334 = extract<39:32>(v5547)
  t335 = extract<31:24>(v5547)
  t336 = extract<23:16>(v5547)
  t337 = extract<15:8>(v5547)
  t338 = extract<63:56>(v5560)
  t339 = extract<55:48>(v5560)
  t340 = extract<47:40>(v5560)
  t341 = extract<39:32>(v5560)
  t342 = extract<31:24>(v5560)
  t343 = extract<23:16>(v5560)
  t344 = extract<15:8>(v5560)
  t345 = extract<63:56>(v5573)
  t346 = extract<55:48>(v5573)
  t347 = extract<47:40>(v5573)
  t348 = extract<39:32>(v5573)
  t349 = extract<31:24>(v5573)
  t350 = extract<23:16>(v5573)
  t351 = extract<15:8>(v5573)
  t352 = extract<31:0>(v6321)
  t353 = extract<63:56>(v6369)
  t354 = extract<55:48>(v6369)
  t355 = extract<47:40>(v6369)
  t356 = extract<39:32>(v6369)
  t357 = extract<31:24>(v6369)
  t358 = extract<23:16>(v6369)
  t359 = extract<15:8>(v6369)
  t360 = extract<31:0>(v6438)
  t361 = extract<31:0>(v7121)
  t362 = (v7154 & 0x1fffffff)
  t363 = (v7131 & 0x1fffffff)
  t364 = extract<31:0>(v7182)
  t365 = (v7189 & 0x1fffffff)
  t366 = -(v7165)
  t367 = (v7209 & 0x1fffffff)
  t368 = -(extract<31:0>(v7252))
  t369 = (0x1fffffff & v7280)
  t370 = (v7289 - v7264)
  t371 = extract<63:56>(v7082)
  t372 = extract<55:48>(v7082)
  t373 = extract<47:40>(v7082)
  t374 = extract<39:32>(v7082)
  t375 = extract<31:24>(v7082)
  t376 = extract<23:16>(v7082)
  t377 = extract<15:8>(v7082)
  t378 = extract<63:56>(v7420)
  t379 = extract<55:48>(v7420)
  t380 = extract<47:40>(v7420)
  t381 = extract<39:32>(v7420)
  t382 = extract<31:24>(v7420)
  t383 = extract<23:16>(v7420)
  t384 = extract<15:8>(v7420)
  t385 = (v7212 + extract<31:0>(v7252))
  t386 = -(v7437)
  t387 = (v7446 & 0x1fffffff)
  t388 = (extract<7:0>(v7318) - ((((((~(v7246) & ~(v7250)) == 1) ? 0x1 : 0x0) & ((v7460 == 1) ? 0x1 : 0x0)) | (((~(v7377) & ~(v7381)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7318)))
  t389 = zext<?>(v7535)
  t390 = extract<63:56>(v7560)
  t391 = extract<55:48>(v7560)
  t392 = extract<47:40>(v7560)
  t393 = extract<39:32>(v7560)
  t394 = extract<31:24>(v7560)
  t395 = extract<23:16>(v7560)
  t396 = extract<15:8>(v7560)
  t397 = extract<63:56>(v7682)
  t398 = extract<55:48>(v7682)
  t399 = extract<47:40>(v7682)
  t400 = extract<39:32>(v7682)
  t401 = extract<31:24>(v7682)
  t402 = extract<23:16>(v7682)
  t403 = extract<15:8>(v7682)
  t404 = extract<63:56>(v7701)
  t405 = extract<55:48>(v7701)
  t406 = extract<47:40>(v7701)
  t407 = extract<39:32>(v7701)
  t408 = extract<31:24>(v7701)
  t409 = extract<23:16>(v7701)
  t410 = extract<15:8>(v7701)
  t411 = extract<63:56>(v7834)
  t412 = extract<55:48>(v7834)
  t413 = extract<47:40>(v7834)
  t414 = extract<39:32>(v7834)
  t415 = extract<31:24>(v7834)
  t416 = extract<23:16>(v7834)
  t417 = extract<15:8>(v7834)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429c8fef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14209e2ce: mov rbp, rsp
    rbp = v2770;

    // 0x14209e2d8: mov r13, r12
    r13 = v2673;

    // 0x14209e2db: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14209e2ea: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14209e304: mov r8, rdx
    r8 = v2826;

    // 0x14209e312: mov rdx, rcx
    rdx = v2794;

    // 0x14209e328: mov rdi, rdx
    rdi = v2845;

    // 0x14209e340: mov rdx, rax
    rdx = v2893;

    // 0x14209e36d: sub rcx, rdx
    rcx = v2949;

    // 0x14209e3e2: add rsi, rcx
    rsi = v2992;

    // 0x14209e3e5: mov r10, rsi
    r10 = v3090;

    // 0x14209e3ec: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14209e3fb: mov r8, rax
    r8 = v3111;

    // 0x14209e3fe: xor r8, rdi
    r8 = t1;

    // 0x14209e401: imul r8, rdi
    r8 = t2;

    // 0x14209e405: mov rsi, r8
    rsi = v3124;

    // 0x14209e408: shr rsi, 0x3c
    rsi = t3;

    // 0x14209e415: mov rdx, r8
    rdx = v3124;

    // 0x14209e41a: shr rdx, cl
    rdx = t4;

    // 0x14209e41d: mov ecx, esi
    rcx = t5;

    // 0x14209e41f: shr rdx, cl
    rdx = t6;

    // 0x14209e422: xor rdx, r8
    rdx = t7;

    // 0x14209e425: imul rdx, rdi
    rdx = t8;

    // 0x14209e433: mov r8, rax
    r8 = v3111;

    // 0x14209e436: xor r8, rdi
    r8 = t9;

    // 0x14209e439: imul r8, rdi
    r8 = t10;

    // 0x14209e43d: mov rsi, r8
    rsi = v3197;

    // 0x14209e440: shr rsi, 0x3c
    rsi = t11;

    // 0x14209e444: mov r9, r8
    r9 = v3197;

    // 0x14209e449: shr r9, cl
    r9 = t12;

    // 0x14209e44c: mov ecx, esi
    rcx = t13;

    // 0x14209e44e: shr r9, cl
    r9 = t14;

    // 0x14209e451: xor r9, r8
    r9 = t15;

    // 0x14209e454: imul r9, rdi
    r9 = t16;

    // 0x14209e458: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14209e467: xor rdx, r9
    rdx = t17;

    // 0x14209e476: xor rcx, rdx
    rcx = t18;

    // 0x14209e480: setne sil
    rsi = t19;

    // 0x14209e492: mov rdi, rax
    rdi = v3111;

    // 0x14209e499: xor rdi, rdx
    rdi = t20;

    // 0x14209e49c: imul rdi, rdx
    rdi = t21;

    // 0x14209e4a0: mov rsi, rdi
    rsi = v3332;

    // 0x14209e4a3: shr rsi, 0x3c
    rsi = t22;

    // 0x14209e4a7: mov r8, rdi
    r8 = v3332;

    // 0x14209e4af: shr r8, cl
    r8 = t23;

    // 0x14209e4b2: mov ecx, esi
    rcx = t24;

    // 0x14209e4b4: shr r8, cl
    r8 = t25;

    // 0x14209e4b7: xor r8, rdi
    r8 = t26;

    // 0x14209e4ba: imul r8, rdx
    r8 = t27;

    // 0x14209e4be: xor r8, r9
    r8 = t28;

    // 0x14209e4d5: xor rcx, r8
    rcx = t29;

    // 0x14209e4df: setne r12b
    r12 = t30;

    // 0x14209e4ed: mov rdi, rax
    rdi = v3111;

    // 0x14209e4f0: xor rdi, rdx
    rdi = t31;

    // 0x14209e4f3: imul rdi, rdx
    rdi = t32;

    // 0x14209e4f7: mov rsi, rdi
    rsi = v3439;

    // 0x14209e4fa: shr rsi, 0x3c
    rsi = t33;

    // 0x14209e4fe: mov r8, rdi
    r8 = v3439;

    // 0x14209e503: shr r8, cl
    r8 = t34;

    // 0x14209e506: mov ecx, esi
    rcx = t35;

    // 0x14209e508: shr r8, cl
    r8 = t36;

    // 0x14209e50b: xor r8, rdi
    r8 = t37;

    // 0x14209e50e: imul r8, rdx
    r8 = t38;

    // 0x14209e512: xor r8, r9
    r8 = t39;

    // 0x14209e526: sete al
    rax = t40;

    // 0x14209e530: setne dl
    rdx = t41;

    // 0x14209e537: mov rax, qword ptr [r13 + 0x158]
    rax = v2059;

    // 0x14209e54f: mov rdi, rax
    rdi = v3541;

    // 0x14209e552: xor rdi, rdx
    rdi = t42;

    // 0x14209e555: imul rdi, rdx
    rdi = t43;

    // 0x14209e559: mov rsi, rdi
    rsi = v3565;

    // 0x14209e55c: shr rsi, 0x3c
    rsi = t44;

    // 0x14209e569: mov r14, rdi
    r14 = v3565;

    // 0x14209e56e: shr r14, cl
    r14 = t45;

    // 0x14209e571: mov ecx, esi
    rcx = t46;

    // 0x14209e573: shr r14, cl
    r14 = t47;

    // 0x14209e576: xor r14, rdi
    r14 = t48;

    // 0x14209e579: imul r14, rdx
    r14 = t49;

    // 0x14209e587: mov rdi, rax
    rdi = v3541;

    // 0x14209e58a: xor rdi, rdx
    rdi = t50;

    // 0x14209e58d: imul rdi, rdx
    rdi = t51;

    // 0x14209e591: mov rsi, rdi
    rsi = v3638;

    // 0x14209e594: shr rsi, 0x3c
    rsi = t52;

    // 0x14209e598: mov r8, rdi
    r8 = v3638;

    // 0x14209e59d: shr r8, cl
    r8 = t53;

    // 0x14209e5a0: mov ecx, esi
    rcx = t54;

    // 0x14209e5a2: shr r8, cl
    r8 = t55;

    // 0x14209e5a5: xor r8, rdi
    r8 = t56;

    // 0x14209e5a8: imul r8, rdx
    r8 = t57;

    // 0x14209e5ac: xor r8, r14
    r8 = t58;

    // 0x14209e5b9: xor rdx, r8
    rdx = t59;

    // 0x14209e5c6: mov r8, rax
    r8 = v3541;

    // 0x14209e5c9: mov rdi, rax
    rdi = v3541;

    // 0x14209e5d3: xor r8, r9
    r8 = t60;

    // 0x14209e5d6: imul r8, r9
    r8 = t61;

    // 0x14209e5da: mov rsi, r8
    rsi = v3723;

    // 0x14209e5dd: shr rsi, 0x3c
    rsi = t62;

    // 0x14209e5e1: mov r10, r8
    r10 = v3723;

    // 0x14209e5eb: shr r10, cl
    r10 = t63;

    // 0x14209e5ee: mov ecx, esi
    rcx = t64;

    // 0x14209e5f0: shr r10, cl
    r10 = t65;

    // 0x14209e5f3: xor r10, r8
    r10 = t66;

    // 0x14209e5f6: imul r10, r9
    r10 = t67;

    // 0x14209e601: xor r10, r14
    r10 = t68;

    // 0x14209e60e: xor rcx, r10
    rcx = t69;

    // 0x14209e614: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2826;

    // 0x14209e61f: or rcx, rdx
    rcx = t70;

    // 0x14209e622: sete dl
    rdx = t71;

    // 0x14209e62f: xor rdi, r11
    rdi = t72;

    // 0x14209e632: imul rdi, r11
    rdi = t73;

    // 0x14209e636: mov rsi, rdi
    rsi = v3834;

    // 0x14209e639: shr rsi, 0x3c
    rsi = t74;

    // 0x14209e63d: mov r10, rdi
    r10 = v3834;

    // 0x14209e642: shr r10, cl
    r10 = t75;

    // 0x14209e645: mov ecx, esi
    rcx = t76;

    // 0x14209e647: shr r10, cl
    r10 = t77;

    // 0x14209e64a: xor r10, rdi
    r10 = t78;

    // 0x14209e64d: imul r10, r11
    r10 = t79;

    // 0x14209e651: and dl, bl
    rdx = t80;

    // 0x14209e653: xor r10, r14
    r10 = t81;

    // 0x14209e668: sete al
    rax = t82;

    // 0x14209e677: mov r14, qword ptr [r13 + 0xf0]
    r14 = v2406;

    // 0x14209e688: mov r8, r14
    r8 = v3927;

    // 0x14209e68b: xor r8, rsi
    r8 = v3929;

    // 0x14209e692: mov rdi, r8
    rdi = v3940;

    // 0x14209e6a0: mov rdx, r8
    rdx = v3940;

    // 0x14209e6be: mov r8, r14
    r8 = v3927;

    // 0x14209e6c1: xor r8, rsi
    r8 = v4001;

    // 0x14209e6c8: mov rdi, r8
    rdi = v4012;

    // 0x14209e6cf: mov r9, r8
    r9 = v4012;

    // 0x14209e6fd: mov r8, r14
    r8 = v3927;

    // 0x14209e700: xor r8, r11
    r8 = v4072;

    // 0x14209e707: mov rdi, r8
    rdi = v4083;

    // 0x14209e70e: mov r10, r8
    r10 = v4083;

    // 0x14209e72a: mov r11, r9
    r11 = v4052;

    // 0x14209e744: mov r9, qword ptr [rbp - 0x20]
    r9 = v2927;

    // 0x14209e75c: mov rdi, r14
    rdi = v3927;

    // 0x14209e75f: xor rdi, r8
    rdi = v4182;

    // 0x14209e766: mov rax, rdi
    rax = v4193;

    // 0x14209e76d: mov r10, rdi
    r10 = v4193;

    // 0x14209e7a9: mov rax, qword ptr [rbp - 0x38]
    rax = v3297;

    // 0x14209e7ad: or rax, qword ptr [rbp - 0x40]
    rax = t83;

    // 0x14209e7b1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3528;

    // 0x14209e7b5: or rdx, rax
    rdx = t84;

    // 0x14209e7b8: or r12, rdx
    r12 = t85;

    // 0x14209e7cd: or rdx, rax
    rdx = v4323;

    // 0x14209e7d0: or rdx, rcx
    rdx = v4267;

    // 0x14209e7d7: or r12, qword ptr [rbp - 0xb0]
    r12 = v4303;

    // 0x14209e7de: or r12, rdx
    r12 = v4361;

    // 0x14209e7eb: imul rax, r12
    rax = t86;

    // 0x14209e7f9: add rcx, rax
    rcx = t87;

    // 0x14209e80a: imul rax, r12
    rax = t88;

    // 0x14209e818: add rcx, rax
    rcx = t89;

    // 0x14209e82c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2845;

    // 0x14209e857: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2893;

    // 0x14209e85b: add rdx, rsi
    rdx = v4475;

    // 0x14209e865: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2826;

    // 0x14209e86d: add rsi, rcx
    rsi = v4475;

    // 0x14209e877: sub rax, rcx
    rax = v4467;

    // 0x14209e898: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3090;

    // 0x14209e8c0: sub rax, r10
    rax = v4590;

    // 0x14209e8d0: add r10, qword ptr [rbp - 0x50]
    r10 = v3244;

    // 0x14209e8d4: mov rdi, r9
    rdi = v4164;

    // 0x14209e8db: add r10, rcx
    r10 = v4620;

    // 0x14209e8e7: mov rbx, r14
    rbx = v3927;

    // 0x14209e8f9: mov r10, r11
    r10 = v4666;

    // 0x14209e90b: add r10, rcx
    r10 = v4679;

    // 0x14209e90e: mov rdx, rbx
    rdx = v4655;

    // 0x14209e926: mov rsi, r15
    rsi = v4729;

    // 0x14209e92d: add rsi, r10
    rsi = v4694;

    // 0x14209e94a: mov r12, rsi
    r12 = v4742;

    // 0x14209e950: add r12, r12
    r12 = v4770;

    // 0x14209e953: add rsi, rax
    rsi = v4766;

    // 0x14209e956: mov r9, rsi
    r9 = v4785;

    // 0x14209e959: sub rsi, r12
    rsi = v4785;

    // 0x14209e95c: mov rax, qword ptr [rbp - 0x38]
    rax = v4383;

    // 0x14209e960: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x14209e967: imul rax, qword ptr [rcx + 0x48]
    rax = t90;

    // 0x14209e980: mov rax, qword ptr [rbp - 0x40]
    rax = v4410;

    // 0x14209e984: imul rax, qword ptr [rcx + 0x100]
    rax = t91;

    // 0x14209e9a2: mov rax, rbx
    rax = v4655;

    // 0x14209e9a9: mov rcx, rax
    rcx = v4889;

    // 0x14209e9c5: mov rdi, r8
    rdi = v4759;

    // 0x14209e9c8: mov r13, r8
    r13 = v4759;

    // 0x14209ea0a: add rdx, rcx
    rdx = v4970;

    // 0x14209ea0d: add rdx, r15
    rdx = v4931;

    // 0x14209ea10: add rbx, r11
    rbx = v4938;

    // 0x14209ea13: add rbx, r8
    rbx = v4964;

    // 0x14209ea16: add rbx, rdx
    rbx = v4988;

    // 0x14209ea26: mov rax, r13
    rax = v4922;

    // 0x14209ea69: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4655;

    // 0x14209ea70: mov r9, rcx
    r9 = v5156;

    // 0x14209ea76: mov r14, rcx
    r14 = v5156;

    // 0x14209ea79: mov r13, rcx
    r13 = v5156;

    // 0x14209ea8a: mov r10, rsi
    r10 = v5185;

    // 0x14209ea98: add r10, rcx
    r10 = v5198;

    // 0x14209eaa2: mov r15, r11
    r15 = v5210;

    // 0x14209eaa9: add r15, r10
    r15 = v5202;

    // 0x14209eaca: mov rdi, r15
    rdi = v5223;

    // 0x14209ead0: mov rax, r15
    rax = v5223;

    // 0x14209ead3: add r15, rdx
    r15 = v5258;

    // 0x14209ead6: add rdi, rdi
    rdi = v5262;

    // 0x14209ead9: mov rdx, r15
    rdx = v5271;

    // 0x14209eadc: sub r15, rdi
    r15 = v5271;

    // 0x14209eb0a: add r8, rdi
    r8 = v5337;

    // 0x14209eb11: add rsi, r8
    rsi = v5345;

    // 0x14209eb18: mov rdi, r13
    rdi = v5169;

    // 0x14209eb26: add rdi, r11
    rdi = v5368;

    // 0x14209eb29: add rdi, rsi
    rdi = v5360;

    // 0x14209eb2c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5240;

    // 0x14209eb30: mov r8, rsi
    r8 = v5404;

    // 0x14209eb47: mov rcx, rsi
    rcx = v5404;

    // 0x14209eb68: mov rax, qword ptr [rbp - 0xa8]
    rax = v2792;

    // 0x14209eb6f: mov rdx, qword ptr [rax]
    rdx = v2710;

    // 0x14209eb76: mov r10, qword ptr [rax + 8]
    r10 = v2048;

    // 0x14209eb7a: mov rdx, qword ptr [rax + 0x30]
    rdx = v2050;

    // 0x14209eb85: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x14209eb90: mov rdx, qword ptr [rax + 0xf8]
    rdx = v2053;

    // 0x14209eb9e: mov rdx, qword ptr [rax + 0x150]
    rdx = v2403;

    // 0x14209ebac: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x14209ebba: mov rax, qword ptr [rbp - 0x98]
    rax = v2975;

    // 0x14209ebc1: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4479;

    // 0x14209ebd3: mov rax, qword ptr [rbp - 0x88]
    rax = v4504;

    // 0x14209ebda: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4855;

    // 0x14209ec04: mov rax, r8
    rax = v5651;

    // 0x14209ec07: mov r8, qword ptr [rbp - 0x58]
    r8 = v5136;

    // 0x14209ec24: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2807;

    // 0x14209ec2b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2794;

    // 0x14209ec38: sub rcx, rax
    rcx = v5717;

    // 0x14209ec5d: sub rcx, rax
    rcx = v5756;

    // 0x14209ec60: add rax, r8
    rax = v5671;

    // 0x14209ec63: add rax, rsi
    rax = v5772;

    // 0x14209ec66: sub rcx, rsi
    rcx = v5764;

    // 0x14209ec7b: add rdx, rax
    rdx = v5780;

    // 0x14209ec88: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4634;

    // 0x14209ec9a: mov r12, r13
    r12 = v5169;

    // 0x14209ec9d: mov rdx, r13
    rdx = v5169;

    // 0x14209eca0: xor rdx, rax
    rdx = v5833;

    // 0x14209eca7: mov r8, rdx
    r8 = v5846;

    // 0x14209ecb6: mov r15, rdx
    r15 = v5846;

    // 0x14209ecd5: mov rdx, r13
    rdx = v5169;

    // 0x14209ecd8: xor rdx, rax
    rdx = v5905;

    // 0x14209ecdf: mov r8, rdx
    r8 = v5916;

    // 0x14209ece6: mov rsi, rdx
    rsi = v5916;

    // 0x14209ecf7: mov r14, rsi
    r14 = v5949;

    // 0x14209ed04: mov r11, r13
    r11 = v5169;

    // 0x14209ed07: xor r11, rsi
    r11 = v5958;

    // 0x14209ed0e: mov r8, r11
    r8 = v5969;

    // 0x14209ed15: mov rdx, r11
    rdx = v5969;

    // 0x14209ed3b: mov rsi, r13
    rsi = v5169;

    // 0x14209ed3e: xor rsi, rax
    rsi = v6024;

    // 0x14209ed45: mov r8, rsi
    r8 = v6035;

    // 0x14209ed4c: mov r11, rsi
    r11 = v6035;

    // 0x14209eda4: mov r11, r13
    r11 = v5169;

    // 0x14209eda7: xor r11, rsi
    r11 = v6148;

    // 0x14209edae: mov r8, r11
    r8 = v6159;

    // 0x14209edb5: mov r14, r11
    r14 = v6159;

    // 0x14209ede8: mov r15, rcx
    r15 = v6224;

    // 0x14209edef: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2807;

    // 0x14209edf3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3046;

    // 0x14209ee07: sub rsi, rax
    rsi = v6270;

    // 0x14209ee0e: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3408;

    // 0x14209ee15: or rcx, qword ptr [rbp - 0xa0]
    rcx = t92;

    // 0x14209ee1c: sete cl
    rcx = t93;

    // 0x14209ee2e: mov r11, qword ptr [rbp - 0x70]
    r11 = v3111;

    // 0x14209ee32: xor r11, r8
    r11 = t94;

    // 0x14209ee35: imul r11, r8
    r11 = t95;

    // 0x14209ee39: mov rdi, r11
    rdi = v6315;

    // 0x14209ee3c: shr rdi, 0x3c
    rdi = t96;

    // 0x14209ee40: mov r14, r11
    r14 = v6315;

    // 0x14209ee43: mov cl, byte ptr [rbp - 3]
    rcx = t97;

    // 0x14209ee46: shr r14, cl
    r14 = t98;

    // 0x14209ee49: mov ecx, edi
    rcx = t99;

    // 0x14209ee4b: shr r14, cl
    r14 = t100;

    // 0x14209ee4e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3515;

    // 0x14209ee57: xor r14, r11
    r14 = t101;

    // 0x14209ee5a: imul r14, r8
    r14 = t102;

    // 0x14209ee5e: xor r14, qword ptr [rbp - 0x130]
    r14 = t103;

    // 0x14209ee69: add rsi, rax
    rsi = v6231;

    // 0x14209ee6c: mov rcx, r14
    rcx = v6369;

    // 0x14209ee6f: sub rcx, rsi
    rcx = v6395;

    // 0x14209ee7c: add rax, rcx
    rax = t104;

    // 0x14209ee83: mov r14, rdi
    r14 = v6351;

    // 0x14209ee90: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3541;

    // 0x14209ee97: xor rcx, rdi
    rcx = t105;

    // 0x14209ee9a: imul rcx, rdi
    rcx = t106;

    // 0x14209ee9e: mov rdx, rcx
    rdx = v6432;

    // 0x14209eea1: shr rdx, 0x3c
    rdx = t107;

    // 0x14209eea5: mov r8, rcx
    r8 = v6432;

    // 0x14209eea8: mov r11, rcx
    r11 = v6432;

    // 0x14209eeab: mov cl, byte ptr [rbp - 2]
    rcx = t108;

    // 0x14209eeae: shr r8, cl
    r8 = t109;

    // 0x14209eeb1: mov ecx, edx
    rcx = t110;

    // 0x14209eeb3: shr r8, cl
    r8 = t111;

    // 0x14209eeb6: add rax, rsi
    rax = v6387;

    // 0x14209eeb9: xor r8, r11
    r8 = t112;

    // 0x14209eebc: imul r8, rdi
    r8 = t113;

    // 0x14209eec0: xor r8, qword ptr [rbp - 0x118]
    r8 = t114;

    // 0x14209eed1: sub rsi, rax
    rsi = v6494;

    // 0x14209eed4: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4310;

    // 0x14209eedf: sub r8, rax
    r8 = v6487;

    // 0x14209eee2: sub r8, rsi
    r8 = v6510;

    // 0x14209eeef: mov r11, r12
    r11 = v5835;

    // 0x14209eef2: xor r11, rdi
    r11 = v6526;

    // 0x14209eef9: mov rdx, r11
    rdx = v6537;

    // 0x14209ef00: mov r12, r11
    r12 = v6537;

    // 0x14209ef03: mov cl, byte ptr [rbp - 1]
    rcx = t115;

    // 0x14209ef0b: shr r12, cl
    r12 = v6554;

    // 0x14209ef18: add rcx, r8
    rcx = t116;

    // 0x14209ef30: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3909;

    // 0x14209ef3f: add rdx, rax
    rdx = v6468;

    // 0x14209ef42: mov rdi, r12
    rdi = v6591;

    // 0x14209ef45: sub rdi, rax
    rdi = v6625;

    // 0x14209ef48: sub rdi, rsi
    rdi = v6627;

    // 0x14209ef4b: sub rdi, rcx
    rdi = v6635;

    // 0x14209ef58: sub rax, rdx
    rax = v6651;

    // 0x14209ef5b: mov r8, qword ptr [rbp - 0x60]
    r8 = v4323;

    // 0x14209ef63: sub rdi, rax
    rdi = v6643;

    // 0x14209ef73: add rdx, qword ptr [rbp - 0x10]
    rdx = v5506;

    // 0x14209ef77: add rdx, rax
    rdx = v6685;

    // 0x14209ef87: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4267;

    // 0x14209ef92: add rax, rcx
    rax = v6703;

    // 0x14209ef9d: add rbx, qword ptr [rbp - 0xf8]
    rbx = v4922;

    // 0x14209efa4: sub r10, rbx
    r10 = v5519;

    // 0x14209efab: add r10, rbx
    r10 = v6743;

    // 0x14209efb2: add r9, qword ptr [rbp - 0x48]
    r9 = v5240;

    // 0x14209efc4: sub r9, r10
    r9 = v6778;

    // 0x14209efcc: sub rax, r10
    rax = v6788;

    // 0x14209efcf: sub rax, r9
    rax = v6804;

    // 0x14209efd6: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2807;

    // 0x14209efe2: mov r15, qword ptr [rbp - 0xe0]
    r15 = v5590;

    // 0x14209efe9: mov rdx, r15
    rdx = v6843;

    // 0x14209efef: mov rsi, r11
    rsi = v6609;

    // 0x14209eff2: mov rcx, r11
    rcx = v6609;

    // 0x14209eff5: or rcx, r13
    rcx = v6504;

    // 0x14209eff8: sub rdx, r10
    rdx = v6847;

    // 0x14209effb: sub rdx, r9
    rdx = v6865;

    // 0x14209effe: sub rdx, rax
    rdx = v6873;

    // 0x14209f005: mov rcx, rbx
    rcx = v6824;

    // 0x14209f00e: mov rbx, r15
    rbx = v6843;

    // 0x14209f011: mov r11, r15
    r11 = v6843;

    // 0x14209f017: sub rbx, r10
    rbx = v6914;

    // 0x14209f01e: sub rbx, r9
    rbx = v6921;

    // 0x14209f021: add rcx, rax
    rcx = v6820;

    // 0x14209f024: sub rbx, rax
    rbx = v6931;

    // 0x14209f027: add rcx, rdx
    rcx = v6889;

    // 0x14209f02a: sub rbx, rdx
    rbx = v6947;

    // 0x14209f02d: or rdi, r8
    rdi = v6661;

    // 0x14209f038: add rbx, rcx
    rbx = v6955;

    // 0x14209f042: mov rax, r14
    rax = v6419;

    // 0x14209f045: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5521;

    // 0x14209f05e: add rcx, rdi
    rcx = v7014;

    // 0x14209f061: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3111;

    // 0x14209f065: sub rdx, rdi
    rdx = t117;

    // 0x14209f076: add r10, rdx
    r10 = v7036;

    // 0x14209f079: mov rax, qword ptr [rbp - 0x30]
    rax = v4343;

    // 0x14209f07d: or rax, rsi
    rax = v6854;

    // 0x14209f088: add r10, rcx
    r10 = v7026;

    // 0x14209f08b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5534;

    // 0x14209f0b6: mov r15, qword ptr [rbp - 0xf0]
    r15 = v5560;

    // 0x14209f0bd: or eax, r15d
    rax = t118;

    // 0x14209f0c0: lea esi, [r11 + r15]
    rsi = t119;

    // 0x14209f0c4: mov edx, esi
    rdx = t119;

    // 0x14209f0c8: add r12, rcx
    r12 = v7090;

    // 0x14209f0d0: mov eax, r15d
    rax = t120;

    // 0x14209f0d3: and eax, ecx
    rax = t121;

    // 0x14209f0d5: and edx, ecx
    rdx = t122;

    // 0x14209f0d9: mov r9, r15
    r9 = v7121;

    // 0x14209f0dc: shr r9, 0x1d
    r9 = t123;

    // 0x14209f0e0: mov r8d, r9d
    r8 = t124;

    // 0x14209f0e3: and r8d, ecx
    r8 = t125;

    // 0x14209f0e6: mov r14, r11
    r14 = v6912;

    // 0x14209f0ed: lea edi, [r14 + r9]
    rdi = t126;

    // 0x14209f0f1: or r9d, r14d
    r9 = t127;

    // 0x14209f101: seta al
    rax = t128;

    // 0x14209f104: add edi, r13d
    rdi = t126;

    // 0x14209f107: mov edx, edi
    rdx = t126;

    // 0x14209f109: and edx, ecx
    rdx = t129;

    // 0x14209f10e: sub edi, eax
    rdi = t130;

    // 0x14209f110: and ecx, edi
    rcx = t131;

    // 0x14209f112: shl rdi, 0x1d
    rdi = t132;

    // 0x14209f116: or rsi, rdi
    rsi = v7297;

    // 0x14209f11d: shr r15, 0x3a
    r15 = t133;

    // 0x14209f124: or dil, r15b
    rdi = t134;

    // 0x14209f12a: seta r8b
    r8 = t135;

    // 0x14209f144: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x14209f14b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6717;

    // 0x14209f15a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4807;

    // 0x14209f162: mov rbx, rdx
    rbx = v7383;

    // 0x14209f165: seta cl
    rcx = t136;

    // 0x14209f168: add r9d, eax
    r9 = t137;

    // 0x14209f16b: neg r9d
    r9 = t138;

    // 0x14209f175: sete dl
    rdx = t139;

    // 0x14209f178: add r11b, r15b
    r11 = t134;

    // 0x14209f17b: add r11b, r13b
    r11 = t134;

    // 0x14209f17e: and al, dl
    rax = t140;

    // 0x14209f180: or al, cl
    rax = t141;

    // 0x14209f182: add al, dil
    rax = t142;

    // 0x14209f185: sub r11b, al
    r11 = t143;

    // 0x14209f192: and rax, rsi
    rax = t144;

    // 0x14209f195: sub rax, qword ptr [rbp - 0x50]
    rax = t145;

    // 0x14209f199: add rax, qword ptr [rbp - 0x70]
    rax = v7519;

    // 0x14209f19d: movzx ecx, r11b
    rcx = t146;

    // 0x14209f1a1: shl rcx, 0x3a
    rcx = t147;

    // 0x14209f1a5: add rax, rcx
    rax = t148;

    // 0x14209f1a8: mov r15, qword ptr [rbp - 0x30]
    r15 = v7060;

    // 0x14209f1b0: add rax, r12
    rax = v7144;

    // 0x14209f1ba: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5673;

    // 0x14209f1c1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6252;

    // 0x14209f1c9: add rsi, qword ptr [rbp - 0x58]
    rsi = v5136;

    // 0x14209f1e2: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6419;

    // 0x14209f1ed: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4655;

    // 0x14209f1f4: mov rcx, rdx
    rcx = v7615;

    // 0x14209f1fa: add rsi, rax
    rsi = v7587;

    // 0x14209f1fd: sub rcx, rax
    rcx = v7619;

    // 0x14209f204: add rcx, rsi
    rcx = v7627;

    // 0x14209f20e: mov rax, rdx
    rax = v7615;

    // 0x14209f211: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5547;

    // 0x14209f218: sub rax, rcx
    rax = t149;

    // 0x14209f220: add rax, rcx
    rax = v7668;

    // 0x14209f22a: mov rax, qword ptr [rbp - 0x40]
    rax = v4840;

    // 0x14209f235: mov r11, qword ptr [rbp - 0x80]
    r11 = v6104;

    // 0x14209f239: mov rax, qword ptr [rbp - 0x68]
    rax = v6369;

    // 0x14209f23d: sub rax, r11
    rax = t150;

    // 0x14209f24a: add rsi, rax
    rsi = t151;

    // 0x14209f257: mov r14, qword ptr [rbp - 0x78]
    r14 = v6224;

    // 0x14209f269: add rax, rcx
    rax = v7744;

    // 0x14209f270: mov rdi, r8
    rdi = v7609;

    // 0x14209f277: sub rcx, rax
    rcx = v7740;

    // 0x14209f284: add rdx, rcx
    rdx = v7772;

    // 0x14209f28b: mov r9, qword ptr [rbp - 0x110]
    r9 = v5573;

    // 0x14209f2a4: add r8, r9
    r8 = v7786;

    // 0x14209f2a7: mov r10, qword ptr [rbp - 0x98]
    r10 = v5607;

    // 0x14209f2ae: sub r10, r9
    r10 = t152;

    // 0x14209f2bf: add r9, r10
    r9 = v7808;

    // 0x14209f2c6: add r9, r8
    r9 = v7798;

    // 0x14209f2d0: mov r8, qword ptr [rbp - 0x10]
    r8 = v5506;

    // 0x14209f2d4: mov rdi, r11
    rdi = v7714;

    // 0x14209f2da: add rdi, rsi
    rdi = v7857;

    // 0x14209f2ea: mov r9, rdi
    r9 = v7865;

    // 0x14209f2fa: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4267;

    // 0x14209f305: add rdi, rsi
    rdi = v7887;

    // 0x14209f338: sub rcx, rdx
    rcx = v7764;

    // 0x14209f345: add rdi, rcx
    rdi = v7963;

    // 0x14209f350: sub rcx, rdi
    rcx = v7955;

    // 0x14209f35d: add r8, rcx
    r8 = v7985;

    // 0x14209f368: sub rcx, r8
    rcx = v7977;

    // 0x14209f375: add r9, rcx
    r9 = v8007;

    // 0x14209f37d: sub rcx, r9
    rcx = v7999;

    // 0x14209f38a: add r10, rcx
    r10 = v8029;

    // 0x14209f391: add rsi, qword ptr [rbp - 0xd8]
    rsi = v2794;

    // 0x14209f398: add rsi, rax
    rsi = v8043;

    // 0x14209f39b: add rsi, rdx
    rsi = v8051;

    // 0x14209f39e: add rsi, rdi
    rsi = v8059;

    // 0x14209f3a1: add rsi, r8
    rsi = v8067;

    // 0x14209f3a4: add rsi, r9
    rsi = v8075;

    // 0x14209f3a7: add rsi, r10
    rsi = v8083;

    // 0x14209f3bb: mov r12, rbx
    r12 = v7433;

    // 0x14209f3c5: pop rbp
    rbp = v2057;

    // 0x14049af20: mov rsp, r12
    rsp = v8117;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6993;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7082;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7420;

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
    r9 = v7560;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7647;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7682;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7701;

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
    rdx = v7834;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049af30: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t153;
    *(uint8_t*)0x7fff001fee4e = t154;
    *(uint8_t*)0x7fff001fee4d = t155;
    *(uint8_t*)0x7fff001fee4c = t156;
    *(uint8_t*)0x7fff001fee4b = t157;
    *(uint8_t*)0x7fff001fee4a = t158;
    *(uint8_t*)0x7fff001fee49 = t159;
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
    *(uint8_t*)0x7fff001fee77 = t160;
    *(uint8_t*)0x7fff001fee76 = t161;
    *(uint8_t*)0x7fff001fee75 = t162;
    *(uint8_t*)0x7fff001fee74 = t163;
    *(uint8_t*)0x7fff001fee73 = t164;
    *(uint8_t*)0x7fff001fee72 = t165;
    *(uint8_t*)0x7fff001fee71 = t166;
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
    *(uint8_t*)0x7fff001fee97 = t167;
    *(uint8_t*)0x7fff001fee96 = t168;
    *(uint8_t*)0x7fff001fee95 = t169;
    *(uint8_t*)0x7fff001fee94 = t170;
    *(uint8_t*)0x7fff001fee93 = t171;
    *(uint8_t*)0x7fff001fee92 = t172;
    *(uint8_t*)0x7fff001fee91 = t173;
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
    *(uint8_t*)0x7fff001feecf = t174;
    *(uint8_t*)0x7fff001feece = t175;
    *(uint8_t*)0x7fff001feecd = t176;
    *(uint8_t*)0x7fff001feecc = t177;
    *(uint8_t*)0x7fff001feecb = t178;
    *(uint8_t*)0x7fff001feeca = t179;
    *(uint8_t*)0x7fff001feec9 = t180;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t181;
    *(uint8_t*)0x7fff001fee26 = t182;
    *(uint8_t*)0x7fff001fee25 = t183;
    *(uint8_t*)0x7fff001fee24 = t184;
    *(uint8_t*)0x7fff001fee23 = t185;
    *(uint8_t*)0x7fff001fee22 = t186;
    *(uint8_t*)0x7fff001fee21 = t187;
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
    *(uint8_t*)0x7fff001fef2f = t188;
    *(uint8_t*)0x7fff001fef2e = t189;
    *(uint8_t*)0x7fff001fef2d = t190;
    *(uint8_t*)0x7fff001fef2c = t191;
    *(uint8_t*)0x7fff001fef2b = t192;
    *(uint8_t*)0x7fff001fef2a = t193;
    *(uint8_t*)0x7fff001fef29 = t194;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t195;
    *(uint8_t*)0x7fff001fef3e = t196;
    *(uint8_t*)0x7fff001fef3d = t197;
    *(uint8_t*)0x7fff001fef3c = t198;
    *(uint8_t*)0x7fff001fef3b = t199;
    *(uint8_t*)0x7fff001fef3a = t200;
    *(uint8_t*)0x7fff001fef39 = t201;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t202;
    *(uint8_t*)0x7fff001fef46 = t203;
    *(uint8_t*)0x7fff001fef45 = t204;
    *(uint8_t*)0x7fff001fef44 = t205;
    *(uint8_t*)0x7fff001fef43 = t206;
    *(uint8_t*)0x7fff001fef42 = t207;
    *(uint8_t*)0x7fff001fef41 = t208;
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
    *(uint8_t*)0x7fff001fef67 = t209;
    *(uint8_t*)0x7fff001fef66 = t210;
    *(uint8_t*)0x7fff001fef65 = t211;
    *(uint8_t*)0x7fff001fef64 = t212;
    *(uint8_t*)0x7fff001fef63 = t213;
    *(uint8_t*)0x7fff001fef62 = t214;
    *(uint8_t*)0x7fff001fef61 = t215;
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
    *(uint8_t*)0x7fff001fef97 = t216;
    *(uint8_t*)0x7fff001fef96 = t217;
    *(uint8_t*)0x7fff001fef95 = t218;
    *(uint8_t*)0x7fff001fef94 = t219;
    *(uint8_t*)0x7fff001fef93 = t220;
    *(uint8_t*)0x7fff001fef92 = t221;
    *(uint8_t*)0x7fff001fef91 = t222;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t223;
    *(uint8_t*)0x7fff001fef9e = t224;
    *(uint8_t*)0x7fff001fef9d = t225;
    *(uint8_t*)0x7fff001fef9c = t226;
    *(uint8_t*)0x7fff001fef9b = t227;
    *(uint8_t*)0x7fff001fef9a = t228;
    *(uint8_t*)0x7fff001fef99 = t229;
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
    *(uint8_t*)0x7fff001fefb7 = t230;
    *(uint8_t*)0x7fff001fefb6 = t231;
    *(uint8_t*)0x7fff001fefb5 = t232;
    *(uint8_t*)0x7fff001fefb4 = t233;
    *(uint8_t*)0x7fff001fefb3 = t234;
    *(uint8_t*)0x7fff001fefb2 = t235;
    *(uint8_t*)0x7fff001fefb1 = t236;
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

    // 0x1403c3c19: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429c9000: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429c9011: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14209e2cd: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14209e2e3: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x14209e2fe: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd35d409330b0342e;

    // 0x14209e307: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2826;

    // 0x14209e32b: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2845;

    // 0x14209e343: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2893;

    // 0x14209e353: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc50cef652a012df0;

    // 0x14209e359: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2927;

    // 0x14209e381: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v2975;

    // 0x14209e3a1: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe02606412806456b;

    // 0x14209e3a7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3016;

    // 0x14209e3b7: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe02606412806456c;

    // 0x14209e3bd: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3046;

    // 0x14209e3e8: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3090;

    // 0x14209e41d: mov ecx, esi
    *(bytes<0>*)<sym> = t237;

    // 0x14209e44c: mov ecx, esi
    *(bytes<0>*)<sym> = t238;

    // 0x14209e463: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3244;

    // 0x14209e479: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t239;
    *(uint8_t*)0x7fff001fed96 = t240;
    *(uint8_t*)0x7fff001fed95 = t241;
    *(uint8_t*)0x7fff001fed94 = t242;
    *(uint8_t*)0x7fff001fed93 = t243;
    *(uint8_t*)0x7fff001fed92 = t244;
    *(uint8_t*)0x7fff001fed91 = t245;
    *(uint64_t*)0x7fff001fed90 = v3279;

    // 0x14209e484: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3297;

    // 0x14209e495: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t246;
    *(uint8_t*)0x7fff001fedc6 = t247;
    *(uint8_t*)0x7fff001fedc5 = t248;
    *(uint8_t*)0x7fff001fedc4 = t249;
    *(uint8_t*)0x7fff001fedc3 = t250;
    *(uint8_t*)0x7fff001fedc2 = t251;
    *(uint8_t*)0x7fff001fedc1 = t252;
    *(uint64_t*)0x7fff001fedc0 = v3111;

    // 0x14209e4aa: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x14;

    // 0x14209e4b2: mov ecx, esi
    *(bytes<0>*)<sym> = t253;

    // 0x14209e4c1: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t254;
    *(uint8_t*)0x7fff001fed06 = t255;
    *(uint8_t*)0x7fff001fed05 = t256;
    *(uint8_t*)0x7fff001fed04 = t257;
    *(uint8_t*)0x7fff001fed03 = t258;
    *(uint8_t*)0x7fff001fed02 = t259;
    *(uint8_t*)0x7fff001fed01 = t260;
    *(uint64_t*)0x7fff001fed00 = v3238;

    // 0x14209e4d8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t261;
    *(uint8_t*)0x7fff001fed0e = t262;
    *(uint8_t*)0x7fff001fed0d = t263;
    *(uint8_t*)0x7fff001fed0c = t264;
    *(uint8_t*)0x7fff001fed0b = t265;
    *(uint8_t*)0x7fff001fed0a = t266;
    *(uint8_t*)0x7fff001fed09 = t267;
    *(uint64_t*)0x7fff001fed08 = v3408;

    // 0x14209e506: mov ecx, esi
    *(bytes<0>*)<sym> = t268;

    // 0x14209e523: cmp r8, rcx
    *(bytes<0>*)<sym> = t269;

    // 0x14209e529: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3515;

    // 0x14209e533: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3528;

    // 0x14209e53e: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x14209e571: mov ecx, esi
    *(bytes<0>*)<sym> = t270;

    // 0x14209e5a0: mov ecx, esi
    *(bytes<0>*)<sym> = t271;

    // 0x14209e5cc: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t272;
    *(uint8_t*)0x7fff001fed16 = t273;
    *(uint8_t*)0x7fff001fed15 = t274;
    *(uint8_t*)0x7fff001fed14 = t275;
    *(uint8_t*)0x7fff001fed13 = t276;
    *(uint8_t*)0x7fff001fed12 = t277;
    *(uint8_t*)0x7fff001fed11 = t278;
    *(uint64_t*)0x7fff001fed10 = v3541;

    // 0x14209e5e6: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0xaa;

    // 0x14209e5ee: mov ecx, esi
    *(bytes<0>*)<sym> = t279;

    // 0x14209e5fa: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t280;
    *(uint8_t*)0x7fff001fed1e = t281;
    *(uint8_t*)0x7fff001fed1d = t282;
    *(uint8_t*)0x7fff001fed1c = t283;
    *(uint8_t*)0x7fff001fed1b = t284;
    *(uint8_t*)0x7fff001fed1a = t285;
    *(uint8_t*)0x7fff001fed19 = t286;
    *(uint64_t*)0x7fff001fed18 = v3623;

    // 0x14209e645: mov ecx, esi
    *(bytes<0>*)<sym> = t287;

    // 0x14209e660: cmp r10, rcx
    *(bytes<0>*)<sym> = t288;

    // 0x14209e670: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3909;

    // 0x14209e715: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xc8;

    // 0x14209e72d: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x15;
    *(uint8_t*)0x7fff001fed2e = 0xb8;
    *(uint8_t*)0x7fff001fed2d = 0xcf;
    *(uint8_t*)0x7fff001fed2c = 0x30;
    *(uint8_t*)0x7fff001fed2b = 0x90;
    *(uint8_t*)0x7fff001fed2a = 0xf0;
    *(uint8_t*)0x7fff001fed29 = 0x8a;
    *(uint64_t*)0x7fff001fed28 = v4052;

    // 0x14209e791: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7a5b0229ff39732;

    // 0x14209e7a2: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4267;

    // 0x14209e7bf: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4310;

    // 0x14209e7c9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4323;

    // 0x14209e7d3: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4343;

    // 0x14209e7fc: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t289;
    *(uint8_t*)0x7fff001fedfe = t290;
    *(uint8_t*)0x7fff001fedfd = t291;
    *(uint8_t*)0x7fff001fedfc = t292;
    *(uint8_t*)0x7fff001fedfb = t293;
    *(uint8_t*)0x7fff001fedfa = t294;
    *(uint8_t*)0x7fff001fedf9 = t295;
    *(uint64_t*)0x7fff001fedf8 = v4383;

    // 0x14209e81b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t296;
    *(uint8_t*)0x7fff001fedf6 = t297;
    *(uint8_t*)0x7fff001fedf5 = t298;
    *(uint8_t*)0x7fff001fedf4 = t299;
    *(uint8_t*)0x7fff001fedf3 = t300;
    *(uint8_t*)0x7fff001fedf2 = t301;
    *(uint8_t*)0x7fff001fedf1 = t302;
    *(uint64_t*)0x7fff001fedf0 = v4410;

    // 0x14209e85e: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4479;

    // 0x14209e870: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4504;

    // 0x14209e891: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x14209e8de: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4634;

    // 0x14209e907: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4679;

    // 0x14209e911: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4655;

    // 0x14209e96c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t303;
    *(uint8_t*)0x7fff001fedfe = t304;
    *(uint8_t*)0x7fff001fedfd = t305;
    *(uint8_t*)0x7fff001fedfc = t306;
    *(uint8_t*)0x7fff001fedfb = t307;
    *(uint8_t*)0x7fff001fedfa = t308;
    *(uint8_t*)0x7fff001fedf9 = t309;
    *(uint64_t*)0x7fff001fedf8 = v4807;

    // 0x14209e98c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t310;
    *(uint8_t*)0x7fff001fedf6 = t311;
    *(uint8_t*)0x7fff001fedf5 = t312;
    *(uint8_t*)0x7fff001fedf4 = t313;
    *(uint8_t*)0x7fff001fedf3 = t314;
    *(uint8_t*)0x7fff001fedf2 = t315;
    *(uint8_t*)0x7fff001fedf1 = t316;
    *(uint64_t*)0x7fff001fedf0 = v4840;

    // 0x14209e994: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v4855;

    // 0x14209e99b: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209e9d9: cmp qword ptr [rbp - 0x10], r10
    *(bytes<0>*)<sym> = v4679;

    // 0x14209ea19: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4922;

    // 0x14209ea20: cmp r13, r10
    *(bytes<0>*)<sym> = v4922;

    // 0x14209ea4c: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209ea60: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xeb;
    *(uint8_t*)0x7fff001fedde = 0x4b;
    *(uint8_t*)0x7fff001feddd = 0x40;
    *(uint8_t*)0x7fff001feddc = 0x64;
    *(uint8_t*)0x7fff001feddb = 0x2f;
    *(uint8_t*)0x7fff001fedda = 0x32;
    *(uint8_t*)0x7fff001fedd9 = 0x5f;
    *(uint64_t*)0x7fff001fedd8 = v5136;

    // 0x14209eabc: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5240;

    // 0x14209eaf5: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209eb3a: cmp rcx, r10
    *(bytes<0>*)<sym> = v5198;

    // 0x14209eb41: cmp rsi, r10
    *(bytes<0>*)<sym> = v5404;

    // 0x14209eb65: cmp rdx, rax
    *(bytes<0>*)<sym> = v5306;

    // 0x14209eb72: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x70;
    *(uint8_t*)0x7fff001fee26 = 0xde;
    *(uint8_t*)0x7fff001fee25 = 0xe9;
    *(uint8_t*)0x7fff001fee24 = 0x28;
    *(uint8_t*)0x7fff001fee23 = 0x9d;
    *(uint8_t*)0x7fff001fee22 = 0x3b;
    *(uint8_t*)0x7fff001fee21 = 0x2;
    *(uint64_t*)0x7fff001fee20 = v5506;

    // 0x14209eb7e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t317;
    *(uint8_t*)0x7fff001fed4e = t318;
    *(uint8_t*)0x7fff001fed4d = t319;
    *(uint8_t*)0x7fff001fed4c = t320;
    *(uint8_t*)0x7fff001fed4b = t321;
    *(uint8_t*)0x7fff001fed4a = t322;
    *(uint8_t*)0x7fff001fed49 = t323;
    *(uint64_t*)0x7fff001fed48 = v5521;

    // 0x14209eb8c: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t324;
    *(uint8_t*)0x7fff001fede6 = t325;
    *(uint8_t*)0x7fff001fede5 = t326;
    *(uint8_t*)0x7fff001fede4 = t327;
    *(uint8_t*)0x7fff001fede3 = t328;
    *(uint8_t*)0x7fff001fede2 = t329;
    *(uint8_t*)0x7fff001fede1 = t330;
    *(uint64_t*)0x7fff001fede0 = v5534;

    // 0x14209eb97: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t331;
    *(uint8_t*)0x7fff001fed36 = t332;
    *(uint8_t*)0x7fff001fed35 = t333;
    *(uint8_t*)0x7fff001fed34 = t334;
    *(uint8_t*)0x7fff001fed33 = t335;
    *(uint8_t*)0x7fff001fed32 = t336;
    *(uint8_t*)0x7fff001fed31 = t337;
    *(uint64_t*)0x7fff001fed30 = v5547;

    // 0x14209eba5: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t338;
    *(uint8_t*)0x7fff001fed46 = t339;
    *(uint8_t*)0x7fff001fed45 = t340;
    *(uint8_t*)0x7fff001fed44 = t341;
    *(uint8_t*)0x7fff001fed43 = t342;
    *(uint8_t*)0x7fff001fed42 = t343;
    *(uint8_t*)0x7fff001fed41 = t344;
    *(uint64_t*)0x7fff001fed40 = v5560;

    // 0x14209ebb3: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t345;
    *(uint8_t*)0x7fff001fed26 = t346;
    *(uint8_t*)0x7fff001fed25 = t347;
    *(uint8_t*)0x7fff001fed24 = t348;
    *(uint8_t*)0x7fff001fed23 = t349;
    *(uint8_t*)0x7fff001fed22 = t350;
    *(uint8_t*)0x7fff001fed21 = t351;
    *(uint64_t*)0x7fff001fed20 = v5573;

    // 0x14209ebcc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5590;

    // 0x14209ebe2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5607;

    // 0x14209ebfd: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0xb0;
    *(uint8_t*)0x7fff001feda6 = 0xc9;
    *(uint8_t*)0x7fff001feda5 = 0x11;
    *(uint8_t*)0x7fff001feda4 = 0x65;
    *(uint8_t*)0x7fff001feda3 = 0x81;
    *(uint8_t*)0x7fff001feda2 = 0xc6;
    *(uint8_t*)0x7fff001feda1 = 0xf1;
    *(uint64_t*)0x7fff001feda0 = v5651;

    // 0x14209ec0e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xc5;
    *(uint8_t*)0x7fff001fedae = 0x7d;
    *(uint8_t*)0x7fff001fedad = 0xd1;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x52;
    *(uint8_t*)0x7fff001fedaa = 0x94;
    *(uint8_t*)0x7fff001feda9 = 0x91;
    *(uint64_t*)0x7fff001feda8 = v5673;

    // 0x14209ec8c: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0x40;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0x2f;
    *(uint8_t*)0x7fff001ff00a = 0x32;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v5810;

    // 0x14209ed81: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x31;
    *(uint8_t*)0x7fff001fedb6 = 0xbb;
    *(uint8_t*)0x7fff001fedb5 = 0xde;
    *(uint8_t*)0x7fff001fedb4 = 0x17;
    *(uint8_t*)0x7fff001fedb3 = 0xfe;
    *(uint8_t*)0x7fff001fedb2 = 0xf7;
    *(uint8_t*)0x7fff001fedb1 = 0x7e;
    *(uint64_t*)0x7fff001fedb0 = v6104;

    // 0x14209edd7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3a24b1cc54e7927c;

    // 0x14209edeb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6224;

    // 0x14209edf9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6252;

    // 0x14209ee49: mov ecx, edi
    *(bytes<0>*)<sym> = t352;

    // 0x14209ee65: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t353;
    *(uint8_t*)0x7fff001fedce = t354;
    *(uint8_t*)0x7fff001fedcd = t355;
    *(uint8_t*)0x7fff001fedcc = t356;
    *(uint8_t*)0x7fff001fedcb = t357;
    *(uint8_t*)0x7fff001fedca = t358;
    *(uint8_t*)0x7fff001fedc9 = t359;
    *(uint64_t*)0x7fff001fedc8 = v6369;

    // 0x14209eeb1: mov ecx, edx
    *(bytes<0>*)<sym> = t360;

    // 0x14209ef29: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x2a;
    *(uint8_t*)0x7fff001fed96 = 0xeb;
    *(uint8_t*)0x7fff001fed95 = 0x23;
    *(uint8_t*)0x7fff001fed94 = 0x50;
    *(uint8_t*)0x7fff001fed93 = 0x36;
    *(uint8_t*)0x7fff001fed92 = 0xa9;
    *(uint8_t*)0x7fff001fed91 = 0x96;
    *(uint64_t*)0x7fff001fed90 = v6591;

    // 0x14209ef95: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x95;
    *(uint8_t*)0x7fff001fee1e = 0x51;
    *(uint8_t*)0x7fff001fee1d = 0x30;
    *(uint8_t*)0x7fff001fee1c = 0x40;
    *(uint8_t*)0x7fff001fee1b = 0x3b;
    *(uint8_t*)0x7fff001fee1a = 0x4a;
    *(uint8_t*)0x7fff001fee19 = 0xf4;
    *(uint64_t*)0x7fff001fee18 = v6717;

    // 0x14209f030: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6971;

    // 0x14209f03b: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6419;

    // 0x14209f080: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7060;

    // 0x14209f0af: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7104;

    // 0x14209f0bd: or eax, r15d
    *(bytes<0>*)<sym> = t361;

    // 0x14209f0c0: lea esi, [r11 + r15]
    *(bytes<0>*)<sym> = t361;

    // 0x14209f0d0: mov eax, r15d
    *(bytes<0>*)<sym> = t361;

    // 0x14209f0d3: and eax, ecx
    *(bytes<0>*)<sym> = t362;

    // 0x14209f0d5: and edx, ecx
    *(bytes<0>*)<sym> = t363;

    // 0x14209f0e0: mov r8d, r9d
    *(bytes<0>*)<sym> = t364;

    // 0x14209f0e3: and r8d, ecx
    *(bytes<0>*)<sym> = t365;

    // 0x14209f0ed: lea edi, [r14 + r9]
    *(bytes<0>*)<sym> = t364;

    // 0x14209f0f1: or r9d, r14d
    *(bytes<0>*)<sym> = t364;

    // 0x14209f0f7: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209f0ff: cmp esi, edx
    *(bytes<0>*)<sym> = t366;

    // 0x14209f109: and edx, ecx
    *(bytes<0>*)<sym> = t367;

    // 0x14209f10e: sub edi, eax
    *(bytes<0>*)<sym> = t368;

    // 0x14209f110: and ecx, edi
    *(bytes<0>*)<sym> = t369;

    // 0x14209f127: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209f131: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209f142: cmp ecx, edx
    *(bytes<0>*)<sym> = t370;

    // 0x14209f14f: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = 0x95;
    *(uint8_t*)0x7fff001fee46 = 0x51;
    *(uint8_t*)0x7fff001fee45 = 0x30;
    *(uint8_t*)0x7fff001fee44 = 0x40;
    *(uint8_t*)0x7fff001fee43 = 0x3b;
    *(uint8_t*)0x7fff001fee42 = 0x4a;
    *(uint8_t*)0x7fff001fee41 = 0xf4;
    *(uint64_t*)0x7fff001fee40 = v7385;

    // 0x14209f152: mov qword ptr [rdx + 8], rbx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6993;

    // 0x14209f156: mov qword ptr [rdx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t371;
    *(uint8_t*)0x7fff001fee76 = t372;
    *(uint8_t*)0x7fff001fee75 = t373;
    *(uint8_t*)0x7fff001fee74 = t374;
    *(uint8_t*)0x7fff001fee73 = t375;
    *(uint8_t*)0x7fff001fee72 = t376;
    *(uint8_t*)0x7fff001fee71 = t377;
    *(uint64_t*)0x7fff001fee70 = v7082;

    // 0x14209f15e: mov qword ptr [rdx + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t378;
    *(uint8_t*)0x7fff001fee8e = t379;
    *(uint8_t*)0x7fff001fee8d = t380;
    *(uint8_t*)0x7fff001fee8c = t381;
    *(uint8_t*)0x7fff001fee8b = t382;
    *(uint8_t*)0x7fff001fee8a = t383;
    *(uint8_t*)0x7fff001fee89 = t384;
    *(uint64_t*)0x7fff001fee88 = v7420;

    // 0x14209f168: add r9d, eax
    *(bytes<0>*)<sym> = t385;

    // 0x14209f16b: neg r9d
    *(bytes<0>*)<sym> = t386;

    // 0x14209f16e: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t387;

    // 0x14209f19d: movzx ecx, r11b
    *(bytes<0>*)<sym> = t388;
    *(bytes<0>*)<sym> = t389;

    // 0x14209f1b3: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t390;
    *(uint8_t*)0x7fff001fef2e = t391;
    *(uint8_t*)0x7fff001fef2d = t392;
    *(uint8_t*)0x7fff001fef2c = t393;
    *(uint8_t*)0x7fff001fef2b = t394;
    *(uint8_t*)0x7fff001fef2a = t395;
    *(uint8_t*)0x7fff001fef29 = t396;
    *(uint64_t*)0x7fff001fef28 = v7560;

    // 0x14209f207: mov qword ptr [rbx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xeb;
    *(uint8_t*)0x7fff001fef36 = 0x4b;
    *(uint8_t*)0x7fff001fef35 = 0x40;
    *(uint8_t*)0x7fff001fef34 = 0x64;
    *(uint8_t*)0x7fff001fef33 = 0x2f;
    *(uint8_t*)0x7fff001fef32 = 0x32;
    *(uint8_t*)0x7fff001fef31 = 0x5f;
    *(uint64_t*)0x7fff001fef30 = v7647;

    // 0x14209f223: mov qword ptr [rbx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t397;
    *(uint8_t*)0x7fff001fef3e = t398;
    *(uint8_t*)0x7fff001fef3d = t399;
    *(uint8_t*)0x7fff001fef3c = t400;
    *(uint8_t*)0x7fff001fef3b = t401;
    *(uint8_t*)0x7fff001fef3a = t402;
    *(uint8_t*)0x7fff001fef39 = t403;
    *(uint64_t*)0x7fff001fef38 = v7682;

    // 0x14209f22e: mov qword ptr [rbx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t404;
    *(uint8_t*)0x7fff001fef46 = t405;
    *(uint8_t*)0x7fff001fef45 = t406;
    *(uint8_t*)0x7fff001fef44 = t407;
    *(uint8_t*)0x7fff001fef43 = t408;
    *(uint8_t*)0x7fff001fef42 = t409;
    *(uint8_t*)0x7fff001fef41 = t410;
    *(uint64_t*)0x7fff001fef40 = v7701;

    // 0x14209f2c9: mov qword ptr [rbx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t411;
    *(uint8_t*)0x7fff001fefb6 = t412;
    *(uint8_t*)0x7fff001fefb5 = t413;
    *(uint8_t*)0x7fff001fefb4 = t414;
    *(uint8_t*)0x7fff001fefb3 = t415;
    *(uint8_t*)0x7fff001fefb2 = t416;
    *(uint8_t*)0x7fff001fefb1 = t417;
    *(uint64_t*)0x7fff001fefb0 = v7834;

    // 0x14209f308: mov qword ptr [rbx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x14;
    *(uint8_t*)0x7fff001fefde = 0xa8;
    *(uint8_t*)0x7fff001fefdd = 0xe5;
    *(uint8_t*)0x7fff001fefdc = 0x58;
    *(uint8_t*)0x7fff001fefdb = 0x84;
    *(uint8_t*)0x7fff001fefda = 0x52;
    *(uint8_t*)0x7fff001fefd9 = 0x28;
    *(uint64_t*)0x7fff001fefd8 = v7901;

    // 0x14209f323: mov qword ptr [rbx + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0xe7;
    *(uint8_t*)0x7fff001fefe6 = 0x82;
    *(uint8_t*)0x7fff001fefe5 = 0xd3;
    *(uint8_t*)0x7fff001fefe4 = 0x4d;
    *(uint8_t*)0x7fff001fefe3 = 0xbb;
    *(uint8_t*)0x7fff001fefe2 = 0x81;
    *(uint8_t*)0x7fff001fefe1 = 0xe6;
    *(uint64_t*)0x7fff001fefe0 = v7930;

    // 0x14049af23: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = 0x14049af28;

    // 0x14049af30: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x14049af34;

    // 0xeb4b40642f327649: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = 0xb6;
```
