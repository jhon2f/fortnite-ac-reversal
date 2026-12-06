# Devirtualized pseudocode — chain adll_18222378f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18222378f` |
| seed | `0x83f1084bf48b5b7f` |
| insns_emulated | `950` |
| expected_insns | `859` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 847 |
| raw mem_writes | 1038 |
| stmts after lifting | 1885 |
| constant-only writes before fold | 1282 |
| constant-only writes after fold  | 1282 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 586 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xfbbbcb9a131b95f2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2898 - v2896)
    t2 = (v3423 - v2818)
    t3 = (v4050 - v2859)
    t4 = (v4052 - v4016)
    t5 = (v4086 + v4078)
    t6 = (v4016 + v2859)
    t7 = (v5591 ^ v5587)
    t8 = (v5593 * v5587)
    t9 = (v5604 >> 0x3c)
   t10 = (v5613 >> 0x20)
   t11 = (v5615 >> (zext<64>(extract<7:0>(v5606)) & 0x3f))
   t12 = (v5622 ^ v5600)
   t13 = (v5638 ^ v5636)
   t14 = (v5640 * v5636)
   t15 = (v5651 >> 0x3c)
   t16 = (v5660 >> 0x20)
   t17 = (v5662 >> (zext<64>(extract<7:0>(v5653)) & 0x3f))
   t18 = (v5629 * v5587)
   t19 = (v5669 ^ v5647)
   t20 = (v5680 * v5636)
   t21 = (v5676 ^ v5687)
   t22 = (v5700 ^ v5698)
   t23 = (v5702 * v5698)
   t24 = (v5713 >> 0x3c)
   t25 = (v5722 >> 0x20)
   t26 = (v5724 >> (zext<64>(extract<7:0>(v5715)) & 0x3f))
   t27 = (v5738 ^ v5691)
   t28 = (v5731 ^ v5709)
   t29 = (v5747 * v5698)
   t30 = (v5754 ^ v5687)
   t31 = (v5765 ^ v5758)
   t32 = (v5767 | v5740)
   t33 = concat(0x0, ((v5831 == 1) ? 0x1 : 0x0))
   t34 = (v5844 ^ v5842)
   t35 = (v5846 * v5842)
   t36 = (v5857 >> 0x3c)
   t37 = (v5866 >> 0x20)
   t38 = (v5868 >> (zext<64>(extract<7:0>(v5859)) & 0x3f))
   t39 = (v5875 ^ v5853)
   t40 = (v5882 * v5842)
   t41 = (v5889 ^ v5687)
   t42 = concat(0x0, ((v5917 == 1) ? 0x1 : 0x0))
   t43 = (v5934 ^ v5932)
   t44 = (v5936 * v5932)
   t45 = (v5947 >> 0x3c)
   t46 = (v5956 >> 0x20)
   t47 = (v5958 >> (zext<64>(extract<7:0>(v5949)) & 0x3f))
   t48 = (v5965 ^ v5943)
   t49 = (v5972 * v5932)
   t50 = (v5979 ^ v5687)
   t51 = (v6035 + v6027)
   t52 = (v6107 - v6105)
   t53 = concat(extract<63:8>(v5943), 0x1)
   t54 = concat(extract<63:8>(v5943), 0x73)
   t55 = concat(extract<63:8>(v5687), 0x1)
   t56 = (v6535 - v6527)
   t57 = (v6537 + v6553)
   t58 = (v6654 - v6656)
   t59 = (v6672 - v6656)
   t60 = (v6850 - v6848)
   t61 = (v6860 + v6852)
   t62 = extract<63:56>(v2056)
   t63 = extract<55:48>(v2056)
   t64 = extract<47:40>(v2056)
   t65 = extract<39:32>(v2056)
   t66 = extract<31:24>(v2056)
   t67 = extract<23:16>(v2056)
   t68 = extract<15:8>(v2056)
   t69 = extract<63:56>(v2055)
   t70 = extract<55:48>(v2055)
   t71 = extract<47:40>(v2055)
   t72 = extract<39:32>(v2055)
   t73 = extract<31:24>(v2055)
   t74 = extract<23:16>(v2055)
   t75 = extract<15:8>(v2055)
   t76 = extract<63:56>(v2049)
   t77 = extract<55:48>(v2049)
   t78 = extract<47:40>(v2049)
   t79 = extract<39:32>(v2049)
   t80 = extract<31:24>(v2049)
   t81 = extract<23:16>(v2049)
   t82 = extract<15:8>(v2049)
   t83 = extract<63:56>(v2053)
   t84 = extract<55:48>(v2053)
   t85 = extract<47:40>(v2053)
   t86 = extract<39:32>(v2053)
   t87 = extract<31:24>(v2053)
   t88 = extract<23:16>(v2053)
   t89 = extract<15:8>(v2053)
   t90 = extract<63:56>(v2054)
   t91 = extract<55:48>(v2054)
   t92 = extract<47:40>(v2054)
   t93 = extract<39:32>(v2054)
   t94 = extract<31:24>(v2054)
   t95 = extract<23:16>(v2054)
   t96 = extract<15:8>(v2054)
   t97 = extract<63:56>(v2050)
   t98 = extract<55:48>(v2050)
   t99 = extract<47:40>(v2050)
  t100 = extract<39:32>(v2050)
  t101 = extract<31:24>(v2050)
  t102 = extract<23:16>(v2050)
  t103 = extract<15:8>(v2050)
  t104 = extract<63:56>(v2059)
  t105 = extract<55:48>(v2059)
  t106 = extract<47:40>(v2059)
  t107 = extract<39:32>(v2059)
  t108 = extract<31:24>(v2059)
  t109 = extract<23:16>(v2059)
  t110 = extract<15:8>(v2059)
  t111 = extract<63:56>(v2058)
  t112 = extract<55:48>(v2058)
  t113 = extract<47:40>(v2058)
  t114 = extract<39:32>(v2058)
  t115 = extract<31:24>(v2058)
  t116 = extract<23:16>(v2058)
  t117 = extract<15:8>(v2058)
  t118 = extract<63:56>(v2057)
  t119 = extract<55:48>(v2057)
  t120 = extract<47:40>(v2057)
  t121 = extract<39:32>(v2057)
  t122 = extract<31:24>(v2057)
  t123 = extract<23:16>(v2057)
  t124 = extract<15:8>(v2057)
  t125 = extract<63:56>(v2048)
  t126 = extract<55:48>(v2048)
  t127 = extract<47:40>(v2048)
  t128 = extract<39:32>(v2048)
  t129 = extract<31:24>(v2048)
  t130 = extract<23:16>(v2048)
  t131 = extract<15:8>(v2048)
  t132 = extract<63:56>(v2051)
  t133 = extract<55:48>(v2051)
  t134 = extract<47:40>(v2051)
  t135 = extract<39:32>(v2051)
  t136 = extract<31:24>(v2051)
  t137 = extract<23:16>(v2051)
  t138 = extract<15:8>(v2051)
  t139 = extract<63:56>(v2833)
  t140 = extract<55:48>(v2833)
  t141 = extract<47:40>(v2833)
  t142 = extract<39:32>(v2833)
  t143 = extract<31:24>(v2833)
  t144 = extract<23:16>(v2833)
  t145 = extract<15:8>(v2833)
  t146 = extract<63:56>(v2846)
  t147 = extract<55:48>(v2846)
  t148 = extract<47:40>(v2846)
  t149 = extract<39:32>(v2846)
  t150 = extract<31:24>(v2846)
  t151 = extract<23:16>(v2846)
  t152 = extract<15:8>(v2846)
  t153 = extract<63:56>(v2912)
  t154 = extract<55:48>(v2912)
  t155 = extract<47:40>(v2912)
  t156 = extract<39:32>(v2912)
  t157 = extract<31:24>(v2912)
  t158 = extract<23:16>(v2912)
  t159 = extract<15:8>(v2912)
  t160 = extract<63:56>(v2925)
  t161 = extract<55:48>(v2925)
  t162 = extract<47:40>(v2925)
  t163 = extract<39:32>(v2925)
  t164 = extract<31:24>(v2925)
  t165 = extract<23:16>(v2925)
  t166 = extract<15:8>(v2925)
  t167 = extract<63:56>(v2938)
  t168 = extract<55:48>(v2938)
  t169 = extract<47:40>(v2938)
  t170 = extract<39:32>(v2938)
  t171 = extract<31:24>(v2938)
  t172 = extract<23:16>(v2938)
  t173 = extract<15:8>(v2938)
  t174 = extract<63:56>(v2951)
  t175 = extract<55:48>(v2951)
  t176 = extract<47:40>(v2951)
  t177 = extract<39:32>(v2951)
  t178 = extract<31:24>(v2951)
  t179 = extract<23:16>(v2951)
  t180 = extract<15:8>(v2951)
  t181 = extract<63:56>(v2964)
  t182 = extract<55:48>(v2964)
  t183 = extract<47:40>(v2964)
  t184 = extract<39:32>(v2964)
  t185 = extract<31:24>(v2964)
  t186 = extract<23:16>(v2964)
  t187 = extract<15:8>(v2964)
  t188 = (v5893 - v5900)
  t189 = extract<63:56>(v5983)
  t190 = extract<55:48>(v5983)
  t191 = extract<47:40>(v5983)
  t192 = extract<39:32>(v5983)
  t193 = extract<31:24>(v5983)
  t194 = extract<23:16>(v5983)
  t195 = extract<15:8>(v5983)
  t196 = extract<63:56>(v7109)
  t197 = extract<55:48>(v7109)
  t198 = extract<47:40>(v7109)
  t199 = extract<39:32>(v7109)
  t200 = extract<31:24>(v7109)
  t201 = extract<23:16>(v7109)
  t202 = extract<15:8>(v7109)
  t203 = extract<63:56>(v7099)
  t204 = extract<55:48>(v7099)
  t205 = extract<47:40>(v7099)
  t206 = extract<39:32>(v7099)
  t207 = extract<31:24>(v7099)
  t208 = extract<23:16>(v7099)
  t209 = extract<15:8>(v7099)
  t210 = extract<63:56>(v7065)
  t211 = extract<55:48>(v7065)
  t212 = extract<47:40>(v7065)
  t213 = extract<39:32>(v7065)
  t214 = extract<31:24>(v7065)
  t215 = extract<23:16>(v7065)
  t216 = extract<15:8>(v7065)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822b76a0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822339f7: mov rbp, rsp
    rbp = v2770;

    // 0x182233a01: mov r9, r12
    r9 = v2673;

    // 0x182233a0b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x182233a13: mov rdx, qword ptr [r12 + 8]
    rdx = v2056;

    // 0x182233a21: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x182233a2d: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x182233a39: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2053;

    // 0x182233a3e: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x182233a6b: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x182233a76: sub rsi, rax
    rsi = t1;

    // 0x182233a7d: mov rdi, qword ptr [r9 + 0x68]
    rdi = v2050;

    // 0x182233a88: mov rdi, qword ptr [r9 + 0x118]
    rdi = v2058;

    // 0x182233a96: mov rdi, qword ptr [r9 + 0x130]
    rdi = v2057;

    // 0x182233aa1: mov rdi, qword ptr [r9 + 0x160]
    rdi = v2048;

    // 0x182233aaf: mov rdi, qword ptr [r9 + 0x168]
    rdi = v2051;

    // 0x182233abd: mov r13, qword ptr [r9 + 0x188]
    r13 = v2598;

    // 0x182233ac8: mov r11, qword ptr [r9 + 0x190]
    r11 = v2652;

    // 0x182233ae5: mov r10, rsi
    r10 = v2992;

    // 0x182233b00: or rax, r10
    rax = v3009;

    // 0x182233b03: mov r10, rsi
    r10 = v2992;

    // 0x182233b26: or r9, rax
    r9 = v3098;

    // 0x182233b48: mov r14, rsi
    r14 = v2992;

    // 0x182233b63: or rdi, r14
    rdi = v3151;

    // 0x182233b81: or r10, rsi
    r10 = v3238;

    // 0x182233b92: mov rsi, r15
    rsi = v3271;

    // 0x182233b98: lea rdi, [r10 + r9]
    rdi = v3114;

    // 0x182233b9c: sub rsi, r10
    rsi = v3275;

    // 0x182233bdd: add r10, rbx
    r10 = v3339;

    // 0x182233c05: mov r10, rdi
    r10 = v3376;

    // 0x182233c1c: mov rsi, r15
    rsi = v3271;

    // 0x182233c1f: sub rsi, rdx
    rsi = t2;

    // 0x182233c3e: add rdi, r9
    rdi = v3443;

    // 0x182233c73: mov rsi, r15
    rsi = v3271;

    // 0x182233c79: sub rsi, rdi
    rsi = v3523;

    // 0x182233c8f: add rdx, rdi
    rdx = v3557;

    // 0x182233c96: add rdx, r9
    rdx = v3565;

    // 0x182233cb6: mov r10, rdi
    r10 = v3587;

    // 0x182233ccd: mov rbx, rdi
    rbx = v3626;

    // 0x182233d05: add rsi, rdi
    rsi = v3649;

    // 0x182233d25: mov r9, rbx
    r9 = v3634;

    // 0x182233d40: add r9, rbx
    r9 = v3730;

    // 0x182233d88: sub rdx, rdi
    rdx = v3816;

    // 0x182233da2: add rsi, rdi
    rsi = v3842;

    // 0x182233da9: mov r14, rbx
    r14 = v3792;

    // 0x182233db0: add rsi, r9
    rsi = v3861;

    // 0x182233deb: sub r13, r9
    r13 = v3945;

    // 0x182233dfb: add r9, rdx
    r9 = v3896;

    // 0x182233e0f: add rdx, r10
    rdx = v3981;

    // 0x182233e4a: mov rsi, r15
    rsi = v3271;

    // 0x182233e4d: sub rsi, rcx
    rsi = t3;

    // 0x182233e50: mov r9, r12
    r9 = v2894;

    // 0x182233e5b: sub rsi, rdx
    rsi = t4;

    // 0x182233e5e: sub rsi, rdi
    rsi = v4070;

    // 0x182233e6b: add r10, rsi
    r10 = t5;

    // 0x182233e6e: mov rsi, qword ptr [r9 + rcx]
    rsi = v3462;

    // 0x182233e79: add rdx, rcx
    rdx = t6;

    // 0x182233e7c: add rdx, rdi
    rdx = v4109;

    // 0x182233e83: add rdx, r10
    rdx = v4117;

    // 0x182233e94: mov rcx, r11
    rcx = v2990;

    // 0x182233e97: mov r13, r15
    r13 = v3271;

    // 0x182233ece: add r13, rsi
    r13 = v4143;

    // 0x182233ed8: sub rdx, rsi
    rdx = v4189;

    // 0x182233ee5: mov r9, r10
    r9 = v4139;

    // 0x182233ee8: xor r9, rsi
    r9 = v4228;

    // 0x182233eef: mov rcx, r9
    rcx = v4239;

    // 0x182233ef6: mov rdi, r9
    rdi = v4239;

    // 0x182233f0d: mov r15, rcx
    r15 = v4270;

    // 0x182233f21: mov r9, r10
    r9 = v4139;

    // 0x182233f24: mov r11, r10
    r11 = v4139;

    // 0x182233f27: xor r9, rsi
    r9 = v4291;

    // 0x182233f2e: mov rcx, r9
    rcx = v4304;

    // 0x182233f35: mov rdx, r9
    rdx = v4304;

    // 0x182233f53: mov rbx, r11
    rbx = v4295;

    // 0x182233f56: xor rbx, r10
    rbx = v4351;

    // 0x182233f5d: mov rcx, rbx
    rcx = v4362;

    // 0x182233f64: mov r9, rbx
    r9 = v4362;

    // 0x182233f8f: mov r10, r11
    r10 = v4295;

    // 0x182233f99: xor r10, rdi
    r10 = v4419;

    // 0x182233fa0: mov rcx, r10
    rcx = v4441;

    // 0x182233fa7: mov rbx, r10
    rbx = v4441;

    // 0x182233ff3: mov r10, r11
    r10 = v4295;

    // 0x182233ff6: xor r10, r9
    r10 = v4537;

    // 0x182233ffd: mov rcx, r10
    rcx = v4548;

    // 0x182234004: mov rbx, r10
    rbx = v4548;

    // 0x18223402f: mov r11, rcx
    r11 = v4609;

    // 0x182234040: mov r13, qword ptr [rbp - 0x40]
    r13 = v2977;

    // 0x182234044: mov r9, r13
    r9 = v4631;

    // 0x182234047: xor r9, rdi
    r9 = v4629;

    // 0x18223404e: mov rcx, r9
    rcx = v4642;

    // 0x182234055: mov rdx, r9
    rdx = v4642;

    // 0x18223406c: mov r10, r13
    r10 = v4631;

    // 0x18223406f: xor r10, r9
    r10 = v4678;

    // 0x182234076: mov rcx, r10
    rcx = v4689;

    // 0x18223407d: mov rbx, r10
    rbx = v4689;

    // 0x1822340b2: sub rdi, rsi
    rdi = v4770;

    // 0x1822340dd: mov r10, r13
    r10 = v4631;

    // 0x1822340e0: xor r10, r9
    r10 = v4812;

    // 0x1822340e7: mov rcx, r10
    rcx = v4823;

    // 0x1822340ee: mov rbx, r10
    rbx = v4823;

    // 0x18223412a: mov r9, r13
    r9 = v4631;

    // 0x18223412d: xor r9, rax
    r9 = v4912;

    // 0x182234134: mov rcx, r9
    rcx = v4923;

    // 0x18223413b: mov r10, r9
    r10 = v4923;

    // 0x182234171: mov r9, r13
    r9 = v4631;

    // 0x182234174: xor r9, rax
    r9 = v4998;

    // 0x18223417b: mov rcx, r9
    rcx = v5009;

    // 0x182234182: mov r10, r9
    r10 = v5009;

    // 0x18223419d: add rdi, rsi
    rdi = v4733;

    // 0x1822341a0: mov rax, r10
    rax = v5049;

    // 0x1822341a3: sub rax, rdi
    rax = v5075;

    // 0x1822341cd: mov r9, r13
    r9 = v4631;

    // 0x1822341d0: xor r9, rax
    r9 = v5126;

    // 0x1822341d7: mov rcx, r9
    rcx = v5137;

    // 0x1822341de: mov rdx, r9
    rdx = v5137;

    // 0x1822341e5: shr rdx, cl
    rdx = v5152;

    // 0x1822341e8: add r10, rdi
    r10 = v5067;

    // 0x1822341fc: mov r9, r13
    r9 = v4631;

    // 0x1822341ff: xor r9, rdi
    r9 = v5185;

    // 0x182234206: mov rcx, r9
    rcx = v5196;

    // 0x18223420d: mov rax, r9
    rax = v5196;

    // 0x18223422e: mov rbx, rcx
    rbx = v5245;

    // 0x18223423f: mov rdi, r13
    rdi = v4631;

    // 0x182234242: xor rdi, rdx
    rdi = v5265;

    // 0x182234249: mov rcx, rdi
    rcx = v5276;

    // 0x182234250: mov r9, rdi
    r9 = v5276;

    // 0x182234275: mov rsi, r8
    rsi = v2861;

    // 0x18223428b: sub r11, r10
    r11 = v5365;

    // 0x18223429c: mov rcx, rbx
    rcx = v5252;

    // 0x1822342b2: mov r9, r13
    r9 = v4631;

    // 0x1822342b5: xor r9, r8
    r9 = v5410;

    // 0x1822342bc: mov rcx, r9
    rcx = v5421;

    // 0x1822342c3: mov rbx, r9
    rbx = v5421;

    // 0x1822342f2: mov r12, rdi
    r12 = v5483;

    // 0x182234303: mov r9, r13
    r9 = v4631;

    // 0x182234306: xor r9, rdx
    r9 = v5503;

    // 0x18223430d: mov rcx, r9
    rcx = v5514;

    // 0x182234314: mov rbx, r9
    rbx = v5514;

    // 0x182234328: sub rbx, r10
    rbx = v5554;

    // 0x18223432b: sub rbx, r11
    rbx = v5561;

    // 0x182234345: mov r8, qword ptr [rbp - 0x18]
    r8 = v2938;

    // 0x182234349: mov rbx, r8
    rbx = v5589;

    // 0x18223434c: xor rbx, r9
    rbx = t7;

    // 0x18223434f: imul rbx, r9
    rbx = t8;

    // 0x182234353: mov rcx, rbx
    rcx = v5600;

    // 0x182234356: shr rcx, 0x3c
    rcx = t9;

    // 0x18223435a: mov rax, rbx
    rax = v5600;

    // 0x18223435d: shr rax, 0x20
    rax = t10;

    // 0x182234361: shr rax, cl
    rax = t11;

    // 0x182234364: xor rax, rbx
    rax = t12;

    // 0x182234371: mov r13, r8
    r13 = v5589;

    // 0x182234374: xor r13, r15
    r13 = t13;

    // 0x182234377: imul r13, r15
    r13 = t14;

    // 0x18223437b: mov rcx, r13
    rcx = v5647;

    // 0x18223437e: shr rcx, 0x3c
    rcx = t15;

    // 0x182234382: mov rbx, r13
    rbx = v5647;

    // 0x182234385: shr rbx, 0x20
    rbx = t16;

    // 0x182234389: shr rbx, cl
    rbx = t17;

    // 0x18223438c: imul rax, r9
    rax = t18;

    // 0x182234390: xor rbx, r13
    rbx = t19;

    // 0x182234393: imul rbx, r15
    rbx = t20;

    // 0x182234397: xor rax, rbx
    rax = t21;

    // 0x1822343a4: mov r15, r8
    r15 = v5589;

    // 0x1822343a7: xor r15, r9
    r15 = t22;

    // 0x1822343aa: imul r15, r9
    r15 = t23;

    // 0x1822343ae: mov rcx, r15
    rcx = v5709;

    // 0x1822343b1: shr rcx, 0x3c
    rcx = t24;

    // 0x1822343b5: mov r13, r15
    r13 = v5709;

    // 0x1822343b8: shr r13, 0x20
    r13 = t25;

    // 0x1822343bc: shr r13, cl
    r13 = t26;

    // 0x1822343c9: xor rcx, rax
    rcx = t27;

    // 0x1822343cc: xor r13, r15
    r13 = t28;

    // 0x1822343cf: imul r13, r9
    r13 = t29;

    // 0x1822343d3: xor r13, rbx
    r13 = t30;

    // 0x1822343e0: xor r9, r13
    r9 = t31;

    // 0x1822343e7: mov rax, qword ptr [rbp - 0x10]
    rax = v3792;

    // 0x1822343f5: add r13, r10
    r13 = v5166;

    // 0x182234402: sub rsi, r13
    rsi = v5799;

    // 0x182234411: or r9, rcx
    r9 = t32;

    // 0x182234414: sete r15b
    r15 = t33;

    // 0x182234425: mov rdx, r8
    rdx = v5589;

    // 0x182234428: xor rdx, r9
    rdx = t34;

    // 0x18223442b: imul rdx, r9
    rdx = t35;

    // 0x18223442f: mov rcx, rdx
    rcx = v5853;

    // 0x182234432: shr rcx, 0x3c
    rcx = t36;

    // 0x182234436: mov rax, rdx
    rax = v5853;

    // 0x182234439: shr rax, 0x20
    rax = t37;

    // 0x18223443d: shr rax, cl
    rax = t38;

    // 0x182234440: xor rax, rdx
    rax = t39;

    // 0x182234443: imul rax, r9
    rax = t40;

    // 0x182234447: xor rax, rbx
    rax = t41;

    // 0x182234454: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x182234460: sete dl
    rdx = t42;

    // 0x182234469: mov r9, rdx
    r9 = v5923;

    // 0x182234476: mov rdx, r8
    rdx = v5589;

    // 0x182234479: xor rdx, rax
    rdx = t43;

    // 0x18223447c: imul rdx, rax
    rdx = t44;

    // 0x182234480: mov rcx, rdx
    rcx = v5943;

    // 0x182234483: shr rcx, 0x3c
    rcx = t45;

    // 0x182234487: mov r8, rdx
    r8 = v5943;

    // 0x18223448a: shr r8, 0x20
    r8 = t46;

    // 0x18223448e: shr r8, cl
    r8 = t47;

    // 0x182234491: xor r8, rdx
    r8 = t48;

    // 0x182234494: imul r8, rax
    r8 = t49;

    // 0x182234498: xor r8, rbx
    r8 = t50;

    // 0x18223449f: mov rax, r8
    rax = v5983;

    // 0x1822344a2: sub rax, r10
    rax = v6001;

    // 0x1822344a5: sub rax, r11
    rax = v6003;

    // 0x1822344a8: sub rax, rdi
    rax = v6011;

    // 0x1822344ab: sub rax, rsi
    rax = v6019;

    // 0x1822344b8: add rcx, rax
    rcx = t51;

    // 0x1822344bb: add r13, qword ptr [rbp - 0x60]
    r13 = v2805;

    // 0x1822344bf: add r13, rsi
    r13 = v6045;

    // 0x1822344cf: mov r11, r9
    r11 = v5930;

    // 0x1822344d6: add rax, rcx
    rax = v6063;

    // 0x1822344d9: mov r10, rax
    r10 = v6077;

    // 0x1822344e4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2820;

    // 0x1822344e8: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2846;

    // 0x1822344ef: sub rdi, rcx
    rdi = t52;

    // 0x1822344f2: mov dl, byte ptr [rbp - 2]
    rdx = t53;

    // 0x1822344f8: or dl, al
    rdx = t54;

    // 0x1822344fa: mov bl, byte ptr [rbp - 3]
    rbx = t55;

    // 0x182234506: mov rax, qword ptr [rbp - 0xa0]
    rax = v4201;

    // 0x18223450d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4506;

    // 0x182234537: mov r14, r11
    r14 = v6071;

    // 0x18223453e: add rax, rcx
    rax = v6105;

    // 0x182234541: mov rsi, r12
    rsi = v5902;

    // 0x18223454d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5375;

    // 0x182234554: mov r12, rcx
    r12 = v6247;

    // 0x182234557: or r12, qword ptr [rbp - 0x28]
    r12 = v5809;

    // 0x18223455b: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5483;

    // 0x18223455f: or r12, rdi
    r12 = v6258;

    // 0x18223457b: add rax, r8
    rax = v6273;

    // 0x182234587: sub r8, rax
    r8 = v6269;

    // 0x182234594: add r15, r8
    r15 = v6306;

    // 0x182234597: mov r11, qword ptr [rbp - 0x48]
    r11 = v5104;

    // 0x18223459f: sub r8, r15
    r8 = v6298;

    // 0x1822345ac: add r13, r8
    r13 = v6330;

    // 0x1822345b3: sub r8, r13
    r8 = v6322;

    // 0x1822345c0: add rbx, r8
    rbx = v6352;

    // 0x1822345c7: or rdi, rcx
    rdi = v6247;

    // 0x1822345d8: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2912;

    // 0x1822345df: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4295;

    // 0x1822345e6: sub rdx, rcx
    rdx = v6382;

    // 0x1822345ed: add rcx, r11
    rcx = v6394;

    // 0x1822345f0: sub r10, rcx
    r10 = v6375;

    // 0x182234604: mov r10, qword ptr [rbp - 0x108]
    r10 = v2925;

    // 0x18223460b: sub r10, rcx
    r10 = v6428;

    // 0x18223460e: add rcx, rax
    rcx = v6424;

    // 0x182234611: sub r10, rax
    r10 = v6430;

    // 0x182234614: add rax, r11
    rax = v6394;

    // 0x182234617: mov rdi, rdx
    rdi = v6386;

    // 0x18223461a: sub rdi, rax
    rdi = v6462;

    // 0x182234622: add rcx, r10
    rcx = v6472;

    // 0x182234625: sub rdi, r10
    rdi = v6464;

    // 0x182234628: mov rdx, r14
    rdx = v6209;

    // 0x18223462f: add rdi, rcx
    rdi = v6476;

    // 0x182234636: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3626;

    // 0x18223463d: mov r14, qword ptr [rbp - 0x50]
    r14 = v4752;

    // 0x182234645: mov rax, qword ptr [rbp - 0xd0]
    rax = v3587;

    // 0x18223464c: add rax, rcx
    rax = v6525;

    // 0x18223464f: mov r10, qword ptr [rbp - 0x110]
    r10 = v2951;

    // 0x182234656: sub r10, rax
    r10 = t56;

    // 0x182234666: add r10, rax
    r10 = t57;

    // 0x182234669: mov r11, qword ptr [rbp - 0x48]
    r11 = v5104;

    // 0x18223466d: mov rdi, r11
    rdi = v6563;

    // 0x182234674: sub r9, rdi
    r9 = v6545;

    // 0x18223467a: add rcx, qword ptr [rbp - 0xe0]
    rcx = v3730;

    // 0x182234681: sub r10, rdi
    r10 = v6555;

    // 0x182234684: add rcx, rdi
    rcx = v6587;

    // 0x18223468b: sub r10, r9
    r10 = v6595;

    // 0x18223468e: add rcx, r9
    rcx = v6603;

    // 0x182234695: add rcx, r10
    rcx = v6623;

    // 0x18223469f: mov r10, qword ptr [rbp - 0x118]
    r10 = v2964;

    // 0x1822346a6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4096;

    // 0x1822346ad: sub r10, rcx
    r10 = t58;

    // 0x1822346b0: mov rax, r11
    rax = v6563;

    // 0x1822346b7: mov r9, qword ptr [rbp - 0x120]
    r9 = v2833;

    // 0x1822346be: sub r9, rcx
    r9 = t59;

    // 0x1822346c1: lea rdi, [rax + rcx]
    rdi = v6656;

    // 0x1822346c5: sub r9, rax
    r9 = v6674;

    // 0x1822346c8: sub r10, rax
    r10 = v6658;

    // 0x1822346cf: add rdi, r9
    rdi = v6682;

    // 0x1822346d2: sub r10, r9
    r10 = v6692;

    // 0x1822346d9: add r10, rdi
    r10 = v6704;

    // 0x1822346e3: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3376;

    // 0x1822346ea: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3905;

    // 0x182234701: mov rdi, r11
    rdi = v6563;

    // 0x182234704: or rdi, r14
    rdi = v6519;

    // 0x18223470b: mov rax, qword ptr [rbp - 0x40]
    rax = v2977;

    // 0x182234712: sub rax, rdi
    rax = v6780;

    // 0x182234715: mov r9, rax
    r9 = v6788;

    // 0x182234725: mov r9, rdx
    r9 = v6492;

    // 0x182234728: or r12, rdx
    r12 = v6492;

    // 0x18223472f: add rdi, qword ptr [rbp - 0xf8]
    rdi = v3443;

    // 0x182234736: add rdi, rax
    rdi = v6821;

    // 0x182234740: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5049;

    // 0x182234747: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5983;

    // 0x18223474b: sub rdx, rcx
    rdx = t60;

    // 0x182234758: add rax, rdx
    rax = t61;

    // 0x18223475f: mov rdx, rcx
    rdx = v6870;

    // 0x182234773: add rcx, rax
    rcx = v6882;

    // 0x18223478c: sub r8, rbx
    r8 = v6344;

    // 0x182234799: add rax, r8
    rax = v6927;

    // 0x1822347a1: sub r8, rax
    r8 = v6919;

    // 0x1822347ae: add rdi, r8
    rdi = v6949;

    // 0x1822347b5: add rcx, qword ptr [rbp - 0xc0]
    rcx = v2990;

    // 0x1822347bc: add rcx, qword ptr [rbp - 0x20]
    rcx = v6963;

    // 0x1822347c0: add rcx, r15
    rcx = v6971;

    // 0x1822347c3: add rcx, r13
    rcx = v6979;

    // 0x1822347c6: add rcx, rbx
    rcx = v6987;

    // 0x1822347c9: add rcx, rax
    rcx = v6995;

    // 0x1822347cc: add rcx, rdi
    rcx = v7003;

    // 0x1822347e0: mov r12, rsi
    r12 = v6223;

    // 0x1822347ea: pop rbp
    rbp = v2057;

    // 0x18221cb25: mov rsp, r12
    rsp = v7037;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6215;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6498;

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
    rcx = v6635;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6724;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6829;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7119;

    // 0x18005c632: mov rsi, rdx
    rsi = v7073;

    // 0x18005c639: mov rax, rsi
    rax = v7185;

    // 0x18005c640: mov rcx, rsi
    rcx = v7185;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7240;

    // 0x18005c697: mov rax, r11
    rax = v7270;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0xfbbbcb9a131b95f2;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t62;
    *(uint8_t*)0x7fff001fee4e = t63;
    *(uint8_t*)0x7fff001fee4d = t64;
    *(uint8_t*)0x7fff001fee4c = t65;
    *(uint8_t*)0x7fff001fee4b = t66;
    *(uint8_t*)0x7fff001fee4a = t67;
    *(uint8_t*)0x7fff001fee49 = t68;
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
    *(uint8_t*)0x7fff001fee6f = t69;
    *(uint8_t*)0x7fff001fee6e = t70;
    *(uint8_t*)0x7fff001fee6d = t71;
    *(uint8_t*)0x7fff001fee6c = t72;
    *(uint8_t*)0x7fff001fee6b = t73;
    *(uint8_t*)0x7fff001fee6a = t74;
    *(uint8_t*)0x7fff001fee69 = t75;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t76;
    *(uint8_t*)0x7fff001fee76 = t77;
    *(uint8_t*)0x7fff001fee75 = t78;
    *(uint8_t*)0x7fff001fee74 = t79;
    *(uint8_t*)0x7fff001fee73 = t80;
    *(uint8_t*)0x7fff001fee72 = t81;
    *(uint8_t*)0x7fff001fee71 = t82;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t83;
    *(uint8_t*)0x7fff001fee7e = t84;
    *(uint8_t*)0x7fff001fee7d = t85;
    *(uint8_t*)0x7fff001fee7c = t86;
    *(uint8_t*)0x7fff001fee7b = t87;
    *(uint8_t*)0x7fff001fee7a = t88;
    *(uint8_t*)0x7fff001fee79 = t89;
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
    *(uint8_t*)0x7fff001fee97 = t90;
    *(uint8_t*)0x7fff001fee96 = t91;
    *(uint8_t*)0x7fff001fee95 = t92;
    *(uint8_t*)0x7fff001fee94 = t93;
    *(uint8_t*)0x7fff001fee93 = t94;
    *(uint8_t*)0x7fff001fee92 = t95;
    *(uint8_t*)0x7fff001fee91 = t96;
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
    *(uint8_t*)0x7fff001feeaf = t97;
    *(uint8_t*)0x7fff001feeae = t98;
    *(uint8_t*)0x7fff001feead = t99;
    *(uint8_t*)0x7fff001feeac = t100;
    *(uint8_t*)0x7fff001feeab = t101;
    *(uint8_t*)0x7fff001feeaa = t102;
    *(uint8_t*)0x7fff001feea9 = t103;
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
    *(uint8_t*)0x7fff001fef1f = t104;
    *(uint8_t*)0x7fff001fef1e = t105;
    *(uint8_t*)0x7fff001fef1d = t106;
    *(uint8_t*)0x7fff001fef1c = t107;
    *(uint8_t*)0x7fff001fef1b = t108;
    *(uint8_t*)0x7fff001fef1a = t109;
    *(uint8_t*)0x7fff001fef19 = t110;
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
    *(uint8_t*)0x7fff001fef5f = t111;
    *(uint8_t*)0x7fff001fef5e = t112;
    *(uint8_t*)0x7fff001fef5d = t113;
    *(uint8_t*)0x7fff001fef5c = t114;
    *(uint8_t*)0x7fff001fef5b = t115;
    *(uint8_t*)0x7fff001fef5a = t116;
    *(uint8_t*)0x7fff001fef59 = t117;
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
    *(uint8_t*)0x7fff001fef77 = t118;
    *(uint8_t*)0x7fff001fef76 = t119;
    *(uint8_t*)0x7fff001fef75 = t120;
    *(uint8_t*)0x7fff001fef74 = t121;
    *(uint8_t*)0x7fff001fef73 = t122;
    *(uint8_t*)0x7fff001fef72 = t123;
    *(uint8_t*)0x7fff001fef71 = t124;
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
    *(uint8_t*)0x7fff001fefa7 = t125;
    *(uint8_t*)0x7fff001fefa6 = t126;
    *(uint8_t*)0x7fff001fefa5 = t127;
    *(uint8_t*)0x7fff001fefa4 = t128;
    *(uint8_t*)0x7fff001fefa3 = t129;
    *(uint8_t*)0x7fff001fefa2 = t130;
    *(uint8_t*)0x7fff001fefa1 = t131;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t132;
    *(uint8_t*)0x7fff001fefae = t133;
    *(uint8_t*)0x7fff001fefad = t134;
    *(uint8_t*)0x7fff001fefac = t135;
    *(uint8_t*)0x7fff001fefab = t136;
    *(uint8_t*)0x7fff001fefaa = t137;
    *(uint8_t*)0x7fff001fefa9 = t138;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t62;
    *(uint8_t*)0x7fff001fee26 = t63;
    *(uint8_t*)0x7fff001fee25 = t64;
    *(uint8_t*)0x7fff001fee24 = t65;
    *(uint8_t*)0x7fff001fee23 = t66;
    *(uint8_t*)0x7fff001fee22 = t67;
    *(uint8_t*)0x7fff001fee21 = t68;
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

    // 0x1822237a6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822b76b1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822b76c2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822339f6: push rbp
    *(uint8_t*)0x7fff001fee37 = t118;
    *(uint8_t*)0x7fff001fee36 = t119;
    *(uint8_t*)0x7fff001fee35 = t120;
    *(uint8_t*)0x7fff001fee34 = t121;
    *(uint8_t*)0x7fff001fee33 = t122;
    *(uint8_t*)0x7fff001fee32 = t123;
    *(uint8_t*)0x7fff001fee31 = t124;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182233a04: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x182233a0f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x1a;
    *(uint8_t*)0x7fff001fedd6 = 0x14;
    *(uint8_t*)0x7fff001fedd5 = 0x46;
    *(uint8_t*)0x7fff001fedd4 = 0xaa;
    *(uint8_t*)0x7fff001fedd3 = 0x26;
    *(uint8_t*)0x7fff001fedd2 = 0x2b;
    *(uint8_t*)0x7fff001fedd1 = 0x2f;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x182233a1d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2820;

    // 0x182233a26: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t139;
    *(uint8_t*)0x7fff001fed16 = t140;
    *(uint8_t*)0x7fff001fed15 = t141;
    *(uint8_t*)0x7fff001fed14 = t142;
    *(uint8_t*)0x7fff001fed13 = t143;
    *(uint8_t*)0x7fff001fed12 = t144;
    *(uint8_t*)0x7fff001fed11 = t145;
    *(uint64_t*)0x7fff001fed10 = v2833;

    // 0x182233a32: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t146;
    *(uint8_t*)0x7fff001fed4e = t147;
    *(uint8_t*)0x7fff001fed4d = t148;
    *(uint8_t*)0x7fff001fed4c = t149;
    *(uint8_t*)0x7fff001fed4b = t150;
    *(uint8_t*)0x7fff001fed4a = t151;
    *(uint8_t*)0x7fff001fed49 = t152;
    *(uint64_t*)0x7fff001fed48 = v2846;

    // 0x182233a50: cmp r8, rax
    *(bytes<0>*)<sym> = 0xbaf7ae7f31b7484b;

    // 0x182233a53: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x182233a64: cmp r8, rax
    *(bytes<0>*)<sym> = 0xbaf7ae7f31b7484c;

    // 0x182233a81: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t153;
    *(uint8_t*)0x7fff001fed36 = t154;
    *(uint8_t*)0x7fff001fed35 = t155;
    *(uint8_t*)0x7fff001fed34 = t156;
    *(uint8_t*)0x7fff001fed33 = t157;
    *(uint8_t*)0x7fff001fed32 = t158;
    *(uint8_t*)0x7fff001fed31 = t159;
    *(uint64_t*)0x7fff001fed30 = v2912;

    // 0x182233a8f: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t160;
    *(uint8_t*)0x7fff001fed2e = t161;
    *(uint8_t*)0x7fff001fed2d = t162;
    *(uint8_t*)0x7fff001fed2c = t163;
    *(uint8_t*)0x7fff001fed2b = t164;
    *(uint8_t*)0x7fff001fed2a = t165;
    *(uint8_t*)0x7fff001fed29 = t166;
    *(uint64_t*)0x7fff001fed28 = v2925;

    // 0x182233a9d: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t167;
    *(uint8_t*)0x7fff001fee1e = t168;
    *(uint8_t*)0x7fff001fee1d = t169;
    *(uint8_t*)0x7fff001fee1c = t170;
    *(uint8_t*)0x7fff001fee1b = t171;
    *(uint8_t*)0x7fff001fee1a = t172;
    *(uint8_t*)0x7fff001fee19 = t173;
    *(uint64_t*)0x7fff001fee18 = v2938;

    // 0x182233aa8: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t174;
    *(uint8_t*)0x7fff001fed26 = t175;
    *(uint8_t*)0x7fff001fed25 = t176;
    *(uint8_t*)0x7fff001fed24 = t177;
    *(uint8_t*)0x7fff001fed23 = t178;
    *(uint8_t*)0x7fff001fed22 = t179;
    *(uint8_t*)0x7fff001fed21 = t180;
    *(uint64_t*)0x7fff001fed20 = v2951;

    // 0x182233ab6: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t181;
    *(uint8_t*)0x7fff001fed1e = t182;
    *(uint8_t*)0x7fff001fed1d = t183;
    *(uint8_t*)0x7fff001fed1c = t184;
    *(uint8_t*)0x7fff001fed1b = t185;
    *(uint8_t*)0x7fff001fed1a = t186;
    *(uint8_t*)0x7fff001fed19 = t187;
    *(uint64_t*)0x7fff001fed18 = v2964;

    // 0x182233ac4: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2977;

    // 0x182233af2: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x18;

    // 0x182233b0a: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x182233b35: cmp r8, r10
    *(bytes<0>*)<sym> = 0xf69f590bbe5d20c0;

    // 0x182233b55: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x18;

    // 0x182233b6a: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x182233be4: mov qword ptr [rsi + rdi], r10
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3e;
    *(uint64_t*)0x18 = v3351;

    // 0x182233c08: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x18;
    *(uint8_t*)0x7fff001fed46 = 0x10;
    *(uint8_t*)0x7fff001fed45 = 0x27;
    *(uint8_t*)0x7fff001fed44 = 0xe6;
    *(uint8_t*)0x7fff001fed43 = 0x15;
    *(uint8_t*)0x7fff001fed42 = 0xd3;
    *(uint8_t*)0x7fff001fed41 = 0x39;
    *(uint64_t*)0x7fff001fed40 = v3376;

    // 0x182233c37: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x3;
    *(uint8_t*)0x7fff001fed3e = 0x15;
    *(uint8_t*)0x7fff001fed3d = 0xb1;
    *(uint8_t*)0x7fff001fed3c = 0x7b;
    *(uint8_t*)0x7fff001fed3b = 0x8e;
    *(uint8_t*)0x7fff001fed3a = 0x79;
    *(uint8_t*)0x7fff001fed39 = 0x9b;
    *(uint64_t*)0x7fff001fed38 = v3443;

    // 0x182233c41: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7 = 0x3;
    *(uint8_t*)0x6 = 0x15;
    *(uint8_t*)0x5 = 0xb1;
    *(uint8_t*)0x4 = 0x7b;
    *(uint8_t*)0x3 = 0x8e;
    *(uint8_t*)0x2 = 0x79;
    *(uint8_t*)0x1 = 0x9b;
    *(uint64_t*)0x0 = v3462;

    // 0x182233cb9: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x9e;
    *(uint8_t*)0x7fff001fed66 = 0x12;
    *(uint8_t*)0x7fff001fed65 = 0x48;
    *(uint8_t*)0x7fff001fed64 = 0xda;
    *(uint8_t*)0x7fff001fed63 = 0xa9;
    *(uint8_t*)0x7fff001fed62 = 0xc5;
    *(uint8_t*)0x7fff001fed61 = 0xb;
    *(uint64_t*)0x7fff001fed60 = v3587;

    // 0x182233cd0: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x21;
    *(uint8_t*)0x7fff001fed5e = 0xd5;
    *(uint8_t*)0x7fff001fed5d = 0x92;
    *(uint8_t*)0x7fff001fed5c = 0xa8;
    *(uint8_t*)0x7fff001fed5b = 0x97;
    *(uint8_t*)0x7fff001fed5a = 0x66;
    *(uint8_t*)0x7fff001fed59 = 0x66;
    *(uint64_t*)0x7fff001fed58 = v3626;

    // 0x182233d39: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x76;
    *(uint8_t*)0x7fff001fed52 = 0x8a;
    *(uint8_t*)0x7fff001fed51 = 0xf4;
    *(uint64_t*)0x7fff001fed50 = v3730;

    // 0x182233d51: cmp r8, r10
    *(bytes<0>*)<sym> = 0x3f0ff5ca7fe49265;

    // 0x182233d54: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x182233d64: cmp r8, r10
    *(bytes<0>*)<sym> = 0x3f0ff5ca7fe49266;

    // 0x182233d74: mov qword ptr [r10 + rdx], r9
    *(uint8_t*)0x1821d3e67 = 0x0;
    *(uint8_t*)0x1821d3e66 = 0x0;
    *(uint8_t*)0x1821d3e65 = 0x0;
    *(uint8_t*)0x1821d3e64 = 0x0;
    *(uint8_t*)0x1821d3e63 = 0x76;
    *(uint8_t*)0x1821d3e62 = 0x8a;
    *(uint8_t*)0x1821d3e61 = 0xf4;
    *(uint64_t*)0x1821d3e60 = v3749;

    // 0x182233d9b: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xbd;
    *(uint64_t*)0x7fff001fed70 = v2990;

    // 0x182233dac: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3792;

    // 0x182233dcd: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xbc;
    *(uint8_t*)0x7fff001fed6e = 0x43;
    *(uint8_t*)0x7fff001fed6d = 0x57;
    *(uint8_t*)0x7fff001fed6c = 0xcb;
    *(uint8_t*)0x7fff001fed6b = 0x47;
    *(uint8_t*)0x7fff001fed6a = 0xa2;
    *(uint8_t*)0x7fff001fed69 = 0x99;
    *(uint64_t*)0x7fff001fed68 = v3905;

    // 0x182233e1c: mov qword ptr [rdi + rsi], rdx
    *(uint8_t*)0x1821d3e6f = 0x0;
    *(uint8_t*)0x1821d3e6e = 0x0;
    *(uint8_t*)0x1821d3e6d = 0x0;
    *(uint8_t*)0x1821d3e6c = 0x0;
    *(uint8_t*)0x1821d3e6b = 0x3a;
    *(uint8_t*)0x1821d3e6a = 0x23;
    *(uint8_t*)0x1821d3e69 = 0x37;
    *(uint64_t*)0x1821d3e68 = v3993;

    // 0x182233e72: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x3;
    *(uint8_t*)0x7fff001fed86 = 0x15;
    *(uint8_t*)0x7fff001fed85 = 0xb1;
    *(uint8_t*)0x7fff001fed84 = 0x7b;
    *(uint8_t*)0x7fff001fed83 = 0x8e;
    *(uint8_t*)0x7fff001fed82 = 0x79;
    *(uint8_t*)0x7fff001fed81 = 0x9b;
    *(uint64_t*)0x7fff001fed80 = v4096;

    // 0x182233ed1: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xed;
    *(uint64_t*)0x7fff001fed90 = v4201;

    // 0x182233f92: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4295;

    // 0x182233fd9: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4506;

    // 0x182234022: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x27e53d078d432be1;

    // 0x182234032: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4609;

    // 0x18223409c: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x72;

    // 0x1822340a4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4752;

    // 0x1822340c9: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe985b90c5e0db5fa;

    // 0x1822340fb: mov dword ptr [rbp - 0x30], r11d
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x182234115: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x3ac658713a0a170;

    // 0x18223411d: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x18223415b: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdd02df8730ccd66;

    // 0x182234164: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x182234196: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0xa2;
    *(uint8_t*)0x7fff001fed9e = 0xcf;
    *(uint8_t*)0x7fff001fed9d = 0x67;
    *(uint8_t*)0x7fff001fed9c = 0x44;
    *(uint8_t*)0x7fff001fed9b = 0x3d;
    *(uint8_t*)0x7fff001fed9a = 0x1a;
    *(uint8_t*)0x7fff001fed99 = 0x3f;
    *(uint64_t*)0x7fff001fed98 = v5049;

    // 0x1822341bb: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5104;

    // 0x182234231: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xd5;
    *(uint8_t*)0x7fff001fedc6 = 0x7c;
    *(uint8_t*)0x7fff001fedc5 = 0x1;
    *(uint8_t*)0x7fff001fedc4 = 0x86;
    *(uint8_t*)0x7fff001fedc3 = 0xab;
    *(uint8_t*)0x7fff001fedc2 = 0xfa;
    *(uint8_t*)0x7fff001fedc1 = 0x8c;
    *(uint64_t*)0x7fff001fedc0 = v5245;

    // 0x182234271: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xc9;
    *(uint8_t*)0x7fff001fedbe = 0x92;
    *(uint8_t*)0x7fff001fedbd = 0x1f;
    *(uint8_t*)0x7fff001fedbc = 0x2b;
    *(uint8_t*)0x7fff001fedbb = 0x84;
    *(uint8_t*)0x7fff001fedba = 0x77;
    *(uint8_t*)0x7fff001fedb9 = 0x8a;
    *(uint64_t*)0x7fff001fedb8 = v5325;

    // 0x182234278: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x2e;
    *(uint8_t*)0x7fff001fedb6 = 0x1d;
    *(uint8_t*)0x7fff001fedb5 = 0xa0;
    *(uint8_t*)0x7fff001fedb4 = 0xa6;
    *(uint8_t*)0x7fff001fedb3 = 0xb;
    *(uint8_t*)0x7fff001fedb2 = 0x3c;
    *(uint8_t*)0x7fff001fedb1 = 0x1c;
    *(uint64_t*)0x7fff001fedb0 = v2861;

    // 0x182234291: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5375;

    // 0x1822342f5: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5483;

    // 0x182234409: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5809;

    // 0x18223445d: cmp rax, rcx
    *(bytes<0>*)<sym> = t188;

    // 0x18223449b: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t189;
    *(uint8_t*)0x7fff001fee26 = t190;
    *(uint8_t*)0x7fff001fee25 = t191;
    *(uint8_t*)0x7fff001fee24 = t192;
    *(uint8_t*)0x7fff001fee23 = t193;
    *(uint8_t*)0x7fff001fee22 = t194;
    *(uint8_t*)0x7fff001fee21 = t195;
    *(uint64_t*)0x7fff001fee20 = v5983;

    // 0x1822344dc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xf9;
    *(uint8_t*)0x7fff001fee1e = 0x11;
    *(uint8_t*)0x7fff001fee1d = 0xb;
    *(uint8_t*)0x7fff001fee1c = 0x23;
    *(uint8_t*)0x7fff001fee1b = 0xe6;
    *(uint8_t*)0x7fff001fee1a = 0xf;
    *(uint8_t*)0x7fff001fee19 = 0x93;
    *(uint64_t*)0x7fff001fee18 = v6077;

    // 0x182234544: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0xf9;
    *(uint8_t*)0x7fff001fee46 = 0x11;
    *(uint8_t*)0x7fff001fee45 = 0xb;
    *(uint8_t*)0x7fff001fee44 = 0x23;
    *(uint8_t*)0x7fff001fee43 = 0xe6;
    *(uint8_t*)0x7fff001fee42 = 0xf;
    *(uint8_t*)0x7fff001fee41 = 0x93;
    *(uint64_t*)0x7fff001fee40 = v6085;

    // 0x182234548: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6215;

    // 0x182234583: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6283;

    // 0x182234632: mov qword ptr [rsi + 0x68], rdi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6498;

    // 0x182234698: mov qword ptr [rsi + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x76;
    *(uint8_t*)0x7fff001fefa2 = 0x8a;
    *(uint8_t*)0x7fff001fefa1 = 0xf4;
    *(uint64_t*)0x7fff001fefa0 = v6635;

    // 0x1822346dc: mov qword ptr [rsi + 0x168], r10
    *(uint8_t*)0x7fff001fefaf = 0x3;
    *(uint8_t*)0x7fff001fefae = 0x15;
    *(uint8_t*)0x7fff001fefad = 0xb1;
    *(uint8_t*)0x7fff001fefac = 0x7b;
    *(uint8_t*)0x7fff001fefab = 0x8e;
    *(uint8_t*)0x7fff001fefaa = 0x79;
    *(uint8_t*)0x7fff001fefa9 = 0x9b;
    *(uint64_t*)0x7fff001fefa8 = v6724;

    // 0x182234739: mov qword ptr [rsi + 0x188], rdi
    *(uint8_t*)0x7fff001fefcf = 0x3;
    *(uint8_t*)0x7fff001fefce = 0x15;
    *(uint8_t*)0x7fff001fefcd = 0xb1;
    *(uint8_t*)0x7fff001fefcc = 0x7b;
    *(uint8_t*)0x7fff001fefcb = 0x8e;
    *(uint8_t*)0x7fff001fefca = 0x79;
    *(uint8_t*)0x7fff001fefc9 = 0x9b;
    *(uint64_t*)0x7fff001fefc8 = v6829;

    // 0x182234776: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x42;
    *(uint8_t*)0x7fff001fefde = 0xd5;
    *(uint8_t*)0x7fff001fefdd = 0xac;
    *(uint8_t*)0x7fff001fefdc = 0x97;
    *(uint8_t*)0x7fff001fefdb = 0xfd;
    *(uint8_t*)0x7fff001fefda = 0x41;
    *(uint8_t*)0x7fff001fefd9 = 0x62;
    *(uint64_t*)0x7fff001fefd8 = v6894;

    // 0x18221cb28: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xcb;
    *(uint64_t*)0x7fff001fee38 = 0x18221cb2d;

    // 0x18221cb35: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xcb;
    *(uint64_t*)0x7fff001feff8 = 0x18221cb3a;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t196;
    *(uint8_t*)0x7fff001feff6 = t197;
    *(uint8_t*)0x7fff001feff5 = t198;
    *(uint8_t*)0x7fff001feff4 = t199;
    *(uint8_t*)0x7fff001feff3 = t200;
    *(uint8_t*)0x7fff001feff2 = t201;
    *(uint8_t*)0x7fff001feff1 = t202;
    *(uint64_t*)0x7fff001feff0 = v7109;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t203;
    *(uint8_t*)0x7fff001fefee = t204;
    *(uint8_t*)0x7fff001fefed = t205;
    *(uint8_t*)0x7fff001fefec = t206;
    *(uint8_t*)0x7fff001fefeb = t207;
    *(uint8_t*)0x7fff001fefea = t208;
    *(uint8_t*)0x7fff001fefe9 = t209;
    *(uint64_t*)0x7fff001fefe8 = v7099;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t210;
    *(uint8_t*)0x7fff001fefe6 = t211;
    *(uint8_t*)0x7fff001fefe5 = t212;
    *(uint8_t*)0x7fff001fefe4 = t213;
    *(uint8_t*)0x7fff001fefe3 = t214;
    *(uint8_t*)0x7fff001fefe2 = t215;
    *(uint8_t*)0x7fff001fefe1 = t216;
    *(uint64_t*)0x7fff001fefe0 = v7065;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7121;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = 0x301801880590231;
```
