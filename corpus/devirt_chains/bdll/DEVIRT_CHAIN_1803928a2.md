# Devirtualized pseudocode — chain bdll_1803928a2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803928a2` |
| seed | `0x8700ff889f7dbb8e` |
| insns_emulated | `3729` |
| expected_insns | `824` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1636` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 786 |
| raw mem_writes | 6723 |
| stmts after lifting | 1907 |
| constant-only writes before fold | 1226 |
| constant-only writes after fold  | 1226 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 592 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.85 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1638
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2051), 0x1)
    t2 = (v2981 + v2892)
    t3 = (v2974 + v2994)
    t4 = (v3002 - v2837)
    t5 = (v3010 - v2935)
    t6 = (v3026 + v3018)
    t7 = concat(extract<63:8>(v2051), 0x65)
    t8 = (v3842 + v2994)
    t9 = (v3849 - v3759)
   t10 = (v3857 - v3788)
   t11 = (v3873 + v3865)
   t12 = (v3965 + v2994)
   t13 = (v3972 - v3956)
   t14 = (v3988 + v3980)
   t15 = (v3998 + v3956)
   t16 = (v2994 - v4002)
   t17 = (v4021 + v4029)
   t18 = (v3647 - v4002)
   t19 = (v4100 + v4092)
   t20 = (v4002 + v3675)
   t21 = (v5762 - v5760)
   t22 = (v5837 + v5760)
   t23 = concat(extract<63:8>(v5849), 0x1)
   t24 = (v6318 - v6320)
   t25 = (v6332 + v6320)
   t26 = zext<?>(v6392)
   t27 = -(v6393)
   t28 = (v6393 + v6411)
   t29 = (v6417 - v6411)
   t30 = (v6401 - v6411)
   t31 = (v6522 * v6390)
   t32 = (v6524 - v6530)
   t33 = (v6526 - v6530)
   t34 = (v6542 + v6530)
   t35 = (v6546 - v6542)
   t36 = (v6532 - v6542)
   t37 = extract<63:56>(v2059)
   t38 = extract<55:48>(v2059)
   t39 = extract<47:40>(v2059)
   t40 = extract<39:32>(v2059)
   t41 = extract<31:24>(v2059)
   t42 = extract<23:16>(v2059)
   t43 = extract<15:8>(v2059)
   t44 = extract<63:56>(v2050)
   t45 = extract<55:48>(v2050)
   t46 = extract<47:40>(v2050)
   t47 = extract<39:32>(v2050)
   t48 = extract<31:24>(v2050)
   t49 = extract<23:16>(v2050)
   t50 = extract<15:8>(v2050)
   t51 = extract<63:56>(v2056)
   t52 = extract<55:48>(v2056)
   t53 = extract<47:40>(v2056)
   t54 = extract<39:32>(v2056)
   t55 = extract<31:24>(v2056)
   t56 = extract<23:16>(v2056)
   t57 = extract<15:8>(v2056)
   t58 = extract<63:56>(v2048)
   t59 = extract<55:48>(v2048)
   t60 = extract<47:40>(v2048)
   t61 = extract<39:32>(v2048)
   t62 = extract<31:24>(v2048)
   t63 = extract<23:16>(v2048)
   t64 = extract<15:8>(v2048)
   t65 = extract<63:56>(v2049)
   t66 = extract<55:48>(v2049)
   t67 = extract<47:40>(v2049)
   t68 = extract<39:32>(v2049)
   t69 = extract<31:24>(v2049)
   t70 = extract<23:16>(v2049)
   t71 = extract<15:8>(v2049)
   t72 = extract<63:56>(v2055)
   t73 = extract<55:48>(v2055)
   t74 = extract<47:40>(v2055)
   t75 = extract<39:32>(v2055)
   t76 = extract<31:24>(v2055)
   t77 = extract<23:16>(v2055)
   t78 = extract<15:8>(v2055)
   t79 = extract<63:56>(v2054)
   t80 = extract<55:48>(v2054)
   t81 = extract<47:40>(v2054)
   t82 = extract<39:32>(v2054)
   t83 = extract<31:24>(v2054)
   t84 = extract<23:16>(v2054)
   t85 = extract<15:8>(v2054)
   t86 = extract<63:56>(v2051)
   t87 = extract<55:48>(v2051)
   t88 = extract<47:40>(v2051)
   t89 = extract<39:32>(v2051)
   t90 = extract<31:24>(v2051)
   t91 = extract<23:16>(v2051)
   t92 = extract<15:8>(v2051)
   t93 = extract<63:56>(v2247)
   t94 = extract<55:48>(v2247)
   t95 = extract<47:40>(v2247)
   t96 = extract<39:32>(v2247)
   t97 = extract<31:24>(v2247)
   t98 = extract<23:16>(v2247)
   t99 = extract<15:8>(v2247)
  t100 = extract<63:56>(v2058)
  t101 = extract<55:48>(v2058)
  t102 = extract<47:40>(v2058)
  t103 = extract<39:32>(v2058)
  t104 = extract<31:24>(v2058)
  t105 = extract<23:16>(v2058)
  t106 = extract<15:8>(v2058)
  t107 = extract<63:56>(v2053)
  t108 = extract<55:48>(v2053)
  t109 = extract<47:40>(v2053)
  t110 = extract<39:32>(v2053)
  t111 = extract<31:24>(v2053)
  t112 = extract<23:16>(v2053)
  t113 = extract<15:8>(v2053)
  t114 = extract<63:56>(v2057)
  t115 = extract<55:48>(v2057)
  t116 = extract<47:40>(v2057)
  t117 = extract<39:32>(v2057)
  t118 = extract<31:24>(v2057)
  t119 = extract<23:16>(v2057)
  t120 = extract<15:8>(v2057)
  t121 = extract<63:56>(v2981)
  t122 = extract<55:48>(v2981)
  t123 = extract<47:40>(v2981)
  t124 = extract<39:32>(v2981)
  t125 = extract<31:24>(v2981)
  t126 = extract<23:16>(v2981)
  t127 = extract<15:8>(v2981)
  t128 = extract<63:56>(v3519)
  t129 = extract<55:48>(v3519)
  t130 = extract<47:40>(v3519)
  t131 = extract<39:32>(v3519)
  t132 = extract<31:24>(v3519)
  t133 = extract<23:16>(v3519)
  t134 = extract<15:8>(v3519)
  t135 = extract<63:56>(v3547)
  t136 = extract<55:48>(v3547)
  t137 = extract<47:40>(v3547)
  t138 = extract<39:32>(v3547)
  t139 = extract<31:24>(v3547)
  t140 = extract<23:16>(v3547)
  t141 = extract<15:8>(v3547)
  t142 = extract<63:56>(v3560)
  t143 = extract<55:48>(v3560)
  t144 = extract<47:40>(v3560)
  t145 = extract<39:32>(v3560)
  t146 = extract<31:24>(v3560)
  t147 = extract<23:16>(v3560)
  t148 = extract<15:8>(v3560)
  t149 = extract<63:56>(v3586)
  t150 = extract<55:48>(v3586)
  t151 = extract<47:40>(v3586)
  t152 = extract<39:32>(v3586)
  t153 = extract<31:24>(v3586)
  t154 = extract<23:16>(v3586)
  t155 = extract<15:8>(v3586)
  t156 = extract<63:56>(v3599)
  t157 = extract<55:48>(v3599)
  t158 = extract<47:40>(v3599)
  t159 = extract<39:32>(v3599)
  t160 = extract<31:24>(v3599)
  t161 = extract<23:16>(v3599)
  t162 = extract<15:8>(v3599)
  t163 = extract<63:56>(v3612)
  t164 = extract<55:48>(v3612)
  t165 = extract<47:40>(v3612)
  t166 = extract<39:32>(v3612)
  t167 = extract<31:24>(v3612)
  t168 = extract<23:16>(v3612)
  t169 = extract<15:8>(v3612)
  t170 = extract<63:56>(v5849)
  t171 = extract<55:48>(v5849)
  t172 = extract<47:40>(v5849)
  t173 = extract<39:32>(v5849)
  t174 = extract<31:24>(v5849)
  t175 = extract<23:16>(v5849)
  t176 = extract<15:8>(v5849)
  t177 = extract<63:56>(v5949)
  t178 = extract<55:48>(v5949)
  t179 = extract<47:40>(v5949)
  t180 = extract<39:32>(v5949)
  t181 = extract<31:24>(v5949)
  t182 = extract<23:16>(v5949)
  t183 = extract<15:8>(v5949)
  t184 = extract<63:56>(v6206)
  t185 = extract<55:48>(v6206)
  t186 = extract<47:40>(v6206)
  t187 = extract<39:32>(v6206)
  t188 = extract<31:24>(v6206)
  t189 = extract<23:16>(v6206)
  t190 = extract<15:8>(v6206)
  t191 = extract<63:56>(v6336)
  t192 = extract<55:48>(v6336)
  t193 = extract<47:40>(v6336)
  t194 = extract<39:32>(v6336)
  t195 = extract<31:24>(v6336)
  t196 = extract<23:16>(v6336)
  t197 = extract<15:8>(v6336)
  t198 = extract<63:56>(v6369)
  t199 = extract<55:48>(v6369)
  t200 = extract<47:40>(v6369)
  t201 = extract<39:32>(v6369)
  t202 = extract<31:24>(v6369)
  t203 = extract<23:16>(v6369)
  t204 = extract<15:8>(v6369)
  t205 = (extract<31:0>(v6390) * 0xb538d833)
  t206 = extract<63:56>(v6503)
  t207 = extract<55:48>(v6503)
  t208 = extract<47:40>(v6503)
  t209 = extract<39:32>(v6503)
  t210 = extract<31:24>(v6503)
  t211 = extract<23:16>(v6503)
  t212 = extract<15:8>(v6503)
  t213 = extract<63:56>(v6600)
  t214 = extract<55:48>(v6600)
  t215 = extract<47:40>(v6600)
  t216 = extract<39:32>(v6600)
  t217 = extract<31:24>(v6600)
  t218 = extract<23:16>(v6600)
  t219 = extract<15:8>(v6600)
  t220 = extract<7:0>(v6977)
  t221 = (0x2 * extract<7:0>(v6977))
  t222 = (0x3 * extract<7:0>(v6977))
  t223 = (0x4 * extract<7:0>(v6977))
  t224 = (0x5 * extract<7:0>(v6977))
  t225 = (0x6 * extract<7:0>(v6977))
  t226 = (0x7 * extract<7:0>(v6977))
  t227 = (0x8 * extract<7:0>(v6977))
  t228 = (0x9 * extract<7:0>(v6977))
  t229 = (0xa * extract<7:0>(v6977))
  t230 = (0xb * extract<7:0>(v6977))
  t231 = (0xc * extract<7:0>(v6977))
  t232 = (0xd * extract<7:0>(v6977))
  t233 = (0xe * extract<7:0>(v6977))
  t234 = (0xf * extract<7:0>(v6977))
  t235 = (0x10 * extract<7:0>(v6977))
  t236 = (0x11 * extract<7:0>(v6977))
  t237 = (0x12 * extract<7:0>(v6977))
  t238 = (0x13 * extract<7:0>(v6977))
  t239 = (0x14 * extract<7:0>(v6977))
  t240 = (0x15 * extract<7:0>(v6977))
  t241 = (0x16 * extract<7:0>(v6977))
  t242 = (0x17 * extract<7:0>(v6977))
  t243 = (0x18 * extract<7:0>(v6977))
  t244 = (0x19 * extract<7:0>(v6977))
  t245 = (0x1a * extract<7:0>(v6977))
  t246 = (0x1b * extract<7:0>(v6977))
  t247 = (0x1c * extract<7:0>(v6977))
  t248 = (0x1d * extract<7:0>(v6977))
  t249 = (0x1e * extract<7:0>(v6977))
  t250 = (0x1f * extract<7:0>(v6977))
  t251 = (0x20 * extract<7:0>(v6977))
  t252 = (0x21 * extract<7:0>(v6977))
  t253 = (0x22 * extract<7:0>(v6977))
  t254 = (0x23 * extract<7:0>(v6977))
  t255 = (0x24 * extract<7:0>(v6977))
  t256 = (0x25 * extract<7:0>(v6977))
  t257 = (0x26 * extract<7:0>(v6977))
  t258 = (0x27 * extract<7:0>(v6977))
  t259 = (0x28 * extract<7:0>(v6977))
  t260 = (0x29 * extract<7:0>(v6977))
  t261 = (0x2a * extract<7:0>(v6977))
  t262 = (0x2b * extract<7:0>(v6977))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18018b30b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812a1f1d: mov rbp, rsp
    rbp = v2770;

    // 0x1812a1f27: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1812a1f2f: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1812a1f48: mov rbx, rcx
    rbx = v2805;

    // 0x1812a1f52: mov rcx, rax
    rcx = v2792;

    // 0x1812a1fc0: imul rcx, rdx
    rcx = v2927;

    // 0x1812a1fd1: setb r9b
    r9 = t1;

    // 0x1812a1fe9: mov rax, r10
    rax = v2968;

    // 0x1812a1ff9: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x1812a2008: add rdi, rsi
    rdi = t2;

    // 0x1812a200b: add r10, rdi
    r10 = t3;

    // 0x1812a200e: sub r10, r8
    r10 = t4;

    // 0x1812a2011: sub r10, rcx
    r10 = t5;

    // 0x1812a201e: add r11, r10
    r11 = t6;

    // 0x1812a202f: add r8, r11
    r8 = v3044;

    // 0x1812a206d: add r10, r11
    r10 = v3113;

    // 0x1812a2070: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1812a2082: mov r14, rdx
    r14 = v3133;

    // 0x1812a2085: xor r14, rbx
    r14 = v3135;

    // 0x1812a208c: mov rcx, r14
    rcx = v3146;

    // 0x1812a2093: mov r11, r14
    r11 = v3146;

    // 0x1812a20ae: mov r12, rdx
    r12 = v3133;

    // 0x1812a20b1: xor r12, r15
    r12 = v3175;

    // 0x1812a20b8: mov rcx, r12
    rcx = v3197;

    // 0x1812a20bf: mov rax, r12
    rax = v3197;

    // 0x1812a20f1: mov r14, rdx
    r14 = v3133;

    // 0x1812a20f8: xor r14, r11
    r14 = v3264;

    // 0x1812a20ff: mov rcx, r14
    rcx = v3286;

    // 0x1812a2106: mov r15, r14
    r15 = v3286;

    // 0x1812a211a: mov r12, rax
    r12 = v3244;

    // 0x1812a214c: xor rdx, r11
    rdx = v3379;

    // 0x1812a2153: mov rcx, rdx
    rcx = v3388;

    // 0x1812a215a: mov r15, rdx
    r15 = v3388;

    // 0x1812a216b: mov r14, qword ptr [rbp - 0x10]
    r14 = v2970;

    // 0x1812a2196: or r9b, al
    r9 = t7;

    // 0x1812a21a0: or rcx, r11
    rcx = v3487;

    // 0x1812a21ad: imul r9, rcx
    r9 = v3501;

    // 0x1812a21be: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x1812a21c5: imul r11, qword ptr [rcx + 0xb8]
    r11 = v2054;

    // 0x1812a21d4: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x1812a21db: mov rax, qword ptr [rcx + 8]
    rax = v2059;

    // 0x1812a21e3: mov rax, qword ptr [rcx + 0x38]
    rax = v2050;

    // 0x1812a21eb: mov r9, qword ptr [rcx + 0x50]
    r9 = v2234;

    // 0x1812a21f6: mov r9, qword ptr [rcx + 0x78]
    r9 = v2048;

    // 0x1812a2201: mov r9, qword ptr [rcx + 0xf0]
    r9 = v2247;

    // 0x1812a220f: mov r9, qword ptr [rcx + 0x178]
    r9 = v2057;

    // 0x1812a2238: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2898;

    // 0x1812a223c: mov r8, rdx
    r8 = v3647;

    // 0x1812a224f: mov r15, qword ptr [rbp - 0x20]
    r15 = v2875;

    // 0x1812a2253: imul r9, r15
    r9 = v3661;

    // 0x1812a2257: mov r12, qword ptr [rbp - 0x98]
    r12 = v2805;

    // 0x1812a226e: mov rax, qword ptr [r8 + rcx]
    rax = v3125;

    // 0x1812a2286: mov rcx, rdx
    rcx = v3647;

    // 0x1812a2299: imul r8, r15
    r8 = v3729;

    // 0x1812a22b0: mov r9, rdx
    r9 = v3647;

    // 0x1812a22c3: mov r9, r8
    r9 = v3778;

    // 0x1812a22c6: imul r9, r15
    r9 = v3786;

    // 0x1812a22f9: mov r11, qword ptr [rbx + r11]
    r11 = v3125;

    // 0x1812a2311: add r11, rdi
    r11 = t8;

    // 0x1812a2314: sub r11, rcx
    r11 = t9;

    // 0x1812a2317: sub r11, r9
    r11 = t10;

    // 0x1812a2324: add rbx, r11
    rbx = t11;

    // 0x1812a2334: sub r8, rbx
    r8 = v3883;

    // 0x1812a2337: add rcx, rbx
    rcx = v3899;

    // 0x1812a233e: add rcx, r8
    rcx = v3919;

    // 0x1812a234b: mov rax, qword ptr [r8 + rcx]
    rax = v3125;

    // 0x1812a236d: add r9, rdi
    r9 = t12;

    // 0x1812a2370: sub r9, r8
    r9 = t13;

    // 0x1812a237d: add rcx, r9
    rcx = t14;

    // 0x1812a2380: imul rcx, r15
    rcx = v3990;

    // 0x1812a2384: add rcx, r8
    rcx = t15;

    // 0x1812a23a1: sub rdi, rcx
    rdi = t16;

    // 0x1812a23a4: add r8, rdi
    r8 = t17;

    // 0x1812a23cb: sub rdx, rcx
    rdx = t18;

    // 0x1812a23ce: sub rdx, r8
    rdx = v4084;

    // 0x1812a23db: add rdi, rdx
    rdi = t19;

    // 0x1812a23de: add rcx, r12
    rcx = t20;

    // 0x1812a23e1: add rcx, r8
    rcx = v4110;

    // 0x1812a23e8: add rcx, rdi
    rcx = v4118;

    // 0x1812a2400: add rcx, rsi
    rcx = v4068;

    // 0x1812a2403: imul rcx, r15
    rcx = v4153;

    // 0x1812a241a: sub r9, rsi
    r9 = v4181;

    // 0x1812a241d: add r11, rsi
    r11 = v4197;

    // 0x1812a2424: add r11, r9
    r11 = v4217;

    // 0x1812a2431: mov rax, qword ptr [rbp - 0x88]
    rax = v3695;

    // 0x1812a2438: mov r8, rax
    r8 = v4239;

    // 0x1812a2442: mov rcx, r8
    rcx = v4250;

    // 0x1812a2449: mov rdi, r8
    rdi = v4250;

    // 0x1812a245d: mov rbx, rax
    rbx = v4239;

    // 0x1812a2460: mov r14, rax
    r14 = v4239;

    // 0x1812a246a: mov rcx, rbx
    rcx = v4292;

    // 0x1812a2471: mov rax, rbx
    rax = v4292;

    // 0x1812a24a3: mov r8, r14
    r8 = v4283;

    // 0x1812a24ad: mov rcx, r8
    rcx = v4371;

    // 0x1812a24b4: mov r9, r8
    r9 = v4371;

    // 0x1812a24df: mov r9, r14
    r9 = v4283;

    // 0x1812a24e9: mov rcx, r9
    rcx = v4438;

    // 0x1812a24f0: mov rbx, r9
    rbx = v4438;

    // 0x1812a2523: mov r8, r14
    r8 = v4283;

    // 0x1812a252d: mov rcx, r8
    rcx = v4521;

    // 0x1812a2534: mov r9, r8
    r9 = v4521;

    // 0x1812a256b: mov r14, qword ptr [rbp - 0x40]
    r14 = v3133;

    // 0x1812a256f: mov rdx, r14
    rdx = v4600;

    // 0x1812a2572: xor rdx, rax
    rdx = v4598;

    // 0x1812a2579: mov rcx, rdx
    rcx = v4611;

    // 0x1812a2580: mov r8, rdx
    r8 = v4611;

    // 0x1812a2597: mov rbx, r14
    rbx = v4600;

    // 0x1812a259a: xor rbx, r9
    rbx = v4647;

    // 0x1812a25a1: mov rcx, rbx
    rcx = v4658;

    // 0x1812a25a8: mov rdx, rbx
    rdx = v4658;

    // 0x1812a25ca: mov r9, r14
    r9 = v4600;

    // 0x1812a25cd: mov rsi, r14
    rsi = v4600;

    // 0x1812a25d0: xor r9, rax
    r9 = v4709;

    // 0x1812a25d7: mov rcx, r9
    rcx = v4722;

    // 0x1812a25de: mov rbx, r9
    rbx = v4722;

    // 0x1812a2624: sub r14, rdi
    r14 = v4818;

    // 0x1812a262e: imul r14, r8
    r14 = v4828;

    // 0x1812a2642: mov r9, rsi
    r9 = v4713;

    // 0x1812a2645: xor r9, r8
    r9 = v4849;

    // 0x1812a264c: mov rcx, r9
    rcx = v4860;

    // 0x1812a2653: mov rbx, r9
    rbx = v4860;

    // 0x1812a268a: mov rbx, rcx
    rbx = v4935;

    // 0x1812a269b: mov r9, rsi
    r9 = v4713;

    // 0x1812a269e: xor r9, r8
    r9 = v4941;

    // 0x1812a26a5: mov rcx, r9
    rcx = v4952;

    // 0x1812a26ac: mov rsi, r9
    rsi = v4952;

    // 0x1812a26c6: mov rax, qword ptr [rbp - 0x48]
    rax = v3534;

    // 0x1812a26ca: add rax, rdi
    rax = v5017;

    // 0x1812a26d1: add rdi, r14
    rdi = v4836;

    // 0x1812a26e1: mov r8, r11
    r8 = v4933;

    // 0x1812a26e4: xor r8, rdx
    r8 = v5054;

    // 0x1812a26eb: mov rcx, r8
    rcx = v5065;

    // 0x1812a26f2: mov rax, r8
    rax = v5065;

    // 0x1812a271a: mov r8, r11
    r8 = v4933;

    // 0x1812a271d: mov rsi, r11
    rsi = v4933;

    // 0x1812a2720: xor rsi, rdx
    rsi = v5115;

    // 0x1812a2727: mov rcx, rsi
    rcx = v5128;

    // 0x1812a272e: mov r11, rsi
    r11 = v5128;

    // 0x1812a2759: mov rdx, r8
    rdx = v5117;

    // 0x1812a275c: xor rdx, rax
    rdx = v5184;

    // 0x1812a2763: mov rcx, rdx
    rcx = v5195;

    // 0x1812a276a: mov rsi, rdx
    rsi = v5195;

    // 0x1812a279c: add rdi, r9
    rdi = v5038;

    // 0x1812a27b7: mov rax, r15
    rax = v5177;

    // 0x1812a27cb: mov rdx, r8
    rdx = v5117;

    // 0x1812a27d2: xor rdx, rax
    rdx = v5321;

    // 0x1812a27d9: mov rcx, rdx
    rcx = v5343;

    // 0x1812a27e0: mov rsi, rdx
    rsi = v5343;

    // 0x1812a2809: mov rsi, rax
    rsi = v5413;

    // 0x1812a2816: xor r8, rax
    r8 = v5417;

    // 0x1812a281d: mov rcx, r8
    rcx = v5426;

    // 0x1812a2824: mov r10, r8
    r10 = v5426;

    // 0x1812a2842: mov rcx, r10
    rcx = v5486;

    // 0x1812a2848: sub rcx, rbx
    rcx = v5495;

    // 0x1812a286d: sub rdx, r13
    rdx = v5529;

    // 0x1812a287a: mov r11, qword ptr [rbp - 0x40]
    r11 = v3133;

    // 0x1812a287e: xor r11, rsi
    r11 = v5545;

    // 0x1812a2885: mov rcx, r11
    rcx = v5556;

    // 0x1812a288c: mov r8, r11
    r8 = v5556;

    // 0x1812a28a8: mov rcx, r8
    rcx = v5596;

    // 0x1812a28ae: sub rcx, rbx
    rcx = v5616;

    // 0x1812a28b1: sub rcx, rax
    rcx = v5624;

    // 0x1812a28b4: mov rax, qword ptr [rbp - 0x10]
    rax = v2970;

    // 0x1812a28c7: sub rcx, rdx
    rcx = v5632;

    // 0x1812a28db: add r14, r9
    r14 = v5684;

    // 0x1812a28de: add r14, r13
    r14 = v5692;

    // 0x1812a28e1: add r14, rdx
    r14 = v5700;

    // 0x1812a28f1: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3460;

    // 0x1812a28f9: add rdx, rax
    rdx = v5718;

    // 0x1812a28fc: mov r8, rdx
    r8 = v5732;

    // 0x1812a2909: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3941;

    // 0x1812a290d: mov rax, qword ptr [rbp - 0x30]
    rax = v3547;

    // 0x1812a2911: sub rax, rdi
    rax = t21;

    // 0x1812a2914: mov r13, qword ptr [rbp - 0x50]
    r13 = v4981;

    // 0x1812a2918: mov r15, r13
    r15 = v5772;

    // 0x1812a291b: or r15, qword ptr [rbp - 0x28]
    r15 = v4800;

    // 0x1812a291f: mov rdx, r15
    rdx = v5776;

    // 0x1812a2922: or rdx, qword ptr [rbp - 0x70]
    rdx = v5783;

    // 0x1812a292a: or r11, rcx
    r11 = v5726;

    // 0x1812a292d: mov rcx, rdx
    rcx = v5785;

    // 0x1812a2930: or rcx, r11
    rcx = v5810;

    // 0x1812a2933: or rcx, qword ptr [rbp - 0x60]
    rcx = v5812;

    // 0x1812a293b: imul rax, rcx
    rax = v5764;

    // 0x1812a293f: add rax, rdi
    rax = t22;

    // 0x1812a2942: mov rdx, rax
    rdx = v5841;

    // 0x1812a2945: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4140;

    // 0x1812a294c: mov r9, qword ptr [rbp - 0x38]
    r9 = v3560;

    // 0x1812a2950: sub r9, rdi
    r9 = v5853;

    // 0x1812a2965: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x1812a2973: mov r8, rcx
    r8 = v5883;

    // 0x1812a2976: setne dl
    rdx = t23;

    // 0x1812a2979: or dl, bl
    rdx = t23;

    // 0x1812a297b: and dl, al
    rdx = t23;

    // 0x1812a2980: or rax, r11
    rax = v5925;

    // 0x1812a298a: imul rax, r9
    rax = v5855;

    // 0x1812a298e: add rax, rdi
    rax = v5945;

    // 0x1812a2995: mov rax, qword ptr [rbp - 0x48]
    rax = v3534;

    // 0x1812a2999: sub rax, qword ptr [rbp - 0x58]
    rax = v5968;

    // 0x1812a29bb: imul r9, r15
    r9 = v6007;

    // 0x1812a29c9: imul r15, rax
    r15 = v6013;

    // 0x1812a29cd: mov r10, qword ptr [rbp - 0x60]
    r10 = v5457;

    // 0x1812a29d1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5785;

    // 0x1812a29d5: or rdx, r10
    rdx = v6021;

    // 0x1812a29ed: mov rax, qword ptr [rbp - 0x70]
    rax = v5293;

    // 0x1812a29f5: sub r15, r12
    r15 = v6015;

    // 0x1812a2a09: or r10, rax
    r10 = v6055;

    // 0x1812a2a11: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3586;

    // 0x1812a2a18: sub rcx, rdi
    rcx = v6099;

    // 0x1812a2a21: or rsi, r13
    rsi = v5772;

    // 0x1812a2a28: mov rax, qword ptr [rbp - 0x78]
    rax = v3941;

    // 0x1812a2a2c: sub rax, rdi
    rax = v6129;

    // 0x1812a2a2f: sub rax, rsi
    rax = v6131;

    // 0x1812a2a32: sub rcx, rsi
    rcx = v6101;

    // 0x1812a2a35: add rsi, rdi
    rsi = v5851;

    // 0x1812a2a3c: add rsi, rax
    rsi = v6163;

    // 0x1812a2a3f: sub rcx, rax
    rcx = v6147;

    // 0x1812a2a46: add rcx, rsi
    rcx = v6167;

    // 0x1812a2a4d: mov rax, qword ptr [rbp - 0xd8]
    rax = v3519;

    // 0x1812a2a5b: mov rax, qword ptr [rbp - 0x100]
    rax = v2792;

    // 0x1812a2a62: imul rdx, rax
    rdx = v6219;

    // 0x1812a2a66: mov r11, rdx
    r11 = v6221;

    // 0x1812a2aa9: add r11, r13
    r11 = v6233;

    // 0x1812a2aac: sub rax, r13
    rax = v6265;

    // 0x1812a2aaf: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3460;

    // 0x1812a2ab7: add rax, r11
    rax = v6277;

    // 0x1812a2ac1: mov rax, qword ptr [rbp - 0xe0]
    rax = v3599;

    // 0x1812a2ac8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3695;

    // 0x1812a2acf: sub rax, rcx
    rax = t24;

    // 0x1812a2ad2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5819;

    // 0x1812a2ad6: imul rax, rsi
    rax = v6322;

    // 0x1812a2ada: add rax, rcx
    rax = t25;

    // 0x1812a2ae4: mov rax, qword ptr [rbp - 0xf8]
    rax = v2981;

    // 0x1812a2aeb: sub rax, rdi
    rax = v6355;

    // 0x1812a2aee: imul rax, rsi
    rax = v6357;

    // 0x1812a2af2: add rax, rdi
    rax = v6365;

    // 0x1812a2afc: mov r11, r8
    r11 = v5907;

    // 0x1812a2aff: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3612;

    // 0x1812a2b06: imul ecx, r13d, 0xb538d833
    rcx = t26;

    // 0x1812a2b0d: mov r8, qword ptr [rbp - 0x58]
    r8 = v5117;

    // 0x1812a2b11: mov rsi, r8
    rsi = v6397;

    // 0x1812a2b14: sub rsi, rcx
    rsi = t27;

    // 0x1812a2b17: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4800;

    // 0x1812a2b1b: imul rdi, rsi
    rdi = v6401;

    // 0x1812a2b1f: mov rax, qword ptr [rbp - 0x40]
    rax = v3133;

    // 0x1812a2b23: sub rax, rcx
    rax = t27;

    // 0x1812a2b26: add rcx, rdi
    rcx = t28;

    // 0x1812a2b29: sub rax, rdi
    rax = t29;

    // 0x1812a2b2c: sub rsi, rdi
    rsi = t30;

    // 0x1812a2b2f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4981;

    // 0x1812a2b37: sub rsi, rdi
    rsi = v6441;

    // 0x1812a2b3e: add rcx, rdi
    rcx = v6425;

    // 0x1812a2b41: sub rax, rdi
    rax = v6433;

    // 0x1812a2b44: add rcx, rsi
    rcx = v6467;

    // 0x1812a2b47: sub rax, rsi
    rax = v6475;

    // 0x1812a2b52: add rax, rcx
    rax = v6483;

    // 0x1812a2b66: mov rsi, r13
    rsi = v6390;

    // 0x1812a2b69: imul rcx, r13
    rcx = t31;

    // 0x1812a2b6d: mov rax, qword ptr [rbp - 0xd0]
    rax = v3827;

    // 0x1812a2b74: sub rsi, rax
    rsi = t32;

    // 0x1812a2b77: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6023;

    // 0x1812a2b7b: imul rdi, rsi
    rdi = v6532;

    // 0x1812a2b7f: sub rcx, rax
    rcx = t33;

    // 0x1812a2b82: lea r10, [rdi + rax]
    r10 = t34;

    // 0x1812a2b86: sub rcx, rdi
    rcx = t35;

    // 0x1812a2b89: sub rsi, rdi
    rsi = t36;

    // 0x1812a2b8c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5649;

    // 0x1812a2b94: add r10, rcx
    r10 = v6554;

    // 0x1812a2b97: sub rsi, rcx
    rsi = v6564;

    // 0x1812a2b9a: mov rax, rdx
    rax = v6293;

    // 0x1812a2ba1: add rsi, r10
    rsi = v6578;

    // 0x1812a2bab: add r8, rbx
    r8 = v6041;

    // 0x1812a2bae: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5970;

    // 0x1812a2bb2: sub rdx, rbx
    rdx = v6627;

    // 0x1812a2bc6: add rcx, r8
    rcx = v6619;

    // 0x1812a2bd3: sub rsi, rcx
    rsi = v6659;

    // 0x1812a2bda: add rsi, rcx
    rsi = v6651;

    // 0x1812a2bf2: mov r8, qword ptr [rbp - 0x48]
    r8 = v3534;

    // 0x1812a2c1e: add r8, rsi
    r8 = v6731;

    // 0x1812a2c32: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3573;

    // 0x1812a2c47: sub r15, r14
    r15 = v6061;

    // 0x1812a2c5b: sub r15, rcx
    r15 = v6793;

    // 0x1812a2c72: add r9, r12
    r9 = v6837;

    // 0x1812a2c75: add r9, r14
    r9 = v6845;

    // 0x1812a2c78: add r9, rcx
    r9 = v6853;

    // 0x1812a2c7b: add r9, rsi
    r9 = v6861;

    // 0x1812a2c92: mov r12, r11
    r12 = v6388;

    // 0x1812a2c9c: pop rbp
    rbp = v2057;

    // 0x1803f3436: mov rsp, r12
    rsp = v6895;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5849;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5949;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6187;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v2049;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6206;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6336;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6369;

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
    rax = v6503;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6600;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803f3446: call qword ptr [rax + 0x10]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t37;
    *(uint8_t*)0x7fff001fee4e = t38;
    *(uint8_t*)0x7fff001fee4d = t39;
    *(uint8_t*)0x7fff001fee4c = t40;
    *(uint8_t*)0x7fff001fee4b = t41;
    *(uint8_t*)0x7fff001fee4a = t42;
    *(uint8_t*)0x7fff001fee49 = t43;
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
    *(uint8_t*)0x7fff001fee7f = t44;
    *(uint8_t*)0x7fff001fee7e = t45;
    *(uint8_t*)0x7fff001fee7d = t46;
    *(uint8_t*)0x7fff001fee7c = t47;
    *(uint8_t*)0x7fff001fee7b = t48;
    *(uint8_t*)0x7fff001fee7a = t49;
    *(uint8_t*)0x7fff001fee79 = t50;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t51;
    *(uint8_t*)0x7fff001fee26 = t52;
    *(uint8_t*)0x7fff001fee25 = t53;
    *(uint8_t*)0x7fff001fee24 = t54;
    *(uint8_t*)0x7fff001fee23 = t55;
    *(uint8_t*)0x7fff001fee22 = t56;
    *(uint8_t*)0x7fff001fee21 = t57;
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
    *(uint8_t*)0x7fff001feebf = t58;
    *(uint8_t*)0x7fff001feebe = t59;
    *(uint8_t*)0x7fff001feebd = t60;
    *(uint8_t*)0x7fff001feebc = t61;
    *(uint8_t*)0x7fff001feebb = t62;
    *(uint8_t*)0x7fff001feeba = t63;
    *(uint8_t*)0x7fff001feeb9 = t64;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t65;
    *(uint8_t*)0x7fff001feec6 = t66;
    *(uint8_t*)0x7fff001feec5 = t67;
    *(uint8_t*)0x7fff001feec4 = t68;
    *(uint8_t*)0x7fff001feec3 = t69;
    *(uint8_t*)0x7fff001feec2 = t70;
    *(uint8_t*)0x7fff001feec1 = t71;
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
    *(uint8_t*)0x7fff001feee7 = t72;
    *(uint8_t*)0x7fff001feee6 = t73;
    *(uint8_t*)0x7fff001feee5 = t74;
    *(uint8_t*)0x7fff001feee4 = t75;
    *(uint8_t*)0x7fff001feee3 = t76;
    *(uint8_t*)0x7fff001feee2 = t77;
    *(uint8_t*)0x7fff001feee1 = t78;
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
    *(uint8_t*)0x7fff001feeff = t79;
    *(uint8_t*)0x7fff001feefe = t80;
    *(uint8_t*)0x7fff001feefd = t81;
    *(uint8_t*)0x7fff001feefc = t82;
    *(uint8_t*)0x7fff001feefb = t83;
    *(uint8_t*)0x7fff001feefa = t84;
    *(uint8_t*)0x7fff001feef9 = t85;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t86;
    *(uint8_t*)0x7fff001fef0e = t87;
    *(uint8_t*)0x7fff001fef0d = t88;
    *(uint8_t*)0x7fff001fef0c = t89;
    *(uint8_t*)0x7fff001fef0b = t90;
    *(uint8_t*)0x7fff001fef0a = t91;
    *(uint8_t*)0x7fff001fef09 = t92;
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
    *(uint8_t*)0x7fff001fef37 = t93;
    *(uint8_t*)0x7fff001fef36 = t94;
    *(uint8_t*)0x7fff001fef35 = t95;
    *(uint8_t*)0x7fff001fef34 = t96;
    *(uint8_t*)0x7fff001fef33 = t97;
    *(uint8_t*)0x7fff001fef32 = t98;
    *(uint8_t*)0x7fff001fef31 = t99;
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
    *(uint8_t*)0x7fff001fef67 = t100;
    *(uint8_t*)0x7fff001fef66 = t101;
    *(uint8_t*)0x7fff001fef65 = t102;
    *(uint8_t*)0x7fff001fef64 = t103;
    *(uint8_t*)0x7fff001fef63 = t104;
    *(uint8_t*)0x7fff001fef62 = t105;
    *(uint8_t*)0x7fff001fef61 = t106;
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
    *(uint8_t*)0x7fff001fef7f = t107;
    *(uint8_t*)0x7fff001fef7e = t108;
    *(uint8_t*)0x7fff001fef7d = t109;
    *(uint8_t*)0x7fff001fef7c = t110;
    *(uint8_t*)0x7fff001fef7b = t111;
    *(uint8_t*)0x7fff001fef7a = t112;
    *(uint8_t*)0x7fff001fef79 = t113;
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
    *(uint8_t*)0x7fff001fefbf = t114;
    *(uint8_t*)0x7fff001fefbe = t115;
    *(uint8_t*)0x7fff001fefbd = t116;
    *(uint8_t*)0x7fff001fefbc = t117;
    *(uint8_t*)0x7fff001fefbb = t118;
    *(uint8_t*)0x7fff001fefba = t119;
    *(uint8_t*)0x7fff001fefb9 = t120;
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

    // 0x1803928b9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18018b31c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18018b32d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1812a1f1c: push rbp
    *(uint8_t*)0x7fff001fee37 = t114;
    *(uint8_t*)0x7fff001fee36 = t115;
    *(uint8_t*)0x7fff001fee35 = t116;
    *(uint8_t*)0x7fff001fee34 = t117;
    *(uint8_t*)0x7fff001fee33 = t118;
    *(uint8_t*)0x7fff001fee32 = t119;
    *(uint8_t*)0x7fff001fee31 = t120;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812a1f4b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x97;
    *(uint8_t*)0x7fff001fed9e = 0x9d;
    *(uint8_t*)0x7fff001fed9d = 0x49;
    *(uint8_t*)0x7fff001fed9c = 0x50;
    *(uint8_t*)0x7fff001fed9b = 0x7a;
    *(uint8_t*)0x7fff001fed9a = 0x96;
    *(uint8_t*)0x7fff001fed99 = 0x10;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x1812a1f55: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x1812a1f73: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5588fbfeaf46c9d3;

    // 0x1812a1f76: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1812a1f86: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5588fbfeaf46c9d4;

    // 0x1812a1f8c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2875;

    // 0x1812a1fac: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2898;

    // 0x1812a1fce: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xeb78a8f750be50e1;

    // 0x1812a1fe2: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xeb78a8f750be50e2;

    // 0x1812a2001: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t121;
    *(uint8_t*)0x7fff001fed3e = t122;
    *(uint8_t*)0x7fff001fed3d = t123;
    *(uint8_t*)0x7fff001fed3c = t124;
    *(uint8_t*)0x7fff001fed3b = t125;
    *(uint8_t*)0x7fff001fed3a = t126;
    *(uint8_t*)0x7fff001fed39 = t127;
    *(uint64_t*)0x7fff001fed38 = v2981;

    // 0x1812a2027: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2970;

    // 0x1812a20a7: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1812a20f4: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3133;

    // 0x1812a211d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3244;

    // 0x1812a2138: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = 0x64;

    // 0x1812a217f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa01cf53ea87dc81;

    // 0x1812a2192: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3460;

    // 0x1812a21cd: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t128;
    *(uint8_t*)0x7fff001fed5e = t129;
    *(uint8_t*)0x7fff001fed5d = t130;
    *(uint8_t*)0x7fff001fed5c = t131;
    *(uint8_t*)0x7fff001fed5b = t132;
    *(uint8_t*)0x7fff001fed5a = t133;
    *(uint8_t*)0x7fff001fed59 = t134;
    *(uint64_t*)0x7fff001fed58 = v3519;

    // 0x1812a21d7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x81;
    *(uint8_t*)0x7fff001fedee = 0x35;
    *(uint8_t*)0x7fff001feded = 0x18;
    *(uint8_t*)0x7fff001fedec = 0xf0;
    *(uint8_t*)0x7fff001fedeb = 0x4a;
    *(uint8_t*)0x7fff001fedea = 0xb7;
    *(uint8_t*)0x7fff001fede9 = 0xca;
    *(uint64_t*)0x7fff001fede8 = v3534;

    // 0x1812a21df: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t135;
    *(uint8_t*)0x7fff001fee06 = t136;
    *(uint8_t*)0x7fff001fee05 = t137;
    *(uint8_t*)0x7fff001fee04 = t138;
    *(uint8_t*)0x7fff001fee03 = t139;
    *(uint8_t*)0x7fff001fee02 = t140;
    *(uint8_t*)0x7fff001fee01 = t141;
    *(uint64_t*)0x7fff001fee00 = v3547;

    // 0x1812a21e7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t142;
    *(uint8_t*)0x7fff001fedfe = t143;
    *(uint8_t*)0x7fff001fedfd = t144;
    *(uint8_t*)0x7fff001fedfc = t145;
    *(uint8_t*)0x7fff001fedfb = t146;
    *(uint8_t*)0x7fff001fedfa = t147;
    *(uint8_t*)0x7fff001fedf9 = t148;
    *(uint64_t*)0x7fff001fedf8 = v3560;

    // 0x1812a21ef: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v3573;

    // 0x1812a21fa: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t149;
    *(uint8_t*)0x7fff001fed6e = t150;
    *(uint8_t*)0x7fff001fed6d = t151;
    *(uint8_t*)0x7fff001fed6c = t152;
    *(uint8_t*)0x7fff001fed6b = t153;
    *(uint8_t*)0x7fff001fed6a = t154;
    *(uint8_t*)0x7fff001fed69 = t155;
    *(uint64_t*)0x7fff001fed68 = v3586;

    // 0x1812a2208: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t156;
    *(uint8_t*)0x7fff001fed56 = t157;
    *(uint8_t*)0x7fff001fed55 = t158;
    *(uint8_t*)0x7fff001fed54 = t159;
    *(uint8_t*)0x7fff001fed53 = t160;
    *(uint8_t*)0x7fff001fed52 = t161;
    *(uint8_t*)0x7fff001fed51 = t162;
    *(uint64_t*)0x7fff001fed50 = v3599;

    // 0x1812a2216: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t163;
    *(uint8_t*)0x7fff001fed4e = t164;
    *(uint8_t*)0x7fff001fed4d = t165;
    *(uint8_t*)0x7fff001fed4c = t166;
    *(uint8_t*)0x7fff001fed4b = t167;
    *(uint8_t*)0x7fff001fed4a = t168;
    *(uint8_t*)0x7fff001fed49 = t169;
    *(uint64_t*)0x7fff001fed48 = v3612;

    // 0x1812a2227: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x7fff001fed2f = 0x91;
    *(uint8_t*)0x7fff001fed2e = 0x6c;
    *(uint8_t*)0x7fff001fed2d = 0x68;
    *(uint8_t*)0x7fff001fed2c = 0x6d;
    *(uint8_t*)0x7fff001fed2b = 0x37;
    *(uint8_t*)0x7fff001fed2a = 0x6b;
    *(uint8_t*)0x7fff001fed29 = 0xef;
    *(uint64_t*)0x7fff001fed28 = v3125;

    // 0x1812a2272: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x91;
    *(uint8_t*)0x7fff001fedae = 0x6c;
    *(uint8_t*)0x7fff001fedad = 0x68;
    *(uint8_t*)0x7fff001fedac = 0x6d;
    *(uint8_t*)0x7fff001fedab = 0x37;
    *(uint8_t*)0x7fff001fedaa = 0x6b;
    *(uint8_t*)0x7fff001feda9 = 0xef;
    *(uint64_t*)0x7fff001feda8 = v3695;

    // 0x1812a22d4: cmp r13, r10
    *(bytes<0>*)<sym> = 0xfb895a4be19d76ed;

    // 0x1812a22d7: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1812a22e8: cmp r13, rbx
    *(bytes<0>*)<sym> = 0xfb895a4be19d76ee;

    // 0x1812a22fd: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x91;
    *(uint8_t*)0x7fff001fed66 = 0x6c;
    *(uint8_t*)0x7fff001fed65 = 0x68;
    *(uint8_t*)0x7fff001fed64 = 0x6d;
    *(uint8_t*)0x7fff001fed63 = 0x37;
    *(uint8_t*)0x7fff001fed62 = 0x6b;
    *(uint8_t*)0x7fff001fed61 = 0xef;
    *(uint64_t*)0x7fff001fed60 = v3827;

    // 0x1812a234f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x91;
    *(uint8_t*)0x7fff001fedbe = 0x6c;
    *(uint8_t*)0x7fff001fedbd = 0x68;
    *(uint8_t*)0x7fff001fedbc = 0x6d;
    *(uint8_t*)0x7fff001fedbb = 0x37;
    *(uint8_t*)0x7fff001fedba = 0x6b;
    *(uint8_t*)0x7fff001fedb9 = 0xef;
    *(uint64_t*)0x7fff001fedb8 = v3941;

    // 0x1812a23f9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4140;

    // 0x1812a2554: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc1824d030323c52f;

    // 0x1812a260c: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0xb7;
    *(uint8_t*)0x7fff001fedce = 0xae;
    *(uint8_t*)0x7fff001fedcd = 0xad;
    *(uint8_t*)0x7fff001fedcc = 0xb4;
    *(uint8_t*)0x7fff001fedcb = 0x2d;
    *(uint8_t*)0x7fff001fedca = 0x9b;
    *(uint8_t*)0x7fff001fedc9 = 0xea;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1812a2616: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4800;

    // 0x1812a2676: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x11a2be0df20e086b;

    // 0x1812a26b8: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4981;

    // 0x1812a26cd: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x81;
    *(uint8_t*)0x7fff001fee16 = 0x35;
    *(uint8_t*)0x7fff001fee15 = 0x18;
    *(uint8_t*)0x7fff001fee14 = 0xf0;
    *(uint8_t*)0x7fff001fee13 = 0x4a;
    *(uint8_t*)0x7fff001fee12 = 0xb7;
    *(uint8_t*)0x7fff001fee11 = 0xca;
    *(uint64_t*)0x7fff001fee10 = v5019;

    // 0x1812a278b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x33;
    *(uint8_t*)0x7fff001fed8e = 0xd6;
    *(uint8_t*)0x7fff001fed8d = 0xe2;
    *(uint8_t*)0x7fff001fed8c = 0x2c;
    *(uint8_t*)0x7fff001fed8b = 0x8;
    *(uint8_t*)0x7fff001fed8a = 0x15;
    *(uint8_t*)0x7fff001fed89 = 0x10;
    *(uint64_t*)0x7fff001fed88 = v5244;

    // 0x1812a27af: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5293;

    // 0x1812a27ce: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5117;

    // 0x1812a2834: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5457;

    // 0x1812a28a1: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xd6;
    *(uint8_t*)0x7fff001fed7e = 0x2f;
    *(uint8_t*)0x7fff001fed7d = 0xe4;
    *(uint8_t*)0x7fff001fed7c = 0x73;
    *(uint8_t*)0x7fff001fed7b = 0x2e;
    *(uint8_t*)0x7fff001fed7a = 0xa5;
    *(uint8_t*)0x7fff001fed79 = 0x96;
    *(uint64_t*)0x7fff001fed78 = v5596;

    // 0x1812a28c3: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5649;

    // 0x1812a28ff: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xc8;
    *(uint8_t*)0x7fff001fed86 = 0x93;
    *(uint8_t*)0x7fff001fed85 = 0xfb;
    *(uint8_t*)0x7fff001fed84 = 0xe2;
    *(uint8_t*)0x7fff001fed83 = 0xc8;
    *(uint8_t*)0x7fff001fed82 = 0x7b;
    *(uint8_t*)0x7fff001fed81 = 0x6b;
    *(uint64_t*)0x7fff001fed80 = v5732;

    // 0x1812a2926: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5785;

    // 0x1812a2937: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5819;

    // 0x1812a296c: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = 0xc8;
    *(uint8_t*)0x7fff001fee46 = 0x93;
    *(uint8_t*)0x7fff001fee45 = 0xfb;
    *(uint8_t*)0x7fff001fee44 = 0xe2;
    *(uint8_t*)0x7fff001fee43 = 0xc8;
    *(uint8_t*)0x7fff001fee42 = 0x7b;
    *(uint8_t*)0x7fff001fee41 = 0x6b;
    *(uint64_t*)0x7fff001fee40 = v5740;

    // 0x1812a296f: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t170;
    *(uint8_t*)0x7fff001fee4e = t171;
    *(uint8_t*)0x7fff001fee4d = t172;
    *(uint8_t*)0x7fff001fee4c = t173;
    *(uint8_t*)0x7fff001fee4b = t174;
    *(uint8_t*)0x7fff001fee4a = t175;
    *(uint8_t*)0x7fff001fee49 = t176;
    *(uint64_t*)0x7fff001fee48 = v5849;

    // 0x1812a2983: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5803;

    // 0x1812a2991: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t177;
    *(uint8_t*)0x7fff001fee7e = t178;
    *(uint8_t*)0x7fff001fee7d = t179;
    *(uint8_t*)0x7fff001fee7c = t180;
    *(uint8_t*)0x7fff001fee7b = t181;
    *(uint8_t*)0x7fff001fee7a = t182;
    *(uint8_t*)0x7fff001fee79 = t183;
    *(uint64_t*)0x7fff001fee78 = v5949;

    // 0x1812a299d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x81;
    *(uint8_t*)0x7fff001fedfe = 0x35;
    *(uint8_t*)0x7fff001fedfd = 0x18;
    *(uint8_t*)0x7fff001fedfc = 0xf0;
    *(uint8_t*)0x7fff001fedfb = 0x4a;
    *(uint8_t*)0x7fff001fedfa = 0xb7;
    *(uint8_t*)0x7fff001fedf9 = 0xca;
    *(uint64_t*)0x7fff001fedf8 = v5970;

    // 0x1812a29d8: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6023;

    // 0x1812a2a49: mov qword ptr [r8 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6187;

    // 0x1812a2a54: mov qword ptr [r8 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t184;
    *(uint8_t*)0x7fff001feefe = t185;
    *(uint8_t*)0x7fff001feefd = t186;
    *(uint8_t*)0x7fff001feefc = t187;
    *(uint8_t*)0x7fff001feefb = t188;
    *(uint8_t*)0x7fff001feefa = t189;
    *(uint8_t*)0x7fff001feef9 = t190;
    *(uint64_t*)0x7fff001feef8 = v6206;

    // 0x1812a2aba: mov qword ptr [r8 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6299;

    // 0x1812a2add: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t191;
    *(uint8_t*)0x7fff001fef36 = t192;
    *(uint8_t*)0x7fff001fef35 = t193;
    *(uint8_t*)0x7fff001fef34 = t194;
    *(uint8_t*)0x7fff001fef33 = t195;
    *(uint8_t*)0x7fff001fef32 = t196;
    *(uint8_t*)0x7fff001fef31 = t197;
    *(uint64_t*)0x7fff001fef30 = v6336;

    // 0x1812a2af5: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t198;
    *(uint8_t*)0x7fff001fef66 = t199;
    *(uint8_t*)0x7fff001fef65 = t200;
    *(uint8_t*)0x7fff001fef64 = t201;
    *(uint8_t*)0x7fff001fef63 = t202;
    *(uint8_t*)0x7fff001fef62 = t203;
    *(uint8_t*)0x7fff001fef61 = t204;
    *(uint64_t*)0x7fff001fef60 = v6369;

    // 0x1812a2b06: imul ecx, r13d, 0xb538d833
    *(bytes<0>*)<sym> = t205;

    // 0x1812a2b55: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t206;
    *(uint8_t*)0x7fff001fefb6 = t207;
    *(uint8_t*)0x7fff001fefb5 = t208;
    *(uint8_t*)0x7fff001fefb4 = t209;
    *(uint8_t*)0x7fff001fefb3 = t210;
    *(uint8_t*)0x7fff001fefb2 = t211;
    *(uint8_t*)0x7fff001fefb1 = t212;
    *(uint64_t*)0x7fff001fefb0 = v6503;

    // 0x1812a2ba4: mov qword ptr [r11 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t213;
    *(uint8_t*)0x7fff001fefbe = t214;
    *(uint8_t*)0x7fff001fefbd = t215;
    *(uint8_t*)0x7fff001fefbc = t216;
    *(uint8_t*)0x7fff001fefbb = t217;
    *(uint8_t*)0x7fff001fefba = t218;
    *(uint8_t*)0x7fff001fefb9 = t219;
    *(uint64_t*)0x7fff001fefb8 = v6600;

    // 0x1812a2bdd: mov qword ptr [r11 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v6673;

    // 0x1812a2c21: mov qword ptr [r11 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = 0x92;
    *(uint8_t*)0x7fff001fefe6 = 0xac;
    *(uint8_t*)0x7fff001fefe5 = 0x78;
    *(uint8_t*)0x7fff001fefe4 = 0x84;
    *(uint8_t*)0x7fff001fefe3 = 0xd7;
    *(uint8_t*)0x7fff001fefe2 = 0x8b;
    *(uint8_t*)0x7fff001fefe1 = 0xf0;
    *(uint64_t*)0x7fff001fefe0 = v6743;

    // 0x1812a2c40: mov qword ptr [r11 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3f;
    *(uint8_t*)0x7fff001fefe9 = 0x2e;
    *(uint64_t*)0x7fff001fefe8 = v6774;

    // 0x1803f3439: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x34;
    *(uint64_t*)0x7fff001fee38 = 0x1803f343e;

    // 0x1803f3446: call qword ptr [rax + 0x10]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x34;
    *(uint64_t*)0x7fff001feff8 = 0x1803f3449;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t220;
    *(uint8_t*)0x0 = t220;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t221;
    *(uint8_t*)0x0 = t221;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t222;
    *(uint8_t*)0x0 = t222;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t223;
    *(uint8_t*)0x0 = t223;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t224;
    *(uint8_t*)0x0 = t224;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t225;
    *(uint8_t*)0x0 = t225;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t226;
    *(uint8_t*)0x0 = t226;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t227;
    *(uint8_t*)0x0 = t227;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t228;
    *(uint8_t*)0x0 = t228;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t229;
    *(uint8_t*)0x0 = t229;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t230;
    *(uint8_t*)0x0 = t230;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t231;
    *(uint8_t*)0x0 = t231;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t232;
    *(uint8_t*)0x0 = t232;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t233;
    *(uint8_t*)0x0 = t233;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t234;
    *(uint8_t*)0x0 = t234;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t235;
    *(uint8_t*)0x0 = t235;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t236;
    *(uint8_t*)0x0 = t236;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t237;
    *(uint8_t*)0x0 = t237;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t238;
    *(uint8_t*)0x0 = t238;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t239;
    *(uint8_t*)0x0 = t239;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t240;
    *(uint8_t*)0x0 = t240;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t241;
    *(uint8_t*)0x0 = t241;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t242;
    *(uint8_t*)0x0 = t242;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t243;
    *(uint8_t*)0x0 = t243;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t244;
    *(uint8_t*)0x0 = t244;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t245;
    *(uint8_t*)0x0 = t245;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t246;
    *(uint8_t*)0x0 = t246;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t247;
    *(uint8_t*)0x0 = t247;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t248;
    *(uint8_t*)0x0 = t248;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t249;
    *(uint8_t*)0x0 = t249;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t250;
    *(uint8_t*)0x0 = t250;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t251;
    *(uint8_t*)0x0 = t251;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t252;
    *(uint8_t*)0x0 = t252;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t253;
    *(uint8_t*)0x0 = t253;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t254;
    *(uint8_t*)0x0 = t254;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t255;
    *(uint8_t*)0x0 = t255;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t256;
    *(uint8_t*)0x0 = t256;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t257;
    *(uint8_t*)0x0 = t257;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t258;
    *(uint8_t*)0x0 = t258;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t259;
    *(uint8_t*)0x0 = t259;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t260;
    *(uint8_t*)0x0 = t260;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t261;
    *(uint8_t*)0x0 = t261;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t262;
    *(uint8_t*)0x0 = t262;
```
