# Devirtualized pseudocode — chain driver_14041a732

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041a732` |
| seed | `0x68e51910ebeb5b89` |
| insns_emulated | `3608` |
| expected_insns | `941` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 925 |
| raw mem_writes | 6285 |
| stmts after lifting | 2158 |
| constant-only writes before fold | 1245 |
| constant-only writes after fold  | 1245 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 628 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x1
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a24
```

## CSE common sub-expressions

```
    t1 = (v2866 - v2831)
    t2 = (v2887 + v2868)
    t3 = (v2889 - v2839)
    t4 = (v2868 + v2928)
    t5 = (v2930 - v2839)
    t6 = (v2839 + v2831)
    t7 = (v3048 ^ v3046)
    t8 = (v3050 * v3046)
    t9 = (v3061 >> 0x3c)
   t10 = (v3070 >> 0x20)
   t11 = (v3072 >> (zext<64>(extract<7:0>(v3063)) & 0x3f))
   t12 = (v3088 ^ v3086)
   t13 = (v3092 * v3086)
   t14 = (v3103 >> 0x3c)
   t15 = (v3112 >> 0x20)
   t16 = (v3114 >> (zext<64>(extract<7:0>(v3105)) & 0x3f))
   t17 = (v3079 ^ v3057)
   t18 = (v3128 * v3046)
   t19 = (v3121 ^ v3099)
   t20 = (v3139 * v3086)
   t21 = (v3146 ^ v3135)
   t22 = (v3157 ^ v3150)
   t23 = (v3168 ^ v3166)
   t24 = (v3170 * v3166)
   t25 = (v3181 >> 0x3c)
   t26 = (v3190 >> 0x20)
   t27 = (v3192 >> (zext<64>(extract<7:0>(v3183)) & 0x3f))
   t28 = (v3199 ^ v3177)
   t29 = (v3206 * v3166)
   t30 = (v3213 ^ v3135)
   t31 = (v3235 ^ v3228)
   t32 = (v3237 | v3159)
   t33 = concat(extract<63:8>(v3159), ((v3269 == 1) ? 0x1 : 0x0))
   t34 = (v3275 ^ v3273)
   t35 = (v3277 * v3273)
   t36 = (v3288 >> 0x3c)
   t37 = (v3297 >> 0x20)
   t38 = (v3299 >> (zext<64>(extract<7:0>(v3290)) & 0x3f))
   t39 = (v3306 ^ v3284)
   t40 = (v3313 * v3273)
   t41 = concat(extract<63:8>(v3159), 0x0)
   t42 = (v3320 ^ v3135)
   t43 = concat(0x0, ((v3346 == 1) ? 0x1 : 0x0))
   t44 = (v3374 ^ v3372)
   t45 = (v3376 * v3372)
   t46 = (v3387 >> 0x3c)
   t47 = (v3396 >> 0x20)
   t48 = (v3398 >> (zext<64>(extract<7:0>(v3389)) & 0x3f))
   t49 = (v3414 ^ v3412)
   t50 = (v3416 * v3412)
   t51 = (v3427 >> 0x3c)
   t52 = (v3436 >> 0x20)
   t53 = (v3438 >> (zext<64>(extract<7:0>(v3429)) & 0x3f))
   t54 = (v3405 ^ v3383)
   t55 = (v3452 * v3372)
   t56 = (v3445 ^ v3423)
   t57 = (v3463 * v3412)
   t58 = (v3459 ^ v3470)
   t59 = (v3481 ^ v3474)
   t60 = (v3503 ^ v3490)
   t61 = (v3505 * v3490)
   t62 = (v3516 >> 0x3c)
   t63 = (v3525 >> 0x20)
   t64 = (v3527 >> (zext<64>(extract<7:0>(v3518)) & 0x3f))
   t65 = (v3534 ^ v3512)
   t66 = (v3541 * v3490)
   t67 = (v3548 ^ v3470)
   t68 = (v3572 ^ v3552)
   t69 = (v3574 | v3483)
   t70 = concat(extract<63:8>(v3601), ((v3606 == 1) ? 0x1 : 0x0))
   t71 = (v3612 ^ v3610)
   t72 = (v3614 * v3610)
   t73 = (v3625 >> 0x3c)
   t74 = (v3634 >> 0x20)
   t75 = (v3636 >> (zext<64>(extract<7:0>(v3627)) & 0x3f))
   t76 = (v3643 ^ v3621)
   t77 = (v3650 * v3610)
   t78 = concat(extract<63:8>(v3601), 0x0)
   t79 = (v3657 ^ v3559)
   t80 = concat(0x0, ((v3683 == 1) ? 0x1 : 0x0))
   t81 = (v5660 ^ v5656)
   t82 = (v5662 * v5656)
   t83 = (v5673 >> 0x3c)
   t84 = (v5682 >> 0x20)
   t85 = (v5684 >> (zext<64>(extract<7:0>(v5675)) & 0x3f))
   t86 = (v5691 ^ v5669)
   t87 = (v5711 * v5656)
   t88 = (v5724 ^ v5722)
   t89 = (v5726 * v5722)
   t90 = (v5737 >> 0x3c)
   t91 = (v5746 >> 0x20)
   t92 = (v5748 >> (zext<64>(extract<7:0>(v5739)) & 0x3f))
   t93 = (v5718 ^ v3135)
   t94 = (v5755 ^ v5733)
   t95 = (v5780 * v5722)
   t96 = (v5787 ^ v3470)
   t97 = (v5830 + v5762)
   t98 = (v5888 + v5880)
   t99 = (v6373 - v6371)
  t100 = (v6484 & v6482)
  t101 = (v6472 & v6482)
  t102 = (v6461 >> 0x2a)
  t103 = zext<?>(v6516)
  t104 = zext<?>(v6532)
  t105 = zext<?>(v6556)
  t106 = (v6557 << 0x2a)
  t107 = (v6579 - v6572)
  t108 = (v7040 - v7033)
  t109 = zext<?>(v7084)
  t110 = zext<?>(v7093)
  t111 = (v7102 * v7094)
  t112 = (v7108 * v7094)
  t113 = (v7110 + v7082)
  t114 = (v7122 + v7104)
  t115 = (v7242 + v5762)
  t116 = (v7792 * v7790)
  t117 = (v7798 >> 0x20)
  t118 = (v7807 >> 0x3c)
  t119 = (v7800 >> (zext<64>(extract<7:0>(v7809)) & 0x3f))
  t120 = (v7816 ^ v7794)
  t121 = (v7825 * v7790)
  t122 = (v7832 ^ v7786)
  t123 = (v7857 * v7836)
  t124 = -(v7859)
  t125 = (v7875 * v7836)
  t126 = (v7881 ^ v7786)
  t127 = (v7883 ^ v7877)
  t128 = (v7897 * v7836)
  t129 = (v7903 - v7899)
  t130 = extract<63:56>(v2048)
  t131 = extract<55:48>(v2048)
  t132 = extract<47:40>(v2048)
  t133 = extract<39:32>(v2048)
  t134 = extract<31:24>(v2048)
  t135 = extract<23:16>(v2048)
  t136 = extract<15:8>(v2048)
  t137 = extract<63:56>(v2050)
  t138 = extract<55:48>(v2050)
  t139 = extract<47:40>(v2050)
  t140 = extract<39:32>(v2050)
  t141 = extract<31:24>(v2050)
  t142 = extract<23:16>(v2050)
  t143 = extract<15:8>(v2050)
  t144 = extract<63:56>(v2054)
  t145 = extract<55:48>(v2054)
  t146 = extract<47:40>(v2054)
  t147 = extract<39:32>(v2054)
  t148 = extract<31:24>(v2054)
  t149 = extract<23:16>(v2054)
  t150 = extract<15:8>(v2054)
  t151 = extract<63:56>(v2058)
  t152 = extract<55:48>(v2058)
  t153 = extract<47:40>(v2058)
  t154 = extract<39:32>(v2058)
  t155 = extract<31:24>(v2058)
  t156 = extract<23:16>(v2058)
  t157 = extract<15:8>(v2058)
  t158 = extract<63:56>(v2056)
  t159 = extract<55:48>(v2056)
  t160 = extract<47:40>(v2056)
  t161 = extract<39:32>(v2056)
  t162 = extract<31:24>(v2056)
  t163 = extract<23:16>(v2056)
  t164 = extract<15:8>(v2056)
  t165 = extract<63:56>(v2051)
  t166 = extract<55:48>(v2051)
  t167 = extract<47:40>(v2051)
  t168 = extract<39:32>(v2051)
  t169 = extract<31:24>(v2051)
  t170 = extract<23:16>(v2051)
  t171 = extract<15:8>(v2051)
  t172 = extract<63:56>(v2053)
  t173 = extract<55:48>(v2053)
  t174 = extract<47:40>(v2053)
  t175 = extract<39:32>(v2053)
  t176 = extract<31:24>(v2053)
  t177 = extract<23:16>(v2053)
  t178 = extract<15:8>(v2053)
  t179 = extract<63:56>(v2055)
  t180 = extract<55:48>(v2055)
  t181 = extract<47:40>(v2055)
  t182 = extract<39:32>(v2055)
  t183 = extract<31:24>(v2055)
  t184 = extract<23:16>(v2055)
  t185 = extract<15:8>(v2055)
  t186 = extract<63:56>(v2057)
  t187 = extract<55:48>(v2057)
  t188 = extract<47:40>(v2057)
  t189 = extract<39:32>(v2057)
  t190 = extract<31:24>(v2057)
  t191 = extract<23:16>(v2057)
  t192 = extract<15:8>(v2057)
  t193 = extract<63:56>(v2403)
  t194 = extract<55:48>(v2403)
  t195 = extract<47:40>(v2403)
  t196 = extract<39:32>(v2403)
  t197 = extract<31:24>(v2403)
  t198 = extract<23:16>(v2403)
  t199 = extract<15:8>(v2403)
  t200 = extract<63:56>(v2059)
  t201 = extract<55:48>(v2059)
  t202 = extract<47:40>(v2059)
  t203 = extract<39:32>(v2059)
  t204 = extract<31:24>(v2059)
  t205 = extract<23:16>(v2059)
  t206 = extract<15:8>(v2059)
  t207 = extract<63:56>(v2049)
  t208 = extract<55:48>(v2049)
  t209 = extract<47:40>(v2049)
  t210 = extract<39:32>(v2049)
  t211 = extract<31:24>(v2049)
  t212 = extract<23:16>(v2049)
  t213 = extract<15:8>(v2049)
  t214 = extract<63:56>(v2831)
  t215 = extract<55:48>(v2831)
  t216 = extract<47:40>(v2831)
  t217 = extract<39:32>(v2831)
  t218 = extract<31:24>(v2831)
  t219 = extract<23:16>(v2831)
  t220 = extract<15:8>(v2831)
  t221 = extract<63:56>(v2976)
  t222 = extract<55:48>(v2976)
  t223 = extract<47:40>(v2976)
  t224 = extract<39:32>(v2976)
  t225 = extract<31:24>(v2976)
  t226 = extract<23:16>(v2976)
  t227 = extract<15:8>(v2976)
  t228 = extract<63:56>(v3135)
  t229 = extract<55:48>(v3135)
  t230 = extract<47:40>(v3135)
  t231 = extract<39:32>(v3135)
  t232 = extract<31:24>(v3135)
  t233 = extract<23:16>(v3135)
  t234 = extract<15:8>(v3135)
  t235 = (v3331 - v3338)
  t236 = extract<63:56>(v3090)
  t237 = extract<55:48>(v3090)
  t238 = extract<47:40>(v3090)
  t239 = extract<39:32>(v3090)
  t240 = extract<31:24>(v3090)
  t241 = extract<23:16>(v3090)
  t242 = extract<15:8>(v3090)
  t243 = extract<63:56>(v3470)
  t244 = extract<55:48>(v3470)
  t245 = extract<47:40>(v3470)
  t246 = extract<39:32>(v3470)
  t247 = extract<31:24>(v3470)
  t248 = extract<23:16>(v3470)
  t249 = extract<15:8>(v3470)
  t250 = (v3668 - v3675)
  t251 = extract<63:56>(v4628)
  t252 = extract<55:48>(v4628)
  t253 = extract<47:40>(v4628)
  t254 = extract<39:32>(v4628)
  t255 = extract<31:24>(v4628)
  t256 = extract<23:16>(v4628)
  t257 = extract<15:8>(v4628)
  t258 = extract<63:56>(v5437)
  t259 = extract<55:48>(v5437)
  t260 = extract<47:40>(v5437)
  t261 = extract<39:32>(v5437)
  t262 = extract<31:24>(v5437)
  t263 = extract<23:16>(v5437)
  t264 = extract<15:8>(v5437)
  t265 = extract<63:56>(v5450)
  t266 = extract<55:48>(v5450)
  t267 = extract<47:40>(v5450)
  t268 = extract<39:32>(v5450)
  t269 = extract<31:24>(v5450)
  t270 = extract<23:16>(v5450)
  t271 = extract<15:8>(v5450)
  t272 = extract<63:56>(v5463)
  t273 = extract<55:48>(v5463)
  t274 = extract<47:40>(v5463)
  t275 = extract<39:32>(v5463)
  t276 = extract<31:24>(v5463)
  t277 = extract<23:16>(v5463)
  t278 = extract<15:8>(v5463)
  t279 = extract<63:56>(v5476)
  t280 = extract<55:48>(v5476)
  t281 = extract<47:40>(v5476)
  t282 = extract<39:32>(v5476)
  t283 = extract<31:24>(v5476)
  t284 = extract<23:16>(v5476)
  t285 = extract<15:8>(v5476)
  t286 = extract<63:56>(v5489)
  t287 = extract<55:48>(v5489)
  t288 = extract<47:40>(v5489)
  t289 = extract<39:32>(v5489)
  t290 = extract<31:24>(v5489)
  t291 = extract<23:16>(v5489)
  t292 = extract<15:8>(v5489)
  t293 = extract<63:56>(v5502)
  t294 = extract<55:48>(v5502)
  t295 = extract<47:40>(v5502)
  t296 = extract<39:32>(v5502)
  t297 = extract<31:24>(v5502)
  t298 = extract<23:16>(v5502)
  t299 = extract<15:8>(v5502)
  t300 = extract<63:56>(v5515)
  t301 = extract<55:48>(v5515)
  t302 = extract<47:40>(v5515)
  t303 = extract<39:32>(v5515)
  t304 = extract<31:24>(v5515)
  t305 = extract<23:16>(v5515)
  t306 = extract<15:8>(v5515)
  t307 = extract<63:56>(v5762)
  t308 = extract<55:48>(v5762)
  t309 = extract<47:40>(v5762)
  t310 = extract<39:32>(v5762)
  t311 = extract<31:24>(v5762)
  t312 = extract<23:16>(v5762)
  t313 = extract<15:8>(v5762)
  t314 = extract<63:56>(v6394)
  t315 = extract<55:48>(v6394)
  t316 = extract<47:40>(v6394)
  t317 = extract<39:32>(v6394)
  t318 = extract<31:24>(v6394)
  t319 = extract<23:16>(v6394)
  t320 = extract<15:8>(v6394)
  t321 = extract<63:56>(v6413)
  t322 = extract<55:48>(v6413)
  t323 = extract<47:40>(v6413)
  t324 = extract<39:32>(v6413)
  t325 = extract<31:24>(v6413)
  t326 = extract<23:16>(v6413)
  t327 = extract<15:8>(v6413)
  t328 = extract<31:0>(v6500)
  t329 = (v6493 - v6486)
  t330 = (extract<31:0>(v6500) + zext<?>(v6526))
  t331 = (v6532 - (v6516 + zext<?>(v6550)))
  t332 = extract<63:56>(v6593)
  t333 = extract<55:48>(v6593)
  t334 = extract<47:40>(v6593)
  t335 = extract<39:32>(v6593)
  t336 = extract<31:24>(v6593)
  t337 = extract<23:16>(v6593)
  t338 = extract<15:8>(v6593)
  t339 = (0xb833fc69 + extract<31:0>(v7082))
  t340 = (v7084 + 0x47cc0398)
  t341 = extract<63:56>(v7126)
  t342 = extract<55:48>(v7126)
  t343 = extract<47:40>(v7126)
  t344 = extract<39:32>(v7126)
  t345 = extract<31:24>(v7126)
  t346 = extract<23:16>(v7126)
  t347 = extract<15:8>(v7126)
  t348 = extract<63:56>(v7161)
  t349 = extract<55:48>(v7161)
  t350 = extract<47:40>(v7161)
  t351 = extract<39:32>(v7161)
  t352 = extract<31:24>(v7161)
  t353 = extract<23:16>(v7161)
  t354 = extract<15:8>(v7161)
  t355 = extract<63:56>(v7192)
  t356 = extract<55:48>(v7192)
  t357 = extract<47:40>(v7192)
  t358 = extract<39:32>(v7192)
  t359 = extract<31:24>(v7192)
  t360 = extract<23:16>(v7192)
  t361 = extract<15:8>(v7192)
  t362 = extract<63:56>(v7664)
  t363 = extract<55:48>(v7664)
  t364 = extract<47:40>(v7664)
  t365 = extract<39:32>(v7664)
  t366 = extract<31:24>(v7664)
  t367 = extract<23:16>(v7664)
  t368 = extract<15:8>(v7664)
  t369 = extract<63:56>(v7672)
  t370 = extract<55:48>(v7672)
  t371 = extract<47:40>(v7672)
  t372 = extract<39:32>(v7672)
  t373 = extract<31:24>(v7672)
  t374 = extract<23:16>(v7672)
  t375 = extract<15:8>(v7672)
  t376 = extract<63:56>(v7704)
  t377 = extract<55:48>(v7704)
  t378 = extract<47:40>(v7704)
  t379 = extract<39:32>(v7704)
  t380 = extract<31:24>(v7704)
  t381 = extract<23:16>(v7704)
  t382 = extract<15:8>(v7704)
  t383 = extract<63:56>(v7702)
  t384 = extract<55:48>(v7702)
  t385 = extract<47:40>(v7702)
  t386 = extract<39:32>(v7702)
  t387 = extract<31:24>(v7702)
  t388 = extract<23:16>(v7702)
  t389 = extract<15:8>(v7702)
  t390 = extract<7:0>(v7850)
  t391 = (0x2 * extract<7:0>(v7850))
  t392 = (0x3 * extract<7:0>(v7850))
  t393 = (0x4 * extract<7:0>(v7850))
  t394 = (0x5 * extract<7:0>(v7850))
  t395 = (0x6 * extract<7:0>(v7850))
  t396 = (0x7 * extract<7:0>(v7850))
  t397 = (0x8 * extract<7:0>(v7850))
  t398 = (0x9 * extract<7:0>(v7850))
  t399 = (0xa * extract<7:0>(v7850))
  t400 = (0xb * extract<7:0>(v7850))
  t401 = (0xc * extract<7:0>(v7850))
  t402 = (0xd * extract<7:0>(v7850))
  t403 = (0xe * extract<7:0>(v7850))
  t404 = (0xf * extract<7:0>(v7850))
  t405 = (0x10 * extract<7:0>(v7850))
  t406 = (0x11 * extract<7:0>(v7850))
  t407 = (0x12 * extract<7:0>(v7850))
  t408 = (0x13 * extract<7:0>(v7850))
  t409 = (0x14 * extract<7:0>(v7850))
  t410 = (0x15 * extract<7:0>(v7850))
  t411 = (0x16 * extract<7:0>(v7850))
  t412 = (0x17 * extract<7:0>(v7850))
  t413 = (0x18 * extract<7:0>(v7850))
  t414 = (0x19 * extract<7:0>(v7850))
  t415 = (0x1a * extract<7:0>(v7850))
  t416 = (0x1b * extract<7:0>(v7850))
  t417 = (0x1c * extract<7:0>(v7850))
  t418 = (0x1d * extract<7:0>(v7850))
  t419 = (0x1e * extract<7:0>(v7850))
  t420 = (0x1f * extract<7:0>(v7850))
  t421 = (0x20 * extract<7:0>(v7850))
  t422 = (0x21 * extract<7:0>(v7850))
  t423 = (0x22 * extract<7:0>(v7850))
  t424 = (0x23 * extract<7:0>(v7850))
  t425 = (0x24 * extract<7:0>(v7850))
  t426 = (0x25 * extract<7:0>(v7850))
  t427 = (0x26 * extract<7:0>(v7850))
  t428 = (0x27 * extract<7:0>(v7850))
  t429 = (0x28 * extract<7:0>(v7850))
  t430 = (0x29 * extract<7:0>(v7850))
  t431 = (0x2a * extract<7:0>(v7850))
  t432 = (0x2b * extract<7:0>(v7850))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400d4f8e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428b0b9d: mov rbp, rsp
    rbp = v2796;

    // 0x1428b0ba7: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1428b0bb3: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1428b0bbb: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x1428b0bc3: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v2757;

    // 0x1428b0bdb: mov rdx, rax
    rdx = v2846;

    // 0x1428b0bec: sub rax, rsi
    rax = t1;

    // 0x1428b0bfd: add rcx, rax
    rcx = t2;

    // 0x1428b0c00: sub rcx, r8
    rcx = t3;

    // 0x1428b0c22: add rax, rdx
    rax = t4;

    // 0x1428b0c25: sub rax, r8
    rax = t5;

    // 0x1428b0c28: sub rax, rcx
    rax = v2938;

    // 0x1428b0c2f: mov rdx, r9
    rdx = v2926;

    // 0x1428b0c32: add r8, rsi
    r8 = t6;

    // 0x1428b0c35: add r8, rcx
    r8 = v2960;

    // 0x1428b0c38: add r8, rax
    r8 = v2968;

    // 0x1428b0c51: mov r14, rcx
    r14 = v3012;

    // 0x1428b0c74: mov rdi, r10
    rdi = v2833;

    // 0x1428b0c77: xor rdi, rax
    rdi = t7;

    // 0x1428b0c7a: imul rdi, rax
    rdi = t8;

    // 0x1428b0c7e: mov rcx, rdi
    rcx = v3057;

    // 0x1428b0c81: shr rcx, 0x3c
    rcx = t9;

    // 0x1428b0c85: mov rbx, rdi
    rbx = v3057;

    // 0x1428b0c88: shr rbx, 0x20
    rbx = t10;

    // 0x1428b0c8c: shr rbx, cl
    rbx = t11;

    // 0x1428b0c99: mov r9, r10
    r9 = v2833;

    // 0x1428b0c9c: mov r11, r10
    r11 = v2833;

    // 0x1428b0c9f: xor r9, r8
    r9 = t12;

    // 0x1428b0ca2: imul r9, r8
    r9 = t13;

    // 0x1428b0ca6: mov rcx, r9
    rcx = v3099;

    // 0x1428b0ca9: shr rcx, 0x3c
    rcx = t14;

    // 0x1428b0cad: mov r10, r9
    r10 = v3099;

    // 0x1428b0cb0: shr r10, 0x20
    r10 = t15;

    // 0x1428b0cb4: shr r10, cl
    r10 = t16;

    // 0x1428b0cb7: xor rbx, rdi
    rbx = t17;

    // 0x1428b0cba: imul rbx, rax
    rbx = t18;

    // 0x1428b0cbe: xor r10, r9
    r10 = t19;

    // 0x1428b0cc1: imul r10, r8
    r10 = t20;

    // 0x1428b0cc5: xor r10, rbx
    r10 = t21;

    // 0x1428b0cd2: xor rax, r10
    rax = t22;

    // 0x1428b0cdf: mov r8, r11
    r8 = v3090;

    // 0x1428b0ce2: xor r8, rdi
    r8 = t23;

    // 0x1428b0ce5: imul r8, rdi
    r8 = t24;

    // 0x1428b0ce9: mov rcx, r8
    rcx = v3177;

    // 0x1428b0cec: shr rcx, 0x3c
    rcx = t25;

    // 0x1428b0cf0: mov r9, r8
    r9 = v3177;

    // 0x1428b0cf3: shr r9, 0x20
    r9 = t26;

    // 0x1428b0cf7: shr r9, cl
    r9 = t27;

    // 0x1428b0cfa: xor r9, r8
    r9 = t28;

    // 0x1428b0cfd: imul r9, rdi
    r9 = t29;

    // 0x1428b0d05: xor r9, rbx
    r9 = t30;

    // 0x1428b0d12: xor rcx, r9
    rcx = t31;

    // 0x1428b0d1f: or rcx, rax
    rcx = t32;

    // 0x1428b0d22: sete al
    rax = t33;

    // 0x1428b0d2f: mov r8, r11
    r8 = v3090;

    // 0x1428b0d32: xor r8, rdi
    r8 = t34;

    // 0x1428b0d35: imul r8, rdi
    r8 = t35;

    // 0x1428b0d39: mov rcx, r8
    rcx = v3284;

    // 0x1428b0d3c: shr rcx, 0x3c
    rcx = t36;

    // 0x1428b0d40: mov r9, r8
    r9 = v3284;

    // 0x1428b0d43: shr r9, 0x20
    r9 = t37;

    // 0x1428b0d47: shr r9, cl
    r9 = t38;

    // 0x1428b0d4a: xor r9, r8
    r9 = t39;

    // 0x1428b0d4d: imul r9, rdi
    r9 = t40;

    // 0x1428b0d51: and al, dl
    rax = t41;

    // 0x1428b0d53: xor r9, rbx
    r9 = t42;

    // 0x1428b0d68: sete cl
    rcx = t43;

    // 0x1428b0d7e: mov r8, r11
    r8 = v3090;

    // 0x1428b0d81: xor r8, rdi
    r8 = t44;

    // 0x1428b0d84: imul r8, rdi
    r8 = t45;

    // 0x1428b0d88: mov rcx, r8
    rcx = v3383;

    // 0x1428b0d8b: shr rcx, 0x3c
    rcx = t46;

    // 0x1428b0d8f: mov rax, r8
    rax = v3383;

    // 0x1428b0d92: shr rax, 0x20
    rax = t47;

    // 0x1428b0d96: shr rax, cl
    rax = t48;

    // 0x1428b0da3: mov rdx, r11
    rdx = v3090;

    // 0x1428b0da6: xor rdx, r9
    rdx = t49;

    // 0x1428b0da9: imul rdx, r9
    rdx = t50;

    // 0x1428b0dad: mov rcx, rdx
    rcx = v3423;

    // 0x1428b0db0: shr rcx, 0x3c
    rcx = t51;

    // 0x1428b0db4: mov r10, rdx
    r10 = v3423;

    // 0x1428b0db7: shr r10, 0x20
    r10 = t52;

    // 0x1428b0dbb: shr r10, cl
    r10 = t53;

    // 0x1428b0dbe: xor rax, r8
    rax = t54;

    // 0x1428b0dc1: imul rax, rdi
    rax = t55;

    // 0x1428b0dc5: xor r10, rdx
    r10 = t56;

    // 0x1428b0dc8: imul r10, r9
    r10 = t57;

    // 0x1428b0dcc: xor rax, r10
    rax = t58;

    // 0x1428b0dd9: xor r8, rax
    r8 = t59;

    // 0x1428b0dea: mov rdi, r11
    rdi = v3090;

    // 0x1428b0ded: xor rdi, rax
    rdi = t60;

    // 0x1428b0df0: imul rdi, rax
    rdi = t61;

    // 0x1428b0df4: mov rcx, rdi
    rcx = v3512;

    // 0x1428b0df7: shr rcx, 0x3c
    rcx = t62;

    // 0x1428b0dfb: mov r9, rdi
    r9 = v3512;

    // 0x1428b0dfe: shr r9, 0x20
    r9 = t63;

    // 0x1428b0e02: shr r9, cl
    r9 = t64;

    // 0x1428b0e05: xor r9, rdi
    r9 = t65;

    // 0x1428b0e08: imul r9, rax
    r9 = t66;

    // 0x1428b0e0c: xor r9, r10
    r9 = t67;

    // 0x1428b0e0f: mov rdx, r10
    rdx = v3470;

    // 0x1428b0e20: xor rax, r9
    rax = t68;

    // 0x1428b0e2d: or rax, r8
    rax = t69;

    // 0x1428b0e30: sete al
    rax = t70;

    // 0x1428b0e3d: mov r9, r11
    r9 = v3090;

    // 0x1428b0e40: xor r9, r8
    r9 = t71;

    // 0x1428b0e43: imul r9, r8
    r9 = t72;

    // 0x1428b0e47: mov rcx, r9
    rcx = v3621;

    // 0x1428b0e4a: shr rcx, 0x3c
    rcx = t73;

    // 0x1428b0e4e: mov r10, r9
    r10 = v3621;

    // 0x1428b0e51: shr r10, 0x20
    r10 = t74;

    // 0x1428b0e55: shr r10, cl
    r10 = t75;

    // 0x1428b0e58: xor r10, r9
    r10 = t76;

    // 0x1428b0e5b: imul r10, r8
    r10 = t77;

    // 0x1428b0e5f: and al, r14b
    rax = t78;

    // 0x1428b0e62: xor r10, rdx
    r10 = t79;

    // 0x1428b0e77: sete cl
    rcx = t80;

    // 0x1428b0e7f: mov r14, rcx
    r14 = v3691;

    // 0x1428b0e89: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2742;

    // 0x1428b0e9b: mov r9, rsi
    r9 = v3711;

    // 0x1428b0ea5: mov rcx, r9
    rcx = v3724;

    // 0x1428b0eac: mov rax, r9
    rax = v3724;

    // 0x1428b0ec0: mov r11, rsi
    r11 = v3711;

    // 0x1428b0eca: mov rcx, r11
    rcx = v3764;

    // 0x1428b0ed1: mov rdx, r11
    rdx = v3764;

    // 0x1428b0eec: mov r11, rdx
    r11 = v3811;

    // 0x1428b0f06: mov rdx, rsi
    rdx = v3711;

    // 0x1428b0f10: mov r9, rsi
    r9 = v3711;

    // 0x1428b0f1a: mov rcx, r9
    rcx = v3857;

    // 0x1428b0f21: mov r10, r9
    r10 = v3857;

    // 0x1428b0f35: mov rsi, r11
    rsi = v3822;

    // 0x1428b0f4c: mov rax, qword ptr [rbp - 0x10]
    rax = v3033;

    // 0x1428b0f66: mov r10, rdx
    r10 = v3835;

    // 0x1428b0f70: mov rcx, r10
    rcx = v3957;

    // 0x1428b0f77: mov r11, r10
    r11 = v3957;

    // 0x1428b0f7e: shr r11, cl
    r11 = v3972;

    // 0x1428b0fba: or r14, rax
    r14 = v4045;

    // 0x1428b0fc4: mov r11, qword ptr [rbp - 0x28]
    r11 = v2846;

    // 0x1428b0fd8: or rcx, rdx
    rcx = v4100;

    // 0x1428b0fe6: or rcx, rax
    rcx = v4102;

    // 0x1428b0fe9: or rcx, qword ptr [rbp - 0x30]
    rcx = v4122;

    // 0x1428b0fed: or rcx, r14
    rcx = v4129;

    // 0x1428b0ff0: or rcx, r9
    rcx = v4136;

    // 0x1428b1004: imul rax, rcx
    rax = v4161;

    // 0x1428b1015: mov rsi, rcx
    rsi = v4169;

    // 0x1428b1025: mov r10, r12
    r10 = v2673;

    // 0x1428b1028: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1428b1037: mov rax, r14
    rax = v4192;

    // 0x1428b1059: mov r8, rbx
    r8 = v4220;

    // 0x1428b1062: sub rcx, rdi
    rcx = v4232;

    // 0x1428b106f: add r15, rdi
    r15 = v4248;

    // 0x1428b1072: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2958;

    // 0x1428b107a: add r15, rcx
    r15 = v4267;

    // 0x1428b10a8: sub rcx, rax
    rcx = v4327;

    // 0x1428b10ae: add r12, rax
    r12 = v4347;

    // 0x1428b10b5: mov r8, rdx
    r8 = v4275;

    // 0x1428b10b8: add r12, rcx
    r12 = v4355;

    // 0x1428b10c8: mov rdx, qword ptr [r10 + 0xa8]
    rdx = v2315;

    // 0x1428b10f1: add r14, rcx
    r14 = v4379;

    // 0x1428b1122: mov r11, r13
    r11 = v2835;

    // 0x1428b112c: sub rdi, rcx
    rdi = v4501;

    // 0x1428b113c: mov rdi, rbx
    rdi = v4220;

    // 0x1428b114a: sub rdi, rcx
    rdi = v4537;

    // 0x1428b114d: sub rdi, r8
    rdi = v4549;

    // 0x1428b1158: add r14, rcx
    r14 = v4569;

    // 0x1428b115b: add r14, r8
    r14 = v4577;

    // 0x1428b115e: add r14, rdi
    r14 = v4585;

    // 0x1428b1166: mov rax, qword ptr [rbp - 0x58]
    rax = v2818;

    // 0x1428b116a: mov r13, rax
    r13 = v4603;

    // 0x1428b1177: imul rsi, qword ptr [r10 + 0x88]
    rsi = v2058;

    // 0x1428b118d: mov rcx, r9
    rcx = v4643;

    // 0x1428b119b: mov rsi, r15
    rsi = v4656;

    // 0x1428b11a9: add rsi, r10
    rsi = v4669;

    // 0x1428b11ac: mov rdi, rsi
    rdi = v4673;

    // 0x1428b11af: add rsi, rcx
    rsi = v4649;

    // 0x1428b1213: add r13, rax
    r13 = v4820;

    // 0x1428b121a: add r15, r13
    r15 = v4828;

    // 0x1428b121d: mov r13, qword ptr [rbp - 0x58]
    r13 = v2818;

    // 0x1428b1221: mov rax, r13
    rax = v4851;

    // 0x1428b1233: add r9, rax
    r9 = v4862;

    // 0x1428b1236: add r9, r15
    r9 = v4843;

    // 0x1428b1239: mov rax, rdx
    rax = v4720;

    // 0x1428b12d0: mov r10, qword ptr [rbp - 0x10]
    r10 = v4693;

    // 0x1428b12f1: mov rsi, r13
    rsi = v4851;

    // 0x1428b1302: mov rax, rsi
    rax = v5206;

    // 0x1428b1308: mov r9, rax
    r9 = v5217;

    // 0x1428b131d: mov rdx, r13
    rdx = v4851;

    // 0x1428b1325: mov rdi, r13
    rdi = v4851;

    // 0x1428b133c: add rax, r9
    rax = v5222;

    // 0x1428b134b: lea rcx, [rax + rdi]
    rcx = v5297;

    // 0x1428b1352: add rdi, rdi
    rdi = v5301;

    // 0x1428b1355: mov rsi, rcx
    rsi = v5299;

    // 0x1428b1358: sub rcx, rdi
    rcx = v5299;

    // 0x1428b135e: mov rbx, rax
    rbx = v5281;

    // 0x1428b1371: mov rdi, rax
    rdi = v5281;

    // 0x1428b1393: mov rax, qword ptr [rbp - 0x60]
    rax = v4188;

    // 0x1428b1397: mov rsi, qword ptr [rax]
    rsi = v2710;

    // 0x1428b139e: mov r9, qword ptr [rax + 8]
    r9 = v2048;

    // 0x1428b13a2: mov rsi, qword ptr [rax + 0x30]
    rsi = v2050;

    // 0x1428b13ad: mov rsi, qword ptr [rax + 0x50]
    rsi = v2054;

    // 0x1428b13b8: mov rsi, qword ptr [rax + 0xe8]
    rsi = v2051;

    // 0x1428b13c6: mov rsi, qword ptr [rax + 0xf8]
    rsi = v2053;

    // 0x1428b13d1: mov rsi, qword ptr [rax + 0x100]
    rsi = v2055;

    // 0x1428b13df: mov rsi, qword ptr [rax + 0x150]
    rsi = v2403;

    // 0x1428b13ea: mov rsi, qword ptr [rax + 0x170]
    rsi = v2049;

    // 0x1428b13f8: mov rsi, qword ptr [rax + 0x198]
    rsi = v2729;

    // 0x1428b1410: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2976;

    // 0x1428b1424: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4281;

    // 0x1428b1456: sub r15, r8
    r15 = v5610;

    // 0x1428b145e: add r8, r10
    r8 = v5180;

    // 0x1428b146e: add rax, r15
    rax = v5640;

    // 0x1428b147b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3090;

    // 0x1428b147f: mov rsi, rdi
    rsi = v5658;

    // 0x1428b1482: xor rsi, rdx
    rsi = t81;

    // 0x1428b1485: imul rsi, rdx
    rsi = t82;

    // 0x1428b1489: mov rcx, rsi
    rcx = v5669;

    // 0x1428b148c: shr rcx, 0x3c
    rcx = t83;

    // 0x1428b1490: mov r10, rsi
    r10 = v5669;

    // 0x1428b1493: shr r10, 0x20
    r10 = t84;

    // 0x1428b1497: shr r10, cl
    r10 = t85;

    // 0x1428b14a8: xor r10, rsi
    r10 = t86;

    // 0x1428b14ab: imul r10, rdx
    r10 = t87;

    // 0x1428b14b9: mov rdx, rdi
    rdx = v5658;

    // 0x1428b14bc: xor rdx, rax
    rdx = t88;

    // 0x1428b14bf: imul rdx, rax
    rdx = t89;

    // 0x1428b14c3: mov rcx, rdx
    rcx = v5733;

    // 0x1428b14c6: shr rcx, 0x3c
    rcx = t90;

    // 0x1428b14ca: mov rsi, rdx
    rsi = v5733;

    // 0x1428b14cd: shr rsi, 0x20
    rsi = t91;

    // 0x1428b14d1: shr rsi, cl
    rsi = t92;

    // 0x1428b14d4: xor r10, qword ptr [rbp - 0x48]
    r10 = t93;

    // 0x1428b14dc: xor rsi, rdx
    rsi = t94;

    // 0x1428b14df: imul rsi, rax
    rsi = t95;

    // 0x1428b14e3: xor rsi, qword ptr [rbp - 0x40]
    rsi = t96;

    // 0x1428b14f1: mov r12, qword ptr [rbp - 0x28]
    r12 = v2846;

    // 0x1428b1503: add r8, r12
    r8 = v5806;

    // 0x1428b150e: sub r12, r8
    r12 = v5802;

    // 0x1428b151b: add r15, r12
    r15 = v5828;

    // 0x1428b151e: add r15, r10
    r15 = t97;

    // 0x1428b1526: sub r12, r15
    r12 = v5820;

    // 0x1428b1533: add rax, r12
    rax = v5858;

    // 0x1428b153b: add rsi, r12
    rsi = v5791;

    // 0x1428b153e: sub rsi, rax
    rsi = v5872;

    // 0x1428b154b: add rdx, rsi
    rdx = t98;

    // 0x1428b155a: mov rcx, r12
    rcx = v5850;

    // 0x1428b155d: sub rcx, r13
    rcx = v5904;

    // 0x1428b156a: add rsi, rcx
    rsi = v5914;

    // 0x1428b1577: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3711;

    // 0x1428b1585: mov rcx, rdi
    rcx = v5935;

    // 0x1428b158c: mov r14, rdi
    r14 = v5935;

    // 0x1428b15a8: add r12, r14
    r12 = v5975;

    // 0x1428b15ab: sub r12, rax
    r12 = v5993;

    // 0x1428b15ae: sub r12, rdx
    r12 = v6001;

    // 0x1428b15b9: sub r12, rsi
    r12 = v6009;

    // 0x1428b15db: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2846;

    // 0x1428b15e3: add rcx, qword ptr [rbp - 0x10]
    rcx = v5422;

    // 0x1428b15e7: add rcx, r8
    rcx = v6057;

    // 0x1428b15ea: add rcx, r15
    rcx = v6065;

    // 0x1428b15ed: add rcx, r13
    rcx = v6073;

    // 0x1428b15f0: add rcx, rsi
    rcx = v6081;

    // 0x1428b1600: mov r13, qword ptr [rbp - 0x70]
    r13 = v4027;

    // 0x1428b1608: add rsi, rax
    rsi = v6099;

    // 0x1428b160f: mov rax, qword ptr [rbp - 0x80]
    rax = v2835;

    // 0x1428b161b: mov rax, r11
    rax = v5555;

    // 0x1428b1621: sub r9, rax
    r9 = v5435;

    // 0x1428b1624: mov rcx, r9
    rcx = v6160;

    // 0x1428b162b: mov r8, rdx
    r8 = v6051;

    // 0x1428b162e: add rax, rcx
    rax = v6170;

    // 0x1428b1631: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3090;

    // 0x1428b1635: sub rdx, rax
    rdx = v6184;

    // 0x1428b1638: mov r14, qword ptr [rbp - 0x88]
    r14 = v4109;

    // 0x1428b1643: add rcx, rdx
    rcx = v6196;

    // 0x1428b1646: sub r9, rcx
    r9 = v6160;

    // 0x1428b1649: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5476;

    // 0x1428b164d: sub rcx, rax
    rcx = v6216;

    // 0x1428b1650: add rax, rdx
    rax = v6196;

    // 0x1428b1653: sub rcx, rdx
    rcx = v6218;

    // 0x1428b1656: mov rdx, r9
    rdx = v6208;

    // 0x1428b1659: mov r12, qword ptr [rbp - 0x30]
    r12 = v3354;

    // 0x1428b1661: add rax, rdx
    rax = v6246;

    // 0x1428b1664: sub rcx, rdx
    rcx = v6234;

    // 0x1428b1667: sub r9, rdx
    r9 = v6208;

    // 0x1428b166a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4087;

    // 0x1428b1672: add rax, rcx
    rax = v6276;

    // 0x1428b1675: sub r9, rcx
    r9 = v6266;

    // 0x1428b1678: mov r15, r8
    r15 = v6174;

    // 0x1428b167b: or r15, rdx
    r15 = v6274;

    // 0x1428b167e: or r15, r14
    r15 = v6194;

    // 0x1428b1681: or r15, r12
    r15 = v6244;

    // 0x1428b1684: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4058;

    // 0x1428b168b: or r15, rcx
    r15 = v6319;

    // 0x1428b168e: or rcx, r13
    rcx = v6107;

    // 0x1428b1695: add r9, rax
    r9 = v6280;

    // 0x1428b1698: mov r12, qword ptr [rbp - 0x60]
    r12 = v4188;

    // 0x1428b16a5: mov rax, qword ptr [rbp - 0x68]
    rax = v5502;

    // 0x1428b16a9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5437;

    // 0x1428b16b0: sub rdx, rax
    rdx = t99;

    // 0x1428b16b3: or r15, r13
    r15 = v6107;

    // 0x1428b16ba: add rdx, rax
    rdx = v6371;

    // 0x1428b16c2: mov rax, qword ptr [rbp - 0xe8]
    rax = v4628;

    // 0x1428b16db: mov r13, qword ptr [rbp - 0x110]
    r13 = v4143;

    // 0x1428b16e2: imul rax, r13
    rax = v6426;

    // 0x1428b16f3: imul rdx, qword ptr [rbp - 0xf0]
    rdx = v4386;

    // 0x1428b1703: mov rax, r11
    rax = v5555;

    // 0x1428b1706: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5450;

    // 0x1428b170d: or rax, r9
    rax = v6461;

    // 0x1428b1710: lea rsi, [r11 + r9]
    rsi = v6461;

    // 0x1428b1714: mov rdi, rsi
    rdi = v6470;

    // 0x1428b1724: mov rax, r9
    rax = v6461;

    // 0x1428b1727: and rax, rdx
    rax = t100;

    // 0x1428b172a: and rdi, rdx
    rdi = t101;

    // 0x1428b172d: shr r9, 0x2a
    r9 = t102;

    // 0x1428b1738: or r10d, r9d
    r10 = t103;

    // 0x1428b173e: adc r11d, r9d
    r11 = t104;

    // 0x1428b1747: sbb r11d, r10d
    r11 = t105;

    // 0x1428b174a: shl r11, 0x2a
    r11 = t106;

    // 0x1428b174e: or r11, rsi
    r11 = v6565;

    // 0x1428b1751: mov rax, qword ptr [rbp - 0xb8]
    rax = v5463;

    // 0x1428b1758: sub rax, r11
    rax = t107;

    // 0x1428b175f: add rax, r11
    rax = v6572;

    // 0x1428b176a: mov r9, qword ptr [rbp - 0x58]
    r9 = v2818;

    // 0x1428b178e: add rax, r9
    rax = v6612;

    // 0x1428b1791: mov rdi, rsi
    rdi = v6626;

    // 0x1428b1794: sub rdi, r9
    rdi = v6638;

    // 0x1428b1797: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5160;

    // 0x1428b179e: add r9, rdi
    r9 = v6648;

    // 0x1428b17a1: add rdi, rbx
    rdi = v5603;

    // 0x1428b17a8: add rax, r9
    rax = v6666;

    // 0x1428b17ab: sub rsi, r9
    rsi = v6626;

    // 0x1428b17ae: sub rdi, r9
    rdi = v6658;

    // 0x1428b17b1: mov r9, rsi
    r9 = v6678;

    // 0x1428b17b4: mov r8, qword ptr [rbp - 0x30]
    r8 = v3354;

    // 0x1428b17bc: add rax, r9
    rax = v6698;

    // 0x1428b17bf: sub rdi, r9
    rdi = v6686;

    // 0x1428b17c2: sub rsi, r9
    rsi = v6678;

    // 0x1428b17ca: add rax, rdi
    rax = v6726;

    // 0x1428b17cd: sub rsi, rdi
    rsi = v6718;

    // 0x1428b17d4: add rsi, rax
    rsi = v6730;

    // 0x1428b1840: mov r11, qword ptr [rbp - 0x80]
    r11 = v2835;

    // 0x1428b1864: shl rsi, cl
    rsi = v6934;

    // 0x1428b1869: mov rcx, rsi
    rcx = v6978;

    // 0x1428b1882: or rcx, rsi
    rcx = v6989;

    // 0x1428b1885: mov rax, qword ptr [rbp - 0x18]
    rax = v5476;

    // 0x1428b1889: sub rax, rcx
    rax = t108;

    // 0x1428b1890: add rax, rcx
    rax = v7033;

    // 0x1428b189b: mov rax, r11
    rax = v6923;

    // 0x1428b18a3: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5489;

    // 0x1428b18aa: add eax, esi
    rax = t109;

    // 0x1428b18ac: add eax, 0x47cc0398
    rax = t110;

    // 0x1428b18bb: imul rcx, rax
    rcx = t111;

    // 0x1428b18c9: imul rdx, rax
    rdx = t112;

    // 0x1428b18cd: add rdx, rsi
    rdx = t113;

    // 0x1428b18d0: imul rdx, r13
    rdx = v7114;

    // 0x1428b18d4: add rdx, rcx
    rdx = t114;

    // 0x1428b18e9: imul rax, r13
    rax = v7145;

    // 0x1428b18fa: imul rcx, qword ptr [rbp - 0x118]
    rcx = v2831;

    // 0x1428b1914: imul rax, r13
    rax = v7176;

    // 0x1428b1925: imul rcx, qword ptr [rbp - 0x68]
    rcx = v5502;

    // 0x1428b1932: mov rax, qword ptr [rbp - 0xd8]
    rax = v5515;

    // 0x1428b1939: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5567;

    // 0x1428b193d: sub rax, rcx
    rax = v7207;

    // 0x1428b1944: add rax, rcx
    rax = v7209;

    // 0x1428b1959: add rax, qword ptr [rbp - 0x20]
    rax = t115;

    // 0x1428b196b: sub rcx, rax
    rcx = v7256;

    // 0x1428b196e: mov r10, qword ptr [rbp - 0x98]
    r10 = v4045;

    // 0x1428b1979: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5528;

    // 0x1428b1980: sub rdi, rax
    rdi = v7272;

    // 0x1428b1983: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5422;

    // 0x1428b1987: sub rdi, rcx
    rdi = v7274;

    // 0x1428b199a: add rax, rsi
    rax = v7282;

    // 0x1428b199d: add rax, rcx
    rax = v7310;

    // 0x1428b19ad: mov r15, qword ptr [rbp - 0x70]
    r15 = v4027;

    // 0x1428b19b5: add rcx, rdx
    rcx = v7328;

    // 0x1428b19c0: mov r11, qword ptr [rbp - 0x90]
    r11 = v4190;

    // 0x1428b19f5: mov r9, qword ptr [rbp - 0x28]
    r9 = v2846;

    // 0x1428b1a15: add rax, r9
    rax = v7424;

    // 0x1428b1a1c: sub r9, rax
    r9 = v7420;

    // 0x1428b1a29: add rcx, r9
    rcx = v7446;

    // 0x1428b1a30: sub r9, rcx
    r9 = v7438;

    // 0x1428b1a3d: add rdx, r9
    rdx = v7468;

    // 0x1428b1a45: sub r9, rdx
    r9 = v7460;

    // 0x1428b1a52: add rsi, r9
    rsi = v7490;

    // 0x1428b1a5d: sub r9, rsi
    r9 = v7482;

    // 0x1428b1a6a: add rdi, r9
    rdi = v7512;

    // 0x1428b1a71: sub r9, rdi
    r9 = v7504;

    // 0x1428b1a74: mov r10, r9
    r10 = v7526;

    // 0x1428b1a81: add r9, r10
    r9 = v7536;

    // 0x1428b1a88: mov r10, rbx
    r10 = v7414;

    // 0x1428b1a8b: add r10, r11
    r10 = v7361;

    // 0x1428b1a8e: add r10, rax
    r10 = v7552;

    // 0x1428b1a91: add r10, rcx
    r10 = v7560;

    // 0x1428b1a94: add r10, rdx
    r10 = v7568;

    // 0x1428b1a97: add r10, rsi
    r10 = v7576;

    // 0x1428b1a9a: add r10, rdi
    r10 = v7584;

    // 0x1428b1a9d: add r10, r9
    r10 = v7592;

    // 0x1428b1ab8: pop rbp
    rbp = v2057;

    // 0x1404385a8: mov rsp, r12
    rsp = v6347;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6339;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6394;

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
    rsi = v6413;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6593;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6750;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7054;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7126;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7161;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7192;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7223;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7658;

    // 0x14014ff7b: mov rax, rcx
    rax = v7652;

    // 0x14014ff88: mov r10, rsi
    r10 = v7786;

    // 0x14014ff8b: imul r10, r8
    r10 = t116;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7794;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t117;

    // 0x14014ff96: mov rcx, r10
    rcx = v7794;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t118;

    // 0x14014ff9d: shr rbx, cl
    rbx = t119;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7708;

    // 0x14014ffa3: xor rbx, r10
    rbx = t120;

    // 0x14014ffa6: imul rbx, r8
    rbx = t121;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t122;

    // 0x14014ffb1: or rax, r9
    rax = v7682;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t123;

    // 0x14014ffc9: neg rcx
    rcx = t124;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t125;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t126;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t127;

    // 0x14014fff8: imul rdx, rbx
    rdx = t128;

    // 0x140150003: sub r9, rdx
    r9 = t129;

    // 0x140150006: mov rdx, rax
    rdx = v7850;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t130;
    *(uint8_t*)0x7fff001fee4e = t131;
    *(uint8_t*)0x7fff001fee4d = t132;
    *(uint8_t*)0x7fff001fee4c = t133;
    *(uint8_t*)0x7fff001fee4b = t134;
    *(uint8_t*)0x7fff001fee4a = t135;
    *(uint8_t*)0x7fff001fee49 = t136;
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
    *(uint8_t*)0x7fff001fee77 = t137;
    *(uint8_t*)0x7fff001fee76 = t138;
    *(uint8_t*)0x7fff001fee75 = t139;
    *(uint8_t*)0x7fff001fee74 = t140;
    *(uint8_t*)0x7fff001fee73 = t141;
    *(uint8_t*)0x7fff001fee72 = t142;
    *(uint8_t*)0x7fff001fee71 = t143;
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
    *(uint8_t*)0x7fff001fee97 = t144;
    *(uint8_t*)0x7fff001fee96 = t145;
    *(uint8_t*)0x7fff001fee95 = t146;
    *(uint8_t*)0x7fff001fee94 = t147;
    *(uint8_t*)0x7fff001fee93 = t148;
    *(uint8_t*)0x7fff001fee92 = t149;
    *(uint8_t*)0x7fff001fee91 = t150;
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
    *(uint8_t*)0x7fff001feecf = t151;
    *(uint8_t*)0x7fff001feece = t152;
    *(uint8_t*)0x7fff001feecd = t153;
    *(uint8_t*)0x7fff001feecc = t154;
    *(uint8_t*)0x7fff001feecb = t155;
    *(uint8_t*)0x7fff001feeca = t156;
    *(uint8_t*)0x7fff001feec9 = t157;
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
    *(uint8_t*)0x7fff001fee27 = t158;
    *(uint8_t*)0x7fff001fee26 = t159;
    *(uint8_t*)0x7fff001fee25 = t160;
    *(uint8_t*)0x7fff001fee24 = t161;
    *(uint8_t*)0x7fff001fee23 = t162;
    *(uint8_t*)0x7fff001fee22 = t163;
    *(uint8_t*)0x7fff001fee21 = t164;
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
    *(uint8_t*)0x7fff001fef2f = t165;
    *(uint8_t*)0x7fff001fef2e = t166;
    *(uint8_t*)0x7fff001fef2d = t167;
    *(uint8_t*)0x7fff001fef2c = t168;
    *(uint8_t*)0x7fff001fef2b = t169;
    *(uint8_t*)0x7fff001fef2a = t170;
    *(uint8_t*)0x7fff001fef29 = t171;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t172;
    *(uint8_t*)0x7fff001fef3e = t173;
    *(uint8_t*)0x7fff001fef3d = t174;
    *(uint8_t*)0x7fff001fef3c = t175;
    *(uint8_t*)0x7fff001fef3b = t176;
    *(uint8_t*)0x7fff001fef3a = t177;
    *(uint8_t*)0x7fff001fef39 = t178;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t179;
    *(uint8_t*)0x7fff001fef46 = t180;
    *(uint8_t*)0x7fff001fef45 = t181;
    *(uint8_t*)0x7fff001fef44 = t182;
    *(uint8_t*)0x7fff001fef43 = t183;
    *(uint8_t*)0x7fff001fef42 = t184;
    *(uint8_t*)0x7fff001fef41 = t185;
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
    *(uint8_t*)0x7fff001fef67 = t186;
    *(uint8_t*)0x7fff001fef66 = t187;
    *(uint8_t*)0x7fff001fef65 = t188;
    *(uint8_t*)0x7fff001fef64 = t189;
    *(uint8_t*)0x7fff001fef63 = t190;
    *(uint8_t*)0x7fff001fef62 = t191;
    *(uint8_t*)0x7fff001fef61 = t192;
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
    *(uint8_t*)0x7fff001fef97 = t193;
    *(uint8_t*)0x7fff001fef96 = t194;
    *(uint8_t*)0x7fff001fef95 = t195;
    *(uint8_t*)0x7fff001fef94 = t196;
    *(uint8_t*)0x7fff001fef93 = t197;
    *(uint8_t*)0x7fff001fef92 = t198;
    *(uint8_t*)0x7fff001fef91 = t199;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t200;
    *(uint8_t*)0x7fff001fef9e = t201;
    *(uint8_t*)0x7fff001fef9d = t202;
    *(uint8_t*)0x7fff001fef9c = t203;
    *(uint8_t*)0x7fff001fef9b = t204;
    *(uint8_t*)0x7fff001fef9a = t205;
    *(uint8_t*)0x7fff001fef99 = t206;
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
    *(uint8_t*)0x7fff001fefb7 = t207;
    *(uint8_t*)0x7fff001fefb6 = t208;
    *(uint8_t*)0x7fff001fefb5 = t209;
    *(uint8_t*)0x7fff001fefb4 = t210;
    *(uint8_t*)0x7fff001fefb3 = t211;
    *(uint8_t*)0x7fff001fefb2 = t212;
    *(uint8_t*)0x7fff001fefb1 = t213;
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

    // 0x14041a749: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400d4f9f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400d4fad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400d4fbf: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1400d4fd4: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x1428b0b9c: push rbp
    *(uint8_t*)0x7fff001fee37 = t186;
    *(uint8_t*)0x7fff001fee36 = t187;
    *(uint8_t*)0x7fff001fee35 = t188;
    *(uint8_t*)0x7fff001fee34 = t189;
    *(uint8_t*)0x7fff001fee33 = t190;
    *(uint8_t*)0x7fff001fee32 = t191;
    *(uint8_t*)0x7fff001fee31 = t192;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428b0baf: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x1428b0bde: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2846;

    // 0x1428b0bef: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t214;
    *(uint8_t*)0x7fff001fed1e = t215;
    *(uint8_t*)0x7fff001fed1d = t216;
    *(uint8_t*)0x7fff001fed1c = t217;
    *(uint8_t*)0x7fff001fed1b = t218;
    *(uint8_t*)0x7fff001fed1a = t219;
    *(uint8_t*)0x7fff001fed19 = t220;
    *(uint64_t*)0x7fff001fed18 = v2831;

    // 0x1428b0c14: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xf1181000ca5af448;

    // 0x1428b0c3b: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t221;
    *(uint8_t*)0x7fff001fede6 = t222;
    *(uint8_t*)0x7fff001fede5 = t223;
    *(uint8_t*)0x7fff001fede4 = t224;
    *(uint8_t*)0x7fff001fede3 = t225;
    *(uint8_t*)0x7fff001fede2 = t226;
    *(uint8_t*)0x7fff001fede1 = t227;
    *(uint64_t*)0x7fff001fede0 = v2976;

    // 0x1428b0c4b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa3057c7c05fd08ec;

    // 0x1428b0c60: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8ff32812ba5235c4;

    // 0x1428b0c66: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3033;

    // 0x1428b0d01: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t228;
    *(uint8_t*)0x7fff001fedee = t229;
    *(uint8_t*)0x7fff001feded = t230;
    *(uint8_t*)0x7fff001fedec = t231;
    *(uint8_t*)0x7fff001fedeb = t232;
    *(uint8_t*)0x7fff001fedea = t233;
    *(uint8_t*)0x7fff001fede9 = t234;
    *(uint64_t*)0x7fff001fede8 = v3135;

    // 0x1428b0d15: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2958;

    // 0x1428b0d60: cmp r9, rcx
    *(bytes<0>*)<sym> = t235;

    // 0x1428b0d70: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3354;

    // 0x1428b0de6: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t236;
    *(uint8_t*)0x7fff001fedbe = t237;
    *(uint8_t*)0x7fff001fedbd = t238;
    *(uint8_t*)0x7fff001fedbc = t239;
    *(uint8_t*)0x7fff001fedbb = t240;
    *(uint8_t*)0x7fff001fedba = t241;
    *(uint8_t*)0x7fff001fedb9 = t242;
    *(uint64_t*)0x7fff001fedb8 = v3090;

    // 0x1428b0e12: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t243;
    *(uint8_t*)0x7fff001fedf6 = t244;
    *(uint8_t*)0x7fff001fedf5 = t245;
    *(uint8_t*)0x7fff001fedf4 = t246;
    *(uint8_t*)0x7fff001fedf3 = t247;
    *(uint8_t*)0x7fff001fedf2 = t248;
    *(uint8_t*)0x7fff001fedf1 = t249;
    *(uint64_t*)0x7fff001fedf0 = v3470;

    // 0x1428b0e23: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3014;

    // 0x1428b0e6f: cmp r10, rcx
    *(bytes<0>*)<sym> = t250;

    // 0x1428b0e82: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3691;

    // 0x1428b0f09: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x24;
    *(uint8_t*)0x7fff001fed36 = 0x55;
    *(uint8_t*)0x7fff001fed35 = 0x77;
    *(uint8_t*)0x7fff001fed34 = 0x1d;
    *(uint8_t*)0x7fff001fed33 = 0x75;
    *(uint8_t*)0x7fff001fed32 = 0x36;
    *(uint8_t*)0x7fff001fed31 = 0x5c;
    *(uint64_t*)0x7fff001fed30 = v3711;

    // 0x1428b0f38: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x24;
    *(uint8_t*)0x7fff001fed3e = 0x75;
    *(uint8_t*)0x7fff001fed3d = 0xb9;
    *(uint8_t*)0x7fff001fed3c = 0xb3;
    *(uint8_t*)0x7fff001fed3b = 0xec;
    *(uint8_t*)0x7fff001fed3a = 0x17;
    *(uint8_t*)0x7fff001fed39 = 0xbc;
    *(uint64_t*)0x7fff001fed38 = v3822;

    // 0x1428b0f98: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x881b41581d25ebf3;

    // 0x1428b0fac: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4027;

    // 0x1428b0fb3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4045;

    // 0x1428b0fbd: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4058;

    // 0x1428b0fd1: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4087;

    // 0x1428b0fdf: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4109;

    // 0x1428b0ff3: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4143;

    // 0x1428b1068: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v4190;

    // 0x1428b107d: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x62;
    *(uint8_t*)0x7fff001fed76 = 0xa;
    *(uint8_t*)0x7fff001fed75 = 0xa0;
    *(uint8_t*)0x7fff001fed74 = 0x40;
    *(uint8_t*)0x7fff001fed73 = 0xea;
    *(uint8_t*)0x7fff001fed72 = 0x34;
    *(uint8_t*)0x7fff001fed71 = 0x50;
    *(uint64_t*)0x7fff001fed70 = v4281;

    // 0x1428b10cf: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v4188;

    // 0x1428b10e0: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v4386;

    // 0x1428b1125: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x75;
    *(uint8_t*)0x7fff001fedb6 = 0x23;
    *(uint8_t*)0x7fff001fedb5 = 0xb8;
    *(uint8_t*)0x7fff001fedb4 = 0x9e;
    *(uint8_t*)0x7fff001fedb3 = 0x14;
    *(uint8_t*)0x7fff001fedb2 = 0x1d;
    *(uint8_t*)0x7fff001fedb1 = 0x54;
    *(uint64_t*)0x7fff001fedb0 = v2835;

    // 0x1428b117f: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t251;
    *(uint8_t*)0x7fff001fed4e = t252;
    *(uint8_t*)0x7fff001fed4d = t253;
    *(uint8_t*)0x7fff001fed4c = t254;
    *(uint8_t*)0x7fff001fed4b = t255;
    *(uint8_t*)0x7fff001fed4a = t256;
    *(uint8_t*)0x7fff001fed49 = t257;
    *(uint64_t*)0x7fff001fed48 = v4628;

    // 0x1428b11bf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4693;

    // 0x1428b11ff: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b1243: cmp r10, rdi
    *(bytes<0>*)<sym> = v4669;

    // 0x1428b124a: cmp rdx, rdi
    *(bytes<0>*)<sym> = v4720;

    // 0x1428b126e: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x21f5952;

    // 0x1428b129e: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b12a9: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x3a4f212;

    // 0x1428b12c9: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x4;
    *(uint8_t*)0x7fff001fed6e = 0x74;
    *(uint8_t*)0x7fff001fed6d = 0x9e;
    *(uint8_t*)0x7fff001fed6c = 0x42;
    *(uint8_t*)0x7fff001fed6b = 0x42;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0x59;
    *(uint64_t*)0x7fff001fed68 = v5160;

    // 0x1428b1388: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b1390: cmp rsi, rdi
    *(bytes<0>*)<sym> = v5360;

    // 0x1428b139a: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x6e;
    *(uint8_t*)0x7fff001fee26 = 0xc;
    *(uint8_t*)0x7fff001fee25 = 0x3c;
    *(uint8_t*)0x7fff001fee24 = 0x18;
    *(uint8_t*)0x7fff001fee23 = 0xad;
    *(uint8_t*)0x7fff001fee22 = 0x32;
    *(uint8_t*)0x7fff001fee21 = 0xe6;
    *(uint64_t*)0x7fff001fee20 = v5422;

    // 0x1428b13a6: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t258;
    *(uint8_t*)0x7fff001fed8e = t259;
    *(uint8_t*)0x7fff001fed8d = t260;
    *(uint8_t*)0x7fff001fed8c = t261;
    *(uint8_t*)0x7fff001fed8b = t262;
    *(uint8_t*)0x7fff001fed8a = t263;
    *(uint8_t*)0x7fff001fed89 = t264;
    *(uint64_t*)0x7fff001fed88 = v5437;

    // 0x1428b13b1: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t265;
    *(uint8_t*)0x7fff001fed86 = t266;
    *(uint8_t*)0x7fff001fed85 = t267;
    *(uint8_t*)0x7fff001fed84 = t268;
    *(uint8_t*)0x7fff001fed83 = t269;
    *(uint8_t*)0x7fff001fed82 = t270;
    *(uint8_t*)0x7fff001fed81 = t271;
    *(uint64_t*)0x7fff001fed80 = v5450;

    // 0x1428b13bf: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t272;
    *(uint8_t*)0x7fff001fed7e = t273;
    *(uint8_t*)0x7fff001fed7d = t274;
    *(uint8_t*)0x7fff001fed7c = t275;
    *(uint8_t*)0x7fff001fed7b = t276;
    *(uint8_t*)0x7fff001fed7a = t277;
    *(uint8_t*)0x7fff001fed79 = t278;
    *(uint64_t*)0x7fff001fed78 = v5463;

    // 0x1428b13cd: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t279;
    *(uint8_t*)0x7fff001fee1e = t280;
    *(uint8_t*)0x7fff001fee1d = t281;
    *(uint8_t*)0x7fff001fee1c = t282;
    *(uint8_t*)0x7fff001fee1b = t283;
    *(uint8_t*)0x7fff001fee1a = t284;
    *(uint8_t*)0x7fff001fee19 = t285;
    *(uint64_t*)0x7fff001fee18 = v5476;

    // 0x1428b13d8: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t286;
    *(uint8_t*)0x7fff001fed66 = t287;
    *(uint8_t*)0x7fff001fed65 = t288;
    *(uint8_t*)0x7fff001fed64 = t289;
    *(uint8_t*)0x7fff001fed63 = t290;
    *(uint8_t*)0x7fff001fed62 = t291;
    *(uint8_t*)0x7fff001fed61 = t292;
    *(uint64_t*)0x7fff001fed60 = v5489;

    // 0x1428b13e6: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t293;
    *(uint8_t*)0x7fff001fedce = t294;
    *(uint8_t*)0x7fff001fedcd = t295;
    *(uint8_t*)0x7fff001fedcc = t296;
    *(uint8_t*)0x7fff001fedcb = t297;
    *(uint8_t*)0x7fff001fedca = t298;
    *(uint8_t*)0x7fff001fedc9 = t299;
    *(uint64_t*)0x7fff001fedc8 = v5502;

    // 0x1428b13f1: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t300;
    *(uint8_t*)0x7fff001fed5e = t301;
    *(uint8_t*)0x7fff001fed5d = t302;
    *(uint8_t*)0x7fff001fed5c = t303;
    *(uint8_t*)0x7fff001fed5b = t304;
    *(uint8_t*)0x7fff001fed5a = t305;
    *(uint8_t*)0x7fff001fed59 = t306;
    *(uint64_t*)0x7fff001fed58 = v5515;

    // 0x1428b13ff: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x7d;
    *(uint8_t*)0x7fff001fed56 = 0x14;
    *(uint8_t*)0x7fff001fed55 = 0x77;
    *(uint8_t*)0x7fff001fed54 = 0x58;
    *(uint8_t*)0x7fff001fed53 = 0x14;
    *(uint8_t*)0x7fff001fed52 = 0x5c;
    *(uint8_t*)0x7fff001fed51 = 0xc6;
    *(uint64_t*)0x7fff001fed50 = v5528;

    // 0x1428b1417: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1428b1440: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5567;

    // 0x1428b14a4: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5648;

    // 0x1428b14d8: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t307;
    *(uint8_t*)0x7fff001fee16 = t308;
    *(uint8_t*)0x7fff001fee15 = t309;
    *(uint8_t*)0x7fff001fee14 = t310;
    *(uint8_t*)0x7fff001fee13 = t311;
    *(uint8_t*)0x7fff001fee12 = t312;
    *(uint8_t*)0x7fff001fee11 = t313;
    *(uint64_t*)0x7fff001fee10 = v5762;

    // 0x1428b15a4: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0xc4;
    *(uint8_t*)0x7fff001fedee = 0xbe;
    *(uint8_t*)0x7fff001feded = 0x96;
    *(uint8_t*)0x7fff001fedec = 0x82;
    *(uint8_t*)0x7fff001fedeb = 0x13;
    *(uint8_t*)0x7fff001fedea = 0xdb;
    *(uint8_t*)0x7fff001fede9 = 0x29;
    *(uint64_t*)0x7fff001fede8 = v5975;

    // 0x1428b160b: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x96;
    *(uint8_t*)0x7fff001fedf6 = 0x89;
    *(uint8_t*)0x7fff001fedf5 = 0x73;
    *(uint8_t*)0x7fff001fedf4 = 0xc0;
    *(uint8_t*)0x7fff001fedf3 = 0x49;
    *(uint8_t*)0x7fff001fedf2 = 0xb2;
    *(uint8_t*)0x7fff001fedf1 = 0xec;
    *(uint64_t*)0x7fff001fedf0 = v6113;

    // 0x1428b169c: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0x96;
    *(uint8_t*)0x7fff001fee46 = 0x89;
    *(uint8_t*)0x7fff001fee45 = 0x73;
    *(uint8_t*)0x7fff001fee44 = 0xc0;
    *(uint8_t*)0x7fff001fee43 = 0x49;
    *(uint8_t*)0x7fff001fee42 = 0xb2;
    *(uint8_t*)0x7fff001fee41 = 0xec;
    *(uint64_t*)0x7fff001fee40 = v6113;

    // 0x1428b16a0: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6339;

    // 0x1428b16bd: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t314;
    *(uint8_t*)0x7fff001fee76 = t315;
    *(uint8_t*)0x7fff001fee75 = t316;
    *(uint8_t*)0x7fff001fee74 = t317;
    *(uint8_t*)0x7fff001fee73 = t318;
    *(uint8_t*)0x7fff001fee72 = t319;
    *(uint8_t*)0x7fff001fee71 = t320;
    *(uint64_t*)0x7fff001fee70 = v6394;

    // 0x1428b16c9: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t321;
    *(uint8_t*)0x7fff001feece = t322;
    *(uint8_t*)0x7fff001feecd = t323;
    *(uint8_t*)0x7fff001feecc = t324;
    *(uint8_t*)0x7fff001feecb = t325;
    *(uint8_t*)0x7fff001feeca = t326;
    *(uint8_t*)0x7fff001feec9 = t327;
    *(uint64_t*)0x7fff001feec8 = v6413;

    // 0x1428b16fb: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6444;

    // 0x1428b1738: or r10d, r9d
    *(bytes<0>*)<sym> = t328;

    // 0x1428b173b: cmp rdi, rax
    *(bytes<0>*)<sym> = t329;

    // 0x1428b173e: adc r11d, r9d
    *(bytes<0>*)<sym> = t330;

    // 0x1428b1744: cmp rdi, rsi
    *(bytes<0>*)<sym> = v6493;

    // 0x1428b1747: sbb r11d, r10d
    *(bytes<0>*)<sym> = t331;

    // 0x1428b1762: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t332;
    *(uint8_t*)0x7fff001fef2e = t333;
    *(uint8_t*)0x7fff001fef2d = t334;
    *(uint8_t*)0x7fff001fef2c = t335;
    *(uint8_t*)0x7fff001fef2b = t336;
    *(uint8_t*)0x7fff001fef2a = t337;
    *(uint8_t*)0x7fff001fef29 = t338;
    *(uint64_t*)0x7fff001fef28 = v6593;

    // 0x1428b17d7: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6750;

    // 0x1428b17f2: cmp al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b17fb: cmp dil, al
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1428b1812: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b1824: cmp sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b182f: cmp r10b, sil
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1428b1878: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428b1893: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7054;

    // 0x1428b18aa: add eax, esi
    *(bytes<0>*)<sym> = t339;

    // 0x1428b18ac: add eax, 0x47cc0398
    *(bytes<0>*)<sym> = t340;

    // 0x1428b18d7: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t341;
    *(uint8_t*)0x7fff001fef46 = t342;
    *(uint8_t*)0x7fff001fef45 = t343;
    *(uint8_t*)0x7fff001fef44 = t344;
    *(uint8_t*)0x7fff001fef43 = t345;
    *(uint8_t*)0x7fff001fef42 = t346;
    *(uint8_t*)0x7fff001fef41 = t347;
    *(uint64_t*)0x7fff001fef40 = v7126;

    // 0x1428b1902: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t348;
    *(uint8_t*)0x7fff001fef66 = t349;
    *(uint8_t*)0x7fff001fef65 = t350;
    *(uint8_t*)0x7fff001fef64 = t351;
    *(uint8_t*)0x7fff001fef63 = t352;
    *(uint8_t*)0x7fff001fef62 = t353;
    *(uint8_t*)0x7fff001fef61 = t354;
    *(uint64_t*)0x7fff001fef60 = v7161;

    // 0x1428b192a: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t355;
    *(uint8_t*)0x7fff001fef96 = t356;
    *(uint8_t*)0x7fff001fef95 = t357;
    *(uint8_t*)0x7fff001fef94 = t358;
    *(uint8_t*)0x7fff001fef93 = t359;
    *(uint8_t*)0x7fff001fef92 = t360;
    *(uint8_t*)0x7fff001fef91 = t361;
    *(uint64_t*)0x7fff001fef90 = v7192;

    // 0x1428b1947: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7223;

    // 0x1428b19b8: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7342;

    // 0x1428b19db: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7381;

    // 0x1404385ab: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x85;
    *(uint64_t*)0x7fff001fee38 = 0x1404385b0;

    // 0x1404385b8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x85;
    *(uint64_t*)0x7fff001feff8 = 0x1404385bc;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t362;
    *(uint8_t*)0x7fff001feff6 = t363;
    *(uint8_t*)0x7fff001feff5 = t364;
    *(uint8_t*)0x7fff001feff4 = t365;
    *(uint8_t*)0x7fff001feff3 = t366;
    *(uint8_t*)0x7fff001feff2 = t367;
    *(uint8_t*)0x7fff001feff1 = t368;
    *(uint64_t*)0x7fff001feff0 = v7664;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t369;
    *(uint8_t*)0x7fff001fefee = t370;
    *(uint8_t*)0x7fff001fefed = t371;
    *(uint8_t*)0x7fff001fefec = t372;
    *(uint8_t*)0x7fff001fefeb = t373;
    *(uint8_t*)0x7fff001fefea = t374;
    *(uint8_t*)0x7fff001fefe9 = t375;
    *(uint64_t*)0x7fff001fefe8 = v7672;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t376;
    *(uint8_t*)0x7fff001fefe6 = t377;
    *(uint8_t*)0x7fff001fefe5 = t378;
    *(uint8_t*)0x7fff001fefe4 = t379;
    *(uint8_t*)0x7fff001fefe3 = t380;
    *(uint8_t*)0x7fff001fefe2 = t381;
    *(uint8_t*)0x7fff001fefe1 = t382;
    *(uint64_t*)0x7fff001fefe0 = v7704;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t383;
    *(uint8_t*)0x7fff001fefde = t384;
    *(uint8_t*)0x7fff001fefdd = t385;
    *(uint8_t*)0x7fff001fefdc = t386;
    *(uint8_t*)0x7fff001fefdb = t387;
    *(uint8_t*)0x7fff001fefda = t388;
    *(uint8_t*)0x7fff001fefd9 = t389;
    *(uint64_t*)0x7fff001fefd8 = v7702;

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
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;
```
