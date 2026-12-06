# Devirtualized pseudocode — chain adll_1822215ab

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1822215ab` |
| seed | `0x79a2f47029742d06` |
| insns_emulated | `878` |
| expected_insns | `787` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 774 |
| raw mem_writes | 1064 |
| stmts after lifting | 1838 |
| constant-only writes before fold | 1283 |
| constant-only writes after fold  | 1283 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 609 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x5521cf85fd556c5f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2839 - v2833)
    t2 = concat(extract<63:8>(v2665), 0x0)
    t3 = (v3166 - v2805)
    t4 = (v2837 - v3582)
    t5 = (v3584 - v3611)
    t6 = (v3626 + v3618)
    t7 = (v3611 + v3582)
    t8 = (v5749 - v5747)
    t9 = (v6108 - v6106)
   t10 = -(v6106)
   t11 = (v6124 - v6120)
   t12 = (v6140 + v6120)
   t13 = (v6106 + v6144)
   t14 = (v6110 - v6144)
   t15 = -(v6182)
   t16 = -(v6223)
   t17 = (v6241 - v6223)
   t18 = (v6243 - v6237)
   t19 = (v6259 + v6237)
   t20 = (v6223 + v6263)
   t21 = (v6227 - v6263)
   t22 = -(v6299)
   t23 = (v6338 - v6340)
   t24 = (v5828 - v6340)
   t25 = (v6354 - v6350)
   t26 = (v6370 + v6350)
   t27 = (v6340 + v6374)
   t28 = (v6342 - v6374)
   t29 = -(v6410)
   t30 = (v6916 * v6815)
   t31 = extract<127:64>((0x8b49c41cd1dd4635 * zext<?>(v6815)))
   t32 = extract<63:0>(bvudiv(concat(v6919, v6918), zext<?>(v6719)))
   t33 = extract<63:0>(bvurem(concat(v6919, v6918), zext<?>(v6719)))
   t34 = extract<63:56>(v2056)
   t35 = extract<55:48>(v2056)
   t36 = extract<47:40>(v2056)
   t37 = extract<39:32>(v2056)
   t38 = extract<31:24>(v2056)
   t39 = extract<23:16>(v2056)
   t40 = extract<15:8>(v2056)
   t41 = extract<63:56>(v2055)
   t42 = extract<55:48>(v2055)
   t43 = extract<47:40>(v2055)
   t44 = extract<39:32>(v2055)
   t45 = extract<31:24>(v2055)
   t46 = extract<23:16>(v2055)
   t47 = extract<15:8>(v2055)
   t48 = extract<63:56>(v2049)
   t49 = extract<55:48>(v2049)
   t50 = extract<47:40>(v2049)
   t51 = extract<39:32>(v2049)
   t52 = extract<31:24>(v2049)
   t53 = extract<23:16>(v2049)
   t54 = extract<15:8>(v2049)
   t55 = extract<63:56>(v2053)
   t56 = extract<55:48>(v2053)
   t57 = extract<47:40>(v2053)
   t58 = extract<39:32>(v2053)
   t59 = extract<31:24>(v2053)
   t60 = extract<23:16>(v2053)
   t61 = extract<15:8>(v2053)
   t62 = extract<63:56>(v2054)
   t63 = extract<55:48>(v2054)
   t64 = extract<47:40>(v2054)
   t65 = extract<39:32>(v2054)
   t66 = extract<31:24>(v2054)
   t67 = extract<23:16>(v2054)
   t68 = extract<15:8>(v2054)
   t69 = extract<63:56>(v2050)
   t70 = extract<55:48>(v2050)
   t71 = extract<47:40>(v2050)
   t72 = extract<39:32>(v2050)
   t73 = extract<31:24>(v2050)
   t74 = extract<23:16>(v2050)
   t75 = extract<15:8>(v2050)
   t76 = extract<63:56>(v2059)
   t77 = extract<55:48>(v2059)
   t78 = extract<47:40>(v2059)
   t79 = extract<39:32>(v2059)
   t80 = extract<31:24>(v2059)
   t81 = extract<23:16>(v2059)
   t82 = extract<15:8>(v2059)
   t83 = extract<63:56>(v2058)
   t84 = extract<55:48>(v2058)
   t85 = extract<47:40>(v2058)
   t86 = extract<39:32>(v2058)
   t87 = extract<31:24>(v2058)
   t88 = extract<23:16>(v2058)
   t89 = extract<15:8>(v2058)
   t90 = extract<63:56>(v2057)
   t91 = extract<55:48>(v2057)
   t92 = extract<47:40>(v2057)
   t93 = extract<39:32>(v2057)
   t94 = extract<31:24>(v2057)
   t95 = extract<23:16>(v2057)
   t96 = extract<15:8>(v2057)
   t97 = extract<63:56>(v2048)
   t98 = extract<55:48>(v2048)
   t99 = extract<47:40>(v2048)
  t100 = extract<39:32>(v2048)
  t101 = extract<31:24>(v2048)
  t102 = extract<23:16>(v2048)
  t103 = extract<15:8>(v2048)
  t104 = extract<63:56>(v2051)
  t105 = extract<55:48>(v2051)
  t106 = extract<47:40>(v2051)
  t107 = extract<39:32>(v2051)
  t108 = extract<31:24>(v2051)
  t109 = extract<23:16>(v2051)
  t110 = extract<15:8>(v2051)
  t111 = extract<63:56>(v2820)
  t112 = extract<55:48>(v2820)
  t113 = extract<47:40>(v2820)
  t114 = extract<39:32>(v2820)
  t115 = extract<31:24>(v2820)
  t116 = extract<23:16>(v2820)
  t117 = extract<15:8>(v2820)
  t118 = extract<63:56>(v2943)
  t119 = extract<55:48>(v2943)
  t120 = extract<47:40>(v2943)
  t121 = extract<39:32>(v2943)
  t122 = extract<31:24>(v2943)
  t123 = extract<23:16>(v2943)
  t124 = extract<15:8>(v2943)
  t125 = extract<63:56>(v2956)
  t126 = extract<55:48>(v2956)
  t127 = extract<47:40>(v2956)
  t128 = extract<39:32>(v2956)
  t129 = extract<31:24>(v2956)
  t130 = extract<23:16>(v2956)
  t131 = extract<15:8>(v2956)
  t132 = extract<63:56>(v2969)
  t133 = extract<55:48>(v2969)
  t134 = extract<47:40>(v2969)
  t135 = extract<39:32>(v2969)
  t136 = extract<31:24>(v2969)
  t137 = extract<23:16>(v2969)
  t138 = extract<15:8>(v2969)
  t139 = extract<63:56>(v2982)
  t140 = extract<55:48>(v2982)
  t141 = extract<47:40>(v2982)
  t142 = extract<39:32>(v2982)
  t143 = extract<31:24>(v2982)
  t144 = extract<23:16>(v2982)
  t145 = extract<15:8>(v2982)
  t146 = extract<63:56>(v2995)
  t147 = extract<55:48>(v2995)
  t148 = extract<47:40>(v2995)
  t149 = extract<39:32>(v2995)
  t150 = extract<31:24>(v2995)
  t151 = extract<23:16>(v2995)
  t152 = extract<15:8>(v2995)
  t153 = extract<63:56>(v3008)
  t154 = extract<55:48>(v3008)
  t155 = extract<47:40>(v3008)
  t156 = extract<39:32>(v3008)
  t157 = extract<31:24>(v3008)
  t158 = extract<23:16>(v3008)
  t159 = extract<15:8>(v3008)
  t160 = extract<63:56>(v3785)
  t161 = extract<55:48>(v3785)
  t162 = extract<47:40>(v3785)
  t163 = extract<39:32>(v3785)
  t164 = extract<31:24>(v3785)
  t165 = extract<23:16>(v3785)
  t166 = extract<15:8>(v3785)
  t167 = extract<63:56>(v6202)
  t168 = extract<55:48>(v6202)
  t169 = extract<47:40>(v6202)
  t170 = extract<39:32>(v6202)
  t171 = extract<31:24>(v6202)
  t172 = extract<23:16>(v6202)
  t173 = extract<15:8>(v6202)
  t174 = extract<63:56>(v6319)
  t175 = extract<55:48>(v6319)
  t176 = extract<47:40>(v6319)
  t177 = extract<39:32>(v6319)
  t178 = extract<31:24>(v6319)
  t179 = extract<23:16>(v6319)
  t180 = extract<15:8>(v6319)
  t181 = extract<63:56>(v6430)
  t182 = extract<55:48>(v6430)
  t183 = extract<47:40>(v6430)
  t184 = extract<39:32>(v6430)
  t185 = extract<31:24>(v6430)
  t186 = extract<23:16>(v6430)
  t187 = extract<15:8>(v6430)
  t188 = extract<63:56>(v6745)
  t189 = extract<55:48>(v6745)
  t190 = extract<47:40>(v6745)
  t191 = extract<39:32>(v6745)
  t192 = extract<31:24>(v6745)
  t193 = extract<23:16>(v6745)
  t194 = extract<15:8>(v6745)
  t195 = extract<63:56>(v6735)
  t196 = extract<55:48>(v6735)
  t197 = extract<47:40>(v6735)
  t198 = extract<39:32>(v6735)
  t199 = extract<31:24>(v6735)
  t200 = extract<23:16>(v6735)
  t201 = extract<15:8>(v6735)
  t202 = extract<63:56>(v6701)
  t203 = extract<55:48>(v6701)
  t204 = extract<47:40>(v6701)
  t205 = extract<39:32>(v6701)
  t206 = extract<31:24>(v6701)
  t207 = extract<23:16>(v6701)
  t208 = extract<15:8>(v6701)
  t209 = (v6757 & v6876)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822c0622: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18227a7c2: mov rbp, rsp
    rbp = v2770;

    // 0x18227a7cc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18227a7d4: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x18227a7e2: mov rcx, qword ptr [r12 + 0x28]
    rcx = v2055;

    // 0x18227a7ee: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x18227a7f3: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18227a802: mov rdi, rcx
    rdi = v2837;

    // 0x18227a805: sub rdi, rdx
    rdi = t1;

    // 0x18227a82d: mov r10, r9
    r10 = v2880;

    // 0x18227a855: setb bl
    rbx = t2;

    // 0x18227a85b: or bl, r10b
    rbx = t2;

    // 0x18227a865: mov r9, qword ptr [r12 + 0x30]
    r9 = v2049;

    // 0x18227a871: mov r9, qword ptr [r12 + 0x38]
    r9 = v2053;

    // 0x18227a87a: mov r9, qword ptr [r12 + 0x68]
    r9 = v2050;

    // 0x18227a886: mov r9, qword ptr [r12 + 0x118]
    r9 = v2058;

    // 0x18227a895: mov r9, qword ptr [r12 + 0x160]
    r9 = v2048;

    // 0x18227a8a4: mov r9, qword ptr [r12 + 0x168]
    r9 = v2051;

    // 0x18227a8b3: mov r9, qword ptr [r12 + 0x188]
    r9 = v2598;

    // 0x18227a8bf: mov r11, qword ptr [r12 + 0x190]
    r11 = v2652;

    // 0x18227a8d5: mov r9, rdx
    r9 = v3036;

    // 0x18227a8f0: or rdx, r10
    rdx = v3051;

    // 0x18227a910: mov rdi, rcx
    rdi = v2837;

    // 0x18227a938: mov rdx, rcx
    rdx = v2837;

    // 0x18227a93b: sub rdx, rax
    rdx = t3;

    // 0x18227a953: mov rdi, rcx
    rdi = v2837;

    // 0x18227a959: mov rdx, rdi
    rdx = v3202;

    // 0x18227a973: mov rbx, r11
    rbx = v3034;

    // 0x18227a976: add rax, r9
    rax = v3234;

    // 0x18227a9f7: imul rax, r13
    rax = v3356;

    // 0x18227aa1b: imul r10, r15
    r10 = v3395;

    // 0x18227aa50: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2880;

    // 0x18227aa58: add rax, r11
    rax = v3472;

    // 0x18227aa68: mov r10, qword ptr [rbp - 0x18]
    r10 = v3021;

    // 0x18227aa97: mov r9, rsi
    r9 = v2937;

    // 0x18227aa9e: add r9, r10
    r9 = v3536;

    // 0x18227aaaf: mov r14, qword ptr [rbp - 0x20]
    r14 = v2956;

    // 0x18227aab3: sub rcx, r14
    rcx = t4;

    // 0x18227aab6: mov rax, rsi
    rax = v2937;

    // 0x18227aad1: sub rcx, r10
    rcx = t5;

    // 0x18227aade: add rax, rcx
    rax = t6;

    // 0x18227ab0f: imul r9, r13
    r9 = v3668;

    // 0x18227ab26: imul rcx, r15
    rcx = v3698;

    // 0x18227ab54: add r9, rdi
    r9 = v3753;

    // 0x18227ab65: add r10, r14
    r10 = t7;

    // 0x18227ab68: add r10, rax
    r10 = v3777;

    // 0x18227ab7c: mov rdi, rcx
    rdi = v3775;

    // 0x18227ab7f: mov r10, rcx
    r10 = v3775;

    // 0x18227ab82: xor rdi, rsi
    rdi = v3804;

    // 0x18227ab89: mov rcx, rdi
    rcx = v3817;

    // 0x18227ab90: mov rax, rdi
    rax = v3817;

    // 0x18227aba7: mov r9, r10
    r9 = v3808;

    // 0x18227abaa: mov r11, r10
    r11 = v3808;

    // 0x18227abad: xor r9, rdi
    r9 = v3853;

    // 0x18227abb4: mov rcx, r9
    rcx = v3866;

    // 0x18227abbb: mov r10, r9
    r10 = v3866;

    // 0x18227abda: mov rdi, r11
    rdi = v3857;

    // 0x18227abdd: xor rdi, rsi
    rdi = v3910;

    // 0x18227abe4: mov rcx, rdi
    rcx = v3921;

    // 0x18227abeb: mov r9, rdi
    r9 = v3921;

    // 0x18227ac42: mov r9, r11
    r9 = v3857;

    // 0x18227ac45: xor r9, rdi
    r9 = v4042;

    // 0x18227ac4c: mov rcx, r9
    rcx = v4053;

    // 0x18227ac53: mov r10, r9
    r10 = v4053;

    // 0x18227ac99: mov r9, r11
    r9 = v3857;

    // 0x18227ac9c: xor r9, rdi
    r9 = v4148;

    // 0x18227aca3: mov rcx, r9
    rcx = v4159;

    // 0x18227acaa: mov r10, r9
    r10 = v4159;

    // 0x18227acef: mov r14, r11
    r14 = v3857;

    // 0x18227acf2: mov r10, r11
    r10 = v3857;

    // 0x18227acf5: xor r10, r9
    r10 = v4261;

    // 0x18227acfc: mov rcx, r10
    rcx = v4274;

    // 0x18227ad03: mov rax, r10
    rax = v4274;

    // 0x18227ad1a: mov rbx, r14
    rbx = v4263;

    // 0x18227ad1d: xor rbx, r11
    rbx = v4310;

    // 0x18227ad24: mov rcx, rbx
    rcx = v4321;

    // 0x18227ad2b: mov r10, rbx
    r10 = v4321;

    // 0x18227ad4d: mov r11, r14
    r11 = v4263;

    // 0x18227ad50: xor r11, r9
    r11 = v4372;

    // 0x18227ad57: mov rcx, r11
    rcx = v4383;

    // 0x18227ad5e: mov rbx, r11
    rbx = v4383;

    // 0x18227ad75: mov r10, rcx
    r10 = v4414;

    // 0x18227ad93: mov r11, rcx
    r11 = v4454;

    // 0x18227adcb: sub r9, rsi
    r9 = v4531;

    // 0x18227adce: imul r9, rcx
    r9 = v4533;

    // 0x18227add2: mov rcx, r10
    rcx = v4421;

    // 0x18227ade5: mov r10, r14
    r10 = v4263;

    // 0x18227adef: xor r10, rdi
    r10 = v4556;

    // 0x18227adf6: mov rcx, r10
    rcx = v4578;

    // 0x18227adfd: mov r11, r10
    r11 = v4578;

    // 0x18227ae2a: mov rdx, rcx
    rdx = v4659;

    // 0x18227ae37: mov r10, r14
    r10 = v4263;

    // 0x18227ae3a: xor r10, rdi
    r10 = v4663;

    // 0x18227ae41: mov rcx, r10
    rcx = v4674;

    // 0x18227ae48: mov r11, r10
    r11 = v4674;

    // 0x18227ae69: add r9, rsi
    r9 = v4541;

    // 0x18227ae80: add r10, r9
    r10 = v4741;

    // 0x18227ae8d: mov r15, qword ptr [rbp - 0x18]
    r15 = v3021;

    // 0x18227ae91: mov rsi, r15
    rsi = v4781;

    // 0x18227ae94: xor rsi, rdx
    rsi = v4779;

    // 0x18227ae9b: mov rcx, rsi
    rcx = v4792;

    // 0x18227aea2: mov rax, rsi
    rax = v4792;

    // 0x18227aeb9: mov r9, r15
    r9 = v4781;

    // 0x18227aebc: xor r9, rdi
    r9 = v4828;

    // 0x18227aec3: mov rcx, r9
    rcx = v4839;

    // 0x18227aeca: mov rsi, r9
    rsi = v4839;

    // 0x18227aeec: mov rdi, r15
    rdi = v4781;

    // 0x18227aeef: xor rdi, rdx
    rdi = v4890;

    // 0x18227aef6: mov rcx, rdi
    rcx = v4901;

    // 0x18227aefd: mov r9, rdi
    r9 = v4901;

    // 0x18227af14: mov rsi, rcx
    rsi = v4932;

    // 0x18227af36: mov r11, qword ptr [rbp - 0x28]
    r11 = v2912;

    // 0x18227af57: imul r9, rcx
    r9 = v5003;

    // 0x18227af5b: mov rcx, rsi
    rcx = v4939;

    // 0x18227af6e: mov rdi, r15
    rdi = v4781;

    // 0x18227af71: xor rdi, rsi
    rdi = v5039;

    // 0x18227af78: mov rcx, rdi
    rcx = v5050;

    // 0x18227af7f: mov rbx, rdi
    rbx = v5050;

    // 0x18227afa8: mov r14, rcx
    r14 = v5120;

    // 0x18227afb5: mov rdi, r15
    rdi = v4781;

    // 0x18227afb8: xor rdi, rsi
    rdi = v5124;

    // 0x18227afbf: mov rcx, rdi
    rcx = v5135;

    // 0x18227afc6: mov rbx, rdi
    rbx = v5135;

    // 0x18227aff7: mov r13, qword ptr [rbp - 0x10]
    r13 = v2880;

    // 0x18227b00b: mov rdx, r15
    rdx = v4781;

    // 0x18227b00e: xor rdx, rax
    rdx = v5239;

    // 0x18227b015: mov rcx, rdx
    rcx = v5250;

    // 0x18227b01c: mov r8, rdx
    r8 = v5250;

    // 0x18227b037: mov r12, r15
    r12 = v4781;

    // 0x18227b03a: xor r12, rsi
    r12 = v5286;

    // 0x18227b041: mov rcx, r12
    rcx = v5308;

    // 0x18227b048: mov rdx, r12
    rdx = v5308;

    // 0x18227b06a: mov rsi, r15
    rsi = v4781;

    // 0x18227b06d: xor rsi, rax
    rsi = v5359;

    // 0x18227b074: mov rcx, rsi
    rcx = v5370;

    // 0x18227b07b: mov r12, rsi
    r12 = v5370;

    // 0x18227b0ad: lea rax, [r9 + rdi]
    rax = v5024;

    // 0x18227b0dc: mov r14, r15
    r14 = v4781;

    // 0x18227b0df: xor r14, rsi
    r14 = v5485;

    // 0x18227b0e6: mov rcx, r14
    rcx = v5496;

    // 0x18227b0ed: mov r12, r14
    r12 = v5496;

    // 0x18227b122: xor r15, r14
    r15 = v5569;

    // 0x18227b129: mov rcx, r15
    rcx = v5578;

    // 0x18227b130: mov r12, r15
    r12 = v5578;

    // 0x18227b14e: mov rcx, r12
    rcx = v5627;

    // 0x18227b157: sub rcx, rdi
    rcx = v5655;

    // 0x18227b15a: sub rcx, rdx
    rcx = v5663;

    // 0x18227b16e: add rax, rdx
    rax = v5689;

    // 0x18227b182: add rcx, rdi
    rcx = v5707;

    // 0x18227b185: mov rsi, rcx
    rsi = v5719;

    // 0x18227b190: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2807;

    // 0x18227b194: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2943;

    // 0x18227b19b: sub r14, rcx
    r14 = t8;

    // 0x18227b1c0: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4641;

    // 0x18227b1d1: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3594;

    // 0x18227b1d8: mov r8, qword ptr [rbp - 0x20]
    r8 = v2956;

    // 0x18227b1dc: mov r8, qword ptr [rdi + r8]
    r8 = v3158;

    // 0x18227b1ea: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3785;

    // 0x18227b22e: add rdx, rcx
    rdx = v5747;

    // 0x18227b231: mov rax, qword ptr [rbp - 0x48]
    rax = v2673;

    // 0x18227b23c: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4124;

    // 0x18227b24a: mov rax, qword ptr [rbp - 0x98]
    rax = v4513;

    // 0x18227b251: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4239;

    // 0x18227b258: or rcx, rax
    rcx = v5973;

    // 0x18227b277: add rcx, r15
    rcx = v5995;

    // 0x18227b27a: imul rcx, rax
    rcx = v5997;

    // 0x18227b282: mov rax, qword ptr [rbp - 0xa0]
    rax = v4705;

    // 0x18227b289: or rdi, rax
    rdi = v5982;

    // 0x18227b2a0: sub r15, r10
    r15 = v6029;

    // 0x18227b2b0: mov rax, qword ptr [rbp - 0x90]
    rax = v5011;

    // 0x18227b2b7: imul r11, rax
    r11 = v6061;

    // 0x18227b2cb: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5166;

    // 0x18227b2d3: or rdx, rax
    rdx = v6069;

    // 0x18227b2d6: mov rax, qword ptr [rbp - 0x110]
    rax = v2969;

    // 0x18227b2dd: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2982;

    // 0x18227b2e4: sub rcx, rax
    rcx = t9;

    // 0x18227b2e7: mov rbx, rdi
    rbx = v6022;

    // 0x18227b2ea: imul rbx, rcx
    rbx = v6110;

    // 0x18227b2ee: sub r9, rax
    r9 = t10;

    // 0x18227b2f1: sub r9, rbx
    r9 = t11;

    // 0x18227b2f4: imul r9, rdx
    r9 = v6132;

    // 0x18227b2f8: add r9, rbx
    r9 = t12;

    // 0x18227b2fb: add rax, r9
    rax = t13;

    // 0x18227b2fe: sub rcx, r9
    rcx = t14;

    // 0x18227b301: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5459;

    // 0x18227b309: add rax, rcx
    rax = v6152;

    // 0x18227b30c: add rcx, r9
    rcx = v6144;

    // 0x18227b30f: neg rcx
    rcx = t15;

    // 0x18227b316: add rcx, rax
    rcx = v6174;

    // 0x18227b319: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x18227b322: mov rbx, qword ptr [rbp - 0x118]
    rbx = v2995;

    // 0x18227b329: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4263;

    // 0x18227b330: sub rcx, rbx
    rcx = t16;

    // 0x18227b333: mov r9, rdi
    r9 = v6022;

    // 0x18227b336: imul r9, rcx
    r9 = v6227;

    // 0x18227b33a: mov rax, qword ptr [rbp - 0x100]
    rax = v3263;

    // 0x18227b341: sub rax, rbx
    rax = t17;

    // 0x18227b344: sub rax, r9
    rax = t18;

    // 0x18227b347: imul rax, rdx
    rax = v6251;

    // 0x18227b34b: add rax, r9
    rax = t19;

    // 0x18227b34e: add rbx, rax
    rbx = t20;

    // 0x18227b351: sub rcx, rax
    rcx = t21;

    // 0x18227b358: add rbx, rcx
    rbx = v6271;

    // 0x18227b35b: add rcx, rax
    rcx = v6263;

    // 0x18227b35e: neg rcx
    rcx = t22;

    // 0x18227b365: add rcx, rbx
    rcx = v6291;

    // 0x18227b370: mov r9, qword ptr [rbp - 0x128]
    r9 = v2820;

    // 0x18227b377: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3008;

    // 0x18227b37e: sub r9, rbx
    r9 = t23;

    // 0x18227b381: imul rdi, r9
    rdi = v6342;

    // 0x18227b385: sub r8, rbx
    r8 = t24;

    // 0x18227b388: sub r8, rdi
    r8 = t25;

    // 0x18227b38b: imul r8, rdx
    r8 = v6362;

    // 0x18227b38f: add r8, rdi
    r8 = t26;

    // 0x18227b392: add rbx, r8
    rbx = t27;

    // 0x18227b395: sub r9, r8
    r9 = t28;

    // 0x18227b39c: add rbx, r9
    rbx = v6382;

    // 0x18227b39f: add r9, r8
    r9 = v6374;

    // 0x18227b3a2: neg r9
    r9 = t29;

    // 0x18227b3a9: add r9, rbx
    r9 = v6402;

    // 0x18227b3b4: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3961;

    // 0x18227b3bb: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5627;

    // 0x18227b3cf: sub r15, r14
    r15 = v6075;

    // 0x18227b3e3: mov rax, rsi
    rax = v6168;

    // 0x18227b3e6: sub r15, rdx
    r15 = v6471;

    // 0x18227b3fe: or r13, rax
    r13 = v6493;

    // 0x18227b401: or r13, qword ptr [rbp - 0x20]
    r13 = v5856;

    // 0x18227b40d: add r13, qword ptr [rbp - 0xf0]
    r13 = v3536;

    // 0x18227b42d: add rax, r8
    rax = v6568;

    // 0x18227b447: add rax, qword ptr [rbp - 0xe8]
    rax = v3242;

    // 0x18227b452: add rax, r10
    rax = v6609;

    // 0x18227b458: add rax, r14
    rax = v6625;

    // 0x18227b45b: add rax, rdx
    rax = v6633;

    // 0x18227b45e: add rax, rsi
    rax = v6641;

    // 0x18227b479: pop rbp
    rbp = v2057;

    // 0x1822214a1: mov rsp, r12
    rsp = v6210;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v5930;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6202;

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
    rcx = v6319;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6430;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6539;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v6755;

    // 0x18005c632: mov rsi, rdx
    rsi = v6709;

    // 0x18005c639: mov rax, rsi
    rax = v6821;

    // 0x18005c640: mov rcx, rsi
    rcx = v6821;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v6876;

    // 0x18005c697: mov rax, r11
    rax = v6906;

    // 0x18005c69a: mul r10
    rax = t30;
    rdx = t31;

    // 0x18005c69d: div r8
    rax = t32;
    rdx = t33;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t34;
    *(uint8_t*)0x7fff001fee4e = t35;
    *(uint8_t*)0x7fff001fee4d = t36;
    *(uint8_t*)0x7fff001fee4c = t37;
    *(uint8_t*)0x7fff001fee4b = t38;
    *(uint8_t*)0x7fff001fee4a = t39;
    *(uint8_t*)0x7fff001fee49 = t40;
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
    *(uint8_t*)0x7fff001fee6f = t41;
    *(uint8_t*)0x7fff001fee6e = t42;
    *(uint8_t*)0x7fff001fee6d = t43;
    *(uint8_t*)0x7fff001fee6c = t44;
    *(uint8_t*)0x7fff001fee6b = t45;
    *(uint8_t*)0x7fff001fee6a = t46;
    *(uint8_t*)0x7fff001fee69 = t47;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t48;
    *(uint8_t*)0x7fff001fee76 = t49;
    *(uint8_t*)0x7fff001fee75 = t50;
    *(uint8_t*)0x7fff001fee74 = t51;
    *(uint8_t*)0x7fff001fee73 = t52;
    *(uint8_t*)0x7fff001fee72 = t53;
    *(uint8_t*)0x7fff001fee71 = t54;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t55;
    *(uint8_t*)0x7fff001fee7e = t56;
    *(uint8_t*)0x7fff001fee7d = t57;
    *(uint8_t*)0x7fff001fee7c = t58;
    *(uint8_t*)0x7fff001fee7b = t59;
    *(uint8_t*)0x7fff001fee7a = t60;
    *(uint8_t*)0x7fff001fee79 = t61;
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
    *(uint8_t*)0x7fff001fee97 = t62;
    *(uint8_t*)0x7fff001fee96 = t63;
    *(uint8_t*)0x7fff001fee95 = t64;
    *(uint8_t*)0x7fff001fee94 = t65;
    *(uint8_t*)0x7fff001fee93 = t66;
    *(uint8_t*)0x7fff001fee92 = t67;
    *(uint8_t*)0x7fff001fee91 = t68;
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
    *(uint8_t*)0x7fff001feeaf = t69;
    *(uint8_t*)0x7fff001feeae = t70;
    *(uint8_t*)0x7fff001feead = t71;
    *(uint8_t*)0x7fff001feeac = t72;
    *(uint8_t*)0x7fff001feeab = t73;
    *(uint8_t*)0x7fff001feeaa = t74;
    *(uint8_t*)0x7fff001feea9 = t75;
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
    *(uint8_t*)0x7fff001fef1f = t76;
    *(uint8_t*)0x7fff001fef1e = t77;
    *(uint8_t*)0x7fff001fef1d = t78;
    *(uint8_t*)0x7fff001fef1c = t79;
    *(uint8_t*)0x7fff001fef1b = t80;
    *(uint8_t*)0x7fff001fef1a = t81;
    *(uint8_t*)0x7fff001fef19 = t82;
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
    *(uint8_t*)0x7fff001fef5f = t83;
    *(uint8_t*)0x7fff001fef5e = t84;
    *(uint8_t*)0x7fff001fef5d = t85;
    *(uint8_t*)0x7fff001fef5c = t86;
    *(uint8_t*)0x7fff001fef5b = t87;
    *(uint8_t*)0x7fff001fef5a = t88;
    *(uint8_t*)0x7fff001fef59 = t89;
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
    *(uint8_t*)0x7fff001fef77 = t90;
    *(uint8_t*)0x7fff001fef76 = t91;
    *(uint8_t*)0x7fff001fef75 = t92;
    *(uint8_t*)0x7fff001fef74 = t93;
    *(uint8_t*)0x7fff001fef73 = t94;
    *(uint8_t*)0x7fff001fef72 = t95;
    *(uint8_t*)0x7fff001fef71 = t96;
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
    *(uint8_t*)0x7fff001fefa7 = t97;
    *(uint8_t*)0x7fff001fefa6 = t98;
    *(uint8_t*)0x7fff001fefa5 = t99;
    *(uint8_t*)0x7fff001fefa4 = t100;
    *(uint8_t*)0x7fff001fefa3 = t101;
    *(uint8_t*)0x7fff001fefa2 = t102;
    *(uint8_t*)0x7fff001fefa1 = t103;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t104;
    *(uint8_t*)0x7fff001fefae = t105;
    *(uint8_t*)0x7fff001fefad = t106;
    *(uint8_t*)0x7fff001fefac = t107;
    *(uint8_t*)0x7fff001fefab = t108;
    *(uint8_t*)0x7fff001fefaa = t109;
    *(uint8_t*)0x7fff001fefa9 = t110;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t34;
    *(uint8_t*)0x7fff001fee26 = t35;
    *(uint8_t*)0x7fff001fee25 = t36;
    *(uint8_t*)0x7fff001fee24 = t37;
    *(uint8_t*)0x7fff001fee23 = t38;
    *(uint8_t*)0x7fff001fee22 = t39;
    *(uint8_t*)0x7fff001fee21 = t40;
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

    // 0x1822215c2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822c0633: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822c0644: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18227a7c1: push rbp
    *(uint8_t*)0x7fff001fee37 = t90;
    *(uint8_t*)0x7fff001fee36 = t91;
    *(uint8_t*)0x7fff001fee35 = t92;
    *(uint8_t*)0x7fff001fee34 = t93;
    *(uint8_t*)0x7fff001fee33 = t94;
    *(uint8_t*)0x7fff001fee32 = t95;
    *(uint8_t*)0x7fff001fee31 = t96;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18227a7d0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x6b;
    *(uint8_t*)0x7fff001fedde = 0x16;
    *(uint8_t*)0x7fff001feddd = 0x1d;
    *(uint8_t*)0x7fff001feddc = 0xb0;
    *(uint8_t*)0x7fff001feddb = 0xc0;
    *(uint8_t*)0x7fff001fedda = 0xb6;
    *(uint8_t*)0x7fff001fedd9 = 0x21;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x18227a7de: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x18227a7e7: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t111;
    *(uint8_t*)0x7fff001fed0e = t112;
    *(uint8_t*)0x7fff001fed0d = t113;
    *(uint8_t*)0x7fff001fed0c = t114;
    *(uint8_t*)0x7fff001fed0b = t115;
    *(uint8_t*)0x7fff001fed0a = t116;
    *(uint8_t*)0x7fff001fed09 = t117;
    *(uint64_t*)0x7fff001fed08 = v2820;

    // 0x18227a812: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xe1698f8a54466377;

    // 0x18227a815: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x18227a826: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xe1698f8a54466378;

    // 0x18227a830: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2880;

    // 0x18227a841: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x26d2059731ef6f76;

    // 0x18227a852: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x26d2059731ef6f75;

    // 0x18227a858: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18227a86a: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t118;
    *(uint8_t*)0x7fff001fed56 = t119;
    *(uint8_t*)0x7fff001fed55 = t120;
    *(uint8_t*)0x7fff001fed54 = t121;
    *(uint8_t*)0x7fff001fed53 = t122;
    *(uint8_t*)0x7fff001fed52 = t123;
    *(uint8_t*)0x7fff001fed51 = t124;
    *(uint64_t*)0x7fff001fed50 = v2943;

    // 0x18227a876: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t125;
    *(uint8_t*)0x7fff001fee16 = t126;
    *(uint8_t*)0x7fff001fee15 = t127;
    *(uint8_t*)0x7fff001fee14 = t128;
    *(uint8_t*)0x7fff001fee13 = t129;
    *(uint8_t*)0x7fff001fee12 = t130;
    *(uint8_t*)0x7fff001fee11 = t131;
    *(uint64_t*)0x7fff001fee10 = v2956;

    // 0x18227a87f: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t132;
    *(uint8_t*)0x7fff001fed26 = t133;
    *(uint8_t*)0x7fff001fed25 = t134;
    *(uint8_t*)0x7fff001fed24 = t135;
    *(uint8_t*)0x7fff001fed23 = t136;
    *(uint8_t*)0x7fff001fed22 = t137;
    *(uint8_t*)0x7fff001fed21 = t138;
    *(uint64_t*)0x7fff001fed20 = v2969;

    // 0x18227a88e: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t139;
    *(uint8_t*)0x7fff001fed2e = t140;
    *(uint8_t*)0x7fff001fed2d = t141;
    *(uint8_t*)0x7fff001fed2c = t142;
    *(uint8_t*)0x7fff001fed2b = t143;
    *(uint8_t*)0x7fff001fed2a = t144;
    *(uint8_t*)0x7fff001fed29 = t145;
    *(uint64_t*)0x7fff001fed28 = v2982;

    // 0x18227a89d: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t146;
    *(uint8_t*)0x7fff001fed1e = t147;
    *(uint8_t*)0x7fff001fed1d = t148;
    *(uint8_t*)0x7fff001fed1c = t149;
    *(uint8_t*)0x7fff001fed1b = t150;
    *(uint8_t*)0x7fff001fed1a = t151;
    *(uint8_t*)0x7fff001fed19 = t152;
    *(uint64_t*)0x7fff001fed18 = v2995;

    // 0x18227a8ac: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t153;
    *(uint8_t*)0x7fff001fed16 = t154;
    *(uint8_t*)0x7fff001fed15 = t155;
    *(uint8_t*)0x7fff001fed14 = t156;
    *(uint8_t*)0x7fff001fed13 = t157;
    *(uint8_t*)0x7fff001fed12 = t158;
    *(uint8_t*)0x7fff001fed11 = t159;
    *(uint64_t*)0x7fff001fed10 = v3008;

    // 0x18227a8bb: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3021;

    // 0x18227a8e6: cmp r10, r9
    *(bytes<0>*)<sym> = v3051;

    // 0x18227a91a: mov qword ptr [rdi + rdx], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x38;
    *(uint64_t*)0x18 = v3114;

    // 0x18227a942: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7 = 0x78;
    *(uint8_t*)0x6 = 0x17;
    *(uint8_t*)0x5 = 0x4b;
    *(uint8_t*)0x4 = 0x1e;
    *(uint8_t*)0x3 = 0xfe;
    *(uint8_t*)0x2 = 0x88;
    *(uint8_t*)0x1 = 0x29;
    *(uint64_t*)0x0 = v3158;

    // 0x18227a993: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x92;
    *(uint8_t*)0x7fff001fed32 = 0xbb;
    *(uint8_t*)0x7fff001fed31 = 0x6a;
    *(uint64_t*)0x7fff001fed30 = v3263;

    // 0x18227a9a4: mov qword ptr [rdx + rax], r9
    *(uint8_t*)0x1821d38a7 = 0x0;
    *(uint8_t*)0x1821d38a6 = 0x0;
    *(uint8_t*)0x1821d38a5 = 0x0;
    *(uint8_t*)0x1821d38a4 = 0x0;
    *(uint8_t*)0x1821d38a3 = 0x92;
    *(uint8_t*)0x1821d38a2 = 0xbb;
    *(uint8_t*)0x1821d38a1 = 0x6a;
    *(uint64_t*)0x1821d38a0 = v3263;

    // 0x18227a9bf: cmp r8, rax
    *(bytes<0>*)<sym> = 0x329bcd25cbe1dc7b;

    // 0x18227a9c2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18227a9d3: cmp r8, rax
    *(bytes<0>*)<sym> = 0x329bcd25cbe1dc7c;

    // 0x18227aa1f: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2912;

    // 0x18227aa46: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xbd;
    *(uint64_t*)0x7fff001fed48 = v3242;

    // 0x18227aa7c: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x19;
    *(uint8_t*)0x7fff001fed3a = 0xb2;
    *(uint8_t*)0x7fff001fed39 = 0x8;
    *(uint64_t*)0x7fff001fed38 = v3515;

    // 0x18227aa90: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0xe6;
    *(uint8_t*)0x7fff001fed42 = 0x4d;
    *(uint8_t*)0x7fff001fed41 = 0xf7;
    *(uint64_t*)0x7fff001fed40 = v3536;

    // 0x18227aaab: mov qword ptr [r10 + rax], r9
    *(uint8_t*)0x1821d38af = 0x0;
    *(uint8_t*)0x1821d38ae = 0x0;
    *(uint8_t*)0x1821d38ad = 0x0;
    *(uint8_t*)0x1821d38ac = 0x0;
    *(uint8_t*)0x1821d38ab = 0xe6;
    *(uint8_t*)0x1821d38aa = 0x4d;
    *(uint8_t*)0x1821d38a9 = 0xf7;
    *(uint64_t*)0x1821d38a8 = v3561;

    // 0x18227aabd: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3594;

    // 0x18227ab6b: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t160;
    *(uint8_t*)0x7fff001fed6e = t161;
    *(uint8_t*)0x7fff001fed6d = t162;
    *(uint8_t*)0x7fff001fed6c = t163;
    *(uint8_t*)0x7fff001fed6b = t164;
    *(uint8_t*)0x7fff001fed6a = t165;
    *(uint8_t*)0x7fff001fed69 = t166;
    *(uint64_t*)0x7fff001fed68 = v3785;

    // 0x18227abff: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0xd1;
    *(uint8_t*)0x7fff001fed5e = 0xd0;
    *(uint8_t*)0x7fff001fed5d = 0x4b;
    *(uint8_t*)0x7fff001fed5c = 0x82;
    *(uint8_t*)0x7fff001fed5b = 0xd9;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xe0;
    *(uint64_t*)0x7fff001fed58 = v3961;

    // 0x18227ac24: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xaaa85694c8e7037d;

    // 0x18227ac2b: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4020;

    // 0x18227ac35: mov dword ptr [rbp - 0x38], ebx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x18227ac76: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8c1534aedc609590;

    // 0x18227ac7d: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4124;

    // 0x18227ac8b: mov dword ptr [rbp - 0x3c], r9d
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x18227acd2: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa68c7ea68f6334a;

    // 0x18227acd8: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4239;

    // 0x18227ace2: mov dword ptr [rbp - 0x34], edx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x18227ad78: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xb0;
    *(uint8_t*)0x7fff001fedb6 = 0x7a;
    *(uint8_t*)0x7fff001fedb5 = 0x33;
    *(uint8_t*)0x7fff001fedb4 = 0x75;
    *(uint8_t*)0x7fff001fedb3 = 0x78;
    *(uint8_t*)0x7fff001fedb2 = 0x7e;
    *(uint8_t*)0x7fff001fedb1 = 0xfb;
    *(uint64_t*)0x7fff001fedb0 = v4414;

    // 0x18227ad96: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xd1;
    *(uint8_t*)0x7fff001fedae = 0x66;
    *(uint8_t*)0x7fff001fedad = 0x11;
    *(uint8_t*)0x7fff001fedac = 0xe7;
    *(uint8_t*)0x7fff001fedab = 0xf6;
    *(uint8_t*)0x7fff001fedaa = 0xe7;
    *(uint8_t*)0x7fff001feda9 = 0x51;
    *(uint64_t*)0x7fff001feda8 = v4454;

    // 0x18227ada3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4476;

    // 0x18227adb1: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x62;

    // 0x18227adba: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4513;

    // 0x18227ade8: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4263;

    // 0x18227ae23: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xfb;
    *(uint8_t*)0x7fff001fedbe = 0x42;
    *(uint8_t*)0x7fff001fedbd = 0x20;
    *(uint8_t*)0x7fff001fedbc = 0x33;
    *(uint8_t*)0x7fff001fedbb = 0x7;
    *(uint8_t*)0x7fff001fedba = 0xde;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v4641;

    // 0x18227ae58: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4705;

    // 0x18227af17: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xb0;
    *(uint8_t*)0x7fff001fedce = 0x2a;
    *(uint8_t*)0x7fff001fedcd = 0x67;
    *(uint8_t*)0x7fff001fedcc = 0x92;
    *(uint8_t*)0x7fff001fedcb = 0x74;
    *(uint8_t*)0x7fff001fedca = 0x1d;
    *(uint8_t*)0x7fff001fedc9 = 0x71;
    *(uint64_t*)0x7fff001fedc8 = v4932;

    // 0x18227af32: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x22;
    *(uint8_t*)0x7fff001fedd6 = 0x98;
    *(uint8_t*)0x7fff001fedd5 = 0xcf;
    *(uint8_t*)0x7fff001fedd4 = 0x24;
    *(uint8_t*)0x7fff001fedd3 = 0x8f;
    *(uint8_t*)0x7fff001fedd2 = 0x24;
    *(uint8_t*)0x7fff001fedd1 = 0x1a;
    *(uint64_t*)0x7fff001fedd0 = v4972;

    // 0x18227af50: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5011;

    // 0x18227afd6: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5166;

    // 0x18227b033: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x18227b0c4: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5459;

    // 0x18227b111: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc019f9f2977aa97a;

    // 0x18227b14a: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0xb7;
    *(uint8_t*)0x7fff001fee1e = 0xa5;
    *(uint8_t*)0x7fff001fee1d = 0xc5;
    *(uint8_t*)0x7fff001fee1c = 0xf1;
    *(uint8_t*)0x7fff001fee1b = 0xd9;
    *(uint8_t*)0x7fff001fee1a = 0x25;
    *(uint8_t*)0x7fff001fee19 = 0x4c;
    *(uint64_t*)0x7fff001fee18 = v5627;

    // 0x18227b188: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x47;
    *(uint8_t*)0x7fff001fee26 = 0x2c;
    *(uint8_t*)0x7fff001fee25 = 0xe0;
    *(uint8_t*)0x7fff001fee24 = 0xdf;
    *(uint8_t*)0x7fff001fee23 = 0x6a;
    *(uint8_t*)0x7fff001fee22 = 0xf0;
    *(uint8_t*)0x7fff001fee21 = 0x11;
    *(uint64_t*)0x7fff001fee20 = v5719;

    // 0x18227b208: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5856;

    // 0x18227b235: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = 0x47;
    *(uint8_t*)0x7fff001fee46 = 0x2c;
    *(uint8_t*)0x7fff001fee45 = 0xe0;
    *(uint8_t*)0x7fff001fee44 = 0xdf;
    *(uint8_t*)0x7fff001fee43 = 0x6a;
    *(uint8_t*)0x7fff001fee42 = 0xf0;
    *(uint8_t*)0x7fff001fee41 = 0x11;
    *(uint64_t*)0x7fff001fee40 = v5727;

    // 0x18227b238: mov qword ptr [rax + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v5930;

    // 0x18227b27e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x2e;
    *(uint8_t*)0x7fff001fee06 = 0xfd;
    *(uint8_t*)0x7fff001fee05 = 0x7a;
    *(uint8_t*)0x7fff001fee04 = 0x86;
    *(uint8_t*)0x7fff001fee03 = 0x16;
    *(uint8_t*)0x7fff001fee02 = 0x2c;
    *(uint8_t*)0x7fff001fee01 = 0x28;
    *(uint64_t*)0x7fff001fee00 = v6005;

    // 0x18227b31d: mov qword ptr [r12 + 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = t167;
    *(uint8_t*)0x7fff001feeae = t168;
    *(uint8_t*)0x7fff001feead = t169;
    *(uint8_t*)0x7fff001feeac = t170;
    *(uint8_t*)0x7fff001feeab = t171;
    *(uint8_t*)0x7fff001feeaa = t172;
    *(uint8_t*)0x7fff001feea9 = t173;
    *(uint64_t*)0x7fff001feea8 = v6202;

    // 0x18227b368: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = t174;
    *(uint8_t*)0x7fff001fefa6 = t175;
    *(uint8_t*)0x7fff001fefa5 = t176;
    *(uint8_t*)0x7fff001fefa4 = t177;
    *(uint8_t*)0x7fff001fefa3 = t178;
    *(uint8_t*)0x7fff001fefa2 = t179;
    *(uint8_t*)0x7fff001fefa1 = t180;
    *(uint64_t*)0x7fff001fefa0 = v6319;

    // 0x18227b3ac: mov qword ptr [r12 + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = t181;
    *(uint8_t*)0x7fff001fefae = t182;
    *(uint8_t*)0x7fff001fefad = t183;
    *(uint8_t*)0x7fff001fefac = t184;
    *(uint8_t*)0x7fff001fefab = t185;
    *(uint8_t*)0x7fff001fefaa = t186;
    *(uint8_t*)0x7fff001fefa9 = t187;
    *(uint64_t*)0x7fff001fefa8 = v6430;

    // 0x18227b414: mov qword ptr [r12 + 0x188], r13
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xe6;
    *(uint8_t*)0x7fff001fefca = 0x4d;
    *(uint8_t*)0x7fff001fefc9 = 0xf7;
    *(uint64_t*)0x7fff001fefc8 = v6539;

    // 0x18227b430: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x1e;
    *(uint8_t*)0x7fff001fefde = 0xbb;
    *(uint8_t*)0x7fff001fefdd = 0x4b;
    *(uint8_t*)0x7fff001fefdc = 0x34;
    *(uint8_t*)0x7fff001fefdb = 0x8b;
    *(uint8_t*)0x7fff001fefda = 0x65;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v6576;

    // 0x1822214a4: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x14;
    *(uint64_t*)0x7fff001fee38 = 0x1822214a9;

    // 0x1822214b1: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x14;
    *(uint64_t*)0x7fff001feff8 = 0x1822214b6;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t188;
    *(uint8_t*)0x7fff001feff6 = t189;
    *(uint8_t*)0x7fff001feff5 = t190;
    *(uint8_t*)0x7fff001feff4 = t191;
    *(uint8_t*)0x7fff001feff3 = t192;
    *(uint8_t*)0x7fff001feff2 = t193;
    *(uint8_t*)0x7fff001feff1 = t194;
    *(uint64_t*)0x7fff001feff0 = v6745;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t195;
    *(uint8_t*)0x7fff001fefee = t196;
    *(uint8_t*)0x7fff001fefed = t197;
    *(uint8_t*)0x7fff001fefec = t198;
    *(uint8_t*)0x7fff001fefeb = t199;
    *(uint8_t*)0x7fff001fefea = t200;
    *(uint8_t*)0x7fff001fefe9 = t201;
    *(uint64_t*)0x7fff001fefe8 = v6735;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t202;
    *(uint8_t*)0x7fff001fefe6 = t203;
    *(uint8_t*)0x7fff001fefe5 = t204;
    *(uint8_t*)0x7fff001fefe4 = t205;
    *(uint8_t*)0x7fff001fefe3 = t206;
    *(uint8_t*)0x7fff001fefe2 = t207;
    *(uint8_t*)0x7fff001fefe1 = t208;
    *(uint64_t*)0x7fff001fefe0 = v6701;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v6757;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t209;
```
