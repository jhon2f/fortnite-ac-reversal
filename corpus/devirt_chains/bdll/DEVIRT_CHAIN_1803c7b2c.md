# Devirtualized pseudocode — chain bdll_1803c7b2c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c7b2c` |
| seed | `0xa05b3cb403b8173b` |
| insns_emulated | `967` |
| expected_insns | `875` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 855 |
| raw mem_writes | 1176 |
| stmts after lifting | 2031 |
| constant-only writes before fold | 1321 |
| constant-only writes after fold  | 1321 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 647 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2809 - v2805)
    t2 = (v2988 + v2969)
    t3 = (v3009 + v2969)
    t4 = (v3090 + v3071)
    t5 = (v3461 - v3152)
    t6 = (v3879 - v3881)
    t7 = (v3883 - v3899)
    t8 = (v3914 + v3906)
    t9 = (v3899 + v3881)
   t10 = (v3928 + v3924)
   t11 = (v5810 - v5812)
   t12 = (v5843 - v5841)
   t13 = (v5841 + v5855)
   t14 = (v6149 - v5867)
   t15 = (v6151 - v5812)
   t16 = (v6167 - v5867)
   t17 = -(v6189)
   t18 = (v6181 + v6207)
   t19 = (v6191 - v6207)
   t20 = (v6238 + v6222)
   t21 = (v6327 + v6325)
   t22 = (v6345 + v6325)
   t23 = (v6369 - v6365)
   t24 = (v6387 - v6365)
   t25 = (v6353 - v6365)
   t26 = (v6411 + v6365)
   t27 = (v6441 - v6457)
   t28 = (v6449 + v6457)
   t29 = (v6469 + v6477)
   t30 = (v6512 - v6562)
   t31 = (v6542 + v3152)
   t32 = (v6584 - v6741)
   t33 = (v6745 + v6753)
   t34 = (v6713 - v6741)
   t35 = (v6741 + v6592)
   t36 = (v6763 - v6779)
   t37 = (v6771 + v6779)
   t38 = (v6791 + v6799)
   t39 = (v6832 - v6834)
   t40 = (v6850 - v6848)
   t41 = (v6836 - v6864)
   t42 = -(v6864)
   t43 = (v6880 - v6834)
   t44 = (v6890 + v3180)
   t45 = (v6860 + v6848)
   t46 = (v6928 - v6946)
   t47 = (v6936 + v6946)
   t48 = (v6958 + v6966)
   t49 = (v6989 + v6991)
   t50 = (v6993 + v2969)
   t51 = (v6288 - v7009)
   t52 = (v7001 - v7009)
   t53 = (v7025 - v7021)
   t54 = (v7009 + v6306)
   t55 = (v7045 + v7021)
   t56 = (v7053 + v7041)
   t57 = (v7388 * v7386)
   t58 = (v7394 >> 0x20)
   t59 = (v7403 >> 0x3c)
   t60 = (v7396 >> (zext<64>(extract<7:0>(v7405)) & 0x3f))
   t61 = (v7412 ^ v7390)
   t62 = (v7419 * v7386)
   t63 = (v7426 ^ v7384)
   t64 = (v7437 * v7430)
   t65 = (v7443 ^ v7439)
   t66 = (v7430 * v7460)
   t67 = (v7466 ^ v7462)
   t68 = extract<63:0>(bvudiv(0x0, zext<?>(v7274)))
   t69 = extract<63:0>(bvurem(0x0, zext<?>(v7274)))
   t70 = extract<63:56>(v2059)
   t71 = extract<55:48>(v2059)
   t72 = extract<47:40>(v2059)
   t73 = extract<39:32>(v2059)
   t74 = extract<31:24>(v2059)
   t75 = extract<23:16>(v2059)
   t76 = extract<15:8>(v2059)
   t77 = extract<63:56>(v2050)
   t78 = extract<55:48>(v2050)
   t79 = extract<47:40>(v2050)
   t80 = extract<39:32>(v2050)
   t81 = extract<31:24>(v2050)
   t82 = extract<23:16>(v2050)
   t83 = extract<15:8>(v2050)
   t84 = extract<63:56>(v2056)
   t85 = extract<55:48>(v2056)
   t86 = extract<47:40>(v2056)
   t87 = extract<39:32>(v2056)
   t88 = extract<31:24>(v2056)
   t89 = extract<23:16>(v2056)
   t90 = extract<15:8>(v2056)
   t91 = extract<63:56>(v2048)
   t92 = extract<55:48>(v2048)
   t93 = extract<47:40>(v2048)
   t94 = extract<39:32>(v2048)
   t95 = extract<31:24>(v2048)
   t96 = extract<23:16>(v2048)
   t97 = extract<15:8>(v2048)
   t98 = extract<63:56>(v2049)
   t99 = extract<55:48>(v2049)
  t100 = extract<47:40>(v2049)
  t101 = extract<39:32>(v2049)
  t102 = extract<31:24>(v2049)
  t103 = extract<23:16>(v2049)
  t104 = extract<15:8>(v2049)
  t105 = extract<63:56>(v2055)
  t106 = extract<55:48>(v2055)
  t107 = extract<47:40>(v2055)
  t108 = extract<39:32>(v2055)
  t109 = extract<31:24>(v2055)
  t110 = extract<23:16>(v2055)
  t111 = extract<15:8>(v2055)
  t112 = extract<63:56>(v2054)
  t113 = extract<55:48>(v2054)
  t114 = extract<47:40>(v2054)
  t115 = extract<39:32>(v2054)
  t116 = extract<31:24>(v2054)
  t117 = extract<23:16>(v2054)
  t118 = extract<15:8>(v2054)
  t119 = extract<63:56>(v2051)
  t120 = extract<55:48>(v2051)
  t121 = extract<47:40>(v2051)
  t122 = extract<39:32>(v2051)
  t123 = extract<31:24>(v2051)
  t124 = extract<23:16>(v2051)
  t125 = extract<15:8>(v2051)
  t126 = extract<63:56>(v2247)
  t127 = extract<55:48>(v2247)
  t128 = extract<47:40>(v2247)
  t129 = extract<39:32>(v2247)
  t130 = extract<31:24>(v2247)
  t131 = extract<23:16>(v2247)
  t132 = extract<15:8>(v2247)
  t133 = extract<63:56>(v2058)
  t134 = extract<55:48>(v2058)
  t135 = extract<47:40>(v2058)
  t136 = extract<39:32>(v2058)
  t137 = extract<31:24>(v2058)
  t138 = extract<23:16>(v2058)
  t139 = extract<15:8>(v2058)
  t140 = extract<63:56>(v2053)
  t141 = extract<55:48>(v2053)
  t142 = extract<47:40>(v2053)
  t143 = extract<39:32>(v2053)
  t144 = extract<31:24>(v2053)
  t145 = extract<23:16>(v2053)
  t146 = extract<15:8>(v2053)
  t147 = extract<63:56>(v2057)
  t148 = extract<55:48>(v2057)
  t149 = extract<47:40>(v2057)
  t150 = extract<39:32>(v2057)
  t151 = extract<31:24>(v2057)
  t152 = extract<23:16>(v2057)
  t153 = extract<15:8>(v2057)
  t154 = extract<63:56>(v2805)
  t155 = extract<55:48>(v2805)
  t156 = extract<47:40>(v2805)
  t157 = extract<39:32>(v2805)
  t158 = extract<31:24>(v2805)
  t159 = extract<23:16>(v2805)
  t160 = extract<15:8>(v2805)
  t161 = extract<63:56>(v2990)
  t162 = extract<55:48>(v2990)
  t163 = extract<47:40>(v2990)
  t164 = extract<39:32>(v2990)
  t165 = extract<31:24>(v2990)
  t166 = extract<23:16>(v2990)
  t167 = extract<15:8>(v2990)
  t168 = extract<63:56>(v3011)
  t169 = extract<55:48>(v3011)
  t170 = extract<47:40>(v3011)
  t171 = extract<39:32>(v3011)
  t172 = extract<31:24>(v3011)
  t173 = extract<23:16>(v3011)
  t174 = extract<15:8>(v3011)
  t175 = extract<63:56>(v3092)
  t176 = extract<55:48>(v3092)
  t177 = extract<47:40>(v3092)
  t178 = extract<39:32>(v3092)
  t179 = extract<31:24>(v3092)
  t180 = extract<23:16>(v3092)
  t181 = extract<15:8>(v3092)
  t182 = extract<63:56>(v3124)
  t183 = extract<55:48>(v3124)
  t184 = extract<47:40>(v3124)
  t185 = extract<39:32>(v3124)
  t186 = extract<31:24>(v3124)
  t187 = extract<23:16>(v3124)
  t188 = extract<15:8>(v3124)
  t189 = extract<63:56>(v3137)
  t190 = extract<55:48>(v3137)
  t191 = extract<47:40>(v3137)
  t192 = extract<39:32>(v3137)
  t193 = extract<31:24>(v3137)
  t194 = extract<23:16>(v3137)
  t195 = extract<15:8>(v3137)
  t196 = extract<63:56>(v3154)
  t197 = extract<55:48>(v3154)
  t198 = extract<47:40>(v3154)
  t199 = extract<39:32>(v3154)
  t200 = extract<31:24>(v3154)
  t201 = extract<23:16>(v3154)
  t202 = extract<15:8>(v3154)
  t203 = extract<63:56>(v3167)
  t204 = extract<55:48>(v3167)
  t205 = extract<47:40>(v3167)
  t206 = extract<39:32>(v3167)
  t207 = extract<31:24>(v3167)
  t208 = extract<23:16>(v3167)
  t209 = extract<15:8>(v3167)
  t210 = extract<63:56>(v3193)
  t211 = extract<55:48>(v3193)
  t212 = extract<47:40>(v3193)
  t213 = extract<39:32>(v3193)
  t214 = extract<31:24>(v3193)
  t215 = extract<23:16>(v3193)
  t216 = extract<15:8>(v3193)
  t217 = extract<63:56>(v3208)
  t218 = extract<55:48>(v3208)
  t219 = extract<47:40>(v3208)
  t220 = extract<39:32>(v3208)
  t221 = extract<31:24>(v3208)
  t222 = extract<23:16>(v3208)
  t223 = extract<15:8>(v3208)
  t224 = extract<63:56>(v3152)
  t225 = extract<55:48>(v3152)
  t226 = extract<47:40>(v3152)
  t227 = extract<39:32>(v3152)
  t228 = extract<31:24>(v3152)
  t229 = extract<23:16>(v3152)
  t230 = extract<15:8>(v3152)
  t231 = extract<63:56>(v5814)
  t232 = extract<55:48>(v5814)
  t233 = extract<47:40>(v5814)
  t234 = extract<39:32>(v5814)
  t235 = extract<31:24>(v5814)
  t236 = extract<23:16>(v5814)
  t237 = extract<15:8>(v5814)
  t238 = extract<63:56>(v6242)
  t239 = extract<55:48>(v6242)
  t240 = extract<47:40>(v6242)
  t241 = extract<39:32>(v6242)
  t242 = extract<31:24>(v6242)
  t243 = extract<23:16>(v6242)
  t244 = extract<15:8>(v6242)
  t245 = extract<63:56>(v6481)
  t246 = extract<55:48>(v6481)
  t247 = extract<47:40>(v6481)
  t248 = extract<39:32>(v6481)
  t249 = extract<31:24>(v6481)
  t250 = extract<23:16>(v6481)
  t251 = extract<15:8>(v6481)
  t252 = extract<63:56>(v6803)
  t253 = extract<55:48>(v6803)
  t254 = extract<47:40>(v6803)
  t255 = extract<39:32>(v6803)
  t256 = extract<31:24>(v6803)
  t257 = extract<23:16>(v6803)
  t258 = extract<15:8>(v6803)
  t259 = extract<63:56>(v6970)
  t260 = extract<55:48>(v6970)
  t261 = extract<47:40>(v6970)
  t262 = extract<39:32>(v6970)
  t263 = extract<31:24>(v6970)
  t264 = extract<23:16>(v6970)
  t265 = extract<15:8>(v6970)
  t266 = extract<63:56>(v7061)
  t267 = extract<55:48>(v7061)
  t268 = extract<47:40>(v7061)
  t269 = extract<39:32>(v7061)
  t270 = extract<31:24>(v7061)
  t271 = extract<23:16>(v7061)
  t272 = extract<15:8>(v7061)
  t273 = extract<63:56>(v7310)
  t274 = extract<55:48>(v7310)
  t275 = extract<47:40>(v7310)
  t276 = extract<39:32>(v7310)
  t277 = extract<31:24>(v7310)
  t278 = extract<23:16>(v7310)
  t279 = extract<15:8>(v7310)
  t280 = extract<63:56>(v7268)
  t281 = extract<55:48>(v7268)
  t282 = extract<47:40>(v7268)
  t283 = extract<39:32>(v7268)
  t284 = extract<31:24>(v7268)
  t285 = extract<23:16>(v7268)
  t286 = extract<15:8>(v7268)
  t287 = extract<63:56>(v7302)
  t288 = extract<55:48>(v7302)
  t289 = extract<47:40>(v7302)
  t290 = extract<39:32>(v7302)
  t291 = extract<31:24>(v7302)
  t292 = extract<23:16>(v7302)
  t293 = extract<15:8>(v7302)
  t294 = (v7296 & v7445)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815e7984: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180cd58b7: mov rbp, rsp
    rbp = v2770;

    // 0x180cd58c1: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180cd58cd: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x180cd58d5: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180cd58e1: sub rsi, rdi
    rsi = t1;

    // 0x180cd58fd: mov r8, rcx
    r8 = v2847;

    // 0x180cd5930: mov rcx, rax
    rcx = v2909;

    // 0x180cd5933: or rcx, r8
    rcx = v2849;

    // 0x180cd5936: imul rsi, rcx
    rsi = v2811;

    // 0x180cd594e: mov rax, rdx
    rax = v2792;

    // 0x180cd5954: mov rdx, rax
    rdx = v2957;

    // 0x180cd5957: mov r8, rax
    r8 = v2957;

    // 0x180cd5964: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180cd5969: add rax, rdx
    rax = t2;

    // 0x180cd5973: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180cd597b: add rax, rdx
    rax = t3;

    // 0x180cd59b7: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180cd59bf: add rax, rdx
    rax = t4;

    // 0x180cd59c9: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x180cd59d1: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180cd59dd: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180cd59e6: mov r13, qword ptr [r12 + 0x50]
    r13 = v2234;

    // 0x180cd59eb: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180cd59f3: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180cd5a02: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180cd5a20: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180cd5a2f: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180cd5a37: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x180cd5a57: mov r8, rsi
    r8 = v3221;

    // 0x180cd5a72: or r9, r8
    r9 = v3236;

    // 0x180cd5a77: mov r11, rsi
    r11 = v3221;

    // 0x180cd5a9f: or r8, r11
    r8 = v3336;

    // 0x180cd5ab6: btr r8, 0x3f
    r8 = v3357;

    // 0x180cd5abb: or r8, rsi
    r8 = v3398;

    // 0x180cd5adf: mov rsi, r9
    rsi = v3434;

    // 0x180cd5ae5: imul rsi, rcx
    rsi = v3438;

    // 0x180cd5aed: mov rsi, r9
    rsi = v3434;

    // 0x180cd5af0: mov r10, r9
    r10 = v3434;

    // 0x180cd5afa: sub rsi, rax
    rsi = t5;

    // 0x180cd5afd: imul rsi, rcx
    rsi = v3476;

    // 0x180cd5b3d: mov rdi, r9
    rdi = v3434;

    // 0x180cd5b50: imul r8, rcx
    r8 = v3569;

    // 0x180cd5bb0: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3660;

    // 0x180cd5bd5: imul r8, qword ptr [rbp - 0x20]
    r8 = v3699;

    // 0x180cd5c1d: imul r9, rax
    r9 = v3768;

    // 0x180cd5c31: mov r8, rdx
    r8 = v3206;

    // 0x180cd5c51: imul r9, rcx
    r9 = v3836;

    // 0x180cd5c5c: mov rax, r10
    rax = v3463;

    // 0x180cd5c5f: mov rdi, r10
    rdi = v3463;

    // 0x180cd5c62: mov r8, qword ptr [rbp - 8]
    r8 = v3208;

    // 0x180cd5c66: sub rdi, r8
    rdi = t6;

    // 0x180cd5c69: mov r9, rcx
    r9 = v2924;

    // 0x180cd5c6c: imul r9, rdi
    r9 = v3883;

    // 0x180cd5c7d: sub rdi, r10
    rdi = t7;

    // 0x180cd5c8a: add r11, rdi
    r11 = t8;

    // 0x180cd5c8d: imul r11, rcx
    r11 = v3916;

    // 0x180cd5c91: add r10, r8
    r10 = t9;

    // 0x180cd5c94: add r10, r11
    r10 = t10;

    // 0x180cd5ca4: mov rdi, r13
    rdi = v3150;

    // 0x180cd5cb7: mov r14, rdx
    r14 = v3206;

    // 0x180cd5cba: xor r14, rbx
    r14 = v3971;

    // 0x180cd5cc1: mov rcx, r14
    rcx = v3982;

    // 0x180cd5cc8: mov r11, r14
    r11 = v3982;

    // 0x180cd5cf0: mov rbx, rdx
    rbx = v3206;

    // 0x180cd5cf3: xor rbx, rdi
    rbx = v4032;

    // 0x180cd5cfa: mov rcx, rbx
    rcx = v4043;

    // 0x180cd5d01: mov rax, rbx
    rax = v4043;

    // 0x180cd5d1c: mov r12, rdx
    r12 = v3206;

    // 0x180cd5d1f: xor r12, r14
    r12 = v4072;

    // 0x180cd5d26: mov rcx, r12
    rcx = v4094;

    // 0x180cd5d2d: mov r13, r12
    r13 = v4094;

    // 0x180cd5d63: mov rbx, rdx
    rbx = v3206;

    // 0x180cd5d66: xor rbx, rdi
    rbx = v4161;

    // 0x180cd5d6d: mov rcx, rbx
    rcx = v4183;

    // 0x180cd5d74: mov r12, rbx
    r12 = v4183;

    // 0x180cd5d95: imul r8, qword ptr [rbp - 0x18]
    r8 = v4013;

    // 0x180cd5dc7: xor rdx, r14
    rdx = v4298;

    // 0x180cd5dce: mov rcx, rdx
    rcx = v4307;

    // 0x180cd5dd5: mov r13, rdx
    r13 = v4307;

    // 0x180cd5de9: mov rax, qword ptr [rbp - 0x48]
    rax = v3858;

    // 0x180cd5e08: mov rax, qword ptr [rbp - 8]
    rax = v3208;

    // 0x180cd5e0c: mov rax, qword ptr [r9 + rax]
    rax = v3611;

    // 0x180cd5e1e: mov r11, qword ptr [rcx + r10]
    r11 = v3611;

    // 0x180cd5e3d: mov r8, r11
    r8 = v4396;

    // 0x180cd5e47: mov rcx, r8
    rcx = v4431;

    // 0x180cd5e4e: mov rdx, r8
    rdx = v4431;

    // 0x180cd5e62: mov r10, r11
    r10 = v4396;

    // 0x180cd5e65: mov rbx, r11
    rbx = v4396;

    // 0x180cd5e6f: mov rcx, r10
    rcx = v4473;

    // 0x180cd5e76: mov r11, r10
    r11 = v4473;

    // 0x180cd5ea8: mov r9, rbx
    r9 = v4464;

    // 0x180cd5eab: mov r14, rbx
    r14 = v4464;

    // 0x180cd5eb5: mov rcx, r9
    rcx = v4553;

    // 0x180cd5ebc: mov r10, r9
    r10 = v4553;

    // 0x180cd5ee4: mov r11, qword ptr [rbp - 0x10]
    r11 = v2879;

    // 0x180cd5ef9: sub rsi, rdi
    rsi = v4635;

    // 0x180cd5efc: imul rsi, rax
    rsi = v4637;

    // 0x180cd5f10: mov r9, r14
    r9 = v4544;

    // 0x180cd5f1e: mov rcx, r9
    rcx = v4680;

    // 0x180cd5f25: mov r10, r9
    r10 = v4680;

    // 0x180cd5f36: mov rax, r11
    rax = v4615;

    // 0x180cd5f58: mov r10, rcx
    r10 = v4752;

    // 0x180cd5f69: mov r8, r14
    r8 = v4544;

    // 0x180cd5f73: mov rcx, r8
    rcx = v4783;

    // 0x180cd5f7a: mov r9, r8
    r9 = v4783;

    // 0x180cd5f8e: add rsi, rdi
    rsi = v4645;

    // 0x180cd5fa5: add r14, rsi
    r14 = v4830;

    // 0x180cd5fb2: mov r9, qword ptr [rbp - 0x58]
    r9 = v3206;

    // 0x180cd5fb6: mov rsi, r9
    rsi = v4870;

    // 0x180cd5fb9: xor rsi, rax
    rsi = v4868;

    // 0x180cd5fc0: mov rcx, rsi
    rcx = v4881;

    // 0x180cd5fc7: mov rdx, rsi
    rdx = v4881;

    // 0x180cd5fdb: mov r8, r9
    r8 = v4870;

    // 0x180cd5fde: mov r10, r9
    r10 = v4870;

    // 0x180cd5fe1: xor r8, rdi
    r8 = v4910;

    // 0x180cd5fe8: mov rcx, r8
    rcx = v4923;

    // 0x180cd5fef: mov r9, r8
    r9 = v4923;

    // 0x180cd6021: mov rdi, r10
    rdi = v4914;

    // 0x180cd6024: xor rdi, rax
    rdi = v4990;

    // 0x180cd602b: mov rcx, rdi
    rcx = v5001;

    // 0x180cd6032: mov r8, rdi
    r8 = v5001;

    // 0x180cd605d: mov r9, qword ptr [rbp - 0x20]
    r9 = v2847;

    // 0x180cd6078: imul r13, rax
    r13 = v5081;

    // 0x180cd608c: mov rdi, r10
    rdi = v4914;

    // 0x180cd608f: xor rdi, rsi
    rdi = v5115;

    // 0x180cd6096: mov rcx, rdi
    rcx = v5126;

    // 0x180cd609d: mov r8, rdi
    r8 = v5126;

    // 0x180cd60d0: mov r8, r10
    r8 = v4914;

    // 0x180cd60d3: xor r8, rdi
    r8 = v5199;

    // 0x180cd60da: mov rcx, r8
    rcx = v5210;

    // 0x180cd60e1: mov rsi, r8
    rsi = v5210;

    // 0x180cd6111: mov r9, r10
    r9 = v4914;

    // 0x180cd6114: xor r9, r8
    r9 = v5293;

    // 0x180cd611b: mov rcx, r9
    rcx = v5304;

    // 0x180cd6122: mov rdi, r9
    rdi = v5304;

    // 0x180cd614a: mov r9, r10
    r9 = v4914;

    // 0x180cd614d: xor r9, r8
    r9 = v5354;

    // 0x180cd6154: mov rcx, r9
    rcx = v5365;

    // 0x180cd615b: mov rsi, r9
    rsi = v5365;

    // 0x180cd6186: mov r8, r10
    r8 = v4914;

    // 0x180cd6189: mov r12, r10
    r12 = v4914;

    // 0x180cd618c: xor r8, rdi
    r8 = v5421;

    // 0x180cd6193: mov rcx, r8
    rcx = v5434;

    // 0x180cd619a: mov r10, r8
    r10 = v5434;

    // 0x180cd61c2: mov r15, qword ptr [rbp - 0x18]
    r15 = v3728;

    // 0x180cd61c9: lea rdi, [rdx + r13]
    rdi = v5102;

    // 0x180cd61e7: imul r8, rax
    r8 = v5517;

    // 0x180cd61fc: mov r11, r12
    r11 = v5425;

    // 0x180cd61ff: mov rax, r12
    rax = v5425;

    // 0x180cd6202: xor r11, r10
    r11 = v5551;

    // 0x180cd6209: mov rcx, r11
    rcx = v5564;

    // 0x180cd6210: mov r12, r11
    r12 = v5564;

    // 0x180cd623a: mov r10, qword ptr [rbp - 0x38]
    r10 = v4239;

    // 0x180cd6259: xor rax, r9
    rax = v5663;

    // 0x180cd6260: mov rcx, rax
    rcx = v5672;

    // 0x180cd6267: mov r12, rax
    r12 = v5672;

    // 0x180cd6281: sub r12, rdx
    r12 = v5727;

    // 0x180cd62ac: add rcx, rax
    rcx = v5779;

    // 0x180cd62b3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3137;

    // 0x180cd62b7: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3193;

    // 0x180cd62be: sub rcx, r8
    rcx = t11;

    // 0x180cd62c5: mov r11, qword ptr [rbp - 0x90]
    r11 = v4402;

    // 0x180cd62cc: mov rax, r11
    rax = v5833;

    // 0x180cd62d3: lea r14, [rax + r8]
    r14 = v5812;

    // 0x180cd62d7: mov r12, qword ptr [rbp - 0x30]
    r12 = v4544;

    // 0x180cd62db: sub r12, r14
    r12 = t12;

    // 0x180cd62de: mov rdx, qword ptr [rbp - 8]
    rdx = v4617;

    // 0x180cd62e2: imul r12, rdx
    r12 = v5845;

    // 0x180cd62e6: add r14, r12
    r14 = t13;

    // 0x180cd62e9: add r12, rax
    r12 = v5855;

    // 0x180cd6304: add rcx, rax
    rcx = v5881;

    // 0x180cd6307: imul rcx, rdx
    rcx = v5883;

    // 0x180cd631f: mov r9, qword ptr [rbp - 0x10]
    r9 = v4752;

    // 0x180cd632e: sub rax, rcx
    rax = v5906;

    // 0x180cd633e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5089;

    // 0x180cd6342: imul rdx, rcx
    rdx = v5951;

    // 0x180cd635a: mov r15, qword ptr [rbp - 0x98]
    r15 = v5241;

    // 0x180cd6365: mov rdi, rdx
    rdi = v5996;

    // 0x180cd636c: or r15, rcx
    r15 = v5959;

    // 0x180cd6379: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2807;

    // 0x180cd6398: or rdx, qword ptr [rbp - 0x50]
    rdx = v2909;

    // 0x180cd639c: sub rax, rdi
    rax = v5976;

    // 0x180cd63ac: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5525;

    // 0x180cd63b3: imul rcx, rdi
    rcx = v6068;

    // 0x180cd63cb: or rdx, rdi
    rdx = v6076;

    // 0x180cd63ce: or rdx, rbx
    rdx = v6111;

    // 0x180cd63d9: mov r13, rbx
    r13 = v5656;

    // 0x180cd63dc: or r13, rdi
    r13 = v6076;

    // 0x180cd63df: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3154;

    // 0x180cd63e6: sub rdi, r12
    rdi = t14;

    // 0x180cd63e9: sub rdi, r8
    rdi = t15;

    // 0x180cd63ec: mov r8, qword ptr [rbp - 0x28]
    r8 = v5814;

    // 0x180cd63f0: sub r8, r12
    r8 = t16;

    // 0x180cd63f7: add r14, r8
    r14 = v5859;

    // 0x180cd63fa: lea rax, [r12 + r8]
    rax = v5867;

    // 0x180cd63fe: sub rdi, r8
    rdi = v6159;

    // 0x180cd6401: neg rax
    rax = t17;

    // 0x180cd6404: imul rax, r15
    rax = v6199;

    // 0x180cd640c: add r14, rax
    r14 = t18;

    // 0x180cd640f: sub rdi, rax
    rdi = t19;

    // 0x180cd6412: imul rdi, r13
    rdi = v6230;

    // 0x180cd6416: add rdi, r14
    rdi = t20;

    // 0x180cd6419: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x180cd6420: mov rax, qword ptr [rbp - 0x20]
    rax = v5791;

    // 0x180cd642d: mov rax, qword ptr [rbp - 0xe8]
    rax = v2937;

    // 0x180cd6463: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2990;

    // 0x180cd646a: add r8, rsi
    r8 = t21;

    // 0x180cd646d: mov rax, r11
    rax = v5833;

    // 0x180cd6474: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3011;

    // 0x180cd647b: sub rdi, rax
    rdi = v6343;

    // 0x180cd647e: add rdi, rsi
    rdi = t22;

    // 0x180cd6481: mov rsi, rdi
    rsi = v6353;

    // 0x180cd6484: mov r9, qword ptr [rbp - 8]
    r9 = v4617;

    // 0x180cd6488: imul rsi, r9
    rsi = v6361;

    // 0x180cd648c: sub r8, rax
    r8 = v6329;

    // 0x180cd648f: sub r8, rsi
    r8 = t23;

    // 0x180cd6492: mov r14, rbx
    r14 = v6288;

    // 0x180cd6495: sub r14, rax
    r14 = v6385;

    // 0x180cd6498: sub r14, rsi
    r14 = t24;

    // 0x180cd649b: sub rdi, rsi
    rdi = t25;

    // 0x180cd649e: add rax, rcx
    rax = v6306;

    // 0x180cd64a1: add rax, rsi
    rax = t26;

    // 0x180cd64a4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4752;

    // 0x180cd64ac: sub r14, r8
    r14 = v6395;

    // 0x180cd64af: sub rdi, r8
    rdi = v6403;

    // 0x180cd64b2: add rax, r8
    rax = v6419;

    // 0x180cd64b5: imul r14, r15
    r14 = v6433;

    // 0x180cd64b9: sub rdi, r14
    rdi = t27;

    // 0x180cd64bc: add rax, r14
    rax = t28;

    // 0x180cd64bf: imul rdi, r13
    rdi = v6461;

    // 0x180cd64c3: add rax, rdi
    rax = t29;

    // 0x180cd64cb: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3591;

    // 0x180cd64d9: mov rax, r11
    rax = v5833;

    // 0x180cd64dc: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3092;

    // 0x180cd64e7: sub rsi, rax
    rsi = v6502;

    // 0x180cd64ea: mov r8, rsi
    r8 = v6518;

    // 0x180cd64fa: imul rsi, r9
    rsi = v6530;

    // 0x180cd64fe: mov r8, qword ptr [rbp - 0x120]
    r8 = v3071;

    // 0x180cd6505: mov r9, qword ptr [rbp - 0x38]
    r9 = v5639;

    // 0x180cd6509: add r9, r8
    r9 = v6542;

    // 0x180cd650c: sub r9, rax
    r9 = v6546;

    // 0x180cd650f: lea r14, [rax + rsi]
    r14 = v6538;

    // 0x180cd6524: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3032;

    // 0x180cd6531: sub rdi, r14
    rdi = t30;

    // 0x180cd6538: mov r15, rcx
    r15 = v6427;

    // 0x180cd653b: mov rsi, r10
    rsi = v6584;

    // 0x180cd6541: sub rsi, rdi
    rsi = v6616;

    // 0x180cd6544: sub r9, rdi
    r9 = v6564;

    // 0x180cd654a: add r14, rdi
    r14 = v6640;

    // 0x180cd655a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6013;

    // 0x180cd655e: imul rsi, rcx
    rsi = v6658;

    // 0x180cd6568: imul r9, r13
    r9 = v6672;

    // 0x180cd656f: mov r9, r12
    r9 = v6250;

    // 0x180cd657a: add r8, qword ptr [rbp - 0xd8]
    r8 = t31;

    // 0x180cd6581: mov rdi, r11
    rdi = v5833;

    // 0x180cd6584: mov r12, qword ptr [rbp - 8]
    r12 = v4617;

    // 0x180cd6588: or r11, r12
    r11 = v6723;

    // 0x180cd658b: or r11, r15
    r11 = v6725;

    // 0x180cd658e: mov rsi, r11
    rsi = v6732;

    // 0x180cd6591: imul rsi, r8
    rsi = v6713;

    // 0x180cd6595: sub r10, rsi
    r10 = t32;

    // 0x180cd65a2: add r10, r14
    r10 = t33;

    // 0x180cd65a5: sub r8, rsi
    r8 = t34;

    // 0x180cd65a8: add rsi, rax
    rsi = t35;

    // 0x180cd65ab: imul r10, rcx
    r10 = v6755;

    // 0x180cd65af: sub r8, r10
    r8 = t36;

    // 0x180cd65b2: add rsi, r10
    rsi = t37;

    // 0x180cd65b5: imul r8, r13
    r8 = v6783;

    // 0x180cd65b9: add rsi, r8
    rsi = t38;

    // 0x180cd65c3: mov r15, r9
    r15 = v6700;

    // 0x180cd65d0: mov rcx, rdi
    rcx = v6721;

    // 0x180cd65d7: mov r14, qword ptr [rbp - 0x130]
    r14 = v3167;

    // 0x180cd65de: mov r8, qword ptr [rbp - 0x138]
    r8 = v3124;

    // 0x180cd65e5: sub r14, r8
    r14 = t39;

    // 0x180cd65ec: lea rsi, [r8 + rcx]
    rsi = v6834;

    // 0x180cd65f0: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4381;

    // 0x180cd65f4: sub rdi, rsi
    rdi = t40;

    // 0x180cd65f7: imul rdi, r12
    rdi = v6852;

    // 0x180cd65fb: add rcx, rdi
    rcx = v6860;

    // 0x180cd65fe: sub r14, rcx
    r14 = t41;

    // 0x180cd6601: neg rcx
    rcx = t42;

    // 0x180cd6604: mov r9, rcx
    r9 = v6880;

    // 0x180cd6607: sub rcx, r8
    rcx = t43;

    // 0x180cd660a: add rcx, qword ptr [rbp - 0x140]
    rcx = t44;

    // 0x180cd6611: add rdi, rsi
    rdi = t45;

    // 0x180cd6614: mov r8, qword ptr [rbp - 0x10]
    r8 = v4752;

    // 0x180cd661c: sub r9, r14
    r9 = v6888;

    // 0x180cd661f: sub rcx, r14
    rcx = v6898;

    // 0x180cd6622: add rdi, r14
    rdi = v6906;

    // 0x180cd6625: mov r10, qword ptr [rbp - 0x18]
    r10 = v6013;

    // 0x180cd6629: imul r9, r10
    r9 = v6920;

    // 0x180cd662d: sub rcx, r9
    rcx = t46;

    // 0x180cd6630: add rdi, r9
    rdi = t47;

    // 0x180cd6633: imul rcx, r13
    rcx = v6950;

    // 0x180cd6637: add rdi, rcx
    rdi = t48;

    // 0x180cd6641: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2805;

    // 0x180cd6652: add rcx, rsi
    rcx = t49;

    // 0x180cd6655: add rcx, qword ptr [rbp - 0x150]
    rcx = t50;

    // 0x180cd665c: imul r11, rcx
    r11 = v7001;

    // 0x180cd6660: sub rbx, r11
    rbx = t51;

    // 0x180cd6663: imul rbx, r10
    rbx = v7013;

    // 0x180cd6667: sub rcx, r11
    rcx = t52;

    // 0x180cd666a: sub rcx, rbx
    rcx = t53;

    // 0x180cd666d: imul rcx, r13
    rcx = v7033;

    // 0x180cd6671: add r11, qword ptr [rbp - 0x28]
    r11 = t54;

    // 0x180cd6675: add r11, rbx
    r11 = t55;

    // 0x180cd6678: add r11, rcx
    r11 = t56;

    // 0x180cd6682: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3206;

    // 0x180cd669a: or rdx, r10
    rdx = v6118;

    // 0x180cd669d: or rdx, r8
    rdx = v7100;

    // 0x180cd66a0: imul rdx, rcx
    rdx = v7092;

    // 0x180cd66ce: add rax, qword ptr [rbp - 0xc8]
    rax = v3150;

    // 0x180cd66d9: add rax, qword ptr [rbp - 0x88]
    rax = v7174;

    // 0x180cd66e4: add rax, qword ptr [rbp - 0x78]
    rax = v7190;

    // 0x180cd66ec: add rax, qword ptr [rbp - 0x40]
    rax = v7206;

    // 0x180cd6701: mov r12, r15
    r12 = v6822;

    // 0x180cd670b: pop rbp
    rbp = v2057;

    // 0x1803b4ec1: mov rsp, r12
    rsp = v7240;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6242;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6481;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6692;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6803;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6970;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7061;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7118;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7284;

    // 0x18014a178: mov rax, rcx
    rax = v7282;

    // 0x18014a185: mov rsi, rcx
    rsi = v7282;

    // 0x18014a188: imul rsi, r11
    rsi = t57;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7390;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t58;

    // 0x18014a193: mov rcx, rsi
    rcx = v7390;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t59;

    // 0x18014a19a: shr rdx, cl
    rdx = t60;

    // 0x18014a19d: xor rdx, rsi
    rdx = t61;

    // 0x18014a1a0: imul rdx, r11
    rdx = t62;

    // 0x18014a1a4: xor rdx, rax
    rdx = t63;

    // 0x18014a1b1: imul rax, rdx
    rax = t64;

    // 0x18014a1bf: xor rcx, rax
    rcx = t65;

    // 0x18014a1d1: imul rdx, rax
    rdx = t66;

    // 0x18014a1df: xor rsi, rdx
    rsi = t67;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7445;

    // 0x18014a1ea: mov rax, r11
    rax = v7475;

    // 0x18014a1f0: div r8
    rax = t68;
    rdx = t69;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t70;
    *(uint8_t*)0x7fff001fee4e = t71;
    *(uint8_t*)0x7fff001fee4d = t72;
    *(uint8_t*)0x7fff001fee4c = t73;
    *(uint8_t*)0x7fff001fee4b = t74;
    *(uint8_t*)0x7fff001fee4a = t75;
    *(uint8_t*)0x7fff001fee49 = t76;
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
    *(uint8_t*)0x7fff001fee7f = t77;
    *(uint8_t*)0x7fff001fee7e = t78;
    *(uint8_t*)0x7fff001fee7d = t79;
    *(uint8_t*)0x7fff001fee7c = t80;
    *(uint8_t*)0x7fff001fee7b = t81;
    *(uint8_t*)0x7fff001fee7a = t82;
    *(uint8_t*)0x7fff001fee79 = t83;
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
    *(uint8_t*)0x7fff001fee27 = t84;
    *(uint8_t*)0x7fff001fee26 = t85;
    *(uint8_t*)0x7fff001fee25 = t86;
    *(uint8_t*)0x7fff001fee24 = t87;
    *(uint8_t*)0x7fff001fee23 = t88;
    *(uint8_t*)0x7fff001fee22 = t89;
    *(uint8_t*)0x7fff001fee21 = t90;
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
    *(uint8_t*)0x7fff001feebf = t91;
    *(uint8_t*)0x7fff001feebe = t92;
    *(uint8_t*)0x7fff001feebd = t93;
    *(uint8_t*)0x7fff001feebc = t94;
    *(uint8_t*)0x7fff001feebb = t95;
    *(uint8_t*)0x7fff001feeba = t96;
    *(uint8_t*)0x7fff001feeb9 = t97;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t98;
    *(uint8_t*)0x7fff001feec6 = t99;
    *(uint8_t*)0x7fff001feec5 = t100;
    *(uint8_t*)0x7fff001feec4 = t101;
    *(uint8_t*)0x7fff001feec3 = t102;
    *(uint8_t*)0x7fff001feec2 = t103;
    *(uint8_t*)0x7fff001feec1 = t104;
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
    *(uint8_t*)0x7fff001feee7 = t105;
    *(uint8_t*)0x7fff001feee6 = t106;
    *(uint8_t*)0x7fff001feee5 = t107;
    *(uint8_t*)0x7fff001feee4 = t108;
    *(uint8_t*)0x7fff001feee3 = t109;
    *(uint8_t*)0x7fff001feee2 = t110;
    *(uint8_t*)0x7fff001feee1 = t111;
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
    *(uint8_t*)0x7fff001feeff = t112;
    *(uint8_t*)0x7fff001feefe = t113;
    *(uint8_t*)0x7fff001feefd = t114;
    *(uint8_t*)0x7fff001feefc = t115;
    *(uint8_t*)0x7fff001feefb = t116;
    *(uint8_t*)0x7fff001feefa = t117;
    *(uint8_t*)0x7fff001feef9 = t118;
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
    *(uint8_t*)0x7fff001fef0f = t119;
    *(uint8_t*)0x7fff001fef0e = t120;
    *(uint8_t*)0x7fff001fef0d = t121;
    *(uint8_t*)0x7fff001fef0c = t122;
    *(uint8_t*)0x7fff001fef0b = t123;
    *(uint8_t*)0x7fff001fef0a = t124;
    *(uint8_t*)0x7fff001fef09 = t125;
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
    *(uint8_t*)0x7fff001fef37 = t126;
    *(uint8_t*)0x7fff001fef36 = t127;
    *(uint8_t*)0x7fff001fef35 = t128;
    *(uint8_t*)0x7fff001fef34 = t129;
    *(uint8_t*)0x7fff001fef33 = t130;
    *(uint8_t*)0x7fff001fef32 = t131;
    *(uint8_t*)0x7fff001fef31 = t132;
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
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t133;
    *(uint8_t*)0x7fff001fef66 = t134;
    *(uint8_t*)0x7fff001fef65 = t135;
    *(uint8_t*)0x7fff001fef64 = t136;
    *(uint8_t*)0x7fff001fef63 = t137;
    *(uint8_t*)0x7fff001fef62 = t138;
    *(uint8_t*)0x7fff001fef61 = t139;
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
    *(uint8_t*)0x7fff001fef7f = t140;
    *(uint8_t*)0x7fff001fef7e = t141;
    *(uint8_t*)0x7fff001fef7d = t142;
    *(uint8_t*)0x7fff001fef7c = t143;
    *(uint8_t*)0x7fff001fef7b = t144;
    *(uint8_t*)0x7fff001fef7a = t145;
    *(uint8_t*)0x7fff001fef79 = t146;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t147;
    *(uint8_t*)0x7fff001fefbe = t148;
    *(uint8_t*)0x7fff001fefbd = t149;
    *(uint8_t*)0x7fff001fefbc = t150;
    *(uint8_t*)0x7fff001fefbb = t151;
    *(uint8_t*)0x7fff001fefba = t152;
    *(uint8_t*)0x7fff001fefb9 = t153;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803c7b43: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815e7995: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815e79a6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180cd58b6: push rbp
    *(uint8_t*)0x7fff001fee37 = t147;
    *(uint8_t*)0x7fff001fee36 = t148;
    *(uint8_t*)0x7fff001fee35 = t149;
    *(uint8_t*)0x7fff001fee34 = t150;
    *(uint8_t*)0x7fff001fee33 = t151;
    *(uint8_t*)0x7fff001fee32 = t152;
    *(uint8_t*)0x7fff001fee31 = t153;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180cd58c9: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x180cd58e4: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t154;
    *(uint8_t*)0x7fff001fecee = t155;
    *(uint8_t*)0x7fff001feced = t156;
    *(uint8_t*)0x7fff001fecec = t157;
    *(uint8_t*)0x7fff001feceb = t158;
    *(uint8_t*)0x7fff001fecea = t159;
    *(uint8_t*)0x7fff001fece9 = t160;
    *(uint64_t*)0x7fff001fece8 = v2805;

    // 0x180cd58f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x37fb73dbf3dbfc1a;

    // 0x180cd5900: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2847;

    // 0x180cd5910: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x558433d996b922fe;

    // 0x180cd5916: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2879;

    // 0x180cd5926: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x558433d996b922fd;

    // 0x180cd592c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2909;

    // 0x180cd5947: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0xe1;
    *(uint8_t*)0x7fff001fed4e = 0xf4;
    *(uint8_t*)0x7fff001fed4d = 0xb7;
    *(uint8_t*)0x7fff001fed4c = 0x14;
    *(uint8_t*)0x7fff001fed4b = 0x96;
    *(uint8_t*)0x7fff001fed4a = 0x56;
    *(uint8_t*)0x7fff001fed49 = 0x6f;
    *(uint64_t*)0x7fff001fed48 = v2937;

    // 0x180cd595d: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x1e;
    *(uint8_t*)0x7fff001fece6 = 0xa;
    *(uint8_t*)0x7fff001fece5 = 0xc8;
    *(uint8_t*)0x7fff001fece4 = 0xec;
    *(uint8_t*)0x7fff001fece3 = 0x69;
    *(uint8_t*)0x7fff001fece2 = 0x89;
    *(uint8_t*)0x7fff001fece1 = 0xa0;
    *(uint64_t*)0x7fff001fece0 = v2969;

    // 0x180cd596c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t161;
    *(uint8_t*)0x7fff001fed3e = t162;
    *(uint8_t*)0x7fff001fed3d = t163;
    *(uint8_t*)0x7fff001fed3c = t164;
    *(uint8_t*)0x7fff001fed3b = t165;
    *(uint8_t*)0x7fff001fed3a = t166;
    *(uint8_t*)0x7fff001fed39 = t167;
    *(uint64_t*)0x7fff001fed38 = v2990;

    // 0x180cd597e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t168;
    *(uint8_t*)0x7fff001fed36 = t169;
    *(uint8_t*)0x7fff001fed35 = t170;
    *(uint8_t*)0x7fff001fed34 = t171;
    *(uint8_t*)0x7fff001fed33 = t172;
    *(uint8_t*)0x7fff001fed32 = t173;
    *(uint8_t*)0x7fff001fed31 = t174;
    *(uint64_t*)0x7fff001fed30 = v3011;

    // 0x180cd5992: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xf8;
    *(uint8_t*)0x7fff001fed0e = 0x8d;
    *(uint8_t*)0x7fff001fed0d = 0x34;
    *(uint8_t*)0x7fff001fed0c = 0x92;
    *(uint8_t*)0x7fff001fed0b = 0x6d;
    *(uint8_t*)0x7fff001fed0a = 0x8b;
    *(uint8_t*)0x7fff001fed09 = 0xd4;
    *(uint64_t*)0x7fff001fed08 = v3032;

    // 0x180cd599c: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x7;
    *(uint8_t*)0x7fff001fed1e = 0x72;
    *(uint8_t*)0x7fff001fed1d = 0x4b;
    *(uint8_t*)0x7fff001fed1c = 0x6e;
    *(uint8_t*)0x7fff001fed1b = 0x92;
    *(uint8_t*)0x7fff001fed1a = 0x54;
    *(uint8_t*)0x7fff001fed19 = 0x3b;
    *(uint64_t*)0x7fff001fed18 = v3050;

    // 0x180cd59b0: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x95;
    *(uint8_t*)0x7fff001fed16 = 0x16;
    *(uint8_t*)0x7fff001fed15 = 0xdf;
    *(uint8_t*)0x7fff001fed14 = 0xb0;
    *(uint8_t*)0x7fff001fed13 = 0xee;
    *(uint8_t*)0x7fff001fed12 = 0xad;
    *(uint8_t*)0x7fff001fed11 = 0xb3;
    *(uint64_t*)0x7fff001fed10 = v3071;

    // 0x180cd59c2: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t175;
    *(uint8_t*)0x7fff001fed26 = t176;
    *(uint8_t*)0x7fff001fed25 = t177;
    *(uint8_t*)0x7fff001fed24 = t178;
    *(uint8_t*)0x7fff001fed23 = t179;
    *(uint8_t*)0x7fff001fed22 = t180;
    *(uint8_t*)0x7fff001fed21 = t181;
    *(uint64_t*)0x7fff001fed20 = v3092;

    // 0x180cd59cd: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x1a;
    *(uint8_t*)0x7fff001fedce = 0x8;
    *(uint8_t*)0x7fff001fedcd = 0x2e;
    *(uint8_t*)0x7fff001fedcc = 0xc;
    *(uint8_t*)0x7fff001fedcb = 0x73;
    *(uint8_t*)0x7fff001fedca = 0x76;
    *(uint8_t*)0x7fff001fedc9 = 0x52;
    *(uint64_t*)0x7fff001fedc8 = v3111;

    // 0x180cd59d6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t182;
    *(uint8_t*)0x7fff001fecfe = t183;
    *(uint8_t*)0x7fff001fecfd = t184;
    *(uint8_t*)0x7fff001fecfc = t185;
    *(uint8_t*)0x7fff001fecfb = t186;
    *(uint8_t*)0x7fff001fecfa = t187;
    *(uint8_t*)0x7fff001fecf9 = t188;
    *(uint64_t*)0x7fff001fecf8 = v3124;

    // 0x180cd59e2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t189;
    *(uint8_t*)0x7fff001fee0e = t190;
    *(uint8_t*)0x7fff001fee0d = t191;
    *(uint8_t*)0x7fff001fee0c = t192;
    *(uint8_t*)0x7fff001fee0b = t193;
    *(uint8_t*)0x7fff001fee0a = t194;
    *(uint8_t*)0x7fff001fee09 = t195;
    *(uint64_t*)0x7fff001fee08 = v3137;

    // 0x180cd59fb: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t196;
    *(uint8_t*)0x7fff001fed56 = t197;
    *(uint8_t*)0x7fff001fed55 = t198;
    *(uint8_t*)0x7fff001fed54 = t199;
    *(uint8_t*)0x7fff001fed53 = t200;
    *(uint8_t*)0x7fff001fed52 = t201;
    *(uint8_t*)0x7fff001fed51 = t202;
    *(uint64_t*)0x7fff001fed50 = v3154;

    // 0x180cd5a0a: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t203;
    *(uint8_t*)0x7fff001fed06 = t204;
    *(uint8_t*)0x7fff001fed05 = t205;
    *(uint8_t*)0x7fff001fed04 = t206;
    *(uint8_t*)0x7fff001fed03 = t207;
    *(uint8_t*)0x7fff001fed02 = t208;
    *(uint8_t*)0x7fff001fed01 = t209;
    *(uint64_t*)0x7fff001fed00 = v3167;

    // 0x180cd5a19: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v3180;

    // 0x180cd5a28: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t210;
    *(uint8_t*)0x7fff001fed86 = t211;
    *(uint8_t*)0x7fff001fed85 = t212;
    *(uint8_t*)0x7fff001fed84 = t213;
    *(uint8_t*)0x7fff001fed83 = t214;
    *(uint8_t*)0x7fff001fed82 = t215;
    *(uint8_t*)0x7fff001fed81 = t216;
    *(uint64_t*)0x7fff001fed80 = v3193;

    // 0x180cd5a3f: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t217;
    *(uint8_t*)0x7fff001fee2e = t218;
    *(uint8_t*)0x7fff001fee2d = t219;
    *(uint8_t*)0x7fff001fee2c = t220;
    *(uint8_t*)0x7fff001fee2b = t221;
    *(uint8_t*)0x7fff001fee2a = t222;
    *(uint8_t*)0x7fff001fee29 = t223;
    *(uint64_t*)0x7fff001fee28 = v3208;

    // 0x180cd5a64: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x18;

    // 0x180cd5a84: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cd5aa6: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cd5ae9: mov qword ptr [rsi + r8], rdi
    *(uint64_t*)0x7fff001fedc0 = v3426;

    // 0x180cd5af3: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t224;
    *(uint8_t*)0x7fff001fed5e = t225;
    *(uint8_t*)0x7fff001fed5d = t226;
    *(uint8_t*)0x7fff001fed5c = t227;
    *(uint8_t*)0x7fff001fed5b = t228;
    *(uint8_t*)0x7fff001fed5a = t229;
    *(uint8_t*)0x7fff001fed59 = t230;
    *(uint64_t*)0x7fff001fed58 = v3152;

    // 0x180cd5b0e: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x11;
    *(uint8_t*)0x7fff001fed46 = 0xe0;
    *(uint8_t*)0x7fff001fed45 = 0x2b;
    *(uint8_t*)0x7fff001fed44 = 0xde;
    *(uint8_t*)0x7fff001fed43 = 0xd6;
    *(uint8_t*)0x7fff001fed42 = 0x6b;
    *(uint8_t*)0x7fff001fed41 = 0x9d;
    *(uint64_t*)0x7fff001fed40 = v3490;

    // 0x180cd5b22: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x40;
    *(uint8_t*)0x7fff001fed2e = 0x58;
    *(uint8_t*)0x7fff001fed2d = 0xd4;
    *(uint8_t*)0x7fff001fed2c = 0x96;
    *(uint8_t*)0x7fff001fed2b = 0x42;
    *(uint8_t*)0x7fff001fed2a = 0xf6;
    *(uint8_t*)0x7fff001fed29 = 0x88;
    *(uint64_t*)0x7fff001fed28 = v3510;

    // 0x180cd5b29: mov qword ptr [rsi + rax], rdi
    *(uint64_t*)0x7fff001fedc0 = v3510;

    // 0x180cd5b64: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x6f;
    *(uint8_t*)0x7fff001fed66 = 0x4;
    *(uint8_t*)0x7fff001fed65 = 0x7c;
    *(uint8_t*)0x7fff001fed64 = 0x5c;
    *(uint8_t*)0x7fff001fed63 = 0x54;
    *(uint8_t*)0x7fff001fed62 = 0xcf;
    *(uint8_t*)0x7fff001fed61 = 0x5c;
    *(uint64_t*)0x7fff001fed60 = v3591;

    // 0x180cd5b82: mov qword ptr [rdi + r8], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x37;
    *(uint8_t*)0x7fff001fedc6 = 0x4f;
    *(uint8_t*)0x7fff001fedc5 = 0x5c;
    *(uint8_t*)0x7fff001fedc4 = 0x7f;
    *(uint8_t*)0x7fff001fedc3 = 0x70;
    *(uint8_t*)0x7fff001fedc2 = 0x69;
    *(uint8_t*)0x7fff001fedc1 = 0x2b;
    *(uint64_t*)0x7fff001fedc0 = v3611;

    // 0x180cd5be6: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x11b1f2fc53c93be6;

    // 0x180cd5bec: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3728;

    // 0x180cd5c13: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v3150;

    // 0x180cd5c58: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3858;

    // 0x180cd5d15: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x180cd5d5f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3206;

    // 0x180cd5d9a: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4239;

    // 0x180cd5da1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x66;
    *(uint8_t*)0x7fff001fed76 = 0xd5;
    *(uint8_t*)0x7fff001fed75 = 0xf6;
    *(uint8_t*)0x7fff001fed74 = 0x85;
    *(uint8_t*)0x7fff001fed73 = 0x57;
    *(uint8_t*)0x7fff001fed72 = 0xe;
    *(uint8_t*)0x7fff001fed71 = 0x3;
    *(uint64_t*)0x7fff001fed70 = v4254;

    // 0x180cd5ded: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x18032086f = 0x0;
    *(uint8_t*)0x18032086e = 0x0;
    *(uint8_t*)0x18032086d = 0x0;
    *(uint8_t*)0x18032086c = 0x0;
    *(uint8_t*)0x18032086b = 0x0;
    *(uint8_t*)0x18032086a = 0x0;
    *(uint8_t*)0x180320869 = 0x0;
    *(uint64_t*)0x180320868 = v4338;

    // 0x180cd5e05: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5f319ed03ce700b2;

    // 0x180cd5e10: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x37;
    *(uint8_t*)0x7fff001fedee = 0x4f;
    *(uint8_t*)0x7fff001feded = 0x5c;
    *(uint8_t*)0x7fff001fedec = 0x7f;
    *(uint8_t*)0x7fff001fedeb = 0x70;
    *(uint8_t*)0x7fff001fedea = 0x69;
    *(uint8_t*)0x7fff001fede9 = 0x2b;
    *(uint64_t*)0x7fff001fede8 = v4381;

    // 0x180cd5e2c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4402;

    // 0x180cd5eeb: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4617;

    // 0x180cd5f13: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v4544;

    // 0x180cd5f48: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x324b5b4948df17cb;

    // 0x180cd5f5b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4752;

    // 0x180cd6056: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0xf1;
    *(uint8_t*)0x7fff001fed96 = 0xc3;
    *(uint8_t*)0x7fff001fed95 = 0x8e;
    *(uint8_t*)0x7fff001fed94 = 0x88;
    *(uint8_t*)0x7fff001fed93 = 0x3e;
    *(uint8_t*)0x7fff001fed92 = 0x64;
    *(uint8_t*)0x7fff001fed91 = 0xc6;
    *(uint64_t*)0x7fff001fed90 = v2807;

    // 0x180cd6074: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5089;

    // 0x180cd60c0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf7a3b2f871e9917d;

    // 0x180cd60f0: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5241;

    // 0x180cd61e0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5525;

    // 0x180cd6233: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdeddbd45317dfc4a;

    // 0x180cd6242: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5639;

    // 0x180cd62af: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x3b;
    *(uint8_t*)0x7fff001fee16 = 0xd3;
    *(uint8_t*)0x7fff001fee15 = 0xdf;
    *(uint8_t*)0x7fff001fee14 = 0x1a;
    *(uint8_t*)0x7fff001fee13 = 0x67;
    *(uint8_t*)0x7fff001fee12 = 0x3a;
    *(uint8_t*)0x7fff001fee11 = 0x2d;
    *(uint64_t*)0x7fff001fee10 = v5791;

    // 0x180cd62c1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t231;
    *(uint8_t*)0x7fff001fee0e = t232;
    *(uint8_t*)0x7fff001fee0d = t233;
    *(uint8_t*)0x7fff001fee0c = t234;
    *(uint8_t*)0x7fff001fee0b = t235;
    *(uint8_t*)0x7fff001fee0a = t236;
    *(uint8_t*)0x7fff001fee09 = t237;
    *(uint64_t*)0x7fff001fee08 = v5814;

    // 0x180cd630b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x17;
    *(uint8_t*)0x7fff001fee06 = 0x56;
    *(uint8_t*)0x7fff001fee05 = 0x31;
    *(uint8_t*)0x7fff001fee04 = 0xb5;
    *(uint8_t*)0x7fff001fee03 = 0x65;
    *(uint8_t*)0x7fff001fee02 = 0x62;
    *(uint8_t*)0x7fff001fee01 = 0x78;
    *(uint64_t*)0x7fff001fee00 = v5891;

    // 0x180cd6327: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5926;

    // 0x180cd6346: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x97;
    *(uint8_t*)0x7fff001fedb6 = 0x2b;
    *(uint8_t*)0x7fff001fedb5 = 0xef;
    *(uint8_t*)0x7fff001fedb4 = 0x27;
    *(uint8_t*)0x7fff001fedb3 = 0x23;
    *(uint8_t*)0x7fff001fedb2 = 0xb6;
    *(uint8_t*)0x7fff001fedb1 = 0x5d;
    *(uint64_t*)0x7fff001fedb0 = v5961;

    // 0x180cd6368: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5996;

    // 0x180cd63b7: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x25;
    *(uint8_t*)0x7fff001fede6 = 0x3e;
    *(uint8_t*)0x7fff001fede5 = 0xa4;
    *(uint8_t*)0x7fff001fede4 = 0x26;
    *(uint8_t*)0x7fff001fede3 = 0xa4;
    *(uint8_t*)0x7fff001fede2 = 0x7f;
    *(uint8_t*)0x7fff001fede1 = 0x14;
    *(uint64_t*)0x7fff001fede0 = v6078;

    // 0x180cd63d5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6125;

    // 0x180cd6408: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6013;

    // 0x180cd6424: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x3b;
    *(uint8_t*)0x7fff001fee46 = 0xd3;
    *(uint8_t*)0x7fff001fee45 = 0xdf;
    *(uint8_t*)0x7fff001fee44 = 0x1a;
    *(uint8_t*)0x7fff001fee43 = 0x67;
    *(uint8_t*)0x7fff001fee42 = 0x3a;
    *(uint8_t*)0x7fff001fee41 = 0x2d;
    *(uint64_t*)0x7fff001fee40 = v6252;

    // 0x180cd6428: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t238;
    *(uint8_t*)0x7fff001fee7e = t239;
    *(uint8_t*)0x7fff001fee7d = t240;
    *(uint8_t*)0x7fff001fee7c = t241;
    *(uint8_t*)0x7fff001fee7b = t242;
    *(uint8_t*)0x7fff001fee7a = t243;
    *(uint8_t*)0x7fff001fee79 = t244;
    *(uint64_t*)0x7fff001fee78 = v6242;

    // 0x180cd6455: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x4d;
    *(uint8_t*)0x7fff001fee0e = 0x18;
    *(uint8_t*)0x7fff001fee0d = 0x1f;
    *(uint8_t*)0x7fff001fee0c = 0x4e;
    *(uint8_t*)0x7fff001fee0b = 0xee;
    *(uint8_t*)0x7fff001fee0a = 0xf1;
    *(uint8_t*)0x7fff001fee09 = 0x9f;
    *(uint64_t*)0x7fff001fee08 = v6306;

    // 0x180cd64c6: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t245;
    *(uint8_t*)0x7fff001feebe = t246;
    *(uint8_t*)0x7fff001feebd = t247;
    *(uint8_t*)0x7fff001feebc = t248;
    *(uint8_t*)0x7fff001feebb = t249;
    *(uint8_t*)0x7fff001feeba = t250;
    *(uint8_t*)0x7fff001feeb9 = t251;
    *(uint64_t*)0x7fff001feeb8 = v6481;

    // 0x180cd6572: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6692;

    // 0x180cd65bc: mov qword ptr [r9 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t252;
    *(uint8_t*)0x7fff001feee6 = t253;
    *(uint8_t*)0x7fff001feee5 = t254;
    *(uint8_t*)0x7fff001feee4 = t255;
    *(uint8_t*)0x7fff001feee3 = t256;
    *(uint8_t*)0x7fff001feee2 = t257;
    *(uint8_t*)0x7fff001feee1 = t258;
    *(uint64_t*)0x7fff001feee0 = v6803;

    // 0x180cd663a: mov qword ptr [r15 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t259;
    *(uint8_t*)0x7fff001fef0e = t260;
    *(uint8_t*)0x7fff001fef0d = t261;
    *(uint8_t*)0x7fff001fef0c = t262;
    *(uint8_t*)0x7fff001fef0b = t263;
    *(uint8_t*)0x7fff001fef0a = t264;
    *(uint8_t*)0x7fff001fef09 = t265;
    *(uint64_t*)0x7fff001fef08 = v6970;

    // 0x180cd667b: mov qword ptr [r15 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t266;
    *(uint8_t*)0x7fff001fef36 = t267;
    *(uint8_t*)0x7fff001fef35 = t268;
    *(uint8_t*)0x7fff001fef34 = t269;
    *(uint8_t*)0x7fff001fef33 = t270;
    *(uint8_t*)0x7fff001fef32 = t271;
    *(uint8_t*)0x7fff001fef31 = t272;
    *(uint64_t*)0x7fff001fef30 = v7061;

    // 0x180cd66ab: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7118;

    // 0x180cd66c7: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x63;
    *(uint8_t*)0x7fff001fefde = 0xc0;
    *(uint8_t*)0x7fff001fefdd = 0xd9;
    *(uint8_t*)0x7fff001fefdc = 0x39;
    *(uint8_t*)0x7fff001fefdb = 0x65;
    *(uint8_t*)0x7fff001fefda = 0x90;
    *(uint8_t*)0x7fff001fefd9 = 0x88;
    *(uint64_t*)0x7fff001fefd8 = v7147;

    // 0x1803b4ec4: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x4e;
    *(uint64_t*)0x7fff001fee38 = 0x1803b4ec9;

    // 0x1803b4ed1: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x4e;
    *(uint64_t*)0x7fff001feff8 = 0x1803b4ed6;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t273;
    *(uint8_t*)0x7fff001feff6 = t274;
    *(uint8_t*)0x7fff001feff5 = t275;
    *(uint8_t*)0x7fff001feff4 = t276;
    *(uint8_t*)0x7fff001feff3 = t277;
    *(uint8_t*)0x7fff001feff2 = t278;
    *(uint8_t*)0x7fff001feff1 = t279;
    *(uint64_t*)0x7fff001feff0 = v7310;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t280;
    *(uint8_t*)0x7fff001fefee = t281;
    *(uint8_t*)0x7fff001fefed = t282;
    *(uint8_t*)0x7fff001fefec = t283;
    *(uint8_t*)0x7fff001fefeb = t284;
    *(uint8_t*)0x7fff001fefea = t285;
    *(uint8_t*)0x7fff001fefe9 = t286;
    *(uint64_t*)0x7fff001fefe8 = v7268;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t287;
    *(uint8_t*)0x7fff001fefe6 = t288;
    *(uint8_t*)0x7fff001fefe5 = t289;
    *(uint8_t*)0x7fff001fefe4 = t290;
    *(uint8_t*)0x7fff001fefe3 = t291;
    *(uint8_t*)0x7fff001fefe2 = t292;
    *(uint8_t*)0x7fff001fefe1 = t293;
    *(uint64_t*)0x7fff001fefe0 = v7302;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7296;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t294;
```
