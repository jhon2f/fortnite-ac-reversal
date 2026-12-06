# Devirtualized pseudocode — chain driver_14041c5af

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041c5af` |
| seed | `0x6705fe2927e3164` |
| insns_emulated | `3526` |
| expected_insns | `848` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cef62` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 837 |
| raw mem_writes | 6314 |
| stmts after lifting | 2067 |
| constant-only writes before fold | 1299 |
| constant-only writes after fold  | 1299 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 675 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cef64
```

## CSE common sub-expressions

```
    t1 = (v5077 ^ v5073)
    t2 = (v5079 * v5073)
    t3 = (v5090 >> 0x3c)
    t4 = (v5099 >> 0x20)
    t5 = (v5101 >> (zext<64>(extract<7:0>(v5092)) & 0x3f))
    t6 = (v5108 ^ v5086)
    t7 = (v5160 * v5073)
    t8 = (v5173 ^ v5171)
    t9 = (v5175 * v5171)
   t10 = (v5186 >> 0x3c)
   t11 = (v5195 >> 0x20)
   t12 = (v5197 >> (zext<64>(extract<7:0>(v5188)) & 0x3f))
   t13 = (v5204 ^ v5182)
   t14 = (v5211 * v5171)
   t15 = (v5167 ^ v5218)
   t16 = (v5231 ^ v5229)
   t17 = (v5233 * v5229)
   t18 = (v5244 >> 0x3c)
   t19 = (v5253 >> 0x20)
   t20 = (v5255 >> (zext<64>(extract<7:0>(v5246)) & 0x3f))
   t21 = (v5269 ^ v5222)
   t22 = (v5262 ^ v5240)
   t23 = (v5278 * v5229)
   t24 = (v5285 ^ v5218)
   t25 = (v5296 ^ v5289)
   t26 = (v5298 | v5271)
   t27 = concat(0x8d8ed8, ((v5338 == 1) ? 0x1 : 0x0))
   t28 = (v5344 ^ v5342)
   t29 = (v5346 * v5342)
   t30 = (v5357 >> 0x3c)
   t31 = (v5366 >> 0x20)
   t32 = (v5368 >> (zext<64>(extract<7:0>(v5359)) & 0x3f))
   t33 = (v5375 ^ v5353)
   t34 = (v5399 * v5342)
   t35 = (v5406 ^ v5218)
   t36 = concat(0x0, ((v5434 == 1) ? 0x1 : 0x0))
   t37 = (v5462 ^ v5460)
   t38 = (v5464 * v5460)
   t39 = (v5475 >> 0x3c)
   t40 = (v5484 >> 0x20)
   t41 = (v5486 >> (zext<64>(extract<7:0>(v5477)) & 0x3f))
   t42 = (v5493 ^ v5471)
   t43 = (v5500 * v5460)
   t44 = (v5507 ^ v5218)
   t45 = (v5522 + v5511)
   t46 = (v5511 - v4614)
   t47 = (v5549 - v4718)
   t48 = (v5581 + v5573)
   t49 = (v5879 - v5877)
   t50 = (v5873 + v5889)
   t51 = (v5794 - v5895)
   t52 = (v5911 - v5877)
   t53 = (v5913 - v5889)
   t54 = (v5889 + v5877)
   t55 = (v6022 - v6015)
   t56 = (v6024 + v6032)
   t57 = (v6015 + v6042)
   t58 = (v6048 - v6055)
   t59 = (v6071 + v6063)
   t60 = (v6042 + v6081)
   t61 = (v6034 - v6085)
   t62 = -(v6055)
   t63 = (v6120 - v6081)
   t64 = (v6136 + v6032)
   t65 = (v6562 - v6555)
   t66 = (v6572 + v6564)
   t67 = (v6602 + v6596)
   t68 = (v6081 + v6055)
   t69 = (v6762 + v6754)
   t70 = (v7175 * v7173)
   t71 = (v7181 >> 0x20)
   t72 = (v7190 >> 0x3c)
   t73 = (v7183 >> (zext<64>(extract<7:0>(v7192)) & 0x3f))
   t74 = (v7199 ^ v7177)
   t75 = (v7206 * v7173)
   t76 = (v7213 ^ v7171)
   t77 = (v7224 * v7217)
   t78 = (v7230 ^ v7171)
   t79 = (v7232 ^ v7226)
   t80 = (v7246 * v7217)
   t81 = (v7252 ^ v7248)
   t82 = (v7261 * v7217)
   t83 = (v7267 - v7263)
   t84 = extract<63:56>(v2048)
   t85 = extract<55:48>(v2048)
   t86 = extract<47:40>(v2048)
   t87 = extract<39:32>(v2048)
   t88 = extract<31:24>(v2048)
   t89 = extract<23:16>(v2048)
   t90 = extract<15:8>(v2048)
   t91 = extract<63:56>(v2050)
   t92 = extract<55:48>(v2050)
   t93 = extract<47:40>(v2050)
   t94 = extract<39:32>(v2050)
   t95 = extract<31:24>(v2050)
   t96 = extract<23:16>(v2050)
   t97 = extract<15:8>(v2050)
   t98 = extract<63:56>(v2054)
   t99 = extract<55:48>(v2054)
  t100 = extract<47:40>(v2054)
  t101 = extract<39:32>(v2054)
  t102 = extract<31:24>(v2054)
  t103 = extract<23:16>(v2054)
  t104 = extract<15:8>(v2054)
  t105 = extract<63:56>(v2058)
  t106 = extract<55:48>(v2058)
  t107 = extract<47:40>(v2058)
  t108 = extract<39:32>(v2058)
  t109 = extract<31:24>(v2058)
  t110 = extract<23:16>(v2058)
  t111 = extract<15:8>(v2058)
  t112 = extract<63:56>(v2056)
  t113 = extract<55:48>(v2056)
  t114 = extract<47:40>(v2056)
  t115 = extract<39:32>(v2056)
  t116 = extract<31:24>(v2056)
  t117 = extract<23:16>(v2056)
  t118 = extract<15:8>(v2056)
  t119 = extract<63:56>(v2051)
  t120 = extract<55:48>(v2051)
  t121 = extract<47:40>(v2051)
  t122 = extract<39:32>(v2051)
  t123 = extract<31:24>(v2051)
  t124 = extract<23:16>(v2051)
  t125 = extract<15:8>(v2051)
  t126 = extract<63:56>(v2053)
  t127 = extract<55:48>(v2053)
  t128 = extract<47:40>(v2053)
  t129 = extract<39:32>(v2053)
  t130 = extract<31:24>(v2053)
  t131 = extract<23:16>(v2053)
  t132 = extract<15:8>(v2053)
  t133 = extract<63:56>(v2055)
  t134 = extract<55:48>(v2055)
  t135 = extract<47:40>(v2055)
  t136 = extract<39:32>(v2055)
  t137 = extract<31:24>(v2055)
  t138 = extract<23:16>(v2055)
  t139 = extract<15:8>(v2055)
  t140 = extract<63:56>(v2057)
  t141 = extract<55:48>(v2057)
  t142 = extract<47:40>(v2057)
  t143 = extract<39:32>(v2057)
  t144 = extract<31:24>(v2057)
  t145 = extract<23:16>(v2057)
  t146 = extract<15:8>(v2057)
  t147 = extract<63:56>(v2403)
  t148 = extract<55:48>(v2403)
  t149 = extract<47:40>(v2403)
  t150 = extract<39:32>(v2403)
  t151 = extract<31:24>(v2403)
  t152 = extract<23:16>(v2403)
  t153 = extract<15:8>(v2403)
  t154 = extract<63:56>(v2059)
  t155 = extract<55:48>(v2059)
  t156 = extract<47:40>(v2059)
  t157 = extract<39:32>(v2059)
  t158 = extract<31:24>(v2059)
  t159 = extract<23:16>(v2059)
  t160 = extract<15:8>(v2059)
  t161 = extract<63:56>(v2049)
  t162 = extract<55:48>(v2049)
  t163 = extract<47:40>(v2049)
  t164 = extract<39:32>(v2049)
  t165 = extract<31:24>(v2049)
  t166 = extract<23:16>(v2049)
  t167 = extract<15:8>(v2049)
  t168 = extract<63:56>(v2805)
  t169 = extract<55:48>(v2805)
  t170 = extract<47:40>(v2805)
  t171 = extract<39:32>(v2805)
  t172 = extract<31:24>(v2805)
  t173 = extract<23:16>(v2805)
  t174 = extract<15:8>(v2805)
  t175 = extract<63:56>(v2818)
  t176 = extract<55:48>(v2818)
  t177 = extract<47:40>(v2818)
  t178 = extract<39:32>(v2818)
  t179 = extract<31:24>(v2818)
  t180 = extract<23:16>(v2818)
  t181 = extract<15:8>(v2818)
  t182 = extract<63:56>(v2962)
  t183 = extract<55:48>(v2962)
  t184 = extract<47:40>(v2962)
  t185 = extract<39:32>(v2962)
  t186 = extract<31:24>(v2962)
  t187 = extract<23:16>(v2962)
  t188 = extract<15:8>(v2962)
  t189 = extract<63:56>(v3015)
  t190 = extract<55:48>(v3015)
  t191 = extract<47:40>(v3015)
  t192 = extract<39:32>(v3015)
  t193 = extract<31:24>(v3015)
  t194 = extract<23:16>(v3015)
  t195 = extract<15:8>(v3015)
  t196 = extract<63:56>(v3028)
  t197 = extract<55:48>(v3028)
  t198 = extract<47:40>(v3028)
  t199 = extract<39:32>(v3028)
  t200 = extract<31:24>(v3028)
  t201 = extract<23:16>(v3028)
  t202 = extract<15:8>(v3028)
  t203 = (v5419 - v5426)
  t204 = extract<63:56>(v5530)
  t205 = extract<55:48>(v5530)
  t206 = extract<47:40>(v5530)
  t207 = extract<39:32>(v5530)
  t208 = extract<31:24>(v5530)
  t209 = extract<23:16>(v5530)
  t210 = extract<15:8>(v5530)
  t211 = extract<63:56>(v5973)
  t212 = extract<55:48>(v5973)
  t213 = extract<47:40>(v5973)
  t214 = extract<39:32>(v5973)
  t215 = extract<31:24>(v5973)
  t216 = extract<23:16>(v5973)
  t217 = extract<15:8>(v5973)
  t218 = extract<63:56>(v5992)
  t219 = extract<55:48>(v5992)
  t220 = extract<47:40>(v5992)
  t221 = extract<39:32>(v5992)
  t222 = extract<31:24>(v5992)
  t223 = extract<23:16>(v5992)
  t224 = extract<15:8>(v5992)
  t225 = extract<63:56>(v6093)
  t226 = extract<55:48>(v6093)
  t227 = extract<47:40>(v6093)
  t228 = extract<39:32>(v6093)
  t229 = extract<31:24>(v6093)
  t230 = extract<23:16>(v6093)
  t231 = extract<15:8>(v6093)
  t232 = extract<63:56>(v6519)
  t233 = extract<55:48>(v6519)
  t234 = extract<47:40>(v6519)
  t235 = extract<39:32>(v6519)
  t236 = extract<31:24>(v6519)
  t237 = extract<23:16>(v6519)
  t238 = extract<15:8>(v6519)
  t239 = extract<63:56>(v6610)
  t240 = extract<55:48>(v6610)
  t241 = extract<47:40>(v6610)
  t242 = extract<39:32>(v6610)
  t243 = extract<31:24>(v6610)
  t244 = extract<23:16>(v6610)
  t245 = extract<15:8>(v6610)
  t246 = extract<63:56>(v6772)
  t247 = extract<55:48>(v6772)
  t248 = extract<47:40>(v6772)
  t249 = extract<39:32>(v6772)
  t250 = extract<31:24>(v6772)
  t251 = extract<23:16>(v6772)
  t252 = extract<15:8>(v6772)
  t253 = extract<63:56>(v6926)
  t254 = extract<55:48>(v6926)
  t255 = extract<47:40>(v6926)
  t256 = extract<39:32>(v6926)
  t257 = extract<31:24>(v6926)
  t258 = extract<23:16>(v6926)
  t259 = extract<15:8>(v6926)
  t260 = extract<63:56>(v7067)
  t261 = extract<55:48>(v7067)
  t262 = extract<47:40>(v7067)
  t263 = extract<39:32>(v7067)
  t264 = extract<31:24>(v7067)
  t265 = extract<23:16>(v7067)
  t266 = extract<15:8>(v7067)
  t267 = extract<63:56>(v7099)
  t268 = extract<55:48>(v7099)
  t269 = extract<47:40>(v7099)
  t270 = extract<39:32>(v7099)
  t271 = extract<31:24>(v7099)
  t272 = extract<23:16>(v7099)
  t273 = extract<15:8>(v7099)
  t274 = extract<63:56>(v7097)
  t275 = extract<55:48>(v7097)
  t276 = extract<47:40>(v7097)
  t277 = extract<39:32>(v7097)
  t278 = extract<31:24>(v7097)
  t279 = extract<23:16>(v7097)
  t280 = extract<15:8>(v7097)
  t281 = extract<7:0>(v7263)
  t282 = (0x2 * extract<7:0>(v7263))
  t283 = (0x3 * extract<7:0>(v7263))
  t284 = (0x4 * extract<7:0>(v7263))
  t285 = (0x5 * extract<7:0>(v7263))
  t286 = (0x6 * extract<7:0>(v7263))
  t287 = (0x7 * extract<7:0>(v7263))
  t288 = (0x8 * extract<7:0>(v7263))
  t289 = (0x9 * extract<7:0>(v7263))
  t290 = (0xa * extract<7:0>(v7263))
  t291 = (0xb * extract<7:0>(v7263))
  t292 = (0xc * extract<7:0>(v7263))
  t293 = (0xd * extract<7:0>(v7263))
  t294 = (0xe * extract<7:0>(v7263))
  t295 = (0xf * extract<7:0>(v7263))
  t296 = (0x10 * extract<7:0>(v7263))
  t297 = (0x11 * extract<7:0>(v7263))
  t298 = (0x12 * extract<7:0>(v7263))
  t299 = (0x13 * extract<7:0>(v7263))
  t300 = (0x14 * extract<7:0>(v7263))
  t301 = (0x15 * extract<7:0>(v7263))
  t302 = (0x16 * extract<7:0>(v7263))
  t303 = (0x17 * extract<7:0>(v7263))
  t304 = (0x18 * extract<7:0>(v7263))
  t305 = (0x19 * extract<7:0>(v7263))
  t306 = (0x1a * extract<7:0>(v7263))
  t307 = (0x1b * extract<7:0>(v7263))
  t308 = (0x1c * extract<7:0>(v7263))
  t309 = (0x1d * extract<7:0>(v7263))
  t310 = (0x1e * extract<7:0>(v7263))
  t311 = (0x1f * extract<7:0>(v7263))
  t312 = (0x20 * extract<7:0>(v7263))
  t313 = (0x21 * extract<7:0>(v7263))
  t314 = (0x22 * extract<7:0>(v7263))
  t315 = (0x23 * extract<7:0>(v7263))
  t316 = (0x24 * extract<7:0>(v7263))
  t317 = (0x25 * extract<7:0>(v7263))
  t318 = (0x26 * extract<7:0>(v7263))
  t319 = (0x27 * extract<7:0>(v7263))
  t320 = (0x28 * extract<7:0>(v7263))
  t321 = (0x29 * extract<7:0>(v7263))
  t322 = (0x2a * extract<7:0>(v7263))
  t323 = (0x2b * extract<7:0>(v7263))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ec087b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ea1a83: mov rbp, rsp
    rbp = v2770;

    // 0x140ea1a8d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140ea1a98: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140ea1aa4: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140ea1ab9: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140ea1ac1: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140ea1b03: mov r8, rsi
    r8 = v2904;

    // 0x140ea1b0d: mov rdi, rdx
    rdi = v2844;

    // 0x140ea1b1e: mov rdx, rax
    rdx = v2940;

    // 0x140ea1b31: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140ea1b3a: imul rsi, r8
    rsi = v2954;

    // 0x140ea1b41: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140ea1b4d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140ea1b64: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140ea1b73: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140ea1b8d: mov rsi, rdx
    rsi = v3000;

    // 0x140ea1ba2: mov r13, rdx
    r13 = v3073;

    // 0x140ea1bba: mov rdx, rdi
    rdx = v2927;

    // 0x140ea1be7: mov rcx, r11
    rcx = v3147;

    // 0x140ea1bed: mov r8, rdx
    r8 = v3138;

    // 0x140ea1c0b: mov rdx, rsi
    rdx = v3054;

    // 0x140ea1c0e: xor rdx, rbx
    rdx = v3188;

    // 0x140ea1c15: mov rcx, rdx
    rcx = v3199;

    // 0x140ea1c1c: mov r10, rdx
    r10 = v3199;

    // 0x140ea1c3a: mov r12, rsi
    r12 = v3054;

    // 0x140ea1c3d: xor r12, r14
    r12 = v3235;

    // 0x140ea1c44: mov rcx, r12
    rcx = v3257;

    // 0x140ea1c4b: mov r9, r12
    r9 = v3257;

    // 0x140ea1c6d: mov r14, rsi
    r14 = v3054;

    // 0x140ea1c74: xor r14, rbx
    r14 = v3308;

    // 0x140ea1c7b: mov rcx, r14
    rcx = v3330;

    // 0x140ea1c82: mov r12, r14
    r12 = v3330;

    // 0x140ea1cb6: or r10, rcx
    r10 = v3361;

    // 0x140ea1cc6: mov r14, rsi
    r14 = v3054;

    // 0x140ea1cc9: xor r14, r10
    r14 = v3415;

    // 0x140ea1cd0: mov rcx, r14
    rcx = v3426;

    // 0x140ea1cd7: mov r12, r14
    r12 = v3426;

    // 0x140ea1cf8: mov rsi, qword ptr [rdi + rax]
    rsi = v3000;

    // 0x140ea1d0d: imul r15, rax
    r15 = v3180;

    // 0x140ea1d1b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2846;

    // 0x140ea1d5d: mov r11, rsi
    r11 = v3483;

    // 0x140ea1d60: xor r11, rdi
    r11 = v3569;

    // 0x140ea1d67: mov rcx, r11
    rcx = v3580;

    // 0x140ea1d6e: mov rdx, r11
    rdx = v3580;

    // 0x140ea1d82: mov rax, rsi
    rax = v3483;

    // 0x140ea1d85: xor rax, rbx
    rax = v3609;

    // 0x140ea1d8c: mov rcx, rax
    rcx = v3620;

    // 0x140ea1d93: mov r12, rax
    r12 = v3620;

    // 0x140ea1dc9: mov r11, rsi
    r11 = v3483;

    // 0x140ea1dcc: xor r11, rdi
    r11 = v3687;

    // 0x140ea1dd3: mov rcx, r11
    rcx = v3709;

    // 0x140ea1dda: mov rbx, r11
    rbx = v3709;

    // 0x140ea1dff: mov r12, qword ptr [rbp - 0x30]
    r12 = v2904;

    // 0x140ea1e03: imul r10, r12
    r10 = v3534;

    // 0x140ea1e09: or rcx, rax
    rcx = v3680;

    // 0x140ea1e1a: xor rsi, rax
    rsi = v3798;

    // 0x140ea1e21: mov rcx, rsi
    rcx = v3807;

    // 0x140ea1e28: mov rbx, rsi
    rbx = v3807;

    // 0x140ea1e53: mov rcx, rax
    rcx = v3868;

    // 0x140ea1e6d: imul r8, rcx
    r8 = v3561;

    // 0x140ea1e74: mov rcx, qword ptr [rbp - 8]
    rcx = v3138;

    // 0x140ea1e82: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3073;

    // 0x140ea1e8a: add rcx, rax
    rcx = v3944;

    // 0x140ea1e9b: mov r10, qword ptr [rbp - 0x48]
    r10 = v2846;

    // 0x140ea1ebf: imul rdx, r12
    rdx = v4007;

    // 0x140ea1ec3: mov r14, r12
    r14 = v3776;

    // 0x140ea1f01: mov r12, rsi
    r12 = v3952;

    // 0x140ea1f04: add rcx, rdi
    rcx = v4074;

    // 0x140ea1f15: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3054;

    // 0x140ea1f19: mov rdx, rdi
    rdx = v4109;

    // 0x140ea1f1c: xor rdx, rax
    rdx = v4107;

    // 0x140ea1f23: mov rcx, rdx
    rcx = v4120;

    // 0x140ea1f2a: mov rsi, rdx
    rsi = v4120;

    // 0x140ea1f41: mov r8, rdi
    r8 = v4109;

    // 0x140ea1f44: mov r15, rdi
    r15 = v4109;

    // 0x140ea1f47: xor r8, rdx
    r8 = v4156;

    // 0x140ea1f4e: mov rcx, r8
    rcx = v4169;

    // 0x140ea1f55: mov rdi, r8
    rdi = v4169;

    // 0x140ea1f66: mov r9, rsi
    r9 = v4202;

    // 0x140ea1f81: mov rsi, r15
    rsi = v4160;

    // 0x140ea1f84: xor rsi, rdx
    rsi = v4233;

    // 0x140ea1f8b: mov rcx, rsi
    rcx = v4244;

    // 0x140ea1f92: mov rax, rsi
    rax = v4244;

    // 0x140ea1fb0: mov rsi, r15
    rsi = v4160;

    // 0x140ea1fb3: xor rsi, rdx
    rsi = v4291;

    // 0x140ea1fba: mov rcx, rsi
    rcx = v4302;

    // 0x140ea1fc1: mov r8, rsi
    r8 = v4302;

    // 0x140ea1ffc: imul rdx, qword ptr [rbp - 0x88]
    rdx = v4369;

    // 0x140ea2017: mov r8, r15
    r8 = v4160;

    // 0x140ea201a: xor r8, rsi
    r8 = v4397;

    // 0x140ea2021: mov rcx, r8
    rcx = v4408;

    // 0x140ea2028: mov r9, r8
    r9 = v4408;

    // 0x140ea204f: mov r11, rsi
    r11 = v4472;

    // 0x140ea205c: mov r8, r15
    r8 = v4160;

    // 0x140ea205f: xor r8, rsi
    r8 = v4476;

    // 0x140ea2066: mov rcx, r8
    rcx = v4487;

    // 0x140ea206d: mov r9, r8
    r9 = v4487;

    // 0x140ea20a6: mov r8, r15
    r8 = v4160;

    // 0x140ea20a9: xor r8, rsi
    r8 = v4574;

    // 0x140ea20b0: mov rcx, r8
    rcx = v4585;

    // 0x140ea20b7: mov rdi, r8
    rdi = v4585;

    // 0x140ea20c1: add rax, rdx
    rax = v4377;

    // 0x140ea20d5: mov r8, r15
    r8 = v4160;

    // 0x140ea20d8: mov r9, r15
    r9 = v4160;

    // 0x140ea20db: xor r8, rsi
    r8 = v4633;

    // 0x140ea20e2: mov rcx, r8
    rcx = v4646;

    // 0x140ea20e9: mov rdx, r8
    rdx = v4646;

    // 0x140ea20fa: mov r15, r10
    r15 = v3979;

    // 0x140ea2114: imul r13, rcx
    r13 = v4710;

    // 0x140ea213e: mov rdi, r9
    rdi = v4637;

    // 0x140ea2141: mov r10, r9
    r10 = v4637;

    // 0x140ea2144: xor rdi, rsi
    rdi = v4758;

    // 0x140ea214b: mov rcx, rdi
    rcx = v4771;

    // 0x140ea2152: mov r9, rdi
    r9 = v4771;

    // 0x140ea2190: mov rdi, r10
    rdi = v4762;

    // 0x140ea2193: mov r11, r10
    r11 = v4762;

    // 0x140ea2196: xor rdi, rsi
    rdi = v4856;

    // 0x140ea219d: mov rcx, rdi
    rcx = v4869;

    // 0x140ea21a4: mov r8, rdi
    r8 = v4869;

    // 0x140ea21b5: mov rdi, r14
    rdi = v4019;

    // 0x140ea21df: mov r10, r9
    r10 = v4962;

    // 0x140ea21f0: mov r8, r11
    r8 = v4860;

    // 0x140ea21f3: xor r8, rdi
    r8 = v4968;

    // 0x140ea21fa: mov rcx, r8
    rcx = v4979;

    // 0x140ea2201: mov r9, r8
    r9 = v4979;

    // 0x140ea2223: mov rdx, r9
    rdx = v5037;

    // 0x140ea2236: mov r14, qword ptr [rbp - 0x20]
    r14 = v2962;

    // 0x140ea223a: mov r8, r14
    r8 = v5075;

    // 0x140ea223d: xor r8, rsi
    r8 = t1;

    // 0x140ea2240: imul r8, rsi
    r8 = t2;

    // 0x140ea2244: mov rcx, r8
    rcx = v5086;

    // 0x140ea2247: shr rcx, 0x3c
    rcx = t3;

    // 0x140ea224b: mov rdi, r8
    rdi = v5086;

    // 0x140ea224e: shr rdi, 0x20
    rdi = t4;

    // 0x140ea2252: shr rdi, cl
    rdi = t5;

    // 0x140ea2266: lea rcx, [r9 + r13]
    rcx = v4718;

    // 0x140ea227e: xor rdi, r8
    rdi = t6;

    // 0x140ea2281: imul rdi, rsi
    rdi = t7;

    // 0x140ea228f: mov r8, r14
    r8 = v5075;

    // 0x140ea2292: xor r8, rsi
    r8 = t8;

    // 0x140ea2295: imul r8, rsi
    r8 = t9;

    // 0x140ea2299: mov rcx, r8
    rcx = v5182;

    // 0x140ea229c: shr rcx, 0x3c
    rcx = t10;

    // 0x140ea22a0: mov rdx, r8
    rdx = v5182;

    // 0x140ea22a3: shr rdx, 0x20
    rdx = t11;

    // 0x140ea22a7: shr rdx, cl
    rdx = t12;

    // 0x140ea22aa: xor rdx, r8
    rdx = t13;

    // 0x140ea22ad: imul rdx, rsi
    rdx = t14;

    // 0x140ea22b1: xor rdi, rdx
    rdi = t15;

    // 0x140ea22be: mov r8, r14
    r8 = v5075;

    // 0x140ea22c1: xor r8, rsi
    r8 = t16;

    // 0x140ea22c4: imul r8, rsi
    r8 = t17;

    // 0x140ea22c8: mov rcx, r8
    rcx = v5240;

    // 0x140ea22cb: shr rcx, 0x3c
    rcx = t18;

    // 0x140ea22cf: mov r11, r8
    r11 = v5240;

    // 0x140ea22d2: shr r11, 0x20
    r11 = t19;

    // 0x140ea22d6: shr r11, cl
    r11 = t20;

    // 0x140ea22e3: xor rcx, rdi
    rcx = t21;

    // 0x140ea22e6: xor r11, r8
    r11 = t22;

    // 0x140ea22e9: imul r11, rsi
    r11 = t23;

    // 0x140ea22ed: xor r11, rdx
    r11 = t24;

    // 0x140ea22fa: xor rsi, r11
    rsi = t25;

    // 0x140ea2300: mov r15, r12
    r15 = v4086;

    // 0x140ea2311: or rsi, rcx
    rsi = t26;

    // 0x140ea2314: sete bl
    rbx = t27;

    // 0x140ea2321: mov rdi, r14
    rdi = v5075;

    // 0x140ea2324: xor rdi, rsi
    rdi = t28;

    // 0x140ea2327: imul rdi, rsi
    rdi = t29;

    // 0x140ea232b: mov rcx, rdi
    rcx = v5353;

    // 0x140ea232e: shr rcx, 0x3c
    rcx = t30;

    // 0x140ea2332: mov r8, rdi
    r8 = v5353;

    // 0x140ea2335: shr r8, 0x20
    r8 = t31;

    // 0x140ea2339: shr r8, cl
    r8 = t32;

    // 0x140ea2346: mov r11, qword ptr [rbp - 8]
    r11 = v3958;

    // 0x140ea234a: mov r12, qword ptr [rbp - 0x58]
    r12 = v4088;

    // 0x140ea2352: xor r8, rdi
    r8 = t33;

    // 0x140ea2355: imul r8, rsi
    r8 = t34;

    // 0x140ea235c: mov r12, r15
    r12 = v5307;

    // 0x140ea235f: xor r8, rdx
    r8 = t35;

    // 0x140ea2374: sete sil
    rsi = t36;

    // 0x140ea238b: mov rdi, r14
    rdi = v5075;

    // 0x140ea238e: xor rdi, rsi
    rdi = t37;

    // 0x140ea2391: imul rdi, rsi
    rdi = t38;

    // 0x140ea2395: mov rcx, rdi
    rcx = v5471;

    // 0x140ea2398: shr rcx, 0x3c
    rcx = t39;

    // 0x140ea239c: mov r14, rdi
    r14 = v5471;

    // 0x140ea239f: shr r14, 0x20
    r14 = t40;

    // 0x140ea23a3: shr r14, cl
    r14 = t41;

    // 0x140ea23a6: xor r14, rdi
    r14 = t42;

    // 0x140ea23a9: imul r14, rsi
    r14 = t43;

    // 0x140ea23ad: xor r14, rdx
    r14 = t44;

    // 0x140ea23ba: mov r11, qword ptr [rbp - 0x90]
    r11 = v2792;

    // 0x140ea23c4: add rcx, r14
    rcx = t45;

    // 0x140ea23cb: sub r14, rax
    r14 = t46;

    // 0x140ea23ce: sub r14, r13
    r14 = t47;

    // 0x140ea23d1: sub r14, r9
    r14 = v5557;

    // 0x140ea23d4: sub r14, r10
    r14 = v5565;

    // 0x140ea23e1: add rsi, r14
    rsi = t48;

    // 0x140ea23ee: mov r8, qword ptr [rbp - 0x40]
    r8 = v3483;

    // 0x140ea23f2: xor r8, rdi
    r8 = v5591;

    // 0x140ea23f9: mov rcx, r8
    rcx = v5602;

    // 0x140ea2400: mov rdx, r8
    rdx = v5602;

    // 0x140ea240a: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3868;

    // 0x140ea2420: mov rcx, rdx
    rcx = v5662;

    // 0x140ea2429: sub rcx, r9
    rcx = v5679;

    // 0x140ea2431: sub rcx, r10
    rcx = v5687;

    // 0x140ea2434: sub rcx, rsi
    rcx = v5699;

    // 0x140ea244b: add rax, r10
    rax = v5733;

    // 0x140ea244e: add rax, rsi
    rax = v5741;

    // 0x140ea2462: add rcx, rdi
    rcx = v5759;

    // 0x140ea2469: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2805;

    // 0x140ea2470: mov r10, qword ptr [rbp - 0x78]
    r10 = v3054;

    // 0x140ea2474: sub r8, r10
    r8 = v5790;

    // 0x140ea2477: mov r11, qword ptr [rbp - 0x38]
    r11 = v4690;

    // 0x140ea247b: mov r9, r11
    r9 = v5802;

    // 0x140ea247e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5316;

    // 0x140ea2482: or r9, rbx
    r9 = v5804;

    // 0x140ea2485: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3489;

    // 0x140ea248f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4516;

    // 0x140ea2493: or r9, rcx
    r9 = v5817;

    // 0x140ea24a0: imul rax, rsi
    rax = v5833;

    // 0x140ea24b9: or rcx, rsi
    rcx = v5815;

    // 0x140ea24bc: mov rsi, rcx
    rsi = v5864;

    // 0x140ea24bf: imul rsi, r8
    rsi = v5794;

    // 0x140ea24c3: lea rdi, [r10 + rsi]
    rdi = v5873;

    // 0x140ea24c7: mov r10, qword ptr [rbp - 0x98]
    r10 = v3015;

    // 0x140ea24ce: sub r10, rdi
    r10 = t49;

    // 0x140ea24d1: imul r10, r11
    r10 = v5881;

    // 0x140ea24d5: mov r12, r11
    r12 = v5802;

    // 0x140ea24d8: add rsi, r10
    rsi = t50;

    // 0x140ea24db: sub r8, rsi
    r8 = t51;

    // 0x140ea24de: mov r11, qword ptr [rbp - 0x70]
    r11 = v2831;

    // 0x140ea24e2: sub r11, rdi
    r11 = t52;

    // 0x140ea24e5: sub r11, r10
    r11 = t53;

    // 0x140ea24e8: add r10, rdi
    r10 = t54;

    // 0x140ea24eb: mov rsi, r8
    rsi = v5903;

    // 0x140ea24ee: mov r15, qword ptr [rbp - 0x30]
    r15 = v5008;

    // 0x140ea24f6: sub r11, rsi
    r11 = v5921;

    // 0x140ea24f9: sub r8, rsi
    r8 = v5903;

    // 0x140ea24fc: add r10, rsi
    r10 = v5929;

    // 0x140ea2503: sub r8, r11
    r8 = v5953;

    // 0x140ea250d: add r10, r11
    r10 = v5961;

    // 0x140ea2521: mov r10, qword ptr [rbp - 0x48]
    r10 = v2846;

    // 0x140ea2528: mov r8, qword ptr [rbp - 0x18]
    r8 = v3028;

    // 0x140ea252c: sub r8, r14
    r8 = t55;

    // 0x140ea2539: add r8, rsi
    r8 = t56;

    // 0x140ea253c: imul rcx, r8
    rcx = v6034;

    // 0x140ea254d: add r14, rcx
    r14 = t57;

    // 0x140ea2550: sub rdi, r14
    rdi = t58;

    // 0x140ea255d: add r13, rdi
    r13 = t59;

    // 0x140ea2560: imul r13, r12
    r13 = v6073;

    // 0x140ea2564: add rcx, r13
    rcx = t60;

    // 0x140ea2567: sub r8, rcx
    r8 = t61;

    // 0x140ea256e: mov rcx, r8
    rcx = v6093;

    // 0x140ea2575: mov r11, qword ptr [rbp - 0x40]
    r11 = v3483;

    // 0x140ea2579: sub r11, r14
    r11 = t62;

    // 0x140ea257c: sub r11, r13
    r11 = t63;

    // 0x140ea257f: sub r11, rcx
    r11 = v6128;

    // 0x140ea2589: add r11, rsi
    r11 = t64;

    // 0x140ea258c: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2792;

    // 0x140ea259a: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4202;

    // 0x140ea25b5: sub rdi, rbx
    rdi = v6186;

    // 0x140ea25c5: mov rdi, qword ptr [rbp - 8]
    rdi = v5442;

    // 0x140ea25d0: sub rdx, rbx
    rdx = v6232;

    // 0x140ea25d3: sub rdx, r12
    rdx = v6240;

    // 0x140ea25e3: mov r8, rsi
    r8 = v6258;

    // 0x140ea25e6: sub rax, qword ptr [rbp - 0x20]
    rax = v5835;

    // 0x140ea25f7: imul rdx, qword ptr [rbp - 0x38]
    rdx = v6278;

    // 0x140ea2618: sub rax, rdx
    rax = v6301;

    // 0x140ea2628: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5316;

    // 0x140ea2634: sub rax, rsi
    rax = v6334;

    // 0x140ea2644: mov rsi, rdi
    rsi = v6226;

    // 0x140ea264b: sub rax, r15
    rax = v6369;

    // 0x140ea265b: mov r10, r11
    r10 = v6155;

    // 0x140ea2662: mov rax, qword ptr [rbp - 0x18]
    rax = v6093;

    // 0x140ea2666: sub rax, rcx
    rax = v6417;

    // 0x140ea2669: sub rax, r10
    rax = v6419;

    // 0x140ea2674: mov rcx, rsi
    rcx = v6387;

    // 0x140ea2677: sub r11, r10
    r11 = v6155;

    // 0x140ea267a: sub r11, rax
    r11 = v6452;

    // 0x140ea267d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5633;

    // 0x140ea2695: or rsi, rcx
    rsi = v6450;

    // 0x140ea2698: mov rax, qword ptr [rbp - 0xa0]
    rax = v5973;

    // 0x140ea26a3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5992;

    // 0x140ea26aa: add rcx, rax
    rcx = v6517;

    // 0x140ea26ad: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2673;

    // 0x140ea26b4: mov rax, qword ptr [rbp - 0x28]
    rax = v5771;

    // 0x140ea26cd: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2818;

    // 0x140ea26d4: sub rcx, rax
    rcx = t65;

    // 0x140ea26e1: add rdx, rcx
    rdx = t66;

    // 0x140ea26e4: or r9, qword ptr [rbp - 0x30]
    r9 = v5826;

    // 0x140ea26e8: or r9, rsi
    r9 = v6582;

    // 0x140ea26eb: imul r9, rdx
    r9 = v6574;

    // 0x140ea26fc: add rcx, r9
    rcx = t67;

    // 0x140ea2703: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2874;

    // 0x140ea270a: or rcx, qword ptr [rbp - 0x10]
    rcx = v5316;

    // 0x140ea270e: or rcx, qword ptr [rbp - 0xc0]
    rcx = v4949;

    // 0x140ea271c: or rcx, qword ptr [rbp - 0xd8]
    rcx = v6645;

    // 0x140ea2723: or rcx, rsi
    rcx = v6652;

    // 0x140ea2730: imul rax, rcx
    rax = v6666;

    // 0x140ea2734: mov rdx, rcx
    rdx = v6659;

    // 0x140ea275a: imul rax, rdx
    rax = v6699;

    // 0x140ea277a: add r13, r14
    r13 = t68;

    // 0x140ea277d: add r13, qword ptr [rbp - 0xb8]
    r13 = v6730;

    // 0x140ea2784: add r13, r10
    r13 = v6738;

    // 0x140ea2787: add r13, qword ptr [rbp - 0x18]
    r13 = v6746;

    // 0x140ea2795: add rax, r13
    rax = t69;

    // 0x140ea2798: add rax, r11
    rax = v6764;

    // 0x140ea27a2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2792;

    // 0x140ea27a9: mov rax, qword ptr [rbp - 0xa8]
    rax = v4202;

    // 0x140ea27b3: add rax, rbx
    rax = v6795;

    // 0x140ea27b6: add rax, r12
    rax = v6803;

    // 0x140ea27b9: mov rdx, rax
    rdx = v6811;

    // 0x140ea27c9: add rax, qword ptr [rbp - 0x50]
    rax = v6823;

    // 0x140ea27d4: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5037;

    // 0x140ea27db: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6165;

    // 0x140ea2804: add rcx, rax
    rcx = v6886;

    // 0x140ea281f: mov rax, qword ptr [rbp - 0x58]
    rax = v5530;

    // 0x140ea2834: imul rax, qword ptr [rbp - 0x88]
    rax = v6939;

    // 0x140ea2843: add rax, qword ptr [rbp - 0x20]
    rax = v6945;

    // 0x140ea284b: add rax, qword ptr [rbp - 0x70]
    rax = v6961;

    // 0x140ea284f: add rax, qword ptr [rbp - 0x68]
    rax = v6969;

    // 0x140ea2853: add rax, r15
    rax = v6977;

    // 0x140ea2856: add rax, qword ptr [rbp - 0x60]
    rax = v6985;

    // 0x140ea286b: mov r12, r8
    r12 = v6527;

    // 0x140ea2875: pop rbp
    rbp = v2057;

    // 0x14041c2ad: mov rsp, r12
    rsp = v7019;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6519;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6610;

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
    rax = v6684;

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
    r10 = v6715;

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
    rdx = v6772;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v7103;

    // 0x1401b0888: mov rdi, rcx
    rdi = v7047;

    // 0x1401b0895: mov rdx, rcx
    rdx = v7047;

    // 0x1401b0898: imul rdx, rax
    rdx = t70;

    // 0x1401b089c: mov rbx, rdx
    rbx = v7177;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t71;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v7177;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t72;

    // 0x1401b08aa: shr rbx, cl
    rbx = t73;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t74;

    // 0x1401b08b0: imul rbx, rax
    rbx = t75;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t76;

    // 0x1401b08c1: imul rax, rbx
    rax = t77;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t78;

    // 0x1401b08d2: xor rcx, rax
    rcx = t79;

    // 0x1401b08df: imul rax, rbx
    rax = t80;

    // 0x1401b08ed: xor r8, rax
    r8 = t81;

    // 0x1401b08fa: imul rax, rbx
    rax = t82;

    // 0x1401b0905: sub r9, rax
    r9 = t83;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t84;
    *(uint8_t*)0x7fff001fee4e = t85;
    *(uint8_t*)0x7fff001fee4d = t86;
    *(uint8_t*)0x7fff001fee4c = t87;
    *(uint8_t*)0x7fff001fee4b = t88;
    *(uint8_t*)0x7fff001fee4a = t89;
    *(uint8_t*)0x7fff001fee49 = t90;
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
    *(uint8_t*)0x7fff001fee77 = t91;
    *(uint8_t*)0x7fff001fee76 = t92;
    *(uint8_t*)0x7fff001fee75 = t93;
    *(uint8_t*)0x7fff001fee74 = t94;
    *(uint8_t*)0x7fff001fee73 = t95;
    *(uint8_t*)0x7fff001fee72 = t96;
    *(uint8_t*)0x7fff001fee71 = t97;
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
    *(uint8_t*)0x7fff001fee97 = t98;
    *(uint8_t*)0x7fff001fee96 = t99;
    *(uint8_t*)0x7fff001fee95 = t100;
    *(uint8_t*)0x7fff001fee94 = t101;
    *(uint8_t*)0x7fff001fee93 = t102;
    *(uint8_t*)0x7fff001fee92 = t103;
    *(uint8_t*)0x7fff001fee91 = t104;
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
    *(uint8_t*)0x7fff001feecf = t105;
    *(uint8_t*)0x7fff001feece = t106;
    *(uint8_t*)0x7fff001feecd = t107;
    *(uint8_t*)0x7fff001feecc = t108;
    *(uint8_t*)0x7fff001feecb = t109;
    *(uint8_t*)0x7fff001feeca = t110;
    *(uint8_t*)0x7fff001feec9 = t111;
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
    *(uint8_t*)0x7fff001fee27 = t112;
    *(uint8_t*)0x7fff001fee26 = t113;
    *(uint8_t*)0x7fff001fee25 = t114;
    *(uint8_t*)0x7fff001fee24 = t115;
    *(uint8_t*)0x7fff001fee23 = t116;
    *(uint8_t*)0x7fff001fee22 = t117;
    *(uint8_t*)0x7fff001fee21 = t118;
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
    *(uint8_t*)0x7fff001fef2f = t119;
    *(uint8_t*)0x7fff001fef2e = t120;
    *(uint8_t*)0x7fff001fef2d = t121;
    *(uint8_t*)0x7fff001fef2c = t122;
    *(uint8_t*)0x7fff001fef2b = t123;
    *(uint8_t*)0x7fff001fef2a = t124;
    *(uint8_t*)0x7fff001fef29 = t125;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t126;
    *(uint8_t*)0x7fff001fef3e = t127;
    *(uint8_t*)0x7fff001fef3d = t128;
    *(uint8_t*)0x7fff001fef3c = t129;
    *(uint8_t*)0x7fff001fef3b = t130;
    *(uint8_t*)0x7fff001fef3a = t131;
    *(uint8_t*)0x7fff001fef39 = t132;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t133;
    *(uint8_t*)0x7fff001fef46 = t134;
    *(uint8_t*)0x7fff001fef45 = t135;
    *(uint8_t*)0x7fff001fef44 = t136;
    *(uint8_t*)0x7fff001fef43 = t137;
    *(uint8_t*)0x7fff001fef42 = t138;
    *(uint8_t*)0x7fff001fef41 = t139;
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
    *(uint8_t*)0x7fff001fef67 = t140;
    *(uint8_t*)0x7fff001fef66 = t141;
    *(uint8_t*)0x7fff001fef65 = t142;
    *(uint8_t*)0x7fff001fef64 = t143;
    *(uint8_t*)0x7fff001fef63 = t144;
    *(uint8_t*)0x7fff001fef62 = t145;
    *(uint8_t*)0x7fff001fef61 = t146;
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
    *(uint8_t*)0x7fff001fef97 = t147;
    *(uint8_t*)0x7fff001fef96 = t148;
    *(uint8_t*)0x7fff001fef95 = t149;
    *(uint8_t*)0x7fff001fef94 = t150;
    *(uint8_t*)0x7fff001fef93 = t151;
    *(uint8_t*)0x7fff001fef92 = t152;
    *(uint8_t*)0x7fff001fef91 = t153;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t154;
    *(uint8_t*)0x7fff001fef9e = t155;
    *(uint8_t*)0x7fff001fef9d = t156;
    *(uint8_t*)0x7fff001fef9c = t157;
    *(uint8_t*)0x7fff001fef9b = t158;
    *(uint8_t*)0x7fff001fef9a = t159;
    *(uint8_t*)0x7fff001fef99 = t160;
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
    *(uint8_t*)0x7fff001fefb7 = t161;
    *(uint8_t*)0x7fff001fefb6 = t162;
    *(uint8_t*)0x7fff001fefb5 = t163;
    *(uint8_t*)0x7fff001fefb4 = t164;
    *(uint8_t*)0x7fff001fefb3 = t165;
    *(uint8_t*)0x7fff001fefb2 = t166;
    *(uint8_t*)0x7fff001fefb1 = t167;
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

    // 0x14041c5c6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ec088c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ec089d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ea1a82: push rbp
    *(uint8_t*)0x7fff001fee37 = t140;
    *(uint8_t*)0x7fff001fee36 = t141;
    *(uint8_t*)0x7fff001fee35 = t142;
    *(uint8_t*)0x7fff001fee34 = t143;
    *(uint8_t*)0x7fff001fee33 = t144;
    *(uint8_t*)0x7fff001fee32 = t145;
    *(uint8_t*)0x7fff001fee31 = t146;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ea1a91: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x58;
    *(uint8_t*)0x7fff001feda6 = 0x8e;
    *(uint8_t*)0x7fff001feda5 = 0x2d;
    *(uint8_t*)0x7fff001feda4 = 0x78;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0xc2;
    *(uint8_t*)0x7fff001feda1 = 0xd0;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x140ea1a9d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t168;
    *(uint8_t*)0x7fff001fed96 = t169;
    *(uint8_t*)0x7fff001fed95 = t170;
    *(uint8_t*)0x7fff001fed94 = t171;
    *(uint8_t*)0x7fff001fed93 = t172;
    *(uint8_t*)0x7fff001fed92 = t173;
    *(uint8_t*)0x7fff001fed91 = t174;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x140ea1aa9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t175;
    *(uint8_t*)0x7fff001fed3e = t176;
    *(uint8_t*)0x7fff001fed3d = t177;
    *(uint8_t*)0x7fff001fed3c = t178;
    *(uint8_t*)0x7fff001fed3b = t179;
    *(uint8_t*)0x7fff001fed3a = t180;
    *(uint8_t*)0x7fff001fed39 = t181;
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x140ea1ab5: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x140ea1ae2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2699c536e9d8b425;

    // 0x140ea1ae9: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2874;

    // 0x140ea1afc: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2699c536e9d8b426;

    // 0x140ea1b06: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2904;

    // 0x140ea1b10: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2844;

    // 0x140ea1b36: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t182;
    *(uint8_t*)0x7fff001fee16 = t183;
    *(uint8_t*)0x7fff001fee15 = t184;
    *(uint8_t*)0x7fff001fee14 = t185;
    *(uint8_t*)0x7fff001fee13 = t186;
    *(uint8_t*)0x7fff001fee12 = t187;
    *(uint8_t*)0x7fff001fee11 = t188;
    *(uint64_t*)0x7fff001fee10 = v2962;

    // 0x140ea1b49: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2987;

    // 0x140ea1b5d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3002;

    // 0x140ea1b6c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t189;
    *(uint8_t*)0x7fff001fed9e = t190;
    *(uint8_t*)0x7fff001fed9d = t191;
    *(uint8_t*)0x7fff001fed9c = t192;
    *(uint8_t*)0x7fff001fed9b = t193;
    *(uint8_t*)0x7fff001fed9a = t194;
    *(uint8_t*)0x7fff001fed99 = t195;
    *(uint64_t*)0x7fff001fed98 = v3015;

    // 0x140ea1b7b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t196;
    *(uint8_t*)0x7fff001fee1e = t197;
    *(uint8_t*)0x7fff001fee1d = t198;
    *(uint8_t*)0x7fff001fee1c = t199;
    *(uint8_t*)0x7fff001fee1b = t200;
    *(uint8_t*)0x7fff001fee1a = t201;
    *(uint8_t*)0x7fff001fee19 = t202;
    *(uint64_t*)0x7fff001fee18 = v3028;

    // 0x140ea1b89: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3000;

    // 0x140ea1b9c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe6d5b65f15fc18de;

    // 0x140ea1ba5: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3073;

    // 0x140ea1bb6: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0xac;
    *(uint8_t*)0x7fff001fedee = 0xb8;
    *(uint8_t*)0x7fff001feded = 0x4e;
    *(uint8_t*)0x7fff001fedec = 0xc7;
    *(uint8_t*)0x7fff001fedeb = 0x8d;
    *(uint8_t*)0x7fff001fedea = 0x8e;
    *(uint8_t*)0x7fff001fede9 = 0xd8;
    *(uint64_t*)0x7fff001fede8 = v2846;

    // 0x140ea1bf0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3138;

    // 0x140ea1c33: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x140ea1c70: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3054;

    // 0x140ea1cf5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea1d06: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3489;

    // 0x140ea1dc5: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3483;

    // 0x140ea1deb: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3656;

    // 0x140ea1e46: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea1e56: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3868;

    // 0x140ea1e8d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3958;

    // 0x140ea1f07: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4088;

    // 0x140ea1f69: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x9d;
    *(uint8_t*)0x7fff001fed8e = 0x40;
    *(uint8_t*)0x7fff001fed8d = 0x21;
    *(uint8_t*)0x7fff001fed8c = 0xbd;
    *(uint8_t*)0x7fff001fed8b = 0xca;
    *(uint8_t*)0x7fff001fed8a = 0x6;
    *(uint8_t*)0x7fff001fed89 = 0x7a;
    *(uint64_t*)0x7fff001fed88 = v4202;

    // 0x140ea2048: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x855c573eaa4cd0a8;

    // 0x140ea207a: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v4516;

    // 0x140ea2103: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4690;

    // 0x140ea212d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4745;

    // 0x140ea2179: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4834;

    // 0x140ea21cd: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8d869ed67918ce6c;

    // 0x140ea21d4: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4949;

    // 0x140ea220e: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5008;

    // 0x140ea221c: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x86;
    *(uint8_t*)0x7fff001fed6e = 0x48;
    *(uint8_t*)0x7fff001fed6d = 0xaa;
    *(uint8_t*)0x7fff001fed6c = 0xf0;
    *(uint8_t*)0x7fff001fed6b = 0xfe;
    *(uint8_t*)0x7fff001fed6a = 0x36;
    *(uint8_t*)0x7fff001fed69 = 0xc7;
    *(uint64_t*)0x7fff001fed68 = v5037;

    // 0x140ea226a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5129;

    // 0x140ea2309: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5316;

    // 0x140ea234e: mov qword ptr [rcx + r11], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5386;

    // 0x140ea236c: cmp r8, rcx
    *(bytes<0>*)<sym> = t203;

    // 0x140ea237d: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5442;

    // 0x140ea23c7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t204;
    *(uint8_t*)0x7fff001fedde = t205;
    *(uint8_t*)0x7fff001feddd = t206;
    *(uint8_t*)0x7fff001feddc = t207;
    *(uint8_t*)0x7fff001feddb = t208;
    *(uint8_t*)0x7fff001fedda = t209;
    *(uint8_t*)0x7fff001fedd9 = t210;
    *(uint64_t*)0x7fff001fedd8 = v5530;

    // 0x140ea2411: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5633;

    // 0x140ea2465: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x2b;
    *(uint8_t*)0x7fff001fee0e = 0xcb;
    *(uint8_t*)0x7fff001fee0d = 0x10;
    *(uint8_t*)0x7fff001fee0c = 0xeb;
    *(uint8_t*)0x7fff001fee0b = 0xf8;
    *(uint8_t*)0x7fff001fee0a = 0xc8;
    *(uint8_t*)0x7fff001fee09 = 0x7;
    *(uint64_t*)0x7fff001fee08 = v5771;

    // 0x140ea24b5: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5849;

    // 0x140ea2506: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t211;
    *(uint8_t*)0x7fff001fed96 = t212;
    *(uint8_t*)0x7fff001fed95 = t213;
    *(uint8_t*)0x7fff001fed94 = t214;
    *(uint8_t*)0x7fff001fed93 = t215;
    *(uint8_t*)0x7fff001fed92 = t216;
    *(uint8_t*)0x7fff001fed91 = t217;
    *(uint64_t*)0x7fff001fed90 = v5973;

    // 0x140ea2510: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t218;
    *(uint8_t*)0x7fff001fed9e = t219;
    *(uint8_t*)0x7fff001fed9d = t220;
    *(uint8_t*)0x7fff001fed9c = t221;
    *(uint8_t*)0x7fff001fed9b = t222;
    *(uint8_t*)0x7fff001fed9a = t223;
    *(uint8_t*)0x7fff001fed99 = t224;
    *(uint64_t*)0x7fff001fed98 = v5992;

    // 0x140ea256a: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t225;
    *(uint8_t*)0x7fff001fee1e = t226;
    *(uint8_t*)0x7fff001fee1d = t227;
    *(uint8_t*)0x7fff001fee1c = t228;
    *(uint8_t*)0x7fff001fee1b = t229;
    *(uint8_t*)0x7fff001fee1a = t230;
    *(uint8_t*)0x7fff001fee19 = t231;
    *(uint64_t*)0x7fff001fee18 = v6093;

    // 0x140ea2582: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6114;

    // 0x140ea2596: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xa7;
    *(uint8_t*)0x7fff001fedf6 = 0x71;
    *(uint8_t*)0x7fff001fedf5 = 0xd2;
    *(uint8_t*)0x7fff001fedf4 = 0x87;
    *(uint8_t*)0x7fff001fedf3 = 0xff;
    *(uint8_t*)0x7fff001fedf2 = 0x3d;
    *(uint8_t*)0x7fff001fedf1 = 0x2f;
    *(uint64_t*)0x7fff001fedf0 = v6165;

    // 0x140ea25fc: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x8e;
    *(uint8_t*)0x7fff001fedfe = 0xf;
    *(uint8_t*)0x7fff001fedfd = 0x7e;
    *(uint8_t*)0x7fff001fedfc = 0x62;
    *(uint8_t*)0x7fff001fedfb = 0xf7;
    *(uint8_t*)0x7fff001fedfa = 0x50;
    *(uint8_t*)0x7fff001fedf9 = 0x70;
    *(uint64_t*)0x7fff001fedf8 = v6286;

    // 0x140ea2614: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6319;

    // 0x140ea2630: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6354;

    // 0x140ea2670: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6435;

    // 0x140ea2689: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6474;

    // 0x140ea2691: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6489;

    // 0x140ea26b8: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = 0x2b;
    *(uint8_t*)0x7fff001fee46 = 0xcb;
    *(uint8_t*)0x7fff001fee45 = 0x10;
    *(uint8_t*)0x7fff001fee44 = 0xeb;
    *(uint8_t*)0x7fff001fee43 = 0xf8;
    *(uint8_t*)0x7fff001fee42 = 0xc8;
    *(uint8_t*)0x7fff001fee41 = 0x7;
    *(uint64_t*)0x7fff001fee40 = v6529;

    // 0x140ea26bb: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t232;
    *(uint8_t*)0x7fff001fee4e = t233;
    *(uint8_t*)0x7fff001fee4d = t234;
    *(uint8_t*)0x7fff001fee4c = t235;
    *(uint8_t*)0x7fff001fee4b = t236;
    *(uint8_t*)0x7fff001fee4a = t237;
    *(uint8_t*)0x7fff001fee49 = t238;
    *(uint64_t*)0x7fff001fee48 = v6519;

    // 0x140ea26ff: mov qword ptr [r8 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t239;
    *(uint8_t*)0x7fff001fee76 = t240;
    *(uint8_t*)0x7fff001fee75 = t241;
    *(uint8_t*)0x7fff001fee74 = t242;
    *(uint8_t*)0x7fff001fee73 = t243;
    *(uint8_t*)0x7fff001fee72 = t244;
    *(uint8_t*)0x7fff001fee71 = t245;
    *(uint64_t*)0x7fff001fee70 = v6610;

    // 0x140ea2749: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6684;

    // 0x140ea2773: mov qword ptr [r8 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6715;

    // 0x140ea279b: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t246;
    *(uint8_t*)0x7fff001fefb6 = t247;
    *(uint8_t*)0x7fff001fefb5 = t248;
    *(uint8_t*)0x7fff001fefb4 = t249;
    *(uint8_t*)0x7fff001fefb3 = t250;
    *(uint8_t*)0x7fff001fefb2 = t251;
    *(uint8_t*)0x7fff001fefb1 = t252;
    *(uint64_t*)0x7fff001fefb0 = v6772;

    // 0x140ea27cd: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xd;
    *(uint8_t*)0x7fff001fefde = 0x1d;
    *(uint8_t*)0x7fff001fefdd = 0x41;
    *(uint8_t*)0x7fff001fefdc = 0x4d;
    *(uint8_t*)0x7fff001fefdb = 0x4c;
    *(uint8_t*)0x7fff001fefda = 0x9b;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v6831;

    // 0x140ea2807: mov qword ptr [r8 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6894;

    // 0x140ea2818: mov qword ptr [r8 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6913;

    // 0x140ea2823: mov qword ptr [r8 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t253;
    *(uint8_t*)0x7fff001feff6 = t254;
    *(uint8_t*)0x7fff001feff5 = t255;
    *(uint8_t*)0x7fff001feff4 = t256;
    *(uint8_t*)0x7fff001feff3 = t257;
    *(uint8_t*)0x7fff001feff2 = t258;
    *(uint8_t*)0x7fff001feff1 = t259;
    *(uint64_t*)0x7fff001feff0 = v6926;

    // 0x14041c2b0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xc2;
    *(uint64_t*)0x7fff001fee38 = 0x14041c2b5;

    // 0x14041c2bd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xc2;
    *(uint64_t*)0x7fff001feff8 = 0x14041c2c1;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t260;
    *(uint8_t*)0x7fff001feff6 = t261;
    *(uint8_t*)0x7fff001feff5 = t262;
    *(uint8_t*)0x7fff001feff4 = t263;
    *(uint8_t*)0x7fff001feff3 = t264;
    *(uint8_t*)0x7fff001feff2 = t265;
    *(uint8_t*)0x7fff001feff1 = t266;
    *(uint64_t*)0x7fff001feff0 = v7067;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t267;
    *(uint8_t*)0x7fff001fefee = t268;
    *(uint8_t*)0x7fff001fefed = t269;
    *(uint8_t*)0x7fff001fefec = t270;
    *(uint8_t*)0x7fff001fefeb = t271;
    *(uint8_t*)0x7fff001fefea = t272;
    *(uint8_t*)0x7fff001fefe9 = t273;
    *(uint64_t*)0x7fff001fefe8 = v7099;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t274;
    *(uint8_t*)0x7fff001fefe6 = t275;
    *(uint8_t*)0x7fff001fefe5 = t276;
    *(uint8_t*)0x7fff001fefe4 = t277;
    *(uint8_t*)0x7fff001fefe3 = t278;
    *(uint8_t*)0x7fff001fefe2 = t279;
    *(uint8_t*)0x7fff001fefe1 = t280;
    *(uint64_t*)0x7fff001fefe0 = v7097;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t281;
    *(uint8_t*)0x0 = t281;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t282;
    *(uint8_t*)0x0 = t282;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t283;
    *(uint8_t*)0x0 = t283;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t284;
    *(uint8_t*)0x0 = t284;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t285;
    *(uint8_t*)0x0 = t285;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t286;
    *(uint8_t*)0x0 = t286;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t287;
    *(uint8_t*)0x0 = t287;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t288;
    *(uint8_t*)0x0 = t288;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t289;
    *(uint8_t*)0x0 = t289;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t290;
    *(uint8_t*)0x0 = t290;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t291;
    *(uint8_t*)0x0 = t291;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t292;
    *(uint8_t*)0x0 = t292;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t293;
    *(uint8_t*)0x0 = t293;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t294;
    *(uint8_t*)0x0 = t294;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t295;
    *(uint8_t*)0x0 = t295;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t296;
    *(uint8_t*)0x0 = t296;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t297;
    *(uint8_t*)0x0 = t297;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t298;
    *(uint8_t*)0x0 = t298;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t299;
    *(uint8_t*)0x0 = t299;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t300;
    *(uint8_t*)0x0 = t300;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t301;
    *(uint8_t*)0x0 = t301;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t302;
    *(uint8_t*)0x0 = t302;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t303;
    *(uint8_t*)0x0 = t303;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t304;
    *(uint8_t*)0x0 = t304;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t305;
    *(uint8_t*)0x0 = t305;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t306;
    *(uint8_t*)0x0 = t306;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t307;
    *(uint8_t*)0x0 = t307;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t308;
    *(uint8_t*)0x0 = t308;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t309;
    *(uint8_t*)0x0 = t309;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t310;
    *(uint8_t*)0x0 = t310;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t311;
    *(uint8_t*)0x0 = t311;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t312;
    *(uint8_t*)0x0 = t312;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t313;
    *(uint8_t*)0x0 = t313;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t314;
    *(uint8_t*)0x0 = t314;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t315;
    *(uint8_t*)0x0 = t315;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t316;
    *(uint8_t*)0x0 = t316;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t317;
    *(uint8_t*)0x0 = t317;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t318;
    *(uint8_t*)0x0 = t318;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;
```
