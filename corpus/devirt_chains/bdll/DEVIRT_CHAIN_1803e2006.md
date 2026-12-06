# Devirtualized pseudocode — chain bdll_1803e2006

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e2006` |
| seed | `0x83c28295653f2011` |
| insns_emulated | `3557` |
| expected_insns | `866` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681ad7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 868 |
| raw mem_writes | 6359 |
| stmts after lifting | 2195 |
| constant-only writes before fold | 1318 |
| constant-only writes after fold  | 1318 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 732 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x2
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681ad9
```

## CSE common sub-expressions

```
    t1 = (v3646 - v3648)
    t2 = (v3664 & v3662)
    t3 = (0x50 + v2985)
    t4 = (v3673 & v3662)
    t5 = (v3682 >> 0x25)
    t6 = zext<?>(v3699)
    t7 = zext<?>(v3702)
    t8 = (v3703 << 0x25)
    t9 = (v3675 - v3612)
   t10 = (v3718 + v3711)
   t11 = (v2985 + 0x48)
   t12 = (v3734 & v3662)
   t13 = zext<?>(v3761)
   t14 = (v3762 << 0x25)
   t15 = (v3742 - v3612)
   t16 = (v3790 + v3783)
   t17 = zext<?>(v4129)
   t18 = zext<?>(v4132)
   t19 = zext<?>(v4140)
   t20 = zext<?>(v4149)
   t21 = (v4157 >> 0x16)
   t22 = zext<?>(v4168)
   t23 = zext<?>(v4171)
   t24 = zext<?>(v4187)
   t25 = (v4188 << 0x16)
   t26 = (v4150 | v4198)
   t27 = zext<?>(v4212)
   t28 = (v4220 >> 0x2c)
   t29 = zext<?>(v4237)
   t30 = (v4238 << 0x2c)
   t31 = (v4205 & v4253)
   t32 = (v4255 | v4246)
   t33 = (v4288 - v4262)
   t34 = (v4280 + v4290)
   t35 = (v4312 - v4262)
   t36 = (v4958 - v4262)
   t37 = (v4960 + v4951)
   t38 = (v4999 + v4991)
   t39 = (v5110 ^ v5106)
   t40 = (v5112 * v5106)
   t41 = (v5123 >> 0x3c)
   t42 = (v5132 >> 0x20)
   t43 = (v5134 >> (zext<64>(extract<7:0>(v5125)) & 0x3f))
   t44 = (v5141 ^ v5119)
   t45 = (v5157 ^ v5155)
   t46 = (v5159 * v5155)
   t47 = (v5170 >> 0x3c)
   t48 = (v5179 >> 0x20)
   t49 = (v5181 >> (zext<64>(extract<7:0>(v5172)) & 0x3f))
   t50 = (v5148 * v5106)
   t51 = (v5188 ^ v5166)
   t52 = (v5199 * v5155)
   t53 = (v5195 ^ v5206)
   t54 = (v5219 ^ v5217)
   t55 = (v5221 * v5217)
   t56 = (v5232 >> 0x3c)
   t57 = (v5241 >> 0x20)
   t58 = (v5243 >> (zext<64>(extract<7:0>(v5234)) & 0x3f))
   t59 = (v5257 ^ v5210)
   t60 = (v5250 ^ v5228)
   t61 = (v5266 * v5217)
   t62 = (v5273 ^ v5206)
   t63 = (v5284 ^ v5277)
   t64 = (v5286 | v5259)
   t65 = (v5108 ^ v5300)
   t66 = (v5302 * v5300)
   t67 = (v5313 >> 0x3c)
   t68 = (v5322 >> 0x20)
   t69 = (v5324 >> (zext<64>(extract<7:0>(v5315)) & 0x3f))
   t70 = (v5331 ^ v5309)
   t71 = (v5338 * v5300)
   t72 = (v5345 ^ v5206)
   t73 = (v5356 ^ v5349)
   t74 = (v5358 | v5293)
   t75 = concat(0x0, ((v5395 == 0) ? 0x1 : 0x0))
   t76 = (v5943 - v5916)
   t77 = (v5945 - v5939)
   t78 = (v5981 - v5983)
   t79 = (v6024 + v5983)
   t80 = (v5983 - v6036)
   t81 = (v6038 - v3838)
   t82 = (v6054 + v6046)
   t83 = (v6242 - v6244)
   t84 = (v6649 - v6647)
   t85 = (v6686 - v6684)
   t86 = (v6696 + v6684)
   t87 = (v6721 - v6723)
   t88 = (v6733 + v6723)
   t89 = (v6745 * v6747)
   t90 = (v7357 * v7355)
   t91 = (v7363 >> 0x20)
   t92 = (v7372 >> 0x3c)
   t93 = (v7365 >> (zext<64>(extract<7:0>(v7374)) & 0x3f))
   t94 = (v7359 ^ v7381)
   t95 = (v7419 * v7355)
   t96 = (v7426 ^ v7193)
   t97 = (v7481 * v7430)
   t98 = (v7487 ^ v7483)
   t99 = zext<?>(v7509)
  t100 = (v7519 * v7430)
  t101 = (v7525 ^ v7521)
  t102 = (((~(v7574) & ~(v7578)) == 1) ? v7527 : v7570)
  t103 = (v7582 * v7430)
  t104 = (v7588 ^ v7193)
  t105 = (v7601 ^ v7584)
  t106 = (v7615 * v7430)
  t107 = (v7621 - v7617)
  t108 = extract<63:56>(v2059)
  t109 = extract<55:48>(v2059)
  t110 = extract<47:40>(v2059)
  t111 = extract<39:32>(v2059)
  t112 = extract<31:24>(v2059)
  t113 = extract<23:16>(v2059)
  t114 = extract<15:8>(v2059)
  t115 = extract<63:56>(v2050)
  t116 = extract<55:48>(v2050)
  t117 = extract<47:40>(v2050)
  t118 = extract<39:32>(v2050)
  t119 = extract<31:24>(v2050)
  t120 = extract<23:16>(v2050)
  t121 = extract<15:8>(v2050)
  t122 = extract<63:56>(v2056)
  t123 = extract<55:48>(v2056)
  t124 = extract<47:40>(v2056)
  t125 = extract<39:32>(v2056)
  t126 = extract<31:24>(v2056)
  t127 = extract<23:16>(v2056)
  t128 = extract<15:8>(v2056)
  t129 = extract<63:56>(v2048)
  t130 = extract<55:48>(v2048)
  t131 = extract<47:40>(v2048)
  t132 = extract<39:32>(v2048)
  t133 = extract<31:24>(v2048)
  t134 = extract<23:16>(v2048)
  t135 = extract<15:8>(v2048)
  t136 = extract<63:56>(v2049)
  t137 = extract<55:48>(v2049)
  t138 = extract<47:40>(v2049)
  t139 = extract<39:32>(v2049)
  t140 = extract<31:24>(v2049)
  t141 = extract<23:16>(v2049)
  t142 = extract<15:8>(v2049)
  t143 = extract<63:56>(v2055)
  t144 = extract<55:48>(v2055)
  t145 = extract<47:40>(v2055)
  t146 = extract<39:32>(v2055)
  t147 = extract<31:24>(v2055)
  t148 = extract<23:16>(v2055)
  t149 = extract<15:8>(v2055)
  t150 = extract<63:56>(v2054)
  t151 = extract<55:48>(v2054)
  t152 = extract<47:40>(v2054)
  t153 = extract<39:32>(v2054)
  t154 = extract<31:24>(v2054)
  t155 = extract<23:16>(v2054)
  t156 = extract<15:8>(v2054)
  t157 = extract<63:56>(v2051)
  t158 = extract<55:48>(v2051)
  t159 = extract<47:40>(v2051)
  t160 = extract<39:32>(v2051)
  t161 = extract<31:24>(v2051)
  t162 = extract<23:16>(v2051)
  t163 = extract<15:8>(v2051)
  t164 = extract<63:56>(v2247)
  t165 = extract<55:48>(v2247)
  t166 = extract<47:40>(v2247)
  t167 = extract<39:32>(v2247)
  t168 = extract<31:24>(v2247)
  t169 = extract<23:16>(v2247)
  t170 = extract<15:8>(v2247)
  t171 = extract<63:56>(v2058)
  t172 = extract<55:48>(v2058)
  t173 = extract<47:40>(v2058)
  t174 = extract<39:32>(v2058)
  t175 = extract<31:24>(v2058)
  t176 = extract<23:16>(v2058)
  t177 = extract<15:8>(v2058)
  t178 = extract<63:56>(v2053)
  t179 = extract<55:48>(v2053)
  t180 = extract<47:40>(v2053)
  t181 = extract<39:32>(v2053)
  t182 = extract<31:24>(v2053)
  t183 = extract<23:16>(v2053)
  t184 = extract<15:8>(v2053)
  t185 = extract<63:56>(v2057)
  t186 = extract<55:48>(v2057)
  t187 = extract<47:40>(v2057)
  t188 = extract<39:32>(v2057)
  t189 = extract<31:24>(v2057)
  t190 = extract<23:16>(v2057)
  t191 = extract<15:8>(v2057)
  t192 = extract<63:56>(v2805)
  t193 = extract<55:48>(v2805)
  t194 = extract<47:40>(v2805)
  t195 = extract<39:32>(v2805)
  t196 = extract<31:24>(v2805)
  t197 = extract<23:16>(v2805)
  t198 = extract<15:8>(v2805)
  t199 = extract<63:56>(v2818)
  t200 = extract<55:48>(v2818)
  t201 = extract<47:40>(v2818)
  t202 = extract<39:32>(v2818)
  t203 = extract<31:24>(v2818)
  t204 = extract<23:16>(v2818)
  t205 = extract<15:8>(v2818)
  t206 = extract<63:56>(v2957)
  t207 = extract<55:48>(v2957)
  t208 = extract<47:40>(v2957)
  t209 = extract<39:32>(v2957)
  t210 = extract<31:24>(v2957)
  t211 = extract<23:16>(v2957)
  t212 = extract<15:8>(v2957)
  t213 = extract<63:56>(v2970)
  t214 = extract<55:48>(v2970)
  t215 = extract<47:40>(v2970)
  t216 = extract<39:32>(v2970)
  t217 = extract<31:24>(v2970)
  t218 = extract<23:16>(v2970)
  t219 = extract<15:8>(v2970)
  t220 = extract<63:56>(v2987)
  t221 = extract<55:48>(v2987)
  t222 = extract<47:40>(v2987)
  t223 = extract<39:32>(v2987)
  t224 = extract<31:24>(v2987)
  t225 = extract<23:16>(v2987)
  t226 = extract<15:8>(v2987)
  t227 = extract<63:56>(v3000)
  t228 = extract<55:48>(v3000)
  t229 = extract<47:40>(v3000)
  t230 = extract<39:32>(v3000)
  t231 = extract<31:24>(v3000)
  t232 = extract<23:16>(v3000)
  t233 = extract<15:8>(v3000)
  t234 = extract<63:56>(v3017)
  t235 = extract<55:48>(v3017)
  t236 = extract<47:40>(v3017)
  t237 = extract<39:32>(v3017)
  t238 = extract<31:24>(v3017)
  t239 = extract<23:16>(v3017)
  t240 = extract<15:8>(v3017)
  t241 = extract<63:56>(v2983)
  t242 = extract<55:48>(v2983)
  t243 = extract<47:40>(v2983)
  t244 = extract<39:32>(v2983)
  t245 = extract<31:24>(v2983)
  t246 = extract<23:16>(v2983)
  t247 = extract<15:8>(v2983)
  t248 = extract<63:56>(v2985)
  t249 = extract<55:48>(v2985)
  t250 = extract<47:40>(v2985)
  t251 = extract<39:32>(v2985)
  t252 = extract<31:24>(v2985)
  t253 = extract<23:16>(v2985)
  t254 = extract<15:8>(v2985)
  t255 = extract<63:56>(v3015)
  t256 = extract<55:48>(v3015)
  t257 = extract<47:40>(v3015)
  t258 = extract<39:32>(v3015)
  t259 = extract<31:24>(v3015)
  t260 = extract<23:16>(v3015)
  t261 = extract<15:8>(v3015)
  t262 = extract<63:56>(v3043)
  t263 = extract<55:48>(v3043)
  t264 = extract<47:40>(v3043)
  t265 = extract<39:32>(v3043)
  t266 = extract<31:24>(v3043)
  t267 = extract<23:16>(v3043)
  t268 = extract<15:8>(v3043)
  t269 = (v3675 - v3666)
  t270 = extract<31:0>(v3684)
  t271 = (v3699 + zext<?>(v3693))
  t272 = (v3742 - v3666)
  t273 = (extract<31:0>(v3684) + zext<?>(v3755))
  t274 = extract<31:0>(v4127)
  t275 = (v4129 & 0x3fffff)
  t276 = (extract<31:0>(v3819) + 0x8)
  t277 = (v4140 & 0x3fffff)
  t278 = extract<31:0>(v4161)
  t279 = (v4168 & 0x3fffff)
  t280 = (v4149 - v4132)
  t281 = (extract<31:0>(v4161) + zext<?>(v4181))
  t282 = (v4187 & 0x3fffff)
  t283 = (v4212 - v4171)
  t284 = (extract<31:0>(v4222) + zext<?>(v4231))
  t285 = extract<63:56>(v6028)
  t286 = extract<55:48>(v6028)
  t287 = extract<47:40>(v6028)
  t288 = extract<39:32>(v6028)
  t289 = extract<31:24>(v6028)
  t290 = extract<23:16>(v6028)
  t291 = extract<15:8>(v6028)
  t292 = extract<63:56>(v6258)
  t293 = extract<55:48>(v6258)
  t294 = extract<47:40>(v6258)
  t295 = extract<39:32>(v6258)
  t296 = extract<31:24>(v6258)
  t297 = extract<23:16>(v6258)
  t298 = extract<15:8>(v6258)
  t299 = extract<63:56>(v6665)
  t300 = extract<55:48>(v6665)
  t301 = extract<47:40>(v6665)
  t302 = extract<39:32>(v6665)
  t303 = extract<31:24>(v6665)
  t304 = extract<23:16>(v6665)
  t305 = extract<15:8>(v6665)
  t306 = extract<63:56>(v6702)
  t307 = extract<55:48>(v6702)
  t308 = extract<47:40>(v6702)
  t309 = extract<39:32>(v6702)
  t310 = extract<31:24>(v6702)
  t311 = extract<23:16>(v6702)
  t312 = extract<15:8>(v6702)
  t313 = extract<63:56>(v6737)
  t314 = extract<55:48>(v6737)
  t315 = extract<47:40>(v6737)
  t316 = extract<39:32>(v6737)
  t317 = extract<31:24>(v6737)
  t318 = extract<23:16>(v6737)
  t319 = extract<15:8>(v6737)
  t320 = extract<63:56>(v6759)
  t321 = extract<55:48>(v6759)
  t322 = extract<47:40>(v6759)
  t323 = extract<39:32>(v6759)
  t324 = extract<31:24>(v6759)
  t325 = extract<23:16>(v6759)
  t326 = extract<15:8>(v6759)
  t327 = extract<63:56>(v7187)
  t328 = extract<55:48>(v7187)
  t329 = extract<47:40>(v7187)
  t330 = extract<39:32>(v7187)
  t331 = extract<31:24>(v7187)
  t332 = extract<23:16>(v7187)
  t333 = extract<15:8>(v7187)
  t334 = extract<63:56>(v7191)
  t335 = extract<55:48>(v7191)
  t336 = extract<47:40>(v7191)
  t337 = extract<39:32>(v7191)
  t338 = extract<31:24>(v7191)
  t339 = extract<23:16>(v7191)
  t340 = extract<15:8>(v7191)
  t341 = extract<63:56>(v7211)
  t342 = extract<55:48>(v7211)
  t343 = extract<47:40>(v7211)
  t344 = extract<39:32>(v7211)
  t345 = extract<31:24>(v7211)
  t346 = extract<23:16>(v7211)
  t347 = extract<15:8>(v7211)
  t348 = extract<63:56>(v7207)
  t349 = extract<55:48>(v7207)
  t350 = extract<47:40>(v7207)
  t351 = extract<39:32>(v7207)
  t352 = extract<31:24>(v7207)
  t353 = extract<23:16>(v7207)
  t354 = extract<15:8>(v7207)
  t355 = extract<63:56>(v7165)
  t356 = extract<55:48>(v7165)
  t357 = extract<47:40>(v7165)
  t358 = extract<39:32>(v7165)
  t359 = extract<31:24>(v7165)
  t360 = extract<23:16>(v7165)
  t361 = extract<15:8>(v7165)
  t362 = extract<63:56>(v7221)
  t363 = extract<55:48>(v7221)
  t364 = extract<47:40>(v7221)
  t365 = extract<39:32>(v7221)
  t366 = extract<31:24>(v7221)
  t367 = extract<23:16>(v7221)
  t368 = extract<15:8>(v7221)
  t369 = extract<63:56>(v7199)
  t370 = extract<55:48>(v7199)
  t371 = extract<47:40>(v7199)
  t372 = extract<39:32>(v7199)
  t373 = extract<31:24>(v7199)
  t374 = extract<23:16>(v7199)
  t375 = extract<15:8>(v7199)
  t376 = extract<63:56>(v7347)
  t377 = extract<55:48>(v7347)
  t378 = extract<47:40>(v7347)
  t379 = extract<39:32>(v7347)
  t380 = extract<31:24>(v7347)
  t381 = extract<23:16>(v7347)
  t382 = extract<15:8>(v7347)
  t383 = extract<31:0>(v7489)
  t384 = -(v7536)
  t385 = extract<63:56>(v7193)
  t386 = extract<55:48>(v7193)
  t387 = extract<47:40>(v7193)
  t388 = extract<39:32>(v7193)
  t389 = extract<31:24>(v7193)
  t390 = extract<23:16>(v7193)
  t391 = extract<15:8>(v7193)
  t392 = extract<7:0>(v7617)
  t393 = (0x2 * extract<7:0>(v7617))
  t394 = (0x3 * extract<7:0>(v7617))
  t395 = (0x4 * extract<7:0>(v7617))
  t396 = (0x5 * extract<7:0>(v7617))
  t397 = (0x6 * extract<7:0>(v7617))
  t398 = (0x7 * extract<7:0>(v7617))
  t399 = (0x8 * extract<7:0>(v7617))
  t400 = (0x9 * extract<7:0>(v7617))
  t401 = (0xa * extract<7:0>(v7617))
  t402 = (0xb * extract<7:0>(v7617))
  t403 = (0xc * extract<7:0>(v7617))
  t404 = (0xd * extract<7:0>(v7617))
  t405 = (0xe * extract<7:0>(v7617))
  t406 = (0xf * extract<7:0>(v7617))
  t407 = (0x10 * extract<7:0>(v7617))
  t408 = (0x11 * extract<7:0>(v7617))
  t409 = (0x12 * extract<7:0>(v7617))
  t410 = (0x13 * extract<7:0>(v7617))
  t411 = (0x14 * extract<7:0>(v7617))
  t412 = (0x15 * extract<7:0>(v7617))
  t413 = (0x16 * extract<7:0>(v7617))
  t414 = (0x17 * extract<7:0>(v7617))
  t415 = (0x18 * extract<7:0>(v7617))
  t416 = (0x19 * extract<7:0>(v7617))
  t417 = (0x1a * extract<7:0>(v7617))
  t418 = (0x1b * extract<7:0>(v7617))
  t419 = (0x1c * extract<7:0>(v7617))
  t420 = (0x1d * extract<7:0>(v7617))
  t421 = (0x1e * extract<7:0>(v7617))
  t422 = (0x1f * extract<7:0>(v7617))
  t423 = (0x20 * extract<7:0>(v7617))
  t424 = (0x21 * extract<7:0>(v7617))
  t425 = (0x22 * extract<7:0>(v7617))
  t426 = (0x23 * extract<7:0>(v7617))
  t427 = (0x24 * extract<7:0>(v7617))
  t428 = (0x25 * extract<7:0>(v7617))
  t429 = (0x26 * extract<7:0>(v7617))
  t430 = (0x27 * extract<7:0>(v7617))
  t431 = (0x28 * extract<7:0>(v7617))
  t432 = (0x29 * extract<7:0>(v7617))
  t433 = (0x2a * extract<7:0>(v7617))
  t434 = (0x2b * extract<7:0>(v7617))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810a10fa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18176aa76: mov rbp, rsp
    rbp = v2770;

    // 0x18176aa80: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18176aa8b: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x18176aa94: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18176aa9d: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x18176aaa5: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x18176aad5: mov rdi, r12
    rdi = v2673;

    // 0x18176aade: mov r12, rcx
    r12 = v2833;

    // 0x18176aaef: mov rcx, rdx
    rcx = v2883;

    // 0x18176ab02: mov rcx, qword ptr [rdi + 0x50]
    rcx = v2234;

    // 0x18176ab0a: imul rsi, r14
    rsi = v2903;

    // 0x18176ab14: mov r10, rdi
    r10 = v2860;

    // 0x18176ab1e: mov rcx, qword ptr [rdi + 0x78]
    rcx = v2048;

    // 0x18176ab29: mov rax, qword ptr [rdi + 0x80]
    rax = v2049;

    // 0x18176ab34: mov r9, qword ptr [rdi + 0xa0]
    r9 = v2055;

    // 0x18176ab3b: mov rcx, qword ptr [rdi + 0xb8]
    rcx = v2054;

    // 0x18176ab42: mov rax, qword ptr [rdi + 0xc8]
    rax = v2051;

    // 0x18176ab50: mov rbx, qword ptr [rdi + 0xf0]
    rbx = v2247;

    // 0x18176ab65: mov rax, qword ptr [r10 + 0x120]
    rax = v2058;

    // 0x18176ab6c: mov r13, qword ptr [r10 + 0x138]
    r13 = v2053;

    // 0x18176ab7a: mov rsi, qword ptr [r10 + 0x170]
    rsi = v2411;

    // 0x18176ab88: mov rsi, qword ptr [r10 + 0x178]
    rsi = v2057;

    // 0x18176abaa: mov r9, rdx
    r9 = v2883;

    // 0x18176abbd: imul r10, r14
    r10 = v3079;

    // 0x18176abe2: mov r9, rdx
    r9 = v2883;

    // 0x18176abf5: imul r10, r14
    r10 = v3141;

    // 0x18176ac1a: mov r9, rdx
    r9 = v2883;

    // 0x18176ac2d: imul r10, r14
    r10 = v3203;

    // 0x18176ac52: mov r8, rdx
    r8 = v2883;

    // 0x18176ac65: imul r9, r14
    r9 = v3265;

    // 0x18176ac8e: mov r8, rdx
    r8 = v2883;

    // 0x18176aca1: imul r9, r14
    r9 = v3338;

    // 0x18176acc6: mov r8, rdx
    r8 = v2883;

    // 0x18176acd9: imul r9, r14
    r9 = v3400;

    // 0x18176acfe: mov rdi, rdx
    rdi = v2883;

    // 0x18176ad11: imul r8, r14
    r8 = v3462;

    // 0x18176ad53: mov r15, r11
    r15 = v2831;

    // 0x18176ad77: imul rdi, r14
    rdi = v3522;

    // 0x18176ad97: mov r8, r13
    r8 = v3612;

    // 0x18176adaa: imul rsi, r14
    rsi = v3626;

    // 0x18176adb1: mov rdi, r13
    rdi = v3612;

    // 0x18176adb4: mov rax, qword ptr [rbp - 0x18]
    rax = v2818;

    // 0x18176adb8: sub rdi, rax
    rdi = t1;

    // 0x18176adbb: imul rdi, r14
    rdi = v3650;

    // 0x18176adc9: mov r11, rcx
    r11 = v2985;

    // 0x18176adcc: and r11, r10
    r11 = t2;

    // 0x18176adcf: lea r8, [rcx + 0x50]
    r8 = t3;

    // 0x18176add3: and r8, r10
    r8 = t4;

    // 0x18176add6: mov r9, rcx
    r9 = v2985;

    // 0x18176add9: shr r9, 0x25
    r9 = t5;

    // 0x18176ade0: mov ebx, r9d
    rbx = t6;

    // 0x18176ade3: adc ebx, 0
    rbx = t7;

    // 0x18176ade6: shl rbx, 0x25
    rbx = t8;

    // 0x18176adea: sub r8, r13
    r8 = t9;

    // 0x18176aded: add r8, rbx
    r8 = t10;

    // 0x18176adf0: add rcx, 0x48
    rcx = t11;

    // 0x18176adf4: and rcx, r10
    rcx = t12;

    // 0x18176adf7: imul r8, r14
    r8 = v3726;

    // 0x18176adfe: adc r9d, 0
    r9 = t13;

    // 0x18176ae10: shl r9, 0x25
    r9 = t14;

    // 0x18176ae14: sub rcx, r13
    rcx = t15;

    // 0x18176ae17: add rcx, r9
    rcx = t16;

    // 0x18176ae1a: mov rdx, qword ptr [rdi + rax]
    rdx = v3553;

    // 0x18176ae22: mov rdi, rax
    rdi = v3648;

    // 0x18176ae29: imul rcx, r14
    rcx = v3798;

    // 0x18176ae62: imul rcx, r14
    rcx = v3885;

    // 0x18176aeeb: mov rdx, rdi
    rdx = v3819;

    // 0x18176aeee: mov eax, edx
    rax = t17;

    // 0x18176aef0: and eax, esi
    rax = t18;

    // 0x18176aef2: add edi, 8
    rdi = t19;

    // 0x18176aef5: and edi, esi
    rdi = t20;

    // 0x18176aef7: mov rcx, rdx
    rcx = v4127;

    // 0x18176aefa: mov r8, rdx
    r8 = v4127;

    // 0x18176aefd: shr rcx, 0x16
    rcx = t21;

    // 0x18176af01: mov edx, ecx
    rdx = t22;

    // 0x18176af03: and edx, esi
    rdx = t23;

    // 0x18176af07: adc ecx, 0
    rcx = t24;

    // 0x18176af0a: mov eax, ecx
    rax = t24;

    // 0x18176af0c: shl rcx, 0x16
    rcx = t25;

    // 0x18176af10: or rdi, rcx
    rdi = t26;

    // 0x18176af13: and eax, esi
    rax = t27;

    // 0x18176af15: mov rcx, r8
    rcx = v4159;

    // 0x18176af18: shr rcx, 0x2c
    rcx = t28;

    // 0x18176af1e: adc ecx, 0
    rcx = t29;

    // 0x18176af21: shl rcx, 0x2c
    rcx = t30;

    // 0x18176af2f: and rdi, rax
    rdi = t31;

    // 0x18176af32: or rdi, rcx
    rdi = t32;

    // 0x18176af4f: mov rax, qword ptr [rbp - 0x38]
    rax = v3015;

    // 0x18176af53: sub rax, rdi
    rax = t33;

    // 0x18176af56: add rcx, rax
    rcx = t34;

    // 0x18176af59: imul rcx, r14
    rcx = v4298;

    // 0x18176af68: sub r13, rdi
    r13 = t35;

    // 0x18176af6b: mov rcx, qword ptr [rbp - 8]
    rcx = v3806;

    // 0x18176af89: mov rdx, rcx
    rdx = v4322;

    // 0x18176af8c: mov r10, rcx
    r10 = v4322;

    // 0x18176af93: mov rax, rsi
    rax = v4310;

    // 0x18176af96: mov r15, rsi
    r15 = v4310;

    // 0x18176afcc: mov r9, r10
    r9 = v4364;

    // 0x18176afd3: mov r10, r15
    r10 = v4375;

    // 0x18176b035: mov rsi, r8
    rsi = v4644;

    // 0x18176b03f: mov rcx, rsi
    rcx = v4662;

    // 0x18176b046: mov rax, rsi
    rax = v4662;

    // 0x18176b061: mov rsi, r8
    rsi = v4644;

    // 0x18176b06b: mov rcx, rsi
    rcx = v4713;

    // 0x18176b072: mov r9, rsi
    r9 = v4713;

    // 0x18176b09d: mov rsi, r8
    rsi = v4644;

    // 0x18176b0a7: mov rcx, rsi
    rcx = v4780;

    // 0x18176b0ae: mov r10, rsi
    r10 = v4780;

    // 0x18176b0e1: mov rsi, r8
    rsi = v4644;

    // 0x18176b0eb: mov rcx, rsi
    rcx = v4863;

    // 0x18176b0f2: mov r10, rsi
    r10 = v4863;

    // 0x18176b127: mov rdx, r12
    rdx = v2877;

    // 0x18176b131: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2831;

    // 0x18176b135: sub rcx, rdi
    rcx = t36;

    // 0x18176b138: add rcx, rax
    rcx = t37;

    // 0x18176b143: sub rcx, r13
    rcx = v4968;

    // 0x18176b150: add r12, rcx
    r12 = t38;

    // 0x18176b160: mov r13, qword ptr [rbp - 8]
    r13 = v3806;

    // 0x18176b171: mov rbx, r8
    rbx = v4644;

    // 0x18176b17b: mov rcx, rbx
    rcx = v5039;

    // 0x18176b182: mov r15, rbx
    r15 = v5039;

    // 0x18176b1ba: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2818;

    // 0x18176b1be: mov rbx, rdx
    rbx = v5108;

    // 0x18176b1c1: xor rbx, r9
    rbx = t39;

    // 0x18176b1c4: imul rbx, r9
    rbx = t40;

    // 0x18176b1c8: mov rcx, rbx
    rcx = v5119;

    // 0x18176b1cb: shr rcx, 0x3c
    rcx = t41;

    // 0x18176b1cf: mov r11, rbx
    r11 = v5119;

    // 0x18176b1d2: shr r11, 0x20
    r11 = t42;

    // 0x18176b1d6: shr r11, cl
    r11 = t43;

    // 0x18176b1d9: xor r11, rbx
    r11 = t44;

    // 0x18176b1e6: mov r15, rdx
    r15 = v5108;

    // 0x18176b1e9: xor r15, rbx
    r15 = t45;

    // 0x18176b1ec: imul r15, rbx
    r15 = t46;

    // 0x18176b1f0: mov rcx, r15
    rcx = v5166;

    // 0x18176b1f3: shr rcx, 0x3c
    rcx = t47;

    // 0x18176b1f7: mov rax, r15
    rax = v5166;

    // 0x18176b1fa: shr rax, 0x20
    rax = t48;

    // 0x18176b1fe: shr rax, cl
    rax = t49;

    // 0x18176b201: imul r11, r9
    r11 = t50;

    // 0x18176b205: xor rax, r15
    rax = t51;

    // 0x18176b208: imul rax, rbx
    rax = t52;

    // 0x18176b20c: xor r11, rax
    r11 = t53;

    // 0x18176b219: mov rbx, rdx
    rbx = v5108;

    // 0x18176b21c: xor rbx, r9
    rbx = t54;

    // 0x18176b21f: imul rbx, r9
    rbx = t55;

    // 0x18176b223: mov rcx, rbx
    rcx = v5228;

    // 0x18176b226: shr rcx, 0x3c
    rcx = t56;

    // 0x18176b22a: mov r15, rbx
    r15 = v5228;

    // 0x18176b22d: shr r15, 0x20
    r15 = t57;

    // 0x18176b231: shr r15, cl
    r15 = t58;

    // 0x18176b23e: xor rcx, r11
    rcx = t59;

    // 0x18176b241: xor r15, rbx
    r15 = t60;

    // 0x18176b244: imul r15, r9
    r15 = t61;

    // 0x18176b248: xor r15, rax
    r15 = t62;

    // 0x18176b255: xor r9, r15
    r9 = t63;

    // 0x18176b258: or r9, rcx
    r9 = t64;

    // 0x18176b265: xor rdx, r11
    rdx = t65;

    // 0x18176b268: imul rdx, r11
    rdx = t66;

    // 0x18176b26c: mov rcx, rdx
    rcx = v5309;

    // 0x18176b26f: shr rcx, 0x3c
    rcx = t67;

    // 0x18176b273: mov r15, rdx
    r15 = v5309;

    // 0x18176b276: shr r15, 0x20
    r15 = t68;

    // 0x18176b27a: shr r15, cl
    r15 = t69;

    // 0x18176b27d: xor r15, rdx
    r15 = t70;

    // 0x18176b280: imul r15, r11
    r15 = t71;

    // 0x18176b284: xor r15, rax
    r15 = t72;

    // 0x18176b291: xor rax, r15
    rax = t73;

    // 0x18176b294: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2879;

    // 0x18176b298: imul r12, rbx
    r12 = v5001;

    // 0x18176b29c: imul rsi, rbx
    rsi = v5070;

    // 0x18176b2a5: or rax, r9
    rax = t74;

    // 0x18176b2a8: mov rax, qword ptr [rbp - 0x20]
    rax = v4976;

    // 0x18176b2ac: lea rdi, [rax + rdi]
    rdi = v4262;

    // 0x18176b2b0: setne cl
    rcx = t75;

    // 0x18176b2b3: mov rdx, rcx
    rdx = v5401;

    // 0x18176b2c0: mov r11, qword ptr [rbp - 0x68]
    r11 = v3821;

    // 0x18176b2c4: mov r9, r11
    r9 = v5407;

    // 0x18176b2c7: xor r9, rax
    r9 = v5405;

    // 0x18176b2ce: mov rcx, r9
    rcx = v5418;

    // 0x18176b2d5: mov r13, r9
    r13 = v5418;

    // 0x18176b2e6: mov r14, rdx
    r14 = v5458;

    // 0x18176b301: mov rsi, r11
    rsi = v5407;

    // 0x18176b304: xor rsi, rdx
    rsi = v5489;

    // 0x18176b30b: mov rcx, rsi
    rcx = v5500;

    // 0x18176b312: mov rax, rsi
    rax = v5500;

    // 0x18176b330: mov rsi, r11
    rsi = v5407;

    // 0x18176b333: mov r9, r11
    r9 = v5407;

    // 0x18176b336: xor rsi, rdx
    rsi = v5547;

    // 0x18176b33d: mov rcx, rsi
    rcx = v5560;

    // 0x18176b344: mov rdi, rsi
    rdi = v5560;

    // 0x18176b376: mov r12, qword ptr [rbp - 0x60]
    r12 = v2877;

    // 0x18176b389: sub rax, r10
    rax = v5640;

    // 0x18176b392: imul rax, rdi
    rax = v5650;

    // 0x18176b396: mov r11, rdi
    r11 = v5633;

    // 0x18176b3a9: mov rdi, r9
    rdi = v5551;

    // 0x18176b3ac: mov r14, r9
    r14 = v5551;

    // 0x18176b3af: xor rdi, rsi
    rdi = v5673;

    // 0x18176b3b6: mov rcx, rdi
    rcx = v5686;

    // 0x18176b3bd: mov r9, rdi
    r9 = v5686;

    // 0x18176b3f0: mov rsi, r14
    rsi = v5677;

    // 0x18176b3f3: xor rsi, rdx
    rsi = v5759;

    // 0x18176b3fa: mov rcx, rsi
    rcx = v5770;

    // 0x18176b401: mov r15, rsi
    r15 = v5770;

    // 0x18176b41a: mov rcx, r15
    rcx = v5819;

    // 0x18176b41d: sub rcx, r10
    rcx = v5826;

    // 0x18176b430: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2792;

    // 0x18176b437: add rcx, r10
    rcx = v5854;

    // 0x18176b452: add rcx, rdx
    rcx = v5885;

    // 0x18176b459: mov rax, qword ptr [rbp - 8]
    rax = v3806;

    // 0x18176b45d: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4310;

    // 0x18176b46e: imul rcx, r11
    rcx = v5920;

    // 0x18176b472: mov r10, qword ptr [rbp - 0x88]
    r10 = v2957;

    // 0x18176b479: sub r10, rax
    r10 = t76;

    // 0x18176b47f: sub r10, rcx
    r10 = t77;

    // 0x18176b486: add r10, rax
    r10 = v5953;

    // 0x18176b489: mov r13, qword ptr [rbp - 0x78]
    r13 = v2805;

    // 0x18176b48d: mov rax, qword ptr [rbp - 0x28]
    rax = v2970;

    // 0x18176b491: sub r13, rax
    r13 = t78;

    // 0x18176b494: mov rcx, rdi
    rcx = v5801;

    // 0x18176b49e: or rcx, r11
    rcx = v5662;

    // 0x18176b4a5: imul r13, rcx
    r13 = v5985;

    // 0x18176b4a9: add r13, rax
    r13 = t79;

    // 0x18176b4ac: mov r11, qword ptr [rbp - 0x70]
    r11 = v2831;

    // 0x18176b4b0: sub rax, r11
    rax = t80;

    // 0x18176b4b3: sub rax, qword ptr [rbp - 0xb8]
    rax = t81;

    // 0x18176b4c4: add r14, rax
    r14 = t82;

    // 0x18176b4d5: or rax, rdi
    rax = v5801;

    // 0x18176b4d8: mov r9, rax
    r9 = v6084;

    // 0x18176b4e5: mov rsi, r8
    rsi = v4644;

    // 0x18176b4ef: mov rcx, rsi
    rcx = v6104;

    // 0x18176b4f6: mov rax, rsi
    rax = v6104;

    // 0x18176b4fd: shr rax, cl
    rax = v6119;

    // 0x18176b508: add r14, qword ptr [rbp - 0xc0]
    r14 = v3866;

    // 0x18176b527: mov rcx, r8
    rcx = v6176;

    // 0x18176b52e: mov rsi, r8
    rsi = v6176;

    // 0x18176b55c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2818;

    // 0x18176b560: mov rax, qword ptr [rbp - 0x38]
    rax = v3015;

    // 0x18176b564: sub rdx, rax
    rdx = t83;

    // 0x18176b56b: add rdx, rax
    rdx = v6244;

    // 0x18176b596: mov rsi, r11
    rsi = v6036;

    // 0x18176b59d: mov r8, rcx
    r8 = v6234;

    // 0x18176b5c1: mov r8, r11
    r8 = v6036;

    // 0x18176b5d5: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2860;

    // 0x18176b5dc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5897;

    // 0x18176b625: mov rcx, r11
    rcx = v6036;

    // 0x18176b655: sub rax, rcx
    rax = v6584;

    // 0x18176b65b: add rcx, qword ptr [rbp - 0x28]
    rcx = v6268;

    // 0x18176b66c: mov rsi, qword ptr [rbp - 8]
    rsi = v6006;

    // 0x18176b670: imul rax, rsi
    rax = v6596;

    // 0x18176b67f: mov rax, qword ptr [rbp - 0x78]
    rax = v2805;

    // 0x18176b683: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2987;

    // 0x18176b68a: sub rcx, rax
    rcx = t84;

    // 0x18176b68d: mov r13, qword ptr [rbp - 0x30]
    r13 = v6091;

    // 0x18176b695: add rcx, rax
    rcx = v6647;

    // 0x18176b6a0: mov rax, qword ptr [rbp - 0x88]
    rax = v2957;

    // 0x18176b6a7: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3000;

    // 0x18176b6ae: sub rcx, rax
    rcx = t85;

    // 0x18176b6b1: imul rcx, rsi
    rcx = v6688;

    // 0x18176b6b5: mov rdx, rsi
    rdx = v6622;

    // 0x18176b6b8: add rcx, rax
    rcx = t86;

    // 0x18176b6c3: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3015;

    // 0x18176b6c7: mov rax, qword ptr [rbp - 0x18]
    rax = v2818;

    // 0x18176b6cb: sub rsi, rax
    rsi = t87;

    // 0x18176b6ce: imul rsi, rdx
    rsi = v6725;

    // 0x18176b6d2: add rsi, rax
    rsi = t88;

    // 0x18176b6df: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3017;

    // 0x18176b6e6: imul rax, rcx
    rax = t89;

    // 0x18176b6ea: mov r14, qword ptr [rbp - 0x98]
    r14 = v5801;

    // 0x18176b6f5: add rax, rcx
    rax = v6747;

    // 0x18176b6f8: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4069;

    // 0x18176b707: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2877;

    // 0x18176b70e: mov r11, qword ptr [rbp - 0x68]
    r11 = v3821;

    // 0x18176b769: mov rdx, r9
    rdx = v6776;

    // 0x18176b786: mov rax, qword ptr [rbp - 0xf0]
    rax = v3030;

    // 0x18176b78d: sub rax, rdx
    rax = v6978;

    // 0x18176b794: add rax, rdx
    rax = v6949;

    // 0x18176b7c1: add rcx, rax
    rcx = v7033;

    // 0x18176b7ec: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5662;

    // 0x18176b7f3: imul rax, rcx
    rax = v7075;

    // 0x18176b801: imul rcx, rdx
    rcx = v7083;

    // 0x18176b805: mov rdx, rcx
    rdx = v7085;

    // 0x18176b81d: add rax, rcx
    rax = v7105;

    // 0x18176b838: pop rbp
    rbp = v2057;

    // 0x1803ce3fc: mov rsp, r12
    rsp = v6425;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6028;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6258;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5973;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6148;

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
    r9 = v6665;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6702;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6737;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6759;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6992;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v7171;

    // 0x180019c53: mov rbp, rdx
    rbp = v7181;

    // 0x180019c56: mov rsi, rcx
    rsi = v7179;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5375;

    // 0x180019c6b: mov rdi, r9
    rdi = v7193;

    // 0x180019c6e: imul rdi, rdx
    rdi = t90;

    // 0x180019c72: mov r8, rdi
    r8 = v7359;

    // 0x180019c75: shr r8, 0x20
    r8 = t91;

    // 0x180019c79: mov rcx, rdi
    rcx = v7359;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t92;

    // 0x180019c80: shr r8, cl
    r8 = t93;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v7398;

    // 0x180019c97: sub rcx, r12
    rcx = v7400;

    // 0x180019ca3: xor rdi, r8
    rdi = t94;

    // 0x180019ca6: imul rdi, rdx
    rdi = t95;

    // 0x180019caa: xor rdi, r9
    rdi = t96;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v7396;

    // 0x180019cb8: sub rcx, r13
    rcx = v7450;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v7353;

    // 0x180019cc4: sub rax, r13
    rax = v7398;

    // 0x180019cd1: imul rcx, rdi
    rcx = t97;

    // 0x180019cdf: xor r15, rcx
    r15 = t98;

    // 0x180019ce7: mov rbp, rax
    rbp = v7473;

    // 0x180019cea: mov ecx, r15d
    rcx = t99;

    // 0x180019cfa: imul rcx, rdi
    rcx = t100;

    // 0x180019d08: xor rdx, rcx
    rdx = t101;

    // 0x180019d0b: mov rcx, rdx
    rcx = v7527;

    // 0x180019d0e: xor rcx, rbp
    rcx = v7534;

    // 0x180019d11: add rbp, rax
    rbp = v7473;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v7471;

    // 0x180019d23: cmova rbp, rdx
    rbp = t102;

    // 0x180019d31: imul rax, rdi
    rax = t103;

    // 0x180019d44: xor rcx, r9
    rcx = t104;

    // 0x180019d47: xor rcx, rax
    rcx = t105;

    // 0x180019d54: imul rax, rdi
    rax = t106;

    // 0x180019d5f: sub r8, rax
    r8 = t107;

    // 0x180019d62: mov rdx, rbp
    rdx = v7580;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t108;
    *(uint8_t*)0x7fff001fee4e = t109;
    *(uint8_t*)0x7fff001fee4d = t110;
    *(uint8_t*)0x7fff001fee4c = t111;
    *(uint8_t*)0x7fff001fee4b = t112;
    *(uint8_t*)0x7fff001fee4a = t113;
    *(uint8_t*)0x7fff001fee49 = t114;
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
    *(uint8_t*)0x7fff001fee7f = t115;
    *(uint8_t*)0x7fff001fee7e = t116;
    *(uint8_t*)0x7fff001fee7d = t117;
    *(uint8_t*)0x7fff001fee7c = t118;
    *(uint8_t*)0x7fff001fee7b = t119;
    *(uint8_t*)0x7fff001fee7a = t120;
    *(uint8_t*)0x7fff001fee79 = t121;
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
    *(uint8_t*)0x7fff001fee27 = t122;
    *(uint8_t*)0x7fff001fee26 = t123;
    *(uint8_t*)0x7fff001fee25 = t124;
    *(uint8_t*)0x7fff001fee24 = t125;
    *(uint8_t*)0x7fff001fee23 = t126;
    *(uint8_t*)0x7fff001fee22 = t127;
    *(uint8_t*)0x7fff001fee21 = t128;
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
    *(uint8_t*)0x7fff001feebf = t129;
    *(uint8_t*)0x7fff001feebe = t130;
    *(uint8_t*)0x7fff001feebd = t131;
    *(uint8_t*)0x7fff001feebc = t132;
    *(uint8_t*)0x7fff001feebb = t133;
    *(uint8_t*)0x7fff001feeba = t134;
    *(uint8_t*)0x7fff001feeb9 = t135;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t136;
    *(uint8_t*)0x7fff001feec6 = t137;
    *(uint8_t*)0x7fff001feec5 = t138;
    *(uint8_t*)0x7fff001feec4 = t139;
    *(uint8_t*)0x7fff001feec3 = t140;
    *(uint8_t*)0x7fff001feec2 = t141;
    *(uint8_t*)0x7fff001feec1 = t142;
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
    *(uint8_t*)0x7fff001feee7 = t143;
    *(uint8_t*)0x7fff001feee6 = t144;
    *(uint8_t*)0x7fff001feee5 = t145;
    *(uint8_t*)0x7fff001feee4 = t146;
    *(uint8_t*)0x7fff001feee3 = t147;
    *(uint8_t*)0x7fff001feee2 = t148;
    *(uint8_t*)0x7fff001feee1 = t149;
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
    *(uint8_t*)0x7fff001feeff = t150;
    *(uint8_t*)0x7fff001feefe = t151;
    *(uint8_t*)0x7fff001feefd = t152;
    *(uint8_t*)0x7fff001feefc = t153;
    *(uint8_t*)0x7fff001feefb = t154;
    *(uint8_t*)0x7fff001feefa = t155;
    *(uint8_t*)0x7fff001feef9 = t156;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t157;
    *(uint8_t*)0x7fff001fef0e = t158;
    *(uint8_t*)0x7fff001fef0d = t159;
    *(uint8_t*)0x7fff001fef0c = t160;
    *(uint8_t*)0x7fff001fef0b = t161;
    *(uint8_t*)0x7fff001fef0a = t162;
    *(uint8_t*)0x7fff001fef09 = t163;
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
    *(uint8_t*)0x7fff001fef37 = t164;
    *(uint8_t*)0x7fff001fef36 = t165;
    *(uint8_t*)0x7fff001fef35 = t166;
    *(uint8_t*)0x7fff001fef34 = t167;
    *(uint8_t*)0x7fff001fef33 = t168;
    *(uint8_t*)0x7fff001fef32 = t169;
    *(uint8_t*)0x7fff001fef31 = t170;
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
    *(uint8_t*)0x7fff001fef67 = t171;
    *(uint8_t*)0x7fff001fef66 = t172;
    *(uint8_t*)0x7fff001fef65 = t173;
    *(uint8_t*)0x7fff001fef64 = t174;
    *(uint8_t*)0x7fff001fef63 = t175;
    *(uint8_t*)0x7fff001fef62 = t176;
    *(uint8_t*)0x7fff001fef61 = t177;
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
    *(uint8_t*)0x7fff001fef7f = t178;
    *(uint8_t*)0x7fff001fef7e = t179;
    *(uint8_t*)0x7fff001fef7d = t180;
    *(uint8_t*)0x7fff001fef7c = t181;
    *(uint8_t*)0x7fff001fef7b = t182;
    *(uint8_t*)0x7fff001fef7a = t183;
    *(uint8_t*)0x7fff001fef79 = t184;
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
    *(uint8_t*)0x7fff001fefbf = t185;
    *(uint8_t*)0x7fff001fefbe = t186;
    *(uint8_t*)0x7fff001fefbd = t187;
    *(uint8_t*)0x7fff001fefbc = t188;
    *(uint8_t*)0x7fff001fefbb = t189;
    *(uint8_t*)0x7fff001fefba = t190;
    *(uint8_t*)0x7fff001fefb9 = t191;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e201d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810a110b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810a111c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18176aa75: push rbp
    *(uint8_t*)0x7fff001fee37 = t185;
    *(uint8_t*)0x7fff001fee36 = t186;
    *(uint8_t*)0x7fff001fee35 = t187;
    *(uint8_t*)0x7fff001fee34 = t188;
    *(uint8_t*)0x7fff001fee33 = t189;
    *(uint8_t*)0x7fff001fee32 = t190;
    *(uint8_t*)0x7fff001fee31 = t191;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18176aa84: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xc5;
    *(uint8_t*)0x7fff001feda6 = 0x63;
    *(uint8_t*)0x7fff001feda5 = 0x74;
    *(uint8_t*)0x7fff001feda4 = 0xde;
    *(uint8_t*)0x7fff001feda3 = 0x36;
    *(uint8_t*)0x7fff001feda2 = 0x9;
    *(uint8_t*)0x7fff001feda1 = 0x3c;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x18176aa90: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t192;
    *(uint8_t*)0x7fff001fedbe = t193;
    *(uint8_t*)0x7fff001fedbd = t194;
    *(uint8_t*)0x7fff001fedbc = t195;
    *(uint8_t*)0x7fff001fedbb = t196;
    *(uint8_t*)0x7fff001fedba = t197;
    *(uint8_t*)0x7fff001fedb9 = t198;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x18176aa99: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t199;
    *(uint8_t*)0x7fff001fee1e = t200;
    *(uint8_t*)0x7fff001fee1d = t201;
    *(uint8_t*)0x7fff001fee1c = t202;
    *(uint8_t*)0x7fff001fee1b = t203;
    *(uint8_t*)0x7fff001fee1a = t204;
    *(uint8_t*)0x7fff001fee19 = t205;
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x18176aac4: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x722c757428d2125b;

    // 0x18176aadb: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x722c757428d2125c;

    // 0x18176ab06: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v2911;

    // 0x18176ab17: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2860;

    // 0x18176ab22: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t206;
    *(uint8_t*)0x7fff001fedae = t207;
    *(uint8_t*)0x7fff001fedad = t208;
    *(uint8_t*)0x7fff001fedac = t209;
    *(uint8_t*)0x7fff001fedab = t210;
    *(uint8_t*)0x7fff001fedaa = t211;
    *(uint8_t*)0x7fff001feda9 = t212;
    *(uint64_t*)0x7fff001feda8 = v2957;

    // 0x18176ab30: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t213;
    *(uint8_t*)0x7fff001fee0e = t214;
    *(uint8_t*)0x7fff001fee0d = t215;
    *(uint8_t*)0x7fff001fee0c = t216;
    *(uint8_t*)0x7fff001fee0b = t217;
    *(uint8_t*)0x7fff001fee0a = t218;
    *(uint8_t*)0x7fff001fee09 = t219;
    *(uint64_t*)0x7fff001fee08 = v2970;

    // 0x18176ab49: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t220;
    *(uint8_t*)0x7fff001fed4e = t221;
    *(uint8_t*)0x7fff001fed4d = t222;
    *(uint8_t*)0x7fff001fed4c = t223;
    *(uint8_t*)0x7fff001fed4b = t224;
    *(uint8_t*)0x7fff001fed4a = t225;
    *(uint8_t*)0x7fff001fed49 = t226;
    *(uint64_t*)0x7fff001fed48 = v2987;

    // 0x18176ab57: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t227;
    *(uint8_t*)0x7fff001fed66 = t228;
    *(uint8_t*)0x7fff001fed65 = t229;
    *(uint8_t*)0x7fff001fed64 = t230;
    *(uint8_t*)0x7fff001fed63 = t231;
    *(uint8_t*)0x7fff001fed62 = t232;
    *(uint8_t*)0x7fff001fed61 = t233;
    *(uint64_t*)0x7fff001fed60 = v3000;

    // 0x18176ab73: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t234;
    *(uint8_t*)0x7fff001fed56 = t235;
    *(uint8_t*)0x7fff001fed55 = t236;
    *(uint8_t*)0x7fff001fed54 = t237;
    *(uint8_t*)0x7fff001fed53 = t238;
    *(uint8_t*)0x7fff001fed52 = t239;
    *(uint8_t*)0x7fff001fed51 = t240;
    *(uint64_t*)0x7fff001fed50 = v3017;

    // 0x18176ab81: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3030;

    // 0x18176ab99: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001fed3f = t241;
    *(uint8_t*)0x7fff001fed3e = t242;
    *(uint8_t*)0x7fff001fed3d = t243;
    *(uint8_t*)0x7fff001fed3c = t244;
    *(uint8_t*)0x7fff001fed3b = t245;
    *(uint8_t*)0x7fff001fed3a = t246;
    *(uint8_t*)0x7fff001fed39 = t247;
    *(uint64_t*)0x7fff001fed38 = v2983;

    // 0x18176abd1: mov qword ptr [r9 + r8], rcx
    *(uint8_t*)0x7fff001fed3f = t248;
    *(uint8_t*)0x7fff001fed3e = t249;
    *(uint8_t*)0x7fff001fed3d = t250;
    *(uint8_t*)0x7fff001fed3c = t251;
    *(uint8_t*)0x7fff001fed3b = t252;
    *(uint8_t*)0x7fff001fed3a = t253;
    *(uint8_t*)0x7fff001fed39 = t254;
    *(uint64_t*)0x7fff001fed38 = v2985;

    // 0x18176ac09: mov qword ptr [r9 + r8], r13
    *(uint8_t*)0x7fff001fed3f = t234;
    *(uint8_t*)0x7fff001fed3e = t235;
    *(uint8_t*)0x7fff001fed3d = t236;
    *(uint8_t*)0x7fff001fed3c = t237;
    *(uint8_t*)0x7fff001fed3b = t238;
    *(uint8_t*)0x7fff001fed3a = t239;
    *(uint8_t*)0x7fff001fed39 = t240;
    *(uint64_t*)0x7fff001fed38 = v3017;

    // 0x18176ac41: mov qword ptr [r9 + r8], rdi
    *(uint64_t*)0x7fff001fed38 = v3013;

    // 0x18176ac79: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t255;
    *(uint8_t*)0x7fff001fedfe = t256;
    *(uint8_t*)0x7fff001fedfd = t257;
    *(uint8_t*)0x7fff001fedfc = t258;
    *(uint8_t*)0x7fff001fedfb = t259;
    *(uint8_t*)0x7fff001fedfa = t260;
    *(uint8_t*)0x7fff001fedf9 = t261;
    *(uint64_t*)0x7fff001fedf8 = v3015;

    // 0x18176ac7d: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fed3f = t255;
    *(uint8_t*)0x7fff001fed3e = t256;
    *(uint8_t*)0x7fff001fed3d = t257;
    *(uint8_t*)0x7fff001fed3c = t258;
    *(uint8_t*)0x7fff001fed3b = t259;
    *(uint8_t*)0x7fff001fed3a = t260;
    *(uint8_t*)0x7fff001fed39 = t261;
    *(uint64_t*)0x7fff001fed38 = v3015;

    // 0x18176acb5: mov qword ptr [r8 + rdi], r15
    *(uint8_t*)0x7fff001fed3f = t192;
    *(uint8_t*)0x7fff001fed3e = t193;
    *(uint8_t*)0x7fff001fed3d = t194;
    *(uint8_t*)0x7fff001fed3c = t195;
    *(uint8_t*)0x7fff001fed3b = t196;
    *(uint8_t*)0x7fff001fed3a = t197;
    *(uint8_t*)0x7fff001fed39 = t198;
    *(uint64_t*)0x7fff001fed38 = v2805;

    // 0x18176aced: mov qword ptr [r8 + rdi], rsi
    *(uint8_t*)0x7fff001fed3f = t262;
    *(uint8_t*)0x7fff001fed3e = t263;
    *(uint8_t*)0x7fff001fed3d = t264;
    *(uint8_t*)0x7fff001fed3c = t265;
    *(uint8_t*)0x7fff001fed3b = t266;
    *(uint8_t*)0x7fff001fed3a = t267;
    *(uint8_t*)0x7fff001fed39 = t268;
    *(uint64_t*)0x7fff001fed38 = v3043;

    // 0x18176ad25: mov qword ptr [rdi + rsi], rbx
    *(uint8_t*)0x7fff001fed3f = t227;
    *(uint8_t*)0x7fff001fed3e = t228;
    *(uint8_t*)0x7fff001fed3d = t229;
    *(uint8_t*)0x7fff001fed3c = t230;
    *(uint8_t*)0x7fff001fed3b = t231;
    *(uint8_t*)0x7fff001fed3a = t232;
    *(uint8_t*)0x7fff001fed39 = t233;
    *(uint64_t*)0x7fff001fed38 = v3000;

    // 0x18176ad56: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x18176ad7b: mov qword ptr [rdi + rdx], r8
    *(uint64_t*)0x7fff001fed38 = v3572;

    // 0x18176addd: cmp r8, r11
    *(bytes<0>*)<sym> = t269;

    // 0x18176ade0: mov ebx, r9d
    *(bytes<0>*)<sym> = t270;

    // 0x18176ade3: adc ebx, 0
    *(bytes<0>*)<sym> = t271;

    // 0x18176adfb: cmp rcx, r11
    *(bytes<0>*)<sym> = t272;

    // 0x18176adfe: adc r9d, 0
    *(bytes<0>*)<sym> = t273;

    // 0x18176ae0c: mov qword ptr [r10 + rsi], rdx
    *(uint8_t*)0x7fff001fed3f = 0x86;
    *(uint8_t*)0x7fff001fed3e = 0x7;
    *(uint8_t*)0x7fff001fed3d = 0x9f;
    *(uint8_t*)0x7fff001fed3c = 0xc6;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x2a;
    *(uint8_t*)0x7fff001fed39 = 0x5a;
    *(uint64_t*)0x7fff001fed38 = v3553;

    // 0x18176ae1e: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3806;

    // 0x18176ae31: mov dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x18176ae41: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x75;
    *(uint8_t*)0x7fff001fed7e = 0x5e;
    *(uint8_t*)0x7fff001fed7d = 0x91;
    *(uint8_t*)0x7fff001fed7c = 0x81;
    *(uint8_t*)0x7fff001fed7b = 0xb9;
    *(uint8_t*)0x7fff001fed7a = 0x65;
    *(uint8_t*)0x7fff001fed79 = 0x66;
    *(uint64_t*)0x7fff001fed78 = v3838;

    // 0x18176ae58: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v3866;

    // 0x18176ae66: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2879;

    // 0x18176ae75: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3821;

    // 0x18176ae8b: mov dword ptr [rbp - 0x3c], ebx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x18176ae9d: mov dword ptr [rbp - 0x4c], ebx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x18176aea2: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176aeaa: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18176aead: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176aeb9: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18176aebf: mov dword ptr [rbp - 0x44], r8d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x18176aecb: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4069;

    // 0x18176aed9: mov word ptr [rcx + r13], dx
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint16_t*)0x7fff001ff03e = 0x0;

    // 0x18176aee3: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x18176aeee: mov eax, edx
    *(bytes<0>*)<sym> = t274;

    // 0x18176aef0: and eax, esi
    *(bytes<0>*)<sym> = t275;

    // 0x18176aef2: add edi, 8
    *(bytes<0>*)<sym> = t276;

    // 0x18176aef5: and edi, esi
    *(bytes<0>*)<sym> = t277;

    // 0x18176af01: mov edx, ecx
    *(bytes<0>*)<sym> = t278;

    // 0x18176af03: and edx, esi
    *(bytes<0>*)<sym> = t279;

    // 0x18176af05: cmp edi, eax
    *(bytes<0>*)<sym> = t280;

    // 0x18176af07: adc ecx, 0
    *(bytes<0>*)<sym> = t281;

    // 0x18176af13: and eax, esi
    *(bytes<0>*)<sym> = t282;

    // 0x18176af1c: cmp eax, edx
    *(bytes<0>*)<sym> = t283;

    // 0x18176af1e: adc ecx, 0
    *(bytes<0>*)<sym> = t284;

    // 0x18176af99: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4310;

    // 0x18176afa6: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xffd5a5e0;

    // 0x18176afaf: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176afe4: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xffc0e800;

    // 0x18176afed: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x3f1800;

    // 0x18176b001: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176b113: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbf4bb6e7bea70a3b;

    // 0x18176b12a: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0xf8;
    *(uint8_t*)0x7fff001fedd6 = 0x6;
    *(uint8_t*)0x7fff001fedd5 = 0x20;
    *(uint8_t*)0x7fff001fedd4 = 0xdd;
    *(uint8_t*)0x7fff001fedd3 = 0xc;
    *(uint8_t*)0x7fff001fedd2 = 0x61;
    *(uint8_t*)0x7fff001fedd1 = 0xbb;
    *(uint64_t*)0x7fff001fedd0 = v2877;

    // 0x18176b13f: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v4976;

    // 0x18176b2df: mov qword ptr [r12 + rdi], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5375;

    // 0x18176b2e9: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5458;

    // 0x18176b3df: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa2808ae691038669;

    // 0x18176b43a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xc5;
    *(uint8_t*)0x7fff001fee16 = 0x63;
    *(uint8_t*)0x7fff001fee15 = 0x74;
    *(uint8_t*)0x7fff001fee14 = 0xde;
    *(uint8_t*)0x7fff001fee13 = 0x36;
    *(uint8_t*)0x7fff001fee12 = 0x9;
    *(uint8_t*)0x7fff001fee11 = 0x3c;
    *(uint64_t*)0x7fff001fee10 = v5856;

    // 0x18176b455: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xc2;
    *(uint8_t*)0x7fff001fee26 = 0x87;
    *(uint8_t*)0x7fff001fee25 = 0x22;
    *(uint8_t*)0x7fff001fee24 = 0xf0;
    *(uint8_t*)0x7fff001fee23 = 0x3f;
    *(uint8_t*)0x7fff001fee22 = 0x33;
    *(uint8_t*)0x7fff001fee21 = 0x14;
    *(uint64_t*)0x7fff001fee20 = v5897;

    // 0x18176b467: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5662;

    // 0x18176b497: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5801;

    // 0x18176b4a1: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6006;

    // 0x18176b500: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6091;

    // 0x18176b57c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x43;
    *(uint8_t*)0x7fff001fee0e = 0xe0;
    *(uint8_t*)0x7fff001fee0d = 0x17;
    *(uint8_t*)0x7fff001fee0c = 0xfb;
    *(uint8_t*)0x7fff001fee0b = 0xa5;
    *(uint8_t*)0x7fff001fee0a = 0x6e;
    *(uint8_t*)0x7fff001fee09 = 0xd0;
    *(uint64_t*)0x7fff001fee08 = v6268;

    // 0x18176b5ac: cmp r12d, eax
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x18176b5d2: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x400;

    // 0x18176b5e0: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0xc2;
    *(uint8_t*)0x7fff001fee46 = 0x87;
    *(uint8_t*)0x7fff001fee45 = 0x22;
    *(uint8_t*)0x7fff001fee44 = 0xf0;
    *(uint8_t*)0x7fff001fee43 = 0x3f;
    *(uint8_t*)0x7fff001fee42 = 0x33;
    *(uint8_t*)0x7fff001fee41 = 0x14;
    *(uint64_t*)0x7fff001fee40 = v6427;

    // 0x18176b5e4: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t285;
    *(uint8_t*)0x7fff001fee4e = t286;
    *(uint8_t*)0x7fff001fee4d = t287;
    *(uint8_t*)0x7fff001fee4c = t288;
    *(uint8_t*)0x7fff001fee4b = t289;
    *(uint8_t*)0x7fff001fee4a = t290;
    *(uint8_t*)0x7fff001fee49 = t291;
    *(uint64_t*)0x7fff001fee48 = v6028;

    // 0x18176b5e9: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t292;
    *(uint8_t*)0x7fff001fee7e = t293;
    *(uint8_t*)0x7fff001fee7d = t294;
    *(uint8_t*)0x7fff001fee7c = t295;
    *(uint8_t*)0x7fff001fee7b = t296;
    *(uint8_t*)0x7fff001fee7a = t297;
    *(uint8_t*)0x7fff001fee79 = t298;
    *(uint64_t*)0x7fff001fee78 = v6258;

    // 0x18176b5ee: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v5973;

    // 0x18176b5f3: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v6148;

    // 0x18176b601: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x3ffc00;

    // 0x18176b677: mov qword ptr [r12 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6628;

    // 0x18176b698: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t299;
    *(uint8_t*)0x7fff001fef0e = t300;
    *(uint8_t*)0x7fff001fef0d = t301;
    *(uint8_t*)0x7fff001fef0c = t302;
    *(uint8_t*)0x7fff001fef0b = t303;
    *(uint8_t*)0x7fff001fef0a = t304;
    *(uint8_t*)0x7fff001fef09 = t305;
    *(uint64_t*)0x7fff001fef08 = v6665;

    // 0x18176b6bb: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t306;
    *(uint8_t*)0x7fff001fef36 = t307;
    *(uint8_t*)0x7fff001fef35 = t308;
    *(uint8_t*)0x7fff001fef34 = t309;
    *(uint8_t*)0x7fff001fef33 = t310;
    *(uint8_t*)0x7fff001fef32 = t311;
    *(uint8_t*)0x7fff001fef31 = t312;
    *(uint64_t*)0x7fff001fef30 = v6702;

    // 0x18176b71e: test dword ptr [rbp - 0x44], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176b740: cmp dx, word ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176b74b: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176b776: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t313;
    *(uint8_t*)0x7fff001fef66 = t314;
    *(uint8_t*)0x7fff001fef65 = t315;
    *(uint8_t*)0x7fff001fef64 = t316;
    *(uint8_t*)0x7fff001fef63 = t317;
    *(uint8_t*)0x7fff001fef62 = t318;
    *(uint8_t*)0x7fff001fef61 = t319;
    *(uint64_t*)0x7fff001fef60 = v6737;

    // 0x18176b77e: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t320;
    *(uint8_t*)0x7fff001fef7e = t321;
    *(uint8_t*)0x7fff001fef7d = t322;
    *(uint8_t*)0x7fff001fef7c = t323;
    *(uint8_t*)0x7fff001fef7b = t324;
    *(uint8_t*)0x7fff001fef7a = t325;
    *(uint8_t*)0x7fff001fef79 = t326;
    *(uint64_t*)0x7fff001fef78 = v6759;

    // 0x18176b797: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6992;

    // 0x18176b7c4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7035;

    // 0x18176b7da: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7056;

    // 0x1803ce3ff: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xe4;
    *(uint64_t*)0x7fff001fee38 = 0x1803ce404;

    // 0x1803ce40c: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xe4;
    *(uint64_t*)0x7fff001feff8 = 0x1803ce411;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t327;
    *(uint8_t*)0x7fff001feff6 = t328;
    *(uint8_t*)0x7fff001feff5 = t329;
    *(uint8_t*)0x7fff001feff4 = t330;
    *(uint8_t*)0x7fff001feff3 = t331;
    *(uint8_t*)0x7fff001feff2 = t332;
    *(uint8_t*)0x7fff001feff1 = t333;
    *(uint64_t*)0x7fff001feff0 = v7187;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t334;
    *(uint8_t*)0x7fff001fefee = t335;
    *(uint8_t*)0x7fff001fefed = t336;
    *(uint8_t*)0x7fff001fefec = t337;
    *(uint8_t*)0x7fff001fefeb = t338;
    *(uint8_t*)0x7fff001fefea = t339;
    *(uint8_t*)0x7fff001fefe9 = t340;
    *(uint64_t*)0x7fff001fefe8 = v7191;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t341;
    *(uint8_t*)0x7fff001fefe6 = t342;
    *(uint8_t*)0x7fff001fefe5 = t343;
    *(uint8_t*)0x7fff001fefe4 = t344;
    *(uint8_t*)0x7fff001fefe3 = t345;
    *(uint8_t*)0x7fff001fefe2 = t346;
    *(uint8_t*)0x7fff001fefe1 = t347;
    *(uint64_t*)0x7fff001fefe0 = v7211;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7201;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t348;
    *(uint8_t*)0x7fff001fefd6 = t349;
    *(uint8_t*)0x7fff001fefd5 = t350;
    *(uint8_t*)0x7fff001fefd4 = t351;
    *(uint8_t*)0x7fff001fefd3 = t352;
    *(uint8_t*)0x7fff001fefd2 = t353;
    *(uint8_t*)0x7fff001fefd1 = t354;
    *(uint64_t*)0x7fff001fefd0 = v7207;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t355;
    *(uint8_t*)0x7fff001fefce = t356;
    *(uint8_t*)0x7fff001fefcd = t357;
    *(uint8_t*)0x7fff001fefcc = t358;
    *(uint8_t*)0x7fff001fefcb = t359;
    *(uint8_t*)0x7fff001fefca = t360;
    *(uint8_t*)0x7fff001fefc9 = t361;
    *(uint64_t*)0x7fff001fefc8 = v7165;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t362;
    *(uint8_t*)0x7fff001fefc6 = t363;
    *(uint8_t*)0x7fff001fefc5 = t364;
    *(uint8_t*)0x7fff001fefc4 = t365;
    *(uint8_t*)0x7fff001fefc3 = t366;
    *(uint8_t*)0x7fff001fefc2 = t367;
    *(uint8_t*)0x7fff001fefc1 = t368;
    *(uint64_t*)0x7fff001fefc0 = v7221;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t369;
    *(uint8_t*)0x7fff001fefbe = t370;
    *(uint8_t*)0x7fff001fefbd = t371;
    *(uint8_t*)0x7fff001fefbc = t372;
    *(uint8_t*)0x7fff001fefbb = t373;
    *(uint8_t*)0x7fff001fefba = t374;
    *(uint8_t*)0x7fff001fefb9 = t375;
    *(uint64_t*)0x7fff001fefb8 = v7199;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7353;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v7353;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t376;
    *(uint8_t*)0x7fff001fefb6 = t377;
    *(uint8_t*)0x7fff001fefb5 = t378;
    *(uint8_t*)0x7fff001fefb4 = t379;
    *(uint8_t*)0x7fff001fefb3 = t380;
    *(uint8_t*)0x7fff001fefb2 = t381;
    *(uint8_t*)0x7fff001fefb1 = t382;
    *(uint64_t*)0x7fff001fefb0 = v7347;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7452;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v7349;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t383;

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
    *(uint64_t*)0x7fff001fefa8 = v7471;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t384;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t385;
    *(uint8_t*)0x7fff001fefa6 = t386;
    *(uint8_t*)0x7fff001fefa5 = t387;
    *(uint8_t*)0x7fff001fefa4 = t388;
    *(uint8_t*)0x7fff001fefa3 = t389;
    *(uint8_t*)0x7fff001fefa2 = t390;
    *(uint8_t*)0x7fff001fefa1 = t391;
    *(uint64_t*)0x7fff001fefa0 = v7193;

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
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;
```
