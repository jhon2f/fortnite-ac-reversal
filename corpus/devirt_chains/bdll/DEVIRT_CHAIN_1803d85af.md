# Devirtualized pseudocode — chain bdll_1803d85af

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d85af` |
| seed | `0x489bc617e0749357` |
| insns_emulated | `1806` |
| expected_insns | `1745` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803cb004` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1582 |
| raw mem_writes | 1995 |
| stmts after lifting | 3577 |
| constant-only writes before fold | 2389 |
| constant-only writes after fold  | 2389 |
| byte-stores coalesced | 211 |
| stmts killed by DCE | 1478 |
| CSE duplicate RHS avoided | 30 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff100
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3044 - v3599)
    t2 = (v3614 + v3606)
    t3 = (v5210 ^ v5206)
    t4 = (v5212 * v5206)
    t5 = (v5223 >> 0x3c)
    t6 = (v5232 >> 0x20)
    t7 = (v5234 >> (zext<64>(extract<7:0>(v5225)) & 0x3f))
    t8 = (v5241 ^ v5219)
    t9 = (v5257 ^ v5255)
   t10 = (v5259 * v5255)
   t11 = (v5270 >> 0x3c)
   t12 = (v5279 >> 0x20)
   t13 = (v5281 >> (zext<64>(extract<7:0>(v5272)) & 0x3f))
   t14 = (v5248 * v5206)
   t15 = (v5288 ^ v5266)
   t16 = (v5299 * v5255)
   t17 = (v5295 ^ v5306)
   t18 = (v5319 ^ v5317)
   t19 = (v5321 * v5317)
   t20 = (v5332 >> 0x3c)
   t21 = (v5341 >> 0x20)
   t22 = (v5343 >> (zext<64>(extract<7:0>(v5334)) & 0x3f))
   t23 = (v5357 ^ v5310)
   t24 = (v5350 ^ v5328)
   t25 = (v5366 * v5317)
   t26 = (v5373 ^ v5306)
   t27 = (v5384 ^ v5377)
   t28 = (v5386 | v5359)
   t29 = (v5402 ^ v5400)
   t30 = (v5406 * v5400)
   t31 = (v5417 >> 0x3c)
   t32 = (v5426 >> 0x20)
   t33 = (v5428 >> (zext<64>(extract<7:0>(v5419)) & 0x3f))
   t34 = (v5435 ^ v5413)
   t35 = (v5442 * v5400)
   t36 = (v5449 ^ v5306)
   t37 = (v5460 ^ v5453)
   t38 = (v5462 | v5393)
   t39 = concat(0x0, ((v5542 == 1) ? 0x1 : 0x0))
   t40 = (v5548 ^ v5546)
   t41 = (v5550 * v5546)
   t42 = (v5561 >> 0x3c)
   t43 = (v5570 >> 0x20)
   t44 = (v5572 >> (zext<64>(extract<7:0>(v5563)) & 0x3f))
   t45 = (v5579 ^ v5557)
   t46 = (v5604 * v5546)
   t47 = (v5611 ^ v5306)
   t48 = (v5693 + v5643)
   t49 = (v6200 >> 0x29)
   t50 = zext<?>(v6211)
   t51 = zext<?>(v6214)
   t52 = zext<?>(v6222)
   t53 = zext<?>(v6225)
   t54 = zext<?>(v6233)
   t55 = (v6234 << 0x29)
   t56 = (v6198 & v6249)
   t57 = (v6251 | v6242)
   t58 = (v6488 ^ v3070)
   t59 = (v6514 - v6507)
   t60 = (v6553 + v6507)
   t61 = (v6446 - v6707)
   t62 = (v6711 + v6700)
   t63 = (v6516 - v6553)
   t64 = (v6795 - v6793)
   t65 = (v6797 - v6786)
   t66 = (v6815 + v6813)
   t67 = (v6838 - v6825)
   t68 = (v6854 + v6846)
   t69 = (v6817 - v6825)
   t70 = (v6872 + v6825)
   t71 = (v6910 + v6902)
   t72 = (v6943 * v6945)
   t73 = (v7182 + v5615)
   t74 = (v7184 + v7216)
   t75 = zext<?>(v8052)
   t76 = zext<?>(v8383)
   t77 = zext<?>(v8444)
   t78 = zext<?>(v8505)
   t79 = zext<?>(v8536)
   t80 = zext<?>(v8657)
   t81 = (v11029 * v10933)
   t82 = (v11064 - v11056)
   t83 = (v11035 - v11078)
   t84 = (v11031 - v11056)
   t85 = (v11153 * v11155)
   t86 = (v11155 - v11146)
   t87 = (v11161 + v11169)
   t88 = (v11146 + v11179)
   t89 = (v11171 - v11179)
   t90 = (v11199 - v11183)
   t91 = (v11157 - v11183)
   t92 = (v11243 + v11169)
   t93 = (v11275 + v11267)
   t94 = concat(extract<63:8>(v11511), 0x1)
   t95 = extract<63:56>(v2059)
   t96 = extract<55:48>(v2059)
   t97 = extract<47:40>(v2059)
   t98 = extract<39:32>(v2059)
   t99 = extract<31:24>(v2059)
  t100 = extract<23:16>(v2059)
  t101 = extract<15:8>(v2059)
  t102 = extract<63:56>(v2050)
  t103 = extract<55:48>(v2050)
  t104 = extract<47:40>(v2050)
  t105 = extract<39:32>(v2050)
  t106 = extract<31:24>(v2050)
  t107 = extract<23:16>(v2050)
  t108 = extract<15:8>(v2050)
  t109 = extract<63:56>(v2056)
  t110 = extract<55:48>(v2056)
  t111 = extract<47:40>(v2056)
  t112 = extract<39:32>(v2056)
  t113 = extract<31:24>(v2056)
  t114 = extract<23:16>(v2056)
  t115 = extract<15:8>(v2056)
  t116 = extract<63:56>(v2048)
  t117 = extract<55:48>(v2048)
  t118 = extract<47:40>(v2048)
  t119 = extract<39:32>(v2048)
  t120 = extract<31:24>(v2048)
  t121 = extract<23:16>(v2048)
  t122 = extract<15:8>(v2048)
  t123 = extract<63:56>(v2049)
  t124 = extract<55:48>(v2049)
  t125 = extract<47:40>(v2049)
  t126 = extract<39:32>(v2049)
  t127 = extract<31:24>(v2049)
  t128 = extract<23:16>(v2049)
  t129 = extract<15:8>(v2049)
  t130 = extract<63:56>(v2055)
  t131 = extract<55:48>(v2055)
  t132 = extract<47:40>(v2055)
  t133 = extract<39:32>(v2055)
  t134 = extract<31:24>(v2055)
  t135 = extract<23:16>(v2055)
  t136 = extract<15:8>(v2055)
  t137 = extract<63:56>(v2054)
  t138 = extract<55:48>(v2054)
  t139 = extract<47:40>(v2054)
  t140 = extract<39:32>(v2054)
  t141 = extract<31:24>(v2054)
  t142 = extract<23:16>(v2054)
  t143 = extract<15:8>(v2054)
  t144 = extract<63:56>(v2051)
  t145 = extract<55:48>(v2051)
  t146 = extract<47:40>(v2051)
  t147 = extract<39:32>(v2051)
  t148 = extract<31:24>(v2051)
  t149 = extract<23:16>(v2051)
  t150 = extract<15:8>(v2051)
  t151 = extract<63:56>(v2247)
  t152 = extract<55:48>(v2247)
  t153 = extract<47:40>(v2247)
  t154 = extract<39:32>(v2247)
  t155 = extract<31:24>(v2247)
  t156 = extract<23:16>(v2247)
  t157 = extract<15:8>(v2247)
  t158 = extract<63:56>(v2058)
  t159 = extract<55:48>(v2058)
  t160 = extract<47:40>(v2058)
  t161 = extract<39:32>(v2058)
  t162 = extract<31:24>(v2058)
  t163 = extract<23:16>(v2058)
  t164 = extract<15:8>(v2058)
  t165 = extract<63:56>(v2053)
  t166 = extract<55:48>(v2053)
  t167 = extract<47:40>(v2053)
  t168 = extract<39:32>(v2053)
  t169 = extract<31:24>(v2053)
  t170 = extract<23:16>(v2053)
  t171 = extract<15:8>(v2053)
  t172 = extract<63:56>(v2057)
  t173 = extract<55:48>(v2057)
  t174 = extract<47:40>(v2057)
  t175 = extract<39:32>(v2057)
  t176 = extract<31:24>(v2057)
  t177 = extract<23:16>(v2057)
  t178 = extract<15:8>(v2057)
  t179 = extract<63:56>(v2805)
  t180 = extract<55:48>(v2805)
  t181 = extract<47:40>(v2805)
  t182 = extract<39:32>(v2805)
  t183 = extract<31:24>(v2805)
  t184 = extract<23:16>(v2805)
  t185 = extract<15:8>(v2805)
  t186 = extract<63:56>(v2937)
  t187 = extract<55:48>(v2937)
  t188 = extract<47:40>(v2937)
  t189 = extract<39:32>(v2937)
  t190 = extract<31:24>(v2937)
  t191 = extract<23:16>(v2937)
  t192 = extract<15:8>(v2937)
  t193 = extract<63:56>(v3003)
  t194 = extract<55:48>(v3003)
  t195 = extract<47:40>(v3003)
  t196 = extract<39:32>(v3003)
  t197 = extract<31:24>(v3003)
  t198 = extract<23:16>(v3003)
  t199 = extract<15:8>(v3003)
  t200 = extract<63:56>(v3016)
  t201 = extract<55:48>(v3016)
  t202 = extract<47:40>(v3016)
  t203 = extract<39:32>(v3016)
  t204 = extract<31:24>(v3016)
  t205 = extract<23:16>(v3016)
  t206 = extract<15:8>(v3016)
  t207 = extract<63:56>(v3031)
  t208 = extract<55:48>(v3031)
  t209 = extract<47:40>(v3031)
  t210 = extract<39:32>(v3031)
  t211 = extract<31:24>(v3031)
  t212 = extract<23:16>(v3031)
  t213 = extract<15:8>(v3031)
  t214 = extract<63:56>(v3044)
  t215 = extract<55:48>(v3044)
  t216 = extract<47:40>(v3044)
  t217 = extract<39:32>(v3044)
  t218 = extract<31:24>(v3044)
  t219 = extract<23:16>(v3044)
  t220 = extract<15:8>(v3044)
  t221 = extract<63:56>(v3070)
  t222 = extract<55:48>(v3070)
  t223 = extract<47:40>(v3070)
  t224 = extract<39:32>(v3070)
  t225 = extract<31:24>(v3070)
  t226 = extract<23:16>(v3070)
  t227 = extract<15:8>(v3070)
  t228 = extract<63:56>(v3083)
  t229 = extract<55:48>(v3083)
  t230 = extract<47:40>(v3083)
  t231 = extract<39:32>(v3083)
  t232 = extract<31:24>(v3083)
  t233 = extract<23:16>(v3083)
  t234 = extract<15:8>(v3083)
  t235 = extract<63:56>(v3029)
  t236 = extract<55:48>(v3029)
  t237 = extract<47:40>(v3029)
  t238 = extract<39:32>(v3029)
  t239 = extract<31:24>(v3029)
  t240 = extract<23:16>(v3029)
  t241 = extract<15:8>(v3029)
  t242 = extract<63:56>(v3463)
  t243 = extract<55:48>(v3463)
  t244 = extract<47:40>(v3463)
  t245 = extract<39:32>(v3463)
  t246 = extract<31:24>(v3463)
  t247 = extract<23:16>(v3463)
  t248 = extract<15:8>(v3463)
  t249 = extract<63:56>(v5615)
  t250 = extract<55:48>(v5615)
  t251 = extract<47:40>(v5615)
  t252 = extract<39:32>(v5615)
  t253 = extract<31:24>(v5615)
  t254 = extract<23:16>(v5615)
  t255 = extract<15:8>(v5615)
  t256 = extract<31:0>(v6209)
  t257 = (v6211 << 0x10)
  t258 = extract<31:0>((v6215 + v6202))
  t259 = (v6214 & extract<31:0>(v6202))
  t260 = (v6222 - v6225)
  t261 = extract<63:56>(v6763)
  t262 = extract<55:48>(v6763)
  t263 = extract<47:40>(v6763)
  t264 = extract<39:32>(v6763)
  t265 = extract<31:24>(v6763)
  t266 = extract<23:16>(v6763)
  t267 = extract<15:8>(v6763)
  t268 = extract<63:56>(v6924)
  t269 = extract<55:48>(v6924)
  t270 = extract<47:40>(v6924)
  t271 = extract<39:32>(v6924)
  t272 = extract<31:24>(v6924)
  t273 = extract<23:16>(v6924)
  t274 = extract<15:8>(v6924)
  t275 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v7704, v7705, v7706, v7707, v7708, v7709, v7710, v7711)
  t276 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t277 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t278 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v6933, v6934, v6935, v6936, v6937, v6938, v6939, v6940)
  t279 = concat(v6772, v6773, v6774, v6775, v6776, v6777, v6778, v6779, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t280 = concat(v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t281 = extract<63:56>(v7962)
  t282 = extract<55:48>(v7962)
  t283 = extract<47:40>(v7962)
  t284 = extract<39:32>(v7962)
  t285 = extract<31:24>(v7962)
  t286 = extract<23:16>(v7962)
  t287 = extract<15:8>(v7962)
  t288 = extract<63:56>(v10912)
  t289 = extract<55:48>(v10912)
  t290 = extract<47:40>(v10912)
  t291 = extract<39:32>(v10912)
  t292 = extract<31:24>(v10912)
  t293 = extract<23:16>(v10912)
  t294 = extract<15:8>(v10912)
  t295 = extract<63:56>(v10935)
  t296 = extract<55:48>(v10935)
  t297 = extract<47:40>(v10935)
  t298 = extract<39:32>(v10935)
  t299 = extract<31:24>(v10935)
  t300 = extract<23:16>(v10935)
  t301 = extract<15:8>(v10935)
  t302 = extract<63:56>(v10948)
  t303 = extract<55:48>(v10948)
  t304 = extract<47:40>(v10948)
  t305 = extract<39:32>(v10948)
  t306 = extract<31:24>(v10948)
  t307 = extract<23:16>(v10948)
  t308 = extract<15:8>(v10948)
  t309 = extract<63:56>(v11511)
  t310 = extract<55:48>(v11511)
  t311 = extract<47:40>(v11511)
  t312 = extract<39:32>(v11511)
  t313 = extract<31:24>(v11511)
  t314 = extract<23:16>(v11511)
  t315 = extract<15:8>(v11511)
  t316 = extract<63:56>(v11136)
  t317 = extract<55:48>(v11136)
  t318 = extract<47:40>(v11136)
  t319 = extract<39:32>(v11136)
  t320 = extract<31:24>(v11136)
  t321 = extract<23:16>(v11136)
  t322 = extract<15:8>(v11136)
  t323 = extract<63:56>(v11291)
  t324 = extract<55:48>(v11291)
  t325 = extract<47:40>(v11291)
  t326 = extract<39:32>(v11291)
  t327 = extract<31:24>(v11291)
  t328 = extract<23:16>(v11291)
  t329 = extract<15:8>(v11291)
  t330 = extract<63:56>(v11403)
  t331 = extract<55:48>(v11403)
  t332 = extract<47:40>(v11403)
  t333 = extract<39:32>(v11403)
  t334 = extract<31:24>(v11403)
  t335 = extract<23:16>(v11403)
  t336 = extract<15:8>(v11403)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18172d16f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181079fe4: mov rbp, rsp
    rbp = v2770;

    // 0x181079fee: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181079ff6: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181079fff: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x18107a007: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x18107a02e: mov r9, rdx
    r9 = v2848;

    // 0x18107a062: mov rdx, r13
    rdx = v2905;

    // 0x18107a068: mov rdi, rdx
    rdi = v2909;

    // 0x18107a07b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18107a08a: imul r8, rcx
    r8 = v2929;

    // 0x18107a09b: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18107a0a4: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18107a0ad: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18107a0bc: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x18107a0c4: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18107a0d3: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2247;

    // 0x18107a0f1: mov r15, qword ptr [r12 + 0x120]
    r15 = v2058;

    // 0x18107a100: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x18107a10f: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x18107a139: mov rdi, rdx
    rdi = v2909;

    // 0x18107a14c: imul r8, rcx
    r8 = v3143;

    // 0x18107a171: mov rdi, rdx
    rdi = v2909;

    // 0x18107a184: imul r8, rcx
    r8 = v3205;

    // 0x18107a1a9: mov rdi, rdx
    rdi = v2909;

    // 0x18107a1bc: imul r8, rcx
    r8 = v3267;

    // 0x18107a1e1: mov rdi, rdx
    rdi = v2909;

    // 0x18107a1f4: imul r8, rcx
    r8 = v3329;

    // 0x18107a219: mov rsi, rdx
    rsi = v2909;

    // 0x18107a22c: imul r8, rcx
    r8 = v3391;

    // 0x18107a272: mov rax, qword ptr [rbp - 0x10]
    rax = v2805;

    // 0x18107a27a: mov r8, rdx
    r8 = v2909;

    // 0x18107a28d: mov r8, rdi
    r8 = v3488;

    // 0x18107a2a4: sub r9, r8
    r9 = v3511;

    // 0x18107a2b4: sub rdi, r8
    rdi = v3488;

    // 0x18107a2ba: add rsi, r8
    rsi = v3545;

    // 0x18107a2bd: mov rax, qword ptr [rbp - 0x18]
    rax = v2880;

    // 0x18107a2c5: sub rdi, r11
    rdi = v3537;

    // 0x18107a2c8: add rsi, r11
    rsi = v3553;

    // 0x18107a2cb: mov r15, qword ptr [rbp - 8]
    r15 = v2848;

    // 0x18107a2d3: add rsi, rdi
    rsi = v3575;

    // 0x18107a2e3: sub rbx, rdi
    rbx = t1;

    // 0x18107a2f0: add r9, rbx
    r9 = t2;

    // 0x18107a304: mov rbx, rax
    rbx = v3561;

    // 0x18107a307: add r8, r9
    r8 = v3634;

    // 0x18107a325: mov rdi, rdx
    rdi = v2909;

    // 0x18107a33f: add rsi, r8
    rsi = v3694;

    // 0x18107a364: mov rdi, rdx
    rdi = v2909;

    // 0x18107a37e: add rsi, r8
    rsi = v3758;

    // 0x18107a3a0: mov rdi, rdx
    rdi = v2909;

    // 0x18107a3ba: add rsi, r8
    rsi = v3822;

    // 0x18107a3df: mov rdi, rdx
    rdi = v2909;

    // 0x18107a3f9: add rsi, r8
    rsi = v3886;

    // 0x18107a41e: mov rdi, rdx
    rdi = v2909;

    // 0x18107a438: add rsi, r8
    rsi = v3950;

    // 0x18107a45d: mov rdi, rdx
    rdi = v2909;

    // 0x18107a47b: add rsi, r8
    rsi = v4014;

    // 0x18107a499: mov r8, rdx
    r8 = v2909;

    // 0x18107a4ac: mov r8, rdi
    r8 = v4066;

    // 0x18107a4c3: sub r9, r8
    r9 = v4089;

    // 0x18107a4d3: sub rdi, r8
    rdi = v4066;

    // 0x18107a4d9: add rsi, r8
    rsi = v4123;

    // 0x18107a4e0: sub rdi, r11
    rdi = v4115;

    // 0x18107a4e3: add rsi, r11
    rsi = v4131;

    // 0x18107a4ea: add rsi, rdi
    rsi = v4151;

    // 0x18107a535: mov r9, qword ptr [rbp - 0x80]
    r9 = v2990;

    // 0x18107a54c: imul r8, rcx
    r8 = v4201;

    // 0x18107a550: imul rdi, rcx
    rdi = v4257;

    // 0x18107a56b: mov r11, rax
    r11 = v4043;

    // 0x18107a56e: xor r11, rdi
    r11 = v4300;

    // 0x18107a575: mov rcx, r11
    rcx = v4311;

    // 0x18107a57c: mov r9, r11
    r9 = v4311;

    // 0x18107a590: mov r14, rax
    r14 = v4043;

    // 0x18107a593: mov r10, rax
    r10 = v4043;

    // 0x18107a596: xor r14, rbx
    r14 = v4340;

    // 0x18107a59d: mov rcx, r14
    rcx = v4353;

    // 0x18107a5a4: mov rax, r14
    rax = v4353;

    // 0x18107a5ab: shr rax, cl
    rax = v4368;

    // 0x18107a5d6: mov r11, r10
    r11 = v4344;

    // 0x18107a5d9: xor r11, r9
    r11 = v4421;

    // 0x18107a5e0: mov rcx, r11
    rcx = v4432;

    // 0x18107a5e7: mov rbx, r11
    rbx = v4432;

    // 0x18107a612: mov rbx, r10
    rbx = v4344;

    // 0x18107a61c: xor rbx, r11
    rbx = v4488;

    // 0x18107a623: mov rcx, rbx
    rcx = v4510;

    // 0x18107a62a: mov r14, rbx
    r14 = v4510;

    // 0x18107a663: mov r15, r11
    r15 = v4587;

    // 0x18107a67f: mov r11, r10
    r11 = v4344;

    // 0x18107a682: xor r11, r9
    r11 = v4624;

    // 0x18107a689: mov rcx, r11
    rcx = v4635;

    // 0x18107a690: mov r14, r11
    r14 = v4635;

    // 0x18107a6df: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3096;

    // 0x18107a6e6: mov rax, rsi
    rax = v4740;

    // 0x18107a6e9: xor rax, rdi
    rax = v4738;

    // 0x18107a6f0: mov rcx, rax
    rcx = v4751;

    // 0x18107a6f7: mov rdx, rax
    rdx = v4751;

    // 0x18107a70e: mov r9, rsi
    r9 = v4740;

    // 0x18107a711: mov r13, rsi
    r13 = v4740;

    // 0x18107a714: xor r9, r8
    r9 = v4787;

    // 0x18107a71b: mov rcx, r9
    rcx = v4800;

    // 0x18107a722: mov rax, r9
    rax = v4800;

    // 0x18107a744: mov r8, rsi
    r8 = v4740;

    // 0x18107a747: xor r8, rdi
    r8 = v4851;

    // 0x18107a74e: mov rcx, r8
    rcx = v4862;

    // 0x18107a755: mov r9, r8
    r9 = v4862;

    // 0x18107a783: mov r14, qword ptr [rbp - 0x38]
    r14 = v2820;

    // 0x18107a79b: sub rbx, r15
    rbx = v4949;

    // 0x18107a7b9: mov r9, r13
    r9 = v4791;

    // 0x18107a7bc: xor r9, r8
    r9 = v4980;

    // 0x18107a7c3: mov rcx, r9
    rcx = v4991;

    // 0x18107a7ca: mov r11, r9
    r11 = v4991;

    // 0x18107a7f3: mov rsi, rdx
    rsi = v5062;

    // 0x18107a800: mov r8, r13
    r8 = v4791;

    // 0x18107a803: xor r8, rdx
    r8 = v5066;

    // 0x18107a80a: mov rcx, r8
    rcx = v5077;

    // 0x18107a811: mov r9, r8
    r9 = v5077;

    // 0x18107a821: mov r11, rsi
    r11 = v5108;

    // 0x18107a83c: mov rax, qword ptr [rbp - 0x30]
    rax = v2792;

    // 0x18107a840: add rax, r15
    rax = v5157;

    // 0x18107a84a: add r15, rbx
    r15 = v4967;

    // 0x18107a84d: mov rax, r9
    rax = v5139;

    // 0x18107a850: sub rax, r15
    rax = v5186;

    // 0x18107a86a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3016;

    // 0x18107a871: mov rax, rsi
    rax = v5208;

    // 0x18107a874: xor rax, r8
    rax = t3;

    // 0x18107a877: imul rax, r8
    rax = t4;

    // 0x18107a87b: mov rcx, rax
    rcx = v5219;

    // 0x18107a87e: shr rcx, 0x3c
    rcx = t5;

    // 0x18107a882: mov rdx, rax
    rdx = v5219;

    // 0x18107a885: shr rdx, 0x20
    rdx = t6;

    // 0x18107a889: shr rdx, cl
    rdx = t7;

    // 0x18107a88c: xor rdx, rax
    rdx = t8;

    // 0x18107a899: mov r10, rsi
    r10 = v5208;

    // 0x18107a89c: xor r10, r9
    r10 = t9;

    // 0x18107a89f: imul r10, r9
    r10 = t10;

    // 0x18107a8a3: mov rcx, r10
    rcx = v5266;

    // 0x18107a8a6: shr rcx, 0x3c
    rcx = t11;

    // 0x18107a8aa: mov rax, r10
    rax = v5266;

    // 0x18107a8ad: shr rax, 0x20
    rax = t12;

    // 0x18107a8b1: shr rax, cl
    rax = t13;

    // 0x18107a8b4: imul rdx, r8
    rdx = t14;

    // 0x18107a8b8: xor rax, r10
    rax = t15;

    // 0x18107a8bb: imul rax, r9
    rax = t16;

    // 0x18107a8bf: xor rdx, rax
    rdx = t17;

    // 0x18107a8cc: mov r9, rsi
    r9 = v5208;

    // 0x18107a8cf: xor r9, r8
    r9 = t18;

    // 0x18107a8d2: imul r9, r8
    r9 = t19;

    // 0x18107a8d6: mov rcx, r9
    rcx = v5328;

    // 0x18107a8d9: shr rcx, 0x3c
    rcx = t20;

    // 0x18107a8dd: mov r10, r9
    r10 = v5328;

    // 0x18107a8e0: shr r10, 0x20
    r10 = t21;

    // 0x18107a8e4: shr r10, cl
    r10 = t22;

    // 0x18107a8f1: xor rcx, rdx
    rcx = t23;

    // 0x18107a8f4: xor r10, r9
    r10 = t24;

    // 0x18107a8f7: imul r10, r8
    r10 = t25;

    // 0x18107a8fb: xor r10, rax
    r10 = t26;

    // 0x18107a908: xor rdx, r10
    rdx = t27;

    // 0x18107a90b: or rdx, rcx
    rdx = t28;

    // 0x18107a918: mov r9, rsi
    r9 = v5208;

    // 0x18107a91b: mov rdi, rsi
    rdi = v5208;

    // 0x18107a91e: xor r9, r8
    r9 = t29;

    // 0x18107a921: imul r9, r8
    r9 = t30;

    // 0x18107a925: mov rcx, r9
    rcx = v5413;

    // 0x18107a928: shr rcx, 0x3c
    rcx = t31;

    // 0x18107a92c: mov r10, r9
    r10 = v5413;

    // 0x18107a92f: shr r10, 0x20
    r10 = t32;

    // 0x18107a933: shr r10, cl
    r10 = t33;

    // 0x18107a936: xor r10, r9
    r10 = t34;

    // 0x18107a939: imul r10, r8
    r10 = t35;

    // 0x18107a93d: xor r10, rax
    r10 = t36;

    // 0x18107a94a: xor rcx, r10
    rcx = t37;

    // 0x18107a955: mov r9, qword ptr [rbp - 0x18]
    r9 = v2880;

    // 0x18107a95f: add r15, r12
    r15 = v5469;

    // 0x18107a96c: sub r11, r15
    r11 = v5503;

    // 0x18107a97d: or rcx, rdx
    rcx = t38;

    // 0x18107a980: sete sil
    rsi = t39;

    // 0x18107a98e: mov r8, rdi
    r8 = v5404;

    // 0x18107a991: xor r8, rdx
    r8 = t40;

    // 0x18107a994: imul r8, rdx
    r8 = t41;

    // 0x18107a998: mov rcx, r8
    rcx = v5557;

    // 0x18107a99b: shr rcx, 0x3c
    rcx = t42;

    // 0x18107a99f: mov rdi, r8
    rdi = v5557;

    // 0x18107a9a2: shr rdi, 0x20
    rdi = t43;

    // 0x18107a9a6: shr rdi, cl
    rdi = t44;

    // 0x18107a9b3: xor rdi, r8
    rdi = t45;

    // 0x18107a9b6: imul rdi, rdx
    rdi = t46;

    // 0x18107a9ba: xor rdi, rax
    rdi = t47;

    // 0x18107a9c4: mov r8, rdi
    r8 = v5615;

    // 0x18107a9c7: sub r8, r15
    r8 = v5633;

    // 0x18107a9ca: sub r8, r11
    r8 = v5635;

    // 0x18107a9d7: mov rax, r13
    rax = v4791;

    // 0x18107a9da: mov r10, r13
    r10 = v4791;

    // 0x18107a9dd: xor r10, r9
    r10 = v5651;

    // 0x18107a9e4: mov rcx, r10
    rcx = v5664;

    // 0x18107a9eb: mov rdx, r10
    rdx = v5664;

    // 0x18107a9ff: add rdi, r8
    rdi = t48;

    // 0x18107aa0e: add rcx, r15
    rcx = v5495;

    // 0x18107aa1b: sub r13, rcx
    r13 = v5728;

    // 0x18107aa2f: mov r10, rax
    r10 = v5653;

    // 0x18107aa32: mov rsi, rax
    rsi = v5653;

    // 0x18107aa35: xor r10, r9
    r10 = v5749;

    // 0x18107aa3c: mov rcx, r10
    rcx = v5762;

    // 0x18107aa43: mov r8, r10
    r8 = v5762;

    // 0x18107aa61: xor rax, r9
    rax = v5809;

    // 0x18107aa68: mov rcx, rax
    rcx = v5818;

    // 0x18107aa6f: mov r10, rax
    r10 = v5818;

    // 0x18107aaa0: mov r12, qword ptr [rbp - 8]
    r12 = v2848;

    // 0x18107aac4: mov r9, rsi
    r9 = v5753;

    // 0x18107aac7: xor r9, rax
    r9 = v5920;

    // 0x18107aace: mov rcx, r9
    rcx = v5931;

    // 0x18107aad5: mov r10, r9
    r10 = v5931;

    // 0x18107aafe: mov r10, rcx
    r10 = v6002;

    // 0x18107ab0b: mov r9, rsi
    r9 = v5753;

    // 0x18107ab0e: xor r9, rax
    r9 = v6006;

    // 0x18107ab15: mov rcx, r9
    rcx = v6017;

    // 0x18107ab1c: mov r12, r9
    r12 = v6017;

    // 0x18107ab2a: mov rsi, r10
    rsi = v6004;

    // 0x18107ab40: mov rax, r12
    rax = v6068;

    // 0x18107ab43: sub rax, r15
    rax = v6086;

    // 0x18107ab46: sub rax, r11
    rax = v6088;

    // 0x18107ab49: sub rax, rdi
    rax = v6096;

    // 0x18107ab4c: sub rax, r13
    rax = v6104;

    // 0x18107ab5c: add rbx, qword ptr [rbp - 0xa8]
    rbx = v5159;

    // 0x18107ab63: add rbx, qword ptr [rbp - 0x58]
    rbx = v6130;

    // 0x18107ab67: add rbx, qword ptr [rbp - 0x50]
    rbx = v6138;

    // 0x18107ab6b: add rbx, r13
    rbx = v6146;

    // 0x18107ab72: mov r15, rsi
    r15 = v6050;

    // 0x18107ab79: add rbx, rcx
    rbx = v6154;

    // 0x18107ab80: mov r10, qword ptr [rbp - 0x20]
    r10 = v2937;

    // 0x18107ab84: mov rax, r10
    rax = v6198;

    // 0x18107ab87: shr rax, 0x29
    rax = t49;

    // 0x18107ab8b: mov r8, qword ptr [rbp - 0x70]
    r8 = v3003;

    // 0x18107ab8f: mov ecx, r8d
    rcx = t50;

    // 0x18107ab92: shl ecx, 0x10
    rcx = t51;

    // 0x18107ab95: lea edx, [rcx + rax]
    rdx = t52;

    // 0x18107ab98: and ecx, eax
    rcx = t53;

    // 0x18107ab9a: sub edx, ecx
    rdx = t54;

    // 0x18107ab9c: shl rdx, 0x29
    rdx = t55;

    // 0x18107abaa: and r10, rax
    r10 = t56;

    // 0x18107abad: or r10, rdx
    r10 = t57;

    // 0x18107abb0: mov r9, qword ptr [rbp - 0x10]
    r9 = v2805;

    // 0x18107abb4: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3776;

    // 0x18107abb8: sub r9, rsi
    r9 = v6265;

    // 0x18107abbb: mov r11, qword ptr [rbp - 0x88]
    r11 = v5108;

    // 0x18107abc2: mov rdx, r11
    rdx = v6277;

    // 0x18107abc5: or rdx, qword ptr [rbp - 0x48]
    rdx = v4931;

    // 0x18107abc9: mov rcx, rdx
    rcx = v6281;

    // 0x18107abd0: sub r10, rsi
    r10 = v6258;

    // 0x18107abd3: add rsi, rcx
    rsi = v6290;

    // 0x18107abd6: sub r10, rcx
    r10 = v6294;

    // 0x18107abd9: sub r9, rcx
    r9 = v6269;

    // 0x18107abdc: mov rcx, r10
    rcx = v6310;

    // 0x18107abe4: add rsi, rcx
    rsi = v6328;

    // 0x18107abe7: sub r9, rcx
    r9 = v6318;

    // 0x18107abea: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2673;

    // 0x18107abf1: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5586;

    // 0x18107abf8: or rcx, r14
    rcx = v5894;

    // 0x18107abfb: or rcx, r15
    rcx = v6166;

    // 0x18107ac06: add r9, rsi
    r9 = v6332;

    // 0x18107ac17: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4666;

    // 0x18107ac1b: mov rsi, rbx
    rsi = v6402;

    // 0x18107ac21: add rsi, rsi
    rsi = v6406;

    // 0x18107ac24: add rcx, rbx
    rcx = v6400;

    // 0x18107ac27: mov r10, rcx
    r10 = v6421;

    // 0x18107ac2a: sub rcx, rsi
    rcx = v6421;

    // 0x18107ac33: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2820;

    // 0x18107ac60: xor rsi, qword ptr [rbp - 0xc0]
    rsi = t58;

    // 0x18107ac67: mov r9, r8
    r9 = v6209;

    // 0x18107ac6a: sub r9, rsi
    r9 = t59;

    // 0x18107ac75: or r12, r11
    r12 = v6526;

    // 0x18107ac78: mov r8, r12
    r8 = v6533;

    // 0x18107ac7f: imul r8, r9
    r8 = v6516;

    // 0x18107ac83: mov r11, rbx
    r11 = v6402;

    // 0x18107ac86: mov r15, rbx
    r15 = v6402;

    // 0x18107acaa: mov r14, qword ptr [rbp - 0xe8]
    r14 = v4281;

    // 0x18107acb1: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4587;

    // 0x18107acd7: mov r10, qword ptr [rbp - 0x50]
    r10 = v6179;

    // 0x18107ace7: mov r14, rdi
    r14 = v6348;

    // 0x18107acf1: mov r10, qword ptr [rbp - 0x10]
    r10 = v6381;

    // 0x18107ad07: lea rax, [r8 + rsi]
    rax = t60;

    // 0x18107ad0b: mov r13, rsi
    r13 = v6507;

    // 0x18107ad0e: sub rcx, rax
    rcx = t61;

    // 0x18107ad11: add rcx, r15
    rcx = t62;

    // 0x18107ad14: sub r9, r8
    r9 = t63;

    // 0x18107ad17: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5513;

    // 0x18107ad1f: add rax, rcx
    rax = v6707;

    // 0x18107ad22: sub r9, rcx
    r9 = v6727;

    // 0x18107ad25: mov r11, qword ptr [rbp - 0x20]
    r11 = v6359;

    // 0x18107ad2d: add r9, rax
    r9 = v6741;

    // 0x18107ad3e: mov r15, qword ptr [rbp - 0x38]
    r15 = v2820;

    // 0x18107ad45: mov r9, qword ptr [rbp - 0x80]
    r9 = v2990;

    // 0x18107ad49: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3016;

    // 0x18107ad50: sub rcx, r9
    rcx = t64;

    // 0x18107ad53: sub rcx, rax
    rcx = t65;

    // 0x18107ad56: mov rdi, rcx
    rdi = v6805;

    // 0x18107ad63: add rcx, rdi
    rcx = t66;

    // 0x18107ad66: imul r12, rcx
    r12 = v6817;

    // 0x18107ad7a: sub r8, r12
    r8 = t67;

    // 0x18107ad87: add r10, r8
    r10 = t68;

    // 0x18107ad8a: sub rcx, r12
    rcx = t69;

    // 0x18107ad90: add rax, r12
    rax = t70;

    // 0x18107ad93: mov r9, rbx
    r9 = v6735;

    // 0x18107ad9a: sub rcx, r10
    rcx = v6864;

    // 0x18107ad9d: add rax, r10
    rax = v6880;

    // 0x18107adaa: add rdi, rax
    rdi = t71;

    // 0x18107adb1: add rdi, rcx
    rdi = v6912;

    // 0x18107adc5: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3031;

    // 0x18107adcc: imul rax, rcx
    rax = t72;

    // 0x18107add0: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4344;

    // 0x18107add7: sub rcx, r8
    rcx = v6945;

    // 0x18107adda: mov r10, rbx
    r10 = v6735;

    // 0x18107addd: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5586;

    // 0x18107ade4: or r10, rbx
    r10 = v6963;

    // 0x18107ade7: or r10, rdx
    r10 = v6281;

    // 0x18107adea: mov rdi, rcx
    rdi = v6953;

    // 0x18107adf1: sub rax, r8
    rax = v6947;

    // 0x18107adf4: add r8, rdi
    r8 = v6981;

    // 0x18107adf7: sub rax, rdi
    rax = v6985;

    // 0x18107adfa: sub rcx, rdi
    rcx = v6953;

    // 0x18107ae02: add r8, rax
    r8 = v7017;

    // 0x18107ae05: sub rcx, rax
    rcx = v7009;

    // 0x18107ae0d: add rcx, r8
    rcx = v7021;

    // 0x18107ae28: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3044;

    // 0x18107ae2f: mov r8, qword ptr [rbp - 0x100]
    r8 = v3712;

    // 0x18107ae36: sub rdi, r8
    rdi = v7077;

    // 0x18107ae3d: sub rax, r8
    rax = v7069;

    // 0x18107ae40: sub rax, rdx
    rax = v7093;

    // 0x18107ae54: sub rdi, rdx
    rdi = v7081;

    // 0x18107ae5b: add rax, rcx
    rax = v7129;

    // 0x18107ae5e: sub rdi, rcx
    rdi = v7121;

    // 0x18107ae65: add rdi, rax
    rdi = v7133;

    // 0x18107ae8a: add r15, qword ptr [rbp - 0xd0]
    r15 = t73;

    // 0x18107ae91: mov r8, qword ptr [rbp - 0x30]
    r8 = v2792;

    // 0x18107ae95: sub r8, qword ptr [rbp - 0x40]
    r8 = v7192;

    // 0x18107ae9c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5108;

    // 0x18107aea7: sub r8, r12
    r8 = v7194;

    // 0x18107aeaa: add r15, r8
    r15 = t74;

    // 0x18107aeb1: mov rax, r8
    rax = v7216;

    // 0x18107aeb4: sub rax, r15
    rax = v7236;

    // 0x18107aec4: sub r13, qword ptr [rbp - 0xb8]
    r13 = v6709;

    // 0x18107aecb: mov r11, qword ptr [rbp - 0x48]
    r11 = v4931;

    // 0x18107aed3: mov rcx, r13
    rcx = v7266;

    // 0x18107aefc: lea rdx, [r11 + rax]
    rdx = v7284;

    // 0x18107af08: mov r13, rdi
    r13 = v7210;

    // 0x18107af0b: sub r11, rdx
    r11 = v7280;

    // 0x18107af18: add r9, r11
    r9 = v7313;

    // 0x18107af1b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5513;

    // 0x18107af23: sub r11, r9
    r11 = v7305;

    // 0x18107af26: add rax, r11
    rax = v7284;

    // 0x18107af31: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5894;

    // 0x18107af3d: sub r11, rax
    r11 = v7329;

    // 0x18107af4e: add rdi, r11
    rdi = v7396;

    // 0x18107af55: or rbx, qword ptr [rbp - 8]
    rbx = v6050;

    // 0x18107af59: or rbx, r10
    rbx = v6972;

    // 0x18107af5c: mov rax, qword ptr [rbp - 0x128]
    rax = v3057;

    // 0x18107af63: mov r10, qword ptr [rbp - 0x118]
    r10 = v3904;

    // 0x18107af6a: sub rax, r10
    rax = v7424;

    // 0x18107af71: add rax, r10
    rax = v7426;

    // 0x18107af74: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x18107af82: add rcx, qword ptr [rbp - 0xb8]
    rcx = v3840;

    // 0x18107af89: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3070;

    // 0x18107af90: sub r10, rcx
    r10 = v7469;

    // 0x18107af93: mov rax, r10
    rax = v7471;

    // 0x18107af9a: mov r13, qword ptr [rbp - 0x40]
    r13 = v4666;

    // 0x18107af9e: sub r13, rcx
    r13 = v7485;

    // 0x18107afa1: add rcx, rax
    rcx = v7481;

    // 0x18107afa4: sub r13, rax
    r13 = v7487;

    // 0x18107afa7: sub r10, rax
    r10 = v7471;

    // 0x18107afae: add rcx, r13
    rcx = v7519;

    // 0x18107afb1: sub r10, r13
    r10 = v7511;

    // 0x18107afb4: mov r13, qword ptr [rbp - 0x20]
    r13 = v6359;

    // 0x18107afbc: add r10, rcx
    r10 = v7523;

    // 0x18107afc6: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3083;

    // 0x18107afcd: mov rax, qword ptr [rbp - 0x120]
    rax = v3968;

    // 0x18107afd4: sub rsi, rax
    rsi = v7564;

    // 0x18107afdb: add rsi, rax
    rsi = v7566;

    // 0x18107afe5: mov r10, qword ptr [rbp - 0x98]
    r10 = v3096;

    // 0x18107afec: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6468;

    // 0x18107b000: mov rax, qword ptr [rbp - 0xf8]
    rax = v4566;

    // 0x18107b00a: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6533;

    // 0x18107b00e: imul rbx, rsi
    rbx = v7613;

    // 0x18107b029: sub rsi, r10
    rsi = v7659;

    // 0x18107b034: add rbx, r10
    rbx = v7655;

    // 0x18107b037: add rbx, rsi
    rbx = v7675;

    // 0x18107b041: mov rax, qword ptr [rbp - 0x40]
    rax = v4666;

    // 0x18107b045: add rax, r12
    rax = v7212;

    // 0x18107b04f: add rax, r15
    rax = v7232;

    // 0x18107b052: sub r8, r15
    r8 = v7724;

    // 0x18107b055: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7362;

    // 0x18107b059: add rax, rcx
    rax = v7748;

    // 0x18107b05c: sub r8, rcx
    r8 = v7740;

    // 0x18107b06c: mov r8, qword ptr [rbp - 8]
    r8 = v6050;

    // 0x18107b074: add rdx, rax
    rdx = v7750;

    // 0x18107b0aa: mov rax, qword ptr [rbp - 0x80]
    rax = v2990;

    // 0x18107b0bf: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7377;

    // 0x18107b0c3: sub rcx, rdi
    rcx = v7862;

    // 0x18107b0d0: add rdx, rcx
    rdx = v7872;

    // 0x18107b0d7: add r14, rax
    r14 = v7833;

    // 0x18107b0da: add r14, qword ptr [rbp - 0x10]
    r14 = v7886;

    // 0x18107b0de: add r14, r9
    r14 = v7894;

    // 0x18107b0e1: add r14, qword ptr [rbp - 0x30]
    r14 = v7902;

    // 0x18107b0e5: add r14, rdi
    r14 = v7910;

    // 0x18107b0e8: add r14, rdx
    r14 = v7918;

    // 0x18107b0fc: mov r12, r11
    r12 = v7448;

    // 0x18107b106: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7812;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7843;

    // 0x180390c4e: mov rsp, r12
    rsp = v7952;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t75;
    zmm0 = t76;
    zmm0 = t77;
    zmm0 = t78;
    zmm0 = t79;
    zmm0 = t80;

    // 0x180390c85: mov r12, rsp
    r12 = v8770;

    // 0x18056da25: mov rdi, rax
    rdi = v8882;

    // 0x18056da28: xor rdi, rsi
    rdi = v8884;

    // 0x18056da2f: mov rcx, rdi
    rcx = v8895;

    // 0x18056da36: mov rdx, rdi
    rdx = v8895;

    // 0x18056da4a: mov r9, rax
    r9 = v8882;

    // 0x18056da4d: xor r9, r8
    r9 = v8924;

    // 0x18056da54: mov rcx, r9
    rcx = v8935;

    // 0x18056da5b: mov r10, r9
    r10 = v8935;

    // 0x18056da8d: mov r8, rax
    r8 = v8882;

    // 0x18056da90: xor r8, rdi
    r8 = v9003;

    // 0x18056da97: mov rcx, r8
    rcx = v9014;

    // 0x18056da9e: mov r9, r8
    r9 = v9014;

    // 0x18056dac9: mov r9, rax
    r9 = v8882;

    // 0x18056dacc: xor r9, rdi
    r9 = v9070;

    // 0x18056dad3: mov rcx, r9
    rcx = v9081;

    // 0x18056dada: mov r10, r9
    r10 = v9081;

    // 0x18056db0e: mov r9, rax
    r9 = v8882;

    // 0x18056db11: xor r9, r8
    r9 = v9153;

    // 0x18056db18: mov rcx, r9
    rcx = v9164;

    // 0x18056db1f: mov r10, r9
    r10 = v9164;

    // 0x18056db31: mov rbp, qword ptr [r12 + 0x1a0]
    rbp = v8823;

    // 0x18056db93: mov r14, rcx
    r14 = v9309;

    // 0x18056dba5: mov r8, r11
    r8 = v9193;

    // 0x18056dba8: mov r10, r11
    r10 = v9193;

    // 0x18056dbab: xor r10, r9
    r10 = v9329;

    // 0x18056dbb2: mov rcx, r10
    rcx = v9342;

    // 0x18056dbb9: mov rdi, r10
    rdi = v9342;

    // 0x18056dbcd: mov rbx, r8
    rbx = v9331;

    // 0x18056dbd0: mov r15, r8
    r15 = v9331;

    // 0x18056dbd3: xor rbx, r11
    rbx = v9371;

    // 0x18056dbda: mov rcx, rbx
    rcx = v9384;

    // 0x18056dbe1: mov r8, rbx
    r8 = v9384;

    // 0x18056dc13: mov rdi, r15
    rdi = v9375;

    // 0x18056dc16: xor rdi, r10
    rdi = v9451;

    // 0x18056dc1d: mov rcx, rdi
    rcx = v9462;

    // 0x18056dc24: mov r11, rdi
    r11 = v9462;

    // 0x18056dc3b: mov rdi, rbx
    rdi = v9484;

    // 0x18056dc3e: sub rdi, rdx
    rdi = v9500;

    // 0x18056dc6c: mov r10, r15
    r10 = v9375;

    // 0x18056dc6f: xor r10, r9
    r10 = v9550;

    // 0x18056dc76: mov rcx, r10
    rcx = v9561;

    // 0x18056dc7d: mov r11, r10
    r11 = v9561;

    // 0x18056dcaf: mov r10, r9
    r10 = v9624;

    // 0x18056dcc1: mov r9, r15
    r9 = v9375;

    // 0x18056dcc4: xor r9, rsi
    r9 = v9644;

    // 0x18056dccb: mov rcx, r9
    rcx = v9655;

    // 0x18056dcd2: mov r11, r9
    r11 = v9655;

    // 0x18056dcee: add rdi, rdx
    rdi = v9241;

    // 0x18056dcf1: mov rcx, r11
    rcx = v9695;

    // 0x18056dcf4: sub rcx, rdi
    rcx = v9721;

    // 0x18056dd34: mov r9, rax
    r9 = v8882;

    // 0x18056dd37: xor r9, rsi
    r9 = v9771;

    // 0x18056dd3e: mov rcx, r9
    rcx = v9782;

    // 0x18056dd45: mov rdx, r9
    rdx = v9782;

    // 0x18056dd4f: add r8, rdi
    r8 = v9713;

    // 0x18056dd63: mov rdi, rax
    rdi = v8882;

    // 0x18056dd66: xor rdi, rsi
    rdi = v9830;

    // 0x18056dd6d: mov rcx, rdi
    rcx = v9841;

    // 0x18056dd74: mov r9, rdi
    r9 = v9841;

    // 0x18056dd92: mov rdi, rax
    rdi = v8882;

    // 0x18056dd95: xor rdi, rsi
    rdi = v9888;

    // 0x18056dd9c: mov rcx, rdi
    rcx = v9899;

    // 0x18056dda3: mov r10, rdi
    r10 = v9899;

    // 0x18056ddaa: shr r10, cl
    r10 = v9914;

    // 0x18056ddba: mov r9, rcx
    r9 = v9930;

    // 0x18056ddf2: sub r11, r8
    r11 = v9997;

    // 0x18056de01: mov rcx, r9
    rcx = v9937;

    // 0x18056de15: mov r9, rax
    r9 = v8882;

    // 0x18056de18: xor r9, rdi
    r9 = v10035;

    // 0x18056de1f: mov rcx, r9
    rcx = v10046;

    // 0x18056de26: mov r10, r9
    r10 = v10046;

    // 0x18056de70: xor rax, rsi
    rax = v10144;

    // 0x18056de77: mov rcx, rax
    rcx = v10153;

    // 0x18056de7e: mov r9, rax
    r9 = v10153;

    // 0x18056de9a: mov rax, r9
    rax = v10193;

    // 0x18056de9d: sub rax, r8
    rax = v10211;

    // 0x18056dea0: sub rax, r11
    rax = v10213;

    // 0x18056dee0: mov r9, r15
    r9 = v9375;

    // 0x18056dee3: xor r9, rdi
    r9 = v10269;

    // 0x18056deea: mov rcx, r9
    rcx = v10280;

    // 0x18056def1: mov rsi, r9
    rsi = v10280;

    // 0x18056df0c: mov r10, r15
    r10 = v9375;

    // 0x18056df0f: xor r10, r9
    r10 = v10320;

    // 0x18056df16: mov rcx, r10
    rcx = v10331;

    // 0x18056df1d: mov rdi, r10
    rdi = v10331;

    // 0x18056df3b: mov r10, r15
    r10 = v9375;

    // 0x18056df3e: xor r10, r9
    r10 = v10378;

    // 0x18056df45: mov rcx, r10
    rcx = v10389;

    // 0x18056df4c: mov rbx, r10
    rbx = v10389;

    // 0x18056df84: add r9, r8
    r9 = v9811;

    // 0x18056df91: sub rbx, r9
    rbx = v10473;

    // 0x18056dfb2: mov r14, r15
    r14 = v9375;

    // 0x18056dfb5: mov r13, r15
    r13 = v9375;

    // 0x18056dfc0: xor r14, r10
    r14 = v10509;

    // 0x18056dfc7: mov rcx, r14
    rcx = v10533;

    // 0x18056dfce: mov r15, r14
    r15 = v10533;

    // 0x18056e000: mov r10, rcx
    r10 = v10603;

    // 0x18056e00d: mov rsi, r13
    rsi = v10513;

    // 0x18056e010: xor rsi, rax
    rsi = v10612;

    // 0x18056e017: mov rcx, rsi
    rcx = v10623;

    // 0x18056e01e: mov r13, rsi
    r13 = v10623;

    // 0x18056e032: mov rax, r13
    rax = v10663;

    // 0x18056e035: sub rax, r8
    rax = v10670;

    // 0x18056e038: sub rax, r11
    rax = v10672;

    // 0x18056e03b: sub rax, rdx
    rax = v10680;

    // 0x18056e03e: sub rax, rbx
    rax = v10688;

    // 0x18056e04e: mov rax, qword ptr [r12]
    rax = v8802;

    // 0x18056e057: add r9, rax
    r9 = v10714;

    // 0x18056e05a: add r9, rbx
    r9 = v10727;

    // 0x18056e073: add rax, rcx
    rax = v10745;

    // 0x18056e076: mov rdx, rax
    rdx = v10768;

    // 0x18056e08d: or r8, qword ptr [rsp + 0x10]
    r8 = v9262;

    // 0x18056e092: mov rax, qword ptr [rsp + 0x30]
    rax = v10126;

    // 0x18056e097: or rax, qword ptr [rsp + 0x38]
    rax = v10007;

    // 0x18056e09c: mov r9, r8
    r9 = v10809;

    // 0x18056e09f: mov r11, qword ptr [rsp + 0x18]
    r11 = v10483;

    // 0x18056e0a4: or r9, r11
    r9 = v10825;

    // 0x18056e0a7: or r9, r10
    r9 = v10829;

    // 0x18056e0aa: or r9, rax
    r9 = v10836;

    // 0x18056e0ad: mov r10, rax
    r10 = v10818;

    // 0x18056e0b0: mov rcx, qword ptr [rsp + 0x20]
    rcx = v9624;

    // 0x18056e0b5: or r9, rcx
    r9 = v10843;

    // 0x18056e0d3: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x18056e0d8: sub rsi, rax
    rsi = v10898;

    // 0x18056e0db: imul rsi, r9
    rsi = v10900;

    // 0x18056e0df: add rsi, rax
    rsi = v10908;

    // 0x18056e0ec: mov rsi, qword ptr [r12 + 0x78]
    rsi = v6763;

    // 0x18056e0f1: mov rax, qword ptr [r12 + 0x80]
    rax = v6924;

    // 0x18056e0fe: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18056e10b: mov r15, qword ptr [r12 + 0xc8]
    r15 = v2051;

    // 0x18056e139: xor rdx, r14
    rdx = v11000;

    // 0x18056e13c: sub r14, rdx
    r14 = v10931;

    // 0x18056e143: add r14, rdx
    r14 = v11002;

    // 0x18056e150: imul rdi, rsi
    rdi = t81;

    // 0x18056e154: sub rsi, rdx
    rsi = v10933;

    // 0x18056e157: or r8, rcx
    r8 = v10809;

    // 0x18056e15a: mov rcx, r8
    rcx = v11043;

    // 0x18056e15d: imul rcx, rsi
    rcx = v11035;

    // 0x18056e161: add rdx, rcx
    rdx = v11052;

    // 0x18056e16e: sub rax, rdx
    rax = t82;

    // 0x18056e175: add rcx, rax
    rcx = v11052;

    // 0x18056e178: sub rsi, rcx
    rsi = t83;

    // 0x18056e17b: sub rdi, rdx
    rdi = t84;

    // 0x18056e17e: lea rcx, [rdx + rax]
    rcx = v11056;

    // 0x18056e182: sub rdi, rax
    rdi = v11094;

    // 0x18056e189: add rcx, rsi
    rcx = v11102;

    // 0x18056e18c: sub rdi, rsi
    rdi = v11104;

    // 0x18056e195: add rdi, rcx
    rdi = v11116;

    // 0x18056e1af: mov r11, qword ptr [rsp + 0x50]
    r11 = v10935;

    // 0x18056e1b4: imul rsi, r11
    rsi = t85;

    // 0x18056e1b8: sub r11, rax
    r11 = t86;

    // 0x18056e1c5: add r11, rbp
    r11 = t87;

    // 0x18056e1c8: imul r8, r11
    r8 = v11171;

    // 0x18056e1cc: add rax, r8
    rax = t88;

    // 0x18056e1cf: sub r11, r8
    r11 = t89;

    // 0x18056e1dc: sub rdx, rax
    rdx = t90;

    // 0x18056e1e3: sub r11, rdx
    r11 = v11191;

    // 0x18056e1e6: mov rcx, qword ptr [rsp + 0x18]
    rcx = v10483;

    // 0x18056e1ef: sub rsi, rax
    rsi = t91;

    // 0x18056e1f2: sub rsi, rdx
    rsi = v11227;

    // 0x18056e1f5: sub rsi, r11
    rsi = v11235;

    // 0x18056e1f8: add rsi, rbp
    rsi = t92;

    // 0x18056e1fb: add rdx, rax
    rdx = v11183;

    // 0x18056e1fe: add rdx, r11
    rdx = v11259;

    // 0x18056e20b: add r8, rdx
    r8 = t93;

    // 0x18056e20e: mov rbp, qword ptr [rsp + 0x28]
    rbp = v10610;

    // 0x18056e217: add r8, rsi
    r8 = v11277;

    // 0x18056e21a: mov rdx, qword ptr [rsp + 0x60]
    rdx = v10948;

    // 0x18056e21f: mov rsi, qword ptr [rsp + 0x58]
    rsi = v10976;

    // 0x18056e224: sub rdx, rsi
    rdx = v11299;

    // 0x18056e227: mov rax, qword ptr [rsp + 0x40]
    rax = v9309;

    // 0x18056e22c: or rax, rcx
    rax = v11221;

    // 0x18056e22f: or rax, rbp
    rax = v11285;

    // 0x18056e232: or rax, r10
    rax = v10850;

    // 0x18056e235: or rax, qword ptr [rsp + 0x20]
    rax = v9624;

    // 0x18056e23e: add rax, rsi
    rax = v11301;

    // 0x18056e241: mov rcx, qword ptr [rsp + 0x48]
    rcx = v9195;

    // 0x18056e24c: mov rdx, rbx
    rdx = v10889;

    // 0x18056e252: sub r15, rdx
    r15 = v10961;

    // 0x18056e255: imul r15, r9
    r15 = v11379;

    // 0x18056e259: sub rbx, rdx
    rbx = v10889;

    // 0x18056e260: add r15, rdx
    r15 = v11387;

    // 0x18056e263: add rbx, rdx
    rbx = v11372;

    // 0x18056e26a: mov rsi, qword ptr [rsp + 8]
    rsi = v10789;

    // 0x18056e278: mov r11, r10
    r11 = v10850;

    // 0x18056e28a: mov r9, qword ptr [rsp + 0x10]
    r9 = v10963;

    // 0x18056e297: add rdx, r9
    rdx = v11457;

    // 0x18056e29a: mov rcx, qword ptr [rsp + 0x88]
    rcx = v10102;

    // 0x18056e2bf: mov rcx, qword ptr [rsp + 0x68]
    rcx = v10912;

    // 0x18056e2f6: setne cl
    rcx = t94;

    // 0x18056e2f9: or cl, r9b
    rcx = t94;

    // 0x18056e2fc: and cl, sil
    rcx = t94;

    // 0x18056e309: mov rax, qword ptr [rsp + 0xa8]
    rax = v9695;

    // 0x18056e31a: add rdx, rax
    rdx = v11608;

    // 0x18056e31d: mov rax, qword ptr [rsp + 0x90]
    rax = v10193;

    // 0x18056e348: sub r9, r8
    r9 = v11656;

    // 0x18056e35b: mov rbx, qword ptr [rsp + 0x40]
    rbx = v9309;

    // 0x18056e36e: add rdi, rax
    rdi = v11688;

    // 0x18056e377: sub rax, rdi
    rax = v11684;

    // 0x18056e384: lea r10, [rax + rsi]
    r10 = v11710;

    // 0x18056e38c: mov rsi, qword ptr [rsp + 0x18]
    rsi = v10483;

    // 0x18056e395: sub rax, r10
    rax = v11702;

    // 0x18056e3a2: add r11, rax
    r11 = v11732;

    // 0x18056e3ba: mov r15, qword ptr [rsp + 0x80]
    r15 = v9375;

    // 0x18056e3c2: lea r14, [r15 + rsi]
    r14 = v11755;

    // 0x18056e3c6: imul rcx, r14
    rcx = v11759;

    // 0x18056e3ef: add rsi, r14
    rsi = v11797;

    // 0x18056e3fd: sub r13, r8
    r13 = v11820;

    // 0x18056e400: sub r13, r9
    r13 = v11828;

    // 0x18056e415: add rdx, r8
    rdx = v11854;

    // 0x18056e418: add rdx, r9
    rdx = v11862;

    // 0x18056e42c: add rsi, rcx
    rsi = v11880;

    // 0x18056e445: sub rax, r11
    rax = v11724;

    // 0x18056e452: add rax, rdx
    rax = v11925;

    // 0x18056e45e: add rcx, rdi
    rcx = v11939;

    // 0x18056e461: add rcx, r10
    rcx = v11947;

    // 0x18056e464: add rcx, r11
    rcx = v11955;

    // 0x18056e467: add rcx, rax
    rcx = v11963;

    // 0x18056e483: pop rbp
    rbp = v7962;

    // 0x1803caff4: mov rsp, r12
    rsp = v8779;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11021;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11511;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11136;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11291;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11345;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = 0x0;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11403;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11411;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v11467;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = 0x0;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = 0x0;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11801;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803cb004: ret
    rsp = 0x7fff001ff100;

    // 0x1803d85b7: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x85;
    *(uint64_t*)0x7fff001fee38 = 0x1803d85bc;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t95;
    *(uint8_t*)0x7fff001fee4e = t96;
    *(uint8_t*)0x7fff001fee4d = t97;
    *(uint8_t*)0x7fff001fee4c = t98;
    *(uint8_t*)0x7fff001fee4b = t99;
    *(uint8_t*)0x7fff001fee4a = t100;
    *(uint8_t*)0x7fff001fee49 = t101;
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
    *(uint8_t*)0x7fff001fee7f = t102;
    *(uint8_t*)0x7fff001fee7e = t103;
    *(uint8_t*)0x7fff001fee7d = t104;
    *(uint8_t*)0x7fff001fee7c = t105;
    *(uint8_t*)0x7fff001fee7b = t106;
    *(uint8_t*)0x7fff001fee7a = t107;
    *(uint8_t*)0x7fff001fee79 = t108;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t109;
    *(uint8_t*)0x7fff001fee26 = t110;
    *(uint8_t*)0x7fff001fee25 = t111;
    *(uint8_t*)0x7fff001fee24 = t112;
    *(uint8_t*)0x7fff001fee23 = t113;
    *(uint8_t*)0x7fff001fee22 = t114;
    *(uint8_t*)0x7fff001fee21 = t115;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t116;
    *(uint8_t*)0x7fff001feebe = t117;
    *(uint8_t*)0x7fff001feebd = t118;
    *(uint8_t*)0x7fff001feebc = t119;
    *(uint8_t*)0x7fff001feebb = t120;
    *(uint8_t*)0x7fff001feeba = t121;
    *(uint8_t*)0x7fff001feeb9 = t122;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t123;
    *(uint8_t*)0x7fff001feec6 = t124;
    *(uint8_t*)0x7fff001feec5 = t125;
    *(uint8_t*)0x7fff001feec4 = t126;
    *(uint8_t*)0x7fff001feec3 = t127;
    *(uint8_t*)0x7fff001feec2 = t128;
    *(uint8_t*)0x7fff001feec1 = t129;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t130;
    *(uint8_t*)0x7fff001feee6 = t131;
    *(uint8_t*)0x7fff001feee5 = t132;
    *(uint8_t*)0x7fff001feee4 = t133;
    *(uint8_t*)0x7fff001feee3 = t134;
    *(uint8_t*)0x7fff001feee2 = t135;
    *(uint8_t*)0x7fff001feee1 = t136;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t137;
    *(uint8_t*)0x7fff001feefe = t138;
    *(uint8_t*)0x7fff001feefd = t139;
    *(uint8_t*)0x7fff001feefc = t140;
    *(uint8_t*)0x7fff001feefb = t141;
    *(uint8_t*)0x7fff001feefa = t142;
    *(uint8_t*)0x7fff001feef9 = t143;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t144;
    *(uint8_t*)0x7fff001fef0e = t145;
    *(uint8_t*)0x7fff001fef0d = t146;
    *(uint8_t*)0x7fff001fef0c = t147;
    *(uint8_t*)0x7fff001fef0b = t148;
    *(uint8_t*)0x7fff001fef0a = t149;
    *(uint8_t*)0x7fff001fef09 = t150;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t151;
    *(uint8_t*)0x7fff001fef36 = t152;
    *(uint8_t*)0x7fff001fef35 = t153;
    *(uint8_t*)0x7fff001fef34 = t154;
    *(uint8_t*)0x7fff001fef33 = t155;
    *(uint8_t*)0x7fff001fef32 = t156;
    *(uint8_t*)0x7fff001fef31 = t157;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t158;
    *(uint8_t*)0x7fff001fef66 = t159;
    *(uint8_t*)0x7fff001fef65 = t160;
    *(uint8_t*)0x7fff001fef64 = t161;
    *(uint8_t*)0x7fff001fef63 = t162;
    *(uint8_t*)0x7fff001fef62 = t163;
    *(uint8_t*)0x7fff001fef61 = t164;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t165;
    *(uint8_t*)0x7fff001fef7e = t166;
    *(uint8_t*)0x7fff001fef7d = t167;
    *(uint8_t*)0x7fff001fef7c = t168;
    *(uint8_t*)0x7fff001fef7b = t169;
    *(uint8_t*)0x7fff001fef7a = t170;
    *(uint8_t*)0x7fff001fef79 = t171;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t172;
    *(uint8_t*)0x7fff001fefbe = t173;
    *(uint8_t*)0x7fff001fefbd = t174;
    *(uint8_t*)0x7fff001fefbc = t175;
    *(uint8_t*)0x7fff001fefbb = t176;
    *(uint8_t*)0x7fff001fefba = t177;
    *(uint8_t*)0x7fff001fefb9 = t178;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803d85c6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18172d180: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18172d191: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181079fe3: push rbp
    *(uint8_t*)0x7fff001fee37 = t172;
    *(uint8_t*)0x7fff001fee36 = t173;
    *(uint8_t*)0x7fff001fee35 = t174;
    *(uint8_t*)0x7fff001fee34 = t175;
    *(uint8_t*)0x7fff001fee33 = t176;
    *(uint8_t*)0x7fff001fee32 = t177;
    *(uint8_t*)0x7fff001fee31 = t178;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181079ff2: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x181079ffb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t179;
    *(uint8_t*)0x7fff001fee26 = t180;
    *(uint8_t*)0x7fff001fee25 = t181;
    *(uint8_t*)0x7fff001fee24 = t182;
    *(uint8_t*)0x7fff001fee23 = t183;
    *(uint8_t*)0x7fff001fee22 = t184;
    *(uint8_t*)0x7fff001fee21 = t185;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x18107a028: cmp r10, rax
    *(bytes<0>*)<sym> = 0xba862ce0c0d67f3c;

    // 0x18107a031: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2848;

    // 0x18107a041: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdaefdaf13bcda664;

    // 0x18107a047: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2880;

    // 0x18107a055: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdaefdaf13bcda663;

    // 0x18107a080: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t186;
    *(uint8_t*)0x7fff001fee16 = t187;
    *(uint8_t*)0x7fff001fee15 = t188;
    *(uint8_t*)0x7fff001fee14 = t189;
    *(uint8_t*)0x7fff001fee13 = t190;
    *(uint8_t*)0x7fff001fee12 = t191;
    *(uint8_t*)0x7fff001fee11 = t192;
    *(uint64_t*)0x7fff001fee10 = v2937;

    // 0x18107a094: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x18107a0a0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v2990;

    // 0x18107a0a9: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t193;
    *(uint8_t*)0x7fff001fedc6 = t194;
    *(uint8_t*)0x7fff001fedc5 = t195;
    *(uint8_t*)0x7fff001fedc4 = t196;
    *(uint8_t*)0x7fff001fedc3 = t197;
    *(uint8_t*)0x7fff001fedc2 = t198;
    *(uint8_t*)0x7fff001fedc1 = t199;
    *(uint64_t*)0x7fff001fedc0 = v3003;

    // 0x18107a0b5: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t200;
    *(uint8_t*)0x7fff001fed96 = t201;
    *(uint8_t*)0x7fff001fed95 = t202;
    *(uint8_t*)0x7fff001fed94 = t203;
    *(uint8_t*)0x7fff001fed93 = t204;
    *(uint8_t*)0x7fff001fed92 = t205;
    *(uint8_t*)0x7fff001fed91 = t206;
    *(uint64_t*)0x7fff001fed90 = v3016;

    // 0x18107a0cc: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t207;
    *(uint8_t*)0x7fff001fed26 = t208;
    *(uint8_t*)0x7fff001fed25 = t209;
    *(uint8_t*)0x7fff001fed24 = t210;
    *(uint8_t*)0x7fff001fed23 = t211;
    *(uint8_t*)0x7fff001fed22 = t212;
    *(uint8_t*)0x7fff001fed21 = t213;
    *(uint64_t*)0x7fff001fed20 = v3031;

    // 0x18107a0db: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t214;
    *(uint8_t*)0x7fff001fed2e = t215;
    *(uint8_t*)0x7fff001fed2d = t216;
    *(uint8_t*)0x7fff001fed2c = t217;
    *(uint8_t*)0x7fff001fed2b = t218;
    *(uint8_t*)0x7fff001fed2a = t219;
    *(uint8_t*)0x7fff001fed29 = t220;
    *(uint64_t*)0x7fff001fed28 = v3044;

    // 0x18107a0ea: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v3057;

    // 0x18107a0f9: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t221;
    *(uint8_t*)0x7fff001fed76 = t222;
    *(uint8_t*)0x7fff001fed75 = t223;
    *(uint8_t*)0x7fff001fed74 = t224;
    *(uint8_t*)0x7fff001fed73 = t225;
    *(uint8_t*)0x7fff001fed72 = t226;
    *(uint8_t*)0x7fff001fed71 = t227;
    *(uint64_t*)0x7fff001fed70 = v3070;

    // 0x18107a108: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t228;
    *(uint8_t*)0x7fff001fed06 = t229;
    *(uint8_t*)0x7fff001fed05 = t230;
    *(uint8_t*)0x7fff001fed04 = t231;
    *(uint8_t*)0x7fff001fed03 = t232;
    *(uint8_t*)0x7fff001fed02 = t233;
    *(uint8_t*)0x7fff001fed01 = t234;
    *(uint64_t*)0x7fff001fed00 = v3083;

    // 0x18107a117: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3096;

    // 0x18107a128: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x7fff001fecff = t235;
    *(uint8_t*)0x7fff001fecfe = t236;
    *(uint8_t*)0x7fff001fecfd = t237;
    *(uint8_t*)0x7fff001fecfc = t238;
    *(uint8_t*)0x7fff001fecfb = t239;
    *(uint8_t*)0x7fff001fecfa = t240;
    *(uint8_t*)0x7fff001fecf9 = t241;
    *(uint64_t*)0x7fff001fecf8 = v3029;

    // 0x18107a160: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fecff = t207;
    *(uint8_t*)0x7fff001fecfe = t208;
    *(uint8_t*)0x7fff001fecfd = t209;
    *(uint8_t*)0x7fff001fecfc = t210;
    *(uint8_t*)0x7fff001fecfb = t211;
    *(uint8_t*)0x7fff001fecfa = t212;
    *(uint8_t*)0x7fff001fecf9 = t213;
    *(uint64_t*)0x7fff001fecf8 = v3031;

    // 0x18107a198: mov qword ptr [rdi + rsi], r9
    *(uint8_t*)0x7fff001fecff = t228;
    *(uint8_t*)0x7fff001fecfe = t229;
    *(uint8_t*)0x7fff001fecfd = t230;
    *(uint8_t*)0x7fff001fecfc = t231;
    *(uint8_t*)0x7fff001fecfb = t232;
    *(uint8_t*)0x7fff001fecfa = t233;
    *(uint8_t*)0x7fff001fecf9 = t234;
    *(uint64_t*)0x7fff001fecf8 = v3083;

    // 0x18107a1d0: mov qword ptr [rdi + rsi], r11
    *(uint64_t*)0x7fff001fecf8 = v3057;

    // 0x18107a208: mov qword ptr [rdi + rsi], r15
    *(uint8_t*)0x7fff001fecff = t221;
    *(uint8_t*)0x7fff001fecfe = t222;
    *(uint8_t*)0x7fff001fecfd = t223;
    *(uint8_t*)0x7fff001fecfc = t224;
    *(uint8_t*)0x7fff001fecfb = t225;
    *(uint8_t*)0x7fff001fecfa = t226;
    *(uint8_t*)0x7fff001fecf9 = t227;
    *(uint64_t*)0x7fff001fecf8 = v3070;

    // 0x18107a24d: cmp r10, r8
    *(bytes<0>*)<sym> = 0xe72d9c6c62405885;

    // 0x18107a261: cmp r10, r8
    *(bytes<0>*)<sym> = 0xe72d9c6c62405886;

    // 0x18107a276: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fecff = t242;
    *(uint8_t*)0x7fff001fecfe = t243;
    *(uint8_t*)0x7fff001fecfd = t244;
    *(uint8_t*)0x7fff001fecfc = t245;
    *(uint8_t*)0x7fff001fecfb = t246;
    *(uint8_t*)0x7fff001fecfa = t247;
    *(uint8_t*)0x7fff001fecf9 = t248;
    *(uint64_t*)0x7fff001fecf8 = v3463;

    // 0x18107a314: mov qword ptr [rdi + rsi], r8
    *(uint64_t*)0x7fff001ff0b8 = v3640;

    // 0x18107a350: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3712;

    // 0x18107a38f: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3776;

    // 0x18107a3cb: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3840;

    // 0x18107a40a: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3904;

    // 0x18107a449: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3968;

    // 0x18107a477: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x18107a4f7: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x82;
    *(uint8_t*)0x7fff001fedfe = 0x13;
    *(uint8_t*)0x7fff001fedfd = 0x7d;
    *(uint8_t*)0x7fff001fedfc = 0xd4;
    *(uint8_t*)0x7fff001fedfb = 0x7e;
    *(uint8_t*)0x7fff001fedfa = 0xca;
    *(uint8_t*)0x7fff001fedf9 = 0xf4;
    *(uint64_t*)0x7fff001fedf8 = v2820;

    // 0x18107a55a: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0xef;
    *(uint8_t*)0x7fff001fed4e = 0x19;
    *(uint8_t*)0x7fff001fed4d = 0x13;
    *(uint8_t*)0x7fff001fed4c = 0x85;
    *(uint8_t*)0x7fff001fed4b = 0x99;
    *(uint8_t*)0x7fff001fed4a = 0x98;
    *(uint8_t*)0x7fff001fed49 = 0xbc;
    *(uint64_t*)0x7fff001fed48 = v4281;

    // 0x18107a615: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4344;

    // 0x18107a64f: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x8a;
    *(uint8_t*)0x7fff001fed3e = 0x37;
    *(uint8_t*)0x7fff001fed3d = 0x29;
    *(uint8_t*)0x7fff001fed3c = 0xfa;
    *(uint8_t*)0x7fff001fed3b = 0x69;
    *(uint8_t*)0x7fff001fed3a = 0x13;
    *(uint8_t*)0x7fff001fed39 = 0x74;
    *(uint64_t*)0x7fff001fed38 = v4566;

    // 0x18107a666: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xe2;
    *(uint8_t*)0x7fff001fed5e = 0xe3;
    *(uint8_t*)0x7fff001fed5d = 0x9b;
    *(uint8_t*)0x7fff001fed5c = 0x37;
    *(uint8_t*)0x7fff001fed5b = 0xc8;
    *(uint8_t*)0x7fff001fed5a = 0x5e;
    *(uint8_t*)0x7fff001fed59 = 0x93;
    *(uint64_t*)0x7fff001fed58 = v4587;

    // 0x18107a6a8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4666;

    // 0x18107a6ac: mov qword ptr [r8 + r15], rdx
    *(uint64_t*)0x7fff001fecf8 = v4220;

    // 0x18107a6c7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6413ca4cf78e1387;

    // 0x18107a78d: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4931;

    // 0x18107a7ed: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x72f99ce9a9bf65d7;

    // 0x18107a824: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5108;

    // 0x18107a835: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0xab;
    *(uint8_t*)0x7fff001fed56 = 0x24;
    *(uint8_t*)0x7fff001fed55 = 0x93;
    *(uint8_t*)0x7fff001fed54 = 0x92;
    *(uint8_t*)0x7fff001fed53 = 0x4a;
    *(uint8_t*)0x7fff001fed52 = 0xe8;
    *(uint8_t*)0x7fff001fed51 = 0x2d;
    *(uint64_t*)0x7fff001fed50 = v5139;

    // 0x18107a843: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xb5;
    *(uint8_t*)0x7fff001fed8e = 0x3d;
    *(uint8_t*)0x7fff001fed8d = 0xf0;
    *(uint8_t*)0x7fff001fed8c = 0x7a;
    *(uint8_t*)0x7fff001fed8b = 0xe0;
    *(uint8_t*)0x7fff001fed8a = 0x2e;
    *(uint8_t*)0x7fff001fed89 = 0xf4;
    *(uint64_t*)0x7fff001fed88 = v5159;

    // 0x18107a951: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v5469;

    // 0x18107a973: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5513;

    // 0x18107a9ac: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5586;

    // 0x18107a9bd: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t249;
    *(uint8_t*)0x7fff001fed66 = t250;
    *(uint8_t*)0x7fff001fed65 = t251;
    *(uint8_t*)0x7fff001fed64 = t252;
    *(uint8_t*)0x7fff001fed63 = t253;
    *(uint8_t*)0x7fff001fed62 = t254;
    *(uint8_t*)0x7fff001fed61 = t255;
    *(uint64_t*)0x7fff001fed60 = v5615;

    // 0x18107aa0a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5707;

    // 0x18107aaaf: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5894;

    // 0x18107aaf8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8e77b9aa671fd2f6;

    // 0x18107ab39: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x3b;
    *(uint8_t*)0x7fff001fed6e = 0xd8;
    *(uint8_t*)0x7fff001fed6d = 0xe6;
    *(uint8_t*)0x7fff001fed6c = 0x75;
    *(uint8_t*)0x7fff001fed6b = 0xf1;
    *(uint8_t*)0x7fff001fed6a = 0x32;
    *(uint8_t*)0x7fff001fed69 = 0x1f;
    *(uint64_t*)0x7fff001fed68 = v6068;

    // 0x18107ab75: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6050;

    // 0x18107ab7c: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0xb5;
    *(uint8_t*)0x7fff001fede6 = 0x3d;
    *(uint8_t*)0x7fff001fede5 = 0xf0;
    *(uint8_t*)0x7fff001fede4 = 0x7a;
    *(uint8_t*)0x7fff001fede3 = 0xe0;
    *(uint8_t*)0x7fff001fede2 = 0x2e;
    *(uint8_t*)0x7fff001fede1 = 0xf4;
    *(uint64_t*)0x7fff001fede0 = v6179;

    // 0x18107ab8f: mov ecx, r8d
    *(bytes<0>*)<sym> = t256;

    // 0x18107ab92: shl ecx, 0x10
    *(bytes<0>*)<sym> = t257;

    // 0x18107ab95: lea edx, [rcx + rax]
    *(bytes<0>*)<sym> = t258;

    // 0x18107ab98: and ecx, eax
    *(bytes<0>*)<sym> = t259;

    // 0x18107ab9a: sub edx, ecx
    *(bytes<0>*)<sym> = t260;

    // 0x18107abfe: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6359;

    // 0x18107ac09: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v6381;

    // 0x18107ac4b: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0xd8;
    *(uint8_t*)0x7fff001fedd6 = 0xef;
    *(uint8_t*)0x7fff001fedd5 = 0x35;
    *(uint8_t*)0x7fff001fedd4 = 0xa7;
    *(uint8_t*)0x7fff001fedd3 = 0xe5;
    *(uint8_t*)0x7fff001fedd2 = 0xd1;
    *(uint8_t*)0x7fff001fedd1 = 0xc7;
    *(uint64_t*)0x7fff001fedd0 = v6468;

    // 0x18107ac5c: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0xa4;
    *(uint8_t*)0x7fff001fedce = 0x57;
    *(uint8_t*)0x7fff001fedcd = 0xf;
    *(uint8_t*)0x7fff001fedcc = 0x18;
    *(uint8_t*)0x7fff001fedcb = 0x34;
    *(uint8_t*)0x7fff001fedca = 0xdb;
    *(uint8_t*)0x7fff001fedc9 = 0x2c;
    *(uint64_t*)0x7fff001fedc8 = v6488;

    // 0x18107ac7b: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6533;

    // 0x18107ac9a: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18107acb8: mov qword ptr [r13 + r14], rbx
    *(uint8_t*)0x7fff001fecff = 0xe2;
    *(uint8_t*)0x7fff001fecfe = 0xe3;
    *(uint8_t*)0x7fff001fecfd = 0x9b;
    *(uint8_t*)0x7fff001fecfc = 0x37;
    *(uint8_t*)0x7fff001fecfb = 0xc8;
    *(uint8_t*)0x7fff001fecfa = 0x5e;
    *(uint8_t*)0x7fff001fecf9 = 0x93;
    *(uint64_t*)0x7fff001fecf8 = v6603;

    // 0x18107acca: cmp r10, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x18107ace3: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0xc9;
    *(uint8_t*)0x7fff001fedc6 = 0x84;
    *(uint8_t*)0x7fff001fedc5 = 0xc;
    *(uint8_t*)0x7fff001fedc4 = 0x6f;
    *(uint8_t*)0x7fff001fedc3 = 0xda;
    *(uint8_t*)0x7fff001fedc2 = 0x8c;
    *(uint8_t*)0x7fff001fedc1 = 0x94;
    *(uint64_t*)0x7fff001fedc0 = v6637;

    // 0x18107acea: mov qword ptr [rdi], r10
    *(uint8_t*)0x7fff001fee47 = 0xc9;
    *(uint8_t*)0x7fff001fee46 = 0x84;
    *(uint8_t*)0x7fff001fee45 = 0xc;
    *(uint8_t*)0x7fff001fee44 = 0x6f;
    *(uint8_t*)0x7fff001fee43 = 0xda;
    *(uint8_t*)0x7fff001fee42 = 0x8c;
    *(uint8_t*)0x7fff001fee41 = 0x94;
    *(uint64_t*)0x7fff001fee40 = v6637;

    // 0x18107acf5: mov qword ptr [rdi + 8], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6671;

    // 0x18107ad30: mov qword ptr [rdi + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t261;
    *(uint8_t*)0x7fff001feebe = t262;
    *(uint8_t*)0x7fff001feebd = t263;
    *(uint8_t*)0x7fff001feebc = t264;
    *(uint8_t*)0x7fff001feebb = t265;
    *(uint8_t*)0x7fff001feeba = t266;
    *(uint8_t*)0x7fff001feeb9 = t267;
    *(uint64_t*)0x7fff001feeb8 = v6763;

    // 0x18107adb4: mov qword ptr [r14 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t268;
    *(uint8_t*)0x7fff001feec6 = t269;
    *(uint8_t*)0x7fff001feec5 = t270;
    *(uint8_t*)0x7fff001feec4 = t271;
    *(uint8_t*)0x7fff001feec3 = t272;
    *(uint8_t*)0x7fff001feec2 = t273;
    *(uint8_t*)0x7fff001feec1 = t274;
    *(uint64_t*)0x7fff001feec0 = v6924;

    // 0x18107ae10: mov qword ptr [r14 + 0xb8], rcx
    *(uint64_t*)0x7fff001feef8 = v7041;

    // 0x18107ae68: mov qword ptr [r14 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v7153;

    // 0x18107af04: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7288;

    // 0x18107af2d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7345;

    // 0x18107af39: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7362;

    // 0x18107af40: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7377;

    // 0x18107af7b: mov qword ptr [r11 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v7440;

    // 0x18107afbf: mov qword ptr [r11 + 0x120], r10
    *(uint64_t*)0x7fff001fef60 = v7545;

    // 0x18107afde: mov qword ptr [r11 + 0x138], rsi
    *(uint64_t*)0x7fff001fef78 = v7580;

    // 0x18107b03a: mov qword ptr [r11 + 0x170], rbx
    *(uint64_t*)0x7fff001fefb0 = v7695;

    // 0x18107b077: mov qword ptr [r11 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7782;

    // 0x18107b099: mov qword ptr [r11 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v7812;

    // 0x18107b0b8: mov qword ptr [r11 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7843;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v7966;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t275;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0b7 = v2633;
    *(uint8_t*)0x7fff001ff0b6 = v2634;
    *(uint8_t*)0x7fff001ff0b5 = v2635;
    *(uint8_t*)0x7fff001ff0b4 = v2636;
    *(uint8_t*)0x7fff001ff0b3 = v2637;
    *(uint8_t*)0x7fff001ff0b2 = v2638;
    *(uint8_t*)0x7fff001ff0b1 = v2639;
    *(uint8_t*)0x7fff001ff0b0 = v2640;
    *(uint8_t*)0x7fff001ff0af = v7704;
    *(uint8_t*)0x7fff001ff0ae = v7705;
    *(uint8_t*)0x7fff001ff0ad = v7706;
    *(uint8_t*)0x7fff001ff0ac = v7707;
    *(uint8_t*)0x7fff001ff0ab = v7708;
    *(uint8_t*)0x7fff001ff0aa = v7709;
    *(uint8_t*)0x7fff001ff0a9 = v7710;
    *(uint128_t*)0x7fff001ff0a8 = v8052;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t276;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2415;
    *(uint8_t*)0x7fff001ff006 = v2416;
    *(uint8_t*)0x7fff001ff005 = v2417;
    *(uint8_t*)0x7fff001ff004 = v2418;
    *(uint8_t*)0x7fff001ff003 = v2419;
    *(uint8_t*)0x7fff001ff002 = v2420;
    *(uint8_t*)0x7fff001ff001 = v2421;
    *(uint8_t*)0x7fff001fefff = v2401;
    *(uint8_t*)0x7fff001feffe = v2402;
    *(uint8_t*)0x7fff001feffd = v2403;
    *(uint8_t*)0x7fff001feffc = v2404;
    *(uint8_t*)0x7fff001feffb = v2405;
    *(uint8_t*)0x7fff001feffa = v2406;
    *(uint8_t*)0x7fff001feff9 = v2407;
    *(uint128_t*)0x7fff001feff8 = v8383;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t277;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2365;
    *(uint8_t*)0x7fff001fefe6 = v2366;
    *(uint8_t*)0x7fff001fefe5 = v2367;
    *(uint8_t*)0x7fff001fefe4 = v2368;
    *(uint8_t*)0x7fff001fefe3 = v2369;
    *(uint8_t*)0x7fff001fefe2 = v2370;
    *(uint8_t*)0x7fff001fefe1 = v2371;
    *(uint8_t*)0x7fff001fefdf = v2346;
    *(uint8_t*)0x7fff001fefde = v2347;
    *(uint8_t*)0x7fff001fefdd = v2348;
    *(uint8_t*)0x7fff001fefdc = v2349;
    *(uint8_t*)0x7fff001fefdb = v2350;
    *(uint8_t*)0x7fff001fefda = v2351;
    *(uint8_t*)0x7fff001fefd9 = v2352;
    *(uint128_t*)0x7fff001fefd8 = v8444;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t278;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2316;
    *(uint8_t*)0x7fff001fefc6 = v2317;
    *(uint8_t*)0x7fff001fefc5 = v2318;
    *(uint8_t*)0x7fff001fefc4 = v2319;
    *(uint8_t*)0x7fff001fefc3 = v2320;
    *(uint8_t*)0x7fff001fefc2 = v2321;
    *(uint8_t*)0x7fff001fefc1 = v2322;
    *(uint8_t*)0x7fff001fefbf = v6933;
    *(uint8_t*)0x7fff001fefbe = v6934;
    *(uint8_t*)0x7fff001fefbd = v6935;
    *(uint8_t*)0x7fff001fefbc = v6936;
    *(uint8_t*)0x7fff001fefbb = v6937;
    *(uint8_t*)0x7fff001fefba = v6938;
    *(uint8_t*)0x7fff001fefb9 = v6939;
    *(uint128_t*)0x7fff001fefb8 = v8505;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t279;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v6772;
    *(uint8_t*)0x7fff001fefb6 = v6773;
    *(uint8_t*)0x7fff001fefb5 = v6774;
    *(uint8_t*)0x7fff001fefb4 = v6775;
    *(uint8_t*)0x7fff001fefb3 = v6776;
    *(uint8_t*)0x7fff001fefb2 = v6777;
    *(uint8_t*)0x7fff001fefb1 = v6778;
    *(uint8_t*)0x7fff001fefaf = v2275;
    *(uint8_t*)0x7fff001fefae = v2276;
    *(uint8_t*)0x7fff001fefad = v2277;
    *(uint8_t*)0x7fff001fefac = v2278;
    *(uint8_t*)0x7fff001fefab = v2279;
    *(uint8_t*)0x7fff001fefaa = v2280;
    *(uint8_t*)0x7fff001fefa9 = v2281;
    *(uint128_t*)0x7fff001fefa8 = v8536;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x7f;
    *(uint8_t*)0x7fff001fef8a = 0xff;
    *(uint8_t*)0x7fff001fef89 = 0xb6;
    *(uint128_t*)0x7fff001fef88 = 0x17fffb669;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t280;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2165;
    *(uint8_t*)0x7fff001fef76 = v2166;
    *(uint8_t*)0x7fff001fef75 = v2167;
    *(uint8_t*)0x7fff001fef74 = v2168;
    *(uint8_t*)0x7fff001fef73 = v2169;
    *(uint8_t*)0x7fff001fef72 = v2170;
    *(uint8_t*)0x7fff001fef71 = v2171;
    *(uint8_t*)0x7fff001fef6f = v2146;
    *(uint8_t*)0x7fff001fef6e = v2147;
    *(uint8_t*)0x7fff001fef6d = v2148;
    *(uint8_t*)0x7fff001fef6c = v2149;
    *(uint8_t*)0x7fff001fef6b = v2150;
    *(uint8_t*)0x7fff001fef6a = v2151;
    *(uint8_t*)0x7fff001fef69 = v2152;
    *(uint128_t*)0x7fff001fef68 = v8657;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x2;
    *(uint128_t*)0x7fff001fef38 = 0xc9840c6fda8c94ec;

    // 0x1801bfb5c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef38 = v8802;

    // 0x1801bfb6d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0df = 0x21;
    *(uint8_t*)0x7fff001ff0de = 0xd9;
    *(uint8_t*)0x7fff001ff0dd = 0xcc;
    *(uint8_t*)0x7fff001ff0dc = 0xa6;
    *(uint8_t*)0x7fff001ff0db = 0x5d;
    *(uint8_t*)0x7fff001ff0da = 0x90;
    *(uint8_t*)0x7fff001ff0d9 = 0x3c;
    *(uint64_t*)0x7fff001ff0d8 = v8823;

    // 0x18056da0b: push rbp
    *(uint8_t*)0x7fff001fef27 = t281;
    *(uint8_t*)0x7fff001fef26 = t282;
    *(uint8_t*)0x7fff001fef25 = t283;
    *(uint8_t*)0x7fff001fef24 = t284;
    *(uint8_t*)0x7fff001fef23 = t285;
    *(uint8_t*)0x7fff001fef22 = t286;
    *(uint8_t*)0x7fff001fef21 = t287;
    *(uint64_t*)0x7fff001fef20 = v7962;

    // 0x18056db4f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf6349b985c7dd6a7;

    // 0x18056db67: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xf080a8d3d390ca95;

    // 0x18056db6e: mov qword ptr [rsp + 0x10], rsi
    *(uint64_t*)0x7fff001fee80 = v9262;

    // 0x18056db7f: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xf080a8d3d390ca96;

    // 0x18056db96: mov qword ptr [rsp + 0x40], rcx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v9309;

    // 0x18056dc9b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd9907228248963c;

    // 0x18056dcb2: mov qword ptr [rsp + 0x20], r9
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v9624;

    // 0x18056dce6: mov qword ptr [rsp + 0xa8], r11
    *(uint8_t*)0x7fff001fef1f = 0xc2;
    *(uint8_t*)0x7fff001fef1e = 0xd5;
    *(uint8_t*)0x7fff001fef1d = 0xe6;
    *(uint8_t*)0x7fff001fef1c = 0x5d;
    *(uint8_t*)0x7fff001fef1b = 0x9a;
    *(uint8_t*)0x7fff001fef1a = 0x9b;
    *(uint8_t*)0x7fff001fef19 = 0x90;
    *(uint64_t*)0x7fff001fef18 = v9695;

    // 0x18056dd12: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xb809bd6a8e942b33;

    // 0x18056dd15: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fee77 = 0x1;

    // 0x18056dd24: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xb809bd6a8e942b34;

    // 0x18056ddbd: mov qword ptr [rsp + 0x98], rcx
    *(uint8_t*)0x7fff001fef0f = 0xf;
    *(uint8_t*)0x7fff001fef0e = 0xf3;
    *(uint8_t*)0x7fff001fef0d = 0x66;
    *(uint8_t*)0x7fff001fef0c = 0x65;
    *(uint8_t*)0x7fff001fef0b = 0x9f;
    *(uint8_t*)0x7fff001fef0a = 0xe6;
    *(uint8_t*)0x7fff001fef09 = 0xfe;
    *(uint64_t*)0x7fff001fef08 = v9930;

    // 0x18056dddc: mov qword ptr [rsp + 0xa0], rsi
    *(uint8_t*)0x7fff001fef17 = 0xe2;
    *(uint8_t*)0x7fff001fef16 = 0x6f;
    *(uint8_t*)0x7fff001fef15 = 0x6c;
    *(uint8_t*)0x7fff001fef14 = 0x14;
    *(uint8_t*)0x7fff001fef13 = 0xf4;
    *(uint8_t*)0x7fff001fef12 = 0x3b;
    *(uint8_t*)0x7fff001fef11 = 0xd8;
    *(uint64_t*)0x7fff001fef10 = v9970;

    // 0x18056ddf8: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v10007;

    // 0x18056de4a: mov qword ptr [rsp + 0x88], rcx
    *(uint8_t*)0x7fff001feeff = 0x52;
    *(uint8_t*)0x7fff001feefe = 0xb8;
    *(uint8_t*)0x7fff001feefd = 0xa7;
    *(uint8_t*)0x7fff001feefc = 0x12;
    *(uint8_t*)0x7fff001feefb = 0x6a;
    *(uint8_t*)0x7fff001feefa = 0xdb;
    *(uint8_t*)0x7fff001feef9 = 0x50;
    *(uint64_t*)0x7fff001feef8 = v10102;

    // 0x18056de61: mov qword ptr [rsp + 0x30], rdi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v10126;

    // 0x18056de92: mov qword ptr [rsp + 0x90], r9
    *(uint8_t*)0x7fff001fef07 = 0xd;
    *(uint8_t*)0x7fff001fef06 = 0x71;
    *(uint8_t*)0x7fff001fef05 = 0x36;
    *(uint8_t*)0x7fff001fef04 = 0x25;
    *(uint8_t*)0x7fff001fef03 = 0x12;
    *(uint8_t*)0x7fff001fef02 = 0x8b;
    *(uint8_t*)0x7fff001fef01 = 0x8d;
    *(uint64_t*)0x7fff001fef00 = v10193;

    // 0x18056debe: cmp rbp, rax
    *(bytes<0>*)<sym> = 0x71fd8dcddcc7c287;

    // 0x18056dec1: setb byte ptr [rsp + 6]
    *(uint8_t*)0x7fff001fee76 = 0x1;

    // 0x18056ded0: cmp rbp, rax
    *(bytes<0>*)<sym> = 0x71fd8dcddcc7c288;

    // 0x18056df98: mov qword ptr [rsp + 0x18], r10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v10483;

    // 0x18056dfb8: mov qword ptr [rsp + 0x80], r15
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v9375;

    // 0x18056dfef: cmp r15, rax
    *(bytes<0>*)<sym> = 0x752fe819fd63c17c;

    // 0x18056e052: mov qword ptr [rsp + 0x78], rax
    *(uint8_t*)0x7fff001feeef = 0x64;
    *(uint8_t*)0x7fff001feeee = 0xf2;
    *(uint8_t*)0x7fff001feeed = 0xb9;
    *(uint8_t*)0x7fff001feeec = 0xe8;
    *(uint8_t*)0x7fff001feeeb = 0x73;
    *(uint8_t*)0x7fff001feeea = 0xf;
    *(uint8_t*)0x7fff001feee9 = 0x6e;
    *(uint64_t*)0x7fff001feee8 = v10714;

    // 0x18056e06a: mov qword ptr [rsp + 0x28], r10
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v10610;

    // 0x18056e079: mov qword ptr [rsp + 0x70], rax
    *(uint8_t*)0x7fff001feee7 = 0xe2;
    *(uint8_t*)0x7fff001feee6 = 0x1b;
    *(uint8_t*)0x7fff001feee5 = 0x95;
    *(uint8_t*)0x7fff001feee4 = 0x9b;
    *(uint8_t*)0x7fff001feee3 = 0xf;
    *(uint8_t*)0x7fff001feee2 = 0x74;
    *(uint8_t*)0x7fff001feee1 = 0x99;
    *(uint64_t*)0x7fff001feee0 = v10768;

    // 0x18056e084: mov qword ptr [rsp + 8], r8
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v10789;

    // 0x18056e0ba: mov qword ptr [rsp + 0x48], rbp
    *(uint8_t*)0x7fff001feebf = 0x21;
    *(uint8_t*)0x7fff001feebe = 0xd9;
    *(uint8_t*)0x7fff001feebd = 0xcc;
    *(uint8_t*)0x7fff001feebc = 0xa6;
    *(uint8_t*)0x7fff001feebb = 0x5d;
    *(uint8_t*)0x7fff001feeba = 0x90;
    *(uint8_t*)0x7fff001feeb9 = 0x3c;
    *(uint64_t*)0x7fff001feeb8 = v9195;

    // 0x18056e0e2: mov qword ptr [rsp + 0x68], rsi
    *(uint8_t*)0x7fff001feedf = t288;
    *(uint8_t*)0x7fff001feede = t289;
    *(uint8_t*)0x7fff001feedd = t290;
    *(uint8_t*)0x7fff001feedc = t291;
    *(uint8_t*)0x7fff001feedb = t292;
    *(uint8_t*)0x7fff001feeda = t293;
    *(uint8_t*)0x7fff001feed9 = t294;
    *(uint64_t*)0x7fff001feed8 = v10912;

    // 0x18056e0f9: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001feec7 = t295;
    *(uint8_t*)0x7fff001feec6 = t296;
    *(uint8_t*)0x7fff001feec5 = t297;
    *(uint8_t*)0x7fff001feec4 = t298;
    *(uint8_t*)0x7fff001feec3 = t299;
    *(uint8_t*)0x7fff001feec2 = t300;
    *(uint8_t*)0x7fff001feec1 = t301;
    *(uint64_t*)0x7fff001feec0 = v10935;

    // 0x18056e106: mov qword ptr [rsp + 0x60], rax
    *(uint8_t*)0x7fff001feed7 = t302;
    *(uint8_t*)0x7fff001feed6 = t303;
    *(uint8_t*)0x7fff001feed5 = t304;
    *(uint8_t*)0x7fff001feed4 = t305;
    *(uint8_t*)0x7fff001feed3 = t306;
    *(uint8_t*)0x7fff001feed2 = t307;
    *(uint8_t*)0x7fff001feed1 = t308;
    *(uint64_t*)0x7fff001feed0 = v10948;

    // 0x18056e11b: mov qword ptr [rsp + 0x10], rax
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v10963;

    // 0x18056e128: mov qword ptr [rsp + 0x58], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10976;

    // 0x18056e12d: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fef3f = 0xe2;
    *(uint8_t*)0x7fff001fef3e = 0x1b;
    *(uint8_t*)0x7fff001fef3d = 0x95;
    *(uint8_t*)0x7fff001fef3c = 0x9b;
    *(uint8_t*)0x7fff001fef3b = 0xf;
    *(uint8_t*)0x7fff001fef3a = 0x74;
    *(uint8_t*)0x7fff001fef39 = 0x99;
    *(uint64_t*)0x7fff001fef38 = v10776;

    // 0x18056e2ba: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v11021;

    // 0x18056e2c4: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fef77 = t309;
    *(uint8_t*)0x7fff001fef76 = t310;
    *(uint8_t*)0x7fff001fef75 = t311;
    *(uint8_t*)0x7fff001fef74 = t312;
    *(uint8_t*)0x7fff001fef73 = t313;
    *(uint8_t*)0x7fff001fef72 = t314;
    *(uint8_t*)0x7fff001fef71 = t315;
    *(uint64_t*)0x7fff001fef70 = v11511;

    // 0x18056e2c9: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001fefb7 = t316;
    *(uint8_t*)0x7fff001fefb6 = t317;
    *(uint8_t*)0x7fff001fefb5 = t318;
    *(uint8_t*)0x7fff001fefb4 = t319;
    *(uint8_t*)0x7fff001fefb3 = t320;
    *(uint8_t*)0x7fff001fefb2 = t321;
    *(uint8_t*)0x7fff001fefb1 = t322;
    *(uint64_t*)0x7fff001fefb0 = v11136;

    // 0x18056e2ce: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001fefbf = t323;
    *(uint8_t*)0x7fff001fefbe = t324;
    *(uint8_t*)0x7fff001fefbd = t325;
    *(uint8_t*)0x7fff001fefbc = t326;
    *(uint8_t*)0x7fff001fefbb = t327;
    *(uint8_t*)0x7fff001fefba = t328;
    *(uint8_t*)0x7fff001fefb9 = t329;
    *(uint64_t*)0x7fff001fefb8 = v11291;

    // 0x18056e2d6: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v11345;

    // 0x18056e2de: mov qword ptr [r12 + 0xc8], r15
    *(uint8_t*)0x7fff001ff007 = t330;
    *(uint8_t*)0x7fff001ff006 = t331;
    *(uint8_t*)0x7fff001ff005 = t332;
    *(uint8_t*)0x7fff001ff004 = t333;
    *(uint8_t*)0x7fff001ff003 = t334;
    *(uint8_t*)0x7fff001ff002 = t335;
    *(uint8_t*)0x7fff001ff001 = t336;
    *(uint64_t*)0x7fff001ff000 = v11403;

    // 0x18056e2e6: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v11411;

    // 0x18056e2ee: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v11467;

    // 0x18056e3f2: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint64_t*)0x7fff001ff0a8 = v11801;

    // 0x18056e42f: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001ff0d7 = 0xc4;
    *(uint8_t*)0x7fff001ff0d6 = 0x29;
    *(uint8_t*)0x7fff001ff0d5 = 0xa9;
    *(uint8_t*)0x7fff001ff0d4 = 0xc3;
    *(uint8_t*)0x7fff001ff0d3 = 0x7f;
    *(uint8_t*)0x7fff001ff0d2 = 0x4;
    *(uint8_t*)0x7fff001ff0d1 = 0x4d;
    *(uint64_t*)0x7fff001ff0d0 = v11892;

    // 0x1803caff7: call 0x180390039
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x1;
    *(uint8_t*)0x7fff001fef33 = 0x80;
    *(uint8_t*)0x7fff001fef32 = 0x3c;
    *(uint8_t*)0x7fff001fef31 = 0xaf;
    *(uint64_t*)0x7fff001fef30 = 0x1803caffc;
```
