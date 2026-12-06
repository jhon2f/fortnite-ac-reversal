# Devirtualized pseudocode — chain driver_14049c84c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049c84c` |
| seed | `0xfd437daddc3b5943` |
| insns_emulated | `4000` |
| expected_insns | `1348` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x143c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1261 |
| raw mem_writes | 6565 |
| stmts after lifting | 7826 |
| constant-only writes before fold | 6853 |
| constant-only writes after fold  | 6853 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 6116 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff04c
   rcx = 0x0
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x143e
```

## CSE common sub-expressions

```
    t1 = -(v3408)
    t2 = (v3435 + v3454)
    t3 = -(v3464)
    t4 = (v3498 - v3408)
    t5 = (v3500 + v2059)
    t6 = (v5076 - v5022)
    t7 = (v5092 - v5088)
    t8 = (v5108 + v5100)
    t9 = (v5110 + v5120)
   t10 = (v5159 - v5088)
   t11 = (v5182 + v5178)
   t12 = (v5088 + v5022)
   t13 = (v5228 + v5220)
   t14 = -(v6787)
   t15 = (v6801 + v3631)
   t16 = -(v6817)
   t17 = (v6881 - v6787)
   t18 = (v6850 + v6883)
   t19 = (v6874 + v6883)
   t20 = (v6907 * v6787)
   t21 = (v6913 + v6821)
   t22 = (v6989 + v6817)
   t23 = (v7109 * v7117)
   t24 = (v7119 + v7123)
   t25 = (v7203 + v3464)
   t26 = zext<?>(v7585)
   t27 = zext<?>(v7593)
   t28 = zext<?>(v7602)
   t29 = (v7631 - v7613)
   t30 = (v7633 + v7641)
   t31 = zext<?>(v7664)
   t32 = zext<?>(v7669)
   t33 = zext<?>(v7677)
   t34 = zext<?>(v7685)
   t35 = (v7706 >> 0x16)
   t36 = zext<?>(v7717)
   t37 = zext<?>(v7720)
   t38 = zext<?>(v7728)
   t39 = zext<?>(v7731)
   t40 = concat(0x0, (((~(v7748) & ~(v7752)) == 1) ? 0x1 : 0x0))
   t41 = concat(0x0, (((~(v7765) & ~(v7769)) == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v7773)
   t43 = zext<?>(v7784)
   t44 = zext<?>(v7792)
   t45 = zext<?>(v7801)
   t46 = zext<?>(v7810)
   t47 = (v7802 << 0x16)
   t48 = (v7686 | v7818)
   t49 = (v7832 >> 0x2c)
   t50 = zext<?>(v7852)
   t51 = concat(0x0, (((~(v7869) & ~(v7873)) == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v7877)
   t53 = concat(0x0, ((v7898 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v7902)
   t55 = zext<?>(v7910)
   t56 = concat(0x0, (((~(v7927) & ~(v7931)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v7989)
   t58 = zext<?>(v7998)
   t59 = concat(0x0, ((v8019 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v8023)
   t61 = zext<?>(v8031)
   t62 = zext<?>(v8039)
   t63 = zext<?>(v8048)
   t64 = zext<?>(v8057)
   t65 = zext<?>(v8066)
   t66 = (v7825 & v8075)
   t67 = (v8067 << 0x2c)
   t68 = (v8077 + v8114)
   t69 = (v8122 + v8084)
   t70 = (v8162 | v8164)
   t71 = (v8160 + v8164)
   t72 = (v8173 - v8166)
   t73 = (v8195 & v8193)
   t74 = (v8175 & v8193)
   t75 = (v8164 >> 0x24)
   t76 = zext<?>(v8227)
   t77 = zext<?>(v8243)
   t78 = (v8177 & v8193)
   t79 = zext<?>(v8267)
   t80 = (v8252 + v8114)
   t81 = (v8268 << 0x24)
   t82 = (v8291 + v8299)
   t83 = (v8517 * v8513)
   t84 = (v8536 * v8530)
   t85 = (v8530 * v8547)
   t86 = (v8549 + v8519)
   t87 = (v8697 * v8534)
   t88 = (v8534 * v8547)
   t89 = (v8699 + v8543)
   t90 = (v8727 + v8703)
   t91 = (v8863 + v8707)
   t92 = (v8895 + v8887)
   t93 = (v8963 - v8961)
   t94 = (v8957 - v8961)
   t95 = (v8995 + v8987)
   t96 = -(v9040)
   t97 = (v9028 + v9054)
   t98 = -(v9070)
   t99 = (v9093 - v9040)
  t100 = (v9117 * v9040)
  t101 = (v9123 + v9085)
  t102 = (v9539 + v9070)
  t103 = extract<63:56>(v2048)
  t104 = extract<55:48>(v2048)
  t105 = extract<47:40>(v2048)
  t106 = extract<39:32>(v2048)
  t107 = extract<31:24>(v2048)
  t108 = extract<23:16>(v2048)
  t109 = extract<15:8>(v2048)
  t110 = extract<63:56>(v2050)
  t111 = extract<55:48>(v2050)
  t112 = extract<47:40>(v2050)
  t113 = extract<39:32>(v2050)
  t114 = extract<31:24>(v2050)
  t115 = extract<23:16>(v2050)
  t116 = extract<15:8>(v2050)
  t117 = extract<63:56>(v2054)
  t118 = extract<55:48>(v2054)
  t119 = extract<47:40>(v2054)
  t120 = extract<39:32>(v2054)
  t121 = extract<31:24>(v2054)
  t122 = extract<23:16>(v2054)
  t123 = extract<15:8>(v2054)
  t124 = extract<63:56>(v2058)
  t125 = extract<55:48>(v2058)
  t126 = extract<47:40>(v2058)
  t127 = extract<39:32>(v2058)
  t128 = extract<31:24>(v2058)
  t129 = extract<23:16>(v2058)
  t130 = extract<15:8>(v2058)
  t131 = extract<63:56>(v2056)
  t132 = extract<55:48>(v2056)
  t133 = extract<47:40>(v2056)
  t134 = extract<39:32>(v2056)
  t135 = extract<31:24>(v2056)
  t136 = extract<23:16>(v2056)
  t137 = extract<15:8>(v2056)
  t138 = extract<63:56>(v2051)
  t139 = extract<55:48>(v2051)
  t140 = extract<47:40>(v2051)
  t141 = extract<39:32>(v2051)
  t142 = extract<31:24>(v2051)
  t143 = extract<23:16>(v2051)
  t144 = extract<15:8>(v2051)
  t145 = extract<63:56>(v2053)
  t146 = extract<55:48>(v2053)
  t147 = extract<47:40>(v2053)
  t148 = extract<39:32>(v2053)
  t149 = extract<31:24>(v2053)
  t150 = extract<23:16>(v2053)
  t151 = extract<15:8>(v2053)
  t152 = extract<63:56>(v2055)
  t153 = extract<55:48>(v2055)
  t154 = extract<47:40>(v2055)
  t155 = extract<39:32>(v2055)
  t156 = extract<31:24>(v2055)
  t157 = extract<23:16>(v2055)
  t158 = extract<15:8>(v2055)
  t159 = extract<63:56>(v2057)
  t160 = extract<55:48>(v2057)
  t161 = extract<47:40>(v2057)
  t162 = extract<39:32>(v2057)
  t163 = extract<31:24>(v2057)
  t164 = extract<23:16>(v2057)
  t165 = extract<15:8>(v2057)
  t166 = extract<63:56>(v2403)
  t167 = extract<55:48>(v2403)
  t168 = extract<47:40>(v2403)
  t169 = extract<39:32>(v2403)
  t170 = extract<31:24>(v2403)
  t171 = extract<23:16>(v2403)
  t172 = extract<15:8>(v2403)
  t173 = extract<63:56>(v2059)
  t174 = extract<55:48>(v2059)
  t175 = extract<47:40>(v2059)
  t176 = extract<39:32>(v2059)
  t177 = extract<31:24>(v2059)
  t178 = extract<23:16>(v2059)
  t179 = extract<15:8>(v2059)
  t180 = extract<63:56>(v2049)
  t181 = extract<55:48>(v2049)
  t182 = extract<47:40>(v2049)
  t183 = extract<39:32>(v2049)
  t184 = extract<31:24>(v2049)
  t185 = extract<23:16>(v2049)
  t186 = extract<15:8>(v2049)
  t187 = extract<63:56>(v3408)
  t188 = extract<55:48>(v3408)
  t189 = extract<47:40>(v3408)
  t190 = extract<39:32>(v3408)
  t191 = extract<31:24>(v3408)
  t192 = extract<23:16>(v3408)
  t193 = extract<15:8>(v3408)
  t194 = extract<63:56>(v3464)
  t195 = extract<55:48>(v3464)
  t196 = extract<47:40>(v3464)
  t197 = extract<39:32>(v3464)
  t198 = extract<31:24>(v3464)
  t199 = extract<23:16>(v3464)
  t200 = extract<15:8>(v3464)
  t201 = extract<63:56>(v3479)
  t202 = extract<55:48>(v3479)
  t203 = extract<47:40>(v3479)
  t204 = extract<39:32>(v3479)
  t205 = extract<31:24>(v3479)
  t206 = extract<23:16>(v3479)
  t207 = extract<15:8>(v3479)
  t208 = extract<63:56>(v3508)
  t209 = extract<55:48>(v3508)
  t210 = extract<47:40>(v3508)
  t211 = extract<39:32>(v3508)
  t212 = extract<31:24>(v3508)
  t213 = extract<23:16>(v3508)
  t214 = extract<15:8>(v3508)
  t215 = extract<63:56>(v3540)
  t216 = extract<55:48>(v3540)
  t217 = extract<47:40>(v3540)
  t218 = extract<39:32>(v3540)
  t219 = extract<31:24>(v3540)
  t220 = extract<23:16>(v3540)
  t221 = extract<15:8>(v3540)
  t222 = extract<63:56>(v3553)
  t223 = extract<55:48>(v3553)
  t224 = extract<47:40>(v3553)
  t225 = extract<39:32>(v3553)
  t226 = extract<31:24>(v3553)
  t227 = extract<23:16>(v3553)
  t228 = extract<15:8>(v3553)
  t229 = extract<63:56>(v3566)
  t230 = extract<55:48>(v3566)
  t231 = extract<47:40>(v3566)
  t232 = extract<39:32>(v3566)
  t233 = extract<31:24>(v3566)
  t234 = extract<23:16>(v3566)
  t235 = extract<15:8>(v3566)
  t236 = extract<63:56>(v3592)
  t237 = extract<55:48>(v3592)
  t238 = extract<47:40>(v3592)
  t239 = extract<39:32>(v3592)
  t240 = extract<31:24>(v3592)
  t241 = extract<23:16>(v3592)
  t242 = extract<15:8>(v3592)
  t243 = extract<63:56>(v3605)
  t244 = extract<55:48>(v3605)
  t245 = extract<47:40>(v3605)
  t246 = extract<39:32>(v3605)
  t247 = extract<31:24>(v3605)
  t248 = extract<23:16>(v3605)
  t249 = extract<15:8>(v3605)
  t250 = extract<63:56>(v3618)
  t251 = extract<55:48>(v3618)
  t252 = extract<47:40>(v3618)
  t253 = extract<39:32>(v3618)
  t254 = extract<31:24>(v3618)
  t255 = extract<23:16>(v3618)
  t256 = extract<15:8>(v3618)
  t257 = extract<63:56>(v3631)
  t258 = extract<55:48>(v3631)
  t259 = extract<47:40>(v3631)
  t260 = extract<39:32>(v3631)
  t261 = extract<31:24>(v3631)
  t262 = extract<23:16>(v3631)
  t263 = extract<15:8>(v3631)
  t264 = extract<63:56>(v3644)
  t265 = extract<55:48>(v3644)
  t266 = extract<47:40>(v3644)
  t267 = extract<39:32>(v3644)
  t268 = extract<31:24>(v3644)
  t269 = extract<23:16>(v3644)
  t270 = extract<15:8>(v3644)
  t271 = extract<63:56>(v7090)
  t272 = extract<55:48>(v7090)
  t273 = extract<47:40>(v7090)
  t274 = extract<39:32>(v7090)
  t275 = extract<31:24>(v7090)
  t276 = extract<23:16>(v7090)
  t277 = extract<15:8>(v7090)
  t278 = extract<63:56>(v7267)
  t279 = extract<55:48>(v7267)
  t280 = extract<47:40>(v7267)
  t281 = extract<39:32>(v7267)
  t282 = extract<31:24>(v7267)
  t283 = extract<23:16>(v7267)
  t284 = extract<15:8>(v7267)
  t285 = extract<63:56>(v7382)
  t286 = extract<55:48>(v7382)
  t287 = extract<47:40>(v7382)
  t288 = extract<39:32>(v7382)
  t289 = extract<31:24>(v7382)
  t290 = extract<23:16>(v7382)
  t291 = extract<15:8>(v7382)
  t292 = (0x6e15b6c6 | extract<31:0>(v7583))
  t293 = extract<31:0>((v7579 + v7583))
  t294 = (v7593 - v7585)
  t295 = extract<31:0>(v7598)
  t296 = (v7664 & 0x3fffff)
  t297 = (v7593 & 0x3fffff)
  t298 = (v7602 & 0x3fffff)
  t299 = extract<31:0>(v7710)
  t300 = (v7717 & 0x3fffff)
  t301 = extract<31:0>((v7699 + v7710))
  t302 = (extract<31:0>(v7710) | 0x1b8)
  t303 = (v7669 - v7677)
  t304 = (v7685 - v7677)
  t305 = (v7728 + extract<31:0>(v7754))
  t306 = (v7773 & 0x3fffff)
  t307 = (v7773 - v7731)
  t308 = (v7792 - extract<31:0>(v7771))
  t309 = (0x3fffff & v7801)
  t310 = extract<31:0>(v7834)
  t311 = (v7720 - v7784)
  t312 = (0x1b8 + extract<31:0>(v7754))
  t313 = (v7877 & 0x3fffff)
  t314 = (extract<31:0>(v7900) & extract<31:0>(v7754))
  t315 = (v7902 | extract<31:0>(v7875))
  t316 = (v7810 - v7784)
  t317 = extract<63:56>(v7948)
  t318 = extract<55:48>(v7948)
  t319 = extract<47:40>(v7948)
  t320 = extract<39:32>(v7948)
  t321 = extract<31:24>(v7948)
  t322 = extract<23:16>(v7948)
  t323 = extract<15:8>(v7948)
  t324 = extract<63:56>(v7961)
  t325 = extract<55:48>(v7961)
  t326 = extract<47:40>(v7961)
  t327 = extract<39:32>(v7961)
  t328 = extract<31:24>(v7961)
  t329 = extract<23:16>(v7961)
  t330 = extract<15:8>(v7961)
  t331 = extract<63:56>(v7974)
  t332 = extract<55:48>(v7974)
  t333 = extract<47:40>(v7974)
  t334 = extract<39:32>(v7974)
  t335 = extract<31:24>(v7974)
  t336 = extract<23:16>(v7974)
  t337 = extract<15:8>(v7974)
  t338 = (v7731 + extract<31:0>(v7771))
  t339 = -(v7989)
  t340 = (v7998 & 0x3fffff)
  t341 = (extract<31:0>(v8021) & extract<31:0>(v7771))
  t342 = (v8023 | extract<31:0>(v7987))
  t343 = (v8031 + v7852)
  t344 = (v8048 + v7910)
  t345 = (v8057 - v8039)
  t346 = extract<31:0>(v8211)
  t347 = (v8204 - v8197)
  t348 = (extract<31:0>(v8211) + zext<?>(v8237))
  t349 = (v8204 - v8252)
  t350 = (v8243 - (v8227 + zext<?>(v8261)))
  t351 = extract<63:56>(v8925)
  t352 = extract<55:48>(v8925)
  t353 = extract<47:40>(v8925)
  t354 = extract<39:32>(v8925)
  t355 = extract<31:24>(v8925)
  t356 = extract<23:16>(v8925)
  t357 = extract<15:8>(v8925)
  t358 = extract<63:56>(v9070)
  t359 = extract<55:48>(v9070)
  t360 = extract<47:40>(v9070)
  t361 = extract<39:32>(v9070)
  t362 = extract<31:24>(v9070)
  t363 = extract<23:16>(v9070)
  t364 = extract<15:8>(v9070)
  t365 = extract<63:56>(v9467)
  t366 = extract<55:48>(v9467)
  t367 = extract<47:40>(v9467)
  t368 = extract<39:32>(v9467)
  t369 = extract<31:24>(v9467)
  t370 = extract<23:16>(v9467)
  t371 = extract<15:8>(v9467)
  t372 = extract<63:56>(v9520)
  t373 = extract<55:48>(v9520)
  t374 = extract<47:40>(v9520)
  t375 = extract<39:32>(v9520)
  t376 = extract<31:24>(v9520)
  t377 = extract<23:16>(v9520)
  t378 = extract<15:8>(v9520)
  t379 = extract<63:56>(v9579)
  t380 = extract<55:48>(v9579)
  t381 = extract<47:40>(v9579)
  t382 = extract<39:32>(v9579)
  t383 = extract<31:24>(v9579)
  t384 = extract<23:16>(v9579)
  t385 = extract<15:8>(v9579)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417e38d5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c69ba7: mov rbp, rsp
    rbp = v2770;

    // 0x140c69bb1: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x140c69bb9: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140c69bc1: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140c69c4c: imul rsi, rdi
    rsi = v2937;

    // 0x140c69c72: mov rdi, r9
    rdi = v2794;

    // 0x140c69c75: xor rdi, rsi
    rdi = v2984;

    // 0x140c69c7c: mov rcx, rdi
    rcx = v2995;

    // 0x140c69c83: mov r8, rdi
    r8 = v2995;

    // 0x140c69c94: mov rbx, r8
    rbx = v3031;

    // 0x140c69ca1: mov rdi, r9
    rdi = v2794;

    // 0x140c69ca4: xor r9, r8
    r9 = v3037;

    // 0x140c69cab: mov rcx, r9
    rcx = v3048;

    // 0x140c69cb2: mov rsi, r9
    rsi = v3048;

    // 0x140c69cb9: shr rsi, cl
    rsi = v3063;

    // 0x140c69cc6: mov r11, rdi
    r11 = v3039;

    // 0x140c69cc9: mov r15, rdi
    r15 = v3039;

    // 0x140c69ccc: xor r11, r10
    r11 = v3077;

    // 0x140c69cd3: mov rcx, r11
    rcx = v3090;

    // 0x140c69cda: mov rdi, r11
    rdi = v3090;

    // 0x140c69ce1: shr rdi, cl
    rdi = v3105;

    // 0x140c69cfc: mov r9, r15
    r9 = v3081;

    // 0x140c69cff: xor r9, r8
    r9 = v3141;

    // 0x140c69d06: mov rcx, r9
    rcx = v3152;

    // 0x140c69d0d: mov r10, r9
    r10 = v3152;

    // 0x140c69db5: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x140c69dba: mov r8, rcx
    r8 = v3359;

    // 0x140c69dd3: mov rcx, r9
    rcx = v3429;

    // 0x140c69dd6: sub rcx, rdi
    rcx = t1;

    // 0x140c69de5: add rcx, r10
    rcx = t2;

    // 0x140c69de8: imul rcx, rsi
    rcx = v3456;

    // 0x140c69df3: sub r9, rcx
    r9 = t3;

    // 0x140c69dfd: mov rcx, r9
    rcx = v3479;

    // 0x140c69e00: sub rcx, rdi
    rcx = t4;

    // 0x140c69e03: add rcx, qword ptr [r12 + 0x158]
    rcx = t5;

    // 0x140c69e12: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140c69e1d: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140c69e29: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140c69e35: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140c69e44: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140c69e53: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140c69e62: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140c69e71: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140c69e80: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140c69e8f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140c69ed2: mov rcx, r13
    rcx = v2792;

    // 0x140c69ef3: imul rcx, rdx
    rcx = v3733;

    // 0x140c69ef7: mov rax, rsi
    rax = v3659;

    // 0x140c69f04: mov rdi, rax
    rdi = v3745;

    // 0x140c69f07: mov r9, rax
    r9 = v3745;

    // 0x140c69f18: mov rax, rdi
    rax = v3792;

    // 0x140c69f1f: or rax, rsi
    rax = v3757;

    // 0x140c69f22: mov rsi, r9
    rsi = v3766;

    // 0x140c69f54: add rax, r8
    rax = v3874;

    // 0x140c69f57: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2868;

    // 0x140c69f5f: add rsi, rax
    rsi = v3872;

    // 0x140c69f62: add rax, rcx
    rax = v3741;

    // 0x140c69f72: mov rbx, r15
    rbx = v3081;

    // 0x140c69f75: mov rdi, r15
    rdi = v3081;

    // 0x140c69fb5: mov rcx, r8
    rcx = v3954;

    // 0x140c69fbc: add rcx, rdi
    rcx = v3983;

    // 0x140c69fcd: mov rsi, r15
    rsi = v3081;

    // 0x140c69fd0: xor rsi, rax
    rsi = v4039;

    // 0x140c69fd7: mov rcx, rsi
    rcx = v4050;

    // 0x140c69fde: mov rdx, rsi
    rdx = v4050;

    // 0x140c69ff5: mov rdi, r15
    rdi = v3081;

    // 0x140c69ff8: xor rdi, rsi
    rdi = v4086;

    // 0x140c69fff: mov rcx, rdi
    rcx = v4097;

    // 0x140c6a006: mov r8, rdi
    r8 = v4097;

    // 0x140c6a00d: shr r8, cl
    r8 = v4112;

    // 0x140c6a022: mov rax, r13
    rax = v4141;

    // 0x140c6a025: sub rax, r9
    rax = v4143;

    // 0x140c6a052: mov rdi, r15
    rdi = v3081;

    // 0x140c6a055: xor rdi, rsi
    rdi = v4191;

    // 0x140c6a05c: mov rcx, rdi
    rcx = v4202;

    // 0x140c6a063: mov r8, rdi
    r8 = v4202;

    // 0x140c6a0a8: mov rdi, r15
    rdi = v3081;

    // 0x140c6a0ab: xor rdi, rsi
    rdi = v4303;

    // 0x140c6a0b2: mov rcx, rdi
    rcx = v4314;

    // 0x140c6a0b9: mov r8, rdi
    r8 = v4314;

    // 0x140c6a0f4: imul rax, rdx
    rax = v4145;

    // 0x140c6a0f8: mov r8, rdx
    r8 = v4394;

    // 0x140c6a0ff: mov rcx, rdx
    rcx = v4407;

    // 0x140c6a109: sub rcx, r9
    rcx = v4409;

    // 0x140c6a10f: add rax, r9
    rax = v4401;

    // 0x140c6a112: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2904;

    // 0x140c6a116: imul rcx, rdi
    rcx = v4430;

    // 0x140c6a12c: mov r11, r13
    r11 = v4141;

    // 0x140c6a136: imul r11, r8
    r11 = v4489;

    // 0x140c6a141: mov r9, rdx
    r9 = v4407;

    // 0x140c6a144: mov rsi, rdx
    rsi = v4407;

    // 0x140c6a14d: imul r9, rdi
    r9 = v4524;

    // 0x140c6a162: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3579;

    // 0x140c6a16c: mov rcx, r13
    rcx = v4558;

    // 0x140c6a192: imul rdx, r8
    rdx = v4578;

    // 0x140c6a1aa: mov r12, r13
    r12 = v4558;

    // 0x140c6a1ba: mov rax, rbx
    rax = v3921;

    // 0x140c6a1bd: xor rax, r10
    rax = v4654;

    // 0x140c6a1c4: mov rcx, rax
    rcx = v4665;

    // 0x140c6a1cb: mov rdx, rax
    rdx = v4665;

    // 0x140c6a1f3: mov r10, rbx
    r10 = v3921;

    // 0x140c6a1f6: xor r10, rax
    r10 = v4715;

    // 0x140c6a1fd: mov rcx, r10
    rcx = v4726;

    // 0x140c6a204: mov r12, r10
    r12 = v4726;

    // 0x140c6a222: mov rax, rbx
    rax = v3921;

    // 0x140c6a229: xor rax, r14
    rax = v4773;

    // 0x140c6a230: mov rcx, rax
    rcx = v4795;

    // 0x140c6a237: mov r10, rax
    r10 = v4795;

    // 0x140c6a269: mov r14, qword ptr [rbp - 0x60]
    r14 = v2868;

    // 0x140c6a273: or rdx, rcx
    rdx = v4826;

    // 0x140c6a283: mov r10, rbx
    r10 = v3921;

    // 0x140c6a286: xor r10, rdx
    r10 = v4890;

    // 0x140c6a28d: mov rcx, r10
    rcx = v4901;

    // 0x140c6a294: mov rbx, r10
    rbx = v4901;

    // 0x140c6a2ca: imul r8, rcx
    r8 = v4696;

    // 0x140c6a2ce: mov r11, rcx
    r11 = v4975;

    // 0x140c6a2d7: sub rsi, rdi
    rsi = v4996;

    // 0x140c6a2eb: lea rcx, [rdi + rbx]
    rcx = v5022;

    // 0x140c6a2ef: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2838;

    // 0x140c6a30c: mov r9, qword ptr [rbp - 0x50]
    r9 = v2796;

    // 0x140c6a313: mov rax, r13
    rax = v4558;

    // 0x140c6a326: mov rax, qword ptr [rbp - 0xe8]
    rax = v3618;

    // 0x140c6a32d: sub rax, rbx
    rax = t6;

    // 0x140c6a330: mov r10, qword ptr [rbp - 0x80]
    r10 = v2982;

    // 0x140c6a334: imul rax, r10
    rax = v5078;

    // 0x140c6a33b: sub rdx, rax
    rdx = t7;

    // 0x140c6a348: add rcx, rdx
    rcx = t8;

    // 0x140c6a34b: mov r8, qword ptr [rbp - 0x88]
    r8 = v4405;

    // 0x140c6a352: imul rsi, r8
    rsi = v5068;

    // 0x140c6a356: add rcx, rsi
    rcx = t9;

    // 0x140c6a37d: imul rsi, r11
    rsi = v5151;

    // 0x140c6a381: sub rdx, rax
    rdx = t10;

    // 0x140c6a384: add rdx, rsi
    rdx = t11;

    // 0x140c6a387: add rax, rbx
    rax = t12;

    // 0x140c6a38a: mov rbx, r14
    rbx = v4868;

    // 0x140c6a391: add rax, rcx
    rax = v5198;

    // 0x140c6a394: sub rdx, rcx
    rdx = v5190;

    // 0x140c6a3a1: add rcx, rdx
    rcx = t13;

    // 0x140c6a3a8: mov r13, rdi
    r13 = v5026;

    // 0x140c6a3c3: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3704;

    // 0x140c6a3e7: mov r15, r9
    r15 = v5047;

    // 0x140c6a3f5: mov rcx, rsi
    rcx = v5299;

    // 0x140c6a3f8: mov r9, rsi
    r9 = v5299;

    // 0x140c6a40b: imul rsi, r8
    rsi = v5321;

    // 0x140c6a40f: imul rax, r10
    rax = v5278;

    // 0x140c6a453: imul rsi, r11
    rsi = v5390;

    // 0x140c6a45e: add r9, rcx
    r9 = v5408;

    // 0x140c6a461: sub rdx, rcx
    rdx = v5428;

    // 0x140c6a48b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3579;

    // 0x140c6a492: sub rcx, r14
    rcx = v5485;

    // 0x140c6a4ac: sub rsi, rdx
    rsi = v5512;

    // 0x140c6a4bc: add rdx, r14
    rdx = v5244;

    // 0x140c6a4c3: add rdi, rdx
    rdi = v5542;

    // 0x140c6a4d0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3921;

    // 0x140c6a4d4: xor rsi, rdx
    rsi = v5562;

    // 0x140c6a4db: mov rcx, rsi
    rcx = v5573;

    // 0x140c6a4e2: mov r8, rsi
    r8 = v5573;

    // 0x140c6a505: mov r14, qword ptr [rbp - 0x40]
    r14 = v3454;

    // 0x140c6a509: mov rdx, r14
    rdx = v5630;

    // 0x140c6a513: mov rcx, rdx
    rcx = v5641;

    // 0x140c6a51a: mov rsi, rdx
    rsi = v5641;

    // 0x140c6a528: mov r11, r8
    r11 = v5670;

    // 0x140c6a543: mov rdi, r14
    rdi = v5630;

    // 0x140c6a54d: mov rcx, rdi
    rcx = v5712;

    // 0x140c6a554: mov rax, rdi
    rax = v5712;

    // 0x140c6a57f: mov r8, r14
    r8 = v5630;

    // 0x140c6a589: mov rcx, r8
    rcx = v5779;

    // 0x140c6a590: mov rsi, r8
    rsi = v5779;

    // 0x140c6a5ae: mov r8, r14
    r8 = v5630;

    // 0x140c6a5b8: mov rcx, r8
    rcx = v5837;

    // 0x140c6a5bf: mov r9, r8
    r9 = v5837;

    // 0x140c6a5fd: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3359;

    // 0x140c6a61d: sub rsi, rdx
    rsi = v5938;

    // 0x140c6a620: imul rsi, qword ptr [rbp - 0x28]
    rsi = v5940;

    // 0x140c6a63a: mov r9, rcx
    r9 = v5967;

    // 0x140c6a64b: mov r8, r14
    r8 = v5630;

    // 0x140c6a655: mov rcx, r8
    rcx = v5998;

    // 0x140c6a658: mov r11, r8
    r11 = v5998;

    // 0x140c6a670: add rsi, rdx
    rsi = v5948;

    // 0x140c6a687: add rdx, rsi
    rdx = v6045;

    // 0x140c6a694: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4958;

    // 0x140c6a69b: mov rdi, r10
    rdi = v6085;

    // 0x140c6a6a5: mov rcx, rdi
    rcx = v6096;

    // 0x140c6a6ac: mov rax, rdi
    rax = v6096;

    // 0x140c6a6c0: mov r9, r10
    r9 = v6085;

    // 0x140c6a6c3: mov r11, r10
    r11 = v6085;

    // 0x140c6a6cd: mov rcx, r9
    rcx = v6138;

    // 0x140c6a6d4: mov r10, r9
    r10 = v6138;

    // 0x140c6a6fc: mov r14, rcx
    r14 = v6198;

    // 0x140c6a710: mov rdi, r11
    rdi = v6129;

    // 0x140c6a713: mov r10, r11
    r10 = v6129;

    // 0x140c6a71d: mov rcx, rdi
    rcx = v6231;

    // 0x140c6a724: mov r9, rdi
    r9 = v6231;

    // 0x140c6a77b: mov rcx, r10
    rcx = v6348;

    // 0x140c6a782: mov r11, r10
    r11 = v6348;

    // 0x140c6a7b5: mov r8, rbx
    r8 = v5206;

    // 0x140c6a7c9: mov r14, r8
    r14 = v6454;

    // 0x140c6a7da: mov rax, qword ptr [rbp - 0x48]
    rax = v3921;

    // 0x140c6a7de: mov r9, rax
    r9 = v6476;

    // 0x140c6a7e1: xor r9, r8
    r9 = v6474;

    // 0x140c6a7e8: mov rcx, r9
    rcx = v6487;

    // 0x140c6a7ef: mov r10, r9
    r10 = v6487;

    // 0x140c6a7f6: shr r10, cl
    r10 = v6502;

    // 0x140c6a80b: mov rcx, r10
    rcx = v6527;

    // 0x140c6a811: sub rcx, rdi
    rcx = v6547;

    // 0x140c6a824: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2838;

    // 0x140c6a82a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4986;

    // 0x140c6a83a: mov r10, rax
    r10 = v6476;

    // 0x140c6a83d: xor r10, r9
    r10 = v6593;

    // 0x140c6a844: mov rcx, r10
    rcx = v6604;

    // 0x140c6a84b: mov r11, r10
    r11 = v6604;

    // 0x140c6a86e: add rcx, rdx
    rcx = v6075;

    // 0x140c6a871: mov r9, r11
    r9 = v6644;

    // 0x140c6a877: sub r9, rdi
    r9 = v6678;

    // 0x140c6a87a: sub r9, r8
    r9 = v6686;

    // 0x140c6a892: sub r9, rdx
    r9 = v6694;

    // 0x140c6a8a9: add rcx, rdx
    rcx = v6736;

    // 0x140c6a8bd: mov rbx, rsi
    rbx = v6586;

    // 0x140c6a8c0: add rdx, rdi
    rdx = v6754;

    // 0x140c6a8c7: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3540;

    // 0x140c6a8e0: mov rdi, rdx
    rdi = v6795;

    // 0x140c6a8e3: sub rdi, r11
    rdi = t14;

    // 0x140c6a8e6: add rdi, qword ptr [rbp - 0x110]
    rdi = t15;

    // 0x140c6a8ed: imul rdi, qword ptr [rbp - 0x28]
    rdi = v6809;

    // 0x140c6a8f2: sub rdx, rdi
    rdx = t16;

    // 0x140c6a8fe: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5032;

    // 0x140c6a905: mov r9, r8
    r9 = v6846;

    // 0x140c6a917: mov rcx, rdx
    rcx = v6821;

    // 0x140c6a91a: sub rcx, r11
    rcx = t17;

    // 0x140c6a91d: add r9, rcx
    r9 = t18;

    // 0x140c6a920: add r8, rcx
    r8 = t19;

    // 0x140c6a931: imul r10, r11
    r10 = t20;

    // 0x140c6a935: add r10, rdx
    r10 = t21;

    // 0x140c6a938: mov rcx, rdx
    rcx = v6821;

    // 0x140c6a93b: mov r15, qword ptr [rbp - 0x10]
    r15 = v5967;

    // 0x140c6a943: sub r9, rcx
    r9 = v6891;

    // 0x140c6a946: mov r12, qword ptr [rbp - 0x40]
    r12 = v6290;

    // 0x140c6a94e: sub r8, rcx
    r8 = v6899;

    // 0x140c6a951: sub r10, rcx
    r10 = v6917;

    // 0x140c6a954: add rcx, r9
    rcx = v6943;

    // 0x140c6a957: sub r8, r9
    r8 = v6947;

    // 0x140c6a95a: sub r10, r9
    r10 = v6955;

    // 0x140c6a95d: mov r9, r13
    r9 = v6909;

    // 0x140c6a960: add r9, r11
    r9 = v6787;

    // 0x140c6a963: add r9, rdi
    r9 = t22;

    // 0x140c6a966: sub rdx, rcx
    rdx = v6821;

    // 0x140c6a969: add r9, rcx
    r9 = v6997;

    // 0x140c6a96c: mov rax, qword ptr [rbp - 0x60]
    rax = v6454;

    // 0x140c6a974: sub r8, rdx
    r8 = v6971;

    // 0x140c6a977: sub r10, rdx
    r10 = v6979;

    // 0x140c6a97a: add r9, rdx
    r9 = v7013;

    // 0x140c6a97d: mov rsi, r14
    rsi = v6712;

    // 0x140c6a988: sub r10, r8
    r10 = v7035;

    // 0x140c6a98b: add r9, r8
    r9 = v7043;

    // 0x140c6a98e: mov r13, rbx
    r13 = v6766;

    // 0x140c6a995: add r9, r10
    r9 = v7076;

    // 0x140c6a9a9: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3412;

    // 0x140c6a9b1: mov r14, qword ptr [rbp - 0x148]
    r14 = v3408;

    // 0x140c6a9b8: imul rdx, r14
    rdx = t23;

    // 0x140c6a9bc: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3479;

    // 0x140c6a9c3: add rdx, rdi
    rdx = t24;

    // 0x140c6a9c6: mov rcx, rdi
    rcx = v7123;

    // 0x140c6a9cd: mov r11, qword ptr [rbp - 0x158]
    r11 = v3508;

    // 0x140c6a9d4: sub r11, rdi
    r11 = v7139;

    // 0x140c6a9d7: mov r8, r11
    r8 = v7141;

    // 0x140c6a9e2: sub rcx, r9
    rcx = v7133;

    // 0x140c6a9e9: sub r11, r8
    r11 = v7141;

    // 0x140c6a9ec: sub r11, rcx
    r11 = v7169;

    // 0x140c6a9ef: sub rdx, rdi
    rdx = v7125;

    // 0x140c6a9f2: sub rdx, r8
    rdx = v7185;

    // 0x140c6a9f5: mov rax, rbx
    rax = v7113;

    // 0x140c6a9f8: add rax, r14
    rax = v7117;

    // 0x140c6a9fb: add rax, qword ptr [rbp - 0x160]
    rax = t25;

    // 0x140c6aa02: add rax, r9
    rax = v7211;

    // 0x140c6aa09: sub rdx, r11
    rdx = v7193;

    // 0x140c6aa0c: sub rdx, rcx
    rdx = v7231;

    // 0x140c6aa0f: add rax, rcx
    rax = v7219;

    // 0x140c6aa12: add rax, r11
    rax = v7247;

    // 0x140c6aa19: add rax, rdx
    rax = v7255;

    // 0x140c6aa20: mov rax, qword ptr [rbp - 0x48]
    rax = v3921;

    // 0x140c6aa24: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3553;

    // 0x140c6aa2b: sub r9, rax
    r9 = v7288;

    // 0x140c6aa45: or rcx, r13
    rcx = v7313;

    // 0x140c6aa4c: imul rcx, r9
    rcx = v7290;

    // 0x140c6aa50: mov rsi, rcx
    rsi = v7338;

    // 0x140c6aa58: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3678;

    // 0x140c6aa5f: mov rdx, r9
    rdx = v7353;

    // 0x140c6aa62: or rdx, rcx
    rdx = v7346;

    // 0x140c6aa65: mov r11, rdx
    r11 = v7357;

    // 0x140c6aa68: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4269;

    // 0x140c6aa6f: or rcx, qword ptr [rbp - 0x140]
    rcx = v4169;

    // 0x140c6aa7d: add rsi, rax
    rsi = v7342;

    // 0x140c6aa8d: or rcx, qword ptr [rbp - 0x130]
    rcx = v4363;

    // 0x140c6aa9b: mov rax, qword ptr [rbp - 0x120]
    rax = v6397;

    // 0x140c6aab6: mov rdx, rax
    rdx = v7455;

    // 0x140c6aaf7: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x140c6ab03: add rdx, rax
    rdx = v7550;

    // 0x140c6ab0d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5032;

    // 0x140c6ab16: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3566;

    // 0x140c6ab1d: or eax, ecx
    rax = t26;

    // 0x140c6ab1f: lea esi, [rdx + rcx]
    rsi = t27;

    // 0x140c6ab22: mov r9, rdx
    r9 = v7579;

    // 0x140c6ab25: mov rdi, rcx
    rdi = v7583;

    // 0x140c6ab28: mov ecx, esi
    rcx = t27;

    // 0x140c6ab2a: sub esi, eax
    rsi = t28;

    // 0x140c6ab3e: mov r13, qword ptr [rbp - 0x170]
    r13 = v3592;

    // 0x140c6ab45: sub r13, rax
    r13 = t29;

    // 0x140c6ab52: add r13, rax
    r13 = t30;

    // 0x140c6ab55: mov r15, qword ptr [rbp - 0x10]
    r15 = v5967;

    // 0x140c6ab59: or r15, r11
    r15 = v7364;

    // 0x140c6ab60: mov edx, edi
    rdx = t31;

    // 0x140c6ab67: and edx, eax
    rdx = t32;

    // 0x140c6ab69: and ecx, eax
    rcx = t33;

    // 0x140c6ab6b: and esi, eax
    rsi = t34;

    // 0x140c6ab73: mov r8, r9
    r8 = v7596;

    // 0x140c6ab76: mov rax, r9
    rax = v7596;

    // 0x140c6ab7d: mov r12, rdi
    r12 = v7598;

    // 0x140c6ab80: mov r14, rdi
    r14 = v7598;

    // 0x140c6ab83: shr r12, 0x16
    r12 = t35;

    // 0x140c6ab87: mov r9d, r12d
    r9 = t36;

    // 0x140c6ab8a: and r9d, r10d
    r9 = t37;

    // 0x140c6ab8d: lea r11d, [r8 + r12]
    r11 = t38;

    // 0x140c6ab91: or r12d, r8d
    r12 = t39;

    // 0x140c6ab98: seta dil
    rdi = t40;

    // 0x140c6aba0: seta bl
    rbx = t41;

    // 0x140c6aba3: add r11d, edi
    r11 = t42;

    // 0x140c6aba6: mov ecx, r11d
    rcx = t42;

    // 0x140c6aba9: and ecx, r10d
    rcx = t43;

    // 0x140c6abac: sub r11d, r12d
    r11 = t44;

    // 0x140c6abaf: sub r11d, ebx
    r11 = t45;

    // 0x140c6abb2: and r10d, r11d
    r10 = t46;

    // 0x140c6abb5: shl r11, 0x16
    r11 = t47;

    // 0x140c6abb9: or rsi, r11
    rsi = t48;

    // 0x140c6abbc: mov rdx, r14
    rdx = v7708;

    // 0x140c6abbf: shr rdx, 0x2c
    rdx = t49;

    // 0x140c6abc3: mov r11, rax
    r11 = v7697;

    // 0x140c6abcd: or r14d, edx
    r14 = t50;

    // 0x140c6abd5: seta al
    rax = t51;

    // 0x140c6abd8: add r8d, edi
    r8 = t52;

    // 0x140c6abe5: sete r9b
    r9 = t53;

    // 0x140c6abe9: and r9d, edi
    r9 = t54;

    // 0x140c6abec: or r9d, eax
    r9 = t55;

    // 0x140c6abf4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x140c6abf8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6768;

    // 0x140c6abff: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7090;

    // 0x140c6ac0a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7267;

    // 0x140c6ac12: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7382;

    // 0x140c6ac1d: seta al
    rax = t56;

    // 0x140c6ac20: add r12d, ebx
    r12 = t57;

    // 0x140c6ac23: neg r12d
    r12 = t58;

    // 0x140c6ac2f: sete cl
    rcx = t59;

    // 0x140c6ac32: and ecx, ebx
    rcx = t60;

    // 0x140c6ac34: or ecx, eax
    rcx = t61;

    // 0x140c6ac36: add ecx, r14d
    rcx = t62;

    // 0x140c6ac39: add r11d, edx
    r11 = t63;

    // 0x140c6ac3c: add r11d, r9d
    r11 = t64;

    // 0x140c6ac3f: sub r11d, ecx
    r11 = t65;

    // 0x140c6ac4c: and rsi, rax
    rsi = t66;

    // 0x140c6ac4f: shl r11, 0x2c
    r11 = t67;

    // 0x140c6ac53: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7613;

    // 0x140c6ac57: add rcx, r15
    rcx = v8091;

    // 0x140c6ac6b: add rsi, r12
    rsi = t68;

    // 0x140c6ac6e: add rsi, r11
    rsi = t69;

    // 0x140c6ac71: mov r14, qword ptr [rbp - 0x40]
    r14 = v6290;

    // 0x140c6ac79: add r15, rsi
    r15 = v8140;

    // 0x140c6ac7c: sub r13, r15
    r13 = v7643;

    // 0x140c6ac7f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5032;

    // 0x140c6ac86: mov rcx, r10
    rcx = v8160;

    // 0x140c6ac89: mov r9, qword ptr [rbp - 0x100]
    r9 = v3566;

    // 0x140c6ac90: or rcx, r9
    rcx = t70;

    // 0x140c6ac93: lea rax, [r10 + r9]
    rax = t71;

    // 0x140c6ac97: mov rdx, rax
    rdx = v8173;

    // 0x140c6ac9a: sub rax, rcx
    rax = t72;

    // 0x140c6ac9d: mov r11, qword ptr [rbp - 0x60]
    r11 = v6454;

    // 0x140c6aca1: mov rcx, r11
    rcx = v8185;

    // 0x140c6acb2: mov r8, r9
    r8 = v8164;

    // 0x140c6acb5: and r8, rdi
    r8 = t73;

    // 0x140c6acb8: and rdx, rdi
    rdx = t74;

    // 0x140c6acbb: shr r9, 0x24
    r9 = t75;

    // 0x140c6acc6: or ebx, r9d
    rbx = t76;

    // 0x140c6accc: adc r10d, r9d
    r10 = t77;

    // 0x140c6accf: and rax, rdi
    rax = t78;

    // 0x140c6acd5: sbb r10d, ebx
    r10 = t79;

    // 0x140c6acd8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7560;

    // 0x140c6acdf: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2673;

    // 0x140c6acea: add rax, r12
    rax = t80;

    // 0x140c6aced: shl r10, 0x24
    r10 = t81;

    // 0x140c6acf1: add rax, r10
    rax = t82;

    // 0x140c6acf4: sub rax, rcx
    rax = v8306;

    // 0x140c6acf7: sub rax, rsi
    rax = v8314;

    // 0x140c6acfa: add rsi, qword ptr [rbp - 0x38]
    rsi = v8093;

    // 0x140c6acfe: sub r13, rcx
    r13 = v8152;

    // 0x140c6ad01: add rsi, rcx
    rsi = v8330;

    // 0x140c6ad04: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6712;

    // 0x140c6ad0c: sub r13, rax
    r13 = v8338;

    // 0x140c6ad0f: add rsi, rax
    rsi = v8346;

    // 0x140c6ad1f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7084;

    // 0x140c6ad27: add rax, r13
    rax = v8378;

    // 0x140c6ad2a: mov rsi, rdi
    rsi = v8278;

    // 0x140c6ad34: mov rax, qword ptr [rbp - 0x10]
    rax = v5967;

    // 0x140c6ad38: or rax, r14
    rax = v8138;

    // 0x140c6ad3b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7364;

    // 0x140c6ad42: or r8, rdx
    r8 = v8354;

    // 0x140c6ad45: or r8, rcx
    r8 = v8386;

    // 0x140c6ad48: or r8, rax
    r8 = v8415;

    // 0x140c6ad4b: mov rdi, rax
    rdi = v8415;

    // 0x140c6ad52: or r8, r11
    r8 = v8185;

    // 0x140c6ad55: mov r13, r11
    r13 = v8185;

    // 0x140c6ad60: add r8, qword ptr [rbp - 0x178]
    r8 = v3983;

    // 0x140c6ad6e: mov r9, qword ptr [rbp - 0x190]
    r9 = v3328;

    // 0x140c6ad79: or r9, qword ptr [rbp - 0x198]
    r9 = v8492;

    // 0x140c6ad91: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3605;

    // 0x140c6ad98: mov rax, rcx
    rax = v8515;

    // 0x140c6ad9b: imul rax, rsi
    rax = t83;

    // 0x140c6ad9f: or r9, rdi
    r9 = v8506;

    // 0x140c6ada2: imul r9, rcx
    r9 = v8515;

    // 0x140c6ada6: mov r12, rcx
    r12 = v8515;

    // 0x140c6adac: imul rsi, r9
    rsi = t84;

    // 0x140c6adba: imul r9, rdi
    r9 = t85;

    // 0x140c6adbe: add r9, rax
    r9 = t86;

    // 0x140c6adcb: mov r15, qword ptr [rbp - 0x48]
    r15 = v3921;

    // 0x140c6adcf: mov r8, r15
    r8 = v8563;

    // 0x140c6add2: xor r8, rax
    r8 = v8561;

    // 0x140c6add9: mov rcx, r8
    rcx = v8574;

    // 0x140c6ade0: mov r11, r8
    r11 = v8574;

    // 0x140c6adf4: mov r14, r15
    r14 = v8563;

    // 0x140c6adf7: xor r14, rbx
    r14 = v8603;

    // 0x140c6adfe: mov rcx, r14
    rcx = v8614;

    // 0x140c6ae05: mov r10, r14
    r10 = v8614;

    // 0x140c6ae4c: imul rax, r12
    rax = t87;

    // 0x140c6ae50: imul r12, rdi
    r12 = t88;

    // 0x140c6ae54: add rax, rsi
    rax = t89;

    // 0x140c6ae57: add r11, rax
    r11 = v8707;

    // 0x140c6ae5e: sub rsi, r11
    rsi = v8543;

    // 0x140c6ae61: add rsi, r12
    rsi = t90;

    // 0x140c6ae6e: mov r8, r15
    r8 = v8563;

    // 0x140c6ae71: xor r8, rdi
    r8 = v8743;

    // 0x140c6ae78: mov rcx, r8
    rcx = v8754;

    // 0x140c6ae7f: mov rbx, r8
    rbx = v8754;

    // 0x140c6ae9a: mov r8, r15
    r8 = v8563;

    // 0x140c6ae9d: xor r8, rdi
    r8 = v8794;

    // 0x140c6aea4: mov rcx, r8
    rcx = v8805;

    // 0x140c6aea7: mov r14, r8
    r14 = v8805;

    // 0x140c6aeda: add rcx, rax
    rcx = t91;

    // 0x140c6aee2: sub rcx, rsi
    rcx = v8867;

    // 0x140c6aee5: sub rcx, r11
    rcx = v8879;

    // 0x140c6aef2: add rax, rcx
    rax = t92;

    // 0x140c6aef5: add r11, r9
    r11 = v8553;

    // 0x140c6aef8: add r11, rsi
    r11 = v8905;

    // 0x140c6af00: add r11, rax
    r11 = v8913;

    // 0x140c6af03: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x140c6af29: mov rax, qword ptr [rbp - 0xe8]
    rax = v3618;

    // 0x140c6af30: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4958;

    // 0x140c6af37: sub rdx, rax
    rdx = t93;

    // 0x140c6af3a: mov r8, qword ptr [rbp - 0x40]
    r8 = v6290;

    // 0x140c6af42: sub rcx, rax
    rcx = t94;

    // 0x140c6af45: sub rcx, rdx
    rcx = v8979;

    // 0x140c6af52: add rbx, rcx
    rbx = t95;

    // 0x140c6af59: add rbx, rdx
    rbx = v8975;

    // 0x140c6af77: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3359;

    // 0x140c6af7e: mov r9, rdx
    r9 = v9036;

    // 0x140c6af81: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3644;

    // 0x140c6af9a: mov rax, r11
    rax = v9048;

    // 0x140c6af9d: sub rax, rcx
    rax = t96;

    // 0x140c6afa0: add rsi, rax
    rsi = t97;

    // 0x140c6afa3: imul rsi, qword ptr [rbp - 0x28]
    rsi = v9062;

    // 0x140c6afac: sub r11, rsi
    r11 = t98;

    // 0x140c6afaf: mov r14, r11
    r14 = v9085;

    // 0x140c6afb2: sub r14, rcx
    r14 = t99;

    // 0x140c6afb5: add r14, qword ptr [rbp - 0x168]
    r14 = v9095;

    // 0x140c6afbc: mov rax, qword ptr [rbp - 0x10]
    rax = v5967;

    // 0x140c6afd2: imul r10, rcx
    r10 = t100;

    // 0x140c6afd6: add r10, r11
    r10 = t101;

    // 0x140c6afd9: sub r14, rax
    r14 = v9103;

    // 0x140c6afe8: mov rsi, rax
    rsi = v9113;

    // 0x140c6afeb: sub r11, rcx
    r11 = v9085;

    // 0x140c6aff6: sub r14, r8
    r14 = v9135;

    // 0x140c6aff9: sub r14, r11
    r14 = v9185;

    // 0x140c6affc: sub r10, rsi
    r10 = v9127;

    // 0x140c6afff: sub r10, r8
    r10 = v9201;

    // 0x140c6b013: mov rax, rdx
    rax = v9036;

    // 0x140c6b01a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6527;

    // 0x140c6b021: sub rdx, r15
    rdx = v9233;

    // 0x140c6b035: mov rcx, r13
    rcx = v8465;

    // 0x140c6b038: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6644;

    // 0x140c6b03f: sub rdx, r15
    rdx = v9259;

    // 0x140c6b042: sub rdx, r12
    rdx = v9261;

    // 0x140c6b06a: add r11, r13
    r11 = v9293;

    // 0x140c6b06d: imul r11, qword ptr [rbp - 0x28]
    r11 = v9295;

    // 0x140c6b087: sub r13, r8
    r13 = v9307;

    // 0x140c6b09b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6712;

    // 0x140c6b0a3: sub r10, r14
    r10 = v9209;

    // 0x140c6b0a6: sub r10, qword ptr [rbp - 0x10]
    r10 = v9357;

    // 0x140c6b0aa: mov rax, qword ptr [rbp - 0x20]
    rax = v7084;

    // 0x140c6b0ba: sub r13, rdi
    r13 = v9329;

    // 0x140c6b0ce: sub r13, rsi
    r13 = v9394;

    // 0x140c6b0e2: or rax, rcx
    rax = v9351;

    // 0x140c6b0e5: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3618;

    // 0x140c6b0ec: add rcx, rbx
    rcx = v9445;

    // 0x140c6b0f6: add rbx, rcx
    rbx = v9447;

    // 0x140c6b0f9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2673;

    // 0x140c6b104: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v7455;

    // 0x140c6b10e: or rbx, rax
    rbx = v9490;

    // 0x140c6b111: mov rax, qword ptr [rbp - 0x110]
    rax = v3631;

    // 0x140c6b118: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3766;

    // 0x140c6b11f: sub rax, rcx
    rax = v9504;

    // 0x140c6b122: imul rbx, rax
    rbx = v9508;

    // 0x140c6b126: add rbx, rcx
    rbx = v9516;

    // 0x140c6b130: add r9, qword ptr [rbp - 0x108]
    r9 = v3644;

    // 0x140c6b137: add r9, qword ptr [rbp - 0x48]
    r9 = t102;

    // 0x140c6b13b: add r9, qword ptr [rbp - 0x50]
    r9 = v9547;

    // 0x140c6b13f: add r9, qword ptr [rbp - 0x10]
    r9 = v9555;

    // 0x140c6b143: add r9, r14
    r9 = v9563;

    // 0x140c6b146: add r9, r10
    r9 = v9571;

    // 0x140c6b150: add r15, qword ptr [rbp - 0x118]
    r15 = v3527;

    // 0x140c6b157: add r15, r12
    r15 = v9598;

    // 0x140c6b167: add rax, qword ptr [rbp - 0x28]
    rax = v9616;

    // 0x140c6b172: mov rax, qword ptr [rbp - 0xd8]
    rax = v3359;

    // 0x140c6b187: add rax, qword ptr [rbp - 0xe0]
    rax = v3579;

    // 0x140c6b191: add rax, r8
    rax = v9659;

    // 0x140c6b194: add rax, rdi
    rax = v9667;

    // 0x140c6b197: add rax, rsi
    rax = v9675;

    // 0x140c6b19a: add rax, r13
    rax = v9683;

    // 0x140c6b1ae: mov r12, rdx
    r12 = v9475;

    // 0x140c6b1b8: pop rbp
    rbp = v2057;

    // 0x140462d80: mov rsp, r12
    rsp = v9717;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7948;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7961;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7974;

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
    r9 = v8392;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8471;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8925;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9467;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9520;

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
    rdx = v9579;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140462d90: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t103;
    *(uint8_t*)0x7fff001fee4e = t104;
    *(uint8_t*)0x7fff001fee4d = t105;
    *(uint8_t*)0x7fff001fee4c = t106;
    *(uint8_t*)0x7fff001fee4b = t107;
    *(uint8_t*)0x7fff001fee4a = t108;
    *(uint8_t*)0x7fff001fee49 = t109;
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
    *(uint8_t*)0x7fff001fee77 = t110;
    *(uint8_t*)0x7fff001fee76 = t111;
    *(uint8_t*)0x7fff001fee75 = t112;
    *(uint8_t*)0x7fff001fee74 = t113;
    *(uint8_t*)0x7fff001fee73 = t114;
    *(uint8_t*)0x7fff001fee72 = t115;
    *(uint8_t*)0x7fff001fee71 = t116;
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
    *(uint8_t*)0x7fff001fee97 = t117;
    *(uint8_t*)0x7fff001fee96 = t118;
    *(uint8_t*)0x7fff001fee95 = t119;
    *(uint8_t*)0x7fff001fee94 = t120;
    *(uint8_t*)0x7fff001fee93 = t121;
    *(uint8_t*)0x7fff001fee92 = t122;
    *(uint8_t*)0x7fff001fee91 = t123;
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
    *(uint8_t*)0x7fff001feecf = t124;
    *(uint8_t*)0x7fff001feece = t125;
    *(uint8_t*)0x7fff001feecd = t126;
    *(uint8_t*)0x7fff001feecc = t127;
    *(uint8_t*)0x7fff001feecb = t128;
    *(uint8_t*)0x7fff001feeca = t129;
    *(uint8_t*)0x7fff001feec9 = t130;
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
    *(uint8_t*)0x7fff001fee27 = t131;
    *(uint8_t*)0x7fff001fee26 = t132;
    *(uint8_t*)0x7fff001fee25 = t133;
    *(uint8_t*)0x7fff001fee24 = t134;
    *(uint8_t*)0x7fff001fee23 = t135;
    *(uint8_t*)0x7fff001fee22 = t136;
    *(uint8_t*)0x7fff001fee21 = t137;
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
    *(uint8_t*)0x7fff001fef2f = t138;
    *(uint8_t*)0x7fff001fef2e = t139;
    *(uint8_t*)0x7fff001fef2d = t140;
    *(uint8_t*)0x7fff001fef2c = t141;
    *(uint8_t*)0x7fff001fef2b = t142;
    *(uint8_t*)0x7fff001fef2a = t143;
    *(uint8_t*)0x7fff001fef29 = t144;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t145;
    *(uint8_t*)0x7fff001fef3e = t146;
    *(uint8_t*)0x7fff001fef3d = t147;
    *(uint8_t*)0x7fff001fef3c = t148;
    *(uint8_t*)0x7fff001fef3b = t149;
    *(uint8_t*)0x7fff001fef3a = t150;
    *(uint8_t*)0x7fff001fef39 = t151;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t152;
    *(uint8_t*)0x7fff001fef46 = t153;
    *(uint8_t*)0x7fff001fef45 = t154;
    *(uint8_t*)0x7fff001fef44 = t155;
    *(uint8_t*)0x7fff001fef43 = t156;
    *(uint8_t*)0x7fff001fef42 = t157;
    *(uint8_t*)0x7fff001fef41 = t158;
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
    *(uint8_t*)0x7fff001fef67 = t159;
    *(uint8_t*)0x7fff001fef66 = t160;
    *(uint8_t*)0x7fff001fef65 = t161;
    *(uint8_t*)0x7fff001fef64 = t162;
    *(uint8_t*)0x7fff001fef63 = t163;
    *(uint8_t*)0x7fff001fef62 = t164;
    *(uint8_t*)0x7fff001fef61 = t165;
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
    *(uint8_t*)0x7fff001fef97 = t166;
    *(uint8_t*)0x7fff001fef96 = t167;
    *(uint8_t*)0x7fff001fef95 = t168;
    *(uint8_t*)0x7fff001fef94 = t169;
    *(uint8_t*)0x7fff001fef93 = t170;
    *(uint8_t*)0x7fff001fef92 = t171;
    *(uint8_t*)0x7fff001fef91 = t172;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t173;
    *(uint8_t*)0x7fff001fef9e = t174;
    *(uint8_t*)0x7fff001fef9d = t175;
    *(uint8_t*)0x7fff001fef9c = t176;
    *(uint8_t*)0x7fff001fef9b = t177;
    *(uint8_t*)0x7fff001fef9a = t178;
    *(uint8_t*)0x7fff001fef99 = t179;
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
    *(uint8_t*)0x7fff001fefb7 = t180;
    *(uint8_t*)0x7fff001fefb6 = t181;
    *(uint8_t*)0x7fff001fefb5 = t182;
    *(uint8_t*)0x7fff001fefb4 = t183;
    *(uint8_t*)0x7fff001fefb3 = t184;
    *(uint8_t*)0x7fff001fefb2 = t185;
    *(uint8_t*)0x7fff001fefb1 = t186;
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

    // 0x14049c863: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417e38e6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417e38f7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c69ba6: push rbp
    *(uint8_t*)0x7fff001fee37 = t159;
    *(uint8_t*)0x7fff001fee36 = t160;
    *(uint8_t*)0x7fff001fee35 = t161;
    *(uint8_t*)0x7fff001fee34 = t162;
    *(uint8_t*)0x7fff001fee33 = t163;
    *(uint8_t*)0x7fff001fee32 = t164;
    *(uint8_t*)0x7fff001fee31 = t165;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c69be0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcdebc0df305af763;

    // 0x140c69bf6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcdebc0df305af764;

    // 0x140c69bfd: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2838;

    // 0x140c69c0d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfe8b185da96eee5a;

    // 0x140c69c14: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2868;

    // 0x140c69c22: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfe8b185da96eee59;

    // 0x140c69c31: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2904;

    // 0x140c69c62: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x74f5e128fec3c8c;

    // 0x140c69d1e: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3035;

    // 0x140c69d3a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x64e615da764690b0;

    // 0x140c69d41: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3248;

    // 0x140c69d4e: mov dword ptr [rbp - 0xec], ebx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x140c69d63: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x90ce6d342aba67ae;

    // 0x140c69d6a: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3296;

    // 0x140c69d80: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa819391bf64b45f6;

    // 0x140c69d87: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3328;

    // 0x140c69d98: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140c69da1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3359;

    // 0x140c69dab: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2982;

    // 0x140c69db1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3390;

    // 0x140c69dc1: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3412;

    // 0x140c69dd9: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t187;
    *(uint8_t*)0x7fff001fecee = t188;
    *(uint8_t*)0x7fff001feced = t189;
    *(uint8_t*)0x7fff001fecec = t190;
    *(uint8_t*)0x7fff001feceb = t191;
    *(uint8_t*)0x7fff001fecea = t192;
    *(uint8_t*)0x7fff001fece9 = t193;
    *(uint64_t*)0x7fff001fece8 = v3408;

    // 0x140c69dec: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t194;
    *(uint8_t*)0x7fff001fecd6 = t195;
    *(uint8_t*)0x7fff001fecd5 = t196;
    *(uint8_t*)0x7fff001fecd4 = t197;
    *(uint8_t*)0x7fff001fecd3 = t198;
    *(uint8_t*)0x7fff001fecd2 = t199;
    *(uint8_t*)0x7fff001fecd1 = t200;
    *(uint64_t*)0x7fff001fecd0 = v3464;

    // 0x140c69df6: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t201;
    *(uint8_t*)0x7fff001fece6 = t202;
    *(uint8_t*)0x7fff001fece5 = t203;
    *(uint8_t*)0x7fff001fece4 = t204;
    *(uint8_t*)0x7fff001fece3 = t205;
    *(uint8_t*)0x7fff001fece2 = t206;
    *(uint8_t*)0x7fff001fece1 = t207;
    *(uint64_t*)0x7fff001fece0 = v3479;

    // 0x140c69e0b: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t208;
    *(uint8_t*)0x7fff001fecde = t209;
    *(uint8_t*)0x7fff001fecdd = t210;
    *(uint8_t*)0x7fff001fecdc = t211;
    *(uint8_t*)0x7fff001fecdb = t212;
    *(uint8_t*)0x7fff001fecda = t213;
    *(uint8_t*)0x7fff001fecd9 = t214;
    *(uint64_t*)0x7fff001fecd8 = v3508;

    // 0x140c69e16: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xf5;
    *(uint8_t*)0x7fff001fed1e = 0xf8;
    *(uint8_t*)0x7fff001fed1d = 0xe4;
    *(uint8_t*)0x7fff001fed1c = 0x7f;
    *(uint8_t*)0x7fff001fed1b = 0xf2;
    *(uint8_t*)0x7fff001fed1a = 0xdc;
    *(uint8_t*)0x7fff001fed19 = 0xa7;
    *(uint64_t*)0x7fff001fed18 = v3527;

    // 0x140c69e22: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t215;
    *(uint8_t*)0x7fff001fed96 = t216;
    *(uint8_t*)0x7fff001fed95 = t217;
    *(uint8_t*)0x7fff001fed94 = t218;
    *(uint8_t*)0x7fff001fed93 = t219;
    *(uint8_t*)0x7fff001fed92 = t220;
    *(uint8_t*)0x7fff001fed91 = t221;
    *(uint64_t*)0x7fff001fed90 = v3540;

    // 0x140c69e2e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t222;
    *(uint8_t*)0x7fff001fed86 = t223;
    *(uint8_t*)0x7fff001fed85 = t224;
    *(uint8_t*)0x7fff001fed84 = t225;
    *(uint8_t*)0x7fff001fed83 = t226;
    *(uint8_t*)0x7fff001fed82 = t227;
    *(uint8_t*)0x7fff001fed81 = t228;
    *(uint64_t*)0x7fff001fed80 = v3553;

    // 0x140c69e3d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t229;
    *(uint8_t*)0x7fff001fed36 = t230;
    *(uint8_t*)0x7fff001fed35 = t231;
    *(uint8_t*)0x7fff001fed34 = t232;
    *(uint8_t*)0x7fff001fed33 = t233;
    *(uint8_t*)0x7fff001fed32 = t234;
    *(uint8_t*)0x7fff001fed31 = t235;
    *(uint64_t*)0x7fff001fed30 = v3566;

    // 0x140c69e4c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3579;

    // 0x140c69e5b: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t236;
    *(uint8_t*)0x7fff001fecc6 = t237;
    *(uint8_t*)0x7fff001fecc5 = t238;
    *(uint8_t*)0x7fff001fecc4 = t239;
    *(uint8_t*)0x7fff001fecc3 = t240;
    *(uint8_t*)0x7fff001fecc2 = t241;
    *(uint8_t*)0x7fff001fecc1 = t242;
    *(uint64_t*)0x7fff001fecc0 = v3592;

    // 0x140c69e6a: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t243;
    *(uint8_t*)0x7fff001fecae = t244;
    *(uint8_t*)0x7fff001fecad = t245;
    *(uint8_t*)0x7fff001fecac = t246;
    *(uint8_t*)0x7fff001fecab = t247;
    *(uint8_t*)0x7fff001fecaa = t248;
    *(uint8_t*)0x7fff001feca9 = t249;
    *(uint64_t*)0x7fff001feca8 = v3605;

    // 0x140c69e79: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t250;
    *(uint8_t*)0x7fff001fed4e = t251;
    *(uint8_t*)0x7fff001fed4d = t252;
    *(uint8_t*)0x7fff001fed4c = t253;
    *(uint8_t*)0x7fff001fed4b = t254;
    *(uint8_t*)0x7fff001fed4a = t255;
    *(uint8_t*)0x7fff001fed49 = t256;
    *(uint64_t*)0x7fff001fed48 = v3618;

    // 0x140c69e88: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t257;
    *(uint8_t*)0x7fff001fed26 = t258;
    *(uint8_t*)0x7fff001fed25 = t259;
    *(uint8_t*)0x7fff001fed24 = t260;
    *(uint8_t*)0x7fff001fed23 = t261;
    *(uint8_t*)0x7fff001fed22 = t262;
    *(uint8_t*)0x7fff001fed21 = t263;
    *(uint64_t*)0x7fff001fed20 = v3631;

    // 0x140c69e97: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t264;
    *(uint8_t*)0x7fff001fed2e = t265;
    *(uint8_t*)0x7fff001fed2d = t266;
    *(uint8_t*)0x7fff001fed2c = t267;
    *(uint8_t*)0x7fff001fed2b = t268;
    *(uint8_t*)0x7fff001fed2a = t269;
    *(uint8_t*)0x7fff001fed29 = t270;
    *(uint64_t*)0x7fff001fed28 = v3644;

    // 0x140c69eb8: cmp r14, rax
    *(bytes<0>*)<sym> = 0x74f5e128fec3c8b;

    // 0x140c69ebe: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3678;

    // 0x140c69edc: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3704;

    // 0x140c69f10: cmp esi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c69f2c: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c69f78: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x140c69f8f: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0xff;
    *(uint8_t*)0x7fff001fecb6 = 0xff;
    *(uint8_t*)0x7fff001fecb5 = 0x80;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0xff;
    *(uint8_t*)0x7fff001fecb2 = 0xe0;
    *(uint8_t*)0x7fff001fecb1 = 0xf;
    *(uint64_t*)0x7fff001fecb0 = v3954;

    // 0x140c69fa6: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xf0;
    *(uint64_t*)0x7fff001fecb8 = v3983;

    // 0x140c69fbf: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v4020;

    // 0x140c6a03a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4169;

    // 0x140c6a077: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4126;

    // 0x140c6a08a: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4269;

    // 0x140c6a097: mov dword ptr [rbp - 0x98], r11d
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x140c6a0da: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4363;

    // 0x140c6a0e9: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x140c6a102: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3766;

    // 0x140c6a129: mov dword ptr [rcx + rax], esi
    *(uint8_t*)0x7fff001fedbb = 0x6e;
    *(uint8_t*)0x7fff001fedba = 0x15;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint8_t*)0x7fff001fedb8 = 0xc6;
    *(uint32_t*)0x7fff001fedb8 = 0x6e15b6c6;

    // 0x140c6a12f: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3454;

    // 0x140c6a13a: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4405;

    // 0x140c6a15e: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2796;

    // 0x140c6a1a6: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x140c6a225: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3921;

    // 0x140c6a2b2: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6a2b9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x6e;
    *(uint8_t*)0x7fff001fed3a = 0x15;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v4958;

    // 0x140c6a2fb: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x6e;
    *(uint8_t*)0x7fff001fed62 = 0x15;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v5032;

    // 0x140c6a379: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4986;

    // 0x140c6a3af: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5244;

    // 0x140c6a4f0: mov qword ptr [rax + r9], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5554;

    // 0x140c6a52b: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x87;
    *(uint8_t*)0x7fff001fed8e = 0x2b;
    *(uint8_t*)0x7fff001fed8d = 0x55;
    *(uint8_t*)0x7fff001fed8c = 0x7f;
    *(uint8_t*)0x7fff001fed8b = 0xba;
    *(uint8_t*)0x7fff001fed8a = 0x88;
    *(uint8_t*)0x7fff001fed89 = 0x88;
    *(uint64_t*)0x7fff001fed88 = v5670;

    // 0x140c6a60f: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0xd4;

    // 0x140c6a63d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5967;

    // 0x140c6a6ff: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x29;
    *(uint8_t*)0x7fff001fed0e = 0xa6;
    *(uint8_t*)0x7fff001fed0d = 0xc3;
    *(uint8_t*)0x7fff001fed0c = 0x84;
    *(uint8_t*)0x7fff001fed0b = 0xaa;
    *(uint8_t*)0x7fff001fed0a = 0x2f;
    *(uint8_t*)0x7fff001fed09 = 0x3;
    *(uint64_t*)0x7fff001fed08 = v6198;

    // 0x140c6a74a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6290;

    // 0x140c6a767: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140c6a7a3: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xd;
    *(uint8_t*)0x7fff001fed16 = 0x55;
    *(uint8_t*)0x7fff001fed15 = 0x75;
    *(uint8_t*)0x7fff001fed14 = 0xc5;
    *(uint8_t*)0x7fff001fed13 = 0x28;
    *(uint8_t*)0x7fff001fed12 = 0xee;
    *(uint8_t*)0x7fff001fed11 = 0xdf;
    *(uint64_t*)0x7fff001fed10 = v6397;

    // 0x140c6a7cc: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6454;

    // 0x140c6a804: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0xac;
    *(uint8_t*)0x7fff001fed9e = 0xd2;
    *(uint8_t*)0x7fff001fed9d = 0x1b;
    *(uint8_t*)0x7fff001fed9c = 0xc6;
    *(uint8_t*)0x7fff001fed9b = 0xe8;
    *(uint8_t*)0x7fff001fed9a = 0x3;
    *(uint8_t*)0x7fff001fed99 = 0x15;
    *(uint64_t*)0x7fff001fed98 = v6527;

    // 0x140c6a85f: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x87;
    *(uint8_t*)0x7fff001feda6 = 0xbc;
    *(uint8_t*)0x7fff001feda5 = 0xd7;
    *(uint8_t*)0x7fff001feda4 = 0x12;
    *(uint8_t*)0x7fff001feda3 = 0xd9;
    *(uint8_t*)0x7fff001feda2 = 0x12;
    *(uint8_t*)0x7fff001feda1 = 0x64;
    *(uint64_t*)0x7fff001feda0 = v6644;

    // 0x140c6a8c3: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xeb;
    *(uint8_t*)0x7fff001fedce = 0x48;
    *(uint8_t*)0x7fff001fedcd = 0x91;
    *(uint8_t*)0x7fff001fedcc = 0x49;
    *(uint8_t*)0x7fff001fedcb = 0xfd;
    *(uint8_t*)0x7fff001fedca = 0x47;
    *(uint8_t*)0x7fff001fedc9 = 0xf4;
    *(uint64_t*)0x7fff001fedc8 = v6768;

    // 0x140c6a980: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6712;

    // 0x140c6a998: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t271;
    *(uint8_t*)0x7fff001fed96 = t272;
    *(uint8_t*)0x7fff001fed95 = t273;
    *(uint8_t*)0x7fff001fed94 = t274;
    *(uint8_t*)0x7fff001fed93 = t275;
    *(uint8_t*)0x7fff001fed92 = t276;
    *(uint8_t*)0x7fff001fed91 = t277;
    *(uint64_t*)0x7fff001fed90 = v7090;

    // 0x140c6aa1c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t278;
    *(uint8_t*)0x7fff001fedde = t279;
    *(uint8_t*)0x7fff001feddd = t280;
    *(uint8_t*)0x7fff001feddc = t281;
    *(uint8_t*)0x7fff001feddb = t282;
    *(uint8_t*)0x7fff001fedda = t283;
    *(uint8_t*)0x7fff001fedd9 = t284;
    *(uint64_t*)0x7fff001fedd8 = v7267;

    // 0x140c6aa48: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7084;

    // 0x140c6aa80: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t285;
    *(uint8_t*)0x7fff001fed7e = t286;
    *(uint8_t*)0x7fff001fed7d = t287;
    *(uint8_t*)0x7fff001fed7c = t288;
    *(uint8_t*)0x7fff001fed7b = t289;
    *(uint8_t*)0x7fff001fed7a = t290;
    *(uint8_t*)0x7fff001fed79 = t291;
    *(uint64_t*)0x7fff001fed78 = v7382;

    // 0x140c6aab9: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7455;

    // 0x140c6aac3: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7364;

    // 0x140c6aad1: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0xd5;
    *(uint32_t*)0x7fff001fee04 = 0xd5;

    // 0x140c6ab06: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v7560;

    // 0x140c6ab1d: or eax, ecx
    *(bytes<0>*)<sym> = t292;

    // 0x140c6ab1f: lea esi, [rdx + rcx]
    *(bytes<0>*)<sym> = t293;

    // 0x140c6ab2a: sub esi, eax
    *(bytes<0>*)<sym> = t294;

    // 0x140c6ab3a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7613;

    // 0x140c6ab60: mov edx, edi
    *(bytes<0>*)<sym> = t295;

    // 0x140c6ab67: and edx, eax
    *(bytes<0>*)<sym> = t296;

    // 0x140c6ab69: and ecx, eax
    *(bytes<0>*)<sym> = t297;

    // 0x140c6ab6b: and esi, eax
    *(bytes<0>*)<sym> = t298;

    // 0x140c6ab87: mov r9d, r12d
    *(bytes<0>*)<sym> = t299;

    // 0x140c6ab8a: and r9d, r10d
    *(bytes<0>*)<sym> = t300;

    // 0x140c6ab8d: lea r11d, [r8 + r12]
    *(bytes<0>*)<sym> = t301;

    // 0x140c6ab91: or r12d, r8d
    *(bytes<0>*)<sym> = t302;

    // 0x140c6ab96: cmp edx, ecx
    *(bytes<0>*)<sym> = t303;

    // 0x140c6ab9e: cmp esi, ecx
    *(bytes<0>*)<sym> = t304;

    // 0x140c6aba3: add r11d, edi
    *(bytes<0>*)<sym> = t305;

    // 0x140c6aba9: and ecx, r10d
    *(bytes<0>*)<sym> = t306;

    // 0x140c6abac: sub r11d, r12d
    *(bytes<0>*)<sym> = t307;

    // 0x140c6abaf: sub r11d, ebx
    *(bytes<0>*)<sym> = t308;

    // 0x140c6abb2: and r10d, r11d
    *(bytes<0>*)<sym> = t309;

    // 0x140c6abcd: or r14d, edx
    *(bytes<0>*)<sym> = t310;

    // 0x140c6abd2: cmp r9d, ecx
    *(bytes<0>*)<sym> = t311;

    // 0x140c6abd8: add r8d, edi
    *(bytes<0>*)<sym> = t312;

    // 0x140c6abde: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t313;

    // 0x140c6abe9: and r9d, edi
    *(bytes<0>*)<sym> = t314;

    // 0x140c6abec: or r9d, eax
    *(bytes<0>*)<sym> = t315;

    // 0x140c6abf1: cmp r10d, ecx
    *(bytes<0>*)<sym> = t316;

    // 0x140c6abfc: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = 0xeb;
    *(uint8_t*)0x7fff001fee46 = 0x48;
    *(uint8_t*)0x7fff001fee45 = 0x91;
    *(uint8_t*)0x7fff001fee44 = 0x49;
    *(uint8_t*)0x7fff001fee43 = 0xfd;
    *(uint8_t*)0x7fff001fee42 = 0x47;
    *(uint8_t*)0x7fff001fee41 = 0xf4;
    *(uint64_t*)0x7fff001fee40 = v7935;

    // 0x140c6ac06: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t317;
    *(uint8_t*)0x7fff001fee4e = t318;
    *(uint8_t*)0x7fff001fee4d = t319;
    *(uint8_t*)0x7fff001fee4c = t320;
    *(uint8_t*)0x7fff001fee4b = t321;
    *(uint8_t*)0x7fff001fee4a = t322;
    *(uint8_t*)0x7fff001fee49 = t323;
    *(uint64_t*)0x7fff001fee48 = v7948;

    // 0x140c6ac0e: mov qword ptr [rcx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t324;
    *(uint8_t*)0x7fff001fee76 = t325;
    *(uint8_t*)0x7fff001fee75 = t326;
    *(uint8_t*)0x7fff001fee74 = t327;
    *(uint8_t*)0x7fff001fee73 = t328;
    *(uint8_t*)0x7fff001fee72 = t329;
    *(uint8_t*)0x7fff001fee71 = t330;
    *(uint64_t*)0x7fff001fee70 = v7961;

    // 0x140c6ac19: mov qword ptr [rcx + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t331;
    *(uint8_t*)0x7fff001fee96 = t332;
    *(uint8_t*)0x7fff001fee95 = t333;
    *(uint8_t*)0x7fff001fee94 = t334;
    *(uint8_t*)0x7fff001fee93 = t335;
    *(uint8_t*)0x7fff001fee92 = t336;
    *(uint8_t*)0x7fff001fee91 = t337;
    *(uint64_t*)0x7fff001fee90 = v7974;

    // 0x140c6ac20: add r12d, ebx
    *(bytes<0>*)<sym> = t338;

    // 0x140c6ac23: neg r12d
    *(bytes<0>*)<sym> = t339;

    // 0x140c6ac28: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = t340;

    // 0x140c6ac32: and ecx, ebx
    *(bytes<0>*)<sym> = t341;

    // 0x140c6ac34: or ecx, eax
    *(bytes<0>*)<sym> = t342;

    // 0x140c6ac36: add ecx, r14d
    *(bytes<0>*)<sym> = t343;

    // 0x140c6ac39: add r11d, edx
    *(bytes<0>*)<sym> = t310;

    // 0x140c6ac3c: add r11d, r9d
    *(bytes<0>*)<sym> = t344;

    // 0x140c6ac3f: sub r11d, ecx
    *(bytes<0>*)<sym> = t345;

    // 0x140c6ac5a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xc0;
    *(uint8_t*)0x7fff001fedfe = 0x3a;
    *(uint8_t*)0x7fff001fedfd = 0x13;
    *(uint8_t*)0x7fff001fedfc = 0x3;
    *(uint8_t*)0x7fff001fedfb = 0x53;
    *(uint8_t*)0x7fff001fedfa = 0xc3;
    *(uint8_t*)0x7fff001fedf9 = 0x2a;
    *(uint64_t*)0x7fff001fedf8 = v8093;

    // 0x140c6acc6: or ebx, r9d
    *(bytes<0>*)<sym> = t346;

    // 0x140c6acc9: cmp rdx, r8
    *(bytes<0>*)<sym> = t347;

    // 0x140c6accc: adc r10d, r9d
    *(bytes<0>*)<sym> = t348;

    // 0x140c6acd2: cmp rdx, rax
    *(bytes<0>*)<sym> = t349;

    // 0x140c6acd5: sbb r10d, ebx
    *(bytes<0>*)<sym> = t350;

    // 0x140c6ace3: mov qword ptr [rdi + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8276;

    // 0x140c6ad2d: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x1;
    *(uint64_t*)0x7fff001fef28 = v8392;

    // 0x140c6ad4e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8415;

    // 0x140c6ad67: mov qword ptr [rsi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v8471;

    // 0x140c6af07: mov qword ptr [rax + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t351;
    *(uint8_t*)0x7fff001fef3e = t352;
    *(uint8_t*)0x7fff001fef3d = t353;
    *(uint8_t*)0x7fff001fef3c = t354;
    *(uint8_t*)0x7fff001fef3b = t355;
    *(uint8_t*)0x7fff001fef3a = t356;
    *(uint8_t*)0x7fff001fef39 = t357;
    *(uint64_t*)0x7fff001fef38 = v8925;

    // 0x140c6afa8: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t358;
    *(uint8_t*)0x7fff001fedee = t359;
    *(uint8_t*)0x7fff001feded = t360;
    *(uint8_t*)0x7fff001fedec = t361;
    *(uint8_t*)0x7fff001fedeb = t362;
    *(uint8_t*)0x7fff001fedea = t363;
    *(uint8_t*)0x7fff001fede9 = t364;
    *(uint64_t*)0x7fff001fede8 = v9070;

    // 0x140c6afe4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9147;

    // 0x140c6aff2: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9170;

    // 0x140c6b0b6: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9379;

    // 0x140c6b0fd: mov qword ptr [rdx + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t365;
    *(uint8_t*)0x7fff001fef46 = t366;
    *(uint8_t*)0x7fff001fef45 = t367;
    *(uint8_t*)0x7fff001fef44 = t368;
    *(uint8_t*)0x7fff001fef43 = t369;
    *(uint8_t*)0x7fff001fef42 = t370;
    *(uint8_t*)0x7fff001fef41 = t371;
    *(uint64_t*)0x7fff001fef40 = v9467;

    // 0x140c6b129: mov qword ptr [rdx + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t372;
    *(uint8_t*)0x7fff001fef66 = t373;
    *(uint8_t*)0x7fff001fef65 = t374;
    *(uint8_t*)0x7fff001fef64 = t375;
    *(uint8_t*)0x7fff001fef63 = t376;
    *(uint8_t*)0x7fff001fef62 = t377;
    *(uint8_t*)0x7fff001fef61 = t378;
    *(uint64_t*)0x7fff001fef60 = v9520;

    // 0x140c6b149: mov qword ptr [rdx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t379;
    *(uint8_t*)0x7fff001fefb6 = t380;
    *(uint8_t*)0x7fff001fefb5 = t381;
    *(uint8_t*)0x7fff001fefb4 = t382;
    *(uint8_t*)0x7fff001fefb3 = t383;
    *(uint8_t*)0x7fff001fefb2 = t384;
    *(uint8_t*)0x7fff001fefb1 = t385;
    *(uint64_t*)0x7fff001fefb0 = v9579;

    // 0x140c6b16b: mov qword ptr [rdx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x37;
    *(uint8_t*)0x7fff001fefde = 0x1c;
    *(uint8_t*)0x7fff001fefdd = 0x7e;
    *(uint8_t*)0x7fff001fefdc = 0xb3;
    *(uint8_t*)0x7fff001fefdb = 0xac;
    *(uint8_t*)0x7fff001fefda = 0xc2;
    *(uint8_t*)0x7fff001fefd9 = 0xba;
    *(uint64_t*)0x7fff001fefd8 = v9624;

    // 0x140462d83: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x2d;
    *(uint64_t*)0x7fff001fee38 = 0x140462d88;

    // 0x140462d90: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x2d;
    *(uint64_t*)0x7fff001feff8 = 0x140462d94;

    // 0x143c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff04c = 0x34;
```
