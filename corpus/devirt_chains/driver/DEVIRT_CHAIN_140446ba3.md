# Devirtualized pseudocode — chain driver_140446ba3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140446ba3` |
| seed | `0x95e9fbeebb369df2` |
| insns_emulated | `1084` |
| expected_insns | `5197` |
| halt_reason | `cpu_fault=3 (disasm='rdmsr' va=0x1403a386e)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403a386e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 951 |
| raw mem_writes | 1299 |
| stmts after lifting | 2250 |
| constant-only writes before fold | 1545 |
| constant-only writes after fold  | 1545 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 817 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x25e2eb728d6a7518
   rcx = 0xc0010200
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x21d351b2dc201ba7
   rsp = 0x7fff001fee38
   rip = 0x1403a386e
```

## CSE common sub-expressions

```
    t1 = (v2844 * v2794)
    t2 = (v2846 - v2870)
    t3 = (v2882 + v2872)
    t4 = (v3067 - v2794)
    t5 = concat(extract<63:8>(v2403), 0x1)
    t6 = concat(extract<63:8>(v2054), 0x1)
    t7 = zext<?>(v3267)
    t8 = concat(extract<63:8>(v3268), 0x1)
    t9 = (v2794 - v2902)
   t10 = (v3339 + v3335)
   t11 = (v4264 + v4245)
   t12 = (v6454 ^ v4491)
   t13 = (v6462 + v4245)
   t14 = (v6638 - v6640)
   t15 = concat(extract<63:8>(v6717), 0x1)
   t16 = (v6766 + v6640)
   t17 = (v6789 - v6791)
   t18 = (v6801 + v6791)
   t19 = -(v6868)
   t20 = (v6898 - v6894)
   t21 = (v6894 + v6868)
   t22 = (v6977 - v6979)
   t23 = (v6989 + v6979)
   t24 = (v6674 - v6868)
   t25 = (v7197 * v2794)
   t26 = (v7203 + v2846)
   t27 = (v7226 - v7228)
   t28 = (v7238 + v7228)
   t29 = (v7261 - v7263)
   t30 = (v7273 + v7263)
   t31 = (v7298 * v7300)
   t32 = (v7312 * v7306)
   t33 = (v7314 + v7302)
   t34 = (v7300 * v7310)
   t35 = (v7336 + v7330)
   t36 = (v7306 * v7296)
   t37 = (v7355 + v7343)
   t38 = (v7357 + v7351)
   t39 = extract<63:56>(v2048)
   t40 = extract<55:48>(v2048)
   t41 = extract<47:40>(v2048)
   t42 = extract<39:32>(v2048)
   t43 = extract<31:24>(v2048)
   t44 = extract<23:16>(v2048)
   t45 = extract<15:8>(v2048)
   t46 = extract<63:56>(v2050)
   t47 = extract<55:48>(v2050)
   t48 = extract<47:40>(v2050)
   t49 = extract<39:32>(v2050)
   t50 = extract<31:24>(v2050)
   t51 = extract<23:16>(v2050)
   t52 = extract<15:8>(v2050)
   t53 = extract<63:56>(v2054)
   t54 = extract<55:48>(v2054)
   t55 = extract<47:40>(v2054)
   t56 = extract<39:32>(v2054)
   t57 = extract<31:24>(v2054)
   t58 = extract<23:16>(v2054)
   t59 = extract<15:8>(v2054)
   t60 = extract<63:56>(v2058)
   t61 = extract<55:48>(v2058)
   t62 = extract<47:40>(v2058)
   t63 = extract<39:32>(v2058)
   t64 = extract<31:24>(v2058)
   t65 = extract<23:16>(v2058)
   t66 = extract<15:8>(v2058)
   t67 = extract<63:56>(v2056)
   t68 = extract<55:48>(v2056)
   t69 = extract<47:40>(v2056)
   t70 = extract<39:32>(v2056)
   t71 = extract<31:24>(v2056)
   t72 = extract<23:16>(v2056)
   t73 = extract<15:8>(v2056)
   t74 = extract<63:56>(v2051)
   t75 = extract<55:48>(v2051)
   t76 = extract<47:40>(v2051)
   t77 = extract<39:32>(v2051)
   t78 = extract<31:24>(v2051)
   t79 = extract<23:16>(v2051)
   t80 = extract<15:8>(v2051)
   t81 = extract<63:56>(v2053)
   t82 = extract<55:48>(v2053)
   t83 = extract<47:40>(v2053)
   t84 = extract<39:32>(v2053)
   t85 = extract<31:24>(v2053)
   t86 = extract<23:16>(v2053)
   t87 = extract<15:8>(v2053)
   t88 = extract<63:56>(v2055)
   t89 = extract<55:48>(v2055)
   t90 = extract<47:40>(v2055)
   t91 = extract<39:32>(v2055)
   t92 = extract<31:24>(v2055)
   t93 = extract<23:16>(v2055)
   t94 = extract<15:8>(v2055)
   t95 = extract<63:56>(v2057)
   t96 = extract<55:48>(v2057)
   t97 = extract<47:40>(v2057)
   t98 = extract<39:32>(v2057)
   t99 = extract<31:24>(v2057)
  t100 = extract<23:16>(v2057)
  t101 = extract<15:8>(v2057)
  t102 = extract<63:56>(v2403)
  t103 = extract<55:48>(v2403)
  t104 = extract<47:40>(v2403)
  t105 = extract<39:32>(v2403)
  t106 = extract<31:24>(v2403)
  t107 = extract<23:16>(v2403)
  t108 = extract<15:8>(v2403)
  t109 = extract<63:56>(v2059)
  t110 = extract<55:48>(v2059)
  t111 = extract<47:40>(v2059)
  t112 = extract<39:32>(v2059)
  t113 = extract<31:24>(v2059)
  t114 = extract<23:16>(v2059)
  t115 = extract<15:8>(v2059)
  t116 = extract<63:56>(v2049)
  t117 = extract<55:48>(v2049)
  t118 = extract<47:40>(v2049)
  t119 = extract<39:32>(v2049)
  t120 = extract<31:24>(v2049)
  t121 = extract<23:16>(v2049)
  t122 = extract<15:8>(v2049)
  t123 = extract<63:56>(v2846)
  t124 = extract<55:48>(v2846)
  t125 = extract<47:40>(v2846)
  t126 = extract<39:32>(v2846)
  t127 = extract<31:24>(v2846)
  t128 = extract<23:16>(v2846)
  t129 = extract<15:8>(v2846)
  t130 = extract<63:56>(v2794)
  t131 = extract<55:48>(v2794)
  t132 = extract<47:40>(v2794)
  t133 = extract<39:32>(v2794)
  t134 = extract<31:24>(v2794)
  t135 = extract<23:16>(v2794)
  t136 = extract<15:8>(v2794)
  t137 = extract<31:0>(v3210)
  t138 = extract<63:56>(v4266)
  t139 = extract<55:48>(v4266)
  t140 = extract<47:40>(v4266)
  t141 = extract<39:32>(v4266)
  t142 = extract<31:24>(v4266)
  t143 = extract<23:16>(v4266)
  t144 = extract<15:8>(v4266)
  t145 = extract<63:56>(v4398)
  t146 = extract<55:48>(v4398)
  t147 = extract<47:40>(v4398)
  t148 = extract<39:32>(v4398)
  t149 = extract<31:24>(v4398)
  t150 = extract<23:16>(v4398)
  t151 = extract<15:8>(v4398)
  t152 = extract<63:56>(v4426)
  t153 = extract<55:48>(v4426)
  t154 = extract<47:40>(v4426)
  t155 = extract<39:32>(v4426)
  t156 = extract<31:24>(v4426)
  t157 = extract<23:16>(v4426)
  t158 = extract<15:8>(v4426)
  t159 = extract<63:56>(v4439)
  t160 = extract<55:48>(v4439)
  t161 = extract<47:40>(v4439)
  t162 = extract<39:32>(v4439)
  t163 = extract<31:24>(v4439)
  t164 = extract<23:16>(v4439)
  t165 = extract<15:8>(v4439)
  t166 = extract<63:56>(v4452)
  t167 = extract<55:48>(v4452)
  t168 = extract<47:40>(v4452)
  t169 = extract<39:32>(v4452)
  t170 = extract<31:24>(v4452)
  t171 = extract<23:16>(v4452)
  t172 = extract<15:8>(v4452)
  t173 = extract<63:56>(v4465)
  t174 = extract<55:48>(v4465)
  t175 = extract<47:40>(v4465)
  t176 = extract<39:32>(v4465)
  t177 = extract<31:24>(v4465)
  t178 = extract<23:16>(v4465)
  t179 = extract<15:8>(v4465)
  t180 = extract<63:56>(v4478)
  t181 = extract<55:48>(v4478)
  t182 = extract<47:40>(v4478)
  t183 = extract<39:32>(v4478)
  t184 = extract<31:24>(v4478)
  t185 = extract<23:16>(v4478)
  t186 = extract<15:8>(v4478)
  t187 = extract<63:56>(v4491)
  t188 = extract<55:48>(v4491)
  t189 = extract<47:40>(v4491)
  t190 = extract<39:32>(v4491)
  t191 = extract<31:24>(v4491)
  t192 = extract<23:16>(v4491)
  t193 = extract<15:8>(v4491)
  t194 = extract<63:56>(v4504)
  t195 = extract<55:48>(v4504)
  t196 = extract<47:40>(v4504)
  t197 = extract<39:32>(v4504)
  t198 = extract<31:24>(v4504)
  t199 = extract<23:16>(v4504)
  t200 = extract<15:8>(v4504)
  t201 = extract<63:56>(v6717)
  t202 = extract<55:48>(v6717)
  t203 = extract<47:40>(v6717)
  t204 = extract<39:32>(v6717)
  t205 = extract<31:24>(v6717)
  t206 = extract<23:16>(v6717)
  t207 = extract<15:8>(v6717)
  t208 = extract<63:56>(v6770)
  t209 = extract<55:48>(v6770)
  t210 = extract<47:40>(v6770)
  t211 = extract<39:32>(v6770)
  t212 = extract<31:24>(v6770)
  t213 = extract<23:16>(v6770)
  t214 = extract<15:8>(v6770)
  t215 = extract<63:56>(v6805)
  t216 = extract<55:48>(v6805)
  t217 = extract<47:40>(v6805)
  t218 = extract<39:32>(v6805)
  t219 = extract<31:24>(v6805)
  t220 = extract<23:16>(v6805)
  t221 = extract<15:8>(v6805)
  t222 = extract<63:56>(v6958)
  t223 = extract<55:48>(v6958)
  t224 = extract<47:40>(v6958)
  t225 = extract<39:32>(v6958)
  t226 = extract<31:24>(v6958)
  t227 = extract<23:16>(v6958)
  t228 = extract<15:8>(v6958)
  t229 = extract<63:56>(v6993)
  t230 = extract<55:48>(v6993)
  t231 = extract<47:40>(v6993)
  t232 = extract<39:32>(v6993)
  t233 = extract<31:24>(v6993)
  t234 = extract<23:16>(v6993)
  t235 = extract<15:8>(v6993)
  t236 = extract<63:56>(v7176)
  t237 = extract<55:48>(v7176)
  t238 = extract<47:40>(v7176)
  t239 = extract<39:32>(v7176)
  t240 = extract<31:24>(v7176)
  t241 = extract<23:16>(v7176)
  t242 = extract<15:8>(v7176)
  t243 = extract<63:56>(v7207)
  t244 = extract<55:48>(v7207)
  t245 = extract<47:40>(v7207)
  t246 = extract<39:32>(v7207)
  t247 = extract<31:24>(v7207)
  t248 = extract<23:16>(v7207)
  t249 = extract<15:8>(v7207)
  t250 = extract<63:56>(v7242)
  t251 = extract<55:48>(v7242)
  t252 = extract<47:40>(v7242)
  t253 = extract<39:32>(v7242)
  t254 = extract<31:24>(v7242)
  t255 = extract<23:16>(v7242)
  t256 = extract<15:8>(v7242)
  t257 = extract<63:56>(v7277)
  t258 = extract<55:48>(v7277)
  t259 = extract<47:40>(v7277)
  t260 = extract<39:32>(v7277)
  t261 = extract<31:24>(v7277)
  t262 = extract<23:16>(v7277)
  t263 = extract<15:8>(v7277)
  t264 = extract<63:56>(v7377)
  t265 = extract<55:48>(v7377)
  t266 = extract<47:40>(v7377)
  t267 = extract<39:32>(v7377)
  t268 = extract<31:24>(v7377)
  t269 = extract<23:16>(v7377)
  t270 = extract<15:8>(v7377)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423c3ca8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a89106: mov rbp, rsp
    rbp = v2770;

    // 0x140a89110: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140a89118: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x140a89120: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140a8914b: mov rsi, rcx
    rsi = v2829;

    // 0x140a8915f: imul rcx, r13
    rcx = t1;

    // 0x140a8917e: sub rcx, r9
    rcx = t2;

    // 0x140a8918e: add r8, rcx
    r8 = t3;

    // 0x140a89195: add r8, r9
    r8 = v2870;

    // 0x140a891c0: mov r9, rcx
    r9 = v2957;

    // 0x140a891cd: mov rsi, r11
    rsi = v2792;

    // 0x140a891d0: mov rdx, r11
    rdx = v2792;

    // 0x140a891d3: xor rdx, rax
    rdx = v2961;

    // 0x140a891da: mov rcx, rdx
    rcx = v2974;

    // 0x140a891e1: mov r11, rdx
    r11 = v2974;

    // 0x140a891fc: mov rdx, rsi
    rdx = v2963;

    // 0x140a891ff: mov r15, rsi
    r15 = v2963;

    // 0x140a89202: xor rdx, rax
    rdx = v3014;

    // 0x140a89209: mov rcx, rdx
    rcx = v3027;

    // 0x140a89210: mov rsi, rdx
    rsi = v3027;

    // 0x140a89228: sub rax, r13
    rax = t4;

    // 0x140a89246: sete bl
    rbx = t5;

    // 0x140a89256: mov rsi, r15
    rsi = v3018;

    // 0x140a89259: xor rsi, rdx
    rsi = v3121;

    // 0x140a89260: mov rcx, rsi
    rcx = v3132;

    // 0x140a89267: mov rdi, rsi
    rdi = v3132;

    // 0x140a89290: sete r14b
    r14 = t6;

    // 0x140a892a2: mov rsi, r15
    rsi = v3018;

    // 0x140a892a5: xor rsi, rdx
    rsi = v3216;

    // 0x140a892ac: mov rcx, rsi
    rcx = v3227;

    // 0x140a892b3: mov rdi, rsi
    rdi = v3227;

    // 0x140a892ba: shr rdi, cl
    rdi = v3242;

    // 0x140a892c4: mov ecx, r14d
    rcx = t7;

    // 0x140a892c7: and cl, bl
    rcx = t8;

    // 0x140a892f4: imul rax, rcx
    rax = v3069;

    // 0x140a892f8: sub r13, r8
    r13 = t9;

    // 0x140a892fb: add r13, rax
    r13 = t10;

    // 0x140a892fe: mov rdx, r9
    rdx = v2959;

    // 0x140a89319: mov r14, r10
    r14 = v2796;

    // 0x140a89330: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140a89345: sub rcx, r13
    rcx = v3423;

    // 0x140a89390: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140a893a5: sub rcx, r9
    rcx = v3519;

    // 0x140a893b5: add r9, rax
    r9 = v3451;

    // 0x140a893c5: mov rdx, rax
    rdx = v3555;

    // 0x140a893d2: mov rbx, r15
    rbx = v3018;

    // 0x140a893d5: xor rbx, rax
    rbx = v3565;

    // 0x140a893dc: mov rcx, rbx
    rcx = v3576;

    // 0x140a893e3: mov r9, rbx
    r9 = v3576;

    // 0x140a893f1: add rdx, r10
    rdx = v3563;

    // 0x140a89409: mov rbx, r15
    rbx = v3018;

    // 0x140a8940c: xor rbx, r10
    rbx = v3639;

    // 0x140a89413: mov rcx, rbx
    rcx = v3650;

    // 0x140a8941a: mov rax, rbx
    rax = v3650;

    // 0x140a89438: mov rbx, r15
    rbx = v3018;

    // 0x140a8943b: mov rdx, r15
    rdx = v3018;

    // 0x140a89442: xor rbx, r10
    rbx = v3697;

    // 0x140a89449: mov rcx, rbx
    rcx = v3721;

    // 0x140a89450: mov r15, rbx
    r15 = v3721;

    // 0x140a8948f: mov r10, rdx
    r10 = v3701;

    // 0x140a89492: xor r10, r9
    r10 = v3804;

    // 0x140a89499: mov rcx, r10
    rcx = v3815;

    // 0x140a894a0: mov rbx, r10
    rbx = v3815;

    // 0x140a894e0: mov r9, rsi
    r9 = v3902;

    // 0x140a894ea: mov rcx, r9
    rcx = v3915;

    // 0x140a894f1: mov rbx, r9
    rbx = v3915;

    // 0x140a89505: mov rax, rsi
    rax = v3902;

    // 0x140a8950f: mov rcx, rax
    rcx = v3955;

    // 0x140a89516: mov r15, rax
    r15 = v3955;

    // 0x140a89531: mov rdx, r15
    rdx = v4002;

    // 0x140a8954b: mov r9, rsi
    r9 = v3902;

    // 0x140a89559: mov rcx, r9
    rcx = v4046;

    // 0x140a89560: mov r15, r9
    r15 = v4046;

    // 0x140a89599: mov rcx, rsi
    rcx = v4122;

    // 0x140a895a0: mov r15, rsi
    r15 = v4122;

    // 0x140a89607: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140a8960c: add rdx, r9
    rdx = t11;

    // 0x140a89620: or rax, rcx
    rax = v4285;

    // 0x140a89623: mov r9, rax
    r9 = v4298;

    // 0x140a89636: mov rax, qword ptr [rbp - 0x50]
    rax = v3192;

    // 0x140a8963a: or rax, qword ptr [rbp - 0x10]
    rax = v3097;

    // 0x140a89640: or rax, qword ptr [rbp - 0x48]
    rax = v3286;

    // 0x140a89644: lea rax, [r8 + r13]
    rax = v2902;

    // 0x140a8964d: or rdx, qword ptr [rbp - 0x20]
    rdx = v2927;

    // 0x140a89651: or rdx, r9
    rdx = v4368;

    // 0x140a8965e: imul rcx, rdx
    rcx = v4382;

    // 0x140a8966f: imul rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140a8967c: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140a89684: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140a89690: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140a8969f: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140a896ae: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140a896bd: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140a896cc: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140a896d8: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140a896e7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3609;

    // 0x140a896eb: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3862;

    // 0x140a896fd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3402;

    // 0x140a89704: mov rax, rdi
    rax = v4534;

    // 0x140a89722: mov rcx, rax
    rcx = v4544;

    // 0x140a8974f: imul rdx, rcx
    rdx = v4573;

    // 0x140a89766: mov rdx, rax
    rdx = v4544;

    // 0x140a89779: imul rdi, rcx
    rdi = v4639;

    // 0x140a89790: mov r9, r14
    r9 = v3381;

    // 0x140a89793: mov rdx, rax
    rdx = v4544;

    // 0x140a897a6: imul rdi, rcx
    rdi = v4690;

    // 0x140a897bd: mov rdx, rax
    rdx = v4544;

    // 0x140a897d0: imul rdi, rcx
    rdi = v4739;

    // 0x140a897e7: mov rdx, rax
    rdx = v4544;

    // 0x140a897fa: imul rdi, rcx
    rdi = v4788;

    // 0x140a89811: mov rdx, rax
    rdx = v4544;

    // 0x140a89824: imul rdi, rcx
    rdi = v4837;

    // 0x140a89843: mov rdx, rax
    rdx = v4544;

    // 0x140a89856: imul rdi, rcx
    rdi = v4908;

    // 0x140a8988b: imul rdx, rcx
    rdx = v4977;

    // 0x140a898a6: mov r15, qword ptr [rbp - 0x28]
    r15 = v3902;

    // 0x140a898aa: mov rax, r15
    rax = v5018;

    // 0x140a898b4: mov rcx, rax
    rcx = v5029;

    // 0x140a898bb: mov r8, rax
    r8 = v5029;

    // 0x140a898d2: mov r9, r15
    r9 = v5018;

    // 0x140a898dc: mov rcx, r9
    rcx = v5076;

    // 0x140a898e3: mov rax, r9
    rax = v5076;

    // 0x140a89902: mov rdi, r15
    rdi = v5018;

    // 0x140a8990c: mov rcx, rdi
    rcx = v5131;

    // 0x140a89913: mov r9, rdi
    r9 = v5131;

    // 0x140a8993e: mov r9, r15
    r9 = v5018;

    // 0x140a89941: mov rdx, r15
    rdx = v5018;

    // 0x140a8994b: mov rcx, r9
    rcx = v5200;

    // 0x140a89952: mov r15, r9
    r15 = v5200;

    // 0x140a89959: shr r15, cl
    r15 = v5215;

    // 0x140a8997e: mov rcx, rdx
    rcx = v5267;

    // 0x140a89985: mov r9, rdx
    r9 = v5267;

    // 0x140a899dc: mov rcx, qword ptr [rcx + rbx]
    rcx = v4517;

    // 0x140a899f1: mov r10, qword ptr [rcx + r10]
    r10 = v4517;

    // 0x140a899ff: mov rcx, qword ptr [rcx + r11]
    rcx = v4517;

    // 0x140a89a14: mov rcx, qword ptr [rcx + r14]
    rcx = v4517;

    // 0x140a89a24: mov rdi, rsi
    rdi = v5435;

    // 0x140a89a35: mov rsi, r10
    rsi = v5401;

    // 0x140a89a3f: mov rcx, rsi
    rcx = v5466;

    // 0x140a89a46: mov rdx, rsi
    rdx = v5466;

    // 0x140a89a5d: mov r9, r10
    r9 = v5401;

    // 0x140a89a67: mov rcx, r9
    rcx = v5513;

    // 0x140a89a6e: mov rsi, r9
    rsi = v5513;

    // 0x140a89a87: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2829;

    // 0x140a89a91: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4676;

    // 0x140a89aa2: sub rax, r12
    rax = v5574;

    // 0x140a89adf: mov r8, r10
    r8 = v5401;

    // 0x140a89ae9: mov rcx, r8
    rcx = v5657;

    // 0x140a89af0: mov r9, r8
    r9 = v5657;

    // 0x140a89b3d: mov r14, r10
    r14 = v5401;

    // 0x140a89b47: mov rcx, r14
    rcx = v5773;

    // 0x140a89b4e: mov r15, r14
    r15 = v5773;

    // 0x140a89b62: mov rcx, qword ptr [rcx + r13]
    rcx = v4517;

    // 0x140a89ba0: mov r8, rcx
    r8 = v5875;

    // 0x140a89bb1: mov r9, r10
    r9 = v5401;

    // 0x140a89bbb: mov rcx, r9
    rcx = v5906;

    // 0x140a89bc2: mov r10, r9
    r10 = v5906;

    // 0x140a89bdd: add rax, r12
    rax = v5557;

    // 0x140a89be0: mov rcx, r10
    rcx = v5946;

    // 0x140a89be3: sub rcx, rax
    rcx = v5972;

    // 0x140a89bf7: add rdx, rax
    rdx = v5964;

    // 0x140a89bfa: mov r14, qword ptr [rbp - 0x88]
    r14 = v2959;

    // 0x140a89c11: sub rax, rdx
    rax = v6015;

    // 0x140a89c1b: mov r15, rcx
    r15 = v6025;

    // 0x140a89c33: mov r9, qword ptr [rbp - 0x40]
    r9 = v3018;

    // 0x140a89c37: xor r9, rdi
    r9 = v6050;

    // 0x140a89c3e: mov rcx, r9
    rcx = v6061;

    // 0x140a89c45: mov r8, r9
    r8 = v6061;

    // 0x140a89c59: mov r10, qword ptr [rbp - 0x68]
    r10 = v4857;

    // 0x140a89c5d: mov rcx, qword ptr [rcx + r10]
    rcx = v4517;

    // 0x140a89c7c: mov rdi, r8
    rdi = v6134;

    // 0x140a89c7f: sub rdi, rdx
    rdi = v6152;

    // 0x140a89c82: sub rdi, rax
    rdi = v6154;

    // 0x140a89c8f: mov r13, qword ptr [rbp - 0x28]
    r13 = v3902;

    // 0x140a89c93: mov r10, r13
    r10 = v6172;

    // 0x140a89c9d: mov rcx, r10
    rcx = v6183;

    // 0x140a89ca4: mov rsi, r10
    rsi = v6183;

    // 0x140a89cc9: mov r9, qword ptr [rbp - 0x60]
    r9 = v3317;

    // 0x140a89cdb: add rdi, rdx
    rdi = v5996;

    // 0x140a89cde: sub rsi, rdx
    rsi = v6233;

    // 0x140a89ce1: sub rsi, rax
    rsi = v6270;

    // 0x140a89ce4: sub rsi, rcx
    rsi = v6278;

    // 0x140a89cf1: sub rax, rdi
    rax = v6294;

    // 0x140a89cfc: sub rsi, rax
    rsi = v6286;

    // 0x140a89d0c: add rdi, qword ptr [rbp - 0x50]
    rdi = v4413;

    // 0x140a89d10: add rdi, rax
    rdi = v6326;

    // 0x140a89d28: add rbx, rcx
    rbx = v6344;

    // 0x140a89d2f: mov r12, r9
    r12 = v6249;

    // 0x140a89d36: or r12, r15
    r12 = v6031;

    // 0x140a89d39: mov r8, r15
    r8 = v6031;

    // 0x140a89d43: mov r15, qword ptr [rbp - 0x20]
    r15 = v5435;

    // 0x140a89d47: mov rdx, r15
    rdx = v6408;

    // 0x140a89d4a: mov r11, qword ptr [rbp - 0x10]
    r11 = v5584;

    // 0x140a89d4e: or rdx, r11
    rdx = v6412;

    // 0x140a89d51: or rdx, r12
    rdx = v6388;

    // 0x140a89d54: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5875;

    // 0x140a89d58: or rdx, rcx
    rdx = v6428;

    // 0x140a89d6d: mov r10, qword ptr [rbp - 0x80]
    r10 = v4676;

    // 0x140a89d81: xor rsi, qword ptr [rbp - 0x48]
    rsi = t12;

    // 0x140a89d85: add rsi, qword ptr [rbp - 0x138]
    rsi = t13;

    // 0x140a89d8c: sub rsi, rdx
    rsi = v6469;

    // 0x140a89d8f: add rdx, qword ptr [rbp - 0x148]
    rdx = v4225;

    // 0x140a89da3: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4298;

    // 0x140a89dae: add rax, rsi
    rax = v6495;

    // 0x140a89db1: mov r14, qword ptr [rbp - 0x40]
    r14 = v3018;

    // 0x140a89db5: mov rsi, r13
    rsi = v6172;

    // 0x140a89db8: sub rsi, r14
    rsi = v6519;

    // 0x140a89dbb: mov rdx, r15
    rdx = v6408;

    // 0x140a89dc2: sub rsi, rdx
    rsi = v6521;

    // 0x140a89dc5: add rdx, r14
    rdx = v6517;

    // 0x140a89dc8: or r11, rcx
    r11 = v6428;

    // 0x140a89dcf: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5420;

    // 0x140a89dd6: sub rcx, rdx
    rcx = v6569;

    // 0x140a89ddd: add rdx, rcx
    rdx = v6579;

    // 0x140a89de0: sub rsi, rcx
    rsi = v6535;

    // 0x140a89de3: mov r15, rdi
    r15 = v6503;

    // 0x140a89de6: or r15, r8
    r15 = v6395;

    // 0x140a89de9: or r15, r9
    r15 = v6249;

    // 0x140a89df0: add rsi, rdx
    rsi = v6583;

    // 0x140a89df3: mov r13, rsi
    r13 = v6619;

    // 0x140a89df6: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5722;

    // 0x140a89e04: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4426;

    // 0x140a89e0b: mov r8, qword ptr [rbp - 0x68]
    r8 = v6094;

    // 0x140a89e0f: sub rcx, r8
    rcx = t14;

    // 0x140a89e30: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4939;

    // 0x140a89e37: mov rdx, qword ptr [rdx + rdi]
    rdx = v4517;

    // 0x140a89e45: mov r9, qword ptr [rbp - 0x110]
    r9 = v4997;

    // 0x140a89e4c: mov rdi, qword ptr [rdi + r9]
    rdi = v4517;

    // 0x140a89e54: mov r9, qword ptr [rbp - 0x108]
    r9 = v2673;

    // 0x140a89e62: mov rax, qword ptr [rbp - 0x158]
    rax = v4398;

    // 0x140a89e71: setne al
    rax = t15;

    // 0x140a89e74: or al, r11b
    rax = t15;

    // 0x140a89e77: and al, sil
    rax = t15;

    // 0x140a89e7d: or r15, rsi
    r15 = v6757;

    // 0x140a89e80: imul rcx, r15
    rcx = v6642;

    // 0x140a89e84: add rcx, r8
    rcx = t16;

    // 0x140a89e8b: mov rax, qword ptr [rbp - 0x160]
    rax = v4439;

    // 0x140a89e92: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5405;

    // 0x140a89e99: sub rax, rcx
    rax = t17;

    // 0x140a89e9c: imul rax, r15
    rax = v6793;

    // 0x140a89ea0: add rax, rcx
    rax = t18;

    // 0x140a89ebf: imul rax, r15
    rax = v6833;

    // 0x140a89edb: mov rax, r14
    rax = v6517;

    // 0x140a89ee2: mov r11, qword ptr [rbp - 0x168]
    r11 = v4465;

    // 0x140a89ee9: sub rax, r11
    rax = t19;

    // 0x140a89eec: or r12, rsi
    r12 = v6757;

    // 0x140a89eef: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6031;

    // 0x140a89ef6: or rsi, rcx
    rsi = v6757;

    // 0x140a89ef9: imul rsi, rax
    rsi = v6870;

    // 0x140a89efd: sub rdi, r11
    rdi = t19;

    // 0x140a89f00: sub rdi, rsi
    rdi = t20;

    // 0x140a89f03: mov r8, rax
    r8 = v6870;

    // 0x140a89f09: add rsi, r11
    rsi = t21;

    // 0x140a89f11: add rsi, rdi
    rsi = v6924;

    // 0x140a89f14: sub r8, rdi
    r8 = v6916;

    // 0x140a89f17: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4298;

    // 0x140a89f22: add r8, rsi
    r8 = v6936;

    // 0x140a89f2c: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4452;

    // 0x140a89f33: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5804;

    // 0x140a89f3a: sub rsi, rdi
    rsi = t22;

    // 0x140a89f3d: imul rsi, r15
    rsi = v6981;

    // 0x140a89f41: add rsi, rdi
    rsi = t23;

    // 0x140a89f4b: sub rdx, r11
    rdx = t24;

    // 0x140a89f4e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6551;

    // 0x140a89f56: sub rax, rdx
    rax = v6870;

    // 0x140a89f5d: add rax, rdx
    rax = v7022;

    // 0x140a89f6a: mov r10, qword ptr [rbp - 0x20]
    r10 = v5435;

    // 0x140a89f7c: add rdx, r8
    rdx = v7054;

    // 0x140a89f87: sub r8, rdx
    r8 = v7050;

    // 0x140a89f94: add rdx, r8
    rdx = v7087;

    // 0x140a89f9f: add r11, rax
    r11 = v6868;

    // 0x140a89fa2: sub r8, rdx
    r8 = v7079;

    // 0x140a89faf: add rcx, r8
    rcx = v7128;

    // 0x140a89fb2: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6249;

    // 0x140a89fbe: mov rcx, r14
    rcx = v6952;

    // 0x140a89fc1: or rdi, r14
    rdi = v6952;

    // 0x140a89fcb: add rax, r11
    rax = v7112;

    // 0x140a89fce: mov r14, r9
    r14 = v6693;

    // 0x140a89fe2: imul rax, qword ptr [rbp - 0x198]
    rax = t25;

    // 0x140a89fea: imul rax, r15
    rax = v7199;

    // 0x140a89fee: add rax, qword ptr [rbp - 0x1a0]
    rax = t26;

    // 0x140a89ffc: mov rax, qword ptr [rbp - 0x188]
    rax = v4478;

    // 0x140a8a003: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5386;

    // 0x140a8a00a: sub rax, rdx
    rax = t27;

    // 0x140a8a00d: imul rax, r15
    rax = v7230;

    // 0x140a8a011: add rax, rdx
    rax = t28;

    // 0x140a8a01b: mov rax, qword ptr [rbp - 0x48]
    rax = v4491;

    // 0x140a8a01f: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5401;

    // 0x140a8a026: sub rax, rdx
    rax = t29;

    // 0x140a8a029: imul rax, r15
    rax = v7265;

    // 0x140a8a02d: add rax, rdx
    rax = t30;

    // 0x140a8a045: mov rdx, qword ptr [rbp - 0x190]
    rdx = v4504;

    // 0x140a8a04c: imul rdi, rdx
    rdi = t31;

    // 0x140a8a050: imul r12, rdx
    r12 = v7300;

    // 0x140a8a062: imul r11, r12
    r11 = t32;

    // 0x140a8a066: add r11, rdi
    r11 = t33;

    // 0x140a8a069: imul rdx, r9
    rdx = t34;

    // 0x140a8a06d: mov r9, rdx
    r9 = v7326;

    // 0x140a8a07a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4676;

    // 0x140a8a081: add rdi, r9
    rdi = t35;

    // 0x140a8a084: imul r12, rax
    r12 = t36;

    // 0x140a8a092: add rax, rdi
    rax = t37;

    // 0x140a8a095: add rax, r12
    rax = t38;

    // 0x140a8a09c: add rax, r11
    rax = v7318;

    // 0x140a8a0b2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2829;

    // 0x140a8a0c3: mov rdi, rdx
    rdi = v7334;

    // 0x140a8a0cb: or esi, ecx
    rsi = 0x0;

    // 0x140a8a0cf: mov r15, rdi
    r15 = v7423;

    // 0x140a8a0fa: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2959;

    // 0x140a8a10f: mov r13, qword ptr [rbp - 0x50]
    r13 = v4413;

    // 0x140a8a133: mov r10, qword ptr [rbp - 0x28]
    r10 = v6680;

    // 0x140a8a178: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3498;

    // 0x140a8a1a3: mov rax, qword ptr [rbp - 0x20]
    rax = v5435;

    // 0x140a8a20e: add r9, rbx
    r9 = v7677;

    // 0x140a8a211: add r9, 0x1b549
    r9 = 0x140403dbc;

    // 0x140a8a222: mov r15, rax
    r15 = v7705;

    // 0x140a8a248: add r10d, edi
    r10 = 0x1;

    // 0x140a8a252: add r11d, r10d
    r11 = 0x1;

    // 0x140a8a269: add ebx, ecx
    rbx = 0xcd295134;

    // 0x140a8a287: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7140;

    // 0x140a8a28b: sub r8, rdx
    r8 = v7120;

    // 0x140a8a298: add rcx, r8
    rcx = v8047;

    // 0x140a8a2a3: sub r8, rcx
    r8 = v8039;

    // 0x140a8a2b0: add rdi, r8
    rdi = v8069;

    // 0x140a8a2b3: imul rdi, qword ptr [rbp - 0xc0]
    rdi = 0x0;

    // 0x140a8a2bb: add rax, qword ptr [rbp - 0xc8]
    rax = v3498;

    // 0x140a8a2c2: add rax, qword ptr [rbp - 0x10]
    rax = v8083;

    // 0x140a8a2c6: add rax, qword ptr [rbp - 0x58]
    rax = v8091;

    // 0x140a8a2ca: add rax, rdx
    rax = v8099;

    // 0x140a8a2cd: add rax, rcx
    rax = v8107;

    // 0x140a8a2d0: add rax, rdi
    rax = v8115;

    // 0x140a8a2d3: add rax, qword ptr [rbp - 0x70]
    rax = 0x25e2eb728d6a7518;

    // 0x140a8a2e4: mov r12, r14
    r12 = v7184;

    // 0x140a8a2ee: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1403a385e: mov rbp, qword ptr [r12 + 0x19c]
    rbp = 0x1403e8873;

    // 0x1403a3866: mov ecx, dword ptr [r12 + 0x198]
    rcx = 0xc0010200;

    // 0x140446bab: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x6b;
    *(uint64_t*)0x7fff001fee38 = 0x140446bb0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t39;
    *(uint8_t*)0x7fff001fee4e = t40;
    *(uint8_t*)0x7fff001fee4d = t41;
    *(uint8_t*)0x7fff001fee4c = t42;
    *(uint8_t*)0x7fff001fee4b = t43;
    *(uint8_t*)0x7fff001fee4a = t44;
    *(uint8_t*)0x7fff001fee49 = t45;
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
    *(uint8_t*)0x7fff001fee77 = t46;
    *(uint8_t*)0x7fff001fee76 = t47;
    *(uint8_t*)0x7fff001fee75 = t48;
    *(uint8_t*)0x7fff001fee74 = t49;
    *(uint8_t*)0x7fff001fee73 = t50;
    *(uint8_t*)0x7fff001fee72 = t51;
    *(uint8_t*)0x7fff001fee71 = t52;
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
    *(uint8_t*)0x7fff001fee97 = t53;
    *(uint8_t*)0x7fff001fee96 = t54;
    *(uint8_t*)0x7fff001fee95 = t55;
    *(uint8_t*)0x7fff001fee94 = t56;
    *(uint8_t*)0x7fff001fee93 = t57;
    *(uint8_t*)0x7fff001fee92 = t58;
    *(uint8_t*)0x7fff001fee91 = t59;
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
    *(uint8_t*)0x7fff001feecf = t60;
    *(uint8_t*)0x7fff001feece = t61;
    *(uint8_t*)0x7fff001feecd = t62;
    *(uint8_t*)0x7fff001feecc = t63;
    *(uint8_t*)0x7fff001feecb = t64;
    *(uint8_t*)0x7fff001feeca = t65;
    *(uint8_t*)0x7fff001feec9 = t66;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t67;
    *(uint8_t*)0x7fff001fee26 = t68;
    *(uint8_t*)0x7fff001fee25 = t69;
    *(uint8_t*)0x7fff001fee24 = t70;
    *(uint8_t*)0x7fff001fee23 = t71;
    *(uint8_t*)0x7fff001fee22 = t72;
    *(uint8_t*)0x7fff001fee21 = t73;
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
    *(uint8_t*)0x7fff001fef2f = t74;
    *(uint8_t*)0x7fff001fef2e = t75;
    *(uint8_t*)0x7fff001fef2d = t76;
    *(uint8_t*)0x7fff001fef2c = t77;
    *(uint8_t*)0x7fff001fef2b = t78;
    *(uint8_t*)0x7fff001fef2a = t79;
    *(uint8_t*)0x7fff001fef29 = t80;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t81;
    *(uint8_t*)0x7fff001fef3e = t82;
    *(uint8_t*)0x7fff001fef3d = t83;
    *(uint8_t*)0x7fff001fef3c = t84;
    *(uint8_t*)0x7fff001fef3b = t85;
    *(uint8_t*)0x7fff001fef3a = t86;
    *(uint8_t*)0x7fff001fef39 = t87;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t88;
    *(uint8_t*)0x7fff001fef46 = t89;
    *(uint8_t*)0x7fff001fef45 = t90;
    *(uint8_t*)0x7fff001fef44 = t91;
    *(uint8_t*)0x7fff001fef43 = t92;
    *(uint8_t*)0x7fff001fef42 = t93;
    *(uint8_t*)0x7fff001fef41 = t94;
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
    *(uint8_t*)0x7fff001fef67 = t95;
    *(uint8_t*)0x7fff001fef66 = t96;
    *(uint8_t*)0x7fff001fef65 = t97;
    *(uint8_t*)0x7fff001fef64 = t98;
    *(uint8_t*)0x7fff001fef63 = t99;
    *(uint8_t*)0x7fff001fef62 = t100;
    *(uint8_t*)0x7fff001fef61 = t101;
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
    *(uint8_t*)0x7fff001fef97 = t102;
    *(uint8_t*)0x7fff001fef96 = t103;
    *(uint8_t*)0x7fff001fef95 = t104;
    *(uint8_t*)0x7fff001fef94 = t105;
    *(uint8_t*)0x7fff001fef93 = t106;
    *(uint8_t*)0x7fff001fef92 = t107;
    *(uint8_t*)0x7fff001fef91 = t108;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t109;
    *(uint8_t*)0x7fff001fef9e = t110;
    *(uint8_t*)0x7fff001fef9d = t111;
    *(uint8_t*)0x7fff001fef9c = t112;
    *(uint8_t*)0x7fff001fef9b = t113;
    *(uint8_t*)0x7fff001fef9a = t114;
    *(uint8_t*)0x7fff001fef99 = t115;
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
    *(uint8_t*)0x7fff001fefb7 = t116;
    *(uint8_t*)0x7fff001fefb6 = t117;
    *(uint8_t*)0x7fff001fefb5 = t118;
    *(uint8_t*)0x7fff001fefb4 = t119;
    *(uint8_t*)0x7fff001fefb3 = t120;
    *(uint8_t*)0x7fff001fefb2 = t121;
    *(uint8_t*)0x7fff001fefb1 = t122;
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

    // 0x140446bba: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423c3cb9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423c3cca: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a89105: push rbp
    *(uint8_t*)0x7fff001fee37 = t95;
    *(uint8_t*)0x7fff001fee36 = t96;
    *(uint8_t*)0x7fff001fee35 = t97;
    *(uint8_t*)0x7fff001fee34 = t98;
    *(uint8_t*)0x7fff001fee33 = t99;
    *(uint8_t*)0x7fff001fee32 = t100;
    *(uint8_t*)0x7fff001fee31 = t101;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a89132: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf3c305d4f3eb0329;

    // 0x140a89145: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf3c305d4f3eb032a;

    // 0x140a8914e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2829;

    // 0x140a89163: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t123;
    *(uint8_t*)0x7fff001fec96 = t124;
    *(uint8_t*)0x7fff001fec95 = t125;
    *(uint8_t*)0x7fff001fec94 = t126;
    *(uint8_t*)0x7fff001fec93 = t127;
    *(uint8_t*)0x7fff001fec92 = t128;
    *(uint8_t*)0x7fff001fec91 = t129;
    *(uint64_t*)0x7fff001fec90 = v2846;

    // 0x140a891a4: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd8b6d4638e4f348b;

    // 0x140a891aa: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2927;

    // 0x140a891ba: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd8b6d4638e4f348c;

    // 0x140a8922b: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = t130;
    *(uint8_t*)0x7fff001fec9e = t131;
    *(uint8_t*)0x7fff001fec9d = t132;
    *(uint8_t*)0x7fff001fec9c = t133;
    *(uint8_t*)0x7fff001fec9b = t134;
    *(uint8_t*)0x7fff001fec9a = t135;
    *(uint8_t*)0x7fff001fec99 = t136;
    *(uint64_t*)0x7fff001fec98 = v2794;

    // 0x140a89242: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3097;

    // 0x140a89249: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140a8927b: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3010;

    // 0x140a8928c: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3192;

    // 0x140a89294: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140a892c4: mov ecx, r14d
    *(bytes<0>*)<sym> = t137;

    // 0x140a892d9: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3286;

    // 0x140a892e5: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x1;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x140a892f0: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3317;

    // 0x140a89301: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2959;

    // 0x140a8931c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd44b83c8fbf0665a;

    // 0x140a89338: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v3402;

    // 0x140a89398: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3498;

    // 0x140a893f4: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3609;

    // 0x140a8943e: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3018;

    // 0x140a89481: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3786;

    // 0x140a894b8: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3862;

    // 0x140a8954e: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3902;

    // 0x140a89574: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xdc;
    *(uint8_t*)0x7fff001fed0e = 0x6d;
    *(uint8_t*)0x7fff001fed0d = 0xfb;
    *(uint8_t*)0x7fff001fed0c = 0x25;
    *(uint8_t*)0x7fff001fed0b = 0x4;
    *(uint8_t*)0x7fff001fed0a = 0x93;
    *(uint8_t*)0x7fff001fed09 = 0x7b;
    *(uint64_t*)0x7fff001fed08 = v4013;

    // 0x140a895d8: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4205;

    // 0x140a895ec: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x57;
    *(uint8_t*)0x7fff001fecee = 0x8b;
    *(uint8_t*)0x7fff001feced = 0x4a;
    *(uint8_t*)0x7fff001fecec = 0x2c;
    *(uint8_t*)0x7fff001feceb = 0xf3;
    *(uint8_t*)0x7fff001fecea = 0x6b;
    *(uint8_t*)0x7fff001fece9 = 0x46;
    *(uint64_t*)0x7fff001fece8 = v4225;

    // 0x140a89600: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0xff;
    *(uint8_t*)0x7fff001fecfd = 0xff;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x3f;
    *(uint8_t*)0x7fff001fecfa = 0xfe;
    *(uint8_t*)0x7fff001fecf9 = 0xfe;
    *(uint64_t*)0x7fff001fecf8 = v4245;

    // 0x140a8960f: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t138;
    *(uint8_t*)0x7fff001fed06 = t139;
    *(uint8_t*)0x7fff001fed05 = t140;
    *(uint8_t*)0x7fff001fed04 = t141;
    *(uint8_t*)0x7fff001fed03 = t142;
    *(uint8_t*)0x7fff001fed02 = t143;
    *(uint8_t*)0x7fff001fed01 = t144;
    *(uint64_t*)0x7fff001fed00 = v4266;

    // 0x140a89619: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4285;

    // 0x140a89626: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4298;

    // 0x140a89675: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t145;
    *(uint8_t*)0x7fff001fecde = t146;
    *(uint8_t*)0x7fff001fecdd = t147;
    *(uint8_t*)0x7fff001fecdc = t148;
    *(uint8_t*)0x7fff001fecdb = t149;
    *(uint8_t*)0x7fff001fecda = t150;
    *(uint8_t*)0x7fff001fecd9 = t151;
    *(uint64_t*)0x7fff001fecd8 = v4398;

    // 0x140a89680: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x21;
    *(uint8_t*)0x7fff001fede6 = 0xd3;
    *(uint8_t*)0x7fff001fede5 = 0x51;
    *(uint8_t*)0x7fff001fede4 = 0xb2;
    *(uint8_t*)0x7fff001fede3 = 0xdc;
    *(uint8_t*)0x7fff001fede2 = 0x20;
    *(uint8_t*)0x7fff001fede1 = 0x1b;
    *(uint64_t*)0x7fff001fede0 = v4413;

    // 0x140a89689: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t152;
    *(uint8_t*)0x7fff001fece6 = t153;
    *(uint8_t*)0x7fff001fece5 = t154;
    *(uint8_t*)0x7fff001fece4 = t155;
    *(uint8_t*)0x7fff001fece3 = t156;
    *(uint8_t*)0x7fff001fece2 = t157;
    *(uint8_t*)0x7fff001fece1 = t158;
    *(uint64_t*)0x7fff001fece0 = v4426;

    // 0x140a89698: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t159;
    *(uint8_t*)0x7fff001fecd6 = t160;
    *(uint8_t*)0x7fff001fecd5 = t161;
    *(uint8_t*)0x7fff001fecd4 = t162;
    *(uint8_t*)0x7fff001fecd3 = t163;
    *(uint8_t*)0x7fff001fecd2 = t164;
    *(uint8_t*)0x7fff001fecd1 = t165;
    *(uint64_t*)0x7fff001fecd0 = v4439;

    // 0x140a896a7: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t166;
    *(uint8_t*)0x7fff001fecb6 = t167;
    *(uint8_t*)0x7fff001fecb5 = t168;
    *(uint8_t*)0x7fff001fecb4 = t169;
    *(uint8_t*)0x7fff001fecb3 = t170;
    *(uint8_t*)0x7fff001fecb2 = t171;
    *(uint8_t*)0x7fff001fecb1 = t172;
    *(uint64_t*)0x7fff001fecb0 = v4452;

    // 0x140a896b6: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t173;
    *(uint8_t*)0x7fff001fecce = t174;
    *(uint8_t*)0x7fff001feccd = t175;
    *(uint8_t*)0x7fff001feccc = t176;
    *(uint8_t*)0x7fff001feccb = t177;
    *(uint8_t*)0x7fff001fecca = t178;
    *(uint8_t*)0x7fff001fecc9 = t179;
    *(uint64_t*)0x7fff001fecc8 = v4465;

    // 0x140a896c5: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t180;
    *(uint8_t*)0x7fff001fecae = t181;
    *(uint8_t*)0x7fff001fecad = t182;
    *(uint8_t*)0x7fff001fecac = t183;
    *(uint8_t*)0x7fff001fecab = t184;
    *(uint8_t*)0x7fff001fecaa = t185;
    *(uint8_t*)0x7fff001feca9 = t186;
    *(uint64_t*)0x7fff001feca8 = v4478;

    // 0x140a896d4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t187;
    *(uint8_t*)0x7fff001fedee = t188;
    *(uint8_t*)0x7fff001feded = t189;
    *(uint8_t*)0x7fff001fedec = t190;
    *(uint8_t*)0x7fff001fedeb = t191;
    *(uint8_t*)0x7fff001fedea = t192;
    *(uint8_t*)0x7fff001fede9 = t193;
    *(uint64_t*)0x7fff001fede8 = v4491;

    // 0x140a896e0: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t194;
    *(uint8_t*)0x7fff001feca6 = t195;
    *(uint8_t*)0x7fff001feca5 = t196;
    *(uint8_t*)0x7fff001feca4 = t197;
    *(uint8_t*)0x7fff001feca3 = t198;
    *(uint8_t*)0x7fff001feca2 = t199;
    *(uint8_t*)0x7fff001feca1 = t200;
    *(uint64_t*)0x7fff001feca0 = v4504;

    // 0x140a896ef: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fec8f = 0x24;
    *(uint8_t*)0x7fff001fec8e = 0x35;
    *(uint8_t*)0x7fff001fec8d = 0x19;
    *(uint8_t*)0x7fff001fec8c = 0x7;
    *(uint8_t*)0x7fff001fec8b = 0x3a;
    *(uint8_t*)0x7fff001fec8a = 0x21;
    *(uint8_t*)0x7fff001fec89 = 0xad;
    *(uint64_t*)0x7fff001fec88 = v4517;

    // 0x140a8982e: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4857;

    // 0x140a8983f: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x6f;
    *(uint8_t*)0x7fff001fedb6 = 0xc4;
    *(uint8_t*)0x7fff001fedb5 = 0x82;
    *(uint8_t*)0x7fff001fedb4 = 0x1b;
    *(uint8_t*)0x7fff001fedb3 = 0x18;
    *(uint8_t*)0x7fff001fedb2 = 0x53;
    *(uint8_t*)0x7fff001fedb1 = 0xd8;
    *(uint64_t*)0x7fff001fedb0 = v4676;

    // 0x140a8985d: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x5d;
    *(uint8_t*)0x7fff001fed16 = 0x6a;
    *(uint8_t*)0x7fff001fed15 = 0x7b;
    *(uint8_t*)0x7fff001fed14 = 0x28;
    *(uint8_t*)0x7fff001fed13 = 0xfe;
    *(uint8_t*)0x7fff001fed12 = 0x7f;
    *(uint8_t*)0x7fff001fed11 = 0x10;
    *(uint64_t*)0x7fff001fed10 = v4583;

    // 0x140a89867: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0xd7;
    *(uint8_t*)0x7fff001fed1e = 0x3;
    *(uint8_t*)0x7fff001fed1d = 0x7b;
    *(uint8_t*)0x7fff001fed1c = 0x2f;
    *(uint8_t*)0x7fff001fed1b = 0xe4;
    *(uint8_t*)0x7fff001fed1a = 0xb;
    *(uint8_t*)0x7fff001fed19 = 0xca;
    *(uint64_t*)0x7fff001fed18 = v4939;

    // 0x140a89895: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x4d;
    *(uint8_t*)0x7fff001fed26 = 0xec;
    *(uint8_t*)0x7fff001fed25 = 0xd;
    *(uint8_t*)0x7fff001fed24 = 0x12;
    *(uint8_t*)0x7fff001fed23 = 0x42;
    *(uint8_t*)0x7fff001fed22 = 0x85;
    *(uint8_t*)0x7fff001fed21 = 0xa;
    *(uint64_t*)0x7fff001fed20 = v4997;

    // 0x140a89970: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x140a899a6: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x5d;
    *(uint8_t*)0x7fff001fedbe = 0x86;
    *(uint8_t*)0x7fff001fedbd = 0xf3;
    *(uint8_t*)0x7fff001fedbc = 0xe5;
    *(uint8_t*)0x7fff001fedbb = 0xac;
    *(uint8_t*)0x7fff001fedba = 0x71;
    *(uint8_t*)0x7fff001fedb9 = 0x1b;
    *(uint64_t*)0x7fff001fedb8 = v5316;

    // 0x140a899c6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x182f5c0a6566dd21;

    // 0x140a899e0: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x24;
    *(uint8_t*)0x7fff001fecbe = 0x35;
    *(uint8_t*)0x7fff001fecbd = 0x19;
    *(uint8_t*)0x7fff001fecbc = 0x7;
    *(uint8_t*)0x7fff001fecbb = 0x3a;
    *(uint8_t*)0x7fff001fecba = 0x21;
    *(uint8_t*)0x7fff001fecb9 = 0xad;
    *(uint64_t*)0x7fff001fecb8 = v5386;

    // 0x140a89a03: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x24;
    *(uint8_t*)0x7fff001fed36 = 0x35;
    *(uint8_t*)0x7fff001fed35 = 0x19;
    *(uint8_t*)0x7fff001fed34 = 0x7;
    *(uint8_t*)0x7fff001fed33 = 0x3a;
    *(uint8_t*)0x7fff001fed32 = 0x21;
    *(uint8_t*)0x7fff001fed31 = 0xad;
    *(uint64_t*)0x7fff001fed30 = v5405;

    // 0x140a89a18: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x24;
    *(uint8_t*)0x7fff001fed46 = 0x35;
    *(uint8_t*)0x7fff001fed45 = 0x19;
    *(uint8_t*)0x7fff001fed44 = 0x7;
    *(uint8_t*)0x7fff001fed43 = 0x3a;
    *(uint8_t*)0x7fff001fed42 = 0x21;
    *(uint8_t*)0x7fff001fed41 = 0xad;
    *(uint64_t*)0x7fff001fed40 = v5420;

    // 0x140a89a27: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5435;

    // 0x140a89aa8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5584;

    // 0x140a89ac2: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xcf;
    *(uint8_t*)0x7fff001fed4e = 0xe4;
    *(uint8_t*)0x7fff001fed4d = 0x7c;
    *(uint8_t*)0x7fff001fed4c = 0x30;
    *(uint8_t*)0x7fff001fed4b = 0xc;
    *(uint8_t*)0x7fff001fed4a = 0x52;
    *(uint8_t*)0x7fff001fed49 = 0x50;
    *(uint64_t*)0x7fff001fed48 = v5617;

    // 0x140a89acf: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x140a89b19: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0xb8;
    *(uint8_t*)0x7fff001fed56 = 0xdd;
    *(uint8_t*)0x7fff001fed55 = 0x35;
    *(uint8_t*)0x7fff001fed54 = 0xa6;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x18;
    *(uint8_t*)0x7fff001fed51 = 0x2e;
    *(uint64_t*)0x7fff001fed50 = v5722;

    // 0x140a89b26: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x140a89b36: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x24;
    *(uint8_t*)0x7fff001fecf6 = 0x35;
    *(uint8_t*)0x7fff001fecf5 = 0x19;
    *(uint8_t*)0x7fff001fecf4 = 0x7;
    *(uint8_t*)0x7fff001fecf3 = 0x3a;
    *(uint8_t*)0x7fff001fecf2 = 0x21;
    *(uint8_t*)0x7fff001fecf1 = 0xad;
    *(uint64_t*)0x7fff001fecf0 = v5401;

    // 0x140a89b66: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x24;
    *(uint8_t*)0x7fff001fed3e = 0x35;
    *(uint8_t*)0x7fff001fed3d = 0x19;
    *(uint8_t*)0x7fff001fed3c = 0x7;
    *(uint8_t*)0x7fff001fed3b = 0x3a;
    *(uint8_t*)0x7fff001fed3a = 0x21;
    *(uint8_t*)0x7fff001fed39 = 0xad;
    *(uint64_t*)0x7fff001fed38 = v5804;

    // 0x140a89b84: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x9e;
    *(uint8_t*)0x7fff001fed5e = 0xb3;
    *(uint8_t*)0x7fff001fed5d = 0x69;
    *(uint8_t*)0x7fff001fed5c = 0xe3;
    *(uint8_t*)0x7fff001fed5b = 0x64;
    *(uint8_t*)0x7fff001fed5a = 0xcc;
    *(uint8_t*)0x7fff001fed59 = 0x57;
    *(uint64_t*)0x7fff001fed58 = v5837;

    // 0x140a89b93: mov dword ptr [rbp - 0x8c], ebx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x140a89ba3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5875;

    // 0x140a89bd6: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x23;
    *(uint8_t*)0x7fff001fecc6 = 0x19;
    *(uint8_t*)0x7fff001fecc5 = 0xd7;
    *(uint8_t*)0x7fff001fecc4 = 0x63;
    *(uint8_t*)0x7fff001fecc3 = 0xd;
    *(uint8_t*)0x7fff001fecc2 = 0xd2;
    *(uint8_t*)0x7fff001fecc1 = 0xc;
    *(uint64_t*)0x7fff001fecc0 = v5946;

    // 0x140a89c20: cmp qword ptr [rbp - 0x38], 0
    *(bytes<0>*)<sym> = v3786;

    // 0x140a89c61: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x24;
    *(uint8_t*)0x7fff001fedce = 0x35;
    *(uint8_t*)0x7fff001fedcd = 0x19;
    *(uint8_t*)0x7fff001fedcc = 0x7;
    *(uint8_t*)0x7fff001fedcb = 0x3a;
    *(uint8_t*)0x7fff001fedca = 0x21;
    *(uint8_t*)0x7fff001fedc9 = 0xad;
    *(uint64_t*)0x7fff001fedc8 = v6094;

    // 0x140a89c6a: mov dword ptr [rbp - 0x14], ebx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x140a89c78: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x41;
    *(uint8_t*)0x7fff001fedfe = 0xde;
    *(uint8_t*)0x7fff001fedfd = 0xb7;
    *(uint8_t*)0x7fff001fedfc = 0xbc;
    *(uint8_t*)0x7fff001fedfb = 0xb8;
    *(uint8_t*)0x7fff001fedfa = 0x40;
    *(uint8_t*)0x7fff001fedf9 = 0x89;
    *(uint64_t*)0x7fff001fedf8 = v6134;

    // 0x140a89d2b: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x25;
    *(uint8_t*)0x7fff001fedc6 = 0xe2;
    *(uint8_t*)0x7fff001fedc5 = 0xeb;
    *(uint8_t*)0x7fff001fedc4 = 0x71;
    *(uint8_t*)0x7fff001fedc3 = 0x4d;
    *(uint8_t*)0x7fff001fedc2 = 0x6a;
    *(uint8_t*)0x7fff001fedc1 = 0x37;
    *(uint64_t*)0x7fff001fedc0 = v6356;

    // 0x140a89d32: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6249;

    // 0x140a89d3c: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6031;

    // 0x140a89dcb: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v6551;

    // 0x140a89e50: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x24;
    *(uint8_t*)0x7fff001fee0e = 0x35;
    *(uint8_t*)0x7fff001fee0d = 0x19;
    *(uint8_t*)0x7fff001fee0c = 0x7;
    *(uint8_t*)0x7fff001fee0b = 0x3a;
    *(uint8_t*)0x7fff001fee0a = 0x21;
    *(uint8_t*)0x7fff001fee09 = 0xad;
    *(uint64_t*)0x7fff001fee08 = v6680;

    // 0x140a89e5b: mov qword ptr [r9], rbx
    *(uint8_t*)0x7fff001fee47 = 0x25;
    *(uint8_t*)0x7fff001fee46 = 0xe2;
    *(uint8_t*)0x7fff001fee45 = 0xeb;
    *(uint8_t*)0x7fff001fee44 = 0x71;
    *(uint8_t*)0x7fff001fee43 = 0x4d;
    *(uint8_t*)0x7fff001fee42 = 0x6a;
    *(uint8_t*)0x7fff001fee41 = 0x37;
    *(uint64_t*)0x7fff001fee40 = v6356;

    // 0x140a89e5e: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0xc0;
    *(uint8_t*)0x7fff001fee4a = 0x1;
    *(uint8_t*)0x7fff001fee49 = 0x2;
    *(uint64_t*)0x7fff001fee48 = v6509;

    // 0x140a89e69: mov qword ptr [r9 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t201;
    *(uint8_t*)0x7fff001fee76 = t202;
    *(uint8_t*)0x7fff001fee75 = t203;
    *(uint8_t*)0x7fff001fee74 = t204;
    *(uint8_t*)0x7fff001fee73 = t205;
    *(uint8_t*)0x7fff001fee72 = t206;
    *(uint8_t*)0x7fff001fee71 = t207;
    *(uint64_t*)0x7fff001fee70 = v6717;

    // 0x140a89e6d: mov qword ptr [r9 + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v6627;

    // 0x140a89e87: mov qword ptr [r9 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t208;
    *(uint8_t*)0x7fff001fee96 = t209;
    *(uint8_t*)0x7fff001fee95 = t210;
    *(uint8_t*)0x7fff001fee94 = t211;
    *(uint8_t*)0x7fff001fee93 = t212;
    *(uint8_t*)0x7fff001fee92 = t213;
    *(uint8_t*)0x7fff001fee91 = t214;
    *(uint64_t*)0x7fff001fee90 = v6770;

    // 0x140a89ea3: mov qword ptr [r9 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t215;
    *(uint8_t*)0x7fff001feece = t216;
    *(uint8_t*)0x7fff001feecd = t217;
    *(uint8_t*)0x7fff001feecc = t218;
    *(uint8_t*)0x7fff001feecb = t219;
    *(uint8_t*)0x7fff001feeca = t220;
    *(uint8_t*)0x7fff001feec9 = t221;
    *(uint64_t*)0x7fff001feec8 = v6805;

    // 0x140a89eca: mov qword ptr [r9 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6841;

    // 0x140a89f25: mov qword ptr [r9 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t222;
    *(uint8_t*)0x7fff001fef36 = t223;
    *(uint8_t*)0x7fff001fef35 = t224;
    *(uint8_t*)0x7fff001fef34 = t225;
    *(uint8_t*)0x7fff001fef33 = t226;
    *(uint8_t*)0x7fff001fef32 = t227;
    *(uint8_t*)0x7fff001fef31 = t228;
    *(uint64_t*)0x7fff001fef30 = v6958;

    // 0x140a89f44: mov qword ptr [r9 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t229;
    *(uint8_t*)0x7fff001fef3e = t230;
    *(uint8_t*)0x7fff001fef3d = t231;
    *(uint8_t*)0x7fff001fef3c = t232;
    *(uint8_t*)0x7fff001fef3b = t233;
    *(uint8_t*)0x7fff001fef3a = t234;
    *(uint8_t*)0x7fff001fef39 = t235;
    *(uint64_t*)0x7fff001fef38 = v6993;

    // 0x140a89f83: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7064;

    // 0x140a89f9b: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7097;

    // 0x140a89fba: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7140;

    // 0x140a89fd1: mov qword ptr [r9 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t236;
    *(uint8_t*)0x7fff001fef46 = t237;
    *(uint8_t*)0x7fff001fef45 = t238;
    *(uint8_t*)0x7fff001fef44 = t239;
    *(uint8_t*)0x7fff001fef43 = t240;
    *(uint8_t*)0x7fff001fef42 = t241;
    *(uint8_t*)0x7fff001fef41 = t242;
    *(uint64_t*)0x7fff001fef40 = v7176;

    // 0x140a89ff5: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t243;
    *(uint8_t*)0x7fff001fef66 = t244;
    *(uint8_t*)0x7fff001fef65 = t245;
    *(uint8_t*)0x7fff001fef64 = t246;
    *(uint8_t*)0x7fff001fef63 = t247;
    *(uint8_t*)0x7fff001fef62 = t248;
    *(uint8_t*)0x7fff001fef61 = t249;
    *(uint64_t*)0x7fff001fef60 = v7207;

    // 0x140a8a014: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t250;
    *(uint8_t*)0x7fff001fef96 = t251;
    *(uint8_t*)0x7fff001fef95 = t252;
    *(uint8_t*)0x7fff001fef94 = t253;
    *(uint8_t*)0x7fff001fef93 = t254;
    *(uint8_t*)0x7fff001fef92 = t255;
    *(uint8_t*)0x7fff001fef91 = t256;
    *(uint64_t*)0x7fff001fef90 = v7242;

    // 0x140a8a030: mov qword ptr [r9 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t257;
    *(uint8_t*)0x7fff001fef9e = t258;
    *(uint8_t*)0x7fff001fef9d = t259;
    *(uint8_t*)0x7fff001fef9c = t260;
    *(uint8_t*)0x7fff001fef9b = t261;
    *(uint8_t*)0x7fff001fef9a = t262;
    *(uint8_t*)0x7fff001fef99 = t263;
    *(uint64_t*)0x7fff001fef98 = v7277;

    // 0x140a8a09f: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t264;
    *(uint8_t*)0x7fff001fefb6 = t265;
    *(uint8_t*)0x7fff001fefb5 = t266;
    *(uint8_t*)0x7fff001fefb4 = t267;
    *(uint8_t*)0x7fff001fefb3 = t268;
    *(uint8_t*)0x7fff001fefb2 = t269;
    *(uint8_t*)0x7fff001fefb1 = t270;
    *(uint64_t*)0x7fff001fefb0 = v7377;

    // 0x140a8a171: mov dword ptr [r14 + 0x198], ebx
    *(uint8_t*)0x7fff001fefdb = 0xc0;
    *(uint8_t*)0x7fff001fefda = 0x1;
    *(uint8_t*)0x7fff001fefd9 = 0x2;
    *(uint32_t*)0x7fff001fefd8 = 0xc0010200;

    // 0x140a8a1e0: mov dword ptr [r14 + 0x19c], r9d
    *(uint8_t*)0x7fff001fefdf = 0x40;
    *(uint8_t*)0x7fff001fefde = 0x3e;
    *(uint8_t*)0x7fff001fefdd = 0x88;
    *(uint8_t*)0x7fff001fefdc = 0x73;
    *(uint32_t*)0x7fff001fefdc = 0x403e8873;

    // 0x140a8a255: mov dword ptr [r14 + 0x1a0], r11d
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefe0 = 0x1;
    *(uint32_t*)0x7fff001fefe0 = 0x1;

    // 0x140a8a26b: mov dword ptr [r14 + 0x1a4], ebx
    *(uint8_t*)0x7fff001fefe7 = 0xcd;
    *(uint8_t*)0x7fff001fefe6 = 0x29;
    *(uint8_t*)0x7fff001fefe5 = 0x51;
    *(uint8_t*)0x7fff001fefe4 = 0x34;
    *(uint32_t*)0x7fff001fefe4 = 0xcd295134;

    // 0x140a8a272: mov qword ptr [r14 + 0x1a8], r9
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x40;
    *(uint8_t*)0x7fff001fefe9 = 0x3d;
    *(uint64_t*)0x7fff001fefe8 = v7866;
```
