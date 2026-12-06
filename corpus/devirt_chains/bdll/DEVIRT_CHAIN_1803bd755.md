# Devirtualized pseudocode — chain bdll_1803bd755

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bd755` |
| seed | `0x6617f5bee68a9eed` |
| insns_emulated | `930` |
| expected_insns | `838` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 831 |
| raw mem_writes | 1022 |
| stmts after lifting | 1853 |
| constant-only writes before fold | 1221 |
| constant-only writes after fold  | 1221 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 577 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xe2c1101f907aafe3
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2878 - v2859)
    t2 = (v3200 - v2916)
    t3 = (v2876 - v3002)
    t4 = (v3671 - v3687)
    t5 = (v3702 + v3694)
    t6 = (v3687 + v3002)
    t7 = (v5895 - v5877)
    t8 = (v5897 - v5855)
    t9 = (v5913 + v5905)
   t10 = concat(extract<63:8>(v5905), 0x1)
   t11 = concat(extract<63:8>(v5905), 0x27)
   t12 = (v5954 - v5956)
   t13 = (v6006 + v5887)
   t14 = (v5887 - v5956)
   t15 = (v6133 - v6125)
   t16 = (v6135 + v6107)
   t17 = (v6345 - v2937)
   t18 = (v6347 - v6155)
   t19 = (v6365 + v6363)
   t20 = (v6166 + v6375)
   t21 = (v6511 - v6414)
   t22 = (v6573 - v6414)
   t23 = (v7102 * v7100)
   t24 = (v7108 >> 0x20)
   t25 = (v7117 >> 0x3c)
   t26 = (v7110 >> (zext<64>(extract<7:0>(v7119)) & 0x3f))
   t27 = (v7126 ^ v7104)
   t28 = (v7133 * v7100)
   t29 = (v7140 ^ v7098)
   t30 = (v7151 * v7144)
   t31 = (v7157 ^ v7153)
   t32 = (v7144 * v7174)
   t33 = (v7180 ^ v7176)
   t34 = (v7199 * v7096)
   t35 = extract<127:64>((zext<?>(v7199) * 0x812d2ca3))
   t36 = extract<63:0>(bvudiv(concat(v7202, v7201), 0x0))
   t37 = extract<63:0>(bvurem(concat(v7202, v7201), 0x0))
   t38 = extract<63:56>(v2059)
   t39 = extract<55:48>(v2059)
   t40 = extract<47:40>(v2059)
   t41 = extract<39:32>(v2059)
   t42 = extract<31:24>(v2059)
   t43 = extract<23:16>(v2059)
   t44 = extract<15:8>(v2059)
   t45 = extract<63:56>(v2050)
   t46 = extract<55:48>(v2050)
   t47 = extract<47:40>(v2050)
   t48 = extract<39:32>(v2050)
   t49 = extract<31:24>(v2050)
   t50 = extract<23:16>(v2050)
   t51 = extract<15:8>(v2050)
   t52 = extract<63:56>(v2056)
   t53 = extract<55:48>(v2056)
   t54 = extract<47:40>(v2056)
   t55 = extract<39:32>(v2056)
   t56 = extract<31:24>(v2056)
   t57 = extract<23:16>(v2056)
   t58 = extract<15:8>(v2056)
   t59 = extract<63:56>(v2048)
   t60 = extract<55:48>(v2048)
   t61 = extract<47:40>(v2048)
   t62 = extract<39:32>(v2048)
   t63 = extract<31:24>(v2048)
   t64 = extract<23:16>(v2048)
   t65 = extract<15:8>(v2048)
   t66 = extract<63:56>(v2049)
   t67 = extract<55:48>(v2049)
   t68 = extract<47:40>(v2049)
   t69 = extract<39:32>(v2049)
   t70 = extract<31:24>(v2049)
   t71 = extract<23:16>(v2049)
   t72 = extract<15:8>(v2049)
   t73 = extract<63:56>(v2055)
   t74 = extract<55:48>(v2055)
   t75 = extract<47:40>(v2055)
   t76 = extract<39:32>(v2055)
   t77 = extract<31:24>(v2055)
   t78 = extract<23:16>(v2055)
   t79 = extract<15:8>(v2055)
   t80 = extract<63:56>(v2054)
   t81 = extract<55:48>(v2054)
   t82 = extract<47:40>(v2054)
   t83 = extract<39:32>(v2054)
   t84 = extract<31:24>(v2054)
   t85 = extract<23:16>(v2054)
   t86 = extract<15:8>(v2054)
   t87 = extract<63:56>(v2051)
   t88 = extract<55:48>(v2051)
   t89 = extract<47:40>(v2051)
   t90 = extract<39:32>(v2051)
   t91 = extract<31:24>(v2051)
   t92 = extract<23:16>(v2051)
   t93 = extract<15:8>(v2051)
   t94 = extract<63:56>(v2247)
   t95 = extract<55:48>(v2247)
   t96 = extract<47:40>(v2247)
   t97 = extract<39:32>(v2247)
   t98 = extract<31:24>(v2247)
   t99 = extract<23:16>(v2247)
  t100 = extract<15:8>(v2247)
  t101 = extract<63:56>(v2058)
  t102 = extract<55:48>(v2058)
  t103 = extract<47:40>(v2058)
  t104 = extract<39:32>(v2058)
  t105 = extract<31:24>(v2058)
  t106 = extract<23:16>(v2058)
  t107 = extract<15:8>(v2058)
  t108 = extract<63:56>(v2053)
  t109 = extract<55:48>(v2053)
  t110 = extract<47:40>(v2053)
  t111 = extract<39:32>(v2053)
  t112 = extract<31:24>(v2053)
  t113 = extract<23:16>(v2053)
  t114 = extract<15:8>(v2053)
  t115 = extract<63:56>(v2057)
  t116 = extract<55:48>(v2057)
  t117 = extract<47:40>(v2057)
  t118 = extract<39:32>(v2057)
  t119 = extract<31:24>(v2057)
  t120 = extract<23:16>(v2057)
  t121 = extract<15:8>(v2057)
  t122 = extract<63:56>(v2805)
  t123 = extract<55:48>(v2805)
  t124 = extract<47:40>(v2805)
  t125 = extract<39:32>(v2805)
  t126 = extract<31:24>(v2805)
  t127 = extract<23:16>(v2805)
  t128 = extract<15:8>(v2805)
  t129 = extract<63:56>(v2818)
  t130 = extract<55:48>(v2818)
  t131 = extract<47:40>(v2818)
  t132 = extract<39:32>(v2818)
  t133 = extract<31:24>(v2818)
  t134 = extract<23:16>(v2818)
  t135 = extract<15:8>(v2818)
  t136 = extract<63:56>(v2833)
  t137 = extract<55:48>(v2833)
  t138 = extract<47:40>(v2833)
  t139 = extract<39:32>(v2833)
  t140 = extract<31:24>(v2833)
  t141 = extract<23:16>(v2833)
  t142 = extract<15:8>(v2833)
  t143 = extract<63:56>(v2846)
  t144 = extract<55:48>(v2846)
  t145 = extract<47:40>(v2846)
  t146 = extract<39:32>(v2846)
  t147 = extract<31:24>(v2846)
  t148 = extract<23:16>(v2846)
  t149 = extract<15:8>(v2846)
  t150 = extract<63:56>(v2859)
  t151 = extract<55:48>(v2859)
  t152 = extract<47:40>(v2859)
  t153 = extract<39:32>(v2859)
  t154 = extract<31:24>(v2859)
  t155 = extract<23:16>(v2859)
  t156 = extract<15:8>(v2859)
  t157 = extract<63:56>(v2924)
  t158 = extract<55:48>(v2924)
  t159 = extract<47:40>(v2924)
  t160 = extract<39:32>(v2924)
  t161 = extract<31:24>(v2924)
  t162 = extract<23:16>(v2924)
  t163 = extract<15:8>(v2924)
  t164 = extract<63:56>(v2950)
  t165 = extract<55:48>(v2950)
  t166 = extract<47:40>(v2950)
  t167 = extract<39:32>(v2950)
  t168 = extract<31:24>(v2950)
  t169 = extract<23:16>(v2950)
  t170 = extract<15:8>(v2950)
  t171 = extract<63:56>(v2976)
  t172 = extract<55:48>(v2976)
  t173 = extract<47:40>(v2976)
  t174 = extract<39:32>(v2976)
  t175 = extract<31:24>(v2976)
  t176 = extract<23:16>(v2976)
  t177 = extract<15:8>(v2976)
  t178 = extract<63:56>(v2916)
  t179 = extract<55:48>(v2916)
  t180 = extract<47:40>(v2916)
  t181 = extract<39:32>(v2916)
  t182 = extract<31:24>(v2916)
  t183 = extract<23:16>(v2916)
  t184 = extract<15:8>(v2916)
  t185 = extract<63:56>(v6074)
  t186 = extract<55:48>(v6074)
  t187 = extract<47:40>(v6074)
  t188 = extract<39:32>(v6074)
  t189 = extract<31:24>(v6074)
  t190 = extract<23:16>(v6074)
  t191 = extract<15:8>(v6074)
  t192 = extract<63:56>(v6379)
  t193 = extract<55:48>(v6379)
  t194 = extract<47:40>(v6379)
  t195 = extract<39:32>(v6379)
  t196 = extract<31:24>(v6379)
  t197 = extract<23:16>(v6379)
  t198 = extract<15:8>(v6379)
  t199 = extract<63:56>(v6010)
  t200 = extract<55:48>(v6010)
  t201 = extract<47:40>(v6010)
  t202 = extract<39:32>(v6010)
  t203 = extract<31:24>(v6010)
  t204 = extract<23:16>(v6010)
  t205 = extract<15:8>(v6010)
  t206 = extract<63:56>(v7024)
  t207 = extract<55:48>(v7024)
  t208 = extract<47:40>(v7024)
  t209 = extract<39:32>(v7024)
  t210 = extract<31:24>(v7024)
  t211 = extract<23:16>(v7024)
  t212 = extract<15:8>(v7024)
  t213 = extract<63:56>(v6982)
  t214 = extract<55:48>(v6982)
  t215 = extract<47:40>(v6982)
  t216 = extract<39:32>(v6982)
  t217 = extract<31:24>(v6982)
  t218 = extract<23:16>(v6982)
  t219 = extract<15:8>(v6982)
  t220 = extract<63:56>(v7016)
  t221 = extract<55:48>(v7016)
  t222 = extract<47:40>(v7016)
  t223 = extract<39:32>(v7016)
  t224 = extract<31:24>(v7016)
  t225 = extract<23:16>(v7016)
  t226 = extract<15:8>(v7016)
  t227 = (v7010 & v7159)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801fbaf3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180023276: mov rbp, rsp
    rbp = v2770;

    // 0x180023280: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180023288: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180023294: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1800232a0: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x1800232a5: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1800232b1: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1800232c0: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x1800232c8: mov rdi, r12
    rdi = v2673;

    // 0x1800232cf: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1800232de: mov rsi, rax
    rsi = v2876;

    // 0x1800232e1: sub rsi, r8
    rsi = t1;

    // 0x1800232fa: mov r14, qword ptr [rdi + 0xa0]
    r14 = v2055;

    // 0x180023308: mov rcx, qword ptr [rdi + 0xb8]
    rcx = v2054;

    // 0x180023316: mov rcx, qword ptr [rdi + 0xc0]
    rcx = v2398;

    // 0x180023321: mov rcx, qword ptr [rdi + 0xc8]
    rcx = v2051;

    // 0x18002333a: mov rcx, qword ptr [rdi + 0x138]
    rcx = v2053;

    // 0x180023348: mov r15, qword ptr [rdi + 0x170]
    r15 = v2411;

    // 0x180023353: mov rcx, qword ptr [rdi + 0x178]
    rcx = v2057;

    // 0x18002336e: mov r9, rsi
    r9 = v3004;

    // 0x180023389: or rdi, r9
    rdi = v3019;

    // 0x1800233ac: or r8, rsi
    r8 = v3106;

    // 0x1800233cc: mov rsi, rax
    rsi = v2876;

    // 0x1800233f4: mov rsi, rax
    rsi = v2876;

    // 0x1800233fe: sub rsi, r14
    rsi = t2;

    // 0x180023419: mov r8, rax
    r8 = v2876;

    // 0x180023430: add rdi, rsi
    rdi = v3245;

    // 0x18002347e: mov rbx, r9
    rbx = v3343;

    // 0x1800234b1: add rsi, r8
    rsi = v3287;

    // 0x180023518: sub rdi, r8
    rdi = v3495;

    // 0x180023532: add rsi, r8
    rsi = v3521;

    // 0x180023539: mov r10, r14
    r10 = v3471;

    // 0x180023540: add rsi, r9
    rsi = v3540;

    // 0x180023550: mov r8, r15
    r8 = v2989;

    // 0x18002357e: mov rdi, r9
    rdi = v3594;

    // 0x180023585: add rdi, r8
    rdi = v3615;

    // 0x180023596: mov rdi, r11
    rdi = v2831;

    // 0x18002359c: sub rax, rcx
    rax = t3;

    // 0x18002359f: mov r8, rdx
    r8 = v2918;

    // 0x1800235b3: sub rax, rsi
    rax = t4;

    // 0x1800235c0: add r9, rax
    r9 = t5;

    // 0x1800235c3: mov r14, qword ptr [r8 + rcx]
    r14 = v3192;

    // 0x1800235c7: add rsi, rcx
    rsi = t6;

    // 0x1800235ce: add rsi, r9
    rsi = v3714;

    // 0x180023602: sub rcx, rax
    rcx = v3770;

    // 0x180023620: mov r11, r14
    r11 = v3712;

    // 0x18002362a: mov rcx, r11
    rcx = v3815;

    // 0x180023631: mov r9, r11
    r9 = v3815;

    // 0x18002363b: add r8, rax
    r8 = v3778;

    // 0x18002364f: mov r11, r14
    r11 = v3712;

    // 0x180023659: mov rcx, r11
    rcx = v3874;

    // 0x180023660: mov rdi, r11
    rdi = v3874;

    // 0x18002368b: mov rbx, r14
    rbx = v3712;

    // 0x180023695: mov rcx, rbx
    rcx = v3942;

    // 0x18002369c: mov r9, rbx
    r9 = v3942;

    // 0x1800236ba: mov rbx, r14
    rbx = v3712;

    // 0x1800236bd: mov r15, r14
    r15 = v3712;

    // 0x1800236ce: mov rcx, rbx
    rcx = v4013;

    // 0x1800236d5: mov r14, rbx
    r14 = v4013;

    // 0x180023703: lea r9, [r8 + rbp]
    r9 = v2782;

    // 0x180023727: mov r14, r15
    r14 = v3993;

    // 0x180023731: mov rcx, r14
    rcx = v4127;

    // 0x180023738: mov r15, r14
    r15 = v4127;

    // 0x180023779: mov r14, rcx
    r14 = v4205;

    // 0x18002378d: mov rdi, r10
    rdi = v4199;

    // 0x180023790: xor rdi, rsi
    rdi = v4225;

    // 0x180023797: mov rcx, rdi
    rcx = v4236;

    // 0x18002379e: mov r9, rdi
    r9 = v4236;

    // 0x1800237b5: mov rbx, r10
    rbx = v4199;

    // 0x1800237b8: xor rbx, rdi
    rbx = v4272;

    // 0x1800237bf: mov rcx, rbx
    rcx = v4283;

    // 0x1800237c6: mov r8, rbx
    r8 = v4283;

    // 0x1800237df: mov rsi, r12
    rsi = v2874;

    // 0x1800237fc: sub rsi, rax
    rsi = v4366;

    // 0x180023823: mov rbx, r10
    rbx = v4199;

    // 0x180023826: xor rbx, r9
    rbx = v4406;

    // 0x18002382d: mov rcx, rbx
    rcx = v4417;

    // 0x180023834: mov r14, rbx
    r14 = v4417;

    // 0x180023866: mov rbx, r10
    rbx = v4199;

    // 0x180023869: xor rbx, r9
    rbx = v4490;

    // 0x180023870: mov rcx, rbx
    rcx = v4501;

    // 0x180023877: mov r14, rbx
    r14 = v4501;

    // 0x1800238a9: mov rbx, r10
    rbx = v4199;

    // 0x1800238ac: xor rbx, r9
    rbx = v4567;

    // 0x1800238b3: mov rcx, rbx
    rcx = v4578;

    // 0x1800238ba: mov r14, rbx
    r14 = v4578;

    // 0x1800238df: add rsi, rax
    rsi = v4327;

    // 0x1800238e2: mov rax, r14
    rax = v4643;

    // 0x1800238e5: sub rax, rsi
    rax = v4669;

    // 0x1800238f9: add r11, rsi
    r11 = v4661;

    // 0x180023906: mov rdi, r10
    rdi = v4199;

    // 0x180023909: xor rdi, rsi
    rdi = v4701;

    // 0x180023910: mov rcx, rdi
    rcx = v4712;

    // 0x180023917: mov rdx, rdi
    rdx = v4712;

    // 0x18002392b: mov rbx, r10
    rbx = v4199;

    // 0x18002392e: xor rbx, r9
    rbx = v4741;

    // 0x180023935: mov rcx, rbx
    rcx = v4752;

    // 0x18002393c: mov rax, rbx
    rax = v4752;

    // 0x18002396e: mov rdi, r10
    rdi = v4199;

    // 0x180023971: xor rdi, rdx
    rdi = v4819;

    // 0x180023978: mov rcx, rdi
    rcx = v4830;

    // 0x18002397f: mov r9, rdi
    r9 = v4830;

    // 0x1800239b0: sub r9, r11
    r9 = v4895;

    // 0x1800239ce: mov rsi, r10
    rsi = v4199;

    // 0x1800239d5: xor rsi, rdx
    rsi = v4931;

    // 0x1800239dc: mov rcx, rsi
    rcx = v4953;

    // 0x1800239e3: mov rdi, rsi
    rdi = v4953;

    // 0x180023a0c: mov r8, rdx
    r8 = v5024;

    // 0x180023a19: xor r10, rsi
    r10 = v5028;

    // 0x180023a20: mov rcx, r10
    rcx = v5037;

    // 0x180023a27: mov rdx, r10
    rdx = v5037;

    // 0x180023a37: mov r14, r8
    r14 = v5068;

    // 0x180023a48: sub rdx, r11
    rdx = v5099;

    // 0x180023a4b: sub rdx, r9
    rdx = v5106;

    // 0x180023a58: mov r13, qword ptr [rbp - 0x18]
    r13 = v2989;

    // 0x180023a5c: mov r10, r13
    r10 = v5124;

    // 0x180023a5f: xor r10, rax
    r10 = v5122;

    // 0x180023a66: mov rcx, r10
    rcx = v5135;

    // 0x180023a6d: mov rsi, r10
    rsi = v5135;

    // 0x180023a95: mov r10, r13
    r10 = v5124;

    // 0x180023a98: mov r15, r13
    r15 = v5124;

    // 0x180023a9b: xor r10, rdx
    r10 = v5185;

    // 0x180023aa2: mov rcx, r10
    rcx = v5198;

    // 0x180023aa9: mov rax, r10
    rax = v5198;

    // 0x180023ad4: mov rsi, r13
    rsi = v5124;

    // 0x180023ad7: xor rsi, rdx
    rsi = v5254;

    // 0x180023ade: mov rcx, rsi
    rcx = v5265;

    // 0x180023ae5: mov rbx, rsi
    rbx = v5265;

    // 0x180023b0a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3471;

    // 0x180023b17: add rdx, r11
    rdx = v4693;

    // 0x180023b24: sub rsi, rdx
    rsi = v5346;

    // 0x180023b42: xor r13, r10
    r13 = v5382;

    // 0x180023b49: mov rcx, r13
    rcx = v5391;

    // 0x180023b50: mov r14, r13
    r14 = v5391;

    // 0x180023b84: mov r10, r15
    r10 = v5189;

    // 0x180023b87: xor r10, r14
    r10 = v5464;

    // 0x180023b8e: mov rcx, r10
    rcx = v5475;

    // 0x180023b95: mov r15, r10
    r15 = v5475;

    // 0x180023ba2: mov rbx, rdi
    rbx = v5462;

    // 0x180023bb5: mov rax, r15
    rax = v5526;

    // 0x180023bb8: sub rax, r11
    rax = v5544;

    // 0x180023bbb: sub rax, r9
    rax = v5546;

    // 0x180023bbe: sub rax, r8
    rax = v5554;

    // 0x180023bc1: sub rax, rsi
    rax = v5562;

    // 0x180023bd1: add rdx, qword ptr [rbp - 0x60]
    rdx = v2792;

    // 0x180023bd5: add rdx, rsi
    rdx = v5588;

    // 0x180023be9: mov r11, rbx
    r11 = v5508;

    // 0x180023bec: add rax, rdi
    rax = v5606;

    // 0x180023bef: mov r10, rax
    r10 = v5620;

    // 0x180023bf6: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2924;

    // 0x180023bfd: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4186;

    // 0x180023c01: sub rsi, rdi
    rsi = v5641;

    // 0x180023c04: mov rdx, rsi
    rdx = v5645;

    // 0x180023c0c: add rdi, rdx
    rdi = v5655;

    // 0x180023c0f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2818;

    // 0x180023c16: sub rcx, rdi
    rcx = v5667;

    // 0x180023c19: mov r8, qword ptr [rbp - 0x38]
    r8 = v4614;

    // 0x180023c1d: mov rax, r8
    rax = v5677;

    // 0x180023c24: add rdx, rax
    rdx = v5681;

    // 0x180023c27: sub rsi, rdx
    rsi = v5645;

    // 0x180023c2f: sub rcx, rax
    rcx = v5669;

    // 0x180023c32: sub rcx, rsi
    rcx = v5705;

    // 0x180023c35: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2963;

    // 0x180023c39: sub rdx, rdi
    rdx = v5721;

    // 0x180023c3c: sub rdx, rsi
    rdx = v5723;

    // 0x180023c3f: sub rdx, rax
    rdx = v5731;

    // 0x180023c42: add rax, rdi
    rax = v5659;

    // 0x180023c45: add rax, rsi
    rax = v5701;

    // 0x180023c48: mov rsi, rcx
    rsi = v5713;

    // 0x180023c4b: mov r15, qword ptr [rbp - 0x30]
    r15 = v5068;

    // 0x180023c53: sub rdx, rsi
    rdx = v5739;

    // 0x180023c56: sub rcx, rsi
    rcx = v5713;

    // 0x180023c59: add rax, rsi
    rax = v5767;

    // 0x180023c5c: mov r14, qword ptr [rbp - 0x20]
    r14 = v5356;

    // 0x180023c64: sub rcx, rdx
    rcx = v5779;

    // 0x180023c67: add rax, rdx
    rax = v5797;

    // 0x180023c6e: add rax, rcx
    rax = v5817;

    // 0x180023c71: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2673;

    // 0x180023c89: mov r9, r12
    r9 = v2874;

    // 0x180023c9a: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2937;

    // 0x180023ca4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2859;

    // 0x180023cab: sub rcx, rbx
    rcx = t7;

    // 0x180023cae: sub rcx, rdx
    rcx = t8;

    // 0x180023cbb: add r13, rcx
    r13 = t9;

    // 0x180023cbe: mov cl, byte ptr [rbp - 3]
    rcx = t10;

    // 0x180023cc4: or cl, dl
    rcx = t11;

    // 0x180023cce: mov rdx, r8
    rdx = v5677;

    // 0x180023cd3: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2833;

    // 0x180023cda: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2976;

    // 0x180023ce1: sub rcx, r8
    rcx = t12;

    // 0x180023ce4: mov r10, r15
    r10 = v5765;

    // 0x180023cf9: or rsi, r11
    rsi = v5981;

    // 0x180023cfc: imul r13, rsi
    r13 = v5915;

    // 0x180023d00: add r13, rax
    r13 = t13;

    // 0x180023d03: sub rax, r8
    rax = t14;

    // 0x180023d06: add r8, rdi
    r8 = v5956;

    // 0x180023d09: sub rax, rdi
    rax = v6018;

    // 0x180023d0c: sub rcx, rdi
    rcx = v5958;

    // 0x180023d13: add r8, rax
    r8 = v6026;

    // 0x180023d16: sub rcx, rax
    rcx = v6042;

    // 0x180023d1d: add rcx, r8
    rcx = v6054;

    // 0x180023d20: mov r15, qword ptr [rbp - 0x28]
    r15 = v2673;

    // 0x180023d28: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3323;

    // 0x180023d2f: mov r11, qword ptr [rbp - 0x78]
    r11 = v4199;

    // 0x180023d43: mov rax, r11
    rax = v6109;

    // 0x180023d46: mov r12, qword ptr [rbp - 0x40]
    r12 = v4348;

    // 0x180023d4e: add r8, rax
    r8 = v6095;

    // 0x180023d51: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2846;

    // 0x180023d58: sub rcx, r8
    rcx = t15;

    // 0x180023d5b: mov r14, r8
    r14 = v6125;

    // 0x180023d5e: add rcx, rdi
    rcx = t16;

    // 0x180023d82: mov rbx, rdx
    rbx = v5945;

    // 0x180023d89: sub r11, rax
    r11 = v6109;

    // 0x180023d8c: sub r11, rbx
    r11 = v6188;

    // 0x180023d8f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4905;

    // 0x180023d97: sub r9, rbx
    r9 = v6174;

    // 0x180023d9a: add rbx, r11
    rbx = v6206;

    // 0x180023d9d: sub r9, r11
    r9 = v6210;

    // 0x180023da0: sub rcx, rbx
    rcx = v6145;

    // 0x180023da3: mov r11, rcx
    r11 = v6234;

    // 0x180023daa: sub r9, r11
    r9 = v6226;

    // 0x180023dba: add rax, qword ptr [rbp - 0xb0]
    rax = v3343;

    // 0x180023dc1: add rax, rbx
    rax = v6266;

    // 0x180023dc4: sub rcx, r11
    rcx = v6234;

    // 0x180023dc7: add rax, r11
    rax = v6274;

    // 0x180023dca: mov r10, qword ptr [rbp - 0x20]
    r10 = v5356;

    // 0x180023dd2: sub rcx, r14
    rcx = v6282;

    // 0x180023dd5: add rax, r14
    rax = v6290;

    // 0x180023dd8: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5618;

    // 0x180023de0: add rax, rcx
    rax = v6312;

    // 0x180023dea: mov rax, qword ptr [rbp - 0xd8]
    rax = v2916;

    // 0x180023df1: sub rax, qword ptr [rbp - 0x50]
    rax = t17;

    // 0x180023df5: sub rax, r8
    rax = t18;

    // 0x180023df8: mov rcx, rax
    rcx = v6355;

    // 0x180023e05: add rax, rcx
    rax = t19;

    // 0x180023e08: imul rax, rsi
    rax = v6367;

    // 0x180023e0c: add rdi, rax
    rdi = t20;

    // 0x180023e16: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2963;

    // 0x180023e1a: mov rax, qword ptr [rbp - 0x98]
    rax = v3712;

    // 0x180023e28: add rcx, rax
    rcx = v6400;

    // 0x180023e39: mov rdi, rdx
    rdi = v6204;

    // 0x180023e3c: mov r15, rdx
    r15 = v6204;

    // 0x180023e3f: or rdi, r10
    rdi = v6298;

    // 0x180023e42: or rdi, r12
    rdi = v6119;

    // 0x180023e4f: mov r10, qword ptr [rbp - 0x90]
    r10 = v4205;

    // 0x180023e64: add rax, rsi
    rax = v6457;

    // 0x180023e6b: mov rdx, rbx
    rdx = v6320;

    // 0x180023e6e: or rdi, rbx
    rdi = v6320;

    // 0x180023e71: mov r11, qword ptr [rbp - 0x38]
    r11 = v4614;

    // 0x180023e75: or rdi, r11
    rdi = v6480;

    // 0x180023e78: sub rsi, rax
    rsi = v6453;

    // 0x180023e85: add r8, rsi
    r8 = v6497;

    // 0x180023e8c: mov r12, qword ptr [rbp - 0x100]
    r12 = v2950;

    // 0x180023e93: sub r12, rcx
    r12 = t21;

    // 0x180023e9d: sub r9, r11
    r9 = v6525;

    // 0x180023eb5: sub r12, r9
    r12 = v6513;

    // 0x180023eb8: add r9, rcx
    r9 = v6414;

    // 0x180023ebb: mov r14, qword ptr [rbp - 0x108]
    r14 = v2805;

    // 0x180023ec2: sub r14, rcx
    r14 = t22;

    // 0x180023ec5: sub r14, r11
    r14 = v6575;

    // 0x180023ec8: sub r14, rbx
    r14 = v6583;

    // 0x180023ecb: mov r11, r12
    r11 = v6557;

    // 0x180023ece: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5068;

    // 0x180023ed6: add r9, r11
    r9 = v6565;

    // 0x180023ed9: sub r14, r11
    r14 = v6591;

    // 0x180023edc: sub r12, r11
    r12 = v6557;

    // 0x180023edf: mov r11, qword ptr [rbp - 0x20]
    r11 = v5356;

    // 0x180023ee7: add r9, r14
    r9 = v6607;

    // 0x180023eea: sub r12, r14
    r12 = v6623;

    // 0x180023eed: mov rbx, rdx
    rbx = v6471;

    // 0x180023ef4: add r12, r9
    r12 = v6637;

    // 0x180023ef7: mov r9, r12
    r9 = v6659;

    // 0x180023efa: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x180023f0e: or rdi, rcx
    rdi = v6601;

    // 0x180023f11: mov r14, rcx
    r14 = v6601;

    // 0x180023f1c: add rdi, qword ptr [rbp - 0xc0]
    rdi = v3615;

    // 0x180023f2b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4643;

    // 0x180023f32: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5526;

    // 0x180023f5b: add rdi, rdx
    rdi = v6757;

    // 0x180023f74: sub rsi, r8
    rsi = v6489;

    // 0x180023f81: add rdi, rsi
    rdi = v6802;

    // 0x180023f88: sub rsi, rdi
    rsi = v6794;

    // 0x180023f95: add r9, rsi
    r9 = v6824;

    // 0x180023f9c: sub rsi, r9
    rsi = v6816;

    // 0x180023fa9: add r10, rsi
    r10 = v6846;

    // 0x180023fb0: sub rsi, r10
    rsi = v6838;

    // 0x180023fbd: add r11, rsi
    r11 = v6868;

    // 0x180023fc4: add rdx, qword ptr [rbp - 0xd0]
    rdx = v2831;

    // 0x180023fcb: add rdx, rax
    rdx = v6882;

    // 0x180023fce: add rdx, r8
    rdx = v6890;

    // 0x180023fd1: add rdx, rdi
    rdx = v6898;

    // 0x180023fd4: add rdx, r9
    rdx = v6906;

    // 0x180023fd7: add rdx, r10
    rdx = v6914;

    // 0x180023fda: add rdx, r11
    rdx = v6922;

    // 0x180023ff5: pop rbp
    rbp = v2057;

    // 0x1803ffc72: mov rsp, r12
    rsp = v6669;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5821;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6074;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6326;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6379;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6667;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6010;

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
    rax = v6706;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6998;

    // 0x18014a178: mov rax, rcx
    rax = v6996;

    // 0x18014a185: mov rsi, rcx
    rsi = v6996;

    // 0x18014a188: imul rsi, r11
    rsi = t23;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7104;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t24;

    // 0x18014a193: mov rcx, rsi
    rcx = v7104;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t25;

    // 0x18014a19a: shr rdx, cl
    rdx = t26;

    // 0x18014a19d: xor rdx, rsi
    rdx = t27;

    // 0x18014a1a0: imul rdx, r11
    rdx = t28;

    // 0x18014a1a4: xor rdx, rax
    rdx = t29;

    // 0x18014a1b1: imul rax, rdx
    rax = t30;

    // 0x18014a1bf: xor rcx, rax
    rcx = t31;

    // 0x18014a1d1: imul rdx, rax
    rdx = t32;

    // 0x18014a1df: xor rsi, rdx
    rsi = t33;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7159;

    // 0x18014a1ea: mov rax, r11
    rax = v7189;

    // 0x18014a1ed: mul r10
    rax = t34;
    rdx = t35;

    // 0x18014a1f0: div r8
    rax = t36;
    rdx = t37;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t38;
    *(uint8_t*)0x7fff001fee4e = t39;
    *(uint8_t*)0x7fff001fee4d = t40;
    *(uint8_t*)0x7fff001fee4c = t41;
    *(uint8_t*)0x7fff001fee4b = t42;
    *(uint8_t*)0x7fff001fee4a = t43;
    *(uint8_t*)0x7fff001fee49 = t44;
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
    *(uint8_t*)0x7fff001fee7f = t45;
    *(uint8_t*)0x7fff001fee7e = t46;
    *(uint8_t*)0x7fff001fee7d = t47;
    *(uint8_t*)0x7fff001fee7c = t48;
    *(uint8_t*)0x7fff001fee7b = t49;
    *(uint8_t*)0x7fff001fee7a = t50;
    *(uint8_t*)0x7fff001fee79 = t51;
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
    *(uint8_t*)0x7fff001fee27 = t52;
    *(uint8_t*)0x7fff001fee26 = t53;
    *(uint8_t*)0x7fff001fee25 = t54;
    *(uint8_t*)0x7fff001fee24 = t55;
    *(uint8_t*)0x7fff001fee23 = t56;
    *(uint8_t*)0x7fff001fee22 = t57;
    *(uint8_t*)0x7fff001fee21 = t58;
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
    *(uint8_t*)0x7fff001feebf = t59;
    *(uint8_t*)0x7fff001feebe = t60;
    *(uint8_t*)0x7fff001feebd = t61;
    *(uint8_t*)0x7fff001feebc = t62;
    *(uint8_t*)0x7fff001feebb = t63;
    *(uint8_t*)0x7fff001feeba = t64;
    *(uint8_t*)0x7fff001feeb9 = t65;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t66;
    *(uint8_t*)0x7fff001feec6 = t67;
    *(uint8_t*)0x7fff001feec5 = t68;
    *(uint8_t*)0x7fff001feec4 = t69;
    *(uint8_t*)0x7fff001feec3 = t70;
    *(uint8_t*)0x7fff001feec2 = t71;
    *(uint8_t*)0x7fff001feec1 = t72;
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
    *(uint8_t*)0x7fff001feee7 = t73;
    *(uint8_t*)0x7fff001feee6 = t74;
    *(uint8_t*)0x7fff001feee5 = t75;
    *(uint8_t*)0x7fff001feee4 = t76;
    *(uint8_t*)0x7fff001feee3 = t77;
    *(uint8_t*)0x7fff001feee2 = t78;
    *(uint8_t*)0x7fff001feee1 = t79;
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
    *(uint8_t*)0x7fff001feeff = t80;
    *(uint8_t*)0x7fff001feefe = t81;
    *(uint8_t*)0x7fff001feefd = t82;
    *(uint8_t*)0x7fff001feefc = t83;
    *(uint8_t*)0x7fff001feefb = t84;
    *(uint8_t*)0x7fff001feefa = t85;
    *(uint8_t*)0x7fff001feef9 = t86;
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
    *(uint8_t*)0x7fff001fef0f = t87;
    *(uint8_t*)0x7fff001fef0e = t88;
    *(uint8_t*)0x7fff001fef0d = t89;
    *(uint8_t*)0x7fff001fef0c = t90;
    *(uint8_t*)0x7fff001fef0b = t91;
    *(uint8_t*)0x7fff001fef0a = t92;
    *(uint8_t*)0x7fff001fef09 = t93;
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
    *(uint8_t*)0x7fff001fef37 = t94;
    *(uint8_t*)0x7fff001fef36 = t95;
    *(uint8_t*)0x7fff001fef35 = t96;
    *(uint8_t*)0x7fff001fef34 = t97;
    *(uint8_t*)0x7fff001fef33 = t98;
    *(uint8_t*)0x7fff001fef32 = t99;
    *(uint8_t*)0x7fff001fef31 = t100;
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
    *(uint8_t*)0x7fff001fef67 = t101;
    *(uint8_t*)0x7fff001fef66 = t102;
    *(uint8_t*)0x7fff001fef65 = t103;
    *(uint8_t*)0x7fff001fef64 = t104;
    *(uint8_t*)0x7fff001fef63 = t105;
    *(uint8_t*)0x7fff001fef62 = t106;
    *(uint8_t*)0x7fff001fef61 = t107;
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
    *(uint8_t*)0x7fff001fef7f = t108;
    *(uint8_t*)0x7fff001fef7e = t109;
    *(uint8_t*)0x7fff001fef7d = t110;
    *(uint8_t*)0x7fff001fef7c = t111;
    *(uint8_t*)0x7fff001fef7b = t112;
    *(uint8_t*)0x7fff001fef7a = t113;
    *(uint8_t*)0x7fff001fef79 = t114;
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
    *(uint8_t*)0x7fff001fefbf = t115;
    *(uint8_t*)0x7fff001fefbe = t116;
    *(uint8_t*)0x7fff001fefbd = t117;
    *(uint8_t*)0x7fff001fefbc = t118;
    *(uint8_t*)0x7fff001fefbb = t119;
    *(uint8_t*)0x7fff001fefba = t120;
    *(uint8_t*)0x7fff001fefb9 = t121;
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

    // 0x1803bd76c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801fbb04: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801fbb15: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180023275: push rbp
    *(uint8_t*)0x7fff001fee37 = t115;
    *(uint8_t*)0x7fff001fee36 = t116;
    *(uint8_t*)0x7fff001fee35 = t117;
    *(uint8_t*)0x7fff001fee34 = t118;
    *(uint8_t*)0x7fff001fee33 = t119;
    *(uint8_t*)0x7fff001fee32 = t120;
    *(uint8_t*)0x7fff001fee31 = t121;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180023284: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xaa;
    *(uint8_t*)0x7fff001fedd6 = 0xb2;
    *(uint8_t*)0x7fff001fedd5 = 0x72;
    *(uint8_t*)0x7fff001fedd4 = 0xf;
    *(uint8_t*)0x7fff001fedd3 = 0x7e;
    *(uint8_t*)0x7fff001fedd2 = 0x3b;
    *(uint8_t*)0x7fff001fedd1 = 0xd3;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x18002328d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t122;
    *(uint8_t*)0x7fff001fed2e = t123;
    *(uint8_t*)0x7fff001fed2d = t124;
    *(uint8_t*)0x7fff001fed2c = t125;
    *(uint8_t*)0x7fff001fed2b = t126;
    *(uint8_t*)0x7fff001fed2a = t127;
    *(uint8_t*)0x7fff001fed29 = t128;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x180023299: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t129;
    *(uint8_t*)0x7fff001fed8e = t130;
    *(uint8_t*)0x7fff001fed8d = t131;
    *(uint8_t*)0x7fff001fed8c = t132;
    *(uint8_t*)0x7fff001fed8b = t133;
    *(uint8_t*)0x7fff001fed8a = t134;
    *(uint8_t*)0x7fff001fed89 = t135;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x1800232aa: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t136;
    *(uint8_t*)0x7fff001fed46 = t137;
    *(uint8_t*)0x7fff001fed45 = t138;
    *(uint8_t*)0x7fff001fed44 = t139;
    *(uint8_t*)0x7fff001fed43 = t140;
    *(uint8_t*)0x7fff001fed42 = t141;
    *(uint8_t*)0x7fff001fed41 = t142;
    *(uint64_t*)0x7fff001fed40 = v2833;

    // 0x1800232b9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t143;
    *(uint8_t*)0x7fff001fed3e = t144;
    *(uint8_t*)0x7fff001fed3d = t145;
    *(uint8_t*)0x7fff001fed3c = t146;
    *(uint8_t*)0x7fff001fed3b = t147;
    *(uint8_t*)0x7fff001fed3a = t148;
    *(uint8_t*)0x7fff001fed39 = t149;
    *(uint64_t*)0x7fff001fed38 = v2846;

    // 0x1800232cb: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x1800232e4: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t150;
    *(uint8_t*)0x7fff001fed56 = t151;
    *(uint8_t*)0x7fff001fed55 = t152;
    *(uint8_t*)0x7fff001fed54 = t153;
    *(uint8_t*)0x7fff001fed53 = t154;
    *(uint8_t*)0x7fff001fed52 = t155;
    *(uint8_t*)0x7fff001fed51 = t156;
    *(uint64_t*)0x7fff001fed50 = v2859;

    // 0x1800232f7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb95139c937ebd2ba;

    // 0x18002330f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t157;
    *(uint8_t*)0x7fff001fed96 = t158;
    *(uint8_t*)0x7fff001fed95 = t159;
    *(uint8_t*)0x7fff001fed94 = t160;
    *(uint8_t*)0x7fff001fed93 = t161;
    *(uint8_t*)0x7fff001fed92 = t162;
    *(uint8_t*)0x7fff001fed91 = t163;
    *(uint64_t*)0x7fff001fed90 = v2924;

    // 0x18002331d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v2937;

    // 0x180023328: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t164;
    *(uint8_t*)0x7fff001fed36 = t165;
    *(uint8_t*)0x7fff001fed35 = t166;
    *(uint8_t*)0x7fff001fed34 = t167;
    *(uint8_t*)0x7fff001fed33 = t168;
    *(uint8_t*)0x7fff001fed32 = t169;
    *(uint8_t*)0x7fff001fed31 = t170;
    *(uint64_t*)0x7fff001fed30 = v2950;

    // 0x180023336: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v2963;

    // 0x180023341: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t171;
    *(uint8_t*)0x7fff001fed4e = t172;
    *(uint8_t*)0x7fff001fed4d = t173;
    *(uint8_t*)0x7fff001fed4c = t174;
    *(uint8_t*)0x7fff001fed4b = t175;
    *(uint8_t*)0x7fff001fed4a = t176;
    *(uint8_t*)0x7fff001fed49 = t177;
    *(uint64_t*)0x7fff001fed48 = v2976;

    // 0x18002334f: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2989;

    // 0x18002337b: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180023390: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800233d6: mov qword ptr [rsi + r8], rdi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x31;
    *(uint8_t*)0x19 = 0xfb;
    *(uint64_t*)0x18 = v3148;

    // 0x1800233f7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t178;
    *(uint8_t*)0x7fff001fed5e = t179;
    *(uint8_t*)0x7fff001fed5d = t180;
    *(uint8_t*)0x7fff001fed5c = t181;
    *(uint8_t*)0x7fff001fed5b = t182;
    *(uint8_t*)0x7fff001fed5a = t183;
    *(uint8_t*)0x7fff001fed59 = t184;
    *(uint64_t*)0x7fff001fed58 = v2916;

    // 0x180023405: mov qword ptr [rsi + r14], rdi
    *(uint8_t*)0x7 = 0x96;
    *(uint8_t*)0x6 = 0x40;
    *(uint8_t*)0x5 = 0x4f;
    *(uint8_t*)0x4 = 0xf5;
    *(uint8_t*)0x3 = 0xd0;
    *(uint8_t*)0x2 = 0xff;
    *(uint8_t*)0x1 = 0x3f;
    *(uint64_t*)0x0 = v3192;

    // 0x18002346a: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0xc4;
    *(uint8_t*)0x7fff001fed7e = 0x56;
    *(uint8_t*)0x7fff001fed7d = 0x10;
    *(uint8_t*)0x7fff001fed7c = 0x7b;
    *(uint8_t*)0x7fff001fed7b = 0x1c;
    *(uint8_t*)0x7fff001fed7a = 0x25;
    *(uint8_t*)0x7fff001fed79 = 0x2b;
    *(uint64_t*)0x7fff001fed78 = v3323;

    // 0x180023481: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x81;
    *(uint8_t*)0x7fff001fed82 = 0x2d;
    *(uint8_t*)0x7fff001fed81 = 0x2c;
    *(uint64_t*)0x7fff001fed80 = v3343;

    // 0x180023496: cmp r12, r9
    *(bytes<0>*)<sym> = 0x86738a1b20237103;

    // 0x180023499: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1800234aa: cmp r12, r9
    *(bytes<0>*)<sym> = 0x86738a1b20237104;

    // 0x1800234df: cmp r12, r9
    *(bytes<0>*)<sym> = 0x3b2f85c543ee00c7;

    // 0x1800234e2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1800234f3: cmp r12, r9
    *(bytes<0>*)<sym> = 0x3b2f85c543ee00c8;

    // 0x180023504: mov qword ptr [r9 + rdi], rbx
    *(uint8_t*)0x180320c5f = 0x0;
    *(uint8_t*)0x180320c5e = 0x0;
    *(uint8_t*)0x180320c5d = 0x0;
    *(uint8_t*)0x180320c5c = 0x0;
    *(uint8_t*)0x180320c5b = 0x81;
    *(uint8_t*)0x180320c5a = 0x2d;
    *(uint8_t*)0x180320c59 = 0x2c;
    *(uint64_t*)0x180320c58 = v3351;

    // 0x18002352b: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v2831;

    // 0x18002353c: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3471;

    // 0x180023563: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x76;
    *(uint8_t*)0x7fff001fed6a = 0x42;
    *(uint8_t*)0x7fff001fed69 = 0x9f;
    *(uint64_t*)0x7fff001fed68 = v3594;

    // 0x180023577: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x89;
    *(uint8_t*)0x7fff001fed72 = 0xbd;
    *(uint8_t*)0x7fff001fed71 = 0x60;
    *(uint64_t*)0x7fff001fed70 = v3615;

    // 0x180023592: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x180320c67 = 0x0;
    *(uint8_t*)0x180320c66 = 0x0;
    *(uint8_t*)0x180320c65 = 0x0;
    *(uint8_t*)0x180320c64 = 0x0;
    *(uint8_t*)0x180320c63 = 0x89;
    *(uint8_t*)0x180320c62 = 0xbd;
    *(uint8_t*)0x180320c61 = 0x60;
    *(uint64_t*)0x180320c60 = v3640;

    // 0x1800236c0: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x96;
    *(uint8_t*)0x7fff001fed9e = 0x40;
    *(uint8_t*)0x7fff001fed9d = 0x4f;
    *(uint8_t*)0x7fff001fed9c = 0xf5;
    *(uint8_t*)0x7fff001fed9b = 0xd0;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0x3f;
    *(uint64_t*)0x7fff001fed98 = v3712;

    // 0x180023756: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb8bca1ca6b2a1ce;

    // 0x180023767: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4186;

    // 0x18002377c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4205;

    // 0x1800237e7: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x26;

    // 0x1800237ee: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4348;

    // 0x180023812: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe27ae748eb8f1aa;

    // 0x180023856: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1f24836b9e15c7f7;

    // 0x180023898: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb212aec224e7d2b6;

    // 0x1800238ca: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4614;

    // 0x1800238d8: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x4a;
    *(uint8_t*)0x7fff001fedae = 0xea;
    *(uint8_t*)0x7fff001fedad = 0x55;
    *(uint8_t*)0x7fff001fedac = 0xc6;
    *(uint8_t*)0x7fff001fedab = 0x47;
    *(uint8_t*)0x7fff001fedaa = 0x8;
    *(uint8_t*)0x7fff001feda9 = 0x48;
    *(uint64_t*)0x7fff001feda8 = v4643;

    // 0x1800239b6: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4905;

    // 0x1800239d1: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4199;

    // 0x180023a06: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x97a7f8f8a5ea6319;

    // 0x180023a3a: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5068;

    // 0x180023b2a: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5356;

    // 0x180023b73: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x170695de5d43b272;

    // 0x180023bb1: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x72;
    *(uint8_t*)0x7fff001fee1e = 0xf9;
    *(uint8_t*)0x7fff001fee1d = 0x9f;
    *(uint8_t*)0x7fff001fee1c = 0xc8;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0xde;
    *(uint64_t*)0x7fff001fee18 = v5526;

    // 0x180023bf2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x4f;
    *(uint8_t*)0x7fff001fee26 = 0x1b;
    *(uint8_t*)0x7fff001fee25 = 0x97;
    *(uint8_t*)0x7fff001fee24 = 0xd5;
    *(uint8_t*)0x7fff001fee23 = 0xa7;
    *(uint8_t*)0x7fff001fee22 = 0x78;
    *(uint8_t*)0x7fff001fee21 = 0x8a;
    *(uint64_t*)0x7fff001fee20 = v5620;

    // 0x180023c75: mov qword ptr [rcx], r10
    *(uint8_t*)0x7fff001fee47 = 0x4f;
    *(uint8_t*)0x7fff001fee46 = 0x1b;
    *(uint8_t*)0x7fff001fee45 = 0x97;
    *(uint8_t*)0x7fff001fee44 = 0xd5;
    *(uint8_t*)0x7fff001fee43 = 0xa7;
    *(uint8_t*)0x7fff001fee42 = 0x78;
    *(uint8_t*)0x7fff001fee41 = 0x8a;
    *(uint64_t*)0x7fff001fee40 = v5628;

    // 0x180023c78: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v5821;

    // 0x180023c8c: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x2c;
    *(uint8_t*)0x7fff001fedc6 = 0xe5;
    *(uint8_t*)0x7fff001fedc5 = 0x62;
    *(uint8_t*)0x7fff001fedc4 = 0xf3;
    *(uint8_t*)0x7fff001fedc3 = 0x47;
    *(uint8_t*)0x7fff001fedc2 = 0x3a;
    *(uint8_t*)0x7fff001fedc1 = 0x7c;
    *(uint64_t*)0x7fff001fedc0 = v2874;

    // 0x180023cf5: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5618;

    // 0x180023d24: mov qword ptr [r15 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t185;
    *(uint8_t*)0x7fff001feebe = t186;
    *(uint8_t*)0x7fff001feebd = t187;
    *(uint8_t*)0x7fff001feebc = t188;
    *(uint8_t*)0x7fff001feebb = t189;
    *(uint8_t*)0x7fff001feeba = t190;
    *(uint8_t*)0x7fff001feeb9 = t191;
    *(uint64_t*)0x7fff001feeb8 = v6074;

    // 0x180023de3: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x81;
    *(uint8_t*)0x7fff001feec2 = 0x2d;
    *(uint8_t*)0x7fff001feec1 = 0x2c;
    *(uint64_t*)0x7fff001feec0 = v6326;

    // 0x180023e0f: mov qword ptr [r15 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t192;
    *(uint8_t*)0x7fff001feee6 = t193;
    *(uint8_t*)0x7fff001feee5 = t194;
    *(uint8_t*)0x7fff001feee4 = t195;
    *(uint8_t*)0x7fff001feee3 = t196;
    *(uint8_t*)0x7fff001feee2 = t197;
    *(uint8_t*)0x7fff001feee1 = t198;
    *(uint64_t*)0x7fff001feee0 = v6379;

    // 0x180023efe: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = 0x96;
    *(uint8_t*)0x7fff001fef0e = 0x40;
    *(uint8_t*)0x7fff001fef0d = 0x4f;
    *(uint8_t*)0x7fff001fef0c = 0xf5;
    *(uint8_t*)0x7fff001fef0b = 0xd0;
    *(uint8_t*)0x7fff001fef0a = 0xff;
    *(uint8_t*)0x7fff001fef09 = 0x3f;
    *(uint64_t*)0x7fff001fef08 = v6667;

    // 0x180023f06: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t199;
    *(uint8_t*)0x7fff001fef36 = t200;
    *(uint8_t*)0x7fff001fef35 = t201;
    *(uint8_t*)0x7fff001fef34 = t202;
    *(uint8_t*)0x7fff001fef33 = t203;
    *(uint8_t*)0x7fff001fef32 = t204;
    *(uint8_t*)0x7fff001fef31 = t205;
    *(uint64_t*)0x7fff001fef30 = v6010;

    // 0x180023f23: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x89;
    *(uint8_t*)0x7fff001fefb2 = 0xbd;
    *(uint8_t*)0x7fff001fefb1 = 0x60;
    *(uint64_t*)0x7fff001fefb0 = v6706;

    // 0x180023f5e: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0xd9;
    *(uint8_t*)0x7fff001fefde = 0x4f;
    *(uint8_t*)0x7fff001fefdd = 0xc9;
    *(uint8_t*)0x7fff001fefdc = 0xef;
    *(uint8_t*)0x7fff001fefdb = 0xc8;
    *(uint8_t*)0x7fff001fefda = 0xee;
    *(uint8_t*)0x7fff001fefd9 = 0xb6;
    *(uint64_t*)0x7fff001fefd8 = v6769;

    // 0x1803ffc75: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xfc;
    *(uint64_t*)0x7fff001fee38 = 0x1803ffc7a;

    // 0x1803ffc82: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xfc;
    *(uint64_t*)0x7fff001feff8 = 0x1803ffc87;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t206;
    *(uint8_t*)0x7fff001feff6 = t207;
    *(uint8_t*)0x7fff001feff5 = t208;
    *(uint8_t*)0x7fff001feff4 = t209;
    *(uint8_t*)0x7fff001feff3 = t210;
    *(uint8_t*)0x7fff001feff2 = t211;
    *(uint8_t*)0x7fff001feff1 = t212;
    *(uint64_t*)0x7fff001feff0 = v7024;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t213;
    *(uint8_t*)0x7fff001fefee = t214;
    *(uint8_t*)0x7fff001fefed = t215;
    *(uint8_t*)0x7fff001fefec = t216;
    *(uint8_t*)0x7fff001fefeb = t217;
    *(uint8_t*)0x7fff001fefea = t218;
    *(uint8_t*)0x7fff001fefe9 = t219;
    *(uint64_t*)0x7fff001fefe8 = v6982;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t220;
    *(uint8_t*)0x7fff001fefe6 = t221;
    *(uint8_t*)0x7fff001fefe5 = t222;
    *(uint8_t*)0x7fff001fefe4 = t223;
    *(uint8_t*)0x7fff001fefe3 = t224;
    *(uint8_t*)0x7fff001fefe2 = t225;
    *(uint8_t*)0x7fff001fefe1 = t226;
    *(uint64_t*)0x7fff001fefe0 = v7016;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7010;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t227;
```
