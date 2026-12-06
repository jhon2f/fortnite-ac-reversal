# Devirtualized pseudocode — chain bdll_1804048f7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804048f7` |
| seed | `0xc4a9cfce8b36808` |
| insns_emulated | `937` |
| expected_insns | `845` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 834 |
| raw mem_writes | 1111 |
| stmts after lifting | 1945 |
| constant-only writes before fold | 1343 |
| constant-only writes after fold  | 1343 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 663 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x51acf58086907324
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2839 - v2833)
    t2 = (v3271 - v2956)
    t3 = (v3925 - v3927)
    t4 = (v3927 - v3923)
    t5 = (v3966 + v3954)
    t6 = (v3981 + v3973)
    t7 = (v3993 + v3954)
    t8 = (v4000 - v4008)
    t9 = (v4020 + v4012)
   t10 = (v4034 + v2782)
   t11 = (v4282 + 0xffffffffffffff80)
   t12 = -(v4034)
   t13 = -(v5923)
   t14 = (v5941 - v5923)
   t15 = (v5943 - v5937)
   t16 = (v6319 + v5965)
   t17 = (v5925 - v5965)
   t18 = -(v6349)
   t19 = (v6405 - v6403)
   t20 = (v6415 + v6403)
   t21 = (v6466 - v6456)
   t22 = (v6597 - v6579)
   t23 = (v6599 - v6593)
   t24 = (v7183 * v7181)
   t25 = (v7189 >> 0x20)
   t26 = (v7198 >> 0x3c)
   t27 = (v7191 >> (zext<64>(extract<7:0>(v7200)) & 0x3f))
   t28 = (v7207 ^ v7185)
   t29 = (v7214 * v7181)
   t30 = (v7221 ^ v7179)
   t31 = (v7232 * v7225)
   t32 = (v7238 ^ v7234)
   t33 = (v7225 * v7255)
   t34 = (v7261 ^ v7257)
   t35 = (v7280 * v7177)
   t36 = extract<127:64>((zext<?>(v7280) * 0xed416c24))
   t37 = extract<63:0>(bvudiv(concat(v7283, v7282), zext<?>(v7069)))
   t38 = extract<63:0>(bvurem(concat(v7283, v7282), zext<?>(v7069)))
   t39 = extract<63:56>(v2059)
   t40 = extract<55:48>(v2059)
   t41 = extract<47:40>(v2059)
   t42 = extract<39:32>(v2059)
   t43 = extract<31:24>(v2059)
   t44 = extract<23:16>(v2059)
   t45 = extract<15:8>(v2059)
   t46 = extract<63:56>(v2050)
   t47 = extract<55:48>(v2050)
   t48 = extract<47:40>(v2050)
   t49 = extract<39:32>(v2050)
   t50 = extract<31:24>(v2050)
   t51 = extract<23:16>(v2050)
   t52 = extract<15:8>(v2050)
   t53 = extract<63:56>(v2056)
   t54 = extract<55:48>(v2056)
   t55 = extract<47:40>(v2056)
   t56 = extract<39:32>(v2056)
   t57 = extract<31:24>(v2056)
   t58 = extract<23:16>(v2056)
   t59 = extract<15:8>(v2056)
   t60 = extract<63:56>(v2048)
   t61 = extract<55:48>(v2048)
   t62 = extract<47:40>(v2048)
   t63 = extract<39:32>(v2048)
   t64 = extract<31:24>(v2048)
   t65 = extract<23:16>(v2048)
   t66 = extract<15:8>(v2048)
   t67 = extract<63:56>(v2049)
   t68 = extract<55:48>(v2049)
   t69 = extract<47:40>(v2049)
   t70 = extract<39:32>(v2049)
   t71 = extract<31:24>(v2049)
   t72 = extract<23:16>(v2049)
   t73 = extract<15:8>(v2049)
   t74 = extract<63:56>(v2055)
   t75 = extract<55:48>(v2055)
   t76 = extract<47:40>(v2055)
   t77 = extract<39:32>(v2055)
   t78 = extract<31:24>(v2055)
   t79 = extract<23:16>(v2055)
   t80 = extract<15:8>(v2055)
   t81 = extract<63:56>(v2054)
   t82 = extract<55:48>(v2054)
   t83 = extract<47:40>(v2054)
   t84 = extract<39:32>(v2054)
   t85 = extract<31:24>(v2054)
   t86 = extract<23:16>(v2054)
   t87 = extract<15:8>(v2054)
   t88 = extract<63:56>(v2051)
   t89 = extract<55:48>(v2051)
   t90 = extract<47:40>(v2051)
   t91 = extract<39:32>(v2051)
   t92 = extract<31:24>(v2051)
   t93 = extract<23:16>(v2051)
   t94 = extract<15:8>(v2051)
   t95 = extract<63:56>(v2247)
   t96 = extract<55:48>(v2247)
   t97 = extract<47:40>(v2247)
   t98 = extract<39:32>(v2247)
   t99 = extract<31:24>(v2247)
  t100 = extract<23:16>(v2247)
  t101 = extract<15:8>(v2247)
  t102 = extract<63:56>(v2058)
  t103 = extract<55:48>(v2058)
  t104 = extract<47:40>(v2058)
  t105 = extract<39:32>(v2058)
  t106 = extract<31:24>(v2058)
  t107 = extract<23:16>(v2058)
  t108 = extract<15:8>(v2058)
  t109 = extract<63:56>(v2053)
  t110 = extract<55:48>(v2053)
  t111 = extract<47:40>(v2053)
  t112 = extract<39:32>(v2053)
  t113 = extract<31:24>(v2053)
  t114 = extract<23:16>(v2053)
  t115 = extract<15:8>(v2053)
  t116 = extract<63:56>(v2057)
  t117 = extract<55:48>(v2057)
  t118 = extract<47:40>(v2057)
  t119 = extract<39:32>(v2057)
  t120 = extract<31:24>(v2057)
  t121 = extract<23:16>(v2057)
  t122 = extract<15:8>(v2057)
  t123 = extract<63:56>(v2805)
  t124 = extract<55:48>(v2805)
  t125 = extract<47:40>(v2805)
  t126 = extract<39:32>(v2805)
  t127 = extract<31:24>(v2805)
  t128 = extract<23:16>(v2805)
  t129 = extract<15:8>(v2805)
  t130 = extract<63:56>(v2820)
  t131 = extract<55:48>(v2820)
  t132 = extract<47:40>(v2820)
  t133 = extract<39:32>(v2820)
  t134 = extract<31:24>(v2820)
  t135 = extract<23:16>(v2820)
  t136 = extract<15:8>(v2820)
  t137 = extract<63:56>(v2943)
  t138 = extract<55:48>(v2943)
  t139 = extract<47:40>(v2943)
  t140 = extract<39:32>(v2943)
  t141 = extract<31:24>(v2943)
  t142 = extract<23:16>(v2943)
  t143 = extract<15:8>(v2943)
  t144 = extract<63:56>(v2958)
  t145 = extract<55:48>(v2958)
  t146 = extract<47:40>(v2958)
  t147 = extract<39:32>(v2958)
  t148 = extract<31:24>(v2958)
  t149 = extract<23:16>(v2958)
  t150 = extract<15:8>(v2958)
  t151 = extract<63:56>(v2971)
  t152 = extract<55:48>(v2971)
  t153 = extract<47:40>(v2971)
  t154 = extract<39:32>(v2971)
  t155 = extract<31:24>(v2971)
  t156 = extract<23:16>(v2971)
  t157 = extract<15:8>(v2971)
  t158 = extract<63:56>(v2997)
  t159 = extract<55:48>(v2997)
  t160 = extract<47:40>(v2997)
  t161 = extract<39:32>(v2997)
  t162 = extract<31:24>(v2997)
  t163 = extract<23:16>(v2997)
  t164 = extract<15:8>(v2997)
  t165 = extract<63:56>(v3023)
  t166 = extract<55:48>(v3023)
  t167 = extract<47:40>(v3023)
  t168 = extract<39:32>(v3023)
  t169 = extract<31:24>(v3023)
  t170 = extract<23:16>(v3023)
  t171 = extract<15:8>(v3023)
  t172 = extract<63:56>(v4284)
  t173 = extract<55:48>(v4284)
  t174 = extract<47:40>(v4284)
  t175 = extract<39:32>(v4284)
  t176 = extract<31:24>(v4284)
  t177 = extract<23:16>(v4284)
  t178 = extract<15:8>(v4284)
  t179 = extract<63:56>(v6369)
  t180 = extract<55:48>(v6369)
  t181 = extract<47:40>(v6369)
  t182 = extract<39:32>(v6369)
  t183 = extract<31:24>(v6369)
  t184 = extract<23:16>(v6369)
  t185 = extract<15:8>(v6369)
  t186 = extract<63:56>(v6419)
  t187 = extract<55:48>(v6419)
  t188 = extract<47:40>(v6419)
  t189 = extract<39:32>(v6419)
  t190 = extract<31:24>(v6419)
  t191 = extract<23:16>(v6419)
  t192 = extract<15:8>(v6419)
  t193 = extract<63:56>(v7105)
  t194 = extract<55:48>(v7105)
  t195 = extract<47:40>(v7105)
  t196 = extract<39:32>(v7105)
  t197 = extract<31:24>(v7105)
  t198 = extract<23:16>(v7105)
  t199 = extract<15:8>(v7105)
  t200 = extract<63:56>(v7063)
  t201 = extract<55:48>(v7063)
  t202 = extract<47:40>(v7063)
  t203 = extract<39:32>(v7063)
  t204 = extract<31:24>(v7063)
  t205 = extract<23:16>(v7063)
  t206 = extract<15:8>(v7063)
  t207 = extract<63:56>(v7097)
  t208 = extract<55:48>(v7097)
  t209 = extract<47:40>(v7097)
  t210 = extract<39:32>(v7097)
  t211 = extract<31:24>(v7097)
  t212 = extract<23:16>(v7097)
  t213 = extract<15:8>(v7097)
  t214 = (v7091 & v7240)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18104a29a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18063be49: mov rbp, rsp
    rbp = v2770;

    // 0x18063be53: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18063be5b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18063be64: mov r13, qword ptr [r12 + 0x50]
    r13 = v2234;

    // 0x18063be69: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18063be75: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x18063be7d: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x18063be89: mov r9, rcx
    r9 = v2837;

    // 0x18063be8c: mov r11, rcx
    r11 = v2837;

    // 0x18063be8f: sub r9, rdx
    r9 = t1;

    // 0x18063bea5: mov rdi, rsi
    rdi = v2868;

    // 0x18063bed6: or rsi, rdi
    rsi = v2870;

    // 0x18063bedd: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18063beec: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x18063bef4: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18063bf00: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18063bf1e: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18063bf2d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18063bf39: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18063bf5e: mov rdx, r10
    rdx = v3036;

    // 0x18063bf70: or rdx, r9
    rdx = v3053;

    // 0x18063bf73: mov r9, r11
    r9 = v2841;

    // 0x18063bfcf: add r14, r15
    r14 = v3178;

    // 0x18063c00d: mov r15, r10
    r15 = v3139;

    // 0x18063c014: add r9, rbx
    r9 = v3247;

    // 0x18063c017: mov rcx, r11
    rcx = v2841;

    // 0x18063c01a: mov rdx, r11
    rdx = v2841;

    // 0x18063c01d: sub rdx, r8
    rdx = t2;

    // 0x18063c035: mov r8, r13
    r8 = v2818;

    // 0x18063c05b: mov r10, qword ptr [rbp - 8]
    r10 = v2889;

    // 0x18063c05f: imul r9, r10
    r9 = v3325;

    // 0x18063c077: add rdx, r9
    rdx = v3352;

    // 0x18063c0d2: add rbx, r9
    rbx = v3435;

    // 0x18063c0f3: mov r14, rax
    r14 = v2835;

    // 0x18063c106: imul r8, r10
    r8 = v3529;

    // 0x18063c13e: sub rdx, r9
    rdx = v3589;

    // 0x18063c151: add r8, r9
    r8 = v3615;

    // 0x18063c158: add r8, rbx
    r8 = v3623;

    // 0x18063c168: mov rax, qword ptr [rbp - 0x50]
    rax = v3010;

    // 0x18063c16c: sub rdx, rax
    rdx = v3645;

    // 0x18063c17c: imul r9, r10
    r9 = v3664;

    // 0x18063c194: sub rdx, rax
    rdx = v3678;

    // 0x18063c1af: add rbx, r9
    rbx = v3672;

    // 0x18063c1b2: lea rdx, [rbx + rax]
    rdx = v3737;

    // 0x18063c1b9: mov r11, rdi
    r11 = v2870;

    // 0x18063c1c0: add rbx, rdx
    rbx = v3745;

    // 0x18063c1de: mov r8, rcx
    r8 = v3269;

    // 0x18063c1fb: imul r9, r10
    r9 = v3822;

    // 0x18063c22d: add rdx, rbx
    rdx = v3877;

    // 0x18063c242: mov rdi, rcx
    rdi = v3269;

    // 0x18063c245: mov rdx, rcx
    rdx = v3269;

    // 0x18063c248: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3023;

    // 0x18063c24c: sub rdx, rcx
    rdx = t3;

    // 0x18063c253: mov rax, qword ptr [rdx + rcx]
    rax = v3261;

    // 0x18063c25e: sub rcx, rdi
    rcx = t4;

    // 0x18063c26b: mov r13, r14
    r13 = v3517;

    // 0x18063c271: add rax, rcx
    rax = t5;

    // 0x18063c27e: add rsi, rax
    rsi = t6;

    // 0x18063c28e: add rax, rcx
    rax = t7;

    // 0x18063c291: imul rsi, r10
    rsi = v3983;

    // 0x18063c295: sub rax, rsi
    rax = t8;

    // 0x18063c2a2: add r14, rax
    r14 = t9;

    // 0x18063c2a9: add r14, rsi
    r14 = v4008;

    // 0x18063c2b6: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3010;

    // 0x18063c2ba: mov rsi, rdi
    rsi = v4044;

    // 0x18063c2bd: xor rsi, rdx
    rsi = v4042;

    // 0x18063c2c4: mov rcx, rsi
    rcx = v4055;

    // 0x18063c2cb: mov rax, rsi
    rax = v4055;

    // 0x18063c2df: mov rbx, rdi
    rbx = v4044;

    // 0x18063c2e2: xor rbx, r9
    rbx = v4084;

    // 0x18063c2e9: mov rcx, rbx
    rcx = v4095;

    // 0x18063c2f0: mov r8, rbx
    r8 = v4095;

    // 0x18063c301: mov rdx, rax
    rdx = v4131;

    // 0x18063c315: mov r9, rdi
    r9 = v4044;

    // 0x18063c318: xor r9, rsi
    r9 = v4148;

    // 0x18063c31f: mov rcx, r9
    rcx = v4159;

    // 0x18063c326: mov rax, r9
    rax = v4159;

    // 0x18063c344: mov r9, rdi
    r9 = v4044;

    // 0x18063c347: xor r9, rsi
    r9 = v4206;

    // 0x18063c34e: mov rcx, r9
    rcx = v4217;

    // 0x18063c355: mov rbx, r9
    rbx = v4217;

    // 0x18063c383: lea rax, [r14 + rbp]
    rax = t10;

    // 0x18063c387: add rax, -0x80
    rax = t11;

    // 0x18063c38f: neg r14
    r14 = t12;

    // 0x18063c3bc: mov rbx, rdi
    rbx = v4044;

    // 0x18063c3bf: xor rbx, r9
    rbx = v4359;

    // 0x18063c3c6: mov rcx, rbx
    rcx = v4370;

    // 0x18063c3cd: mov r15, rbx
    r15 = v4370;

    // 0x18063c3f8: mov rax, rcx
    rax = v4431;

    // 0x18063c409: mov r9, rdi
    r9 = v4044;

    // 0x18063c40c: xor r9, rsi
    r9 = v4451;

    // 0x18063c413: mov rcx, r9
    rcx = v4462;

    // 0x18063c41a: mov r8, r9
    r8 = v4462;

    // 0x18063c431: mov rbx, rdi
    rbx = v4044;

    // 0x18063c434: xor rbx, r9
    rbx = v4498;

    // 0x18063c43b: mov rcx, rbx
    rcx = v4509;

    // 0x18063c442: mov r15, rbx
    r15 = v4509;

    // 0x18063c46f: sub r9, r11
    r9 = v4577;

    // 0x18063c47c: imul r9, rax
    r9 = v4579;

    // 0x18063c4a6: mov r15, rdi
    r15 = v4044;

    // 0x18063c4a9: xor r15, rbx
    r15 = v4640;

    // 0x18063c4b0: mov rcx, r15
    rcx = v4651;

    // 0x18063c4be: mov r12, r15
    r12 = v4651;

    // 0x18063c4fc: mov r15, rdi
    r15 = v4044;

    // 0x18063c4ff: xor r15, rax
    r15 = v4747;

    // 0x18063c506: mov rcx, r15
    rcx = v4758;

    // 0x18063c50d: mov r12, r15
    r12 = v4758;

    // 0x18063c542: mov rsi, rcx
    rsi = v4849;

    // 0x18063c54f: xor rdi, rax
    rdi = v4853;

    // 0x18063c556: mov rcx, rdi
    rcx = v4862;

    // 0x18063c55d: mov rdx, rdi
    rdx = v4862;

    // 0x18063c581: add r9, r11
    r9 = v4600;

    // 0x18063c584: mov rax, rdx
    rax = v4922;

    // 0x18063c59b: add r15, r9
    r15 = v4940;

    // 0x18063c5a8: mov r11, qword ptr [rbp - 0x30]
    r11 = v3036;

    // 0x18063c5ac: mov rsi, r11
    rsi = v4982;

    // 0x18063c5af: xor rsi, rax
    rsi = v4980;

    // 0x18063c5b6: mov rcx, rsi
    rcx = v4993;

    // 0x18063c5bd: mov rdi, rsi
    rdi = v4993;

    // 0x18063c5d4: mov r9, r11
    r9 = v4982;

    // 0x18063c5d7: xor r9, r8
    r9 = v5029;

    // 0x18063c5de: mov rcx, r9
    rcx = v5040;

    // 0x18063c5e5: mov rsi, r9
    rsi = v5040;

    // 0x18063c607: mov r8, r11
    r8 = v4982;

    // 0x18063c60a: xor r8, rax
    r8 = v5091;

    // 0x18063c611: mov rcx, r8
    rcx = v5102;

    // 0x18063c618: mov r9, r8
    r9 = v5102;

    // 0x18063c649: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3255;

    // 0x18063c66c: mov r9, r8
    r9 = v5201;

    // 0x18063c681: mov r8, r11
    r8 = v4982;

    // 0x18063c684: xor r8, rdi
    r8 = v5223;

    // 0x18063c68b: mov rcx, r8
    rcx = v5234;

    // 0x18063c692: mov r10, r8
    r10 = v5234;

    // 0x18063c6ce: mov rdx, r11
    rdx = v4982;

    // 0x18063c6d1: xor rdx, rax
    rdx = v5315;

    // 0x18063c6d8: mov rcx, rdx
    rcx = v5326;

    // 0x18063c6df: mov rbx, rdx
    rbx = v5326;

    // 0x18063c6f3: mov rax, rbx
    rax = v5366;

    // 0x18063c6f9: sub rax, r9
    rax = v5375;

    // 0x18063c6fc: mov r8, r9
    r8 = v5205;

    // 0x18063c71a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3910;

    // 0x18063c71e: mov r11, rsi
    r11 = v5416;

    // 0x18063c721: xor r11, rax
    r11 = v5414;

    // 0x18063c728: mov rcx, r11
    rcx = v5427;

    // 0x18063c72f: mov rdi, r11
    rdi = v5427;

    // 0x18063c743: mov r13, rsi
    r13 = v5416;

    // 0x18063c746: xor r13, r12
    r13 = v5456;

    // 0x18063c74d: mov rcx, r13
    rcx = v5467;

    // 0x18063c754: mov r10, r13
    r10 = v5467;

    // 0x18063c786: mov r11, rsi
    r11 = v5416;

    // 0x18063c789: xor r11, rdi
    r11 = v5534;

    // 0x18063c790: mov rcx, r11
    rcx = v5545;

    // 0x18063c797: mov r12, r11
    r12 = v5545;

    // 0x18063c7bd: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3964;

    // 0x18063c7c3: mov r12, qword ptr [rbp - 0x38]
    r12 = v2870;

    // 0x18063c7ce: add r11, r15
    r11 = v4972;

    // 0x18063c7fd: mov rax, rsi
    rax = v5416;

    // 0x18063c800: xor rax, rdi
    rax = v5671;

    // 0x18063c807: mov rcx, rax
    rcx = v5682;

    // 0x18063c80e: mov r12, rax
    r12 = v5682;

    // 0x18063c832: mov rax, qword ptr [rbp - 0x18]
    rax = v4284;

    // 0x18063c848: xor rsi, rax
    rsi = v5752;

    // 0x18063c84f: mov rcx, rsi
    rcx = v5761;

    // 0x18063c856: mov r14, rsi
    r14 = v5761;

    // 0x18063c874: mov rax, r14
    rax = v5821;

    // 0x18063c87a: sub rax, qword ptr [rbp - 0x28]
    rax = v5830;

    // 0x18063c87e: sub rax, r9
    rax = v5838;

    // 0x18063c881: sub rax, r13
    rax = v5846;

    // 0x18063c891: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2792;

    // 0x18063c898: add r11, r13
    r11 = v5874;

    // 0x18063c8ac: add rax, rcx
    rax = v5892;

    // 0x18063c8b3: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2958;

    // 0x18063c8b7: sub rdi, rcx
    rdi = t13;

    // 0x18063c8ba: mov rax, rdi
    rax = v5925;

    // 0x18063c8bd: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4587;

    // 0x18063c8c4: imul rax, r8
    rax = v5933;

    // 0x18063c8c8: mov r12, qword ptr [rbp - 0x48]
    r12 = v2805;

    // 0x18063c8cc: sub r12, rcx
    r12 = t14;

    // 0x18063c8cf: sub r12, rax
    r12 = t15;

    // 0x18063c8d2: mov rsi, qword ptr [rbp - 8]
    rsi = v4893;

    // 0x18063c8da: add r12, rax
    r12 = v5937;

    // 0x18063c8dd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4315;

    // 0x18063c8f6: mov rax, rsi
    rax = v5959;

    // 0x18063c8fd: add rcx, r10
    rcx = v5973;

    // 0x18063c910: mov r15, qword ptr [rbp - 0x10]
    r15 = v5297;

    // 0x18063c918: mov rsi, rdx
    rsi = v6032;

    // 0x18063c93b: add r9, r13
    r9 = v6055;

    // 0x18063c93e: mov rdx, r8
    rdx = v5935;

    // 0x18063c941: imul r9, r8
    r9 = v6057;

    // 0x18063c961: sub r13, r8
    r13 = v6082;

    // 0x18063c971: mov rax, qword ptr [rbp - 0xa8]
    rax = v5188;

    // 0x18063c983: sub r13, r8
    r13 = v6115;

    // 0x18063c99e: or r15, rax
    r15 = v6133;

    // 0x18063c9a1: mov rax, qword ptr [rbp - 0x78]
    rax = v2919;

    // 0x18063c9a5: mov r9, qword ptr [rbp - 0x30]
    r9 = v5638;

    // 0x18063c9a9: or rax, r9
    rax = v6192;

    // 0x18063c9ac: or rax, qword ptr [rbp - 0xb0]
    rax = v4836;

    // 0x18063c9ba: or rax, qword ptr [rbp - 0xc0]
    rax = v6208;

    // 0x18063c9c4: sub r14, rsi
    r14 = v6222;

    // 0x18063c9d4: sub r13, r8
    r13 = v6150;

    // 0x18063c9e8: sub r13, r8
    r13 = v6248;

    // 0x18063c9f8: or rax, r15
    rax = v6215;

    // 0x18063c9fb: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5792;

    // 0x18063c9ff: or rax, rbx
    rax = v6288;

    // 0x18063ca0a: or rbx, r9
    rbx = v6192;

    // 0x18063ca0d: mov r13, qword ptr [rbp - 0x68]
    r13 = v2958;

    // 0x18063ca11: add r13, r12
    r13 = t16;

    // 0x18063ca14: sub rdi, r12
    rdi = t17;

    // 0x18063ca1b: add r13, rdi
    r13 = v6321;

    // 0x18063ca1e: add rdi, r12
    rdi = v5965;

    // 0x18063ca21: neg rdi
    rdi = t18;

    // 0x18063ca28: add rdi, r13
    rdi = v6341;

    // 0x18063ca2b: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2673;

    // 0x18063ca32: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5904;

    // 0x18063ca3d: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2820;

    // 0x18063ca44: mov r12, qword ptr [rbp - 0x100]
    r12 = v2997;

    // 0x18063ca4b: sub r12, rdi
    r12 = t19;

    // 0x18063ca4e: imul rax, r12
    rax = v6407;

    // 0x18063ca52: add rax, rdi
    rax = t20;

    // 0x18063ca59: mov rax, qword ptr [rbp - 0xf0]
    rax = v3435;

    // 0x18063ca60: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3910;

    // 0x18063ca64: sub rax, rcx
    rax = v6438;

    // 0x18063ca67: mov rsi, rdx
    rsi = v6065;

    // 0x18063ca6a: imul rax, rdx
    rax = v6442;

    // 0x18063ca6e: add rcx, rax
    rcx = v6452;

    // 0x18063ca71: mov r13, rax
    r13 = v6452;

    // 0x18063ca74: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2943;

    // 0x18063ca7b: sub rdi, rcx
    rdi = t21;

    // 0x18063ca7e: mov rdx, qword ptr [rbp - 8]
    rdx = v4893;

    // 0x18063ca86: mov rax, qword ptr [rbp - 0xf8]
    rax = v3397;

    // 0x18063ca90: sub rax, rdi
    rax = v6484;

    // 0x18063ca93: mov r12, rax
    r12 = v6492;

    // 0x18063caa3: add rcx, rdi
    rcx = v6456;

    // 0x18063caa6: add rdi, r13
    rdi = v6464;

    // 0x18063caad: add rcx, rax
    rcx = v6512;

    // 0x18063cab0: add rdi, rax
    rdi = v6520;

    // 0x18063caba: add rdi, rcx
    rdi = v6532;

    // 0x18063cac4: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2984;

    // 0x18063cacb: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3941;

    // 0x18063cad5: mov rax, rcx
    rax = v6583;

    // 0x18063cad8: imul rax, rsi
    rax = v6591;

    // 0x18063cadc: mov r12, qword ptr [rbp - 0x118]
    r12 = v2971;

    // 0x18063cae3: sub r12, rdi
    r12 = t22;

    // 0x18063cae6: sub r12, rax
    r12 = t23;

    // 0x18063caed: add r12, rax
    r12 = v6593;

    // 0x18063cafa: add rdi, rcx
    rdi = v6627;

    // 0x18063cafd: add rcx, r12
    rcx = v6619;

    // 0x18063cb07: add rcx, rdi
    rcx = v6647;

    // 0x18063cb1b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3964;

    // 0x18063cb22: mov r12, qword ptr [rbp - 0x50]
    r12 = v3010;

    // 0x18063cb3c: mov r13, qword ptr [rbp - 0x78]
    r13 = v2919;

    // 0x18063cb4b: or r12, rdx
    r12 = v6476;

    // 0x18063cb52: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3678;

    // 0x18063cb5c: sub rcx, r12
    rcx = v6760;

    // 0x18063cb70: sub rdi, r12
    rdi = v6717;

    // 0x18063cb73: sub rdi, r13
    rdi = v6790;

    // 0x18063cb7a: add r12, rax
    r12 = v6698;

    // 0x18063cb7d: add r12, r13
    r12 = v6810;

    // 0x18063cb8d: add rax, rdi
    rax = v6828;

    // 0x18063cb97: add r10, qword ptr [rbp - 0x48]
    r10 = v5975;

    // 0x18063cb9b: add r10, qword ptr [rbp - 0x90]
    r10 = v6855;

    // 0x18063cbaf: add rax, r11
    rax = v6873;

    // 0x18063cc06: add rax, qword ptr [rbp - 0xe0]
    rax = v2818;

    // 0x18063cc11: add rax, qword ptr [rbp - 0x28]
    rax = v6969;

    // 0x18063cc15: add rax, qword ptr [rbp - 0x98]
    rax = v6977;

    // 0x18063cc1c: add rax, qword ptr [rbp - 0x88]
    rax = v6985;

    // 0x18063cc23: add rax, r8
    rax = v6993;

    // 0x18063cc26: add rax, r14
    rax = v7001;

    // 0x18063cc3a: mov r12, r9
    r12 = v6377;

    // 0x18063cc44: pop rbp
    rbp = v2057;

    // 0x1803ddd9e: mov rsp, r12
    rsp = v7035;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6369;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6419;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6560;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6675;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v6836;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7079;

    // 0x18014a178: mov rax, rcx
    rax = v7077;

    // 0x18014a185: mov rsi, rcx
    rsi = v7077;

    // 0x18014a188: imul rsi, r11
    rsi = t24;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7185;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t25;

    // 0x18014a193: mov rcx, rsi
    rcx = v7185;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t26;

    // 0x18014a19a: shr rdx, cl
    rdx = t27;

    // 0x18014a19d: xor rdx, rsi
    rdx = t28;

    // 0x18014a1a0: imul rdx, r11
    rdx = t29;

    // 0x18014a1a4: xor rdx, rax
    rdx = t30;

    // 0x18014a1b1: imul rax, rdx
    rax = t31;

    // 0x18014a1bf: xor rcx, rax
    rcx = t32;

    // 0x18014a1d1: imul rdx, rax
    rdx = t33;

    // 0x18014a1df: xor rsi, rdx
    rsi = t34;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7240;

    // 0x18014a1ea: mov rax, r11
    rax = v7270;

    // 0x18014a1ed: mul r10
    rax = t35;
    rdx = t36;

    // 0x18014a1f0: div r8
    rax = t37;
    rdx = t38;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t39;
    *(uint8_t*)0x7fff001fee4e = t40;
    *(uint8_t*)0x7fff001fee4d = t41;
    *(uint8_t*)0x7fff001fee4c = t42;
    *(uint8_t*)0x7fff001fee4b = t43;
    *(uint8_t*)0x7fff001fee4a = t44;
    *(uint8_t*)0x7fff001fee49 = t45;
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
    *(uint8_t*)0x7fff001fee7f = t46;
    *(uint8_t*)0x7fff001fee7e = t47;
    *(uint8_t*)0x7fff001fee7d = t48;
    *(uint8_t*)0x7fff001fee7c = t49;
    *(uint8_t*)0x7fff001fee7b = t50;
    *(uint8_t*)0x7fff001fee7a = t51;
    *(uint8_t*)0x7fff001fee79 = t52;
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
    *(uint8_t*)0x7fff001fee27 = t53;
    *(uint8_t*)0x7fff001fee26 = t54;
    *(uint8_t*)0x7fff001fee25 = t55;
    *(uint8_t*)0x7fff001fee24 = t56;
    *(uint8_t*)0x7fff001fee23 = t57;
    *(uint8_t*)0x7fff001fee22 = t58;
    *(uint8_t*)0x7fff001fee21 = t59;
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
    *(uint8_t*)0x7fff001feebf = t60;
    *(uint8_t*)0x7fff001feebe = t61;
    *(uint8_t*)0x7fff001feebd = t62;
    *(uint8_t*)0x7fff001feebc = t63;
    *(uint8_t*)0x7fff001feebb = t64;
    *(uint8_t*)0x7fff001feeba = t65;
    *(uint8_t*)0x7fff001feeb9 = t66;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t67;
    *(uint8_t*)0x7fff001feec6 = t68;
    *(uint8_t*)0x7fff001feec5 = t69;
    *(uint8_t*)0x7fff001feec4 = t70;
    *(uint8_t*)0x7fff001feec3 = t71;
    *(uint8_t*)0x7fff001feec2 = t72;
    *(uint8_t*)0x7fff001feec1 = t73;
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
    *(uint8_t*)0x7fff001feee7 = t74;
    *(uint8_t*)0x7fff001feee6 = t75;
    *(uint8_t*)0x7fff001feee5 = t76;
    *(uint8_t*)0x7fff001feee4 = t77;
    *(uint8_t*)0x7fff001feee3 = t78;
    *(uint8_t*)0x7fff001feee2 = t79;
    *(uint8_t*)0x7fff001feee1 = t80;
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
    *(uint8_t*)0x7fff001feeff = t81;
    *(uint8_t*)0x7fff001feefe = t82;
    *(uint8_t*)0x7fff001feefd = t83;
    *(uint8_t*)0x7fff001feefc = t84;
    *(uint8_t*)0x7fff001feefb = t85;
    *(uint8_t*)0x7fff001feefa = t86;
    *(uint8_t*)0x7fff001feef9 = t87;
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
    *(uint8_t*)0x7fff001fef0f = t88;
    *(uint8_t*)0x7fff001fef0e = t89;
    *(uint8_t*)0x7fff001fef0d = t90;
    *(uint8_t*)0x7fff001fef0c = t91;
    *(uint8_t*)0x7fff001fef0b = t92;
    *(uint8_t*)0x7fff001fef0a = t93;
    *(uint8_t*)0x7fff001fef09 = t94;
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
    *(uint8_t*)0x7fff001fef37 = t95;
    *(uint8_t*)0x7fff001fef36 = t96;
    *(uint8_t*)0x7fff001fef35 = t97;
    *(uint8_t*)0x7fff001fef34 = t98;
    *(uint8_t*)0x7fff001fef33 = t99;
    *(uint8_t*)0x7fff001fef32 = t100;
    *(uint8_t*)0x7fff001fef31 = t101;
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
    *(uint8_t*)0x7fff001fef67 = t102;
    *(uint8_t*)0x7fff001fef66 = t103;
    *(uint8_t*)0x7fff001fef65 = t104;
    *(uint8_t*)0x7fff001fef64 = t105;
    *(uint8_t*)0x7fff001fef63 = t106;
    *(uint8_t*)0x7fff001fef62 = t107;
    *(uint8_t*)0x7fff001fef61 = t108;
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
    *(uint8_t*)0x7fff001fef7f = t109;
    *(uint8_t*)0x7fff001fef7e = t110;
    *(uint8_t*)0x7fff001fef7d = t111;
    *(uint8_t*)0x7fff001fef7c = t112;
    *(uint8_t*)0x7fff001fef7b = t113;
    *(uint8_t*)0x7fff001fef7a = t114;
    *(uint8_t*)0x7fff001fef79 = t115;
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
    *(uint8_t*)0x7fff001fefbf = t116;
    *(uint8_t*)0x7fff001fefbe = t117;
    *(uint8_t*)0x7fff001fefbd = t118;
    *(uint8_t*)0x7fff001fefbc = t119;
    *(uint8_t*)0x7fff001fefbb = t120;
    *(uint8_t*)0x7fff001fefba = t121;
    *(uint8_t*)0x7fff001fefb9 = t122;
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

    // 0x18040490e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18104a2ab: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18104a2bc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18063be48: push rbp
    *(uint8_t*)0x7fff001fee37 = t116;
    *(uint8_t*)0x7fff001fee36 = t117;
    *(uint8_t*)0x7fff001fee35 = t118;
    *(uint8_t*)0x7fff001fee34 = t119;
    *(uint8_t*)0x7fff001fee33 = t120;
    *(uint8_t*)0x7fff001fee32 = t121;
    *(uint8_t*)0x7fff001fee31 = t122;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18063be57: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x4;
    *(uint8_t*)0x7fff001fedc6 = 0x27;
    *(uint8_t*)0x7fff001fedc5 = 0x52;
    *(uint8_t*)0x7fff001fedc4 = 0x91;
    *(uint8_t*)0x7fff001fedc3 = 0x3b;
    *(uint8_t*)0x7fff001fedc2 = 0x90;
    *(uint8_t*)0x7fff001fedc1 = 0xf6;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x18063be60: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t123;
    *(uint8_t*)0x7fff001fedee = t124;
    *(uint8_t*)0x7fff001feded = t125;
    *(uint8_t*)0x7fff001fedec = t126;
    *(uint8_t*)0x7fff001fedeb = t127;
    *(uint8_t*)0x7fff001fedea = t128;
    *(uint8_t*)0x7fff001fede9 = t129;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x18063be6e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t130;
    *(uint8_t*)0x7fff001fed16 = t131;
    *(uint8_t*)0x7fff001fed15 = t132;
    *(uint8_t*)0x7fff001fed14 = t133;
    *(uint8_t*)0x7fff001fed13 = t134;
    *(uint8_t*)0x7fff001fed12 = t135;
    *(uint8_t*)0x7fff001fed11 = t136;
    *(uint64_t*)0x7fff001fed10 = v2820;

    // 0x18063be9e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x65bb347ba3c7cd72;

    // 0x18063beb4: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x1df364592760b73a;

    // 0x18063bebb: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2889;

    // 0x18063becb: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x1df364592760b739;

    // 0x18063bed2: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2919;

    // 0x18063bee5: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t137;
    *(uint8_t*)0x7fff001fed2e = t138;
    *(uint8_t*)0x7fff001fed2d = t139;
    *(uint8_t*)0x7fff001fed2c = t140;
    *(uint8_t*)0x7fff001fed2b = t141;
    *(uint8_t*)0x7fff001fed2a = t142;
    *(uint8_t*)0x7fff001fed29 = t143;
    *(uint64_t*)0x7fff001fed28 = v2943;

    // 0x18063befc: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t144;
    *(uint8_t*)0x7fff001fedce = t145;
    *(uint8_t*)0x7fff001fedcd = t146;
    *(uint8_t*)0x7fff001fedcc = t147;
    *(uint8_t*)0x7fff001fedcb = t148;
    *(uint8_t*)0x7fff001fedca = t149;
    *(uint8_t*)0x7fff001fedc9 = t150;
    *(uint64_t*)0x7fff001fedc8 = v2958;

    // 0x18063bf08: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t151;
    *(uint8_t*)0x7fff001fed1e = t152;
    *(uint8_t*)0x7fff001fed1d = t153;
    *(uint8_t*)0x7fff001fed1c = t154;
    *(uint8_t*)0x7fff001fed1b = t155;
    *(uint8_t*)0x7fff001fed1a = t156;
    *(uint8_t*)0x7fff001fed19 = t157;
    *(uint64_t*)0x7fff001fed18 = v2971;

    // 0x18063bf17: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v2984;

    // 0x18063bf26: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t158;
    *(uint8_t*)0x7fff001fed36 = t159;
    *(uint8_t*)0x7fff001fed35 = t160;
    *(uint8_t*)0x7fff001fed34 = t161;
    *(uint8_t*)0x7fff001fed33 = t162;
    *(uint8_t*)0x7fff001fed32 = t163;
    *(uint8_t*)0x7fff001fed31 = t164;
    *(uint64_t*)0x7fff001fed30 = v2997;

    // 0x18063bf35: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3010;

    // 0x18063bf41: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t165;
    *(uint8_t*)0x7fff001fee16 = t166;
    *(uint8_t*)0x7fff001fee15 = t167;
    *(uint8_t*)0x7fff001fee14 = t168;
    *(uint8_t*)0x7fff001fee13 = t169;
    *(uint8_t*)0x7fff001fee12 = t170;
    *(uint8_t*)0x7fff001fee11 = t171;
    *(uint64_t*)0x7fff001fee10 = v3023;

    // 0x18063bf49: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3036;

    // 0x18063bf65: cmp r9, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18063bf97: cmp rax, r14
    *(bytes<0>*)<sym> = 0xfbc08baaa765cd46;

    // 0x18063bfd2: mov qword ptr [r9 + rdx], r14
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x33;
    *(uint8_t*)0x19 = 0xf;
    *(uint64_t*)0x18 = v3190;

    // 0x18063c024: mov qword ptr [rdx + r8], r9
    *(uint8_t*)0x7 = 0xc7;
    *(uint8_t*)0x6 = 0x3d;
    *(uint8_t*)0x5 = 0x2d;
    *(uint8_t*)0x4 = 0x13;
    *(uint8_t*)0x3 = 0x61;
    *(uint8_t*)0x2 = 0x19;
    *(uint8_t*)0x1 = 0x8e;
    *(uint64_t*)0x0 = v3261;

    // 0x18063c094: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x2b;
    *(uint8_t*)0x7fff001fed3e = 0xf6;
    *(uint8_t*)0x7fff001fed3d = 0xd5;
    *(uint8_t*)0x7fff001fed3c = 0xa0;
    *(uint8_t*)0x7fff001fed3b = 0xc5;
    *(uint8_t*)0x7fff001fed3a = 0xb4;
    *(uint8_t*)0x7fff001fed39 = 0x94;
    *(uint64_t*)0x7fff001fed38 = v3397;

    // 0x18063c0b8: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0xed;
    *(uint8_t*)0x7fff001fed42 = 0x41;
    *(uint8_t*)0x7fff001fed41 = 0x6c;
    *(uint64_t*)0x7fff001fed40 = v3435;

    // 0x18063c0d5: mov qword ptr [rdx + r8], rbx
    *(uint8_t*)0x180320a2f = 0x0;
    *(uint8_t*)0x180320a2e = 0x0;
    *(uint8_t*)0x180320a2d = 0x0;
    *(uint8_t*)0x180320a2c = 0x0;
    *(uint8_t*)0x180320a2b = 0xed;
    *(uint8_t*)0x180320a2a = 0x41;
    *(uint8_t*)0x180320a29 = 0x6c;
    *(uint64_t*)0x180320a28 = v3480;

    // 0x18063c18d: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xc;
    *(uint8_t*)0x7fff001fed4e = 0x8a;
    *(uint8_t*)0x7fff001fed4d = 0x6f;
    *(uint8_t*)0x7fff001fed4c = 0xe2;
    *(uint8_t*)0x7fff001fed4b = 0x83;
    *(uint8_t*)0x7fff001fed4a = 0xc5;
    *(uint8_t*)0x7fff001fed49 = 0xf1;
    *(uint64_t*)0x7fff001fed48 = v3678;

    // 0x18063c1ab: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3255;

    // 0x18063c1cd: mov qword ptr [rdx + r8], rbx
    *(uint8_t*)0x180320a37 = 0x0;
    *(uint8_t*)0x180320a36 = 0x0;
    *(uint8_t*)0x180320a35 = 0x0;
    *(uint8_t*)0x180320a34 = 0x0;
    *(uint8_t*)0x180320a33 = 0x57;
    *(uint8_t*)0x180320a32 = 0xc7;
    *(uint8_t*)0x180320a31 = 0xf8;
    *(uint64_t*)0x180320a30 = v3761;

    // 0x18063c1e1: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x18063c229: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2870;

    // 0x18063c23e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3910;

    // 0x18063c257: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xc7;
    *(uint8_t*)0x7fff001fed5e = 0x3d;
    *(uint8_t*)0x7fff001fed5d = 0x2d;
    *(uint8_t*)0x7fff001fed5c = 0x13;
    *(uint8_t*)0x7fff001fed5b = 0x61;
    *(uint8_t*)0x7fff001fed5a = 0x19;
    *(uint8_t*)0x7fff001fed59 = 0x8e;
    *(uint64_t*)0x7fff001fed58 = v3941;

    // 0x18063c38b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t172;
    *(uint8_t*)0x7fff001fee1e = t173;
    *(uint8_t*)0x7fff001fee1d = t174;
    *(uint8_t*)0x7fff001fee1c = t175;
    *(uint8_t*)0x7fff001fee1b = t176;
    *(uint8_t*)0x7fff001fee1a = t177;
    *(uint8_t*)0x7fff001fee19 = t178;
    *(uint64_t*)0x7fff001fee18 = v4284;

    // 0x18063c399: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4315;

    // 0x18063c3eb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3f63a32cbe7ccffd;

    // 0x18063c3fb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4431;

    // 0x18063c461: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x2f;
    *(uint8_t*)0x7fff001fedd6 = 0x61;
    *(uint8_t*)0x7fff001fedd5 = 0xec;
    *(uint8_t*)0x7fff001fedd4 = 0x4a;
    *(uint8_t*)0x7fff001fedd3 = 0x47;
    *(uint8_t*)0x7fff001fedd2 = 0xf0;
    *(uint8_t*)0x7fff001fedd1 = 0x48;
    *(uint64_t*)0x7fff001fedd0 = v3964;

    // 0x18063c475: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4587;

    // 0x18063c495: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4627;

    // 0x18063c4b7: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x18063c4e5: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4725;

    // 0x18063c532: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2d947ba39eacc4;

    // 0x18063c538: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4836;

    // 0x18063c56c: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4893;

    // 0x18063c57a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xe0;
    *(uint8_t*)0x7fff001fed66 = 0x79;
    *(uint8_t*)0x7fff001fed65 = 0x64;
    *(uint8_t*)0x7fff001fed64 = 0x6;
    *(uint8_t*)0x7fff001fed63 = 0x8d;
    *(uint8_t*)0x7fff001fed62 = 0xb7;
    *(uint8_t*)0x7fff001fed61 = 0x8d;
    *(uint64_t*)0x7fff001fed60 = v4922;

    // 0x18063c661: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5188;

    // 0x18063c6b0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x83a1c5393cbfff00;

    // 0x18063c6c0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5297;

    // 0x18063c6ff: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v5205;

    // 0x18063c7e2: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5638;

    // 0x18063c82f: cmp r12, rax
    *(bytes<0>*)<sym> = 0xbadbca096b8f2cc1;

    // 0x18063c866: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5792;

    // 0x18063c8af: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x98;
    *(uint8_t*)0x7fff001fee1e = 0xd0;
    *(uint8_t*)0x7fff001fee1d = 0x56;
    *(uint8_t*)0x7fff001fee1c = 0xb9;
    *(uint8_t*)0x7fff001fee1b = 0x4f;
    *(uint8_t*)0x7fff001fee1a = 0x42;
    *(uint8_t*)0x7fff001fee19 = 0x8b;
    *(uint64_t*)0x7fff001fee18 = v5904;

    // 0x18063c8e5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x7f;
    *(uint8_t*)0x7fff001fedee = 0xe;
    *(uint8_t*)0x7fff001feded = 0x74;
    *(uint8_t*)0x7fff001fedec = 0x4f;
    *(uint8_t*)0x7fff001fedeb = 0x1e;
    *(uint8_t*)0x7fff001fedea = 0x2f;
    *(uint8_t*)0x7fff001fede9 = 0x1d;
    *(uint64_t*)0x7fff001fede8 = v5975;

    // 0x18063c91b: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6032;

    // 0x18063c945: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0xa7;
    *(uint8_t*)0x7fff001fedf6 = 0xb3;
    *(uint8_t*)0x7fff001fedf5 = 0xaa;
    *(uint8_t*)0x7fff001fedf4 = 0x4d;
    *(uint8_t*)0x7fff001fedf3 = 0xb3;
    *(uint8_t*)0x7fff001fedf2 = 0x95;
    *(uint8_t*)0x7fff001fedf1 = 0x42;
    *(uint64_t*)0x7fff001fedf0 = v6067;

    // 0x18063c95d: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6100;

    // 0x18063c97c: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6135;

    // 0x18063c997: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6168;

    // 0x18063ca36: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = 0x98;
    *(uint8_t*)0x7fff001fee46 = 0xd0;
    *(uint8_t*)0x7fff001fee45 = 0x56;
    *(uint8_t*)0x7fff001fee44 = 0xb9;
    *(uint8_t*)0x7fff001fee43 = 0x4f;
    *(uint8_t*)0x7fff001fee42 = 0x42;
    *(uint8_t*)0x7fff001fee41 = 0x8b;
    *(uint64_t*)0x7fff001fee40 = v6379;

    // 0x18063ca39: mov qword ptr [r9 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t179;
    *(uint8_t*)0x7fff001fee7e = t180;
    *(uint8_t*)0x7fff001fee7d = t181;
    *(uint8_t*)0x7fff001fee7c = t182;
    *(uint8_t*)0x7fff001fee7b = t183;
    *(uint8_t*)0x7fff001fee7a = t184;
    *(uint8_t*)0x7fff001fee79 = t185;
    *(uint64_t*)0x7fff001fee78 = v6369;

    // 0x18063ca55: mov qword ptr [r9 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t186;
    *(uint8_t*)0x7fff001feebe = t187;
    *(uint8_t*)0x7fff001feebd = t188;
    *(uint8_t*)0x7fff001feebc = t189;
    *(uint8_t*)0x7fff001feebb = t190;
    *(uint8_t*)0x7fff001feeba = t191;
    *(uint8_t*)0x7fff001feeb9 = t192;
    *(uint64_t*)0x7fff001feeb8 = v6419;

    // 0x18063cabd: mov qword ptr [r9 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0xed;
    *(uint8_t*)0x7fff001feec2 = 0x41;
    *(uint8_t*)0x7fff001feec1 = 0x6c;
    *(uint64_t*)0x7fff001feec0 = v6560;

    // 0x18063cb0a: mov qword ptr [r9 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0xc7;
    *(uint8_t*)0x7fff001fef0e = 0x3d;
    *(uint8_t*)0x7fff001fef0d = 0x2d;
    *(uint8_t*)0x7fff001fef0c = 0x13;
    *(uint8_t*)0x7fff001fef0b = 0x61;
    *(uint8_t*)0x7fff001fef0a = 0x19;
    *(uint8_t*)0x7fff001fef09 = 0x8e;
    *(uint64_t*)0x7fff001fef08 = v6675;

    // 0x18063cb90: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0xb6;
    *(uint8_t*)0x7fff001fefb1 = 0x46;
    *(uint64_t*)0x7fff001fefb0 = v6836;

    // 0x18063cbb2: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xf7;
    *(uint8_t*)0x7fff001fefde = 0xbb;
    *(uint8_t*)0x7fff001fefdd = 0x77;
    *(uint8_t*)0x7fff001fefdc = 0x2a;
    *(uint8_t*)0x7fff001fefdb = 0x3;
    *(uint8_t*)0x7fff001fefda = 0x6a;
    *(uint8_t*)0x7fff001fefd9 = 0x5;
    *(uint64_t*)0x7fff001fefd8 = v6881;

    // 0x18063cbc3: mov qword ptr [r9 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6900;

    // 0x18063cbd4: mov qword ptr [r9 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6913;

    // 0x18063cbf0: mov qword ptr [r9 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v6936;

    // 0x1803ddda1: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x1803ddda6;

    // 0x1803dddae: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x1803dddb3;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t193;
    *(uint8_t*)0x7fff001feff6 = t194;
    *(uint8_t*)0x7fff001feff5 = t195;
    *(uint8_t*)0x7fff001feff4 = t196;
    *(uint8_t*)0x7fff001feff3 = t197;
    *(uint8_t*)0x7fff001feff2 = t198;
    *(uint8_t*)0x7fff001feff1 = t199;
    *(uint64_t*)0x7fff001feff0 = v7105;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t200;
    *(uint8_t*)0x7fff001fefee = t201;
    *(uint8_t*)0x7fff001fefed = t202;
    *(uint8_t*)0x7fff001fefec = t203;
    *(uint8_t*)0x7fff001fefeb = t204;
    *(uint8_t*)0x7fff001fefea = t205;
    *(uint8_t*)0x7fff001fefe9 = t206;
    *(uint64_t*)0x7fff001fefe8 = v7063;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t207;
    *(uint8_t*)0x7fff001fefe6 = t208;
    *(uint8_t*)0x7fff001fefe5 = t209;
    *(uint8_t*)0x7fff001fefe4 = t210;
    *(uint8_t*)0x7fff001fefe3 = t211;
    *(uint8_t*)0x7fff001fefe2 = t212;
    *(uint8_t*)0x7fff001fefe1 = t213;
    *(uint64_t*)0x7fff001fefe0 = v7097;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7091;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t214;
```
