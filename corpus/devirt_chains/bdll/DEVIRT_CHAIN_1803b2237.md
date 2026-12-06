# Devirtualized pseudocode — chain bdll_1803b2237

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b2237` |
| seed | `0x148f645272c441e8` |
| insns_emulated | `1059` |
| expected_insns | `967` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 953 |
| raw mem_writes | 1088 |
| stmts after lifting | 2041 |
| constant-only writes before fold | 1408 |
| constant-only writes after fold  | 1408 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 694 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x1feeddd4e336ef38
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2857 - v2861)
    t2 = (v2987 - v2861)
    t3 = (v4353 - v2861)
    t4 = (v2861 - v4351)
    t5 = (v4393 - v4386)
    t6 = (v4411 + v4403)
    t7 = (v4425 + v4401)
    t8 = (v6643 - v6641)
    t9 = (v6781 + v6641)
   t10 = (v6806 - v6808)
   t11 = (v6810 + v6826)
   t12 = (v7048 - v7050)
   t13 = (v7828 * v7826)
   t14 = (v7834 >> 0x20)
   t15 = (v7843 >> 0x3c)
   t16 = (v7836 >> (zext<64>(extract<7:0>(v7845)) & 0x3f))
   t17 = (v7852 ^ v7830)
   t18 = (v7859 * v7826)
   t19 = (v7866 ^ v7824)
   t20 = (v7877 * v7870)
   t21 = (v7883 ^ v7879)
   t22 = (v7870 * v7900)
   t23 = (v7906 ^ v7902)
   t24 = (v7925 * v7822)
   t25 = extract<127:64>((zext<?>(v7925) * 0xd43c5d38))
   t26 = extract<63:0>(bvudiv(concat(v7928, v7927), 0x0))
   t27 = extract<63:0>(bvurem(concat(v7928, v7927), 0x0))
   t28 = extract<63:56>(v2059)
   t29 = extract<55:48>(v2059)
   t30 = extract<47:40>(v2059)
   t31 = extract<39:32>(v2059)
   t32 = extract<31:24>(v2059)
   t33 = extract<23:16>(v2059)
   t34 = extract<15:8>(v2059)
   t35 = extract<63:56>(v2050)
   t36 = extract<55:48>(v2050)
   t37 = extract<47:40>(v2050)
   t38 = extract<39:32>(v2050)
   t39 = extract<31:24>(v2050)
   t40 = extract<23:16>(v2050)
   t41 = extract<15:8>(v2050)
   t42 = extract<63:56>(v2056)
   t43 = extract<55:48>(v2056)
   t44 = extract<47:40>(v2056)
   t45 = extract<39:32>(v2056)
   t46 = extract<31:24>(v2056)
   t47 = extract<23:16>(v2056)
   t48 = extract<15:8>(v2056)
   t49 = extract<63:56>(v2048)
   t50 = extract<55:48>(v2048)
   t51 = extract<47:40>(v2048)
   t52 = extract<39:32>(v2048)
   t53 = extract<31:24>(v2048)
   t54 = extract<23:16>(v2048)
   t55 = extract<15:8>(v2048)
   t56 = extract<63:56>(v2049)
   t57 = extract<55:48>(v2049)
   t58 = extract<47:40>(v2049)
   t59 = extract<39:32>(v2049)
   t60 = extract<31:24>(v2049)
   t61 = extract<23:16>(v2049)
   t62 = extract<15:8>(v2049)
   t63 = extract<63:56>(v2055)
   t64 = extract<55:48>(v2055)
   t65 = extract<47:40>(v2055)
   t66 = extract<39:32>(v2055)
   t67 = extract<31:24>(v2055)
   t68 = extract<23:16>(v2055)
   t69 = extract<15:8>(v2055)
   t70 = extract<63:56>(v2054)
   t71 = extract<55:48>(v2054)
   t72 = extract<47:40>(v2054)
   t73 = extract<39:32>(v2054)
   t74 = extract<31:24>(v2054)
   t75 = extract<23:16>(v2054)
   t76 = extract<15:8>(v2054)
   t77 = extract<63:56>(v2051)
   t78 = extract<55:48>(v2051)
   t79 = extract<47:40>(v2051)
   t80 = extract<39:32>(v2051)
   t81 = extract<31:24>(v2051)
   t82 = extract<23:16>(v2051)
   t83 = extract<15:8>(v2051)
   t84 = extract<63:56>(v2247)
   t85 = extract<55:48>(v2247)
   t86 = extract<47:40>(v2247)
   t87 = extract<39:32>(v2247)
   t88 = extract<31:24>(v2247)
   t89 = extract<23:16>(v2247)
   t90 = extract<15:8>(v2247)
   t91 = extract<63:56>(v2058)
   t92 = extract<55:48>(v2058)
   t93 = extract<47:40>(v2058)
   t94 = extract<39:32>(v2058)
   t95 = extract<31:24>(v2058)
   t96 = extract<23:16>(v2058)
   t97 = extract<15:8>(v2058)
   t98 = extract<63:56>(v2053)
   t99 = extract<55:48>(v2053)
  t100 = extract<47:40>(v2053)
  t101 = extract<39:32>(v2053)
  t102 = extract<31:24>(v2053)
  t103 = extract<23:16>(v2053)
  t104 = extract<15:8>(v2053)
  t105 = extract<63:56>(v2057)
  t106 = extract<55:48>(v2057)
  t107 = extract<47:40>(v2057)
  t108 = extract<39:32>(v2057)
  t109 = extract<31:24>(v2057)
  t110 = extract<23:16>(v2057)
  t111 = extract<15:8>(v2057)
  t112 = extract<63:56>(v2805)
  t113 = extract<55:48>(v2805)
  t114 = extract<47:40>(v2805)
  t115 = extract<39:32>(v2805)
  t116 = extract<31:24>(v2805)
  t117 = extract<23:16>(v2805)
  t118 = extract<15:8>(v2805)
  t119 = extract<63:56>(v2831)
  t120 = extract<55:48>(v2831)
  t121 = extract<47:40>(v2831)
  t122 = extract<39:32>(v2831)
  t123 = extract<31:24>(v2831)
  t124 = extract<23:16>(v2831)
  t125 = extract<15:8>(v2831)
  t126 = extract<63:56>(v2844)
  t127 = extract<55:48>(v2844)
  t128 = extract<47:40>(v2844)
  t129 = extract<39:32>(v2844)
  t130 = extract<31:24>(v2844)
  t131 = extract<23:16>(v2844)
  t132 = extract<15:8>(v2844)
  t133 = extract<63:56>(v2989)
  t134 = extract<55:48>(v2989)
  t135 = extract<47:40>(v2989)
  t136 = extract<39:32>(v2989)
  t137 = extract<31:24>(v2989)
  t138 = extract<23:16>(v2989)
  t139 = extract<15:8>(v2989)
  t140 = extract<63:56>(v3002)
  t141 = extract<55:48>(v3002)
  t142 = extract<47:40>(v3002)
  t143 = extract<39:32>(v3002)
  t144 = extract<31:24>(v3002)
  t145 = extract<23:16>(v3002)
  t146 = extract<15:8>(v3002)
  t147 = extract<63:56>(v3028)
  t148 = extract<55:48>(v3028)
  t149 = extract<47:40>(v3028)
  t150 = extract<39:32>(v3028)
  t151 = extract<31:24>(v3028)
  t152 = extract<23:16>(v3028)
  t153 = extract<15:8>(v3028)
  t154 = extract<63:56>(v3054)
  t155 = extract<55:48>(v3054)
  t156 = extract<47:40>(v3054)
  t157 = extract<39:32>(v3054)
  t158 = extract<31:24>(v3054)
  t159 = extract<23:16>(v3054)
  t160 = extract<15:8>(v3054)
  t161 = extract<63:56>(v6785)
  t162 = extract<55:48>(v6785)
  t163 = extract<47:40>(v6785)
  t164 = extract<39:32>(v6785)
  t165 = extract<31:24>(v6785)
  t166 = extract<23:16>(v6785)
  t167 = extract<15:8>(v6785)
  t168 = extract<63:56>(v7750)
  t169 = extract<55:48>(v7750)
  t170 = extract<47:40>(v7750)
  t171 = extract<39:32>(v7750)
  t172 = extract<31:24>(v7750)
  t173 = extract<23:16>(v7750)
  t174 = extract<15:8>(v7750)
  t175 = extract<63:56>(v7708)
  t176 = extract<55:48>(v7708)
  t177 = extract<47:40>(v7708)
  t178 = extract<39:32>(v7708)
  t179 = extract<31:24>(v7708)
  t180 = extract<23:16>(v7708)
  t181 = extract<15:8>(v7708)
  t182 = extract<63:56>(v7742)
  t183 = extract<55:48>(v7742)
  t184 = extract<47:40>(v7742)
  t185 = extract<39:32>(v7742)
  t186 = extract<31:24>(v7742)
  t187 = extract<23:16>(v7742)
  t188 = extract<15:8>(v7742)
  t189 = (v7736 & v7885)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813e98ab: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18009b4d6: mov rbp, rsp
    rbp = v2770;

    // 0x18009b4e0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18009b4e8: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18009b4f1: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18009b4fa: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18009b506: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18009b515: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x18009b51d: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x18009b52c: sub rsi, rdi
    rsi = t1;

    // 0x18009b568: mov r13, r8
    r13 = v2921;

    // 0x18009b589: imul rsi, r15
    rsi = v2863;

    // 0x18009b598: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x18009b5a0: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18009b5af: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18009b5cd: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x18009b5dc: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18009b5e8: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18009b607: mov r10, r12
    r10 = v3067;

    // 0x18009b61a: mov r14, r10
    r14 = v3106;

    // 0x18009b621: or r9, r14
    r9 = v3073;

    // 0x18009b624: mov r14, r12
    r14 = v3067;

    // 0x18009b651: or r14, r9
    r14 = v3165;

    // 0x18009b654: mov r10, rdi
    r10 = v2861;

    // 0x18009b65e: add r10, r14
    r10 = v3181;

    // 0x18009b673: mov rbx, r12
    rbx = v3067;

    // 0x18009b688: add r9, rbx
    r9 = v3246;

    // 0x18009b6ae: mov r13, r12
    r13 = v3067;

    // 0x18009b6cc: or rsi, r13
    rsi = v3303;

    // 0x18009b6f1: add rbx, rax
    rbx = v3410;

    // 0x18009b6f4: lea rsi, [r10 + r9]
    rsi = v3202;

    // 0x18009b6f8: sub rbx, r9
    rbx = v3425;

    // 0x18009b739: sub rax, r10
    rax = v3492;

    // 0x18009b749: mov r13, qword ptr [rbp - 0x68]
    r13 = v2818;

    // 0x18009b750: add r9, r10
    r9 = v3520;

    // 0x18009b764: add rax, r14
    rax = v3538;

    // 0x18009b76b: mov r12, rcx
    r12 = v3290;

    // 0x18009b7b0: sub rsi, r9
    rsi = v3624;

    // 0x18009b7c0: add r9, rax
    r9 = v3577;

    // 0x18009b7d4: add rax, r10
    rax = v3660;

    // 0x18009b7d7: sub r8, rdi
    r8 = t2;

    // 0x18009b7da: imul r8, r15
    r8 = v3680;

    // 0x18009b7ef: mov r14, rdi
    r14 = v2861;

    // 0x18009b7f5: mov r9, r14
    r9 = v3714;

    // 0x18009b808: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2921;

    // 0x18009b810: add rsi, rax
    rsi = v3705;

    // 0x18009b844: sub rax, r9
    rax = v3796;

    // 0x18009b857: add rsi, r9
    rsi = v3822;

    // 0x18009b85e: add rsi, r10
    rsi = v3830;

    // 0x18009b87e: mov r8, rcx
    r8 = v3852;

    // 0x18009b895: mov r9, rcx
    r9 = v3891;

    // 0x18009b8c3: mov rax, r9
    rax = v3899;

    // 0x18009b8ca: mov r9, rcx
    r9 = v3931;

    // 0x18009b8cd: sub r9, rax
    r9 = v3956;

    // 0x18009b8e8: add rax, rcx
    rax = v3972;

    // 0x18009b8eb: add rax, r9
    rax = v3991;

    // 0x18009b92a: add rsi, rax
    rsi = v4022;

    // 0x18009b94e: mov r8, r11
    r8 = v2902;

    // 0x18009b961: sub rax, r9
    rax = v4110;

    // 0x18009b974: add rsi, r9
    rsi = v4136;

    // 0x18009b97b: add rsi, r10
    rsi = v4144;

    // 0x18009b98b: mov r11, qword ptr [rbp - 0x58]
    r11 = v3041;

    // 0x18009b98f: mov r10, r11
    r10 = v4173;

    // 0x18009b9a6: mov r15, rbx
    r15 = v3742;

    // 0x18009b9a9: add r9, rax
    r9 = v4166;

    // 0x18009b9e8: sub rax, r10
    rax = v4271;

    // 0x18009b9f8: add r10, r9
    r10 = v4201;

    // 0x18009ba10: add rax, rbx
    rax = v4307;

    // 0x18009ba21: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3054;

    // 0x18009ba25: mov rax, rsi
    rax = v4351;

    // 0x18009ba28: sub rax, rdi
    rax = t3;

    // 0x18009ba2b: mov r10, qword ptr [rbp - 0x10]
    r10 = v2959;

    // 0x18009ba2f: imul rax, r10
    rax = v4355;

    // 0x18009ba33: mov rax, qword ptr [rax + rdi]
    rax = v3672;

    // 0x18009ba48: mov rcx, rdx
    rcx = v2859;

    // 0x18009ba4e: sub rdi, rsi
    rdi = t4;

    // 0x18009ba51: mov rbx, rsi
    rbx = v4351;

    // 0x18009ba54: sub rdi, rax
    rdi = t5;

    // 0x18009ba61: add rsi, rdi
    rsi = t6;

    // 0x18009ba68: add rsi, rax
    rsi = v4386;

    // 0x18009ba9c: sub rax, rdx
    rax = v4473;

    // 0x18009baac: add rsi, rbx
    rsi = t7;

    // 0x18009baaf: add rsi, rdx
    rsi = v4499;

    // 0x18009bab6: add rsi, r9
    rsi = v4507;

    // 0x18009bad4: mov rbx, rcx
    rbx = v4384;

    // 0x18009bae7: imul rax, r10
    rax = v4552;

    // 0x18009baf5: mov rsi, r12
    rsi = v4529;

    // 0x18009baf8: xor rsi, rdx
    rsi = v4564;

    // 0x18009baff: mov rcx, rsi
    rcx = v4575;

    // 0x18009bb06: mov rdi, rsi
    rdi = v4575;

    // 0x18009bb24: mov r10, rdi
    r10 = v4638;

    // 0x18009bb31: mov rdi, r12
    rdi = v4529;

    // 0x18009bb34: xor rdi, rdx
    rdi = v4644;

    // 0x18009bb3b: mov rcx, rdi
    rcx = v4655;

    // 0x18009bb42: mov rsi, rdi
    rsi = v4655;

    // 0x18009bb56: mov r8, r12
    r8 = v4529;

    // 0x18009bb59: xor r8, rax
    r8 = v4684;

    // 0x18009bb60: mov rcx, r8
    rcx = v4695;

    // 0x18009bb67: mov r9, r8
    r9 = v4695;

    // 0x18009bbb8: mov rdi, r12
    rdi = v4529;

    // 0x18009bbbb: xor rdi, rax
    rdi = v4806;

    // 0x18009bbc2: mov rcx, rdi
    rcx = v4817;

    // 0x18009bbc9: mov r9, rdi
    r9 = v4817;

    // 0x18009bc05: mov r8, r12
    r8 = v4529;

    // 0x18009bc08: xor r8, rax
    r8 = v4905;

    // 0x18009bc0f: mov rcx, r8
    rcx = v4916;

    // 0x18009bc16: mov r9, r8
    r9 = v4916;

    // 0x18009bc49: mov r10, rax
    r10 = v4993;

    // 0x18009bc5d: mov rax, r11
    rax = v4173;

    // 0x18009bc60: xor rax, rdi
    rax = v5013;

    // 0x18009bc67: mov rcx, rax
    rcx = v5024;

    // 0x18009bc6e: mov rsi, rax
    rsi = v5024;

    // 0x18009bc85: mov r9, r11
    r9 = v4173;

    // 0x18009bc88: xor r9, rax
    r9 = v5060;

    // 0x18009bc8f: mov rcx, r9
    rcx = v5071;

    // 0x18009bc96: mov r8, r9
    r8 = v5071;

    // 0x18009bcb8: mov rdi, r11
    rdi = v4173;

    // 0x18009bcbb: xor rdi, rax
    rdi = v5122;

    // 0x18009bcc2: mov rcx, rdi
    rcx = v5133;

    // 0x18009bcc9: mov r9, rdi
    r9 = v5133;

    // 0x18009bd09: mov r14, rbx
    r14 = v4540;

    // 0x18009bd13: mov rbx, r15
    rbx = v4199;

    // 0x18009bd29: sub rdi, rdx
    rdi = v5259;

    // 0x18009bd30: mov rax, rcx
    rax = v5164;

    // 0x18009bd43: mov r9, r11
    r9 = v4173;

    // 0x18009bd46: xor r9, r8
    r9 = v5284;

    // 0x18009bd4d: mov rcx, r9
    rcx = v5295;

    // 0x18009bd54: mov r10, r9
    r10 = v5295;

    // 0x18009bd5b: shr r10, cl
    r10 = v5310;

    // 0x18009bd65: mov rcx, r15
    rcx = v4199;

    // 0x18009bd91: mov r9, r8
    r9 = v5377;

    // 0x18009bda2: mov r8, r11
    r8 = v4173;

    // 0x18009bda5: xor r8, rax
    r8 = v5397;

    // 0x18009bdac: mov rcx, r8
    rcx = v5408;

    // 0x18009bdb3: mov r10, r8
    r10 = v5408;

    // 0x18009bdc7: add rdi, rdx
    rdi = v5220;

    // 0x18009bdca: sub r10, rdi
    r10 = v5448;

    // 0x18009bde8: mov rsi, r11
    rsi = v4173;

    // 0x18009bdeb: xor rsi, rdx
    rsi = v5485;

    // 0x18009bdf2: mov rcx, rsi
    rcx = v5496;

    // 0x18009bdf9: mov rax, rsi
    rax = v5496;

    // 0x18009be03: add rbx, rdi
    rbx = v5455;

    // 0x18009be17: mov rsi, r11
    rsi = v4173;

    // 0x18009be1a: xor rsi, rdx
    rsi = v5544;

    // 0x18009be21: mov rcx, rsi
    rcx = v5555;

    // 0x18009be28: mov rdi, rsi
    rdi = v5555;

    // 0x18009be49: mov r8, rcx
    r8 = v5604;

    // 0x18009be5d: mov rsi, r11
    rsi = v4173;

    // 0x18009be60: xor rsi, rdx
    rsi = v5624;

    // 0x18009be67: mov rcx, rsi
    rcx = v5635;

    // 0x18009be6e: mov rdi, rsi
    rdi = v5635;

    // 0x18009be99: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4099;

    // 0x18009beaa: sub r14, rbx
    r14 = v5713;

    // 0x18009beb8: mov rcx, r8
    rcx = v5611;

    // 0x18009bece: mov rdi, r11
    rdi = v4173;

    // 0x18009bed1: xor rdi, rsi
    rdi = v5758;

    // 0x18009bed8: mov rcx, rdi
    rcx = v5769;

    // 0x18009bedf: mov r8, rdi
    r8 = v5769;

    // 0x18009bf12: mov r8, rsi
    r8 = v5842;

    // 0x18009bf23: mov rsi, r11
    rsi = v4173;

    // 0x18009bf26: xor rsi, rdx
    rsi = v5862;

    // 0x18009bf2d: mov rcx, rsi
    rcx = v5873;

    // 0x18009bf34: mov rdi, rsi
    rdi = v5873;

    // 0x18009bf4c: mov rax, rdi
    rax = v5913;

    // 0x18009bf4f: sub rax, rbx
    rax = v5931;

    // 0x18009bf52: sub rax, r14
    rax = v5933;

    // 0x18009bf6c: mov r11, qword ptr [rbp - 0x38]
    r11 = v3067;

    // 0x18009bf70: mov rsi, r11
    rsi = v5961;

    // 0x18009bf73: xor rsi, r9
    rsi = v5959;

    // 0x18009bf7a: mov rcx, rsi
    rcx = v5972;

    // 0x18009bf81: mov rdx, rsi
    rdx = v5972;

    // 0x18009bf88: shr rdx, cl
    rdx = v5987;

    // 0x18009bf95: mov rax, r11
    rax = v5961;

    // 0x18009bf98: xor rax, rdi
    rax = v6001;

    // 0x18009bf9f: mov rcx, rax
    rcx = v6012;

    // 0x18009bfa6: mov r13, rax
    r13 = v6012;

    // 0x18009bfd8: mov rsi, r11
    rsi = v5961;

    // 0x18009bfdb: xor rsi, rax
    rsi = v6079;

    // 0x18009bfe2: mov rcx, rsi
    rcx = v6090;

    // 0x18009bfe9: mov r9, rsi
    r9 = v6090;

    // 0x18009c00e: mov rax, qword ptr [rbp - 0x60]
    rax = v4540;

    // 0x18009c015: mov rax, qword ptr [rbp - 0x28]
    rax = v3562;

    // 0x18009c020: add rsi, rbx
    rsi = v5525;

    // 0x18009c02d: sub r8, rsi
    r8 = v6173;

    // 0x18009c050: mov rax, r11
    rax = v5961;

    // 0x18009c053: xor rax, r9
    rax = v6216;

    // 0x18009c05a: mov rcx, rax
    rcx = v6227;

    // 0x18009c061: mov r13, rax
    r13 = v6227;

    // 0x18009c090: mov r13, rcx
    r13 = v6290;

    // 0x18009c09d: xor r11, rax
    r11 = v6299;

    // 0x18009c0a4: mov rcx, r11
    rcx = v6308;

    // 0x18009c0ab: mov rdi, r11
    rdi = v6308;

    // 0x18009c0bf: sub rdi, rbx
    rdi = v6348;

    // 0x18009c0c2: sub rdi, r14
    rdi = v6355;

    // 0x18009c0c5: sub rdi, r10
    rdi = v6363;

    // 0x18009c0c8: sub rdi, r8
    rdi = v6371;

    // 0x18009c0d8: add rsi, qword ptr [rbp - 0x70]
    rsi = v2792;

    // 0x18009c0dc: add rsi, r8
    rsi = v6397;

    // 0x18009c0f4: add r14, rax
    r14 = v6415;

    // 0x18009c0fb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2805;

    // 0x18009c0ff: sub rdx, r12
    rdx = v6457;

    // 0x18009c102: mov r15, qword ptr [rbp - 0x98]
    r15 = v4993;

    // 0x18009c109: mov rax, r15
    rax = v6467;

    // 0x18009c110: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2989;

    // 0x18009c117: sub rsi, r12
    rsi = v6475;

    // 0x18009c11a: sub rsi, rax
    rsi = v6477;

    // 0x18009c11d: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5241;

    // 0x18009c128: add rsi, rax
    rsi = v6471;

    // 0x18009c12b: add r12, rsi
    r12 = v6499;

    // 0x18009c12e: sub rdx, rsi
    rdx = v6459;

    // 0x18009c131: mov rax, rdx
    rax = v6515;

    // 0x18009c139: add r12, rax
    r12 = v6525;

    // 0x18009c13c: add rsi, rax
    rsi = v6525;

    // 0x18009c13f: sub rdx, rax
    rdx = v6515;

    // 0x18009c145: mov rax, rsi
    rax = v6553;

    // 0x18009c148: mov r10, qword ptr [rbp - 0x80]
    r10 = v5723;

    // 0x18009c150: add r12, rax
    r12 = v6565;

    // 0x18009c153: sub rdx, rax
    rdx = v6545;

    // 0x18009c156: sub rsi, rax
    rsi = v6553;

    // 0x18009c15e: add r12, rdx
    r12 = v6593;

    // 0x18009c161: sub rsi, rdx
    rsi = v6585;

    // 0x18009c164: or r13, qword ptr [rbp - 0x20]
    r13 = v6183;

    // 0x18009c16c: add rsi, r12
    rsi = v6597;

    // 0x18009c16f: mov rax, qword ptr [rbp - 0x78]
    rax = v5818;

    // 0x18009c17a: mov r8, qword ptr [rbp - 0x118]
    r8 = v2831;

    // 0x18009c181: mov r9, qword ptr [rbp - 0x110]
    r9 = v3028;

    // 0x18009c188: sub r9, r8
    r9 = t8;

    // 0x18009c195: mov rax, qword ptr [rbp - 0xa8]
    rax = v5353;

    // 0x18009c1b7: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4612;

    // 0x18009c1c1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2673;

    // 0x18009c1f3: or rdi, r13
    rdi = v6767;

    // 0x18009c1f6: imul rdi, r9
    rdi = v6645;

    // 0x18009c1fa: add rdi, r8
    rdi = t9;

    // 0x18009c201: mov rbx, rcx
    rbx = v6691;

    // 0x18009c204: mov r8, qword ptr [rbp - 0x120]
    r8 = v2844;

    // 0x18009c20b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3852;

    // 0x18009c212: sub r8, rsi
    r8 = t10;

    // 0x18009c222: add r8, rsi
    r8 = t11;

    // 0x18009c225: mov rdi, r15
    rdi = v6467;

    // 0x18009c22c: sub rdx, rdi
    rdx = v6818;

    // 0x18009c236: add rdx, rdi
    rdx = v6838;

    // 0x18009c239: sub r8, rdx
    r8 = v6828;

    // 0x18009c23c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3891;

    // 0x18009c243: sub rdi, rdx
    rdi = v6878;

    // 0x18009c246: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3931;

    // 0x18009c24d: sub r9, rdx
    r9 = v6888;

    // 0x18009c250: add rdx, qword ptr [rbp - 0xf0]
    rdx = v3972;

    // 0x18009c257: mov rsi, r8
    rsi = v6870;

    // 0x18009c25a: mov r14, qword ptr [rbp - 0x18]
    r14 = v5377;

    // 0x18009c262: sub rdi, rsi
    rdi = v6880;

    // 0x18009c265: sub r8, rsi
    r8 = v6870;

    // 0x18009c268: sub r9, rsi
    r9 = v6890;

    // 0x18009c26b: add rdx, rsi
    rdx = v6898;

    // 0x18009c272: mov rax, r10
    rax = v6563;

    // 0x18009c275: mov rsi, r8
    rsi = v6922;

    // 0x18009c278: sub rsi, rdi
    rsi = v6952;

    // 0x18009c27b: sub r9, rdi
    r9 = v6930;

    // 0x18009c27e: add rdx, rdi
    rdx = v6938;

    // 0x18009c281: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5842;

    // 0x18009c289: mov rdi, r9
    rdi = v6962;

    // 0x18009c28c: sub rdi, rsi
    rdi = v6984;

    // 0x18009c28f: add rdx, rsi
    rdx = v6970;

    // 0x18009c29a: add rdx, rdi
    rdx = v6994;

    // 0x18009c2c0: mov r9, qword ptr [rbp - 0x128]
    r9 = v3002;

    // 0x18009c2c7: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4369;

    // 0x18009c2ce: sub r9, r10
    r9 = t12;

    // 0x18009c2d5: mov r8, qword ptr [rbp - 0x130]
    r8 = v3015;

    // 0x18009c2df: sub r8, r15
    r8 = v7066;

    // 0x18009c2e6: add r8, r15
    r8 = v7060;

    // 0x18009c2e9: add r10, r8
    r10 = v7050;

    // 0x18009c2ec: sub r9, r8
    r9 = v7052;

    // 0x18009c2ef: mov rdi, r9
    rdi = v7102;

    // 0x18009c2f6: add r10, rdi
    r10 = v7094;

    // 0x18009c2f9: add r8, rdi
    r8 = v7112;

    // 0x18009c2fc: sub r9, rdi
    r9 = v7102;

    // 0x18009c302: mov rdi, r8
    rdi = v7140;

    // 0x18009c309: add r10, rdi
    r10 = v7116;

    // 0x18009c30c: sub r9, rdi
    r9 = v7132;

    // 0x18009c30f: sub r8, rdi
    r8 = v7140;

    // 0x18009c316: add r10, r9
    r10 = v7154;

    // 0x18009c319: sub r8, r9
    r8 = v7170;

    // 0x18009c320: add r8, r10
    r8 = v7182;

    // 0x18009c323: mov r13, rbx
    r13 = v6804;

    // 0x18009c337: mov r12, qword ptr [rbp - 0x60]
    r12 = v4540;

    // 0x18009c33e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3041;

    // 0x18009c35c: add rdi, rsi
    rdi = v7254;

    // 0x18009c363: mov rbx, r11
    rbx = v6493;

    // 0x18009c366: sub rsi, rdi
    rsi = v7044;

    // 0x18009c373: add r8, rsi
    r8 = v7278;

    // 0x18009c376: mov r11, r14
    r11 = v6908;

    // 0x18009c37d: or r11, rbx
    r11 = v7268;

    // 0x18009c384: add r9, r11
    r9 = v7227;

    // 0x18009c387: mov r15, qword ptr [rbp - 0x100]
    r15 = v4211;

    // 0x18009c39e: mov r14, rax
    r14 = v6950;

    // 0x18009c3a5: sub r10, rbx
    r10 = v7246;

    // 0x18009c3a8: sub r10, r11
    r10 = v7339;

    // 0x18009c3b8: mov r12, rcx
    r12 = v6978;

    // 0x18009c3c2: sub r11, rbx
    r11 = v7370;

    // 0x18009c3c5: sub r11, r10
    r11 = v7378;

    // 0x18009c3da: add rbx, r9
    rbx = v7305;

    // 0x18009c3dd: add rbx, r10
    rbx = v7408;

    // 0x18009c3ed: add rax, r15
    rax = v7426;

    // 0x18009c3f7: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4746;

    // 0x18009c3fe: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5913;

    // 0x18009c416: mov r10, r9
    r10 = v7475;

    // 0x18009c42a: add r9, rax
    r9 = v7487;

    // 0x18009c434: sub rsi, r8
    rsi = v7270;

    // 0x18009c441: add rax, rsi
    rax = v7526;

    // 0x18009c448: sub rsi, rax
    rsi = v7518;

    // 0x18009c455: add r9, rsi
    r9 = v7548;

    // 0x18009c45c: sub rsi, r9
    rsi = v7540;

    // 0x18009c469: add r10, rsi
    r10 = v7570;

    // 0x18009c471: sub rsi, r10
    rsi = v7562;

    // 0x18009c47e: add r11, rsi
    r11 = v7592;

    // 0x18009c486: add rdx, qword ptr [rbp - 0x68]
    rdx = v2818;

    // 0x18009c48a: add rdx, rdi
    rdx = v7606;

    // 0x18009c48d: add rdx, r8
    rdx = v7614;

    // 0x18009c490: add rdx, rax
    rdx = v7622;

    // 0x18009c493: add rdx, r9
    rdx = v7630;

    // 0x18009c496: add rdx, r10
    rdx = v7638;

    // 0x18009c499: add rdx, r11
    rdx = v7646;

    // 0x18009c4ad: mov r12, r13
    r12 = v7210;

    // 0x18009c4b7: pop rbp
    rbp = v2057;

    // 0x1803f7966: mov rsp, r12
    rsp = v7680;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6624;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6785;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7017;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7202;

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
    rax = v7434;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7724;

    // 0x18014a178: mov rax, rcx
    rax = v7722;

    // 0x18014a185: mov rsi, rcx
    rsi = v7722;

    // 0x18014a188: imul rsi, r11
    rsi = t13;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7830;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t14;

    // 0x18014a193: mov rcx, rsi
    rcx = v7830;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t15;

    // 0x18014a19a: shr rdx, cl
    rdx = t16;

    // 0x18014a19d: xor rdx, rsi
    rdx = t17;

    // 0x18014a1a0: imul rdx, r11
    rdx = t18;

    // 0x18014a1a4: xor rdx, rax
    rdx = t19;

    // 0x18014a1b1: imul rax, rdx
    rax = t20;

    // 0x18014a1bf: xor rcx, rax
    rcx = t21;

    // 0x18014a1d1: imul rdx, rax
    rdx = t22;

    // 0x18014a1df: xor rsi, rdx
    rsi = t23;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7885;

    // 0x18014a1ea: mov rax, r11
    rax = v7915;

    // 0x18014a1ed: mul r10
    rax = t24;
    rdx = t25;

    // 0x18014a1f0: div r8
    rax = t26;
    rdx = t27;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t28;
    *(uint8_t*)0x7fff001fee4e = t29;
    *(uint8_t*)0x7fff001fee4d = t30;
    *(uint8_t*)0x7fff001fee4c = t31;
    *(uint8_t*)0x7fff001fee4b = t32;
    *(uint8_t*)0x7fff001fee4a = t33;
    *(uint8_t*)0x7fff001fee49 = t34;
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
    *(uint8_t*)0x7fff001fee7f = t35;
    *(uint8_t*)0x7fff001fee7e = t36;
    *(uint8_t*)0x7fff001fee7d = t37;
    *(uint8_t*)0x7fff001fee7c = t38;
    *(uint8_t*)0x7fff001fee7b = t39;
    *(uint8_t*)0x7fff001fee7a = t40;
    *(uint8_t*)0x7fff001fee79 = t41;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t42;
    *(uint8_t*)0x7fff001fee26 = t43;
    *(uint8_t*)0x7fff001fee25 = t44;
    *(uint8_t*)0x7fff001fee24 = t45;
    *(uint8_t*)0x7fff001fee23 = t46;
    *(uint8_t*)0x7fff001fee22 = t47;
    *(uint8_t*)0x7fff001fee21 = t48;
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
    *(uint8_t*)0x7fff001feebf = t49;
    *(uint8_t*)0x7fff001feebe = t50;
    *(uint8_t*)0x7fff001feebd = t51;
    *(uint8_t*)0x7fff001feebc = t52;
    *(uint8_t*)0x7fff001feebb = t53;
    *(uint8_t*)0x7fff001feeba = t54;
    *(uint8_t*)0x7fff001feeb9 = t55;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t56;
    *(uint8_t*)0x7fff001feec6 = t57;
    *(uint8_t*)0x7fff001feec5 = t58;
    *(uint8_t*)0x7fff001feec4 = t59;
    *(uint8_t*)0x7fff001feec3 = t60;
    *(uint8_t*)0x7fff001feec2 = t61;
    *(uint8_t*)0x7fff001feec1 = t62;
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
    *(uint8_t*)0x7fff001feee7 = t63;
    *(uint8_t*)0x7fff001feee6 = t64;
    *(uint8_t*)0x7fff001feee5 = t65;
    *(uint8_t*)0x7fff001feee4 = t66;
    *(uint8_t*)0x7fff001feee3 = t67;
    *(uint8_t*)0x7fff001feee2 = t68;
    *(uint8_t*)0x7fff001feee1 = t69;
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
    *(uint8_t*)0x7fff001feeff = t70;
    *(uint8_t*)0x7fff001feefe = t71;
    *(uint8_t*)0x7fff001feefd = t72;
    *(uint8_t*)0x7fff001feefc = t73;
    *(uint8_t*)0x7fff001feefb = t74;
    *(uint8_t*)0x7fff001feefa = t75;
    *(uint8_t*)0x7fff001feef9 = t76;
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
    *(uint8_t*)0x7fff001fef0f = t77;
    *(uint8_t*)0x7fff001fef0e = t78;
    *(uint8_t*)0x7fff001fef0d = t79;
    *(uint8_t*)0x7fff001fef0c = t80;
    *(uint8_t*)0x7fff001fef0b = t81;
    *(uint8_t*)0x7fff001fef0a = t82;
    *(uint8_t*)0x7fff001fef09 = t83;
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
    *(uint8_t*)0x7fff001fef37 = t84;
    *(uint8_t*)0x7fff001fef36 = t85;
    *(uint8_t*)0x7fff001fef35 = t86;
    *(uint8_t*)0x7fff001fef34 = t87;
    *(uint8_t*)0x7fff001fef33 = t88;
    *(uint8_t*)0x7fff001fef32 = t89;
    *(uint8_t*)0x7fff001fef31 = t90;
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
    *(uint8_t*)0x7fff001fef67 = t91;
    *(uint8_t*)0x7fff001fef66 = t92;
    *(uint8_t*)0x7fff001fef65 = t93;
    *(uint8_t*)0x7fff001fef64 = t94;
    *(uint8_t*)0x7fff001fef63 = t95;
    *(uint8_t*)0x7fff001fef62 = t96;
    *(uint8_t*)0x7fff001fef61 = t97;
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
    *(uint8_t*)0x7fff001fef7f = t98;
    *(uint8_t*)0x7fff001fef7e = t99;
    *(uint8_t*)0x7fff001fef7d = t100;
    *(uint8_t*)0x7fff001fef7c = t101;
    *(uint8_t*)0x7fff001fef7b = t102;
    *(uint8_t*)0x7fff001fef7a = t103;
    *(uint8_t*)0x7fff001fef79 = t104;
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
    *(uint8_t*)0x7fff001fefbf = t105;
    *(uint8_t*)0x7fff001fefbe = t106;
    *(uint8_t*)0x7fff001fefbd = t107;
    *(uint8_t*)0x7fff001fefbc = t108;
    *(uint8_t*)0x7fff001fefbb = t109;
    *(uint8_t*)0x7fff001fefba = t110;
    *(uint8_t*)0x7fff001fefb9 = t111;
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

    // 0x1803b224e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813e98bc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813e98cd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18009b4d5: push rbp
    *(uint8_t*)0x7fff001fee37 = t105;
    *(uint8_t*)0x7fff001fee36 = t106;
    *(uint8_t*)0x7fff001fee35 = t107;
    *(uint8_t*)0x7fff001fee34 = t108;
    *(uint8_t*)0x7fff001fee33 = t109;
    *(uint8_t*)0x7fff001fee32 = t110;
    *(uint8_t*)0x7fff001fee31 = t111;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18009b4e4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xa0;
    *(uint8_t*)0x7fff001fedc6 = 0x61;
    *(uint8_t*)0x7fff001fedc5 = 0x77;
    *(uint8_t*)0x7fff001fedc4 = 0x3d;
    *(uint8_t*)0x7fff001fedc3 = 0xec;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xbc;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x18009b4ed: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t112;
    *(uint8_t*)0x7fff001fedf6 = t113;
    *(uint8_t*)0x7fff001fedf5 = t114;
    *(uint8_t*)0x7fff001fedf4 = t115;
    *(uint8_t*)0x7fff001fedf3 = t116;
    *(uint8_t*)0x7fff001fedf2 = t117;
    *(uint8_t*)0x7fff001fedf1 = t118;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x18009b4f6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x7f;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xb6;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x18009b4ff: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t119;
    *(uint8_t*)0x7fff001fed1e = t120;
    *(uint8_t*)0x7fff001fed1d = t121;
    *(uint8_t*)0x7fff001fed1c = t122;
    *(uint8_t*)0x7fff001fed1b = t123;
    *(uint8_t*)0x7fff001fed1a = t124;
    *(uint8_t*)0x7fff001fed19 = t125;
    *(uint64_t*)0x7fff001fed18 = v2831;

    // 0x18009b50e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t126;
    *(uint8_t*)0x7fff001fed16 = t127;
    *(uint8_t*)0x7fff001fed15 = t128;
    *(uint8_t*)0x7fff001fed14 = t129;
    *(uint8_t*)0x7fff001fed13 = t130;
    *(uint8_t*)0x7fff001fed12 = t131;
    *(uint8_t*)0x7fff001fed11 = t132;
    *(uint64_t*)0x7fff001fed10 = v2844;

    // 0x18009b539: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd5fb5b08e5a77a25;

    // 0x18009b53c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18009b54d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd5fb5b08e5a77a26;

    // 0x18009b561: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf07625c23a322926;

    // 0x18009b56b: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2921;

    // 0x18009b579: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf07625c23a322925;

    // 0x18009b57f: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18009b58d: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2959;

    // 0x18009b591: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x18009b5a8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t133;
    *(uint8_t*)0x7fff001fed2e = t134;
    *(uint8_t*)0x7fff001fed2d = t135;
    *(uint8_t*)0x7fff001fed2c = t136;
    *(uint8_t*)0x7fff001fed2b = t137;
    *(uint8_t*)0x7fff001fed2a = t138;
    *(uint8_t*)0x7fff001fed29 = t139;
    *(uint64_t*)0x7fff001fed28 = v2989;

    // 0x18009b5b7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t140;
    *(uint8_t*)0x7fff001fed0e = t141;
    *(uint8_t*)0x7fff001fed0d = t142;
    *(uint8_t*)0x7fff001fed0c = t143;
    *(uint8_t*)0x7fff001fed0b = t144;
    *(uint8_t*)0x7fff001fed0a = t145;
    *(uint8_t*)0x7fff001fed09 = t146;
    *(uint64_t*)0x7fff001fed08 = v3002;

    // 0x18009b5c6: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v3015;

    // 0x18009b5d5: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t147;
    *(uint8_t*)0x7fff001fed26 = t148;
    *(uint8_t*)0x7fff001fed25 = t149;
    *(uint8_t*)0x7fff001fed24 = t150;
    *(uint8_t*)0x7fff001fed23 = t151;
    *(uint8_t*)0x7fff001fed22 = t152;
    *(uint8_t*)0x7fff001fed21 = t153;
    *(uint64_t*)0x7fff001fed20 = v3028;

    // 0x18009b5e4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3041;

    // 0x18009b5f0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t154;
    *(uint8_t*)0x7fff001fee1e = t155;
    *(uint8_t*)0x7fff001fee1d = t156;
    *(uint8_t*)0x7fff001fee1c = t157;
    *(uint8_t*)0x7fff001fee1b = t158;
    *(uint8_t*)0x7fff001fee1a = t159;
    *(uint8_t*)0x7fff001fee19 = t160;
    *(uint64_t*)0x7fff001fee18 = v3054;

    // 0x18009b610: cmp r9d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18009b62b: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18009b67a: cmp r9, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18009b69b: cmp rdx, rbx
    *(bytes<0>*)<sym> = 0xa61c036ca34be2cc;

    // 0x18009b6b1: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v3067;

    // 0x18009b6be: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x18;

    // 0x18009b6d3: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18009b76e: mov qword ptr [rbx + rsi], rax
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x31;
    *(uint8_t*)0x19 = 0xfc;
    *(uint64_t*)0x18 = v3550;

    // 0x18009b7de: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7 = 0x6a;
    *(uint8_t*)0x6 = 0xb8;
    *(uint8_t*)0x5 = 0xf9;
    *(uint8_t*)0x4 = 0xd1;
    *(uint8_t*)0x3 = 0x8c;
    *(uint8_t*)0x2 = 0x4a;
    *(uint8_t*)0x1 = 0xae;
    *(uint64_t*)0x0 = v3672;

    // 0x18009b881: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x4d;
    *(uint8_t*)0x7fff001fed66 = 0xe8;
    *(uint8_t*)0x7fff001fed65 = 0x76;
    *(uint8_t*)0x7fff001fed64 = 0x7d;
    *(uint8_t*)0x7fff001fed63 = 0x39;
    *(uint8_t*)0x7fff001fed62 = 0xcd;
    *(uint8_t*)0x7fff001fed61 = 0x2c;
    *(uint64_t*)0x7fff001fed60 = v3852;

    // 0x18009b898: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x91;
    *(uint8_t*)0x7fff001fed56 = 0x8;
    *(uint8_t*)0x7fff001fed55 = 0xed;
    *(uint8_t*)0x7fff001fed54 = 0x21;
    *(uint8_t*)0x7fff001fed53 = 0x2e;
    *(uint8_t*)0x7fff001fed52 = 0xa5;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3891;

    // 0x18009b8bc: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x4e;
    *(uint8_t*)0x7fff001fed4e = 0xd7;
    *(uint8_t*)0x7fff001fed4d = 0x92;
    *(uint8_t*)0x7fff001fed4c = 0xc5;
    *(uint8_t*)0x7fff001fed4b = 0xf9;
    *(uint8_t*)0x7fff001fed4a = 0xe2;
    *(uint8_t*)0x7fff001fed49 = 0x53;
    *(uint64_t*)0x7fff001fed48 = v3931;

    // 0x18009b8e1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0xd4;
    *(uint8_t*)0x7fff001fed42 = 0x3c;
    *(uint8_t*)0x7fff001fed41 = 0x5d;
    *(uint64_t*)0x7fff001fed40 = v3972;

    // 0x18009b8f8: mov qword ptr [r9 + rsi], rax
    *(uint8_t*)0x18033100f = 0x0;
    *(uint8_t*)0x18033100e = 0x0;
    *(uint8_t*)0x18033100d = 0x0;
    *(uint8_t*)0x18033100c = 0x0;
    *(uint8_t*)0x18033100b = 0xd4;
    *(uint8_t*)0x18033100a = 0x3c;
    *(uint8_t*)0x180331009 = 0x5d;
    *(uint64_t*)0x180331008 = v3999;

    // 0x18009b9b9: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x65;
    *(uint8_t*)0x7fff001fed36 = 0x70;
    *(uint8_t*)0x7fff001fed35 = 0x19;
    *(uint8_t*)0x7fff001fed34 = 0x3;
    *(uint8_t*)0x7fff001fed33 = 0x9a;
    *(uint8_t*)0x7fff001fed32 = 0xaa;
    *(uint8_t*)0x7fff001fed31 = 0x11;
    *(uint64_t*)0x7fff001fed30 = v4211;

    // 0x18009b9d4: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4099;

    // 0x18009ba0c: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v3562;

    // 0x18009ba1d: mov qword ptr [r9 + rsi], rax
    *(uint8_t*)0x180331017 = 0x0;
    *(uint8_t*)0x180331016 = 0x0;
    *(uint8_t*)0x180331015 = 0x0;
    *(uint8_t*)0x180331014 = 0x0;
    *(uint8_t*)0x180331013 = 0x3f;
    *(uint8_t*)0x180331012 = 0x1e;
    *(uint8_t*)0x180331011 = 0xd9;
    *(uint64_t*)0x180331010 = v4330;

    // 0x18009ba37: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x6a;
    *(uint8_t*)0x7fff001fed3e = 0xb8;
    *(uint8_t*)0x7fff001fed3d = 0xf9;
    *(uint8_t*)0x7fff001fed3c = 0xd1;
    *(uint8_t*)0x7fff001fed3b = 0x8c;
    *(uint8_t*)0x7fff001fed3a = 0x4a;
    *(uint8_t*)0x7fff001fed39 = 0xae;
    *(uint64_t*)0x7fff001fed38 = v4369;

    // 0x18009bb16: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x5f;
    *(uint8_t*)0x7fff001fed76 = 0x9d;
    *(uint8_t*)0x7fff001fed75 = 0xbb;
    *(uint8_t*)0x7fff001fed74 = 0x49;
    *(uint8_t*)0x7fff001fed73 = 0x1e;
    *(uint8_t*)0x7fff001fed72 = 0x5e;
    *(uint8_t*)0x7fff001fed71 = 0x8a;
    *(uint64_t*)0x7fff001fed70 = v4612;

    // 0x18009bb82: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x87;
    *(uint8_t*)0x7fff001fed5e = 0x4a;
    *(uint8_t*)0x7fff001fed5d = 0xd8;
    *(uint8_t*)0x7fff001fed5c = 0x13;
    *(uint8_t*)0x7fff001fed5b = 0x7b;
    *(uint8_t*)0x7fff001fed5a = 0xc2;
    *(uint8_t*)0x7fff001fed59 = 0x8;
    *(uint64_t*)0x7fff001fed58 = v4746;

    // 0x18009bbab: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x18009bbef: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x1;
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x18009bc36: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd360be2c2409df3c;

    // 0x18009bc3c: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x18009bc4c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4993;

    // 0x18009bce0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x4a;
    *(uint8_t*)0x7fff001fed86 = 0xc2;
    *(uint8_t*)0x7fff001fed85 = 0x53;
    *(uint8_t*)0x7fff001fed84 = 0x39;
    *(uint8_t*)0x7fff001fed83 = 0x67;
    *(uint8_t*)0x7fff001fed82 = 0x19;
    *(uint8_t*)0x7fff001fed81 = 0xdf;
    *(uint64_t*)0x7fff001fed80 = v5164;

    // 0x18009bcfe: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x9c;
    *(uint8_t*)0x7fff001fed7e = 0xe6;
    *(uint8_t*)0x7fff001fed7d = 0xf4;
    *(uint8_t*)0x7fff001fed7c = 0xdb;
    *(uint8_t*)0x7fff001fed7b = 0x9f;
    *(uint8_t*)0x7fff001fed7a = 0x5c;
    *(uint8_t*)0x7fff001fed79 = 0x86;
    *(uint64_t*)0x7fff001fed78 = v5202;

    // 0x18009bd0c: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x62;
    *(uint8_t*)0x7fff001fedd6 = 0x91;
    *(uint8_t*)0x7fff001fedd5 = 0xab;
    *(uint8_t*)0x7fff001fedd4 = 0xeb;
    *(uint8_t*)0x7fff001fedd3 = 0x52;
    *(uint8_t*)0x7fff001fedd2 = 0xc5;
    *(uint8_t*)0x7fff001fedd1 = 0xd4;
    *(uint64_t*)0x7fff001fedd0 = v4540;

    // 0x18009bd18: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5241;

    // 0x18009bd7a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x39;
    *(uint8_t*)0x7fff001fed8e = 0x7e;
    *(uint8_t*)0x7fff001fed8d = 0x71;
    *(uint8_t*)0x7fff001fed8c = 0xd0;
    *(uint8_t*)0x7fff001fed8b = 0xe6;
    *(uint8_t*)0x7fff001fed8a = 0xb4;
    *(uint8_t*)0x7fff001fed89 = 0xc6;
    *(uint64_t*)0x7fff001fed88 = v5353;

    // 0x18009bd94: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5377;

    // 0x18009be4c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xf2;
    *(uint8_t*)0x7fff001fedae = 0xc6;
    *(uint8_t*)0x7fff001fedad = 0xb2;
    *(uint8_t*)0x7fff001fedac = 0xb5;
    *(uint8_t*)0x7fff001fedab = 0x5b;
    *(uint8_t*)0x7fff001fedaa = 0x5;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v5604;

    // 0x18009be8f: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xca;
    *(uint8_t*)0x7fff001feda6 = 0x88;
    *(uint8_t*)0x7fff001feda5 = 0x38;
    *(uint8_t*)0x7fff001feda4 = 0x6e;
    *(uint8_t*)0x7fff001feda3 = 0x4e;
    *(uint8_t*)0x7fff001feda2 = 0xf9;
    *(uint8_t*)0x7fff001feda1 = 0x7f;
    *(uint64_t*)0x7fff001feda0 = v5684;

    // 0x18009beb0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5723;

    // 0x18009bf00: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x36;
    *(uint8_t*)0x7fff001fedbe = 0x41;
    *(uint8_t*)0x7fff001fedbd = 0xe9;
    *(uint8_t*)0x7fff001fedbc = 0x1b;
    *(uint8_t*)0x7fff001fedbb = 0x71;
    *(uint8_t*)0x7fff001fedba = 0x18;
    *(uint8_t*)0x7fff001fedb9 = 0xbd;
    *(uint64_t*)0x7fff001fedb8 = v5818;

    // 0x18009bf15: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5842;

    // 0x18009bf48: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x5a;
    *(uint8_t*)0x7fff001fee06 = 0x35;
    *(uint8_t*)0x7fff001fee05 = 0x4d;
    *(uint8_t*)0x7fff001fee04 = 0xf0;
    *(uint8_t*)0x7fff001fee03 = 0x2b;
    *(uint8_t*)0x7fff001fee02 = 0x4;
    *(uint8_t*)0x7fff001fee01 = 0x1f;
    *(uint64_t*)0x7fff001fee00 = v5913;

    // 0x18009c034: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6183;

    // 0x18009c07f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x39752720111d2cd7;

    // 0x18009c0ec: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6297;

    // 0x18009c0f7: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0xd6;
    *(uint8_t*)0x7fff001fedfe = 0x32;
    *(uint8_t*)0x7fff001fedfd = 0x47;
    *(uint8_t*)0x7fff001fedfc = 0xae;
    *(uint8_t*)0x7fff001fedfb = 0xc;
    *(uint8_t*)0x7fff001fedfa = 0xf3;
    *(uint8_t*)0x7fff001fedf9 = 0x58;
    *(uint64_t*)0x7fff001fedf8 = v6438;

    // 0x18009c1c8: mov qword ptr [rcx], r14
    *(uint8_t*)0x7fff001fee47 = 0xd6;
    *(uint8_t*)0x7fff001fee46 = 0x32;
    *(uint8_t*)0x7fff001fee45 = 0x47;
    *(uint8_t*)0x7fff001fee44 = 0xae;
    *(uint8_t*)0x7fff001fee43 = 0xc;
    *(uint8_t*)0x7fff001fee42 = 0xf3;
    *(uint8_t*)0x7fff001fee41 = 0x58;
    *(uint64_t*)0x7fff001fee40 = v6438;

    // 0x18009c1cb: mov qword ptr [rcx + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6624;

    // 0x18009c1fd: mov qword ptr [rcx + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t161;
    *(uint8_t*)0x7fff001feebe = t162;
    *(uint8_t*)0x7fff001feebd = t163;
    *(uint8_t*)0x7fff001feebc = t164;
    *(uint8_t*)0x7fff001feebb = t165;
    *(uint8_t*)0x7fff001feeba = t166;
    *(uint8_t*)0x7fff001feeb9 = t167;
    *(uint64_t*)0x7fff001feeb8 = v6785;

    // 0x18009c296: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6613;

    // 0x18009c29d: mov qword ptr [rbx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0xd4;
    *(uint8_t*)0x7fff001feec2 = 0x3c;
    *(uint8_t*)0x7fff001feec1 = 0x5d;
    *(uint64_t*)0x7fff001feec0 = v7017;

    // 0x18009c326: mov qword ptr [rbx + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = 0x6a;
    *(uint8_t*)0x7fff001fef0e = 0xb8;
    *(uint8_t*)0x7fff001fef0d = 0xf9;
    *(uint8_t*)0x7fff001fef0c = 0xd1;
    *(uint8_t*)0x7fff001fef0b = 0x8c;
    *(uint8_t*)0x7fff001fef0a = 0x4a;
    *(uint8_t*)0x7fff001fef09 = 0xae;
    *(uint64_t*)0x7fff001fef08 = v7202;

    // 0x18009c3f0: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0xb6;
    *(uint8_t*)0x7fff001fefb1 = 0x46;
    *(uint64_t*)0x7fff001fefb0 = v7434;

    // 0x18009c42d: mov qword ptr [r13 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = 0x84;
    *(uint8_t*)0x7fff001fefde = 0xa3;
    *(uint8_t*)0x7fff001fefdd = 0x91;
    *(uint8_t*)0x7fff001fefdc = 0x63;
    *(uint8_t*)0x7fff001fefdb = 0xe6;
    *(uint8_t*)0x7fff001fefda = 0x7d;
    *(uint8_t*)0x7fff001fefd9 = 0x67;
    *(uint64_t*)0x7fff001fefd8 = v7499;

    // 0x1803f7969: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x1803f796e;

    // 0x1803f7976: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x79;
    *(uint64_t*)0x7fff001feff8 = 0x1803f797b;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t168;
    *(uint8_t*)0x7fff001feff6 = t169;
    *(uint8_t*)0x7fff001feff5 = t170;
    *(uint8_t*)0x7fff001feff4 = t171;
    *(uint8_t*)0x7fff001feff3 = t172;
    *(uint8_t*)0x7fff001feff2 = t173;
    *(uint8_t*)0x7fff001feff1 = t174;
    *(uint64_t*)0x7fff001feff0 = v7750;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t175;
    *(uint8_t*)0x7fff001fefee = t176;
    *(uint8_t*)0x7fff001fefed = t177;
    *(uint8_t*)0x7fff001fefec = t178;
    *(uint8_t*)0x7fff001fefeb = t179;
    *(uint8_t*)0x7fff001fefea = t180;
    *(uint8_t*)0x7fff001fefe9 = t181;
    *(uint64_t*)0x7fff001fefe8 = v7708;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t182;
    *(uint8_t*)0x7fff001fefe6 = t183;
    *(uint8_t*)0x7fff001fefe5 = t184;
    *(uint8_t*)0x7fff001fefe4 = t185;
    *(uint8_t*)0x7fff001fefe3 = t186;
    *(uint8_t*)0x7fff001fefe2 = t187;
    *(uint8_t*)0x7fff001fefe1 = t188;
    *(uint64_t*)0x7fff001fefe0 = v7742;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7736;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t189;
```
