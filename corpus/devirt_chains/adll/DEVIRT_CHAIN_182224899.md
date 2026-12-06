# Devirtualized pseudocode — chain adll_182224899

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182224899` |
| seed | `0xd44260cf139429fc` |
| insns_emulated | `970` |
| expected_insns | `879` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 860 |
| raw mem_writes | 1146 |
| stmts after lifting | 2006 |
| constant-only writes before fold | 1365 |
| constant-only writes after fold  | 1365 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 665 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xce75d32110c157df
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2933 - v2870)
    t2 = (v3626 - v2805)
    t3 = (v3956 - v3958)
    t4 = (v3960 - v3920)
    t5 = (v4016 + v4008)
    t6 = (v3920 + v3958)
    t7 = (v5969 - v5967)
    t8 = (v5971 - v5960)
    t9 = (v5989 + v5979)
   t10 = (v6275 + v6269)
   t11 = (v6328 - v6326)
   t12 = (v6360 - v6326)
   t13 = (v6466 - v5967)
   t14 = (v6468 - v6459)
   t15 = (v6486 + v6484)
   t16 = (v6496 + v6510)
   t17 = (v6664 - v6666)
   t18 = (v6668 + v6676)
   t19 = (v6887 - v6889)
   t20 = (v6911 - v6903)
   t21 = (v6941 - v6903)
   t22 = extract<63:56>(v2056)
   t23 = extract<55:48>(v2056)
   t24 = extract<47:40>(v2056)
   t25 = extract<39:32>(v2056)
   t26 = extract<31:24>(v2056)
   t27 = extract<23:16>(v2056)
   t28 = extract<15:8>(v2056)
   t29 = extract<63:56>(v2055)
   t30 = extract<55:48>(v2055)
   t31 = extract<47:40>(v2055)
   t32 = extract<39:32>(v2055)
   t33 = extract<31:24>(v2055)
   t34 = extract<23:16>(v2055)
   t35 = extract<15:8>(v2055)
   t36 = extract<63:56>(v2049)
   t37 = extract<55:48>(v2049)
   t38 = extract<47:40>(v2049)
   t39 = extract<39:32>(v2049)
   t40 = extract<31:24>(v2049)
   t41 = extract<23:16>(v2049)
   t42 = extract<15:8>(v2049)
   t43 = extract<63:56>(v2053)
   t44 = extract<55:48>(v2053)
   t45 = extract<47:40>(v2053)
   t46 = extract<39:32>(v2053)
   t47 = extract<31:24>(v2053)
   t48 = extract<23:16>(v2053)
   t49 = extract<15:8>(v2053)
   t50 = extract<63:56>(v2054)
   t51 = extract<55:48>(v2054)
   t52 = extract<47:40>(v2054)
   t53 = extract<39:32>(v2054)
   t54 = extract<31:24>(v2054)
   t55 = extract<23:16>(v2054)
   t56 = extract<15:8>(v2054)
   t57 = extract<63:56>(v2050)
   t58 = extract<55:48>(v2050)
   t59 = extract<47:40>(v2050)
   t60 = extract<39:32>(v2050)
   t61 = extract<31:24>(v2050)
   t62 = extract<23:16>(v2050)
   t63 = extract<15:8>(v2050)
   t64 = extract<63:56>(v2059)
   t65 = extract<55:48>(v2059)
   t66 = extract<47:40>(v2059)
   t67 = extract<39:32>(v2059)
   t68 = extract<31:24>(v2059)
   t69 = extract<23:16>(v2059)
   t70 = extract<15:8>(v2059)
   t71 = extract<63:56>(v2058)
   t72 = extract<55:48>(v2058)
   t73 = extract<47:40>(v2058)
   t74 = extract<39:32>(v2058)
   t75 = extract<31:24>(v2058)
   t76 = extract<23:16>(v2058)
   t77 = extract<15:8>(v2058)
   t78 = extract<63:56>(v2057)
   t79 = extract<55:48>(v2057)
   t80 = extract<47:40>(v2057)
   t81 = extract<39:32>(v2057)
   t82 = extract<31:24>(v2057)
   t83 = extract<23:16>(v2057)
   t84 = extract<15:8>(v2057)
   t85 = extract<63:56>(v2048)
   t86 = extract<55:48>(v2048)
   t87 = extract<47:40>(v2048)
   t88 = extract<39:32>(v2048)
   t89 = extract<31:24>(v2048)
   t90 = extract<23:16>(v2048)
   t91 = extract<15:8>(v2048)
   t92 = extract<63:56>(v2051)
   t93 = extract<55:48>(v2051)
   t94 = extract<47:40>(v2051)
   t95 = extract<39:32>(v2051)
   t96 = extract<31:24>(v2051)
   t97 = extract<23:16>(v2051)
   t98 = extract<15:8>(v2051)
   t99 = extract<63:56>(v2805)
  t100 = extract<55:48>(v2805)
  t101 = extract<47:40>(v2805)
  t102 = extract<39:32>(v2805)
  t103 = extract<31:24>(v2805)
  t104 = extract<23:16>(v2805)
  t105 = extract<15:8>(v2805)
  t106 = extract<63:56>(v2831)
  t107 = extract<55:48>(v2831)
  t108 = extract<47:40>(v2831)
  t109 = extract<39:32>(v2831)
  t110 = extract<31:24>(v2831)
  t111 = extract<23:16>(v2831)
  t112 = extract<15:8>(v2831)
  t113 = extract<63:56>(v2844)
  t114 = extract<55:48>(v2844)
  t115 = extract<47:40>(v2844)
  t116 = extract<39:32>(v2844)
  t117 = extract<31:24>(v2844)
  t118 = extract<23:16>(v2844)
  t119 = extract<15:8>(v2844)
  t120 = extract<63:56>(v2857)
  t121 = extract<55:48>(v2857)
  t122 = extract<47:40>(v2857)
  t123 = extract<39:32>(v2857)
  t124 = extract<31:24>(v2857)
  t125 = extract<23:16>(v2857)
  t126 = extract<15:8>(v2857)
  t127 = extract<63:56>(v2870)
  t128 = extract<55:48>(v2870)
  t129 = extract<47:40>(v2870)
  t130 = extract<39:32>(v2870)
  t131 = extract<31:24>(v2870)
  t132 = extract<23:16>(v2870)
  t133 = extract<15:8>(v2870)
  t134 = extract<63:56>(v2949)
  t135 = extract<55:48>(v2949)
  t136 = extract<47:40>(v2949)
  t137 = extract<39:32>(v2949)
  t138 = extract<31:24>(v2949)
  t139 = extract<23:16>(v2949)
  t140 = extract<15:8>(v2949)
  t141 = extract<63:56>(v2962)
  t142 = extract<55:48>(v2962)
  t143 = extract<47:40>(v2962)
  t144 = extract<39:32>(v2962)
  t145 = extract<31:24>(v2962)
  t146 = extract<23:16>(v2962)
  t147 = extract<15:8>(v2962)
  t148 = extract<63:56>(v2975)
  t149 = extract<55:48>(v2975)
  t150 = extract<47:40>(v2975)
  t151 = extract<39:32>(v2975)
  t152 = extract<31:24>(v2975)
  t153 = extract<23:16>(v2975)
  t154 = extract<15:8>(v2975)
  t155 = extract<63:56>(v2988)
  t156 = extract<55:48>(v2988)
  t157 = extract<47:40>(v2988)
  t158 = extract<39:32>(v2988)
  t159 = extract<31:24>(v2988)
  t160 = extract<23:16>(v2988)
  t161 = extract<15:8>(v2988)
  t162 = extract<63:56>(v3014)
  t163 = extract<55:48>(v3014)
  t164 = extract<47:40>(v3014)
  t165 = extract<39:32>(v3014)
  t166 = extract<31:24>(v3014)
  t167 = extract<23:16>(v3014)
  t168 = extract<15:8>(v3014)
  t169 = extract<63:56>(v3027)
  t170 = extract<55:48>(v3027)
  t171 = extract<47:40>(v3027)
  t172 = extract<39:32>(v3027)
  t173 = extract<31:24>(v3027)
  t174 = extract<23:16>(v3027)
  t175 = extract<15:8>(v3027)
  t176 = extract<63:56>(v4046)
  t177 = extract<55:48>(v4046)
  t178 = extract<47:40>(v4046)
  t179 = extract<39:32>(v4046)
  t180 = extract<31:24>(v4046)
  t181 = extract<23:16>(v4046)
  t182 = extract<15:8>(v4046)
  t183 = extract<63:56>(v6283)
  t184 = extract<55:48>(v6283)
  t185 = extract<47:40>(v6283)
  t186 = extract<39:32>(v6283)
  t187 = extract<31:24>(v6283)
  t188 = extract<23:16>(v6283)
  t189 = extract<15:8>(v6283)
  t190 = extract<63:56>(v6518)
  t191 = extract<55:48>(v6518)
  t192 = extract<47:40>(v6518)
  t193 = extract<39:32>(v6518)
  t194 = extract<31:24>(v6518)
  t195 = extract<23:16>(v6518)
  t196 = extract<15:8>(v6518)
  t197 = extract<63:56>(v7349)
  t198 = extract<55:48>(v7349)
  t199 = extract<47:40>(v7349)
  t200 = extract<39:32>(v7349)
  t201 = extract<31:24>(v7349)
  t202 = extract<23:16>(v7349)
  t203 = extract<15:8>(v7349)
  t204 = extract<63:56>(v7339)
  t205 = extract<55:48>(v7339)
  t206 = extract<47:40>(v7339)
  t207 = extract<39:32>(v7339)
  t208 = extract<31:24>(v7339)
  t209 = extract<23:16>(v7339)
  t210 = extract<15:8>(v7339)
  t211 = extract<63:56>(v7305)
  t212 = extract<55:48>(v7305)
  t213 = extract<47:40>(v7305)
  t214 = extract<39:32>(v7305)
  t215 = extract<31:24>(v7305)
  t216 = extract<23:16>(v7305)
  t217 = extract<15:8>(v7305)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x182291e67: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822692f3: mov rbp, rsp
    rbp = v2770;

    // 0x1822692fd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x182269308: mov r10, qword ptr [r12 + 8]
    r10 = v2056;

    // 0x18226931a: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x182269326: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x182269332: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x18226933b: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x182269347: mov rcx, r12
    rcx = v2673;

    // 0x182269351: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x182269385: mov rax, rdx
    rax = v2931;

    // 0x182269388: mov rbx, rdx
    rbx = v2931;

    // 0x18226938b: sub rax, rdi
    rax = t1;

    // 0x182269392: mov rdx, qword ptr [rcx + 0x68]
    rdx = v2050;

    // 0x18226939d: mov rdx, qword ptr [rcx + 0xd8]
    rdx = v2059;

    // 0x1822693ab: mov rdx, qword ptr [rcx + 0x118]
    rdx = v2058;

    // 0x1822693b9: mov rdx, qword ptr [rcx + 0x130]
    rdx = v2057;

    // 0x1822693c7: mov rdx, qword ptr [rcx + 0x148]
    rdx = v2484;

    // 0x1822693d5: mov rdx, qword ptr [rcx + 0x160]
    rdx = v2048;

    // 0x1822693e3: mov rdx, qword ptr [rcx + 0x168]
    rdx = v2051;

    // 0x1822693f1: mov rdx, qword ptr [rcx + 0x188]
    rdx = v2598;

    // 0x1822693fc: mov rsi, qword ptr [rcx + 0x190]
    rsi = v2652;

    // 0x182269407: mov rax, r11
    rax = v3055;

    // 0x18226942a: or rax, rdx
    rax = v3070;

    // 0x18226945c: mov rdi, r11
    rdi = v3055;

    // 0x182269465: mov rdx, r11
    rdx = v3055;

    // 0x182269476: or rdx, rcx
    rdx = v3151;

    // 0x182269480: mov rcx, rbx
    rcx = v2935;

    // 0x182269486: add rax, rdx
    rax = v3100;

    // 0x182269489: sub rcx, rdx
    rcx = v3211;

    // 0x1822694ca: add rdi, r8
    rdi = v3281;

    // 0x182269510: add rcx, rdx
    rcx = v3354;

    // 0x182269545: mov rax, rbx
    rax = v2935;

    // 0x18226954b: sub rax, rcx
    rax = v3427;

    // 0x182269561: add r15, rcx
    r15 = v3461;

    // 0x182269568: add r15, rdx
    r15 = v3469;

    // 0x182269588: mov r8, rcx
    r8 = v3491;

    // 0x18226959f: mov rdx, rcx
    rdx = v3530;

    // 0x1822695d7: add r13, rax
    r13 = v3553;

    // 0x1822695f7: mov rcx, rbx
    rcx = v2935;

    // 0x1822695fa: sub rcx, r10
    rcx = t2;

    // 0x18226961d: add rdx, rcx
    rdx = v3657;

    // 0x18226963a: mov r8, rdx
    r8 = v3716;

    // 0x182269651: sub rcx, rax
    rcx = v3740;

    // 0x182269664: mov rbx, rsi
    rbx = v3053;

    // 0x18226966e: add r13, rax
    r13 = v3766;

    // 0x182269675: add r13, rdx
    r13 = v3787;

    // 0x1822696a6: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3040;

    // 0x1822696ad: sub rcx, rdx
    rcx = v3849;

    // 0x1822696bd: add rdx, rax
    rdx = v3809;

    // 0x1822696cd: mov rsi, r9
    rsi = v2929;

    // 0x1822696d4: add rax, r8
    rax = v3885;

    // 0x18226970c: mov rax, r9
    rax = v3954;

    // 0x18226970f: mov r8, qword ptr [rbp - 0x20]
    r8 = v2857;

    // 0x182269713: sub rax, r8
    rax = t3;

    // 0x182269716: mov r10, rsi
    r10 = v3893;

    // 0x182269729: sub rax, rdi
    rax = t4;

    // 0x18226972c: sub rax, rcx
    rax = v4000;

    // 0x182269739: add rdx, rax
    rdx = t5;

    // 0x18226973c: add rdi, r8
    rdi = t6;

    // 0x18226973f: add rdi, rcx
    rdi = v4026;

    // 0x182269746: add rdi, rdx
    rdi = v4034;

    // 0x182269777: mov rdx, r11
    rdx = v3055;

    // 0x18226977a: xor rdx, r8
    rdx = v4100;

    // 0x182269781: mov rcx, rdx
    rcx = v4111;

    // 0x182269788: mov rax, rdx
    rax = v4111;

    // 0x18226979f: mov r9, r11
    r9 = v3055;

    // 0x1822697a2: xor r9, rsi
    r9 = v4147;

    // 0x1822697a9: mov rcx, r9
    rcx = v4158;

    // 0x1822697b0: mov rdx, r9
    rdx = v4158;

    // 0x1822697d2: mov r10, r11
    r10 = v3055;

    // 0x1822697d5: xor r10, rsi
    r10 = v4209;

    // 0x1822697dc: mov rcx, r10
    rcx = v4220;

    // 0x1822697e3: mov r9, r10
    r9 = v4220;

    // 0x18226981b: mov r9, r11
    r9 = v3055;

    // 0x18226981e: xor r9, rdx
    r9 = v4286;

    // 0x182269825: mov rcx, r9
    rcx = v4297;

    // 0x18226982c: mov r10, r9
    r10 = v4297;

    // 0x182269868: mov r9, r11
    r9 = v3055;

    // 0x18226986b: xor r9, rsi
    r9 = v4384;

    // 0x182269872: mov rcx, r9
    rcx = v4395;

    // 0x182269879: mov r10, r9
    r10 = v4395;

    // 0x182269883: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2805;

    // 0x182269887: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3366;

    // 0x18226988b: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3636;

    // 0x1822698af: mov r9, rcx
    r9 = v4476;

    // 0x1822698bc: mov rsi, r11
    rsi = v3055;

    // 0x1822698bf: xor rsi, rax
    rsi = v4480;

    // 0x1822698c6: mov rcx, rsi
    rcx = v4491;

    // 0x1822698cd: mov rdi, rsi
    rdi = v4491;

    // 0x1822698da: mov r10, r9
    r10 = v4520;

    // 0x1822698f5: mov rsi, r11
    rsi = v3055;

    // 0x1822698f8: xor rsi, rdx
    rsi = v4551;

    // 0x1822698ff: mov rcx, rsi
    rcx = v4562;

    // 0x182269906: mov rax, rsi
    rax = v4562;

    // 0x182269931: mov rdi, r11
    rdi = v3055;

    // 0x182269934: xor rdi, rsi
    rdi = v4618;

    // 0x18226993b: mov rcx, rdi
    rcx = v4629;

    // 0x182269942: mov r9, rdi
    r9 = v4629;

    // 0x182269949: shr r9, cl
    r9 = v4644;

    // 0x182269986: sub rdi, r8
    rdi = v4722;

    // 0x18226999d: mov r9, r11
    r9 = v3055;

    // 0x1822699a0: xor r9, rsi
    r9 = v4745;

    // 0x1822699a7: mov rcx, r9
    rcx = v4756;

    // 0x1822699ae: mov r10, r9
    r10 = v4756;

    // 0x1822699c2: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3676;

    // 0x1822699e9: mov r9, rdx
    r9 = v4842;

    // 0x1822699f6: xor r11, rdx
    r11 = v4846;

    // 0x1822699fd: mov rcx, r11
    rcx = v4855;

    // 0x182269a04: mov rsi, r11
    rsi = v4855;

    // 0x182269a23: add rdi, r8
    rdi = v4685;

    // 0x182269a26: sub rsi, rdi
    rsi = v4915;

    // 0x182269a3a: add r14, rdi
    r14 = v4922;

    // 0x182269a47: mov r9, qword ptr [rbp - 0x78]
    r9 = v2818;

    // 0x182269a4b: mov rsi, r9
    rsi = v4962;

    // 0x182269a55: mov rcx, rsi
    rcx = v4973;

    // 0x182269a5c: mov rax, rsi
    rax = v4973;

    // 0x182269a73: mov r8, r9
    r8 = v4962;

    // 0x182269a7d: mov rcx, r8
    rcx = v5020;

    // 0x182269a84: mov rsi, r8
    rsi = v5020;

    // 0x182269aa6: mov rdi, r9
    rdi = v4962;

    // 0x182269ab0: mov rcx, rdi
    rcx = v5082;

    // 0x182269ab7: mov r8, rdi
    r8 = v5082;

    // 0x182269af2: mov rdi, r9
    rdi = v4962;

    // 0x182269afc: mov rcx, rdi
    rcx = v5165;

    // 0x182269b03: mov r8, rdi
    r8 = v5165;

    // 0x182269b24: mov r15, qword ptr [rbp - 0x38]
    r15 = v3893;

    // 0x182269b38: sub r11, r14
    r11 = v5232;

    // 0x182269b53: mov r8, rsi
    r8 = v5273;

    // 0x182269b64: mov rsi, r9
    rsi = v4962;

    // 0x182269b6e: mov rcx, rsi
    rcx = v5292;

    // 0x182269b75: mov rdi, rsi
    rdi = v5292;

    // 0x182269b89: mov r10, qword ptr [rbp - 0x58]
    r10 = v3899;

    // 0x182269b94: mov rbx, r8
    rbx = v5336;

    // 0x182269ba9: mov rsi, rdi
    rsi = v5367;

    // 0x182269bac: sub rsi, r14
    rsi = v5385;

    // 0x182269baf: sub rsi, r11
    rsi = v5387;

    // 0x182269bbc: mov rax, r9
    rax = v4962;

    // 0x182269bc6: mov rcx, r9
    rcx = v5414;

    // 0x182269bcd: mov rdx, r9
    rdx = v5414;

    // 0x182269bf5: mov r8, rax
    r8 = v5405;

    // 0x182269bff: mov rcx, r8
    rcx = v5475;

    // 0x182269c06: mov r9, r8
    r9 = v5475;

    // 0x182269c24: mov r8, rax
    r8 = v5405;

    // 0x182269c2e: mov rcx, r8
    rcx = v5533;

    // 0x182269c35: mov r10, r8
    r10 = v5533;

    // 0x182269c70: mov r9, rax
    r9 = v5405;

    // 0x182269c73: mov r15, rax
    r15 = v5405;

    // 0x182269c7d: mov rcx, r9
    rcx = v5618;

    // 0x182269c84: mov r10, r9
    r10 = v5618;

    // 0x182269ca9: mov rax, qword ptr [rbp - 0x10]
    rax = v3716;

    // 0x182269cba: add rsi, r14
    rsi = v4952;

    // 0x182269cc7: sub r10, rsi
    r10 = v5710;

    // 0x182269cdf: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3981;

    // 0x182269ce3: mov r8, qword ptr [rbp - 0x20]
    r8 = v2857;

    // 0x182269ce7: mov rcx, qword ptr [rcx + r8]
    rcx = v4426;

    // 0x182269cf9: mov r8, qword ptr [rbp - 0x48]
    r8 = v4046;

    // 0x182269d0c: mov r8, qword ptr [rbp - 0x40]
    r8 = v4353;

    // 0x182269d2d: mov rcx, r15
    rcx = v5813;

    // 0x182269d34: mov r13, r15
    r13 = v5813;

    // 0x182269d3b: shr r13, cl
    r13 = v5828;

    // 0x182269d4b: sub r13, r14
    r13 = v5860;

    // 0x182269d4e: sub r13, r11
    r13 = v5867;

    // 0x182269d51: sub r13, rdi
    r13 = v5875;

    // 0x182269d54: sub r13, r10
    r13 = v5883;

    // 0x182269d64: add rsi, qword ptr [rbp - 0x88]
    rsi = v2792;

    // 0x182269d6b: add rsi, r10
    rsi = v5909;

    // 0x182269d7f: add rcx, rax
    rcx = v5927;

    // 0x182269d93: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3001;

    // 0x182269d9a: mov rax, qword ptr [rbp - 0x30]
    rax = v2805;

    // 0x182269d9e: sub rax, rsi
    rax = t7;

    // 0x182269da1: sub rax, rcx
    rax = t8;

    // 0x182269da4: mov r12, rcx
    r12 = v5960;

    // 0x182269db1: add r14, rax
    r14 = t9;

    // 0x182269dbe: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4520;

    // 0x182269dd3: add rcx, r10
    rcx = v6007;

    // 0x182269ddf: sub r10, rcx
    r10 = v6003;

    // 0x182269dec: add rax, r10
    rax = v6040;

    // 0x182269def: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4886;

    // 0x182269dfb: sub r10, rax
    r10 = v6032;

    // 0x182269e08: add rax, r10
    rax = v6075;

    // 0x182269e0b: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5242;

    // 0x182269e1d: sub r10, rax
    r10 = v6067;

    // 0x182269e2a: add rax, r10
    rax = v6110;

    // 0x182269e2d: mov r15, qword ptr [rbp - 0x38]
    r15 = v5336;

    // 0x182269e3c: sub r10, rax
    r10 = v6102;

    // 0x182269e49: add rcx, r10
    rcx = v6145;

    // 0x182269e4c: mov rax, qword ptr [rbp - 0xb8]
    rax = v5720;

    // 0x182269e5e: sub r10, rcx
    r10 = v6137;

    // 0x182269e6b: add rcx, r10
    rcx = v6180;

    // 0x182269e79: or r9, rax
    r9 = v6155;

    // 0x182269e9b: or r10, r9
    r10 = v6260;

    // 0x182269e9e: imul r14, r10
    r14 = v5991;

    // 0x182269eaf: add rbx, r14
    rbx = t10;

    // 0x182269eb2: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x182269eb9: mov rax, qword ptr [rbp - 0x10]
    rax = v5939;

    // 0x182269ecb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2818;

    // 0x182269ecf: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2844;

    // 0x182269ed6: sub rdi, rcx
    rdi = t11;

    // 0x182269ee3: mov rbx, r14
    rbx = v6347;

    // 0x182269eea: mov rax, qword ptr [rbp - 0x100]
    rax = v2962;

    // 0x182269ef1: sub rax, rcx
    rax = t12;

    // 0x182269ef4: sub rax, rbx
    rax = v6362;

    // 0x182269efb: add rax, rbx
    rax = v6356;

    // 0x182269efe: add rcx, rax
    rcx = v6326;

    // 0x182269f01: sub rdi, rax
    rdi = v6330;

    // 0x182269f08: add rcx, rdi
    rcx = v6390;

    // 0x182269f0b: add rdi, rax
    rdi = v6382;

    // 0x182269f15: add rdi, rcx
    rdi = v6410;

    // 0x182269f2b: mov rax, qword ptr [rbp - 0x108]
    rax = v2870;

    // 0x182269f32: sub rax, rsi
    rax = t13;

    // 0x182269f35: sub rax, rbx
    rax = t14;

    // 0x182269f38: mov rdi, rax
    rdi = v6476;

    // 0x182269f45: add rax, rdi
    rax = t15;

    // 0x182269f48: imul rax, r10
    rax = v6488;

    // 0x182269f5c: add rax, r10
    rax = t16;

    // 0x182269f64: mov rax, qword ptr [rbp - 0x118]
    rax = v2949;

    // 0x182269f6b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5772;

    // 0x182269f6f: sub rax, rcx
    rax = v6537;

    // 0x182269f72: mov rdi, r14
    rdi = v6347;

    // 0x182269f79: sub r10, rcx
    r10 = v6510;

    // 0x182269f80: sub r10, rdi
    r10 = v6555;

    // 0x182269f87: add rdi, r10
    rdi = v6573;

    // 0x182269f8a: sub rax, rdi
    rax = v6541;

    // 0x182269f8d: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2975;

    // 0x182269f94: sub rdi, rbx
    rdi = v6593;

    // 0x182269f97: add rbx, r10
    rbx = v6573;

    // 0x182269f9a: sub rdi, r10
    rdi = v6595;

    // 0x182269fa1: mov rsi, r15
    rsi = v6120;

    // 0x182269fa4: add rbx, rax
    rbx = v6619;

    // 0x182269fa7: sub rdi, rax
    rdi = v6611;

    // 0x182269fae: add rdi, rbx
    rdi = v6625;

    // 0x182269fb6: mov rax, qword ptr [rbp - 0x128]
    rax = v3014;

    // 0x182269fbd: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3491;

    // 0x182269fc4: sub rax, rdx
    rax = t17;

    // 0x182269fd1: add rax, rdi
    rax = t18;

    // 0x182269fd4: mov r10, r8
    r10 = v6001;

    // 0x182269fdb: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3530;

    // 0x182269fe2: sub rcx, r10
    rcx = v6692;

    // 0x182269fe5: mov r15, qword ptr [rbp - 0x28]
    r15 = v4704;

    // 0x182269fed: add rcx, r10
    rcx = v6688;

    // 0x182269ff0: sub rax, rcx
    rax = v6678;

    // 0x182269ff3: mov r10, rax
    r10 = v6716;

    // 0x182269ffb: add rdx, rcx
    rdx = v6666;

    // 0x182269ffe: mov r11, qword ptr [rbp - 0x68]
    r11 = v6241;

    // 0x18226a005: sub r11, r10
    r11 = v6740;

    // 0x18226a015: mov r11, qword ptr [rbp - 0x50]
    r11 = v5789;

    // 0x18226a020: sub rax, r10
    rax = v6716;

    // 0x18226a023: sub rax, rbx
    rax = v6780;

    // 0x18226a02a: sub r11, r10
    r11 = v6768;

    // 0x18226a02d: sub r11, rbx
    r11 = v6800;

    // 0x18226a030: sub r11, rax
    r11 = v6808;

    // 0x18226a036: add rcx, qword ptr [rbp - 0xf0]
    rcx = v3657;

    // 0x18226a03d: add rcx, r10
    rcx = v6832;

    // 0x18226a040: add rcx, rbx
    rcx = v6840;

    // 0x18226a043: add rcx, rax
    rcx = v6848;

    // 0x18226a04a: add rcx, r11
    rcx = v6856;

    // 0x18226a055: mov r10, qword ptr [rbp - 0x130]
    r10 = v3027;

    // 0x18226a05c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5755;

    // 0x18226a060: sub r10, rcx
    r10 = t19;

    // 0x18226a067: add rcx, r14
    rcx = v6889;

    // 0x18226a06a: mov rdi, qword ptr [rbp - 0x138]
    rdi = v2988;

    // 0x18226a071: sub rdi, rcx
    rdi = t20;

    // 0x18226a078: add r14, rdi
    r14 = v6921;

    // 0x18226a07b: sub r10, r14
    r10 = v6891;

    // 0x18226a07e: mov rax, qword ptr [rbp - 0x140]
    rax = v2831;

    // 0x18226a085: sub rax, rcx
    rax = t21;

    // 0x18226a088: sub rax, rdi
    rax = v6943;

    // 0x18226a08b: add rdi, rcx
    rdi = v6903;

    // 0x18226a092: sub rax, r10
    rax = v6951;

    // 0x18226a095: add rdi, r10
    rdi = v6959;

    // 0x18226a09c: add rdi, rax
    rdi = v6979;

    // 0x18226a0b1: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2896;

    // 0x18226a0b8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3040;

    // 0x18226a0ee: sub r11, r8
    r11 = v7060;

    // 0x18226a102: or r13, rsi
    r13 = v6623;

    // 0x18226a105: or r13, r9
    r13 = v6205;

    // 0x18226a108: or r13, qword ptr [rbp - 0x18]
    r13 = v4886;

    // 0x18226a10c: sub r10, r8
    r10 = v7033;

    // 0x18226a10f: sub r10, r14
    r10 = v7111;

    // 0x18226a116: add r8, rax
    r8 = v7014;

    // 0x18226a119: add r8, r14
    r8 = v7131;

    // 0x18226a129: add rax, r10
    rax = v7149;

    // 0x18226a151: add rdi, qword ptr [rbp - 0xd8]
    rdi = v3053;

    // 0x18226a158: add rdi, qword ptr [rbp - 0x30]
    rdi = v7205;

    // 0x18226a15c: add rdi, qword ptr [rbp - 0x40]
    rdi = v7213;

    // 0x18226a160: add rdi, qword ptr [rbp - 0xb0]
    rdi = v7221;

    // 0x18226a167: add rdi, qword ptr [rbp - 0xa8]
    rdi = v7229;

    // 0x18226a16e: add rdi, qword ptr [rbp - 0x98]
    rdi = v7237;

    // 0x18226a175: add rdi, qword ptr [rbp - 0xa0]
    rdi = v7245;

    // 0x18226a194: pop rbp
    rbp = v2057;

    // 0x18222140a: mov rsp, r12
    rsp = v6291;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6283;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6438;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6518;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6645;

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
    rcx = v6868;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6991;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7157;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7359;

    // 0x18005c632: mov rsi, rdx
    rsi = v7313;

    // 0x18005c639: mov rax, rsi
    rax = v7425;

    // 0x18005c640: mov rcx, rsi
    rcx = v7425;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7480;

    // 0x18005c697: mov rax, r11
    rax = v7510;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0xce75d32110c157df;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t22;
    *(uint8_t*)0x7fff001fee4e = t23;
    *(uint8_t*)0x7fff001fee4d = t24;
    *(uint8_t*)0x7fff001fee4c = t25;
    *(uint8_t*)0x7fff001fee4b = t26;
    *(uint8_t*)0x7fff001fee4a = t27;
    *(uint8_t*)0x7fff001fee49 = t28;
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
    *(uint8_t*)0x7fff001fee6f = t29;
    *(uint8_t*)0x7fff001fee6e = t30;
    *(uint8_t*)0x7fff001fee6d = t31;
    *(uint8_t*)0x7fff001fee6c = t32;
    *(uint8_t*)0x7fff001fee6b = t33;
    *(uint8_t*)0x7fff001fee6a = t34;
    *(uint8_t*)0x7fff001fee69 = t35;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t36;
    *(uint8_t*)0x7fff001fee76 = t37;
    *(uint8_t*)0x7fff001fee75 = t38;
    *(uint8_t*)0x7fff001fee74 = t39;
    *(uint8_t*)0x7fff001fee73 = t40;
    *(uint8_t*)0x7fff001fee72 = t41;
    *(uint8_t*)0x7fff001fee71 = t42;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t43;
    *(uint8_t*)0x7fff001fee7e = t44;
    *(uint8_t*)0x7fff001fee7d = t45;
    *(uint8_t*)0x7fff001fee7c = t46;
    *(uint8_t*)0x7fff001fee7b = t47;
    *(uint8_t*)0x7fff001fee7a = t48;
    *(uint8_t*)0x7fff001fee79 = t49;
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
    *(uint8_t*)0x7fff001fee97 = t50;
    *(uint8_t*)0x7fff001fee96 = t51;
    *(uint8_t*)0x7fff001fee95 = t52;
    *(uint8_t*)0x7fff001fee94 = t53;
    *(uint8_t*)0x7fff001fee93 = t54;
    *(uint8_t*)0x7fff001fee92 = t55;
    *(uint8_t*)0x7fff001fee91 = t56;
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
    *(uint8_t*)0x7fff001feeaf = t57;
    *(uint8_t*)0x7fff001feeae = t58;
    *(uint8_t*)0x7fff001feead = t59;
    *(uint8_t*)0x7fff001feeac = t60;
    *(uint8_t*)0x7fff001feeab = t61;
    *(uint8_t*)0x7fff001feeaa = t62;
    *(uint8_t*)0x7fff001feea9 = t63;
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
    *(uint8_t*)0x7fff001fef1f = t64;
    *(uint8_t*)0x7fff001fef1e = t65;
    *(uint8_t*)0x7fff001fef1d = t66;
    *(uint8_t*)0x7fff001fef1c = t67;
    *(uint8_t*)0x7fff001fef1b = t68;
    *(uint8_t*)0x7fff001fef1a = t69;
    *(uint8_t*)0x7fff001fef19 = t70;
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
    *(uint8_t*)0x7fff001fef5f = t71;
    *(uint8_t*)0x7fff001fef5e = t72;
    *(uint8_t*)0x7fff001fef5d = t73;
    *(uint8_t*)0x7fff001fef5c = t74;
    *(uint8_t*)0x7fff001fef5b = t75;
    *(uint8_t*)0x7fff001fef5a = t76;
    *(uint8_t*)0x7fff001fef59 = t77;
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
    *(uint8_t*)0x7fff001fef77 = t78;
    *(uint8_t*)0x7fff001fef76 = t79;
    *(uint8_t*)0x7fff001fef75 = t80;
    *(uint8_t*)0x7fff001fef74 = t81;
    *(uint8_t*)0x7fff001fef73 = t82;
    *(uint8_t*)0x7fff001fef72 = t83;
    *(uint8_t*)0x7fff001fef71 = t84;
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
    *(uint8_t*)0x7fff001fefa7 = t85;
    *(uint8_t*)0x7fff001fefa6 = t86;
    *(uint8_t*)0x7fff001fefa5 = t87;
    *(uint8_t*)0x7fff001fefa4 = t88;
    *(uint8_t*)0x7fff001fefa3 = t89;
    *(uint8_t*)0x7fff001fefa2 = t90;
    *(uint8_t*)0x7fff001fefa1 = t91;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t92;
    *(uint8_t*)0x7fff001fefae = t93;
    *(uint8_t*)0x7fff001fefad = t94;
    *(uint8_t*)0x7fff001fefac = t95;
    *(uint8_t*)0x7fff001fefab = t96;
    *(uint8_t*)0x7fff001fefaa = t97;
    *(uint8_t*)0x7fff001fefa9 = t98;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t22;
    *(uint8_t*)0x7fff001fee26 = t23;
    *(uint8_t*)0x7fff001fee25 = t24;
    *(uint8_t*)0x7fff001fee24 = t25;
    *(uint8_t*)0x7fff001fee23 = t26;
    *(uint8_t*)0x7fff001fee22 = t27;
    *(uint8_t*)0x7fff001fee21 = t28;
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

    // 0x1822248b0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x182291e78: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x182291e89: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822692f2: push rbp
    *(uint8_t*)0x7fff001fee37 = t78;
    *(uint8_t*)0x7fff001fee36 = t79;
    *(uint8_t*)0x7fff001fee35 = t80;
    *(uint8_t*)0x7fff001fee34 = t81;
    *(uint8_t*)0x7fff001fee33 = t82;
    *(uint8_t*)0x7fff001fee32 = t83;
    *(uint8_t*)0x7fff001fee31 = t84;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182269301: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x95;
    *(uint8_t*)0x7fff001fedae = 0xa6;
    *(uint8_t*)0x7fff001fedad = 0xf8;
    *(uint8_t*)0x7fff001fedac = 0x57;
    *(uint8_t*)0x7fff001fedab = 0x92;
    *(uint8_t*)0x7fff001fedaa = 0x72;
    *(uint8_t*)0x7fff001feda9 = 0xcc;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x18226930d: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t99;
    *(uint8_t*)0x7fff001fee06 = t100;
    *(uint8_t*)0x7fff001fee05 = t101;
    *(uint8_t*)0x7fff001fee04 = t102;
    *(uint8_t*)0x7fff001fee03 = t103;
    *(uint8_t*)0x7fff001fee02 = t104;
    *(uint8_t*)0x7fff001fee01 = t105;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x182269316: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x18226931f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t106;
    *(uint8_t*)0x7fff001fecf6 = t107;
    *(uint8_t*)0x7fff001fecf5 = t108;
    *(uint8_t*)0x7fff001fecf4 = t109;
    *(uint8_t*)0x7fff001fecf3 = t110;
    *(uint8_t*)0x7fff001fecf2 = t111;
    *(uint8_t*)0x7fff001fecf1 = t112;
    *(uint64_t*)0x7fff001fecf0 = v2831;

    // 0x18226932b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t113;
    *(uint8_t*)0x7fff001fed26 = t114;
    *(uint8_t*)0x7fff001fed25 = t115;
    *(uint8_t*)0x7fff001fed24 = t116;
    *(uint8_t*)0x7fff001fed23 = t117;
    *(uint8_t*)0x7fff001fed22 = t118;
    *(uint8_t*)0x7fff001fed21 = t119;
    *(uint64_t*)0x7fff001fed20 = v2844;

    // 0x182269337: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t120;
    *(uint8_t*)0x7fff001fee16 = t121;
    *(uint8_t*)0x7fff001fee15 = t122;
    *(uint8_t*)0x7fff001fee14 = t123;
    *(uint8_t*)0x7fff001fee13 = t124;
    *(uint8_t*)0x7fff001fee12 = t125;
    *(uint8_t*)0x7fff001fee11 = t126;
    *(uint64_t*)0x7fff001fee10 = v2857;

    // 0x182269340: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t127;
    *(uint8_t*)0x7fff001fed2e = t128;
    *(uint8_t*)0x7fff001fed2d = t129;
    *(uint8_t*)0x7fff001fed2c = t130;
    *(uint8_t*)0x7fff001fed2b = t131;
    *(uint8_t*)0x7fff001fed2a = t132;
    *(uint8_t*)0x7fff001fed29 = t133;
    *(uint64_t*)0x7fff001fed28 = v2870;

    // 0x18226934a: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x182269363: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa56c749e7a7ddc61;

    // 0x182269377: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa56c749e7a7ddc62;

    // 0x182269396: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t134;
    *(uint8_t*)0x7fff001fed1e = t135;
    *(uint8_t*)0x7fff001fed1d = t136;
    *(uint8_t*)0x7fff001fed1c = t137;
    *(uint8_t*)0x7fff001fed1b = t138;
    *(uint8_t*)0x7fff001fed1a = t139;
    *(uint8_t*)0x7fff001fed19 = t140;
    *(uint64_t*)0x7fff001fed18 = v2949;

    // 0x1822693a4: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t141;
    *(uint8_t*)0x7fff001fed36 = t142;
    *(uint8_t*)0x7fff001fed35 = t143;
    *(uint8_t*)0x7fff001fed34 = t144;
    *(uint8_t*)0x7fff001fed33 = t145;
    *(uint8_t*)0x7fff001fed32 = t146;
    *(uint8_t*)0x7fff001fed31 = t147;
    *(uint64_t*)0x7fff001fed30 = v2962;

    // 0x1822693b2: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t148;
    *(uint8_t*)0x7fff001fed16 = t149;
    *(uint8_t*)0x7fff001fed15 = t150;
    *(uint8_t*)0x7fff001fed14 = t151;
    *(uint8_t*)0x7fff001fed13 = t152;
    *(uint8_t*)0x7fff001fed12 = t153;
    *(uint8_t*)0x7fff001fed11 = t154;
    *(uint64_t*)0x7fff001fed10 = v2975;

    // 0x1822693c0: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t155;
    *(uint8_t*)0x7fff001fecfe = t156;
    *(uint8_t*)0x7fff001fecfd = t157;
    *(uint8_t*)0x7fff001fecfc = t158;
    *(uint8_t*)0x7fff001fecfb = t159;
    *(uint8_t*)0x7fff001fecfa = t160;
    *(uint8_t*)0x7fff001fecf9 = t161;
    *(uint64_t*)0x7fff001fecf8 = v2988;

    // 0x1822693ce: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v3001;

    // 0x1822693dc: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t162;
    *(uint8_t*)0x7fff001fed0e = t163;
    *(uint8_t*)0x7fff001fed0d = t164;
    *(uint8_t*)0x7fff001fed0c = t165;
    *(uint8_t*)0x7fff001fed0b = t166;
    *(uint8_t*)0x7fff001fed0a = t167;
    *(uint8_t*)0x7fff001fed09 = t168;
    *(uint64_t*)0x7fff001fed08 = v3014;

    // 0x1822693ea: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t169;
    *(uint8_t*)0x7fff001fed06 = t170;
    *(uint8_t*)0x7fff001fed05 = t171;
    *(uint8_t*)0x7fff001fed04 = t172;
    *(uint8_t*)0x7fff001fed03 = t173;
    *(uint8_t*)0x7fff001fed02 = t174;
    *(uint8_t*)0x7fff001fed01 = t175;
    *(uint64_t*)0x7fff001fed00 = v3027;

    // 0x1822693f8: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3040;

    // 0x18226941f: cmp rdx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x182269437: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xf97b27b2bb5c7887;

    // 0x18226943a: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18226944b: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xf97b27b2bb5c7888;

    // 0x18226946c: cmp rcx, rdi
    *(bytes<0>*)<sym> = v3151;

    // 0x1822694d1: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x39;
    *(uint64_t*)0x18 = v3293;

    // 0x182269513: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3366;

    // 0x18226958b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xb9;
    *(uint8_t*)0x7fff001fed56 = 0x7d;
    *(uint8_t*)0x7fff001fed55 = 0xd3;
    *(uint8_t*)0x7fff001fed54 = 0xf5;
    *(uint8_t*)0x7fff001fed53 = 0xa1;
    *(uint8_t*)0x7fff001fed52 = 0x2f;
    *(uint8_t*)0x7fff001fed51 = 0x7f;
    *(uint64_t*)0x7fff001fed50 = v3491;

    // 0x1822695a2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x20;
    *(uint8_t*)0x7fff001fed4e = 0x47;
    *(uint8_t*)0x7fff001fed4d = 0x36;
    *(uint8_t*)0x7fff001fed4c = 0x82;
    *(uint8_t*)0x7fff001fed4b = 0x3e;
    *(uint8_t*)0x7fff001fed4a = 0xef;
    *(uint8_t*)0x7fff001fed49 = 0xfe;
    *(uint64_t*)0x7fff001fed48 = v3530;

    // 0x182269601: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3636;

    // 0x182269616: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x8c;
    *(uint8_t*)0x7fff001fed42 = 0x97;
    *(uint8_t*)0x7fff001fed41 = 0x18;
    *(uint64_t*)0x7fff001fed40 = v3657;

    // 0x182269620: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3676;

    // 0x182269634: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x739c1bd5d1927fb2;

    // 0x18226963d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3716;

    // 0x182269667: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xbd;
    *(uint64_t*)0x7fff001fed58 = v3053;

    // 0x1822696d7: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3899;

    // 0x182269719: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3893;

    // 0x182269721: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3981;

    // 0x182269749: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t176;
    *(uint8_t*)0x7fff001fedee = t177;
    *(uint8_t*)0x7fff001feded = t178;
    *(uint8_t*)0x7fff001fedec = t179;
    *(uint8_t*)0x7fff001fedeb = t180;
    *(uint8_t*)0x7fff001fedea = t181;
    *(uint8_t*)0x7fff001fede9 = t182;
    *(uint64_t*)0x7fff001fede8 = v4046;

    // 0x182269852: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4353;

    // 0x18226988f: mov qword ptr [rbx + rcx], rdi
    *(uint8_t*)0x7 = 0x68;
    *(uint8_t*)0x6 = 0x71;
    *(uint8_t*)0x5 = 0x41;
    *(uint8_t*)0x4 = 0x28;
    *(uint8_t*)0x3 = 0x1e;
    *(uint8_t*)0x2 = 0xc;
    *(uint8_t*)0x1 = 0x57;
    *(uint64_t*)0x0 = v4426;

    // 0x1822698a9: cmp r10, rax
    *(bytes<0>*)<sym> = 0x78c90912e0de04e8;

    // 0x1822698dd: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4520;

    // 0x182269978: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4704;

    // 0x1822699c6: mov qword ptr [rcx + r15], rbx
    *(uint8_t*)0x1821d3997 = 0x0;
    *(uint8_t*)0x1821d3996 = 0x0;
    *(uint8_t*)0x1821d3995 = 0x0;
    *(uint8_t*)0x1821d3994 = 0x0;
    *(uint8_t*)0x1821d3993 = 0x8c;
    *(uint8_t*)0x1821d3992 = 0x97;
    *(uint8_t*)0x1821d3991 = 0x18;
    *(uint64_t*)0x1821d3990 = v4787;

    // 0x1822699e3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5a7ee33c3606230e;

    // 0x182269a15: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4886;

    // 0x182269b3f: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5242;

    // 0x182269b56: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x182269b8d: mov qword ptr [rcx + r13], r10
    *(uint8_t*)0x1821d399f = 0x0;
    *(uint8_t*)0x1821d399e = 0x0;
    *(uint8_t*)0x1821d399d = 0x0;
    *(uint8_t*)0x1821d399c = 0x0;
    *(uint8_t*)0x1821d399b = 0x42;
    *(uint8_t*)0x1821d399a = 0xf1;
    *(uint8_t*)0x1821d3999 = 0x6;
    *(uint64_t*)0x1821d3998 = v5323;

    // 0x182269b97: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5336;

    // 0x182269ba5: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x5f;
    *(uint8_t*)0x7fff001fedde = 0x38;
    *(uint8_t*)0x7fff001feddd = 0x2c;
    *(uint8_t*)0x7fff001feddc = 0x67;
    *(uint8_t*)0x7fff001feddb = 0xb1;
    *(uint8_t*)0x7fff001fedda = 0x7b;
    *(uint8_t*)0x7fff001fedd9 = 0x22;
    *(uint64_t*)0x7fff001fedd8 = v5367;

    // 0x182269cb2: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x2f;
    *(uint8_t*)0x7fff001fedc6 = 0x8b;
    *(uint8_t*)0x7fff001fedc5 = 0x80;
    *(uint8_t*)0x7fff001fedc4 = 0x30;
    *(uint8_t*)0x7fff001fedc3 = 0x53;
    *(uint8_t*)0x7fff001fedc2 = 0xa5;
    *(uint8_t*)0x7fff001fedc1 = 0x1a;
    *(uint64_t*)0x7fff001fedc0 = v2896;

    // 0x182269cce: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5720;

    // 0x182269ceb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x68;
    *(uint8_t*)0x7fff001fee16 = 0x71;
    *(uint8_t*)0x7fff001fee15 = 0x41;
    *(uint8_t*)0x7fff001fee14 = 0x28;
    *(uint8_t*)0x7fff001fee13 = 0x1e;
    *(uint8_t*)0x7fff001fee12 = 0xc;
    *(uint8_t*)0x7fff001fee11 = 0x57;
    *(uint64_t*)0x7fff001fee10 = v5755;

    // 0x182269d01: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5772;

    // 0x182269d14: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5789;

    // 0x182269d82: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x81;
    *(uint8_t*)0x7fff001fee26 = 0x3a;
    *(uint8_t*)0x7fff001fee25 = 0xdd;
    *(uint8_t*)0x7fff001fee24 = 0xbd;
    *(uint8_t*)0x7fff001fee23 = 0x64;
    *(uint8_t*)0x7fff001fee22 = 0x78;
    *(uint8_t*)0x7fff001fee21 = 0xc1;
    *(uint64_t*)0x7fff001fee20 = v5939;

    // 0x182269ddb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6017;

    // 0x182269df7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6052;

    // 0x182269e16: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6087;

    // 0x182269e35: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6122;

    // 0x182269e57: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6157;

    // 0x182269e72: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6190;

    // 0x182269e93: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x95;
    *(uint8_t*)0x7fff001fedce = 0xdc;
    *(uint8_t*)0x7fff001fedcd = 0xe1;
    *(uint8_t*)0x7fff001fedcc = 0x69;
    *(uint8_t*)0x7fff001fedcb = 0x1b;
    *(uint8_t*)0x7fff001fedca = 0xa1;
    *(uint8_t*)0x7fff001fedc9 = 0xb8;
    *(uint64_t*)0x7fff001fedc8 = v6241;

    // 0x182269ebd: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x81;
    *(uint8_t*)0x7fff001fee46 = 0x3a;
    *(uint8_t*)0x7fff001fee45 = 0xdd;
    *(uint8_t*)0x7fff001fee44 = 0xbd;
    *(uint8_t*)0x7fff001fee43 = 0x64;
    *(uint8_t*)0x7fff001fee42 = 0x78;
    *(uint8_t*)0x7fff001fee41 = 0xc1;
    *(uint64_t*)0x7fff001fee40 = v6293;

    // 0x182269ec1: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t183;
    *(uint8_t*)0x7fff001fee4e = t184;
    *(uint8_t*)0x7fff001fee4d = t185;
    *(uint8_t*)0x7fff001fee4c = t186;
    *(uint8_t*)0x7fff001fee4b = t187;
    *(uint8_t*)0x7fff001fee4a = t188;
    *(uint8_t*)0x7fff001fee49 = t189;
    *(uint64_t*)0x7fff001fee48 = v6283;

    // 0x182269f18: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6438;

    // 0x182269f5f: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t190;
    *(uint8_t*)0x7fff001fee96 = t191;
    *(uint8_t*)0x7fff001fee95 = t192;
    *(uint8_t*)0x7fff001fee94 = t193;
    *(uint8_t*)0x7fff001fee93 = t194;
    *(uint8_t*)0x7fff001fee92 = t195;
    *(uint8_t*)0x7fff001fee91 = t196;
    *(uint64_t*)0x7fff001fee90 = v6518;

    // 0x182269fb1: mov qword ptr [r12 + 0x68], rdi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6645;

    // 0x18226a04d: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x8c;
    *(uint8_t*)0x7fff001fefa2 = 0x97;
    *(uint8_t*)0x7fff001fefa1 = 0x18;
    *(uint64_t*)0x7fff001fefa0 = v6868;

    // 0x18226a09f: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x68;
    *(uint8_t*)0x7fff001fefae = 0x71;
    *(uint8_t*)0x7fff001fefad = 0x41;
    *(uint8_t*)0x7fff001fefac = 0x28;
    *(uint8_t*)0x7fff001fefab = 0x1e;
    *(uint8_t*)0x7fff001fefaa = 0xc;
    *(uint8_t*)0x7fff001fefa9 = 0x57;
    *(uint64_t*)0x7fff001fefa8 = v6991;

    // 0x18226a12c: mov qword ptr [r12 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x80;
    *(uint8_t*)0x7fff001fefca = 0xb6;
    *(uint8_t*)0x7fff001fefc9 = 0x46;
    *(uint64_t*)0x7fff001fefc8 = v7157;

    // 0x18226a149: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x27;
    *(uint8_t*)0x7fff001fefde = 0xee;
    *(uint8_t*)0x7fff001fefdd = 0x71;
    *(uint8_t*)0x7fff001fefdc = 0x79;
    *(uint8_t*)0x7fff001fefdb = 0xf6;
    *(uint8_t*)0x7fff001fefda = 0x1;
    *(uint8_t*)0x7fff001fefd9 = 0x8f;
    *(uint64_t*)0x7fff001fefd8 = v7186;

    // 0x18222140d: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x14;
    *(uint64_t*)0x7fff001fee38 = 0x182221412;

    // 0x18222141a: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x14;
    *(uint64_t*)0x7fff001feff8 = 0x18222141f;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t197;
    *(uint8_t*)0x7fff001feff6 = t198;
    *(uint8_t*)0x7fff001feff5 = t199;
    *(uint8_t*)0x7fff001feff4 = t200;
    *(uint8_t*)0x7fff001feff3 = t201;
    *(uint8_t*)0x7fff001feff2 = t202;
    *(uint8_t*)0x7fff001feff1 = t203;
    *(uint64_t*)0x7fff001feff0 = v7349;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t204;
    *(uint8_t*)0x7fff001fefee = t205;
    *(uint8_t*)0x7fff001fefed = t206;
    *(uint8_t*)0x7fff001fefec = t207;
    *(uint8_t*)0x7fff001fefeb = t208;
    *(uint8_t*)0x7fff001fefea = t209;
    *(uint8_t*)0x7fff001fefe9 = t210;
    *(uint64_t*)0x7fff001fefe8 = v7339;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t211;
    *(uint8_t*)0x7fff001fefe6 = t212;
    *(uint8_t*)0x7fff001fefe5 = t213;
    *(uint8_t*)0x7fff001fefe4 = t214;
    *(uint8_t*)0x7fff001fefe3 = t215;
    *(uint8_t*)0x7fff001fefe2 = t216;
    *(uint8_t*)0x7fff001fefe1 = t217;
    *(uint64_t*)0x7fff001fefe0 = v7305;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7361;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = 0x8414008100c4604;
```
