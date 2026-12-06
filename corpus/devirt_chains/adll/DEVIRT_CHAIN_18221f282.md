# Devirtualized pseudocode — chain adll_18221f282

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221f282` |
| seed | `0x74cd6b4104ae2623` |
| insns_emulated | `991` |
| expected_insns | `900` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 885 |
| raw mem_writes | 1123 |
| stmts after lifting | 2008 |
| constant-only writes before fold | 1374 |
| constant-only writes after fold  | 1374 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 673 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xef3ac0e947a1fc7f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2866 - v2864)
    t2 = (v3104 + v3188)
    t3 = (v3563 - v3565)
    t4 = (v4114 - v4116)
    t5 = (v4118 - v4069)
    t6 = (v4136 - v4132)
    t7 = (v4152 + v4144)
    t8 = (v4069 + v4116)
    t9 = (v4162 + v4132)
   t10 = (v6048 + v6056)
   t11 = (v6058 - v6037)
   t12 = (v6116 * v6056)
   t13 = (v6118 + v6048)
   t14 = (v6122 - v6037)
   t15 = (v6155 - v6189)
   t16 = (v6189 + v6163)
   t17 = (v6209 + v6201)
   t18 = (v6380 - v6378)
   t19 = (v6394 - v6378)
   t20 = (v6504 + v6512)
   t21 = (v6514 - v6493)
   t22 = (v6528 * v6512)
   t23 = (v6530 + v6504)
   t24 = (v6534 - v6493)
   t25 = (v6552 - v6524)
   t26 = (v6524 + v6560)
   t27 = (v6643 * v6645)
   t28 = (v6895 - v6897)
   t29 = (v6919 - v6911)
   t30 = (v6933 * v6935)
   t31 = (v6935 - v6911)
   t32 = (v6937 - v6911)
   t33 = extract<63:56>(v2056)
   t34 = extract<55:48>(v2056)
   t35 = extract<47:40>(v2056)
   t36 = extract<39:32>(v2056)
   t37 = extract<31:24>(v2056)
   t38 = extract<23:16>(v2056)
   t39 = extract<15:8>(v2056)
   t40 = extract<63:56>(v2055)
   t41 = extract<55:48>(v2055)
   t42 = extract<47:40>(v2055)
   t43 = extract<39:32>(v2055)
   t44 = extract<31:24>(v2055)
   t45 = extract<23:16>(v2055)
   t46 = extract<15:8>(v2055)
   t47 = extract<63:56>(v2049)
   t48 = extract<55:48>(v2049)
   t49 = extract<47:40>(v2049)
   t50 = extract<39:32>(v2049)
   t51 = extract<31:24>(v2049)
   t52 = extract<23:16>(v2049)
   t53 = extract<15:8>(v2049)
   t54 = extract<63:56>(v2053)
   t55 = extract<55:48>(v2053)
   t56 = extract<47:40>(v2053)
   t57 = extract<39:32>(v2053)
   t58 = extract<31:24>(v2053)
   t59 = extract<23:16>(v2053)
   t60 = extract<15:8>(v2053)
   t61 = extract<63:56>(v2054)
   t62 = extract<55:48>(v2054)
   t63 = extract<47:40>(v2054)
   t64 = extract<39:32>(v2054)
   t65 = extract<31:24>(v2054)
   t66 = extract<23:16>(v2054)
   t67 = extract<15:8>(v2054)
   t68 = extract<63:56>(v2050)
   t69 = extract<55:48>(v2050)
   t70 = extract<47:40>(v2050)
   t71 = extract<39:32>(v2050)
   t72 = extract<31:24>(v2050)
   t73 = extract<23:16>(v2050)
   t74 = extract<15:8>(v2050)
   t75 = extract<63:56>(v2059)
   t76 = extract<55:48>(v2059)
   t77 = extract<47:40>(v2059)
   t78 = extract<39:32>(v2059)
   t79 = extract<31:24>(v2059)
   t80 = extract<23:16>(v2059)
   t81 = extract<15:8>(v2059)
   t82 = extract<63:56>(v2058)
   t83 = extract<55:48>(v2058)
   t84 = extract<47:40>(v2058)
   t85 = extract<39:32>(v2058)
   t86 = extract<31:24>(v2058)
   t87 = extract<23:16>(v2058)
   t88 = extract<15:8>(v2058)
   t89 = extract<63:56>(v2057)
   t90 = extract<55:48>(v2057)
   t91 = extract<47:40>(v2057)
   t92 = extract<39:32>(v2057)
   t93 = extract<31:24>(v2057)
   t94 = extract<23:16>(v2057)
   t95 = extract<15:8>(v2057)
   t96 = extract<63:56>(v2048)
   t97 = extract<55:48>(v2048)
   t98 = extract<47:40>(v2048)
   t99 = extract<39:32>(v2048)
  t100 = extract<31:24>(v2048)
  t101 = extract<23:16>(v2048)
  t102 = extract<15:8>(v2048)
  t103 = extract<63:56>(v2051)
  t104 = extract<55:48>(v2051)
  t105 = extract<47:40>(v2051)
  t106 = extract<39:32>(v2051)
  t107 = extract<31:24>(v2051)
  t108 = extract<23:16>(v2051)
  t109 = extract<15:8>(v2051)
  t110 = extract<63:56>(v2805)
  t111 = extract<55:48>(v2805)
  t112 = extract<47:40>(v2805)
  t113 = extract<39:32>(v2805)
  t114 = extract<31:24>(v2805)
  t115 = extract<23:16>(v2805)
  t116 = extract<15:8>(v2805)
  t117 = extract<63:56>(v2864)
  t118 = extract<55:48>(v2864)
  t119 = extract<47:40>(v2864)
  t120 = extract<39:32>(v2864)
  t121 = extract<31:24>(v2864)
  t122 = extract<23:16>(v2864)
  t123 = extract<15:8>(v2864)
  t124 = extract<63:56>(v2961)
  t125 = extract<55:48>(v2961)
  t126 = extract<47:40>(v2961)
  t127 = extract<39:32>(v2961)
  t128 = extract<31:24>(v2961)
  t129 = extract<23:16>(v2961)
  t130 = extract<15:8>(v2961)
  t131 = extract<63:56>(v2974)
  t132 = extract<55:48>(v2974)
  t133 = extract<47:40>(v2974)
  t134 = extract<39:32>(v2974)
  t135 = extract<31:24>(v2974)
  t136 = extract<23:16>(v2974)
  t137 = extract<15:8>(v2974)
  t138 = extract<63:56>(v2987)
  t139 = extract<55:48>(v2987)
  t140 = extract<47:40>(v2987)
  t141 = extract<39:32>(v2987)
  t142 = extract<31:24>(v2987)
  t143 = extract<23:16>(v2987)
  t144 = extract<15:8>(v2987)
  t145 = extract<63:56>(v3000)
  t146 = extract<55:48>(v3000)
  t147 = extract<47:40>(v3000)
  t148 = extract<39:32>(v3000)
  t149 = extract<31:24>(v3000)
  t150 = extract<23:16>(v3000)
  t151 = extract<15:8>(v3000)
  t152 = extract<63:56>(v3013)
  t153 = extract<55:48>(v3013)
  t154 = extract<47:40>(v3013)
  t155 = extract<39:32>(v3013)
  t156 = extract<31:24>(v3013)
  t157 = extract<23:16>(v3013)
  t158 = extract<15:8>(v3013)
  t159 = extract<63:56>(v3026)
  t160 = extract<55:48>(v3026)
  t161 = extract<47:40>(v3026)
  t162 = extract<39:32>(v3026)
  t163 = extract<31:24>(v3026)
  t164 = extract<23:16>(v3026)
  t165 = extract<15:8>(v3026)
  t166 = extract<63:56>(v3039)
  t167 = extract<55:48>(v3039)
  t168 = extract<47:40>(v3039)
  t169 = extract<39:32>(v3039)
  t170 = extract<31:24>(v3039)
  t171 = extract<23:16>(v3039)
  t172 = extract<15:8>(v3039)
  t173 = extract<63:56>(v3065)
  t174 = extract<55:48>(v3065)
  t175 = extract<47:40>(v3065)
  t176 = extract<39:32>(v3065)
  t177 = extract<31:24>(v3065)
  t178 = extract<23:16>(v3065)
  t179 = extract<15:8>(v3065)
  t180 = extract<63:56>(v3207)
  t181 = extract<55:48>(v3207)
  t182 = extract<47:40>(v3207)
  t183 = extract<39:32>(v3207)
  t184 = extract<31:24>(v3207)
  t185 = extract<23:16>(v3207)
  t186 = extract<15:8>(v3207)
  t187 = extract<63:56>(v6225)
  t188 = extract<55:48>(v6225)
  t189 = extract<47:40>(v6225)
  t190 = extract<39:32>(v6225)
  t191 = extract<31:24>(v6225)
  t192 = extract<23:16>(v6225)
  t193 = extract<15:8>(v6225)
  t194 = extract<63:56>(v6588)
  t195 = extract<55:48>(v6588)
  t196 = extract<47:40>(v6588)
  t197 = extract<39:32>(v6588)
  t198 = extract<31:24>(v6588)
  t199 = extract<23:16>(v6588)
  t200 = extract<15:8>(v6588)
  t201 = extract<63:56>(v7393)
  t202 = extract<55:48>(v7393)
  t203 = extract<47:40>(v7393)
  t204 = extract<39:32>(v7393)
  t205 = extract<31:24>(v7393)
  t206 = extract<23:16>(v7393)
  t207 = extract<15:8>(v7393)
  t208 = extract<63:56>(v7383)
  t209 = extract<55:48>(v7383)
  t210 = extract<47:40>(v7383)
  t211 = extract<39:32>(v7383)
  t212 = extract<31:24>(v7383)
  t213 = extract<23:16>(v7383)
  t214 = extract<15:8>(v7383)
  t215 = extract<63:56>(v7349)
  t216 = extract<55:48>(v7349)
  t217 = extract<47:40>(v7349)
  t218 = extract<39:32>(v7349)
  t219 = extract<31:24>(v7349)
  t220 = extract<23:16>(v7349)
  t221 = extract<15:8>(v7349)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822f1cff: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822cfc17: mov rbp, rsp
    rbp = v2770;

    // 0x1822cfc21: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822cfc29: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x1822cfc32: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1822cfc61: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1822cfc6a: sub rdi, r9
    rdi = t1;

    // 0x1822cfc82: mov rax, r12
    rax = v2673;

    // 0x1822cfcc4: mov rdx, qword ptr [rax + 0x28]
    rdx = v2055;

    // 0x1822cfccf: mov rdx, qword ptr [rax + 0x30]
    rdx = v2049;

    // 0x1822cfcda: mov rdx, qword ptr [rax + 0x38]
    rdx = v2053;

    // 0x1822cfce2: mov rdx, qword ptr [rax + 0x68]
    rdx = v2050;

    // 0x1822cfced: mov rdx, qword ptr [rax + 0xd8]
    rdx = v2059;

    // 0x1822cfcfb: mov rdx, qword ptr [rax + 0x118]
    rdx = v2058;

    // 0x1822cfd09: mov rdx, qword ptr [rax + 0x130]
    rdx = v2057;

    // 0x1822cfd17: mov rdx, qword ptr [rax + 0x148]
    rdx = v2484;

    // 0x1822cfd22: mov rdx, qword ptr [rax + 0x168]
    rdx = v2051;

    // 0x1822cfd30: mov rdx, qword ptr [rax + 0x188]
    rdx = v2598;

    // 0x1822cfd3b: mov rdx, qword ptr [rax + 0x190]
    rdx = v2652;

    // 0x1822cfd49: mov r14, qword ptr [rax + 0x160]
    r14 = v2048;

    // 0x1822cfd5e: mov r10, r8
    r10 = v3106;

    // 0x1822cfd78: mov rdi, rsi
    rdi = v2940;

    // 0x1822cfd7b: imul rdi, rax
    rdi = v3150;

    // 0x1822cfda4: add r14, rax
    r14 = t2;

    // 0x1822cfdae: mov r9, r8
    r9 = v3106;

    // 0x1822cfdc0: or r9, r11
    r9 = v3121;

    // 0x1822cfdd5: mov r14, r8
    r14 = v3106;

    // 0x1822cfdf0: or r10, r14
    r10 = v3278;

    // 0x1822cfdf3: mov r11, r8
    r11 = v3106;

    // 0x1822cfe19: add rbx, r10
    rbx = v3376;

    // 0x1822cfe27: add r9, rbx
    r9 = v3258;

    // 0x1822cfe2a: sub r10, rbx
    r10 = v3405;

    // 0x1822cfe67: imul r14, r12
    r14 = v3457;

    // 0x1822cfe6e: mov r15, qword ptr [rbp - 0x10]
    r15 = v2851;

    // 0x1822cfe97: mov rdi, rax
    rdi = v3514;

    // 0x1822cfeb2: mov r9, rbx
    r9 = v3561;

    // 0x1822cfeb5: mov r11, qword ptr [rbp - 0x20]
    r11 = v2805;

    // 0x1822cfeb9: sub r9, r11
    r9 = t3;

    // 0x1822cfec0: imul r10, r12
    r10 = v3553;

    // 0x1822cff09: imul r11, r12
    r11 = v3651;

    // 0x1822cff0d: mov r10, rbx
    r10 = v3561;

    // 0x1822cff10: mov rdi, rbx
    rdi = v3561;

    // 0x1822cff33: add r9, rbx
    r9 = v3709;

    // 0x1822cff4a: imul rsi, r12
    rsi = v2940;

    // 0x1822cff89: imul rsi, r12
    rsi = v3803;

    // 0x1822cffd7: sub rcx, r9
    rcx = v3893;

    // 0x1822cfff1: add rsi, r9
    rsi = v3919;

    // 0x1822cfff8: add rsi, r11
    rsi = v3938;

    // 0x1822d002c: imul r11, r12
    r11 = v3997;

    // 0x1822d0030: mov r9, qword ptr [rbp - 0x48]
    r9 = v3078;

    // 0x1822d005b: add rbx, r14
    rbx = v4047;

    // 0x1822d008c: mov rcx, rdi
    rcx = v3665;

    // 0x1822d008f: mov r10, qword ptr [rbp - 8]
    r10 = v2987;

    // 0x1822d0093: sub rcx, r10
    rcx = t4;

    // 0x1822d0096: mov rax, r15
    rax = v3495;

    // 0x1822d009d: imul r9, r12
    r9 = v4106;

    // 0x1822d00a1: sub rcx, r14
    rcx = t5;

    // 0x1822d00a4: sub rcx, r9
    rcx = t6;

    // 0x1822d00b1: add r11, rcx
    r11 = t7;

    // 0x1822d00b4: add r14, r10
    r14 = t8;

    // 0x1822d00b7: add r14, r9
    r14 = t9;

    // 0x1822d00be: add r14, r11
    r14 = v4170;

    // 0x1822d00e1: mov r10, rax
    r10 = v4217;

    // 0x1822d00ee: mov r11, r8
    r11 = v3106;

    // 0x1822d00f1: xor r11, r9
    r11 = v4227;

    // 0x1822d00f8: mov rcx, r11
    rcx = v4238;

    // 0x1822d00ff: mov r13, r11
    r13 = v4238;

    // 0x1822d0113: mov rdx, r8
    rdx = v3106;

    // 0x1822d0116: xor rdx, rax
    rdx = v4267;

    // 0x1822d011d: mov rcx, rdx
    rcx = v4278;

    // 0x1822d0124: mov rdi, rdx
    rdi = v4278;

    // 0x1822d0156: mov rdx, r8
    rdx = v3106;

    // 0x1822d0159: xor rdx, rax
    rdx = v4346;

    // 0x1822d0160: mov rcx, rdx
    rcx = v4357;

    // 0x1822d0167: mov rdi, rdx
    rdi = v4357;

    // 0x1822d0192: mov rdi, r8
    rdi = v3106;

    // 0x1822d0195: xor rdi, rdx
    rdi = v4413;

    // 0x1822d019c: mov rcx, rdi
    rcx = v4424;

    // 0x1822d01a3: mov r11, rdi
    r11 = v4424;

    // 0x1822d01e1: xor r8, rax
    r8 = v4511;

    // 0x1822d01e8: mov rcx, r8
    rcx = v4520;

    // 0x1822d01ef: mov rdx, r8
    rdx = v4520;

    // 0x1822d0220: mov rax, qword ptr [rbp - 8]
    rax = v2987;

    // 0x1822d0224: mov rax, qword ptr [r15 + rax]
    rax = v3604;

    // 0x1822d0240: mov rdi, rcx
    rdi = v4616;

    // 0x1822d024d: mov rdx, rsi
    rdx = v4614;

    // 0x1822d0250: mov r8, rsi
    r8 = v4614;

    // 0x1822d0253: xor rdx, rax
    rdx = v4620;

    // 0x1822d025a: mov rcx, rdx
    rcx = v4633;

    // 0x1822d0261: mov rsi, rdx
    rsi = v4633;

    // 0x1822d026e: mov r10, rdi
    r10 = v4662;

    // 0x1822d0286: mov rdx, r8
    rdx = v4624;

    // 0x1822d0289: xor rdx, rax
    rdx = v4693;

    // 0x1822d0290: mov rcx, rdx
    rcx = v4704;

    // 0x1822d0297: mov rdi, rdx
    rdi = v4704;

    // 0x1822d02b5: mov rdx, r8
    rdx = v4624;

    // 0x1822d02b8: mov r11, r8
    r11 = v4624;

    // 0x1822d02bb: xor rdx, rax
    rdx = v4751;

    // 0x1822d02c2: mov rcx, rdx
    rcx = v4764;

    // 0x1822d02c9: mov r8, rdx
    r8 = v4764;

    // 0x1822d0305: sub rdi, r9
    rdi = v4833;

    // 0x1822d0308: imul rdi, qword ptr [rbp - 0x50]
    rdi = v4835;

    // 0x1822d031d: mov r8, r11
    r8 = v4755;

    // 0x1822d0320: mov r10, r11
    r10 = v4755;

    // 0x1822d032a: xor r8, rdx
    r8 = v4856;

    // 0x1822d0331: mov rcx, r8
    rcx = v4880;

    // 0x1822d0338: mov r11, r8
    r11 = v4880;

    // 0x1822d0361: mov r11, rcx
    r11 = v4951;

    // 0x1822d036e: mov rdx, r10
    rdx = v4860;

    // 0x1822d0371: xor rdx, rax
    rdx = v4955;

    // 0x1822d0378: mov rcx, rdx
    rcx = v4966;

    // 0x1822d037f: mov r8, rdx
    r8 = v4966;

    // 0x1822d03a8: add rdi, r9
    rdi = v4843;

    // 0x1822d03ab: mov rax, r8
    rax = v5026;

    // 0x1822d03c2: add r10, rdi
    r10 = v5044;

    // 0x1822d03cf: mov rax, qword ptr [rbp - 0x48]
    rax = v3078;

    // 0x1822d03d3: mov r8, rax
    r8 = v5086;

    // 0x1822d03d6: xor r8, rdi
    r8 = v5084;

    // 0x1822d03dd: mov rcx, r8
    rcx = v5097;

    // 0x1822d03e4: mov rsi, r8
    rsi = v5097;

    // 0x1822d03f8: mov r11, rax
    r11 = v5086;

    // 0x1822d03fb: mov rbx, rax
    rbx = v5086;

    // 0x1822d03fe: xor r11, rdx
    r11 = v5126;

    // 0x1822d0405: mov rcx, r11
    rcx = v5139;

    // 0x1822d040c: mov rax, r11
    rax = v5139;

    // 0x1822d043e: mov rsi, rbx
    rsi = v5130;

    // 0x1822d0441: xor rsi, rdx
    rsi = v5206;

    // 0x1822d0448: mov rcx, rsi
    rcx = v5217;

    // 0x1822d044f: mov r8, rsi
    r8 = v5217;

    // 0x1822d0470: mov r15, qword ptr [rbp - 0x40]
    r15 = v2818;

    // 0x1822d0477: mov r8, qword ptr [rbp - 0x10]
    r8 = v2851;

    // 0x1822d04aa: mov rdi, rbx
    rdi = v5130;

    // 0x1822d04ad: xor rdi, rdx
    rdi = v5322;

    // 0x1822d04b4: mov rcx, rdi
    rcx = v5333;

    // 0x1822d04bb: mov r11, rdi
    r11 = v5333;

    // 0x1822d04f4: mov r11, rbx
    r11 = v5130;

    // 0x1822d04f7: xor r11, rdi
    r11 = v5416;

    // 0x1822d04fe: mov rcx, r11
    rcx = v5427;

    // 0x1822d0505: mov rdx, r11
    rdx = v5427;

    // 0x1822d050c: shr rdx, cl
    rdx = v5442;

    // 0x1822d0527: sub rdx, r14
    rdx = v5494;

    // 0x1822d0534: mov r11, rbx
    r11 = v5130;

    // 0x1822d0537: xor r11, rsi
    r11 = v5510;

    // 0x1822d053e: mov rcx, r11
    rcx = v5521;

    // 0x1822d0545: mov rdi, r11
    rdi = v5521;

    // 0x1822d056d: mov rsi, rbx
    rsi = v5130;

    // 0x1822d0570: mov rax, rbx
    rax = v5130;

    // 0x1822d0573: xor rsi, rdx
    rsi = v5571;

    // 0x1822d057a: mov rcx, rsi
    rcx = v5584;

    // 0x1822d0581: mov rbx, rsi
    rbx = v5584;

    // 0x1822d05ac: mov rsi, rax
    rsi = v5575;

    // 0x1822d05af: mov r12, rax
    r12 = v5575;

    // 0x1822d05b2: xor rsi, rdx
    rsi = v5640;

    // 0x1822d05b9: mov rcx, rsi
    rcx = v5653;

    // 0x1822d05c0: mov rbx, rsi
    rbx = v5653;

    // 0x1822d05e8: mov r8, qword ptr [rbp - 0x18]
    r8 = v3871;

    // 0x1822d05f3: add rdx, r10
    rdx = v5076;

    // 0x1822d061e: mov rax, r12
    rax = v5644;

    // 0x1822d0621: mov r15, r12
    r15 = v5644;

    // 0x1822d0624: xor rax, r11
    rax = v5770;

    // 0x1822d062b: mov rcx, rax
    rcx = v5783;

    // 0x1822d0632: mov r12, rax
    r12 = v5783;

    // 0x1822d065b: mov r11, rcx
    r11 = v5854;

    // 0x1822d0668: mov r12, r15
    r12 = v5774;

    // 0x1822d066b: xor r12, rax
    r12 = v5858;

    // 0x1822d0672: mov rcx, r12
    rcx = v5869;

    // 0x1822d0679: mov r8, r12
    r8 = v5869;

    // 0x1822d0697: mov rax, r8
    rax = v5918;

    // 0x1822d069d: sub rax, r14
    rax = v5938;

    // 0x1822d06a0: sub rax, r9
    rax = v5946;

    // 0x1822d06a3: sub rax, rsi
    rax = v5954;

    // 0x1822d06b7: add rdx, rsi
    rdx = v5980;

    // 0x1822d06cb: mov r14, r11
    r14 = v5900;

    // 0x1822d06ce: add rax, rcx
    rax = v5998;

    // 0x1822d06d1: mov r11, rax
    r11 = v6012;

    // 0x1822d06e2: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2818;

    // 0x1822d06f3: mov r8, qword ptr [rbp - 0x60]
    r8 = v3052;

    // 0x1822d06fa: mov r10, qword ptr [rbp - 0x20]
    r10 = v2805;

    // 0x1822d06fe: lea rax, [rdx + r10]
    rax = t10;

    // 0x1822d0702: sub rax, rcx
    rax = t11;

    // 0x1822d0718: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4480;

    // 0x1822d0731: imul rdi, r10
    rdi = t12;

    // 0x1822d0735: add rdi, rdx
    rdi = t13;

    // 0x1822d073e: mov r9, qword ptr [rbp - 0x70]
    r9 = v5744;

    // 0x1822d0748: sub rdi, rcx
    rdi = t14;

    // 0x1822d075a: imul rax, rcx
    rax = v6060;

    // 0x1822d075e: sub rdi, rax
    rdi = t15;

    // 0x1822d0761: add rax, rsi
    rax = t16;

    // 0x1822d076e: add rcx, rax
    rcx = t17;

    // 0x1822d0775: mov rdx, r14
    rdx = v6010;

    // 0x1822d0778: add rcx, rdi
    rcx = v6211;

    // 0x1822d077b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2893;

    // 0x1822d07a2: add rax, rsi
    rax = v6263;

    // 0x1822d07a5: imul rax, qword ptr [rbp - 0x50]
    rax = v6265;

    // 0x1822d07be: mov r14, qword ptr [rbp - 0x90]
    r14 = v4997;

    // 0x1822d07cd: sub rsi, rax
    rsi = v6288;

    // 0x1822d07dd: mov rax, qword ptr [rbp - 0x88]
    rax = v5296;

    // 0x1822d07e8: sub rsi, r12
    rsi = v6323;

    // 0x1822d07f8: mov r13, qword ptr [rbp - 0x80]
    r13 = v5458;

    // 0x1822d0800: or r13, rax
    r13 = v6341;

    // 0x1822d0803: mov rax, qword ptr [rbp - 0xf8]
    rax = v2948;

    // 0x1822d080a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2974;

    // 0x1822d0811: sub rcx, rax
    rcx = t18;

    // 0x1822d0818: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3013;

    // 0x1822d081f: sub rbx, rax
    rbx = t19;

    // 0x1822d0822: sub rbx, rcx
    rbx = v6396;

    // 0x1822d0829: add rbx, rcx
    rbx = v6390;

    // 0x1822d083a: lea r10, [rbx + rax]
    r10 = v6378;

    // 0x1822d083e: sub rdi, rbx
    rdi = v6426;

    // 0x1822d0848: add r10, rbx
    r10 = v6430;

    // 0x1822d084b: sub rdi, rbx
    rdi = v6432;

    // 0x1822d0852: add rdi, r10
    rdi = v6452;

    // 0x1822d0871: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3052;

    // 0x1822d0878: mov rax, qword ptr [rbp - 0xe0]
    rax = v2864;

    // 0x1822d087f: lea rbx, [r10 + rax]
    rbx = t20;

    // 0x1822d0883: sub rbx, rdi
    rbx = t21;

    // 0x1822d0886: imul rbx, qword ptr [rbp - 0x20]
    rbx = v6516;

    // 0x1822d0895: imul r15, rax
    r15 = t22;

    // 0x1822d0899: add r15, r10
    r15 = t23;

    // 0x1822d08a9: sub r15, rdi
    r15 = t24;

    // 0x1822d08af: sub r15, rbx
    r15 = t25;

    // 0x1822d08b6: add rbx, r10
    rbx = t26;

    // 0x1822d08b9: add rbx, r15
    rbx = v6580;

    // 0x1822d08c0: mov r15, qword ptr [rbp - 0x120]
    r15 = v3000;

    // 0x1822d08c7: mov rax, qword ptr [rbp - 0x98]
    rax = v4755;

    // 0x1822d08ce: sub r15, rax
    r15 = v6607;

    // 0x1822d08d5: add r15, rax
    r15 = v6609;

    // 0x1822d08d8: sub r10, r15
    r10 = v6560;

    // 0x1822d08e9: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3026;

    // 0x1822d08f0: imul rdi, rbx
    rdi = t27;

    // 0x1822d08f4: sub rbx, r15
    rbx = v6645;

    // 0x1822d08f7: sub rbx, r10
    rbx = v6651;

    // 0x1822d08fa: sub rdi, r15
    rdi = v6647;

    // 0x1822d08fd: sub rdi, r10
    rdi = v6667;

    // 0x1822d0900: add r10, r15
    r10 = v6623;

    // 0x1822d0903: mov r15, r9
    r15 = v6144;

    // 0x1822d090a: sub rdi, rbx
    rdi = v6675;

    // 0x1822d090d: add r10, rbx
    r10 = v6693;

    // 0x1822d0914: add r10, rdi
    r10 = v6713;

    // 0x1822d091b: mov rax, qword ptr [rbp - 0x38]
    rax = v6163;

    // 0x1822d0926: mov rbx, qword ptr [rbp - 0x100]
    rbx = v3207;

    // 0x1822d0931: sub rax, rbx
    rax = v6738;

    // 0x1822d094b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6101;

    // 0x1822d0953: mov rax, qword ptr [rbp - 0x110]
    rax = v3188;

    // 0x1822d095a: lea r10, [rax + rcx]
    r10 = v6778;

    // 0x1822d095e: add r9, rax
    r9 = v6778;

    // 0x1822d0961: mov rax, qword ptr [rbp - 0xc8]
    rax = v3731;

    // 0x1822d096f: sub r10, rbx
    r10 = v6780;

    // 0x1822d0972: sub r9, rbx
    r9 = v6782;

    // 0x1822d0975: add rax, rbx
    rax = v6792;

    // 0x1822d097c: sub r10, rdi
    r10 = v6800;

    // 0x1822d097f: sub r9, rdi
    r9 = v6808;

    // 0x1822d0982: add rax, rdi
    rax = v6816;

    // 0x1822d0989: sub r9, r10
    r9 = v6836;

    // 0x1822d098c: add rax, r10
    rax = v6844;

    // 0x1822d0993: add rax, r9
    rax = v6864;

    // 0x1822d099d: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3065;

    // 0x1822d09a4: mov rax, qword ptr [rbp - 0xa8]
    rax = v4599;

    // 0x1822d09ab: sub rbx, rax
    rbx = t28;

    // 0x1822d09b2: add rbx, rax
    rbx = v6897;

    // 0x1822d09b5: mov r10, qword ptr [rbp - 0x138]
    r10 = v3039;

    // 0x1822d09bc: sub r10, rbx
    r10 = t29;

    // 0x1822d09cd: mov r9, qword ptr [rbp - 0x140]
    r9 = v2961;

    // 0x1822d09d4: imul rdi, r9
    rdi = t30;

    // 0x1822d09d8: sub r9, rbx
    r9 = t31;

    // 0x1822d09db: sub r9, r10
    r9 = v6941;

    // 0x1822d09de: sub rdi, rbx
    rdi = t32;

    // 0x1822d09e1: sub rdi, r10
    rdi = v6957;

    // 0x1822d09e4: add r10, rbx
    r10 = v6911;

    // 0x1822d09eb: sub rdi, r9
    rdi = v6965;

    // 0x1822d09ee: add r10, r9
    r10 = v6973;

    // 0x1822d09f5: add r10, rdi
    r10 = v6993;

    // 0x1822d09ff: mov rax, qword ptr [rbp - 0xd0]
    rax = v3514;

    // 0x1822d0a06: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3969;

    // 0x1822d0a1d: imul r9, qword ptr [rbp - 0x50]
    r9 = v7038;

    // 0x1822d0a22: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3078;

    // 0x1822d0a39: sub rsi, r11
    rsi = v6347;

    // 0x1822d0a49: mov rbx, r15
    rbx = v6691;

    // 0x1822d0a50: mov rcx, rdx
    rcx = v6223;

    // 0x1822d0a53: or rbx, rdx
    rbx = v6223;

    // 0x1822d0a56: or rbx, r13
    rbx = v6371;

    // 0x1822d0a59: or rbx, r14
    rbx = v6306;

    // 0x1822d0a67: add r9, rbx
    r9 = v7129;

    // 0x1822d0a71: mov rax, qword ptr [rbp - 0xa0]
    rax = v5026;

    // 0x1822d0a78: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5918;

    // 0x1822d0aa1: add r10, r9
    r10 = v7188;

    // 0x1822d0aba: sub rsi, rdi
    rsi = v7078;

    // 0x1822d0ace: add r9, qword ptr [rbp - 0xb8]
    r9 = v3091;

    // 0x1822d0ad9: add r9, qword ptr [rbp - 0x78]
    r9 = v7255;

    // 0x1822d0add: add r9, r12
    r9 = v7263;

    // 0x1822d0ae0: add r9, r11
    r9 = v7271;

    // 0x1822d0ae3: add r9, rdi
    r9 = v7279;

    // 0x1822d0ae6: add r9, r10
    r9 = v7287;

    // 0x1822d0afa: mov r12, r8
    r12 = v6233;

    // 0x1822d0b04: pop rbp
    rbp = v2057;

    // 0x1822232c5: mov rsp, r12
    rsp = v7321;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6225;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6472;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6588;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6717;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6876;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7005;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7137;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7403;

    // 0x18005c632: mov rsi, rdx
    rsi = v7357;

    // 0x18005c639: mov rax, rsi
    rax = v7469;

    // 0x18005c640: mov rcx, rsi
    rcx = v7469;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7524;

    // 0x18005c697: mov rax, r11
    rax = v7554;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0xef3ac0e947a1fc7f;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t33;
    *(uint8_t*)0x7fff001fee4e = t34;
    *(uint8_t*)0x7fff001fee4d = t35;
    *(uint8_t*)0x7fff001fee4c = t36;
    *(uint8_t*)0x7fff001fee4b = t37;
    *(uint8_t*)0x7fff001fee4a = t38;
    *(uint8_t*)0x7fff001fee49 = t39;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t40;
    *(uint8_t*)0x7fff001fee6e = t41;
    *(uint8_t*)0x7fff001fee6d = t42;
    *(uint8_t*)0x7fff001fee6c = t43;
    *(uint8_t*)0x7fff001fee6b = t44;
    *(uint8_t*)0x7fff001fee6a = t45;
    *(uint8_t*)0x7fff001fee69 = t46;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t47;
    *(uint8_t*)0x7fff001fee76 = t48;
    *(uint8_t*)0x7fff001fee75 = t49;
    *(uint8_t*)0x7fff001fee74 = t50;
    *(uint8_t*)0x7fff001fee73 = t51;
    *(uint8_t*)0x7fff001fee72 = t52;
    *(uint8_t*)0x7fff001fee71 = t53;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t54;
    *(uint8_t*)0x7fff001fee7e = t55;
    *(uint8_t*)0x7fff001fee7d = t56;
    *(uint8_t*)0x7fff001fee7c = t57;
    *(uint8_t*)0x7fff001fee7b = t58;
    *(uint8_t*)0x7fff001fee7a = t59;
    *(uint8_t*)0x7fff001fee79 = t60;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t61;
    *(uint8_t*)0x7fff001fee96 = t62;
    *(uint8_t*)0x7fff001fee95 = t63;
    *(uint8_t*)0x7fff001fee94 = t64;
    *(uint8_t*)0x7fff001fee93 = t65;
    *(uint8_t*)0x7fff001fee92 = t66;
    *(uint8_t*)0x7fff001fee91 = t67;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t68;
    *(uint8_t*)0x7fff001feeae = t69;
    *(uint8_t*)0x7fff001feead = t70;
    *(uint8_t*)0x7fff001feeac = t71;
    *(uint8_t*)0x7fff001feeab = t72;
    *(uint8_t*)0x7fff001feeaa = t73;
    *(uint8_t*)0x7fff001feea9 = t74;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t75;
    *(uint8_t*)0x7fff001fef1e = t76;
    *(uint8_t*)0x7fff001fef1d = t77;
    *(uint8_t*)0x7fff001fef1c = t78;
    *(uint8_t*)0x7fff001fef1b = t79;
    *(uint8_t*)0x7fff001fef1a = t80;
    *(uint8_t*)0x7fff001fef19 = t81;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t82;
    *(uint8_t*)0x7fff001fef5e = t83;
    *(uint8_t*)0x7fff001fef5d = t84;
    *(uint8_t*)0x7fff001fef5c = t85;
    *(uint8_t*)0x7fff001fef5b = t86;
    *(uint8_t*)0x7fff001fef5a = t87;
    *(uint8_t*)0x7fff001fef59 = t88;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t89;
    *(uint8_t*)0x7fff001fef76 = t90;
    *(uint8_t*)0x7fff001fef75 = t91;
    *(uint8_t*)0x7fff001fef74 = t92;
    *(uint8_t*)0x7fff001fef73 = t93;
    *(uint8_t*)0x7fff001fef72 = t94;
    *(uint8_t*)0x7fff001fef71 = t95;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t96;
    *(uint8_t*)0x7fff001fefa6 = t97;
    *(uint8_t*)0x7fff001fefa5 = t98;
    *(uint8_t*)0x7fff001fefa4 = t99;
    *(uint8_t*)0x7fff001fefa3 = t100;
    *(uint8_t*)0x7fff001fefa2 = t101;
    *(uint8_t*)0x7fff001fefa1 = t102;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t103;
    *(uint8_t*)0x7fff001fefae = t104;
    *(uint8_t*)0x7fff001fefad = t105;
    *(uint8_t*)0x7fff001fefac = t106;
    *(uint8_t*)0x7fff001fefab = t107;
    *(uint8_t*)0x7fff001fefaa = t108;
    *(uint8_t*)0x7fff001fefa9 = t109;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t33;
    *(uint8_t*)0x7fff001fee26 = t34;
    *(uint8_t*)0x7fff001fee25 = t35;
    *(uint8_t*)0x7fff001fee24 = t36;
    *(uint8_t*)0x7fff001fee23 = t37;
    *(uint8_t*)0x7fff001fee22 = t38;
    *(uint8_t*)0x7fff001fee21 = t39;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221f299: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822f1d10: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822f1d21: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822cfc16: push rbp
    *(uint8_t*)0x7fff001fee37 = t89;
    *(uint8_t*)0x7fff001fee36 = t90;
    *(uint8_t*)0x7fff001fee35 = t91;
    *(uint8_t*)0x7fff001fee34 = t92;
    *(uint8_t*)0x7fff001fee33 = t93;
    *(uint8_t*)0x7fff001fee32 = t94;
    *(uint8_t*)0x7fff001fee31 = t95;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822cfc25: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x8a;
    *(uint8_t*)0x7fff001fedce = 0x38;
    *(uint8_t*)0x7fff001fedcd = 0x2c;
    *(uint8_t*)0x7fff001fedcc = 0x85;
    *(uint8_t*)0x7fff001fedcb = 0xf8;
    *(uint8_t*)0x7fff001fedca = 0x8c;
    *(uint8_t*)0x7fff001fedc9 = 0x60;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x1822cfc2e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t110;
    *(uint8_t*)0x7fff001fee16 = t111;
    *(uint8_t*)0x7fff001fee15 = t112;
    *(uint8_t*)0x7fff001fee14 = t113;
    *(uint8_t*)0x7fff001fee13 = t114;
    *(uint8_t*)0x7fff001fee12 = t115;
    *(uint8_t*)0x7fff001fee11 = t116;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x1822cfc44: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdc76a742f44a2acb;

    // 0x1822cfc57: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdc76a742f44a2acc;

    // 0x1822cfc5d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2851;

    // 0x1822cfc6d: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t117;
    *(uint8_t*)0x7fff001fed56 = t118;
    *(uint8_t*)0x7fff001fed55 = t119;
    *(uint8_t*)0x7fff001fed54 = t120;
    *(uint8_t*)0x7fff001fed53 = t121;
    *(uint8_t*)0x7fff001fed52 = t122;
    *(uint8_t*)0x7fff001fed51 = t123;
    *(uint64_t*)0x7fff001fed50 = v2864;

    // 0x1822cfc88: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2d9f9adab17062a4;

    // 0x1822cfcbd: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v2948;

    // 0x1822cfcc8: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t124;
    *(uint8_t*)0x7fff001fecf6 = t125;
    *(uint8_t*)0x7fff001fecf5 = t126;
    *(uint8_t*)0x7fff001fecf4 = t127;
    *(uint8_t*)0x7fff001fecf3 = t128;
    *(uint8_t*)0x7fff001fecf2 = t129;
    *(uint8_t*)0x7fff001fecf1 = t130;
    *(uint64_t*)0x7fff001fecf0 = v2961;

    // 0x1822cfcd3: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t131;
    *(uint8_t*)0x7fff001fed46 = t132;
    *(uint8_t*)0x7fff001fed45 = t133;
    *(uint8_t*)0x7fff001fed44 = t134;
    *(uint8_t*)0x7fff001fed43 = t135;
    *(uint8_t*)0x7fff001fed42 = t136;
    *(uint8_t*)0x7fff001fed41 = t137;
    *(uint64_t*)0x7fff001fed40 = v2974;

    // 0x1822cfcde: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t138;
    *(uint8_t*)0x7fff001fee2e = t139;
    *(uint8_t*)0x7fff001fee2d = t140;
    *(uint8_t*)0x7fff001fee2c = t141;
    *(uint8_t*)0x7fff001fee2b = t142;
    *(uint8_t*)0x7fff001fee2a = t143;
    *(uint8_t*)0x7fff001fee29 = t144;
    *(uint64_t*)0x7fff001fee28 = v2987;

    // 0x1822cfce6: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t145;
    *(uint8_t*)0x7fff001fed16 = t146;
    *(uint8_t*)0x7fff001fed15 = t147;
    *(uint8_t*)0x7fff001fed14 = t148;
    *(uint8_t*)0x7fff001fed13 = t149;
    *(uint8_t*)0x7fff001fed12 = t150;
    *(uint8_t*)0x7fff001fed11 = t151;
    *(uint64_t*)0x7fff001fed10 = v3000;

    // 0x1822cfcf4: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t152;
    *(uint8_t*)0x7fff001fed4e = t153;
    *(uint8_t*)0x7fff001fed4d = t154;
    *(uint8_t*)0x7fff001fed4c = t155;
    *(uint8_t*)0x7fff001fed4b = t156;
    *(uint8_t*)0x7fff001fed4a = t157;
    *(uint8_t*)0x7fff001fed49 = t158;
    *(uint64_t*)0x7fff001fed48 = v3013;

    // 0x1822cfd02: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t159;
    *(uint8_t*)0x7fff001fed0e = t160;
    *(uint8_t*)0x7fff001fed0d = t161;
    *(uint8_t*)0x7fff001fed0c = t162;
    *(uint8_t*)0x7fff001fed0b = t163;
    *(uint8_t*)0x7fff001fed0a = t164;
    *(uint8_t*)0x7fff001fed09 = t165;
    *(uint64_t*)0x7fff001fed08 = v3026;

    // 0x1822cfd10: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t166;
    *(uint8_t*)0x7fff001fecfe = t167;
    *(uint8_t*)0x7fff001fecfd = t168;
    *(uint8_t*)0x7fff001fecfc = t169;
    *(uint8_t*)0x7fff001fecfb = t170;
    *(uint8_t*)0x7fff001fecfa = t171;
    *(uint8_t*)0x7fff001fecf9 = t172;
    *(uint64_t*)0x7fff001fecf8 = v3039;

    // 0x1822cfd1e: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v3052;

    // 0x1822cfd29: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t173;
    *(uint8_t*)0x7fff001fed06 = t174;
    *(uint8_t*)0x7fff001fed05 = t175;
    *(uint8_t*)0x7fff001fed04 = t176;
    *(uint8_t*)0x7fff001fed03 = t177;
    *(uint8_t*)0x7fff001fed02 = t178;
    *(uint8_t*)0x7fff001fed01 = t179;
    *(uint64_t*)0x7fff001fed00 = v3065;

    // 0x1822cfd37: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3078;

    // 0x1822cfd42: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2893;

    // 0x1822cfd74: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3137;

    // 0x1822cfd7f: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x5c;
    *(uint8_t*)0x7fff001fed1e = 0xe4;
    *(uint8_t*)0x7fff001fed1d = 0xb0;
    *(uint8_t*)0x7fff001fed1c = 0x73;
    *(uint8_t*)0x7fff001fed1b = 0x3b;
    *(uint8_t*)0x7fff001fed1a = 0x70;
    *(uint8_t*)0x7fff001fed19 = 0x1f;
    *(uint64_t*)0x7fff001fed18 = v3152;

    // 0x1822cfd89: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x46;
    *(uint8_t*)0x7fff001fed2e = 0x7c;
    *(uint8_t*)0x7fff001fed2d = 0xe4;
    *(uint8_t*)0x7fff001fed2c = 0x5f;
    *(uint8_t*)0x7fff001fed2b = 0x1b;
    *(uint8_t*)0x7fff001fed2a = 0x9a;
    *(uint8_t*)0x7fff001fed29 = 0xa7;
    *(uint64_t*)0x7fff001fed28 = v3167;

    // 0x1822cfd9d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xff;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x32;
    *(uint8_t*)0x7fff001fed22 = 0x4c;
    *(uint8_t*)0x7fff001fed21 = 0xc1;
    *(uint64_t*)0x7fff001fed20 = v3188;

    // 0x1822cfda7: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t180;
    *(uint8_t*)0x7fff001fed36 = t181;
    *(uint8_t*)0x7fff001fed35 = t182;
    *(uint8_t*)0x7fff001fed34 = t183;
    *(uint8_t*)0x7fff001fed33 = t184;
    *(uint8_t*)0x7fff001fed32 = t185;
    *(uint8_t*)0x7fff001fed31 = t186;
    *(uint64_t*)0x7fff001fed30 = v3207;

    // 0x1822cfdb5: cmp r11, r10
    *(bytes<0>*)<sym> = v3121;

    // 0x1822cfde2: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1822cfdfa: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822cfe76: mov qword ptr [r10 + r9], rbx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3a;
    *(uint64_t*)0x18 = v3487;

    // 0x1822cfe9a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x7f;
    *(uint8_t*)0x7fff001fed66 = 0x7b;
    *(uint8_t*)0x7fff001fed65 = 0x2;
    *(uint8_t*)0x7fff001fed64 = 0x8a;
    *(uint8_t*)0x7fff001fed63 = 0xa6;
    *(uint8_t*)0x7fff001fed62 = 0xa;
    *(uint8_t*)0x7fff001fed61 = 0xb;
    *(uint64_t*)0x7fff001fed60 = v3514;

    // 0x1822cfed1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x7f;
    *(uint8_t*)0x7fff001fed5e = 0x1b;
    *(uint8_t*)0x7fff001fed5d = 0xb3;
    *(uint8_t*)0x7fff001fed5c = 0xb1;
    *(uint8_t*)0x7fff001fed5b = 0x69;
    *(uint8_t*)0x7fff001fed5a = 0xd2;
    *(uint8_t*)0x7fff001fed59 = 0x46;
    *(uint64_t*)0x7fff001fed58 = v3585;

    // 0x1822cfedb: mov qword ptr [r9 + r11], r10
    *(uint8_t*)0x7 = 0xdd;
    *(uint8_t*)0x6 = 0xa4;
    *(uint8_t*)0x5 = 0x64;
    *(uint8_t*)0x4 = 0xbb;
    *(uint8_t*)0x3 = 0xc1;
    *(uint8_t*)0x2 = 0xa6;
    *(uint8_t*)0x1 = 0x42;
    *(uint64_t*)0x0 = v3604;

    // 0x1822cff43: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xa3;
    *(uint8_t*)0x7fff001fed6e = 0x1b;
    *(uint8_t*)0x7fff001fed6d = 0x4f;
    *(uint8_t*)0x7fff001fed6c = 0x8d;
    *(uint8_t*)0x7fff001fed6b = 0x92;
    *(uint8_t*)0x7fff001fed6a = 0x43;
    *(uint8_t*)0x7fff001fed69 = 0x1e;
    *(uint64_t*)0x7fff001fed68 = v3731;

    // 0x1822cff5b: mov qword ptr [rcx + r9], rsi
    *(uint8_t*)0x1821d3a27 = 0x0;
    *(uint8_t*)0x1821d3a26 = 0x0;
    *(uint8_t*)0x1821d3a25 = 0x0;
    *(uint8_t*)0x1821d3a24 = 0x0;
    *(uint8_t*)0x1821d3a23 = 0xcd;
    *(uint8_t*)0x1821d3a22 = 0xb3;
    *(uint8_t*)0x1821d3a21 = 0x3e;
    *(uint64_t*)0x1821d3a20 = v3754;

    // 0x1822cffbd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbfd5fe2905f2ce8c;

    // 0x1822cffc3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3871;

    // 0x1822cffea: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xbd;
    *(uint64_t*)0x7fff001fed78 = v3091;

    // 0x1822d0015: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0xc0;
    *(uint8_t*)0x7fff001fed76 = 0x77;
    *(uint8_t*)0x7fff001fed75 = 0xd1;
    *(uint8_t*)0x7fff001fed74 = 0x9c;
    *(uint8_t*)0x7fff001fed73 = 0x39;
    *(uint8_t*)0x7fff001fed72 = 0x4f;
    *(uint8_t*)0x7fff001fed71 = 0xfd;
    *(uint64_t*)0x7fff001fed70 = v3969;

    // 0x1822d0078: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0xb7;
    *(uint8_t*)0x7fff001fedf6 = 0x1;
    *(uint8_t*)0x7fff001fedf5 = 0xe2;
    *(uint8_t*)0x7fff001fedf4 = 0x16;
    *(uint8_t*)0x7fff001fedf3 = 0xd1;
    *(uint8_t*)0x7fff001fedf2 = 0x56;
    *(uint8_t*)0x7fff001fedf1 = 0xac;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x1822d01c9: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4480;

    // 0x1822d0203: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x1821d3a2f = 0x0;
    *(uint8_t*)0x1821d3a2e = 0x0;
    *(uint8_t*)0x1821d3a2d = 0x0;
    *(uint8_t*)0x1821d3a2c = 0x0;
    *(uint8_t*)0x1821d3a2b = 0xe5;
    *(uint8_t*)0x1821d3a2a = 0x9a;
    *(uint8_t*)0x1821d3a29 = 0xa4;
    *(uint64_t*)0x1821d3a28 = v4059;

    // 0x1822d021d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x52bb5c6ccebdac8;

    // 0x1822d0228: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xdd;
    *(uint8_t*)0x7fff001fed8e = 0xa4;
    *(uint8_t*)0x7fff001fed8d = 0x64;
    *(uint8_t*)0x7fff001fed8c = 0xbb;
    *(uint8_t*)0x7fff001fed8b = 0xc1;
    *(uint8_t*)0x7fff001fed8a = 0xa6;
    *(uint8_t*)0x7fff001fed89 = 0x42;
    *(uint64_t*)0x7fff001fed88 = v4599;

    // 0x1822d0271: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4662;

    // 0x1822d0323: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4755;

    // 0x1822d035b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4a9f1c8462f385ea;

    // 0x1822d0390: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4997;

    // 0x1822d03a1: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x30;
    *(uint8_t*)0x7fff001fed96 = 0x34;
    *(uint8_t*)0x7fff001fed95 = 0xc6;
    *(uint8_t*)0x7fff001fed94 = 0x34;
    *(uint8_t*)0x7fff001fed93 = 0x58;
    *(uint8_t*)0x7fff001fed92 = 0xa2;
    *(uint8_t*)0x7fff001fed91 = 0x62;
    *(uint64_t*)0x7fff001fed90 = v5026;

    // 0x1822d048e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5296;

    // 0x1822d04e2: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5396;

    // 0x1822d0516: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5458;

    // 0x1822d0606: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5744;

    // 0x1822d0655: cmp r12, rax
    *(bytes<0>*)<sym> = 0x9cffb1b7f5a0b010;

    // 0x1822d0693: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x97;
    *(uint8_t*)0x7fff001fee1e = 0x48;
    *(uint8_t*)0x7fff001fee1d = 0x31;
    *(uint8_t*)0x7fff001fee1c = 0xb6;
    *(uint8_t*)0x7fff001fee1b = 0x30;
    *(uint8_t*)0x7fff001fee1a = 0x47;
    *(uint8_t*)0x7fff001fee19 = 0x75;
    *(uint64_t*)0x7fff001fee18 = v5918;

    // 0x1822d06d4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x77;
    *(uint8_t*)0x7fff001fee26 = 0xdb;
    *(uint8_t*)0x7fff001fee25 = 0xf4;
    *(uint8_t*)0x7fff001fee24 = 0x7d;
    *(uint8_t*)0x7fff001fee23 = 0xa4;
    *(uint8_t*)0x7fff001fee22 = 0x7b;
    *(uint8_t*)0x7fff001fee21 = 0x86;
    *(uint64_t*)0x7fff001fee20 = v6012;

    // 0x1822d071f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6101;

    // 0x1822d074f: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xd8;
    *(uint8_t*)0x7fff001fedfe = 0x56;
    *(uint8_t*)0x7fff001fedfd = 0xda;
    *(uint8_t*)0x7fff001fedfc = 0x77;
    *(uint8_t*)0x7fff001fedfb = 0x3;
    *(uint8_t*)0x7fff001fedfa = 0xc6;
    *(uint8_t*)0x7fff001fedf9 = 0x47;
    *(uint64_t*)0x7fff001fedf8 = v6163;

    // 0x1822d0756: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6176;

    // 0x1822d0782: mov qword ptr [r8], r11
    *(uint8_t*)0x7fff001fee47 = 0x77;
    *(uint8_t*)0x7fff001fee46 = 0xdb;
    *(uint8_t*)0x7fff001fee45 = 0xf4;
    *(uint8_t*)0x7fff001fee44 = 0x7d;
    *(uint8_t*)0x7fff001fee43 = 0xa4;
    *(uint8_t*)0x7fff001fee42 = 0x7b;
    *(uint8_t*)0x7fff001fee41 = 0x86;
    *(uint64_t*)0x7fff001fee40 = v6020;

    // 0x1822d0785: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t187;
    *(uint8_t*)0x7fff001fee4e = t188;
    *(uint8_t*)0x7fff001fee4d = t189;
    *(uint8_t*)0x7fff001fee4c = t190;
    *(uint8_t*)0x7fff001fee4b = t191;
    *(uint8_t*)0x7fff001fee4a = t192;
    *(uint8_t*)0x7fff001fee49 = t193;
    *(uint64_t*)0x7fff001fee48 = v6225;

    // 0x1822d07aa: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xe7;
    *(uint8_t*)0x7fff001fee0e = 0x11;
    *(uint8_t*)0x7fff001fee0d = 0xb6;
    *(uint8_t*)0x7fff001fee0c = 0xa6;
    *(uint8_t*)0x7fff001fee0b = 0xd4;
    *(uint8_t*)0x7fff001fee0a = 0xe;
    *(uint8_t*)0x7fff001fee09 = 0x78;
    *(uint64_t*)0x7fff001fee08 = v6273;

    // 0x1822d07c9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6308;

    // 0x1822d0855: mov qword ptr [r8 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6472;

    // 0x1822d08bc: mov qword ptr [r8 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t194;
    *(uint8_t*)0x7fff001fee96 = t195;
    *(uint8_t*)0x7fff001fee95 = t196;
    *(uint8_t*)0x7fff001fee94 = t197;
    *(uint8_t*)0x7fff001fee93 = t198;
    *(uint8_t*)0x7fff001fee92 = t199;
    *(uint8_t*)0x7fff001fee91 = t200;
    *(uint64_t*)0x7fff001fee90 = v6588;

    // 0x1822d0917: mov qword ptr [r8 + 0x68], r10
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6717;

    // 0x1822d0996: mov qword ptr [r8 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0xcd;
    *(uint8_t*)0x7fff001fefa2 = 0xb3;
    *(uint8_t*)0x7fff001fefa1 = 0x3e;
    *(uint64_t*)0x7fff001fefa0 = v6876;

    // 0x1822d09f8: mov qword ptr [r8 + 0x168], r10
    *(uint8_t*)0x7fff001fefaf = 0xdd;
    *(uint8_t*)0x7fff001fefae = 0xa4;
    *(uint8_t*)0x7fff001fefad = 0x64;
    *(uint8_t*)0x7fff001fefac = 0xbb;
    *(uint8_t*)0x7fff001fefab = 0xc1;
    *(uint8_t*)0x7fff001fefaa = 0xa6;
    *(uint8_t*)0x7fff001fefa9 = 0x42;
    *(uint64_t*)0x7fff001fefa8 = v7005;

    // 0x1822d0a6a: mov qword ptr [r8 + 0x188], r9
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xe5;
    *(uint8_t*)0x7fff001fefca = 0x9a;
    *(uint8_t*)0x7fff001fefc9 = 0xa4;
    *(uint64_t*)0x7fff001fefc8 = v7137;

    // 0x1822d0aa4: mov qword ptr [r8 + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = 0xd0;
    *(uint8_t*)0x7fff001fefde = 0x16;
    *(uint8_t*)0x7fff001fefdd = 0x96;
    *(uint8_t*)0x7fff001fefdc = 0x7;
    *(uint8_t*)0x7fff001fefdb = 0x18;
    *(uint8_t*)0x7fff001fefda = 0xfc;
    *(uint8_t*)0x7fff001fefd9 = 0xb4;
    *(uint64_t*)0x7fff001fefd8 = v7200;

    // 0x1822232c8: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x32;
    *(uint64_t*)0x7fff001fee38 = 0x1822232cd;

    // 0x1822232d5: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x32;
    *(uint64_t*)0x7fff001feff8 = 0x1822232da;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t201;
    *(uint8_t*)0x7fff001feff6 = t202;
    *(uint8_t*)0x7fff001feff5 = t203;
    *(uint8_t*)0x7fff001feff4 = t204;
    *(uint8_t*)0x7fff001feff3 = t205;
    *(uint8_t*)0x7fff001feff2 = t206;
    *(uint8_t*)0x7fff001feff1 = t207;
    *(uint64_t*)0x7fff001feff0 = v7393;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t208;
    *(uint8_t*)0x7fff001fefee = t209;
    *(uint8_t*)0x7fff001fefed = t210;
    *(uint8_t*)0x7fff001fefec = t211;
    *(uint8_t*)0x7fff001fefeb = t212;
    *(uint8_t*)0x7fff001fefea = t213;
    *(uint8_t*)0x7fff001fefe9 = t214;
    *(uint64_t*)0x7fff001fefe8 = v7383;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t215;
    *(uint8_t*)0x7fff001fefe6 = t216;
    *(uint8_t*)0x7fff001fefe5 = t217;
    *(uint8_t*)0x7fff001fefe4 = t218;
    *(uint8_t*)0x7fff001fefe3 = t219;
    *(uint8_t*)0x7fff001fefe2 = t220;
    *(uint8_t*)0x7fff001fefe1 = t221;
    *(uint64_t*)0x7fff001fefe0 = v7349;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7405;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = 0x89004418c1844210;
```
