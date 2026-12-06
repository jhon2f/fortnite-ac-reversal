# Devirtualized pseudocode — chain driver_14047ba29

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047ba29` |
| seed | `0xe81faba66080d9c0` |
| insns_emulated | `3935` |
| expected_insns | `1232` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a6a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1197 |
| raw mem_writes | 6525 |
| stmts after lifting | 2598 |
| constant-only writes before fold | 1710 |
| constant-only writes after fold  | 1710 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 1030 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a6c
```

## CSE common sub-expressions

```
    t1 = -(v3228)
    t2 = (v3307 + v3228)
    t3 = (v5321 - v5323)
    t4 = (v5314 + v5325)
    t5 = (v5341 + v5333)
    t6 = (v5353 + v5325)
    t7 = (v5323 + v5368)
    t8 = (v5360 - v5368)
    t9 = (v5390 + v5382)
   t10 = (v5400 + v5380)
   t11 = (v6869 + v6867)
   t12 = (v6877 * v6869)
   t13 = (v6879 + v6885)
   t14 = (v6937 - v6903)
   t15 = (v6869 - v6959)
   t16 = (v6967 - v6955)
   t17 = (v6975 + v6867)
   t18 = (v7015 - v6903)
   t19 = (v7017 - v6903)
   t20 = (v7025 - v6955)
   t21 = (v7033 - v6955)
   t22 = (v6959 + v6955)
   t23 = (v7083 - v7109)
   t24 = (v7091 - v7109)
   t25 = (v7099 + v7109)
   t26 = (v7168 + v7160)
   t27 = (v7220 * v7216)
   t28 = (v7222 + v7214)
   t29 = -(v7214)
   t30 = (v7242 * v7216)
   t31 = (v7234 + v7244)
   t32 = (v7226 + v7258)
   t33 = (v7244 - v7258)
   t34 = (v7248 - v7258)
   t35 = (v7292 + v7334)
   t36 = (v7308 - v7334)
   t37 = (v7385 * v7381)
   t38 = (v7391 * v7381)
   t39 = (v7387 + v7379)
   t40 = (v7815 - v3215)
   t41 = (v7397 + v7894)
   t42 = (v7393 - v7894)
   t43 = (v8102 - v7894)
   t44 = (v8110 - v7894)
   t45 = (v8148 - v8144)
   t46 = (v7898 + v8156)
   t47 = (v7906 - v8156)
   t48 = (v9295 * v9293)
   t49 = (v9301 >> 0x20)
   t50 = (v9310 >> 0x3c)
   t51 = (v9303 >> (zext<64>(extract<7:0>(v9312)) & 0x3f))
   t52 = (v9319 ^ v9297)
   t53 = (v9328 * v9293)
   t54 = (v9335 ^ v9289)
   t55 = (v9291 << 0x30)
   t56 = (v9346 | v9185)
   t57 = (v9360 * v9339)
   t58 = -(v9362)
   t59 = (v9378 * v9339)
   t60 = (v9384 ^ v9289)
   t61 = (v9386 ^ v9380)
   t62 = (v9400 * v9339)
   t63 = (v9406 - v9402)
   t64 = extract<63:56>(v2048)
   t65 = extract<55:48>(v2048)
   t66 = extract<47:40>(v2048)
   t67 = extract<39:32>(v2048)
   t68 = extract<31:24>(v2048)
   t69 = extract<23:16>(v2048)
   t70 = extract<15:8>(v2048)
   t71 = extract<63:56>(v2050)
   t72 = extract<55:48>(v2050)
   t73 = extract<47:40>(v2050)
   t74 = extract<39:32>(v2050)
   t75 = extract<31:24>(v2050)
   t76 = extract<23:16>(v2050)
   t77 = extract<15:8>(v2050)
   t78 = extract<63:56>(v2054)
   t79 = extract<55:48>(v2054)
   t80 = extract<47:40>(v2054)
   t81 = extract<39:32>(v2054)
   t82 = extract<31:24>(v2054)
   t83 = extract<23:16>(v2054)
   t84 = extract<15:8>(v2054)
   t85 = extract<63:56>(v2058)
   t86 = extract<55:48>(v2058)
   t87 = extract<47:40>(v2058)
   t88 = extract<39:32>(v2058)
   t89 = extract<31:24>(v2058)
   t90 = extract<23:16>(v2058)
   t91 = extract<15:8>(v2058)
   t92 = extract<63:56>(v2056)
   t93 = extract<55:48>(v2056)
   t94 = extract<47:40>(v2056)
   t95 = extract<39:32>(v2056)
   t96 = extract<31:24>(v2056)
   t97 = extract<23:16>(v2056)
   t98 = extract<15:8>(v2056)
   t99 = extract<63:56>(v2051)
  t100 = extract<55:48>(v2051)
  t101 = extract<47:40>(v2051)
  t102 = extract<39:32>(v2051)
  t103 = extract<31:24>(v2051)
  t104 = extract<23:16>(v2051)
  t105 = extract<15:8>(v2051)
  t106 = extract<63:56>(v2053)
  t107 = extract<55:48>(v2053)
  t108 = extract<47:40>(v2053)
  t109 = extract<39:32>(v2053)
  t110 = extract<31:24>(v2053)
  t111 = extract<23:16>(v2053)
  t112 = extract<15:8>(v2053)
  t113 = extract<63:56>(v2055)
  t114 = extract<55:48>(v2055)
  t115 = extract<47:40>(v2055)
  t116 = extract<39:32>(v2055)
  t117 = extract<31:24>(v2055)
  t118 = extract<23:16>(v2055)
  t119 = extract<15:8>(v2055)
  t120 = extract<63:56>(v2057)
  t121 = extract<55:48>(v2057)
  t122 = extract<47:40>(v2057)
  t123 = extract<39:32>(v2057)
  t124 = extract<31:24>(v2057)
  t125 = extract<23:16>(v2057)
  t126 = extract<15:8>(v2057)
  t127 = extract<63:56>(v2403)
  t128 = extract<55:48>(v2403)
  t129 = extract<47:40>(v2403)
  t130 = extract<39:32>(v2403)
  t131 = extract<31:24>(v2403)
  t132 = extract<23:16>(v2403)
  t133 = extract<15:8>(v2403)
  t134 = extract<63:56>(v2059)
  t135 = extract<55:48>(v2059)
  t136 = extract<47:40>(v2059)
  t137 = extract<39:32>(v2059)
  t138 = extract<31:24>(v2059)
  t139 = extract<23:16>(v2059)
  t140 = extract<15:8>(v2059)
  t141 = extract<63:56>(v2049)
  t142 = extract<55:48>(v2049)
  t143 = extract<47:40>(v2049)
  t144 = extract<39:32>(v2049)
  t145 = extract<31:24>(v2049)
  t146 = extract<23:16>(v2049)
  t147 = extract<15:8>(v2049)
  t148 = extract<63:56>(v3174)
  t149 = extract<55:48>(v3174)
  t150 = extract<47:40>(v3174)
  t151 = extract<39:32>(v3174)
  t152 = extract<31:24>(v3174)
  t153 = extract<23:16>(v3174)
  t154 = extract<15:8>(v3174)
  t155 = extract<63:56>(v3187)
  t156 = extract<55:48>(v3187)
  t157 = extract<47:40>(v3187)
  t158 = extract<39:32>(v3187)
  t159 = extract<31:24>(v3187)
  t160 = extract<23:16>(v3187)
  t161 = extract<15:8>(v3187)
  t162 = extract<63:56>(v3200)
  t163 = extract<55:48>(v3200)
  t164 = extract<47:40>(v3200)
  t165 = extract<39:32>(v3200)
  t166 = extract<31:24>(v3200)
  t167 = extract<23:16>(v3200)
  t168 = extract<15:8>(v3200)
  t169 = extract<63:56>(v3215)
  t170 = extract<55:48>(v3215)
  t171 = extract<47:40>(v3215)
  t172 = extract<39:32>(v3215)
  t173 = extract<31:24>(v3215)
  t174 = extract<23:16>(v3215)
  t175 = extract<15:8>(v3215)
  t176 = extract<63:56>(v3230)
  t177 = extract<55:48>(v3230)
  t178 = extract<47:40>(v3230)
  t179 = extract<39:32>(v3230)
  t180 = extract<31:24>(v3230)
  t181 = extract<23:16>(v3230)
  t182 = extract<15:8>(v3230)
  t183 = extract<63:56>(v3243)
  t184 = extract<55:48>(v3243)
  t185 = extract<47:40>(v3243)
  t186 = extract<39:32>(v3243)
  t187 = extract<31:24>(v3243)
  t188 = extract<23:16>(v3243)
  t189 = extract<15:8>(v3243)
  t190 = extract<63:56>(v3228)
  t191 = extract<55:48>(v3228)
  t192 = extract<47:40>(v3228)
  t193 = extract<39:32>(v3228)
  t194 = extract<31:24>(v3228)
  t195 = extract<23:16>(v3228)
  t196 = extract<15:8>(v3228)
  t197 = extract<63:56>(v3311)
  t198 = extract<55:48>(v3311)
  t199 = extract<47:40>(v3311)
  t200 = extract<39:32>(v3311)
  t201 = extract<31:24>(v3311)
  t202 = extract<23:16>(v3311)
  t203 = extract<15:8>(v3311)
  t204 = extract<15:0>(v3228)
  t205 = extract<63:56>(v4207)
  t206 = extract<55:48>(v4207)
  t207 = extract<47:40>(v4207)
  t208 = extract<39:32>(v4207)
  t209 = extract<31:24>(v4207)
  t210 = extract<23:16>(v4207)
  t211 = extract<15:8>(v4207)
  t212 = extract<15:0>(v4207)
  t213 = extract<31:24>(v4790)
  t214 = extract<23:16>(v4790)
  t215 = extract<15:8>(v4790)
  t216 = extract<31:0>(v4790)
  t217 = extract<63:56>(v5404)
  t218 = extract<55:48>(v5404)
  t219 = extract<47:40>(v5404)
  t220 = extract<39:32>(v5404)
  t221 = extract<31:24>(v5404)
  t222 = extract<23:16>(v5404)
  t223 = extract<15:8>(v5404)
  t224 = extract<63:56>(v7193)
  t225 = extract<55:48>(v7193)
  t226 = extract<47:40>(v7193)
  t227 = extract<39:32>(v7193)
  t228 = extract<31:24>(v7193)
  t229 = extract<23:16>(v7193)
  t230 = extract<15:8>(v7193)
  t231 = extract<63:56>(v7358)
  t232 = extract<55:48>(v7358)
  t233 = extract<47:40>(v7358)
  t234 = extract<39:32>(v7358)
  t235 = extract<31:24>(v7358)
  t236 = extract<23:16>(v7358)
  t237 = extract<15:8>(v7358)
  t238 = extract<63:56>(v8648)
  t239 = extract<55:48>(v8648)
  t240 = extract<47:40>(v8648)
  t241 = extract<39:32>(v8648)
  t242 = extract<31:24>(v8648)
  t243 = extract<23:16>(v8648)
  t244 = extract<15:8>(v8648)
  t245 = extract<63:56>(v8661)
  t246 = extract<55:48>(v8661)
  t247 = extract<47:40>(v8661)
  t248 = extract<39:32>(v8661)
  t249 = extract<31:24>(v8661)
  t250 = extract<23:16>(v8661)
  t251 = extract<15:8>(v8661)
  t252 = extract<63:56>(v8216)
  t253 = extract<55:48>(v8216)
  t254 = extract<47:40>(v8216)
  t255 = extract<39:32>(v8216)
  t256 = extract<31:24>(v8216)
  t257 = extract<23:16>(v8216)
  t258 = extract<15:8>(v8216)
  t259 = extract<63:56>(v8563)
  t260 = extract<55:48>(v8563)
  t261 = extract<47:40>(v8563)
  t262 = extract<39:32>(v8563)
  t263 = extract<31:24>(v8563)
  t264 = extract<23:16>(v8563)
  t265 = extract<15:8>(v8563)
  t266 = extract<63:56>(v9167)
  t267 = extract<55:48>(v9167)
  t268 = extract<47:40>(v9167)
  t269 = extract<39:32>(v9167)
  t270 = extract<31:24>(v9167)
  t271 = extract<23:16>(v9167)
  t272 = extract<15:8>(v9167)
  t273 = extract<63:56>(v9175)
  t274 = extract<55:48>(v9175)
  t275 = extract<47:40>(v9175)
  t276 = extract<39:32>(v9175)
  t277 = extract<31:24>(v9175)
  t278 = extract<23:16>(v9175)
  t279 = extract<15:8>(v9175)
  t280 = extract<63:56>(v9207)
  t281 = extract<55:48>(v9207)
  t282 = extract<47:40>(v9207)
  t283 = extract<39:32>(v9207)
  t284 = extract<31:24>(v9207)
  t285 = extract<23:16>(v9207)
  t286 = extract<15:8>(v9207)
  t287 = extract<63:56>(v9205)
  t288 = extract<55:48>(v9205)
  t289 = extract<47:40>(v9205)
  t290 = extract<39:32>(v9205)
  t291 = extract<31:24>(v9205)
  t292 = extract<23:16>(v9205)
  t293 = extract<15:8>(v9205)
  t294 = extract<7:0>(v9353)
  t295 = (0x2 * extract<7:0>(v9353))
  t296 = (0x3 * extract<7:0>(v9353))
  t297 = (0x4 * extract<7:0>(v9353))
  t298 = (0x5 * extract<7:0>(v9353))
  t299 = (0x6 * extract<7:0>(v9353))
  t300 = (0x7 * extract<7:0>(v9353))
  t301 = (0x8 * extract<7:0>(v9353))
  t302 = (0x9 * extract<7:0>(v9353))
  t303 = (0xa * extract<7:0>(v9353))
  t304 = (0xb * extract<7:0>(v9353))
  t305 = (0xc * extract<7:0>(v9353))
  t306 = (0xd * extract<7:0>(v9353))
  t307 = (0xe * extract<7:0>(v9353))
  t308 = (0xf * extract<7:0>(v9353))
  t309 = (0x10 * extract<7:0>(v9353))
  t310 = (0x11 * extract<7:0>(v9353))
  t311 = (0x12 * extract<7:0>(v9353))
  t312 = (0x13 * extract<7:0>(v9353))
  t313 = (0x14 * extract<7:0>(v9353))
  t314 = (0x15 * extract<7:0>(v9353))
  t315 = (0x16 * extract<7:0>(v9353))
  t316 = (0x17 * extract<7:0>(v9353))
  t317 = (0x18 * extract<7:0>(v9353))
  t318 = (0x19 * extract<7:0>(v9353))
  t319 = (0x1a * extract<7:0>(v9353))
  t320 = (0x1b * extract<7:0>(v9353))
  t321 = (0x1c * extract<7:0>(v9353))
  t322 = (0x1d * extract<7:0>(v9353))
  t323 = (0x1e * extract<7:0>(v9353))
  t324 = (0x1f * extract<7:0>(v9353))
  t325 = (0x20 * extract<7:0>(v9353))
  t326 = (0x21 * extract<7:0>(v9353))
  t327 = (0x22 * extract<7:0>(v9353))
  t328 = (0x23 * extract<7:0>(v9353))
  t329 = (0x24 * extract<7:0>(v9353))
  t330 = (0x25 * extract<7:0>(v9353))
  t331 = (0x26 * extract<7:0>(v9353))
  t332 = (0x27 * extract<7:0>(v9353))
  t333 = (0x28 * extract<7:0>(v9353))
  t334 = (0x29 * extract<7:0>(v9353))
  t335 = (0x2a * extract<7:0>(v9353))
  t336 = (0x2b * extract<7:0>(v9353))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418e357d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a32a99: mov rbp, rsp
    rbp = v2770;

    // 0x141a32aa3: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141a32aab: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141a32ad6: mov rbx, rcx
    rbx = v2827;

    // 0x141a32ad9: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141a32af8: mov rdi, rax
    rdi = v2853;

    // 0x141a32b02: mov rsi, rcx
    rsi = v2862;

    // 0x141a32b08: mov rax, rsi
    rax = v2866;

    // 0x141a32b0b: mov r15, rsi
    r15 = v2866;

    // 0x141a32b26: mov r13, rdi
    r13 = v2860;

    // 0x141a32b34: mov rdi, r11
    rdi = v2792;

    // 0x141a32b4a: add rdx, rsi
    rdx = v2946;

    // 0x141a32b4d: imul rdx, rbx
    rdx = v2954;

    // 0x141a32b79: mov r9, r12
    r9 = v2673;

    // 0x141a32b81: mov r12, r8
    r12 = v2794;

    // 0x141a32b9b: mov rsi, r15
    rsi = v2876;

    // 0x141a32bb5: add r8, rdi
    r8 = v3056;

    // 0x141a32bb8: mov r13, r14
    r13 = v2924;

    // 0x141a32bbe: mov rsi, r13
    rsi = v3074;

    // 0x141a32bc4: mov r15, r10
    r15 = v2968;

    // 0x141a32bdf: imul rsi, rax
    rsi = v3107;

    // 0x141a32c02: mov r8, qword ptr [r9]
    r8 = v2710;

    // 0x141a32c0c: mov r8, qword ptr [r9 + 8]
    r8 = v2048;

    // 0x141a32c17: mov r8, qword ptr [r9 + 0x30]
    r8 = v2050;

    // 0x141a32c22: mov r8, qword ptr [r9 + 0x50]
    r8 = v2054;

    // 0x141a32c2a: mov r8, qword ptr [r9 + 0xc0]
    r8 = v2390;

    // 0x141a32c31: mov r10, qword ptr [r9 + 0xe8]
    r10 = v2051;

    // 0x141a32c3f: mov rax, qword ptr [r9 + 0x100]
    rax = v2055;

    // 0x141a32c46: mov r10, qword ptr [r9 + 0x120]
    r10 = v2057;

    // 0x141a32c54: mov r9, qword ptr [r9 + 0x170]
    r9 = v2049;

    // 0x141a32c66: imul rdi, rbx
    rdi = v3140;

    // 0x141a32c84: sub rdx, rax
    rdx = t1;

    // 0x141a32c87: imul rdx, rbx
    rdx = v3299;

    // 0x141a32c8b: add rdx, rax
    rdx = t2;

    // 0x141a32ca3: mov r15, r13
    r15 = v3074;

    // 0x141a32ca6: mov rsi, r13
    rsi = v3074;

    // 0x141a32cb9: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3010;

    // 0x141a32cc0: imul rdi, r13
    rdi = v3364;

    // 0x141a32cec: mov rdx, r8
    rdx = v3213;

    // 0x141a32d12: mov r8, rcx
    r8 = v3458;

    // 0x141a32d25: mov rax, qword ptr [rbp - 0x48]
    rax = v2860;

    // 0x141a32d30: add rdi, r10
    rdi = v3492;

    // 0x141a32d33: imul rsi, r13
    rsi = v3441;

    // 0x141a32d4a: imul r8, rbx
    r8 = v3522;

    // 0x141a32d96: mov r10, rax
    r10 = v3486;

    // 0x141a32d9d: add rsi, r8
    rsi = v3609;

    // 0x141a32da0: imul rdi, r13
    rdi = v3574;

    // 0x141a32db7: imul rcx, rbx
    rcx = v3653;

    // 0x141a32de7: mov rdi, rax
    rdi = v3691;

    // 0x141a32e08: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2866;

    // 0x141a32e23: add rcx, rsi
    rcx = v3771;

    // 0x141a32e26: imul rax, r13
    rax = v3730;

    // 0x141a32e3a: imul rdx, rbx
    rdx = v3801;

    // 0x141a32e63: mov r14, r12
    r14 = v3008;

    // 0x141a32e69: mov rdi, r15
    rdi = v3350;

    // 0x141a32e6f: mov rdx, rax
    rdx = v3856;

    // 0x141a32e83: mov rax, r15
    rax = v3888;

    // 0x141a32e86: imul rax, r13
    rax = v3896;

    // 0x141a32e8a: mov r12, r13
    r12 = v3372;

    // 0x141a32e97: mov r9, r11
    r9 = v2792;

    // 0x141a32eb8: mov r11, rdi
    r11 = v3863;

    // 0x141a32ebe: mov rdx, rax
    rdx = v3956;

    // 0x141a32ed2: mov rax, r11
    rax = v3988;

    // 0x141a32ed5: imul rax, r13
    rax = v3996;

    // 0x141a32efe: mov rcx, r14
    rcx = v3854;

    // 0x141a32f01: mov rdx, rdi
    rdx = v3863;

    // 0x141a32f04: mov r14, rdi
    r14 = v3863;

    // 0x141a32f0a: mov r8, rax
    r8 = v4052;

    // 0x141a32f1e: mov rax, r14
    rax = v4088;

    // 0x141a32f21: imul rax, r13
    rax = v4096;

    // 0x141a32f4a: mov rdi, rcx
    rdi = v4059;

    // 0x141a32f4d: mov rcx, rdx
    rcx = v4061;

    // 0x141a32f50: mov r8, rdx
    r8 = v4061;

    // 0x141a32f63: imul rdx, r13
    rdx = v4175;

    // 0x141a32f6a: mov r13, r9
    r13 = v3906;

    // 0x141a32f7a: mov r9, qword ptr [rbp - 0x18]
    r9 = v3228;

    // 0x141a32f8f: mov rcx, r8
    rcx = v4163;

    // 0x141a32fa9: imul rdx, r12
    rdx = v4252;

    // 0x141a32fd3: mov r10, rdi
    r10 = v4159;

    // 0x141a32fdd: mov rax, r8
    rax = v4163;

    // 0x141a32ff0: imul rcx, r12
    rcx = v4332;

    // 0x141a33004: mov rdx, rsi
    rdx = v3850;

    // 0x141a33007: xor rdx, r8
    rdx = v4360;

    // 0x141a3300e: mov rcx, rdx
    rcx = v4371;

    // 0x141a33015: mov rax, rdx
    rax = v4371;

    // 0x141a3302c: mov rdx, rsi
    rdx = v3850;

    // 0x141a3302f: mov rdi, rsi
    rdi = v3850;

    // 0x141a33032: xor rdx, rbx
    rdx = v4407;

    // 0x141a33039: mov rcx, rdx
    rcx = v4420;

    // 0x141a33040: mov rsi, rdx
    rsi = v4420;

    // 0x141a33062: mov r8, rdi
    r8 = v4411;

    // 0x141a33065: mov r13, rdi
    r13 = v4411;

    // 0x141a33068: xor r8, rdx
    r8 = v4471;

    // 0x141a3306f: mov rcx, r8
    rcx = v4484;

    // 0x141a33076: mov rbx, r8
    rbx = v4484;

    // 0x141a3308d: mov rax, rcx
    rax = v4515;

    // 0x141a330d1: or rcx, rax
    rcx = v4522;

    // 0x141a330e1: mov r8, r13
    r8 = v4475;

    // 0x141a330eb: mov rax, r13
    rax = v4475;

    // 0x141a330ee: xor rax, r10
    rax = v4608;

    // 0x141a330f5: mov rcx, rax
    rcx = v4632;

    // 0x141a330fc: mov r13, rax
    r13 = v4632;

    // 0x141a3313c: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2860;

    // 0x141a33142: mov r13, qword ptr [rbp - 0x10]
    r13 = v2866;

    // 0x141a3314a: imul rax, rcx
    rax = v4734;

    // 0x141a3314e: mov rsi, rcx
    rsi = v4725;

    // 0x141a33151: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4163;

    // 0x141a33165: imul rdx, r12
    rdx = v4752;

    // 0x141a33176: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3228;

    // 0x141a33192: imul rcx, rsi
    rcx = v4809;

    // 0x141a3319d: imul rax, r12
    rax = v4823;

    // 0x141a331a4: mov rax, r13
    rax = v4732;

    // 0x141a331b8: imul rax, rsi
    rax = v4862;

    // 0x141a331c3: imul r11, r12
    r11 = v4874;

    // 0x141a331cc: mov rax, r13
    rax = v4732;

    // 0x141a331e0: imul rax, rsi
    rax = v4925;

    // 0x141a331ee: imul r15, r12
    r15 = v4937;

    // 0x141a331f7: mov rax, r13
    rax = v4732;

    // 0x141a3320b: imul rax, rsi
    rax = v4988;

    // 0x141a33216: imul r14, r12
    r14 = v5000;

    // 0x141a3321a: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4159;

    // 0x141a33235: mov rax, r13
    rax = v4732;

    // 0x141a3324c: imul rax, rsi
    rax = v5056;

    // 0x141a33254: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3107;

    // 0x141a33279: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3213;

    // 0x141a33286: mov rcx, rdi
    rcx = v5081;

    // 0x141a33289: imul rcx, r12
    rcx = v5126;

    // 0x141a3329e: mov rcx, r13
    rcx = v4732;

    // 0x141a332b1: imul rax, rsi
    rax = v5164;

    // 0x141a332fa: add rsi, r8
    rsi = v5232;

    // 0x141a332fd: imul rcx, r12
    rcx = v5197;

    // 0x141a3331b: mov r14, qword ptr [rbp - 0x30]
    r14 = v2829;

    // 0x141a3331f: imul rdi, r14
    rdi = v5266;

    // 0x141a33333: mov rcx, r9
    rcx = v5108;

    // 0x141a33336: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3200;

    // 0x141a3333a: sub rcx, rdi
    rcx = t3;

    // 0x141a3333d: add rax, rcx
    rax = t4;

    // 0x141a3334a: add rsi, rax
    rsi = t5;

    // 0x141a3335a: add rax, rcx
    rax = t6;

    // 0x141a3335d: imul rsi, r12
    rsi = v5343;

    // 0x141a33361: add rdi, rsi
    rdi = t7;

    // 0x141a33364: mov rcx, rdi
    rcx = v5372;

    // 0x141a33367: sub rax, rsi
    rax = t8;

    // 0x141a33374: add rdi, rax
    rdi = t9;

    // 0x141a33377: imul rdi, r14
    rdi = v5392;

    // 0x141a3337b: add rdi, rcx
    rdi = t10;

    // 0x141a33388: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4475;

    // 0x141a3338f: mov r9, r13
    r9 = v5414;

    // 0x141a33392: xor r9, rsi
    r9 = v5412;

    // 0x141a33399: mov rcx, r9
    rcx = v5425;

    // 0x141a333a0: mov rax, r9
    rax = v5425;

    // 0x141a333b4: mov r10, r13
    r10 = v5414;

    // 0x141a333b7: xor r10, r8
    r10 = v5454;

    // 0x141a333be: mov rcx, r10
    rcx = v5465;

    // 0x141a333c5: mov r11, r10
    r11 = v5465;

    // 0x141a333e7: mov r9, r13
    r9 = v5414;

    // 0x141a333ea: xor r9, r8
    r9 = v5516;

    // 0x141a333f1: mov rcx, r9
    rcx = v5527;

    // 0x141a333f8: mov rsi, r9
    rsi = v5527;

    // 0x141a33416: mov r9, r13
    r9 = v5414;

    // 0x141a33419: xor r9, r8
    r9 = v5574;

    // 0x141a33420: mov rcx, r9
    rcx = v5585;

    // 0x141a33427: mov r10, r9
    r10 = v5585;

    // 0x141a3347e: mov r9, r13
    r9 = v5414;

    // 0x141a33481: xor r9, r8
    r9 = v5694;

    // 0x141a33488: mov rcx, r9
    rcx = v5705;

    // 0x141a3348f: mov r10, r9
    r10 = v5705;

    // 0x141a334da: sub rdi, rsi
    rdi = v5801;

    // 0x141a334dd: imul rdi, qword ptr [rbp - 0x40]
    rdi = v5803;

    // 0x141a334e2: add rdi, rsi
    rdi = v5811;

    // 0x141a334ef: mov rax, r13
    rax = v5414;

    // 0x141a334f2: xor rax, rsi
    rax = v5823;

    // 0x141a334f9: mov rcx, rax
    rcx = v5834;

    // 0x141a33500: mov rdx, rax
    rdx = v5834;

    // 0x141a33517: mov r9, r13
    r9 = v5414;

    // 0x141a3351a: xor r9, r8
    r9 = v5870;

    // 0x141a33521: mov rcx, r9
    rcx = v5881;

    // 0x141a33528: mov rax, r9
    rax = v5881;

    // 0x141a3354a: mov r8, r13
    r8 = v5414;

    // 0x141a3354d: xor r8, rsi
    r8 = v5932;

    // 0x141a33554: mov rcx, r8
    rcx = v5943;

    // 0x141a3355b: mov r9, r8
    r9 = v5943;

    // 0x141a335a3: imul r9, rsi
    r9 = v6019;

    // 0x141a335ba: mov r8, r13
    r8 = v5414;

    // 0x141a335bd: xor r8, rsi
    r8 = v6060;

    // 0x141a335c4: mov rcx, r8
    rcx = v6071;

    // 0x141a335cb: mov r10, r8
    r10 = v6071;

    // 0x141a335f2: mov r11, rsi
    r11 = v6135;

    // 0x141a335ff: mov r8, r13
    r8 = v5414;

    // 0x141a33602: xor r8, rsi
    r8 = v6139;

    // 0x141a33609: mov rcx, r8
    rcx = v6150;

    // 0x141a33610: mov r10, r8
    r10 = v6150;

    // 0x141a33620: mov r12, r11
    r12 = v6181;

    // 0x141a33638: mov rax, r10
    rax = v6212;

    // 0x141a3364b: mov rsi, r13
    rsi = v5414;

    // 0x141a3364e: xor rsi, rdx
    rsi = v6248;

    // 0x141a33655: mov rcx, rsi
    rcx = v6259;

    // 0x141a3365c: mov rbx, rsi
    rbx = v6259;

    // 0x141a33684: mov rdx, r13
    rdx = v5414;

    // 0x141a33687: xor rdx, rax
    rdx = v6309;

    // 0x141a3368e: mov rcx, rdx
    rcx = v6320;

    // 0x141a33695: mov rsi, rdx
    rsi = v6320;

    // 0x141a336b6: mov r8, rax
    r8 = v6369;

    // 0x141a336c7: mov rdx, r13
    rdx = v5414;

    // 0x141a336ca: xor rdx, rax
    rdx = v6389;

    // 0x141a336d1: mov rcx, rdx
    rcx = v6400;

    // 0x141a336d8: mov rsi, rdx
    rsi = v6400;

    // 0x141a336f9: mov rdx, rax
    rdx = v6449;

    // 0x141a33704: mov rax, r15
    rax = v5020;

    // 0x141a33717: lea rax, [r9 + r11]
    rax = v6040;

    // 0x141a33733: imul r15, rcx
    r15 = v6503;

    // 0x141a33737: mov rcx, r8
    rcx = v6376;

    // 0x141a3374a: mov r8, r13
    r8 = v5414;

    // 0x141a3374d: xor r8, rsi
    r8 = v6539;

    // 0x141a33754: mov rcx, r8
    rcx = v6550;

    // 0x141a3375b: mov r10, r8
    r10 = v6550;

    // 0x141a33788: mov r10, rcx
    r10 = v6631;

    // 0x141a33795: mov r8, r13
    r8 = v5414;

    // 0x141a33798: xor r8, rsi
    r8 = v6635;

    // 0x141a3379f: mov rcx, r8
    rcx = v6646;

    // 0x141a337a6: mov r14, r8
    r14 = v6646;

    // 0x141a337c4: mov rcx, r14
    rcx = v6695;

    // 0x141a337cd: sub rcx, r11
    rcx = v6723;

    // 0x141a337e4: mov r14, r10
    r14 = v6677;

    // 0x141a337ea: add r12, rdx
    r12 = v6763;

    // 0x141a33807: add rdi, rdx
    rdi = v6805;

    // 0x141a33817: mov rax, qword ptr [rbp - 0x30]
    rax = v2829;

    // 0x141a33825: mov r12, rax
    r12 = v6840;

    // 0x141a33828: add rdx, rcx
    rdx = v6823;

    // 0x141a33839: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3174;

    // 0x141a33840: lea rax, [r10 + r9]
    rax = t11;

    // 0x141a33853: imul rsi, r10
    rsi = t12;

    // 0x141a33857: mov rdi, r9
    rdi = v6867;

    // 0x141a3385a: sub rdi, rax
    rdi = v6883;

    // 0x141a3385d: add rsi, rdi
    rsi = t13;

    // 0x141a33860: mov r15, qword ptr [rbp - 0x40]
    r15 = v4740;

    // 0x141a33864: imul rsi, r15
    rsi = v6893;

    // 0x141a33868: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4159;

    // 0x141a33878: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3542;

    // 0x141a3387f: mov rdx, r11
    rdx = v6926;

    // 0x141a33885: add rdx, rdi
    rdx = v6885;

    // 0x141a33888: sub rdx, rsi
    rdx = t14;

    // 0x141a3388b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6027;

    // 0x141a3388f: imul rdx, rbx
    rdx = v6945;

    // 0x141a33893: add rax, rsi
    rax = v6903;

    // 0x141a33896: sub r10, rax
    r10 = t15;

    // 0x141a33899: sub r10, rdx
    r10 = t16;

    // 0x141a338a2: mov r8, r11
    r8 = v6926;

    // 0x141a338a8: add r10, r9
    r10 = t17;

    // 0x141a338b9: lea r9, [rdi + r8]
    r9 = v6885;

    // 0x141a338bd: add rcx, rdi
    rcx = v6885;

    // 0x141a338c0: sub r9, rsi
    r9 = t18;

    // 0x141a338c3: sub rcx, rsi
    rcx = t19;

    // 0x141a338c6: sub r9, rdx
    r9 = t20;

    // 0x141a338c9: sub rcx, rdx
    rcx = t21;

    // 0x141a338cc: add rax, rdx
    rax = t22;

    // 0x141a338cf: mov rsi, r10
    rsi = v7001;

    // 0x141a338d2: mov rdx, r10
    rdx = v7001;

    // 0x141a338d5: mov r8, qword ptr [rbp - 0x20]
    r8 = v6181;

    // 0x141a338dd: sub r9, rdx
    r9 = v7041;

    // 0x141a338e0: sub rcx, rdx
    rcx = v7049;

    // 0x141a338e3: sub rsi, rdx
    rsi = v7065;

    // 0x141a338e6: add rax, rdx
    rax = v7057;

    // 0x141a338e9: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6511;

    // 0x141a338ed: imul r9, rdi
    r9 = v7075;

    // 0x141a338f1: sub rcx, r9
    rcx = t23;

    // 0x141a338f4: sub rsi, r9
    rsi = t24;

    // 0x141a338f7: add rax, r9
    rax = t25;

    // 0x141a33902: sub rsi, rcx
    rsi = v7121;

    // 0x141a33905: add rax, rcx
    rax = v7129;

    // 0x141a33912: add rcx, rax
    rcx = t26;

    // 0x141a3391d: add rcx, rsi
    rcx = v7170;

    // 0x141a33927: mov rcx, r15
    rcx = v6901;

    // 0x141a3392a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3187;

    // 0x141a33931: imul rcx, rdx
    rcx = v7214;

    // 0x141a3393f: imul rax, rcx
    rax = t27;

    // 0x141a33943: add rax, rdx
    rax = t28;

    // 0x141a33946: sub r13, rdx
    r13 = t29;

    // 0x141a33953: imul rdx, rcx
    rdx = t30;

    // 0x141a33957: add r13, rdx
    r13 = t31;

    // 0x141a3395a: mov rcx, r13
    rcx = v7248;

    // 0x141a3395d: imul rcx, rbx
    rcx = v7256;

    // 0x141a33961: add rax, rcx
    rax = t32;

    // 0x141a33964: sub rdx, rcx
    rdx = t33;

    // 0x141a33967: sub r13, rcx
    r13 = t34;

    // 0x141a3396a: mov rcx, rdx
    rcx = v7270;

    // 0x141a33971: add rax, rcx
    rax = v7262;

    // 0x141a33974: sub r13, rcx
    r13 = v7278;

    // 0x141a33977: sub rdx, rcx
    rdx = v7270;

    // 0x141a3397a: or r14, rdi
    r14 = v7107;

    // 0x141a33981: imul r13, r14
    r13 = v7300;

    // 0x141a33985: add rax, r13
    rax = t35;

    // 0x141a33988: sub rdx, r13
    rdx = t36;

    // 0x141a3398f: add rdx, rax
    rdx = v7338;

    // 0x141a33999: mov rax, r15
    rax = v6901;

    // 0x141a3399c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3215;

    // 0x141a339a3: imul rax, rcx
    rax = v7379;

    // 0x141a339b1: imul r14, rax
    r14 = t37;

    // 0x141a339bf: imul r15, rax
    r15 = t38;

    // 0x141a339c3: add r14, rcx
    r14 = t39;

    // 0x141a339d2: mov rax, r11
    rax = v6926;

    // 0x141a33a0e: or r8, rcx
    r8 = v7489;

    // 0x141a33a14: mov r12, r11
    r12 = v6926;

    // 0x141a33a78: or r12, rax
    r12 = v7678;

    // 0x141a33ab8: btr r12, 0x3f
    r12 = v7685;

    // 0x141a33abd: add r12, rax
    r12 = v7797;

    // 0x141a33ac0: mov rsi, r15
    rsi = v7393;

    // 0x141a33ac3: sub rsi, qword ptr [rbp - 0xb8]
    rsi = t40;

    // 0x141a33aca: mov rdx, r11
    rdx = v6926;

    // 0x141a33aee: or r11, rax
    r11 = v7863;

    // 0x141a33af1: add r12, rsi
    r12 = v7817;

    // 0x141a33af4: imul r12, qword ptr [rbp - 0x10]
    r12 = v7886;

    // 0x141a33af9: add r14, r12
    r14 = t41;

    // 0x141a33afc: sub r15, r12
    r15 = t42;

    // 0x141a33aff: mov rax, r15
    rax = v7906;

    // 0x141a33b6c: or rcx, rdi
    rcx = v8082;

    // 0x141a33b7d: add rcx, rsi
    rcx = v7817;

    // 0x141a33b80: add rdx, rsi
    rdx = v7817;

    // 0x141a33b83: sub rcx, r12
    rcx = t43;

    // 0x141a33b86: sub rdx, r12
    rdx = t44;

    // 0x141a33b89: sub rcx, rax
    rcx = v8118;

    // 0x141a33b8c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6511;

    // 0x141a33b90: imul rcx, rbx
    rcx = v8134;

    // 0x141a33b94: sub rdx, rax
    rdx = v8126;

    // 0x141a33b97: add rax, rcx
    rax = v8144;

    // 0x141a33b9a: sub rdx, rcx
    rdx = t45;

    // 0x141a33b9d: add r14, rax
    r14 = t46;

    // 0x141a33ba0: sub r15, rax
    r15 = t47;

    // 0x141a33ba3: mov r12, qword ptr [rbp - 0x28]
    r12 = v6761;

    // 0x141a33bab: add r14, rdx
    r14 = v8172;

    // 0x141a33bae: sub r15, rdx
    r15 = v8180;

    // 0x141a33bb1: mov r13, qword ptr [rbp - 0x58]
    r13 = v6846;

    // 0x141a33bb9: add r15, r14
    r15 = v8194;

    // 0x141a33bc6: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4159;

    // 0x141a33bda: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2831;

    // 0x141a33bf5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4740;

    // 0x141a33bf9: mov r10, qword ptr [rbp - 0x38]
    r10 = v5779;

    // 0x141a33bfd: or rdi, r10
    rdi = v8261;

    // 0x141a33c00: imul rdi, rsi
    rdi = v8253;

    // 0x141a33c24: mov r11, qword ptr [rbp - 0x10]
    r11 = v6027;

    // 0x141a33c28: imul r9, r11
    r9 = v8303;

    // 0x141a33c42: mov r14, qword ptr [rbp - 0x20]
    r14 = v6181;

    // 0x141a33c4a: lea rax, [r9 + rsi]
    rax = v8342;

    // 0x141a33c61: sub rcx, rsi
    rcx = v8376;

    // 0x141a33c64: imul r8, rbx
    r8 = v8368;

    // 0x141a33c7f: sub rcx, rsi
    rcx = v8404;

    // 0x141a33c85: add rsi, rax
    rsi = v8396;

    // 0x141a33c99: add rax, rcx
    rax = v8452;

    // 0x141a33c9c: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4694;

    // 0x141a33ca3: or rsi, qword ptr [rbp - 0xf8]
    rsi = v4515;

    // 0x141a33caa: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2860;

    // 0x141a33cb3: or rsi, qword ptr [rbp - 0x100]
    rsi = v4555;

    // 0x141a33cc2: mov rcx, r13
    rcx = v8210;

    // 0x141a33cc5: or rcx, r11
    rcx = v8311;

    // 0x141a33cc8: mov r9, r14
    r9 = v8350;

    // 0x141a33ccb: or rcx, r14
    rcx = v8517;

    // 0x141a33cd2: or rcx, rdx
    rcx = v8533;

    // 0x141a33cdf: imul rdx, rcx
    rdx = v8547;

    // 0x141a33cf0: imul rcx, qword ptr [rbp - 0x110]
    rcx = v3230;

    // 0x141a33cf8: mov r12, qword ptr [rbp - 0x68]
    r12 = v6613;

    // 0x141a33d00: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3243;

    // 0x141a33d07: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3676;

    // 0x141a33d0e: sub rsi, rdi
    rsi = v8576;

    // 0x141a33d34: mov r12, qword ptr [rbp - 0x128]
    r12 = v2991;

    // 0x141a33d3b: mov r11, qword ptr [rbp - 0x30]
    r11 = v6848;

    // 0x141a33d43: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7193;

    // 0x141a33d4f: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7358;

    // 0x141a33d80: or rax, r13
    rax = v8210;

    // 0x141a33d87: add rax, rdi
    rax = v8578;

    // 0x141a33da3: mov rsi, r10
    rsi = v8263;

    // 0x141a33db4: sub rcx, rax
    rcx = v8778;

    // 0x141a33db7: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4740;

    // 0x141a33dbb: imul rcx, rdi
    rcx = v8780;

    // 0x141a33dbf: add rcx, rax
    rcx = v8790;

    // 0x141a33dc2: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6212;

    // 0x141a33ddd: add rax, rcx
    rax = v8794;

    // 0x141a33de0: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6695;

    // 0x141a33df4: mov r10, qword ptr [rbp - 0x28]
    r10 = v6761;

    // 0x141a33dfc: add rcx, rax
    rcx = v8826;

    // 0x141a33e24: add rdx, rax
    rdx = v8888;

    // 0x141a33e55: add rcx, rdx
    rcx = v8931;

    // 0x141a33e58: imul rcx, rdi
    rcx = v8933;

    // 0x141a33e6c: imul rsi, qword ptr [rbp - 0x10]
    rsi = v8955;

    // 0x141a33e85: sub rdx, rdi
    rdx = v8967;

    // 0x141a33e95: imul r8, qword ptr [rbp - 0x18]
    r8 = v8999;

    // 0x141a33eae: sub rdx, r9
    rdx = v9011;

    // 0x141a33ec2: add rax, qword ptr [rbp - 0xc0]
    rax = v3213;

    // 0x141a33ecf: add rax, rdi
    rax = v9071;

    // 0x141a33ed5: add rax, r9
    rax = v9087;

    // 0x141a33ed8: add rax, r10
    rax = v9095;

    // 0x141a33ef2: pop rbp
    rbp = v2057;

    // 0x140449cf3: mov rsp, r12
    rsp = v8633;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8648;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8661;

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
    r9 = v8216;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8464;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8563;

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
    rdx = v8743;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9161;

    // 0x14014ff7b: mov rax, rcx
    rax = v9155;

    // 0x14014ff88: mov r10, rsi
    r10 = v9289;

    // 0x14014ff8b: imul r10, r8
    r10 = t48;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9297;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t49;

    // 0x14014ff96: mov rcx, r10
    rcx = v9297;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t50;

    // 0x14014ff9d: shr rbx, cl
    rbx = t51;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9211;

    // 0x14014ffa3: xor rbx, r10
    rbx = t52;

    // 0x14014ffa6: imul rbx, r8
    rbx = t53;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t54;

    // 0x14014ffad: shl rax, 0x30
    rax = t55;

    // 0x14014ffb1: or rax, r9
    rax = t56;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t57;

    // 0x14014ffc9: neg rcx
    rcx = t58;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t59;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t60;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t61;

    // 0x14014fff8: imul rdx, rbx
    rdx = t62;

    // 0x140150003: sub r9, rdx
    r9 = t63;

    // 0x140150006: mov rdx, rax
    rdx = v9353;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t64;
    *(uint8_t*)0x7fff001fee4e = t65;
    *(uint8_t*)0x7fff001fee4d = t66;
    *(uint8_t*)0x7fff001fee4c = t67;
    *(uint8_t*)0x7fff001fee4b = t68;
    *(uint8_t*)0x7fff001fee4a = t69;
    *(uint8_t*)0x7fff001fee49 = t70;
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
    *(uint8_t*)0x7fff001fee77 = t71;
    *(uint8_t*)0x7fff001fee76 = t72;
    *(uint8_t*)0x7fff001fee75 = t73;
    *(uint8_t*)0x7fff001fee74 = t74;
    *(uint8_t*)0x7fff001fee73 = t75;
    *(uint8_t*)0x7fff001fee72 = t76;
    *(uint8_t*)0x7fff001fee71 = t77;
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
    *(uint8_t*)0x7fff001fee97 = t78;
    *(uint8_t*)0x7fff001fee96 = t79;
    *(uint8_t*)0x7fff001fee95 = t80;
    *(uint8_t*)0x7fff001fee94 = t81;
    *(uint8_t*)0x7fff001fee93 = t82;
    *(uint8_t*)0x7fff001fee92 = t83;
    *(uint8_t*)0x7fff001fee91 = t84;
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
    *(uint8_t*)0x7fff001feecf = t85;
    *(uint8_t*)0x7fff001feece = t86;
    *(uint8_t*)0x7fff001feecd = t87;
    *(uint8_t*)0x7fff001feecc = t88;
    *(uint8_t*)0x7fff001feecb = t89;
    *(uint8_t*)0x7fff001feeca = t90;
    *(uint8_t*)0x7fff001feec9 = t91;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t92;
    *(uint8_t*)0x7fff001fee26 = t93;
    *(uint8_t*)0x7fff001fee25 = t94;
    *(uint8_t*)0x7fff001fee24 = t95;
    *(uint8_t*)0x7fff001fee23 = t96;
    *(uint8_t*)0x7fff001fee22 = t97;
    *(uint8_t*)0x7fff001fee21 = t98;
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
    *(uint8_t*)0x7fff001fef2f = t99;
    *(uint8_t*)0x7fff001fef2e = t100;
    *(uint8_t*)0x7fff001fef2d = t101;
    *(uint8_t*)0x7fff001fef2c = t102;
    *(uint8_t*)0x7fff001fef2b = t103;
    *(uint8_t*)0x7fff001fef2a = t104;
    *(uint8_t*)0x7fff001fef29 = t105;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t106;
    *(uint8_t*)0x7fff001fef3e = t107;
    *(uint8_t*)0x7fff001fef3d = t108;
    *(uint8_t*)0x7fff001fef3c = t109;
    *(uint8_t*)0x7fff001fef3b = t110;
    *(uint8_t*)0x7fff001fef3a = t111;
    *(uint8_t*)0x7fff001fef39 = t112;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t113;
    *(uint8_t*)0x7fff001fef46 = t114;
    *(uint8_t*)0x7fff001fef45 = t115;
    *(uint8_t*)0x7fff001fef44 = t116;
    *(uint8_t*)0x7fff001fef43 = t117;
    *(uint8_t*)0x7fff001fef42 = t118;
    *(uint8_t*)0x7fff001fef41 = t119;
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
    *(uint8_t*)0x7fff001fef67 = t120;
    *(uint8_t*)0x7fff001fef66 = t121;
    *(uint8_t*)0x7fff001fef65 = t122;
    *(uint8_t*)0x7fff001fef64 = t123;
    *(uint8_t*)0x7fff001fef63 = t124;
    *(uint8_t*)0x7fff001fef62 = t125;
    *(uint8_t*)0x7fff001fef61 = t126;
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
    *(uint8_t*)0x7fff001fef97 = t127;
    *(uint8_t*)0x7fff001fef96 = t128;
    *(uint8_t*)0x7fff001fef95 = t129;
    *(uint8_t*)0x7fff001fef94 = t130;
    *(uint8_t*)0x7fff001fef93 = t131;
    *(uint8_t*)0x7fff001fef92 = t132;
    *(uint8_t*)0x7fff001fef91 = t133;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t134;
    *(uint8_t*)0x7fff001fef9e = t135;
    *(uint8_t*)0x7fff001fef9d = t136;
    *(uint8_t*)0x7fff001fef9c = t137;
    *(uint8_t*)0x7fff001fef9b = t138;
    *(uint8_t*)0x7fff001fef9a = t139;
    *(uint8_t*)0x7fff001fef99 = t140;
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
    *(uint8_t*)0x7fff001fefb7 = t141;
    *(uint8_t*)0x7fff001fefb6 = t142;
    *(uint8_t*)0x7fff001fefb5 = t143;
    *(uint8_t*)0x7fff001fefb4 = t144;
    *(uint8_t*)0x7fff001fefb3 = t145;
    *(uint8_t*)0x7fff001fefb2 = t146;
    *(uint8_t*)0x7fff001fefb1 = t147;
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

    // 0x14047ba40: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418e358e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418e359f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a32a98: push rbp
    *(uint8_t*)0x7fff001fee37 = t120;
    *(uint8_t*)0x7fff001fee36 = t121;
    *(uint8_t*)0x7fff001fee35 = t122;
    *(uint8_t*)0x7fff001fee34 = t123;
    *(uint8_t*)0x7fff001fee33 = t124;
    *(uint8_t*)0x7fff001fee32 = t125;
    *(uint8_t*)0x7fff001fee31 = t126;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a32abd: cmp r8, rax
    *(bytes<0>*)<sym> = 0x470574f78f49d7d;

    // 0x141a32ac0: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141a32ad0: cmp r8, rax
    *(bytes<0>*)<sym> = 0x470574f78f49d7e;

    // 0x141a32ae1: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2831;

    // 0x141a32b0e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2866;

    // 0x141a32b29: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2860;

    // 0x141a32b68: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x184ba0cc0aaea4f5;

    // 0x141a32b6b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141a32b7e: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x184ba0cc0aaea4f6;

    // 0x141a32b87: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3010;

    // 0x141a32bc7: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v2968;

    // 0x141a32bdb: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3107;

    // 0x141a32bf3: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2991;

    // 0x141a32c05: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0xf;
    *(uint8_t*)0x7fff001fed6e = 0xa8;
    *(uint8_t*)0x7fff001fed6d = 0x6;
    *(uint8_t*)0x7fff001fed6c = 0x3e;
    *(uint8_t*)0x7fff001fed6b = 0xc1;
    *(uint8_t*)0x7fff001fed6a = 0xdb;
    *(uint8_t*)0x7fff001fed69 = 0x7;
    *(uint64_t*)0x7fff001fed68 = v3161;

    // 0x141a32c10: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t148;
    *(uint8_t*)0x7fff001fed96 = t149;
    *(uint8_t*)0x7fff001fed95 = t150;
    *(uint8_t*)0x7fff001fed94 = t151;
    *(uint8_t*)0x7fff001fed93 = t152;
    *(uint8_t*)0x7fff001fed92 = t153;
    *(uint8_t*)0x7fff001fed91 = t154;
    *(uint64_t*)0x7fff001fed90 = v3174;

    // 0x141a32c1b: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t155;
    *(uint8_t*)0x7fff001fed8e = t156;
    *(uint8_t*)0x7fff001fed8d = t157;
    *(uint8_t*)0x7fff001fed8c = t158;
    *(uint8_t*)0x7fff001fed8b = t159;
    *(uint8_t*)0x7fff001fed8a = t160;
    *(uint8_t*)0x7fff001fed89 = t161;
    *(uint64_t*)0x7fff001fed88 = v3187;

    // 0x141a32c26: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t162;
    *(uint8_t*)0x7fff001fedfe = t163;
    *(uint8_t*)0x7fff001fedfd = t164;
    *(uint8_t*)0x7fff001fedfc = t165;
    *(uint8_t*)0x7fff001fedfb = t166;
    *(uint8_t*)0x7fff001fedfa = t167;
    *(uint8_t*)0x7fff001fedf9 = t168;
    *(uint64_t*)0x7fff001fedf8 = v3200;

    // 0x141a32c38: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t169;
    *(uint8_t*)0x7fff001fed7e = t170;
    *(uint8_t*)0x7fff001fed7d = t171;
    *(uint8_t*)0x7fff001fed7c = t172;
    *(uint8_t*)0x7fff001fed7b = t173;
    *(uint8_t*)0x7fff001fed7a = t174;
    *(uint8_t*)0x7fff001fed79 = t175;
    *(uint64_t*)0x7fff001fed78 = v3215;

    // 0x141a32c4d: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t176;
    *(uint8_t*)0x7fff001fed26 = t177;
    *(uint8_t*)0x7fff001fed25 = t178;
    *(uint8_t*)0x7fff001fed24 = t179;
    *(uint8_t*)0x7fff001fed23 = t180;
    *(uint8_t*)0x7fff001fed22 = t181;
    *(uint8_t*)0x7fff001fed21 = t182;
    *(uint64_t*)0x7fff001fed20 = v3230;

    // 0x141a32c5b: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t183;
    *(uint8_t*)0x7fff001fed16 = t184;
    *(uint8_t*)0x7fff001fed15 = t185;
    *(uint8_t*)0x7fff001fed14 = t186;
    *(uint8_t*)0x7fff001fed13 = t187;
    *(uint8_t*)0x7fff001fed12 = t188;
    *(uint8_t*)0x7fff001fed11 = t189;
    *(uint64_t*)0x7fff001fed10 = v3243;

    // 0x141a32c7a: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v3272;

    // 0x141a32c8e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t190;
    *(uint8_t*)0x7fff001fee1e = t191;
    *(uint8_t*)0x7fff001fee1d = t192;
    *(uint8_t*)0x7fff001fee1c = t193;
    *(uint8_t*)0x7fff001fee1b = t194;
    *(uint8_t*)0x7fff001fee1a = t195;
    *(uint8_t*)0x7fff001fee19 = t196;
    *(uint64_t*)0x7fff001fee18 = v3228;

    // 0x141a32c92: mov qword ptr [rdi + rsi], rdx
    *(uint8_t*)0x7fff001ff0e7 = t197;
    *(uint8_t*)0x7fff001ff0e6 = t198;
    *(uint8_t*)0x7fff001ff0e5 = t199;
    *(uint8_t*)0x7fff001ff0e4 = t200;
    *(uint8_t*)0x7fff001ff0e3 = t201;
    *(uint8_t*)0x7fff001ff0e2 = t202;
    *(uint8_t*)0x7fff001ff0e1 = t203;
    *(uint64_t*)0x7fff001ff0e0 = v3311;

    // 0x141a32cd4: mov word ptr [rsi + rdx], ax
    *(uint8_t*)0x7fff001fece1 = t196;
    *(uint16_t*)0x7fff001fece0 = t204;

    // 0x141a32ce5: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3213;

    // 0x141a32d52: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3542;

    // 0x141a32dbb: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2829;

    // 0x141a32dc3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3676;

    // 0x141a32dea: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3691;

    // 0x141a32e4e: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3823;

    // 0x141a32e72: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3856;

    // 0x141a32ea0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x31;
    *(uint8_t*)0x7fff001fedae = 0x75;
    *(uint8_t*)0x7fff001fedad = 0x38;
    *(uint8_t*)0x7fff001fedac = 0x59;
    *(uint8_t*)0x7fff001fedab = 0x5c;
    *(uint8_t*)0x7fff001fedaa = 0x8a;
    *(uint8_t*)0x7fff001feda9 = 0xbc;
    *(uint64_t*)0x7fff001feda8 = v3916;

    // 0x141a32ec1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xb6;
    *(uint8_t*)0x7fff001fede6 = 0xa6;
    *(uint8_t*)0x7fff001fede5 = 0xa7;
    *(uint8_t*)0x7fff001fede4 = 0xc5;
    *(uint64_t*)0x7fff001fede0 = v3956;

    // 0x141a32ee9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4012;

    // 0x141a32f0d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4052;

    // 0x141a32f35: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4112;

    // 0x141a32f7e: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fece7 = t205;
    *(uint8_t*)0x7fff001fece6 = t206;
    *(uint8_t*)0x7fff001fece5 = t207;
    *(uint8_t*)0x7fff001fece4 = t208;
    *(uint8_t*)0x7fff001fece3 = t209;
    *(uint8_t*)0x7fff001fece2 = t210;
    *(uint8_t*)0x7fff001fece1 = t211;
    *(uint64_t*)0x7fff001fece0 = v4207;

    // 0x141a32f92: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0xff;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0xff;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0xff;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xfc;
    *(uint64_t*)0x7fff001fed58 = v4163;

    // 0x141a32fb0: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v4195;

    // 0x141a32fc1: mov word ptr [rcx + rax], r9w
    *(uint8_t*)0x7fff001fece1 = t211;
    *(uint16_t*)0x7fff001fece0 = t212;

    // 0x141a32fd6: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xf6;
    *(uint8_t*)0x7fff001fed86 = 0xe5;
    *(uint8_t*)0x7fff001fed85 = 0x70;
    *(uint8_t*)0x7fff001fed84 = 0x53;
    *(uint8_t*)0x7fff001fed83 = 0xec;
    *(uint8_t*)0x7fff001fed82 = 0x19;
    *(uint8_t*)0x7fff001fed81 = 0xa;
    *(uint64_t*)0x7fff001fed80 = v4159;

    // 0x141a33090: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4515;

    // 0x141a330ae: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4555;

    // 0x141a330e4: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4475;

    // 0x141a33110: mov qword ptr [rcx + r9], r8
    *(uint64_t*)0x7fff001fece0 = v4610;

    // 0x141a3312b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4694;

    // 0x141a3317a: mov dword ptr [rax + rdi], edx
    *(uint8_t*)0x7fff001fece3 = t213;
    *(uint8_t*)0x7fff001fece2 = t214;
    *(uint8_t*)0x7fff001fece1 = t215;
    *(uint32_t*)0x7fff001fece0 = t216;

    // 0x141a331a1: mov dword ptr [rax + rcx], edx
    *(uint8_t*)0x7fff001fece3 = t213;
    *(uint8_t*)0x7fff001fece2 = t214;
    *(uint8_t*)0x7fff001fece1 = t215;
    *(uint32_t*)0x7fff001fece0 = t216;

    // 0x141a331f2: movups xmmword ptr [r15 + rax], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x141a33230: mov word ptr [r14 + rax], cx
    *(uint16_t*)0x7fff001fece0 = 0x2460;

    // 0x141a33250: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4740;

    // 0x141a3328d: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fece7 = 0xf2;
    *(uint8_t*)0x7fff001fece6 = 0x7a;
    *(uint8_t*)0x7fff001fece5 = 0x87;
    *(uint8_t*)0x7fff001fece4 = 0xae;
    *(uint8_t*)0x7fff001fece3 = 0x94;
    *(uint8_t*)0x7fff001fece2 = 0xa1;
    *(uint8_t*)0x7fff001fece1 = 0x1c;
    *(uint64_t*)0x7fff001fece0 = v5118;

    // 0x141a33458: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0xb0;
    *(uint8_t*)0x7fff001fed9e = 0xc8;
    *(uint8_t*)0x7fff001fed9d = 0x29;
    *(uint8_t*)0x7fff001fed9c = 0x5d;
    *(uint8_t*)0x7fff001fed9b = 0xc;
    *(uint8_t*)0x7fff001fed9a = 0x5d;
    *(uint8_t*)0x7fff001fed99 = 0x67;
    *(uint64_t*)0x7fff001fed98 = v5650;

    // 0x141a334a3: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = t217;
    *(uint8_t*)0x7fff001ff00e = t218;
    *(uint8_t*)0x7fff001ff00d = t219;
    *(uint8_t*)0x7fff001ff00c = t220;
    *(uint8_t*)0x7fff001ff00b = t221;
    *(uint8_t*)0x7fff001ff00a = t222;
    *(uint8_t*)0x7fff001ff009 = t223;
    *(uint64_t*)0x7fff001ff008 = v5404;

    // 0x141a334bb: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5b6b9c4c60a2e845;

    // 0x141a334c8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5779;

    // 0x141a3359f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6027;

    // 0x141a335eb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe7aef83e0cd3ca16;

    // 0x141a33623: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6181;

    // 0x141a33631: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x27;
    *(uint8_t*)0x7fff001feda6 = 0xf2;
    *(uint8_t*)0x7fff001feda5 = 0xb6;
    *(uint8_t*)0x7fff001feda4 = 0x15;
    *(uint8_t*)0x7fff001feda3 = 0x66;
    *(uint8_t*)0x7fff001feda2 = 0x40;
    *(uint8_t*)0x7fff001feda1 = 0x2d;
    *(uint64_t*)0x7fff001feda0 = v6212;

    // 0x141a336b9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x19;
    *(uint8_t*)0x7fff001fedbe = 0x32;
    *(uint8_t*)0x7fff001fedbd = 0xb3;
    *(uint8_t*)0x7fff001fedbc = 0xe8;
    *(uint8_t*)0x7fff001fedbb = 0x82;
    *(uint8_t*)0x7fff001fedba = 0xa9;
    *(uint8_t*)0x7fff001fedb9 = 0x21;
    *(uint64_t*)0x7fff001fedb8 = v6369;

    // 0x141a336fc: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xe0;
    *(uint8_t*)0x7fff001fedb6 = 0x6a;
    *(uint8_t*)0x7fff001fedb5 = 0xb7;
    *(uint8_t*)0x7fff001fedb4 = 0xa7;
    *(uint8_t*)0x7fff001fedb3 = 0x9e;
    *(uint8_t*)0x7fff001fedb2 = 0x78;
    *(uint8_t*)0x7fff001fedb1 = 0xe9;
    *(uint64_t*)0x7fff001fedb0 = v6449;

    // 0x141a3372f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6511;

    // 0x141a33781: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x73;
    *(uint8_t*)0x7fff001fedce = 0x30;
    *(uint8_t*)0x7fff001fedcd = 0xf7;
    *(uint8_t*)0x7fff001fedcc = 0x29;
    *(uint8_t*)0x7fff001fedcb = 0x13;
    *(uint8_t*)0x7fff001fedca = 0x28;
    *(uint8_t*)0x7fff001fedc9 = 0xb5;
    *(uint64_t*)0x7fff001fedc8 = v6613;

    // 0x141a337c0: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0xb2;
    *(uint8_t*)0x7fff001fedc6 = 0xae;
    *(uint8_t*)0x7fff001fedc5 = 0x87;
    *(uint8_t*)0x7fff001fedc4 = 0x62;
    *(uint8_t*)0x7fff001fedc3 = 0x41;
    *(uint8_t*)0x7fff001fedc2 = 0xd9;
    *(uint8_t*)0x7fff001fedc1 = 0x56;
    *(uint64_t*)0x7fff001fedc0 = v6695;

    // 0x141a3382b: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x5a;
    *(uint8_t*)0x7fff001fee06 = 0x52;
    *(uint8_t*)0x7fff001fee05 = 0xab;
    *(uint8_t*)0x7fff001fee04 = 0x69;
    *(uint8_t*)0x7fff001fee03 = 0xb2;
    *(uint8_t*)0x7fff001fee02 = 0x27;
    *(uint8_t*)0x7fff001fee01 = 0xcb;
    *(uint64_t*)0x7fff001fee00 = v6848;

    // 0x141a338fa: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6761;

    // 0x141a33915: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6846;

    // 0x141a33920: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t224;
    *(uint8_t*)0x7fff001fed96 = t225;
    *(uint8_t*)0x7fff001fed95 = t226;
    *(uint8_t*)0x7fff001fed94 = t227;
    *(uint8_t*)0x7fff001fed93 = t228;
    *(uint8_t*)0x7fff001fed92 = t229;
    *(uint8_t*)0x7fff001fed91 = t230;
    *(uint64_t*)0x7fff001fed90 = v7193;

    // 0x141a3397d: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7316;

    // 0x141a33992: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t231;
    *(uint8_t*)0x7fff001fed8e = t232;
    *(uint8_t*)0x7fff001fed8d = t233;
    *(uint8_t*)0x7fff001fed8c = t234;
    *(uint8_t*)0x7fff001fed8b = t235;
    *(uint8_t*)0x7fff001fed8a = t236;
    *(uint8_t*)0x7fff001fed89 = t237;
    *(uint64_t*)0x7fff001fed88 = v7358;

    // 0x141a339dd: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0xff;
    *(uint8_t*)0x7fff001fede2 = 0xff;
    *(uint8_t*)0x7fff001fede1 = 0xff;
    *(uint32_t*)0x7fff001fede0 = 0xffffffff;

    // 0x141a339e6: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a339ef: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141a33a2b: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a33a34: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a33a47: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141a33a7b: cmp ebx, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a33a87: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a33a9a: test edx, 0x1fffc1
    *(bytes<0>*)<sym> = 0x1fffc1;

    // 0x141a33aa6: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0xffffffc1;

    // 0x141a33b22: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x141a33b38: cmp edi, edx
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x141a33b43: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x7fffff;

    // 0x141a33b53: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x7fffff;

    // 0x141a33d3f: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0x5a;
    *(uint8_t*)0x7fff001fee46 = 0x52;
    *(uint8_t*)0x7fff001fee45 = 0xab;
    *(uint8_t*)0x7fff001fee44 = 0x69;
    *(uint8_t*)0x7fff001fee43 = 0xb2;
    *(uint8_t*)0x7fff001fee42 = 0x27;
    *(uint8_t*)0x7fff001fee41 = 0xcb;
    *(uint64_t*)0x7fff001fee40 = v8635;

    // 0x141a33d4a: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t238;
    *(uint8_t*)0x7fff001fee4e = t239;
    *(uint8_t*)0x7fff001fee4d = t240;
    *(uint8_t*)0x7fff001fee4c = t241;
    *(uint8_t*)0x7fff001fee4b = t242;
    *(uint8_t*)0x7fff001fee4a = t243;
    *(uint8_t*)0x7fff001fee49 = t244;
    *(uint64_t*)0x7fff001fee48 = v8648;

    // 0x141a33d56: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t245;
    *(uint8_t*)0x7fff001fee76 = t246;
    *(uint8_t*)0x7fff001fee75 = t247;
    *(uint8_t*)0x7fff001fee74 = t248;
    *(uint8_t*)0x7fff001fee73 = t249;
    *(uint8_t*)0x7fff001fee72 = t250;
    *(uint8_t*)0x7fff001fee71 = t251;
    *(uint64_t*)0x7fff001fee70 = v8661;

    // 0x141a33d5b: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t252;
    *(uint8_t*)0x7fff001fef2e = t253;
    *(uint8_t*)0x7fff001fef2d = t254;
    *(uint8_t*)0x7fff001fef2c = t255;
    *(uint8_t*)0x7fff001fef2b = t256;
    *(uint8_t*)0x7fff001fef2a = t257;
    *(uint8_t*)0x7fff001fef29 = t258;
    *(uint64_t*)0x7fff001fef28 = v8216;

    // 0x141a33d63: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v8464;

    // 0x141a33d6b: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t259;
    *(uint8_t*)0x7fff001fef66 = t260;
    *(uint8_t*)0x7fff001fef65 = t261;
    *(uint8_t*)0x7fff001fef64 = t262;
    *(uint8_t*)0x7fff001fef63 = t263;
    *(uint8_t*)0x7fff001fef62 = t264;
    *(uint8_t*)0x7fff001fef61 = t265;
    *(uint64_t*)0x7fff001fef60 = v8563;

    // 0x141a33d8a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8743;

    // 0x141a33e27: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8900;

    // 0x140449cf6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x9c;
    *(uint64_t*)0x7fff001fee38 = 0x140449cfb;

    // 0x140449d03: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x9d;
    *(uint64_t*)0x7fff001feff8 = 0x140449d07;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t266;
    *(uint8_t*)0x7fff001feff6 = t267;
    *(uint8_t*)0x7fff001feff5 = t268;
    *(uint8_t*)0x7fff001feff4 = t269;
    *(uint8_t*)0x7fff001feff3 = t270;
    *(uint8_t*)0x7fff001feff2 = t271;
    *(uint8_t*)0x7fff001feff1 = t272;
    *(uint64_t*)0x7fff001feff0 = v9167;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t273;
    *(uint8_t*)0x7fff001fefee = t274;
    *(uint8_t*)0x7fff001fefed = t275;
    *(uint8_t*)0x7fff001fefec = t276;
    *(uint8_t*)0x7fff001fefeb = t277;
    *(uint8_t*)0x7fff001fefea = t278;
    *(uint8_t*)0x7fff001fefe9 = t279;
    *(uint64_t*)0x7fff001fefe8 = v9175;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t280;
    *(uint8_t*)0x7fff001fefe6 = t281;
    *(uint8_t*)0x7fff001fefe5 = t282;
    *(uint8_t*)0x7fff001fefe4 = t283;
    *(uint8_t*)0x7fff001fefe3 = t284;
    *(uint8_t*)0x7fff001fefe2 = t285;
    *(uint8_t*)0x7fff001fefe1 = t286;
    *(uint64_t*)0x7fff001fefe0 = v9207;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t287;
    *(uint8_t*)0x7fff001fefde = t288;
    *(uint8_t*)0x7fff001fefdd = t289;
    *(uint8_t*)0x7fff001fefdc = t290;
    *(uint8_t*)0x7fff001fefdb = t291;
    *(uint8_t*)0x7fff001fefda = t292;
    *(uint8_t*)0x7fff001fefd9 = t293;
    *(uint64_t*)0x7fff001fefd8 = v9205;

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
    *(uint8_t*)0x0 = t294;
    *(uint8_t*)0x0 = t294;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t295;
    *(uint8_t*)0x0 = t295;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t296;
    *(uint8_t*)0x0 = t296;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t297;
    *(uint8_t*)0x0 = t297;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t298;
    *(uint8_t*)0x0 = t298;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t299;
    *(uint8_t*)0x0 = t299;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t300;
    *(uint8_t*)0x0 = t300;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t301;
    *(uint8_t*)0x0 = t301;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t302;
    *(uint8_t*)0x0 = t302;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t303;
    *(uint8_t*)0x0 = t303;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t304;
    *(uint8_t*)0x0 = t304;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t305;
    *(uint8_t*)0x0 = t305;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t306;
    *(uint8_t*)0x0 = t306;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t307;
    *(uint8_t*)0x0 = t307;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t308;
    *(uint8_t*)0x0 = t308;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t309;
    *(uint8_t*)0x0 = t309;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t310;
    *(uint8_t*)0x0 = t310;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t311;
    *(uint8_t*)0x0 = t311;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t312;
    *(uint8_t*)0x0 = t312;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t313;
    *(uint8_t*)0x0 = t313;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t314;
    *(uint8_t*)0x0 = t314;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t315;
    *(uint8_t*)0x0 = t315;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t316;
    *(uint8_t*)0x0 = t316;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t317;
    *(uint8_t*)0x0 = t317;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t318;
    *(uint8_t*)0x0 = t318;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;
```
