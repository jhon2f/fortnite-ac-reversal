# Devirtualized pseudocode — chain driver_140450ef5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140450ef5` |
| seed | `0x74f5939cf93d7049` |
| insns_emulated | `3393` |
| expected_insns | `693` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xac1be8b47185fb3c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 712 |
| raw mem_writes | 6155 |
| stmts after lifting | 1749 |
| constant-only writes before fold | 1021 |
| constant-only writes after fold  | 1021 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 512 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0xac1be8b47185e6ea
   rcx = 0xd7961e4744f5510
   rdx = 0xed18527242fccfa6
   r12 = 0xd864ef9ab567f1d2
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xac1be8b47185fb3e
```

## CSE common sub-expressions

```
    t1 = (v2999 ^ v2055)
    t2 = (v3281 ^ v3279)
    t3 = (v3283 * v3279)
    t4 = (v3294 >> 0x3c)
    t5 = (v3303 >> 0x20)
    t6 = (v3305 >> (zext<64>(extract<7:0>(v3296)) & 0x3f))
    t7 = (v3321 ^ v3319)
    t8 = (v3323 * v3319)
    t9 = (v3334 >> 0x3c)
   t10 = (v3343 >> 0x20)
   t11 = (v3345 >> (zext<64>(extract<7:0>(v3336)) & 0x3f))
   t12 = (v3312 ^ v3290)
   t13 = (v3359 * v3279)
   t14 = (v3352 ^ v3330)
   t15 = (v3370 * v3319)
   t16 = (v3383 ^ v3381)
   t17 = (v3385 * v3381)
   t18 = (v3396 >> 0x3c)
   t19 = (v3405 >> 0x20)
   t20 = (v3407 >> (zext<64>(extract<7:0>(v3398)) & 0x3f))
   t21 = (v3414 ^ v3392)
   t22 = (v3421 * v3381)
   t23 = (v3428 ^ v3377)
   t24 = (v3441 ^ v3439)
   t25 = (v3443 * v3439)
   t26 = (v3454 >> 0x3c)
   t27 = (v3463 >> 0x20)
   t28 = (v3465 >> (zext<64>(extract<7:0>(v3456)) & 0x3f))
   t29 = (v3479 ^ v3432)
   t30 = (v3472 ^ v3450)
   t31 = (v3488 * v3439)
   t32 = (v3495 ^ v3377)
   t33 = (v3506 ^ v3499)
   t34 = (v3366 ^ v3377)
   t35 = (v3537 + v3519)
   t36 = (v3508 | v3481)
   t37 = concat(0x0, ((v3559 == 1) ? 0x1 : 0x0))
   t38 = (v3077 ^ v3563)
   t39 = (v3565 * v3563)
   t40 = (v3576 >> 0x3c)
   t41 = (v3596 >> 0x20)
   t42 = (v3598 >> (zext<64>(extract<7:0>(v3578)) & 0x3f))
   t43 = (v3605 ^ v3572)
   t44 = (v3612 * v3563)
   t45 = (v3619 ^ v3377)
   t46 = concat(0x0, ((v3645 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3649)
   t48 = (v3539 * v3650)
   t49 = (v3866 - v3842)
   t50 = (v3876 + v3842)
   t51 = (v4072 - v4064)
   t52 = (v4124 + v4074)
   t53 = (v4606 - v4444)
   t54 = (v4815 - v4813)
   t55 = (v4825 + v4817)
   t56 = (v4444 + v3007)
   t57 = -(v4813)
   t58 = (v4901 + v4893)
   t59 = (v4885 + v4913)
   t60 = (v4915 + 0x38382)
   t61 = (v4967 * v4969)
   t62 = (v4969 - v4975)
   t63 = (v4971 - v4975)
   t64 = (v5123 * v5125)
   t65 = (v5125 & v5133)
   t66 = (v5135 | v5142)
   t67 = (v5131 - v5155)
   t68 = (v5127 - v5155)
   t69 = (v5133 & v5666)
   t70 = (v5668 + v5142)
   t71 = (v5683 * v5666)
   t72 = (v5666 - v5675)
   t73 = (v5685 - v5675)
   t74 = (v5774 - v5772)
   t75 = (v5784 + v5776)
   t76 = (v5786 * v3650)
   t77 = (v5794 + v5772)
   t78 = (v5806 - v5798)
   t79 = (v5816 + v5808)
   t80 = (v5840 - v5832)
   t81 = (v4806 - v5854)
   t82 = (v5864 + v5856)
   t83 = -(v5854)
   t84 = (v5894 + v5886)
   t85 = (v5832 + v3007)
   t86 = (v5928 + v5920)
   t87 = (v3650 * v5963)
   t88 = (v5969 + v5965)
   t89 = (v5965 - v5979)
   t90 = (v5991 + v5983)
   t91 = (v6013 + v6005)
   t92 = (v5961 * v6027)
   t93 = (v6033 + v6027)
   t94 = (v6029 + v5772)
   t95 = (v6053 + v5979)
   t96 = (v6077 + v5531)
   t97 = (v6095 + v6085)
   t98 = zext<?>(v6309)
   t99 = zext<?>(v6312)
  t100 = (v6319 * v6317)
  t101 = (v6325 >> 0x20)
  t102 = (v6334 >> 0x3c)
  t103 = (v6327 >> (zext<64>(extract<7:0>(v6336)) & 0x3f))
  t104 = (v6343 ^ v6321)
  t105 = (v6352 * v6317)
  t106 = (v6359 ^ v6315)
  t107 = (v6370 * v6363)
  t108 = (v6376 ^ v6315)
  t109 = (v6378 ^ v6372)
  t110 = (v6392 * v6363)
  t111 = (v6398 ^ v6394)
  t112 = (v6350 * v6363)
  t113 = (v6411 - v6407)
  t114 = extract<63:56>(v2048)
  t115 = extract<55:48>(v2048)
  t116 = extract<47:40>(v2048)
  t117 = extract<39:32>(v2048)
  t118 = extract<31:24>(v2048)
  t119 = extract<23:16>(v2048)
  t120 = extract<15:8>(v2048)
  t121 = extract<63:56>(v2050)
  t122 = extract<55:48>(v2050)
  t123 = extract<47:40>(v2050)
  t124 = extract<39:32>(v2050)
  t125 = extract<31:24>(v2050)
  t126 = extract<23:16>(v2050)
  t127 = extract<15:8>(v2050)
  t128 = extract<63:56>(v2054)
  t129 = extract<55:48>(v2054)
  t130 = extract<47:40>(v2054)
  t131 = extract<39:32>(v2054)
  t132 = extract<31:24>(v2054)
  t133 = extract<23:16>(v2054)
  t134 = extract<15:8>(v2054)
  t135 = extract<63:56>(v2058)
  t136 = extract<55:48>(v2058)
  t137 = extract<47:40>(v2058)
  t138 = extract<39:32>(v2058)
  t139 = extract<31:24>(v2058)
  t140 = extract<23:16>(v2058)
  t141 = extract<15:8>(v2058)
  t142 = extract<63:56>(v2056)
  t143 = extract<55:48>(v2056)
  t144 = extract<47:40>(v2056)
  t145 = extract<39:32>(v2056)
  t146 = extract<31:24>(v2056)
  t147 = extract<23:16>(v2056)
  t148 = extract<15:8>(v2056)
  t149 = extract<63:56>(v2051)
  t150 = extract<55:48>(v2051)
  t151 = extract<47:40>(v2051)
  t152 = extract<39:32>(v2051)
  t153 = extract<31:24>(v2051)
  t154 = extract<23:16>(v2051)
  t155 = extract<15:8>(v2051)
  t156 = extract<63:56>(v2053)
  t157 = extract<55:48>(v2053)
  t158 = extract<47:40>(v2053)
  t159 = extract<39:32>(v2053)
  t160 = extract<31:24>(v2053)
  t161 = extract<23:16>(v2053)
  t162 = extract<15:8>(v2053)
  t163 = extract<63:56>(v2055)
  t164 = extract<55:48>(v2055)
  t165 = extract<47:40>(v2055)
  t166 = extract<39:32>(v2055)
  t167 = extract<31:24>(v2055)
  t168 = extract<23:16>(v2055)
  t169 = extract<15:8>(v2055)
  t170 = extract<63:56>(v2057)
  t171 = extract<55:48>(v2057)
  t172 = extract<47:40>(v2057)
  t173 = extract<39:32>(v2057)
  t174 = extract<31:24>(v2057)
  t175 = extract<23:16>(v2057)
  t176 = extract<15:8>(v2057)
  t177 = extract<63:56>(v2403)
  t178 = extract<55:48>(v2403)
  t179 = extract<47:40>(v2403)
  t180 = extract<39:32>(v2403)
  t181 = extract<31:24>(v2403)
  t182 = extract<23:16>(v2403)
  t183 = extract<15:8>(v2403)
  t184 = extract<63:56>(v2059)
  t185 = extract<55:48>(v2059)
  t186 = extract<47:40>(v2059)
  t187 = extract<39:32>(v2059)
  t188 = extract<31:24>(v2059)
  t189 = extract<23:16>(v2059)
  t190 = extract<15:8>(v2059)
  t191 = extract<63:56>(v2049)
  t192 = extract<55:48>(v2049)
  t193 = extract<47:40>(v2049)
  t194 = extract<39:32>(v2049)
  t195 = extract<31:24>(v2049)
  t196 = extract<23:16>(v2049)
  t197 = extract<15:8>(v2049)
  t198 = extract<63:56>(v3020)
  t199 = extract<55:48>(v3020)
  t200 = extract<47:40>(v3020)
  t201 = extract<39:32>(v3020)
  t202 = extract<31:24>(v3020)
  t203 = extract<23:16>(v3020)
  t204 = extract<15:8>(v3020)
  t205 = extract<63:56>(v3038)
  t206 = extract<55:48>(v3038)
  t207 = extract<47:40>(v3038)
  t208 = extract<39:32>(v3038)
  t209 = extract<31:24>(v3038)
  t210 = extract<23:16>(v3038)
  t211 = extract<15:8>(v3038)
  t212 = extract<63:56>(v3051)
  t213 = extract<55:48>(v3051)
  t214 = extract<47:40>(v3051)
  t215 = extract<39:32>(v3051)
  t216 = extract<31:24>(v3051)
  t217 = extract<23:16>(v3051)
  t218 = extract<15:8>(v3051)
  t219 = extract<63:56>(v3079)
  t220 = extract<55:48>(v3079)
  t221 = extract<47:40>(v3079)
  t222 = extract<39:32>(v3079)
  t223 = extract<31:24>(v3079)
  t224 = extract<23:16>(v3079)
  t225 = extract<15:8>(v3079)
  t226 = extract<63:56>(v3107)
  t227 = extract<55:48>(v3107)
  t228 = extract<47:40>(v3107)
  t229 = extract<39:32>(v3107)
  t230 = extract<31:24>(v3107)
  t231 = extract<23:16>(v3107)
  t232 = extract<15:8>(v3107)
  t233 = extract<63:56>(v3519)
  t234 = extract<55:48>(v3519)
  t235 = extract<47:40>(v3519)
  t236 = extract<39:32>(v3519)
  t237 = extract<31:24>(v3519)
  t238 = extract<23:16>(v3519)
  t239 = extract<15:8>(v3519)
  t240 = (v3623 - v3630)
  t241 = (extract<31:0>(v3647) & extract<31:0>(v3561))
  t242 = extract<63:56>(v4937)
  t243 = extract<55:48>(v4937)
  t244 = extract<47:40>(v4937)
  t245 = extract<39:32>(v4937)
  t246 = extract<31:24>(v4937)
  t247 = extract<23:16>(v4937)
  t248 = extract<15:8>(v4937)
  t249 = extract<63:56>(v5531)
  t250 = extract<55:48>(v5531)
  t251 = extract<47:40>(v5531)
  t252 = extract<39:32>(v5531)
  t253 = extract<31:24>(v5531)
  t254 = extract<23:16>(v5531)
  t255 = extract<15:8>(v5531)
  t256 = extract<63:56>(v5098)
  t257 = extract<55:48>(v5098)
  t258 = extract<47:40>(v5098)
  t259 = extract<39:32>(v5098)
  t260 = extract<31:24>(v5098)
  t261 = extract<23:16>(v5098)
  t262 = extract<15:8>(v5098)
  t263 = extract<63:56>(v5232)
  t264 = extract<55:48>(v5232)
  t265 = extract<47:40>(v5232)
  t266 = extract<39:32>(v5232)
  t267 = extract<31:24>(v5232)
  t268 = extract<23:16>(v5232)
  t269 = extract<15:8>(v5232)
  t270 = extract<63:56>(v5620)
  t271 = extract<55:48>(v5620)
  t272 = extract<47:40>(v5620)
  t273 = extract<39:32>(v5620)
  t274 = extract<31:24>(v5620)
  t275 = extract<23:16>(v5620)
  t276 = extract<15:8>(v5620)
  t277 = extract<63:56>(v5753)
  t278 = extract<55:48>(v5753)
  t279 = extract<47:40>(v5753)
  t280 = extract<39:32>(v5753)
  t281 = extract<31:24>(v5753)
  t282 = extract<23:16>(v5753)
  t283 = extract<15:8>(v5753)
  t284 = extract<63:56>(v5942)
  t285 = extract<55:48>(v5942)
  t286 = extract<47:40>(v5942)
  t287 = extract<39:32>(v5942)
  t288 = extract<31:24>(v5942)
  t289 = extract<23:16>(v5942)
  t290 = extract<15:8>(v5942)
  t291 = extract<63:56>(v6175)
  t292 = extract<55:48>(v6175)
  t293 = extract<47:40>(v6175)
  t294 = extract<39:32>(v6175)
  t295 = extract<31:24>(v6175)
  t296 = extract<23:16>(v6175)
  t297 = extract<15:8>(v6175)
  t298 = extract<63:56>(v6151)
  t299 = extract<55:48>(v6151)
  t300 = extract<47:40>(v6151)
  t301 = extract<39:32>(v6151)
  t302 = extract<31:24>(v6151)
  t303 = extract<23:16>(v6151)
  t304 = extract<15:8>(v6151)
  t305 = extract<63:56>(v6159)
  t306 = extract<55:48>(v6159)
  t307 = extract<47:40>(v6159)
  t308 = extract<39:32>(v6159)
  t309 = extract<31:24>(v6159)
  t310 = extract<23:16>(v6159)
  t311 = extract<15:8>(v6159)
  t312 = extract<63:56>(v6191)
  t313 = extract<55:48>(v6191)
  t314 = extract<47:40>(v6191)
  t315 = extract<39:32>(v6191)
  t316 = extract<31:24>(v6191)
  t317 = extract<23:16>(v6191)
  t318 = extract<15:8>(v6191)
  t319 = extract<63:56>(v6181)
  t320 = extract<55:48>(v6181)
  t321 = extract<47:40>(v6181)
  t322 = extract<39:32>(v6181)
  t323 = extract<31:24>(v6181)
  t324 = extract<23:16>(v6181)
  t325 = extract<15:8>(v6181)
  t326 = extract<63:56>(v6189)
  t327 = extract<55:48>(v6189)
  t328 = extract<47:40>(v6189)
  t329 = extract<39:32>(v6189)
  t330 = extract<31:24>(v6189)
  t331 = extract<23:16>(v6189)
  t332 = extract<15:8>(v6189)
  t333 = extract<31:0>(v6195)
  t334 = extract<31:0>(v6145)
  t335 = extract<7:0>(v6413)
  t336 = (0x2 * extract<7:0>(v6413))
  t337 = (0x3 * extract<7:0>(v6413))
  t338 = (0x4 * extract<7:0>(v6413))
  t339 = (0x5 * extract<7:0>(v6413))
  t340 = (0x6 * extract<7:0>(v6413))
  t341 = (0x7 * extract<7:0>(v6413))
  t342 = (0x8 * extract<7:0>(v6413))
  t343 = (0x9 * extract<7:0>(v6413))
  t344 = (0xa * extract<7:0>(v6413))
  t345 = (0xb * extract<7:0>(v6413))
  t346 = (0xc * extract<7:0>(v6413))
  t347 = (0xd * extract<7:0>(v6413))
  t348 = (0xe * extract<7:0>(v6413))
  t349 = (0xf * extract<7:0>(v6413))
  t350 = (0x10 * extract<7:0>(v6413))
  t351 = (0x11 * extract<7:0>(v6413))
  t352 = (0x12 * extract<7:0>(v6413))
  t353 = (0x13 * extract<7:0>(v6413))
  t354 = (0x14 * extract<7:0>(v6413))
  t355 = (0x15 * extract<7:0>(v6413))
  t356 = (0x16 * extract<7:0>(v6413))
  t357 = (0x17 * extract<7:0>(v6413))
  t358 = (0x18 * extract<7:0>(v6413))
  t359 = (0x19 * extract<7:0>(v6413))
  t360 = (0x1a * extract<7:0>(v6413))
  t361 = (0x1b * extract<7:0>(v6413))
  t362 = (0x1c * extract<7:0>(v6413))
  t363 = (0x1d * extract<7:0>(v6413))
  t364 = (0x1e * extract<7:0>(v6413))
  t365 = (0x1f * extract<7:0>(v6413))
  t366 = (0x20 * extract<7:0>(v6413))
  t367 = (0x21 * extract<7:0>(v6413))
  t368 = (0x22 * extract<7:0>(v6413))
  t369 = (0x23 * extract<7:0>(v6413))
  t370 = (0x24 * extract<7:0>(v6413))
  t371 = (0x25 * extract<7:0>(v6413))
  t372 = (0x26 * extract<7:0>(v6413))
  t373 = (0x27 * extract<7:0>(v6413))
  t374 = (0x28 * extract<7:0>(v6413))
  t375 = (0x29 * extract<7:0>(v6413))
  t376 = (0x2a * extract<7:0>(v6413))
  t377 = (0x2b * extract<7:0>(v6413))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140061c6b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411f6f4d: mov rbp, rsp
    rbp = v2770;

    // 0x1411f6f57: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1411f6f5f: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1411f6f9b: mov rdi, rdx
    rdi = v2848;

    // 0x1411f6fb0: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1411f6fd5: mov rbx, rdi
    rbx = v2850;

    // 0x1411f6fe2: mov r8, r14
    r8 = v2911;

    // 0x1411f6fff: add rsi, r9
    rsi = v2945;

    // 0x1411f7039: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1411f7041: xor r8, qword ptr [r12 + 0x100]
    r8 = t1;

    // 0x1411f704d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1411f7056: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1411f7068: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1411f706d: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1411f707c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1411f7093: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1411f70c4: mov r10, rsi
    r10 = v3142;

    // 0x1411f70f6: mov r8, rcx
    r8 = v3200;

    // 0x1411f70fd: add rdi, r11
    rdi = v3190;

    // 0x1411f7104: mov r13, rbx
    r13 = v2907;

    // 0x1411f710f: sub rsi, rcx
    rsi = v3142;

    // 0x1411f7119: add rsi, rcx
    rsi = v3259;

    // 0x1411f7126: mov r11, r9
    r11 = v3077;

    // 0x1411f7129: xor r11, rdi
    r11 = t2;

    // 0x1411f712c: imul r11, rdi
    r11 = t3;

    // 0x1411f7130: mov rcx, r11
    rcx = v3290;

    // 0x1411f7133: shr rcx, 0x3c
    rcx = t4;

    // 0x1411f7137: mov r8, r11
    r8 = v3290;

    // 0x1411f713a: shr r8, 0x20
    r8 = t5;

    // 0x1411f713e: shr r8, cl
    r8 = t6;

    // 0x1411f714b: mov r14, r9
    r14 = v3077;

    // 0x1411f714e: xor r14, rbx
    r14 = t7;

    // 0x1411f7151: imul r14, rbx
    r14 = t8;

    // 0x1411f7155: mov rcx, r14
    rcx = v3330;

    // 0x1411f7158: shr rcx, 0x3c
    rcx = t9;

    // 0x1411f715c: mov r10, r14
    r10 = v3330;

    // 0x1411f715f: shr r10, 0x20
    r10 = t10;

    // 0x1411f7163: shr r10, cl
    r10 = t11;

    // 0x1411f7166: xor r8, r11
    r8 = t12;

    // 0x1411f7169: imul r8, rdi
    r8 = t13;

    // 0x1411f716d: xor r10, r14
    r10 = t14;

    // 0x1411f7170: imul r10, rbx
    r10 = t15;

    // 0x1411f717e: mov rbx, r9
    rbx = v3077;

    // 0x1411f7181: xor rbx, r11
    rbx = t16;

    // 0x1411f7184: imul rbx, r11
    rbx = t17;

    // 0x1411f7188: mov rcx, rbx
    rcx = v3392;

    // 0x1411f718b: shr rcx, 0x3c
    rcx = t18;

    // 0x1411f718f: mov rdi, rbx
    rdi = v3392;

    // 0x1411f7192: shr rdi, 0x20
    rdi = t19;

    // 0x1411f7196: shr rdi, cl
    rdi = t20;

    // 0x1411f7199: xor rdi, rbx
    rdi = t21;

    // 0x1411f719c: imul rdi, r11
    rdi = t22;

    // 0x1411f71a0: xor rdi, r10
    rdi = t23;

    // 0x1411f71ad: mov rbx, r9
    rbx = v3077;

    // 0x1411f71b0: xor rbx, r11
    rbx = t24;

    // 0x1411f71b3: imul rbx, r11
    rbx = t25;

    // 0x1411f71b7: mov rcx, rbx
    rcx = v3450;

    // 0x1411f71ba: shr rcx, 0x3c
    rcx = t26;

    // 0x1411f71be: mov r14, rbx
    r14 = v3450;

    // 0x1411f71c1: shr r14, 0x20
    r14 = t27;

    // 0x1411f71c5: shr r14, cl
    r14 = t28;

    // 0x1411f71d2: xor rcx, rdi
    rcx = t29;

    // 0x1411f71d5: xor r14, rbx
    r14 = t30;

    // 0x1411f71d8: imul r14, r11
    r14 = t31;

    // 0x1411f71dc: xor r14, r10
    r14 = t32;

    // 0x1411f71e9: xor r11, r14
    r11 = t33;

    // 0x1411f71f0: xor r8, r10
    r8 = t34;

    // 0x1411f7204: add rdi, r8
    rdi = t35;

    // 0x1411f7209: or r11, rcx
    r11 = t36;

    // 0x1411f720c: sete bl
    rbx = t37;

    // 0x1411f7219: xor r9, r11
    r9 = t38;

    // 0x1411f721c: imul r9, r11
    r9 = t39;

    // 0x1411f7220: mov rcx, r9
    rcx = v3572;

    // 0x1411f7223: shr rcx, 0x3c
    rcx = t40;

    // 0x1411f722e: mov r12, r9
    r12 = v3572;

    // 0x1411f7231: shr r12, 0x20
    r12 = t41;

    // 0x1411f7235: shr r12, cl
    r12 = t42;

    // 0x1411f7238: xor r12, r9
    r12 = t43;

    // 0x1411f723b: imul r12, r11
    r12 = t44;

    // 0x1411f723f: xor r12, r10
    r12 = t45;

    // 0x1411f7252: sete r13b
    r13 = t46;

    // 0x1411f7256: and r13d, ebx
    r13 = t47;

    // 0x1411f7263: mov rbx, rax
    rbx = v3092;

    // 0x1411f7266: xor rbx, r9
    rbx = v3657;

    // 0x1411f726d: mov rcx, rbx
    rcx = v3668;

    // 0x1411f7274: mov r10, rbx
    r10 = v3668;

    // 0x1411f7288: mov r8, rax
    r8 = v3092;

    // 0x1411f728b: xor r8, r11
    r8 = v3697;

    // 0x1411f7292: mov rcx, r8
    rcx = v3708;

    // 0x1411f7299: mov r12, r8
    r12 = v3708;

    // 0x1411f72cb: mov r9, rax
    r9 = v3092;

    // 0x1411f72ce: xor r9, r8
    r9 = v3775;

    // 0x1411f72d5: mov rcx, r9
    rcx = v3786;

    // 0x1411f72dc: mov r11, r9
    r11 = v3786;

    // 0x1411f72fd: imul rdi, r13
    rdi = t48;

    // 0x1411f7318: sub r9, rdi
    r9 = t49;

    // 0x1411f731b: imul r9, r8
    r9 = v3868;

    // 0x1411f732f: mov r11, rax
    r11 = v3092;

    // 0x1411f7332: xor r11, r8
    r11 = v3889;

    // 0x1411f7339: mov rcx, r11
    rcx = v3900;

    // 0x1411f7340: mov r12, r11
    r12 = v3900;

    // 0x1411f736a: mov r11, r8
    r11 = v3971;

    // 0x1411f7377: xor rax, r8
    rax = v3975;

    // 0x1411f737e: mov rcx, rax
    rcx = v3984;

    // 0x1411f7385: mov r14, rax
    r14 = v3984;

    // 0x1411f7395: mov rbx, r11
    rbx = v4015;

    // 0x1411f73aa: add r9, rdi
    r9 = t50;

    // 0x1411f73ad: mov rax, r14
    rax = v4046;

    // 0x1411f73b0: sub rax, r9
    rax = t51;

    // 0x1411f73bd: mov r11, qword ptr [rbp - 0x38]
    r11 = v3064;

    // 0x1411f73c1: mov r10, r11
    r10 = v4084;

    // 0x1411f73cb: mov rcx, r10
    rcx = v4095;

    // 0x1411f73d2: mov rdx, r10
    rdx = v4095;

    // 0x1411f73e6: add r8, rax
    r8 = t52;

    // 0x1411f73fa: mov rdi, r11
    rdi = v4084;

    // 0x1411f7404: mov rcx, rdi
    rcx = v4156;

    // 0x1411f740b: mov r10, rdi
    r10 = v4156;

    // 0x1411f7442: mov r10, r11
    r10 = v4084;

    // 0x1411f744c: mov rcx, r10
    rcx = v4243;

    // 0x1411f7453: mov r12, r10
    r12 = v4243;

    // 0x1411f745a: shr r12, cl
    r12 = v4258;

    // 0x1411f7489: mov r10, r11
    r10 = v4084;

    // 0x1411f7493: mov rcx, r10
    rcx = v4314;

    // 0x1411f749a: mov r12, r10
    r12 = v4314;

    // 0x1411f74d6: mov rsi, r14
    rsi = v4274;

    // 0x1411f74d9: xor rsi, rax
    rsi = v4404;

    // 0x1411f74e0: mov rcx, rsi
    rcx = v4415;

    // 0x1411f74e7: mov rdx, rsi
    rdx = v4415;

    // 0x1411f74f1: add r8, r9
    r8 = v4064;

    // 0x1411f7505: mov rdi, r14
    rdi = v4274;

    // 0x1411f7508: xor rdi, rsi
    rdi = v4463;

    // 0x1411f750f: mov rcx, rdi
    rcx = v4474;

    // 0x1411f7516: mov rax, rdi
    rax = v4474;

    // 0x1411f7534: mov rdi, r14
    rdi = v4274;

    // 0x1411f7537: xor rdi, rsi
    rdi = v4521;

    // 0x1411f753e: mov rcx, rdi
    rcx = v4532;

    // 0x1411f7545: mov r9, rdi
    r9 = v4532;

    // 0x1411f7573: mov r11, qword ptr [rbp - 8]
    r11 = v2907;

    // 0x1411f7584: sub rdx, r8
    rdx = t53;

    // 0x1411f758b: mov r12, r10
    r12 = v4599;

    // 0x1411f7592: or rsi, rcx
    rsi = v4563;

    // 0x1411f75a7: mov r9, r14
    r9 = v4274;

    // 0x1411f75aa: xor r9, rdi
    r9 = v4653;

    // 0x1411f75b1: mov rcx, r9
    rcx = v4664;

    // 0x1411f75b8: mov r10, r9
    r10 = v4664;

    // 0x1411f75cc: mov r9, r11
    r9 = v4597;

    // 0x1411f75f2: mov r10, rdi
    r10 = v4746;

    // 0x1411f75ff: mov rdi, r14
    rdi = v4274;

    // 0x1411f7602: xor rdi, rsi
    rdi = v4755;

    // 0x1411f7609: mov rcx, rdi
    rcx = v4766;

    // 0x1411f7610: mov rbx, rdi
    rbx = v4766;

    // 0x1411f7624: lea rax, [r8 + rdx]
    rax = v4444;

    // 0x1411f7628: mov rcx, rbx
    rcx = v4806;

    // 0x1411f762b: sub rcx, rax
    rcx = t54;

    // 0x1411f7638: add rsi, rcx
    rsi = t55;

    // 0x1411f763b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3200;

    // 0x1411f7642: add r8, qword ptr [rbp - 0x48]
    r8 = t56;

    // 0x1411f7646: add r8, rdx
    r8 = v4844;

    // 0x1411f7649: mov rdi, r10
    rdi = v4753;

    // 0x1411f7654: neg rax
    rax = t57;

    // 0x1411f7657: sub rax, rsi
    rax = v4877;

    // 0x1411f765a: add r8, rsi
    r8 = v4852;

    // 0x1411f7667: add rdx, r8
    rdx = t58;

    // 0x1411f7677: add rax, rsi
    rax = t59;

    // 0x1411f767a: add rax, 0x38382
    rax = t60;

    // 0x1411f7684: mov rsi, rcx
    rsi = v4911;

    // 0x1411f7687: add rdx, rax
    rdx = v4903;

    // 0x1411f76a0: mov r8, qword ptr [rbp - 0x78]
    r8 = v3038;

    // 0x1411f76a4: imul rcx, r8
    rcx = t61;

    // 0x1411f76a8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3020;

    // 0x1411f76ac: sub r8, rdx
    r8 = t62;

    // 0x1411f76b7: or r10, qword ptr [rbp - 0x40]
    r10 = v4015;

    // 0x1411f76bb: mov rax, r10
    rax = v4994;

    // 0x1411f76c2: sub rcx, rdx
    rcx = t63;

    // 0x1411f76c5: add rdx, rax
    rdx = v4975;

    // 0x1411f76c8: sub rcx, rax
    rcx = v5007;

    // 0x1411f76cb: sub r8, rax
    r8 = v4977;

    // 0x1411f76ce: mov rax, rdi
    rax = v4860;

    // 0x1411f76d1: or rax, r12
    rax = v4620;

    // 0x1411f76d8: mov r11, rax
    r11 = v5041;

    // 0x1411f76df: add rdx, rcx
    rdx = v5015;

    // 0x1411f76e2: sub r8, rcx
    r8 = v5031;

    // 0x1411f76e9: mov r12, rsi
    r12 = v4935;

    // 0x1411f76f0: add r8, rdx
    r8 = v5065;

    // 0x1411f7704: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3051;

    // 0x1411f7708: imul rcx, rsi
    rcx = t64;

    // 0x1411f770c: mov rdi, rsi
    rdi = v5125;

    // 0x1411f7716: and rsi, r9
    rsi = t65;

    // 0x1411f7720: or rsi, rax
    rsi = t66;

    // 0x1411f7723: sub rdi, rsi
    rdi = t67;

    // 0x1411f7726: mov rax, r10
    rax = v4994;

    // 0x1411f772d: sub rcx, rsi
    rcx = t68;

    // 0x1411f7730: add rsi, rax
    rsi = v5155;

    // 0x1411f7733: sub rcx, rax
    rcx = v5176;

    // 0x1411f7736: sub rdi, rax
    rdi = v5162;

    // 0x1411f773d: add rsi, rcx
    rsi = v5184;

    // 0x1411f7740: sub rdi, rcx
    rdi = v5200;

    // 0x1411f7747: add rdi, rsi
    rdi = v5212;

    // 0x1411f7752: mov r12, qword ptr [rbp - 0x38]
    r12 = v3064;

    // 0x1411f7756: mov rsi, r12
    rsi = v5255;

    // 0x1411f7766: mov rax, r14
    rax = v4274;

    // 0x1411f7769: xor rax, r11
    rax = v5266;

    // 0x1411f7770: mov rcx, rax
    rcx = v5277;

    // 0x1411f7777: mov rdx, rax
    rdx = v5277;

    // 0x1411f7799: xor r14, rax
    r14 = v5326;

    // 0x1411f77a0: mov rcx, r14
    rcx = v5335;

    // 0x1411f77a7: mov rsi, r14
    rsi = v5335;

    // 0x1411f77dd: mov r14, qword ptr [rbp - 0x50]
    r14 = v4599;

    // 0x1411f77e5: add r12, r15
    r12 = v5255;

    // 0x1411f77eb: mov rdx, r12
    rdx = v5415;

    // 0x1411f7800: add rdx, rcx
    rdx = v5431;

    // 0x1411f7803: add rcx, r15
    rcx = v5411;

    // 0x1411f7809: mov r12, qword ptr [rbp - 8]
    r12 = v4935;

    // 0x1411f7811: add rcx, rdx
    rcx = v5447;

    // 0x1411f7828: mov rax, qword ptr [rbp - 0x58]
    rax = v4722;

    // 0x1411f782c: or rax, qword ptr [rbp - 0x60]
    rax = v4633;

    // 0x1411f7830: mov r11, qword ptr [rbp - 0x88]
    r11 = v2673;

    // 0x1411f7837: mov r15, qword ptr [rbp - 0x10]
    r15 = v4937;

    // 0x1411f7856: or rax, r12
    rax = v5590;

    // 0x1411f7863: imul rcx, rax
    rcx = v5604;

    // 0x1411f7874: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v3079;

    // 0x1411f788d: imul rcx, rax
    rcx = v5635;

    // 0x1411f78ad: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3107;

    // 0x1411f78b4: and r9, rcx
    r9 = t69;

    // 0x1411f78b7: add r9, qword ptr [rbp - 0x20]
    r9 = t70;

    // 0x1411f78c5: imul rax, rcx
    rax = t71;

    // 0x1411f78c9: sub rcx, r9
    rcx = t72;

    // 0x1411f78d0: sub rax, r9
    rax = t73;

    // 0x1411f78d3: lea rdx, [r10 + r9]
    rdx = v5675;

    // 0x1411f78d7: sub rax, r10
    rax = v5701;

    // 0x1411f78da: sub rcx, r10
    rcx = v5689;

    // 0x1411f78dd: mov r10, qword ptr [rbp - 0x18]
    r10 = v5041;

    // 0x1411f78e5: add rdx, rax
    rdx = v5709;

    // 0x1411f78e8: sub rcx, rax
    rcx = v5719;

    // 0x1411f78ef: add rcx, rdx
    rcx = v5733;

    // 0x1411f78f9: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2871;

    // 0x1411f7900: mov rax, qword ptr [rbp - 0x98]
    rax = v3519;

    // 0x1411f7907: sub rax, r8
    rax = t74;

    // 0x1411f7914: add rcx, rax
    rcx = t75;

    // 0x1411f7917: imul rcx, r13
    rcx = t76;

    // 0x1411f791b: add rcx, r8
    rcx = t77;

    // 0x1411f791e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4046;

    // 0x1411f7922: sub rdx, rcx
    rdx = t78;

    // 0x1411f792f: add rax, rdx
    rax = t79;

    // 0x1411f7932: mov r9, qword ptr [rbp - 0x40]
    r9 = v4015;

    // 0x1411f793a: add rax, rcx
    rax = v5798;

    // 0x1411f7947: sub rcx, rax
    rcx = t80;

    // 0x1411f794e: lea rdx, [rax + rcx]
    rdx = v5832;

    // 0x1411f7952: sub rbx, rdx
    rbx = t81;

    // 0x1411f795f: add rsi, rbx
    rsi = t82;

    // 0x1411f7967: neg rdx
    rdx = t83;

    // 0x1411f796a: sub rdx, rsi
    rdx = v5878;

    // 0x1411f7977: add rdi, rdx
    rdi = t84;

    // 0x1411f797a: add rax, qword ptr [rbp - 0x48]
    rax = t85;

    // 0x1411f797e: add rax, rcx
    rax = v5904;

    // 0x1411f7981: add rax, rsi
    rax = v5912;

    // 0x1411f798e: add rcx, rax
    rcx = t86;

    // 0x1411f7995: add rcx, rdi
    rcx = v5930;

    // 0x1411f799f: mov rax, r13
    rax = v3650;

    // 0x1411f79ac: imul r13, rcx
    r13 = t87;

    // 0x1411f79ba: add rcx, r13
    rcx = t88;

    // 0x1411f79bd: imul rcx, qword ptr [rbp - 0x90]
    rcx = v5971;

    // 0x1411f79c5: sub r13, rcx
    r13 = t89;

    // 0x1411f79d2: add rdx, r13
    rdx = t90;

    // 0x1411f79d9: sub r13, rdx
    r13 = v5983;

    // 0x1411f79e6: add rsi, r13
    rsi = t91;

    // 0x1411f79f7: imul rax, rdi
    rax = t92;

    // 0x1411f79fb: sub r13, rsi
    r13 = v6005;

    // 0x1411f79fe: add r13, rdi
    r13 = t93;

    // 0x1411f7a05: add rax, r8
    rax = t94;

    // 0x1411f7a08: add rax, rcx
    rax = t95;

    // 0x1411f7a0b: add rax, rdx
    rax = v6061;

    // 0x1411f7a0e: add rax, rsi
    rax = v6069;

    // 0x1411f7a11: add rax, r15
    rax = t96;

    // 0x1411f7a1e: add rcx, r13
    rcx = v6093;

    // 0x1411f7a21: add rcx, rax
    rcx = t97;

    // 0x1411f7a24: mov r12, r11
    r12 = v5529;

    // 0x1411f7a2e: pop rbp
    rbp = v2057;

    // 0x140441b96: mov rsp, r12
    rsp = v6111;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5098;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5232;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5477;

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
    r9 = v5620;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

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
    r10 = v5651;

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
    rdx = v5753;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14023c55f: mov ebp, edx
    rbp = t98;

    // 0x14023c561: mov ebx, r8d
    rbx = t99;

    // 0x14023c564: mov rsi, rcx
    rsi = v6139;

    // 0x14023c571: mov rdx, rcx
    rdx = v6139;

    // 0x14023c574: imul rdx, rax
    rdx = t100;

    // 0x14023c578: mov r15, rdx
    r15 = v6321;

    // 0x14023c57b: shr r15, 0x20
    r15 = t101;

    // 0x14023c57f: mov rcx, rdx
    rcx = v6321;

    // 0x14023c582: shr rcx, 0x3c
    rcx = t102;

    // 0x14023c586: shr r15, cl
    r15 = t103;

    // 0x14023c593: xor r15, rdx
    r15 = t104;

    // 0x14023c596: imul r15, rax
    r15 = t105;

    // 0x14023c59a: xor r15, rsi
    r15 = t106;

    // 0x14023c5a7: imul rax, r15
    rax = t107;

    // 0x14023c5b5: xor r14, rsi
    r14 = t108;

    // 0x14023c5b8: xor r14, rax
    r14 = t109;

    // 0x14023c5c5: imul rax, r15
    rax = t110;

    // 0x14023c5d3: xor rdx, rax
    rdx = t111;

    // 0x14023c5d6: imul r12, r15
    r12 = t112;

    // 0x14023c5e1: sub rax, r12
    rax = t113;

    // 0x14023c5e4: mov rcx, r14
    rcx = v6385;

    // 0x14023c5e7: call rax
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t114;
    *(uint8_t*)0x7fff001fee4e = t115;
    *(uint8_t*)0x7fff001fee4d = t116;
    *(uint8_t*)0x7fff001fee4c = t117;
    *(uint8_t*)0x7fff001fee4b = t118;
    *(uint8_t*)0x7fff001fee4a = t119;
    *(uint8_t*)0x7fff001fee49 = t120;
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
    *(uint8_t*)0x7fff001fee77 = t121;
    *(uint8_t*)0x7fff001fee76 = t122;
    *(uint8_t*)0x7fff001fee75 = t123;
    *(uint8_t*)0x7fff001fee74 = t124;
    *(uint8_t*)0x7fff001fee73 = t125;
    *(uint8_t*)0x7fff001fee72 = t126;
    *(uint8_t*)0x7fff001fee71 = t127;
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
    *(uint8_t*)0x7fff001fee97 = t128;
    *(uint8_t*)0x7fff001fee96 = t129;
    *(uint8_t*)0x7fff001fee95 = t130;
    *(uint8_t*)0x7fff001fee94 = t131;
    *(uint8_t*)0x7fff001fee93 = t132;
    *(uint8_t*)0x7fff001fee92 = t133;
    *(uint8_t*)0x7fff001fee91 = t134;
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
    *(uint8_t*)0x7fff001feecf = t135;
    *(uint8_t*)0x7fff001feece = t136;
    *(uint8_t*)0x7fff001feecd = t137;
    *(uint8_t*)0x7fff001feecc = t138;
    *(uint8_t*)0x7fff001feecb = t139;
    *(uint8_t*)0x7fff001feeca = t140;
    *(uint8_t*)0x7fff001feec9 = t141;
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
    *(uint8_t*)0x7fff001fee27 = t142;
    *(uint8_t*)0x7fff001fee26 = t143;
    *(uint8_t*)0x7fff001fee25 = t144;
    *(uint8_t*)0x7fff001fee24 = t145;
    *(uint8_t*)0x7fff001fee23 = t146;
    *(uint8_t*)0x7fff001fee22 = t147;
    *(uint8_t*)0x7fff001fee21 = t148;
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
    *(uint8_t*)0x7fff001fef2f = t149;
    *(uint8_t*)0x7fff001fef2e = t150;
    *(uint8_t*)0x7fff001fef2d = t151;
    *(uint8_t*)0x7fff001fef2c = t152;
    *(uint8_t*)0x7fff001fef2b = t153;
    *(uint8_t*)0x7fff001fef2a = t154;
    *(uint8_t*)0x7fff001fef29 = t155;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t156;
    *(uint8_t*)0x7fff001fef3e = t157;
    *(uint8_t*)0x7fff001fef3d = t158;
    *(uint8_t*)0x7fff001fef3c = t159;
    *(uint8_t*)0x7fff001fef3b = t160;
    *(uint8_t*)0x7fff001fef3a = t161;
    *(uint8_t*)0x7fff001fef39 = t162;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t163;
    *(uint8_t*)0x7fff001fef46 = t164;
    *(uint8_t*)0x7fff001fef45 = t165;
    *(uint8_t*)0x7fff001fef44 = t166;
    *(uint8_t*)0x7fff001fef43 = t167;
    *(uint8_t*)0x7fff001fef42 = t168;
    *(uint8_t*)0x7fff001fef41 = t169;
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
    *(uint8_t*)0x7fff001fef67 = t170;
    *(uint8_t*)0x7fff001fef66 = t171;
    *(uint8_t*)0x7fff001fef65 = t172;
    *(uint8_t*)0x7fff001fef64 = t173;
    *(uint8_t*)0x7fff001fef63 = t174;
    *(uint8_t*)0x7fff001fef62 = t175;
    *(uint8_t*)0x7fff001fef61 = t176;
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
    *(uint8_t*)0x7fff001fef97 = t177;
    *(uint8_t*)0x7fff001fef96 = t178;
    *(uint8_t*)0x7fff001fef95 = t179;
    *(uint8_t*)0x7fff001fef94 = t180;
    *(uint8_t*)0x7fff001fef93 = t181;
    *(uint8_t*)0x7fff001fef92 = t182;
    *(uint8_t*)0x7fff001fef91 = t183;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t184;
    *(uint8_t*)0x7fff001fef9e = t185;
    *(uint8_t*)0x7fff001fef9d = t186;
    *(uint8_t*)0x7fff001fef9c = t187;
    *(uint8_t*)0x7fff001fef9b = t188;
    *(uint8_t*)0x7fff001fef9a = t189;
    *(uint8_t*)0x7fff001fef99 = t190;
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
    *(uint8_t*)0x7fff001fefb7 = t191;
    *(uint8_t*)0x7fff001fefb6 = t192;
    *(uint8_t*)0x7fff001fefb5 = t193;
    *(uint8_t*)0x7fff001fefb4 = t194;
    *(uint8_t*)0x7fff001fefb3 = t195;
    *(uint8_t*)0x7fff001fefb2 = t196;
    *(uint8_t*)0x7fff001fefb1 = t197;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140450f0c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140061c7c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140061c8d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1411f6f4c: push rbp
    *(uint8_t*)0x7fff001fee37 = t170;
    *(uint8_t*)0x7fff001fee36 = t171;
    *(uint8_t*)0x7fff001fee35 = t172;
    *(uint8_t*)0x7fff001fee34 = t173;
    *(uint8_t*)0x7fff001fee33 = t174;
    *(uint8_t*)0x7fff001fee32 = t175;
    *(uint8_t*)0x7fff001fee31 = t176;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411f6f80: cmp r15, rax
    *(bytes<0>*)<sym> = 0xccd2e3032bbf082d;

    // 0x1411f6f86: mov dword ptr [rbp - 0x28], edx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee08 = 0x1;
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x1411f6f95: cmp r15, rax
    *(bytes<0>*)<sym> = 0xccd2e3032bbf082e;

    // 0x1411f6faa: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5c324a9916ceb40;

    // 0x1411f6fb8: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v2871;

    // 0x1411f6fc9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5c324a9916ceb3f;

    // 0x1411f703d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x92;
    *(uint8_t*)0x7fff001fedee = 0x38;
    *(uint8_t*)0x7fff001feded = 0xf2;
    *(uint8_t*)0x7fff001fedec = 0x72;
    *(uint8_t*)0x7fff001fedeb = 0x42;
    *(uint8_t*)0x7fff001fedea = 0x28;
    *(uint8_t*)0x7fff001fede9 = 0xe6;
    *(uint64_t*)0x7fff001fede8 = v3007;

    // 0x1411f7049: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t198;
    *(uint8_t*)0x7fff001fedb6 = t199;
    *(uint8_t*)0x7fff001fedb5 = t200;
    *(uint8_t*)0x7fff001fedb4 = t201;
    *(uint8_t*)0x7fff001fedb3 = t202;
    *(uint8_t*)0x7fff001fedb2 = t203;
    *(uint8_t*)0x7fff001fedb1 = t204;
    *(uint64_t*)0x7fff001fedb0 = v3020;

    // 0x1411f7052: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t205;
    *(uint8_t*)0x7fff001fedbe = t206;
    *(uint8_t*)0x7fff001fedbd = t207;
    *(uint8_t*)0x7fff001fedbc = t208;
    *(uint8_t*)0x7fff001fedbb = t209;
    *(uint8_t*)0x7fff001fedba = t210;
    *(uint8_t*)0x7fff001fedb9 = t211;
    *(uint64_t*)0x7fff001fedb8 = v3038;

    // 0x1411f705b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t212;
    *(uint8_t*)0x7fff001fee16 = t213;
    *(uint8_t*)0x7fff001fee15 = t214;
    *(uint8_t*)0x7fff001fee14 = t215;
    *(uint8_t*)0x7fff001fee13 = t216;
    *(uint8_t*)0x7fff001fee12 = t217;
    *(uint8_t*)0x7fff001fee11 = t218;
    *(uint64_t*)0x7fff001fee10 = v3051;

    // 0x1411f7064: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v3064;

    // 0x1411f7075: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t219;
    *(uint8_t*)0x7fff001fed96 = t220;
    *(uint8_t*)0x7fff001fed95 = t221;
    *(uint8_t*)0x7fff001fed94 = t222;
    *(uint8_t*)0x7fff001fed93 = t223;
    *(uint8_t*)0x7fff001fed92 = t224;
    *(uint8_t*)0x7fff001fed91 = t225;
    *(uint64_t*)0x7fff001fed90 = v3079;

    // 0x1411f708c: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3094;

    // 0x1411f709b: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t226;
    *(uint8_t*)0x7fff001fed86 = t227;
    *(uint8_t*)0x7fff001fed85 = t228;
    *(uint8_t*)0x7fff001fed84 = t229;
    *(uint8_t*)0x7fff001fed83 = t230;
    *(uint8_t*)0x7fff001fed82 = t231;
    *(uint8_t*)0x7fff001fed81 = t232;
    *(uint64_t*)0x7fff001fed80 = v3107;

    // 0x1411f70ac: mov qword ptr [rdi + rsi], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0xc5;
    *(uint64_t*)0x7fff001ff008 = v2980;

    // 0x1411f70f9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3200;

    // 0x1411f7107: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v2907;

    // 0x1411f71f3: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t233;
    *(uint8_t*)0x7fff001fed9e = t234;
    *(uint8_t*)0x7fff001fed9d = t235;
    *(uint8_t*)0x7fff001fed9c = t236;
    *(uint8_t*)0x7fff001fed9b = t237;
    *(uint8_t*)0x7fff001fed9a = t238;
    *(uint8_t*)0x7fff001fed99 = t239;
    *(uint64_t*)0x7fff001fed98 = v3519;

    // 0x1411f7227: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x1411f724f: cmp r12, rcx
    *(bytes<0>*)<sym> = t240;

    // 0x1411f7256: and r13d, ebx
    *(bytes<0>*)<sym> = t241;

    // 0x1411f7307: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3848;

    // 0x1411f7363: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x28e294962eb615b1;

    // 0x1411f7398: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4015;

    // 0x1411f73a6: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x59;
    *(uint8_t*)0x7fff001fedc6 = 0x60;
    *(uint8_t*)0x7fff001fedc5 = 0x30;
    *(uint8_t*)0x7fff001fedc4 = 0xdb;
    *(uint8_t*)0x7fff001fedc3 = 0x69;
    *(uint8_t*)0x7fff001fedc2 = 0x23;
    *(uint8_t*)0x7fff001fedc1 = 0x27;
    *(uint64_t*)0x7fff001fedc0 = v4046;

    // 0x1411f7435: mov dword ptr [rbp - 0x24], eax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x1411f74be: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xd4;
    *(uint8_t*)0x7fff001fedce = 0xfd;
    *(uint8_t*)0x7fff001fedcd = 0xe7;
    *(uint8_t*)0x7fff001fedcc = 0x7f;
    *(uint8_t*)0x7fff001fedcb = 0x77;
    *(uint8_t*)0x7fff001fedca = 0xeb;
    *(uint8_t*)0x7fff001fedc9 = 0xd9;
    *(uint64_t*)0x7fff001fedc8 = v4370;

    // 0x1411f758e: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4599;

    // 0x1411f7595: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4633;

    // 0x1411f75df: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4722;

    // 0x1411f764c: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4753;

    // 0x1411f768a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t242;
    *(uint8_t*)0x7fff001fee26 = t243;
    *(uint8_t*)0x7fff001fee25 = t244;
    *(uint8_t*)0x7fff001fee24 = t245;
    *(uint8_t*)0x7fff001fee23 = t246;
    *(uint8_t*)0x7fff001fee22 = t247;
    *(uint8_t*)0x7fff001fee21 = t248;
    *(uint64_t*)0x7fff001fee20 = v4937;

    // 0x1411f76db: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5041;

    // 0x1411f76ec: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4935;

    // 0x1411f771c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5142;

    // 0x1411f7816: cmp qword ptr [rbp - 0x68], 0
    *(bytes<0>*)<sym> = v4370;

    // 0x1411f783b: mov qword ptr [r11], r15
    *(uint8_t*)0x7fff001fee47 = t249;
    *(uint8_t*)0x7fff001fee46 = t250;
    *(uint8_t*)0x7fff001fee45 = t251;
    *(uint8_t*)0x7fff001fee44 = t252;
    *(uint8_t*)0x7fff001fee43 = t253;
    *(uint8_t*)0x7fff001fee42 = t254;
    *(uint8_t*)0x7fff001fee41 = t255;
    *(uint64_t*)0x7fff001fee40 = v5531;

    // 0x1411f783e: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t256;
    *(uint8_t*)0x7fff001fee4e = t257;
    *(uint8_t*)0x7fff001fee4d = t258;
    *(uint8_t*)0x7fff001fee4c = t259;
    *(uint8_t*)0x7fff001fee4b = t260;
    *(uint8_t*)0x7fff001fee4a = t261;
    *(uint8_t*)0x7fff001fee49 = t262;
    *(uint64_t*)0x7fff001fee48 = v5098;

    // 0x1411f7842: mov qword ptr [r11 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t263;
    *(uint8_t*)0x7fff001fee76 = t264;
    *(uint8_t*)0x7fff001fee75 = t265;
    *(uint8_t*)0x7fff001fee74 = t266;
    *(uint8_t*)0x7fff001fee73 = t267;
    *(uint8_t*)0x7fff001fee72 = t268;
    *(uint8_t*)0x7fff001fee71 = t269;
    *(uint64_t*)0x7fff001fee70 = v5232;

    // 0x1411f7846: mov qword ptr [r11 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v5477;

    // 0x1411f787c: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t270;
    *(uint8_t*)0x7fff001fef2e = t271;
    *(uint8_t*)0x7fff001fef2d = t272;
    *(uint8_t*)0x7fff001fef2c = t273;
    *(uint8_t*)0x7fff001fef2b = t274;
    *(uint8_t*)0x7fff001fef2a = t275;
    *(uint8_t*)0x7fff001fef29 = t276;
    *(uint64_t*)0x7fff001fef28 = v5620;

    // 0x1411f78a6: mov qword ptr [r11 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v5651;

    // 0x1411f78f2: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t277;
    *(uint8_t*)0x7fff001fefb6 = t278;
    *(uint8_t*)0x7fff001fefb5 = t279;
    *(uint8_t*)0x7fff001fefb4 = t280;
    *(uint8_t*)0x7fff001fefb3 = t281;
    *(uint8_t*)0x7fff001fefb2 = t282;
    *(uint8_t*)0x7fff001fefb1 = t283;
    *(uint64_t*)0x7fff001fefb0 = v5753;

    // 0x1411f7998: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t284;
    *(uint8_t*)0x7fff001fefde = t285;
    *(uint8_t*)0x7fff001fefdd = t286;
    *(uint8_t*)0x7fff001fefdc = t287;
    *(uint8_t*)0x7fff001fefdb = t288;
    *(uint8_t*)0x7fff001fefda = t289;
    *(uint8_t*)0x7fff001fefd9 = t290;
    *(uint64_t*)0x7fff001fefd8 = v5942;

    // 0x140441b99: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x1b;
    *(uint64_t*)0x7fff001fee38 = 0x140441b9e;

    // 0x140441ba6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x1b;
    *(uint64_t*)0x7fff001feff8 = 0x140441baa;

    // 0x14023c551: push r15
    *(uint8_t*)0x7fff001feff7 = t291;
    *(uint8_t*)0x7fff001feff6 = t292;
    *(uint8_t*)0x7fff001feff5 = t293;
    *(uint8_t*)0x7fff001feff4 = t294;
    *(uint8_t*)0x7fff001feff3 = t295;
    *(uint8_t*)0x7fff001feff2 = t296;
    *(uint8_t*)0x7fff001feff1 = t297;
    *(uint64_t*)0x7fff001feff0 = v6175;

    // 0x14023c553: push r14
    *(uint8_t*)0x7fff001fefef = t298;
    *(uint8_t*)0x7fff001fefee = t299;
    *(uint8_t*)0x7fff001fefed = t300;
    *(uint8_t*)0x7fff001fefec = t301;
    *(uint8_t*)0x7fff001fefeb = t302;
    *(uint8_t*)0x7fff001fefea = t303;
    *(uint8_t*)0x7fff001fefe9 = t304;
    *(uint64_t*)0x7fff001fefe8 = v6151;

    // 0x14023c555: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v6149;

    // 0x14023c557: push rsi
    *(uint8_t*)0x7fff001fefdf = t305;
    *(uint8_t*)0x7fff001fefde = t306;
    *(uint8_t*)0x7fff001fefdd = t307;
    *(uint8_t*)0x7fff001fefdc = t308;
    *(uint8_t*)0x7fff001fefdb = t309;
    *(uint8_t*)0x7fff001fefda = t310;
    *(uint8_t*)0x7fff001fefd9 = t311;
    *(uint64_t*)0x7fff001fefd8 = v6159;

    // 0x14023c558: push rdi
    *(uint8_t*)0x7fff001fefd7 = t312;
    *(uint8_t*)0x7fff001fefd6 = t313;
    *(uint8_t*)0x7fff001fefd5 = t314;
    *(uint8_t*)0x7fff001fefd4 = t315;
    *(uint8_t*)0x7fff001fefd3 = t316;
    *(uint8_t*)0x7fff001fefd2 = t317;
    *(uint8_t*)0x7fff001fefd1 = t318;
    *(uint64_t*)0x7fff001fefd0 = v6191;

    // 0x14023c559: push rbp
    *(uint8_t*)0x7fff001fefcf = t319;
    *(uint8_t*)0x7fff001fefce = t320;
    *(uint8_t*)0x7fff001fefcd = t321;
    *(uint8_t*)0x7fff001fefcc = t322;
    *(uint8_t*)0x7fff001fefcb = t323;
    *(uint8_t*)0x7fff001fefca = t324;
    *(uint8_t*)0x7fff001fefc9 = t325;
    *(uint64_t*)0x7fff001fefc8 = v6181;

    // 0x14023c55a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t326;
    *(uint8_t*)0x7fff001fefc6 = t327;
    *(uint8_t*)0x7fff001fefc5 = t328;
    *(uint8_t*)0x7fff001fefc4 = t329;
    *(uint8_t*)0x7fff001fefc3 = t330;
    *(uint8_t*)0x7fff001fefc2 = t331;
    *(uint8_t*)0x7fff001fefc1 = t332;
    *(uint64_t*)0x7fff001fefc0 = v6189;

    // 0x14023c55f: mov ebp, edx
    *(bytes<0>*)<sym> = t333;

    // 0x14023c561: mov ebx, r8d
    *(bytes<0>*)<sym> = t334;

    // 0x14023c5e7: call rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x23;
    *(uint8_t*)0x7fff001fef99 = 0xc5;
    *(uint64_t*)0x7fff001fef98 = 0x14023c5e9;

    // 0xac1be8b47185e6ea: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t335;
    *(uint8_t*)0xac1be8b47185e6ea = t335;

    // 0xac1be8b47185e6ec: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t336;
    *(uint8_t*)0xac1be8b47185e6ea = t336;

    // 0xac1be8b47185e6ee: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t337;
    *(uint8_t*)0xac1be8b47185e6ea = t337;

    // 0xac1be8b47185e6f0: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t338;
    *(uint8_t*)0xac1be8b47185e6ea = t338;

    // 0xac1be8b47185e6f2: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t339;
    *(uint8_t*)0xac1be8b47185e6ea = t339;

    // 0xac1be8b47185e6f4: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t340;
    *(uint8_t*)0xac1be8b47185e6ea = t340;

    // 0xac1be8b47185e6f6: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t341;
    *(uint8_t*)0xac1be8b47185e6ea = t341;

    // 0xac1be8b47185e6f8: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t342;
    *(uint8_t*)0xac1be8b47185e6ea = t342;

    // 0xac1be8b47185e6fa: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t343;
    *(uint8_t*)0xac1be8b47185e6ea = t343;

    // 0xac1be8b47185e6fc: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t344;
    *(uint8_t*)0xac1be8b47185e6ea = t344;

    // 0xac1be8b47185e6fe: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t345;
    *(uint8_t*)0xac1be8b47185e6ea = t345;

    // 0xac1be8b47185e700: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t346;
    *(uint8_t*)0xac1be8b47185e6ea = t346;

    // 0xac1be8b47185e702: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t347;
    *(uint8_t*)0xac1be8b47185e6ea = t347;

    // 0xac1be8b47185e704: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t348;
    *(uint8_t*)0xac1be8b47185e6ea = t348;

    // 0xac1be8b47185e706: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t349;
    *(uint8_t*)0xac1be8b47185e6ea = t349;

    // 0xac1be8b47185e708: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t350;
    *(uint8_t*)0xac1be8b47185e6ea = t350;

    // 0xac1be8b47185e70a: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t351;
    *(uint8_t*)0xac1be8b47185e6ea = t351;

    // 0xac1be8b47185e70c: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t352;
    *(uint8_t*)0xac1be8b47185e6ea = t352;

    // 0xac1be8b47185e70e: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t353;
    *(uint8_t*)0xac1be8b47185e6ea = t353;

    // 0xac1be8b47185e710: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t354;
    *(uint8_t*)0xac1be8b47185e6ea = t354;

    // 0xac1be8b47185e712: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t355;
    *(uint8_t*)0xac1be8b47185e6ea = t355;

    // 0xac1be8b47185e714: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t356;
    *(uint8_t*)0xac1be8b47185e6ea = t356;

    // 0xac1be8b47185e716: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t357;
    *(uint8_t*)0xac1be8b47185e6ea = t357;

    // 0xac1be8b47185e718: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t358;
    *(uint8_t*)0xac1be8b47185e6ea = t358;

    // 0xac1be8b47185e71a: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t359;
    *(uint8_t*)0xac1be8b47185e6ea = t359;

    // 0xac1be8b47185e71c: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t360;
    *(uint8_t*)0xac1be8b47185e6ea = t360;

    // 0xac1be8b47185e71e: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t361;
    *(uint8_t*)0xac1be8b47185e6ea = t361;

    // 0xac1be8b47185e720: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t362;
    *(uint8_t*)0xac1be8b47185e6ea = t362;

    // 0xac1be8b47185e722: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t363;
    *(uint8_t*)0xac1be8b47185e6ea = t363;

    // 0xac1be8b47185e724: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t364;
    *(uint8_t*)0xac1be8b47185e6ea = t364;

    // 0xac1be8b47185e726: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t365;
    *(uint8_t*)0xac1be8b47185e6ea = t365;

    // 0xac1be8b47185e728: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t366;
    *(uint8_t*)0xac1be8b47185e6ea = t366;

    // 0xac1be8b47185e72a: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t367;
    *(uint8_t*)0xac1be8b47185e6ea = t367;

    // 0xac1be8b47185e72c: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t368;
    *(uint8_t*)0xac1be8b47185e6ea = t368;

    // 0xac1be8b47185e72e: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t369;
    *(uint8_t*)0xac1be8b47185e6ea = t369;

    // 0xac1be8b47185e730: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t370;
    *(uint8_t*)0xac1be8b47185e6ea = t370;

    // 0xac1be8b47185e732: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t371;
    *(uint8_t*)0xac1be8b47185e6ea = t371;

    // 0xac1be8b47185e734: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t372;
    *(uint8_t*)0xac1be8b47185e6ea = t372;

    // 0xac1be8b47185e736: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t373;
    *(uint8_t*)0xac1be8b47185e6ea = t373;

    // 0xac1be8b47185e738: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t374;
    *(uint8_t*)0xac1be8b47185e6ea = t374;

    // 0xac1be8b47185e73a: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t375;
    *(uint8_t*)0xac1be8b47185e6ea = t375;

    // 0xac1be8b47185e73c: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t376;
    *(uint8_t*)0xac1be8b47185e6ea = t376;

    // 0xac1be8b47185e73e: add byte ptr [rax], al
    *(uint8_t*)0xac1be8b47185e6ea = t377;
    *(uint8_t*)0xac1be8b47185e6ea = t377;
```
