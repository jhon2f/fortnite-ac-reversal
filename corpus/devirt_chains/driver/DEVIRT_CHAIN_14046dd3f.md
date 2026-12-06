# Devirtualized pseudocode — chain driver_14046dd3f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046dd3f` |
| seed | `0x1bcf115c6b0df848` |
| insns_emulated | `4000` |
| expected_insns | `1040` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb7c7aa88048898e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1027 |
| raw mem_writes | 6844 |
| stmts after lifting | 7871 |
| constant-only writes before fold | 7155 |
| constant-only writes after fold  | 7155 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 6502 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x86f0c741f7d68961
   rdx = 0xb7c7aa8804888278
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xb7c7aa88048898e8
```

## CSE common sub-expressions

```
    t1 = (v2974 * v2049)
    t2 = (v5276 ^ v5272)
    t3 = (v5278 * v5272)
    t4 = (v5289 >> 0x3c)
    t5 = (v5298 >> 0x20)
    t6 = (v5300 >> (zext<64>(extract<7:0>(v5291)) & 0x3f))
    t7 = (v5316 ^ v5314)
    t8 = (v5318 * v5314)
    t9 = (v5329 >> 0x3c)
   t10 = (v5338 >> 0x20)
   t11 = (v5340 >> (zext<64>(extract<7:0>(v5331)) & 0x3f))
   t12 = (v5307 ^ v5285)
   t13 = (v5354 * v5272)
   t14 = (v5347 ^ v5325)
   t15 = (v5365 * v5314)
   t16 = (v5372 ^ v5361)
   t17 = (v5383 ^ v5376)
   t18 = (v5394 ^ v5392)
   t19 = (v5396 * v5392)
   t20 = (v5407 >> 0x3c)
   t21 = (v5416 >> 0x20)
   t22 = (v5418 >> (zext<64>(extract<7:0>(v5409)) & 0x3f))
   t23 = (v5425 ^ v5403)
   t24 = (v5432 * v5392)
   t25 = (v5439 ^ v5361)
   t26 = (v5450 ^ v5443)
   t27 = (v5452 | v5385)
   t28 = (v5274 ^ v5466)
   t29 = (v5468 * v5466)
   t30 = (v5479 >> 0x3c)
   t31 = (v5488 >> 0x20)
   t32 = (v5490 >> (zext<64>(extract<7:0>(v5481)) & 0x3f))
   t33 = (v5497 ^ v5475)
   t34 = (v5504 * v5466)
   t35 = (v5511 ^ v5361)
   t36 = (v5522 ^ v5515)
   t37 = (v5524 | v5459)
   t38 = concat(0x0, ((v5565 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v5706)
   t40 = (v6329 - v6333)
   t41 = (v6335 + v6343)
   t42 = (v6351 * v6333)
   t43 = (v6387 + v6343)
   t44 = (v6552 * v6526)
   t45 = (v6526 * v6538)
   t46 = -(v3097)
   t47 = (v7354 - v7356)
   t48 = concat(extract<63:8>(v8090), 0x0)
   t49 = extract<63:56>(v2048)
   t50 = extract<55:48>(v2048)
   t51 = extract<47:40>(v2048)
   t52 = extract<39:32>(v2048)
   t53 = extract<31:24>(v2048)
   t54 = extract<23:16>(v2048)
   t55 = extract<15:8>(v2048)
   t56 = extract<63:56>(v2050)
   t57 = extract<55:48>(v2050)
   t58 = extract<47:40>(v2050)
   t59 = extract<39:32>(v2050)
   t60 = extract<31:24>(v2050)
   t61 = extract<23:16>(v2050)
   t62 = extract<15:8>(v2050)
   t63 = extract<63:56>(v2054)
   t64 = extract<55:48>(v2054)
   t65 = extract<47:40>(v2054)
   t66 = extract<39:32>(v2054)
   t67 = extract<31:24>(v2054)
   t68 = extract<23:16>(v2054)
   t69 = extract<15:8>(v2054)
   t70 = extract<63:56>(v2058)
   t71 = extract<55:48>(v2058)
   t72 = extract<47:40>(v2058)
   t73 = extract<39:32>(v2058)
   t74 = extract<31:24>(v2058)
   t75 = extract<23:16>(v2058)
   t76 = extract<15:8>(v2058)
   t77 = extract<63:56>(v2056)
   t78 = extract<55:48>(v2056)
   t79 = extract<47:40>(v2056)
   t80 = extract<39:32>(v2056)
   t81 = extract<31:24>(v2056)
   t82 = extract<23:16>(v2056)
   t83 = extract<15:8>(v2056)
   t84 = extract<63:56>(v2051)
   t85 = extract<55:48>(v2051)
   t86 = extract<47:40>(v2051)
   t87 = extract<39:32>(v2051)
   t88 = extract<31:24>(v2051)
   t89 = extract<23:16>(v2051)
   t90 = extract<15:8>(v2051)
   t91 = extract<63:56>(v2053)
   t92 = extract<55:48>(v2053)
   t93 = extract<47:40>(v2053)
   t94 = extract<39:32>(v2053)
   t95 = extract<31:24>(v2053)
   t96 = extract<23:16>(v2053)
   t97 = extract<15:8>(v2053)
   t98 = extract<63:56>(v2055)
   t99 = extract<55:48>(v2055)
  t100 = extract<47:40>(v2055)
  t101 = extract<39:32>(v2055)
  t102 = extract<31:24>(v2055)
  t103 = extract<23:16>(v2055)
  t104 = extract<15:8>(v2055)
  t105 = extract<63:56>(v2057)
  t106 = extract<55:48>(v2057)
  t107 = extract<47:40>(v2057)
  t108 = extract<39:32>(v2057)
  t109 = extract<31:24>(v2057)
  t110 = extract<23:16>(v2057)
  t111 = extract<15:8>(v2057)
  t112 = extract<63:56>(v2403)
  t113 = extract<55:48>(v2403)
  t114 = extract<47:40>(v2403)
  t115 = extract<39:32>(v2403)
  t116 = extract<31:24>(v2403)
  t117 = extract<23:16>(v2403)
  t118 = extract<15:8>(v2403)
  t119 = extract<63:56>(v2059)
  t120 = extract<55:48>(v2059)
  t121 = extract<47:40>(v2059)
  t122 = extract<39:32>(v2059)
  t123 = extract<31:24>(v2059)
  t124 = extract<23:16>(v2059)
  t125 = extract<15:8>(v2059)
  t126 = extract<63:56>(v2049)
  t127 = extract<55:48>(v2049)
  t128 = extract<47:40>(v2049)
  t129 = extract<39:32>(v2049)
  t130 = extract<31:24>(v2049)
  t131 = extract<23:16>(v2049)
  t132 = extract<15:8>(v2049)
  t133 = extract<63:56>(v2805)
  t134 = extract<55:48>(v2805)
  t135 = extract<47:40>(v2805)
  t136 = extract<39:32>(v2805)
  t137 = extract<31:24>(v2805)
  t138 = extract<23:16>(v2805)
  t139 = extract<15:8>(v2805)
  t140 = extract<63:56>(v2987)
  t141 = extract<55:48>(v2987)
  t142 = extract<47:40>(v2987)
  t143 = extract<39:32>(v2987)
  t144 = extract<31:24>(v2987)
  t145 = extract<23:16>(v2987)
  t146 = extract<15:8>(v2987)
  t147 = extract<63:56>(v3019)
  t148 = extract<55:48>(v3019)
  t149 = extract<47:40>(v3019)
  t150 = extract<39:32>(v3019)
  t151 = extract<31:24>(v3019)
  t152 = extract<23:16>(v3019)
  t153 = extract<15:8>(v3019)
  t154 = extract<63:56>(v3045)
  t155 = extract<55:48>(v3045)
  t156 = extract<47:40>(v3045)
  t157 = extract<39:32>(v3045)
  t158 = extract<31:24>(v3045)
  t159 = extract<23:16>(v3045)
  t160 = extract<15:8>(v3045)
  t161 = extract<63:56>(v3071)
  t162 = extract<55:48>(v3071)
  t163 = extract<47:40>(v3071)
  t164 = extract<39:32>(v3071)
  t165 = extract<31:24>(v3071)
  t166 = extract<23:16>(v3071)
  t167 = extract<15:8>(v3071)
  t168 = extract<63:56>(v3097)
  t169 = extract<55:48>(v3097)
  t170 = extract<47:40>(v3097)
  t171 = extract<39:32>(v3097)
  t172 = extract<31:24>(v3097)
  t173 = extract<23:16>(v3097)
  t174 = extract<15:8>(v3097)
  t175 = extract<31:0>(v5582)
  t176 = extract<63:56>(v6505)
  t177 = extract<55:48>(v6505)
  t178 = extract<47:40>(v6505)
  t179 = extract<39:32>(v6505)
  t180 = extract<31:24>(v6505)
  t181 = extract<23:16>(v6505)
  t182 = extract<15:8>(v6505)
  t183 = extract<63:56>(v6694)
  t184 = extract<55:48>(v6694)
  t185 = extract<47:40>(v6694)
  t186 = extract<39:32>(v6694)
  t187 = extract<31:24>(v6694)
  t188 = extract<23:16>(v6694)
  t189 = extract<15:8>(v6694)
  t190 = extract<63:56>(v7584)
  t191 = extract<55:48>(v7584)
  t192 = extract<47:40>(v7584)
  t193 = extract<39:32>(v7584)
  t194 = extract<31:24>(v7584)
  t195 = extract<23:16>(v7584)
  t196 = extract<15:8>(v7584)
  t197 = extract<63:56>(v8060)
  t198 = extract<55:48>(v8060)
  t199 = extract<47:40>(v8060)
  t200 = extract<39:32>(v8060)
  t201 = extract<31:24>(v8060)
  t202 = extract<23:16>(v8060)
  t203 = extract<15:8>(v8060)
  t204 = extract<63:56>(v8090)
  t205 = extract<55:48>(v8090)
  t206 = extract<47:40>(v8090)
  t207 = extract<39:32>(v8090)
  t208 = extract<31:24>(v8090)
  t209 = extract<23:16>(v8090)
  t210 = extract<15:8>(v8090)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f3092: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424f205d: mov rbp, rsp
    rbp = v2770;

    // 0x1424f2067: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1424f2072: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1424f207e: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1424f2098: mov r9, rdx
    r9 = v2837;

    // 0x1424f209f: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1424f20ae: mov rcx, rdx
    rcx = v2852;

    // 0x1424f2119: imul rsi, qword ptr [r12 + 0x170]
    rsi = t1;

    // 0x1424f2136: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1424f2142: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1424f2151: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1424f2160: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1424f216f: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1424f218d: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1424f21b3: mov r9, r14
    r9 = v3123;

    // 0x1424f21b6: xor r9, r8
    r9 = v3125;

    // 0x1424f21bd: mov rcx, r9
    rcx = v3136;

    // 0x1424f21c4: mov rsi, r9
    rsi = v3136;

    // 0x1424f21db: mov r10, r14
    r10 = v3123;

    // 0x1424f21de: xor r10, r9
    r10 = v3172;

    // 0x1424f21e5: mov rcx, r10
    rcx = v3183;

    // 0x1424f21ec: mov rax, r10
    rax = v3183;

    // 0x1424f2204: mov rdx, rax
    rdx = v3223;

    // 0x1424f2227: mov r9, r14
    r9 = v3123;

    // 0x1424f222a: xor r9, rsi
    r9 = v3265;

    // 0x1424f2231: mov rcx, r9
    rcx = v3276;

    // 0x1424f2238: mov r10, r9
    r10 = v3276;

    // 0x1424f2267: mov r10, r14
    r10 = v3123;

    // 0x1424f226a: xor r10, r9
    r10 = v3343;

    // 0x1424f2271: mov rcx, r10
    rcx = v3354;

    // 0x1424f2278: mov r15, r10
    r15 = v3354;

    // 0x1424f22b0: mov r15, r14
    r15 = v3123;

    // 0x1424f22b3: xor r15, r10
    r15 = v3433;

    // 0x1424f22ba: mov rcx, r15
    rcx = v3444;

    // 0x1424f22c1: mov r8, r15
    r8 = v3444;

    // 0x1424f22d5: mov rax, r14
    rax = v3123;

    // 0x1424f22d8: xor rax, rdx
    rax = v3473;

    // 0x1424f22df: mov rcx, rax
    rcx = v3484;

    // 0x1424f22e6: mov r13, rax
    r13 = v3484;

    // 0x1424f231c: mov r10, r14
    r10 = v3123;

    // 0x1424f231f: xor r10, rax
    r10 = v3554;

    // 0x1424f2326: mov rcx, r10
    rcx = v3565;

    // 0x1424f232d: mov r15, r10
    r15 = v3565;

    // 0x1424f2341: mov rdx, r13
    rdx = v3531;

    // 0x1424f2362: mov r15, r14
    r15 = v3123;

    // 0x1424f2365: xor r15, r10
    r15 = v3637;

    // 0x1424f236c: mov rcx, r15
    rcx = v3648;

    // 0x1424f2373: mov r13, r15
    r13 = v3648;

    // 0x1424f237a: shr r13, cl
    r13 = v3663;

    // 0x1424f23aa: or rax, r9
    rax = v3431;

    // 0x1424f23ad: imul rax, rdi
    rax = v2966;

    // 0x1424f23b1: mov r13, qword ptr [rbp - 0x10]
    r13 = v2869;

    // 0x1424f23d2: mov r12, qword ptr [rbp - 0x20]
    r12 = v2818;

    // 0x1424f23e9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2837;

    // 0x1424f2402: mov r11, rax
    r11 = v3819;

    // 0x1424f2431: mov rdi, r14
    rdi = v3123;

    // 0x1424f2434: xor rdi, rsi
    rdi = v3893;

    // 0x1424f243b: mov rcx, rdi
    rcx = v3904;

    // 0x1424f2442: mov r10, rdi
    r10 = v3904;

    // 0x1424f2459: mov rbx, r14
    rbx = v3123;

    // 0x1424f245c: xor rbx, rdi
    rbx = v3940;

    // 0x1424f2463: mov rcx, rbx
    rcx = v3951;

    // 0x1424f246a: mov r15, rbx
    r15 = v3951;

    // 0x1424f24a5: mov r10, rsi
    r10 = v4024;

    // 0x1424f251d: mov r14, qword ptr [rbp - 0x18]
    r14 = v2837;

    // 0x1424f2556: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2852;

    // 0x1424f2560: add rax, rdx
    rax = v4267;

    // 0x1424f257e: mov rax, rbx
    rax = v4079;

    // 0x1424f259b: add rdx, rcx
    rdx = v4328;

    // 0x1424f25d0: mov rax, qword ptr [rbp - 0x40]
    rax = v2937;

    // 0x1424f25ee: mov r15, r11
    r15 = v4285;

    // 0x1424f25f1: xor r15, r10
    r15 = v4411;

    // 0x1424f25f8: mov rcx, r15
    rcx = v4422;

    // 0x1424f25ff: mov rdi, r15
    rdi = v4422;

    // 0x1424f2613: mov r13, r11
    r13 = v4285;

    // 0x1424f2616: xor r13, r12
    r13 = v4451;

    // 0x1424f261d: mov rcx, r13
    rcx = v4462;

    // 0x1424f2624: mov rax, r13
    rax = v4462;

    // 0x1424f265d: mov r15, r11
    r15 = v4285;

    // 0x1424f2660: xor r15, rdi
    r15 = v4529;

    // 0x1424f2667: mov rcx, r15
    rcx = v4551;

    // 0x1424f266e: mov r12, r15
    r12 = v4551;

    // 0x1424f2691: or rcx, r10
    rcx = v4522;

    // 0x1424f26a2: mov r15, r11
    r15 = v4285;

    // 0x1424f26a5: xor r15, r10
    r15 = v4623;

    // 0x1424f26ac: mov rcx, r15
    rcx = v4634;

    // 0x1424f26b3: mov r12, r15
    r12 = v4634;

    // 0x1424f26ef: imul r9, r11
    r9 = v4403;

    // 0x1424f2700: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3006;

    // 0x1424f2704: mov r9, rbx
    r9 = v4739;

    // 0x1424f270e: mov rcx, r9
    rcx = v4750;

    // 0x1424f2715: mov rdi, r9
    rdi = v4750;

    // 0x1424f2729: mov r13, rbx
    r13 = v4739;

    // 0x1424f2733: mov rcx, r13
    rcx = v4790;

    // 0x1424f273a: mov r10, r13
    r10 = v4790;

    // 0x1424f275c: mov r15, rbx
    r15 = v4739;

    // 0x1424f2766: mov rcx, r15
    rcx = v4852;

    // 0x1424f276d: mov r8, r15
    r8 = v4852;

    // 0x1424f278b: mov r15, rbx
    r15 = v4739;

    // 0x1424f2795: mov rcx, r15
    rcx = v4910;

    // 0x1424f279c: mov r13, r15
    r13 = v4910;

    // 0x1424f27ce: mov rsi, r14
    rsi = v4215;

    // 0x1424f27f9: mov r10, rbx
    r10 = v4739;

    // 0x1424f2803: mov rcx, r10
    rcx = v5036;

    // 0x1424f280a: mov r13, r10
    r13 = v5036;

    // 0x1424f283c: mov r14, qword ptr [rbp - 0x90]
    r14 = v4285;

    // 0x1424f2843: xor r14, rdi
    r14 = v5102;

    // 0x1424f284a: mov rcx, r14
    rcx = v5113;

    // 0x1424f2851: mov rbx, r14
    rbx = v5113;

    // 0x1424f2865: mov r15, qword ptr [rbp - 0x58]
    r15 = v4363;

    // 0x1424f2886: mov rax, qword ptr [rbp - 0x20]
    rax = v2818;

    // 0x1424f288a: mov r9, rsi
    r9 = v4979;

    // 0x1424f28a1: sub r10, r8
    r10 = v5230;

    // 0x1424f28a8: add r10, r8
    r10 = v5204;

    // 0x1424f28ab: mov rax, rbx
    rax = v5186;

    // 0x1424f28ae: sub rax, r10
    rax = v5252;

    // 0x1424f28c8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3019;

    // 0x1424f28cc: mov rsi, rdi
    rsi = v5274;

    // 0x1424f28cf: xor rsi, rdx
    rsi = t2;

    // 0x1424f28d2: imul rsi, rdx
    rsi = t3;

    // 0x1424f28d6: mov rcx, rsi
    rcx = v5285;

    // 0x1424f28d9: shr rcx, 0x3c
    rcx = t4;

    // 0x1424f28dd: mov rax, rsi
    rax = v5285;

    // 0x1424f28e0: shr rax, 0x20
    rax = t5;

    // 0x1424f28e4: shr rax, cl
    rax = t6;

    // 0x1424f28f1: mov r14, rdi
    r14 = v5274;

    // 0x1424f28f4: xor r14, r8
    r14 = t7;

    // 0x1424f28f7: imul r14, r8
    r14 = t8;

    // 0x1424f28fb: mov rcx, r14
    rcx = v5325;

    // 0x1424f28fe: shr rcx, 0x3c
    rcx = t9;

    // 0x1424f2902: mov r13, r14
    r13 = v5325;

    // 0x1424f2905: shr r13, 0x20
    r13 = t10;

    // 0x1424f2909: shr r13, cl
    r13 = t11;

    // 0x1424f290c: xor rax, rsi
    rax = t12;

    // 0x1424f290f: imul rax, rdx
    rax = t13;

    // 0x1424f2913: xor r13, r14
    r13 = t14;

    // 0x1424f2916: imul r13, r8
    r13 = t15;

    // 0x1424f291a: xor r13, rax
    r13 = t16;

    // 0x1424f2927: xor rsi, r13
    rsi = t17;

    // 0x1424f2934: mov r8, rdi
    r8 = v5274;

    // 0x1424f2937: xor r8, rdx
    r8 = t18;

    // 0x1424f293a: imul r8, rdx
    r8 = t19;

    // 0x1424f293e: mov rcx, r8
    rcx = v5403;

    // 0x1424f2941: shr rcx, 0x3c
    rcx = t20;

    // 0x1424f2945: mov r14, r8
    r14 = v5403;

    // 0x1424f2948: shr r14, 0x20
    r14 = t21;

    // 0x1424f294c: shr r14, cl
    r14 = t22;

    // 0x1424f294f: xor r14, r8
    r14 = t23;

    // 0x1424f2952: imul r14, rdx
    r14 = t24;

    // 0x1424f2956: xor r14, rax
    r14 = t25;

    // 0x1424f2963: xor rdx, r14
    rdx = t26;

    // 0x1424f2966: or rdx, rsi
    rdx = t27;

    // 0x1424f2973: xor rdi, rsi
    rdi = t28;

    // 0x1424f2976: imul rdi, rsi
    rdi = t29;

    // 0x1424f297a: mov rcx, rdi
    rcx = v5475;

    // 0x1424f297d: shr rcx, 0x3c
    rcx = t30;

    // 0x1424f2981: mov r8, rdi
    r8 = v5475;

    // 0x1424f2984: shr r8, 0x20
    r8 = t31;

    // 0x1424f2988: shr r8, cl
    r8 = t32;

    // 0x1424f298b: xor r8, rdi
    r8 = t33;

    // 0x1424f298e: imul r8, rsi
    r8 = t34;

    // 0x1424f2992: xor r8, rax
    r8 = t35;

    // 0x1424f299f: xor rax, r8
    rax = t36;

    // 0x1424f29af: or rax, rdx
    rax = t37;

    // 0x1424f29c1: sete dil
    rdi = t38;

    // 0x1424f29c5: mov r15, qword ptr [rbp - 0x28]
    r15 = v3252;

    // 0x1424f29d7: mov r8, qword ptr [rbp - 0x60]
    r8 = v3123;

    // 0x1424f29db: mov rdx, r8
    rdx = v5595;

    // 0x1424f29de: xor rdx, rax
    rdx = v5593;

    // 0x1424f29e5: mov rcx, rdx
    rcx = v5606;

    // 0x1424f29ec: mov r13, rdx
    r13 = v5606;

    // 0x1424f2a01: mov rax, r13
    rax = v5646;

    // 0x1424f2a0b: sub rax, r10
    rax = v5653;

    // 0x1424f2a0e: sub rax, rbx
    rax = v5666;

    // 0x1424f2a28: mov rax, r8
    rax = v5595;

    // 0x1424f2a3d: or edi, r15d
    rdi = t39;

    // 0x1424f2a4e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2818;

    // 0x1424f2a69: sub r13, r10
    r13 = v5757;

    // 0x1424f2a6c: mov r12, qword ptr [rbp - 0x10]
    r12 = v5186;

    // 0x1424f2a73: sub r13, rbx
    r13 = v5782;

    // 0x1424f2a76: sub r13, r14
    r13 = v5790;

    // 0x1424f2a83: xor rax, r8
    rax = v5806;

    // 0x1424f2a8a: mov rcx, rax
    rcx = v5815;

    // 0x1424f2a91: mov r11, rax
    r11 = v5815;

    // 0x1424f2ab3: mov rcx, r15
    rcx = v5586;

    // 0x1424f2ab6: mov rax, qword ptr [rbp - 0x30]
    rax = v5531;

    // 0x1424f2ac4: mov rcx, r11
    rcx = v5865;

    // 0x1424f2acb: sub rcx, r10
    rcx = v5898;

    // 0x1424f2ace: sub rcx, rbx
    rcx = v5911;

    // 0x1424f2ad1: sub rcx, r14
    rcx = v5919;

    // 0x1424f2ad4: sub rcx, rdx
    rcx = v5927;

    // 0x1424f2ae4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2837;

    // 0x1424f2ae8: mov r15, qword ptr [rbp - 0x78]
    r15 = v3725;

    // 0x1424f2af9: mov r15, rcx
    r15 = v5957;

    // 0x1424f2b05: mov rcx, r11
    rcx = v5981;

    // 0x1424f2b08: sub rcx, r10
    rcx = v5996;

    // 0x1424f2b0e: sub rcx, rbx
    rcx = v6006;

    // 0x1424f2b11: sub rcx, r14
    rcx = v6014;

    // 0x1424f2b14: sub rcx, rdx
    rcx = v6022;

    // 0x1424f2b17: sub rcx, r8
    rcx = v6030;

    // 0x1424f2b27: add r10, qword ptr [rbp - 0xa8]
    r10 = v2792;

    // 0x1424f2b2e: add r10, rbx
    r10 = v6056;

    // 0x1424f2b31: add r10, r14
    r10 = v6064;

    // 0x1424f2b34: add r10, rdx
    r10 = v6072;

    // 0x1424f2b37: add r10, r8
    r10 = v6080;

    // 0x1424f2b4b: add rcx, rdi
    rcx = v6098;

    // 0x1424f2b4e: mov rdi, rcx
    rdi = v6110;

    // 0x1424f2b55: mov rax, qword ptr [rbp - 0x90]
    rax = v4285;

    // 0x1424f2b5c: sub r9, rax
    r9 = v5696;

    // 0x1424f2b5f: mov rdx, r9
    rdx = v6133;

    // 0x1424f2b62: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5212;

    // 0x1424f2b6d: sub rsi, rax
    rsi = v5702;

    // 0x1424f2b74: sub rsi, rdx
    rsi = v6149;

    // 0x1424f2b77: sub r9, rdx
    r9 = v6133;

    // 0x1424f2b7a: mov r8, qword ptr [rbp - 0x30]
    r8 = v5531;

    // 0x1424f2b7e: mov rdx, r8
    rdx = v6175;

    // 0x1424f2b85: add rcx, rdx
    rcx = v6179;

    // 0x1424f2b88: sub r9, rdx
    r9 = v6167;

    // 0x1424f2b8b: sub rsi, rdx
    rsi = v6159;

    // 0x1424f2b8e: mov rdx, r9
    rdx = v6191;

    // 0x1424f2b91: mov r11, qword ptr [rbp - 0xb0]
    r11 = v5714;

    // 0x1424f2b9c: add rcx, rdx
    rcx = v6211;

    // 0x1424f2b9f: sub rsi, rdx
    rsi = v6199;

    // 0x1424f2ba2: sub r9, rdx
    r9 = v6191;

    // 0x1424f2ba5: mov rdx, rsi
    rdx = v6223;

    // 0x1424f2ba8: mov r14, qword ptr [rbp - 0x28]
    r14 = v5876;

    // 0x1424f2bb0: add rcx, rdx
    rcx = v6243;

    // 0x1424f2bb3: sub r9, rdx
    r9 = v6231;

    // 0x1424f2bb6: sub rsi, rdx
    rsi = v6223;

    // 0x1424f2bbd: add rcx, r9
    rcx = v6271;

    // 0x1424f2bc0: sub rsi, r9
    rsi = v6263;

    // 0x1424f2bc7: add rsi, rcx
    rsi = v6275;

    // 0x1424f2bca: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x1424f2be9: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2805;

    // 0x1424f2bf0: sub rax, rdx
    rax = t40;

    // 0x1424f2bfd: lea rdi, [rax + rsi]
    rdi = t41;

    // 0x1424f2c0f: imul rcx, rdx
    rcx = t42;

    // 0x1424f2c13: add rdx, rdi
    rdx = v6333;

    // 0x1424f2c16: sub rcx, rdi
    rcx = v6353;

    // 0x1424f2c19: sub rax, rdi
    rax = v6335;

    // 0x1424f2c1c: mov rdi, r8
    rdi = v6175;

    // 0x1424f2c23: sub rax, rdi
    rax = v6373;

    // 0x1424f2c26: add rax, rsi
    rax = t43;

    // 0x1424f2c29: add rdx, rdi
    rdx = v6357;

    // 0x1424f2c2c: sub rcx, rdi
    rcx = v6365;

    // 0x1424f2c2f: mov rsi, rax
    rsi = v6395;

    // 0x1424f2c36: add rdx, rsi
    rdx = v6403;

    // 0x1424f2c39: sub rcx, rsi
    rcx = v6411;

    // 0x1424f2c3c: sub rax, rsi
    rax = v6395;

    // 0x1424f2c3f: mov rsi, rcx
    rsi = v6433;

    // 0x1424f2c46: mov r9, r14
    r9 = v6241;

    // 0x1424f2c49: add rdx, rsi
    rdx = v6425;

    // 0x1424f2c4c: sub rax, rsi
    rax = v6441;

    // 0x1424f2c4f: sub rcx, rsi
    rcx = v6433;

    // 0x1424f2c56: add rdx, rax
    rdx = v6457;

    // 0x1424f2c59: sub rcx, rax
    rcx = v6473;

    // 0x1424f2c60: add rcx, rdx
    rcx = v6485;

    // 0x1424f2c68: mov rax, rbx
    rax = v6143;

    // 0x1424f2c6b: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3045;

    // 0x1424f2c92: add rax, rdi
    rax = v6526;

    // 0x1424f2c9f: imul rcx, rdi
    rcx = t44;

    // 0x1424f2ca3: imul rdi, rsi
    rdi = t45;

    // 0x1424f2ca7: add rcx, rdx
    rcx = v6554;

    // 0x1424f2caa: add rdi, rdx
    rdi = v6558;

    // 0x1424f2cad: mov rdx, r8
    rdx = v6175;

    // 0x1424f2cb0: mov r14, r8
    r14 = v6175;

    // 0x1424f2cb7: add rax, rdx
    rax = v6544;

    // 0x1424f2cba: sub rdi, rdx
    rdi = v6570;

    // 0x1424f2cbd: sub rcx, rdx
    rcx = v6562;

    // 0x1424f2cc0: mov rdx, rdi
    rdx = v6594;

    // 0x1424f2cc7: add rax, rdx
    rax = v6586;

    // 0x1424f2cca: sub rcx, rdx
    rcx = v6602;

    // 0x1424f2ccd: sub rdi, rdx
    rdi = v6594;

    // 0x1424f2cd0: mov rdx, rcx
    rdx = v6624;

    // 0x1424f2cd7: add rax, rdx
    rax = v6616;

    // 0x1424f2cda: sub rdi, rdx
    rdi = v6632;

    // 0x1424f2cdd: sub rcx, rdx
    rcx = v6624;

    // 0x1424f2ce4: add rax, rdi
    rax = v6646;

    // 0x1424f2ce7: sub rcx, rdi
    rcx = v6662;

    // 0x1424f2cee: add rcx, rax
    rcx = v6674;

    // 0x1424f2d00: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3819;

    // 0x1424f2d07: mov rax, r9
    rax = v6715;

    // 0x1424f2d0d: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4024;

    // 0x1424f2d17: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2818;

    // 0x1424f2d2b: or rax, rcx
    rax = v6752;

    // 0x1424f2d31: sub rcx, rdx
    rcx = v6752;

    // 0x1424f2d42: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3058;

    // 0x1424f2d49: sub rcx, rdi
    rcx = v6787;

    // 0x1424f2d50: add rcx, rdi
    rcx = v6791;

    // 0x1424f2d5d: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3110;

    // 0x1424f2d68: sub r8, rcx
    r8 = v6817;

    // 0x1424f2d73: sub rax, rcx
    rax = v6833;

    // 0x1424f2d76: sub rax, r8
    rax = v6837;

    // 0x1424f2d7d: sub r9, rcx
    r9 = v6853;

    // 0x1424f2d80: add rcx, r8
    rcx = v6829;

    // 0x1424f2d83: sub r9, r8
    r9 = v6857;

    // 0x1424f2d86: mov r8, r11
    r8 = v6209;

    // 0x1424f2d8d: add rcx, rax
    rcx = v6883;

    // 0x1424f2d90: sub r9, rax
    r9 = v6873;

    // 0x1424f2d97: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4004;

    // 0x1424f2da2: mov r11, qword ptr [rbp - 0x28]
    r11 = v5876;

    // 0x1424f2daa: sub r10, rcx
    r10 = v6903;

    // 0x1424f2dad: sub rdx, rcx
    rdx = v6909;

    // 0x1424f2db4: mov rcx, r10
    rcx = v6919;

    // 0x1424f2db7: sub rcx, r9
    rcx = v6937;

    // 0x1424f2dba: sub rdx, r9
    rdx = v6927;

    // 0x1424f2dc5: add rax, rcx
    rax = v6966;

    // 0x1424f2dc8: sub rdx, rcx
    rdx = v6947;

    // 0x1424f2de0: add rcx, rax
    rcx = v6970;

    // 0x1424f2deb: mov rax, r15
    rax = v5977;

    // 0x1424f2dee: or rax, rbx
    rax = v6143;

    // 0x1424f2df1: or rax, r8
    rax = v6881;

    // 0x1424f2df4: mov rcx, r14
    rcx = v6580;

    // 0x1424f2df7: or rcx, r11
    rcx = v6913;

    // 0x1424f2dfa: or rcx, rax
    rcx = v7039;

    // 0x1424f2dff: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3071;

    // 0x1424f2e06: sub rdx, rax
    rdx = v7064;

    // 0x1424f2e09: or rcx, r13
    rcx = v5966;

    // 0x1424f2e10: add rcx, rax
    rcx = v7062;

    // 0x1424f2e2a: sub rdx, qword ptr [rbp - 0x50]
    rdx = t46;

    // 0x1424f2e2e: mov rsi, rdx
    rsi = v7110;

    // 0x1424f2e31: mov rax, rbx
    rax = v6143;

    // 0x1424f2e63: lea r15, [rdi + rcx]
    r15 = v7146;

    // 0x1424f2e6f: mov r9, qword ptr [rbp - 0x108]
    r9 = v3084;

    // 0x1424f2e96: add rax, r9
    rax = v7165;

    // 0x1424f2eab: add r13, rcx
    r13 = v7173;

    // 0x1424f2eae: add r9, rcx
    r9 = v7173;

    // 0x1424f2eb1: mov rcx, r14
    rcx = v6580;

    // 0x1424f2eb8: add rax, rcx
    rax = v7219;

    // 0x1424f2ebb: sub r9, rcx
    r9 = v7209;

    // 0x1424f2ebe: sub r13, rcx
    r13 = v7201;

    // 0x1424f2ec1: mov rcx, r9
    rcx = v7231;

    // 0x1424f2ec8: add rax, rcx
    rax = v7249;

    // 0x1424f2ecb: sub r13, rcx
    r13 = v7239;

    // 0x1424f2ece: sub r9, rcx
    r9 = v7231;

    // 0x1424f2ed1: mov r10, r13
    r10 = v7261;

    // 0x1424f2ed8: add rax, r10
    rax = v7279;

    // 0x1424f2edb: sub r9, r10
    r9 = v7269;

    // 0x1424f2ede: sub r13, r10
    r13 = v7261;

    // 0x1424f2ee6: add rax, r9
    rax = v7307;

    // 0x1424f2ee9: sub r13, r9
    r13 = v7299;

    // 0x1424f2eec: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5966;

    // 0x1424f2ef4: add r13, rax
    r13 = v7311;

    // 0x1424f2ef7: mov r11, qword ptr [rbp - 0x80]
    r11 = v2673;

    // 0x1424f2f02: mov r10, qword ptr [rbp - 0x110]
    r10 = v2987;

    // 0x1424f2f09: mov rax, qword ptr [rbp - 0x50]
    rax = v3097;

    // 0x1424f2f0d: sub r10, rax
    r10 = t47;

    // 0x1424f2f10: add rax, rsi
    rax = v7356;

    // 0x1424f2f13: sub r10, rsi
    r10 = v7358;

    // 0x1424f2f16: sub rdx, rsi
    rdx = v7110;

    // 0x1424f2f19: mov r13, qword ptr [rbp - 0x40]
    r13 = v4981;

    // 0x1424f2f1d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5186;

    // 0x1424f2f28: sub rsi, r12
    rsi = v7394;

    // 0x1424f2f3c: sub rdi, r15
    rdi = v7142;

    // 0x1424f2f49: add rsi, rdi
    rsi = v7443;

    // 0x1424f2f58: add rax, r14
    rax = v7366;

    // 0x1424f2f5b: sub rdx, r14
    rdx = v7382;

    // 0x1424f2f5e: sub r10, r14
    r10 = v7374;

    // 0x1424f2f61: mov rcx, rdx
    rcx = v7480;

    // 0x1424f2f68: add rax, rcx
    rax = v7472;

    // 0x1424f2f6b: sub r10, rcx
    r10 = v7488;

    // 0x1424f2f6e: sub rdx, rcx
    rdx = v7480;

    // 0x1424f2f71: mov rcx, r10
    rcx = v7510;

    // 0x1424f2f74: mov r15, qword ptr [rbp - 0x28]
    r15 = v5876;

    // 0x1424f2f7c: add rax, rcx
    rax = v7502;

    // 0x1424f2f7f: sub rdx, rcx
    rdx = v7518;

    // 0x1424f2f82: sub r10, rcx
    r10 = v7510;

    // 0x1424f2f85: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5977;

    // 0x1424f2f8d: add rax, rdx
    rax = v7534;

    // 0x1424f2f90: sub r10, rdx
    r10 = v7550;

    // 0x1424f2f97: add r10, rax
    r10 = v7564;

    // 0x1424f2fa1: mov rbx, r12
    rbx = v7136;

    // 0x1424f2fa8: mov rdx, r13
    rdx = v7390;

    // 0x1424f2fab: lea rcx, [rax + r13]
    rcx = v7390;

    // 0x1424f2faf: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5646;

    // 0x1424f2fca: mov r13, r8
    r13 = v6881;

    // 0x1424f2fcd: mov r11, qword ptr [rbp - 0x70]
    r11 = v5757;

    // 0x1424f2fd1: sub r11, rax
    r11 = v7637;

    // 0x1424f2fd4: mov r12, qword ptr [rbp - 0x10]
    r12 = v7394;

    // 0x1424f2fdb: sub r11, r10
    r11 = v7649;

    // 0x1424f2feb: mov r11, qword ptr [rbp - 0x68]
    r11 = v5865;

    // 0x1424f2ff6: mov r8, r15
    r8 = v7528;

    // 0x1424f2ff9: sub r11, r10
    r11 = v7677;

    // 0x1424f2ffc: sub r11, r14
    r11 = v7691;

    // 0x1424f300c: mov r11, qword ptr [rbp - 0x78]
    r11 = v5981;

    // 0x1424f3010: sub r11, rax
    r11 = v7717;

    // 0x1424f3016: mov r15, rsi
    r15 = v7558;

    // 0x1424f301d: sub r11, r10
    r11 = v7727;

    // 0x1424f3020: sub r11, r14
    r11 = v7741;

    // 0x1424f3023: sub r11, rcx
    r11 = v7749;

    // 0x1424f303a: add rdx, rbx
    rdx = v7775;

    // 0x1424f303d: add rdx, r9
    rdx = v7783;

    // 0x1424f3040: add rdx, r10
    rdx = v7791;

    // 0x1424f3043: add rdx, r14
    rdx = v7799;

    // 0x1424f3046: add rdx, rcx
    rdx = v7807;

    // 0x1424f3056: mov r9, qword ptr [rbp - 0x38]
    r9 = v5966;

    // 0x1424f305e: add rcx, rax
    rcx = v7825;

    // 0x1424f3061: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x1424f307c: mov r10, qword ptr [rbp - 0x50]
    r10 = v7453;

    // 0x1424f3080: sub rdi, r10
    rdi = v7435;

    // 0x1424f308d: lea rax, [rdi + rsi]
    rax = v7876;

    // 0x1424f3095: sub rdi, rax
    rdi = v7868;

    // 0x1424f30a2: lea rdx, [rdi + r11]
    rdx = v7892;

    // 0x1424f30aa: sub rdi, rdx
    rdi = v7884;

    // 0x1424f30ad: add rsi, rdi
    rsi = v7876;

    // 0x1424f30b4: sub rdi, rsi
    rdi = v7900;

    // 0x1424f30b7: add rdi, r11
    rdi = v7892;

    // 0x1424f30be: add rcx, qword ptr [rbp - 0xa0]
    rcx = v3032;

    // 0x1424f30c5: add rcx, qword ptr [rbp - 0x20]
    rcx = v7940;

    // 0x1424f30c9: add rcx, r10
    rcx = v7948;

    // 0x1424f30cc: add rcx, rax
    rcx = v7956;

    // 0x1424f30cf: add rcx, rdx
    rcx = v7964;

    // 0x1424f30d2: add rcx, rsi
    rcx = v7972;

    // 0x1424f30d5: add rcx, rdi
    rcx = v7980;

    // 0x1424f30f0: pop rbp
    rbp = v2057;

    // 0x1403c9f1b: mov rsp, r12
    rsp = v7847;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6295;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6505;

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
    r9 = v6694;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7011;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7085;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7333;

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
    rdx = v7584;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140026e88: mov rax, rcx
    rax = v8040;

    // 0x140026e8b: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140026e95: mov r9, rcx
    r9 = v8040;

    // 0x140026e98: imul r9, r8
    r9 = 0x0;

    // 0x140026e9c: mov r10, r9
    r10 = v8156;

    // 0x140026ea3: mov rcx, r9
    rcx = v8156;

    // 0x140026ead: xor r10, r9
    r10 = v8178;

    // 0x140026eb4: xor r10, rax
    r10 = v8192;

    // 0x140026eb7: mov bl, byte ptr [rdx + 8]
    rbx = t48;

    // 0x140026eba: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140026edb: xor rcx, rax
    rcx = v8213;

    // 0x140026ede: xor rcx, rdx
    rcx = v8215;

    // 0x140026eeb: imul rax, r10
    rax = 0x0;

    // 0x140026ef6: sub rdx, rax
    rdx = v8235;

    // 0x140026ef9: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t49;
    *(uint8_t*)0x7fff001fee4e = t50;
    *(uint8_t*)0x7fff001fee4d = t51;
    *(uint8_t*)0x7fff001fee4c = t52;
    *(uint8_t*)0x7fff001fee4b = t53;
    *(uint8_t*)0x7fff001fee4a = t54;
    *(uint8_t*)0x7fff001fee49 = t55;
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
    *(uint8_t*)0x7fff001fee77 = t56;
    *(uint8_t*)0x7fff001fee76 = t57;
    *(uint8_t*)0x7fff001fee75 = t58;
    *(uint8_t*)0x7fff001fee74 = t59;
    *(uint8_t*)0x7fff001fee73 = t60;
    *(uint8_t*)0x7fff001fee72 = t61;
    *(uint8_t*)0x7fff001fee71 = t62;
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
    *(uint8_t*)0x7fff001fee97 = t63;
    *(uint8_t*)0x7fff001fee96 = t64;
    *(uint8_t*)0x7fff001fee95 = t65;
    *(uint8_t*)0x7fff001fee94 = t66;
    *(uint8_t*)0x7fff001fee93 = t67;
    *(uint8_t*)0x7fff001fee92 = t68;
    *(uint8_t*)0x7fff001fee91 = t69;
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
    *(uint8_t*)0x7fff001feecf = t70;
    *(uint8_t*)0x7fff001feece = t71;
    *(uint8_t*)0x7fff001feecd = t72;
    *(uint8_t*)0x7fff001feecc = t73;
    *(uint8_t*)0x7fff001feecb = t74;
    *(uint8_t*)0x7fff001feeca = t75;
    *(uint8_t*)0x7fff001feec9 = t76;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t77;
    *(uint8_t*)0x7fff001fee26 = t78;
    *(uint8_t*)0x7fff001fee25 = t79;
    *(uint8_t*)0x7fff001fee24 = t80;
    *(uint8_t*)0x7fff001fee23 = t81;
    *(uint8_t*)0x7fff001fee22 = t82;
    *(uint8_t*)0x7fff001fee21 = t83;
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
    *(uint8_t*)0x7fff001fef2f = t84;
    *(uint8_t*)0x7fff001fef2e = t85;
    *(uint8_t*)0x7fff001fef2d = t86;
    *(uint8_t*)0x7fff001fef2c = t87;
    *(uint8_t*)0x7fff001fef2b = t88;
    *(uint8_t*)0x7fff001fef2a = t89;
    *(uint8_t*)0x7fff001fef29 = t90;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t91;
    *(uint8_t*)0x7fff001fef3e = t92;
    *(uint8_t*)0x7fff001fef3d = t93;
    *(uint8_t*)0x7fff001fef3c = t94;
    *(uint8_t*)0x7fff001fef3b = t95;
    *(uint8_t*)0x7fff001fef3a = t96;
    *(uint8_t*)0x7fff001fef39 = t97;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t98;
    *(uint8_t*)0x7fff001fef46 = t99;
    *(uint8_t*)0x7fff001fef45 = t100;
    *(uint8_t*)0x7fff001fef44 = t101;
    *(uint8_t*)0x7fff001fef43 = t102;
    *(uint8_t*)0x7fff001fef42 = t103;
    *(uint8_t*)0x7fff001fef41 = t104;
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
    *(uint8_t*)0x7fff001fef67 = t105;
    *(uint8_t*)0x7fff001fef66 = t106;
    *(uint8_t*)0x7fff001fef65 = t107;
    *(uint8_t*)0x7fff001fef64 = t108;
    *(uint8_t*)0x7fff001fef63 = t109;
    *(uint8_t*)0x7fff001fef62 = t110;
    *(uint8_t*)0x7fff001fef61 = t111;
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
    *(uint8_t*)0x7fff001fef97 = t112;
    *(uint8_t*)0x7fff001fef96 = t113;
    *(uint8_t*)0x7fff001fef95 = t114;
    *(uint8_t*)0x7fff001fef94 = t115;
    *(uint8_t*)0x7fff001fef93 = t116;
    *(uint8_t*)0x7fff001fef92 = t117;
    *(uint8_t*)0x7fff001fef91 = t118;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t119;
    *(uint8_t*)0x7fff001fef9e = t120;
    *(uint8_t*)0x7fff001fef9d = t121;
    *(uint8_t*)0x7fff001fef9c = t122;
    *(uint8_t*)0x7fff001fef9b = t123;
    *(uint8_t*)0x7fff001fef9a = t124;
    *(uint8_t*)0x7fff001fef99 = t125;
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
    *(uint8_t*)0x7fff001fefb7 = t126;
    *(uint8_t*)0x7fff001fefb6 = t127;
    *(uint8_t*)0x7fff001fefb5 = t128;
    *(uint8_t*)0x7fff001fefb4 = t129;
    *(uint8_t*)0x7fff001fefb3 = t130;
    *(uint8_t*)0x7fff001fefb2 = t131;
    *(uint8_t*)0x7fff001fefb1 = t132;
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

    // 0x14046dd56: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f30a3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f30b4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424f205c: push rbp
    *(uint8_t*)0x7fff001fee37 = t105;
    *(uint8_t*)0x7fff001fee36 = t106;
    *(uint8_t*)0x7fff001fee35 = t107;
    *(uint8_t*)0x7fff001fee34 = t108;
    *(uint8_t*)0x7fff001fee33 = t109;
    *(uint8_t*)0x7fff001fee32 = t110;
    *(uint8_t*)0x7fff001fee31 = t111;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424f206b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xb2;
    *(uint8_t*)0x7fff001fed8e = 0x47;
    *(uint8_t*)0x7fff001fed8d = 0x59;
    *(uint8_t*)0x7fff001fed8c = 0x4a;
    *(uint8_t*)0x7fff001fed8b = 0x77;
    *(uint8_t*)0x7fff001fed8a = 0xef;
    *(uint8_t*)0x7fff001fed89 = 0x53;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x1424f2077: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t133;
    *(uint8_t*)0x7fff001fed56 = t134;
    *(uint8_t*)0x7fff001fed55 = t135;
    *(uint8_t*)0x7fff001fed54 = t136;
    *(uint8_t*)0x7fff001fed53 = t137;
    *(uint8_t*)0x7fff001fed52 = t138;
    *(uint8_t*)0x7fff001fed51 = t139;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x1424f2092: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x9728ff42ca01f2d6;

    // 0x1424f209b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2837;

    // 0x1424f20b1: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v2852;

    // 0x1424f20bb: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2869;

    // 0x1424f20cc: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x1424f20f7: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2937;

    // 0x1424f2115: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1424f2122: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t140;
    *(uint8_t*)0x7fff001fed26 = t141;
    *(uint8_t*)0x7fff001fed25 = t142;
    *(uint8_t*)0x7fff001fed24 = t143;
    *(uint8_t*)0x7fff001fed23 = t144;
    *(uint8_t*)0x7fff001fed22 = t145;
    *(uint8_t*)0x7fff001fed21 = t146;
    *(uint64_t*)0x7fff001fed20 = v2987;

    // 0x1424f2132: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3006;

    // 0x1424f213e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t147;
    *(uint8_t*)0x7fff001fee06 = t148;
    *(uint8_t*)0x7fff001fee05 = t149;
    *(uint8_t*)0x7fff001fee04 = t150;
    *(uint8_t*)0x7fff001fee03 = t151;
    *(uint8_t*)0x7fff001fee02 = t152;
    *(uint8_t*)0x7fff001fee01 = t153;
    *(uint64_t*)0x7fff001fee00 = v3019;

    // 0x1424f214a: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3032;

    // 0x1424f2159: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t154;
    *(uint8_t*)0x7fff001fed4e = t155;
    *(uint8_t*)0x7fff001fed4d = t156;
    *(uint8_t*)0x7fff001fed4c = t157;
    *(uint8_t*)0x7fff001fed4b = t158;
    *(uint8_t*)0x7fff001fed4a = t159;
    *(uint8_t*)0x7fff001fed49 = t160;
    *(uint64_t*)0x7fff001fed48 = v3045;

    // 0x1424f2168: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3058;

    // 0x1424f2177: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t161;
    *(uint8_t*)0x7fff001fed36 = t162;
    *(uint8_t*)0x7fff001fed35 = t163;
    *(uint8_t*)0x7fff001fed34 = t164;
    *(uint8_t*)0x7fff001fed33 = t165;
    *(uint8_t*)0x7fff001fed32 = t166;
    *(uint8_t*)0x7fff001fed31 = t167;
    *(uint64_t*)0x7fff001fed30 = v3071;

    // 0x1424f2186: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3084;

    // 0x1424f2195: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t168;
    *(uint8_t*)0x7fff001fede6 = t169;
    *(uint8_t*)0x7fff001fede5 = t170;
    *(uint8_t*)0x7fff001fede4 = t171;
    *(uint8_t*)0x7fff001fede3 = t172;
    *(uint8_t*)0x7fff001fede2 = t173;
    *(uint8_t*)0x7fff001fede1 = t174;
    *(uint64_t*)0x7fff001fede0 = v3097;

    // 0x1424f219e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3110;

    // 0x1424f2219: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3252;

    // 0x1424f2249: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3234;

    // 0x1424f230b: cmp r8, rax
    *(bytes<0>*)<sym> = 0xba3ededc3051f92e;

    // 0x1424f2344: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3531;

    // 0x1424f2352: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf99838edcc2df609;

    // 0x1424f2397: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc604b3a741b0075f;

    // 0x1424f23a6: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3725;

    // 0x1424f2405: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3819;

    // 0x1424f2417: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1424f248f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x13;
    *(uint8_t*)0x7fff001fed5e = 0xc6;
    *(uint8_t*)0x7fff001fed5d = 0x5;
    *(uint8_t*)0x7fff001fed5c = 0xe3;
    *(uint8_t*)0x7fff001fed5b = 0x8b;
    *(uint8_t*)0x7fff001fed5a = 0xfb;
    *(uint8_t*)0x7fff001fed59 = 0x8d;
    *(uint64_t*)0x7fff001fed58 = v4004;

    // 0x1424f24a8: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x91;
    *(uint8_t*)0x7fff001fed66 = 0x51;
    *(uint8_t*)0x7fff001fed65 = 0x6b;
    *(uint8_t*)0x7fff001fed64 = 0x82;
    *(uint8_t*)0x7fff001fed63 = 0x30;
    *(uint8_t*)0x7fff001fed62 = 0x5d;
    *(uint8_t*)0x7fff001fed61 = 0x2f;
    *(uint64_t*)0x7fff001fed60 = v4024;

    // 0x1424f24eb: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3123;

    // 0x1424f2516: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1424f2525: mov byte ptr [rsi + rbx], al
    *(uint8_t*)0x7fff001feda8 = 0x0;

    // 0x1424f25bf: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4363;

    // 0x1424f2656: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4285;

    // 0x1424f26d4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424f27d4: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0xf9;
    *(uint8_t*)0x7fff001fedf6 = 0xed;
    *(uint8_t*)0x7fff001fedf5 = 0xb2;
    *(uint8_t*)0x7fff001fedf4 = 0x4f;
    *(uint8_t*)0x7fff001fedf3 = 0xaa;
    *(uint8_t*)0x7fff001fedf2 = 0xa7;
    *(uint8_t*)0x7fff001fedf1 = 0x99;
    *(uint64_t*)0x7fff001fedf0 = v4981;

    // 0x1424f282b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x79e47fcf64570427;

    // 0x1424f2869: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x6e;
    *(uint64_t*)0x7fff001ff008 = v5144;

    // 0x1424f2870: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5157;

    // 0x1424f287e: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5186;

    // 0x1424f2890: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5212;

    // 0x1424f29a5: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5531;

    // 0x1424f29bd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5569;

    // 0x1424f2a04: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x4f;
    *(uint8_t*)0x7fff001fed76 = 0x37;
    *(uint8_t*)0x7fff001fed75 = 0xa5;
    *(uint8_t*)0x7fff001fed74 = 0xcf;
    *(uint8_t*)0x7fff001fed73 = 0x9b;
    *(uint8_t*)0x7fff001fed72 = 0x2d;
    *(uint8_t*)0x7fff001fed71 = 0x3;
    *(uint64_t*)0x7fff001fed70 = v5646;

    // 0x1424f2a3d: or edi, r15d
    *(bytes<0>*)<sym> = t175;

    // 0x1424f2a43: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5714;

    // 0x1424f2a65: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x1a;
    *(uint8_t*)0x7fff001fedc6 = 0x3a;
    *(uint8_t*)0x7fff001fedc5 = 0x79;
    *(uint8_t*)0x7fff001fedc4 = 0xbd;
    *(uint8_t*)0x7fff001fedc3 = 0x2e;
    *(uint8_t*)0x7fff001fedc2 = 0x7c;
    *(uint8_t*)0x7fff001fedc1 = 0xd9;
    *(uint64_t*)0x7fff001fedc0 = v5757;

    // 0x1424f2abc: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5876;

    // 0x1424f2ac7: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xc8;
    *(uint8_t*)0x7fff001fedce = 0x97;
    *(uint8_t*)0x7fff001fedcd = 0x2e;
    *(uint8_t*)0x7fff001fedcc = 0xaf;
    *(uint8_t*)0x7fff001fedcb = 0x27;
    *(uint8_t*)0x7fff001fedca = 0x6;
    *(uint8_t*)0x7fff001fedc9 = 0x1f;
    *(uint64_t*)0x7fff001fedc8 = v5865;

    // 0x1424f2b01: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0xfa;
    *(uint8_t*)0x7fff001fedbe = 0x76;
    *(uint8_t*)0x7fff001fedbd = 0x44;
    *(uint8_t*)0x7fff001fedbc = 0xb9;
    *(uint8_t*)0x7fff001fedbb = 0x75;
    *(uint8_t*)0x7fff001fedba = 0x79;
    *(uint8_t*)0x7fff001fedb9 = 0x38;
    *(uint64_t*)0x7fff001fedb8 = v5981;

    // 0x1424f2b51: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xc1;
    *(uint8_t*)0x7fff001fedd6 = 0xa9;
    *(uint8_t*)0x7fff001fedd5 = 0x65;
    *(uint8_t*)0x7fff001fedd4 = 0x2c;
    *(uint8_t*)0x7fff001fedd3 = 0x8b;
    *(uint8_t*)0x7fff001fedd2 = 0x36;
    *(uint8_t*)0x7fff001fedd1 = 0xf;
    *(uint64_t*)0x7fff001fedd0 = v6110;

    // 0x1424f2bce: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0xc1;
    *(uint8_t*)0x7fff001fee46 = 0xa9;
    *(uint8_t*)0x7fff001fee45 = 0x65;
    *(uint8_t*)0x7fff001fee44 = 0x2c;
    *(uint8_t*)0x7fff001fee43 = 0x8b;
    *(uint8_t*)0x7fff001fee42 = 0x36;
    *(uint8_t*)0x7fff001fee41 = 0xf;
    *(uint64_t*)0x7fff001fee40 = v6118;

    // 0x1424f2bd2: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6295;

    // 0x1424f2c63: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t176;
    *(uint8_t*)0x7fff001fee76 = t177;
    *(uint8_t*)0x7fff001fee75 = t178;
    *(uint8_t*)0x7fff001fee74 = t179;
    *(uint8_t*)0x7fff001fee73 = t180;
    *(uint8_t*)0x7fff001fee72 = t181;
    *(uint8_t*)0x7fff001fee71 = t182;
    *(uint64_t*)0x7fff001fee70 = v6505;

    // 0x1424f2cf1: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t183;
    *(uint8_t*)0x7fff001fef2e = t184;
    *(uint8_t*)0x7fff001fef2d = t185;
    *(uint8_t*)0x7fff001fef2c = t186;
    *(uint8_t*)0x7fff001fef2b = t187;
    *(uint8_t*)0x7fff001fef2a = t188;
    *(uint8_t*)0x7fff001fef29 = t189;
    *(uint64_t*)0x7fff001fef28 = v6694;

    // 0x1424f2dbd: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5977;

    // 0x1424f2dd8: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5966;

    // 0x1424f2de3: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7011;

    // 0x1424f2e13: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v7085;

    // 0x1424f2e6b: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7150;

    // 0x1424f2efb: mov qword ptr [r11 + 0x128], r13
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7333;

    // 0x1424f2f24: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0xc0;
    *(uint8_t*)0x7fff001fee26 = 0xdc;
    *(uint8_t*)0x7fff001fee25 = 0x86;
    *(uint8_t*)0x7fff001fee24 = 0x2e;
    *(uint8_t*)0x7fff001fee23 = 0xc4;
    *(uint8_t*)0x7fff001fee22 = 0xb4;
    *(uint8_t*)0x7fff001fee21 = 0x62;
    *(uint64_t*)0x7fff001fee20 = v7394;

    // 0x1424f2f50: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7453;

    // 0x1424f2f9a: mov qword ptr [r11 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t190;
    *(uint8_t*)0x7fff001fefb6 = t191;
    *(uint8_t*)0x7fff001fefb5 = t192;
    *(uint8_t*)0x7fff001fefb4 = t193;
    *(uint8_t*)0x7fff001fefb3 = t194;
    *(uint8_t*)0x7fff001fefb2 = t195;
    *(uint8_t*)0x7fff001fefb1 = t196;
    *(uint64_t*)0x7fff001fefb0 = v7584;

    // 0x1424f3065: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x80;
    *(uint8_t*)0x7fff001fefde = 0x9e;
    *(uint8_t*)0x7fff001fefdd = 0xd9;
    *(uint8_t*)0x7fff001fefdc = 0x8d;
    *(uint8_t*)0x7fff001fefdb = 0x3;
    *(uint8_t*)0x7fff001fefda = 0x2c;
    *(uint8_t*)0x7fff001fefd9 = 0xfa;
    *(uint64_t*)0x7fff001fefd8 = v7839;

    // 0x1403c9f1e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x1403c9f23;

    // 0x1403c9f2b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x9f;
    *(uint64_t*)0x7fff001feff8 = 0x1403c9f2f;

    // 0x140026e82: push rsi
    *(uint8_t*)0x7fff001feff7 = t197;
    *(uint8_t*)0x7fff001feff6 = t198;
    *(uint8_t*)0x7fff001feff5 = t199;
    *(uint8_t*)0x7fff001feff4 = t200;
    *(uint8_t*)0x7fff001feff3 = t201;
    *(uint8_t*)0x7fff001feff2 = t202;
    *(uint8_t*)0x7fff001feff1 = t203;
    *(uint64_t*)0x7fff001feff0 = v8060;

    // 0x140026e83: push rbx
    *(uint8_t*)0x7fff001fefef = t204;
    *(uint8_t*)0x7fff001fefee = t205;
    *(uint8_t*)0x7fff001fefed = t206;
    *(uint8_t*)0x7fff001fefec = t207;
    *(uint8_t*)0x7fff001fefeb = t208;
    *(uint8_t*)0x7fff001fefea = t209;
    *(uint8_t*)0x7fff001fefe9 = t210;
    *(uint64_t*)0x7fff001fefe8 = v8090;

    // 0x140026ef9: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x6e;
    *(uint64_t*)0x7fff001fefb8 = 0x140026efb;

    // 0xb7c7aa88048898e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
