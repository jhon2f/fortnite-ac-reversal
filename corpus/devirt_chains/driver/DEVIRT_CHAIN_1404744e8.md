# Devirtualized pseudocode — chain driver_1404744e8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404744e8` |
| seed | `0xe67e06d2994efc1` |
| insns_emulated | `4000` |
| expected_insns | `1409` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2598a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1348 |
| raw mem_writes | 6503 |
| stmts after lifting | 2951 |
| constant-only writes before fold | 1899 |
| constant-only writes after fold  | 1899 |
| byte-stores coalesced | 236 |
| stmts killed by DCE | 1077 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2598c
```

## CSE common sub-expressions

```
    t1 = (v2968 - v2805)
    t2 = (v2970 + v2950)
    t3 = (v2978 - v2870)
    t4 = (v3002 + v2994)
    t5 = (v3083 + v2053)
    t6 = (v3429 - v3416)
    t7 = (v3450 - v2818)
    t8 = (v3452 - v3747)
    t9 = (v3806 + v3754)
   t10 = (v3747 + v3431)
   t11 = (v4138 + v4130)
   t12 = (v4928 - v4930)
   t13 = (v4946 - v4930)
   t14 = (v4956 + v4897)
   t15 = (v4972 + v4964)
   t16 = (v7381 & v7383)
   t17 = (v7385 + v7385)
   t18 = (v7400 + v7383)
   t19 = (v7402 - v7392)
   t20 = (v7420 - v7422)
   t21 = (v7410 & v7438)
   t22 = (v7447 >> 0x28)
   t23 = (v7383 >> 0x27)
   t24 = zext<?>(v7463)
   t25 = zext<?>(v7481)
   t26 = (v7412 & v7438)
   t27 = zext<?>(v7505)
   t28 = zext<?>(v7514)
   t29 = (v7515 << 0x28)
   t30 = (v7523 | v7490)
   t31 = (v7537 - v7422)
   t32 = (v7629 & v7438)
   t33 = (v7648 >> 0x28)
   t34 = zext<?>(v7668)
   t35 = zext<?>(v7693)
   t36 = zext<?>(v7717)
   t37 = (v7718 << 0x28)
   t38 = (v7618 - v7733)
   t39 = (v7742 - v7733)
   t40 = (v7781 + v7773)
   t41 = (v7846 - v7733)
   t42 = -(v7733)
   t43 = (v8116 + v8175)
   t44 = (v8198 - v7530)
   t45 = (v8208 + v7530)
   t46 = (v8688 & 0xffffffffffffff00)
   t47 = -(v8697)
   t48 = (v8733 + v8686)
   t49 = (v8686 * v8719)
   t50 = (v8881 + v8733)
   t51 = (v8918 + v8733)
   t52 = (v8948 + v8733)
   t53 = (v9032 + v8976)
   t54 = (v9126 + v8733)
   t55 = (v9178 + v9170)
   t56 = (v9934 * v9932)
   t57 = (v9940 >> 0x20)
   t58 = (v9949 >> 0x3c)
   t59 = (v9942 >> (zext<64>(extract<7:0>(v9951)) & 0x3f))
   t60 = (v9958 ^ v9936)
   t61 = (v9967 * v9932)
   t62 = (v9974 ^ v9928)
   t63 = (v9999 * v9978)
   t64 = -(v10001)
   t65 = (v10017 * v9978)
   t66 = (v10023 ^ v9928)
   t67 = (v10025 ^ v10019)
   t68 = (v10039 * v9978)
   t69 = (v10045 - v10041)
   t70 = extract<63:56>(v2048)
   t71 = extract<55:48>(v2048)
   t72 = extract<47:40>(v2048)
   t73 = extract<39:32>(v2048)
   t74 = extract<31:24>(v2048)
   t75 = extract<23:16>(v2048)
   t76 = extract<15:8>(v2048)
   t77 = extract<63:56>(v2050)
   t78 = extract<55:48>(v2050)
   t79 = extract<47:40>(v2050)
   t80 = extract<39:32>(v2050)
   t81 = extract<31:24>(v2050)
   t82 = extract<23:16>(v2050)
   t83 = extract<15:8>(v2050)
   t84 = extract<63:56>(v2054)
   t85 = extract<55:48>(v2054)
   t86 = extract<47:40>(v2054)
   t87 = extract<39:32>(v2054)
   t88 = extract<31:24>(v2054)
   t89 = extract<23:16>(v2054)
   t90 = extract<15:8>(v2054)
   t91 = extract<63:56>(v2058)
   t92 = extract<55:48>(v2058)
   t93 = extract<47:40>(v2058)
   t94 = extract<39:32>(v2058)
   t95 = extract<31:24>(v2058)
   t96 = extract<23:16>(v2058)
   t97 = extract<15:8>(v2058)
   t98 = extract<63:56>(v2056)
   t99 = extract<55:48>(v2056)
  t100 = extract<47:40>(v2056)
  t101 = extract<39:32>(v2056)
  t102 = extract<31:24>(v2056)
  t103 = extract<23:16>(v2056)
  t104 = extract<15:8>(v2056)
  t105 = extract<63:56>(v2051)
  t106 = extract<55:48>(v2051)
  t107 = extract<47:40>(v2051)
  t108 = extract<39:32>(v2051)
  t109 = extract<31:24>(v2051)
  t110 = extract<23:16>(v2051)
  t111 = extract<15:8>(v2051)
  t112 = extract<63:56>(v2053)
  t113 = extract<55:48>(v2053)
  t114 = extract<47:40>(v2053)
  t115 = extract<39:32>(v2053)
  t116 = extract<31:24>(v2053)
  t117 = extract<23:16>(v2053)
  t118 = extract<15:8>(v2053)
  t119 = extract<63:56>(v2055)
  t120 = extract<55:48>(v2055)
  t121 = extract<47:40>(v2055)
  t122 = extract<39:32>(v2055)
  t123 = extract<31:24>(v2055)
  t124 = extract<23:16>(v2055)
  t125 = extract<15:8>(v2055)
  t126 = extract<63:56>(v2057)
  t127 = extract<55:48>(v2057)
  t128 = extract<47:40>(v2057)
  t129 = extract<39:32>(v2057)
  t130 = extract<31:24>(v2057)
  t131 = extract<23:16>(v2057)
  t132 = extract<15:8>(v2057)
  t133 = extract<63:56>(v2403)
  t134 = extract<55:48>(v2403)
  t135 = extract<47:40>(v2403)
  t136 = extract<39:32>(v2403)
  t137 = extract<31:24>(v2403)
  t138 = extract<23:16>(v2403)
  t139 = extract<15:8>(v2403)
  t140 = extract<63:56>(v2059)
  t141 = extract<55:48>(v2059)
  t142 = extract<47:40>(v2059)
  t143 = extract<39:32>(v2059)
  t144 = extract<31:24>(v2059)
  t145 = extract<23:16>(v2059)
  t146 = extract<15:8>(v2059)
  t147 = extract<63:56>(v2049)
  t148 = extract<55:48>(v2049)
  t149 = extract<47:40>(v2049)
  t150 = extract<39:32>(v2049)
  t151 = extract<31:24>(v2049)
  t152 = extract<23:16>(v2049)
  t153 = extract<15:8>(v2049)
  t154 = extract<63:56>(v3091)
  t155 = extract<55:48>(v3091)
  t156 = extract<47:40>(v3091)
  t157 = extract<39:32>(v3091)
  t158 = extract<31:24>(v3091)
  t159 = extract<23:16>(v3091)
  t160 = extract<15:8>(v3091)
  t161 = extract<63:56>(v3123)
  t162 = extract<55:48>(v3123)
  t163 = extract<47:40>(v3123)
  t164 = extract<39:32>(v3123)
  t165 = extract<31:24>(v3123)
  t166 = extract<23:16>(v3123)
  t167 = extract<15:8>(v3123)
  t168 = extract<63:56>(v3136)
  t169 = extract<55:48>(v3136)
  t170 = extract<47:40>(v3136)
  t171 = extract<39:32>(v3136)
  t172 = extract<31:24>(v3136)
  t173 = extract<23:16>(v3136)
  t174 = extract<15:8>(v3136)
  t175 = extract<63:56>(v3149)
  t176 = extract<55:48>(v3149)
  t177 = extract<47:40>(v3149)
  t178 = extract<39:32>(v3149)
  t179 = extract<31:24>(v3149)
  t180 = extract<23:16>(v3149)
  t181 = extract<15:8>(v3149)
  t182 = extract<63:56>(v3162)
  t183 = extract<55:48>(v3162)
  t184 = extract<47:40>(v3162)
  t185 = extract<39:32>(v3162)
  t186 = extract<31:24>(v3162)
  t187 = extract<23:16>(v3162)
  t188 = extract<15:8>(v3162)
  t189 = extract<63:56>(v3188)
  t190 = extract<55:48>(v3188)
  t191 = extract<47:40>(v3188)
  t192 = extract<39:32>(v3188)
  t193 = extract<31:24>(v3188)
  t194 = extract<23:16>(v3188)
  t195 = extract<15:8>(v3188)
  t196 = extract<63:56>(v3214)
  t197 = extract<55:48>(v3214)
  t198 = extract<47:40>(v3214)
  t199 = extract<39:32>(v3214)
  t200 = extract<31:24>(v3214)
  t201 = extract<23:16>(v3214)
  t202 = extract<15:8>(v3214)
  t203 = extract<63:56>(v3227)
  t204 = extract<55:48>(v3227)
  t205 = extract<47:40>(v3227)
  t206 = extract<39:32>(v3227)
  t207 = extract<31:24>(v3227)
  t208 = extract<23:16>(v3227)
  t209 = extract<15:8>(v3227)
  t210 = extract<63:56>(v3266)
  t211 = extract<55:48>(v3266)
  t212 = extract<47:40>(v3266)
  t213 = extract<39:32>(v3266)
  t214 = extract<31:24>(v3266)
  t215 = extract<23:16>(v3266)
  t216 = extract<15:8>(v3266)
  t217 = extract<63:56>(v2818)
  t218 = extract<55:48>(v2818)
  t219 = extract<47:40>(v2818)
  t220 = extract<39:32>(v2818)
  t221 = extract<31:24>(v2818)
  t222 = extract<23:16>(v2818)
  t223 = extract<15:8>(v2818)
  t224 = extract<63:56>(v3431)
  t225 = extract<55:48>(v3431)
  t226 = extract<47:40>(v3431)
  t227 = extract<39:32>(v3431)
  t228 = extract<31:24>(v3431)
  t229 = extract<23:16>(v3431)
  t230 = extract<15:8>(v3431)
  t231 = (extract<31:0>(v7456) & 0xf129ef)
  t232 = (v7440 - v7471)
  t233 = (extract<31:0>(v7449) + zext<?>(v7475))
  t234 = (v7440 - v7490)
  t235 = (v7481 - (v7463 + zext<?>(v7499)))
  t236 = (v7505 + 0x7894f7)
  t237 = extract<63:56>(v7597)
  t238 = extract<55:48>(v7597)
  t239 = extract<47:40>(v7597)
  t240 = extract<39:32>(v7597)
  t241 = extract<31:24>(v7597)
  t242 = extract<23:16>(v7597)
  t243 = extract<15:8>(v7597)
  t244 = extract<31:0>(v7650)
  t245 = (extract<31:0>(v7650) + zext<?>(v7687))
  t246 = (v7693 - (v7668 + zext<?>(v7711)))
  t247 = extract<63:56>(v7827)
  t248 = extract<55:48>(v7827)
  t249 = extract<47:40>(v7827)
  t250 = extract<39:32>(v7827)
  t251 = extract<31:24>(v7827)
  t252 = extract<23:16>(v7827)
  t253 = extract<15:8>(v7827)
  t254 = extract<63:56>(v8036)
  t255 = extract<55:48>(v8036)
  t256 = extract<47:40>(v8036)
  t257 = extract<39:32>(v8036)
  t258 = extract<31:24>(v8036)
  t259 = extract<23:16>(v8036)
  t260 = extract<15:8>(v8036)
  t261 = extract<63:56>(v8179)
  t262 = extract<55:48>(v8179)
  t263 = extract<47:40>(v8179)
  t264 = extract<39:32>(v8179)
  t265 = extract<31:24>(v8179)
  t266 = extract<23:16>(v8179)
  t267 = extract<15:8>(v8179)
  t268 = extract<63:56>(v8212)
  t269 = extract<55:48>(v8212)
  t270 = extract<47:40>(v8212)
  t271 = extract<39:32>(v8212)
  t272 = extract<31:24>(v8212)
  t273 = extract<23:16>(v8212)
  t274 = extract<15:8>(v8212)
  t275 = extract<63:56>(v8595)
  t276 = extract<55:48>(v8595)
  t277 = extract<47:40>(v8595)
  t278 = extract<39:32>(v8595)
  t279 = extract<31:24>(v8595)
  t280 = extract<23:16>(v8595)
  t281 = extract<15:8>(v8595)
  t282 = extract<63:56>(v8608)
  t283 = extract<55:48>(v8608)
  t284 = extract<47:40>(v8608)
  t285 = extract<39:32>(v8608)
  t286 = extract<31:24>(v8608)
  t287 = extract<23:16>(v8608)
  t288 = extract<15:8>(v8608)
  t289 = extract<63:56>(v8621)
  t290 = extract<55:48>(v8621)
  t291 = extract<47:40>(v8621)
  t292 = extract<39:32>(v8621)
  t293 = extract<31:24>(v8621)
  t294 = extract<23:16>(v8621)
  t295 = extract<15:8>(v8621)
  t296 = extract<63:56>(v8645)
  t297 = extract<55:48>(v8645)
  t298 = extract<47:40>(v8645)
  t299 = extract<39:32>(v8645)
  t300 = extract<31:24>(v8645)
  t301 = extract<23:16>(v8645)
  t302 = extract<15:8>(v8645)
  t303 = extract<63:56>(v8658)
  t304 = extract<55:48>(v8658)
  t305 = extract<47:40>(v8658)
  t306 = extract<39:32>(v8658)
  t307 = extract<31:24>(v8658)
  t308 = extract<23:16>(v8658)
  t309 = extract<15:8>(v8658)
  t310 = extract<63:56>(v8697)
  t311 = extract<55:48>(v8697)
  t312 = extract<47:40>(v8697)
  t313 = extract<39:32>(v8697)
  t314 = extract<31:24>(v8697)
  t315 = extract<23:16>(v8697)
  t316 = extract<15:8>(v8697)
  t317 = extract<63:56>(v9272)
  t318 = extract<55:48>(v9272)
  t319 = extract<47:40>(v9272)
  t320 = extract<39:32>(v9272)
  t321 = extract<31:24>(v9272)
  t322 = extract<23:16>(v9272)
  t323 = extract<15:8>(v9272)
  t324 = extract<63:56>(v9806)
  t325 = extract<55:48>(v9806)
  t326 = extract<47:40>(v9806)
  t327 = extract<39:32>(v9806)
  t328 = extract<31:24>(v9806)
  t329 = extract<23:16>(v9806)
  t330 = extract<15:8>(v9806)
  t331 = extract<63:56>(v9814)
  t332 = extract<55:48>(v9814)
  t333 = extract<47:40>(v9814)
  t334 = extract<39:32>(v9814)
  t335 = extract<31:24>(v9814)
  t336 = extract<23:16>(v9814)
  t337 = extract<15:8>(v9814)
  t338 = extract<63:56>(v9846)
  t339 = extract<55:48>(v9846)
  t340 = extract<47:40>(v9846)
  t341 = extract<39:32>(v9846)
  t342 = extract<31:24>(v9846)
  t343 = extract<23:16>(v9846)
  t344 = extract<15:8>(v9846)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14157e63d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407df85d: mov rbp, rsp
    rbp = v2770;

    // 0x1407df870: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1407df87c: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x1407df884: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1407df8b0: mov r8, rsi
    r8 = v2853;

    // 0x1407df8c9: mov rsi, rcx
    rsi = v2879;

    // 0x1407df8da: mov rdx, rcx
    rdx = v2899;

    // 0x1407df8dd: mov r14, rcx
    r14 = v2899;

    // 0x1407df8e7: mov rcx, rdx
    rcx = v2905;

    // 0x1407df912: mov rcx, r11
    rcx = v2818;

    // 0x1407df915: sub rcx, rdi
    rcx = t1;

    // 0x1407df918: add rcx, rsi
    rcx = t2;

    // 0x1407df91b: sub rcx, rax
    rcx = t3;

    // 0x1407df91e: sub rcx, rdx
    rcx = v2986;

    // 0x1407df92b: add rsi, rcx
    rsi = t4;

    // 0x1407df931: add rax, rdx
    rax = v3012;

    // 0x1407df938: add rax, rsi
    rax = v3020;

    // 0x1407df95d: mov rcx, r13
    rcx = v3073;

    // 0x1407df963: add rcx, qword ptr [r12 + 0xf8]
    rcx = t5;

    // 0x1407df972: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1407df97d: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1407df989: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1407df995: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1407df9a1: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1407df9b0: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1407df9bf: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1407df9cb: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1407df9da: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1407df9e9: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1407dfa16: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1407dfa3d: mov rsi, rcx
    rsi = v3281;

    // 0x1407dfa40: mov rdi, rcx
    rdi = v3281;

    // 0x1407dfa43: xor rsi, rax
    rsi = v3283;

    // 0x1407dfa4a: mov rdx, rsi
    rdx = v3296;

    // 0x1407dfa5c: mov r9, rsi
    r9 = v3296;

    // 0x1407dfa6d: mov rbx, r9
    rbx = v3346;

    // 0x1407dfa7a: mov r9, rdi
    r9 = v3287;

    // 0x1407dfa7d: xor r9, rsi
    r9 = v3355;

    // 0x1407dfa84: mov rdx, r9
    rdx = v3366;

    // 0x1407dfa8b: mov r10, r9
    r10 = v3366;

    // 0x1407dfa99: mov rcx, rbx
    rcx = v3353;

    // 0x1407dfab2: mov r15, r11
    r15 = v2818;

    // 0x1407dfab5: sub r15, rax
    r15 = t6;

    // 0x1407dfabc: mov rbx, r14
    rbx = v2903;

    // 0x1407dfabf: sub rbx, r11
    rbx = t7;

    // 0x1407dfac5: mov rsi, rcx
    rsi = v3401;

    // 0x1407dfaed: mov r9, rdi
    r9 = v3287;

    // 0x1407dfaf7: xor r9, rax
    r9 = v3497;

    // 0x1407dfafe: mov rdx, r9
    rdx = v3519;

    // 0x1407dfb05: mov r10, r9
    r10 = v3519;

    // 0x1407dfb46: mov r9, rdi
    r9 = v3287;

    // 0x1407dfb49: xor r9, rax
    r9 = v3609;

    // 0x1407dfb50: mov rdx, r9
    rdx = v3620;

    // 0x1407dfb57: mov r10, r9
    r10 = v3620;

    // 0x1407dfb97: mov rax, rcx
    rax = v3705;

    // 0x1407dfb9e: add rax, r15
    rax = v3431;

    // 0x1407dfbbf: sub rbx, r9
    rbx = t8;

    // 0x1407dfbcc: mov r14, rsi
    r14 = v3743;

    // 0x1407dfbcf: xor r14, rdi
    r14 = v3762;

    // 0x1407dfbd6: mov rdx, r14
    rdx = v3773;

    // 0x1407dfbdd: mov rax, r14
    rax = v3773;

    // 0x1407dfbe8: shr rax, cl
    rax = v3790;

    // 0x1407dfbf5: add r11, rbx
    r11 = t9;

    // 0x1407dfc02: mov r15, rsi
    r15 = v3743;

    // 0x1407dfc05: xor r15, rbx
    r15 = v3816;

    // 0x1407dfc0c: mov rdx, r15
    rdx = v3827;

    // 0x1407dfc13: mov r10, r15
    r10 = v3827;

    // 0x1407dfc1e: shr r10, cl
    r10 = v3844;

    // 0x1407dfc32: mov rdi, r10
    rdi = v3878;

    // 0x1407dfc5a: mov r10, rsi
    r10 = v3743;

    // 0x1407dfc64: xor r10, rax
    r10 = v3919;

    // 0x1407dfc6b: mov rdx, r10
    rdx = v3941;

    // 0x1407dfc72: mov rbx, r10
    rbx = v3941;

    // 0x1407dfca3: mov r15, rcx
    r15 = v4020;

    // 0x1407dfcb7: xor rsi, rax
    rsi = v4035;

    // 0x1407dfcbe: mov rdx, rsi
    rdx = v4044;

    // 0x1407dfcc5: mov rbx, rsi
    rbx = v4044;

    // 0x1407dfcfb: add r9, qword ptr [rbp - 0x48]
    r9 = t10;

    // 0x1407dfd09: add rcx, r9
    rcx = t11;

    // 0x1407dfd26: mov r15, rax
    r15 = v4179;

    // 0x1407dfd29: add rcx, r11
    rcx = v4140;

    // 0x1407dfd47: mov rsi, rcx
    rsi = v4206;

    // 0x1407dfd4a: mov r9, rcx
    r9 = v4206;

    // 0x1407dfd4d: xor rsi, rax
    rsi = v4208;

    // 0x1407dfd54: mov rdx, rsi
    rdx = v4221;

    // 0x1407dfd5b: mov r10, rsi
    r10 = v4221;

    // 0x1407dfd73: mov r8, r10
    r8 = v4263;

    // 0x1407dfd80: mov rsi, r9
    rsi = v4212;

    // 0x1407dfd83: xor rsi, rax
    rsi = v4269;

    // 0x1407dfd8a: mov rdx, rsi
    rdx = v4280;

    // 0x1407dfd91: mov r10, rsi
    r10 = v4280;

    // 0x1407dfda6: mov r12, qword ptr [rbp - 0x30]
    r12 = v2805;

    // 0x1407dfdd8: mov rsi, r9
    rsi = v4212;

    // 0x1407dfddb: mov rbx, r9
    rbx = v4212;

    // 0x1407dfde5: xor rsi, rax
    rsi = v4377;

    // 0x1407dfdec: mov rdx, rsi
    rdx = v4401;

    // 0x1407dfdf3: mov r10, rsi
    r10 = v4401;

    // 0x1407dfe28: mov r9, rcx
    r9 = v4484;

    // 0x1407dfe3c: mov rsi, rbx
    rsi = v4381;

    // 0x1407dfe3f: xor rsi, rax
    rsi = v4499;

    // 0x1407dfe46: mov rdx, rsi
    rdx = v4510;

    // 0x1407dfe4d: mov r10, rsi
    r10 = v4510;

    // 0x1407dfea4: add r13, rax
    r13 = v4646;

    // 0x1407dfea7: mov r8, qword ptr [rbp - 0x38]
    r8 = v2853;

    // 0x1407dfeaf: mov r9, qword ptr [rbp - 0x20]
    r9 = v2820;

    // 0x1407dfec0: mov rsi, r11
    rsi = v4204;

    // 0x1407dfed5: mov r11, r9
    r11 = v4668;

    // 0x1407dfed8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2905;

    // 0x1407dfedc: mov rcx, rdi
    rcx = v4707;

    // 0x1407dff03: add rcx, rdx
    rcx = v4739;

    // 0x1407dff2b: mov r13, r8
    r13 = v4662;

    // 0x1407dff3f: mov rcx, rdi
    rcx = v4707;

    // 0x1407dff66: add rcx, rdx
    rcx = v4845;

    // 0x1407dff7d: mov rbx, rsi
    rbx = v4687;

    // 0x1407dff8d: mov rcx, rdi
    rcx = v4707;

    // 0x1407dff90: mov r14, rdi
    r14 = v4707;

    // 0x1407dffaa: mov rcx, r8
    rcx = v4926;

    // 0x1407dffad: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3214;

    // 0x1407dffb4: sub rcx, rdi
    rcx = t12;

    // 0x1407dffbf: mov r10, qword ptr [rbp - 0x30]
    r10 = v2805;

    // 0x1407dffc3: mov rsi, r10
    rsi = v4944;

    // 0x1407dffc6: sub rsi, rdi
    rsi = t13;

    // 0x1407dffc9: sub rsi, rcx
    rsi = v4948;

    // 0x1407dffcc: add rsi, rax
    rsi = t14;

    // 0x1407dffd9: add rax, rsi
    rax = t15;

    // 0x1407dffe4: add rax, rdx
    rax = v4974;

    // 0x1407dffe7: add rcx, rdi
    rcx = v4930;

    // 0x1407dffee: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2818;

    // 0x1407dfff2: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3287;

    // 0x1407dfff9: sub rdx, rsi
    rdx = v5017;

    // 0x1407e0000: add rdx, rsi
    rdx = v5019;

    // 0x1407e0014: mov rcx, rbx
    rcx = v4893;

    // 0x1407e0031: add rax, rdx
    rax = v5093;

    // 0x1407e004f: mov rcx, r14
    rcx = v4906;

    // 0x1407e0076: add rcx, rdx
    rcx = v5152;

    // 0x1407e00ca: mov rax, r8
    rax = v4926;

    // 0x1407e00e8: mov rax, rsi
    rax = v5111;

    // 0x1407e00f9: mov rcx, rsi
    rcx = v5111;

    // 0x1407e0112: mov r13, rsi
    r13 = v5111;

    // 0x1407e0138: mov r10, rsi
    r10 = v5111;

    // 0x1407e013b: xor r10, rax
    r10 = v5417;

    // 0x1407e0142: mov rdi, r10
    rdi = v5428;

    // 0x1407e0152: mov r8, r10
    r8 = v5428;

    // 0x1407e0170: mov r15, rsi
    r15 = v5111;

    // 0x1407e0173: xor r15, rdx
    r15 = v5489;

    // 0x1407e017a: mov rdi, r15
    rdi = v5500;

    // 0x1407e0181: mov r10, r15
    r10 = v5500;

    // 0x1407e01b1: mov rdi, rsi
    rdi = v5111;

    // 0x1407e01bb: xor rdi, r9
    rdi = v5562;

    // 0x1407e01c2: mov rbx, rdi
    rbx = v5584;

    // 0x1407e01c9: mov r10, rdi
    r10 = v5584;

    // 0x1407e01fc: mov rdi, rsi
    rdi = v5111;

    // 0x1407e01ff: xor rdi, r10
    rdi = v5650;

    // 0x1407e0206: mov rsi, rdi
    rsi = v5661;

    // 0x1407e020d: mov rbx, rdi
    rbx = v5661;

    // 0x1407e0217: shr rbx, cl
    rbx = v5678;

    // 0x1407e0254: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5276;

    // 0x1407e0258: mov rsi, rdx
    rsi = v5766;

    // 0x1407e026b: mov r8, qword ptr [rbp - 0x80]
    r8 = v4635;

    // 0x1407e0273: mov r9, qword ptr [rbp - 0x78]
    r9 = v5256;

    // 0x1407e027a: add rcx, rdi
    rcx = v5796;

    // 0x1407e0292: sub rcx, r12
    rcx = v5804;

    // 0x1407e02a2: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3175;

    // 0x1407e02a9: mov rcx, r9
    rcx = v5794;

    // 0x1407e02af: add rcx, r12
    rcx = v5868;

    // 0x1407e02b2: mov r14, qword ptr [rbp - 0x38]
    r14 = v2853;

    // 0x1407e02ba: add rcx, rax
    rcx = v5876;

    // 0x1407e02bd: mov r12, rcx
    r12 = v5890;

    // 0x1407e02cd: mov rcx, rdx
    rcx = v5766;

    // 0x1407e02f0: mov r10, rdx
    r10 = v5938;

    // 0x1407e0307: add rcx, rdx
    rcx = v5962;

    // 0x1407e030e: sub rcx, rax
    rcx = v5970;

    // 0x1407e0321: add r13, rax
    r13 = v6000;

    // 0x1407e0328: add r13, rdx
    r13 = v6008;

    // 0x1407e0338: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2905;

    // 0x1407e033c: mov rax, rdi
    rax = v6037;

    // 0x1407e034f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2950;

    // 0x1407e036d: add rdx, rax
    rdx = v6083;

    // 0x1407e0374: sub rdx, rcx
    rdx = v6091;

    // 0x1407e0388: add r10, rcx
    r10 = v6121;

    // 0x1407e038f: add r10, rax
    r10 = v6129;

    // 0x1407e03d3: mov r9, rdx
    r9 = v6206;

    // 0x1407e03e0: mov r10, qword ptr [rbp - 0x40]
    r10 = v2792;

    // 0x1407e03e4: mov r8, r10
    r8 = v6218;

    // 0x1407e03ee: mov rdi, r8
    rdi = v6229;

    // 0x1407e03f5: mov rdx, r8
    rdx = v6229;

    // 0x1407e0409: add r9, rax
    r9 = v6214;

    // 0x1407e0421: mov rsi, r10
    rsi = v6218;

    // 0x1407e042b: mov rdi, rsi
    rdi = v6309;

    // 0x1407e0432: mov r8, rsi
    r8 = v6309;

    // 0x1407e0460: mov r8, r10
    r8 = v6218;

    // 0x1407e046a: mov rdi, r8
    rdi = v6380;

    // 0x1407e0471: mov r9, r8
    r9 = v6380;

    // 0x1407e04bc: mov rcx, r10
    rcx = v6218;

    // 0x1407e04c6: mov rdi, rcx
    rdi = v6473;

    // 0x1407e04cd: mov rsi, rcx
    rsi = v6473;

    // 0x1407e04d0: mov r9, rcx
    r9 = v6473;

    // 0x1407e04e4: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5172;

    // 0x1407e0534: mov r12, rax
    r12 = v6582;

    // 0x1407e0548: mov rax, qword ptr [rbp - 0x100]
    rax = v4212;

    // 0x1407e054f: xor rax, rdx
    rax = v6602;

    // 0x1407e0556: mov rdi, rax
    rdi = v6613;

    // 0x1407e055d: mov rsi, rax
    rsi = v6613;

    // 0x1407e0570: mov r9, rsi
    r9 = v6648;

    // 0x1407e057d: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3743;

    // 0x1407e0584: xor rsi, rax
    rsi = v6657;

    // 0x1407e058b: mov rdi, rsi
    rdi = v6668;

    // 0x1407e0592: mov r14, rsi
    r14 = v6668;

    // 0x1407e05d0: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2879;

    // 0x1407e05e0: or rdx, r12
    rdx = v6589;

    // 0x1407e05f8: or rdx, rax
    rdx = v6821;

    // 0x1407e05ff: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2853;

    // 0x1407e0605: mov r15, qword ptr [rbp - 0x20]
    r15 = v2820;

    // 0x1407e062c: add r8, rsi
    r8 = v6881;

    // 0x1407e063a: mov rax, qword ptr [rbp - 0x28]
    rax = v4617;

    // 0x1407e0640: mov r13, rcx
    r13 = v6852;

    // 0x1407e0643: sub rsi, r8
    rsi = v6877;

    // 0x1407e0650: add rdx, rsi
    rdx = v6927;

    // 0x1407e065a: mov r9, rax
    r9 = v6910;

    // 0x1407e0661: lea rcx, [rsi + r14]
    rcx = v6734;

    // 0x1407e0665: sub rcx, rdx
    rcx = v6962;

    // 0x1407e067f: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3287;

    // 0x1407e0686: xor r12, r11
    r12 = v6982;

    // 0x1407e068d: mov rdi, r12
    rdi = v6993;

    // 0x1407e0694: mov r14, r12
    r14 = v6993;

    // 0x1407e06b3: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4150;

    // 0x1407e06c1: mov r11, rcx
    r11 = v7057;

    // 0x1407e06cb: add rsi, r14
    rsi = v7037;

    // 0x1407e06ce: sub rsi, rdx
    rsi = v7081;

    // 0x1407e06d1: sub rsi, rax
    rsi = v7089;

    // 0x1407e06eb: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6834;

    // 0x1407e06ef: mov rcx, rbx
    rcx = v7117;

    // 0x1407e06f6: add rcx, qword ptr [rbp - 0x128]
    rcx = v3110;

    // 0x1407e06fd: add rcx, r8
    rcx = v7125;

    // 0x1407e0700: add rcx, rdx
    rcx = v7133;

    // 0x1407e0703: add rcx, rax
    rcx = v7141;

    // 0x1407e0713: mov rdx, rax
    rdx = v7159;

    // 0x1407e0716: mov rax, qword ptr [rbp - 0x60]
    rax = v3705;

    // 0x1407e0721: mov r8, rax
    r8 = v7171;

    // 0x1407e0731: mov rax, r10
    rax = v6561;

    // 0x1407e0737: add rdx, rdi
    rdx = v7167;

    // 0x1407e073e: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3123;

    // 0x1407e0745: sub rdi, rax
    rdi = v7240;

    // 0x1407e0748: mov rdx, rbx
    rdx = v7117;

    // 0x1407e074b: mov r12, rbx
    r12 = v7117;

    // 0x1407e075b: mov rsi, r10
    rsi = v6561;

    // 0x1407e0761: sub rsi, rax
    rsi = v7277;

    // 0x1407e0764: add rax, rdx
    rax = v7254;

    // 0x1407e0767: sub rsi, rdx
    rsi = v7284;

    // 0x1407e076a: mov rcx, rdi
    rcx = v7242;

    // 0x1407e076d: sub rcx, rdx
    rcx = v7308;

    // 0x1407e0770: mov r15, qword ptr [rbp - 0x10]
    r15 = v6891;

    // 0x1407e0778: add rax, rsi
    rax = v7320;

    // 0x1407e077b: sub rcx, rsi
    rcx = v7310;

    // 0x1407e077e: mov r14, r11
    r14 = v7068;

    // 0x1407e0781: or r14, r8
    r14 = v7182;

    // 0x1407e0784: mov rbx, r14
    rbx = v7342;

    // 0x1407e0787: or rbx, r9
    rbx = v6949;

    // 0x1407e078e: add rcx, rax
    rcx = v7324;

    // 0x1407e07a2: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3162;

    // 0x1407e07a9: and rax, rcx
    rax = t16;

    // 0x1407e07ac: add rax, rax
    rax = t17;

    // 0x1407e07b9: add rdx, rcx
    rdx = t18;

    // 0x1407e07bc: mov rsi, rdx
    rsi = v7402;

    // 0x1407e07bf: sub rdx, rax
    rdx = t19;

    // 0x1407e07c2: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3136;

    // 0x1407e07c9: mov r9, qword ptr [rbp - 0x18]
    r9 = v2818;

    // 0x1407e07cd: sub r13, r9
    r13 = t20;

    // 0x1407e07d0: mov rax, r12
    rax = v7252;

    // 0x1407e07e1: and rsi, r12
    rsi = t21;

    // 0x1407e07e4: mov rdi, rcx
    rdi = v7383;

    // 0x1407e07e7: shr rdi, 0x28
    rdi = t22;

    // 0x1407e07eb: shr rcx, 0x27
    rcx = t23;

    // 0x1407e07ef: and ecx, 0xf129ef
    rcx = t24;

    // 0x1407e0802: adc edi, 0
    rdi = t25;

    // 0x1407e0805: and rdx, r12
    rdx = t26;

    // 0x1407e080b: sbb edi, ecx
    rdi = t27;

    // 0x1407e080d: add edi, 0x7894f7
    rdi = t28;

    // 0x1407e0813: shl rdi, 0x28
    rdi = t29;

    // 0x1407e0817: or rdi, rdx
    rdi = t30;

    // 0x1407e081a: mov rdx, rdi
    rdx = v7530;

    // 0x1407e081d: sub rdx, r9
    rdx = t31;

    // 0x1407e0820: sub rdx, rax
    rdx = v7539;

    // 0x1407e0823: mov rsi, r13
    rsi = v7424;

    // 0x1407e0826: sub rsi, rax
    rsi = v7555;

    // 0x1407e0829: add rax, r9
    rax = v7422;

    // 0x1407e0830: add rax, rdx
    rax = v7565;

    // 0x1407e0833: sub rsi, rdx
    rsi = v7557;

    // 0x1407e083a: add rsi, rax
    rsi = v7577;

    // 0x1407e0844: mov rax, r10
    rax = v6561;

    // 0x1407e0847: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3149;

    // 0x1407e084e: or rax, r13
    rax = v7618;

    // 0x1407e0851: lea r8, [r10 + r13]
    r8 = v7618;

    // 0x1407e0855: mov r11, r8
    r11 = v7627;

    // 0x1407e085b: mov rcx, r12
    rcx = v7438;

    // 0x1407e085e: and r11, r12
    r11 = t32;

    // 0x1407e0861: mov rax, r13
    rax = v7618;

    // 0x1407e0864: shr rax, 0x28
    rax = t33;

    // 0x1407e0868: mov rsi, r10
    rsi = v6561;

    // 0x1407e0872: or r12d, eax
    r12 = t34;

    // 0x1407e0875: mov rdx, r10
    rdx = v6561;

    // 0x1407e087e: adc eax, esi
    rax = t35;

    // 0x1407e0886: sbb eax, r12d
    rax = t36;

    // 0x1407e0889: shl rax, 0x28
    rax = t37;

    // 0x1407e088d: or rax, r8
    rax = v7726;

    // 0x1407e089e: sub r13, rax
    r13 = t38;

    // 0x1407e08a1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6834;

    // 0x1407e08a5: mov r11, rcx
    r11 = v7757;

    // 0x1407e08ac: sub r8, rax
    r8 = t39;

    // 0x1407e08af: sub r8, r11
    r8 = v7765;

    // 0x1407e08bc: add r12, r8
    r12 = t40;

    // 0x1407e08bf: sub r13, r11
    r13 = v7749;

    // 0x1407e08c2: lea r8, [r11 + rax]
    r8 = v7733;

    // 0x1407e08ca: add r8, r12
    r8 = v7799;

    // 0x1407e08cd: mov r9, r13
    r9 = v7791;

    // 0x1407e08d0: sub r9, r12
    r9 = v7813;

    // 0x1407e08d7: add r9, r8
    r9 = v7805;

    // 0x1407e08e1: mov r9, qword ptr [rbp - 0x50]
    r9 = v3188;

    // 0x1407e08e5: sub r9, rax
    r9 = t41;

    // 0x1407e08e8: mov r8, rcx
    r8 = v7757;

    // 0x1407e0907: and r10, r13
    r10 = v7880;

    // 0x1407e0927: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6268;

    // 0x1407e092b: mov r10, qword ptr [rbp - 0x148]
    r10 = v6141;

    // 0x1407e093d: or r12, rdx
    r12 = v7678;

    // 0x1407e0940: sub r12, rax
    r12 = t42;

    // 0x1407e0943: add rax, r8
    rax = v7733;

    // 0x1407e0946: sub r12, r8
    r12 = v7969;

    // 0x1407e0949: sub r9, r8
    r9 = v7848;

    // 0x1407e0950: add rax, r12
    rax = v7977;

    // 0x1407e0953: sub r9, r12
    r9 = v7993;

    // 0x1407e095e: add r9, rax
    r9 = v8005;

    // 0x1407e0965: mov r8, qword ptr [rbp - 0x150]
    r8 = v6582;

    // 0x1407e096c: or r8, r15
    r8 = v7318;

    // 0x1407e096f: or r8, r14
    r8 = v7342;

    // 0x1407e0972: mov rax, qword ptr [rbp - 0x188]
    rax = v3201;

    // 0x1407e0979: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3287;

    // 0x1407e0980: sub rax, rdx
    rax = v8071;

    // 0x1407e0983: or r8, qword ptr [rbp - 0x28]
    r8 = v6910;

    // 0x1407e0987: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2879;

    // 0x1407e098e: mov r15, r13
    r15 = v8090;

    // 0x1407e0991: mov r12, qword ptr [rbp - 0x158]
    r12 = v5840;

    // 0x1407e0998: or r15, r12
    r15 = v8094;

    // 0x1407e099b: or r15, r8
    r15 = v8083;

    // 0x1407e09a2: mov r9, qword ptr [rbp - 0x48]
    r9 = v4598;

    // 0x1407e09c0: or rbx, rcx
    rbx = v8148;

    // 0x1407e09c3: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3091;

    // 0x1407e09ca: imul rcx, rbx
    rcx = v8173;

    // 0x1407e09ce: add r9, rcx
    r9 = t43;

    // 0x1407e09d5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2818;

    // 0x1407e09d9: sub rcx, rdi
    rcx = t44;

    // 0x1407e09dc: imul rcx, rbx
    rcx = v8200;

    // 0x1407e09e0: add rcx, rdi
    rcx = t45;

    // 0x1407e09e7: mov r14, qword ptr [rbp - 0x68]
    r14 = v6774;

    // 0x1407e09eb: or r14, qword ptr [rbp - 0x160]
    r14 = v6821;

    // 0x1407e09f2: or r14, r8
    r14 = v8083;

    // 0x1407e09f5: mov rax, qword ptr [rbp - 0xf8]
    rax = v3214;

    // 0x1407e09fc: mov r10, qword ptr [rbp - 0x168]
    r10 = v5111;

    // 0x1407e0a03: sub rax, r10
    rax = v8247;

    // 0x1407e0a14: mov rbx, rdx
    rbx = v8073;

    // 0x1407e0a17: mov r9, rdx
    r9 = v8073;

    // 0x1407e0a1a: xor r9, r8
    r9 = v8263;

    // 0x1407e0a21: mov rdi, r9
    rdi = v8276;

    // 0x1407e0a28: mov rdx, r9
    rdx = v8276;

    // 0x1407e0a39: add r14, r10
    r14 = v8249;

    // 0x1407e0a46: mov r11, rbx
    r11 = v8265;

    // 0x1407e0a49: xor r11, r10
    r11 = v8319;

    // 0x1407e0a50: mov rdi, r11
    rdi = v8330;

    // 0x1407e0a57: mov rax, r11
    rax = v8330;

    // 0x1407e0a7f: mov r9, rbx
    r9 = v8265;

    // 0x1407e0a82: xor r9, r8
    r9 = v8392;

    // 0x1407e0a89: mov rdi, r9
    rdi = v8403;

    // 0x1407e0a90: mov r10, r9
    r10 = v8403;

    // 0x1407e0ac1: or rdx, rcx
    rdx = v8438;

    // 0x1407e0ac4: mov rcx, rbx
    rcx = v8265;

    // 0x1407e0ac7: add r15, rbx
    r15 = v8265;

    // 0x1407e0ad4: xor rcx, r8
    rcx = v8489;

    // 0x1407e0adb: mov rdi, rcx
    rdi = v8498;

    // 0x1407e0ae2: mov r9, rcx
    r9 = v8498;

    // 0x1407e0ae5: mov r10, rcx
    r10 = v8498;

    // 0x1407e0b09: or rax, rdx
    rax = v8472;

    // 0x1407e0b0c: mov rax, qword ptr [rbp - 0x118]
    rax = v2673;

    // 0x1407e0b13: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7221;

    // 0x1407e0b1a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7362;

    // 0x1407e0b25: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7597;

    // 0x1407e0b30: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7827;

    // 0x1407e0b3b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8036;

    // 0x1407e0b4d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8179;

    // 0x1407e0b58: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8212;

    // 0x1407e0b72: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3227;

    // 0x1407e0b79: mov rax, rsi
    rax = v8686;

    // 0x1407e0b7c: and rax, 0xffffffffffffff00
    rax = t46;

    // 0x1407e0b82: or rcx, rax
    rcx = v8690;

    // 0x1407e0bad: sub rax, rcx
    rax = t47;

    // 0x1407e0bb0: lea r14, [rax + rsi]
    r14 = t48;

    // 0x1407e0bc2: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4212;

    // 0x1407e0bc9: mov r10, rbx
    r10 = v8749;

    // 0x1407e0bcc: xor r10, r9
    r10 = v8747;

    // 0x1407e0bd3: mov rdx, r10
    rdx = v8760;

    // 0x1407e0bda: mov r8, r10
    r8 = v8760;

    // 0x1407e0bfd: mov rcx, rbx
    rcx = v8749;

    // 0x1407e0c00: xor rcx, r9
    rcx = v8806;

    // 0x1407e0c07: mov rdx, rcx
    rdx = v8817;

    // 0x1407e0c0e: mov r10, rcx
    r10 = v8817;

    // 0x1407e0c11: mov rbx, rcx
    rbx = v8817;

    // 0x1407e0c36: mov rcx, r11
    rcx = v8719;

    // 0x1407e0c39: imul rsi, r11
    rsi = t49;

    // 0x1407e0c3d: add rsi, rax
    rsi = t50;

    // 0x1407e0c44: sub rsi, r14
    rsi = v8885;

    // 0x1407e0c47: mov r13, qword ptr [rbp - 0x80]
    r13 = v6787;

    // 0x1407e0c4f: mov r11, qword ptr [rbp - 0x170]
    r11 = v4770;

    // 0x1407e0c56: add r11, rax
    r11 = t51;

    // 0x1407e0c59: sub r11, r14
    r11 = v8920;

    // 0x1407e0c5c: sub r11, r13
    r11 = v8928;

    // 0x1407e0c68: add r9, rax
    r9 = t52;

    // 0x1407e0c6b: sub r9, r14
    r9 = v8952;

    // 0x1407e0c6e: sub r9, r13
    r9 = v8960;

    // 0x1407e0c71: sub r9, r11
    r9 = v8968;

    // 0x1407e0c7e: mov r10, qword ptr [rbp - 0x120]
    r10 = v3743;

    // 0x1407e0c85: mov rdx, r10
    rdx = v8986;

    // 0x1407e0c88: xor rdx, rcx
    rdx = v8984;

    // 0x1407e0c8f: mov r8, rdx
    r8 = v8997;

    // 0x1407e0c96: mov r12, rdx
    r12 = v8997;

    // 0x1407e0cb2: add r8, r9
    r8 = t53;

    // 0x1407e0cbf: xor r10, rbx
    r10 = v9042;

    // 0x1407e0cc6: mov r9, r10
    r9 = v9051;

    // 0x1407e0ccd: mov r15, r10
    r15 = v9051;

    // 0x1407e0d12: add rcx, rax
    rcx = t54;

    // 0x1407e0d15: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6910;

    // 0x1407e0d1d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8743;

    // 0x1407e0d21: sub rcx, rdx
    rcx = v9130;

    // 0x1407e0d24: sub rcx, r13
    rcx = v9146;

    // 0x1407e0d27: sub rcx, r11
    rcx = v9154;

    // 0x1407e0d2a: sub rcx, r8
    rcx = v9162;

    // 0x1407e0d37: add rax, rcx
    rax = t55;

    // 0x1407e0d3a: add r11, r13
    r11 = v8914;

    // 0x1407e0d3d: add rdi, qword ptr [rbp - 0x18]
    rdi = v8697;

    // 0x1407e0d41: add rdi, rdx
    rdi = v9196;

    // 0x1407e0d44: sub rsi, r11
    rsi = v8904;

    // 0x1407e0d47: add rdi, r11
    rdi = v9204;

    // 0x1407e0d4a: sub rsi, r8
    rsi = v9212;

    // 0x1407e0d4d: add rdi, r8
    rdi = v9220;

    // 0x1407e0d50: mov r10, qword ptr [rbp - 0xa8]
    r10 = v7057;

    // 0x1407e0d5b: sub rsi, rax
    rsi = v9228;

    // 0x1407e0d5e: add rdi, rax
    rdi = v9236;

    // 0x1407e0d61: mov r9, qword ptr [rbp - 0x60]
    r9 = v7171;

    // 0x1407e0d69: add rdi, rsi
    rdi = v9258;

    // 0x1407e0d6c: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3253;

    // 0x1407e0d84: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v3240;

    // 0x1407e0d9e: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x1407e0dad: mov rax, qword ptr [rbp - 0x1a0]
    rax = v4020;

    // 0x1407e0dc0: mov r8, qword ptr [rbp - 0x38]
    r8 = v2853;

    // 0x1407e0dc9: mov rdi, rax
    rdi = v9353;

    // 0x1407e0dcc: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3692;

    // 0x1407e0ded: mov r8, qword ptr [rbp - 0x190]
    r8 = v4484;

    // 0x1407e0dfe: or rax, qword ptr [rbp - 0x20]
    rax = v8148;

    // 0x1407e0e02: or rax, rdi
    rax = v9412;

    // 0x1407e0e05: or rax, r8
    rax = v9419;

    // 0x1407e0e08: mov rdi, rax
    rdi = v9426;

    // 0x1407e0e0b: mul rcx
    rax = v9304;

    // 0x1407e0e12: or rdx, rsi
    rdx = v9440;

    // 0x1407e0e33: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6834;

    // 0x1407e0e3c: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3266;

    // 0x1407e0e43: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6565;

    // 0x1407e0e4a: sub rcx, rdx
    rcx = v9500;

    // 0x1407e0e50: mov r8, qword ptr [rbp - 0x70]
    r8 = v7351;

    // 0x1407e0e54: or rax, r8
    rax = v9519;

    // 0x1407e0e5b: add rax, rdx
    rax = v9502;

    // 0x1407e0e7b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6734;

    // 0x1407e0e82: sub rdx, rax
    rdx = v9565;

    // 0x1407e0e96: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7037;

    // 0x1407e0e9d: sub rdx, rax
    rdx = v9589;

    // 0x1407e0ea0: sub rdx, rcx
    rdx = v9591;

    // 0x1407e0ea3: mov rsi, rdx
    rsi = v9599;

    // 0x1407e0eb7: add rax, qword ptr [rbp - 0x128]
    rax = v3110;

    // 0x1407e0ebe: add rax, rcx
    rax = v9623;

    // 0x1407e0ece: add rcx, rdx
    rcx = v9641;

    // 0x1407e0ef9: add rax, rsi
    rax = v9684;

    // 0x1407e0f01: mov rcx, rdi
    rcx = v9489;

    // 0x1407e0f12: sub rsi, rax
    rsi = v9669;

    // 0x1407e0f15: add rsi, rdx
    rsi = v9700;

    // 0x1407e0f1c: add rcx, qword ptr [rbp - 0xb8]
    rcx = v3175;

    // 0x1407e0f23: add rcx, rax
    rcx = v9726;

    // 0x1407e0f26: add rcx, rsi
    rcx = v9734;

    // 0x1407e0f41: pop rbp
    rbp = v2057;

    // 0x1403db2d7: mov rsp, r12
    rsp = v9320;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8582;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8595;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8608;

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
    r9 = v8621;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8481;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8645;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8658;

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
    rbx = v8311;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9272;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9532;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9800;

    // 0x14014ff7b: mov rax, rcx
    rax = v9794;

    // 0x14014ff88: mov r10, rsi
    r10 = v9928;

    // 0x14014ff8b: imul r10, r8
    r10 = t56;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9936;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t57;

    // 0x14014ff96: mov rcx, r10
    rcx = v9936;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t58;

    // 0x14014ff9d: shr rbx, cl
    rbx = t59;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9850;

    // 0x14014ffa3: xor rbx, r10
    rbx = t60;

    // 0x14014ffa6: imul rbx, r8
    rbx = t61;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t62;

    // 0x14014ffb1: or rax, r9
    rax = v9824;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t63;

    // 0x14014ffc9: neg rcx
    rcx = t64;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t65;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t66;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t67;

    // 0x14014fff8: imul rdx, rbx
    rdx = t68;

    // 0x140150003: sub r9, rdx
    r9 = t69;

    // 0x140150006: mov rdx, rax
    rdx = v9992;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t70;
    *(uint8_t*)0x7fff001fee4e = t71;
    *(uint8_t*)0x7fff001fee4d = t72;
    *(uint8_t*)0x7fff001fee4c = t73;
    *(uint8_t*)0x7fff001fee4b = t74;
    *(uint8_t*)0x7fff001fee4a = t75;
    *(uint8_t*)0x7fff001fee49 = t76;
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
    *(uint8_t*)0x7fff001fee77 = t77;
    *(uint8_t*)0x7fff001fee76 = t78;
    *(uint8_t*)0x7fff001fee75 = t79;
    *(uint8_t*)0x7fff001fee74 = t80;
    *(uint8_t*)0x7fff001fee73 = t81;
    *(uint8_t*)0x7fff001fee72 = t82;
    *(uint8_t*)0x7fff001fee71 = t83;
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
    *(uint8_t*)0x7fff001fee97 = t84;
    *(uint8_t*)0x7fff001fee96 = t85;
    *(uint8_t*)0x7fff001fee95 = t86;
    *(uint8_t*)0x7fff001fee94 = t87;
    *(uint8_t*)0x7fff001fee93 = t88;
    *(uint8_t*)0x7fff001fee92 = t89;
    *(uint8_t*)0x7fff001fee91 = t90;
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
    *(uint8_t*)0x7fff001feecf = t91;
    *(uint8_t*)0x7fff001feece = t92;
    *(uint8_t*)0x7fff001feecd = t93;
    *(uint8_t*)0x7fff001feecc = t94;
    *(uint8_t*)0x7fff001feecb = t95;
    *(uint8_t*)0x7fff001feeca = t96;
    *(uint8_t*)0x7fff001feec9 = t97;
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
    *(uint8_t*)0x7fff001fee27 = t98;
    *(uint8_t*)0x7fff001fee26 = t99;
    *(uint8_t*)0x7fff001fee25 = t100;
    *(uint8_t*)0x7fff001fee24 = t101;
    *(uint8_t*)0x7fff001fee23 = t102;
    *(uint8_t*)0x7fff001fee22 = t103;
    *(uint8_t*)0x7fff001fee21 = t104;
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
    *(uint8_t*)0x7fff001fef2f = t105;
    *(uint8_t*)0x7fff001fef2e = t106;
    *(uint8_t*)0x7fff001fef2d = t107;
    *(uint8_t*)0x7fff001fef2c = t108;
    *(uint8_t*)0x7fff001fef2b = t109;
    *(uint8_t*)0x7fff001fef2a = t110;
    *(uint8_t*)0x7fff001fef29 = t111;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t112;
    *(uint8_t*)0x7fff001fef3e = t113;
    *(uint8_t*)0x7fff001fef3d = t114;
    *(uint8_t*)0x7fff001fef3c = t115;
    *(uint8_t*)0x7fff001fef3b = t116;
    *(uint8_t*)0x7fff001fef3a = t117;
    *(uint8_t*)0x7fff001fef39 = t118;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t119;
    *(uint8_t*)0x7fff001fef46 = t120;
    *(uint8_t*)0x7fff001fef45 = t121;
    *(uint8_t*)0x7fff001fef44 = t122;
    *(uint8_t*)0x7fff001fef43 = t123;
    *(uint8_t*)0x7fff001fef42 = t124;
    *(uint8_t*)0x7fff001fef41 = t125;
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
    *(uint8_t*)0x7fff001fef67 = t126;
    *(uint8_t*)0x7fff001fef66 = t127;
    *(uint8_t*)0x7fff001fef65 = t128;
    *(uint8_t*)0x7fff001fef64 = t129;
    *(uint8_t*)0x7fff001fef63 = t130;
    *(uint8_t*)0x7fff001fef62 = t131;
    *(uint8_t*)0x7fff001fef61 = t132;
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
    *(uint8_t*)0x7fff001fef97 = t133;
    *(uint8_t*)0x7fff001fef96 = t134;
    *(uint8_t*)0x7fff001fef95 = t135;
    *(uint8_t*)0x7fff001fef94 = t136;
    *(uint8_t*)0x7fff001fef93 = t137;
    *(uint8_t*)0x7fff001fef92 = t138;
    *(uint8_t*)0x7fff001fef91 = t139;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t140;
    *(uint8_t*)0x7fff001fef9e = t141;
    *(uint8_t*)0x7fff001fef9d = t142;
    *(uint8_t*)0x7fff001fef9c = t143;
    *(uint8_t*)0x7fff001fef9b = t144;
    *(uint8_t*)0x7fff001fef9a = t145;
    *(uint8_t*)0x7fff001fef99 = t146;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t147;
    *(uint8_t*)0x7fff001fefb6 = t148;
    *(uint8_t*)0x7fff001fefb5 = t149;
    *(uint8_t*)0x7fff001fefb4 = t150;
    *(uint8_t*)0x7fff001fefb3 = t151;
    *(uint8_t*)0x7fff001fefb2 = t152;
    *(uint8_t*)0x7fff001fefb1 = t153;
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

    // 0x1404744ff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14157e64e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14157e65f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407df85c: push rbp
    *(uint8_t*)0x7fff001fee37 = t126;
    *(uint8_t*)0x7fff001fee36 = t127;
    *(uint8_t*)0x7fff001fee35 = t128;
    *(uint8_t*)0x7fff001fee34 = t129;
    *(uint8_t*)0x7fff001fee33 = t130;
    *(uint8_t*)0x7fff001fee32 = t131;
    *(uint8_t*)0x7fff001fee31 = t132;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407df86c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x1407df878: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x1407df896: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf73795c1726b2ea9;

    // 0x1407df899: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1407df8a9: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf73795c1726b2eaa;

    // 0x1407df8b3: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2853;

    // 0x1407df8cc: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2879;

    // 0x1407df8e3: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2905;

    // 0x1407df90b: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2950;

    // 0x1407df948: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3042;

    // 0x1407df94c: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2820;

    // 0x1407df96b: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t154;
    *(uint8_t*)0x7fff001fec9e = t155;
    *(uint8_t*)0x7fff001fec9d = t156;
    *(uint8_t*)0x7fff001fec9c = t157;
    *(uint8_t*)0x7fff001fec9b = t158;
    *(uint8_t*)0x7fff001fec9a = t159;
    *(uint8_t*)0x7fff001fec99 = t160;
    *(uint64_t*)0x7fff001fec98 = v3091;

    // 0x1407df976: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x29;
    *(uint8_t*)0x7fff001fed0e = 0xd2;
    *(uint8_t*)0x7fff001fed0d = 0xbe;
    *(uint8_t*)0x7fff001fed0c = 0x4c;
    *(uint8_t*)0x7fff001fed0b = 0x89;
    *(uint8_t*)0x7fff001fed0a = 0x8a;
    *(uint8_t*)0x7fff001fed09 = 0xa9;
    *(uint64_t*)0x7fff001fed08 = v3110;

    // 0x1407df982: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t161;
    *(uint8_t*)0x7fff001fed6e = t162;
    *(uint8_t*)0x7fff001fed6d = t163;
    *(uint8_t*)0x7fff001fed6c = t164;
    *(uint8_t*)0x7fff001fed6b = t165;
    *(uint8_t*)0x7fff001fed6a = t166;
    *(uint8_t*)0x7fff001fed69 = t167;
    *(uint64_t*)0x7fff001fed68 = v3123;

    // 0x1407df98e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t168;
    *(uint8_t*)0x7fff001fed66 = t169;
    *(uint8_t*)0x7fff001fed65 = t170;
    *(uint8_t*)0x7fff001fed64 = t171;
    *(uint8_t*)0x7fff001fed63 = t172;
    *(uint8_t*)0x7fff001fed62 = t173;
    *(uint8_t*)0x7fff001fed61 = t174;
    *(uint64_t*)0x7fff001fed60 = v3136;

    // 0x1407df99a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t175;
    *(uint8_t*)0x7fff001fed5e = t176;
    *(uint8_t*)0x7fff001fed5d = t177;
    *(uint8_t*)0x7fff001fed5c = t178;
    *(uint8_t*)0x7fff001fed5b = t179;
    *(uint8_t*)0x7fff001fed5a = t180;
    *(uint8_t*)0x7fff001fed59 = t181;
    *(uint64_t*)0x7fff001fed58 = v3149;

    // 0x1407df9a9: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t182;
    *(uint8_t*)0x7fff001fecb6 = t183;
    *(uint8_t*)0x7fff001fecb5 = t184;
    *(uint8_t*)0x7fff001fecb4 = t185;
    *(uint8_t*)0x7fff001fecb3 = t186;
    *(uint8_t*)0x7fff001fecb2 = t187;
    *(uint8_t*)0x7fff001fecb1 = t188;
    *(uint64_t*)0x7fff001fecb0 = v3162;

    // 0x1407df9b8: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3175;

    // 0x1407df9c7: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t189;
    *(uint8_t*)0x7fff001fede6 = t190;
    *(uint8_t*)0x7fff001fede5 = t191;
    *(uint8_t*)0x7fff001fede4 = t192;
    *(uint8_t*)0x7fff001fede3 = t193;
    *(uint8_t*)0x7fff001fede2 = t194;
    *(uint8_t*)0x7fff001fede1 = t195;
    *(uint64_t*)0x7fff001fede0 = v3188;

    // 0x1407df9d3: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3201;

    // 0x1407df9e2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t196;
    *(uint8_t*)0x7fff001fed3e = t197;
    *(uint8_t*)0x7fff001fed3d = t198;
    *(uint8_t*)0x7fff001fed3c = t199;
    *(uint8_t*)0x7fff001fed3b = t200;
    *(uint8_t*)0x7fff001fed3a = t201;
    *(uint8_t*)0x7fff001fed39 = t202;
    *(uint64_t*)0x7fff001fed38 = v3214;

    // 0x1407df9f1: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t203;
    *(uint8_t*)0x7fff001fec8e = t204;
    *(uint8_t*)0x7fff001fec8d = t205;
    *(uint8_t*)0x7fff001fec8c = t206;
    *(uint8_t*)0x7fff001fec8b = t207;
    *(uint8_t*)0x7fff001fec8a = t208;
    *(uint8_t*)0x7fff001fec89 = t209;
    *(uint64_t*)0x7fff001fec88 = v3227;

    // 0x1407dfa00: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3240;

    // 0x1407dfa0f: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3253;

    // 0x1407dfa1e: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t210;
    *(uint8_t*)0x7fff001fec6e = t211;
    *(uint8_t*)0x7fff001fec6d = t212;
    *(uint8_t*)0x7fff001fec6c = t213;
    *(uint8_t*)0x7fff001fec6b = t214;
    *(uint8_t*)0x7fff001fec6a = t215;
    *(uint8_t*)0x7fff001fec69 = t216;
    *(uint64_t*)0x7fff001fec68 = v3266;

    // 0x1407dfaae: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t217;
    *(uint8_t*)0x7fff001fee1e = t218;
    *(uint8_t*)0x7fff001fee1d = t219;
    *(uint8_t*)0x7fff001fee1c = t220;
    *(uint8_t*)0x7fff001fee1b = t221;
    *(uint8_t*)0x7fff001fee1a = t222;
    *(uint8_t*)0x7fff001fee19 = t223;
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x1407dfab8: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t224;
    *(uint8_t*)0x7fff001fedee = t225;
    *(uint8_t*)0x7fff001feded = t226;
    *(uint8_t*)0x7fff001fedec = t227;
    *(uint8_t*)0x7fff001fedeb = t228;
    *(uint8_t*)0x7fff001fedea = t229;
    *(uint8_t*)0x7fff001fede9 = t230;
    *(uint64_t*)0x7fff001fede8 = v3431;

    // 0x1407dfad4: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7ba7a0b847d08b0d;

    // 0x1407dfadd: mov dword ptr [rbp - 0xec], ecx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x1407dfaf0: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3287;

    // 0x1407dfb1d: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3467;

    // 0x1407dfb2d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9d30b2ece79f1370;

    // 0x1407dfb36: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1407dfb7f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb59672f97ddd40e1;

    // 0x1407dfb8a: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3692;

    // 0x1407dfb93: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3705;

    // 0x1407dfc41: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xc192dc1444f990be;

    // 0x1407dfc4a: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1407dfc5d: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3743;

    // 0x1407dfc8a: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3889;

    // 0x1407dfc9d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8a913f9bdd031d22;

    // 0x1407dfca6: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4020;

    // 0x1407dfcef: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7569615cf6ce8344;

    // 0x1407dfcf5: mov dword ptr [rbp - 0xe4], edx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x1407dfd11: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4150;

    // 0x1407dfd18: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x1407dfdc0: cmp r10, rax
    *(bytes<0>*)<sym> = 0xea6c3c426475d4fa;

    // 0x1407dfdc8: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1407dfdde: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4212;

    // 0x1407dfdf9: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x66;

    // 0x1407dfe0f: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v4267;

    // 0x1407dfe22: cmp r10, rax
    *(bytes<0>*)<sym> = 0x19883a7301edcbbd;

    // 0x1407dfe2b: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4484;

    // 0x1407dfe76: cmp r10, rax
    *(bytes<0>*)<sym> = 0xbaa03ddecc22eee5;

    // 0x1407dfe7c: mov dword ptr [rbp - 0xdc], edx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x1407dfe90: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4598;

    // 0x1407dfe96: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4617;

    // 0x1407dff20: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x5e;
    *(uint8_t*)0x7fff001fecc6 = 0xf0;
    *(uint8_t*)0x7fff001fecc5 = 0xb3;
    *(uint8_t*)0x7fff001fecc4 = 0x18;
    *(uint8_t*)0x7fff001fecc3 = 0x21;
    *(uint8_t*)0x7fff001fecc2 = 0x6f;
    *(uint8_t*)0x7fff001fecc1 = 0x84;
    *(uint64_t*)0x7fff001fecc0 = v4770;

    // 0x1407dff2e: mov qword ptr [rcx + rsi], rdx
    *(uint64_t*)0x7fff001fecf0 = v4770;

    // 0x1407dff7a: mov dword ptr [rcx + rsi], eax
    *(uint32_t*)0x7fff001fecf0 = 0xe38f7bca;

    // 0x1407dffe0: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v4635;

    // 0x1407e0003: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v5033;

    // 0x1407e007d: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5172;

    // 0x1407e0091: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x36;
    *(uint8_t*)0x7fff001fecbe = 0x8f;
    *(uint8_t*)0x7fff001fecbd = 0x27;
    *(uint8_t*)0x7fff001fecbc = 0x16;
    *(uint8_t*)0x7fff001fecbb = 0x7d;
    *(uint8_t*)0x7fff001fecba = 0xfa;
    *(uint8_t*)0x7fff001fecb9 = 0x35;
    *(uint64_t*)0x7fff001fecb8 = v5189;

    // 0x1407e00a7: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x60;
    *(uint8_t*)0x7fff001fed26 = 0xcf;
    *(uint8_t*)0x7fff001fed25 = 0x94;
    *(uint8_t*)0x7fff001fed24 = 0x98;
    *(uint8_t*)0x7fff001fed23 = 0x1f;
    *(uint8_t*)0x7fff001fed22 = 0x8e;
    *(uint8_t*)0x7fff001fed21 = 0x82;
    *(uint64_t*)0x7fff001fed20 = v5216;

    // 0x1407e00b2: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v5235;

    // 0x1407e00c6: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5256;

    // 0x1407e00d4: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5276;

    // 0x1407e0106: cmp rdi, rcx
    *(bytes<0>*)<sym> = v5335;

    // 0x1407e01b4: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5111;

    // 0x1407e01d0: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x1407e023a: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x48;

    // 0x1407e0392: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x6b;
    *(uint8_t*)0x7fff001fecee = 0x40;
    *(uint8_t*)0x7fff001feced = 0x87;
    *(uint8_t*)0x7fff001fecec = 0x17;
    *(uint8_t*)0x7fff001feceb = 0x74;
    *(uint8_t*)0x7fff001fecea = 0xfe;
    *(uint8_t*)0x7fff001fece9 = 0xcb;
    *(uint64_t*)0x7fff001fece8 = v6141;

    // 0x1407e040c: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x14;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v6268;

    // 0x1407e04eb: movups xmmword ptr [rdi + rcx], xmm0
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0xff;
    *(uint8_t*)0x7fff001fecfd = 0xff;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint8_t*)0x7fff001fecf8 = 0xff;
    *(uint8_t*)0x7fff001fecf7 = 0x60;
    *(uint8_t*)0x7fff001fecf6 = 0xcf;
    *(uint8_t*)0x7fff001fecf5 = 0x94;
    *(uint8_t*)0x7fff001fecf4 = 0x98;
    *(uint8_t*)0x7fff001fecf3 = 0x1f;
    *(uint8_t*)0x7fff001fecf2 = 0x8e;
    *(uint8_t*)0x7fff001fecf1 = 0x82;
    *(uint128_t*)0x7fff001fecf0 = 0xffffffffffffffff60cf94981f8e8246;

    // 0x1407e0503: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3df77d65b206f159;

    // 0x1407e0522: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6565;

    // 0x1407e0537: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6582;

    // 0x1407e05aa: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xe4;
    *(uint8_t*)0x7fff001feda6 = 0x33;
    *(uint8_t*)0x7fff001feda5 = 0x7e;
    *(uint8_t*)0x7fff001feda4 = 0xf1;
    *(uint8_t*)0x7fff001feda3 = 0xb;
    *(uint8_t*)0x7fff001feda2 = 0xeb;
    *(uint8_t*)0x7fff001feda1 = 0x59;
    *(uint64_t*)0x7fff001feda0 = v6705;

    // 0x1407e05bf: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x1f;
    *(uint8_t*)0x7fff001fed9e = 0x32;
    *(uint8_t*)0x7fff001fed9d = 0x6b;
    *(uint8_t*)0x7fff001fed9c = 0x1d;
    *(uint8_t*)0x7fff001fed9b = 0x26;
    *(uint8_t*)0x7fff001fed9a = 0x61;
    *(uint8_t*)0x7fff001fed99 = 0x16;
    *(uint64_t*)0x7fff001fed98 = v6734;

    // 0x1407e05c6: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5840;

    // 0x1407e05dc: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6774;

    // 0x1407e05e3: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6787;

    // 0x1407e05f1: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6821;

    // 0x1407e05fb: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6834;

    // 0x1407e0632: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6891;

    // 0x1407e065d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6910;

    // 0x1407e06ac: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x32;
    *(uint8_t*)0x7fff001fedae = 0xe4;
    *(uint8_t*)0x7fff001fedad = 0x99;
    *(uint8_t*)0x7fff001fedac = 0xd6;
    *(uint8_t*)0x7fff001fedab = 0x48;
    *(uint8_t*)0x7fff001fedaa = 0xef;
    *(uint8_t*)0x7fff001feda9 = 0xc7;
    *(uint64_t*)0x7fff001feda8 = v7037;

    // 0x1407e06c4: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7057;

    // 0x1407e0724: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7171;

    // 0x1407e073a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x4a;
    *(uint8_t*)0x7fff001fedde = 0xd0;
    *(uint8_t*)0x7fff001feddd = 0x8e;
    *(uint8_t*)0x7fff001feddc = 0xf4;
    *(uint8_t*)0x7fff001feddb = 0x59;
    *(uint8_t*)0x7fff001fedda = 0xa0;
    *(uint8_t*)0x7fff001fedd9 = 0x10;
    *(uint64_t*)0x7fff001fedd8 = v7221;

    // 0x1407e0791: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7362;

    // 0x1407e07ef: and ecx, 0xf129ef
    *(bytes<0>*)<sym> = t231;

    // 0x1407e07ff: cmp rsi, r8
    *(bytes<0>*)<sym> = t232;

    // 0x1407e0802: adc edi, 0
    *(bytes<0>*)<sym> = t233;

    // 0x1407e0808: cmp rsi, rdx
    *(bytes<0>*)<sym> = t234;

    // 0x1407e080b: sbb edi, ecx
    *(bytes<0>*)<sym> = t235;

    // 0x1407e080d: add edi, 0x7894f7
    *(bytes<0>*)<sym> = t236;

    // 0x1407e083d: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t237;
    *(uint8_t*)0x7fff001fed66 = t238;
    *(uint8_t*)0x7fff001fed65 = t239;
    *(uint8_t*)0x7fff001fed64 = t240;
    *(uint8_t*)0x7fff001fed63 = t241;
    *(uint8_t*)0x7fff001fed62 = t242;
    *(uint8_t*)0x7fff001fed61 = t243;
    *(uint64_t*)0x7fff001fed60 = v7597;

    // 0x1407e0872: or r12d, eax
    *(bytes<0>*)<sym> = t244;

    // 0x1407e087b: cmp r11, rdx
    *(bytes<0>*)<sym> = v7641;

    // 0x1407e087e: adc eax, esi
    *(bytes<0>*)<sym> = t245;

    // 0x1407e0883: cmp r11, r8
    *(bytes<0>*)<sym> = v7641;

    // 0x1407e0886: sbb eax, r12d
    *(bytes<0>*)<sym> = t246;

    // 0x1407e08da: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t247;
    *(uint8_t*)0x7fff001fed5e = t248;
    *(uint8_t*)0x7fff001fed5d = t249;
    *(uint8_t*)0x7fff001fed5c = t250;
    *(uint8_t*)0x7fff001fed5b = t251;
    *(uint8_t*)0x7fff001fed5a = t252;
    *(uint8_t*)0x7fff001fed59 = t253;
    *(uint64_t*)0x7fff001fed58 = v7827;

    // 0x1407e090d: cmp r10, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407e0917: cmp r10, rdx
    *(bytes<0>*)<sym> = v7882;

    // 0x1407e0932: mov qword ptr [rcx + r10], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7932;

    // 0x1407e0956: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7351;

    // 0x1407e0961: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t254;
    *(uint8_t*)0x7fff001fede6 = t255;
    *(uint8_t*)0x7fff001fede5 = t256;
    *(uint8_t*)0x7fff001fede4 = t257;
    *(uint8_t*)0x7fff001fede3 = t258;
    *(uint8_t*)0x7fff001fede2 = t259;
    *(uint8_t*)0x7fff001fede1 = t260;
    *(uint64_t*)0x7fff001fede0 = v8036;

    // 0x1407e09b3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8133;

    // 0x1407e09bc: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8148;

    // 0x1407e09d1: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t261;
    *(uint8_t*)0x7fff001fedee = t262;
    *(uint8_t*)0x7fff001feded = t263;
    *(uint8_t*)0x7fff001fedec = t264;
    *(uint8_t*)0x7fff001fedeb = t265;
    *(uint8_t*)0x7fff001fedea = t266;
    *(uint8_t*)0x7fff001fede9 = t267;
    *(uint64_t*)0x7fff001fede8 = v8179;

    // 0x1407e09e3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t268;
    *(uint8_t*)0x7fff001fee1e = t269;
    *(uint8_t*)0x7fff001fee1d = t270;
    *(uint8_t*)0x7fff001fee1c = t271;
    *(uint8_t*)0x7fff001fee1b = t272;
    *(uint8_t*)0x7fff001fee1a = t273;
    *(uint8_t*)0x7fff001fee19 = t274;
    *(uint64_t*)0x7fff001fee18 = v8212;

    // 0x1407e0b17: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0x4a;
    *(uint8_t*)0x7fff001fee46 = 0xd0;
    *(uint8_t*)0x7fff001fee45 = 0x8e;
    *(uint8_t*)0x7fff001fee44 = 0xf4;
    *(uint8_t*)0x7fff001fee43 = 0x59;
    *(uint8_t*)0x7fff001fee42 = 0xa0;
    *(uint8_t*)0x7fff001fee41 = 0x10;
    *(uint64_t*)0x7fff001fee40 = v8569;

    // 0x1407e0b21: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8582;

    // 0x1407e0b2c: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t275;
    *(uint8_t*)0x7fff001fee76 = t276;
    *(uint8_t*)0x7fff001fee75 = t277;
    *(uint8_t*)0x7fff001fee74 = t278;
    *(uint8_t*)0x7fff001fee73 = t279;
    *(uint8_t*)0x7fff001fee72 = t280;
    *(uint8_t*)0x7fff001fee71 = t281;
    *(uint64_t*)0x7fff001fee70 = v8595;

    // 0x1407e0b37: mov qword ptr [rax + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t282;
    *(uint8_t*)0x7fff001fee96 = t283;
    *(uint8_t*)0x7fff001fee95 = t284;
    *(uint8_t*)0x7fff001fee94 = t285;
    *(uint8_t*)0x7fff001fee93 = t286;
    *(uint8_t*)0x7fff001fee92 = t287;
    *(uint8_t*)0x7fff001fee91 = t288;
    *(uint64_t*)0x7fff001fee90 = v8608;

    // 0x1407e0b3f: mov qword ptr [rax + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t289;
    *(uint8_t*)0x7fff001fef2e = t290;
    *(uint8_t*)0x7fff001fef2d = t291;
    *(uint8_t*)0x7fff001fef2c = t292;
    *(uint8_t*)0x7fff001fef2b = t293;
    *(uint8_t*)0x7fff001fef2a = t294;
    *(uint8_t*)0x7fff001fef29 = t295;
    *(uint64_t*)0x7fff001fef28 = v8621;

    // 0x1407e0b46: mov qword ptr [rax + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8481;

    // 0x1407e0b51: mov qword ptr [rax + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t296;
    *(uint8_t*)0x7fff001fef3e = t297;
    *(uint8_t*)0x7fff001fef3d = t298;
    *(uint8_t*)0x7fff001fef3c = t299;
    *(uint8_t*)0x7fff001fef3b = t300;
    *(uint8_t*)0x7fff001fef3a = t301;
    *(uint8_t*)0x7fff001fef39 = t302;
    *(uint64_t*)0x7fff001fef38 = v8645;

    // 0x1407e0b5c: mov qword ptr [rax + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t303;
    *(uint8_t*)0x7fff001fef46 = t304;
    *(uint8_t*)0x7fff001fef45 = t305;
    *(uint8_t*)0x7fff001fef44 = t306;
    *(uint8_t*)0x7fff001fef43 = t307;
    *(uint8_t*)0x7fff001fef42 = t308;
    *(uint8_t*)0x7fff001fef41 = t309;
    *(uint64_t*)0x7fff001fef40 = v8658;

    // 0x1407e0b63: mov qword ptr [rax + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8311;

    // 0x1407e0b89: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t310;
    *(uint8_t*)0x7fff001fee1e = t311;
    *(uint8_t*)0x7fff001fee1d = t312;
    *(uint8_t*)0x7fff001fee1c = t313;
    *(uint8_t*)0x7fff001fee1b = t314;
    *(uint8_t*)0x7fff001fee1a = t315;
    *(uint8_t*)0x7fff001fee19 = t316;
    *(uint64_t*)0x7fff001fee18 = v8697;

    // 0x1407e0c40: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8743;

    // 0x1407e0da5: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t317;
    *(uint8_t*)0x7fff001fef9e = t318;
    *(uint8_t*)0x7fff001fef9d = t319;
    *(uint8_t*)0x7fff001fef9c = t320;
    *(uint8_t*)0x7fff001fef9b = t321;
    *(uint8_t*)0x7fff001fef9a = t322;
    *(uint8_t*)0x7fff001fef99 = t323;
    *(uint64_t*)0x7fff001fef98 = v9272;

    // 0x1407e0e23: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v9459;

    // 0x1407e0e2b: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9451;

    // 0x1407e0e5e: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9532;

    // 0x1407e0ee7: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9649;

    // 0x1403db2da: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xb2;
    *(uint64_t*)0x7fff001fee38 = 0x1403db2df;

    // 0x1403db2e7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xb2;
    *(uint64_t*)0x7fff001feff8 = 0x1403db2eb;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t324;
    *(uint8_t*)0x7fff001feff6 = t325;
    *(uint8_t*)0x7fff001feff5 = t326;
    *(uint8_t*)0x7fff001feff4 = t327;
    *(uint8_t*)0x7fff001feff3 = t328;
    *(uint8_t*)0x7fff001feff2 = t329;
    *(uint8_t*)0x7fff001feff1 = t330;
    *(uint64_t*)0x7fff001feff0 = v9806;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t331;
    *(uint8_t*)0x7fff001fefee = t332;
    *(uint8_t*)0x7fff001fefed = t333;
    *(uint8_t*)0x7fff001fefec = t334;
    *(uint8_t*)0x7fff001fefeb = t335;
    *(uint8_t*)0x7fff001fefea = t336;
    *(uint8_t*)0x7fff001fefe9 = t337;
    *(uint64_t*)0x7fff001fefe8 = v9814;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t338;
    *(uint8_t*)0x7fff001fefe6 = t339;
    *(uint8_t*)0x7fff001fefe5 = t340;
    *(uint8_t*)0x7fff001fefe4 = t341;
    *(uint8_t*)0x7fff001fefe3 = t342;
    *(uint8_t*)0x7fff001fefe2 = t343;
    *(uint8_t*)0x7fff001fefe1 = t344;
    *(uint64_t*)0x7fff001fefe0 = v9846;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v9844;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;
```
