# Devirtualized pseudocode — chain driver_140437421

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140437421` |
| seed | `0xcc51121a2de46c2a` |
| insns_emulated | `3622` |
| expected_insns | `967` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x59b79f2ca3399d36` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 948 |
| raw mem_writes | 6309 |
| stmts after lifting | 2215 |
| constant-only writes before fold | 1347 |
| constant-only writes after fold  | 1347 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 691 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x59b79f2ca3398930
   rcx = 0x47d0a6af2666aacb
   rdx = 0x995ec93be2f725e9
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x59b79f2ca3399d38
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2794)
    t2 = zext<?>(v2840)
    t3 = (v2872 * v2841)
    t4 = (v2930 + v2880)
    t5 = (v2979 ^ v2797)
    t6 = zext<?>(v3207)
    t7 = (v5242 - v5244)
    t8 = (v5308 - v5244)
    t9 = (v5244 + v5272)
   t10 = (v5327 - v5272)
   t11 = (v5355 - v5335)
   t12 = (v5335 + v5351)
   t13 = (v5272 + v5351)
   t14 = (v5357 - v5351)
   t15 = -(v5373)
   t16 = (v5505 - v5514)
   t17 = (v5524 + v5516)
   t18 = (v5540 & v5240)
   t19 = (v5550 + v5550)
   t20 = (v5240 + v5565)
   t21 = (v5567 - v5557)
   t22 = (v5514 + v5534)
   t23 = (v5569 & v5589)
   t24 = (v5598 >> 0x24)
   t25 = (v5548 >> 0x23)
   t26 = zext<?>(v5614)
   t27 = zext<?>(v5630)
   t28 = (v5571 & v5589)
   t29 = zext<?>(v5654)
   t30 = zext<?>(v5676)
   t31 = (v5677 << 0x24)
   t32 = (v5639 - v5587)
   t33 = (v5692 + v5685)
   t34 = (v5714 - v5587)
   t35 = (v5587 + v5708)
   t36 = (v5534 + v5708)
   t37 = (v5721 - v5708)
   t38 = -(v5731)
   t39 = (v5771 + v5763)
   t40 = (v5850 & v5869)
   t41 = (v5878 - v5871)
   t42 = (v5942 + v5871)
   t43 = (v5956 * v5958)
   t44 = (v5960 - v5871)
   t45 = (v5871 * v5954)
   t46 = (v5996 - v5978)
   t47 = (v6027 & v6008)
   t48 = (v6029 - v5978)
   t49 = (v6044 + v6084)
   t50 = (v6054 - v6084)
   t51 = (v6046 - v6084)
   t52 = (v6632 - v2792)
   t53 = (v6634 - v5280)
   t54 = (v6652 + v6650)
   t55 = concat(extract<63:8>(v6750), 0x1)
   t56 = concat(extract<63:8>(v6750), 0x0)
   t57 = (v6849 * v6851)
   t58 = (v6853 - v6857)
   t59 = (v6851 - v6857)
   t60 = (v6967 * v6969)
   t61 = (v6971 - v6958)
   t62 = (v7260 - v6989)
   t63 = (v7314 - v7332)
   t64 = (v7874 * v7872)
   t65 = (v7880 >> 0x20)
   t66 = (v7889 >> 0x3c)
   t67 = (v7882 >> (zext<64>(extract<7:0>(v7891)) & 0x3f))
   t68 = (v7898 ^ v7876)
   t69 = (v7905 * v7872)
   t70 = (v7912 ^ v7740)
   t71 = (v7936 * v7916)
   t72 = (v7942 ^ v7740)
   t73 = (v7944 ^ v7938)
   t74 = (v7916 * v7870)
   t75 = (v7962 - v7958)
   t76 = extract<63:56>(v2048)
   t77 = extract<55:48>(v2048)
   t78 = extract<47:40>(v2048)
   t79 = extract<39:32>(v2048)
   t80 = extract<31:24>(v2048)
   t81 = extract<23:16>(v2048)
   t82 = extract<15:8>(v2048)
   t83 = extract<63:56>(v2050)
   t84 = extract<55:48>(v2050)
   t85 = extract<47:40>(v2050)
   t86 = extract<39:32>(v2050)
   t87 = extract<31:24>(v2050)
   t88 = extract<23:16>(v2050)
   t89 = extract<15:8>(v2050)
   t90 = extract<63:56>(v2054)
   t91 = extract<55:48>(v2054)
   t92 = extract<47:40>(v2054)
   t93 = extract<39:32>(v2054)
   t94 = extract<31:24>(v2054)
   t95 = extract<23:16>(v2054)
   t96 = extract<15:8>(v2054)
   t97 = extract<63:56>(v2058)
   t98 = extract<55:48>(v2058)
   t99 = extract<47:40>(v2058)
  t100 = extract<39:32>(v2058)
  t101 = extract<31:24>(v2058)
  t102 = extract<23:16>(v2058)
  t103 = extract<15:8>(v2058)
  t104 = extract<63:56>(v2056)
  t105 = extract<55:48>(v2056)
  t106 = extract<47:40>(v2056)
  t107 = extract<39:32>(v2056)
  t108 = extract<31:24>(v2056)
  t109 = extract<23:16>(v2056)
  t110 = extract<15:8>(v2056)
  t111 = extract<63:56>(v2051)
  t112 = extract<55:48>(v2051)
  t113 = extract<47:40>(v2051)
  t114 = extract<39:32>(v2051)
  t115 = extract<31:24>(v2051)
  t116 = extract<23:16>(v2051)
  t117 = extract<15:8>(v2051)
  t118 = extract<63:56>(v2053)
  t119 = extract<55:48>(v2053)
  t120 = extract<47:40>(v2053)
  t121 = extract<39:32>(v2053)
  t122 = extract<31:24>(v2053)
  t123 = extract<23:16>(v2053)
  t124 = extract<15:8>(v2053)
  t125 = extract<63:56>(v2055)
  t126 = extract<55:48>(v2055)
  t127 = extract<47:40>(v2055)
  t128 = extract<39:32>(v2055)
  t129 = extract<31:24>(v2055)
  t130 = extract<23:16>(v2055)
  t131 = extract<15:8>(v2055)
  t132 = extract<63:56>(v2057)
  t133 = extract<55:48>(v2057)
  t134 = extract<47:40>(v2057)
  t135 = extract<39:32>(v2057)
  t136 = extract<31:24>(v2057)
  t137 = extract<23:16>(v2057)
  t138 = extract<15:8>(v2057)
  t139 = extract<63:56>(v2403)
  t140 = extract<55:48>(v2403)
  t141 = extract<47:40>(v2403)
  t142 = extract<39:32>(v2403)
  t143 = extract<31:24>(v2403)
  t144 = extract<23:16>(v2403)
  t145 = extract<15:8>(v2403)
  t146 = extract<63:56>(v2059)
  t147 = extract<55:48>(v2059)
  t148 = extract<47:40>(v2059)
  t149 = extract<39:32>(v2059)
  t150 = extract<31:24>(v2059)
  t151 = extract<23:16>(v2059)
  t152 = extract<15:8>(v2059)
  t153 = extract<63:56>(v2049)
  t154 = extract<55:48>(v2049)
  t155 = extract<47:40>(v2049)
  t156 = extract<39:32>(v2049)
  t157 = extract<31:24>(v2049)
  t158 = extract<23:16>(v2049)
  t159 = extract<15:8>(v2049)
  t160 = extract<31:0>(v2057)
  t161 = extract<63:56>(v2797)
  t162 = extract<55:48>(v2797)
  t163 = extract<47:40>(v2797)
  t164 = extract<39:32>(v2797)
  t165 = extract<31:24>(v2797)
  t166 = extract<23:16>(v2797)
  t167 = extract<15:8>(v2797)
  t168 = (v2794 >> 0x1f)
  t169 = extract<63:56>(v2841)
  t170 = extract<55:48>(v2841)
  t171 = extract<47:40>(v2841)
  t172 = extract<39:32>(v2841)
  t173 = extract<31:24>(v2840)
  t174 = extract<23:16>(v2840)
  t175 = extract<15:8>(v2840)
  t176 = extract<63:56>(v2981)
  t177 = extract<55:48>(v2981)
  t178 = extract<47:40>(v2981)
  t179 = extract<39:32>(v2981)
  t180 = extract<31:24>(v2981)
  t181 = extract<23:16>(v2981)
  t182 = extract<15:8>(v2981)
  t183 = extract<63:56>(v3153)
  t184 = extract<55:48>(v3153)
  t185 = extract<47:40>(v3153)
  t186 = extract<39:32>(v3153)
  t187 = extract<31:24>(v3153)
  t188 = extract<23:16>(v3153)
  t189 = extract<15:8>(v3153)
  t190 = extract<63:56>(v3166)
  t191 = extract<55:48>(v3166)
  t192 = extract<47:40>(v3166)
  t193 = extract<39:32>(v3166)
  t194 = extract<31:24>(v3166)
  t195 = extract<23:16>(v3166)
  t196 = extract<15:8>(v3166)
  t197 = extract<63:56>(v3179)
  t198 = extract<55:48>(v3179)
  t199 = extract<47:40>(v3179)
  t200 = extract<39:32>(v3179)
  t201 = extract<31:24>(v3179)
  t202 = extract<23:16>(v3179)
  t203 = extract<15:8>(v3179)
  t204 = extract<63:56>(v3194)
  t205 = extract<55:48>(v3194)
  t206 = extract<47:40>(v3194)
  t207 = extract<39:32>(v3194)
  t208 = extract<31:24>(v3194)
  t209 = extract<23:16>(v3194)
  t210 = extract<15:8>(v3194)
  t211 = extract<31:0>(v2055)
  t212 = extract<7:0>(v2055)
  t213 = extract<63:56>(v3217)
  t214 = extract<55:48>(v3217)
  t215 = extract<47:40>(v3217)
  t216 = extract<39:32>(v3217)
  t217 = extract<31:24>(v3217)
  t218 = extract<23:16>(v3217)
  t219 = extract<15:8>(v3217)
  t220 = extract<63:56>(v3230)
  t221 = extract<55:48>(v3230)
  t222 = extract<47:40>(v3230)
  t223 = extract<39:32>(v3230)
  t224 = extract<31:24>(v3230)
  t225 = extract<23:16>(v3230)
  t226 = extract<15:8>(v3230)
  t227 = extract<63:56>(v5484)
  t228 = extract<55:48>(v5484)
  t229 = extract<47:40>(v5484)
  t230 = extract<39:32>(v5484)
  t231 = extract<31:24>(v5484)
  t232 = extract<23:16>(v5484)
  t233 = extract<15:8>(v5484)
  t234 = (extract<31:0>(v5607) & 0x33f5633)
  t235 = (v5591 - v5565)
  t236 = (extract<31:0>(v5600) + zext<?>(v5624))
  t237 = (v5591 - v5639)
  t238 = (v5630 - (v5614 + zext<?>(v5648)))
  t239 = (v5654 + 0x19fab19)
  t240 = extract<63:56>(v6138)
  t241 = extract<55:48>(v6138)
  t242 = extract<47:40>(v6138)
  t243 = extract<39:32>(v6138)
  t244 = extract<31:24>(v6138)
  t245 = extract<23:16>(v6138)
  t246 = extract<15:8>(v6138)
  t247 = extract<63:56>(v6715)
  t248 = extract<55:48>(v6715)
  t249 = extract<47:40>(v6715)
  t250 = extract<39:32>(v6715)
  t251 = extract<31:24>(v6715)
  t252 = extract<23:16>(v6715)
  t253 = extract<15:8>(v6715)
  t254 = extract<63:56>(v5823)
  t255 = extract<55:48>(v5823)
  t256 = extract<47:40>(v5823)
  t257 = extract<39:32>(v5823)
  t258 = extract<31:24>(v5823)
  t259 = extract<23:16>(v5823)
  t260 = extract<15:8>(v5823)
  t261 = extract<63:56>(v5946)
  t262 = extract<55:48>(v5946)
  t263 = extract<47:40>(v5946)
  t264 = extract<39:32>(v5946)
  t265 = extract<31:24>(v5946)
  t266 = extract<23:16>(v5946)
  t267 = extract<15:8>(v5946)
  t268 = extract<63:56>(v6750)
  t269 = extract<55:48>(v6750)
  t270 = extract<47:40>(v6750)
  t271 = extract<39:32>(v6750)
  t272 = extract<31:24>(v6750)
  t273 = extract<23:16>(v6750)
  t274 = extract<15:8>(v6750)
  t275 = extract<63:56>(v6931)
  t276 = extract<55:48>(v6931)
  t277 = extract<47:40>(v6931)
  t278 = extract<39:32>(v6931)
  t279 = extract<31:24>(v6931)
  t280 = extract<23:16>(v6931)
  t281 = extract<15:8>(v6931)
  t282 = extract<63:56>(v7746)
  t283 = extract<55:48>(v7746)
  t284 = extract<47:40>(v7746)
  t285 = extract<39:32>(v7746)
  t286 = extract<31:24>(v7746)
  t287 = extract<23:16>(v7746)
  t288 = extract<15:8>(v7746)
  t289 = extract<63:56>(v7754)
  t290 = extract<55:48>(v7754)
  t291 = extract<47:40>(v7754)
  t292 = extract<39:32>(v7754)
  t293 = extract<31:24>(v7754)
  t294 = extract<23:16>(v7754)
  t295 = extract<15:8>(v7754)
  t296 = extract<63:56>(v7786)
  t297 = extract<55:48>(v7786)
  t298 = extract<47:40>(v7786)
  t299 = extract<39:32>(v7786)
  t300 = extract<31:24>(v7786)
  t301 = extract<23:16>(v7786)
  t302 = extract<15:8>(v7786)
  t303 = extract<7:0>(v7964)
  t304 = (0x2 * extract<7:0>(v7964))
  t305 = (0x3 * extract<7:0>(v7964))
  t306 = (0x4 * extract<7:0>(v7964))
  t307 = (0x5 * extract<7:0>(v7964))
  t308 = (0x6 * extract<7:0>(v7964))
  t309 = (0x7 * extract<7:0>(v7964))
  t310 = (0x8 * extract<7:0>(v7964))
  t311 = (0x9 * extract<7:0>(v7964))
  t312 = (0xa * extract<7:0>(v7964))
  t313 = (0xb * extract<7:0>(v7964))
  t314 = (0xc * extract<7:0>(v7964))
  t315 = (0xd * extract<7:0>(v7964))
  t316 = (0xe * extract<7:0>(v7964))
  t317 = (0xf * extract<7:0>(v7964))
  t318 = (0x10 * extract<7:0>(v7964))
  t319 = (0x11 * extract<7:0>(v7964))
  t320 = (0x12 * extract<7:0>(v7964))
  t321 = (0x13 * extract<7:0>(v7964))
  t322 = (0x14 * extract<7:0>(v7964))
  t323 = (0x15 * extract<7:0>(v7964))
  t324 = (0x16 * extract<7:0>(v7964))
  t325 = (0x17 * extract<7:0>(v7964))
  t326 = (0x18 * extract<7:0>(v7964))
  t327 = (0x19 * extract<7:0>(v7964))
  t328 = (0x1a * extract<7:0>(v7964))
  t329 = (0x1b * extract<7:0>(v7964))
  t330 = (0x1c * extract<7:0>(v7964))
  t331 = (0x1d * extract<7:0>(v7964))
  t332 = (0x1e * extract<7:0>(v7964))
  t333 = (0x1f * extract<7:0>(v7964))
  t334 = (0x20 * extract<7:0>(v7964))
  t335 = (0x21 * extract<7:0>(v7964))
  t336 = (0x22 * extract<7:0>(v7964))
  t337 = (0x23 * extract<7:0>(v7964))
  t338 = (0x24 * extract<7:0>(v7964))
  t339 = (0x25 * extract<7:0>(v7964))
  t340 = (0x26 * extract<7:0>(v7964))
  t341 = (0x27 * extract<7:0>(v7964))
  t342 = (0x28 * extract<7:0>(v7964))
  t343 = (0x29 * extract<7:0>(v7964))
  t344 = (0x2a * extract<7:0>(v7964))
  t345 = (0x2b * extract<7:0>(v7964))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423a1a19: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141587aed: mov rbp, rsp
    rbp = v2770;

    // 0x141587af7: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141587aff: mov ebx, dword ptr [r12 + 0x120]
    rbx = t1;

    // 0x141587b07: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x141587b16: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141587b3f: shr ebx, 0x1f
    rbx = t2;

    // 0x141587b49: mov rcx, rax
    rcx = v2848;

    // 0x141587b4f: mov rsi, rcx
    rsi = v2852;

    // 0x141587b62: imul rdi, rbx
    rdi = t3;

    // 0x141587b6e: mov rsi, r8
    rsi = v2792;

    // 0x141587b71: mov r15, r8
    r15 = v2792;

    // 0x141587b8e: add rdx, rdi
    rdx = t4;

    // 0x141587ba2: mov rdi, rcx
    rdi = v2852;

    // 0x141587bb5: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x141587bba: xor rdi, r11
    rdi = t5;

    // 0x141587bc4: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141587c00: add r14, rsi
    r14 = v2952;

    // 0x141587c44: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141587c4f: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141587c58: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141587c61: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141587c70: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141587c78: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141587c87: mov ecx, dword ptr [r12 + 0x100]
    rcx = t6;

    // 0x141587c92: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141587ca1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141587cc8: imul rdi, rcx
    rdi = v3121;

    // 0x141587cd6: imul rsi, r10
    rsi = v3094;

    // 0x141587cf4: add r14, rdx
    r14 = v3337;

    // 0x141587d21: imul rdi, r10
    rdi = v3385;

    // 0x141587d63: add r12, r8
    r12 = v3461;

    // 0x141587d84: mov r15, rdi
    r15 = v3503;

    // 0x141587d8e: mov rsi, r11
    rsi = v3192;

    // 0x141587db4: imul rsi, rcx
    rsi = v3561;

    // 0x141587db8: imul r8, rcx
    r8 = v3553;

    // 0x141587dbc: mov r9, r8
    r9 = v3573;

    // 0x141587dc9: mov r15, rsi
    r15 = v3589;

    // 0x141587dd6: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2999;

    // 0x141587dda: mov rdi, rdx
    rdi = v3601;

    // 0x141587ddd: xor rdi, rsi
    rdi = v3599;

    // 0x141587de4: mov rcx, rdi
    rcx = v3612;

    // 0x141587deb: mov r8, rdi
    r8 = v3612;

    // 0x141587df8: mov rbx, r9
    rbx = v3641;

    // 0x141587e02: mov r11, r8
    r11 = v3658;

    // 0x141587e0f: mov rdi, rdx
    rdi = v3601;

    // 0x141587e12: xor rdi, rsi
    rdi = v3664;

    // 0x141587e19: mov rcx, rdi
    rcx = v3675;

    // 0x141587e20: mov rax, rdi
    rax = v3675;

    // 0x141587e37: mov r9, rdx
    r9 = v3601;

    // 0x141587e3a: xor r9, r8
    r9 = v3711;

    // 0x141587e41: mov rcx, r9
    rcx = v3722;

    // 0x141587e48: mov rdi, r9
    rdi = v3722;

    // 0x141587e6a: mov r8, rdx
    r8 = v3601;

    // 0x141587e6d: xor r8, rsi
    r8 = v3773;

    // 0x141587e74: mov rcx, r8
    rcx = v3784;

    // 0x141587e7b: mov r9, r8
    r9 = v3784;

    // 0x141587ed7: mov r10, qword ptr [rbp - 0x48]
    r10 = v3012;

    // 0x141587f01: add rdi, r10
    rdi = v3926;

    // 0x141587f07: mov r11, rdi
    r11 = v3936;

    // 0x141587f1c: mov rdi, rdx
    rdi = v3601;

    // 0x141587f1f: xor rdi, rsi
    rdi = v3962;

    // 0x141587f26: mov rcx, rdi
    rcx = v3973;

    // 0x141587f2d: mov r9, rdi
    r9 = v3973;

    // 0x141587f61: mov rdi, rcx
    rdi = v4050;

    // 0x141587f6e: mov r14, rdx
    r14 = v3601;

    // 0x141587f71: mov rsi, rdx
    rsi = v3601;

    // 0x141587f74: xor rsi, rax
    rsi = v4054;

    // 0x141587f7b: mov rcx, rsi
    rcx = v4067;

    // 0x141587f82: mov rdx, rsi
    rdx = v4067;

    // 0x141587f8e: mov r8, rdi
    r8 = v4096;

    // 0x141587fa9: mov rdi, r14
    rdi = v4056;

    // 0x141587fac: xor rdi, rsi
    rdi = v4127;

    // 0x141587fb3: mov rcx, rdi
    rcx = v4138;

    // 0x141587fba: mov rax, rdi
    rax = v4138;

    // 0x141587fdb: mov r9, rcx
    r9 = v4187;

    // 0x141587fef: mov rsi, r14
    rsi = v4056;

    // 0x141587ff2: xor rsi, rdx
    rsi = v4207;

    // 0x141587ff9: mov rcx, rsi
    rcx = v4218;

    // 0x141588000: mov rdi, rsi
    rdi = v4218;

    // 0x141588028: mov rcx, r11
    rcx = v3944;

    // 0x141588033: mov r8, qword ptr [rbp - 0x28]
    r8 = v2810;

    // 0x14158803a: mov r11, qword ptr [rbp - 0x20]
    r11 = v3065;

    // 0x141588045: sub r10, rcx
    r10 = v3904;

    // 0x141588052: add rcx, r10
    rcx = v4334;

    // 0x141588055: imul rcx, rsi
    rcx = v4336;

    // 0x141588059: mov rbx, rcx
    rbx = v4344;

    // 0x14158805c: mov rcx, r9
    rcx = v4194;

    // 0x14158806f: mov rdi, r14
    rdi = v4056;

    // 0x141588072: xor rdi, rsi
    rdi = v4361;

    // 0x141588079: mov rcx, rdi
    rcx = v4372;

    // 0x141588080: mov r9, rdi
    r9 = v4372;

    // 0x141588091: mov rsi, r11
    rsi = v4306;

    // 0x1415880b3: mov r11, rcx
    r11 = v4455;

    // 0x1415880c4: mov rdi, r14
    rdi = v4056;

    // 0x1415880c7: xor rdi, rsi
    rdi = v4461;

    // 0x1415880ce: mov rcx, rdi
    rcx = v4472;

    // 0x1415880d5: mov r9, rdi
    r9 = v4472;

    // 0x1415880f0: add r9, r10
    r9 = v4530;

    // 0x141588107: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2829;

    // 0x141588118: mov rsi, rcx
    rsi = v4574;

    // 0x14158811e: lea rcx, [rbx + r13]
    rcx = v4348;

    // 0x141588126: mov r8, r10
    r8 = v4326;

    // 0x141588158: sub r8, rdx
    r8 = v4615;

    // 0x14158816c: sub r8, r11
    r8 = v4675;

    // 0x14158817c: mov rdx, r14
    rdx = v4056;

    // 0x14158817f: xor rdx, rbx
    rdx = v4713;

    // 0x141588186: mov rcx, rdx
    rcx = v4724;

    // 0x14158818d: mov rax, rdx
    rax = v4724;

    // 0x1415881a1: mov rsi, r14
    rsi = v4056;

    // 0x1415881a4: xor rsi, r9
    rsi = v4753;

    // 0x1415881ab: mov rcx, rsi
    rcx = v4764;

    // 0x1415881b2: mov rdi, rsi
    rdi = v4764;

    // 0x1415881e4: mov rsi, r14
    rsi = v4056;

    // 0x1415881e7: xor rsi, rax
    rsi = v4831;

    // 0x1415881ee: mov rcx, rsi
    rcx = v4842;

    // 0x1415881f5: mov r9, rsi
    r9 = v4842;

    // 0x14158821e: mov r12, rcx
    r12 = v4898;

    // 0x141588231: mov rdx, r14
    rdx = v4056;

    // 0x141588234: xor rdx, rax
    rdx = v4915;

    // 0x14158823b: mov rcx, rdx
    rcx = v4926;

    // 0x141588242: mov rsi, rdx
    rsi = v4926;

    // 0x14158826b: mov rsi, rcx
    rsi = v4997;

    // 0x141588278: xor r14, rax
    r14 = v5001;

    // 0x14158827f: mov rcx, r14
    rcx = v5010;

    // 0x141588286: mov r9, r14
    r9 = v5010;

    // 0x141588295: mov rbx, rsi
    rbx = v5041;

    // 0x1415882a9: add r10, r9
    r10 = v5061;

    // 0x1415882b0: sub r10, r13
    r10 = v5087;

    // 0x1415882b3: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4640;

    // 0x1415882ba: sub r10, rcx
    r10 = v5095;

    // 0x1415882bd: sub r10, r11
    r10 = v5105;

    // 0x1415882c0: sub r10, r8
    r10 = v5113;

    // 0x1415882d0: add r15, qword ptr [rbp - 0xc8]
    r15 = v3140;

    // 0x1415882d7: add r15, qword ptr [rbp - 0x40]
    r15 = v5139;

    // 0x1415882df: add r15, rcx
    r15 = v5155;

    // 0x1415882e2: add r15, r11
    r15 = v5163;

    // 0x1415882e5: add r15, r8
    r15 = v5171;

    // 0x1415882fd: add rcx, rax
    rcx = v5189;

    // 0x141588304: mov r14, qword ptr [rbp - 0x20]
    r14 = v4501;

    // 0x141588308: or r14, qword ptr [rbp - 0x60]
    r14 = v4308;

    // 0x14158830c: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2797;

    // 0x141588313: mov r9, r10
    r9 = v5240;

    // 0x141588316: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3153;

    // 0x14158831a: sub r9, rdx
    r9 = t7;

    // 0x14158831d: mov rax, qword ptr [rbp - 0x48]
    rax = v3012;

    // 0x141588326: or rsi, qword ptr [rbp - 0x88]
    rsi = v5263;

    // 0x14158832d: imul r9, rsi
    r9 = v5246;

    // 0x14158833b: mov r8, qword ptr [rbp - 0x28]
    r8 = v2810;

    // 0x14158835e: sub rax, rdx
    rax = t8;

    // 0x141588361: add rdx, r9
    rdx = t9;

    // 0x141588364: sub rax, r9
    rax = t10;

    // 0x141588367: imul rax, r14
    rax = v5343;

    // 0x14158836b: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2981;

    // 0x141588372: sub rdi, rdx
    rdi = t11;

    // 0x141588375: add rdx, rax
    rdx = t12;

    // 0x141588378: add r9, rax
    r9 = t13;

    // 0x14158837b: sub rdi, rax
    rdi = t14;

    // 0x14158837e: neg r9
    r9 = t15;

    // 0x141588381: mov rax, r9
    rax = v5389;

    // 0x141588384: mov r15, qword ptr [rbp - 0x78]
    r15 = v4623;

    // 0x14158838c: add rdx, rax
    rdx = v5365;

    // 0x14158838f: sub rdi, rax
    rdi = v5381;

    // 0x141588392: sub r9, rax
    r9 = v5389;

    // 0x14158839a: add rdx, rdi
    rdx = v5405;

    // 0x14158839d: sub r9, rdi
    r9 = v5421;

    // 0x1415883a0: mov r13, r12
    r13 = v4904;

    // 0x1415883a7: or rbx, r12
    rbx = v4904;

    // 0x1415883b2: add r9, rdx
    r9 = v5433;

    // 0x1415883c6: mov r12, r8
    r12 = v5278;

    // 0x1415883c9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3166;

    // 0x1415883cd: sub rax, rcx
    rax = t16;

    // 0x1415883da: add rdx, rax
    rdx = t17;

    // 0x1415883dd: imul rdx, rsi
    rdx = v5526;

    // 0x1415883f1: mov r8, r10
    r8 = v5240;

    // 0x1415883f4: and rax, r10
    rax = t18;

    // 0x1415883f7: add rax, rax
    rax = t19;

    // 0x141588404: lea rsi, [r10 + r11]
    rsi = t20;

    // 0x141588408: mov rdi, rsi
    rdi = v5567;

    // 0x14158840b: sub rsi, rax
    rsi = t21;

    // 0x14158840e: add rcx, rdx
    rcx = t22;

    // 0x141588411: mov r10, rcx
    r10 = v5579;

    // 0x14158841e: and rdi, r9
    rdi = t23;

    // 0x141588421: mov rax, r8
    rax = v5548;

    // 0x141588424: shr rax, 0x24
    rax = t24;

    // 0x141588428: shr r8, 0x23
    r8 = t25;

    // 0x14158842c: and r8d, 0x33f5633
    r8 = t26;

    // 0x141588436: adc eax, 0
    rax = t27;

    // 0x141588439: and rsi, r9
    rsi = t28;

    // 0x14158843f: sbb eax, r8d
    rax = t29;

    // 0x141588446: mov edi, dword ptr [rbp - 0x2c]
    rdi = t6;

    // 0x141588449: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3860;

    // 0x141588454: add eax, 0x19fab19
    rax = t30;

    // 0x141588459: shl rax, 0x24
    rax = t31;

    // 0x14158845d: sub rsi, r10
    rsi = t32;

    // 0x141588460: add rsi, rax
    rsi = t33;

    // 0x141588463: imul rsi, r14
    rsi = v5700;

    // 0x141588474: sub rax, r10
    rax = t34;

    // 0x141588477: lea rdi, [r10 + rsi]
    rdi = t35;

    // 0x14158847b: add rdx, rsi
    rdx = t36;

    // 0x14158847e: sub rax, rsi
    rax = t37;

    // 0x141588481: neg rdx
    rdx = t38;

    // 0x141588484: mov rsi, rdx
    rsi = v5747;

    // 0x14158848b: mov r9, r15
    r9 = v5399;

    // 0x14158848e: sub rax, rsi
    rax = v5739;

    // 0x14158849b: add r8, rax
    r8 = t39;

    // 0x14158849e: add rdi, rsi
    rdi = v5729;

    // 0x1415884a1: sub rdx, rsi
    rdx = v5747;

    // 0x1415884a4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4657;

    // 0x1415884ac: add rdi, r8
    rdi = v5781;

    // 0x1415884af: sub rdx, r8
    rdx = v5789;

    // 0x1415884b6: add rdx, rdi
    rdx = v5803;

    // 0x1415884de: mov r11, qword ptr [rbp - 0x110]
    r11 = v3179;

    // 0x1415884e5: and rdi, r11
    rdi = t40;

    // 0x1415884e8: mov rax, r11
    rax = v5869;

    // 0x1415884eb: mov r15, r11
    r15 = v5869;

    // 0x1415884ee: sub rax, rdi
    rax = t41;

    // 0x1415884f1: mov r10, qword ptr [rbp - 0x48]
    r10 = v3012;

    // 0x1415884f5: mov r8, r10
    r8 = v5890;

    // 0x1415884f8: or r8, r13
    r8 = v5449;

    // 0x1415884fb: or r8, r9
    r8 = v5761;

    // 0x1415884fe: mov rsi, r9
    rsi = v5761;

    // 0x141588501: or r8, rcx
    r8 = v5797;

    // 0x141588504: mov r11, rcx
    r11 = v5797;

    // 0x141588507: mov r13, qword ptr [rbp - 0x88]
    r13 = v4096;

    // 0x14158850e: or r8, r13
    r8 = v5919;

    // 0x141588511: or r8, qword ptr [rbp - 0x10]
    r8 = v5041;

    // 0x141588515: or r8, r14
    r8 = v5233;

    // 0x141588518: imul r8, rax
    r8 = v5882;

    // 0x14158851c: add r8, rdi
    r8 = t42;

    // 0x14158852d: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3194;

    // 0x141588534: imul r9, rbx
    r9 = t43;

    // 0x141588538: sub r9, rdi
    r9 = t44;

    // 0x14158853f: mov r12, r10
    r12 = v5890;

    // 0x141588542: lea r10, [r9 + rdi]
    r10 = v5871;

    // 0x141588546: imul rdi, rax
    rdi = t45;

    // 0x14158854a: sub rdi, r9
    rdi = v5980;

    // 0x141588551: mov r9, rbx
    r9 = v5958;

    // 0x141588554: sub r9, r10
    r9 = t46;

    // 0x141588557: mov rax, qword ptr [rbp - 0x98]
    rax = v3503;

    // 0x14158856c: mov rcx, r15
    rcx = v5880;

    // 0x14158856f: and rcx, rax
    rcx = t47;

    // 0x141588572: sub rcx, r10
    rcx = t48;

    // 0x141588575: lea rax, [r10 + rdi]
    rax = v5978;

    // 0x141588579: sub r9, rdi
    r9 = v5998;

    // 0x14158857c: sub rcx, rdi
    rcx = v6036;

    // 0x14158857f: mov rdi, r14
    rdi = v5233;

    // 0x141588582: mov r15, r14
    r15 = v5233;

    // 0x141588589: or rdi, rsi
    rdi = v6062;

    // 0x14158858c: imul rdi, r9
    rdi = v6046;

    // 0x141588590: add rax, rdi
    rax = t49;

    // 0x141588593: sub rcx, rdi
    rcx = t50;

    // 0x141588596: sub r9, rdi
    r9 = t51;

    // 0x14158859d: add rax, rcx
    rax = v6088;

    // 0x1415885a0: mov rsi, r9
    rsi = v6104;

    // 0x1415885a3: sub rsi, rcx
    rsi = v6124;

    // 0x1415885ab: add rsi, rax
    rsi = v6116;

    // 0x1415885c3: mov r14, qword ptr [rbp - 0x80]
    r14 = v2999;

    // 0x1415885c7: sub rax, r14
    rax = v6159;

    // 0x1415885e9: sub rdi, r9
    rdi = v6192;

    // 0x1415885f0: add rdi, r9
    rdi = v6186;

    // 0x1415885f3: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3245;

    // 0x141588616: mov r11, rdi
    r11 = v6208;

    // 0x14158861c: mov r10, r11
    r10 = v6264;

    // 0x141588627: add r9, r10
    r9 = v6274;

    // 0x14158862a: sub r11, r14
    r11 = v6264;

    // 0x14158862d: mov rsi, r14
    rsi = v6166;

    // 0x141588630: sub r11, r10
    r11 = v6288;

    // 0x141588649: mov r15, qword ptr [rbp - 0x108]
    r15 = v3875;

    // 0x141588650: mov ecx, dword ptr [rbp - 0x2c]
    rcx = t6;

    // 0x14158865d: mov r14, r15
    r14 = v6354;

    // 0x141588664: or rbx, r14
    rbx = v6364;

    // 0x141588667: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3245;

    // 0x1415886ab: or rax, r14
    rax = v6476;

    // 0x1415886c1: add rbx, r11
    rbx = v6298;

    // 0x1415886c4: add rax, r11
    rax = v6298;

    // 0x1415886cb: sub r12, rdi
    r12 = v6514;

    // 0x1415886ce: sub r12, r10
    r12 = v6518;

    // 0x1415886d1: mov rdi, rbx
    rdi = v6498;

    // 0x1415886d4: mov r15, qword ptr [rbp - 0x78]
    r15 = v4623;

    // 0x1415886dc: sub rax, rdi
    rax = v6506;

    // 0x1415886df: mov r14, qword ptr [rbp - 0x18]
    r14 = v4657;

    // 0x1415886e7: sub r12, rdi
    r12 = v6526;

    // 0x1415886ea: add rdi, rax
    rdi = v6552;

    // 0x1415886ed: sub r12, rax
    r12 = v6556;

    // 0x1415886f0: add r9, rdi
    r9 = v6564;

    // 0x1415886f3: sub rbx, rdi
    rbx = v6498;

    // 0x1415886f6: mov r11, qword ptr [rbp - 0x70]
    r11 = v4904;

    // 0x1415886fe: add r9, r12
    r9 = v6598;

    // 0x141588701: sub rbx, r12
    rbx = v6588;

    // 0x141588704: mov r10, qword ptr [rbp - 0x10]
    r10 = v5041;

    // 0x14158870c: add rbx, r9
    rbx = v6602;

    // 0x14158870f: mov rax, qword ptr [rbp - 0x118]
    rax = v3217;

    // 0x141588716: sub rax, qword ptr [rbp - 0x90]
    rax = t52;

    // 0x14158871d: sub rax, qword ptr [rbp - 0x58]
    rax = t53;

    // 0x141588721: mov rdi, rax
    rdi = v6642;

    // 0x14158872e: add rax, rdi
    rax = t54;

    // 0x141588731: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4437;

    // 0x14158873f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2810;

    // 0x141588748: or r11, r15
    r11 = v6536;

    // 0x141588759: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x141588760: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5212;

    // 0x141588768: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5484;

    // 0x14158877e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6138;

    // 0x141588795: setne cl
    rcx = t55;

    // 0x141588798: or cl, r9b
    rcx = t55;

    // 0x14158879b: and cl, dil
    rcx = t56;

    // 0x14158879e: mov rdx, r11
    rdx = v6677;

    // 0x1415887a1: or rdx, r10
    rdx = v6618;

    // 0x1415887a8: or rdx, r14
    rdx = v6550;

    // 0x1415887ae: or rdx, rcx
    rdx = v6817;

    // 0x1415887b5: add rdx, qword ptr [rbp - 0x60]
    rdx = v5308;

    // 0x1415887cb: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2981;

    // 0x1415887d2: imul r9, rdx
    r9 = t57;

    // 0x1415887d6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2797;

    // 0x1415887dd: sub r9, rcx
    r9 = t58;

    // 0x1415887e0: mov rax, r15
    rax = v6536;

    // 0x1415887e7: sub rdx, rcx
    rdx = t59;

    // 0x1415887ea: add rcx, rax
    rcx = v6857;

    // 0x1415887ed: sub rdx, rax
    rdx = v6873;

    // 0x1415887f0: sub r9, rax
    r9 = v6859;

    // 0x1415887f7: add rcx, rdx
    rcx = v6881;

    // 0x1415887fa: sub r9, rdx
    r9 = v6897;

    // 0x1415887fd: mov r15, qword ptr [rbp - 0x38]
    r15 = v5462;

    // 0x141588805: add r9, rcx
    r9 = v6909;

    // 0x141588810: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5850;

    // 0x141588825: mov r11, qword ptr [rbp - 0x128]
    r11 = v3230;

    // 0x14158882c: imul r10, r11
    r10 = t60;

    // 0x141588830: sub r10, rsi
    r10 = t61;

    // 0x141588833: mov r13, qword ptr [rbp - 0x48]
    r13 = v3012;

    // 0x14158883b: lea rdi, [r10 + rsi]
    rdi = v6958;

    // 0x141588843: mov rax, qword ptr [rbp - 0x80]
    rax = v2999;

    // 0x141588847: mov rcx, rax
    rcx = v6995;

    // 0x141588858: mov rbx, rax
    rbx = v6999;

    // 0x14158885e: mov r8, rax
    r8 = v7010;

    // 0x141588861: sub rsi, r10
    rsi = v6991;

    // 0x141588869: mov r14, qword ptr [rbp - 0x88]
    r14 = v4096;

    // 0x14158888b: mov rax, rcx
    rax = v7045;

    // 0x141588891: add rax, r8
    rax = v7015;

    // 0x1415888a8: add rcx, rax
    rcx = v7088;

    // 0x1415888c5: add rcx, rcx
    rcx = v7110;

    // 0x1415888c8: mov r9, rcx
    r9 = v7117;

    // 0x1415888cb: mov rcx, r8
    rcx = v7100;

    // 0x1415888ce: sub r8, r9
    r8 = v7100;

    // 0x1415888d1: mov r9, rax
    r9 = v7061;

    // 0x1415888de: mov r9, rax
    r9 = v7061;

    // 0x14158890e: mov rdx, r11
    rdx = v6969;

    // 0x141588911: sub rdx, rdi
    rdx = t62;

    // 0x141588914: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2810;

    // 0x14158891e: mov r9, qword ptr [rbp - 0x98]
    r9 = v6008;

    // 0x14158892b: lea rax, [rdi + rsi]
    rax = v6989;

    // 0x14158892f: sub r8, rsi
    r8 = v7252;

    // 0x141588932: sub rdx, rsi
    rdx = v7262;

    // 0x141588935: sub r9, rsi
    r9 = v7296;

    // 0x141588938: mov r10, qword ptr [rbp - 0x20]
    r10 = v5233;

    // 0x14158893c: imul r8, r10
    r8 = v7306;

    // 0x141588943: sub rdx, r8
    rdx = t63;

    // 0x141588949: mov rcx, rdx
    rcx = v7344;

    // 0x14158894c: mov r11, qword ptr [rbp - 0x78]
    r11 = v4623;

    // 0x141588954: add rax, rcx
    rax = v7336;

    // 0x141588957: sub r9, rcx
    r9 = v7352;

    // 0x14158895a: sub rdx, rcx
    rdx = v7344;

    // 0x14158895d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4657;

    // 0x141588965: add rax, r9
    rax = v7368;

    // 0x141588968: mov rcx, rdx
    rcx = v7384;

    // 0x14158896b: sub rcx, r9
    rcx = v7406;

    // 0x141588972: add rcx, rax
    rcx = v7398;

    // 0x141588992: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3140;

    // 0x141588999: add rax, rsi
    rax = v7453;

    // 0x1415889bb: add rdx, rcx
    rdx = v7479;

    // 0x1415889e9: add rcx, rax
    rcx = v7522;

    // 0x1415889f4: or r14, r13
    r14 = v6983;

    // 0x141588a25: add rax, r14
    rax = v7578;

    // 0x141588a28: imul rax, r10
    rax = v7580;

    // 0x141588a41: sub r14, rdx
    r14 = v7592;

    // 0x141588a55: sub r14, rsi
    r14 = v7608;

    // 0x141588a5f: add rdi, qword ptr [rbp - 0xc0]
    rdi = v3192;

    // 0x141588a69: add rdi, rdx
    rdi = v7658;

    // 0x141588a6c: add rdi, rsi
    rdi = v7666;

    // 0x141588a6f: add rdi, r14
    rdi = v7674;

    // 0x141588a8a: pop rbp
    rbp = v2057;

    // 0x1403f1408: mov rsp, r12
    rsp = v6700;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6715;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5823;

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
    rsi = v5946;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6750;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6624;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6830;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6931;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7420;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fb85: mov rsi, rcx
    rsi = v7734;

    // 0x14000fb92: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14000fb9c: mov r10, r8
    r10 = v7740;

    // 0x14000fb9f: imul r10, r9
    r10 = t64;

    // 0x14000fba3: mov rbx, r10
    rbx = v7876;

    // 0x14000fba6: shr rbx, 0x20
    rbx = t65;

    // 0x14000fbaa: mov rcx, r10
    rcx = v7876;

    // 0x14000fbad: shr rcx, 0x3c
    rcx = t66;

    // 0x14000fbb1: shr rbx, cl
    rbx = t67;

    // 0x14000fbb4: xor rbx, r10
    rbx = t68;

    // 0x14000fbb7: imul rbx, r9
    rbx = t69;

    // 0x14000fbbb: xor rbx, r8
    rbx = t70;

    // 0x14000fbc1: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000fbd4: imul rcx, rbx
    rcx = t71;

    // 0x14000fbe2: xor rdi, r8
    rdi = t72;

    // 0x14000fbe5: xor rdi, rcx
    rdi = t73;

    // 0x14000fbe8: imul rbx, rax
    rbx = t74;

    // 0x14000fbf3: sub rax, rbx
    rax = t75;

    // 0x14000fbf6: mov rcx, rdi
    rcx = v7951;

    // 0x14000fbf9: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t76;
    *(uint8_t*)0x7fff001fee4e = t77;
    *(uint8_t*)0x7fff001fee4d = t78;
    *(uint8_t*)0x7fff001fee4c = t79;
    *(uint8_t*)0x7fff001fee4b = t80;
    *(uint8_t*)0x7fff001fee4a = t81;
    *(uint8_t*)0x7fff001fee49 = t82;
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
    *(uint8_t*)0x7fff001fee77 = t83;
    *(uint8_t*)0x7fff001fee76 = t84;
    *(uint8_t*)0x7fff001fee75 = t85;
    *(uint8_t*)0x7fff001fee74 = t86;
    *(uint8_t*)0x7fff001fee73 = t87;
    *(uint8_t*)0x7fff001fee72 = t88;
    *(uint8_t*)0x7fff001fee71 = t89;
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
    *(uint8_t*)0x7fff001fee97 = t90;
    *(uint8_t*)0x7fff001fee96 = t91;
    *(uint8_t*)0x7fff001fee95 = t92;
    *(uint8_t*)0x7fff001fee94 = t93;
    *(uint8_t*)0x7fff001fee93 = t94;
    *(uint8_t*)0x7fff001fee92 = t95;
    *(uint8_t*)0x7fff001fee91 = t96;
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
    *(uint8_t*)0x7fff001feecf = t97;
    *(uint8_t*)0x7fff001feece = t98;
    *(uint8_t*)0x7fff001feecd = t99;
    *(uint8_t*)0x7fff001feecc = t100;
    *(uint8_t*)0x7fff001feecb = t101;
    *(uint8_t*)0x7fff001feeca = t102;
    *(uint8_t*)0x7fff001feec9 = t103;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t104;
    *(uint8_t*)0x7fff001fee26 = t105;
    *(uint8_t*)0x7fff001fee25 = t106;
    *(uint8_t*)0x7fff001fee24 = t107;
    *(uint8_t*)0x7fff001fee23 = t108;
    *(uint8_t*)0x7fff001fee22 = t109;
    *(uint8_t*)0x7fff001fee21 = t110;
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
    *(uint8_t*)0x7fff001fef2f = t111;
    *(uint8_t*)0x7fff001fef2e = t112;
    *(uint8_t*)0x7fff001fef2d = t113;
    *(uint8_t*)0x7fff001fef2c = t114;
    *(uint8_t*)0x7fff001fef2b = t115;
    *(uint8_t*)0x7fff001fef2a = t116;
    *(uint8_t*)0x7fff001fef29 = t117;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t118;
    *(uint8_t*)0x7fff001fef3e = t119;
    *(uint8_t*)0x7fff001fef3d = t120;
    *(uint8_t*)0x7fff001fef3c = t121;
    *(uint8_t*)0x7fff001fef3b = t122;
    *(uint8_t*)0x7fff001fef3a = t123;
    *(uint8_t*)0x7fff001fef39 = t124;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t125;
    *(uint8_t*)0x7fff001fef46 = t126;
    *(uint8_t*)0x7fff001fef45 = t127;
    *(uint8_t*)0x7fff001fef44 = t128;
    *(uint8_t*)0x7fff001fef43 = t129;
    *(uint8_t*)0x7fff001fef42 = t130;
    *(uint8_t*)0x7fff001fef41 = t131;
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
    *(uint8_t*)0x7fff001fef67 = t132;
    *(uint8_t*)0x7fff001fef66 = t133;
    *(uint8_t*)0x7fff001fef65 = t134;
    *(uint8_t*)0x7fff001fef64 = t135;
    *(uint8_t*)0x7fff001fef63 = t136;
    *(uint8_t*)0x7fff001fef62 = t137;
    *(uint8_t*)0x7fff001fef61 = t138;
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
    *(uint8_t*)0x7fff001fef97 = t139;
    *(uint8_t*)0x7fff001fef96 = t140;
    *(uint8_t*)0x7fff001fef95 = t141;
    *(uint8_t*)0x7fff001fef94 = t142;
    *(uint8_t*)0x7fff001fef93 = t143;
    *(uint8_t*)0x7fff001fef92 = t144;
    *(uint8_t*)0x7fff001fef91 = t145;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t146;
    *(uint8_t*)0x7fff001fef9e = t147;
    *(uint8_t*)0x7fff001fef9d = t148;
    *(uint8_t*)0x7fff001fef9c = t149;
    *(uint8_t*)0x7fff001fef9b = t150;
    *(uint8_t*)0x7fff001fef9a = t151;
    *(uint8_t*)0x7fff001fef99 = t152;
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
    *(uint8_t*)0x7fff001fefb7 = t153;
    *(uint8_t*)0x7fff001fefb6 = t154;
    *(uint8_t*)0x7fff001fefb5 = t155;
    *(uint8_t*)0x7fff001fefb4 = t156;
    *(uint8_t*)0x7fff001fefb3 = t157;
    *(uint8_t*)0x7fff001fefb2 = t158;
    *(uint8_t*)0x7fff001fefb1 = t159;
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

    // 0x140437438: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423a1a2a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423a1a3b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141587aec: push rbp
    *(uint8_t*)0x7fff001fee37 = t132;
    *(uint8_t*)0x7fff001fee36 = t133;
    *(uint8_t*)0x7fff001fee35 = t134;
    *(uint8_t*)0x7fff001fee34 = t135;
    *(uint8_t*)0x7fff001fee33 = t136;
    *(uint8_t*)0x7fff001fee32 = t137;
    *(uint8_t*)0x7fff001fee31 = t138;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141587aff: mov ebx, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t160;

    // 0x141587b0f: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t161;
    *(uint8_t*)0x7fff001fed86 = t162;
    *(uint8_t*)0x7fff001fed85 = t163;
    *(uint8_t*)0x7fff001fed84 = t164;
    *(uint8_t*)0x7fff001fed83 = t165;
    *(uint8_t*)0x7fff001fed82 = t166;
    *(uint8_t*)0x7fff001fed81 = t167;
    *(uint64_t*)0x7fff001fed80 = v2797;

    // 0x141587b2b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc1778fcce2dd36ee;

    // 0x141587b3f: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t168;

    // 0x141587b66: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t169;
    *(uint8_t*)0x7fff001fee1e = t170;
    *(uint8_t*)0x7fff001fee1d = t171;
    *(uint8_t*)0x7fff001fee1c = t172;
    *(uint8_t*)0x7fff001fee1b = t173;
    *(uint8_t*)0x7fff001fee1a = t174;
    *(uint8_t*)0x7fff001fee19 = t175;
    *(uint64_t*)0x7fff001fee18 = v2841;

    // 0x141587b74: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x141587bbd: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t176;
    *(uint8_t*)0x7fff001fed7e = t177;
    *(uint8_t*)0x7fff001fed7d = t178;
    *(uint8_t*)0x7fff001fed7c = t179;
    *(uint8_t*)0x7fff001fed7b = t180;
    *(uint8_t*)0x7fff001fed7a = t181;
    *(uint8_t*)0x7fff001fed79 = t182;
    *(uint64_t*)0x7fff001fed78 = v2981;

    // 0x141587bcc: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2999;

    // 0x141587bd3: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3012;

    // 0x141587be5: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x1fff99b9171a3ae5;

    // 0x141587be8: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141587bf9: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x1fff99b9171a3ae6;

    // 0x141587c3d: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x141587c48: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x93;
    *(uint8_t*)0x7fff001fed6e = 0x32;
    *(uint8_t*)0x7fff001fed6d = 0xd3;
    *(uint8_t*)0x7fff001fed6c = 0xd6;
    *(uint8_t*)0x7fff001fed6b = 0x60;
    *(uint8_t*)0x7fff001fed6a = 0x86;
    *(uint8_t*)0x7fff001fed69 = 0xe8;
    *(uint64_t*)0x7fff001fed68 = v3140;

    // 0x141587c54: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t183;
    *(uint8_t*)0x7fff001fedfe = t184;
    *(uint8_t*)0x7fff001fedfd = t185;
    *(uint8_t*)0x7fff001fedfc = t186;
    *(uint8_t*)0x7fff001fedfb = t187;
    *(uint8_t*)0x7fff001fedfa = t188;
    *(uint8_t*)0x7fff001fedf9 = t189;
    *(uint64_t*)0x7fff001fedf8 = v3153;

    // 0x141587c5d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t190;
    *(uint8_t*)0x7fff001fedce = t191;
    *(uint8_t*)0x7fff001fedcd = t192;
    *(uint8_t*)0x7fff001fedcc = t193;
    *(uint8_t*)0x7fff001fedcb = t194;
    *(uint8_t*)0x7fff001fedca = t195;
    *(uint8_t*)0x7fff001fedc9 = t196;
    *(uint64_t*)0x7fff001fedc8 = v3166;

    // 0x141587c69: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t197;
    *(uint8_t*)0x7fff001fed26 = t198;
    *(uint8_t*)0x7fff001fed25 = t199;
    *(uint8_t*)0x7fff001fed24 = t200;
    *(uint8_t*)0x7fff001fed23 = t201;
    *(uint8_t*)0x7fff001fed22 = t202;
    *(uint8_t*)0x7fff001fed21 = t203;
    *(uint64_t*)0x7fff001fed20 = v3179;

    // 0x141587c80: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t204;
    *(uint8_t*)0x7fff001fed96 = t205;
    *(uint8_t*)0x7fff001fed95 = t206;
    *(uint8_t*)0x7fff001fed94 = t207;
    *(uint8_t*)0x7fff001fed93 = t208;
    *(uint8_t*)0x7fff001fed92 = t209;
    *(uint8_t*)0x7fff001fed91 = t210;
    *(uint64_t*)0x7fff001fed90 = v3194;

    // 0x141587c87: mov ecx, dword ptr [r12 + 0x100]
    *(bytes<0>*)<sym> = t211;

    // 0x141587c8f: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = t129;
    *(uint8_t*)0x7fff001fee06 = t130;
    *(uint8_t*)0x7fff001fee05 = t131;
    *(uint8_t*)0x7fff001fee04 = t212;
    *(uint32_t*)0x7fff001fee04 = v3207;

    // 0x141587c9a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t213;
    *(uint8_t*)0x7fff001fed1e = t214;
    *(uint8_t*)0x7fff001fed1d = t215;
    *(uint8_t*)0x7fff001fed1c = t216;
    *(uint8_t*)0x7fff001fed1b = t217;
    *(uint8_t*)0x7fff001fed1a = t218;
    *(uint8_t*)0x7fff001fed19 = t219;
    *(uint64_t*)0x7fff001fed18 = v3217;

    // 0x141587ca9: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t220;
    *(uint8_t*)0x7fff001fed0e = t221;
    *(uint8_t*)0x7fff001fed0d = t222;
    *(uint8_t*)0x7fff001fed0c = t223;
    *(uint8_t*)0x7fff001fed0b = t224;
    *(uint8_t*)0x7fff001fed0a = t225;
    *(uint8_t*)0x7fff001fed09 = t226;
    *(uint64_t*)0x7fff001fed08 = v3230;

    // 0x141587cb7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3245;

    // 0x141587cd2: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3065;

    // 0x141587d45: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3192;

    // 0x141587d70: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x9e;
    *(uint8_t*)0x7fff001fee0e = 0x98;
    *(uint8_t*)0x7fff001fee0d = 0x6c;
    *(uint8_t*)0x7fff001fee0c = 0xb7;
    *(uint8_t*)0x7fff001fee0b = 0x14;
    *(uint8_t*)0x7fff001fee0a = 0x89;
    *(uint8_t*)0x7fff001fee09 = 0x86;
    *(uint64_t*)0x7fff001fee08 = v2810;

    // 0x141587d87: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3503;

    // 0x141587ea9: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2829;

    // 0x141587eb1: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3860;

    // 0x141587ebc: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3875;

    // 0x141587ef0: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x5b;
    *(uint8_t*)0x7fff001fed16 = 0xad;
    *(uint8_t*)0x7fff001fed15 = 0xe3;
    *(uint8_t*)0x7fff001fed14 = 0x97;
    *(uint8_t*)0x7fff001fed13 = 0xbc;
    *(uint8_t*)0x7fff001fed12 = 0x26;
    *(uint8_t*)0x7fff001fed11 = 0xb7;
    *(uint64_t*)0x7fff001fed10 = v3908;

    // 0x141587f41: mov qword ptr [rcx + r14], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v3473;

    // 0x141587f5b: cmp r9, rax
    *(bytes<0>*)<sym> = 0x74d7ad656b1e13c7;

    // 0x141587f91: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4096;

    // 0x141587fde: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x36;
    *(uint8_t*)0x7fff001fed36 = 0xbc;
    *(uint8_t*)0x7fff001fed35 = 0x61;
    *(uint8_t*)0x7fff001fed34 = 0x91;
    *(uint8_t*)0x7fff001fed33 = 0x7e;
    *(uint8_t*)0x7fff001fed32 = 0x5f;
    *(uint8_t*)0x7fff001fed31 = 0xf6;
    *(uint64_t*)0x7fff001fed30 = v4187;

    // 0x141588021: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x55;
    *(uint8_t*)0x7fff001fed46 = 0x3c;
    *(uint8_t*)0x7fff001fed45 = 0x30;
    *(uint8_t*)0x7fff001fed44 = 0xc4;
    *(uint8_t*)0x7fff001fed43 = 0x1b;
    *(uint8_t*)0x7fff001fed42 = 0xdc;
    *(uint8_t*)0x7fff001fed41 = 0x2;
    *(uint64_t*)0x7fff001fed40 = v4267;

    // 0x14158802f: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4287;

    // 0x141588041: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4308;

    // 0x1415880a9: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x1d;
    *(uint8_t*)0x7fff001fed4e = 0x73;
    *(uint8_t*)0x7fff001fed4d = 0x81;
    *(uint8_t*)0x7fff001fed4c = 0xda;
    *(uint8_t*)0x7fff001fed4b = 0x91;
    *(uint8_t*)0x7fff001fed4a = 0xc5;
    *(uint8_t*)0x7fff001fed49 = 0x9b;
    *(uint64_t*)0x7fff001fed48 = v4437;

    // 0x1415880e2: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4501;

    // 0x1415880f3: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v4348;

    // 0x141588122: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4600;

    // 0x14158812f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4623;

    // 0x141588145: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4640;

    // 0x141588154: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4657;

    // 0x141588265: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2a0a7b552a915860;

    // 0x1415882a2: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0xce;
    *(uint8_t*)0x7fff001fed3e = 0xbd;
    *(uint8_t*)0x7fff001fed3d = 0x82;
    *(uint8_t*)0x7fff001fed3c = 0x39;
    *(uint8_t*)0x7fff001fed3b = 0xd6;
    *(uint8_t*)0x7fff001fed3a = 0xee;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v5061;

    // 0x1415882f9: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5041;

    // 0x141588300: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x21;
    *(uint8_t*)0x7fff001fedf6 = 0x4c;
    *(uint8_t*)0x7fff001fedf5 = 0x49;
    *(uint8_t*)0x7fff001fedf4 = 0x39;
    *(uint8_t*)0x7fff001fedf3 = 0x50;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0x83;
    *(uint64_t*)0x7fff001fedf0 = v5212;

    // 0x141588342: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x12;
    *(uint8_t*)0x7fff001fedde = 0x92;
    *(uint8_t*)0x7fff001feddd = 0xa3;
    *(uint8_t*)0x7fff001feddc = 0x5c;
    *(uint8_t*)0x7fff001feddb = 0xad;
    *(uint8_t*)0x7fff001fedda = 0xe0;
    *(uint8_t*)0x7fff001fedd9 = 0x1a;
    *(uint64_t*)0x7fff001fedd8 = v5280;

    // 0x14158835a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v5308;

    // 0x1415883a3: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v4904;

    // 0x1415883ae: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5462;

    // 0x1415883b5: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t227;
    *(uint8_t*)0x7fff001fede6 = t228;
    *(uint8_t*)0x7fff001fede5 = t229;
    *(uint8_t*)0x7fff001fede4 = t230;
    *(uint8_t*)0x7fff001fede3 = t231;
    *(uint8_t*)0x7fff001fede2 = t232;
    *(uint8_t*)0x7fff001fede1 = t233;
    *(uint64_t*)0x7fff001fede0 = v5484;

    // 0x14158842c: and r8d, 0x33f5633
    *(bytes<0>*)<sym> = t234;

    // 0x141588433: cmp rdi, r11
    *(bytes<0>*)<sym> = t235;

    // 0x141588436: adc eax, 0
    *(bytes<0>*)<sym> = t236;

    // 0x14158843c: cmp rdi, rsi
    *(bytes<0>*)<sym> = t237;

    // 0x14158843f: sbb eax, r8d
    *(bytes<0>*)<sym> = t238;

    // 0x141588450: mov dword ptr [r8 + rcx], edi
    *(uint8_t*)0x7fff001fee2b = t129;
    *(uint8_t*)0x7fff001fee2a = t130;
    *(uint8_t*)0x7fff001fee29 = t131;
    *(uint32_t*)0x7fff001fee28 = v3207;

    // 0x141588454: add eax, 0x19fab19
    *(bytes<0>*)<sym> = t239;

    // 0x1415884da: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xe8;
    *(uint8_t*)0x7fff001fedce = 0x61;
    *(uint8_t*)0x7fff001fedcd = 0x96;
    *(uint8_t*)0x7fff001fedcc = 0x1d;
    *(uint8_t*)0x7fff001fedcb = 0xd0;
    *(uint8_t*)0x7fff001fedca = 0xf8;
    *(uint8_t*)0x7fff001fedc9 = 0x90;
    *(uint64_t*)0x7fff001fedc8 = v5850;

    // 0x141588565: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x1a;
    *(uint8_t*)0x7fff001fed9e = 0xaa;
    *(uint8_t*)0x7fff001fed9d = 0x5e;
    *(uint8_t*)0x7fff001fed9c = 0xf2;
    *(uint8_t*)0x7fff001fed9b = 0x55;
    *(uint8_t*)0x7fff001fed9a = 0xa3;
    *(uint8_t*)0x7fff001fed99 = 0xa9;
    *(uint64_t*)0x7fff001fed98 = v6008;

    // 0x141588585: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5233;

    // 0x1415885ae: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t240;
    *(uint8_t*)0x7fff001fed96 = t241;
    *(uint8_t*)0x7fff001fed95 = t242;
    *(uint8_t*)0x7fff001fed94 = t243;
    *(uint8_t*)0x7fff001fed93 = t244;
    *(uint8_t*)0x7fff001fed92 = t245;
    *(uint8_t*)0x7fff001fed91 = t246;
    *(uint64_t*)0x7fff001fed90 = v6138;

    // 0x141588636: test r12d, r12d
    *(bytes<0>*)<sym> = 0x1;

    // 0x14158863f: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141588653: mov dword ptr [r15 + r14], ecx
    *(uint8_t*)0x7fff001fee2b = t129;
    *(uint8_t*)0x7fff001fee2a = t130;
    *(uint8_t*)0x7fff001fee29 = t131;
    *(uint32_t*)0x7fff001fee28 = v3207;

    // 0x141588681: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141588764: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x21;
    *(uint8_t*)0x7fff001fee46 = 0x4c;
    *(uint8_t*)0x7fff001fee45 = 0x49;
    *(uint8_t*)0x7fff001fee44 = 0x39;
    *(uint8_t*)0x7fff001fee43 = 0x50;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0x83;
    *(uint64_t*)0x7fff001fee40 = v6702;

    // 0x14158876c: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t247;
    *(uint8_t*)0x7fff001fee4e = t248;
    *(uint8_t*)0x7fff001fee4d = t249;
    *(uint8_t*)0x7fff001fee4c = t250;
    *(uint8_t*)0x7fff001fee4b = t251;
    *(uint8_t*)0x7fff001fee4a = t252;
    *(uint8_t*)0x7fff001fee49 = t253;
    *(uint64_t*)0x7fff001fee48 = v6715;

    // 0x141588771: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t254;
    *(uint8_t*)0x7fff001fee76 = t255;
    *(uint8_t*)0x7fff001fee75 = t256;
    *(uint8_t*)0x7fff001fee74 = t257;
    *(uint8_t*)0x7fff001fee73 = t258;
    *(uint8_t*)0x7fff001fee72 = t259;
    *(uint8_t*)0x7fff001fee71 = t260;
    *(uint64_t*)0x7fff001fee70 = v5823;

    // 0x141588776: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t261;
    *(uint8_t*)0x7fff001feece = t262;
    *(uint8_t*)0x7fff001feecd = t263;
    *(uint8_t*)0x7fff001feecc = t264;
    *(uint8_t*)0x7fff001feecb = t265;
    *(uint8_t*)0x7fff001feeca = t266;
    *(uint8_t*)0x7fff001feec9 = t267;
    *(uint64_t*)0x7fff001feec8 = v5946;

    // 0x141588785: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t268;
    *(uint8_t*)0x7fff001fef2e = t269;
    *(uint8_t*)0x7fff001fef2d = t270;
    *(uint8_t*)0x7fff001fef2c = t271;
    *(uint8_t*)0x7fff001fef2b = t272;
    *(uint8_t*)0x7fff001fef2a = t273;
    *(uint8_t*)0x7fff001fef29 = t274;
    *(uint64_t*)0x7fff001fef28 = v6750;

    // 0x14158878d: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6624;

    // 0x1415887a4: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6792;

    // 0x1415887b9: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xf0;
    *(uint64_t*)0x7fff001fef90 = v6830;

    // 0x141588896: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t275;
    *(uint8_t*)0x7fff001fef9e = t276;
    *(uint8_t*)0x7fff001fef9d = t277;
    *(uint8_t*)0x7fff001fef9c = t278;
    *(uint8_t*)0x7fff001fef9b = t279;
    *(uint8_t*)0x7fff001fef9a = t280;
    *(uint8_t*)0x7fff001fef99 = t281;
    *(uint64_t*)0x7fff001fef98 = v6931;

    // 0x1415888f0: cmp rcx, r9
    *(bytes<0>*)<sym> = v7169;

    // 0x1415888f9: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141588975: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x99;
    *(uint8_t*)0x7fff001fefb6 = 0x5e;
    *(uint8_t*)0x7fff001fefb5 = 0xc9;
    *(uint8_t*)0x7fff001fefb4 = 0x3b;
    *(uint8_t*)0x7fff001fefb3 = 0xe2;
    *(uint8_t*)0x7fff001fefb2 = 0xf7;
    *(uint8_t*)0x7fff001fefb1 = 0x25;
    *(uint64_t*)0x7fff001fefb0 = v7420;

    // 0x1415889be: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7487;

    // 0x1415889ec: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7530;

    // 0x1403f140b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x14;
    *(uint64_t*)0x7fff001fee38 = 0x1403f1410;

    // 0x1403f1418: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x14;
    *(uint64_t*)0x7fff001feff8 = 0x1403f141c;

    // 0x14000fb7c: push r14
    *(uint8_t*)0x7fff001feff7 = t282;
    *(uint8_t*)0x7fff001feff6 = t283;
    *(uint8_t*)0x7fff001feff5 = t284;
    *(uint8_t*)0x7fff001feff4 = t285;
    *(uint8_t*)0x7fff001feff3 = t286;
    *(uint8_t*)0x7fff001feff2 = t287;
    *(uint8_t*)0x7fff001feff1 = t288;
    *(uint64_t*)0x7fff001feff0 = v7746;

    // 0x14000fb7e: push rsi
    *(uint8_t*)0x7fff001fefef = t289;
    *(uint8_t*)0x7fff001fefee = t290;
    *(uint8_t*)0x7fff001fefed = t291;
    *(uint8_t*)0x7fff001fefec = t292;
    *(uint8_t*)0x7fff001fefeb = t293;
    *(uint8_t*)0x7fff001fefea = t294;
    *(uint8_t*)0x7fff001fefe9 = t295;
    *(uint64_t*)0x7fff001fefe8 = v7754;

    // 0x14000fb7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t296;
    *(uint8_t*)0x7fff001fefe6 = t297;
    *(uint8_t*)0x7fff001fefe5 = t298;
    *(uint8_t*)0x7fff001fefe4 = t299;
    *(uint8_t*)0x7fff001fefe3 = t300;
    *(uint8_t*)0x7fff001fefe2 = t301;
    *(uint8_t*)0x7fff001fefe1 = t302;
    *(uint64_t*)0x7fff001fefe0 = v7786;

    // 0x14000fb80: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0xf0;
    *(uint64_t*)0x7fff001fefd8 = v7784;

    // 0x14000fbbe: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff037 = 0x99;
    *(uint8_t*)0x7fff001ff036 = 0x5e;
    *(uint8_t*)0x7fff001ff035 = 0xc9;
    *(uint8_t*)0x7fff001ff034 = 0x3b;
    *(uint8_t*)0x7fff001ff033 = 0xe2;
    *(uint8_t*)0x7fff001ff032 = 0xf7;
    *(uint8_t*)0x7fff001ff031 = 0x25;
    *(uint64_t*)0x7fff001ff030 = v7790;

    // 0x14000fbf9: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14000fbfb;

    // 0x59b79f2ca3398930: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t303;
    *(uint8_t*)0x59b79f2ca3398930 = t303;

    // 0x59b79f2ca3398932: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t304;
    *(uint8_t*)0x59b79f2ca3398930 = t304;

    // 0x59b79f2ca3398934: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t305;
    *(uint8_t*)0x59b79f2ca3398930 = t305;

    // 0x59b79f2ca3398936: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t306;
    *(uint8_t*)0x59b79f2ca3398930 = t306;

    // 0x59b79f2ca3398938: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t307;
    *(uint8_t*)0x59b79f2ca3398930 = t307;

    // 0x59b79f2ca339893a: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t308;
    *(uint8_t*)0x59b79f2ca3398930 = t308;

    // 0x59b79f2ca339893c: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t309;
    *(uint8_t*)0x59b79f2ca3398930 = t309;

    // 0x59b79f2ca339893e: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t310;
    *(uint8_t*)0x59b79f2ca3398930 = t310;

    // 0x59b79f2ca3398940: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t311;
    *(uint8_t*)0x59b79f2ca3398930 = t311;

    // 0x59b79f2ca3398942: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t312;
    *(uint8_t*)0x59b79f2ca3398930 = t312;

    // 0x59b79f2ca3398944: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t313;
    *(uint8_t*)0x59b79f2ca3398930 = t313;

    // 0x59b79f2ca3398946: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t314;
    *(uint8_t*)0x59b79f2ca3398930 = t314;

    // 0x59b79f2ca3398948: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t315;
    *(uint8_t*)0x59b79f2ca3398930 = t315;

    // 0x59b79f2ca339894a: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t316;
    *(uint8_t*)0x59b79f2ca3398930 = t316;

    // 0x59b79f2ca339894c: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t317;
    *(uint8_t*)0x59b79f2ca3398930 = t317;

    // 0x59b79f2ca339894e: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t318;
    *(uint8_t*)0x59b79f2ca3398930 = t318;

    // 0x59b79f2ca3398950: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t319;
    *(uint8_t*)0x59b79f2ca3398930 = t319;

    // 0x59b79f2ca3398952: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t320;
    *(uint8_t*)0x59b79f2ca3398930 = t320;

    // 0x59b79f2ca3398954: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t321;
    *(uint8_t*)0x59b79f2ca3398930 = t321;

    // 0x59b79f2ca3398956: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t322;
    *(uint8_t*)0x59b79f2ca3398930 = t322;

    // 0x59b79f2ca3398958: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t323;
    *(uint8_t*)0x59b79f2ca3398930 = t323;

    // 0x59b79f2ca339895a: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t324;
    *(uint8_t*)0x59b79f2ca3398930 = t324;

    // 0x59b79f2ca339895c: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t325;
    *(uint8_t*)0x59b79f2ca3398930 = t325;

    // 0x59b79f2ca339895e: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t326;
    *(uint8_t*)0x59b79f2ca3398930 = t326;

    // 0x59b79f2ca3398960: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t327;
    *(uint8_t*)0x59b79f2ca3398930 = t327;

    // 0x59b79f2ca3398962: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t328;
    *(uint8_t*)0x59b79f2ca3398930 = t328;

    // 0x59b79f2ca3398964: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t329;
    *(uint8_t*)0x59b79f2ca3398930 = t329;

    // 0x59b79f2ca3398966: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t330;
    *(uint8_t*)0x59b79f2ca3398930 = t330;

    // 0x59b79f2ca3398968: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t331;
    *(uint8_t*)0x59b79f2ca3398930 = t331;

    // 0x59b79f2ca339896a: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t332;
    *(uint8_t*)0x59b79f2ca3398930 = t332;

    // 0x59b79f2ca339896c: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t333;
    *(uint8_t*)0x59b79f2ca3398930 = t333;

    // 0x59b79f2ca339896e: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t334;
    *(uint8_t*)0x59b79f2ca3398930 = t334;

    // 0x59b79f2ca3398970: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t335;
    *(uint8_t*)0x59b79f2ca3398930 = t335;

    // 0x59b79f2ca3398972: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t336;
    *(uint8_t*)0x59b79f2ca3398930 = t336;

    // 0x59b79f2ca3398974: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t337;
    *(uint8_t*)0x59b79f2ca3398930 = t337;

    // 0x59b79f2ca3398976: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t338;
    *(uint8_t*)0x59b79f2ca3398930 = t338;

    // 0x59b79f2ca3398978: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t339;
    *(uint8_t*)0x59b79f2ca3398930 = t339;

    // 0x59b79f2ca339897a: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t340;
    *(uint8_t*)0x59b79f2ca3398930 = t340;

    // 0x59b79f2ca339897c: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t341;
    *(uint8_t*)0x59b79f2ca3398930 = t341;

    // 0x59b79f2ca339897e: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t342;
    *(uint8_t*)0x59b79f2ca3398930 = t342;

    // 0x59b79f2ca3398980: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t343;
    *(uint8_t*)0x59b79f2ca3398930 = t343;

    // 0x59b79f2ca3398982: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t344;
    *(uint8_t*)0x59b79f2ca3398930 = t344;

    // 0x59b79f2ca3398984: add byte ptr [rax], al
    *(uint8_t*)0x59b79f2ca3398930 = t345;
    *(uint8_t*)0x59b79f2ca3398930 = t345;
```
