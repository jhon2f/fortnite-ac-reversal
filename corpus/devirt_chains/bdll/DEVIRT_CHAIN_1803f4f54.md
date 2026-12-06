# Devirtualized pseudocode — chain bdll_1803f4f54

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f4f54` |
| seed | `0xe6945352751f76d0` |
| insns_emulated | `1043` |
| expected_insns | `949` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 911 |
| raw mem_writes | 1244 |
| stmts after lifting | 2155 |
| constant-only writes before fold | 1499 |
| constant-only writes after fold  | 1499 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 805 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v6653 - v6655)
    t2 = (v7208 * v7210)
    t3 = (v7220 * v7216)
    t4 = (v7222 + v7212)
    t5 = (v7234 * v7210)
    t6 = (v7216 * v7206)
    t7 = (v7240 + v7236)
    t8 = (v7645 * v7643)
    t9 = (v7651 >> 0x20)
   t10 = (v7660 >> 0x3c)
   t11 = (v7653 >> (zext<64>(extract<7:0>(v7662)) & 0x3f))
   t12 = (v7669 ^ v7647)
   t13 = (v7676 * v7643)
   t14 = (v7683 ^ v7531)
   t15 = (v7694 * v7687)
   t16 = (v7700 ^ v7696)
   t17 = (v7709 * v7687)
   t18 = (v7715 ^ v7711)
   t19 = (v7724 * v7687)
   t20 = (v7730 ^ v7726)
   t21 = extract<63:56>(v2059)
   t22 = extract<55:48>(v2059)
   t23 = extract<47:40>(v2059)
   t24 = extract<39:32>(v2059)
   t25 = extract<31:24>(v2059)
   t26 = extract<23:16>(v2059)
   t27 = extract<15:8>(v2059)
   t28 = extract<63:56>(v2050)
   t29 = extract<55:48>(v2050)
   t30 = extract<47:40>(v2050)
   t31 = extract<39:32>(v2050)
   t32 = extract<31:24>(v2050)
   t33 = extract<23:16>(v2050)
   t34 = extract<15:8>(v2050)
   t35 = extract<63:56>(v2056)
   t36 = extract<55:48>(v2056)
   t37 = extract<47:40>(v2056)
   t38 = extract<39:32>(v2056)
   t39 = extract<31:24>(v2056)
   t40 = extract<23:16>(v2056)
   t41 = extract<15:8>(v2056)
   t42 = extract<63:56>(v2048)
   t43 = extract<55:48>(v2048)
   t44 = extract<47:40>(v2048)
   t45 = extract<39:32>(v2048)
   t46 = extract<31:24>(v2048)
   t47 = extract<23:16>(v2048)
   t48 = extract<15:8>(v2048)
   t49 = extract<63:56>(v2049)
   t50 = extract<55:48>(v2049)
   t51 = extract<47:40>(v2049)
   t52 = extract<39:32>(v2049)
   t53 = extract<31:24>(v2049)
   t54 = extract<23:16>(v2049)
   t55 = extract<15:8>(v2049)
   t56 = extract<63:56>(v2055)
   t57 = extract<55:48>(v2055)
   t58 = extract<47:40>(v2055)
   t59 = extract<39:32>(v2055)
   t60 = extract<31:24>(v2055)
   t61 = extract<23:16>(v2055)
   t62 = extract<15:8>(v2055)
   t63 = extract<63:56>(v2054)
   t64 = extract<55:48>(v2054)
   t65 = extract<47:40>(v2054)
   t66 = extract<39:32>(v2054)
   t67 = extract<31:24>(v2054)
   t68 = extract<23:16>(v2054)
   t69 = extract<15:8>(v2054)
   t70 = extract<63:56>(v2051)
   t71 = extract<55:48>(v2051)
   t72 = extract<47:40>(v2051)
   t73 = extract<39:32>(v2051)
   t74 = extract<31:24>(v2051)
   t75 = extract<23:16>(v2051)
   t76 = extract<15:8>(v2051)
   t77 = extract<63:56>(v2247)
   t78 = extract<55:48>(v2247)
   t79 = extract<47:40>(v2247)
   t80 = extract<39:32>(v2247)
   t81 = extract<31:24>(v2247)
   t82 = extract<23:16>(v2247)
   t83 = extract<15:8>(v2247)
   t84 = extract<63:56>(v2058)
   t85 = extract<55:48>(v2058)
   t86 = extract<47:40>(v2058)
   t87 = extract<39:32>(v2058)
   t88 = extract<31:24>(v2058)
   t89 = extract<23:16>(v2058)
   t90 = extract<15:8>(v2058)
   t91 = extract<63:56>(v2053)
   t92 = extract<55:48>(v2053)
   t93 = extract<47:40>(v2053)
   t94 = extract<39:32>(v2053)
   t95 = extract<31:24>(v2053)
   t96 = extract<23:16>(v2053)
   t97 = extract<15:8>(v2053)
   t98 = extract<63:56>(v2057)
   t99 = extract<55:48>(v2057)
  t100 = extract<47:40>(v2057)
  t101 = extract<39:32>(v2057)
  t102 = extract<31:24>(v2057)
  t103 = extract<23:16>(v2057)
  t104 = extract<15:8>(v2057)
  t105 = extract<63:56>(v2818)
  t106 = extract<55:48>(v2818)
  t107 = extract<47:40>(v2818)
  t108 = extract<39:32>(v2818)
  t109 = extract<31:24>(v2818)
  t110 = extract<23:16>(v2818)
  t111 = extract<15:8>(v2818)
  t112 = extract<63:56>(v2831)
  t113 = extract<55:48>(v2831)
  t114 = extract<47:40>(v2831)
  t115 = extract<39:32>(v2831)
  t116 = extract<31:24>(v2831)
  t117 = extract<23:16>(v2831)
  t118 = extract<15:8>(v2831)
  t119 = extract<63:56>(v3032)
  t120 = extract<55:48>(v3032)
  t121 = extract<47:40>(v3032)
  t122 = extract<39:32>(v3032)
  t123 = extract<31:24>(v3032)
  t124 = extract<23:16>(v3032)
  t125 = extract<15:8>(v3032)
  t126 = extract<63:56>(v3045)
  t127 = extract<55:48>(v3045)
  t128 = extract<47:40>(v3045)
  t129 = extract<39:32>(v3045)
  t130 = extract<31:24>(v3045)
  t131 = extract<23:16>(v3045)
  t132 = extract<15:8>(v3045)
  t133 = extract<63:56>(v3058)
  t134 = extract<55:48>(v3058)
  t135 = extract<47:40>(v3058)
  t136 = extract<39:32>(v3058)
  t137 = extract<31:24>(v3058)
  t138 = extract<23:16>(v3058)
  t139 = extract<15:8>(v3058)
  t140 = extract<63:56>(v3071)
  t141 = extract<55:48>(v3071)
  t142 = extract<47:40>(v3071)
  t143 = extract<39:32>(v3071)
  t144 = extract<31:24>(v3071)
  t145 = extract<23:16>(v3071)
  t146 = extract<15:8>(v3071)
  t147 = extract<63:56>(v3097)
  t148 = extract<55:48>(v3097)
  t149 = extract<47:40>(v3097)
  t150 = extract<39:32>(v3097)
  t151 = extract<31:24>(v3097)
  t152 = extract<23:16>(v3097)
  t153 = extract<15:8>(v3097)
  t154 = extract<63:56>(v3123)
  t155 = extract<55:48>(v3123)
  t156 = extract<47:40>(v3123)
  t157 = extract<39:32>(v3123)
  t158 = extract<31:24>(v3123)
  t159 = extract<23:16>(v3123)
  t160 = extract<15:8>(v3123)
  t161 = extract<63:56>(v6732)
  t162 = extract<55:48>(v6732)
  t163 = extract<47:40>(v6732)
  t164 = extract<39:32>(v6732)
  t165 = extract<31:24>(v6732)
  t166 = extract<23:16>(v6732)
  t167 = extract<15:8>(v6732)
  t168 = extract<63:56>(v7067)
  t169 = extract<55:48>(v7067)
  t170 = extract<47:40>(v7067)
  t171 = extract<39:32>(v7067)
  t172 = extract<31:24>(v7067)
  t173 = extract<23:16>(v7067)
  t174 = extract<15:8>(v7067)
  t175 = extract<63:56>(v7102)
  t176 = extract<55:48>(v7102)
  t177 = extract<47:40>(v7102)
  t178 = extract<39:32>(v7102)
  t179 = extract<31:24>(v7102)
  t180 = extract<23:16>(v7102)
  t181 = extract<15:8>(v7102)
  t182 = extract<63:56>(v7256)
  t183 = extract<55:48>(v7256)
  t184 = extract<47:40>(v7256)
  t185 = extract<39:32>(v7256)
  t186 = extract<31:24>(v7256)
  t187 = extract<23:16>(v7256)
  t188 = extract<15:8>(v7256)
  t189 = extract<63:56>(v7567)
  t190 = extract<55:48>(v7567)
  t191 = extract<47:40>(v7567)
  t192 = extract<39:32>(v7567)
  t193 = extract<31:24>(v7567)
  t194 = extract<23:16>(v7567)
  t195 = extract<15:8>(v7567)
  t196 = extract<63:56>(v7525)
  t197 = extract<55:48>(v7525)
  t198 = extract<47:40>(v7525)
  t199 = extract<39:32>(v7525)
  t200 = extract<31:24>(v7525)
  t201 = extract<23:16>(v7525)
  t202 = extract<15:8>(v7525)
  t203 = extract<63:56>(v7559)
  t204 = extract<55:48>(v7559)
  t205 = extract<47:40>(v7559)
  t206 = extract<39:32>(v7559)
  t207 = extract<31:24>(v7559)
  t208 = extract<23:16>(v7559)
  t209 = extract<15:8>(v7559)
  t210 = (v7717 & v7702)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181683f4b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18133af16: mov rbp, rsp
    rbp = v2783;

    // 0x18133af20: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18133af2b: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18133af37: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18133af43: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18133af4b: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x18133af87: mov rcx, rdx
    rcx = v2844;

    // 0x18133af8a: mov r8, rdx
    r8 = v2844;

    // 0x18133afa2: mov rsi, rcx
    rsi = v2933;

    // 0x18133afac: mov rsi, r8
    rsi = v2896;

    // 0x18133afdf: add rax, rdx
    rax = v3010;

    // 0x18133afe2: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x18133afeb: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18133aff7: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x18133b006: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x18133b015: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x18133b030: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x18133b03f: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x18133b04b: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x18133b05a: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x18133b06a: mov rcx, r8
    rcx = v3008;

    // 0x18133b072: mov rax, rsi
    rax = v3149;

    // 0x18133b075: mov r10, rsi
    r10 = v3149;

    // 0x18133b08e: mov r8, rax
    r8 = v3201;

    // 0x18133b095: or rdi, r8
    rdi = v3155;

    // 0x18133b098: mov r8, r10
    r8 = v3164;

    // 0x18133b0b8: mov rbx, r11
    rbx = v2999;

    // 0x18133b0be: mov r15, rcx
    r15 = v3151;

    // 0x18133b0c1: add rdi, rax
    rdi = v3276;

    // 0x18133b0da: mov r10, r9
    r10 = v3026;

    // 0x18133b0dd: mov r11, r9
    r11 = v3026;

    // 0x18133b0ed: mov rcx, r9
    rcx = v3026;

    // 0x18133b102: or r8, rsi
    r8 = v3335;

    // 0x18133b11c: add rdx, r8
    rdx = v3376;

    // 0x18133b14b: mov rdi, r15
    rdi = v3284;

    // 0x18133b172: mov r15, r10
    r15 = v3322;

    // 0x18133b186: mov r14, rsi
    r14 = v3539;

    // 0x18133b197: mov r12, r10
    r12 = v3322;

    // 0x18133b1bc: add rax, rsi
    rax = v3617;

    // 0x18133b1bf: sub rax, rdi
    rax = v3625;

    // 0x18133b1ec: or rsi, r8
    rsi = v3662;

    // 0x18133b1f9: mov r8, qword ptr [rbp - 0x48]
    r8 = v3385;

    // 0x18133b201: add rax, rsi
    rax = v3694;

    // 0x18133b240: mov r13, rsi
    r13 = v3802;

    // 0x18133b268: add rdi, rsi
    rdi = v3860;

    // 0x18133b286: sub rdi, rdx
    rdi = v3868;

    // 0x18133b289: mov r14, qword ptr [rbp - 0x28]
    r14 = v2879;

    // 0x18133b29f: or rcx, rsi
    rcx = v3891;

    // 0x18133b2b0: add rax, rcx
    rax = v3946;

    // 0x18133b2b3: mov rcx, rax
    rcx = v3967;

    // 0x18133b2ce: mov rdx, r8
    rdx = v3990;

    // 0x18133b2ee: mov rax, r15
    rax = v4045;

    // 0x18133b31e: add r13, rax
    r13 = v4104;

    // 0x18133b32b: mov r10, qword ptr [rbp - 0x40]
    r10 = v3136;

    // 0x18133b32f: mov rcx, r10
    rcx = v4129;

    // 0x18133b33c: sub r13, rdx
    r13 = v4119;

    // 0x18133b343: mov rdi, r14
    rdi = v3906;

    // 0x18133b346: mov r15, r10
    r15 = v4129;

    // 0x18133b365: mov r11, r10
    r11 = v4129;

    // 0x18133b36f: mov rcx, r11
    rcx = v4213;

    // 0x18133b376: mov rax, r11
    rax = v4213;

    // 0x18133b38d: mov r12, r10
    r12 = v4129;

    // 0x18133b397: mov rcx, r12
    rcx = v4260;

    // 0x18133b39e: mov r11, r12
    r11 = v4260;

    // 0x18133b3c0: mov r14, r10
    r14 = v4129;

    // 0x18133b3ca: mov rcx, r14
    rcx = v4322;

    // 0x18133b3d1: mov r12, r14
    r12 = v4322;

    // 0x18133b41b: mov r14, r10
    r14 = v4129;

    // 0x18133b425: mov rcx, r14
    rcx = v4424;

    // 0x18133b42c: mov r12, r14
    r12 = v4424;

    // 0x18133b45e: mov rax, qword ptr [rbp - 0x38]
    rax = v3294;

    // 0x18133b47f: mov rax, r8
    rax = v3990;

    // 0x18133b485: sub rax, rdx
    rax = v4544;

    // 0x18133b488: mov rdx, rax
    rdx = v4552;

    // 0x18133b495: mov r8, qword ptr [rbp - 0x18]
    r8 = v3084;

    // 0x18133b499: mov rbx, r8
    rbx = v4564;

    // 0x18133b4a3: mov rcx, rbx
    rcx = v4575;

    // 0x18133b4aa: mov rax, rbx
    rax = v4575;

    // 0x18133b4b8: imul rdx, rcx
    rdx = v4560;

    // 0x18133b4d4: mov r9, r8
    r9 = v4564;

    // 0x18133b4de: mov rcx, r9
    rcx = v4643;

    // 0x18133b4e5: mov rdx, r9
    rdx = v4643;

    // 0x18133b4f9: mov r14, r8
    r14 = v4564;

    // 0x18133b503: mov rcx, r14
    rcx = v4683;

    // 0x18133b50a: mov r12, r14
    r12 = v4683;

    // 0x18133b53c: mov rbx, r8
    rbx = v4564;

    // 0x18133b546: mov rcx, rbx
    rcx = v4761;

    // 0x18133b54d: mov r14, rbx
    r14 = v4761;

    // 0x18133b56e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2846;

    // 0x18133b5a8: mov rdx, r8
    rdx = v4564;

    // 0x18133b5b2: mov rcx, rdx
    rcx = v4891;

    // 0x18133b5b9: mov r12, rdx
    r12 = v4891;

    // 0x18133b5fa: sub r8, r9
    r8 = v4974;

    // 0x18133b60e: mov rcx, r10
    rcx = v4993;

    // 0x18133b615: mov rdi, r10
    rdi = v4993;

    // 0x18133b624: add r8, r9
    r8 = v4970;

    // 0x18133b631: mov rdx, rdi
    rdx = v5045;

    // 0x18133b63a: mov r14, rsi
    r14 = v4817;

    // 0x18133b63d: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3462;

    // 0x18133b65c: sub r12, r8
    r12 = v5089;

    // 0x18133b66a: sub rdx, r8
    rdx = v5052;

    // 0x18133b66d: sub rdx, r12
    rdx = v5122;

    // 0x18133b67a: mov r8, qword ptr [rbp - 0x30]
    r8 = v3110;

    // 0x18133b67e: mov rax, r8
    rax = v5140;

    // 0x18133b681: xor rax, r9
    rax = v5138;

    // 0x18133b688: mov rcx, rax
    rcx = v5151;

    // 0x18133b68f: mov rsi, rax
    rsi = v5151;

    // 0x18133b6a6: mov r11, rcx
    r11 = v5182;

    // 0x18133b6ba: mov r9, r8
    r9 = v5140;

    // 0x18133b6bd: xor r9, rax
    r9 = v5203;

    // 0x18133b6c4: mov rcx, r9
    rcx = v5214;

    // 0x18133b6cb: mov rdx, r9
    rdx = v5214;

    // 0x18133b6e4: mov rax, qword ptr [rbp - 0xa8]
    rax = v4485;

    // 0x18133b6eb: mov rcx, r10
    rcx = v5069;

    // 0x18133b723: mov rax, r8
    rax = v5140;

    // 0x18133b726: xor rax, rdi
    rax = v5337;

    // 0x18133b72d: mov rcx, rax
    rcx = v5348;

    // 0x18133b734: mov rdx, rax
    rdx = v5348;

    // 0x18133b757: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3417;

    // 0x18133b75e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3485;

    // 0x18133b762: lea rcx, [rcx + rdx]
    rcx = v5412;

    // 0x18133b766: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3641;

    // 0x18133b772: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3717;

    // 0x18133b776: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3757;

    // 0x18133b77a: lea rcx, [rcx + rdx]
    rcx = v5433;

    // 0x18133b77e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3908;

    // 0x18133b78d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3975;

    // 0x18133b791: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4013;

    // 0x18133b798: lea rcx, [rcx + rdx]
    rcx = v5454;

    // 0x18133b7b2: mov rdi, r8
    rdi = v5140;

    // 0x18133b7b5: mov r10, r8
    r10 = v5140;

    // 0x18133b7b8: xor rdi, rdx
    rdi = v5475;

    // 0x18133b7bf: mov rcx, rdi
    rcx = v5488;

    // 0x18133b7c6: mov r8, rdi
    r8 = v5488;

    // 0x18133b7d0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4518;

    // 0x18133b7d7: add rcx, r15
    rcx = v4195;

    // 0x18133b7da: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4606;

    // 0x18133b80c: mov rbx, r14
    rbx = v5575;

    // 0x18133b81d: mov rdx, r10
    rdx = v5479;

    // 0x18133b820: xor rdx, rax
    rdx = v5595;

    // 0x18133b827: mov rcx, rdx
    rcx = v5606;

    // 0x18133b82e: mov r13, rdx
    r13 = v5606;

    // 0x18133b842: mov rcx, r13
    rcx = v5646;

    // 0x18133b845: sub rcx, qword ptr [rbp - 0x18]
    rcx = v5653;

    // 0x18133b849: sub rcx, r12
    rcx = v5655;

    // 0x18133b84c: mov r14, qword ptr [rbp - 0x10]
    r14 = v5289;

    // 0x18133b850: sub rcx, r14
    rcx = v5663;

    // 0x18133b86a: mov r15, qword ptr [rbp - 0x90]
    r15 = v2844;

    // 0x18133b871: mov r9, r15
    r9 = v5693;

    // 0x18133b87b: mov rcx, r9
    rcx = v5704;

    // 0x18133b882: mov r8, r9
    r8 = v5704;

    // 0x18133b896: mov r10, r15
    r10 = v5693;

    // 0x18133b8a0: mov rcx, r10
    rcx = v5744;

    // 0x18133b8a7: mov rdx, r10
    rdx = v5744;

    // 0x18133b8d9: mov r8, r15
    r8 = v5693;

    // 0x18133b8e3: mov rcx, r8
    rcx = v5822;

    // 0x18133b8ea: mov r9, r8
    r9 = v5822;

    // 0x18133b90f: mov r10, qword ptr [rbp - 0x28]
    r10 = v2879;

    // 0x18133b91d: mov r14, qword ptr [rbp - 0x18]
    r14 = v5026;

    // 0x18133b921: add rsi, r14
    rsi = v5895;

    // 0x18133b924: add rsi, r11
    rsi = v5878;

    // 0x18133b931: sub r8, rsi
    r8 = v5913;

    // 0x18133b94f: mov rdi, r15
    rdi = v5693;

    // 0x18133b959: mov rcx, rdi
    rcx = v5960;

    // 0x18133b960: mov r9, rdi
    r9 = v5960;

    // 0x18133b989: mov r9, rax
    r9 = v6031;

    // 0x18133b996: mov rdi, r15
    rdi = v5693;

    // 0x18133b9a0: mov rcx, rdi
    rcx = v6046;

    // 0x18133b9a7: mov r10, rdi
    r10 = v6046;

    // 0x18133b9c8: mov rcx, r10
    rcx = v6095;

    // 0x18133b9cb: sub rcx, r14
    rcx = v6113;

    // 0x18133b9ce: sub rcx, r12
    rcx = v6115;

    // 0x18133b9d1: sub rcx, qword ptr [rbp - 0x10]
    rcx = v6123;

    // 0x18133b9d5: sub rcx, r11
    rcx = v6131;

    // 0x18133b9d8: sub rcx, r8
    rcx = v6139;

    // 0x18133b9e8: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2805;

    // 0x18133b9ef: add rsi, rdi
    rsi = v6165;

    // 0x18133b9f2: add rsi, r8
    rsi = v6167;

    // 0x18133b9f9: mov r15, r9
    r15 = v6077;

    // 0x18133ba0d: add rsi, rax
    rsi = v6202;

    // 0x18133ba22: mov r9, qword ptr [rbp - 0x30]
    r9 = v3110;

    // 0x18133ba26: sub rax, r9
    rax = v6231;

    // 0x18133ba40: mov r8, qword ptr [rbp - 0x40]
    r8 = v3136;

    // 0x18133ba44: mov rdx, r8
    rdx = v6260;

    // 0x18133ba4e: mov rcx, rdx
    rcx = v6271;

    // 0x18133ba55: mov rsi, rdx
    rsi = v6271;

    // 0x18133ba70: mov rdx, r8
    rdx = v6260;

    // 0x18133ba7a: mov rcx, rdx
    rcx = v6322;

    // 0x18133ba7d: mov r8, rdx
    r8 = v6322;

    // 0x18133bab0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5071;

    // 0x18133bab7: mov r10, rdx
    r10 = v6384;

    // 0x18133bac6: sub rcx, rax
    rcx = v6380;

    // 0x18133bad6: mov rax, qword ptr [rbp - 0x38]
    rax = v4836;

    // 0x18133baef: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3385;

    // 0x18133baf7: add rax, rbx
    rax = v6423;

    // 0x18133bb0b: mov rsi, rdx
    rsi = v6384;

    // 0x18133bb0e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5045;

    // 0x18133bb15: mov r8, rax
    r8 = v6454;

    // 0x18133bb1c: sub rdx, rdi
    rdx = v6480;

    // 0x18133bb1f: mov r9, rdi
    r9 = v6472;

    // 0x18133bb33: mov rax, qword ptr [rbp - 0xa8]
    rax = v5271;

    // 0x18133bb45: sub r13, r9
    r13 = v6549;

    // 0x18133bb48: sub r13, rdi
    r13 = v6557;

    // 0x18133bb5c: mov r13, rax
    r13 = v6532;

    // 0x18133bb5f: add r10, r11
    r10 = v6583;

    // 0x18133bb62: sub r14, r10
    r14 = v6250;

    // 0x18133bb65: mov r12, qword ptr [rbp - 0x60]
    r12 = v5575;

    // 0x18133bb79: or r12, rsi
    r12 = v6476;

    // 0x18133bb84: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2831;

    // 0x18133bb8b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2818;

    // 0x18133bb92: sub rdx, rdi
    rdx = t1;

    // 0x18133bb95: mov rax, rcx
    rax = v6448;

    // 0x18133bb98: mov r14, rcx
    r14 = v6448;

    // 0x18133bb9b: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4952;

    // 0x18133bba2: or rax, r9
    rax = v6669;

    // 0x18133bba5: or rax, r12
    rax = v6637;

    // 0x18133bbc4: add rdx, rdi
    rdx = v6655;

    // 0x18133bbc7: mov r15, qword ptr [rbp - 0x100]
    r15 = v2673;

    // 0x18133bbce: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6210;

    // 0x18133bbd9: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3032;

    // 0x18133bbe0: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5420;

    // 0x18133bbe4: sub rdx, rsi
    rdx = v6766;

    // 0x18133bbeb: add rdx, rsi
    rdx = v6768;

    // 0x18133bbf2: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3045;

    // 0x18133bbf9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5460;

    // 0x18133bbfd: sub rdx, rsi
    rdx = v6801;

    // 0x18133bc04: add rdx, rsi
    rdx = v6803;

    // 0x18133bc11: mov rsi, r10
    rsi = v6836;

    // 0x18133bc14: sub rsi, qword ptr [rbp - 0x30]
    rsi = v6844;

    // 0x18133bc18: add rsi, qword ptr [rbp - 0x110]
    rsi = v3149;

    // 0x18133bc1f: mov rdi, r9
    rdi = v6669;

    // 0x18133bc30: sub rsi, qword ptr [rbp - 0x20]
    rsi = v6854;

    // 0x18133bc34: mov r8, qword ptr [rbp - 0x68]
    r8 = v5923;

    // 0x18133bc3c: or r12, r13
    r12 = v6587;

    // 0x18133bc49: add rdx, r9
    rdx = v6891;

    // 0x18133bc5b: sub r9, rdx
    r9 = v6866;

    // 0x18133bc68: add rdx, r9
    rdx = v6932;

    // 0x18133bc76: sub r9, rdx
    r9 = v6924;

    // 0x18133bc83: add r14, r9
    r14 = v6965;

    // 0x18133bc8a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6077;

    // 0x18133bc8e: or r8, rdx
    r8 = v6979;

    // 0x18133bc91: or rax, r8
    rax = v6981;

    // 0x18133bc94: or rax, r13
    rax = v6587;

    // 0x18133bc97: mov r13, qword ptr [rbp - 0x128]
    r13 = v3058;

    // 0x18133bc9e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5441;

    // 0x18133bca5: sub r13, rcx
    r13 = v7002;

    // 0x18133bcac: add rax, rcx
    rax = v7004;

    // 0x18133bcb6: mov rax, qword ptr [rbp - 0x98]
    rax = v6694;

    // 0x18133bcc0: mov r13, qword ptr [rbp - 0x130]
    r13 = v3071;

    // 0x18133bcc7: sub r13, rcx
    r13 = v7046;

    // 0x18133bcca: or rax, rdx
    rax = v7039;

    // 0x18133bccd: imul r13, rax
    r13 = v7048;

    // 0x18133bcd1: add r13, rcx
    r13 = v7063;

    // 0x18133bcdb: mov r13, qword ptr [rbp - 0x138]
    r13 = v3097;

    // 0x18133bce2: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4505;

    // 0x18133bce9: sub r13, rcx
    r13 = v7086;

    // 0x18133bcec: imul r13, rax
    r13 = v7090;

    // 0x18133bcf0: add r13, rcx
    r13 = v7098;

    // 0x18133bcfa: add r11, qword ptr [rbp - 0x40]
    r11 = v6392;

    // 0x18133bcfe: mov rax, qword ptr [rbp - 0x20]
    rax = v6607;

    // 0x18133bd02: sub r10, rax
    r10 = v6836;

    // 0x18133bd05: add r11, rax
    r11 = v7129;

    // 0x18133bd08: sub r10, rsi
    r10 = v7131;

    // 0x18133bd0b: add r11, rsi
    r11 = v6880;

    // 0x18133bd12: mov r13, rdx
    r13 = v6979;

    // 0x18133bd15: add r11, r10
    r11 = v7163;

    // 0x18133bd1f: mov rax, qword ptr [rbp - 0x48]
    rax = v3385;

    // 0x18133bd28: or rax, r12
    rax = v7197;

    // 0x18133bd39: mov r12, qword ptr [rbp - 0x140]
    r12 = v3123;

    // 0x18133bd40: imul rsi, r12
    rsi = t2;

    // 0x18133bd44: imul rax, r12
    rax = v7210;

    // 0x18133bd52: imul r11, rax
    r11 = t3;

    // 0x18133bd56: add r11, rsi
    r11 = t4;

    // 0x18133bd63: imul rsi, r12
    rsi = t5;

    // 0x18133bd67: imul rax, rcx
    rax = t6;

    // 0x18133bd6b: add rax, rsi
    rax = t7;

    // 0x18133bd72: add rax, r11
    rax = v7226;

    // 0x18133bd7c: mov rax, qword ptr [rbp - 0x90]
    rax = v6095;

    // 0x18133bd87: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6472;

    // 0x18133bd8b: sub rax, rdx
    rax = v7277;

    // 0x18133bd8e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6534;

    // 0x18133bd92: sub rax, rsi
    rax = v7287;

    // 0x18133bd95: mov r8, qword ptr [rbp - 0x58]
    r8 = v6622;

    // 0x18133bd99: sub rax, r8
    rax = v7297;

    // 0x18133bd9c: mov rcx, rax
    rcx = v7307;

    // 0x18133bdac: add rbx, qword ptr [rbp - 0x18]
    rbx = v6425;

    // 0x18133bdb0: add rbx, rdx
    rbx = v7327;

    // 0x18133bdb3: add rbx, rsi
    rbx = v7335;

    // 0x18133bdb6: add rbx, r8
    rbx = v7343;

    // 0x18133bdca: add rcx, rax
    rcx = v7361;

    // 0x18133bdfa: sub r9, r14
    r9 = v6957;

    // 0x18133bdfd: add r9, rax
    r9 = v7413;

    // 0x18133be04: add rdi, qword ptr [rbp - 0x108]
    rdi = v3322;

    // 0x18133be0b: add rdi, qword ptr [rbp - 0x30]
    rdi = v7439;

    // 0x18133be0f: add rdi, qword ptr [rbp - 0xa0]
    rdi = v7447;

    // 0x18133be16: add rdi, r14
    rdi = v7455;

    // 0x18133be19: add rdi, r9
    rdi = v7463;

    // 0x18133be2d: mov r12, r15
    r12 = v6740;

    // 0x18133be37: pop rbp
    rbp = v2057;

    // 0x1803c67c4: mov rsp, r12
    rsp = v7497;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6732;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6782;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6817;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7018;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7067;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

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
    rsi = v7102;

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
    rax = v7169;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7256;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v7541;

    // 0x18000fb7c: mov r9, rcx
    r9 = v7539;

    // 0x18000fb89: mov rdx, r8
    rdx = v7531;

    // 0x18000fb8c: imul rdx, rax
    rdx = t8;

    // 0x18000fb90: mov r10, rdx
    r10 = v7647;

    // 0x18000fb93: shr r10, 0x20
    r10 = t9;

    // 0x18000fb97: mov rcx, rdx
    rcx = v7647;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t10;

    // 0x18000fb9e: shr r10, cl
    r10 = t11;

    // 0x18000fba1: xor r10, rdx
    r10 = t12;

    // 0x18000fba4: imul r10, rax
    r10 = t13;

    // 0x18000fba8: xor r10, r8
    r10 = t14;

    // 0x18000fbb5: imul rax, r10
    rax = t15;

    // 0x18000fbc3: xor rcx, rax
    rcx = t16;

    // 0x18000fbd0: imul rax, r10
    rax = t17;

    // 0x18000fbde: xor r8, rax
    r8 = t18;

    // 0x18000fbeb: imul rax, r10
    rax = t19;

    // 0x18000fbf9: xor rsi, rax
    rsi = t20;

    // 0x18000fbfc: mov r10, rcx
    r10 = v7702;

    // 0x18000fc04: mov rax, r10
    rax = v7739;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t21;
    *(uint8_t*)0x7fff001fee4e = t22;
    *(uint8_t*)0x7fff001fee4d = t23;
    *(uint8_t*)0x7fff001fee4c = t24;
    *(uint8_t*)0x7fff001fee4b = t25;
    *(uint8_t*)0x7fff001fee4a = t26;
    *(uint8_t*)0x7fff001fee49 = t27;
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
    *(uint8_t*)0x7fff001fee7f = t28;
    *(uint8_t*)0x7fff001fee7e = t29;
    *(uint8_t*)0x7fff001fee7d = t30;
    *(uint8_t*)0x7fff001fee7c = t31;
    *(uint8_t*)0x7fff001fee7b = t32;
    *(uint8_t*)0x7fff001fee7a = t33;
    *(uint8_t*)0x7fff001fee79 = t34;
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
    *(uint8_t*)0x7fff001fee27 = t35;
    *(uint8_t*)0x7fff001fee26 = t36;
    *(uint8_t*)0x7fff001fee25 = t37;
    *(uint8_t*)0x7fff001fee24 = t38;
    *(uint8_t*)0x7fff001fee23 = t39;
    *(uint8_t*)0x7fff001fee22 = t40;
    *(uint8_t*)0x7fff001fee21 = t41;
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
    *(uint8_t*)0x7fff001feebf = t42;
    *(uint8_t*)0x7fff001feebe = t43;
    *(uint8_t*)0x7fff001feebd = t44;
    *(uint8_t*)0x7fff001feebc = t45;
    *(uint8_t*)0x7fff001feebb = t46;
    *(uint8_t*)0x7fff001feeba = t47;
    *(uint8_t*)0x7fff001feeb9 = t48;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t49;
    *(uint8_t*)0x7fff001feec6 = t50;
    *(uint8_t*)0x7fff001feec5 = t51;
    *(uint8_t*)0x7fff001feec4 = t52;
    *(uint8_t*)0x7fff001feec3 = t53;
    *(uint8_t*)0x7fff001feec2 = t54;
    *(uint8_t*)0x7fff001feec1 = t55;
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
    *(uint8_t*)0x7fff001feee7 = t56;
    *(uint8_t*)0x7fff001feee6 = t57;
    *(uint8_t*)0x7fff001feee5 = t58;
    *(uint8_t*)0x7fff001feee4 = t59;
    *(uint8_t*)0x7fff001feee3 = t60;
    *(uint8_t*)0x7fff001feee2 = t61;
    *(uint8_t*)0x7fff001feee1 = t62;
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
    *(uint8_t*)0x7fff001feeff = t63;
    *(uint8_t*)0x7fff001feefe = t64;
    *(uint8_t*)0x7fff001feefd = t65;
    *(uint8_t*)0x7fff001feefc = t66;
    *(uint8_t*)0x7fff001feefb = t67;
    *(uint8_t*)0x7fff001feefa = t68;
    *(uint8_t*)0x7fff001feef9 = t69;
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
    *(uint8_t*)0x7fff001fef0f = t70;
    *(uint8_t*)0x7fff001fef0e = t71;
    *(uint8_t*)0x7fff001fef0d = t72;
    *(uint8_t*)0x7fff001fef0c = t73;
    *(uint8_t*)0x7fff001fef0b = t74;
    *(uint8_t*)0x7fff001fef0a = t75;
    *(uint8_t*)0x7fff001fef09 = t76;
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
    *(uint8_t*)0x7fff001fef37 = t77;
    *(uint8_t*)0x7fff001fef36 = t78;
    *(uint8_t*)0x7fff001fef35 = t79;
    *(uint8_t*)0x7fff001fef34 = t80;
    *(uint8_t*)0x7fff001fef33 = t81;
    *(uint8_t*)0x7fff001fef32 = t82;
    *(uint8_t*)0x7fff001fef31 = t83;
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
    *(uint8_t*)0x7fff001fef67 = t84;
    *(uint8_t*)0x7fff001fef66 = t85;
    *(uint8_t*)0x7fff001fef65 = t86;
    *(uint8_t*)0x7fff001fef64 = t87;
    *(uint8_t*)0x7fff001fef63 = t88;
    *(uint8_t*)0x7fff001fef62 = t89;
    *(uint8_t*)0x7fff001fef61 = t90;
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
    *(uint8_t*)0x7fff001fef7f = t91;
    *(uint8_t*)0x7fff001fef7e = t92;
    *(uint8_t*)0x7fff001fef7d = t93;
    *(uint8_t*)0x7fff001fef7c = t94;
    *(uint8_t*)0x7fff001fef7b = t95;
    *(uint8_t*)0x7fff001fef7a = t96;
    *(uint8_t*)0x7fff001fef79 = t97;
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
    *(uint8_t*)0x7fff001fefbf = t98;
    *(uint8_t*)0x7fff001fefbe = t99;
    *(uint8_t*)0x7fff001fefbd = t100;
    *(uint8_t*)0x7fff001fefbc = t101;
    *(uint8_t*)0x7fff001fefbb = t102;
    *(uint8_t*)0x7fff001fefba = t103;
    *(uint8_t*)0x7fff001fefb9 = t104;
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

    // 0x1803f4f6b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181683f5c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181683f6a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x181683f7f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18133af15: push rbp
    *(uint8_t*)0x7fff001fee37 = t98;
    *(uint8_t*)0x7fff001fee36 = t99;
    *(uint8_t*)0x7fff001fee35 = t100;
    *(uint8_t*)0x7fff001fee34 = t101;
    *(uint8_t*)0x7fff001fee33 = t102;
    *(uint8_t*)0x7fff001fee32 = t103;
    *(uint8_t*)0x7fff001fee31 = t104;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18133af24: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xd;
    *(uint8_t*)0x7fff001fed7e = 0x9f;
    *(uint8_t*)0x7fff001fed7d = 0x83;
    *(uint8_t*)0x7fff001fed7c = 0xda;
    *(uint8_t*)0x7fff001fed7b = 0x26;
    *(uint8_t*)0x7fff001fed7a = 0xec;
    *(uint8_t*)0x7fff001fed79 = 0x30;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x18133af30: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t105;
    *(uint8_t*)0x7fff001fed96 = t106;
    *(uint8_t*)0x7fff001fed95 = t107;
    *(uint8_t*)0x7fff001fed94 = t108;
    *(uint8_t*)0x7fff001fed93 = t109;
    *(uint8_t*)0x7fff001fed92 = t110;
    *(uint8_t*)0x7fff001fed91 = t111;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x18133af3c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t112;
    *(uint8_t*)0x7fff001fed9e = t113;
    *(uint8_t*)0x7fff001fed9d = t114;
    *(uint8_t*)0x7fff001fed9c = t115;
    *(uint8_t*)0x7fff001fed9b = t116;
    *(uint8_t*)0x7fff001fed9a = t117;
    *(uint8_t*)0x7fff001fed99 = t118;
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x18133af5d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x817df5fafa812b33;

    // 0x18133af60: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18133af71: cmp r14, rax
    *(bytes<0>*)<sym> = 0x817df5fafa812b34;

    // 0x18133af8d: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v2844;

    // 0x18133af9a: cmp eax, 0x28
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x18133afb3: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1fffc;

    // 0x18133aff0: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t119;
    *(uint8_t*)0x7fff001fed1e = t120;
    *(uint8_t*)0x7fff001fed1d = t121;
    *(uint8_t*)0x7fff001fed1c = t122;
    *(uint8_t*)0x7fff001fed1b = t123;
    *(uint8_t*)0x7fff001fed1a = t124;
    *(uint8_t*)0x7fff001fed19 = t125;
    *(uint64_t*)0x7fff001fed18 = v3032;

    // 0x18133afff: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t126;
    *(uint8_t*)0x7fff001fed16 = t127;
    *(uint8_t*)0x7fff001fed15 = t128;
    *(uint8_t*)0x7fff001fed14 = t129;
    *(uint8_t*)0x7fff001fed13 = t130;
    *(uint8_t*)0x7fff001fed12 = t131;
    *(uint8_t*)0x7fff001fed11 = t132;
    *(uint64_t*)0x7fff001fed10 = v3045;

    // 0x18133b00e: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t133;
    *(uint8_t*)0x7fff001fed0e = t134;
    *(uint8_t*)0x7fff001fed0d = t135;
    *(uint8_t*)0x7fff001fed0c = t136;
    *(uint8_t*)0x7fff001fed0b = t137;
    *(uint8_t*)0x7fff001fed0a = t138;
    *(uint8_t*)0x7fff001fed09 = t139;
    *(uint64_t*)0x7fff001fed08 = v3058;

    // 0x18133b01d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t140;
    *(uint8_t*)0x7fff001fed06 = t141;
    *(uint8_t*)0x7fff001fed05 = t142;
    *(uint8_t*)0x7fff001fed04 = t143;
    *(uint8_t*)0x7fff001fed03 = t144;
    *(uint8_t*)0x7fff001fed02 = t145;
    *(uint8_t*)0x7fff001fed01 = t146;
    *(uint64_t*)0x7fff001fed00 = v3071;

    // 0x18133b02c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3084;

    // 0x18133b038: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t147;
    *(uint8_t*)0x7fff001fecfe = t148;
    *(uint8_t*)0x7fff001fecfd = t149;
    *(uint8_t*)0x7fff001fecfc = t150;
    *(uint8_t*)0x7fff001fecfb = t151;
    *(uint8_t*)0x7fff001fecfa = t152;
    *(uint8_t*)0x7fff001fecf9 = t153;
    *(uint64_t*)0x7fff001fecf8 = v3097;

    // 0x18133b047: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3110;

    // 0x18133b053: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t154;
    *(uint8_t*)0x7fff001fecf6 = t155;
    *(uint8_t*)0x7fff001fecf5 = t156;
    *(uint8_t*)0x7fff001fecf4 = t157;
    *(uint8_t*)0x7fff001fecf3 = t158;
    *(uint8_t*)0x7fff001fecf2 = t159;
    *(uint8_t*)0x7fff001fecf1 = t160;
    *(uint64_t*)0x7fff001fecf0 = v3123;

    // 0x18133b062: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3136;

    // 0x18133b078: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3149;

    // 0x18133b085: cmp edi, 0x38
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133b09f: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133b0c8: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2879;

    // 0x18133b0cc: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3294;

    // 0x18133b0f4: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x32529f;

    // 0x18133b10a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3385;

    // 0x18133b129: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2846;

    // 0x18133b12d: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xcf487c1fec69bdb1;

    // 0x18133b13e: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xcf487c1fec69bdb2;

    // 0x18133b151: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3417;

    // 0x18133b15c: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3485;

    // 0x18133b17c: cmp eax, esi
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x18133b190: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x18133b19e: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x6;

    // 0x18133b1c6: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3641;

    // 0x18133b1e0: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x17fffb669;

    // 0x18133b20e: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3717;

    // 0x18133b212: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3462;

    // 0x18133b21d: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3757;

    // 0x18133b236: cmp edi, esi
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x18133b24a: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x6;

    // 0x18133b26b: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v3322;

    // 0x18133b291: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3908;

    // 0x18133b295: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x3458ef;

    // 0x18133b2d4: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3975;

    // 0x18133b2dc: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4013;

    // 0x18133b2e5: cmp r13d, eax
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x18133b2f8: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x6;

    // 0x18133b34d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x68;

    // 0x18133b44a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xab0dbc3a4f7a3ba9;

    // 0x18133b457: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4485;

    // 0x18133b466: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4505;

    // 0x18133b471: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4518;

    // 0x18133b4bc: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xf9;
    *(uint8_t*)0x7fff001fed6e = 0x5c;
    *(uint8_t*)0x7fff001fed6d = 0x44;
    *(uint8_t*)0x7fff001fed6c = 0x38;
    *(uint8_t*)0x7fff001fed6b = 0xe9;
    *(uint8_t*)0x7fff001fed6a = 0xca;
    *(uint8_t*)0x7fff001fed69 = 0x61;
    *(uint64_t*)0x7fff001fed68 = v4606;

    // 0x18133b583: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4836;

    // 0x18133b5d7: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa7316f4f0d630b4d;

    // 0x18133b5e5: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4952;

    // 0x18133b634: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5045;

    // 0x18133b647: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5071;

    // 0x18133b658: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5026;

    // 0x18133b6e1: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x50;

    // 0x18133b6f0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5271;

    // 0x18133b6fb: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5289;

    // 0x18133b70f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x745bab336d1ebb96;

    // 0x18133b754: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x441a93ac8ee1e1ad;

    // 0x18133b76e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5420;

    // 0x18133b786: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5441;

    // 0x18133b7a1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5460;

    // 0x18133b7e1: mov dword ptr [r11 + rcx], ebx
    *(uint8_t*)0x7fff001fed73 = 0xdd;
    *(uint8_t*)0x7fff001fed72 = 0x5e;
    *(uint8_t*)0x7fff001fed71 = 0x71;
    *(uint8_t*)0x7fff001fed70 = 0xd9;
    *(uint32_t*)0x7fff001fed70 = 0xdd5e71d9;

    // 0x18133b7f9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf1bb6593f612f51d;

    // 0x18133b80f: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5575;

    // 0x18133b937: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5923;

    // 0x18133b983: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x30d160d795c6bc1e;

    // 0x18133b9c1: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x4e;
    *(uint8_t*)0x7fff001feda6 = 0xda;
    *(uint8_t*)0x7fff001feda5 = 0xe6;
    *(uint8_t*)0x7fff001feda4 = 0x9d;
    *(uint8_t*)0x7fff001feda3 = 0xc7;
    *(uint8_t*)0x7fff001feda2 = 0xa;
    *(uint8_t*)0x7fff001feda1 = 0x47;
    *(uint64_t*)0x7fff001feda0 = v6095;

    // 0x18133b9fc: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6077;

    // 0x18133ba10: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0xf3;
    *(uint8_t*)0x7fff001fee0e = 0x3f;
    *(uint8_t*)0x7fff001fee0d = 0x9f;
    *(uint8_t*)0x7fff001fee0c = 0x81;
    *(uint8_t*)0x7fff001fee0b = 0x7b;
    *(uint8_t*)0x7fff001fee0a = 0x53;
    *(uint8_t*)0x7fff001fee09 = 0x55;
    *(uint64_t*)0x7fff001fee08 = v6210;

    // 0x18133bac2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6392;

    // 0x18133bade: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xd1;
    *(uint8_t*)0x7fff001fee1e = 0x20;
    *(uint8_t*)0x7fff001fee1d = 0xac;
    *(uint8_t*)0x7fff001fee1c = 0xee;
    *(uint8_t*)0x7fff001fee1b = 0xb2;
    *(uint8_t*)0x7fff001fee1a = 0xcb;
    *(uint8_t*)0x7fff001fee19 = 0xfc;
    *(uint64_t*)0x7fff001fee18 = v6425;

    // 0x18133bb18: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xc3;
    *(uint8_t*)0x7fff001fedfe = 0x81;
    *(uint8_t*)0x7fff001fedfd = 0x29;
    *(uint8_t*)0x7fff001fedfc = 0x14;
    *(uint8_t*)0x7fff001fedfb = 0x8b;
    *(uint8_t*)0x7fff001fedfa = 0xdf;
    *(uint8_t*)0x7fff001fedf9 = 0xcb;
    *(uint64_t*)0x7fff001fedf8 = v6454;

    // 0x18133bb22: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6472;

    // 0x18133bb3e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6534;

    // 0x18133bb6d: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6607;

    // 0x18133bb75: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6622;

    // 0x18133bbb1: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6694;

    // 0x18133bbd2: mov qword ptr [r15], rsi
    *(uint8_t*)0x7fff001fee47 = 0xf3;
    *(uint8_t*)0x7fff001fee46 = 0x3f;
    *(uint8_t*)0x7fff001fee45 = 0x9f;
    *(uint8_t*)0x7fff001fee44 = 0x81;
    *(uint8_t*)0x7fff001fee43 = 0x7b;
    *(uint8_t*)0x7fff001fee42 = 0x53;
    *(uint8_t*)0x7fff001fee41 = 0x55;
    *(uint64_t*)0x7fff001fee40 = v6742;

    // 0x18133bbd5: mov qword ptr [r15 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t161;
    *(uint8_t*)0x7fff001fee7e = t162;
    *(uint8_t*)0x7fff001fee7d = t163;
    *(uint8_t*)0x7fff001fee7c = t164;
    *(uint8_t*)0x7fff001fee7b = t165;
    *(uint8_t*)0x7fff001fee7a = t166;
    *(uint8_t*)0x7fff001fee79 = t167;
    *(uint64_t*)0x7fff001fee78 = v6732;

    // 0x18133bbee: mov qword ptr [r15 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6782;

    // 0x18133bc07: mov qword ptr [r15 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6817;

    // 0x18133bc57: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6909;

    // 0x18133bc6f: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6942;

    // 0x18133bcaf: mov qword ptr [r15 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v7018;

    // 0x18133bcd4: mov qword ptr [r15 + 0xb8], r13
    *(uint8_t*)0x7fff001feeff = t168;
    *(uint8_t*)0x7fff001feefe = t169;
    *(uint8_t*)0x7fff001feefd = t170;
    *(uint8_t*)0x7fff001feefc = t171;
    *(uint8_t*)0x7fff001feefb = t172;
    *(uint8_t*)0x7fff001feefa = t173;
    *(uint8_t*)0x7fff001feef9 = t174;
    *(uint64_t*)0x7fff001feef8 = v7067;

    // 0x18133bcf3: mov qword ptr [r15 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t175;
    *(uint8_t*)0x7fff001fef66 = t176;
    *(uint8_t*)0x7fff001fef65 = t177;
    *(uint8_t*)0x7fff001fef64 = t178;
    *(uint8_t*)0x7fff001fef63 = t179;
    *(uint8_t*)0x7fff001fef62 = t180;
    *(uint8_t*)0x7fff001fef61 = t181;
    *(uint64_t*)0x7fff001fef60 = v7102;

    // 0x18133bd18: mov qword ptr [r15 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7169;

    // 0x18133bd75: mov qword ptr [r15 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t182;
    *(uint8_t*)0x7fff001fefbe = t183;
    *(uint8_t*)0x7fff001fefbd = t184;
    *(uint8_t*)0x7fff001fefbc = t185;
    *(uint8_t*)0x7fff001fefbb = t186;
    *(uint8_t*)0x7fff001fefba = t187;
    *(uint8_t*)0x7fff001fefb9 = t188;
    *(uint64_t*)0x7fff001fefb8 = v7256;

    // 0x18133bdcd: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x8e;
    *(uint8_t*)0x7fff001fefde = 0x99;
    *(uint8_t*)0x7fff001fefdd = 0x49;
    *(uint8_t*)0x7fff001fefdc = 0xc6;
    *(uint8_t*)0x7fff001fefdb = 0xf6;
    *(uint8_t*)0x7fff001fefda = 0x92;
    *(uint8_t*)0x7fff001fefd9 = 0x98;
    *(uint64_t*)0x7fff001fefd8 = v7373;

    // 0x18133bde5: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7394;

    // 0x1803c67c7: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x67;
    *(uint64_t*)0x7fff001fee38 = 0x1803c67cc;

    // 0x1803c67d4: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x67;
    *(uint64_t*)0x7fff001feff8 = 0x1803c67d9;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t189;
    *(uint8_t*)0x7fff001feff6 = t190;
    *(uint8_t*)0x7fff001feff5 = t191;
    *(uint8_t*)0x7fff001feff4 = t192;
    *(uint8_t*)0x7fff001feff3 = t193;
    *(uint8_t*)0x7fff001feff2 = t194;
    *(uint8_t*)0x7fff001feff1 = t195;
    *(uint64_t*)0x7fff001feff0 = v7567;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t196;
    *(uint8_t*)0x7fff001fefee = t197;
    *(uint8_t*)0x7fff001fefed = t198;
    *(uint8_t*)0x7fff001fefec = t199;
    *(uint8_t*)0x7fff001fefeb = t200;
    *(uint8_t*)0x7fff001fefea = t201;
    *(uint8_t*)0x7fff001fefe9 = t202;
    *(uint64_t*)0x7fff001fefe8 = v7525;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t203;
    *(uint8_t*)0x7fff001fefe6 = t204;
    *(uint8_t*)0x7fff001fefe5 = t205;
    *(uint8_t*)0x7fff001fefe4 = t206;
    *(uint8_t*)0x7fff001fefe3 = t207;
    *(uint8_t*)0x7fff001fefe2 = t208;
    *(uint8_t*)0x7fff001fefe1 = t209;
    *(uint64_t*)0x7fff001fefe0 = v7559;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t210;
```
