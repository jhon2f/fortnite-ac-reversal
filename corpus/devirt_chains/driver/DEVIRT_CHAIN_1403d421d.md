# Devirtualized pseudocode — chain driver_1403d421d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d421d` |
| seed | `0x601eb8f203bb1cb1` |
| insns_emulated | `4000` |
| expected_insns | `797` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x28f9c90ac6c2e750` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 749 |
| raw mem_writes | 7385 |
| stmts after lifting | 8134 |
| constant-only writes before fold | 7559 |
| constant-only writes after fold  | 7559 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 6931 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.24 |

## Final register state (meta.final_regs)

```
   rax = 0x28f9c90ac6c2cec6
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x28f9c90ac6c2e752
```

## CSE common sub-expressions

```
    t1 = (v4403 + v4013)
    t2 = (v4587 ^ v4585)
    t3 = (v4589 * v4585)
    t4 = (v4600 >> 0x3c)
    t5 = (v4609 >> 0x20)
    t6 = (v4611 >> (zext<64>(extract<7:0>(v4602)) & 0x3f))
    t7 = (v4627 ^ v4625)
    t8 = (v4629 * v4625)
    t9 = (v4640 >> 0x3c)
   t10 = (v4649 >> 0x20)
   t11 = (v4651 >> (zext<64>(extract<7:0>(v4642)) & 0x3f))
   t12 = (v4618 ^ v4596)
   t13 = (v4665 * v4585)
   t14 = (v4658 ^ v4636)
   t15 = (v4676 * v4625)
   t16 = (v4683 ^ v4672)
   t17 = (v4694 ^ v4687)
   t18 = (v4705 ^ v4703)
   t19 = (v4707 * v4703)
   t20 = (v4718 >> 0x3c)
   t21 = (v4727 >> 0x20)
   t22 = (v4729 >> (zext<64>(extract<7:0>(v4720)) & 0x3f))
   t23 = (v4736 ^ v4714)
   t24 = (v4743 * v4703)
   t25 = (v4750 ^ v4672)
   t26 = (v4761 ^ v4754)
   t27 = (v4772 ^ v4770)
   t28 = (v4774 * v4770)
   t29 = (v4785 >> 0x3c)
   t30 = (v4794 >> 0x20)
   t31 = (v4796 >> (zext<64>(extract<7:0>(v4787)) & 0x3f))
   t32 = (v4763 | v4696)
   t33 = (v4803 ^ v4781)
   t34 = (v4817 * v4770)
   t35 = (v4824 ^ v4672)
   t36 = (v4835 ^ v4828)
   t37 = (v4837 | v4810)
   t38 = concat(0x0, ((v4943 == 1) ? 0x1 : 0x0))
   t39 = (v4581 ^ v4947)
   t40 = (v4949 * v4947)
   t41 = (v4960 >> 0x3c)
   t42 = (v4969 >> 0x20)
   t43 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
   t44 = (v4978 ^ v4956)
   t45 = (v4985 * v4947)
   t46 = (v4992 ^ v4672)
   t47 = (v5016 - v4464)
   t48 = (v5048 + v5040)
   t49 = (v5652 - v5654)
   t50 = (v5670 - v5654)
   t51 = (v6290 + v6288)
   t52 = -(v6288)
   t53 = (v6395 + v5372)
   t54 = (v6411 - v6407)
   t55 = (v6445 + v6455)
   t56 = (v6473 + v6387)
   t57 = (v6588 - v6455)
   t58 = (v6598 + v6455)
   t59 = (v6407 + v6649)
   t60 = (v6731 + v4996)
   t61 = extract<63:56>(v2048)
   t62 = extract<55:48>(v2048)
   t63 = extract<47:40>(v2048)
   t64 = extract<39:32>(v2048)
   t65 = extract<31:24>(v2048)
   t66 = extract<23:16>(v2048)
   t67 = extract<15:8>(v2048)
   t68 = extract<63:56>(v2050)
   t69 = extract<55:48>(v2050)
   t70 = extract<47:40>(v2050)
   t71 = extract<39:32>(v2050)
   t72 = extract<31:24>(v2050)
   t73 = extract<23:16>(v2050)
   t74 = extract<15:8>(v2050)
   t75 = extract<63:56>(v2054)
   t76 = extract<55:48>(v2054)
   t77 = extract<47:40>(v2054)
   t78 = extract<39:32>(v2054)
   t79 = extract<31:24>(v2054)
   t80 = extract<23:16>(v2054)
   t81 = extract<15:8>(v2054)
   t82 = extract<63:56>(v2058)
   t83 = extract<55:48>(v2058)
   t84 = extract<47:40>(v2058)
   t85 = extract<39:32>(v2058)
   t86 = extract<31:24>(v2058)
   t87 = extract<23:16>(v2058)
   t88 = extract<15:8>(v2058)
   t89 = extract<63:56>(v2056)
   t90 = extract<55:48>(v2056)
   t91 = extract<47:40>(v2056)
   t92 = extract<39:32>(v2056)
   t93 = extract<31:24>(v2056)
   t94 = extract<23:16>(v2056)
   t95 = extract<15:8>(v2056)
   t96 = extract<63:56>(v2051)
   t97 = extract<55:48>(v2051)
   t98 = extract<47:40>(v2051)
   t99 = extract<39:32>(v2051)
  t100 = extract<31:24>(v2051)
  t101 = extract<23:16>(v2051)
  t102 = extract<15:8>(v2051)
  t103 = extract<63:56>(v2053)
  t104 = extract<55:48>(v2053)
  t105 = extract<47:40>(v2053)
  t106 = extract<39:32>(v2053)
  t107 = extract<31:24>(v2053)
  t108 = extract<23:16>(v2053)
  t109 = extract<15:8>(v2053)
  t110 = extract<63:56>(v2055)
  t111 = extract<55:48>(v2055)
  t112 = extract<47:40>(v2055)
  t113 = extract<39:32>(v2055)
  t114 = extract<31:24>(v2055)
  t115 = extract<23:16>(v2055)
  t116 = extract<15:8>(v2055)
  t117 = extract<63:56>(v2057)
  t118 = extract<55:48>(v2057)
  t119 = extract<47:40>(v2057)
  t120 = extract<39:32>(v2057)
  t121 = extract<31:24>(v2057)
  t122 = extract<23:16>(v2057)
  t123 = extract<15:8>(v2057)
  t124 = extract<63:56>(v2403)
  t125 = extract<55:48>(v2403)
  t126 = extract<47:40>(v2403)
  t127 = extract<39:32>(v2403)
  t128 = extract<31:24>(v2403)
  t129 = extract<23:16>(v2403)
  t130 = extract<15:8>(v2403)
  t131 = extract<63:56>(v2059)
  t132 = extract<55:48>(v2059)
  t133 = extract<47:40>(v2059)
  t134 = extract<39:32>(v2059)
  t135 = extract<31:24>(v2059)
  t136 = extract<23:16>(v2059)
  t137 = extract<15:8>(v2059)
  t138 = extract<63:56>(v2049)
  t139 = extract<55:48>(v2049)
  t140 = extract<47:40>(v2049)
  t141 = extract<39:32>(v2049)
  t142 = extract<31:24>(v2049)
  t143 = extract<23:16>(v2049)
  t144 = extract<15:8>(v2049)
  t145 = extract<63:56>(v4405)
  t146 = extract<55:48>(v4405)
  t147 = extract<47:40>(v4405)
  t148 = extract<39:32>(v4405)
  t149 = extract<31:24>(v4405)
  t150 = extract<23:16>(v4405)
  t151 = extract<15:8>(v4405)
  t152 = extract<63:56>(v4996)
  t153 = extract<55:48>(v4996)
  t154 = extract<47:40>(v4996)
  t155 = extract<39:32>(v4996)
  t156 = extract<31:24>(v4996)
  t157 = extract<23:16>(v4996)
  t158 = extract<15:8>(v4996)
  t159 = extract<63:56>(v5320)
  t160 = extract<55:48>(v5320)
  t161 = extract<47:40>(v5320)
  t162 = extract<39:32>(v5320)
  t163 = extract<31:24>(v5320)
  t164 = extract<23:16>(v5320)
  t165 = extract<15:8>(v5320)
  t166 = extract<63:56>(v5333)
  t167 = extract<55:48>(v5333)
  t168 = extract<47:40>(v5333)
  t169 = extract<39:32>(v5333)
  t170 = extract<31:24>(v5333)
  t171 = extract<23:16>(v5333)
  t172 = extract<15:8>(v5333)
  t173 = extract<63:56>(v5359)
  t174 = extract<55:48>(v5359)
  t175 = extract<47:40>(v5359)
  t176 = extract<39:32>(v5359)
  t177 = extract<31:24>(v5359)
  t178 = extract<23:16>(v5359)
  t179 = extract<15:8>(v5359)
  t180 = extract<63:56>(v5372)
  t181 = extract<55:48>(v5372)
  t182 = extract<47:40>(v5372)
  t183 = extract<39:32>(v5372)
  t184 = extract<31:24>(v5372)
  t185 = extract<23:16>(v5372)
  t186 = extract<15:8>(v5372)
  t187 = extract<63:56>(v5692)
  t188 = extract<55:48>(v5692)
  t189 = extract<47:40>(v5692)
  t190 = extract<39:32>(v5692)
  t191 = extract<31:24>(v5692)
  t192 = extract<23:16>(v5692)
  t193 = extract<15:8>(v5692)
  t194 = extract<63:56>(v6327)
  t195 = extract<55:48>(v6327)
  t196 = extract<47:40>(v6327)
  t197 = extract<39:32>(v6327)
  t198 = extract<31:24>(v6327)
  t199 = extract<23:16>(v6327)
  t200 = extract<15:8>(v6327)
  t201 = extract<63:56>(v6477)
  t202 = extract<55:48>(v6477)
  t203 = extract<47:40>(v6477)
  t204 = extract<39:32>(v6477)
  t205 = extract<31:24>(v6477)
  t206 = extract<23:16>(v6477)
  t207 = extract<15:8>(v6477)
  t208 = extract<63:56>(v6602)
  t209 = extract<55:48>(v6602)
  t210 = extract<47:40>(v6602)
  t211 = extract<39:32>(v6602)
  t212 = extract<31:24>(v6602)
  t213 = extract<23:16>(v6602)
  t214 = extract<15:8>(v6602)
  t215 = extract<63:56>(v6665)
  t216 = extract<55:48>(v6665)
  t217 = extract<47:40>(v6665)
  t218 = extract<39:32>(v6665)
  t219 = extract<31:24>(v6665)
  t220 = extract<23:16>(v6665)
  t221 = extract<15:8>(v6665)
  t222 = extract<63:56>(v6739)
  t223 = extract<55:48>(v6739)
  t224 = extract<47:40>(v6739)
  t225 = extract<39:32>(v6739)
  t226 = extract<31:24>(v6739)
  t227 = extract<23:16>(v6739)
  t228 = extract<15:8>(v6739)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14182a45b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b6941e: mov rbp, rsp
    rbp = v2809;

    // 0x142b69428: mov rdx, qword ptr [r12 + 0x1b0]
    rdx = v2770;

    // 0x142b69457: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142b694ad: add r8, rcx
    r8 = v2926;

    // 0x142b694c0: mov rdx, rax
    rdx = v2879;

    // 0x142b694c3: mov r12, rax
    r12 = v2879;

    // 0x142b694d7: mov rsi, r9
    rsi = v3007;

    // 0x142b694de: mov r15, rax
    r15 = v2879;

    // 0x142b694ef: mov rdi, r11
    rdi = v3036;

    // 0x142b694f6: add rdi, r10
    rdi = v3003;

    // 0x142b694f9: mov r14, rdi
    r14 = v3049;

    // 0x142b694fc: add rdi, rsi
    rdi = v3013;

    // 0x142b69550: mov r12, rdx
    r12 = v2992;

    // 0x142b69579: mov r15, rsi
    r15 = v3076;

    // 0x142b69615: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2673;

    // 0x142b69657: mov r9, rsi
    r9 = v3521;

    // 0x142b6965a: xor r9, r8
    r9 = v3596;

    // 0x142b69661: mov rcx, r9
    rcx = v3607;

    // 0x142b69668: mov rdi, r9
    rdi = v3607;

    // 0x142b6967c: mov r10, rsi
    r10 = v3521;

    // 0x142b6967f: xor r10, rax
    r10 = v3636;

    // 0x142b69686: mov rcx, r10
    rcx = v3647;

    // 0x142b6968d: mov r11, r10
    r11 = v3647;

    // 0x142b696bf: mov r9, rsi
    r9 = v3521;

    // 0x142b696c2: xor r9, r8
    r9 = v3714;

    // 0x142b696c9: mov rcx, r9
    rcx = v3725;

    // 0x142b696d0: mov r10, r9
    r10 = v3725;

    // 0x142b69703: mov r8, rsi
    r8 = v3521;

    // 0x142b69706: xor r8, rax
    r8 = v3797;

    // 0x142b6970d: mov rcx, r8
    rcx = v3808;

    // 0x142b69714: mov r9, r8
    r9 = v3808;

    // 0x142b69735: mov r10, qword ptr [r15 + 0x1a0]
    r10 = v2742;

    // 0x142b69759: mov r8, rax
    r8 = v3882;

    // 0x142b6975c: mov r9, rax
    r9 = v3882;

    // 0x142b69766: or r8, rcx
    r8 = v3905;

    // 0x142b6976d: mov rbx, rcx
    rbx = v3905;

    // 0x142b69774: mov rax, r10
    rax = v3865;

    // 0x142b697a9: add r8, rax
    r8 = v3995;

    // 0x142b697ac: mov r11, r8
    r11 = v4005;

    // 0x142b697c0: xor rsi, rax
    rsi = v4026;

    // 0x142b697c7: mov rcx, rsi
    rcx = v4035;

    // 0x142b697ce: mov r8, rsi
    r8 = v4035;

    // 0x142b69801: sub r10, rsi
    r10 = v4107;

    // 0x142b6980e: mov r8, rdx
    r8 = v2992;

    // 0x142b69811: xor r8, rax
    r8 = v4117;

    // 0x142b69818: mov rcx, r8
    rcx = v4128;

    // 0x142b6981f: mov rdi, r8
    rdi = v4128;

    // 0x142b6982d: add r10, rsi
    r10 = v4103;

    // 0x142b69830: mov r12, r10
    r12 = v4161;

    // 0x142b69844: mov r8, rdx
    r8 = v2992;

    // 0x142b69847: xor r8, rax
    r8 = v4182;

    // 0x142b6984e: mov rcx, r8
    rcx = v4193;

    // 0x142b69855: mov rsi, r8
    rsi = v4193;

    // 0x142b69873: mov r8, rdx
    r8 = v2992;

    // 0x142b69876: xor r8, rax
    r8 = v4240;

    // 0x142b6987d: mov rcx, r8
    rcx = v4251;

    // 0x142b69884: mov r9, r8
    r9 = v4251;

    // 0x142b698bf: mov r8, rdx
    r8 = v2992;

    // 0x142b698c2: mov r14, rdx
    r14 = v2992;

    // 0x142b698c9: xor r8, rax
    r8 = v4323;

    // 0x142b698d0: mov rcx, r8
    rcx = v4347;

    // 0x142b698d7: mov r9, r8
    r9 = v4347;

    // 0x142b698f8: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x142b698ff: add rcx, r11
    rcx = t1;

    // 0x142b69909: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2831;

    // 0x142b69925: sub r8, r10
    r8 = v4450;

    // 0x142b69928: imul r8, rcx
    r8 = v4452;

    // 0x142b6992c: mov r13, r8
    r13 = v4460;

    // 0x142b6993c: mov r10, rax
    r10 = v4477;

    // 0x142b69950: mov rdi, r14
    rdi = v4327;

    // 0x142b69953: xor rdi, rax
    rdi = v4497;

    // 0x142b6995a: mov rcx, rdi
    rcx = v4508;

    // 0x142b69961: mov r8, rdi
    r8 = v4508;

    // 0x142b69975: sub r8, r12
    r8 = v4548;

    // 0x142b69988: mov rax, qword ptr [r15 + 0x50]
    rax = v2054;

    // 0x142b6998c: mov r11, r15
    r11 = v3519;

    // 0x142b69999: mov r8, rax
    r8 = v4581;

    // 0x142b6999c: xor r8, rdi
    r8 = t2;

    // 0x142b6999f: imul r8, rdi
    r8 = t3;

    // 0x142b699a3: mov rcx, r8
    rcx = v4596;

    // 0x142b699a6: shr rcx, 0x3c
    rcx = t4;

    // 0x142b699aa: mov rsi, r8
    rsi = v4596;

    // 0x142b699ad: shr rsi, 0x20
    rsi = t5;

    // 0x142b699b1: shr rsi, cl
    rsi = t6;

    // 0x142b699be: mov r14, rax
    r14 = v4581;

    // 0x142b699c1: xor r14, r9
    r14 = t7;

    // 0x142b699c4: imul r14, r9
    r14 = t8;

    // 0x142b699c8: mov rcx, r14
    rcx = v4636;

    // 0x142b699cb: shr rcx, 0x3c
    rcx = t9;

    // 0x142b699cf: mov r15, r14
    r15 = v4636;

    // 0x142b699d2: shr r15, 0x20
    r15 = t10;

    // 0x142b699d6: shr r15, cl
    r15 = t11;

    // 0x142b699d9: xor rsi, r8
    rsi = t12;

    // 0x142b699dc: imul rsi, rdi
    rsi = t13;

    // 0x142b699e0: xor r15, r14
    r15 = t14;

    // 0x142b699e3: imul r15, r9
    r15 = t15;

    // 0x142b699e7: xor r15, rsi
    r15 = t16;

    // 0x142b699f4: xor rdi, r15
    rdi = t17;

    // 0x142b69a01: mov r9, rax
    r9 = v4581;

    // 0x142b69a04: xor r9, r8
    r9 = t18;

    // 0x142b69a07: imul r9, r8
    r9 = t19;

    // 0x142b69a0b: mov rcx, r9
    rcx = v4714;

    // 0x142b69a0e: shr rcx, 0x3c
    rcx = t20;

    // 0x142b69a12: mov r14, r9
    r14 = v4714;

    // 0x142b69a15: shr r14, 0x20
    r14 = t21;

    // 0x142b69a19: shr r14, cl
    r14 = t22;

    // 0x142b69a1c: xor r14, r9
    r14 = t23;

    // 0x142b69a1f: imul r14, r8
    r14 = t24;

    // 0x142b69a23: xor r14, rsi
    r14 = t25;

    // 0x142b69a30: xor r8, r14
    r8 = t26;

    // 0x142b69a3d: mov r14, rax
    r14 = v4581;

    // 0x142b69a40: xor r14, r9
    r14 = t27;

    // 0x142b69a43: imul r14, r9
    r14 = t28;

    // 0x142b69a47: mov rcx, r14
    rcx = v4781;

    // 0x142b69a4a: shr rcx, 0x3c
    rcx = t29;

    // 0x142b69a4e: mov r15, r14
    r15 = v4781;

    // 0x142b69a51: shr r15, 0x20
    r15 = t30;

    // 0x142b69a55: shr r15, cl
    r15 = t31;

    // 0x142b69a58: or r8, rdi
    r8 = t32;

    // 0x142b69a5b: xor r15, r14
    r15 = t33;

    // 0x142b69a5e: imul r15, r9
    r15 = t34;

    // 0x142b69a62: xor r15, rsi
    r15 = t35;

    // 0x142b69a6f: xor rcx, r15
    rcx = t36;

    // 0x142b69a72: mov r9, rbx
    r9 = v4573;

    // 0x142b69a89: lea rdx, [r9 + r13]
    rdx = v4464;

    // 0x142b69a8d: mov r14, r9
    r14 = v4846;

    // 0x142b69a98: add rdx, r12
    rdx = v4883;

    // 0x142b69aaf: or rcx, r8
    rcx = t37;

    // 0x142b69ab2: sete r10b
    r10 = t38;

    // 0x142b69ac0: xor rax, rdi
    rax = t39;

    // 0x142b69ac3: imul rax, rdi
    rax = t40;

    // 0x142b69ac7: mov rcx, rax
    rcx = v4956;

    // 0x142b69aca: shr rcx, 0x3c
    rcx = t41;

    // 0x142b69ace: mov r8, rax
    r8 = v4956;

    // 0x142b69ad1: shr r8, 0x20
    r8 = t42;

    // 0x142b69ad5: shr r8, cl
    r8 = t43;

    // 0x142b69ad8: xor r8, rax
    r8 = t44;

    // 0x142b69adb: imul r8, rdi
    r8 = t45;

    // 0x142b69adf: xor r8, rsi
    r8 = t46;

    // 0x142b69ae9: mov rax, r8
    rax = v4996;

    // 0x142b69aec: sub rax, r12
    rax = v5014;

    // 0x142b69aef: sub rax, r13
    rax = t47;

    // 0x142b69af2: sub rax, r14
    rax = v5024;

    // 0x142b69af5: sub rax, r9
    rax = v5032;

    // 0x142b69b02: add r13, rax
    r13 = t48;

    // 0x142b69b05: mov rsi, qword ptr [r11 + 0x1a8]
    rsi = v2755;

    // 0x142b69b16: mov r8, rsi
    r8 = v5058;

    // 0x142b69b20: mov rcx, r8
    rcx = v5071;

    // 0x142b69b27: mov rax, r8
    rax = v5071;

    // 0x142b69b3b: mov r15, rsi
    r15 = v5058;

    // 0x142b69b45: mov rcx, r15
    rcx = v5111;

    // 0x142b69b4c: mov r12, r15
    r12 = v5111;

    // 0x142b69b7e: mov r14, rsi
    r14 = v5058;

    // 0x142b69b88: mov rcx, r14
    rcx = v5189;

    // 0x142b69b8f: mov r15, r14
    r15 = v5189;

    // 0x142b69bd1: mov r15, rsi
    r15 = v5058;

    // 0x142b69bdb: mov rcx, r15
    rcx = v5289;

    // 0x142b69be2: mov r12, r15
    r12 = v5289;

    // 0x142b69bec: mov r10, qword ptr [r11]
    r10 = v2710;

    // 0x142b69bef: mov r8, qword ptr [r11 + 8]
    r8 = v2048;

    // 0x142b69bfa: mov r8, qword ptr [r11 + 0x30]
    r8 = v2050;

    // 0x142b69c05: mov r8, qword ptr [r11 + 0xc0]
    r8 = v2390;

    // 0x142b69c10: mov r8, qword ptr [r11 + 0xf8]
    r8 = v2053;

    // 0x142b69c1b: mov r8, qword ptr [r11 + 0x150]
    r8 = v2403;

    // 0x142b69c29: mov rcx, qword ptr [r11 + 0x198]
    rcx = v2729;

    // 0x142b69c3e: mov r8, qword ptr [rbp - 0x18]
    r8 = v2960;

    // 0x142b69c42: mov r11, qword ptr [rbp - 0x28]
    r11 = v3578;

    // 0x142b69c73: mov r8, rdi
    r8 = v5456;

    // 0x142b69c8b: mov rcx, rsi
    rcx = v5485;

    // 0x142b69c92: mov r12, rsi
    r12 = v5485;

    // 0x142b69ca6: mov rax, r12
    rax = v5525;

    // 0x142b69ca9: sub rax, qword ptr [rbp - 0x40]
    rax = v5532;

    // 0x142b69cb1: sub rax, qword ptr [rbp - 0x30]
    rax = v5542;

    // 0x142b69cb5: sub rax, r9
    rax = v5550;

    // 0x142b69cb8: sub rax, r13
    rax = v5558;

    // 0x142b69cd2: add rdx, r9
    rdx = v5584;

    // 0x142b69cd5: add rdx, r13
    rdx = v5603;

    // 0x142b69ce9: add rax, rcx
    rax = v5621;

    // 0x142b69cf3: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5320;

    // 0x142b69cfa: sub rax, rcx
    rax = t49;

    // 0x142b69cfd: mov r8, qword ptr [rbp - 0x58]
    r8 = v3905;

    // 0x142b69d05: mov rdx, qword ptr [rbp - 8]
    rdx = v5359;

    // 0x142b69d09: sub rdx, rcx
    rdx = t50;

    // 0x142b69d0c: sub rdx, rax
    rdx = v5672;

    // 0x142b69d0f: imul rdx, qword ptr [rbp - 0x80]
    rdx = v5680;

    // 0x142b69d14: add rdx, rax
    rdx = v5688;

    // 0x142b69d29: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3882;

    // 0x142b69d42: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5346;

    // 0x142b69d46: add r11, rdx
    r11 = v5733;

    // 0x142b69d49: sub rdx, rax
    rdx = v5733;

    // 0x142b69d59: mov rdx, rdi
    rdx = v5753;

    // 0x142b69d60: sub rdi, rdx
    rdi = v5753;

    // 0x142b69d63: add rdx, rax
    rdx = v5723;

    // 0x142b69d66: mov r14, qword ptr [rbp - 0x50]
    r14 = v5385;

    // 0x142b69d82: mov rax, qword ptr [rbp - 0x10]
    rax = v2992;

    // 0x142b69d86: add rax, r13
    rax = v5800;

    // 0x142b69d8d: mov r15, qword ptr [rbp - 0x78]
    r15 = v3927;

    // 0x142b69d91: mov rsi, r15
    rsi = v5825;

    // 0x142b69d98: sub r13, r15
    r13 = v5800;

    // 0x142b69d9b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3578;

    // 0x142b69dac: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4859;

    // 0x142b69db4: mov r9, r14
    r9 = v5783;

    // 0x142b69db7: add r10, rdx
    r10 = v5318;

    // 0x142b69dc1: sub r14, rdi
    r14 = v5894;

    // 0x142b69dd1: sub r12, rdx
    r12 = v5525;

    // 0x142b69dd4: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5247;

    // 0x142b69de3: sub r12, rdi
    r12 = v5920;

    // 0x142b69de6: sub r12, rax
    r12 = v5945;

    // 0x142b69df6: mov r12, rax
    r12 = v5963;

    // 0x142b69e15: add rax, rdx
    rax = v5979;

    // 0x142b69e20: sub rdx, rax
    rdx = v5975;

    // 0x142b69e2d: add rax, rdx
    rax = v6012;

    // 0x142b69e30: mov r8, qword ptr [rbp - 0x80]
    r8 = v4437;

    // 0x142b69e34: imul rax, r8
    rax = v6014;

    // 0x142b69e4c: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4477;

    // 0x142b69e5b: sub rdx, rax
    rdx = v6039;

    // 0x142b69e73: sub rdx, rax
    rdx = v6074;

    // 0x142b69e8b: sub rdx, rax
    rdx = v6107;

    // 0x142b69e9b: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5456;

    // 0x142b69eaf: or rbx, r10
    rbx = v5928;

    // 0x142b69ec4: add r10, r15
    r10 = v6199;

    // 0x142b69ec7: imul rcx, r8
    rcx = v5843;

    // 0x142b69ecf: add r15, rcx
    r15 = v6211;

    // 0x142b69ed2: mov r12, qword ptr [rbp - 0x10]
    r12 = v5806;

    // 0x142b69ee1: sub r13, r12
    r13 = v5851;

    // 0x142b69ee7: mov rax, qword ptr [rbp - 0x20]
    rax = v4859;

    // 0x142b69eef: or rax, r14
    rax = v6057;

    // 0x142b69ef2: mov rcx, qword ptr [rbp - 8]
    rcx = v5692;

    // 0x142b69ef6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5320;

    // 0x142b69efd: add rdx, rcx
    rdx = t51;

    // 0x142b69f00: neg rcx
    rcx = t52;

    // 0x142b69f03: or rax, rbx
    rax = v6190;

    // 0x142b69f0a: add rcx, rdx
    rcx = v6292;

    // 0x142b69f0d: mov rdx, rcx
    rdx = v6319;

    // 0x142b69f10: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2673;

    // 0x142b69f17: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5633;

    // 0x142b69f4d: add rcx, rdx
    rcx = v6366;

    // 0x142b69f50: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4005;

    // 0x142b69f57: add r8, qword ptr [rbp - 0xb0]
    r8 = t53;

    // 0x142b69f5e: mov r14, qword ptr [rbp - 0x80]
    r14 = v4437;

    // 0x142b69f62: imul r8, r14
    r8 = v6397;

    // 0x142b69f66: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4405;

    // 0x142b69f6d: sub rdx, r8
    rdx = t54;

    // 0x142b69f7b: or rax, r14
    rax = v6405;

    // 0x142b69f9a: mov r14, qword ptr [rbp - 0xd0]
    r14 = v5333;

    // 0x142b69fa1: add r9, r14
    r9 = t55;

    // 0x142b69fa4: add rsi, r9
    rsi = v6457;

    // 0x142b69fa7: imul rsi, rax
    rsi = v6465;

    // 0x142b69fab: add rsi, rcx
    rsi = t56;

    // 0x142b69fb2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6236;

    // 0x142b69fb6: sub rcx, r12
    rcx = v6496;

    // 0x142b69fb9: sub rcx, r13
    rcx = v6498;

    // 0x142b69fc0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6211;

    // 0x142b69fc7: add rdx, r12
    rdx = v6520;

    // 0x142b69fca: add rdx, r13
    rdx = v6528;

    // 0x142b69fcd: add rdx, rcx
    rdx = v6536;

    // 0x142b69fe9: or rcx, rax
    rcx = v6436;

    // 0x142b69fec: mov rax, qword ptr [rbp - 0xb0]
    rax = v5372;

    // 0x142b69ff3: sub rax, r14
    rax = t57;

    // 0x142b69ff6: imul rcx, rax
    rcx = v6590;

    // 0x142b69ffa: add rcx, r14
    rcx = t58;

    // 0x142b6a019: mov rcx, rax
    rcx = v6630;

    // 0x142b6a031: add rax, rcx
    rax = v6634;

    // 0x142b6a034: add r8, rax
    r8 = t59;

    // 0x142b6a037: add r8, qword ptr [rbp - 0x90]
    r8 = v6657;

    // 0x142b6a045: add rdi, qword ptr [rbp - 0x78]
    rdi = v5875;

    // 0x142b6a049: add rdi, qword ptr [rbp - 0x60]
    rdi = v6684;

    // 0x142b6a05a: add rax, qword ptr [rbp - 0x30]
    rax = v6702;

    // 0x142b6a076: add rax, qword ptr [rbp - 0xe0]
    rax = t60;

    // 0x142b6a084: add r11, qword ptr [rbp - 0x70]
    r11 = v5735;

    // 0x142b6a08c: add r11, qword ptr [rbp - 0x50]
    r11 = v6766;

    // 0x142b6a090: add r11, qword ptr [rbp - 0x48]
    r11 = v6774;

    // 0x142b6a094: add r11, qword ptr [rbp - 0x40]
    r11 = v6782;

    // 0x142b6a098: add r11, qword ptr [rbp - 0x38]
    r11 = v6790;

    // 0x142b6a0ad: mov r12, r15
    r12 = v6329;

    // 0x142b6a0b7: pop rbp
    rbp = v2057;

    // 0x1403dd898: mov rsp, r12
    rsp = v6824;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6327;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6477;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6544;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6602;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6665;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403dd8a8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t61;
    *(uint8_t*)0x7fff001fee4e = t62;
    *(uint8_t*)0x7fff001fee4d = t63;
    *(uint8_t*)0x7fff001fee4c = t64;
    *(uint8_t*)0x7fff001fee4b = t65;
    *(uint8_t*)0x7fff001fee4a = t66;
    *(uint8_t*)0x7fff001fee49 = t67;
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
    *(uint8_t*)0x7fff001fee77 = t68;
    *(uint8_t*)0x7fff001fee76 = t69;
    *(uint8_t*)0x7fff001fee75 = t70;
    *(uint8_t*)0x7fff001fee74 = t71;
    *(uint8_t*)0x7fff001fee73 = t72;
    *(uint8_t*)0x7fff001fee72 = t73;
    *(uint8_t*)0x7fff001fee71 = t74;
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
    *(uint8_t*)0x7fff001fee97 = t75;
    *(uint8_t*)0x7fff001fee96 = t76;
    *(uint8_t*)0x7fff001fee95 = t77;
    *(uint8_t*)0x7fff001fee94 = t78;
    *(uint8_t*)0x7fff001fee93 = t79;
    *(uint8_t*)0x7fff001fee92 = t80;
    *(uint8_t*)0x7fff001fee91 = t81;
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
    *(uint8_t*)0x7fff001feecf = t82;
    *(uint8_t*)0x7fff001feece = t83;
    *(uint8_t*)0x7fff001feecd = t84;
    *(uint8_t*)0x7fff001feecc = t85;
    *(uint8_t*)0x7fff001feecb = t86;
    *(uint8_t*)0x7fff001feeca = t87;
    *(uint8_t*)0x7fff001feec9 = t88;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t89;
    *(uint8_t*)0x7fff001fee26 = t90;
    *(uint8_t*)0x7fff001fee25 = t91;
    *(uint8_t*)0x7fff001fee24 = t92;
    *(uint8_t*)0x7fff001fee23 = t93;
    *(uint8_t*)0x7fff001fee22 = t94;
    *(uint8_t*)0x7fff001fee21 = t95;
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
    *(uint8_t*)0x7fff001fef2f = t96;
    *(uint8_t*)0x7fff001fef2e = t97;
    *(uint8_t*)0x7fff001fef2d = t98;
    *(uint8_t*)0x7fff001fef2c = t99;
    *(uint8_t*)0x7fff001fef2b = t100;
    *(uint8_t*)0x7fff001fef2a = t101;
    *(uint8_t*)0x7fff001fef29 = t102;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t103;
    *(uint8_t*)0x7fff001fef3e = t104;
    *(uint8_t*)0x7fff001fef3d = t105;
    *(uint8_t*)0x7fff001fef3c = t106;
    *(uint8_t*)0x7fff001fef3b = t107;
    *(uint8_t*)0x7fff001fef3a = t108;
    *(uint8_t*)0x7fff001fef39 = t109;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t110;
    *(uint8_t*)0x7fff001fef46 = t111;
    *(uint8_t*)0x7fff001fef45 = t112;
    *(uint8_t*)0x7fff001fef44 = t113;
    *(uint8_t*)0x7fff001fef43 = t114;
    *(uint8_t*)0x7fff001fef42 = t115;
    *(uint8_t*)0x7fff001fef41 = t116;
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
    *(uint8_t*)0x7fff001fef67 = t117;
    *(uint8_t*)0x7fff001fef66 = t118;
    *(uint8_t*)0x7fff001fef65 = t119;
    *(uint8_t*)0x7fff001fef64 = t120;
    *(uint8_t*)0x7fff001fef63 = t121;
    *(uint8_t*)0x7fff001fef62 = t122;
    *(uint8_t*)0x7fff001fef61 = t123;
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
    *(uint8_t*)0x7fff001fef97 = t124;
    *(uint8_t*)0x7fff001fef96 = t125;
    *(uint8_t*)0x7fff001fef95 = t126;
    *(uint8_t*)0x7fff001fef94 = t127;
    *(uint8_t*)0x7fff001fef93 = t128;
    *(uint8_t*)0x7fff001fef92 = t129;
    *(uint8_t*)0x7fff001fef91 = t130;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t131;
    *(uint8_t*)0x7fff001fef9e = t132;
    *(uint8_t*)0x7fff001fef9d = t133;
    *(uint8_t*)0x7fff001fef9c = t134;
    *(uint8_t*)0x7fff001fef9b = t135;
    *(uint8_t*)0x7fff001fef9a = t136;
    *(uint8_t*)0x7fff001fef99 = t137;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t138;
    *(uint8_t*)0x7fff001fefb6 = t139;
    *(uint8_t*)0x7fff001fefb5 = t140;
    *(uint8_t*)0x7fff001fefb4 = t141;
    *(uint8_t*)0x7fff001fefb3 = t142;
    *(uint8_t*)0x7fff001fefb2 = t143;
    *(uint8_t*)0x7fff001fefb1 = t144;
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

    // 0x1403d4234: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14182a46c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14182a47a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14182a48c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xca;
    *(uint8_t*)0x7fff001fefe6 = 0x1c;
    *(uint8_t*)0x7fff001fefe5 = 0x6e;
    *(uint8_t*)0x7fff001fefe4 = 0xa6;
    *(uint8_t*)0x7fff001fefe3 = 0x75;
    *(uint8_t*)0x7fff001fefe2 = 0xb0;
    *(uint8_t*)0x7fff001fefe1 = 0x51;
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14182a49e: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x5c;
    *(uint8_t*)0x7fff001fefee = 0x87;
    *(uint8_t*)0x7fff001fefed = 0xa9;
    *(uint8_t*)0x7fff001fefec = 0xd6;
    *(uint8_t*)0x7fff001fefeb = 0x68;
    *(uint8_t*)0x7fff001fefea = 0xca;
    *(uint8_t*)0x7fff001fefe9 = 0x66;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x14182a4b3: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x142b6941d: push rbp
    *(uint8_t*)0x7fff001fee37 = t117;
    *(uint8_t*)0x7fff001fee36 = t118;
    *(uint8_t*)0x7fff001fee35 = t119;
    *(uint8_t*)0x7fff001fee34 = t120;
    *(uint8_t*)0x7fff001fee33 = t121;
    *(uint8_t*)0x7fff001fee32 = t122;
    *(uint8_t*)0x7fff001fee31 = t123;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b69430: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2831;

    // 0x142b6944d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xef6891ca7230a550;

    // 0x142b69454: mov dword ptr [rbp - 0x68], edi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x142b6946b: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x82072024a04d6c6;

    // 0x142b69471: mov dword ptr [rbp - 8], ebx
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x142b6947e: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x82072024a04d6c5;

    // 0x142b694b0: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2960;

    // 0x142b694b9: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x142b6953b: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b69543: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b69583: cmp r10, r14
    *(bytes<0>*)<sym> = v3003;

    // 0x142b6958a: cmp rsi, r14
    *(bytes<0>*)<sym> = v3076;

    // 0x142b695e9: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b695f3: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b69606: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6960e: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b69649: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3578;

    // 0x142b69732: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe6c1196133443a68;

    // 0x142b6973c: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3865;

    // 0x142b69750: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x3;
    *(uint8_t*)0x7fff001fed9d = 0xad;
    *(uint8_t*)0x7fff001fed9c = 0x82;
    *(uint32_t*)0x7fff001fed9c = 0x3ad82;

    // 0x142b6975f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3882;

    // 0x142b69769: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3927;

    // 0x142b69770: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3905;

    // 0x142b6977b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0xca;
    *(uint8_t*)0x7fff001fed3a = 0x1c;
    *(uint8_t*)0x7fff001fed39 = 0x6e;
    *(uint64_t*)0x7fff001fed38 = v3960;

    // 0x142b69786: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3978;

    // 0x142b697af: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x7a;
    *(uint8_t*)0x7fff001fed4e = 0x5c;
    *(uint8_t*)0x7fff001fed4d = 0x6e;
    *(uint8_t*)0x7fff001fed4c = 0x43;
    *(uint8_t*)0x7fff001fed4b = 0x66;
    *(uint8_t*)0x7fff001fed4a = 0x88;
    *(uint8_t*)0x7fff001fed49 = 0xe7;
    *(uint64_t*)0x7fff001fed48 = v4005;

    // 0x142b697e2: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4075;

    // 0x142b698c5: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2992;

    // 0x142b69902: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t145;
    *(uint8_t*)0x7fff001feda6 = t146;
    *(uint8_t*)0x7fff001feda5 = t147;
    *(uint8_t*)0x7fff001feda4 = t148;
    *(uint8_t*)0x7fff001feda3 = t149;
    *(uint8_t*)0x7fff001feda2 = t150;
    *(uint8_t*)0x7fff001feda1 = t151;
    *(uint64_t*)0x7fff001feda0 = v4405;

    // 0x142b69917: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4437;

    // 0x142b6993f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4477;

    // 0x142b69a81: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4859;

    // 0x142b69a85: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v4464;

    // 0x142b69a90: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4846;

    // 0x142b69a94: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v4169;

    // 0x142b69ae2: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t152;
    *(uint8_t*)0x7fff001fed56 = t153;
    *(uint8_t*)0x7fff001fed55 = t154;
    *(uint8_t*)0x7fff001fed54 = t155;
    *(uint8_t*)0x7fff001fed53 = t156;
    *(uint8_t*)0x7fff001fed52 = t157;
    *(uint8_t*)0x7fff001fed51 = t158;
    *(uint64_t*)0x7fff001fed50 = v4996;

    // 0x142b69bb6: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5247;

    // 0x142b69bf3: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t159;
    *(uint8_t*)0x7fff001fed96 = t160;
    *(uint8_t*)0x7fff001fed95 = t161;
    *(uint8_t*)0x7fff001fed94 = t162;
    *(uint8_t*)0x7fff001fed93 = t163;
    *(uint8_t*)0x7fff001fed92 = t164;
    *(uint8_t*)0x7fff001fed91 = t165;
    *(uint64_t*)0x7fff001fed90 = v5320;

    // 0x142b69bfe: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t166;
    *(uint8_t*)0x7fff001fed66 = t167;
    *(uint8_t*)0x7fff001fed65 = t168;
    *(uint8_t*)0x7fff001fed64 = t169;
    *(uint8_t*)0x7fff001fed63 = t170;
    *(uint8_t*)0x7fff001fed62 = t171;
    *(uint8_t*)0x7fff001fed61 = t172;
    *(uint64_t*)0x7fff001fed60 = v5333;

    // 0x142b69c0c: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v5346;

    // 0x142b69c17: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t173;
    *(uint8_t*)0x7fff001fee2e = t174;
    *(uint8_t*)0x7fff001fee2d = t175;
    *(uint8_t*)0x7fff001fee2c = t176;
    *(uint8_t*)0x7fff001fee2b = t177;
    *(uint8_t*)0x7fff001fee2a = t178;
    *(uint8_t*)0x7fff001fee29 = t179;
    *(uint64_t*)0x7fff001fee28 = v5359;

    // 0x142b69c22: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t180;
    *(uint8_t*)0x7fff001fed86 = t181;
    *(uint8_t*)0x7fff001fed85 = t182;
    *(uint8_t*)0x7fff001fed84 = t183;
    *(uint8_t*)0x7fff001fed83 = t184;
    *(uint8_t*)0x7fff001fed82 = t185;
    *(uint8_t*)0x7fff001fed81 = t186;
    *(uint64_t*)0x7fff001fed80 = v5372;

    // 0x142b69c30: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5385;

    // 0x142b69c46: mov qword ptr [rcx + r8], r11
    *(uint8_t*)0x7fff001ff00f = 0x28;
    *(uint8_t*)0x7fff001ff00e = 0xf9;
    *(uint8_t*)0x7fff001ff00d = 0xc9;
    *(uint8_t*)0x7fff001ff00c = 0xa;
    *(uint8_t*)0x7fff001ff00b = 0xc6;
    *(uint8_t*)0x7fff001ff00a = 0xc2;
    *(uint8_t*)0x7fff001ff009 = 0xce;
    *(uint64_t*)0x7fff001ff008 = v5402;

    // 0x142b69c61: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1a3b2443e3e9666b;

    // 0x142b69c76: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5456;

    // 0x142b69ccb: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x7e;
    *(uint8_t*)0x7fff001fed76 = 0x35;
    *(uint8_t*)0x7fff001fed75 = 0xa4;
    *(uint8_t*)0x7fff001fed74 = 0x66;
    *(uint8_t*)0x7fff001fed73 = 0xe0;
    *(uint8_t*)0x7fff001fed72 = 0x58;
    *(uint8_t*)0x7fff001fed71 = 0x22;
    *(uint64_t*)0x7fff001fed70 = v5318;

    // 0x142b69cec: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xb8;
    *(uint8_t*)0x7fff001fee1e = 0x74;
    *(uint8_t*)0x7fff001fee1d = 0xc7;
    *(uint8_t*)0x7fff001fee1c = 0x2c;
    *(uint8_t*)0x7fff001fee1b = 0xbf;
    *(uint8_t*)0x7fff001fee1a = 0x6e;
    *(uint8_t*)0x7fff001fee19 = 0x97;
    *(uint64_t*)0x7fff001fee18 = v5633;

    // 0x142b69d17: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t187;
    *(uint8_t*)0x7fff001fee2e = t188;
    *(uint8_t*)0x7fff001fee2d = t189;
    *(uint8_t*)0x7fff001fee2c = t190;
    *(uint8_t*)0x7fff001fee2b = t191;
    *(uint8_t*)0x7fff001fee2a = t192;
    *(uint8_t*)0x7fff001fee29 = t193;
    *(uint64_t*)0x7fff001fee28 = v5692;

    // 0x142b69d6d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x58;
    *(uint8_t*)0x7fff001fed7a = 0xe8;
    *(uint8_t*)0x7fff001fed79 = 0xb1;
    *(uint64_t*)0x7fff001fed78 = v5785;

    // 0x142b69d89: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5806;

    // 0x142b69dba: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x7e;
    *(uint8_t*)0x7fff001fedbe = 0x35;
    *(uint8_t*)0x7fff001fedbd = 0xa4;
    *(uint8_t*)0x7fff001fedbc = 0x66;
    *(uint8_t*)0x7fff001fedbb = 0xe0;
    *(uint8_t*)0x7fff001fedba = 0x58;
    *(uint8_t*)0x7fff001fedb9 = 0x22;
    *(uint64_t*)0x7fff001fedb8 = v5875;

    // 0x142b69ddf: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5930;

    // 0x142b69e1c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5989;

    // 0x142b69e38: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xda;
    *(uint8_t*)0x7fff001fedde = 0xdf;
    *(uint8_t*)0x7fff001feddd = 0x8;
    *(uint8_t*)0x7fff001feddc = 0xc7;
    *(uint8_t*)0x7fff001feddb = 0xbe;
    *(uint8_t*)0x7fff001fedda = 0x7b;
    *(uint8_t*)0x7fff001fedd9 = 0x24;
    *(uint64_t*)0x7fff001fedd8 = v6024;

    // 0x142b69e57: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6059;

    // 0x142b69e6f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6092;

    // 0x142b69e87: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6125;

    // 0x142b69ea3: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6160;

    // 0x142b69eab: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6175;

    // 0x142b69ecb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xa1;
    *(uint8_t*)0x7fff001fee0e = 0xfa;
    *(uint8_t*)0x7fff001fee0d = 0xda;
    *(uint8_t*)0x7fff001fee0c = 0x31;
    *(uint8_t*)0x7fff001fee0b = 0x2;
    *(uint8_t*)0x7fff001fee0a = 0xc;
    *(uint8_t*)0x7fff001fee09 = 0x82;
    *(uint64_t*)0x7fff001fee08 = v6211;

    // 0x142b69ed9: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0xd7;
    *(uint8_t*)0x7fff001fee26 = 0x6;
    *(uint8_t*)0x7fff001fee25 = 0x36;
    *(uint8_t*)0x7fff001fee24 = 0xf5;
    *(uint8_t*)0x7fff001fee23 = 0x39;
    *(uint8_t*)0x7fff001fee22 = 0x3d;
    *(uint8_t*)0x7fff001fee21 = 0x31;
    *(uint64_t*)0x7fff001fee20 = v6236;

    // 0x142b69f1b: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = 0xb8;
    *(uint8_t*)0x7fff001fee46 = 0x74;
    *(uint8_t*)0x7fff001fee45 = 0xc7;
    *(uint8_t*)0x7fff001fee44 = 0x2c;
    *(uint8_t*)0x7fff001fee43 = 0xbf;
    *(uint8_t*)0x7fff001fee42 = 0x6e;
    *(uint8_t*)0x7fff001fee41 = 0x97;
    *(uint64_t*)0x7fff001fee40 = v6331;

    // 0x142b69f1e: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t194;
    *(uint8_t*)0x7fff001fee4e = t195;
    *(uint8_t*)0x7fff001fee4d = t196;
    *(uint8_t*)0x7fff001fee4c = t197;
    *(uint8_t*)0x7fff001fee4b = t198;
    *(uint8_t*)0x7fff001fee4a = t199;
    *(uint8_t*)0x7fff001fee49 = t200;
    *(uint64_t*)0x7fff001fee48 = v6327;

    // 0x142b69f74: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6421;

    // 0x142b69fae: mov qword ptr [r15 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t201;
    *(uint8_t*)0x7fff001fee76 = t202;
    *(uint8_t*)0x7fff001fee75 = t203;
    *(uint8_t*)0x7fff001fee74 = t204;
    *(uint8_t*)0x7fff001fee73 = t205;
    *(uint8_t*)0x7fff001fee72 = t206;
    *(uint8_t*)0x7fff001fee71 = t207;
    *(uint64_t*)0x7fff001fee70 = v6477;

    // 0x142b69fd0: mov qword ptr [r15 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x28;
    *(uint8_t*)0x7fff001fef36 = 0xf9;
    *(uint8_t*)0x7fff001fef35 = 0xc9;
    *(uint8_t*)0x7fff001fef34 = 0xa;
    *(uint8_t*)0x7fff001fef33 = 0xc6;
    *(uint8_t*)0x7fff001fef32 = 0xc2;
    *(uint8_t*)0x7fff001fef31 = 0xce;
    *(uint64_t*)0x7fff001fef30 = v6544;

    // 0x142b69ffd: mov qword ptr [r15 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t208;
    *(uint8_t*)0x7fff001fef96 = t209;
    *(uint8_t*)0x7fff001fef95 = t210;
    *(uint8_t*)0x7fff001fef94 = t211;
    *(uint8_t*)0x7fff001fef93 = t212;
    *(uint8_t*)0x7fff001fef92 = t213;
    *(uint8_t*)0x7fff001fef91 = t214;
    *(uint64_t*)0x7fff001fef90 = v6602;

    // 0x142b6a03e: mov qword ptr [r15 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t215;
    *(uint8_t*)0x7fff001fefb6 = t216;
    *(uint8_t*)0x7fff001fefb5 = t217;
    *(uint8_t*)0x7fff001fefb4 = t218;
    *(uint8_t*)0x7fff001fefb3 = t219;
    *(uint8_t*)0x7fff001fefb2 = t220;
    *(uint8_t*)0x7fff001fefb1 = t221;
    *(uint64_t*)0x7fff001fefb0 = v6665;

    // 0x142b6a05e: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x95;
    *(uint8_t*)0x7fff001fefde = 0x83;
    *(uint8_t*)0x7fff001fefdd = 0x81;
    *(uint8_t*)0x7fff001fefdc = 0x8f;
    *(uint8_t*)0x7fff001fefdb = 0x94;
    *(uint8_t*)0x7fff001fefda = 0x84;
    *(uint8_t*)0x7fff001fefd9 = 0x89;
    *(uint64_t*)0x7fff001fefd8 = v6710;

    // 0x142b6a07d: mov qword ptr [r15 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t222;
    *(uint8_t*)0x7fff001feff6 = t223;
    *(uint8_t*)0x7fff001feff5 = t224;
    *(uint8_t*)0x7fff001feff4 = t225;
    *(uint8_t*)0x7fff001feff3 = t226;
    *(uint8_t*)0x7fff001feff2 = t227;
    *(uint8_t*)0x7fff001feff1 = t228;
    *(uint64_t*)0x7fff001feff0 = v6739;

    // 0x1403dd89b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xd8;
    *(uint64_t*)0x7fff001fee38 = 0x1403dd8a0;

    // 0x1403dd8a8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xd8;
    *(uint64_t*)0x7fff001feff8 = 0x1403dd8ac;

    // 0x28f9c90ac6c2e750: add byte ptr [rax], al
    *(uint8_t*)0x28f9c90ac6c2cec6 = 0x24;
```
