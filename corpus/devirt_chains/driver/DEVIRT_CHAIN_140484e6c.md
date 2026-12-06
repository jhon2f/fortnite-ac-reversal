# Devirtualized pseudocode — chain driver_140484e6c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140484e6c` |
| seed | `0x6355d552bdfb8f37` |
| insns_emulated | `4000` |
| expected_insns | `1178` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1590` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1104 |
| raw mem_writes | 6814 |
| stmts after lifting | 7918 |
| constant-only writes before fold | 7121 |
| constant-only writes after fold  | 7121 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 6270 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff2f0
   rcx = 0x0
   rdx = 0xffffffffffffffff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1592
```

## CSE common sub-expressions

```
    t1 = (v3102 + v3248)
    t2 = (v3847 - v3022)
    t3 = (v3849 + v3829)
    t4 = (v3865 + v3857)
    t5 = (v3901 - v3022)
    t6 = (v3881 + v3903)
    t7 = (v3927 + v3919)
    t8 = (v3939 + v3903)
    t9 = (v3990 + v3982)
   t10 = (v6247 - v6249)
   t11 = -(v6263)
   t12 = -(v6370)
   t13 = (v6483 - v6263)
   t14 = (v6485 + v6495)
   t15 = (v6474 - v6370)
   t16 = (v6531 - v6370)
   t17 = (v6603 + v6611)
   t18 = (v6629 - v6370)
   t19 = (v6673 + v6665)
   t20 = (v6744 - v6742)
   t21 = (v6782 - v6778)
   t22 = -(v6778)
   t23 = (v7106 - v7086)
   t24 = (v7112 + v6495)
   t25 = (v7120 + v7128)
   t26 = -(v7086)
   t27 = (v7154 + v7108)
   t28 = (v7190 + v7182)
   t29 = zext<?>(v7218)
   t30 = zext<?>(v7226)
   t31 = zext<?>(v7241)
   t32 = zext<?>(v7244)
   t33 = zext<?>(v7252)
   t34 = (v7267 >> 0x1e)
   t35 = zext<?>(v7278)
   t36 = zext<?>(v7281)
   t37 = zext<?>(v7300)
   t38 = zext<?>(v7303)
   t39 = concat(0x0, (((~(v7337) & ~(v7341)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v7355)
   t41 = zext<?>(v7371)
   t42 = zext<?>(v7380)
   t43 = (v7372 << 0x1e)
   t44 = (v7269 >> 0x3c)
   t45 = concat(0x0, extract<7:0>(v7402))
   t46 = concat(0x6000000004, (((~(v7500) & ~(v7504)) == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v7571)
   t48 = zext<?>(v7580)
   t49 = concat(extract<63:8>(v7356), ((v7594 == 1) ? 0x1 : 0x0))
   t50 = concat(0x0, v7417)
   t51 = concat(0x0, ((((~(v7337) & ~(v7341)) == 1) ? 0x1 : 0x0) & ((v7594 == 1) ? 0x1 : 0x0)))
   t52 = concat(0x0, (((((~(v7337) & ~(v7341)) == 1) ? 0x1 : 0x0) & ((v7594 == 1) ? 0x1 : 0x0)) | (((~(v7500) & ~(v7504)) == 1) ? 0x1 : 0x0)))
   t53 = concat(0x0, ((((((~(v7337) & ~(v7341)) == 1) ? 0x1 : 0x0) & ((v7594 == 1) ? 0x1 : 0x0)) | (((~(v7500) & ~(v7504)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7402)))
   t54 = concat(0x0, (v7417 - ((((((~(v7337) & ~(v7341)) == 1) ? 0x1 : 0x0) & ((v7594 == 1) ? 0x1 : 0x0)) | (((~(v7500) & ~(v7504)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7402))))
   t55 = (v7644 & v7395)
   t56 = zext<?>(v7654)
   t57 = (v7655 << 0x3c)
   t58 = (v7646 | v7657)
   t59 = (v7671 * v7664)
   t60 = (v7948 * v7930)
   t61 = (v7990 * v7930)
   t62 = (v8051 * v8053)
   t63 = extract<63:56>(v2048)
   t64 = extract<55:48>(v2048)
   t65 = extract<47:40>(v2048)
   t66 = extract<39:32>(v2048)
   t67 = extract<31:24>(v2048)
   t68 = extract<23:16>(v2048)
   t69 = extract<15:8>(v2048)
   t70 = extract<63:56>(v2050)
   t71 = extract<55:48>(v2050)
   t72 = extract<47:40>(v2050)
   t73 = extract<39:32>(v2050)
   t74 = extract<31:24>(v2050)
   t75 = extract<23:16>(v2050)
   t76 = extract<15:8>(v2050)
   t77 = extract<63:56>(v2054)
   t78 = extract<55:48>(v2054)
   t79 = extract<47:40>(v2054)
   t80 = extract<39:32>(v2054)
   t81 = extract<31:24>(v2054)
   t82 = extract<23:16>(v2054)
   t83 = extract<15:8>(v2054)
   t84 = extract<63:56>(v2058)
   t85 = extract<55:48>(v2058)
   t86 = extract<47:40>(v2058)
   t87 = extract<39:32>(v2058)
   t88 = extract<31:24>(v2058)
   t89 = extract<23:16>(v2058)
   t90 = extract<15:8>(v2058)
   t91 = extract<63:56>(v2056)
   t92 = extract<55:48>(v2056)
   t93 = extract<47:40>(v2056)
   t94 = extract<39:32>(v2056)
   t95 = extract<31:24>(v2056)
   t96 = extract<23:16>(v2056)
   t97 = extract<15:8>(v2056)
   t98 = extract<63:56>(v2051)
   t99 = extract<55:48>(v2051)
  t100 = extract<47:40>(v2051)
  t101 = extract<39:32>(v2051)
  t102 = extract<31:24>(v2051)
  t103 = extract<23:16>(v2051)
  t104 = extract<15:8>(v2051)
  t105 = extract<63:56>(v2053)
  t106 = extract<55:48>(v2053)
  t107 = extract<47:40>(v2053)
  t108 = extract<39:32>(v2053)
  t109 = extract<31:24>(v2053)
  t110 = extract<23:16>(v2053)
  t111 = extract<15:8>(v2053)
  t112 = extract<63:56>(v2055)
  t113 = extract<55:48>(v2055)
  t114 = extract<47:40>(v2055)
  t115 = extract<39:32>(v2055)
  t116 = extract<31:24>(v2055)
  t117 = extract<23:16>(v2055)
  t118 = extract<15:8>(v2055)
  t119 = extract<63:56>(v2057)
  t120 = extract<55:48>(v2057)
  t121 = extract<47:40>(v2057)
  t122 = extract<39:32>(v2057)
  t123 = extract<31:24>(v2057)
  t124 = extract<23:16>(v2057)
  t125 = extract<15:8>(v2057)
  t126 = extract<63:56>(v2403)
  t127 = extract<55:48>(v2403)
  t128 = extract<47:40>(v2403)
  t129 = extract<39:32>(v2403)
  t130 = extract<31:24>(v2403)
  t131 = extract<23:16>(v2403)
  t132 = extract<15:8>(v2403)
  t133 = extract<63:56>(v2059)
  t134 = extract<55:48>(v2059)
  t135 = extract<47:40>(v2059)
  t136 = extract<39:32>(v2059)
  t137 = extract<31:24>(v2059)
  t138 = extract<23:16>(v2059)
  t139 = extract<15:8>(v2059)
  t140 = extract<63:56>(v2049)
  t141 = extract<55:48>(v2049)
  t142 = extract<47:40>(v2049)
  t143 = extract<39:32>(v2049)
  t144 = extract<31:24>(v2049)
  t145 = extract<23:16>(v2049)
  t146 = extract<15:8>(v2049)
  t147 = extract<63:56>(v2805)
  t148 = extract<55:48>(v2805)
  t149 = extract<47:40>(v2805)
  t150 = extract<39:32>(v2805)
  t151 = extract<31:24>(v2805)
  t152 = extract<23:16>(v2805)
  t153 = extract<15:8>(v2805)
  t154 = extract<63:56>(v2818)
  t155 = extract<55:48>(v2818)
  t156 = extract<47:40>(v2818)
  t157 = extract<39:32>(v2818)
  t158 = extract<31:24>(v2818)
  t159 = extract<23:16>(v2818)
  t160 = extract<15:8>(v2818)
  t161 = extract<63:56>(v2981)
  t162 = extract<55:48>(v2981)
  t163 = extract<47:40>(v2981)
  t164 = extract<39:32>(v2981)
  t165 = extract<31:24>(v2981)
  t166 = extract<23:16>(v2981)
  t167 = extract<15:8>(v2981)
  t168 = extract<63:56>(v2994)
  t169 = extract<55:48>(v2994)
  t170 = extract<47:40>(v2994)
  t171 = extract<39:32>(v2994)
  t172 = extract<31:24>(v2994)
  t173 = extract<23:16>(v2994)
  t174 = extract<15:8>(v2994)
  t175 = extract<63:56>(v3024)
  t176 = extract<55:48>(v3024)
  t177 = extract<47:40>(v3024)
  t178 = extract<39:32>(v3024)
  t179 = extract<31:24>(v3024)
  t180 = extract<23:16>(v3024)
  t181 = extract<15:8>(v3024)
  t182 = extract<63:56>(v3037)
  t183 = extract<55:48>(v3037)
  t184 = extract<47:40>(v3037)
  t185 = extract<39:32>(v3037)
  t186 = extract<31:24>(v3037)
  t187 = extract<23:16>(v3037)
  t188 = extract<15:8>(v3037)
  t189 = extract<63:56>(v3050)
  t190 = extract<55:48>(v3050)
  t191 = extract<47:40>(v3050)
  t192 = extract<39:32>(v3050)
  t193 = extract<31:24>(v3050)
  t194 = extract<23:16>(v3050)
  t195 = extract<15:8>(v3050)
  t196 = extract<63:56>(v3207)
  t197 = extract<55:48>(v3207)
  t198 = extract<47:40>(v3207)
  t199 = extract<39:32>(v3207)
  t200 = extract<31:24>(v3207)
  t201 = extract<23:16>(v3207)
  t202 = extract<15:8>(v3207)
  t203 = extract<63:56>(v3267)
  t204 = extract<55:48>(v3267)
  t205 = extract<47:40>(v3267)
  t206 = extract<39:32>(v3267)
  t207 = extract<31:24>(v3267)
  t208 = extract<23:16>(v3267)
  t209 = extract<15:8>(v3267)
  t210 = extract<63:56>(v6723)
  t211 = extract<55:48>(v6723)
  t212 = extract<47:40>(v6723)
  t213 = extract<39:32>(v6723)
  t214 = extract<31:24>(v6723)
  t215 = extract<23:16>(v6723)
  t216 = extract<15:8>(v6723)
  t217 = extract<31:0>(v7216)
  t218 = (v7241 & 0x3fffffff)
  t219 = (v7226 & 0x3fffffff)
  t220 = extract<31:0>(v7271)
  t221 = (v7278 & 0x3fffffff)
  t222 = -(v7252)
  t223 = (v7300 & 0x3fffffff)
  t224 = -(extract<31:0>(v7343))
  t225 = (0x3fffffff & v7371)
  t226 = extract<63:56>(v7402)
  t227 = extract<55:48>(v7402)
  t228 = extract<47:40>(v7402)
  t229 = extract<39:32>(v7402)
  t230 = extract<31:24>(v7402)
  t231 = extract<23:16>(v7402)
  t232 = extract<15:8>(v7402)
  t233 = (v7380 - v7355)
  t234 = extract<63:56>(v7521)
  t235 = extract<55:48>(v7521)
  t236 = extract<47:40>(v7521)
  t237 = extract<39:32>(v7521)
  t238 = extract<31:24>(v7521)
  t239 = extract<23:16>(v7521)
  t240 = extract<15:8>(v7521)
  t241 = extract<63:56>(v6934)
  t242 = extract<55:48>(v6934)
  t243 = extract<47:40>(v6934)
  t244 = extract<39:32>(v6934)
  t245 = extract<31:24>(v6934)
  t246 = extract<23:16>(v6934)
  t247 = extract<15:8>(v6934)
  t248 = extract<63:56>(v7204)
  t249 = extract<55:48>(v7204)
  t250 = extract<47:40>(v7204)
  t251 = extract<39:32>(v7204)
  t252 = extract<31:24>(v7204)
  t253 = extract<23:16>(v7204)
  t254 = extract<15:8>(v7204)
  t255 = (v7303 + extract<31:0>(v7343))
  t256 = -(v7571)
  t257 = (v7580 & 0x3fffffff)
  t258 = (v7417 - ((((((~(v7337) & ~(v7341)) == 1) ? 0x1 : 0x0) & ((v7594 == 1) ? 0x1 : 0x0)) | (((~(v7500) & ~(v7504)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7402)))
  t259 = zext<?>(v7653)
  t260 = extract<63:56>(v8032)
  t261 = extract<55:48>(v8032)
  t262 = extract<47:40>(v8032)
  t263 = extract<39:32>(v8032)
  t264 = extract<31:24>(v8032)
  t265 = extract<23:16>(v8032)
  t266 = extract<15:8>(v8032)
  t267 = extract<63:56>(v8063)
  t268 = extract<55:48>(v8063)
  t269 = extract<47:40>(v8063)
  t270 = extract<39:32>(v8063)
  t271 = extract<31:24>(v8063)
  t272 = extract<23:16>(v8063)
  t273 = extract<15:8>(v8063)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14023efb3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b24b4e: mov rbp, rsp
    rbp = v2770;

    // 0x141b24b58: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b24b63: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141b24b6c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141b24b7e: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141b24b86: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141b24bad: mov r11, rcx
    r11 = v2874;

    // 0x141b24bb7: mov rsi, rcx
    rsi = v2878;

    // 0x141b24bbd: mov rax, rsi
    rax = v2882;

    // 0x141b24bd7: add rdx, rdi
    rdx = v2914;

    // 0x141b24bfe: mov r8, rax
    r8 = v2960;

    // 0x141b24c08: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141b24c11: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141b24c1d: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141b24c25: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141b24c34: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141b24c3c: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x141b24c4b: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141b24c5a: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141b24c8b: mov r14, qword ptr [r12 + 0xe8]
    r14 = v2051;

    // 0x141b24c93: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2049;

    // 0x141b24cb6: mov rdi, rsi
    rdi = v2882;

    // 0x141b24cd0: add rdx, r8
    rdx = v3150;

    // 0x141b24cfb: add r14, r8
    r14 = v3100;

    // 0x141b24d2d: add rbx, r8
    rbx = t1;

    // 0x141b24d96: mov rdi, rsi
    rdi = v2882;

    // 0x141b24db0: add rdx, r8
    rdx = v3413;

    // 0x141b24ddd: mov rdi, rsi
    rdi = v2882;

    // 0x141b24df7: add rdx, r8
    rdx = v3488;

    // 0x141b24e3b: add rdx, rdi
    rdx = v3561;

    // 0x141b24e67: mov rdi, r9
    rdi = v3007;

    // 0x141b24e81: mov rbx, r11
    rbx = v2876;

    // 0x141b24ea8: mov r11, rdi
    r11 = v3677;

    // 0x141b24eab: mov rdx, r13
    rdx = v2844;

    // 0x141b24ec1: sub rdi, rsi
    rdi = v3700;

    // 0x141b24ed5: add r8, rsi
    r8 = v3640;

    // 0x141b24eeb: lea rsi, [r8 + rbp]
    rsi = v2782;

    // 0x141b24f22: mov r15, rdi
    r15 = v3755;

    // 0x141b24f43: mov rdx, r9
    rdx = v3007;

    // 0x141b24f46: sub rdx, rax
    rdx = t2;

    // 0x141b24f49: add rdx, rcx
    rdx = t3;

    // 0x141b24f56: add rcx, rdx
    rcx = t4;

    // 0x141b24f6a: mov r8, r13
    r8 = v2844;

    // 0x141b24f74: mov rsi, r13
    rsi = v2844;

    // 0x141b24f77: sub rsi, rax
    rsi = t5;

    // 0x141b24f7a: add rdx, rsi
    rdx = t6;

    // 0x141b24f7d: sub rdx, rcx
    rdx = v3911;

    // 0x141b24f8a: add rdi, rdx
    rdi = t7;

    // 0x141b24f9a: add rdx, rsi
    rdx = t8;

    // 0x141b24f9d: add rax, rcx
    rax = v3022;

    // 0x141b24fa0: sub rdx, rcx
    rdx = v3946;

    // 0x141b24fa7: add rax, rdi
    rax = v3954;

    // 0x141b24faa: sub rdx, rdi
    rdx = v3962;

    // 0x141b24fb7: add rcx, rdx
    rcx = t9;

    // 0x141b24fcc: mov r13, r10
    r13 = v2846;

    // 0x141b24ff3: add rsi, rax
    rsi = v4010;

    // 0x141b2502e: sub rax, rcx
    rax = v4107;

    // 0x141b25041: add rsi, rcx
    rsi = v4133;

    // 0x141b25044: mov r8, r15
    r8 = v3812;

    // 0x141b25052: add rsi, rdx
    rsi = v4141;

    // 0x141b25090: mov rcx, r9
    rcx = v3007;

    // 0x141b25093: mov r15, rdi
    r15 = v4004;

    // 0x141b25096: sub rcx, rdi
    rcx = v4223;

    // 0x141b250a0: sub rcx, rax
    rcx = v4227;

    // 0x141b250b6: add rax, rdi
    rax = v4004;

    // 0x141b250bd: add rax, rdx
    rax = v4288;

    // 0x141b250c0: sub rsi, rdx
    rsi = v4272;

    // 0x141b250d4: add rcx, rax
    rcx = v4292;

    // 0x141b250e8: mov rdx, rdi
    rdx = v4004;

    // 0x141b250eb: xor rdx, rax
    rdx = v4341;

    // 0x141b250f2: mov rcx, rdx
    rcx = v4352;

    // 0x141b250f9: mov rsi, rdx
    rsi = v4352;

    // 0x141b2510d: mov r8, r15
    r8 = v4225;

    // 0x141b25110: xor r8, rdi
    r8 = v4381;

    // 0x141b25117: mov rcx, r8
    rcx = v4392;

    // 0x141b2511e: mov r9, r8
    r9 = v4392;

    // 0x141b25140: mov rdi, r15
    rdi = v4225;

    // 0x141b25143: xor rdi, rdx
    rdi = v4443;

    // 0x141b2514a: mov rcx, rdi
    rcx = v4454;

    // 0x141b25151: mov rax, rdi
    rax = v4454;

    // 0x141b2516f: mov rdi, r15
    rdi = v4225;

    // 0x141b25172: xor rdi, rdx
    rdi = v4501;

    // 0x141b25179: mov rcx, rdi
    rcx = v4512;

    // 0x141b25180: mov r8, rdi
    r8 = v4512;

    // 0x141b251d7: mov r8, r15
    r8 = v4225;

    // 0x141b251da: xor r8, rdi
    r8 = v4621;

    // 0x141b251e1: mov rcx, r8
    rcx = v4632;

    // 0x141b251e8: mov r9, r8
    r9 = v4632;

    // 0x141b251ef: shr r9, cl
    r9 = v4647;

    // 0x141b2520f: mov r9, rsi
    r9 = v4696;

    // 0x141b2521c: mov r8, r14
    r8 = v3779;

    // 0x141b2521f: xor r8, rsi
    r8 = v4700;

    // 0x141b25226: mov rcx, r8
    rcx = v4711;

    // 0x141b2522d: mov rdi, r8
    rdi = v4711;

    // 0x141b2524f: mov rsi, r14
    rsi = v3779;

    // 0x141b25252: xor rsi, rdx
    rsi = v4769;

    // 0x141b25259: mov rcx, rsi
    rcx = v4780;

    // 0x141b25260: mov r8, rsi
    r8 = v4780;

    // 0x141b25293: sub rsi, r11
    rsi = v4866;

    // 0x141b252bf: mov rdi, r14
    rdi = v3779;

    // 0x141b252c2: mov rax, r14
    rax = v3779;

    // 0x141b252c5: xor rdi, rdx
    rdi = v4915;

    // 0x141b252cc: mov rcx, rdi
    rcx = v4928;

    // 0x141b252d3: mov r9, rdi
    r9 = v4928;

    // 0x141b25306: mov rdi, rax
    rdi = v4919;

    // 0x141b2530d: xor rdi, rdx
    rdi = v4991;

    // 0x141b25314: mov rcx, rdi
    rcx = v5013;

    // 0x141b2531b: mov r9, rdi
    r9 = v5013;

    // 0x141b25359: xor rax, rdi
    rax = v5104;

    // 0x141b25360: mov rcx, rax
    rcx = v5113;

    // 0x141b25367: mov r10, rax
    r10 = v5113;

    // 0x141b25382: add rsi, r11
    rsi = v4820;

    // 0x141b25385: mov rax, r10
    rax = v5153;

    // 0x141b25388: sub rax, rsi
    rax = v5179;

    // 0x141b253b2: mov r8, r15
    r8 = v4225;

    // 0x141b253b5: xor r8, rdx
    r8 = v5223;

    // 0x141b253bc: mov rcx, r8
    rcx = v5234;

    // 0x141b253c3: mov rax, r8
    rax = v5234;

    // 0x141b253cd: add r12, rsi
    r12 = v5171;

    // 0x141b253e1: mov r8, r15
    r8 = v4225;

    // 0x141b253e4: xor r8, rdx
    r8 = v5282;

    // 0x141b253eb: mov rcx, r8
    rcx = v5293;

    // 0x141b253f2: mov rsi, r8
    rsi = v5293;

    // 0x141b25403: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3679;

    // 0x141b2541a: sub r8, r12
    r8 = v5344;

    // 0x141b25453: mov rdx, r15
    rdx = v4225;

    // 0x141b25456: xor rdx, rax
    rdx = v5416;

    // 0x141b2545d: mov rcx, rdx
    rcx = v5427;

    // 0x141b25464: mov r9, rdx
    r9 = v5427;

    // 0x141b2549e: mov rdx, r15
    rdx = v4225;

    // 0x141b254a8: xor rdx, rax
    rdx = v5500;

    // 0x141b254af: mov rcx, rdx
    rcx = v5522;

    // 0x141b254b6: mov r10, rdx
    r10 = v5522;

    // 0x141b254f9: xor r15, rax
    r15 = v5621;

    // 0x141b25500: mov rcx, r15
    rcx = v5630;

    // 0x141b25507: mov r10, r15
    r10 = v5630;

    // 0x141b25522: mov rax, r10
    rax = v5670;

    // 0x141b25525: sub rax, r12
    rax = v5688;

    // 0x141b25528: sub rax, r8
    rax = v5690;

    // 0x141b25542: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3009;

    // 0x141b25549: mov rdx, r14
    rdx = v5718;

    // 0x141b2554c: xor rdx, rax
    rdx = v5716;

    // 0x141b25553: mov rcx, rdx
    rcx = v5729;

    // 0x141b2555a: mov r15, rdx
    r15 = v5729;

    // 0x141b25561: shr r15, cl
    r15 = v5744;

    // 0x141b25571: mov r11, r14
    r11 = v5718;

    // 0x141b25574: xor r11, r10
    r11 = v5765;

    // 0x141b2557b: mov rcx, r11
    rcx = v5776;

    // 0x141b25582: mov rdx, r11
    rdx = v5776;

    // 0x141b255a4: mov r10, r14
    r10 = v5718;

    // 0x141b255a7: xor r10, rax
    r10 = v5827;

    // 0x141b255ae: mov rcx, r10
    rcx = v5838;

    // 0x141b255b5: mov r11, r10
    r11 = v5838;

    // 0x141b255f4: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3812;

    // 0x141b255fe: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2846;

    // 0x141b25609: add rdx, r12
    rdx = v5263;

    // 0x141b25616: sub rax, rdx
    rax = v5950;

    // 0x141b25639: mov r11, r14
    r11 = v5718;

    // 0x141b2563c: mov rsi, r14
    rsi = v5718;

    // 0x141b2563f: xor r11, r10
    r11 = v5986;

    // 0x141b25646: mov rcx, r11
    rcx = v5999;

    // 0x141b2564d: mov r14, r11
    r14 = v5999;

    // 0x141b25690: xor rsi, r9
    rsi = v6087;

    // 0x141b25697: mov rcx, rsi
    rcx = v6096;

    // 0x141b2569e: mov r11, rsi
    r11 = v6096;

    // 0x141b256b9: mov rcx, r11
    rcx = v6136;

    // 0x141b256bc: sub rcx, r12
    rcx = v6154;

    // 0x141b256bf: sub rcx, r8
    rcx = v6156;

    // 0x141b256c2: sub rcx, rdi
    rcx = v6164;

    // 0x141b256c5: sub rcx, rax
    rcx = v6172;

    // 0x141b256d5: add rdx, qword ptr [rbp - 0xd0]
    rdx = v2792;

    // 0x141b256dc: add rdx, rax
    rdx = v6198;

    // 0x141b256f0: add rax, rsi
    rax = v6216;

    // 0x141b256fa: mov r13, qword ptr [rbp - 0x18]
    r13 = v2805;

    // 0x141b256fe: mov rax, qword ptr [rbp - 0x10]
    rax = v2981;

    // 0x141b25702: sub r13, rax
    r13 = t10;

    // 0x141b2570a: add r13, rax
    r13 = v6249;

    // 0x141b2570d: mov r11, rbx
    r11 = v5931;

    // 0x141b25719: mov rax, qword ptr [rbp - 0x60]
    rax = v4919;

    // 0x141b2572a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4225;

    // 0x141b25731: mov rcx, r15
    rcx = v6301;

    // 0x141b25737: add rcx, rcx
    rcx = v6305;

    // 0x141b2573a: lea rsi, [r15 + rdi]
    rsi = v6299;

    // 0x141b2573e: mov r8, rsi
    r8 = v6320;

    // 0x141b25741: sub rsi, rcx
    rsi = v6320;

    // 0x141b25762: mov rcx, rax
    rcx = v6292;

    // 0x141b25765: sub rcx, r13
    rcx = t11;

    // 0x141b25768: mov r14, qword ptr [rbp - 0x58]
    r14 = v4848;

    // 0x141b25770: lea rax, [rcx + r13]
    rax = v6263;

    // 0x141b25774: sub rbx, rax
    rbx = t12;

    // 0x141b25777: mov r12, qword ptr [rbp - 0x98]
    r12 = v5201;

    // 0x141b25782: mov rdx, r15
    rdx = v6301;

    // 0x141b25789: mov r9, r15
    r9 = v6301;

    // 0x141b257ba: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2844;

    // 0x141b257c1: mov rdi, r10
    rdi = v6481;

    // 0x141b257c4: sub rdi, r13
    rdi = t13;

    // 0x141b257db: add rdi, rsi
    rdi = t14;

    // 0x141b257de: sub rdi, rcx
    rdi = v6513;

    // 0x141b257ef: sub rdx, rax
    rdx = t15;

    // 0x141b257f2: sub rdx, rbx
    rdx = v6535;

    // 0x141b257f5: mov r11, qword ptr [rbp - 0x48]
    r11 = v5354;

    // 0x141b257fd: sub rcx, rax
    rcx = t16;

    // 0x141b25800: sub rcx, rbx
    rcx = v6557;

    // 0x141b25803: sub rcx, rdx
    rcx = v6565;

    // 0x141b25806: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5905;

    // 0x141b25811: sub rdi, rbx
    rdi = v6521;

    // 0x141b25814: sub rdi, rdx
    rdi = v6587;

    // 0x141b25817: sub rdi, rcx
    rdi = v6595;

    // 0x141b25824: add rdi, r8
    rdi = t17;

    // 0x141b25827: mov r13, qword ptr [rbp - 0x88]
    r13 = v5960;

    // 0x141b25840: sub r8, rax
    r8 = t18;

    // 0x141b25843: sub r8, rbx
    r8 = v6633;

    // 0x141b25846: sub r8, rdx
    r8 = v6641;

    // 0x141b25849: sub r8, rcx
    r8 = v6649;

    // 0x141b2584c: sub r8, rdi
    r8 = v6657;

    // 0x141b25859: add r9, r8
    r9 = t19;

    // 0x141b2585c: mov r8, rbx
    r8 = v6382;

    // 0x141b2585f: add r8, rax
    r8 = v6370;

    // 0x141b25862: add r8, rdx
    r8 = v6685;

    // 0x141b25865: add r8, rcx
    r8 = v6693;

    // 0x141b25868: add r8, rdi
    r8 = v6701;

    // 0x141b2586b: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6069;

    // 0x141b25873: add r8, r9
    r8 = v6709;

    // 0x141b2587a: mov rax, qword ptr [rbp - 0xc8]
    rax = v3037;

    // 0x141b25881: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2818;

    // 0x141b25885: sub rdi, rax
    rdi = t20;

    // 0x141b25888: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4740;

    // 0x141b25890: or r12, r14
    r12 = v6364;

    // 0x141b25897: lea rcx, [rdx + rax]
    rcx = v6742;

    // 0x141b2589b: mov r8, qword ptr [rbp - 0x30]
    r8 = v2831;

    // 0x141b2589f: mov rax, r8
    rax = v6780;

    // 0x141b258a2: sub rax, rcx
    rax = t21;

    // 0x141b258a9: add rdx, rax
    rdx = v6792;

    // 0x141b258ac: sub rdi, rdx
    rdi = v6746;

    // 0x141b258af: mov rdx, r15
    rdx = v6301;

    // 0x141b258b2: sub rdx, rcx
    rdx = t22;

    // 0x141b258c3: sub r9, rcx
    r9 = t22;

    // 0x141b258c6: add rcx, rax
    rcx = v6778;

    // 0x141b258c9: sub rdx, rax
    rdx = v6814;

    // 0x141b258cc: sub r9, rax
    r9 = v6828;

    // 0x141b258cf: or rsi, r11
    rsi = v6551;

    // 0x141b258d2: mov rax, rdi
    rax = v6804;

    // 0x141b258d9: mov r14, rsi
    r14 = v6860;

    // 0x141b258e0: add rcx, rax
    rcx = v6836;

    // 0x141b258e3: sub rdx, rax
    rdx = v6844;

    // 0x141b258e6: sub r9, rax
    r9 = v6852;

    // 0x141b258ed: add rcx, rdx
    rcx = v6886;

    // 0x141b258f0: sub r9, rdx
    r9 = v6902;

    // 0x141b258f7: add r9, rcx
    r9 = v6914;

    // 0x141b25904: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2846;

    // 0x141b2590b: mov rdx, r8
    rdx = v6780;

    // 0x141b2591e: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5594;

    // 0x141b25930: mov rdi, rbx
    rdi = v6717;

    // 0x141b25933: mov r15, rbx
    r15 = v6717;

    // 0x141b25936: or rdi, r13
    rdi = v6621;

    // 0x141b25939: mov r8, rdi
    r8 = v6990;

    // 0x141b25959: or rdx, r8
    rdx = v7042;

    // 0x141b2595c: imul rdx, rcx
    rdx = v6965;

    // 0x141b25974: mov rdx, r14
    rdx = v6873;

    // 0x141b25977: mov r8, qword ptr [rbp - 0x38]
    r8 = v2994;

    // 0x141b259a5: mov rdi, r10
    rdi = v6481;

    // 0x141b259ac: sub rdi, r8
    rdi = t23;

    // 0x141b259af: add rdi, qword ptr [rbp - 0xd8]
    rdi = t24;

    // 0x141b259c0: add rdi, rsi
    rdi = t25;

    // 0x141b259c3: add rax, r8
    rax = v7086;

    // 0x141b259c6: add rdi, rcx
    rdi = v7130;

    // 0x141b259c9: sub rcx, r8
    rcx = t26;

    // 0x141b259cc: add rcx, rdx
    rcx = t27;

    // 0x141b259d3: add rax, rdi
    rax = v7138;

    // 0x141b259d6: sub rcx, rdi
    rcx = v7162;

    // 0x141b259e3: add r10, rcx
    r10 = t28;

    // 0x141b259ea: add r10, rax
    r10 = v7174;

    // 0x141b259ed: mov r13, qword ptr [rbp - 0x60]
    r13 = v4919;

    // 0x141b259f4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3050;

    // 0x141b259f8: or eax, ecx
    rax = t29;

    // 0x141b259fa: lea r8d, [rcx + r13]
    r8 = t30;

    // 0x141b259fe: mov ebx, r8d
    rbx = t30;

    // 0x141b25a09: mov eax, ecx
    rax = t31;

    // 0x141b25a0b: and eax, esi
    rax = t32;

    // 0x141b25a0d: and ebx, esi
    rbx = t33;

    // 0x141b25a12: mov rdi, rcx
    rdi = v7216;

    // 0x141b25a15: mov r12, rcx
    r12 = v7216;

    // 0x141b25a18: shr rdi, 0x1e
    rdi = t34;

    // 0x141b25a1c: mov r15d, edi
    r15 = t35;

    // 0x141b25a1f: and r15d, esi
    r15 = t36;

    // 0x141b25a22: mov rcx, r13
    rcx = v7212;

    // 0x141b25a25: mov r11, r13
    r11 = v7212;

    // 0x141b25a2c: lea r14d, [rcx + rdi]
    r14 = t37;

    // 0x141b25a30: or edi, ecx
    rdi = t38;

    // 0x141b25a3f: seta r13b
    r13 = t39;

    // 0x141b25a43: add r14d, edx
    r14 = t37;

    // 0x141b25a46: mov ebx, r14d
    rbx = t37;

    // 0x141b25a49: and ebx, esi
    rbx = t40;

    // 0x141b25a4e: sub r14d, r13d
    r14 = t41;

    // 0x141b25a51: and esi, r14d
    rsi = t42;

    // 0x141b25a54: shl r14, 0x1e
    r14 = t43;

    // 0x141b25a58: or r8, r14
    r8 = v7388;

    // 0x141b25a5b: shr r12, 0x3c
    r12 = t44;

    // 0x141b25a63: mov rax, r11
    rax = v7291;

    // 0x141b25a6d: or r14b, r12b
    r14 = t45;

    // 0x141b25a81: mov r15, qword ptr [rbp - 0x120]
    r15 = v4166;

    // 0x141b25a88: mov r11, qword ptr [rbp - 0x118]
    r11 = v4322;

    // 0x141b25aa5: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6228;

    // 0x141b25aac: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x141b25ab7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6723;

    // 0x141b25ac5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7065;

    // 0x141b25ad6: seta cl
    rcx = t46;

    // 0x141b25ad9: add edi, r13d
    rdi = t47;

    // 0x141b25adc: neg edi
    rdi = t48;

    // 0x141b25ae4: sete bl
    rbx = t49;

    // 0x141b25ae7: add al, byte ptr [rbp - 0x68]
    rax = t50;

    // 0x141b25aea: add al, dl
    rax = t50;

    // 0x141b25aec: and r13b, bl
    r13 = t51;

    // 0x141b25aef: or r13b, cl
    r13 = t52;

    // 0x141b25af2: add r13b, r14b
    r13 = t53;

    // 0x141b25af5: sub al, r13b
    rax = t54;

    // 0x141b25b02: and rcx, r8
    rcx = t55;

    // 0x141b25b05: movzx eax, al
    rax = t56;

    // 0x141b25b08: shl rax, 0x3c
    rax = t57;

    // 0x141b25b0c: or rcx, rax
    rcx = t58;

    // 0x141b25b19: imul rax, rcx
    rax = t59;

    // 0x141b25b1d: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3188;

    // 0x141b25b24: add rcx, rdx
    rcx = v7664;

    // 0x141b25b27: add rax, rdx
    rax = v7673;

    // 0x141b25b34: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3009;

    // 0x141b25b3f: mov rdi, qword ptr [rbp - 0x158]
    rdi = v2939;

    // 0x141b25b59: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6760;

    // 0x141b25b5d: mov rdi, rbx
    rdi = v7731;

    // 0x141b25b60: mov r9, qword ptr [rbp - 0x48]
    r9 = v5354;

    // 0x141b25b64: or rdi, r9
    rdi = v7735;

    // 0x141b25b6b: sub rdx, rdi
    rdx = v7713;

    // 0x141b25b76: sub rax, rcx
    rax = v7687;

    // 0x141b25b79: mov r13, qword ptr [rbp - 0x98]
    r13 = v5201;

    // 0x141b25b84: mov r15, qword ptr [rbp - 0x90]
    r15 = v5905;

    // 0x141b25b8f: sub rsi, rdi
    rsi = v7723;

    // 0x141b25b92: sub rsi, rdx
    rsi = v7788;

    // 0x141b25b95: mov r8, qword ptr [rbp - 0x30]
    r8 = v6990;

    // 0x141b25b9d: or r8, r9
    r8 = v7735;

    // 0x141b25ba0: or r8, r15
    r8 = v7782;

    // 0x141b25ba3: mov r9, qword ptr [rbp - 0x148]
    r9 = v3207;

    // 0x141b25baa: sub r9, rcx
    r9 = v7824;

    // 0x141b25bad: sub r9, rax
    r9 = v7826;

    // 0x141b25bb4: add rcx, qword ptr [rbp - 0x150]
    rcx = v3168;

    // 0x141b25bbb: add rcx, rax
    rcx = v7846;

    // 0x141b25bcb: add rax, r9
    rax = v7842;

    // 0x141b25bd6: add rdi, qword ptr [rbp - 0x168]
    rdi = v2960;

    // 0x141b25bdd: add rdi, rdx
    rdi = v7891;

    // 0x141b25be0: add rdi, rsi
    rdi = v7899;

    // 0x141b25beb: mov rcx, rbx
    rcx = v7731;

    // 0x141b25bee: mov r11, rbx
    r11 = v7731;

    // 0x141b25bf1: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3024;

    // 0x141b25c22: imul rcx, rsi
    rcx = t60;

    // 0x141b25c26: add rcx, rdx
    rcx = v7950;

    // 0x141b25c2e: add rax, rsi
    rax = v7930;

    // 0x141b25c31: add rax, rcx
    rax = v7966;

    // 0x141b25c34: sub rdx, rcx
    rdx = v7944;

    // 0x141b25c41: imul rcx, rsi
    rcx = t61;

    // 0x141b25c45: add rcx, rdx
    rcx = v7992;

    // 0x141b25c48: mov r10, qword ptr [rbp - 0x88]
    r10 = v5960;

    // 0x141b25c53: add rax, rdx
    rax = v7974;

    // 0x141b25c56: sub rcx, rdx
    rcx = v7996;

    // 0x141b25c59: mov r14, qword ptr [rbp - 0x80]
    r14 = v6069;

    // 0x141b25c61: add rcx, rax
    rcx = v8010;

    // 0x141b25c76: mov rax, qword ptr [rbp - 0xc8]
    rax = v3037;

    // 0x141b25c7d: imul rcx, rax
    rcx = t62;

    // 0x141b25c85: add rcx, rax
    rcx = v8053;

    // 0x141b25c88: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3076;

    // 0x141b25ca0: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3063;

    // 0x141b25cba: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3679;

    // 0x141b25cc1: mov rax, qword ptr [rbp - 0xb0]
    rax = v3812;

    // 0x141b25ccb: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3644;

    // 0x141b25d10: add rdx, rdi
    rdx = v8215;

    // 0x141b25d13: add rax, qword ptr [rbp - 0x190]
    rax = v3315;

    // 0x141b25d39: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v3267;

    // 0x141b25d40: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4740;

    // 0x141b25d48: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v3248;

    // 0x141b25d4f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4225;

    // 0x141b25d56: add r9, r8
    r9 = v8289;

    // 0x141b25d59: sub r9, rdi
    r9 = v8293;

    // 0x141b25d6a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4919;

    // 0x141b25d72: add rcx, r8
    rcx = v8289;

    // 0x141b25d75: add rax, r8
    rax = v8289;

    // 0x141b25d82: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3814;

    // 0x141b25d8d: add rsi, r8
    rsi = v8289;

    // 0x141b25d90: add rdx, r8
    rdx = v8289;

    // 0x141b25d93: sub rcx, rdi
    rcx = v8321;

    // 0x141b25d96: sub rax, rdi
    rax = v8329;

    // 0x141b25d99: sub rsi, rdi
    rsi = v8345;

    // 0x141b25d9c: sub rdx, rdi
    rdx = v8353;

    // 0x141b25d9f: add rdi, qword ptr [rbp - 0x1b8]
    rdi = v3228;

    // 0x141b25da6: sub rcx, r9
    rcx = v8361;

    // 0x141b25da9: sub rax, r9
    rax = v8369;

    // 0x141b25dac: sub rsi, r9
    rsi = v8377;

    // 0x141b25daf: sub rdx, r9
    rdx = v8385;

    // 0x141b25db2: add rdi, r9
    rdi = v8393;

    // 0x141b25db5: mov r8, qword ptr [rbp - 0x48]
    r8 = v5354;

    // 0x141b25dbd: sub rax, rcx
    rax = v8409;

    // 0x141b25dc0: sub rsi, rcx
    rsi = v8417;

    // 0x141b25dc3: sub rdx, rcx
    rdx = v8425;

    // 0x141b25dc6: add rdi, rcx
    rdi = v8433;

    // 0x141b25dcd: sub rsi, rax
    rsi = v8455;

    // 0x141b25dd0: sub rdx, rax
    rdx = v8463;

    // 0x141b25dd3: add rdi, rax
    rdi = v8471;

    // 0x141b25dda: sub rdx, rsi
    rdx = v8491;

    // 0x141b25ddd: add rdi, rsi
    rdi = v8499;

    // 0x141b25df1: add rax, rdx
    rax = v8529;

    // 0x141b25dfc: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4577;

    // 0x141b25e03: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5153;

    // 0x141b25e1e: add rax, rcx
    rax = v8560;

    // 0x141b25e21: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5670;

    // 0x141b25e3c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6136;

    // 0x141b25e46: sub rdx, rcx
    rdx = v8620;

    // 0x141b25e49: mov rsi, rdx
    rsi = v8628;

    // 0x141b25e60: add rax, rcx
    rax = v8648;

    // 0x141b25e74: add rcx, rdx
    rcx = v8666;

    // 0x141b25ea5: add rcx, rdx
    rcx = v8709;

    // 0x141b25ead: sub rdx, rcx
    rdx = v8705;

    // 0x141b25eba: add rsi, rdx
    rsi = v8731;

    // 0x141b25ec1: sub rdx, rsi
    rdx = v8723;

    // 0x141b25ece: add rdi, rdx
    rdi = v8753;

    // 0x141b25ed5: sub rdx, rdi
    rdx = v8745;

    // 0x141b25ee2: add r8, rdx
    r8 = v8775;

    // 0x141b25ee9: sub rdx, r8
    rdx = v8767;

    // 0x141b25ef6: add r9, rdx
    r9 = v8797;

    // 0x141b25efd: sub rdx, r9
    rdx = v8789;

    // 0x141b25f0a: add r10, rdx
    r10 = v8819;

    // 0x141b25f11: add rax, qword ptr [rbp - 0x170]
    rax = v3007;

    // 0x141b25f18: add rax, rcx
    rax = v8833;

    // 0x141b25f1b: add rax, rsi
    rax = v8841;

    // 0x141b25f1e: add rax, rdi
    rax = v8849;

    // 0x141b25f21: add rax, r8
    rax = v8857;

    // 0x141b25f24: add rax, r9
    rax = v8865;

    // 0x141b25f27: add rax, r10
    rax = v8873;

    // 0x141b25f45: pop rbp
    rbp = v2057;

    // 0x14044edf4: mov rsp, r12
    rsp = v7508;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7521;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6934;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7545;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7204;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7872;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7907;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8032;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8063;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8541;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044ee04: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t63;
    *(uint8_t*)0x7fff001fee4e = t64;
    *(uint8_t*)0x7fff001fee4d = t65;
    *(uint8_t*)0x7fff001fee4c = t66;
    *(uint8_t*)0x7fff001fee4b = t67;
    *(uint8_t*)0x7fff001fee4a = t68;
    *(uint8_t*)0x7fff001fee49 = t69;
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
    *(uint8_t*)0x7fff001fee77 = t70;
    *(uint8_t*)0x7fff001fee76 = t71;
    *(uint8_t*)0x7fff001fee75 = t72;
    *(uint8_t*)0x7fff001fee74 = t73;
    *(uint8_t*)0x7fff001fee73 = t74;
    *(uint8_t*)0x7fff001fee72 = t75;
    *(uint8_t*)0x7fff001fee71 = t76;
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
    *(uint8_t*)0x7fff001fee97 = t77;
    *(uint8_t*)0x7fff001fee96 = t78;
    *(uint8_t*)0x7fff001fee95 = t79;
    *(uint8_t*)0x7fff001fee94 = t80;
    *(uint8_t*)0x7fff001fee93 = t81;
    *(uint8_t*)0x7fff001fee92 = t82;
    *(uint8_t*)0x7fff001fee91 = t83;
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
    *(uint8_t*)0x7fff001feecf = t84;
    *(uint8_t*)0x7fff001feece = t85;
    *(uint8_t*)0x7fff001feecd = t86;
    *(uint8_t*)0x7fff001feecc = t87;
    *(uint8_t*)0x7fff001feecb = t88;
    *(uint8_t*)0x7fff001feeca = t89;
    *(uint8_t*)0x7fff001feec9 = t90;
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
    *(uint8_t*)0x7fff001fee27 = t91;
    *(uint8_t*)0x7fff001fee26 = t92;
    *(uint8_t*)0x7fff001fee25 = t93;
    *(uint8_t*)0x7fff001fee24 = t94;
    *(uint8_t*)0x7fff001fee23 = t95;
    *(uint8_t*)0x7fff001fee22 = t96;
    *(uint8_t*)0x7fff001fee21 = t97;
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
    *(uint8_t*)0x7fff001fef2f = t98;
    *(uint8_t*)0x7fff001fef2e = t99;
    *(uint8_t*)0x7fff001fef2d = t100;
    *(uint8_t*)0x7fff001fef2c = t101;
    *(uint8_t*)0x7fff001fef2b = t102;
    *(uint8_t*)0x7fff001fef2a = t103;
    *(uint8_t*)0x7fff001fef29 = t104;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t105;
    *(uint8_t*)0x7fff001fef3e = t106;
    *(uint8_t*)0x7fff001fef3d = t107;
    *(uint8_t*)0x7fff001fef3c = t108;
    *(uint8_t*)0x7fff001fef3b = t109;
    *(uint8_t*)0x7fff001fef3a = t110;
    *(uint8_t*)0x7fff001fef39 = t111;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t112;
    *(uint8_t*)0x7fff001fef46 = t113;
    *(uint8_t*)0x7fff001fef45 = t114;
    *(uint8_t*)0x7fff001fef44 = t115;
    *(uint8_t*)0x7fff001fef43 = t116;
    *(uint8_t*)0x7fff001fef42 = t117;
    *(uint8_t*)0x7fff001fef41 = t118;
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
    *(uint8_t*)0x7fff001fef67 = t119;
    *(uint8_t*)0x7fff001fef66 = t120;
    *(uint8_t*)0x7fff001fef65 = t121;
    *(uint8_t*)0x7fff001fef64 = t122;
    *(uint8_t*)0x7fff001fef63 = t123;
    *(uint8_t*)0x7fff001fef62 = t124;
    *(uint8_t*)0x7fff001fef61 = t125;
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
    *(uint8_t*)0x7fff001fef97 = t126;
    *(uint8_t*)0x7fff001fef96 = t127;
    *(uint8_t*)0x7fff001fef95 = t128;
    *(uint8_t*)0x7fff001fef94 = t129;
    *(uint8_t*)0x7fff001fef93 = t130;
    *(uint8_t*)0x7fff001fef92 = t131;
    *(uint8_t*)0x7fff001fef91 = t132;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t133;
    *(uint8_t*)0x7fff001fef9e = t134;
    *(uint8_t*)0x7fff001fef9d = t135;
    *(uint8_t*)0x7fff001fef9c = t136;
    *(uint8_t*)0x7fff001fef9b = t137;
    *(uint8_t*)0x7fff001fef9a = t138;
    *(uint8_t*)0x7fff001fef99 = t139;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t140;
    *(uint8_t*)0x7fff001fefb6 = t141;
    *(uint8_t*)0x7fff001fefb5 = t142;
    *(uint8_t*)0x7fff001fefb4 = t143;
    *(uint8_t*)0x7fff001fefb3 = t144;
    *(uint8_t*)0x7fff001fefb2 = t145;
    *(uint8_t*)0x7fff001fefb1 = t146;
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

    // 0x140484e83: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14023efc4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14023efd5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b24b4d: push rbp
    *(uint8_t*)0x7fff001fee37 = t119;
    *(uint8_t*)0x7fff001fee36 = t120;
    *(uint8_t*)0x7fff001fee35 = t121;
    *(uint8_t*)0x7fff001fee34 = t122;
    *(uint8_t*)0x7fff001fee33 = t123;
    *(uint8_t*)0x7fff001fee32 = t124;
    *(uint8_t*)0x7fff001fee31 = t125;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b24b5c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x1e;
    *(uint8_t*)0x7fff001fed66 = 0xd7;
    *(uint8_t*)0x7fff001fed65 = 0x71;
    *(uint8_t*)0x7fff001fed64 = 0x48;
    *(uint8_t*)0x7fff001fed63 = 0xe2;
    *(uint8_t*)0x7fff001fed62 = 0xe3;
    *(uint8_t*)0x7fff001fed61 = 0xe1;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x141b24b68: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t147;
    *(uint8_t*)0x7fff001fee1e = t148;
    *(uint8_t*)0x7fff001fee1d = t149;
    *(uint8_t*)0x7fff001fee1c = t150;
    *(uint8_t*)0x7fff001fee1b = t151;
    *(uint8_t*)0x7fff001fee1a = t152;
    *(uint8_t*)0x7fff001fee19 = t153;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x141b24b71: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t154;
    *(uint8_t*)0x7fff001fee0e = t155;
    *(uint8_t*)0x7fff001fee0d = t156;
    *(uint8_t*)0x7fff001fee0c = t157;
    *(uint8_t*)0x7fff001fee0b = t158;
    *(uint8_t*)0x7fff001fee0a = t159;
    *(uint8_t*)0x7fff001fee09 = t160;
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x141b24b7a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2831;

    // 0x141b24ba7: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb36f6fb73b73aaa6;

    // 0x141b24bea: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x97;
    *(uint8_t*)0x7fff001fecde = 0xe6;
    *(uint8_t*)0x7fff001fecdd = 0x21;
    *(uint8_t*)0x7fff001fecdc = 0x51;
    *(uint8_t*)0x7fff001fecdb = 0xcd;
    *(uint8_t*)0x7fff001fecda = 0xb9;
    *(uint8_t*)0x7fff001fecd9 = 0x81;
    *(uint64_t*)0x7fff001fecd8 = v2939;

    // 0x141b24c01: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xf2;
    *(uint64_t*)0x7fff001fecc8 = v2960;

    // 0x141b24c0d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t161;
    *(uint8_t*)0x7fff001fee26 = t162;
    *(uint8_t*)0x7fff001fee25 = t163;
    *(uint8_t*)0x7fff001fee24 = t164;
    *(uint8_t*)0x7fff001fee23 = t165;
    *(uint8_t*)0x7fff001fee22 = t166;
    *(uint8_t*)0x7fff001fee21 = t167;
    *(uint64_t*)0x7fff001fee20 = v2981;

    // 0x141b24c19: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t168;
    *(uint8_t*)0x7fff001fedfe = t169;
    *(uint8_t*)0x7fff001fedfd = t170;
    *(uint8_t*)0x7fff001fedfc = t171;
    *(uint8_t*)0x7fff001fedfb = t172;
    *(uint8_t*)0x7fff001fedfa = t173;
    *(uint8_t*)0x7fff001fedf9 = t174;
    *(uint64_t*)0x7fff001fedf8 = v2994;

    // 0x141b24c2d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3009;

    // 0x141b24c44: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t175;
    *(uint8_t*)0x7fff001fecb6 = t176;
    *(uint8_t*)0x7fff001fecb5 = t177;
    *(uint8_t*)0x7fff001fecb4 = t178;
    *(uint8_t*)0x7fff001fecb3 = t179;
    *(uint8_t*)0x7fff001fecb2 = t180;
    *(uint8_t*)0x7fff001fecb1 = t181;
    *(uint64_t*)0x7fff001fecb0 = v3024;

    // 0x141b24c53: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t182;
    *(uint8_t*)0x7fff001fed6e = t183;
    *(uint8_t*)0x7fff001fed6d = t184;
    *(uint8_t*)0x7fff001fed6c = t185;
    *(uint8_t*)0x7fff001fed6b = t186;
    *(uint8_t*)0x7fff001fed6a = t187;
    *(uint8_t*)0x7fff001fed69 = t188;
    *(uint64_t*)0x7fff001fed68 = v3037;

    // 0x141b24c62: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t189;
    *(uint8_t*)0x7fff001fedce = t190;
    *(uint8_t*)0x7fff001fedcd = t191;
    *(uint8_t*)0x7fff001fedcc = t192;
    *(uint8_t*)0x7fff001fedcb = t193;
    *(uint8_t*)0x7fff001fedca = t194;
    *(uint8_t*)0x7fff001fedc9 = t195;
    *(uint64_t*)0x7fff001fedc8 = v3050;

    // 0x141b24c6e: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3063;

    // 0x141b24c7d: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3076;

    // 0x141b24c84: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x141b24ca5: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf2;
    *(uint64_t*)0x7fff001ff030 = v2968;

    // 0x141b24ce0: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x55;
    *(uint8_t*)0x7fff001fece6 = 0x4c;
    *(uint8_t*)0x7fff001fece5 = 0x32;
    *(uint8_t*)0x7fff001fece4 = 0x58;
    *(uint8_t*)0x7fff001fece3 = 0x9f;
    *(uint8_t*)0x7fff001fece2 = 0x95;
    *(uint8_t*)0x7fff001fece1 = 0xa8;
    *(uint64_t*)0x7fff001fece0 = v3168;

    // 0x141b24cf4: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3188;

    // 0x141b24cfe: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t196;
    *(uint8_t*)0x7fff001fecee = t197;
    *(uint8_t*)0x7fff001feced = t198;
    *(uint8_t*)0x7fff001fecec = t199;
    *(uint8_t*)0x7fff001feceb = t200;
    *(uint8_t*)0x7fff001fecea = t201;
    *(uint8_t*)0x7fff001fece9 = t202;
    *(uint64_t*)0x7fff001fece8 = v3207;

    // 0x141b24d12: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x56;
    *(uint8_t*)0x7fff001fec7e = 0x39;
    *(uint8_t*)0x7fff001fec7d = 0xee;
    *(uint8_t*)0x7fff001fec7c = 0x2d;
    *(uint8_t*)0x7fff001fec7b = 0x7;
    *(uint8_t*)0x7fff001fec7a = 0x3c;
    *(uint8_t*)0x7fff001fec79 = 0xbb;
    *(uint64_t*)0x7fff001fec78 = v3228;

    // 0x141b24d26: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3248;

    // 0x141b24d30: mov qword ptr [rbp - 0x1a8], rbx
    *(uint8_t*)0x7fff001fec8f = t203;
    *(uint8_t*)0x7fff001fec8e = t204;
    *(uint8_t*)0x7fff001fec8d = t205;
    *(uint8_t*)0x7fff001fec8c = t206;
    *(uint8_t*)0x7fff001fec8b = t207;
    *(uint8_t*)0x7fff001fec8a = t208;
    *(uint8_t*)0x7fff001fec89 = t209;
    *(uint64_t*)0x7fff001fec88 = v3267;

    // 0x141b24d44: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0xd0;
    *(uint8_t*)0x7fff001fecbe = 0xc8;
    *(uint8_t*)0x7fff001fecbd = 0x83;
    *(uint8_t*)0x7fff001fecbc = 0x9f;
    *(uint8_t*)0x7fff001fecbb = 0x69;
    *(uint8_t*)0x7fff001fecba = 0x4c;
    *(uint8_t*)0x7fff001fecb9 = 0x2d;
    *(uint64_t*)0x7fff001fecb8 = v3288;

    // 0x141b24d5a: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3315;

    // 0x141b24d65: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3334;

    // 0x141b24d84: movdqu xmmword ptr [rdi + rdx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint128_t*)0x7fff001ff020 = 0x0;

    // 0x141b24dcc: mov dword ptr [r8 + rdx], edi
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x2;
    *(uint32_t*)0x7fff001ff048 = 0x2;

    // 0x141b24e13: mov dword ptr [r8 + rdx], edi
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint32_t*)0x7fff001ff040 = 0x0;

    // 0x141b24e57: mov dword ptr [rdi + rdx], esi
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x1;
    *(uint32_t*)0x7fff001ff038 = 0x1;

    // 0x141b24e8e: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x72103533ef215a45;

    // 0x141b24ea1: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x72103533ef215a46;

    // 0x141b24ee4: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x6956c731dda0507e;

    // 0x141b24f28: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3814;

    // 0x141b24f3c: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x3d;
    *(uint64_t*)0x7fff001fecc0 = v3007;

    // 0x141b24f6d: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v2844;

    // 0x141b25017: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3679;

    // 0x141b25047: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3812;

    // 0x141b25055: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x60;
    *(uint8_t*)0x7fff001fed16 = 0x9b;
    *(uint8_t*)0x7fff001fed15 = 0xca;
    *(uint8_t*)0x7fff001fed14 = 0xc9;
    *(uint8_t*)0x7fff001fed13 = 0x6;
    *(uint8_t*)0x7fff001fed12 = 0x2;
    *(uint8_t*)0x7fff001fed11 = 0x1;
    *(uint64_t*)0x7fff001fed10 = v4166;

    // 0x141b250d7: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4322;

    // 0x141b251b1: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0xb2;
    *(uint8_t*)0x7fff001fed06 = 0x55;
    *(uint8_t*)0x7fff001fed05 = 0xac;
    *(uint8_t*)0x7fff001fed04 = 0x71;
    *(uint8_t*)0x7fff001fed03 = 0xc0;
    *(uint8_t*)0x7fff001fed02 = 0x10;
    *(uint8_t*)0x7fff001fed01 = 0xf3;
    *(uint64_t*)0x7fff001fed00 = v4577;

    // 0x141b25208: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3b00aed63fd0b25d;

    // 0x141b2523a: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4740;

    // 0x141b25278: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x11;
    *(uint8_t*)0x7fff001fedf6 = 0xd8;
    *(uint8_t*)0x7fff001fedf5 = 0x7c;
    *(uint8_t*)0x7fff001fedf4 = 0xdb;
    *(uint8_t*)0x7fff001fedf3 = 0x99;
    *(uint8_t*)0x7fff001fedf2 = 0x7;
    *(uint8_t*)0x7fff001fedf1 = 0x49;
    *(uint64_t*)0x7fff001fedf0 = v2846;

    // 0x141b2527c: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3644;

    // 0x141b25285: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4848;

    // 0x141b252a9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xbdd65c28b664f736;

    // 0x141b252b2: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141b252f1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6652cdac7d6b9e7d;

    // 0x141b252f8: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141b25309: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4919;

    // 0x141b25343: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3601779d5b95be7f;

    // 0x141b2534c: mov dword ptr [rbp - 0x74], edi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x141b2537b: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x3;
    *(uint8_t*)0x7fff001fed0e = 0x14;
    *(uint8_t*)0x7fff001fed0d = 0x54;
    *(uint8_t*)0x7fff001fed0c = 0x69;
    *(uint8_t*)0x7fff001fed0b = 0x42;
    *(uint8_t*)0x7fff001fed0a = 0x8f;
    *(uint8_t*)0x7fff001fed09 = 0x77;
    *(uint64_t*)0x7fff001fed08 = v5153;

    // 0x141b2539d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5201;

    // 0x141b25420: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5354;

    // 0x141b2543a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xe0;
    *(uint8_t*)0x7fff001fed46 = 0xb1;
    *(uint8_t*)0x7fff001fed45 = 0x7e;
    *(uint8_t*)0x7fff001fed44 = 0x35;
    *(uint8_t*)0x7fff001fed43 = 0xa5;
    *(uint8_t*)0x7fff001fed42 = 0x88;
    *(uint8_t*)0x7fff001fed41 = 0x2d;
    *(uint64_t*)0x7fff001fed40 = v5387;

    // 0x141b25446: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x141b25485: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x9d;
    *(uint8_t*)0x7fff001fed4e = 0xfb;
    *(uint8_t*)0x7fff001fed4d = 0xcc;
    *(uint8_t*)0x7fff001fed4c = 0xea;
    *(uint8_t*)0x7fff001fed4b = 0xe0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0xca;
    *(uint64_t*)0x7fff001fed48 = v5476;

    // 0x141b25490: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141b254a1: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4225;

    // 0x141b254e2: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x57;
    *(uint8_t*)0x7fff001fed56 = 0x55;
    *(uint8_t*)0x7fff001fed55 = 0xcd;
    *(uint8_t*)0x7fff001fed54 = 0xfd;
    *(uint8_t*)0x7fff001fed53 = 0xc7;
    *(uint8_t*)0x7fff001fed52 = 0x48;
    *(uint8_t*)0x7fff001fed51 = 0x49;
    *(uint64_t*)0x7fff001fed50 = v5594;

    // 0x141b254ec: mov dword ptr [rbp - 0x6c], ebx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x141b2551b: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0xbe;
    *(uint8_t*)0x7fff001fed2e = 0xf6;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x5f;
    *(uint8_t*)0x7fff001fed2b = 0x1;
    *(uint8_t*)0x7fff001fed2a = 0xfb;
    *(uint8_t*)0x7fff001fed29 = 0xdf;
    *(uint64_t*)0x7fff001fed28 = v5670;

    // 0x141b255e9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5905;

    // 0x141b2561d: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5960;

    // 0x141b2566e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc81432330652914f;

    // 0x141b25682: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6069;

    // 0x141b256b2: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x14;
    *(uint8_t*)0x7fff001fed36 = 0xa5;
    *(uint8_t*)0x7fff001fed35 = 0xcc;
    *(uint8_t*)0x7fff001fed34 = 0xae;
    *(uint8_t*)0x7fff001fed33 = 0xfc;
    *(uint8_t*)0x7fff001fed32 = 0xd4;
    *(uint8_t*)0x7fff001fed31 = 0xdb;
    *(uint64_t*)0x7fff001fed30 = v6136;

    // 0x141b256f3: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xa2;
    *(uint8_t*)0x7fff001fed8e = 0x9b;
    *(uint8_t*)0x7fff001fed8d = 0x17;
    *(uint8_t*)0x7fff001fed8c = 0xc;
    *(uint8_t*)0x7fff001fed8b = 0x79;
    *(uint8_t*)0x7fff001fed8a = 0x29;
    *(uint8_t*)0x7fff001fed89 = 0x5a;
    *(uint64_t*)0x7fff001fed88 = v6228;

    // 0x141b2579a: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b257a4: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b257d4: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0xb1;
    *(uint8_t*)0x7fff001fed5e = 0x64;
    *(uint8_t*)0x7fff001fed5d = 0x29;
    *(uint8_t*)0x7fff001fed5c = 0x8e;
    *(uint8_t*)0x7fff001fed5b = 0xf4;
    *(uint8_t*)0x7fff001fed5a = 0x30;
    *(uint8_t*)0x7fff001fed59 = 0xd4;
    *(uint64_t*)0x7fff001fed58 = v6495;

    // 0x141b25876: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t210;
    *(uint8_t*)0x7fff001fee26 = t211;
    *(uint8_t*)0x7fff001fee25 = t212;
    *(uint8_t*)0x7fff001fee24 = t213;
    *(uint8_t*)0x7fff001fee23 = t214;
    *(uint8_t*)0x7fff001fee22 = t215;
    *(uint8_t*)0x7fff001fee21 = t216;
    *(uint64_t*)0x7fff001fee20 = v6723;

    // 0x141b25893: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6760;

    // 0x141b258dc: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6860;

    // 0x141b2593c: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6990;

    // 0x141b25970: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x60;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x4;
    *(uint64_t*)0x7fff001fee10 = v7065;

    // 0x141b259f8: or eax, ecx
    *(bytes<0>*)<sym> = t217;

    // 0x141b259fa: lea r8d, [rcx + r13]
    *(bytes<0>*)<sym> = t217;

    // 0x141b25a09: mov eax, ecx
    *(bytes<0>*)<sym> = t217;

    // 0x141b25a0b: and eax, esi
    *(bytes<0>*)<sym> = t218;

    // 0x141b25a0d: and ebx, esi
    *(bytes<0>*)<sym> = t219;

    // 0x141b25a1c: mov r15d, edi
    *(bytes<0>*)<sym> = t220;

    // 0x141b25a1f: and r15d, esi
    *(bytes<0>*)<sym> = t221;

    // 0x141b25a2c: lea r14d, [rcx + rdi]
    *(bytes<0>*)<sym> = t220;

    // 0x141b25a30: or edi, ecx
    *(bytes<0>*)<sym> = t220;

    // 0x141b25a34: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b25a3c: cmp r8d, ebx
    *(bytes<0>*)<sym> = t222;

    // 0x141b25a49: and ebx, esi
    *(bytes<0>*)<sym> = t223;

    // 0x141b25a4e: sub r14d, r13d
    *(bytes<0>*)<sym> = t224;

    // 0x141b25a51: and esi, r14d
    *(bytes<0>*)<sym> = t225;

    // 0x141b25a5f: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t226;
    *(uint8_t*)0x7fff001fedce = t227;
    *(uint8_t*)0x7fff001fedcd = t228;
    *(uint8_t*)0x7fff001fedcc = t229;
    *(uint8_t*)0x7fff001fedcb = t230;
    *(uint8_t*)0x7fff001fedca = t231;
    *(uint8_t*)0x7fff001fedc9 = t232;
    *(uint64_t*)0x7fff001fedc8 = v7402;

    // 0x141b25a70: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b25a8f: mov qword ptr [r12 + r15], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7454;

    // 0x141b25a95: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b25aa3: cmp esi, ebx
    *(bytes<0>*)<sym> = t233;

    // 0x141b25ab3: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xa2;
    *(uint8_t*)0x7fff001fee46 = 0x9b;
    *(uint8_t*)0x7fff001fee45 = 0x17;
    *(uint8_t*)0x7fff001fee44 = 0xc;
    *(uint8_t*)0x7fff001fee43 = 0x79;
    *(uint8_t*)0x7fff001fee42 = 0x29;
    *(uint8_t*)0x7fff001fee41 = 0x5a;
    *(uint64_t*)0x7fff001fee40 = v7506;

    // 0x141b25abb: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t234;
    *(uint8_t*)0x7fff001fee4e = t235;
    *(uint8_t*)0x7fff001fee4d = t236;
    *(uint8_t*)0x7fff001fee4c = t237;
    *(uint8_t*)0x7fff001fee4b = t238;
    *(uint8_t*)0x7fff001fee4a = t239;
    *(uint8_t*)0x7fff001fee49 = t240;
    *(uint64_t*)0x7fff001fee48 = v7521;

    // 0x141b25ac0: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t241;
    *(uint8_t*)0x7fff001fee76 = t242;
    *(uint8_t*)0x7fff001fee75 = t243;
    *(uint8_t*)0x7fff001fee74 = t244;
    *(uint8_t*)0x7fff001fee73 = t245;
    *(uint8_t*)0x7fff001fee72 = t246;
    *(uint8_t*)0x7fff001fee71 = t247;
    *(uint64_t*)0x7fff001fee70 = v6934;

    // 0x141b25ac9: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7545;

    // 0x141b25ace: mov qword ptr [r12 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t248;
    *(uint8_t*)0x7fff001feece = t249;
    *(uint8_t*)0x7fff001feecd = t250;
    *(uint8_t*)0x7fff001feecc = t251;
    *(uint8_t*)0x7fff001feecb = t252;
    *(uint8_t*)0x7fff001feeca = t253;
    *(uint8_t*)0x7fff001feec9 = t254;
    *(uint64_t*)0x7fff001feec8 = v7204;

    // 0x141b25ad9: add edi, r13d
    *(bytes<0>*)<sym> = t255;

    // 0x141b25adc: neg edi
    *(bytes<0>*)<sym> = t256;

    // 0x141b25ade: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t257;

    // 0x141b25b05: movzx eax, al
    *(bytes<0>*)<sym> = t258;
    *(bytes<0>*)<sym> = t259;

    // 0x141b25bce: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7872;

    // 0x141b25be3: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf2;
    *(uint64_t*)0x7fff001fef30 = v7907;

    // 0x141b25c64: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t260;
    *(uint8_t*)0x7fff001fef66 = t261;
    *(uint8_t*)0x7fff001fef65 = t262;
    *(uint8_t*)0x7fff001fef64 = t263;
    *(uint8_t*)0x7fff001fef63 = t264;
    *(uint8_t*)0x7fff001fef62 = t265;
    *(uint8_t*)0x7fff001fef61 = t266;
    *(uint64_t*)0x7fff001fef60 = v8032;

    // 0x141b25d21: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t267;
    *(uint8_t*)0x7fff001fef96 = t268;
    *(uint8_t*)0x7fff001fef95 = t269;
    *(uint8_t*)0x7fff001fef94 = t270;
    *(uint8_t*)0x7fff001fef93 = t271;
    *(uint8_t*)0x7fff001fef92 = t272;
    *(uint8_t*)0x7fff001fef91 = t273;
    *(uint64_t*)0x7fff001fef90 = v8063;

    // 0x141b25d29: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8232;

    // 0x141b25d31: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8240;

    // 0x141b25df4: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0xff;
    *(uint8_t*)0x7fff001fefb6 = 0xff;
    *(uint8_t*)0x7fff001fefb5 = 0xff;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0xff;
    *(uint8_t*)0x7fff001fefb2 = 0xff;
    *(uint8_t*)0x7fff001fefb1 = 0xff;
    *(uint64_t*)0x7fff001fefb0 = v8541;

    // 0x141b25e77: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xac;
    *(uint8_t*)0x7fff001fefde = 0xb9;
    *(uint8_t*)0x7fff001fefdd = 0xc6;
    *(uint8_t*)0x7fff001fefdc = 0xbb;
    *(uint8_t*)0x7fff001fefdb = 0x22;
    *(uint8_t*)0x7fff001fefda = 0x2c;
    *(uint8_t*)0x7fff001fefd9 = 0x89;
    *(uint64_t*)0x7fff001fefd8 = v8678;

    // 0x14044edf7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xed;
    *(uint64_t*)0x7fff001fee38 = 0x14044edfc;

    // 0x14044ee04: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xee;
    *(uint64_t*)0x7fff001feff8 = 0x14044ee08;

    // 0x1590: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = 0x70;
```
