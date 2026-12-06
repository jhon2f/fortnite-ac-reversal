# Devirtualized pseudocode — chain driver_1403ea809

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ea809` |
| seed | `0x51f03e53321c560e` |
| insns_emulated | `4000` |
| expected_insns | `2375` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25b44` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1166 |
| raw mem_writes | 6612 |
| stmts after lifting | 7777 |
| constant-only writes before fold | 7072 |
| constant-only writes after fold  | 7072 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 6386 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25b46
```

## CSE common sub-expressions

```
    t1 = (v4492 * v2974)
    t2 = zext<?>(v4507)
    t3 = zext<?>(v4534)
    t4 = zext<?>(v4537)
    t5 = zext<?>(v4545)
    t6 = zext<?>(v4553)
    t7 = zext<?>(v4570)
    t8 = zext<?>(v4584)
    t9 = zext<?>(v4594)
   t10 = zext<?>(v4655)
   t11 = zext<?>(v4679)
   t12 = zext<?>(v4687)
   t13 = zext<?>(v4695)
   t14 = zext<?>(v4710)
   t15 = zext<?>(v4713)
   t16 = concat(extract<63:8>(v4595), 0x0)
   t17 = concat(extract<63:8>(v4656), 0x0)
   t18 = concat(extract<63:8>(v4714), extract<7:0>(v4713))
   t19 = zext<?>(v4851)
   t20 = zext<?>(v4854)
   t21 = zext<?>(v4862)
   t22 = zext<?>(v4870)
   t23 = (v5532 - v5286)
   t24 = (v5534 - v5492)
   t25 = (v5542 - v5528)
   t26 = (v5560 + v5558)
   t27 = zext<?>(v7483)
   t28 = zext<?>(v7488)
   t29 = zext<?>(v7497)
   t30 = zext<?>(v7506)
   t31 = (v7511 * v7507)
   t32 = extract<63:56>(v2048)
   t33 = extract<55:48>(v2048)
   t34 = extract<47:40>(v2048)
   t35 = extract<39:32>(v2048)
   t36 = extract<31:24>(v2048)
   t37 = extract<23:16>(v2048)
   t38 = extract<15:8>(v2048)
   t39 = extract<63:56>(v2050)
   t40 = extract<55:48>(v2050)
   t41 = extract<47:40>(v2050)
   t42 = extract<39:32>(v2050)
   t43 = extract<31:24>(v2050)
   t44 = extract<23:16>(v2050)
   t45 = extract<15:8>(v2050)
   t46 = extract<63:56>(v2054)
   t47 = extract<55:48>(v2054)
   t48 = extract<47:40>(v2054)
   t49 = extract<39:32>(v2054)
   t50 = extract<31:24>(v2054)
   t51 = extract<23:16>(v2054)
   t52 = extract<15:8>(v2054)
   t53 = extract<63:56>(v2058)
   t54 = extract<55:48>(v2058)
   t55 = extract<47:40>(v2058)
   t56 = extract<39:32>(v2058)
   t57 = extract<31:24>(v2058)
   t58 = extract<23:16>(v2058)
   t59 = extract<15:8>(v2058)
   t60 = extract<63:56>(v2056)
   t61 = extract<55:48>(v2056)
   t62 = extract<47:40>(v2056)
   t63 = extract<39:32>(v2056)
   t64 = extract<31:24>(v2056)
   t65 = extract<23:16>(v2056)
   t66 = extract<15:8>(v2056)
   t67 = extract<63:56>(v2051)
   t68 = extract<55:48>(v2051)
   t69 = extract<47:40>(v2051)
   t70 = extract<39:32>(v2051)
   t71 = extract<31:24>(v2051)
   t72 = extract<23:16>(v2051)
   t73 = extract<15:8>(v2051)
   t74 = extract<63:56>(v2053)
   t75 = extract<55:48>(v2053)
   t76 = extract<47:40>(v2053)
   t77 = extract<39:32>(v2053)
   t78 = extract<31:24>(v2053)
   t79 = extract<23:16>(v2053)
   t80 = extract<15:8>(v2053)
   t81 = extract<63:56>(v2055)
   t82 = extract<55:48>(v2055)
   t83 = extract<47:40>(v2055)
   t84 = extract<39:32>(v2055)
   t85 = extract<31:24>(v2055)
   t86 = extract<23:16>(v2055)
   t87 = extract<15:8>(v2055)
   t88 = extract<63:56>(v2057)
   t89 = extract<55:48>(v2057)
   t90 = extract<47:40>(v2057)
   t91 = extract<39:32>(v2057)
   t92 = extract<31:24>(v2057)
   t93 = extract<23:16>(v2057)
   t94 = extract<15:8>(v2057)
   t95 = extract<63:56>(v2403)
   t96 = extract<55:48>(v2403)
   t97 = extract<47:40>(v2403)
   t98 = extract<39:32>(v2403)
   t99 = extract<31:24>(v2403)
  t100 = extract<23:16>(v2403)
  t101 = extract<15:8>(v2403)
  t102 = extract<63:56>(v2059)
  t103 = extract<55:48>(v2059)
  t104 = extract<47:40>(v2059)
  t105 = extract<39:32>(v2059)
  t106 = extract<31:24>(v2059)
  t107 = extract<23:16>(v2059)
  t108 = extract<15:8>(v2059)
  t109 = extract<63:56>(v2049)
  t110 = extract<55:48>(v2049)
  t111 = extract<47:40>(v2049)
  t112 = extract<39:32>(v2049)
  t113 = extract<31:24>(v2049)
  t114 = extract<23:16>(v2049)
  t115 = extract<15:8>(v2049)
  t116 = extract<63:56>(v2974)
  t117 = extract<55:48>(v2974)
  t118 = extract<47:40>(v2974)
  t119 = extract<39:32>(v2974)
  t120 = extract<31:24>(v2974)
  t121 = extract<23:16>(v2974)
  t122 = extract<15:8>(v2974)
  t123 = extract<63:56>(v2987)
  t124 = extract<55:48>(v2987)
  t125 = extract<47:40>(v2987)
  t126 = extract<39:32>(v2987)
  t127 = extract<31:24>(v2987)
  t128 = extract<23:16>(v2987)
  t129 = extract<15:8>(v2987)
  t130 = extract<63:56>(v3000)
  t131 = extract<55:48>(v3000)
  t132 = extract<47:40>(v3000)
  t133 = extract<39:32>(v3000)
  t134 = extract<31:24>(v3000)
  t135 = extract<23:16>(v3000)
  t136 = extract<15:8>(v3000)
  t137 = extract<63:56>(v3026)
  t138 = extract<55:48>(v3026)
  t139 = extract<47:40>(v3026)
  t140 = extract<39:32>(v3026)
  t141 = extract<31:24>(v3026)
  t142 = extract<23:16>(v3026)
  t143 = extract<15:8>(v3026)
  t144 = extract<63:56>(v3052)
  t145 = extract<55:48>(v3052)
  t146 = extract<47:40>(v3052)
  t147 = extract<39:32>(v3052)
  t148 = extract<31:24>(v3052)
  t149 = extract<23:16>(v3052)
  t150 = extract<15:8>(v3052)
  t151 = extract<63:56>(v3065)
  t152 = extract<55:48>(v3065)
  t153 = extract<47:40>(v3065)
  t154 = extract<39:32>(v3065)
  t155 = extract<31:24>(v3065)
  t156 = extract<23:16>(v3065)
  t157 = extract<15:8>(v3065)
  t158 = extract<63:56>(v3825)
  t159 = extract<55:48>(v3825)
  t160 = extract<47:40>(v3825)
  t161 = extract<39:32>(v3825)
  t162 = extract<31:24>(v3825)
  t163 = extract<23:16>(v3825)
  t164 = extract<15:8>(v3825)
  t165 = extract<31:0>(v4494)
  t166 = (v4534 & 0x3fff)
  t167 = (v4507 & 0x3fff)
  t168 = extract<63:56>(v4494)
  t169 = extract<55:48>(v4494)
  t170 = extract<47:40>(v4494)
  t171 = extract<39:32>(v4494)
  t172 = extract<31:24>(v4494)
  t173 = extract<23:16>(v4494)
  t174 = extract<15:8>(v4494)
  t175 = (v4570 >> 0xe)
  t176 = (v4584 & 0x3fff)
  t177 = (0x3fff & v4584)
  t178 = (v4584 << 0xe)
  t179 = (v4687 | v4553)
  t180 = (v4710 >> 0x1c)
  t181 = extract<7:0>(v4713)
  t182 = zext<?>(v4850)
  t183 = (v4851 << 0x1c)
  t184 = (v4695 & 0xfffffff)
  t185 = (v4862 | v4854)
  t186 = extract<31:24>(v4870)
  t187 = extract<23:16>(v4870)
  t188 = extract<15:8>(v4870)
  t189 = (0xe8f1977b * extract<31:0>(v7481))
  t190 = (0x6d13941c + v7483)
  t191 = (v7488 + 0xca9b5e25)
  t192 = extract<63:56>(v8881)
  t193 = extract<55:48>(v8881)
  t194 = extract<47:40>(v8881)
  t195 = extract<39:32>(v8881)
  t196 = extract<31:24>(v8881)
  t197 = extract<23:16>(v8881)
  t198 = extract<15:8>(v8881)
  t199 = extract<63:56>(v8889)
  t200 = extract<55:48>(v8889)
  t201 = extract<47:40>(v8889)
  t202 = extract<39:32>(v8889)
  t203 = extract<31:24>(v8889)
  t204 = extract<23:16>(v8889)
  t205 = extract<15:8>(v8889)
  t206 = extract<63:56>(v8921)
  t207 = extract<55:48>(v8921)
  t208 = extract<47:40>(v8921)
  t209 = extract<39:32>(v8921)
  t210 = extract<31:24>(v8921)
  t211 = extract<23:16>(v8921)
  t212 = extract<15:8>(v8921)
  t213 = extract<63:56>(v8919)
  t214 = extract<55:48>(v8919)
  t215 = extract<47:40>(v8919)
  t216 = extract<39:32>(v8919)
  t217 = extract<31:24>(v8919)
  t218 = extract<23:16>(v8919)
  t219 = extract<15:8>(v8919)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401307d1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14052bb5a: mov rbp, rsp
    rbp = v2770;

    // 0x14052bb64: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14052bb6c: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14052bb94: mov r8, rsi
    r8 = v2822;

    // 0x14052bbdf: mov r11, r10
    r11 = v2896;

    // 0x14052bbe5: mov rdx, r12
    rdx = v2673;

    // 0x14052bbfc: mov rax, r11
    rax = v2929;

    // 0x14052bc13: mov rsi, qword ptr [rdx]
    rsi = v2710;

    // 0x14052bc1d: mov rsi, qword ptr [rdx + 8]
    rsi = v2048;

    // 0x14052bc28: mov rsi, qword ptr [rdx + 0x30]
    rsi = v2050;

    // 0x14052bc33: mov rsi, qword ptr [rdx + 0x50]
    rsi = v2054;

    // 0x14052bc3b: mov rsi, qword ptr [rdx + 0xc0]
    rsi = v2390;

    // 0x14052bc46: mov rsi, qword ptr [rdx + 0xe8]
    rsi = v2051;

    // 0x14052bc54: mov r14, qword ptr [rdx + 0xf0]
    r14 = v2406;

    // 0x14052bc62: mov rsi, qword ptr [rdx + 0x100]
    rsi = v2055;

    // 0x14052bc6d: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2049;

    // 0x14052bc90: mov rdi, r10
    rdi = v2896;

    // 0x14052bcaa: add rax, r8
    rax = v3141;

    // 0x14052bcc8: mov rdi, r10
    rdi = v2896;

    // 0x14052bce6: add rax, r8
    rax = v3222;

    // 0x14052bd33: mov r15, rdx
    r15 = v3273;

    // 0x14052bd45: sub rdi, r8
    rdi = v3317;

    // 0x14052bd4b: add rax, r8
    rax = v3344;

    // 0x14052bd52: add rax, rdi
    rax = v3352;

    // 0x14052bda3: mov r10, rsi
    r10 = v3374;

    // 0x14052bda6: xor r10, r8
    r10 = v3474;

    // 0x14052bdad: mov rcx, r10
    rcx = v3485;

    // 0x14052bdb4: mov rdx, r10
    rdx = v3485;

    // 0x14052bdd2: mov r8, rsi
    r8 = v3374;

    // 0x14052bdd5: xor r8, rdi
    r8 = v3532;

    // 0x14052bddc: mov rcx, r8
    rcx = v3543;

    // 0x14052bde3: mov r10, r8
    r10 = v3543;

    // 0x14052be0e: mov rax, rsi
    rax = v3374;

    // 0x14052be15: xor rax, r10
    rax = v3599;

    // 0x14052be1c: mov rcx, rax
    rcx = v3621;

    // 0x14052be23: mov r8, rax
    r8 = v3621;

    // 0x14052be41: xor rsi, r9
    rsi = v3668;

    // 0x14052be48: mov rcx, rsi
    rcx = v3677;

    // 0x14052be4f: mov r10, rsi
    r10 = v3677;

    // 0x14052bea0: mov r8, rax
    r8 = v3797;

    // 0x14052bea3: sub r11, r15
    r11 = v2929;

    // 0x14052beab: add r15, rbx
    r15 = v2953;

    // 0x14052beae: mov rax, qword ptr [rbp - 0x20]
    rax = v3052;

    // 0x14052bec0: mov r11, qword ptr [rbp - 0x50]
    r11 = v2794;

    // 0x14052bece: mov r15, qword ptr [rbp - 0x80]
    r15 = v3013;

    // 0x14052bed5: mov rcx, rax
    rcx = v3853;

    // 0x14052bf09: add rdi, rsi
    rdi = v3900;

    // 0x14052bf0c: mov r13, qword ptr [rbp - 0x38]
    r13 = v2854;

    // 0x14052bf10: imul rdi, r13
    rdi = v3912;

    // 0x14052bf1b: mov rdx, r10
    rdx = v3926;

    // 0x14052bf3a: mov r12, qword ptr [rbp - 0x18]
    r12 = v2822;

    // 0x14052bf42: add rcx, rsi
    rcx = v3972;

    // 0x14052bf98: mov rbx, r8
    rbx = v3803;

    // 0x14052bf9f: add rsi, rdx
    rsi = v4055;

    // 0x14052bfaf: mov r14, qword ptr [rbp - 0x28]
    r14 = v2792;

    // 0x14052bfb3: mov rdx, r14
    rdx = v4097;

    // 0x14052bfbc: imul rsi, r13
    rsi = v4080;

    // 0x14052bfdd: add rax, rcx
    rax = v4155;

    // 0x14052c029: mov r9, rsi
    r9 = v4192;

    // 0x14052c03d: add rcx, rdi
    rcx = v4255;

    // 0x14052c04a: mov rax, r11
    rax = v3840;

    // 0x14052c050: mov r8, qword ptr [rbp - 0x30]
    r8 = v3273;

    // 0x14052c085: add r11, r10
    r11 = v4321;

    // 0x14052c088: imul r11, r13
    r11 = v4333;

    // 0x14052c0b6: add r8, r10
    r8 = v4388;

    // 0x14052c0dd: add rsi, rcx
    rsi = v4418;

    // 0x14052c0f4: add rsi, rcx
    rsi = v4476;

    // 0x14052c101: imul r11, qword ptr [rbp - 0xa0]
    r11 = t1;

    // 0x14052c10f: lea r13d, [r10 + r11]
    r13 = t2;

    // 0x14052c113: mov eax, r13d
    rax = t2;

    // 0x14052c116: sub r13d, edi
    r13 = t2;

    // 0x14052c119: sub r13d, edi
    r13 = t2;

    // 0x14052c125: mov r8d, r11d
    r8 = t3;

    // 0x14052c128: and r8d, edx
    r8 = t4;

    // 0x14052c12b: and eax, edx
    rax = t5;

    // 0x14052c12d: and r13d, edx
    r13 = t6;

    // 0x14052c136: mov r9d, r11d
    r9 = t7;

    // 0x14052c140: shr r9d, 0xe
    r9 = t8;

    // 0x14052c144: lea ebx, [rcx + r9]
    rbx = t8;

    // 0x14052c148: and r9d, edx
    r9 = t9;

    // 0x14052c168: add ebx, r14d
    rbx = t8;

    // 0x14052c16b: mov eax, ebx
    rax = t8;

    // 0x14052c16d: and eax, edx
    rax = t10;

    // 0x14052c16f: sub ebx, r12d
    rbx = t8;

    // 0x14052c172: sub ebx, r15d
    rbx = t8;

    // 0x14052c175: and edx, ebx
    rdx = t11;

    // 0x14052c177: shl ebx, 0xe
    rbx = t12;

    // 0x14052c17a: or ebx, r13d
    rbx = t13;

    // 0x14052c181: mov r8d, r11d
    r8 = t14;

    // 0x14052c184: shr r8d, 0x1c
    r8 = t15;

    // 0x14052c18f: seta r9b
    r9 = t16;

    // 0x14052c1a8: seta al
    rax = t17;

    // 0x14052c1c4: add r8b, r10b
    r8 = t18;

    // 0x14052c1c7: add r8b, r14b
    r8 = t18;

    // 0x14052c1ca: sub r8b, r15b
    r8 = t18;

    // 0x14052c1cd: movzx eax, r8b
    rax = t19;

    // 0x14052c1d1: shl eax, 0x1c
    rax = t20;

    // 0x14052c1d4: and ebx, 0xfffffff
    rbx = t21;

    // 0x14052c1da: or ebx, eax
    rbx = t22;

    // 0x14052c1f1: mov r13, qword ptr [rbp - 0x50]
    r13 = v2794;

    // 0x14052c1f8: mov r12, qword ptr [rbp - 0x28]
    r12 = v2792;

    // 0x14052c1fc: mov r14, r12
    r14 = v4898;

    // 0x14052c235: mov rdi, rcx
    rdi = v4932;

    // 0x14052c238: mov r10, rcx
    r10 = v4932;

    // 0x14052c23b: xor rdi, rsi
    rdi = v4936;

    // 0x14052c242: mov rcx, rdi
    rcx = v4949;

    // 0x14052c249: mov rdx, rdi
    rdx = v4949;

    // 0x14052c25d: mov r9, r10
    r9 = v4940;

    // 0x14052c260: xor r9, r8
    r9 = v4978;

    // 0x14052c267: mov rcx, r9
    rcx = v4989;

    // 0x14052c26e: mov r11, r9
    r11 = v4989;

    // 0x14052c2a4: mov rdi, r10
    rdi = v4940;

    // 0x14052c2a7: xor rdi, rdx
    rdi = v5056;

    // 0x14052c2ae: mov rcx, rdi
    rcx = v5078;

    // 0x14052c2b5: mov r8, rdi
    r8 = v5078;

    // 0x14052c2f2: mov rdi, r10
    rdi = v4940;

    // 0x14052c2f5: xor rdi, rsi
    rdi = v5169;

    // 0x14052c2fc: mov rcx, rdi
    rcx = v5180;

    // 0x14052c303: mov r8, rdi
    r8 = v5180;

    // 0x14052c332: mov r9, rcx
    r9 = v5241;

    // 0x14052c339: add rax, rbx
    rax = v5145;

    // 0x14052c346: mov r11, r13
    r11 = v4889;

    // 0x14052c356: mov r8, qword ptr [rbp - 0x80]
    r8 = v3013;

    // 0x14052c371: mov r10, qword ptr [rbp - 0x30]
    r10 = v3273;

    // 0x14052c375: mov rcx, r10
    rcx = v5324;

    // 0x14052c3aa: add rcx, rdi
    rcx = v5365;

    // 0x14052c3ce: mov rdx, r10
    rdx = v5324;

    // 0x14052c3d4: add rdx, rdi
    rdx = v5418;

    // 0x14052c3d7: mov r14, qword ptr [rbp - 0x38]
    r14 = v2854;

    // 0x14052c3db: imul rcx, r14
    rcx = v5377;

    // 0x14052c3e2: mov rdi, rdx
    rdi = v5440;

    // 0x14052c3f8: mov r13, qword ptr [rbp - 0x18]
    r13 = v2822;

    // 0x14052c400: add rsi, rdx
    rsi = v5468;

    // 0x14052c41d: mov rbx, r11
    rbx = v5275;

    // 0x14052c430: imul rdi, r14
    rdi = v5520;

    // 0x14052c434: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3000;

    // 0x14052c438: sub rdx, r8
    rdx = t23;

    // 0x14052c43b: sub rdx, rcx
    rdx = t24;

    // 0x14052c43e: sub rdx, rdi
    rdx = t25;

    // 0x14052c441: mov r9, rdx
    r9 = v5550;

    // 0x14052c44e: add rdx, r9
    rdx = t26;

    // 0x14052c468: add rdi, rdx
    rdi = v5588;

    // 0x14052c479: mov r10, qword ptr [rbp - 0x98]
    r10 = v4177;

    // 0x14052c480: mov r8, r10
    r8 = v5621;

    // 0x14052c483: xor r8, rdi
    r8 = v5619;

    // 0x14052c48a: mov rcx, r8
    rcx = v5632;

    // 0x14052c491: mov rdx, r8
    rdx = v5632;

    // 0x14052c4a8: mov r9, r10
    r9 = v5621;

    // 0x14052c4ab: mov r11, r10
    r11 = v5621;

    // 0x14052c4ae: xor r9, r8
    r9 = v5668;

    // 0x14052c4b5: mov rcx, r9
    rcx = v5681;

    // 0x14052c4bc: mov r10, r9
    r10 = v5681;

    // 0x14052c4d1: mov r15, r10
    r15 = v5721;

    // 0x14052c4de: mov r8, r11
    r8 = v5672;

    // 0x14052c4e1: xor r8, rdi
    r8 = v5727;

    // 0x14052c4e8: mov rcx, r8
    rcx = v5738;

    // 0x14052c4ef: mov r9, r8
    r9 = v5738;

    // 0x14052c51a: mov r9, r11
    r9 = v5672;

    // 0x14052c51d: mov r12, r11
    r12 = v5672;

    // 0x14052c520: xor r9, rdi
    r9 = v5794;

    // 0x14052c527: mov rcx, r9
    rcx = v5807;

    // 0x14052c52e: mov r10, r9
    r10 = v5807;

    // 0x14052c581: mov r9, r12
    r9 = v5798;

    // 0x14052c584: xor r9, r8
    r9 = v5922;

    // 0x14052c58b: mov rcx, r9
    rcx = v5933;

    // 0x14052c592: mov r10, r9
    r10 = v5933;

    // 0x14052c5c5: mov rdi, rbx
    rdi = v5508;

    // 0x14052c5db: sub rdx, r11
    rdx = v6038;

    // 0x14052c5de: imul rdx, rcx
    rdx = v6040;

    // 0x14052c5e2: add rdx, r11
    rdx = v6048;

    // 0x14052c5e5: mov rbx, rdx
    rbx = v6052;

    // 0x14052c5f2: mov r13, qword ptr [rbp - 0x70]
    r13 = v3374;

    // 0x14052c5f6: mov rdx, r13
    rdx = v6064;

    // 0x14052c5f9: xor rdx, r8
    rdx = v6062;

    // 0x14052c600: mov rcx, rdx
    rcx = v6075;

    // 0x14052c607: mov r11, rdx
    r11 = v6075;

    // 0x14052c61e: mov r10, r13
    r10 = v6064;

    // 0x14052c621: xor r10, r9
    r10 = v6111;

    // 0x14052c628: mov rcx, r10
    rcx = v6122;

    // 0x14052c62f: mov rdx, r10
    rdx = v6122;

    // 0x14052c651: mov r9, r13
    r9 = v6064;

    // 0x14052c654: xor r9, r8
    r9 = v6173;

    // 0x14052c65b: mov rcx, r9
    rcx = v6184;

    // 0x14052c662: mov r10, r9
    r10 = v6184;

    // 0x14052c6a4: mov r9, qword ptr [rbp - 0x10]
    r9 = v3803;

    // 0x14052c6b7: mov r11, r10
    r11 = v6294;

    // 0x14052c6cb: mov r9, r13
    r9 = v6064;

    // 0x14052c6ce: xor r9, r8
    r9 = v6309;

    // 0x14052c6d5: mov rcx, r9
    rcx = v6320;

    // 0x14052c6dc: mov r10, r9
    r10 = v6320;

    // 0x14052c6ed: mov rax, qword ptr [rbp - 0x60]
    rax = v5296;

    // 0x14052c6f1: mov r12, qword ptr [rbp - 0x58]
    r12 = v5863;

    // 0x14052c718: mov r10, rcx
    r10 = v6408;

    // 0x14052c725: mov r9, r13
    r9 = v6064;

    // 0x14052c728: xor r9, r8
    r9 = v6412;

    // 0x14052c72f: mov rcx, r9
    rcx = v6423;

    // 0x14052c736: mov rax, r9
    rax = v6423;

    // 0x14052c747: mov r14, r10
    r14 = v6454;

    // 0x14052c757: mov r15, rbx
    r15 = v6060;

    // 0x14052c761: sub rax, r11
    rax = v6481;

    // 0x14052c76e: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4418;

    // 0x14052c775: mov r9, r12
    r9 = v6512;

    // 0x14052c778: xor r9, r8
    r9 = v6510;

    // 0x14052c77f: mov rcx, r9
    rcx = v6523;

    // 0x14052c786: mov rdx, r9
    rdx = v6523;

    // 0x14052c7ae: mov r9, r12
    r9 = v6512;

    // 0x14052c7b1: xor r9, r8
    r9 = v6573;

    // 0x14052c7b8: mov rcx, r9
    rcx = v6584;

    // 0x14052c7bf: mov rax, r9
    rax = v6584;

    // 0x14052c7ea: mov r9, r12
    r9 = v6512;

    // 0x14052c7ed: xor r9, rdx
    r9 = v6640;

    // 0x14052c7f4: mov rcx, r9
    rcx = v6651;

    // 0x14052c7fb: mov r10, r9
    r10 = v6651;

    // 0x14052c81c: mov rdx, rbx
    rdx = v6554;

    // 0x14052c827: mov rbx, r14
    rbx = v6461;

    // 0x14052c82e: mov r10, qword ptr [rbp - 0x18]
    r10 = v2822;

    // 0x14052c83c: add rdi, r15
    rdi = v6489;

    // 0x14052c843: mov rdx, r15
    rdx = v6489;

    // 0x14052c86c: mov r15, r12
    r15 = v6512;

    // 0x14052c86f: xor r15, r9
    r15 = v6796;

    // 0x14052c876: mov rcx, r15
    rcx = v6807;

    // 0x14052c87d: mov r13, r15
    r13 = v6807;

    // 0x14052c891: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5600;

    // 0x14052c8a3: mov rsi, r10
    rsi = v6737;

    // 0x14052c8c5: mov rcx, rdi
    rcx = v6894;

    // 0x14052c8c8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5241;

    // 0x14052c8d2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6281;

    // 0x14052c8d6: or rsi, rbx
    rsi = v6724;

    // 0x14052c8dd: mov rbx, rcx
    rbx = v6901;

    // 0x14052c8e4: or rcx, r14
    rcx = v6781;

    // 0x14052c8e7: mov r9, rsi
    r9 = v6925;

    // 0x14052c8ea: or r9, rdi
    r9 = v6905;

    // 0x14052c8ed: or r9, rcx
    r9 = v6956;

    // 0x14052c8fc: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2987;

    // 0x14052c903: sub rcx, r12
    rcx = v6999;

    // 0x14052c90a: mov r15, qword ptr [rbp - 0x40]
    r15 = v5994;

    // 0x14052c911: or r8, r9
    r8 = v6972;

    // 0x14052c91c: add rcx, r12
    rcx = v6512;

    // 0x14052c926: mov rsi, r12
    rsi = v6512;

    // 0x14052c933: xor rsi, r8
    rsi = v7063;

    // 0x14052c93a: mov rcx, rsi
    rcx = v7072;

    // 0x14052c941: mov r12, rsi
    r12 = v7072;

    // 0x14052c955: mov rax, r12
    rax = v7112;

    // 0x14052c958: mov r8, rdx
    r8 = v6769;

    // 0x14052c95e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6298;

    // 0x14052c965: sub rax, rdx
    rax = v7123;

    // 0x14052c968: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6709;

    // 0x14052c96c: sub rax, rsi
    rax = v7133;

    // 0x14052c96f: sub rax, r11
    rax = v7143;

    // 0x14052c97c: mov r9, qword ptr [rbp - 0x48]
    r9 = v4940;

    // 0x14052c980: xor r9, rdi
    r9 = v7159;

    // 0x14052c987: mov rcx, r9
    rcx = v7170;

    // 0x14052c98e: mov r10, r9
    r10 = v7170;

    // 0x14052c9b3: mov rax, r10
    rax = v7220;

    // 0x14052c9b9: sub rax, rdx
    rax = v7229;

    // 0x14052c9bc: sub rax, rsi
    rax = v7237;

    // 0x14052c9c7: sub rax, r11
    rax = v7245;

    // 0x14052c9ca: sub rax, rcx
    rax = v7268;

    // 0x14052c9da: mov rax, qword ptr [rbp - 0x10]
    rax = v6750;

    // 0x14052c9e5: add rax, r11
    rax = v7296;

    // 0x14052c9e8: add rax, rcx
    rax = v7304;

    // 0x14052c9eb: mov r8, qword ptr [rbp - 0x50]
    r8 = v2794;

    // 0x14052c9f8: mov r13, qword ptr [rbp - 0xf0]
    r13 = v3996;

    // 0x14052c9ff: mov rdx, r13
    rdx = v7339;

    // 0x14052ca05: mov r9, qword ptr [rbp - 0x20]
    r9 = v6905;

    // 0x14052ca0d: add rax, rsi
    rax = v7312;

    // 0x14052ca14: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2974;

    // 0x14052ca1b: sub rsi, rdx
    rsi = v7375;

    // 0x14052ca27: mov rdi, r13
    rdi = v7339;

    // 0x14052ca2d: mov rax, r15
    rax = v7011;

    // 0x14052ca34: add rdx, rax
    rdx = v7413;

    // 0x14052ca37: sub rdi, rdx
    rdi = v7404;

    // 0x14052ca3f: add rax, rdi
    rax = v7433;

    // 0x14052ca42: sub rsi, rax
    rsi = v7377;

    // 0x14052ca50: mov r15, r8
    r15 = v7320;

    // 0x14052ca5f: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4494;

    // 0x14052ca66: imul ecx, r11d
    rcx = t27;

    // 0x14052ca6a: add eax, ecx
    rax = t28;

    // 0x14052ca6c: add eax, 0xca9b5e25
    rax = t29;

    // 0x14052ca71: rol eax, 4
    rax = t30;

    // 0x14052ca7e: imul rcx, rax
    rcx = t31;

    // 0x14052ca82: mov rax, rsi
    rax = v7445;

    // 0x14052ca8a: sub rcx, rdx
    rcx = v7513;

    // 0x14052ca8d: sub rcx, rdi
    rcx = v7523;

    // 0x14052ca90: sub rcx, rax
    rcx = v7531;

    // 0x14052ca97: sub r11, rdx
    r11 = v7481;

    // 0x14052ca9a: sub r11, rdi
    r11 = v7551;

    // 0x14052ca9d: sub r11, rax
    r11 = v7559;

    // 0x14052caa0: mov r8, rax
    r8 = v7519;

    // 0x14052caa3: sub r11, rcx
    r11 = v7567;

    // 0x14052cab7: sub rax, rdx
    rax = v7591;

    // 0x14052caba: sub rax, rdi
    rax = v7598;

    // 0x14052cabd: sub rax, r8
    rax = v7606;

    // 0x14052cac0: sub rax, rcx
    rax = v7614;

    // 0x14052cac3: sub rax, r11
    rax = v7622;

    // 0x14052cad3: add rdi, rdx
    rdi = v7417;

    // 0x14052cad6: add rdi, r8
    rdi = v7575;

    // 0x14052cad9: add rdi, rcx
    rdi = v7547;

    // 0x14052cadc: add rdi, r11
    rdi = v7585;

    // 0x14052cae3: add rdi, rsi
    rdi = v7680;

    // 0x14052caf0: mov rcx, r13
    rcx = v7339;

    // 0x14052cb3d: or r11, rax
    r11 = v7808;

    // 0x14052cb69: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7356;

    // 0x14052cb79: mov r15, qword ptr [rbp - 0xf8]
    r15 = v2673;

    // 0x14052cb87: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7042;

    // 0x14052cbbf: or rdi, r8
    rdi = v8012;

    // 0x14052cbc2: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3026;

    // 0x14052cbc9: sub rdx, rdi
    rdx = v8026;

    // 0x14052cbcc: mov r9, rdx
    r9 = v8028;

    // 0x14052cbcf: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5994;

    // 0x14052cbd7: mov rsi, r13
    rsi = v7339;

    // 0x14052cbf7: and r11, r14
    r11 = v8066;

    // 0x14052cc13: or rax, r13
    rax = v8100;

    // 0x14052cc16: sub rax, rdi
    rax = v8138;

    // 0x14052cc1d: sub rax, r9
    rax = v8145;

    // 0x14052cc20: sub rdx, r9
    rdx = v8028;

    // 0x14052cc23: mov r11, qword ptr [rbp - 0x28]
    r11 = v6020;

    // 0x14052cc2b: add rsi, rax
    rsi = v8173;

    // 0x14052cc2e: sub rdx, rax
    rdx = v8163;

    // 0x14052cc36: add rdx, rsi
    rdx = v8177;

    // 0x14052cc4a: mov rax, qword ptr [rbp - 0x50]
    rax = v2794;

    // 0x14052cc68: mov r9, qword ptr [rbp - 0x90]
    r9 = v3039;

    // 0x14052cc87: mov rdx, rcx
    rdx = v8038;

    // 0x14052cc8a: add r8, rsi
    r8 = v8220;

    // 0x14052cc9d: imul rsi, r11
    rsi = v8286;

    // 0x14052cca4: mov r8, r9
    r8 = v8238;

    // 0x14052ccb3: sub r8, rdi
    r8 = v8308;

    // 0x14052ccb6: mov r9, r8
    r9 = v8322;

    // 0x14052ccc6: add rdi, rsi
    rdi = v8298;

    // 0x14052ccc9: mov r14, qword ptr [rbp - 0x58]
    r14 = v6781;

    // 0x14052ccd1: add rdi, r8
    rdi = v8342;

    // 0x14052ccd4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4940;

    // 0x14052ccde: mov r8, qword ptr [rbp - 0x60]
    r8 = v6943;

    // 0x14052cce6: add rcx, rdi
    rcx = v8356;

    // 0x14052cd03: mov r13, qword ptr [rbp - 0x20]
    r13 = v6905;

    // 0x14052cd0b: add rsi, rax
    rsi = v8408;

    // 0x14052cd15: mov rax, qword ptr [rbp - 0x108]
    rax = v3065;

    // 0x14052cd1c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4177;

    // 0x14052cd23: sub rax, rcx
    rax = v8441;

    // 0x14052cd2b: add rax, rcx
    rax = v8443;

    // 0x14052cd3f: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5878;

    // 0x14052cd49: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6281;

    // 0x14052cd51: add rax, rcx
    rax = v8478;

    // 0x14052cd68: sub r12, rsi
    r12 = v8516;

    // 0x14052cd7c: mov r12, r8
    r12 = v8382;

    // 0x14052cd82: sub r10, rsi
    r10 = v8548;

    // 0x14052cd85: sub r10, rdi
    r10 = v8556;

    // 0x14052cd9c: add rax, rsi
    rax = v8582;

    // 0x14052cd9f: add rax, rdi
    rax = v8590;

    // 0x14052cdb3: add rsi, r8
    rsi = v8608;

    // 0x14052cde3: add rdi, r8
    rdi = v8651;

    // 0x14052cde6: imul rdi, r11
    rdi = v8653;

    // 0x14052cdff: sub r8, r9
    r8 = v8665;

    // 0x14052ce14: sub r8, r10
    r8 = v8681;

    // 0x14052ce28: sub r8, rcx
    r8 = v8703;

    // 0x14052ce32: sub r8, rsi
    r8 = v8725;

    // 0x14052ce46: add rax, qword ptr [rbp - 0x80]
    rax = v3013;

    // 0x14052ce4d: add rax, r9
    rax = v8775;

    // 0x14052ce50: add rax, r10
    rax = v8783;

    // 0x14052ce53: add rax, rcx
    rax = v8791;

    // 0x14052ce56: add rax, rsi
    rax = v8799;

    // 0x14052ce59: add rax, r11
    rax = v8807;

    // 0x14052ce6d: mov r12, r15
    r12 = v7910;

    // 0x14052ce77: pop rbp
    rbp = v2057;

    // 0x1403922cd: mov rsp, r12
    rsp = v8841;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7684;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7934;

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
    r9 = v8197;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8422;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v8457;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8875;

    // 0x14014ff7b: mov rax, rcx
    rax = v8869;

    // 0x14014ff88: mov r10, rsi
    r10 = v9003;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x0;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9011;

    // 0x14014ff96: mov rcx, r10
    rcx = v9011;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8925;

    // 0x14014ffa3: xor rbx, r10
    rbx = v9033;

    // 0x14014ffaa: xor rbx, rsi
    rbx = v9049;

    // 0x14014ffb1: or rax, r9
    rax = v8899;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffe8: xor rcx, rsi
    rcx = v9098;

    // 0x14014ffeb: xor rcx, rdx
    rcx = v9100;

    // 0x140150003: sub r9, rdx
    r9 = v9120;

    // 0x140150006: mov rdx, rax
    rdx = v9067;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t32;
    *(uint8_t*)0x7fff001fee4e = t33;
    *(uint8_t*)0x7fff001fee4d = t34;
    *(uint8_t*)0x7fff001fee4c = t35;
    *(uint8_t*)0x7fff001fee4b = t36;
    *(uint8_t*)0x7fff001fee4a = t37;
    *(uint8_t*)0x7fff001fee49 = t38;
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
    *(uint8_t*)0x7fff001fee77 = t39;
    *(uint8_t*)0x7fff001fee76 = t40;
    *(uint8_t*)0x7fff001fee75 = t41;
    *(uint8_t*)0x7fff001fee74 = t42;
    *(uint8_t*)0x7fff001fee73 = t43;
    *(uint8_t*)0x7fff001fee72 = t44;
    *(uint8_t*)0x7fff001fee71 = t45;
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
    *(uint8_t*)0x7fff001fee97 = t46;
    *(uint8_t*)0x7fff001fee96 = t47;
    *(uint8_t*)0x7fff001fee95 = t48;
    *(uint8_t*)0x7fff001fee94 = t49;
    *(uint8_t*)0x7fff001fee93 = t50;
    *(uint8_t*)0x7fff001fee92 = t51;
    *(uint8_t*)0x7fff001fee91 = t52;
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
    *(uint8_t*)0x7fff001feecf = t53;
    *(uint8_t*)0x7fff001feece = t54;
    *(uint8_t*)0x7fff001feecd = t55;
    *(uint8_t*)0x7fff001feecc = t56;
    *(uint8_t*)0x7fff001feecb = t57;
    *(uint8_t*)0x7fff001feeca = t58;
    *(uint8_t*)0x7fff001feec9 = t59;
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
    *(uint8_t*)0x7fff001fee27 = t60;
    *(uint8_t*)0x7fff001fee26 = t61;
    *(uint8_t*)0x7fff001fee25 = t62;
    *(uint8_t*)0x7fff001fee24 = t63;
    *(uint8_t*)0x7fff001fee23 = t64;
    *(uint8_t*)0x7fff001fee22 = t65;
    *(uint8_t*)0x7fff001fee21 = t66;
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
    *(uint8_t*)0x7fff001fef2f = t67;
    *(uint8_t*)0x7fff001fef2e = t68;
    *(uint8_t*)0x7fff001fef2d = t69;
    *(uint8_t*)0x7fff001fef2c = t70;
    *(uint8_t*)0x7fff001fef2b = t71;
    *(uint8_t*)0x7fff001fef2a = t72;
    *(uint8_t*)0x7fff001fef29 = t73;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t74;
    *(uint8_t*)0x7fff001fef3e = t75;
    *(uint8_t*)0x7fff001fef3d = t76;
    *(uint8_t*)0x7fff001fef3c = t77;
    *(uint8_t*)0x7fff001fef3b = t78;
    *(uint8_t*)0x7fff001fef3a = t79;
    *(uint8_t*)0x7fff001fef39 = t80;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t81;
    *(uint8_t*)0x7fff001fef46 = t82;
    *(uint8_t*)0x7fff001fef45 = t83;
    *(uint8_t*)0x7fff001fef44 = t84;
    *(uint8_t*)0x7fff001fef43 = t85;
    *(uint8_t*)0x7fff001fef42 = t86;
    *(uint8_t*)0x7fff001fef41 = t87;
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
    *(uint8_t*)0x7fff001fef67 = t88;
    *(uint8_t*)0x7fff001fef66 = t89;
    *(uint8_t*)0x7fff001fef65 = t90;
    *(uint8_t*)0x7fff001fef64 = t91;
    *(uint8_t*)0x7fff001fef63 = t92;
    *(uint8_t*)0x7fff001fef62 = t93;
    *(uint8_t*)0x7fff001fef61 = t94;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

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
    *(uint8_t*)0x7fff001fef97 = t95;
    *(uint8_t*)0x7fff001fef96 = t96;
    *(uint8_t*)0x7fff001fef95 = t97;
    *(uint8_t*)0x7fff001fef94 = t98;
    *(uint8_t*)0x7fff001fef93 = t99;
    *(uint8_t*)0x7fff001fef92 = t100;
    *(uint8_t*)0x7fff001fef91 = t101;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t102;
    *(uint8_t*)0x7fff001fef9e = t103;
    *(uint8_t*)0x7fff001fef9d = t104;
    *(uint8_t*)0x7fff001fef9c = t105;
    *(uint8_t*)0x7fff001fef9b = t106;
    *(uint8_t*)0x7fff001fef9a = t107;
    *(uint8_t*)0x7fff001fef99 = t108;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t109;
    *(uint8_t*)0x7fff001fefb6 = t110;
    *(uint8_t*)0x7fff001fefb5 = t111;
    *(uint8_t*)0x7fff001fefb4 = t112;
    *(uint8_t*)0x7fff001fefb3 = t113;
    *(uint8_t*)0x7fff001fefb2 = t114;
    *(uint8_t*)0x7fff001fefb1 = t115;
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
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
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

    // 0x1403ea820: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401307e2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401307f3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14052bb59: push rbp
    *(uint8_t*)0x7fff001fee37 = t88;
    *(uint8_t*)0x7fff001fee36 = t89;
    *(uint8_t*)0x7fff001fee35 = t90;
    *(uint8_t*)0x7fff001fee34 = t91;
    *(uint8_t*)0x7fff001fee33 = t92;
    *(uint8_t*)0x7fff001fee32 = t93;
    *(uint8_t*)0x7fff001fee31 = t94;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14052bb8d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xaf526352c0db6848;

    // 0x14052bb97: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2822;

    // 0x14052bba7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x181bc2bb766f448;

    // 0x14052bbae: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2854;

    // 0x14052bbc5: cmp r15, rax
    *(bytes<0>*)<sym> = 0x181bc2bb766f447;

    // 0x14052bbe8: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x14052bc16: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x99;
    *(uint8_t*)0x7fff001fed8e = 0x83;
    *(uint8_t*)0x7fff001fed8d = 0x59;
    *(uint8_t*)0x7fff001fed8c = 0xcf;
    *(uint8_t*)0x7fff001fed8b = 0x8f;
    *(uint8_t*)0x7fff001fed8a = 0xe4;
    *(uint8_t*)0x7fff001fed89 = 0x1c;
    *(uint64_t*)0x7fff001fed88 = v2961;

    // 0x14052bc21: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t116;
    *(uint8_t*)0x7fff001fed96 = t117;
    *(uint8_t*)0x7fff001fed95 = t118;
    *(uint8_t*)0x7fff001fed94 = t119;
    *(uint8_t*)0x7fff001fed93 = t120;
    *(uint8_t*)0x7fff001fed92 = t121;
    *(uint8_t*)0x7fff001fed91 = t122;
    *(uint64_t*)0x7fff001fed90 = v2974;

    // 0x14052bc2c: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t123;
    *(uint8_t*)0x7fff001fedae = t124;
    *(uint8_t*)0x7fff001fedad = t125;
    *(uint8_t*)0x7fff001fedac = t126;
    *(uint8_t*)0x7fff001fedab = t127;
    *(uint8_t*)0x7fff001fedaa = t128;
    *(uint8_t*)0x7fff001feda9 = t129;
    *(uint64_t*)0x7fff001feda8 = v2987;

    // 0x14052bc37: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t130;
    *(uint8_t*)0x7fff001fedf6 = t131;
    *(uint8_t*)0x7fff001fedf5 = t132;
    *(uint8_t*)0x7fff001fedf4 = t133;
    *(uint8_t*)0x7fff001fedf3 = t134;
    *(uint8_t*)0x7fff001fedf2 = t135;
    *(uint8_t*)0x7fff001fedf1 = t136;
    *(uint64_t*)0x7fff001fedf0 = v3000;

    // 0x14052bc42: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3013;

    // 0x14052bc4d: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t137;
    *(uint8_t*)0x7fff001fed36 = t138;
    *(uint8_t*)0x7fff001fed35 = t139;
    *(uint8_t*)0x7fff001fed34 = t140;
    *(uint8_t*)0x7fff001fed33 = t141;
    *(uint8_t*)0x7fff001fed32 = t142;
    *(uint8_t*)0x7fff001fed31 = t143;
    *(uint64_t*)0x7fff001fed30 = v3026;

    // 0x14052bc5b: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3039;

    // 0x14052bc69: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t144;
    *(uint8_t*)0x7fff001fee16 = t145;
    *(uint8_t*)0x7fff001fee15 = t146;
    *(uint8_t*)0x7fff001fee14 = t147;
    *(uint8_t*)0x7fff001fee13 = t148;
    *(uint8_t*)0x7fff001fee12 = t149;
    *(uint8_t*)0x7fff001fee11 = t150;
    *(uint64_t*)0x7fff001fee10 = v3052;

    // 0x14052bc74: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t151;
    *(uint8_t*)0x7fff001fed2e = t152;
    *(uint8_t*)0x7fff001fed2d = t153;
    *(uint8_t*)0x7fff001fed2c = t154;
    *(uint8_t*)0x7fff001fed2b = t155;
    *(uint8_t*)0x7fff001fed2a = t156;
    *(uint8_t*)0x7fff001fed29 = t157;
    *(uint64_t*)0x7fff001fed28 = v3065;

    // 0x14052bc7b: movups xmmword ptr [rax + rbx], xmm0
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint8_t*)0x7fff001ff108 = 0x0;
    *(uint128_t*)0x7fff001ff100 = 0x0;

    // 0x14052bc89: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x5e;
    *(uint8_t*)0x7fff001fede6 = 0x56;
    *(uint8_t*)0x7fff001fede5 = 0x1c;
    *(uint8_t*)0x7fff001fede4 = 0x14;
    *(uint8_t*)0x7fff001fede3 = 0x4c;
    *(uint8_t*)0x7fff001fede2 = 0x54;
    *(uint8_t*)0x7fff001fede1 = 0x23;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x14052bcb7: movups xmmword ptr [rdi + rax], xmm0
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint8_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint128_t*)0x7fff001ff110 = 0x0;

    // 0x14052bcdf: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2892;

    // 0x14052bd02: mov word ptr [r8 + rax], di
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint16_t*)0x7fff001ff120 = 0x0;

    // 0x14052bd1e: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x14052bd36: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3273;

    // 0x14052bd7b: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14052be11: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3374;

    // 0x14052beb2: mov qword ptr [r11 + r15], rax
    *(uint8_t*)0x7fff001ff107 = t158;
    *(uint8_t*)0x7fff001ff106 = t159;
    *(uint8_t*)0x7fff001ff105 = t160;
    *(uint8_t*)0x7fff001ff104 = t161;
    *(uint8_t*)0x7fff001ff103 = t162;
    *(uint8_t*)0x7fff001ff102 = t163;
    *(uint8_t*)0x7fff001ff101 = t164;
    *(uint64_t*)0x7fff001ff100 = v3825;

    // 0x14052bf53: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3996;

    // 0x14052bf9b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3803;

    // 0x14052bfee: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4177;

    // 0x14052c030: cmp rcx, rdx
    *(bytes<0>*)<sym> = v4209;

    // 0x14052c0d6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4418;

    // 0x14052c0e7: cmp rsi, rdx
    *(bytes<0>*)<sym> = v4439;

    // 0x14052c10f: lea r13d, [r10 + r11]
    *(bytes<0>*)<sym> = t165;

    // 0x14052c125: mov r8d, r11d
    *(bytes<0>*)<sym> = t165;

    // 0x14052c128: and r8d, edx
    *(bytes<0>*)<sym> = t166;

    // 0x14052c12b: and eax, edx
    *(bytes<0>*)<sym> = t167;

    // 0x14052c12d: and r13d, edx
    *(bytes<0>*)<sym> = t167;

    // 0x14052c136: mov r9d, r11d
    *(bytes<0>*)<sym> = t165;

    // 0x14052c139: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t168;
    *(uint8_t*)0x7fff001fed4e = t169;
    *(uint8_t*)0x7fff001fed4d = t170;
    *(uint8_t*)0x7fff001fed4c = t171;
    *(uint8_t*)0x7fff001fed4b = t172;
    *(uint8_t*)0x7fff001fed4a = t173;
    *(uint8_t*)0x7fff001fed49 = t174;
    *(uint64_t*)0x7fff001fed48 = v4494;

    // 0x14052c140: shr r9d, 0xe
    *(bytes<0>*)<sym> = t175;

    // 0x14052c148: and r9d, edx
    *(bytes<0>*)<sym> = t176;

    // 0x14052c155: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14052c160: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14052c16d: and eax, edx
    *(bytes<0>*)<sym> = t176;

    // 0x14052c175: and edx, ebx
    *(bytes<0>*)<sym> = t177;

    // 0x14052c177: shl ebx, 0xe
    *(bytes<0>*)<sym> = t178;

    // 0x14052c17a: or ebx, r13d
    *(bytes<0>*)<sym> = t179;

    // 0x14052c181: mov r8d, r11d
    *(bytes<0>*)<sym> = t165;

    // 0x14052c184: shr r8d, 0x1c
    *(bytes<0>*)<sym> = t180;

    // 0x14052c18b: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14052c196: test ecx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14052c1a5: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14052c1b1: test r12d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14052c1cd: movzx eax, r8b
    *(bytes<0>*)<sym> = t181;
    *(bytes<0>*)<sym> = t182;

    // 0x14052c1d1: shl eax, 0x1c
    *(bytes<0>*)<sym> = t183;

    // 0x14052c1d4: and ebx, 0xfffffff
    *(bytes<0>*)<sym> = t184;

    // 0x14052c1da: or ebx, eax
    *(bytes<0>*)<sym> = t185;

    // 0x14052c1e3: mov dword ptr [rsi + r15], ebx
    *(uint8_t*)0x7fff001fed73 = t186;
    *(uint8_t*)0x7fff001fed72 = t187;
    *(uint8_t*)0x7fff001fed71 = t188;
    *(uint32_t*)0x7fff001fed70 = v4870;

    // 0x14052c2a0: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4940;

    // 0x14052c2c9: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0xd0;
    *(uint8_t*)0x7fff001fed5d = 0xfc;
    *(uint8_t*)0x7fff001fed5c = 0x94;
    *(uint8_t*)0x7fff001fed5b = 0xdc;
    *(uint8_t*)0x7fff001fed5a = 0x61;
    *(uint8_t*)0x7fff001fed59 = 0x99;
    *(uint64_t*)0x7fff001fed58 = v5036;

    // 0x14052c321: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe628d7954886cb5;

    // 0x14052c335: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5241;

    // 0x14052c360: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v5296;

    // 0x14052c46b: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5600;

    // 0x14052c553: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5863;

    // 0x14052c55a: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x34;
    *(uint8_t*)0x7fff001fed56 = 0x73;
    *(uint8_t*)0x7fff001fed55 = 0xa1;
    *(uint8_t*)0x7fff001fed54 = 0x63;
    *(uint8_t*)0x7fff001fed53 = 0xd0;
    *(uint8_t*)0x7fff001fed52 = 0xd3;
    *(uint8_t*)0x7fff001fed51 = 0x83;
    *(uint64_t*)0x7fff001fed50 = v5878;

    // 0x14052c5b0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf80367e4ab7d5a0e;

    // 0x14052c5bd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5994;

    // 0x14052c5cd: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6020;

    // 0x14052c694: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x70;

    // 0x14052c6af: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6281;

    // 0x14052c6f5: mov qword ptr [r12 + rcx], rax
    *(uint8_t*)0x7fff001fed77 = 0x1c;
    *(uint8_t*)0x7fff001fed76 = 0x1f;
    *(uint8_t*)0x7fff001fed75 = 0x4b;
    *(uint8_t*)0x7fff001fed74 = 0xa1;
    *(uint8_t*)0x7fff001fed73 = 0x69;
    *(uint8_t*)0x7fff001fed72 = 0x63;
    *(uint8_t*)0x7fff001fed71 = 0x43;
    *(uint64_t*)0x7fff001fed70 = v6351;

    // 0x14052c712: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe0e7c425491b0e24;

    // 0x14052c75a: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6298;

    // 0x14052c823: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6709;

    // 0x14052c82a: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6461;

    // 0x14052c83f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6750;

    // 0x14052c895: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6838;

    // 0x14052c8b3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5e87a2082439b5cb;

    // 0x14052c8ce: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6905;

    // 0x14052c8d9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6925;

    // 0x14052c8e0: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6781;

    // 0x14052c8f0: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6972;

    // 0x14052c914: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7020;

    // 0x14052c91f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7042;

    // 0x14052c9c3: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6943;

    // 0x14052ca10: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7356;

    // 0x14052ca66: imul ecx, r11d
    *(bytes<0>*)<sym> = t189;

    // 0x14052ca6a: add eax, ecx
    *(bytes<0>*)<sym> = t190;

    // 0x14052ca6c: add eax, 0xca9b5e25
    *(bytes<0>*)<sym> = t191;

    // 0x14052cb0c: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14052cb16: cmp eax, r11d
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x14052cb42: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14052cb51: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14052cb5d: cmp edx, esi
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x14052cb75: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x5c;
    *(uint8_t*)0x7fff001fee26 = 0x2a;
    *(uint8_t*)0x7fff001fee25 = 0xce;
    *(uint8_t*)0x7fff001fee24 = 0x22;
    *(uint8_t*)0x7fff001fee23 = 0x18;
    *(uint8_t*)0x7fff001fee22 = 0x53;
    *(uint8_t*)0x7fff001fee21 = 0x51;
    *(uint64_t*)0x7fff001fee20 = v7897;

    // 0x14052cb80: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = 0x5c;
    *(uint8_t*)0x7fff001fee46 = 0x2a;
    *(uint8_t*)0x7fff001fee45 = 0xce;
    *(uint8_t*)0x7fff001fee44 = 0x22;
    *(uint8_t*)0x7fff001fee43 = 0x18;
    *(uint8_t*)0x7fff001fee42 = 0x53;
    *(uint8_t*)0x7fff001fee41 = 0x51;
    *(uint64_t*)0x7fff001fee40 = v7897;

    // 0x14052cb83: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7684;

    // 0x14052cb8e: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7934;

    // 0x14052cb9c: test ebx, 0x7e00001
    *(bytes<0>*)<sym> = 0x7e00001;

    // 0x14052cbfc: cmp r11, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x14052cc07: cmp r11, r13
    *(bytes<0>*)<sym> = v8068;

    // 0x14052cc39: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8197;

    // 0x14052cd0e: mov qword ptr [r15 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v8422;

    // 0x14052cd2e: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8457;

    // 0x14052cdb6: mov qword ptr [r15 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8620;

    // 0x1403922d0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x22;
    *(uint64_t*)0x7fff001fee38 = 0x1403922d5;

    // 0x1403922dd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x22;
    *(uint64_t*)0x7fff001feff8 = 0x1403922e1;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t192;
    *(uint8_t*)0x7fff001feff6 = t193;
    *(uint8_t*)0x7fff001feff5 = t194;
    *(uint8_t*)0x7fff001feff4 = t195;
    *(uint8_t*)0x7fff001feff3 = t196;
    *(uint8_t*)0x7fff001feff2 = t197;
    *(uint8_t*)0x7fff001feff1 = t198;
    *(uint64_t*)0x7fff001feff0 = v8881;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t199;
    *(uint8_t*)0x7fff001fefee = t200;
    *(uint8_t*)0x7fff001fefed = t201;
    *(uint8_t*)0x7fff001fefec = t202;
    *(uint8_t*)0x7fff001fefeb = t203;
    *(uint8_t*)0x7fff001fefea = t204;
    *(uint8_t*)0x7fff001fefe9 = t205;
    *(uint64_t*)0x7fff001fefe8 = v8889;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t206;
    *(uint8_t*)0x7fff001fefe6 = t207;
    *(uint8_t*)0x7fff001fefe5 = t208;
    *(uint8_t*)0x7fff001fefe4 = t209;
    *(uint8_t*)0x7fff001fefe3 = t210;
    *(uint8_t*)0x7fff001fefe2 = t211;
    *(uint8_t*)0x7fff001fefe1 = t212;
    *(uint64_t*)0x7fff001fefe0 = v8921;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t213;
    *(uint8_t*)0x7fff001fefde = t214;
    *(uint8_t*)0x7fff001fefdd = t215;
    *(uint8_t*)0x7fff001fefdc = t216;
    *(uint8_t*)0x7fff001fefdb = t217;
    *(uint8_t*)0x7fff001fefda = t218;
    *(uint8_t*)0x7fff001fefd9 = t219;
    *(uint64_t*)0x7fff001fefd8 = v8919;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25b44: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
