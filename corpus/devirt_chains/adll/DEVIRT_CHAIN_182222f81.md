# Devirtualized pseudocode — chain adll_182222f81

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182222f81` |
| seed | `0x5546e97a5142fe16` |
| insns_emulated | `1011` |
| expected_insns | `920` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 897 |
| raw mem_writes | 1187 |
| stmts after lifting | 2084 |
| constant-only writes before fold | 1426 |
| constant-only writes after fold  | 1426 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 669 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xe2c3204a684ccf0c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2909 - v2846)
    t2 = (v3425 - v2805)
    t3 = (v2907 - v4077)
    t4 = (v4079 - v4043)
    t5 = (v4124 + v4116)
    t6 = (v4043 + v4077)
    t7 = (v5993 - v6012)
    t8 = (v6068 - v6012)
    t9 = (v6092 + v6084)
   t10 = (v6144 - v5531)
   t11 = (v6158 - v5531)
   t12 = (v6267 - v6259)
   t13 = (v6277 + v6269)
   t14 = (v6323 + v6329)
   t15 = (v6156 - v6449)
   t16 = (v6459 + v6451)
   t17 = (v6521 + v6515)
   t18 = concat(extract<63:8>(v6529), 0x1)
   t19 = (v6731 - v6723)
   t20 = (v6733 + v6741)
   t21 = (v6817 - v6723)
   t22 = (v6827 + v6741)
   t23 = (v6984 - v6986)
   t24 = (v7002 - v6986)
   t25 = extract<63:56>(v2056)
   t26 = extract<55:48>(v2056)
   t27 = extract<47:40>(v2056)
   t28 = extract<39:32>(v2056)
   t29 = extract<31:24>(v2056)
   t30 = extract<23:16>(v2056)
   t31 = extract<15:8>(v2056)
   t32 = extract<63:56>(v2055)
   t33 = extract<55:48>(v2055)
   t34 = extract<47:40>(v2055)
   t35 = extract<39:32>(v2055)
   t36 = extract<31:24>(v2055)
   t37 = extract<23:16>(v2055)
   t38 = extract<15:8>(v2055)
   t39 = extract<63:56>(v2049)
   t40 = extract<55:48>(v2049)
   t41 = extract<47:40>(v2049)
   t42 = extract<39:32>(v2049)
   t43 = extract<31:24>(v2049)
   t44 = extract<23:16>(v2049)
   t45 = extract<15:8>(v2049)
   t46 = extract<63:56>(v2053)
   t47 = extract<55:48>(v2053)
   t48 = extract<47:40>(v2053)
   t49 = extract<39:32>(v2053)
   t50 = extract<31:24>(v2053)
   t51 = extract<23:16>(v2053)
   t52 = extract<15:8>(v2053)
   t53 = extract<63:56>(v2054)
   t54 = extract<55:48>(v2054)
   t55 = extract<47:40>(v2054)
   t56 = extract<39:32>(v2054)
   t57 = extract<31:24>(v2054)
   t58 = extract<23:16>(v2054)
   t59 = extract<15:8>(v2054)
   t60 = extract<63:56>(v2050)
   t61 = extract<55:48>(v2050)
   t62 = extract<47:40>(v2050)
   t63 = extract<39:32>(v2050)
   t64 = extract<31:24>(v2050)
   t65 = extract<23:16>(v2050)
   t66 = extract<15:8>(v2050)
   t67 = extract<63:56>(v2059)
   t68 = extract<55:48>(v2059)
   t69 = extract<47:40>(v2059)
   t70 = extract<39:32>(v2059)
   t71 = extract<31:24>(v2059)
   t72 = extract<23:16>(v2059)
   t73 = extract<15:8>(v2059)
   t74 = extract<63:56>(v2058)
   t75 = extract<55:48>(v2058)
   t76 = extract<47:40>(v2058)
   t77 = extract<39:32>(v2058)
   t78 = extract<31:24>(v2058)
   t79 = extract<23:16>(v2058)
   t80 = extract<15:8>(v2058)
   t81 = extract<63:56>(v2057)
   t82 = extract<55:48>(v2057)
   t83 = extract<47:40>(v2057)
   t84 = extract<39:32>(v2057)
   t85 = extract<31:24>(v2057)
   t86 = extract<23:16>(v2057)
   t87 = extract<15:8>(v2057)
   t88 = extract<63:56>(v2048)
   t89 = extract<55:48>(v2048)
   t90 = extract<47:40>(v2048)
   t91 = extract<39:32>(v2048)
   t92 = extract<31:24>(v2048)
   t93 = extract<23:16>(v2048)
   t94 = extract<15:8>(v2048)
   t95 = extract<63:56>(v2051)
   t96 = extract<55:48>(v2051)
   t97 = extract<47:40>(v2051)
   t98 = extract<39:32>(v2051)
   t99 = extract<31:24>(v2051)
  t100 = extract<23:16>(v2051)
  t101 = extract<15:8>(v2051)
  t102 = extract<63:56>(v2820)
  t103 = extract<55:48>(v2820)
  t104 = extract<47:40>(v2820)
  t105 = extract<39:32>(v2820)
  t106 = extract<31:24>(v2820)
  t107 = extract<23:16>(v2820)
  t108 = extract<15:8>(v2820)
  t109 = extract<63:56>(v2833)
  t110 = extract<55:48>(v2833)
  t111 = extract<47:40>(v2833)
  t112 = extract<39:32>(v2833)
  t113 = extract<31:24>(v2833)
  t114 = extract<23:16>(v2833)
  t115 = extract<15:8>(v2833)
  t116 = extract<63:56>(v2846)
  t117 = extract<55:48>(v2846)
  t118 = extract<47:40>(v2846)
  t119 = extract<39:32>(v2846)
  t120 = extract<31:24>(v2846)
  t121 = extract<23:16>(v2846)
  t122 = extract<15:8>(v2846)
  t123 = extract<63:56>(v2859)
  t124 = extract<55:48>(v2859)
  t125 = extract<47:40>(v2859)
  t126 = extract<39:32>(v2859)
  t127 = extract<31:24>(v2859)
  t128 = extract<23:16>(v2859)
  t129 = extract<15:8>(v2859)
  t130 = extract<63:56>(v2934)
  t131 = extract<55:48>(v2934)
  t132 = extract<47:40>(v2934)
  t133 = extract<39:32>(v2934)
  t134 = extract<31:24>(v2934)
  t135 = extract<23:16>(v2934)
  t136 = extract<15:8>(v2934)
  t137 = extract<63:56>(v2960)
  t138 = extract<55:48>(v2960)
  t139 = extract<47:40>(v2960)
  t140 = extract<39:32>(v2960)
  t141 = extract<31:24>(v2960)
  t142 = extract<23:16>(v2960)
  t143 = extract<15:8>(v2960)
  t144 = extract<63:56>(v2986)
  t145 = extract<55:48>(v2986)
  t146 = extract<47:40>(v2986)
  t147 = extract<39:32>(v2986)
  t148 = extract<31:24>(v2986)
  t149 = extract<23:16>(v2986)
  t150 = extract<15:8>(v2986)
  t151 = extract<63:56>(v2999)
  t152 = extract<55:48>(v2999)
  t153 = extract<47:40>(v2999)
  t154 = extract<39:32>(v2999)
  t155 = extract<31:24>(v2999)
  t156 = extract<23:16>(v2999)
  t157 = extract<15:8>(v2999)
  t158 = extract<63:56>(v2805)
  t159 = extract<55:48>(v2805)
  t160 = extract<47:40>(v2805)
  t161 = extract<39:32>(v2805)
  t162 = extract<31:24>(v2805)
  t163 = extract<23:16>(v2805)
  t164 = extract<15:8>(v2805)
  t165 = extract<63:56>(v6337)
  t166 = extract<55:48>(v6337)
  t167 = extract<47:40>(v6337)
  t168 = extract<39:32>(v6337)
  t169 = extract<31:24>(v6337)
  t170 = extract<23:16>(v6337)
  t171 = extract<15:8>(v6337)
  t172 = extract<63:56>(v6136)
  t173 = extract<55:48>(v6136)
  t174 = extract<47:40>(v6136)
  t175 = extract<39:32>(v6136)
  t176 = extract<31:24>(v6136)
  t177 = extract<23:16>(v6136)
  t178 = extract<15:8>(v6136)
  t179 = extract<63:56>(v6619)
  t180 = extract<55:48>(v6619)
  t181 = extract<47:40>(v6619)
  t182 = extract<39:32>(v6619)
  t183 = extract<31:24>(v6619)
  t184 = extract<23:16>(v6619)
  t185 = extract<15:8>(v6619)
  t186 = extract<63:56>(v6529)
  t187 = extract<55:48>(v6529)
  t188 = extract<47:40>(v6529)
  t189 = extract<39:32>(v6529)
  t190 = extract<31:24>(v6529)
  t191 = extract<23:16>(v6529)
  t192 = extract<15:8>(v6529)
  t193 = extract<63:56>(v7559)
  t194 = extract<55:48>(v7559)
  t195 = extract<47:40>(v7559)
  t196 = extract<39:32>(v7559)
  t197 = extract<31:24>(v7559)
  t198 = extract<23:16>(v7559)
  t199 = extract<15:8>(v7559)
  t200 = extract<63:56>(v7549)
  t201 = extract<55:48>(v7549)
  t202 = extract<47:40>(v7549)
  t203 = extract<39:32>(v7549)
  t204 = extract<31:24>(v7549)
  t205 = extract<23:16>(v7549)
  t206 = extract<15:8>(v7549)
  t207 = extract<63:56>(v7515)
  t208 = extract<55:48>(v7515)
  t209 = extract<47:40>(v7515)
  t210 = extract<39:32>(v7515)
  t211 = extract<31:24>(v7515)
  t212 = extract<23:16>(v7515)
  t213 = extract<15:8>(v7515)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822cc642: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822c4ec3: mov rbp, rsp
    rbp = v2770;

    // 0x1822c4ecd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822c4ed5: mov r13, qword ptr [r12 + 8]
    r13 = v2056;

    // 0x1822c4ee3: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x1822c4eec: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x1822c4ef5: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1822c4f01: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x1822c4f0d: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1822c4f41: mov rdx, rcx
    rdx = v2907;

    // 0x1822c4f44: sub rdx, rdi
    rdx = t1;

    // 0x1822c4f52: mov rax, qword ptr [r12 + 0xd8]
    rax = v2059;

    // 0x1822c4f6d: mov rax, qword ptr [r12 + 0x130]
    rax = v2057;

    // 0x1822c4f7c: mov rax, qword ptr [r12 + 0x148]
    rax = v2484;

    // 0x1822c4f88: mov rax, qword ptr [r12 + 0x160]
    rax = v2048;

    // 0x1822c4f97: mov rax, qword ptr [r12 + 0x168]
    rax = v2051;

    // 0x1822c4fa6: mov r15, qword ptr [r12 + 0x188]
    r15 = v2598;

    // 0x1822c4fb5: mov rax, qword ptr [r12 + 0x190]
    rax = v2652;

    // 0x1822c4fca: mov r8, rdi
    r8 = v3027;

    // 0x1822c4fdc: mov r9, r8
    r9 = v3064;

    // 0x1822c4fe3: or rdx, r9
    rdx = v3031;

    // 0x1822c4fe6: mov r9, rdi
    r9 = v3027;

    // 0x1822c5012: or r8, r10
    r8 = v3130;

    // 0x1822c504c: mov r10, rdi
    r10 = v3027;

    // 0x1822c5067: or rdi, r11
    rdi = v3213;

    // 0x1822c5071: mov r9, rcx
    r9 = v2907;

    // 0x1822c5077: add r8, rdi
    r8 = v3144;

    // 0x1822c507a: sub r9, rdi
    r9 = v3271;

    // 0x1822c50bb: add r10, r11
    r10 = v3341;

    // 0x1822c50e3: mov r9, rdx
    r9 = v3378;

    // 0x1822c50fa: mov rdi, rcx
    rdi = v2907;

    // 0x1822c5101: sub rdi, r13
    rdi = t2;

    // 0x1822c5120: add r8, rdx
    r8 = v3456;

    // 0x1822c5155: mov r8, rcx
    r8 = v2907;

    // 0x1822c515b: mov r10, r8
    r10 = v3536;

    // 0x1822c5161: sub r10, r9
    r10 = v3546;

    // 0x1822c517b: add rdi, r9
    rdi = v3572;

    // 0x1822c5182: add rdi, r11
    rdi = v3591;

    // 0x1822c51c1: mov r9, rdx
    r9 = v3661;

    // 0x1822c51dc: add r9, rdx
    r9 = v3688;

    // 0x1822c521b: add rdi, r9
    rdi = v3730;

    // 0x1822c526a: sub r8, r9
    r8 = v3856;

    // 0x1822c527d: add rdi, r9
    rdi = v3882;

    // 0x1822c5288: add rdi, r10
    rdi = v3890;

    // 0x1822c52c0: mov r9, r15
    r9 = v3012;

    // 0x1822c52c6: sub r9, r10
    r9 = v3974;

    // 0x1822c52d6: add r10, r8
    r10 = v3923;

    // 0x1822c52ea: add r8, r11
    r8 = v4010;

    // 0x1822c531b: mov r15, qword ptr [rbp - 0x20]
    r15 = v2833;

    // 0x1822c531f: sub rcx, r15
    rcx = t3;

    // 0x1822c5326: mov r12, r14
    r12 = v2905;

    // 0x1822c5331: sub rcx, r11
    rcx = t4;

    // 0x1822c5334: sub rcx, r10
    rcx = v4108;

    // 0x1822c5341: add r9, rcx
    r9 = t5;

    // 0x1822c5344: add r11, r15
    r11 = t6;

    // 0x1822c5347: add r11, r10
    r11 = v4134;

    // 0x1822c534e: add r11, r9
    r11 = v4142;

    // 0x1822c535b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2807;

    // 0x1822c535f: mov r10, rsi
    r10 = v4164;

    // 0x1822c5369: mov rcx, r10
    rcx = v4175;

    // 0x1822c5370: mov r14, r10
    r14 = v4175;

    // 0x1822c5387: mov r10, rsi
    r10 = v4164;

    // 0x1822c5391: mov rcx, r10
    rcx = v4222;

    // 0x1822c5398: mov rdx, r10
    rdx = v4222;

    // 0x1822c53ba: mov rax, rsi
    rax = v4164;

    // 0x1822c53c4: mov rcx, rax
    rcx = v4284;

    // 0x1822c53cb: mov r13, rax
    r13 = v4284;

    // 0x1822c5403: mov r14, rsi
    r14 = v4164;

    // 0x1822c540d: mov rcx, r14
    rcx = v4361;

    // 0x1822c5414: mov r13, r14
    r13 = v4361;

    // 0x1822c5450: mov rcx, rsi
    rcx = v4442;

    // 0x1822c5457: mov r13, rsi
    r13 = v4442;

    // 0x1822c5486: mov rax, qword ptr [r12 + r15]
    rax = v3475;

    // 0x1822c54aa: mov r11, rax
    r11 = v4533;

    // 0x1822c54bb: mov r8, r10
    r8 = v4527;

    // 0x1822c54be: xor r8, rdi
    r8 = v4553;

    // 0x1822c54c5: mov rcx, r8
    rcx = v4564;

    // 0x1822c54cc: mov rsi, r8
    rsi = v4564;

    // 0x1822c54e0: mov rdx, r10
    rdx = v4527;

    // 0x1822c54e3: mov r14, r10
    r14 = v4527;

    // 0x1822c54e6: xor rdx, rax
    rdx = v4593;

    // 0x1822c54ed: mov rcx, rdx
    rcx = v4606;

    // 0x1822c54f4: mov r10, rdx
    r10 = v4606;

    // 0x1822c5526: mov rdx, r14
    rdx = v4597;

    // 0x1822c5529: xor rdx, rax
    rdx = v4673;

    // 0x1822c5530: mov rcx, rdx
    rcx = v4684;

    // 0x1822c5537: mov rdi, rdx
    rdi = v4684;

    // 0x1822c555c: mov r11, qword ptr [rbp - 0x48]
    r11 = v2872;

    // 0x1822c5576: sub rdi, r9
    rdi = v4766;

    // 0x1822c558d: mov r8, r14
    r8 = v4597;

    // 0x1822c5597: xor r8, rdx
    r8 = v4789;

    // 0x1822c559e: mov rcx, r8
    rcx = v4811;

    // 0x1822c55a5: mov r10, r8
    r10 = v4811;

    // 0x1822c55d5: mov r10, rcx
    r10 = v4881;

    // 0x1822c55e6: mov rdx, r14
    rdx = v4597;

    // 0x1822c55e9: xor rdx, rax
    rdx = v4901;

    // 0x1822c55f0: mov rcx, rdx
    rcx = v4912;

    // 0x1822c55f7: mov r8, rdx
    r8 = v4912;

    // 0x1822c5612: add rdi, r9
    rdi = v4740;

    // 0x1822c5615: mov rax, r8
    rax = v4952;

    // 0x1822c5618: sub rax, rdi
    rax = v4978;

    // 0x1822c5632: mov r8, qword ptr [rbp - 0x68]
    r8 = v2947;

    // 0x1822c5636: mov rsi, r8
    rsi = v5000;

    // 0x1822c5639: xor rsi, rax
    rsi = v4998;

    // 0x1822c5640: mov rcx, rsi
    rcx = v5011;

    // 0x1822c5647: mov rdx, rsi
    rdx = v5011;

    // 0x1822c5655: add r14, rdi
    r14 = v4970;

    // 0x1822c5669: mov rdi, r8
    rdi = v5000;

    // 0x1822c566c: xor rdi, rax
    rdi = v5063;

    // 0x1822c5673: mov rcx, rdi
    rcx = v5074;

    // 0x1822c567a: mov rsi, rdi
    rsi = v5074;

    // 0x1822c5698: mov rdi, r8
    rdi = v5000;

    // 0x1822c569b: mov r9, r8
    r9 = v5000;

    // 0x1822c569e: xor rdi, rax
    rdi = v5121;

    // 0x1822c56a5: mov rcx, rdi
    rcx = v5134;

    // 0x1822c56ac: mov r8, rdi
    r8 = v5134;

    // 0x1822c56eb: mov rbx, r11
    rbx = v4744;

    // 0x1822c56ee: mov r8, qword ptr [rbp - 0x10]
    r8 = v2905;

    // 0x1822c56ff: sub rdx, r14
    rdx = v5234;

    // 0x1822c570d: mov rax, rcx
    rax = v5165;

    // 0x1822c5724: mov r8, r9
    r8 = v5125;

    // 0x1822c5727: mov r10, r9
    r10 = v5125;

    // 0x1822c572a: xor r8, rax
    r8 = v5279;

    // 0x1822c5731: mov rcx, r8
    rcx = v5292;

    // 0x1822c5738: mov r9, r8
    r9 = v5292;

    // 0x1822c5771: mov r8, r10
    r8 = v5283;

    // 0x1822c5774: xor r8, rax
    r8 = v5368;

    // 0x1822c577b: mov rcx, r8
    rcx = v5379;

    // 0x1822c5782: mov r10, r8
    r10 = v5379;

    // 0x1822c57a4: mov rsi, r10
    rsi = v5428;

    // 0x1822c57a7: sub rsi, r14
    rsi = v5446;

    // 0x1822c57aa: sub rsi, rdx
    rsi = v5448;

    // 0x1822c57b7: mov r10, qword ptr [rbp - 0x58]
    r10 = v2807;

    // 0x1822c57bb: mov r9, r10
    r9 = v5466;

    // 0x1822c57c5: mov rcx, r9
    rcx = v5477;

    // 0x1822c57cc: mov r8, r9
    r8 = v5477;

    // 0x1822c57f4: mov rdi, r10
    rdi = v5466;

    // 0x1822c57f7: mov r12, r10
    r12 = v5466;

    // 0x1822c5801: mov rcx, rdi
    rcx = v5540;

    // 0x1822c5808: mov r9, rdi
    r9 = v5540;

    // 0x1822c583a: mov rcx, r10
    rcx = v5605;

    // 0x1822c5841: mov rdi, r10
    rdi = v5605;

    // 0x1822c585f: mov r10, r12
    r10 = v5531;

    // 0x1822c5869: mov rcx, r10
    rcx = v5663;

    // 0x1822c5870: mov r11, r10
    r11 = v5663;

    // 0x1822c58a9: mov r11, qword ptr [rbp - 0x18]
    r11 = v3845;

    // 0x1822c58b7: add rsi, r14
    rsi = v5044;

    // 0x1822c58c4: sub r9, rsi
    r9 = v5771;

    // 0x1822c58e4: mov r13, rcx
    r13 = v5809;

    // 0x1822c58f1: mov rdi, r12
    rdi = v5531;

    // 0x1822c58fb: mov rcx, rdi
    rcx = v5829;

    // 0x1822c5902: mov r11, rdi
    r11 = v5829;

    // 0x1822c5916: mov rcx, r11
    rcx = v5869;

    // 0x1822c5919: sub rcx, r14
    rcx = v5876;

    // 0x1822c591c: sub rcx, rdx
    rcx = v5878;

    // 0x1822c591f: sub rcx, rax
    rcx = v5886;

    // 0x1822c5922: sub rcx, r9
    rcx = v5894;

    // 0x1822c5932: add rsi, qword ptr [rbp - 0x80]
    rsi = v2792;

    // 0x1822c5936: add rsi, r9
    rsi = v5920;

    // 0x1822c5946: mov r14, r13
    r14 = v5816;

    // 0x1822c594d: add rcx, rax
    rcx = v5938;

    // 0x1822c597c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2805;

    // 0x1822c5980: sub rax, rsi
    rax = t7;

    // 0x1822c5983: or r15, qword ptr [rbp - 0x60]
    r15 = v5244;

    // 0x1822c598b: mov r9, r15
    r9 = v6022;

    // 0x1822c59a6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2973;

    // 0x1822c59ad: sub rdx, rsi
    rdx = t8;

    // 0x1822c59b0: sub rdx, rax
    rdx = v6076;

    // 0x1822c59bd: add r8, rdx
    r8 = t9;

    // 0x1822c59c0: mov r15, qword ptr [rbp - 0x88]
    r15 = v5781;

    // 0x1822c59cb: add r8, rax
    r8 = v6029;

    // 0x1822c59ce: add rsi, r8
    rsi = v6012;

    // 0x1822c59d8: add r8, rsi
    r8 = v6116;

    // 0x1822c59db: mov r10, qword ptr [rbp - 0x78]
    r10 = v2820;

    // 0x1822c59df: mov rdx, r12
    rdx = v5531;

    // 0x1822c59e2: sub r10, r12
    r10 = t10;

    // 0x1822c59e5: mov r13, qword ptr [rbp - 0x108]
    r13 = v2934;

    // 0x1822c59ec: mov rax, r13
    rax = v6156;

    // 0x1822c59ef: sub rax, r12
    rax = t11;

    // 0x1822c59f2: mov r12, qword ptr [rbp - 0x50]
    r12 = v4881;

    // 0x1822c59f6: mov rdi, r12
    rdi = v6168;

    // 0x1822c59f9: or rdi, r9
    rdi = v6033;

    // 0x1822c59fc: mov rsi, rdi
    rsi = v6172;

    // 0x1822c59ff: mov r9, rdi
    r9 = v6172;

    // 0x1822c5a0a: lea rdi, [rsi + rdx]
    rdi = v6146;

    // 0x1822c5a0e: sub rax, rsi
    rax = v6160;

    // 0x1822c5a11: sub r10, rsi
    r10 = v6148;

    // 0x1822c5a18: add rdi, rax
    rdi = v6198;

    // 0x1822c5a1b: sub r10, rax
    r10 = v6208;

    // 0x1822c5a22: add r10, rdi
    r10 = v6220;

    // 0x1822c5a2f: mov rdx, rbx
    rdx = v5223;

    // 0x1822c5a38: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2846;

    // 0x1822c5a3f: sub rcx, rax
    rcx = t12;

    // 0x1822c5a4c: add rdi, rcx
    rdi = t13;

    // 0x1822c5a5e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3815;

    // 0x1822c5a62: or rcx, rbx
    rcx = v6307;

    // 0x1822c5a65: or rcx, r14
    rcx = v6309;

    // 0x1822c5a68: imul rcx, rdi
    rcx = v6279;

    // 0x1822c5a79: add rcx, rdi
    rcx = t14;

    // 0x1822c5a80: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2859;

    // 0x1822c5a87: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4597;

    // 0x1822c5a8e: sub rcx, rdx
    rcx = v6356;

    // 0x1822c5a95: sub rdi, rdx
    rdi = v6329;

    // 0x1822c5a98: add rdx, r9
    rdx = v6368;

    // 0x1822c5a9b: sub rdi, r9
    rdi = v6372;

    // 0x1822c5a9e: sub rcx, r9
    rcx = v6360;

    // 0x1822c5aa5: add rdx, rdi
    rdx = v6404;

    // 0x1822c5aa8: sub rcx, rdi
    rcx = v6396;

    // 0x1822c5ab6: add rcx, rdx
    rcx = v6408;

    // 0x1822c5ab9: mov rdi, rcx
    rdi = v6439;

    // 0x1822c5abc: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3633;

    // 0x1822c5ac3: sub r13, rdx
    r13 = t15;

    // 0x1822c5ad0: add rax, r13
    rax = t16;

    // 0x1822c5ad3: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3168;

    // 0x1822c5ada: or rcx, rbx
    rcx = v6469;

    // 0x1822c5add: or rcx, qword ptr [rbp - 0x60]
    rcx = v6471;

    // 0x1822c5ae1: mov rbx, r14
    rbx = v5946;

    // 0x1822c5ae4: or rbx, r15
    rbx = v6102;

    // 0x1822c5ae7: or rcx, qword ptr [rbp - 0x10]
    rcx = v6478;

    // 0x1822c5aeb: or rcx, rbx
    rcx = v6494;

    // 0x1822c5aee: or rcx, r12
    rcx = v6501;

    // 0x1822c5af1: imul rcx, rax
    rcx = v6461;

    // 0x1822c5b02: add rax, rcx
    rax = t17;

    // 0x1822c5b05: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2947;

    // 0x1822c5b1d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5348;

    // 0x1822c5b39: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5952;

    // 0x1822c5b3d: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x1822c5b52: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6337;

    // 0x1822c5b68: setne al
    rax = t18;

    // 0x1822c5b6b: or al, r9b
    rax = t18;

    // 0x1822c5b6e: and al, sil
    rax = t18;

    // 0x1822c5b74: or rax, rbx
    rax = v6670;

    // 0x1822c5b77: imul rax, rcx
    rax = v6549;

    // 0x1822c5b8a: mov rax, qword ptr [rbp - 0x38]
    rax = v3661;

    // 0x1822c5b8e: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4748;

    // 0x1822c5b9d: mov r13, qword ptr [rbp - 0x100]
    r13 = v3613;

    // 0x1822c5ba4: add r13, rax
    r13 = v6721;

    // 0x1822c5ba7: mov rdi, qword ptr [rbp - 0x148]
    rdi = v2986;

    // 0x1822c5bae: sub rdi, r13
    rdi = t19;

    // 0x1822c5bbb: add rdi, rcx
    rdi = t20;

    // 0x1822c5bbe: mov r14, qword ptr [rbp - 0x40]
    r14 = v6022;

    // 0x1822c5bc2: or rbx, r14
    rbx = v6751;

    // 0x1822c5bc5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4881;

    // 0x1822c5bc9: or rbx, rsi
    rbx = v6760;

    // 0x1822c5be5: add rax, r8
    rax = v6775;

    // 0x1822c5bec: sub r8, rax
    r8 = v6771;

    // 0x1822c5bf9: add r9, r8
    r9 = v6797;

    // 0x1822c5bfc: mov rdx, rsi
    rdx = v6760;

    // 0x1822c5c07: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2820;

    // 0x1822c5c0b: sub rsi, r13
    rsi = t21;

    // 0x1822c5c0e: sub rsi, rdx
    rsi = v6819;

    // 0x1822c5c11: add rsi, rcx
    rsi = t22;

    // 0x1822c5c14: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2973;

    // 0x1822c5c26: sub rcx, rdx
    rcx = v6853;

    // 0x1822c5c29: sub rcx, rsi
    rcx = v6865;

    // 0x1822c5c2c: mov r13, rcx
    r13 = v6873;

    // 0x1822c5c3c: mov r13, qword ptr [rbp - 0x38]
    r13 = v6706;

    // 0x1822c5c40: add r13, qword ptr [rbp - 0x140]
    r13 = v3688;

    // 0x1822c5c47: sub rdi, rdx
    rdi = v6743;

    // 0x1822c5c4a: add r13, rdx
    r13 = v6895;

    // 0x1822c5c4d: mov rdx, rdi
    rdx = v6903;

    // 0x1822c5c50: sub rdx, rsi
    rdx = v6919;

    // 0x1822c5c53: add r13, rsi
    r13 = v6911;

    // 0x1822c5c56: mov r14, r15
    r14 = v6102;

    // 0x1822c5c5d: sub rdx, rcx
    rdx = v6921;

    // 0x1822c5c60: add r13, rcx
    r13 = v6929;

    // 0x1822c5c63: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5946;

    // 0x1822c5c6e: add r13, rdx
    r13 = v6951;

    // 0x1822c5c79: mov rsi, qword ptr [rbp - 0x160]
    rsi = v2999;

    // 0x1822c5c80: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4512;

    // 0x1822c5c87: sub rsi, rcx
    rsi = t23;

    // 0x1822c5c8a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6172;

    // 0x1822c5c92: mov rdx, qword ptr [rbp - 0x168]
    rdx = v2960;

    // 0x1822c5c99: sub rdx, rcx
    rdx = t24;

    // 0x1822c5c9c: add rcx, rdi
    rcx = v6986;

    // 0x1822c5c9f: sub rdx, rdi
    rdx = v7004;

    // 0x1822c5ca2: sub rsi, rdi
    rsi = v6988;

    // 0x1822c5ca9: add rcx, rdx
    rcx = v7012;

    // 0x1822c5cac: sub rsi, rdx
    rsi = v7028;

    // 0x1822c5cb3: add rsi, rcx
    rsi = v7040;

    // 0x1822c5cbe: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3378;

    // 0x1822c5cc5: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3932;

    // 0x1822c5ce0: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3012;

    // 0x1822c5cea: sub rdx, rcx
    rdx = v7107;

    // 0x1822c5ced: mov rsi, rdx
    rsi = v7115;

    // 0x1822c5d01: add rcx, qword ptr [rbp - 0x158]
    rcx = v3456;

    // 0x1822c5d08: add rcx, rbx
    rcx = v7139;

    // 0x1822c5d21: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3025;

    // 0x1822c5d28: mov rdx, rdi
    rdx = v7175;

    // 0x1822c5d2b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2792;

    // 0x1822c5d35: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4952;

    // 0x1822c5d4c: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6022;

    // 0x1822c5d57: sub r11, rcx
    r11 = v7223;

    // 0x1822c5d6a: add r10, rcx
    r10 = v7249;

    // 0x1822c5d7e: add rcx, rdx
    rcx = v7267;

    // 0x1822c5da2: mov r10, rdi
    r10 = v7175;

    // 0x1822c5db2: add rdx, rcx
    rdx = v7324;

    // 0x1822c5dcc: sub r8, r9
    r8 = v6789;

    // 0x1822c5dd9: add rdx, r8
    rdx = v7365;

    // 0x1822c5de0: sub r8, rdx
    r8 = v7357;

    // 0x1822c5ded: add rsi, r8
    rsi = v7387;

    // 0x1822c5df4: sub r8, rsi
    r8 = v7379;

    // 0x1822c5e01: add rdi, r8
    rdi = v7409;

    // 0x1822c5e08: add rcx, r10
    rcx = v7320;

    // 0x1822c5e0b: add rcx, rax
    rcx = v7423;

    // 0x1822c5e0e: add rcx, r9
    rcx = v7431;

    // 0x1822c5e11: add rcx, rdx
    rcx = v7439;

    // 0x1822c5e14: add rcx, rsi
    rcx = v7447;

    // 0x1822c5e17: add rcx, rdi
    rcx = v7455;

    // 0x1822c5e32: pop rbp
    rbp = v2057;

    // 0x1822253a1: mov rsp, r12
    rsp = v6584;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6136;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6240;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6619;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6447;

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
    rdi = v6529;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a29b: mov r11, qword ptr [rsp + 0x118]
    r11 = v6683;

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
    rcx = v6965;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7060;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7147;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7569;

    // 0x18005c632: mov rsi, rdx
    rsi = v7523;

    // 0x18005c639: mov rax, rsi
    rax = v7635;

    // 0x18005c640: mov rcx, rsi
    rcx = v7635;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7690;

    // 0x18005c697: mov rax, r11
    rax = v7720;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0xe2c3204a684ccf0c;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t25;
    *(uint8_t*)0x7fff001fee4e = t26;
    *(uint8_t*)0x7fff001fee4d = t27;
    *(uint8_t*)0x7fff001fee4c = t28;
    *(uint8_t*)0x7fff001fee4b = t29;
    *(uint8_t*)0x7fff001fee4a = t30;
    *(uint8_t*)0x7fff001fee49 = t31;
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
    *(uint8_t*)0x7fff001fee6f = t32;
    *(uint8_t*)0x7fff001fee6e = t33;
    *(uint8_t*)0x7fff001fee6d = t34;
    *(uint8_t*)0x7fff001fee6c = t35;
    *(uint8_t*)0x7fff001fee6b = t36;
    *(uint8_t*)0x7fff001fee6a = t37;
    *(uint8_t*)0x7fff001fee69 = t38;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t39;
    *(uint8_t*)0x7fff001fee76 = t40;
    *(uint8_t*)0x7fff001fee75 = t41;
    *(uint8_t*)0x7fff001fee74 = t42;
    *(uint8_t*)0x7fff001fee73 = t43;
    *(uint8_t*)0x7fff001fee72 = t44;
    *(uint8_t*)0x7fff001fee71 = t45;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t46;
    *(uint8_t*)0x7fff001fee7e = t47;
    *(uint8_t*)0x7fff001fee7d = t48;
    *(uint8_t*)0x7fff001fee7c = t49;
    *(uint8_t*)0x7fff001fee7b = t50;
    *(uint8_t*)0x7fff001fee7a = t51;
    *(uint8_t*)0x7fff001fee79 = t52;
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
    *(uint8_t*)0x7fff001fee97 = t53;
    *(uint8_t*)0x7fff001fee96 = t54;
    *(uint8_t*)0x7fff001fee95 = t55;
    *(uint8_t*)0x7fff001fee94 = t56;
    *(uint8_t*)0x7fff001fee93 = t57;
    *(uint8_t*)0x7fff001fee92 = t58;
    *(uint8_t*)0x7fff001fee91 = t59;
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
    *(uint8_t*)0x7fff001feeaf = t60;
    *(uint8_t*)0x7fff001feeae = t61;
    *(uint8_t*)0x7fff001feead = t62;
    *(uint8_t*)0x7fff001feeac = t63;
    *(uint8_t*)0x7fff001feeab = t64;
    *(uint8_t*)0x7fff001feeaa = t65;
    *(uint8_t*)0x7fff001feea9 = t66;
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
    *(uint8_t*)0x7fff001fef1f = t67;
    *(uint8_t*)0x7fff001fef1e = t68;
    *(uint8_t*)0x7fff001fef1d = t69;
    *(uint8_t*)0x7fff001fef1c = t70;
    *(uint8_t*)0x7fff001fef1b = t71;
    *(uint8_t*)0x7fff001fef1a = t72;
    *(uint8_t*)0x7fff001fef19 = t73;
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

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t74;
    *(uint8_t*)0x7fff001fef5e = t75;
    *(uint8_t*)0x7fff001fef5d = t76;
    *(uint8_t*)0x7fff001fef5c = t77;
    *(uint8_t*)0x7fff001fef5b = t78;
    *(uint8_t*)0x7fff001fef5a = t79;
    *(uint8_t*)0x7fff001fef59 = t80;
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
    *(uint8_t*)0x7fff001fef77 = t81;
    *(uint8_t*)0x7fff001fef76 = t82;
    *(uint8_t*)0x7fff001fef75 = t83;
    *(uint8_t*)0x7fff001fef74 = t84;
    *(uint8_t*)0x7fff001fef73 = t85;
    *(uint8_t*)0x7fff001fef72 = t86;
    *(uint8_t*)0x7fff001fef71 = t87;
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
    *(uint8_t*)0x7fff001fefa7 = t88;
    *(uint8_t*)0x7fff001fefa6 = t89;
    *(uint8_t*)0x7fff001fefa5 = t90;
    *(uint8_t*)0x7fff001fefa4 = t91;
    *(uint8_t*)0x7fff001fefa3 = t92;
    *(uint8_t*)0x7fff001fefa2 = t93;
    *(uint8_t*)0x7fff001fefa1 = t94;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t95;
    *(uint8_t*)0x7fff001fefae = t96;
    *(uint8_t*)0x7fff001fefad = t97;
    *(uint8_t*)0x7fff001fefac = t98;
    *(uint8_t*)0x7fff001fefab = t99;
    *(uint8_t*)0x7fff001fefaa = t100;
    *(uint8_t*)0x7fff001fefa9 = t101;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t25;
    *(uint8_t*)0x7fff001fee26 = t26;
    *(uint8_t*)0x7fff001fee25 = t27;
    *(uint8_t*)0x7fff001fee24 = t28;
    *(uint8_t*)0x7fff001fee23 = t29;
    *(uint8_t*)0x7fff001fee22 = t30;
    *(uint8_t*)0x7fff001fee21 = t31;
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

    // 0x182222f98: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822cc653: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822cc664: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822c4ec2: push rbp
    *(uint8_t*)0x7fff001fee37 = t81;
    *(uint8_t*)0x7fff001fee36 = t82;
    *(uint8_t*)0x7fff001fee35 = t83;
    *(uint8_t*)0x7fff001fee34 = t84;
    *(uint8_t*)0x7fff001fee33 = t85;
    *(uint8_t*)0x7fff001fee32 = t86;
    *(uint8_t*)0x7fff001fee31 = t87;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822c4ed1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xdd;
    *(uint8_t*)0x7fff001fedb6 = 0x86;
    *(uint8_t*)0x7fff001fedb5 = 0xaf;
    *(uint8_t*)0x7fff001fedb4 = 0xd1;
    *(uint8_t*)0x7fff001fedb3 = 0xdb;
    *(uint8_t*)0x7fff001fedb2 = 0x8;
    *(uint8_t*)0x7fff001fedb1 = 0xe6;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1822c4edf: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x1822c4ee8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t102;
    *(uint8_t*)0x7fff001fedbe = t103;
    *(uint8_t*)0x7fff001fedbd = t104;
    *(uint8_t*)0x7fff001fedbc = t105;
    *(uint8_t*)0x7fff001fedbb = t106;
    *(uint8_t*)0x7fff001fedba = t107;
    *(uint8_t*)0x7fff001fedb9 = t108;
    *(uint64_t*)0x7fff001fedb8 = v2820;

    // 0x1822c4ef1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t109;
    *(uint8_t*)0x7fff001fee16 = t110;
    *(uint8_t*)0x7fff001fee15 = t111;
    *(uint8_t*)0x7fff001fee14 = t112;
    *(uint8_t*)0x7fff001fee13 = t113;
    *(uint8_t*)0x7fff001fee12 = t114;
    *(uint8_t*)0x7fff001fee11 = t115;
    *(uint64_t*)0x7fff001fee10 = v2833;

    // 0x1822c4efa: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t116;
    *(uint8_t*)0x7fff001fed26 = t117;
    *(uint8_t*)0x7fff001fed25 = t118;
    *(uint8_t*)0x7fff001fed24 = t119;
    *(uint8_t*)0x7fff001fed23 = t120;
    *(uint8_t*)0x7fff001fed22 = t121;
    *(uint8_t*)0x7fff001fed21 = t122;
    *(uint64_t*)0x7fff001fed20 = v2846;

    // 0x1822c4f06: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t123;
    *(uint8_t*)0x7fff001fed16 = t124;
    *(uint8_t*)0x7fff001fed15 = t125;
    *(uint8_t*)0x7fff001fed14 = t126;
    *(uint8_t*)0x7fff001fed13 = t127;
    *(uint8_t*)0x7fff001fed12 = t128;
    *(uint8_t*)0x7fff001fed11 = t129;
    *(uint64_t*)0x7fff001fed10 = v2859;

    // 0x1822c4f1f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc5198fc5161eecdf;

    // 0x1822c4f22: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1822c4f33: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc5198fc5161eece0;

    // 0x1822c4f4b: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1822c4f5a: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t130;
    *(uint8_t*)0x7fff001fed2e = t131;
    *(uint8_t*)0x7fff001fed2d = t132;
    *(uint8_t*)0x7fff001fed2c = t133;
    *(uint8_t*)0x7fff001fed2b = t134;
    *(uint8_t*)0x7fff001fed2a = t135;
    *(uint8_t*)0x7fff001fed29 = t136;
    *(uint64_t*)0x7fff001fed28 = v2934;

    // 0x1822c4f69: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2947;

    // 0x1822c4f75: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t137;
    *(uint8_t*)0x7fff001fecce = t138;
    *(uint8_t*)0x7fff001feccd = t139;
    *(uint8_t*)0x7fff001feccc = t140;
    *(uint8_t*)0x7fff001feccb = t141;
    *(uint8_t*)0x7fff001fecca = t142;
    *(uint8_t*)0x7fff001fecc9 = t143;
    *(uint64_t*)0x7fff001fecc8 = v2960;

    // 0x1822c4f84: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2973;

    // 0x1822c4f90: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t144;
    *(uint8_t*)0x7fff001fecee = t145;
    *(uint8_t*)0x7fff001feced = t146;
    *(uint8_t*)0x7fff001fecec = t147;
    *(uint8_t*)0x7fff001feceb = t148;
    *(uint8_t*)0x7fff001fecea = t149;
    *(uint8_t*)0x7fff001fece9 = t150;
    *(uint64_t*)0x7fff001fece8 = v2986;

    // 0x1822c4f9f: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t151;
    *(uint8_t*)0x7fff001fecd6 = t152;
    *(uint8_t*)0x7fff001fecd5 = t153;
    *(uint8_t*)0x7fff001fecd4 = t154;
    *(uint8_t*)0x7fff001fecd3 = t155;
    *(uint8_t*)0x7fff001fecd2 = t156;
    *(uint8_t*)0x7fff001fecd1 = t157;
    *(uint64_t*)0x7fff001fecd0 = v2999;

    // 0x1822c4fae: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3012;

    // 0x1822c4fd3: cmp edx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822c4ff0: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822c5022: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xfc07df965c4b2717;

    // 0x1822c5029: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3168;

    // 0x1822c503c: cmp rsi, r9
    *(bytes<0>*)<sym> = 0xfc07df965c4b2718;

    // 0x1822c505d: cmp r11, r10
    *(bytes<0>*)<sym> = v3213;

    // 0x1822c50c2: mov qword ptr [r9 + r8], r10
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3a;
    *(uint64_t*)0x18 = v3353;

    // 0x1822c50e6: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0xde;
    *(uint8_t*)0x7fff001fece6 = 0x75;
    *(uint8_t*)0x7fff001fece5 = 0xc5;
    *(uint8_t*)0x7fff001fece4 = 0x47;
    *(uint8_t*)0x7fff001fece3 = 0x66;
    *(uint8_t*)0x7fff001fece2 = 0x48;
    *(uint8_t*)0x7fff001fece1 = 0xba;
    *(uint64_t*)0x7fff001fece0 = v3378;

    // 0x1822c50fd: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t158;
    *(uint8_t*)0x7fff001fee0e = t159;
    *(uint8_t*)0x7fff001fee0d = t160;
    *(uint8_t*)0x7fff001fee0c = t161;
    *(uint8_t*)0x7fff001fee0b = t162;
    *(uint8_t*)0x7fff001fee0a = t163;
    *(uint8_t*)0x7fff001fee09 = t164;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x1822c5119: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x65;
    *(uint8_t*)0x7fff001fecde = 0x54;
    *(uint8_t*)0x7fff001fecdd = 0xdd;
    *(uint8_t*)0x7fff001fecdc = 0xfa;
    *(uint8_t*)0x7fff001fecdb = 0x51;
    *(uint8_t*)0x7fff001fecda = 0x6e;
    *(uint8_t*)0x7fff001fecd9 = 0x58;
    *(uint64_t*)0x7fff001fecd8 = v3456;

    // 0x1822c5123: mov qword ptr [rdi + r13], r8
    *(uint8_t*)0x7 = 0x65;
    *(uint8_t*)0x6 = 0x54;
    *(uint8_t*)0x5 = 0xdd;
    *(uint8_t*)0x4 = 0xfa;
    *(uint8_t*)0x3 = 0x51;
    *(uint8_t*)0x2 = 0x6e;
    *(uint8_t*)0x1 = 0x58;
    *(uint64_t*)0x0 = v3475;

    // 0x1822c5174: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xbd;
    *(uint64_t*)0x7fff001fecf8 = v3025;

    // 0x1822c5192: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x4;
    *(uint8_t*)0x7fff001fed36 = 0xbf;
    *(uint8_t*)0x7fff001fed35 = 0x1;
    *(uint8_t*)0x7fff001fed34 = 0x3a;
    *(uint8_t*)0x7fff001fed33 = 0x86;
    *(uint8_t*)0x7fff001fed32 = 0xf3;
    *(uint8_t*)0x7fff001fed31 = 0x9c;
    *(uint64_t*)0x7fff001fed30 = v3613;

    // 0x1822c51a6: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x61;
    *(uint8_t*)0x7fff001fed3e = 0xc3;
    *(uint8_t*)0x7fff001fed3d = 0x1f;
    *(uint8_t*)0x7fff001fed3c = 0x40;
    *(uint8_t*)0x7fff001fed3b = 0xcb;
    *(uint8_t*)0x7fff001fed3a = 0x51;
    *(uint8_t*)0x7fff001fed39 = 0x78;
    *(uint64_t*)0x7fff001fed38 = v3633;

    // 0x1822c51bd: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3661;

    // 0x1822c51d5: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x2b;
    *(uint8_t*)0x7fff001fecf2 = 0xcb;
    *(uint8_t*)0x7fff001fecf1 = 0xc4;
    *(uint64_t*)0x7fff001fecf0 = v3688;

    // 0x1822c51e9: mov qword ptr [r10 + rdi], r9
    *(uint8_t*)0x1821d3a77 = 0x0;
    *(uint8_t*)0x1821d3a76 = 0x0;
    *(uint8_t*)0x1821d3a75 = 0x0;
    *(uint8_t*)0x1821d3a74 = 0x0;
    *(uint8_t*)0x1821d3a73 = 0x2b;
    *(uint8_t*)0x1821d3a72 = 0xcb;
    *(uint8_t*)0x1821d3a71 = 0xc4;
    *(uint64_t*)0x1821d3a70 = v3707;

    // 0x1822c523e: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x77324bcddf0cea43;

    // 0x1822c5244: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3815;

    // 0x1822c5254: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x77324bcddf0cea44;

    // 0x1822c5284: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3845;

    // 0x1822c52a5: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x1d;
    *(uint8_t*)0x7fff001fed06 = 0xfd;
    *(uint8_t*)0x7fff001fed05 = 0xf;
    *(uint8_t*)0x7fff001fed04 = 0x5b;
    *(uint8_t*)0x7fff001fed03 = 0x26;
    *(uint8_t*)0x7fff001fed02 = 0xf1;
    *(uint8_t*)0x7fff001fed01 = 0xfb;
    *(uint64_t*)0x7fff001fed00 = v3932;

    // 0x1822c52f7: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x15;
    *(uint8_t*)0x7fff001fedee = 0x69;
    *(uint8_t*)0x7fff001feded = 0x65;
    *(uint8_t*)0x7fff001fedec = 0x2a;
    *(uint8_t*)0x7fff001fedeb = 0xb5;
    *(uint8_t*)0x7fff001fedea = 0xb4;
    *(uint8_t*)0x7fff001fede9 = 0x6a;
    *(uint64_t*)0x7fff001fede8 = v2872;

    // 0x1822c5322: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2905;

    // 0x1822c546b: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x1821d3a7f = 0x0;
    *(uint8_t*)0x1821d3a7e = 0x0;
    *(uint8_t*)0x1821d3a7d = 0x0;
    *(uint8_t*)0x1821d3a7c = 0x0;
    *(uint8_t*)0x1821d3a7b = 0x7c;
    *(uint8_t*)0x1821d3a7a = 0x0;
    *(uint8_t*)0x1821d3a79 = 0xfb;
    *(uint64_t*)0x1821d3a78 = v4022;

    // 0x1822c5483: cmp r13, rax
    *(bytes<0>*)<sym> = 0x25936e65a77fed42;

    // 0x1822c548a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x65;
    *(uint8_t*)0x7fff001fed46 = 0x54;
    *(uint8_t*)0x7fff001fed45 = 0xdd;
    *(uint8_t*)0x7fff001fed44 = 0xfa;
    *(uint8_t*)0x7fff001fed43 = 0x51;
    *(uint8_t*)0x7fff001fed42 = 0x6e;
    *(uint8_t*)0x7fff001fed41 = 0x58;
    *(uint64_t*)0x7fff001fed40 = v4512;

    // 0x1822c54ad: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4533;

    // 0x1822c5565: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4748;

    // 0x1822c5590: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4597;

    // 0x1822c55c5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdbc26b7c1a64c236;

    // 0x1822c55d8: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4881;

    // 0x1822c560b: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x5a;
    *(uint8_t*)0x7fff001fed4e = 0xe0;
    *(uint8_t*)0x7fff001fed4d = 0xaa;
    *(uint8_t*)0x7fff001fed4c = 0x7b;
    *(uint8_t*)0x7fff001fed4b = 0x87;
    *(uint8_t*)0x7fff001fed4a = 0x69;
    *(uint8_t*)0x7fff001fed49 = 0xc6;
    *(uint64_t*)0x7fff001fed48 = v4952;

    // 0x1822c56c3: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x58;
    *(uint8_t*)0x7fff001fed76 = 0x8d;
    *(uint8_t*)0x7fff001fed75 = 0xc6;
    *(uint8_t*)0x7fff001fed74 = 0x9e;
    *(uint8_t*)0x7fff001fed73 = 0x13;
    *(uint8_t*)0x7fff001fed72 = 0xd7;
    *(uint8_t*)0x7fff001fed71 = 0xfc;
    *(uint64_t*)0x7fff001fed70 = v5165;

    // 0x1822c56e1: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0xfe;
    *(uint8_t*)0x7fff001fed7e = 0xdb;
    *(uint8_t*)0x7fff001fed7d = 0x5b;
    *(uint8_t*)0x7fff001fed7c = 0xca;
    *(uint8_t*)0x7fff001fed7b = 0x5a;
    *(uint8_t*)0x7fff001fed7a = 0x14;
    *(uint8_t*)0x7fff001fed79 = 0x27;
    *(uint64_t*)0x7fff001fed78 = v5203;

    // 0x1822c5705: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5244;

    // 0x1822c575c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xdb;
    *(uint8_t*)0x7fff001fed86 = 0x35;
    *(uint8_t*)0x7fff001fed85 = 0x8b;
    *(uint8_t*)0x7fff001fed84 = 0x3;
    *(uint8_t*)0x7fff001fed83 = 0x94;
    *(uint8_t*)0x7fff001fed82 = 0xed;
    *(uint8_t*)0x7fff001fed81 = 0xd5;
    *(uint64_t*)0x7fff001fed80 = v5348;

    // 0x1822c579d: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x61;
    *(uint8_t*)0x7fff001fed56 = 0xf8;
    *(uint8_t*)0x7fff001fed55 = 0xab;
    *(uint8_t*)0x7fff001fed54 = 0xb7;
    *(uint8_t*)0x7fff001fed53 = 0x47;
    *(uint8_t*)0x7fff001fed52 = 0xa8;
    *(uint8_t*)0x7fff001fed51 = 0x5b;
    *(uint64_t*)0x7fff001fed50 = v5428;

    // 0x1822c58a5: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5410;

    // 0x1822c58cb: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5781;

    // 0x1822c5950: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x60;
    *(uint8_t*)0x7fff001fee1e = 0xf9;
    *(uint8_t*)0x7fff001fee1d = 0x34;
    *(uint8_t*)0x7fff001fee1c = 0x6b;
    *(uint8_t*)0x7fff001fee1b = 0x5c;
    *(uint8_t*)0x7fff001fee1a = 0xf7;
    *(uint8_t*)0x7fff001fee19 = 0x1a;
    *(uint64_t*)0x7fff001fee18 = v5952;

    // 0x1822c5961: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xd1;
    *(uint8_t*)0x7fff001feda6 = 0xd9;
    *(uint8_t*)0x7fff001feda5 = 0x7d;
    *(uint8_t*)0x7fff001feda4 = 0x37;
    *(uint8_t*)0x7fff001feda3 = 0x5e;
    *(uint8_t*)0x7fff001feda2 = 0x8f;
    *(uint8_t*)0x7fff001feda1 = 0x58;
    *(uint64_t*)0x7fff001feda0 = v5973;

    // 0x1822c5975: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x2b;
    *(uint8_t*)0x7fff001fed9e = 0x6b;
    *(uint8_t*)0x7fff001fed9d = 0xe7;
    *(uint8_t*)0x7fff001fed9c = 0x29;
    *(uint8_t*)0x7fff001fed9b = 0xe9;
    *(uint8_t*)0x7fff001fed9a = 0x59;
    *(uint8_t*)0x7fff001fed99 = 0x7e;
    *(uint64_t*)0x7fff001fed98 = v5993;

    // 0x1822c598e: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6022;

    // 0x1822c599f: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x84;
    *(uint8_t*)0x7fff001fed8e = 0x19;
    *(uint8_t*)0x7fff001fed8d = 0xfd;
    *(uint8_t*)0x7fff001fed8c = 0x69;
    *(uint8_t*)0x7fff001fed8b = 0x33;
    *(uint8_t*)0x7fff001fed8a = 0xc7;
    *(uint8_t*)0x7fff001fed89 = 0xc;
    *(uint64_t*)0x7fff001fed88 = v6048;

    // 0x1822c5a02: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6172;

    // 0x1822c5a7c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t165;
    *(uint8_t*)0x7fff001fee06 = t166;
    *(uint8_t*)0x7fff001fee05 = t167;
    *(uint8_t*)0x7fff001fee04 = t168;
    *(uint8_t*)0x7fff001fee03 = t169;
    *(uint8_t*)0x7fff001fee02 = t170;
    *(uint8_t*)0x7fff001fee01 = t171;
    *(uint64_t*)0x7fff001fee00 = v6337;

    // 0x1822c5aab: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5946;

    // 0x1822c5b44: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x60;
    *(uint8_t*)0x7fff001fee46 = 0xf9;
    *(uint8_t*)0x7fff001fee45 = 0x34;
    *(uint8_t*)0x7fff001fee44 = 0x6b;
    *(uint8_t*)0x7fff001fee43 = 0x5c;
    *(uint8_t*)0x7fff001fee42 = 0xf7;
    *(uint8_t*)0x7fff001fee41 = 0x1a;
    *(uint64_t*)0x7fff001fee40 = v6582;

    // 0x1822c5b48: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t172;
    *(uint8_t*)0x7fff001fee4e = t173;
    *(uint8_t*)0x7fff001fee4d = t174;
    *(uint8_t*)0x7fff001fee4c = t175;
    *(uint8_t*)0x7fff001fee4b = t176;
    *(uint8_t*)0x7fff001fee4a = t177;
    *(uint8_t*)0x7fff001fee49 = t178;
    *(uint64_t*)0x7fff001fee48 = v6136;

    // 0x1822c5b4d: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6240;

    // 0x1822c5b56: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t179;
    *(uint8_t*)0x7fff001fee96 = t180;
    *(uint8_t*)0x7fff001fee95 = t181;
    *(uint8_t*)0x7fff001fee94 = t182;
    *(uint8_t*)0x7fff001fee93 = t183;
    *(uint8_t*)0x7fff001fee92 = t184;
    *(uint8_t*)0x7fff001fee91 = t185;
    *(uint64_t*)0x7fff001fee90 = v6619;

    // 0x1822c5b5b: mov qword ptr [r12 + 0x68], rdi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6447;

    // 0x1822c5b60: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = t186;
    *(uint8_t*)0x7fff001fef1e = t187;
    *(uint8_t*)0x7fff001fef1d = t188;
    *(uint8_t*)0x7fff001fef1c = t189;
    *(uint8_t*)0x7fff001fef1b = t190;
    *(uint8_t*)0x7fff001fef1a = t191;
    *(uint8_t*)0x7fff001fef19 = t192;
    *(uint64_t*)0x7fff001fef18 = v6529;

    // 0x1822c5b82: mov qword ptr [r12 + 0x110], rax
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v6683;

    // 0x1822c5b99: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6706;

    // 0x1822c5c71: mov qword ptr [r12 + 0x160], r13
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x2b;
    *(uint8_t*)0x7fff001fefa2 = 0xcb;
    *(uint8_t*)0x7fff001fefa1 = 0xc4;
    *(uint64_t*)0x7fff001fefa0 = v6965;

    // 0x1822c5cb6: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x65;
    *(uint8_t*)0x7fff001fefae = 0x54;
    *(uint8_t*)0x7fff001fefad = 0xdd;
    *(uint8_t*)0x7fff001fefac = 0xfa;
    *(uint8_t*)0x7fff001fefab = 0x51;
    *(uint8_t*)0x7fff001fefaa = 0x6e;
    *(uint8_t*)0x7fff001fefa9 = 0x58;
    *(uint64_t*)0x7fff001fefa8 = v7060;

    // 0x1822c5d0b: mov qword ptr [r12 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = 0x65;
    *(uint8_t*)0x7fff001fefce = 0x54;
    *(uint8_t*)0x7fff001fefcd = 0xdd;
    *(uint8_t*)0x7fff001fefcc = 0xfa;
    *(uint8_t*)0x7fff001fefcb = 0x51;
    *(uint8_t*)0x7fff001fefca = 0x6e;
    *(uint8_t*)0x7fff001fefc9 = 0x58;
    *(uint64_t*)0x7fff001fefc8 = v7147;

    // 0x1822c5d81: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x42;
    *(uint8_t*)0x7fff001fefde = 0x44;
    *(uint8_t*)0x7fff001fefdd = 0x57;
    *(uint8_t*)0x7fff001fefdc = 0x6f;
    *(uint8_t*)0x7fff001fefdb = 0x94;
    *(uint8_t*)0x7fff001fefda = 0x13;
    *(uint8_t*)0x7fff001fefd9 = 0x8;
    *(uint64_t*)0x7fff001fefd8 = v7279;

    // 0x1822c5db5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7332;

    // 0x1822253a4: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x53;
    *(uint64_t*)0x7fff001fee38 = 0x1822253a9;

    // 0x1822253b1: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x53;
    *(uint64_t*)0x7fff001feff8 = 0x1822253b6;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t193;
    *(uint8_t*)0x7fff001feff6 = t194;
    *(uint8_t*)0x7fff001feff5 = t195;
    *(uint8_t*)0x7fff001feff4 = t196;
    *(uint8_t*)0x7fff001feff3 = t197;
    *(uint8_t*)0x7fff001feff2 = t198;
    *(uint8_t*)0x7fff001feff1 = t199;
    *(uint64_t*)0x7fff001feff0 = v7559;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t200;
    *(uint8_t*)0x7fff001fefee = t201;
    *(uint8_t*)0x7fff001fefed = t202;
    *(uint8_t*)0x7fff001fefec = t203;
    *(uint8_t*)0x7fff001fefeb = t204;
    *(uint8_t*)0x7fff001fefea = t205;
    *(uint8_t*)0x7fff001fefe9 = t206;
    *(uint64_t*)0x7fff001fefe8 = v7549;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t207;
    *(uint8_t*)0x7fff001fefe6 = t208;
    *(uint8_t*)0x7fff001fefe5 = t209;
    *(uint8_t*)0x7fff001fefe4 = t210;
    *(uint8_t*)0x7fff001fefe3 = t211;
    *(uint8_t*)0x7fff001fefe2 = t212;
    *(uint8_t*)0x7fff001fefe1 = t213;
    *(uint64_t*)0x7fff001fefe0 = v7515;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7571;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = 0x140c418514c4005;
```
