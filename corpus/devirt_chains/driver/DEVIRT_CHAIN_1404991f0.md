# Devirtualized pseudocode — chain driver_1404991f0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404991f0` |
| seed | `0x84c5f695bb52bfad` |
| insns_emulated | `4000` |
| expected_insns | `804` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbfe38f90fb8c8653` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 769 |
| raw mem_writes | 7228 |
| stmts after lifting | 7997 |
| constant-only writes before fold | 7457 |
| constant-only writes after fold  | 7457 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 6874 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0xbfe38f90fb8c6dd7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xbfe38f90fb8c8655
```

## CSE common sub-expressions

```
    t1 = (v4471 ^ v4469)
    t2 = (v4473 * v4469)
    t3 = (v4484 >> 0x3c)
    t4 = (v4493 >> 0x20)
    t5 = (v4495 >> (zext<64>(extract<7:0>(v4486)) & 0x3f))
    t6 = (v4511 ^ v4509)
    t7 = (v4513 * v4509)
    t8 = (v4524 >> 0x3c)
    t9 = (v4533 >> 0x20)
   t10 = (v4535 >> (zext<64>(extract<7:0>(v4526)) & 0x3f))
   t11 = (v4502 ^ v4480)
   t12 = (v4549 * v4469)
   t13 = (v4542 ^ v4520)
   t14 = (v4560 * v4509)
   t15 = (v4556 ^ v4567)
   t16 = (v4578 ^ v4571)
   t17 = (v4589 ^ v4587)
   t18 = (v4591 * v4587)
   t19 = (v4602 >> 0x3c)
   t20 = (v4611 >> 0x20)
   t21 = (v4613 >> (zext<64>(extract<7:0>(v4604)) & 0x3f))
   t22 = (v4620 ^ v4598)
   t23 = (v4627 * v4587)
   t24 = (v4634 ^ v4567)
   t25 = (v4645 ^ v4638)
   t26 = (v4656 ^ v4654)
   t27 = (v4658 * v4654)
   t28 = (v4669 >> 0x3c)
   t29 = (v4678 >> 0x20)
   t30 = (v4680 >> (zext<64>(extract<7:0>(v4671)) & 0x3f))
   t31 = (v4647 | v4580)
   t32 = (v4687 ^ v4665)
   t33 = (v4701 * v4654)
   t34 = (v4708 ^ v4567)
   t35 = (v4719 ^ v4712)
   t36 = (v4721 | v4694)
   t37 = concat(0x0, ((v4780 == 1) ? 0x1 : 0x0))
   t38 = (v4467 ^ v4791)
   t39 = (v4793 * v4791)
   t40 = (v4804 >> 0x3c)
   t41 = (v4813 >> 0x20)
   t42 = (v4815 >> (zext<64>(extract<7:0>(v4806)) & 0x3f))
   t43 = (v4822 ^ v4800)
   t44 = (v4829 * v4791)
   t45 = (v4836 ^ v4567)
   t46 = (v4840 - v4459)
   t47 = (v4863 + v4855)
   t48 = (v5563 - v5570)
   t49 = (v5580 + v5572)
   t50 = (v5613 - v5615)
   t51 = (v5712 * v5710)
   t52 = (v5738 * v5734)
   t53 = (v5734 * v5755)
   t54 = (v5757 + v5714)
   t55 = (v5769 * v5708)
   t56 = (v5771 + v5740)
   t57 = (v6232 + v6236)
   t58 = (v6225 + v6236)
   t59 = (v5755 * v5708)
   t60 = (v6254 + v5740)
   t61 = -(v6345)
   t62 = (v5708 - v6378)
   t63 = extract<63:56>(v2048)
   t64 = extract<55:48>(v2048)
   t65 = extract<47:40>(v2048)
   t66 = extract<39:32>(v2048)
   t67 = extract<31:24>(v2048)
   t68 = extract<23:16>(v2048)
   t69 = extract<15:8>(v2048)
   t70 = extract<63:56>(v2050)
   t71 = extract<55:48>(v2050)
   t72 = extract<47:40>(v2050)
   t73 = extract<39:32>(v2050)
   t74 = extract<31:24>(v2050)
   t75 = extract<23:16>(v2050)
   t76 = extract<15:8>(v2050)
   t77 = extract<63:56>(v2054)
   t78 = extract<55:48>(v2054)
   t79 = extract<47:40>(v2054)
   t80 = extract<39:32>(v2054)
   t81 = extract<31:24>(v2054)
   t82 = extract<23:16>(v2054)
   t83 = extract<15:8>(v2054)
   t84 = extract<63:56>(v2058)
   t85 = extract<55:48>(v2058)
   t86 = extract<47:40>(v2058)
   t87 = extract<39:32>(v2058)
   t88 = extract<31:24>(v2058)
   t89 = extract<23:16>(v2058)
   t90 = extract<15:8>(v2058)
   t91 = extract<63:56>(v2056)
   t92 = extract<55:48>(v2056)
   t93 = extract<47:40>(v2056)
   t94 = extract<39:32>(v2056)
   t95 = extract<31:24>(v2056)
   t96 = extract<23:16>(v2056)
   t97 = extract<15:8>(v2056)
   t98 = extract<63:56>(v2051)
   t99 = extract<55:48>(v2051)
  t100 = extract<47:40>(v2051)
  t101 = extract<39:32>(v2051)
  t102 = extract<31:24>(v2051)
  t103 = extract<23:16>(v2051)
  t104 = extract<15:8>(v2051)
  t105 = extract<63:56>(v2053)
  t106 = extract<55:48>(v2053)
  t107 = extract<47:40>(v2053)
  t108 = extract<39:32>(v2053)
  t109 = extract<31:24>(v2053)
  t110 = extract<23:16>(v2053)
  t111 = extract<15:8>(v2053)
  t112 = extract<63:56>(v2055)
  t113 = extract<55:48>(v2055)
  t114 = extract<47:40>(v2055)
  t115 = extract<39:32>(v2055)
  t116 = extract<31:24>(v2055)
  t117 = extract<23:16>(v2055)
  t118 = extract<15:8>(v2055)
  t119 = extract<63:56>(v2057)
  t120 = extract<55:48>(v2057)
  t121 = extract<47:40>(v2057)
  t122 = extract<39:32>(v2057)
  t123 = extract<31:24>(v2057)
  t124 = extract<23:16>(v2057)
  t125 = extract<15:8>(v2057)
  t126 = extract<63:56>(v2403)
  t127 = extract<55:48>(v2403)
  t128 = extract<47:40>(v2403)
  t129 = extract<39:32>(v2403)
  t130 = extract<31:24>(v2403)
  t131 = extract<23:16>(v2403)
  t132 = extract<15:8>(v2403)
  t133 = extract<63:56>(v2059)
  t134 = extract<55:48>(v2059)
  t135 = extract<47:40>(v2059)
  t136 = extract<39:32>(v2059)
  t137 = extract<31:24>(v2059)
  t138 = extract<23:16>(v2059)
  t139 = extract<15:8>(v2059)
  t140 = extract<63:56>(v2049)
  t141 = extract<55:48>(v2049)
  t142 = extract<47:40>(v2049)
  t143 = extract<39:32>(v2049)
  t144 = extract<31:24>(v2049)
  t145 = extract<23:16>(v2049)
  t146 = extract<15:8>(v2049)
  t147 = extract<63:56>(v5594)
  t148 = extract<55:48>(v5594)
  t149 = extract<47:40>(v5594)
  t150 = extract<39:32>(v5594)
  t151 = extract<31:24>(v5594)
  t152 = extract<23:16>(v5594)
  t153 = extract<15:8>(v5594)
  t154 = extract<63:56>(v5642)
  t155 = extract<55:48>(v5642)
  t156 = extract<47:40>(v5642)
  t157 = extract<39:32>(v5642)
  t158 = extract<31:24>(v5642)
  t159 = extract<23:16>(v5642)
  t160 = extract<15:8>(v5642)
  t161 = extract<63:56>(v5740)
  t162 = extract<55:48>(v5740)
  t163 = extract<47:40>(v5740)
  t164 = extract<39:32>(v5740)
  t165 = extract<31:24>(v5740)
  t166 = extract<23:16>(v5740)
  t167 = extract<15:8>(v5740)
  t168 = extract<63:56>(v5775)
  t169 = extract<55:48>(v5775)
  t170 = extract<47:40>(v5775)
  t171 = extract<39:32>(v5775)
  t172 = extract<31:24>(v5775)
  t173 = extract<23:16>(v5775)
  t174 = extract<15:8>(v5775)
  t175 = extract<63:56>(v5924)
  t176 = extract<55:48>(v5924)
  t177 = extract<47:40>(v5924)
  t178 = extract<39:32>(v5924)
  t179 = extract<31:24>(v5924)
  t180 = extract<23:16>(v5924)
  t181 = extract<15:8>(v5924)
  t182 = extract<63:56>(v5937)
  t183 = extract<55:48>(v5937)
  t184 = extract<47:40>(v5937)
  t185 = extract<39:32>(v5937)
  t186 = extract<31:24>(v5937)
  t187 = extract<23:16>(v5937)
  t188 = extract<15:8>(v5937)
  t189 = extract<63:56>(v6146)
  t190 = extract<55:48>(v6146)
  t191 = extract<47:40>(v6146)
  t192 = extract<39:32>(v6146)
  t193 = extract<31:24>(v6146)
  t194 = extract<23:16>(v6146)
  t195 = extract<15:8>(v6146)
  t196 = extract<63:56>(v6159)
  t197 = extract<55:48>(v6159)
  t198 = extract<47:40>(v6159)
  t199 = extract<39:32>(v6159)
  t200 = extract<31:24>(v6159)
  t201 = extract<23:16>(v6159)
  t202 = extract<15:8>(v6159)
  t203 = extract<63:56>(v6324)
  t204 = extract<55:48>(v6324)
  t205 = extract<47:40>(v6324)
  t206 = extract<39:32>(v6324)
  t207 = extract<31:24>(v6324)
  t208 = extract<23:16>(v6324)
  t209 = extract<15:8>(v6324)
  t210 = extract<63:56>(v6359)
  t211 = extract<55:48>(v6359)
  t212 = extract<47:40>(v6359)
  t213 = extract<39:32>(v6359)
  t214 = extract<31:24>(v6359)
  t215 = extract<23:16>(v6359)
  t216 = extract<15:8>(v6359)
  t217 = extract<63:56>(v6392)
  t218 = extract<55:48>(v6392)
  t219 = extract<47:40>(v6392)
  t220 = extract<39:32>(v6392)
  t221 = extract<31:24>(v6392)
  t222 = extract<23:16>(v6392)
  t223 = extract<15:8>(v6392)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a2627e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14118fd11: mov rbp, rsp
    rbp = v2770;

    // 0x14118fd1b: mov r11, r12
    r11 = v2673;

    // 0x14118fd1e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14118fd26: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14118fd51: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14118fdb7: mov r10, rdx
    r10 = v2943;

    // 0x14118fdce: sub rcx, rsi
    rcx = v2967;

    // 0x14118fde5: add rdi, rsi
    rdi = v2997;

    // 0x14118fde8: add rdi, rdx
    rdi = v3005;

    // 0x14118fdfc: mov rdi, r8
    rdi = v2837;

    // 0x14118fe0d: mov rax, rdi
    rax = v3036;

    // 0x14118fe13: mov rcx, rax
    rcx = v3047;

    // 0x14118fe16: mov rax, r8
    rax = v2837;

    // 0x14118fe39: mov rax, rsi
    rax = v3067;

    // 0x14118fe42: add rax, rcx
    rax = v3052;

    // 0x14118fe6e: mov r8, rax
    r8 = v3118;

    // 0x14118fe75: mov r10, rax
    r10 = v3118;

    // 0x14118febc: mov r12, rax
    r12 = v3118;

    // 0x14118fec3: mov r14, rax
    r14 = v3118;

    // 0x14118ff16: mov rdi, qword ptr [r11 + 0xc0]
    rdi = v2390;

    // 0x14118ff1d: mov r15, r11
    r15 = v2792;

    // 0x14118ff51: mov r14, qword ptr [rbp - 0x10]
    r14 = v2796;

    // 0x14118ff5e: mov r11, rsi
    r11 = v3540;

    // 0x14118ff7c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2837;

    // 0x14118ff80: mov rsi, rdx
    rsi = v3599;

    // 0x14118ff83: xor rsi, rax
    rsi = v3597;

    // 0x14118ff8a: mov rcx, rsi
    rcx = v3610;

    // 0x14118ff91: mov r9, rsi
    r9 = v3610;

    // 0x14118ffa5: mov r8, rdx
    r8 = v3599;

    // 0x14118ffa8: mov r12, rdx
    r12 = v3599;

    // 0x14118ffab: xor r8, rdi
    r8 = v3639;

    // 0x14118ffb2: mov rcx, r8
    rcx = v3652;

    // 0x14118ffb9: mov rdx, r8
    rdx = v3652;

    // 0x14118ffdb: mov rsi, r12
    rsi = v3643;

    // 0x14118ffde: xor rsi, rax
    rsi = v3703;

    // 0x14118ffe5: mov rcx, rsi
    rcx = v3714;

    // 0x14118ffec: mov r8, rsi
    r8 = v3714;

    // 0x141190002: add r10, r11
    r10 = v3574;

    // 0x141190041: mov r8, r12
    r8 = v3643;

    // 0x141190044: xor r8, rsi
    r8 = v3825;

    // 0x14119004b: mov rcx, r8
    rcx = v3836;

    // 0x141190052: mov r9, r8
    r9 = v3836;

    // 0x14119008a: mov r8, r12
    r8 = v3643;

    // 0x14119008d: xor r8, rdi
    r8 = v3912;

    // 0x141190094: mov rcx, r8
    rcx = v3923;

    // 0x14119009b: mov r9, r8
    r9 = v3923;

    // 0x1411900ca: mov r10, rcx
    r10 = v3988;

    // 0x1411900de: mov rdi, r12
    rdi = v3643;

    // 0x1411900e1: xor rdi, rsi
    rdi = v4008;

    // 0x1411900e8: mov rcx, rdi
    rcx = v4019;

    // 0x1411900ef: mov rdx, rdi
    rdx = v4019;

    // 0x141190106: mov r9, r12
    r9 = v3643;

    // 0x141190109: xor r9, r8
    r9 = v4055;

    // 0x141190110: mov rcx, r9
    rcx = v4066;

    // 0x141190117: mov rdi, r9
    rdi = v4066;

    // 0x141190139: mov r8, r12
    r8 = v3643;

    // 0x14119013c: xor r8, rsi
    r8 = v4117;

    // 0x141190143: mov rcx, r8
    rcx = v4128;

    // 0x14119014a: mov r9, r8
    r9 = v4128;

    // 0x14119017f: mov r11, r14
    r11 = v3549;

    // 0x141190196: sub rsi, rax
    rsi = v4221;

    // 0x141190199: imul rsi, rdi
    rsi = v4223;

    // 0x1411901b2: mov r10, r12
    r10 = v3643;

    // 0x1411901b5: xor r10, r9
    r10 = v4255;

    // 0x1411901bc: mov rcx, r10
    rcx = v4266;

    // 0x1411901c3: mov r14, r10
    r14 = v4266;

    // 0x1411901f0: mov r14, rcx
    r14 = v4347;

    // 0x1411901fd: mov r9, r12
    r9 = v3643;

    // 0x141190200: xor r9, rdi
    r9 = v4351;

    // 0x141190207: mov rcx, r9
    rcx = v4362;

    // 0x14119020e: mov r10, r9
    r10 = v4362;

    // 0x14119022c: add rsi, rax
    rsi = v4231;

    // 0x141190243: add rax, rsi
    rax = v4429;

    // 0x141190246: mov rdx, qword ptr [r15 + 0x50]
    rdx = v2054;

    // 0x141190254: mov rbx, rdx
    rbx = v4467;

    // 0x141190257: xor rbx, rdi
    rbx = t1;

    // 0x14119025a: imul rbx, rdi
    rbx = t2;

    // 0x14119025e: mov rcx, rbx
    rcx = v4480;

    // 0x141190261: shr rcx, 0x3c
    rcx = t3;

    // 0x141190265: mov r9, rbx
    r9 = v4480;

    // 0x141190268: shr r9, 0x20
    r9 = t4;

    // 0x14119026c: shr r9, cl
    r9 = t5;

    // 0x141190279: mov r14, rdx
    r14 = v4467;

    // 0x14119027c: xor r14, r10
    r14 = t6;

    // 0x14119027f: imul r14, r10
    r14 = t7;

    // 0x141190283: mov rcx, r14
    rcx = v4520;

    // 0x141190286: shr rcx, 0x3c
    rcx = t8;

    // 0x14119028a: mov rsi, r14
    rsi = v4520;

    // 0x14119028d: shr rsi, 0x20
    rsi = t9;

    // 0x141190291: shr rsi, cl
    rsi = t10;

    // 0x141190294: xor r9, rbx
    r9 = t11;

    // 0x141190297: imul r9, rdi
    r9 = t12;

    // 0x14119029b: xor rsi, r14
    rsi = t13;

    // 0x14119029e: imul rsi, r10
    rsi = t14;

    // 0x1411902a2: xor r9, rsi
    r9 = t15;

    // 0x1411902af: xor rdi, r9
    rdi = t16;

    // 0x1411902bc: mov r10, rdx
    r10 = v4467;

    // 0x1411902bf: xor r10, r9
    r10 = t17;

    // 0x1411902c2: imul r10, r9
    r10 = t18;

    // 0x1411902c6: mov rcx, r10
    rcx = v4598;

    // 0x1411902c9: shr rcx, 0x3c
    rcx = t19;

    // 0x1411902cd: mov rbx, r10
    rbx = v4598;

    // 0x1411902d0: shr rbx, 0x20
    rbx = t20;

    // 0x1411902d4: shr rbx, cl
    rbx = t21;

    // 0x1411902d7: xor rbx, r10
    rbx = t22;

    // 0x1411902da: imul rbx, r9
    rbx = t23;

    // 0x1411902de: xor rbx, rsi
    rbx = t24;

    // 0x1411902eb: xor r14, rbx
    r14 = t25;

    // 0x1411902f8: mov r10, rdx
    r10 = v4467;

    // 0x1411902fb: xor r10, r9
    r10 = t26;

    // 0x1411902fe: imul r10, r9
    r10 = t27;

    // 0x141190302: mov rcx, r10
    rcx = v4665;

    // 0x141190305: shr rcx, 0x3c
    rcx = t28;

    // 0x141190309: mov rbx, r10
    rbx = v4665;

    // 0x14119030c: shr rbx, 0x20
    rbx = t29;

    // 0x141190310: shr rbx, cl
    rbx = t30;

    // 0x141190313: or r14, rdi
    r14 = t31;

    // 0x141190316: xor rbx, r10
    rbx = t32;

    // 0x141190319: imul rbx, r9
    rbx = t33;

    // 0x14119031d: xor rbx, rsi
    rbx = t34;

    // 0x14119032a: xor rcx, rbx
    rcx = t35;

    // 0x141190330: mov r8, qword ptr [rbp - 0x48]
    r8 = v2824;

    // 0x141190337: mov r9, rax
    r9 = v4459;

    // 0x141190344: mov rbx, r9
    rbx = v4741;

    // 0x14119034d: or rcx, r14
    rcx = t36;

    // 0x141190350: sete dil
    rdi = t37;

    // 0x141190361: xor rdx, rdi
    rdx = t38;

    // 0x141190364: imul rdx, rdi
    rdx = t39;

    // 0x141190368: mov rcx, rdx
    rcx = v4800;

    // 0x14119036b: shr rcx, 0x3c
    rcx = t40;

    // 0x14119036f: mov r10, rdx
    r10 = v4800;

    // 0x141190372: shr r10, 0x20
    r10 = t41;

    // 0x141190376: shr r10, cl
    r10 = t42;

    // 0x141190379: xor r10, rdx
    r10 = t43;

    // 0x14119037c: imul r10, rdi
    r10 = t44;

    // 0x141190380: xor r10, rsi
    r10 = t45;

    // 0x141190383: sub r10, rax
    r10 = t46;

    // 0x141190386: sub r10, rbx
    r10 = v4847;

    // 0x141190393: add rdx, r10
    rdx = t47;

    // 0x1411903a2: sub r9, rsi
    r9 = v4741;

    // 0x1411903bc: mov r11, r12
    r11 = v3643;

    // 0x1411903bf: xor r12, r15
    r12 = v4908;

    // 0x1411903c6: mov rcx, r12
    rcx = v4919;

    // 0x1411903cd: mov r14, r12
    r14 = v4919;

    // 0x1411903e1: mov r13, r11
    r13 = v4910;

    // 0x1411903e4: xor r13, r10
    r13 = v4948;

    // 0x1411903eb: mov rcx, r13
    rcx = v4959;

    // 0x1411903f2: mov r9, r13
    r9 = v4959;

    // 0x141190424: mov r14, r11
    r14 = v4910;

    // 0x141190427: xor r14, r10
    r14 = v5026;

    // 0x14119042e: mov rcx, r14
    rcx = v5037;

    // 0x141190435: mov r12, r14
    r12 = v5037;

    // 0x141190456: mov r13, qword ptr [rbp - 0x10]
    r13 = v2796;

    // 0x14119045d: mov r14, qword ptr [rbp - 0x18]
    r14 = v2943;

    // 0x141190484: mov r15, r11
    r15 = v4910;

    // 0x141190487: xor r15, r14
    r15 = v5139;

    // 0x14119048e: mov rcx, r15
    rcx = v5150;

    // 0x141190495: mov r12, r15
    r12 = v5150;

    // 0x1411904c7: mov r15, r14
    r15 = v5213;

    // 0x1411904d4: mov r14, r11
    r14 = v4910;

    // 0x1411904d7: xor r14, r10
    r14 = v5222;

    // 0x1411904de: mov rcx, r14
    rcx = v5233;

    // 0x1411904e5: mov r12, r14
    r12 = v5233;

    // 0x1411904fd: mov rcx, r12
    rcx = v5273;

    // 0x141190503: sub rcx, rbx
    rcx = v5293;

    // 0x141190506: sub rcx, rdx
    rcx = v5301;

    // 0x141190509: sub rcx, rdi
    rcx = v5309;

    // 0x141190519: mov r9, qword ptr [rbp - 0x60]
    r9 = v2792;

    // 0x14119051d: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x14119052a: add rax, rsi
    rax = v5350;

    // 0x14119052d: add rax, rdi
    rax = v5358;

    // 0x141190548: add rcx, rdx
    rcx = v5376;

    // 0x141190552: mov rdi, r13
    rdi = v5093;

    // 0x141190559: mov rdx, qword ptr [r9 + 8]
    rdx = v2048;

    // 0x14119055d: mov r10, qword ptr [rbp - 0x38]
    r10 = v3118;

    // 0x141190561: sub rdx, r10
    rdx = v5424;

    // 0x141190564: mov rax, r8
    rax = v4784;

    // 0x141190567: or rax, qword ptr [rbp - 0x70]
    rax = v4749;

    // 0x141190572: mov r8, qword ptr [rbp - 0x20]
    r8 = v4329;

    // 0x141190585: mov rsi, rax
    rsi = v5438;

    // 0x141190588: or rsi, rcx
    rsi = v5479;

    // 0x14119059c: sub rdx, r10
    rdx = v5496;

    // 0x1411905a3: sub rdx, rsi
    rdx = v5503;

    // 0x1411905b3: or r15, qword ptr [rbp - 0x68]
    r15 = v5106;

    // 0x1411905bb: add rsi, rdi
    rsi = v5511;

    // 0x1411905cf: mov rsi, qword ptr [r9 + 0x30]
    rsi = v2050;

    // 0x1411905d3: sub rdx, rsi
    rdx = t48;

    // 0x1411905e0: add r8, rdx
    r8 = t49;

    // 0x1411905e7: add r8, rsi
    r8 = v5570;

    // 0x1411905ee: mov rsi, qword ptr [r9 + 0x88]
    rsi = v2058;

    // 0x1411905f5: mov rdx, qword ptr [r9 + 0xe8]
    rdx = v2051;

    // 0x1411905fc: mov r12, r9
    r12 = v5335;

    // 0x1411905ff: sub rsi, rdx
    rsi = t50;

    // 0x14119060a: add rsi, rdx
    rsi = v5615;

    // 0x141190611: or rax, r15
    rax = v5531;

    // 0x141190614: or rax, rcx
    rax = v5479;

    // 0x141190617: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3540;

    // 0x141190622: add r11, rcx
    r11 = v5675;

    // 0x141190629: mov r14, qword ptr [r9 + 0x100]
    r14 = v2055;

    // 0x14119063a: mov rax, r14
    rax = v5708;

    // 0x14119063d: imul rax, r10
    rax = t51;

    // 0x141190641: mov r11, qword ptr [rbp - 0x88]
    r11 = v3988;

    // 0x141190648: or r11, qword ptr [rbp - 0x80]
    r11 = v4208;

    // 0x14119064c: or r11, qword ptr [rbp - 0x78]
    r11 = v5720;

    // 0x141190650: imul r11, r14
    r11 = v5708;

    // 0x141190658: imul rcx, r11
    rcx = t52;

    // 0x14119066a: imul r11, rbx
    r11 = t53;

    // 0x14119066e: add r11, rax
    r11 = t54;

    // 0x141190675: imul rax, r14
    rax = t55;

    // 0x141190679: add rax, rcx
    rax = t56;

    // 0x1411906af: mov rdx, rsi
    rdx = v5794;

    // 0x1411906c0: mov rdi, rsi
    rdi = v5794;

    // 0x1411906d7: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x1411906e6: mov r15, qword ptr [r12 + 0x170]
    r15 = v2049;

    // 0x1411906ff: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3013;

    // 0x141190706: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3758;

    // 0x141190733: mov rcx, rsi
    rcx = v5794;

    // 0x141190761: mov r15, qword ptr [rbp - 0x60]
    r15 = v2792;

    // 0x141190765: mov r13, qword ptr [rbp - 0xa8]
    r13 = v5399;

    // 0x14119076f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5542;

    // 0x141190777: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5594;

    // 0x14119077f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5642;

    // 0x14119078a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5689;

    // 0x1411907b9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5775;

    // 0x1411907c0: add r10, rcx
    r10 = t57;

    // 0x1411907c3: add rax, rcx
    rax = t58;

    // 0x1411907c6: imul rbx, r14
    rbx = t59;

    // 0x1411907ca: add rbx, qword ptr [rbp - 0x30]
    rbx = t60;

    // 0x1411907ce: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4749;

    // 0x1411907d6: add r11, r10
    r11 = v5761;

    // 0x1411907d9: sub rax, r10
    rax = v6246;

    // 0x1411907dc: sub rbx, r10
    rbx = v6258;

    // 0x1411907df: mov r12, qword ptr [rbp - 0x48]
    r12 = v4784;

    // 0x1411907e7: add r11, rax
    r11 = v6272;

    // 0x1411907ea: sub rbx, rax
    rbx = v6288;

    // 0x1411907ed: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5531;

    // 0x1411907f5: add rbx, r11
    rbx = v6302;

    // 0x1411907ff: mov rax, qword ptr [rbp - 0x58]
    rax = v2837;

    // 0x141190803: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5924;

    // 0x14119080a: sub rax, rdx
    rax = t61;

    // 0x141190811: add rax, rdx
    rax = v6345;

    // 0x14119081b: mov rax, qword ptr [rbp - 0xa0]
    rax = v5937;

    // 0x141190822: sub r14, rax
    r14 = t62;

    // 0x141190829: add r14, rax
    r14 = v6378;

    // 0x14119083d: mov r10, qword ptr [rbp - 0x88]
    r10 = v3988;

    // 0x141190852: add rax, rcx
    rax = v6419;

    // 0x141190855: imul rax, qword ptr [rbp - 0x80]
    rax = v6421;

    // 0x14119086f: sub rcx, rdx
    rcx = v6433;

    // 0x141190872: mov rdi, rcx
    rdi = v6455;

    // 0x141190895: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3777;

    // 0x1411908a3: imul r8, rsi
    r8 = v6500;

    // 0x1411908a7: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3482;

    // 0x1411908ae: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5273;

    // 0x1411908bb: mov rbx, rsi
    rbx = v6534;

    // 0x1411908e2: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5220;

    // 0x1411908ed: add r8, rsi
    r8 = v6572;

    // 0x141190905: sub rcx, rdi
    rcx = v6455;

    // 0x141190919: sub rcx, r8
    rcx = v6611;

    // 0x14119092e: sub rcx, r9
    rcx = v6633;

    // 0x141190942: add rsi, r11
    rsi = v6514;

    // 0x141190948: add rsi, rdx
    rsi = v6685;

    // 0x14119094b: add rsi, rdi
    rsi = v6693;

    // 0x14119094e: add rsi, r8
    rsi = v6701;

    // 0x141190951: add rsi, r9
    rsi = v6709;

    // 0x141190954: add rsi, r10
    rsi = v6717;

    // 0x141190967: mov r12, r15
    r12 = v6118;

    // 0x141190971: pop rbp
    rbp = v2057;

    // 0x1404663d7: mov rsp, r12
    rsp = v6751;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6133;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6146;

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
    r9 = v6159;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6172;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6324;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6359;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6392;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404663e7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t63;
    *(uint8_t*)0x7fff001fee4e = t64;
    *(uint8_t*)0x7fff001fee4d = t65;
    *(uint8_t*)0x7fff001fee4c = t66;
    *(uint8_t*)0x7fff001fee4b = t67;
    *(uint8_t*)0x7fff001fee4a = t68;
    *(uint8_t*)0x7fff001fee49 = t69;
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
    *(uint8_t*)0x7fff001fee77 = t70;
    *(uint8_t*)0x7fff001fee76 = t71;
    *(uint8_t*)0x7fff001fee75 = t72;
    *(uint8_t*)0x7fff001fee74 = t73;
    *(uint8_t*)0x7fff001fee73 = t74;
    *(uint8_t*)0x7fff001fee72 = t75;
    *(uint8_t*)0x7fff001fee71 = t76;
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
    *(uint8_t*)0x7fff001fee97 = t77;
    *(uint8_t*)0x7fff001fee96 = t78;
    *(uint8_t*)0x7fff001fee95 = t79;
    *(uint8_t*)0x7fff001fee94 = t80;
    *(uint8_t*)0x7fff001fee93 = t81;
    *(uint8_t*)0x7fff001fee92 = t82;
    *(uint8_t*)0x7fff001fee91 = t83;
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
    *(uint8_t*)0x7fff001feecf = t84;
    *(uint8_t*)0x7fff001feece = t85;
    *(uint8_t*)0x7fff001feecd = t86;
    *(uint8_t*)0x7fff001feecc = t87;
    *(uint8_t*)0x7fff001feecb = t88;
    *(uint8_t*)0x7fff001feeca = t89;
    *(uint8_t*)0x7fff001feec9 = t90;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t91;
    *(uint8_t*)0x7fff001fee26 = t92;
    *(uint8_t*)0x7fff001fee25 = t93;
    *(uint8_t*)0x7fff001fee24 = t94;
    *(uint8_t*)0x7fff001fee23 = t95;
    *(uint8_t*)0x7fff001fee22 = t96;
    *(uint8_t*)0x7fff001fee21 = t97;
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
    *(uint8_t*)0x7fff001fef2f = t98;
    *(uint8_t*)0x7fff001fef2e = t99;
    *(uint8_t*)0x7fff001fef2d = t100;
    *(uint8_t*)0x7fff001fef2c = t101;
    *(uint8_t*)0x7fff001fef2b = t102;
    *(uint8_t*)0x7fff001fef2a = t103;
    *(uint8_t*)0x7fff001fef29 = t104;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t105;
    *(uint8_t*)0x7fff001fef3e = t106;
    *(uint8_t*)0x7fff001fef3d = t107;
    *(uint8_t*)0x7fff001fef3c = t108;
    *(uint8_t*)0x7fff001fef3b = t109;
    *(uint8_t*)0x7fff001fef3a = t110;
    *(uint8_t*)0x7fff001fef39 = t111;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t112;
    *(uint8_t*)0x7fff001fef46 = t113;
    *(uint8_t*)0x7fff001fef45 = t114;
    *(uint8_t*)0x7fff001fef44 = t115;
    *(uint8_t*)0x7fff001fef43 = t116;
    *(uint8_t*)0x7fff001fef42 = t117;
    *(uint8_t*)0x7fff001fef41 = t118;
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
    *(uint8_t*)0x7fff001fef67 = t119;
    *(uint8_t*)0x7fff001fef66 = t120;
    *(uint8_t*)0x7fff001fef65 = t121;
    *(uint8_t*)0x7fff001fef64 = t122;
    *(uint8_t*)0x7fff001fef63 = t123;
    *(uint8_t*)0x7fff001fef62 = t124;
    *(uint8_t*)0x7fff001fef61 = t125;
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
    *(uint8_t*)0x7fff001fef97 = t126;
    *(uint8_t*)0x7fff001fef96 = t127;
    *(uint8_t*)0x7fff001fef95 = t128;
    *(uint8_t*)0x7fff001fef94 = t129;
    *(uint8_t*)0x7fff001fef93 = t130;
    *(uint8_t*)0x7fff001fef92 = t131;
    *(uint8_t*)0x7fff001fef91 = t132;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t133;
    *(uint8_t*)0x7fff001fef9e = t134;
    *(uint8_t*)0x7fff001fef9d = t135;
    *(uint8_t*)0x7fff001fef9c = t136;
    *(uint8_t*)0x7fff001fef9b = t137;
    *(uint8_t*)0x7fff001fef9a = t138;
    *(uint8_t*)0x7fff001fef99 = t139;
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
    *(uint8_t*)0x7fff001fefb7 = t140;
    *(uint8_t*)0x7fff001fefb6 = t141;
    *(uint8_t*)0x7fff001fefb5 = t142;
    *(uint8_t*)0x7fff001fefb4 = t143;
    *(uint8_t*)0x7fff001fefb3 = t144;
    *(uint8_t*)0x7fff001fefb2 = t145;
    *(uint8_t*)0x7fff001fefb1 = t146;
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

    // 0x140499207: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a2628f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a262a0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14118fd10: push rbp
    *(uint8_t*)0x7fff001fee37 = t119;
    *(uint8_t*)0x7fff001fee36 = t120;
    *(uint8_t*)0x7fff001fee35 = t121;
    *(uint8_t*)0x7fff001fee34 = t122;
    *(uint8_t*)0x7fff001fee33 = t123;
    *(uint8_t*)0x7fff001fee32 = t124;
    *(uint8_t*)0x7fff001fee31 = t125;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14118fd47: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd6878a3d5ff20e44;

    // 0x14118fd4d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2824;

    // 0x14118fd65: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4b7faf2a581f8be;

    // 0x14118fd75: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4b7faf2a581f8bd;

    // 0x14118fdad: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2796;

    // 0x14118fdb1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x89a0456eeed88e44;

    // 0x14118fdba: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2943;

    // 0x14118fdeb: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x67;
    *(uint8_t*)0x7fff001fed66 = 0xf4;
    *(uint8_t*)0x7fff001fed65 = 0xe8;
    *(uint8_t*)0x7fff001fed64 = 0xc;
    *(uint8_t*)0x7fff001fed63 = 0x81;
    *(uint8_t*)0x7fff001fed62 = 0x53;
    *(uint8_t*)0x7fff001fed61 = 0xfd;
    *(uint64_t*)0x7fff001fed60 = v3013;

    // 0x14118fe19: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2837;

    // 0x14118fe86: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14118fe8e: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14118febf: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3118;

    // 0x14118feda: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14118fee9: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14118fef9: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14118ff07: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14118ff20: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x14118ff24: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3482;

    // 0x14118ff61: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3540;

    // 0x141190005: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0xbf;
    *(uint8_t*)0x7fff001fed76 = 0xe3;
    *(uint8_t*)0x7fff001fed75 = 0x8f;
    *(uint8_t*)0x7fff001fed74 = 0x90;
    *(uint8_t*)0x7fff001fed73 = 0xfb;
    *(uint8_t*)0x7fff001fed72 = 0x8c;
    *(uint8_t*)0x7fff001fed71 = 0x6d;
    *(uint64_t*)0x7fff001fed70 = v3758;

    // 0x14119000f: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0xd9;
    *(uint8_t*)0x7fff001fed6e = 0xb5;
    *(uint8_t*)0x7fff001fed6d = 0x77;
    *(uint8_t*)0x7fff001fed6c = 0x3f;
    *(uint8_t*)0x7fff001fed6b = 0x41;
    *(uint8_t*)0x7fff001fed6a = 0x8b;
    *(uint8_t*)0x7fff001fed69 = 0x45;
    *(uint64_t*)0x7fff001fed68 = v3777;

    // 0x141190033: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141190073: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1411900b9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb8df818dd678b862;

    // 0x1411900c4: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1411900cd: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3988;

    // 0x141190188: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4208;

    // 0x1411901a0: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4235;

    // 0x1411901e9: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4329;

    // 0x14119021e: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4393;

    // 0x141190340: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4749;

    // 0x14119039a: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4784;

    // 0x141190468: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5106;

    // 0x1411904b3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb0ee7bd83e6a74bd;

    // 0x1411904f9: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0xa4;
    *(uint8_t*)0x7fff001fee1e = 0xaa;
    *(uint8_t*)0x7fff001fee1d = 0x13;
    *(uint8_t*)0x7fff001fee1c = 0x8d;
    *(uint8_t*)0x7fff001fee1b = 0xee;
    *(uint8_t*)0x7fff001fee1a = 0x2b;
    *(uint8_t*)0x7fff001fee19 = 0x23;
    *(uint64_t*)0x7fff001fee18 = v5273;

    // 0x141190520: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x6b;
    *(uint8_t*)0x7fff001fed7e = 0x96;
    *(uint8_t*)0x7fff001fed7d = 0x73;
    *(uint8_t*)0x7fff001fed7c = 0xd3;
    *(uint8_t*)0x7fff001fed7b = 0x5b;
    *(uint8_t*)0x7fff001fed7a = 0xf9;
    *(uint8_t*)0x7fff001fed79 = 0xa9;
    *(uint64_t*)0x7fff001fed78 = v5337;

    // 0x14119053d: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5220;

    // 0x14119054b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xf7;
    *(uint8_t*)0x7fff001fed8e = 0x34;
    *(uint8_t*)0x7fff001fed8d = 0xdf;
    *(uint8_t*)0x7fff001fed8c = 0xd0;
    *(uint8_t*)0x7fff001fed8b = 0x3a;
    *(uint8_t*)0x7fff001fed8a = 0x79;
    *(uint8_t*)0x7fff001fed89 = 0xe1;
    *(uint64_t*)0x7fff001fed88 = v5399;

    // 0x1411905be: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5542;

    // 0x1411905ea: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t147;
    *(uint8_t*)0x7fff001fee26 = t148;
    *(uint8_t*)0x7fff001fee25 = t149;
    *(uint8_t*)0x7fff001fee24 = t150;
    *(uint8_t*)0x7fff001fee23 = t151;
    *(uint8_t*)0x7fff001fee22 = t152;
    *(uint8_t*)0x7fff001fee21 = t153;
    *(uint64_t*)0x7fff001fee20 = v5594;

    // 0x141190602: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5531;

    // 0x14119060d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t154;
    *(uint8_t*)0x7fff001fee0e = t155;
    *(uint8_t*)0x7fff001fee0d = t156;
    *(uint8_t*)0x7fff001fee0c = t157;
    *(uint8_t*)0x7fff001fee0b = t158;
    *(uint8_t*)0x7fff001fee0a = t159;
    *(uint8_t*)0x7fff001fee09 = t160;
    *(uint64_t*)0x7fff001fee08 = v5642;

    // 0x141190625: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0xbf;
    *(uint8_t*)0x7fff001fee16 = 0xe3;
    *(uint8_t*)0x7fff001fee15 = 0x8f;
    *(uint8_t*)0x7fff001fee14 = 0x90;
    *(uint8_t*)0x7fff001fee13 = 0xfb;
    *(uint8_t*)0x7fff001fee12 = 0x8c;
    *(uint8_t*)0x7fff001fee11 = 0x6d;
    *(uint64_t*)0x7fff001fee10 = v5689;

    // 0x14119065c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t161;
    *(uint8_t*)0x7fff001fee06 = t162;
    *(uint8_t*)0x7fff001fee05 = t163;
    *(uint8_t*)0x7fff001fee04 = t164;
    *(uint8_t*)0x7fff001fee03 = t165;
    *(uint8_t*)0x7fff001fee02 = t166;
    *(uint8_t*)0x7fff001fee01 = t167;
    *(uint64_t*)0x7fff001fee00 = v5740;

    // 0x14119067c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t168;
    *(uint8_t*)0x7fff001fed9e = t169;
    *(uint8_t*)0x7fff001fed9d = t170;
    *(uint8_t*)0x7fff001fed9c = t171;
    *(uint8_t*)0x7fff001fed9b = t172;
    *(uint8_t*)0x7fff001fed9a = t173;
    *(uint8_t*)0x7fff001fed99 = t174;
    *(uint64_t*)0x7fff001fed98 = v5775;

    // 0x1411906bc: mov dword ptr [rbp - 0x4c], r8d
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x60;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x600000;

    // 0x1411906d0: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x1411906df: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t175;
    *(uint8_t*)0x7fff001feda6 = t176;
    *(uint8_t*)0x7fff001feda5 = t177;
    *(uint8_t*)0x7fff001feda4 = t178;
    *(uint8_t*)0x7fff001feda3 = t179;
    *(uint8_t*)0x7fff001feda2 = t180;
    *(uint8_t*)0x7fff001feda1 = t181;
    *(uint64_t*)0x7fff001feda0 = v5924;

    // 0x1411906ee: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t182;
    *(uint8_t*)0x7fff001fed96 = t183;
    *(uint8_t*)0x7fff001fed95 = t184;
    *(uint8_t*)0x7fff001fed94 = t185;
    *(uint8_t*)0x7fff001fed93 = t186;
    *(uint8_t*)0x7fff001fed92 = t187;
    *(uint8_t*)0x7fff001fed91 = t188;
    *(uint64_t*)0x7fff001fed90 = v5937;

    // 0x14119070d: mov qword ptr [r13 + r12], r15
    *(uint8_t*)0x7fff001ff00f = 0xbf;
    *(uint8_t*)0x7fff001ff00e = 0xe3;
    *(uint8_t*)0x7fff001ff00d = 0x8f;
    *(uint8_t*)0x7fff001ff00c = 0x90;
    *(uint8_t*)0x7fff001ff00b = 0xfb;
    *(uint8_t*)0x7fff001ff00a = 0x8c;
    *(uint8_t*)0x7fff001ff009 = 0x6d;
    *(uint64_t*)0x7fff001ff008 = v5954;

    // 0x141190712: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x59c5b0;

    // 0x141190753: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14119075e: cmp edx, dword ptr [rbp - 0x4c]
    *(bytes<0>*)<sym> = 0x12fce;

    // 0x14119076c: mov qword ptr [r15], r13
    *(uint8_t*)0x7fff001fee47 = 0xf7;
    *(uint8_t*)0x7fff001fee46 = 0x34;
    *(uint8_t*)0x7fff001fee45 = 0xdf;
    *(uint8_t*)0x7fff001fee44 = 0xd0;
    *(uint8_t*)0x7fff001fee43 = 0x3a;
    *(uint8_t*)0x7fff001fee42 = 0x79;
    *(uint8_t*)0x7fff001fee41 = 0xe1;
    *(uint64_t*)0x7fff001fee40 = v6120;

    // 0x141190773: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6133;

    // 0x14119077b: mov qword ptr [r15 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t189;
    *(uint8_t*)0x7fff001fee76 = t190;
    *(uint8_t*)0x7fff001fee75 = t191;
    *(uint8_t*)0x7fff001fee74 = t192;
    *(uint8_t*)0x7fff001fee73 = t193;
    *(uint8_t*)0x7fff001fee72 = t194;
    *(uint8_t*)0x7fff001fee71 = t195;
    *(uint64_t*)0x7fff001fee70 = v6146;

    // 0x141190783: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t196;
    *(uint8_t*)0x7fff001fef2e = t197;
    *(uint8_t*)0x7fff001fef2d = t198;
    *(uint8_t*)0x7fff001fef2c = t199;
    *(uint8_t*)0x7fff001fef2b = t200;
    *(uint8_t*)0x7fff001fef2a = t201;
    *(uint8_t*)0x7fff001fef29 = t202;
    *(uint64_t*)0x7fff001fef28 = v6159;

    // 0x14119078e: mov qword ptr [r15 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0xbf;
    *(uint8_t*)0x7fff001fef36 = 0xe3;
    *(uint8_t*)0x7fff001fef35 = 0x8f;
    *(uint8_t*)0x7fff001fef34 = 0x90;
    *(uint8_t*)0x7fff001fef33 = 0xfb;
    *(uint8_t*)0x7fff001fef32 = 0x8c;
    *(uint8_t*)0x7fff001fef31 = 0x6d;
    *(uint64_t*)0x7fff001fef30 = v6172;

    // 0x1411907f8: mov qword ptr [r15 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t203;
    *(uint8_t*)0x7fff001fef46 = t204;
    *(uint8_t*)0x7fff001fef45 = t205;
    *(uint8_t*)0x7fff001fef44 = t206;
    *(uint8_t*)0x7fff001fef43 = t207;
    *(uint8_t*)0x7fff001fef42 = t208;
    *(uint8_t*)0x7fff001fef41 = t209;
    *(uint64_t*)0x7fff001fef40 = v6324;

    // 0x141190814: mov qword ptr [r15 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t210;
    *(uint8_t*)0x7fff001fef9e = t211;
    *(uint8_t*)0x7fff001fef9d = t212;
    *(uint8_t*)0x7fff001fef9c = t213;
    *(uint8_t*)0x7fff001fef9b = t214;
    *(uint8_t*)0x7fff001fef9a = t215;
    *(uint8_t*)0x7fff001fef99 = t216;
    *(uint64_t*)0x7fff001fef98 = v6359;

    // 0x14119082c: mov qword ptr [r15 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t217;
    *(uint8_t*)0x7fff001fefb6 = t218;
    *(uint8_t*)0x7fff001fefb5 = t219;
    *(uint8_t*)0x7fff001fefb4 = t220;
    *(uint8_t*)0x7fff001fefb3 = t221;
    *(uint8_t*)0x7fff001fefb2 = t222;
    *(uint8_t*)0x7fff001fefb1 = t223;
    *(uint64_t*)0x7fff001fefb0 = v6392;

    // 0x1411908f0: mov qword ptr [r15 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = 0x69;
    *(uint8_t*)0x7fff001fefde = 0xcc;
    *(uint8_t*)0x7fff001fefdd = 0xfd;
    *(uint8_t*)0x7fff001fefdc = 0x55;
    *(uint8_t*)0x7fff001fefdb = 0x8;
    *(uint8_t*)0x7fff001fefda = 0xf;
    *(uint8_t*)0x7fff001fefd9 = 0x68;
    *(uint64_t*)0x7fff001fefd8 = v6586;

    // 0x1404663da: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x63;
    *(uint64_t*)0x7fff001fee38 = 0x1404663df;

    // 0x1404663e7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x63;
    *(uint64_t*)0x7fff001feff8 = 0x1404663eb;

    // 0xbfe38f90fb8c8653: add byte ptr [rax], al
    *(uint8_t*)0xbfe38f90fb8c6dd7 = 0xe9;
```
