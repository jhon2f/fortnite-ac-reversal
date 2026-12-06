# Devirtualized pseudocode — chain bdll_1803f02ed

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f02ed` |
| seed | `0xf2f0fa3b517be54a` |
| insns_emulated | `3833` |
| expected_insns | `1095` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b35` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1085 |
| raw mem_writes | 6553 |
| stmts after lifting | 2512 |
| constant-only writes before fold | 1576 |
| constant-only writes after fold  | 1576 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 917 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x1
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b37
```

## CSE common sub-expressions

```
    t1 = -(v2880)
    t2 = (v2914 - v2811)
    t3 = (v2928 + v2916)
    t4 = (v3005 - v2882)
    t5 = (v2996 + v3007)
    t6 = (v3026 - v2811)
    t7 = (v3034 - v2944)
    t8 = (v3050 + v3042)
    t9 = (v2811 + v2882)
   t10 = (v3060 + v2944)
   t11 = (v3455 + v2053)
   t12 = (v3480 + v2057)
   t13 = (v3658 - v3660)
   t14 = (v3670 - v3651)
   t15 = (v3680 + v3672)
   t16 = (v3703 + v3651)
   t17 = (v3662 - v3725)
   t18 = (v3740 + v3732)
   t19 = (v3725 + v3660)
   t20 = (v3619 + v3301)
   t21 = (v4354 - v4338)
   t22 = (v4366 + v4356)
   t23 = (v4382 + v4374)
   t24 = (v4394 + v3007)
   t25 = (v4401 - v4338)
   t26 = (v4415 - v4411)
   t27 = (v4431 + v4423)
   t28 = (v4338 + v2805)
   t29 = (v4441 + v4411)
   t30 = (v6889 - v6887)
   t31 = (v6991 - v6993)
   t32 = (v7166 + v3580)
   t33 = (v7168 + v7178)
   t34 = (v7198 + v7224)
   t35 = (v7247 - v7249)
   t36 = (v7390 + v2805)
   t37 = (v7409 + v7384)
   t38 = (v7432 + v3459)
   t39 = (v7450 + v7458)
   t40 = (v7861 + v3484)
   t41 = (v7877 + v7871)
   t42 = (v8624 * v8622)
   t43 = (v8630 >> 0x20)
   t44 = (v8639 >> 0x3c)
   t45 = (v8632 >> (zext<64>(extract<7:0>(v8641)) & 0x3f))
   t46 = (v8626 ^ v8648)
   t47 = (v8686 * v8622)
   t48 = (v8693 ^ v8460)
   t49 = (v8748 * v8697)
   t50 = (v8754 ^ v8750)
   t51 = zext<?>(v8776)
   t52 = (v8786 * v8697)
   t53 = (v8792 ^ v8788)
   t54 = (((~(v8841) & ~(v8845)) == 1) ? v8794 : v8837)
   t55 = (v8849 * v8697)
   t56 = (v8855 ^ v8460)
   t57 = (v8868 ^ v8851)
   t58 = (v8882 * v8697)
   t59 = (v8888 - v8884)
   t60 = extract<63:56>(v2059)
   t61 = extract<55:48>(v2059)
   t62 = extract<47:40>(v2059)
   t63 = extract<39:32>(v2059)
   t64 = extract<31:24>(v2059)
   t65 = extract<23:16>(v2059)
   t66 = extract<15:8>(v2059)
   t67 = extract<63:56>(v2050)
   t68 = extract<55:48>(v2050)
   t69 = extract<47:40>(v2050)
   t70 = extract<39:32>(v2050)
   t71 = extract<31:24>(v2050)
   t72 = extract<23:16>(v2050)
   t73 = extract<15:8>(v2050)
   t74 = extract<63:56>(v2056)
   t75 = extract<55:48>(v2056)
   t76 = extract<47:40>(v2056)
   t77 = extract<39:32>(v2056)
   t78 = extract<31:24>(v2056)
   t79 = extract<23:16>(v2056)
   t80 = extract<15:8>(v2056)
   t81 = extract<63:56>(v2048)
   t82 = extract<55:48>(v2048)
   t83 = extract<47:40>(v2048)
   t84 = extract<39:32>(v2048)
   t85 = extract<31:24>(v2048)
   t86 = extract<23:16>(v2048)
   t87 = extract<15:8>(v2048)
   t88 = extract<63:56>(v2049)
   t89 = extract<55:48>(v2049)
   t90 = extract<47:40>(v2049)
   t91 = extract<39:32>(v2049)
   t92 = extract<31:24>(v2049)
   t93 = extract<23:16>(v2049)
   t94 = extract<15:8>(v2049)
   t95 = extract<63:56>(v2055)
   t96 = extract<55:48>(v2055)
   t97 = extract<47:40>(v2055)
   t98 = extract<39:32>(v2055)
   t99 = extract<31:24>(v2055)
  t100 = extract<23:16>(v2055)
  t101 = extract<15:8>(v2055)
  t102 = extract<63:56>(v2054)
  t103 = extract<55:48>(v2054)
  t104 = extract<47:40>(v2054)
  t105 = extract<39:32>(v2054)
  t106 = extract<31:24>(v2054)
  t107 = extract<23:16>(v2054)
  t108 = extract<15:8>(v2054)
  t109 = extract<63:56>(v2051)
  t110 = extract<55:48>(v2051)
  t111 = extract<47:40>(v2051)
  t112 = extract<39:32>(v2051)
  t113 = extract<31:24>(v2051)
  t114 = extract<23:16>(v2051)
  t115 = extract<15:8>(v2051)
  t116 = extract<63:56>(v2247)
  t117 = extract<55:48>(v2247)
  t118 = extract<47:40>(v2247)
  t119 = extract<39:32>(v2247)
  t120 = extract<31:24>(v2247)
  t121 = extract<23:16>(v2247)
  t122 = extract<15:8>(v2247)
  t123 = extract<63:56>(v2058)
  t124 = extract<55:48>(v2058)
  t125 = extract<47:40>(v2058)
  t126 = extract<39:32>(v2058)
  t127 = extract<31:24>(v2058)
  t128 = extract<23:16>(v2058)
  t129 = extract<15:8>(v2058)
  t130 = extract<63:56>(v2053)
  t131 = extract<55:48>(v2053)
  t132 = extract<47:40>(v2053)
  t133 = extract<39:32>(v2053)
  t134 = extract<31:24>(v2053)
  t135 = extract<23:16>(v2053)
  t136 = extract<15:8>(v2053)
  t137 = extract<63:56>(v2057)
  t138 = extract<55:48>(v2057)
  t139 = extract<47:40>(v2057)
  t140 = extract<39:32>(v2057)
  t141 = extract<31:24>(v2057)
  t142 = extract<23:16>(v2057)
  t143 = extract<15:8>(v2057)
  t144 = extract<63:56>(v2792)
  t145 = extract<55:48>(v2792)
  t146 = extract<47:40>(v2792)
  t147 = extract<39:32>(v2792)
  t148 = extract<31:24>(v2792)
  t149 = extract<23:16>(v2792)
  t150 = extract<15:8>(v2792)
  t151 = extract<63:56>(v2805)
  t152 = extract<55:48>(v2805)
  t153 = extract<47:40>(v2805)
  t154 = extract<39:32>(v2805)
  t155 = extract<31:24>(v2805)
  t156 = extract<23:16>(v2805)
  t157 = extract<15:8>(v2805)
  t158 = extract<63:56>(v2895)
  t159 = extract<55:48>(v2895)
  t160 = extract<47:40>(v2895)
  t161 = extract<39:32>(v2895)
  t162 = extract<31:24>(v2895)
  t163 = extract<23:16>(v2895)
  t164 = extract<15:8>(v2895)
  t165 = extract<63:56>(v3007)
  t166 = extract<55:48>(v3007)
  t167 = extract<47:40>(v3007)
  t168 = extract<39:32>(v3007)
  t169 = extract<31:24>(v3007)
  t170 = extract<23:16>(v3007)
  t171 = extract<15:8>(v3007)
  t172 = extract<63:56>(v3459)
  t173 = extract<55:48>(v3459)
  t174 = extract<47:40>(v3459)
  t175 = extract<39:32>(v3459)
  t176 = extract<31:24>(v3459)
  t177 = extract<23:16>(v3459)
  t178 = extract<15:8>(v3459)
  t179 = extract<63:56>(v3484)
  t180 = extract<55:48>(v3484)
  t181 = extract<47:40>(v3484)
  t182 = extract<39:32>(v3484)
  t183 = extract<31:24>(v3484)
  t184 = extract<23:16>(v3484)
  t185 = extract<15:8>(v3484)
  t186 = extract<63:56>(v3541)
  t187 = extract<55:48>(v3541)
  t188 = extract<47:40>(v3541)
  t189 = extract<39:32>(v3541)
  t190 = extract<31:24>(v3541)
  t191 = extract<23:16>(v3541)
  t192 = extract<15:8>(v3541)
  t193 = extract<63:56>(v3554)
  t194 = extract<55:48>(v3554)
  t195 = extract<47:40>(v3554)
  t196 = extract<39:32>(v3554)
  t197 = extract<31:24>(v3554)
  t198 = extract<23:16>(v3554)
  t199 = extract<15:8>(v3554)
  t200 = extract<63:56>(v3567)
  t201 = extract<55:48>(v3567)
  t202 = extract<47:40>(v3567)
  t203 = extract<39:32>(v3567)
  t204 = extract<31:24>(v3567)
  t205 = extract<23:16>(v3567)
  t206 = extract<15:8>(v3567)
  t207 = extract<63:56>(v3580)
  t208 = extract<55:48>(v3580)
  t209 = extract<47:40>(v3580)
  t210 = extract<39:32>(v3580)
  t211 = extract<31:24>(v3580)
  t212 = extract<23:16>(v3580)
  t213 = extract<15:8>(v3580)
  t214 = extract<63:56>(v3593)
  t215 = extract<55:48>(v3593)
  t216 = extract<47:40>(v3593)
  t217 = extract<39:32>(v3593)
  t218 = extract<31:24>(v3593)
  t219 = extract<23:16>(v3593)
  t220 = extract<15:8>(v3593)
  t221 = extract<63:56>(v3606)
  t222 = extract<55:48>(v3606)
  t223 = extract<47:40>(v3606)
  t224 = extract<39:32>(v3606)
  t225 = extract<31:24>(v3606)
  t226 = extract<23:16>(v3606)
  t227 = extract<15:8>(v3606)
  t228 = extract<63:56>(v3774)
  t229 = extract<55:48>(v3774)
  t230 = extract<47:40>(v3774)
  t231 = extract<39:32>(v3774)
  t232 = extract<31:24>(v3774)
  t233 = extract<23:16>(v3774)
  t234 = extract<15:8>(v3774)
  t235 = extract<63:56>(v6859)
  t236 = extract<55:48>(v6859)
  t237 = extract<47:40>(v6859)
  t238 = extract<39:32>(v6859)
  t239 = extract<31:24>(v6859)
  t240 = extract<23:16>(v6859)
  t241 = extract<15:8>(v6859)
  t242 = extract<63:56>(v6937)
  t243 = extract<55:48>(v6937)
  t244 = extract<47:40>(v6937)
  t245 = extract<39:32>(v6937)
  t246 = extract<31:24>(v6937)
  t247 = extract<23:16>(v6937)
  t248 = extract<15:8>(v6937)
  t249 = extract<63:56>(v7147)
  t250 = extract<55:48>(v7147)
  t251 = extract<47:40>(v7147)
  t252 = extract<39:32>(v7147)
  t253 = extract<31:24>(v7147)
  t254 = extract<23:16>(v7147)
  t255 = extract<15:8>(v7147)
  t256 = extract<63:56>(v7228)
  t257 = extract<55:48>(v7228)
  t258 = extract<47:40>(v7228)
  t259 = extract<39:32>(v7228)
  t260 = extract<31:24>(v7228)
  t261 = extract<23:16>(v7228)
  t262 = extract<15:8>(v7228)
  t263 = extract<63:56>(v7263)
  t264 = extract<55:48>(v7263)
  t265 = extract<47:40>(v7263)
  t266 = extract<39:32>(v7263)
  t267 = extract<31:24>(v7263)
  t268 = extract<23:16>(v7263)
  t269 = extract<15:8>(v7263)
  t270 = extract<63:56>(v7413)
  t271 = extract<55:48>(v7413)
  t272 = extract<47:40>(v7413)
  t273 = extract<39:32>(v7413)
  t274 = extract<31:24>(v7413)
  t275 = extract<23:16>(v7413)
  t276 = extract<15:8>(v7413)
  t277 = extract<63:56>(v7462)
  t278 = extract<55:48>(v7462)
  t279 = extract<47:40>(v7462)
  t280 = extract<39:32>(v7462)
  t281 = extract<31:24>(v7462)
  t282 = extract<23:16>(v7462)
  t283 = extract<15:8>(v7462)
  t284 = extract<63:56>(v7885)
  t285 = extract<55:48>(v7885)
  t286 = extract<47:40>(v7885)
  t287 = extract<39:32>(v7885)
  t288 = extract<31:24>(v7885)
  t289 = extract<23:16>(v7885)
  t290 = extract<15:8>(v7885)
  t291 = extract<63:56>(v8454)
  t292 = extract<55:48>(v8454)
  t293 = extract<47:40>(v8454)
  t294 = extract<39:32>(v8454)
  t295 = extract<31:24>(v8454)
  t296 = extract<23:16>(v8454)
  t297 = extract<15:8>(v8454)
  t298 = extract<63:56>(v8458)
  t299 = extract<55:48>(v8458)
  t300 = extract<47:40>(v8458)
  t301 = extract<39:32>(v8458)
  t302 = extract<31:24>(v8458)
  t303 = extract<23:16>(v8458)
  t304 = extract<15:8>(v8458)
  t305 = extract<63:56>(v8478)
  t306 = extract<55:48>(v8478)
  t307 = extract<47:40>(v8478)
  t308 = extract<39:32>(v8478)
  t309 = extract<31:24>(v8478)
  t310 = extract<23:16>(v8478)
  t311 = extract<15:8>(v8478)
  t312 = extract<63:56>(v8474)
  t313 = extract<55:48>(v8474)
  t314 = extract<47:40>(v8474)
  t315 = extract<39:32>(v8474)
  t316 = extract<31:24>(v8474)
  t317 = extract<23:16>(v8474)
  t318 = extract<15:8>(v8474)
  t319 = extract<63:56>(v8432)
  t320 = extract<55:48>(v8432)
  t321 = extract<47:40>(v8432)
  t322 = extract<39:32>(v8432)
  t323 = extract<31:24>(v8432)
  t324 = extract<23:16>(v8432)
  t325 = extract<15:8>(v8432)
  t326 = extract<63:56>(v8488)
  t327 = extract<55:48>(v8488)
  t328 = extract<47:40>(v8488)
  t329 = extract<39:32>(v8488)
  t330 = extract<31:24>(v8488)
  t331 = extract<23:16>(v8488)
  t332 = extract<15:8>(v8488)
  t333 = extract<63:56>(v8466)
  t334 = extract<55:48>(v8466)
  t335 = extract<47:40>(v8466)
  t336 = extract<39:32>(v8466)
  t337 = extract<31:24>(v8466)
  t338 = extract<23:16>(v8466)
  t339 = extract<15:8>(v8466)
  t340 = extract<63:56>(v8614)
  t341 = extract<55:48>(v8614)
  t342 = extract<47:40>(v8614)
  t343 = extract<39:32>(v8614)
  t344 = extract<31:24>(v8614)
  t345 = extract<23:16>(v8614)
  t346 = extract<15:8>(v8614)
  t347 = extract<31:0>(v8756)
  t348 = -(v8803)
  t349 = extract<63:56>(v8460)
  t350 = extract<55:48>(v8460)
  t351 = extract<47:40>(v8460)
  t352 = extract<39:32>(v8460)
  t353 = extract<31:24>(v8460)
  t354 = extract<23:16>(v8460)
  t355 = extract<15:8>(v8460)
  t356 = extract<7:0>(v8884)
  t357 = (0x2 * extract<7:0>(v8884))
  t358 = (0x3 * extract<7:0>(v8884))
  t359 = (0x4 * extract<7:0>(v8884))
  t360 = (0x5 * extract<7:0>(v8884))
  t361 = (0x6 * extract<7:0>(v8884))
  t362 = (0x7 * extract<7:0>(v8884))
  t363 = (0x8 * extract<7:0>(v8884))
  t364 = (0x9 * extract<7:0>(v8884))
  t365 = (0xa * extract<7:0>(v8884))
  t366 = (0xb * extract<7:0>(v8884))
  t367 = (0xc * extract<7:0>(v8884))
  t368 = (0xd * extract<7:0>(v8884))
  t369 = (0xe * extract<7:0>(v8884))
  t370 = (0xf * extract<7:0>(v8884))
  t371 = (0x10 * extract<7:0>(v8884))
  t372 = (0x11 * extract<7:0>(v8884))
  t373 = (0x12 * extract<7:0>(v8884))
  t374 = (0x13 * extract<7:0>(v8884))
  t375 = (0x14 * extract<7:0>(v8884))
  t376 = (0x15 * extract<7:0>(v8884))
  t377 = (0x16 * extract<7:0>(v8884))
  t378 = (0x17 * extract<7:0>(v8884))
  t379 = (0x18 * extract<7:0>(v8884))
  t380 = (0x19 * extract<7:0>(v8884))
  t381 = (0x1a * extract<7:0>(v8884))
  t382 = (0x1b * extract<7:0>(v8884))
  t383 = (0x1c * extract<7:0>(v8884))
  t384 = (0x1d * extract<7:0>(v8884))
  t385 = (0x1e * extract<7:0>(v8884))
  t386 = (0x1f * extract<7:0>(v8884))
  t387 = (0x20 * extract<7:0>(v8884))
  t388 = (0x21 * extract<7:0>(v8884))
  t389 = (0x22 * extract<7:0>(v8884))
  t390 = (0x23 * extract<7:0>(v8884))
  t391 = (0x24 * extract<7:0>(v8884))
  t392 = (0x25 * extract<7:0>(v8884))
  t393 = (0x26 * extract<7:0>(v8884))
  t394 = (0x27 * extract<7:0>(v8884))
  t395 = (0x28 * extract<7:0>(v8884))
  t396 = (0x29 * extract<7:0>(v8884))
  t397 = (0x2a * extract<7:0>(v8884))
  t398 = (0x2b * extract<7:0>(v8884))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809239b6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18172931e: mov rbp, rsp
    rbp = v2770;

    // 0x181729328: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x181729337: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18172933f: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x181729381: mov r8, rsi
    r8 = v2865;

    // 0x181729388: mov rax, rcx
    rax = v2805;

    // 0x18172938b: mov rsi, rcx
    rsi = v2805;

    // 0x181729395: neg rax
    rax = t1;

    // 0x18172939c: mov rcx, rax
    rcx = v2895;

    // 0x18172939f: sub rcx, rdx
    rcx = t2;

    // 0x1817293b6: add rax, rcx
    rax = t3;

    // 0x1817293b9: imul rax, r8
    rax = v2936;

    // 0x1817293e2: mov r9, r8
    r9 = v2979;

    // 0x1817293f6: mov rdi, r10
    rdi = v2807;

    // 0x1817293f9: mov r8, r11
    r8 = v2792;

    // 0x1817293fc: sub r8, rsi
    r8 = t4;

    // 0x181729403: add rcx, r8
    rcx = t5;

    // 0x181729406: sub rcx, rdx
    rcx = t6;

    // 0x181729409: sub rcx, rax
    rcx = t7;

    // 0x181729416: add r8, rcx
    r8 = t8;

    // 0x181729419: add rdx, rsi
    rdx = t9;

    // 0x18172941c: add rdx, rax
    rdx = t10;

    // 0x181729423: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x181729435: mov rbx, rcx
    rbx = v3080;

    // 0x181729438: mov rsi, rcx
    rsi = v3080;

    // 0x18172943b: xor rbx, rax
    rbx = v3082;

    // 0x181729442: mov rcx, rbx
    rcx = v3095;

    // 0x181729449: mov r11, rbx
    r11 = v3095;

    // 0x181729450: shr r11, cl
    r11 = v3110;

    // 0x181729453: add rdx, r8
    rdx = v3068;

    // 0x181729467: mov r8, rsi
    r8 = v3086;

    // 0x18172946a: xor r8, rax
    r8 = v3143;

    // 0x181729471: mov rcx, r8
    rcx = v3154;

    // 0x181729478: mov rbx, r8
    rbx = v3154;

    // 0x1817294a3: mov r8, rsi
    r8 = v3086;

    // 0x1817294a6: mov r15, rsi
    r15 = v3086;

    // 0x1817294ad: xor r8, rax
    r8 = v3210;

    // 0x1817294b4: mov rcx, r8
    rcx = v3234;

    // 0x1817294bb: mov rbx, r8
    rbx = v3234;

    // 0x181729508: xor r15, r14
    r15 = v3325;

    // 0x18172950f: mov rcx, r15
    rcx = v3334;

    // 0x181729516: mov rsi, r12
    rsi = v2673;

    // 0x181729519: mov r12, r15
    r12 = v3334;

    // 0x18172954f: mov r8, qword ptr [rsi + 0xc0]
    r8 = v2398;

    // 0x181729580: add rax, qword ptr [rsi + 0x138]
    rax = t11;

    // 0x18172959c: add rax, qword ptr [rsi + 0x178]
    rax = t12;

    // 0x1817295b8: add rax, qword ptr [rsi + 0x50]
    rax = v2234;

    // 0x1817295c3: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x1817295cd: mov rax, qword ptr [rsi + 8]
    rax = v2059;

    // 0x1817295d5: mov rax, qword ptr [rsi + 0x38]
    rax = v2050;

    // 0x1817295e0: mov rax, qword ptr [rsi + 0x78]
    rax = v2048;

    // 0x1817295eb: mov rax, qword ptr [rsi + 0xb8]
    rax = v2054;

    // 0x1817295f9: mov rax, qword ptr [rsi + 0xc8]
    rax = v2051;

    // 0x181729607: mov rax, qword ptr [rsi + 0xf0]
    rax = v2247;

    // 0x181729615: mov rcx, qword ptr [rsi + 0x80]
    rcx = v2049;

    // 0x181729638: mov r12, rdi
    r12 = v3003;

    // 0x181729642: mov rdx, r13
    rdx = v2924;

    // 0x181729645: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2792;

    // 0x18172964c: sub rdx, rdi
    rdx = t13;

    // 0x18172964f: mov rax, rdx
    rax = v3662;

    // 0x181729652: sub rax, r10
    rax = t14;

    // 0x18172965f: add r14, rax
    r14 = t15;

    // 0x181729662: mov rax, qword ptr [rbp - 0xa0]
    rax = v2835;

    // 0x181729669: or rax, qword ptr [rbp - 0x10]
    rax = v2979;

    // 0x181729671: add r14, rdi
    r14 = v3660;

    // 0x181729674: add r14, r10
    r14 = t16;

    // 0x181729692: sub rdx, r15
    rdx = t17;

    // 0x18172969f: add r12, rdx
    r12 = t18;

    // 0x1817296a6: add r15, rdi
    r15 = t19;

    // 0x1817296a9: add r15, r12
    r15 = v3754;

    // 0x1817296ba: add rcx, r9
    rcx = t20;

    // 0x1817296e9: mov r14, rax
    r14 = v3845;

    // 0x181729700: mov r8, rsi
    r8 = v3721;

    // 0x181729801: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3003;

    // 0x181729815: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2895;

    // 0x181729819: sub rdx, rax
    rdx = t21;

    // 0x18172981c: mov r8, qword ptr [rbp - 0x98]
    r8 = v3426;

    // 0x181729826: add rcx, rdx
    rcx = t22;

    // 0x181729833: add rdx, rcx
    rdx = t23;

    // 0x181729843: add rcx, qword ptr [rbp - 0x40]
    rcx = t24;

    // 0x181729847: mov r15, qword ptr [rbp - 0x30]
    r15 = v2865;

    // 0x18172984b: imul rdx, r15
    rdx = v4384;

    // 0x18172984f: sub rcx, rax
    rcx = t25;

    // 0x181729852: sub rcx, rdx
    rcx = t26;

    // 0x18172985f: add rsi, rcx
    rsi = t27;

    // 0x181729862: add rax, qword ptr [rbp - 0xc8]
    rax = t28;

    // 0x181729869: add rax, rdx
    rax = t29;

    // 0x18172986c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2979;

    // 0x181729874: add rax, rsi
    rax = v4449;

    // 0x1817298a2: imul rax, r15
    rax = v4494;

    // 0x1817298a6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3804;

    // 0x1817298b0: mov rsi, rcx
    rsi = v4516;

    // 0x1817298ca: add r13, rcx
    r13 = v4544;

    // 0x1817298da: sub rax, r9
    rax = v4566;

    // 0x1817298e7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3086;

    // 0x1817298eb: xor rsi, rdx
    rsi = v4581;

    // 0x1817298f2: mov rcx, rsi
    rcx = v4592;

    // 0x1817298f9: mov rdi, rsi
    rdi = v4592;

    // 0x181729921: mov rdx, r9
    rdx = v4473;

    // 0x18172992b: imul rcx, r15
    rcx = v4409;

    // 0x18172992f: add rcx, r9
    rcx = v4681;

    // 0x18172995c: mov rax, qword ptr [rbp - 0x60]
    rax = v3623;

    // 0x181729960: mov r12, rax
    r12 = v4738;

    // 0x181729963: sub r12, r9
    r12 = v4740;

    // 0x18172996a: mov rdi, r9
    rdi = v4473;

    // 0x181729987: or rax, rcx
    rax = v4766;

    // 0x181729994: mov r9, rax
    r9 = v4820;

    // 0x181729997: xor r9, rdi
    r9 = v4827;

    // 0x18172999e: mov rcx, r9
    rcx = v4838;

    // 0x1817299a5: mov rdx, r9
    rdx = v4838;

    // 0x1817299bc: mov r10, rax
    r10 = v4820;

    // 0x1817299bf: xor r10, r9
    r10 = v4874;

    // 0x1817299c6: mov rcx, r10
    rcx = v4885;

    // 0x1817299cd: mov r8, r10
    r8 = v4885;

    // 0x1817299ec: mov rcx, r8
    rcx = v4929;

    // 0x1817299ef: sub rcx, rsi
    rcx = v4947;

    // 0x181729a09: mov r11, rax
    r11 = v4820;

    // 0x181729a0c: xor r11, r9
    r11 = v4967;

    // 0x181729a13: mov rcx, r11
    rcx = v4978;

    // 0x181729a1a: mov r10, r11
    r10 = v4978;

    // 0x181729a38: mov r11, rax
    r11 = v4820;

    // 0x181729a3b: xor r11, r9
    r11 = v5025;

    // 0x181729a42: mov rcx, r11
    rcx = v5036;

    // 0x181729a49: mov rbx, r11
    rbx = v5036;

    // 0x181729a79: or r9, rcx
    r9 = v5067;

    // 0x181729a89: xor rax, r9
    rax = v5117;

    // 0x181729a90: mov rcx, rax
    rcx = v5126;

    // 0x181729a97: mov r10, rax
    r10 = v5126;

    // 0x181729ac6: imul r14, rax
    r14 = v4959;

    // 0x181729aca: add r14, rsi
    r14 = v5205;

    // 0x181729ad7: mov r11, qword ptr [rbp - 0x28]
    r11 = v3885;

    // 0x181729adb: mov rax, r11
    rax = v5219;

    // 0x181729ade: xor rax, rsi
    rax = v5217;

    // 0x181729ae5: mov rcx, rax
    rcx = v5230;

    // 0x181729aec: mov rdx, rax
    rdx = v5230;

    // 0x181729b03: mov r10, r11
    r10 = v5219;

    // 0x181729b06: xor r10, r9
    r10 = v5266;

    // 0x181729b0d: mov rcx, r10
    rcx = v5277;

    // 0x181729b14: mov rax, r10
    rax = v5277;

    // 0x181729b36: mov r9, r11
    r9 = v5219;

    // 0x181729b39: xor r9, rsi
    r9 = v5328;

    // 0x181729b40: mov rcx, r9
    rcx = v5339;

    // 0x181729b47: mov r10, r9
    r10 = v5339;

    // 0x181729b75: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3003;

    // 0x181729b97: imul r8, rsi
    r8 = v5441;

    // 0x181729b9b: mov rbx, r8
    rbx = v5449;

    // 0x181729bae: mov r9, r11
    r9 = v5219;

    // 0x181729bb1: xor r9, rsi
    r9 = v5464;

    // 0x181729bb8: mov rcx, r9
    rcx = v5475;

    // 0x181729bbf: mov r10, r9
    r10 = v5475;

    // 0x181729bf1: mov r8, rdx
    r8 = v5545;

    // 0x181729c02: mov r9, r11
    r9 = v5219;

    // 0x181729c05: xor r9, rdx
    r9 = v5565;

    // 0x181729c0c: mov rcx, r9
    rcx = v5576;

    // 0x181729c13: mov rsi, r9
    rsi = v5576;

    // 0x181729c42: lea rax, [rbx + r10]
    rax = v5453;

    // 0x181729c77: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3623;

    // 0x181729c7b: mov rax, rdx
    rax = v5721;

    // 0x181729c81: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4662;

    // 0x181729c88: mov r8, rdx
    r8 = v5721;

    // 0x181729c96: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4473;

    // 0x181729cba: or r8, r12
    r8 = v5770;

    // 0x181729cc7: mov rsi, r8
    rsi = v5824;

    // 0x181729cca: xor rsi, rdx
    rsi = v5831;

    // 0x181729cd1: mov rcx, rsi
    rcx = v5842;

    // 0x181729cd8: mov r9, rsi
    r9 = v5842;

    // 0x181729cf3: mov r11, r8
    r11 = v5824;

    // 0x181729cf6: xor r11, rsi
    r11 = v5882;

    // 0x181729cfd: mov rcx, r11
    rcx = v5893;

    // 0x181729d04: mov rdx, r11
    rdx = v5893;

    // 0x181729d22: mov r11, r8
    r11 = v5824;

    // 0x181729d25: xor r11, rsi
    r11 = v5940;

    // 0x181729d2c: mov rcx, r11
    rcx = v5951;

    // 0x181729d33: mov r12, r11
    r12 = v5951;

    // 0x181729d61: or rax, rcx
    rax = v5982;

    // 0x181729d79: mov rax, r8
    rax = v5824;

    // 0x181729d7c: xor rax, r11
    rax = v6036;

    // 0x181729d83: mov rcx, rax
    rcx = v6047;

    // 0x181729d8a: mov r12, rax
    r12 = v6047;

    // 0x181729d9e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4685;

    // 0x181729dad: mov r15, qword ptr [rbp - 0x10]
    r15 = v2979;

    // 0x181729dd2: mov r13, rcx
    r13 = v6133;

    // 0x181729ddf: xor r8, rax
    r8 = v6142;

    // 0x181729de6: mov rcx, r8
    rcx = v6151;

    // 0x181729ded: mov rsi, r8
    rsi = v6151;

    // 0x181729e05: mov rdx, rsi
    rdx = v6191;

    // 0x181729e0f: sub rdx, r10
    rdx = v6219;

    // 0x181729e12: sub rdx, rbx
    rdx = v6227;

    // 0x181729e1f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3086;

    // 0x181729e23: mov r12, rdi
    r12 = v6245;

    // 0x181729e26: xor r12, r8
    r12 = v6243;

    // 0x181729e2d: mov rcx, r12
    rcx = v6256;

    // 0x181729e34: mov rsi, r12
    rsi = v6256;

    // 0x181729e5c: mov r8, rdi
    r8 = v6245;

    // 0x181729e5f: xor r8, rdx
    r8 = v6306;

    // 0x181729e66: mov rcx, r8
    rcx = v6317;

    // 0x181729e6d: mov r12, r8
    r12 = v6317;

    // 0x181729e98: mov rax, rdi
    rax = v6245;

    // 0x181729e9b: xor rax, r8
    rax = v6373;

    // 0x181729ea2: mov rcx, rax
    rcx = v6384;

    // 0x181729ea9: mov r12, rax
    r12 = v6384;

    // 0x181729ee2: mov r8, rdi
    r8 = v6245;

    // 0x181729ee5: xor r8, rax
    r8 = v6464;

    // 0x181729eec: mov rcx, r8
    rcx = v6475;

    // 0x181729ef3: mov r12, r8
    r12 = v6475;

    // 0x181729f1c: mov r8, rcx
    r8 = v6546;

    // 0x181729f29: xor rdi, rax
    rdi = v6550;

    // 0x181729f30: mov rcx, rdi
    rcx = v6559;

    // 0x181729f37: mov r15, rdi
    r15 = v6559;

    // 0x181729f58: mov rax, r15
    rax = v6608;

    // 0x181729f62: sub rax, r10
    rax = v6636;

    // 0x181729f65: sub rax, rbx
    rax = v6644;

    // 0x181729f68: sub rax, r9
    rax = v6652;

    // 0x181729f86: add r14, rbx
    r14 = v6686;

    // 0x181729f89: add r14, r9
    r14 = v6694;

    // 0x181729f9d: add rax, rdx
    rax = v6712;

    // 0x181729fa0: mov rdx, rax
    rdx = v6724;

    // 0x181729fa7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3541;

    // 0x181729fab: mov r12, qword ptr [rbp - 0x90]
    r12 = v4473;

    // 0x181729fb2: sub rsi, r12
    rsi = v6745;

    // 0x181729fd1: or r11, qword ptr [rbp - 0xd0]
    r11 = v6016;

    // 0x181729fe9: imul rax, rsi
    rax = v6749;

    // 0x181729fed: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3347;

    // 0x181729ff7: add rax, r12
    rax = v6842;

    // 0x181729ffe: mov rdx, rcx
    rdx = v6846;

    // 0x18172a001: or rdi, qword ptr [rbp - 0xa0]
    rdi = v2835;

    // 0x18172a008: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3580;

    // 0x18172a00f: mov rax, qword ptr [rbp - 0x100]
    rax = v3554;

    // 0x18172a016: sub rax, rcx
    rax = t30;

    // 0x18172a019: mov rsi, r13
    rsi = v6140;

    // 0x18172a01c: or rsi, r8
    rsi = v6590;

    // 0x18172a01f: mov r14, qword ptr [rbp - 0x28]
    r14 = v5702;

    // 0x18172a023: or rdi, r14
    rdi = v6908;

    // 0x18172a026: mov r8, qword ptr [rbp - 0x30]
    r8 = v5545;

    // 0x18172a02a: or rdi, r8
    rdi = v6917;

    // 0x18172a02d: or rdi, rsi
    rdi = v6901;

    // 0x18172a034: add rax, rcx
    rax = v6887;

    // 0x18172a037: mov r13, rdx
    r13 = v6878;

    // 0x18172a03e: mov rax, qword ptr [rbp - 0x108]
    rax = v3567;

    // 0x18172a045: sub rax, r12
    rax = v6958;

    // 0x18172a04c: add rax, r12
    rax = v6747;

    // 0x18172a053: mov rax, qword ptr [rbp - 0xf8]
    rax = v3774;

    // 0x18172a05a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3426;

    // 0x18172a061: sub rax, rcx
    rax = t31;

    // 0x18172a068: add rax, qword ptr [rbp - 0xf0]
    rax = v3845;

    // 0x18172a084: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3623;

    // 0x18172a08c: mov r15, qword ptr [rbp - 0x70]
    r15 = v3397;

    // 0x18172a090: mov rax, r15
    rax = v7036;

    // 0x18172a0a9: add r10, rbx
    r10 = v7032;

    // 0x18172a0b4: add r9, qword ptr [rbp - 0xb8]
    r9 = v2792;

    // 0x18172a0c9: add r11, rax
    r11 = v7060;

    // 0x18172a0cc: add r9, rax
    r9 = v7068;

    // 0x18172a0cf: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5187;

    // 0x18172a0d7: add r10, r11
    r10 = v7100;

    // 0x18172a0da: sub r9, r11
    r9 = v7090;

    // 0x18172a0dd: mov rax, qword ptr [rbp - 0x40]
    rax = v5421;

    // 0x18172a0e1: or rax, r14
    rax = v7120;

    // 0x18172a0e4: or rax, r8
    rax = v7122;

    // 0x18172a0e7: or rax, rsi
    rax = v7129;

    // 0x18172a0ea: imul r9, rax
    r9 = v7112;

    // 0x18172a0ee: add r9, r10
    r9 = v7143;

    // 0x18172a102: add r10, qword ptr [rbp - 0xb0]
    r10 = t32;

    // 0x18172a117: add r10, r9
    r10 = t33;

    // 0x18172a135: mov r9, r15
    r9 = v7036;

    // 0x18172a138: or r9, rbx
    r9 = v7098;

    // 0x18172a13b: mov r14, rbx
    r14 = v7098;

    // 0x18172a141: imul r10, rax
    r10 = v7182;

    // 0x18172a145: add r11, r10
    r11 = t34;

    // 0x18172a14f: mov r10, qword ptr [rbp - 0x130]
    r10 = v3593;

    // 0x18172a156: mov r11, qword ptr [rbp - 0x128]
    r11 = v3606;

    // 0x18172a15d: sub r10, r11
    r10 = t35;

    // 0x18172a164: add r10, r11
    r10 = v7249;

    // 0x18172a19a: imul rdi, rax
    rdi = v7284;

    // 0x18172a1a8: mov rdi, rdx
    rdi = v7030;

    // 0x18172a1c0: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5743;

    // 0x18172a1ce: or rdx, rdi
    rdx = v7343;

    // 0x18172a1ed: add r10, qword ptr [rbp - 0xc8]
    r10 = t36;

    // 0x18172a1f4: or rsi, qword ptr [rbp - 0x58]
    rsi = v6781;

    // 0x18172a1f8: imul rsi, r10
    rsi = v7394;

    // 0x18172a1fc: add rsi, rdi
    rsi = t37;

    // 0x18172a210: add rdx, qword ptr [rbp - 0x148]
    rdx = t38;

    // 0x18172a232: imul rdx, rax
    rdx = v7434;

    // 0x18172a236: add rdi, rdx
    rdi = t39;

    // 0x18172a25c: mov r8, qword ptr [rbp - 0x68]
    r8 = v3086;

    // 0x18172a260: mov rdx, r8
    rdx = v7532;

    // 0x18172a263: sub rdx, r12
    rdx = v7534;

    // 0x18172a26a: add r12, r9
    r12 = v7544;

    // 0x18172a26d: mov r15, qword ptr [rbp - 0x48]
    r15 = v4662;

    // 0x18172a271: sub r15, r9
    r15 = v7556;

    // 0x18172a2a5: add rsi, r15
    rsi = v7558;

    // 0x18172a2a8: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5421;

    // 0x18172a2b0: add r9, rsi
    r9 = v7655;

    // 0x18172a2b3: sub rdx, r9
    rdx = v7536;

    // 0x18172a2c4: add rdi, r15
    rdi = v7558;

    // 0x18172a2d1: mov r15, qword ptr [rbp - 0x70]
    r15 = v3397;

    // 0x18172a2e3: add r9, r10
    r9 = v7697;

    // 0x18172a2e6: imul r9, r14
    r9 = v7699;

    // 0x18172a2fa: imul r11, rbx
    r11 = v7721;

    // 0x18172a30e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5545;

    // 0x18172a316: mov r8, qword ptr [rbp - 0x28]
    r8 = v5702;

    // 0x18172a31a: or rbx, r8
    rbx = v7757;

    // 0x18172a321: sub rdi, rbx
    rdi = v7681;

    // 0x18172a324: sub rdi, rsi
    rdi = v7770;

    // 0x18172a327: add rsi, r12
    rsi = v7548;

    // 0x18172a32a: sub rdx, rbx
    rdx = v7667;

    // 0x18172a32d: add rsi, rbx
    rsi = v7766;

    // 0x18172a330: mov r12, qword ptr [rbp - 0x18]
    r12 = v6140;

    // 0x18172a338: sub rdx, rdi
    rdx = v7794;

    // 0x18172a33b: add rsi, rdi
    rsi = v7812;

    // 0x18172a343: add rsi, rdx
    rsi = v7832;

    // 0x18172a365: add rsi, qword ptr [rbp - 0x150]
    rsi = t40;

    // 0x18172a36c: imul rsi, rax
    rsi = v7863;

    // 0x18172a37d: add rax, rsi
    rax = t41;

    // 0x18172a39c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3528;

    // 0x18172a3a3: mov rax, rcx
    rax = v7918;

    // 0x18172a3a9: mov rsi, rax
    rsi = v7922;

    // 0x18172a3ac: sub rsi, rdx
    rsi = v7930;

    // 0x18172a3bc: imul rdi, qword ptr [rbp - 0x38]
    rdi = v7942;

    // 0x18172a3d5: mov r13, r8
    r13 = v7757;

    // 0x18172a3d8: mov r8, qword ptr [rbp - 0x50]
    r8 = v6191;

    // 0x18172a3dc: sub r8, rdx
    r8 = v7978;

    // 0x18172a3e2: sub r8, rbx
    r8 = v7988;

    // 0x18172a3f6: sub rsi, rbx
    rsi = v7954;

    // 0x18172a3f9: sub rsi, r15
    rsi = v8018;

    // 0x18172a409: add rdx, rcx
    rdx = v7918;

    // 0x18172a40f: add rdx, rbx
    rdx = v8052;

    // 0x18172a412: add rdx, r15
    rdx = v8060;

    // 0x18172a422: mov r8, qword ptr [rbp - 0x10]
    r8 = v6590;

    // 0x18172a42a: add rsi, r12
    rsi = v8078;

    // 0x18172a42d: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3347;

    // 0x18172a43c: mov rbx, qword ptr [rbp - 0x120]
    rbx = v4929;

    // 0x18172a457: sub rax, rdx
    rax = v8115;

    // 0x18172a46a: add rbx, rdx
    rbx = v8155;

    // 0x18172a47e: add rax, rsi
    rax = v8173;

    // 0x18172a4a1: add rdx, rax
    rdx = v8210;

    // 0x18172a4ce: add rdx, rax
    rdx = v8243;

    // 0x18172a4d9: sub r10, r14
    r10 = v7733;

    // 0x18172a4ed: sub r10, rax
    r10 = v8274;

    // 0x18172a502: sub r10, rdx
    r10 = v8296;

    // 0x18172a520: add r9, r14
    r9 = v8348;

    // 0x18172a523: add r9, rax
    r9 = v8356;

    // 0x18172a526: add r9, rdx
    r9 = v8364;

    // 0x18172a529: add r9, rsi
    r9 = v8372;

    // 0x18172a544: pop rbp
    rbp = v2057;

    // 0x1803f2387: mov rsp, r12
    rsp = v8100;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6859;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6937;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6972;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7007;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7147;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7228;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7263;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7312;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7413;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7462;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7836;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7885;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v8438;

    // 0x180019c53: mov rbp, rdx
    rbp = v8448;

    // 0x180019c56: mov rsi, rcx
    rsi = v8446;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v6078;

    // 0x180019c6b: mov rdi, r9
    rdi = v8460;

    // 0x180019c6e: imul rdi, rdx
    rdi = t42;

    // 0x180019c72: mov r8, rdi
    r8 = v8626;

    // 0x180019c75: shr r8, 0x20
    r8 = t43;

    // 0x180019c79: mov rcx, rdi
    rcx = v8626;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t44;

    // 0x180019c80: shr r8, cl
    r8 = t45;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v8665;

    // 0x180019c97: sub rcx, r12
    rcx = v8667;

    // 0x180019ca3: xor rdi, r8
    rdi = t46;

    // 0x180019ca6: imul rdi, rdx
    rdi = t47;

    // 0x180019caa: xor rdi, r9
    rdi = t48;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v8663;

    // 0x180019cb8: sub rcx, r13
    rcx = v8717;

    // 0x180019cc4: sub rax, r13
    rax = v8665;

    // 0x180019cd1: imul rcx, rdi
    rcx = t49;

    // 0x180019cdf: xor r15, rcx
    r15 = t50;

    // 0x180019ce7: mov rbp, rax
    rbp = v8740;

    // 0x180019cea: mov ecx, r15d
    rcx = t51;

    // 0x180019cfa: imul rcx, rdi
    rcx = t52;

    // 0x180019d08: xor rdx, rcx
    rdx = t53;

    // 0x180019d0b: mov rcx, rdx
    rcx = v8794;

    // 0x180019d0e: xor rcx, rbp
    rcx = v8801;

    // 0x180019d11: add rbp, rax
    rbp = v8740;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v8738;

    // 0x180019d23: cmova rbp, rdx
    rbp = t54;

    // 0x180019d31: imul rax, rdi
    rax = t55;

    // 0x180019d44: xor rcx, r9
    rcx = t56;

    // 0x180019d47: xor rcx, rax
    rcx = t57;

    // 0x180019d54: imul rax, rdi
    rax = t58;

    // 0x180019d5f: sub r8, rax
    r8 = t59;

    // 0x180019d62: mov rdx, rbp
    rdx = v8847;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t60;
    *(uint8_t*)0x7fff001fee4e = t61;
    *(uint8_t*)0x7fff001fee4d = t62;
    *(uint8_t*)0x7fff001fee4c = t63;
    *(uint8_t*)0x7fff001fee4b = t64;
    *(uint8_t*)0x7fff001fee4a = t65;
    *(uint8_t*)0x7fff001fee49 = t66;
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
    *(uint8_t*)0x7fff001fee7f = t67;
    *(uint8_t*)0x7fff001fee7e = t68;
    *(uint8_t*)0x7fff001fee7d = t69;
    *(uint8_t*)0x7fff001fee7c = t70;
    *(uint8_t*)0x7fff001fee7b = t71;
    *(uint8_t*)0x7fff001fee7a = t72;
    *(uint8_t*)0x7fff001fee79 = t73;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t74;
    *(uint8_t*)0x7fff001fee26 = t75;
    *(uint8_t*)0x7fff001fee25 = t76;
    *(uint8_t*)0x7fff001fee24 = t77;
    *(uint8_t*)0x7fff001fee23 = t78;
    *(uint8_t*)0x7fff001fee22 = t79;
    *(uint8_t*)0x7fff001fee21 = t80;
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
    *(uint8_t*)0x7fff001feebf = t81;
    *(uint8_t*)0x7fff001feebe = t82;
    *(uint8_t*)0x7fff001feebd = t83;
    *(uint8_t*)0x7fff001feebc = t84;
    *(uint8_t*)0x7fff001feebb = t85;
    *(uint8_t*)0x7fff001feeba = t86;
    *(uint8_t*)0x7fff001feeb9 = t87;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t88;
    *(uint8_t*)0x7fff001feec6 = t89;
    *(uint8_t*)0x7fff001feec5 = t90;
    *(uint8_t*)0x7fff001feec4 = t91;
    *(uint8_t*)0x7fff001feec3 = t92;
    *(uint8_t*)0x7fff001feec2 = t93;
    *(uint8_t*)0x7fff001feec1 = t94;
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
    *(uint8_t*)0x7fff001feee7 = t95;
    *(uint8_t*)0x7fff001feee6 = t96;
    *(uint8_t*)0x7fff001feee5 = t97;
    *(uint8_t*)0x7fff001feee4 = t98;
    *(uint8_t*)0x7fff001feee3 = t99;
    *(uint8_t*)0x7fff001feee2 = t100;
    *(uint8_t*)0x7fff001feee1 = t101;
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
    *(uint8_t*)0x7fff001feeff = t102;
    *(uint8_t*)0x7fff001feefe = t103;
    *(uint8_t*)0x7fff001feefd = t104;
    *(uint8_t*)0x7fff001feefc = t105;
    *(uint8_t*)0x7fff001feefb = t106;
    *(uint8_t*)0x7fff001feefa = t107;
    *(uint8_t*)0x7fff001feef9 = t108;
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
    *(uint8_t*)0x7fff001fef0f = t109;
    *(uint8_t*)0x7fff001fef0e = t110;
    *(uint8_t*)0x7fff001fef0d = t111;
    *(uint8_t*)0x7fff001fef0c = t112;
    *(uint8_t*)0x7fff001fef0b = t113;
    *(uint8_t*)0x7fff001fef0a = t114;
    *(uint8_t*)0x7fff001fef09 = t115;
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
    *(uint8_t*)0x7fff001fef37 = t116;
    *(uint8_t*)0x7fff001fef36 = t117;
    *(uint8_t*)0x7fff001fef35 = t118;
    *(uint8_t*)0x7fff001fef34 = t119;
    *(uint8_t*)0x7fff001fef33 = t120;
    *(uint8_t*)0x7fff001fef32 = t121;
    *(uint8_t*)0x7fff001fef31 = t122;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t123;
    *(uint8_t*)0x7fff001fef66 = t124;
    *(uint8_t*)0x7fff001fef65 = t125;
    *(uint8_t*)0x7fff001fef64 = t126;
    *(uint8_t*)0x7fff001fef63 = t127;
    *(uint8_t*)0x7fff001fef62 = t128;
    *(uint8_t*)0x7fff001fef61 = t129;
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
    *(uint8_t*)0x7fff001fef7f = t130;
    *(uint8_t*)0x7fff001fef7e = t131;
    *(uint8_t*)0x7fff001fef7d = t132;
    *(uint8_t*)0x7fff001fef7c = t133;
    *(uint8_t*)0x7fff001fef7b = t134;
    *(uint8_t*)0x7fff001fef7a = t135;
    *(uint8_t*)0x7fff001fef79 = t136;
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
    *(uint8_t*)0x7fff001fefbf = t137;
    *(uint8_t*)0x7fff001fefbe = t138;
    *(uint8_t*)0x7fff001fefbd = t139;
    *(uint8_t*)0x7fff001fefbc = t140;
    *(uint8_t*)0x7fff001fefbb = t141;
    *(uint8_t*)0x7fff001fefba = t142;
    *(uint8_t*)0x7fff001fefb9 = t143;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f0304: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809239c7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809239d8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18172931d: push rbp
    *(uint8_t*)0x7fff001fee37 = t137;
    *(uint8_t*)0x7fff001fee36 = t138;
    *(uint8_t*)0x7fff001fee35 = t139;
    *(uint8_t*)0x7fff001fee34 = t140;
    *(uint8_t*)0x7fff001fee33 = t141;
    *(uint8_t*)0x7fff001fee32 = t142;
    *(uint8_t*)0x7fff001fee31 = t143;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181729330: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t144;
    *(uint8_t*)0x7fff001fed7e = t145;
    *(uint8_t*)0x7fff001fed7d = t146;
    *(uint8_t*)0x7fff001fed7c = t147;
    *(uint8_t*)0x7fff001fed7b = t148;
    *(uint8_t*)0x7fff001fed7a = t149;
    *(uint8_t*)0x7fff001fed79 = t150;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x181729360: cmp r10, rax
    *(bytes<0>*)<sym> = 0x433b964f2ab606ed;

    // 0x181729367: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2835;

    // 0x18172937a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x433b964f2ab606ee;

    // 0x181729384: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2865;

    // 0x18172938e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t151;
    *(uint8_t*)0x7fff001fed6e = t152;
    *(uint8_t*)0x7fff001fed6d = t153;
    *(uint8_t*)0x7fff001fed6c = t154;
    *(uint8_t*)0x7fff001fed6b = t155;
    *(uint8_t*)0x7fff001fed6a = t156;
    *(uint8_t*)0x7fff001fed69 = t157;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x181729398: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t158;
    *(uint8_t*)0x7fff001fedee = t159;
    *(uint8_t*)0x7fff001feded = t160;
    *(uint8_t*)0x7fff001fedec = t161;
    *(uint8_t*)0x7fff001fedeb = t162;
    *(uint8_t*)0x7fff001fedea = t163;
    *(uint8_t*)0x7fff001fede9 = t164;
    *(uint64_t*)0x7fff001fede8 = v2895;

    // 0x1817293c7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf28ff2cb6ac819ef;

    // 0x1817293ca: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1817293db: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf28ff2cb6ac819f0;

    // 0x1817293e5: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2979;

    // 0x1817293ff: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t165;
    *(uint8_t*)0x7fff001fedf6 = t166;
    *(uint8_t*)0x7fff001fedf5 = t167;
    *(uint8_t*)0x7fff001fedf4 = t168;
    *(uint8_t*)0x7fff001fedf3 = t169;
    *(uint8_t*)0x7fff001fedf2 = t170;
    *(uint8_t*)0x7fff001fedf1 = t171;
    *(uint64_t*)0x7fff001fedf0 = v3007;

    // 0x1817294a9: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3086;

    // 0x181729537: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x80c465a186afe215;

    // 0x181729544: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3397;

    // 0x181729548: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v3347;

    // 0x18172956b: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xe3;
    *(uint8_t*)0x7fff001fecf6 = 0x5;
    *(uint8_t*)0x7fff001fecf5 = 0xb4;
    *(uint8_t*)0x7fff001fecf4 = 0x6e;
    *(uint8_t*)0x7fff001fecf3 = 0x54;
    *(uint8_t*)0x7fff001fecf2 = 0xd2;
    *(uint8_t*)0x7fff001fecf1 = 0x74;
    *(uint64_t*)0x7fff001fecf0 = v3434;

    // 0x181729587: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t172;
    *(uint8_t*)0x7fff001fecee = t173;
    *(uint8_t*)0x7fff001feced = t174;
    *(uint8_t*)0x7fff001fecec = t175;
    *(uint8_t*)0x7fff001feceb = t176;
    *(uint8_t*)0x7fff001fecea = t177;
    *(uint8_t*)0x7fff001fece9 = t178;
    *(uint64_t*)0x7fff001fece8 = v3459;

    // 0x1817295a3: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t179;
    *(uint8_t*)0x7fff001fece6 = t180;
    *(uint8_t*)0x7fff001fece5 = t181;
    *(uint8_t*)0x7fff001fece4 = t182;
    *(uint8_t*)0x7fff001fece3 = t183;
    *(uint8_t*)0x7fff001fece2 = t184;
    *(uint8_t*)0x7fff001fece1 = t185;
    *(uint64_t*)0x7fff001fece0 = v3484;

    // 0x1817295bc: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v3509;

    // 0x1817295c6: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x97;
    *(uint8_t*)0x7fff001fed76 = 0x52;
    *(uint8_t*)0x7fff001fed75 = 0x2;
    *(uint8_t*)0x7fff001fed74 = 0x38;
    *(uint8_t*)0x7fff001fed73 = 0x12;
    *(uint8_t*)0x7fff001fed72 = 0x36;
    *(uint8_t*)0x7fff001fed71 = 0x1b;
    *(uint64_t*)0x7fff001fed70 = v3528;

    // 0x1817295d1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t186;
    *(uint8_t*)0x7fff001fedde = t187;
    *(uint8_t*)0x7fff001feddd = t188;
    *(uint8_t*)0x7fff001feddc = t189;
    *(uint8_t*)0x7fff001feddb = t190;
    *(uint8_t*)0x7fff001fedda = t191;
    *(uint8_t*)0x7fff001fedd9 = t192;
    *(uint64_t*)0x7fff001fedd8 = v3541;

    // 0x1817295d9: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t193;
    *(uint8_t*)0x7fff001fed36 = t194;
    *(uint8_t*)0x7fff001fed35 = t195;
    *(uint8_t*)0x7fff001fed34 = t196;
    *(uint8_t*)0x7fff001fed33 = t197;
    *(uint8_t*)0x7fff001fed32 = t198;
    *(uint8_t*)0x7fff001fed31 = t199;
    *(uint64_t*)0x7fff001fed30 = v3554;

    // 0x1817295e4: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t200;
    *(uint8_t*)0x7fff001fed2e = t201;
    *(uint8_t*)0x7fff001fed2d = t202;
    *(uint8_t*)0x7fff001fed2c = t203;
    *(uint8_t*)0x7fff001fed2b = t204;
    *(uint8_t*)0x7fff001fed2a = t205;
    *(uint8_t*)0x7fff001fed29 = t206;
    *(uint64_t*)0x7fff001fed28 = v3567;

    // 0x1817295f2: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t207;
    *(uint8_t*)0x7fff001fed86 = t208;
    *(uint8_t*)0x7fff001fed85 = t209;
    *(uint8_t*)0x7fff001fed84 = t210;
    *(uint8_t*)0x7fff001fed83 = t211;
    *(uint8_t*)0x7fff001fed82 = t212;
    *(uint8_t*)0x7fff001fed81 = t213;
    *(uint64_t*)0x7fff001fed80 = v3580;

    // 0x181729600: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t214;
    *(uint8_t*)0x7fff001fed06 = t215;
    *(uint8_t*)0x7fff001fed05 = t216;
    *(uint8_t*)0x7fff001fed04 = t217;
    *(uint8_t*)0x7fff001fed03 = t218;
    *(uint8_t*)0x7fff001fed02 = t219;
    *(uint8_t*)0x7fff001fed01 = t220;
    *(uint64_t*)0x7fff001fed00 = v3593;

    // 0x18172960e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t221;
    *(uint8_t*)0x7fff001fed0e = t222;
    *(uint8_t*)0x7fff001fed0d = t223;
    *(uint8_t*)0x7fff001fed0c = t224;
    *(uint8_t*)0x7fff001fed0b = t225;
    *(uint8_t*)0x7fff001fed0a = t226;
    *(uint8_t*)0x7fff001fed09 = t227;
    *(uint64_t*)0x7fff001fed08 = v3606;

    // 0x18172962a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3623;

    // 0x18172963b: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3003;

    // 0x1817296bd: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t228;
    *(uint8_t*)0x7fff001fed3e = t229;
    *(uint8_t*)0x7fff001fed3d = t230;
    *(uint8_t*)0x7fff001fed3c = t231;
    *(uint8_t*)0x7fff001fed3b = t232;
    *(uint8_t*)0x7fff001fed3a = t233;
    *(uint8_t*)0x7fff001fed39 = t234;
    *(uint64_t*)0x7fff001fed38 = v3774;

    // 0x1817296c4: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v3426;

    // 0x1817296ce: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3804;

    // 0x1817296ec: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v3845;

    // 0x181729713: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3885;

    // 0x181729723: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18172972b: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18172975a: cmp r12w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181729761: test ecx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181729770: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817297a3: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x1817297ac: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4203;

    // 0x1817297b9: mov dword ptr [rbp - 0x80], esi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1817297bf: mov dword ptr [rbp - 0x78], esi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1817297c8: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1817297d6: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4266;

    // 0x1817297e1: mov byte ptr [r9 + r14], al
    *(uint8_t*)0x7fff001ff02e = 0x0;

    // 0x1817297ec: mov dword ptr [rbp - 0x7c], edx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1817297f1: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x18172991a: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x15;
    *(uint8_t*)0x7fff001fecfe = 0x4d;
    *(uint8_t*)0x7fff001fecfd = 0x99;
    *(uint8_t*)0x7fff001fecfc = 0x9a;
    *(uint8_t*)0x7fff001fecfb = 0xcf;
    *(uint8_t*)0x7fff001fecfa = 0xd4;
    *(uint8_t*)0x7fff001fecf9 = 0x85;
    *(uint64_t*)0x7fff001fecf8 = v4642;

    // 0x181729927: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4662;

    // 0x181729932: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4685;

    // 0x181729936: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4473;

    // 0x181729974: cmp rcx, rdx
    *(bytes<0>*)<sym> = v4766;

    // 0x18172997a: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1817299e5: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x2c;
    *(uint8_t*)0x7fff001fed16 = 0x88;
    *(uint8_t*)0x7fff001fed15 = 0x3d;
    *(uint8_t*)0x7fff001fed14 = 0xd6;
    *(uint8_t*)0x7fff001fed13 = 0xde;
    *(uint8_t*)0x7fff001fed12 = 0x1d;
    *(uint8_t*)0x7fff001fed11 = 0x8d;
    *(uint64_t*)0x7fff001fed10 = v4929;

    // 0x181729ab5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181729ac2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5187;

    // 0x181729b7e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x2c;

    // 0x181729b86: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5421;

    // 0x181729be0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe2c271977227fbd2;

    // 0x181729bf4: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5545;

    // 0x181729c2a: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v5453;

    // 0x181729c46: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x4f;
    *(uint8_t*)0x7fff001fed5e = 0x7f;
    *(uint8_t*)0x7fff001fed5d = 0x8f;
    *(uint8_t*)0x7fff001fed5c = 0x5d;
    *(uint8_t*)0x7fff001fed5b = 0x8b;
    *(uint8_t*)0x7fff001fed5a = 0xd8;
    *(uint8_t*)0x7fff001fed59 = 0x23;
    *(uint64_t*)0x7fff001fed58 = v5664;

    // 0x181729c65: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5702;

    // 0x181729c8f: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5743;

    // 0x181729ca4: cmp r12, rax
    *(bytes<0>*)<sym> = v5770;

    // 0x181729cab: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181729d64: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6016;

    // 0x181729da2: mov qword ptr [rcx + r13], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v6078;

    // 0x181729e01: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x37;
    *(uint8_t*)0x7fff001fede6 = 0x36;
    *(uint8_t*)0x7fff001fede5 = 0x9c;
    *(uint8_t*)0x7fff001fede4 = 0x4f;
    *(uint8_t*)0x7fff001fede3 = 0x37;
    *(uint8_t*)0x7fff001fede2 = 0x3f;
    *(uint8_t*)0x7fff001fede1 = 0x91;
    *(uint64_t*)0x7fff001fede0 = v6191;

    // 0x181729ece: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6140;

    // 0x181729f16: cmp r12, rax
    *(bytes<0>*)<sym> = 0x16f2760eaa56f86d;

    // 0x181729f51: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0xa7;
    *(uint8_t*)0x7fff001fed4e = 0x38;
    *(uint8_t*)0x7fff001fed4d = 0x9e;
    *(uint8_t*)0x7fff001fed4c = 0x1f;
    *(uint8_t*)0x7fff001fed4b = 0xf1;
    *(uint8_t*)0x7fff001fed4a = 0xe9;
    *(uint8_t*)0x7fff001fed49 = 0x88;
    *(uint64_t*)0x7fff001fed48 = v6608;

    // 0x181729fa3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x1a;
    *(uint8_t*)0x7fff001fee16 = 0xbb;
    *(uint8_t*)0x7fff001fee15 = 0x81;
    *(uint8_t*)0x7fff001fee14 = 0xa6;
    *(uint8_t*)0x7fff001fee13 = 0x3;
    *(uint8_t*)0x7fff001fee12 = 0xe8;
    *(uint8_t*)0x7fff001fee11 = 0x53;
    *(uint64_t*)0x7fff001fee10 = v6724;

    // 0x181729fcd: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6781;

    // 0x181729fe2: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6590;

    // 0x181729ff4: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = 0x1a;
    *(uint8_t*)0x7fff001fee46 = 0xbb;
    *(uint8_t*)0x7fff001fee45 = 0x81;
    *(uint8_t*)0x7fff001fee44 = 0xa6;
    *(uint8_t*)0x7fff001fee43 = 0x3;
    *(uint8_t*)0x7fff001fee42 = 0xe8;
    *(uint8_t*)0x7fff001fee41 = 0x53;
    *(uint64_t*)0x7fff001fee40 = v6732;

    // 0x181729ffa: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t235;
    *(uint8_t*)0x7fff001fee4e = t236;
    *(uint8_t*)0x7fff001fee4d = t237;
    *(uint8_t*)0x7fff001fee4c = t238;
    *(uint8_t*)0x7fff001fee4b = t239;
    *(uint8_t*)0x7fff001fee4a = t240;
    *(uint8_t*)0x7fff001fee49 = t241;
    *(uint64_t*)0x7fff001fee48 = v6859;

    // 0x18172a03a: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t242;
    *(uint8_t*)0x7fff001fee7e = t243;
    *(uint8_t*)0x7fff001fee7d = t244;
    *(uint8_t*)0x7fff001fee7c = t245;
    *(uint8_t*)0x7fff001fee7b = t246;
    *(uint8_t*)0x7fff001fee7a = t247;
    *(uint8_t*)0x7fff001fee79 = t248;
    *(uint64_t*)0x7fff001fee78 = v6937;

    // 0x18172a04f: mov qword ptr [rdx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6972;

    // 0x18172a06f: mov qword ptr [rdx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v7007;

    // 0x18172a0f1: mov qword ptr [r13 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t249;
    *(uint8_t*)0x7fff001feee6 = t250;
    *(uint8_t*)0x7fff001feee5 = t251;
    *(uint8_t*)0x7fff001feee4 = t252;
    *(uint8_t*)0x7fff001feee3 = t253;
    *(uint8_t*)0x7fff001feee2 = t254;
    *(uint8_t*)0x7fff001feee1 = t255;
    *(uint64_t*)0x7fff001feee0 = v7147;

    // 0x18172a148: mov qword ptr [r13 + 0xb8], r11
    *(uint8_t*)0x7fff001feeff = t256;
    *(uint8_t*)0x7fff001feefe = t257;
    *(uint8_t*)0x7fff001feefd = t258;
    *(uint8_t*)0x7fff001feefc = t259;
    *(uint8_t*)0x7fff001feefb = t260;
    *(uint8_t*)0x7fff001feefa = t261;
    *(uint8_t*)0x7fff001feef9 = t262;
    *(uint64_t*)0x7fff001feef8 = v7228;

    // 0x18172a167: mov qword ptr [r13 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t263;
    *(uint8_t*)0x7fff001fef0e = t264;
    *(uint8_t*)0x7fff001fef0d = t265;
    *(uint8_t*)0x7fff001fef0c = t266;
    *(uint8_t*)0x7fff001fef0b = t267;
    *(uint8_t*)0x7fff001fef0a = t268;
    *(uint8_t*)0x7fff001fef09 = t269;
    *(uint64_t*)0x7fff001fef08 = v7263;

    // 0x18172a1a1: mov qword ptr [r13 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7312;

    // 0x18172a1bc: cmp rdi, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x18172a1ff: mov qword ptr [r13 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t270;
    *(uint8_t*)0x7fff001fef66 = t271;
    *(uint8_t*)0x7fff001fef65 = t272;
    *(uint8_t*)0x7fff001fef64 = t273;
    *(uint8_t*)0x7fff001fef63 = t274;
    *(uint8_t*)0x7fff001fef62 = t275;
    *(uint8_t*)0x7fff001fef61 = t276;
    *(uint64_t*)0x7fff001fef60 = v7413;

    // 0x18172a27a: cmp dword ptr [rbp - 0x118], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18172a28f: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18172a296: mov qword ptr [r13 + 0x138], rdi
    *(uint8_t*)0x7fff001fef7f = t277;
    *(uint8_t*)0x7fff001fef7e = t278;
    *(uint8_t*)0x7fff001fef7d = t279;
    *(uint8_t*)0x7fff001fef7c = t280;
    *(uint8_t*)0x7fff001fef7b = t281;
    *(uint8_t*)0x7fff001fef7a = t282;
    *(uint8_t*)0x7fff001fef79 = t283;
    *(uint64_t*)0x7fff001fef78 = v7462;

    // 0x18172a346: mov qword ptr [r13 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v7836;

    // 0x18172a380: mov qword ptr [r13 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t284;
    *(uint8_t*)0x7fff001fefbe = t285;
    *(uint8_t*)0x7fff001fefbd = t286;
    *(uint8_t*)0x7fff001fefbc = t287;
    *(uint8_t*)0x7fff001fefbb = t288;
    *(uint8_t*)0x7fff001fefba = t289;
    *(uint8_t*)0x7fff001fefb9 = t290;
    *(uint64_t*)0x7fff001fefb8 = v7885;

    // 0x18172a434: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8092;

    // 0x18172a481: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8185;

    // 0x18172a4a4: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v8212;

    // 0x18172a4d1: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v8255;

    // 0x1803f238a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x23;
    *(uint64_t*)0x7fff001fee38 = 0x1803f238f;

    // 0x1803f2397: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x23;
    *(uint64_t*)0x7fff001feff8 = 0x1803f239c;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t291;
    *(uint8_t*)0x7fff001feff6 = t292;
    *(uint8_t*)0x7fff001feff5 = t293;
    *(uint8_t*)0x7fff001feff4 = t294;
    *(uint8_t*)0x7fff001feff3 = t295;
    *(uint8_t*)0x7fff001feff2 = t296;
    *(uint8_t*)0x7fff001feff1 = t297;
    *(uint64_t*)0x7fff001feff0 = v8454;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t298;
    *(uint8_t*)0x7fff001fefee = t299;
    *(uint8_t*)0x7fff001fefed = t300;
    *(uint8_t*)0x7fff001fefec = t301;
    *(uint8_t*)0x7fff001fefeb = t302;
    *(uint8_t*)0x7fff001fefea = t303;
    *(uint8_t*)0x7fff001fefe9 = t304;
    *(uint64_t*)0x7fff001fefe8 = v8458;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t305;
    *(uint8_t*)0x7fff001fefe6 = t306;
    *(uint8_t*)0x7fff001fefe5 = t307;
    *(uint8_t*)0x7fff001fefe4 = t308;
    *(uint8_t*)0x7fff001fefe3 = t309;
    *(uint8_t*)0x7fff001fefe2 = t310;
    *(uint8_t*)0x7fff001fefe1 = t311;
    *(uint64_t*)0x7fff001fefe0 = v8478;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8468;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t312;
    *(uint8_t*)0x7fff001fefd6 = t313;
    *(uint8_t*)0x7fff001fefd5 = t314;
    *(uint8_t*)0x7fff001fefd4 = t315;
    *(uint8_t*)0x7fff001fefd3 = t316;
    *(uint8_t*)0x7fff001fefd2 = t317;
    *(uint8_t*)0x7fff001fefd1 = t318;
    *(uint64_t*)0x7fff001fefd0 = v8474;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t319;
    *(uint8_t*)0x7fff001fefce = t320;
    *(uint8_t*)0x7fff001fefcd = t321;
    *(uint8_t*)0x7fff001fefcc = t322;
    *(uint8_t*)0x7fff001fefcb = t323;
    *(uint8_t*)0x7fff001fefca = t324;
    *(uint8_t*)0x7fff001fefc9 = t325;
    *(uint64_t*)0x7fff001fefc8 = v8432;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t326;
    *(uint8_t*)0x7fff001fefc6 = t327;
    *(uint8_t*)0x7fff001fefc5 = t328;
    *(uint8_t*)0x7fff001fefc4 = t329;
    *(uint8_t*)0x7fff001fefc3 = t330;
    *(uint8_t*)0x7fff001fefc2 = t331;
    *(uint8_t*)0x7fff001fefc1 = t332;
    *(uint64_t*)0x7fff001fefc0 = v8488;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t333;
    *(uint8_t*)0x7fff001fefbe = t334;
    *(uint8_t*)0x7fff001fefbd = t335;
    *(uint8_t*)0x7fff001fefbc = t336;
    *(uint8_t*)0x7fff001fefbb = t337;
    *(uint8_t*)0x7fff001fefba = t338;
    *(uint8_t*)0x7fff001fefb9 = t339;
    *(uint64_t*)0x7fff001fefb8 = v8466;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v8620;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v8620;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t340;
    *(uint8_t*)0x7fff001fefb6 = t341;
    *(uint8_t*)0x7fff001fefb5 = t342;
    *(uint8_t*)0x7fff001fefb4 = t343;
    *(uint8_t*)0x7fff001fefb3 = t344;
    *(uint8_t*)0x7fff001fefb2 = t345;
    *(uint8_t*)0x7fff001fefb1 = t346;
    *(uint64_t*)0x7fff001fefb0 = v8614;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8719;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v8616;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t347;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8738;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t348;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t349;
    *(uint8_t*)0x7fff001fefa6 = t350;
    *(uint8_t*)0x7fff001fefa5 = t351;
    *(uint8_t*)0x7fff001fefa4 = t352;
    *(uint8_t*)0x7fff001fefa3 = t353;
    *(uint8_t*)0x7fff001fefa2 = t354;
    *(uint8_t*)0x7fff001fefa1 = t355;
    *(uint64_t*)0x7fff001fefa0 = v8460;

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
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;
```
