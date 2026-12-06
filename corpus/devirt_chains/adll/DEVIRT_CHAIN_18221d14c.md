# Devirtualized pseudocode — chain adll_18221d14c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221d14c` |
| seed | `0xd2a6e3d4dea45bdf` |
| insns_emulated | `876` |
| expected_insns | `785` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 782 |
| raw mem_writes | 1054 |
| stmts after lifting | 1836 |
| constant-only writes before fold | 1199 |
| constant-only writes after fold  | 1199 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 551 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x777d0f12486061df
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2897 - v2824)
    t2 = (v3097 - v2805)
    t3 = (v2895 - v2822)
    t4 = (v3524 - v3551)
    t5 = (v3566 + v3558)
    t6 = (v3551 + v2822)
    t7 = (v4394 ^ v4390)
    t8 = (v4396 * v4390)
    t9 = (v4407 >> 0x3c)
   t10 = (v4416 >> 0x20)
   t11 = (v4418 >> (zext<64>(extract<7:0>(v4409)) & 0x3f))
   t12 = (v4425 ^ v4403)
   t13 = (v4444 * v4390)
   t14 = (v4457 ^ v4455)
   t15 = (v4461 * v4455)
   t16 = (v4472 >> 0x3c)
   t17 = (v4481 >> 0x20)
   t18 = (v4483 >> (zext<64>(extract<7:0>(v4474)) & 0x3f))
   t19 = (v4490 ^ v4468)
   t20 = (v4497 * v4455)
   t21 = (v4504 ^ v4451)
   t22 = (v4517 ^ v4515)
   t23 = (v4519 * v4515)
   t24 = (v4530 >> 0x3c)
   t25 = (v4539 >> 0x20)
   t26 = (v4541 >> (zext<64>(extract<7:0>(v4532)) & 0x3f))
   t27 = (v4555 ^ v4508)
   t28 = (v4548 ^ v4526)
   t29 = (v4564 * v4515)
   t30 = (v4571 ^ v4451)
   t31 = (v4582 ^ v4575)
   t32 = (v4584 | v4557)
   t33 = concat(0x0, ((v4634 == 1) ? 0x1 : 0x0))
   t34 = (v4647 ^ v4645)
   t35 = (v4649 * v4645)
   t36 = (v4660 >> 0x3c)
   t37 = (v4669 >> 0x20)
   t38 = (v4671 >> (zext<64>(extract<7:0>(v4662)) & 0x3f))
   t39 = (v4678 ^ v4656)
   t40 = (v4685 * v4645)
   t41 = (v4692 ^ v4451)
   t42 = concat(0x0, ((v4711 == 1) ? 0x1 : 0x0))
   t43 = (v4739 ^ v4737)
   t44 = (v4741 * v4737)
   t45 = (v4752 >> 0x3c)
   t46 = (v4761 >> 0x20)
   t47 = (v4763 >> (zext<64>(extract<7:0>(v4754)) & 0x3f))
   t48 = (v4770 ^ v4748)
   t49 = (v4777 * v4737)
   t50 = (v4784 ^ v4451)
   t51 = (v4824 + v4816)
   t52 = (v5197 - v2807)
   t53 = (v5412 - v5414)
   t54 = (v5428 + v5416)
   t55 = (v5454 + v5446)
   t56 = (v5562 - v5414)
   t57 = (v5580 + v5572)
   t58 = (v5759 + v5789)
   t59 = (v5823 + v5815)
   t60 = (v5898 - v5880)
   t61 = (v6018 - v6020)
   t62 = (v5972 + v6022)
   t63 = (v5991 + v6022)
   t64 = (v6022 + v6010)
   t65 = (v6352 - v6322)
   t66 = (v6374 + v6372)
   t67 = (v6477 - v6479)
   t68 = (v6497 - v6479)
   t69 = (v6654 + v4788)
   t70 = extract<63:56>(v2056)
   t71 = extract<55:48>(v2056)
   t72 = extract<47:40>(v2056)
   t73 = extract<39:32>(v2056)
   t74 = extract<31:24>(v2056)
   t75 = extract<23:16>(v2056)
   t76 = extract<15:8>(v2056)
   t77 = extract<63:56>(v2055)
   t78 = extract<55:48>(v2055)
   t79 = extract<47:40>(v2055)
   t80 = extract<39:32>(v2055)
   t81 = extract<31:24>(v2055)
   t82 = extract<23:16>(v2055)
   t83 = extract<15:8>(v2055)
   t84 = extract<63:56>(v2049)
   t85 = extract<55:48>(v2049)
   t86 = extract<47:40>(v2049)
   t87 = extract<39:32>(v2049)
   t88 = extract<31:24>(v2049)
   t89 = extract<23:16>(v2049)
   t90 = extract<15:8>(v2049)
   t91 = extract<63:56>(v2053)
   t92 = extract<55:48>(v2053)
   t93 = extract<47:40>(v2053)
   t94 = extract<39:32>(v2053)
   t95 = extract<31:24>(v2053)
   t96 = extract<23:16>(v2053)
   t97 = extract<15:8>(v2053)
   t98 = extract<63:56>(v2054)
   t99 = extract<55:48>(v2054)
  t100 = extract<47:40>(v2054)
  t101 = extract<39:32>(v2054)
  t102 = extract<31:24>(v2054)
  t103 = extract<23:16>(v2054)
  t104 = extract<15:8>(v2054)
  t105 = extract<63:56>(v2050)
  t106 = extract<55:48>(v2050)
  t107 = extract<47:40>(v2050)
  t108 = extract<39:32>(v2050)
  t109 = extract<31:24>(v2050)
  t110 = extract<23:16>(v2050)
  t111 = extract<15:8>(v2050)
  t112 = extract<63:56>(v2059)
  t113 = extract<55:48>(v2059)
  t114 = extract<47:40>(v2059)
  t115 = extract<39:32>(v2059)
  t116 = extract<31:24>(v2059)
  t117 = extract<23:16>(v2059)
  t118 = extract<15:8>(v2059)
  t119 = extract<63:56>(v2058)
  t120 = extract<55:48>(v2058)
  t121 = extract<47:40>(v2058)
  t122 = extract<39:32>(v2058)
  t123 = extract<31:24>(v2058)
  t124 = extract<23:16>(v2058)
  t125 = extract<15:8>(v2058)
  t126 = extract<63:56>(v2057)
  t127 = extract<55:48>(v2057)
  t128 = extract<47:40>(v2057)
  t129 = extract<39:32>(v2057)
  t130 = extract<31:24>(v2057)
  t131 = extract<23:16>(v2057)
  t132 = extract<15:8>(v2057)
  t133 = extract<63:56>(v2048)
  t134 = extract<55:48>(v2048)
  t135 = extract<47:40>(v2048)
  t136 = extract<39:32>(v2048)
  t137 = extract<31:24>(v2048)
  t138 = extract<23:16>(v2048)
  t139 = extract<15:8>(v2048)
  t140 = extract<63:56>(v2051)
  t141 = extract<55:48>(v2051)
  t142 = extract<47:40>(v2051)
  t143 = extract<39:32>(v2051)
  t144 = extract<31:24>(v2051)
  t145 = extract<23:16>(v2051)
  t146 = extract<15:8>(v2051)
  t147 = extract<63:56>(v2809)
  t148 = extract<55:48>(v2809)
  t149 = extract<47:40>(v2809)
  t150 = extract<39:32>(v2809)
  t151 = extract<31:24>(v2809)
  t152 = extract<23:16>(v2809)
  t153 = extract<15:8>(v2809)
  t154 = extract<63:56>(v2824)
  t155 = extract<55:48>(v2824)
  t156 = extract<47:40>(v2824)
  t157 = extract<39:32>(v2824)
  t158 = extract<31:24>(v2824)
  t159 = extract<23:16>(v2824)
  t160 = extract<15:8>(v2824)
  t161 = extract<63:56>(v2837)
  t162 = extract<55:48>(v2837)
  t163 = extract<47:40>(v2837)
  t164 = extract<39:32>(v2837)
  t165 = extract<31:24>(v2837)
  t166 = extract<23:16>(v2837)
  t167 = extract<15:8>(v2837)
  t168 = extract<63:56>(v2850)
  t169 = extract<55:48>(v2850)
  t170 = extract<47:40>(v2850)
  t171 = extract<39:32>(v2850)
  t172 = extract<31:24>(v2850)
  t173 = extract<23:16>(v2850)
  t174 = extract<15:8>(v2850)
  t175 = extract<63:56>(v2911)
  t176 = extract<55:48>(v2911)
  t177 = extract<47:40>(v2911)
  t178 = extract<39:32>(v2911)
  t179 = extract<31:24>(v2911)
  t180 = extract<23:16>(v2911)
  t181 = extract<15:8>(v2911)
  t182 = extract<63:56>(v2937)
  t183 = extract<55:48>(v2937)
  t184 = extract<47:40>(v2937)
  t185 = extract<39:32>(v2937)
  t186 = extract<31:24>(v2937)
  t187 = extract<23:16>(v2937)
  t188 = extract<15:8>(v2937)
  t189 = extract<63:56>(v2950)
  t190 = extract<55:48>(v2950)
  t191 = extract<47:40>(v2950)
  t192 = extract<39:32>(v2950)
  t193 = extract<31:24>(v2950)
  t194 = extract<23:16>(v2950)
  t195 = extract<15:8>(v2950)
  t196 = extract<63:56>(v2805)
  t197 = extract<55:48>(v2805)
  t198 = extract<47:40>(v2805)
  t199 = extract<39:32>(v2805)
  t200 = extract<31:24>(v2805)
  t201 = extract<23:16>(v2805)
  t202 = extract<15:8>(v2805)
  t203 = extract<63:56>(v2822)
  t204 = extract<55:48>(v2822)
  t205 = extract<47:40>(v2822)
  t206 = extract<39:32>(v2822)
  t207 = extract<31:24>(v2822)
  t208 = extract<23:16>(v2822)
  t209 = extract<15:8>(v2822)
  t210 = (v4696 - v4703)
  t211 = extract<63:56>(v4788)
  t212 = extract<55:48>(v4788)
  t213 = extract<47:40>(v4788)
  t214 = extract<39:32>(v4788)
  t215 = extract<31:24>(v4788)
  t216 = extract<23:16>(v4788)
  t217 = extract<15:8>(v4788)
  t218 = extract<63:56>(v5837)
  t219 = extract<55:48>(v5837)
  t220 = extract<47:40>(v5837)
  t221 = extract<39:32>(v5837)
  t222 = extract<31:24>(v5837)
  t223 = extract<23:16>(v5837)
  t224 = extract<15:8>(v5837)
  t225 = extract<63:56>(v6124)
  t226 = extract<55:48>(v6124)
  t227 = extract<47:40>(v6124)
  t228 = extract<39:32>(v6124)
  t229 = extract<31:24>(v6124)
  t230 = extract<23:16>(v6124)
  t231 = extract<15:8>(v6124)
  t232 = extract<63:56>(v6662)
  t233 = extract<55:48>(v6662)
  t234 = extract<47:40>(v6662)
  t235 = extract<39:32>(v6662)
  t236 = extract<31:24>(v6662)
  t237 = extract<23:16>(v6662)
  t238 = extract<15:8>(v6662)
  t239 = extract<63:56>(v6831)
  t240 = extract<55:48>(v6831)
  t241 = extract<47:40>(v6831)
  t242 = extract<39:32>(v6831)
  t243 = extract<31:24>(v6831)
  t244 = extract<23:16>(v6831)
  t245 = extract<15:8>(v6831)
  t246 = extract<63:56>(v6821)
  t247 = extract<55:48>(v6821)
  t248 = extract<47:40>(v6821)
  t249 = extract<39:32>(v6821)
  t250 = extract<31:24>(v6821)
  t251 = extract<23:16>(v6821)
  t252 = extract<15:8>(v6821)
  t253 = extract<63:56>(v6787)
  t254 = extract<55:48>(v6787)
  t255 = extract<47:40>(v6787)
  t256 = extract<39:32>(v6787)
  t257 = extract<31:24>(v6787)
  t258 = extract<23:16>(v6787)
  t259 = extract<15:8>(v6787)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x18228e637: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x182256dde: mov rbp, rsp
    rbp = v2770;

    // 0x182256de8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x182256df0: mov rbx, qword ptr [r12 + 8]
    rbx = v2056;

    // 0x182256dfa: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x182256e06: mov r14, qword ptr [r12 + 0x38]
    r14 = v2053;

    // 0x182256e0b: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x182256e17: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x182256e23: mov rax, qword ptr [r12 + 0xd8]
    rax = v2059;

    // 0x182256e36: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x182256e57: mov rax, rcx
    rax = v2895;

    // 0x182256e5a: sub rax, rdi
    rax = t1;

    // 0x182256e61: mov rsi, qword ptr [r12 + 0x130]
    rsi = v2057;

    // 0x182256e6d: mov rsi, qword ptr [r12 + 0x148]
    rsi = v2484;

    // 0x182256e7c: mov rsi, qword ptr [r12 + 0x160]
    rsi = v2048;

    // 0x182256e8b: mov rsi, qword ptr [r12 + 0x168]
    rsi = v2051;

    // 0x182256e9a: mov r11, qword ptr [r12 + 0x188]
    r11 = v2598;

    // 0x182256ea2: mov r9, qword ptr [r12 + 0x190]
    r9 = v2652;

    // 0x182256eb8: mov rdi, rax
    rdi = v2967;

    // 0x182256ed3: or rax, r8
    rax = v2982;

    // 0x182256ef3: mov rsi, rcx
    rsi = v2895;

    // 0x182256f1b: mov rax, rcx
    rax = v2895;

    // 0x182256f22: sub rax, rbx
    rax = t2;

    // 0x182256f3d: mov rbx, r9
    rbx = v2965;

    // 0x182256f47: mov rsi, rcx
    rsi = v2895;

    // 0x182256f5e: add rdi, rax
    rdi = v3142;

    // 0x182256fdb: add rdi, rsi
    rdi = v3251;

    // 0x182257025: sub rsi, r8
    rsi = v3397;

    // 0x182257038: add rdi, r8
    rdi = v3423;

    // 0x18225703f: add rdi, r9
    rdi = v3431;

    // 0x182257053: mov r8, r11
    r8 = v2963;

    // 0x182257077: add r8, r9
    r8 = v3493;

    // 0x18225707e: sub rcx, r14
    rcx = t3;

    // 0x182257081: mov rsi, rdx
    rsi = v2893;

    // 0x182257099: sub rcx, r12
    rcx = t4;

    // 0x1822570a6: add rsi, rcx
    rsi = t5;

    // 0x1822570ad: add r12, r14
    r12 = t6;

    // 0x1822570b0: add r12, rsi
    r12 = v3580;

    // 0x1822570bd: mov r9, r11
    r9 = v2963;

    // 0x1822570c0: mov rax, r11
    rax = v2963;

    // 0x1822570c3: xor r9, rsi
    r9 = v3596;

    // 0x1822570ca: mov rcx, r9
    rcx = v3609;

    // 0x1822570d1: mov r10, r9
    r10 = v3609;

    // 0x1822570d8: shr r10, cl
    r10 = v3624;

    // 0x1822570e8: mov rbx, rax
    rbx = v3600;

    // 0x1822570eb: xor rbx, r11
    rbx = v3645;

    // 0x1822570f2: mov rcx, rbx
    rcx = v3656;

    // 0x1822570f9: mov r9, rbx
    r9 = v3656;

    // 0x18225711b: mov rbx, rax
    rbx = v3600;

    // 0x18225711e: xor rbx, r11
    rbx = v3707;

    // 0x182257125: mov rcx, rbx
    rcx = v3718;

    // 0x18225712c: mov r15, rbx
    r15 = v3718;

    // 0x182257164: mov rbx, rax
    rbx = v3600;

    // 0x18225716e: xor rbx, r11
    rbx = v3784;

    // 0x182257175: mov rcx, rbx
    rcx = v3806;

    // 0x18225717c: mov r15, rbx
    r15 = v3806;

    // 0x1822571af: xor rax, r10
    rax = v3878;

    // 0x1822571b6: mov rcx, rax
    rcx = v3887;

    // 0x1822571bd: mov r15, rax
    r15 = v3887;

    // 0x1822571c4: shr r15, cl
    r15 = v3902;

    // 0x1822571fb: mov r8, r13
    r8 = v2807;

    // 0x182257205: mov rcx, r8
    rcx = v3977;

    // 0x18225720c: mov r9, r8
    r9 = v3977;

    // 0x18225722d: mov r10, r13
    r10 = v2807;

    // 0x182257237: mov rcx, r10
    rcx = v4046;

    // 0x18225723e: mov rdi, r10
    rdi = v4046;

    // 0x182257269: mov r11, r13
    r11 = v2807;

    // 0x182257273: mov rcx, r11
    rcx = v4113;

    // 0x18225727a: mov r9, r11
    r9 = v4113;

    // 0x182257298: mov r11, r13
    r11 = v2807;

    // 0x1822572a2: mov rcx, r11
    rcx = v4171;

    // 0x1822572a9: mov rbx, r11
    rbx = v4171;

    // 0x1822572de: mov rax, qword ptr [rbp - 0x38]
    rax = v2874;

    // 0x1822572f6: sub r8, rsi
    r8 = v4269;

    // 0x182257311: mov r10, r13
    r10 = v2807;

    // 0x18225731b: mov rcx, r10
    rcx = v4310;

    // 0x182257322: mov r11, r10
    r11 = v4310;

    // 0x182257339: add r8, rsi
    r8 = v4243;

    // 0x18225733c: sub r11, r8
    r11 = v4357;

    // 0x182257356: mov r10, qword ptr [rbp - 0x50]
    r10 = v2911;

    // 0x18225735a: mov r9, r10
    r9 = v4392;

    // 0x18225735d: xor r9, rdi
    r9 = t7;

    // 0x182257360: imul r9, rdi
    r9 = t8;

    // 0x182257364: mov rcx, r9
    rcx = v4403;

    // 0x182257367: shr rcx, 0x3c
    rcx = t9;

    // 0x18225736b: mov rdx, r9
    rdx = v4403;

    // 0x18225736e: shr rdx, 0x20
    rdx = t10;

    // 0x182257372: shr rdx, cl
    rdx = t11;

    // 0x182257379: add rsi, r8
    rsi = v4364;

    // 0x18225737c: xor rdx, r9
    rdx = t12;

    // 0x18225737f: imul rdx, rdi
    rdx = t13;

    // 0x18225738d: mov r9, r10
    r9 = v4392;

    // 0x182257390: mov r11, r10
    r11 = v4392;

    // 0x182257393: xor r9, r8
    r9 = t14;

    // 0x182257396: imul r9, r8
    r9 = t15;

    // 0x18225739a: mov rcx, r9
    rcx = v4468;

    // 0x18225739d: shr rcx, 0x3c
    rcx = t16;

    // 0x1822573a1: mov rdi, r9
    rdi = v4468;

    // 0x1822573a4: shr rdi, 0x20
    rdi = t17;

    // 0x1822573a8: shr rdi, cl
    rdi = t18;

    // 0x1822573ab: xor rdi, r9
    rdi = t19;

    // 0x1822573ae: imul rdi, r8
    rdi = t20;

    // 0x1822573b2: xor rdi, rdx
    rdi = t21;

    // 0x1822573bf: mov r9, r10
    r9 = v4392;

    // 0x1822573c2: xor r9, r8
    r9 = t22;

    // 0x1822573c5: imul r9, r8
    r9 = t23;

    // 0x1822573c9: mov rcx, r9
    rcx = v4526;

    // 0x1822573cc: shr rcx, 0x3c
    rcx = t24;

    // 0x1822573d0: mov r10, r9
    r10 = v4526;

    // 0x1822573d3: shr r10, 0x20
    r10 = t25;

    // 0x1822573d7: shr r10, cl
    r10 = t26;

    // 0x1822573e4: xor rcx, rdi
    rcx = t27;

    // 0x1822573e7: xor r10, r9
    r10 = t28;

    // 0x1822573ea: imul r10, r8
    r10 = t29;

    // 0x1822573ee: xor r10, rdx
    r10 = t30;

    // 0x1822573fb: xor rdi, r10
    rdi = t31;

    // 0x1822573fe: mov r8, qword ptr [rbp - 0x28]
    r8 = v3306;

    // 0x182257411: sub r9, rsi
    r9 = v4602;

    // 0x18225741f: or rdi, rcx
    rdi = t32;

    // 0x182257422: sete bl
    rbx = t33;

    // 0x182257432: mov rdi, r11
    rdi = v4459;

    // 0x182257435: xor rdi, rax
    rdi = t34;

    // 0x182257438: imul rdi, rax
    rdi = t35;

    // 0x18225743c: mov rcx, rdi
    rcx = v4656;

    // 0x18225743f: shr rcx, 0x3c
    rcx = t36;

    // 0x182257443: mov r8, rdi
    r8 = v4656;

    // 0x182257446: shr r8, 0x20
    r8 = t37;

    // 0x18225744a: shr r8, cl
    r8 = t38;

    // 0x18225744d: xor r8, rdi
    r8 = t39;

    // 0x182257450: imul r8, rax
    r8 = t40;

    // 0x182257454: xor r8, rdx
    r8 = t41;

    // 0x18225746a: sete r14b
    r14 = t42;

    // 0x182257485: mov rdi, r11
    rdi = v4459;

    // 0x182257488: xor rdi, rax
    rdi = t43;

    // 0x18225748b: imul rdi, rax
    rdi = t44;

    // 0x18225748f: mov rcx, rdi
    rcx = v4748;

    // 0x182257492: shr rcx, 0x3c
    rcx = t45;

    // 0x182257496: mov r8, rdi
    r8 = v4748;

    // 0x182257499: shr r8, 0x20
    r8 = t46;

    // 0x18225749d: shr r8, cl
    r8 = t47;

    // 0x1822574a0: xor r8, rdi
    r8 = t48;

    // 0x1822574a3: imul r8, rax
    r8 = t49;

    // 0x1822574a7: xor r8, rdx
    r8 = t50;

    // 0x1822574ae: mov rax, r8
    rax = v4788;

    // 0x1822574b1: sub rax, rsi
    rax = v4806;

    // 0x1822574b4: sub rax, r9
    rax = v4808;

    // 0x1822574c1: add rdi, rax
    rdi = t51;

    // 0x1822574ce: mov r8, r13
    r8 = v2807;

    // 0x1822574d8: mov rcx, r8
    rcx = v4845;

    // 0x1822574df: mov rax, r8
    rax = v4845;

    // 0x1822574f3: mov r11, r13
    r11 = v2807;

    // 0x1822574fd: mov rcx, r11
    rcx = v4885;

    // 0x182257504: mov rbx, r11
    rbx = v4885;

    // 0x182257536: mov r10, r13
    r10 = v2807;

    // 0x182257540: mov rcx, r10
    rcx = v4963;

    // 0x182257547: mov r11, r10
    r11 = v4963;

    // 0x182257572: mov r11, r13
    r11 = v2807;

    // 0x18225757c: mov rcx, r11
    rcx = v5030;

    // 0x182257583: mov rbx, r11
    rbx = v5030;

    // 0x1822575ab: mov r11, qword ptr [rbp - 8]
    r11 = v3375;

    // 0x1822575b2: mov r14, qword ptr [rbp - 0x38]
    r14 = v2874;

    // 0x1822575bd: add r8, rsi
    r8 = v4436;

    // 0x1822575ca: sub rdx, r8
    rdx = v5120;

    // 0x1822575de: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3534;

    // 0x1822575e2: mov r10, qword ptr [rbp - 0x18]
    r10 = v2822;

    // 0x1822575e6: mov rcx, qword ptr [rcx + r10]
    rcx = v3089;

    // 0x18225760d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2850;

    // 0x182257611: mov r10, r13
    r10 = v2807;

    // 0x182257614: sub rcx, r13
    rcx = t52;

    // 0x182257617: mov r11, qword ptr [rbp - 0x40]
    r11 = v4612;

    // 0x18225761b: mov r13, qword ptr [rbp - 0x10]
    r13 = v4251;

    // 0x18225761f: or r11, r13
    r11 = v5211;

    // 0x182257622: or r11, r15
    r11 = v4339;

    // 0x182257630: add rcx, r10
    rcx = v5199;

    // 0x182257648: mov rcx, r10
    rcx = v5270;

    // 0x18225764f: mov rbx, r10
    rbx = v5270;

    // 0x182257663: sub rbx, rsi
    rbx = v5310;

    // 0x182257666: sub rbx, r9
    rbx = v5317;

    // 0x182257669: sub rbx, rdi
    rbx = v5325;

    // 0x18225766c: sub rbx, rdx
    rbx = v5333;

    // 0x18225767c: add r8, qword ptr [rbp - 0x60]
    r8 = v2792;

    // 0x182257680: add r8, rdx
    r8 = v5359;

    // 0x182257690: mov r9, r12
    r9 = v5190;

    // 0x182257697: add rcx, rax
    rcx = v5377;

    // 0x18225769e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2924;

    // 0x1822576a5: mov r10, rcx
    r10 = v5410;

    // 0x1822576a8: mov r8, qword ptr [rbp - 0x30]
    r8 = v2805;

    // 0x1822576ac: sub r10, r8
    r10 = t53;

    // 0x1822576b9: mov rdi, r14
    rdi = v5101;

    // 0x1822576c6: add rax, r10
    rax = t54;

    // 0x1822576d3: add rsi, rax
    rsi = t55;

    // 0x1822576ef: add r11, rdx
    r11 = v5470;

    // 0x1822576f2: mov rax, r13
    rax = v5211;

    // 0x182257700: sub rdx, r11
    rdx = v5466;

    // 0x18225770d: add r11, rdx
    r11 = v5505;

    // 0x182257718: mov r13, r15
    r13 = v4339;

    // 0x18225771b: or r13, rax
    r13 = v5480;

    // 0x182257732: mov r15, rcx
    r15 = v5410;

    // 0x182257735: mov rcx, r14
    rcx = v5552;

    // 0x182257738: sub rcx, r8
    rcx = t56;

    // 0x18225773b: sub rcx, rsi
    rcx = v5564;

    // 0x182257748: add rax, rcx
    rax = t57;

    // 0x18225774b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4612;

    // 0x182257753: add rax, rsi
    rax = v5539;

    // 0x182257756: sub rdx, r11
    rdx = v5497;

    // 0x182257759: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x18225776a: add rsi, rdx
    rsi = v5614;

    // 0x182257775: sub rdx, rsi
    rdx = v5604;

    // 0x182257782: add rcx, rdx
    rcx = v5647;

    // 0x182257785: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4719;

    // 0x182257794: sub rdx, rcx
    rdx = v5639;

    // 0x1822577a1: add rsi, rdx
    rsi = v5682;

    // 0x1822577a4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5130;

    // 0x1822577b3: sub rdx, rsi
    rdx = v5674;

    // 0x1822577c0: add rsi, rdx
    rsi = v5717;

    // 0x1822577cb: or r9, rcx
    r9 = v5692;

    // 0x1822577ce: mov rcx, r8
    rcx = v5414;

    // 0x1822577d1: add rcx, rax
    rcx = v5749;

    // 0x1822577d4: sub r10, rax
    r10 = v5416;

    // 0x1822577de: add rcx, rax
    rcx = v5751;

    // 0x1822577f2: add r10, rsi
    r10 = t58;

    // 0x1822577f5: sub r10, rax
    r10 = v5807;

    // 0x182257802: add rax, r10
    rax = t59;

    // 0x182257809: add rax, rcx
    rax = v5779;

    // 0x18225780c: mov rcx, qword ptr [rbp - 8]
    rcx = v5391;

    // 0x182257826: mov r10, r15
    r10 = v5560;

    // 0x182257829: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5242;

    // 0x182257833: mov rax, qword ptr [rbp - 0xe8]
    rax = v2809;

    // 0x18225783a: sub rax, rcx
    rax = t60;

    // 0x182257841: add rcx, rax
    rcx = v5880;

    // 0x182257844: sub r10, rax
    r10 = v5890;

    // 0x182257858: add rax, rcx
    rax = v5912;

    // 0x1822578ae: mov rcx, r15
    rcx = v5560;

    // 0x1822578b1: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2824;

    // 0x1822578b8: sub rcx, r8
    rcx = t61;

    // 0x1822578bb: lea rsi, [r10 + rcx]
    rsi = t62;

    // 0x1822578c3: lea rax, [rdx + rcx]
    rax = t63;

    // 0x1822578c7: sub rax, rsi
    rax = v6036;

    // 0x1822578ca: mov r11, qword ptr [rbp - 0x40]
    r11 = v4612;

    // 0x1822578d2: add rcx, rdi
    rcx = t64;

    // 0x1822578d5: sub rcx, rsi
    rcx = v6052;

    // 0x1822578d8: add rsi, rax
    rsi = v6048;

    // 0x1822578db: sub rcx, rax
    rcx = v6060;

    // 0x1822578de: add r8, rsi
    r8 = v6020;

    // 0x1822578e8: add r8, rsi
    r8 = v6084;

    // 0x1822578eb: sub rcx, rsi
    rcx = v6076;

    // 0x1822578f2: add rcx, r8
    rcx = v6104;

    // 0x1822578fa: mov rax, r15
    rax = v5560;

    // 0x1822578fd: mov r8, qword ptr [rbp - 0x18]
    r8 = v5173;

    // 0x182257901: sub rax, r8
    rax = v6143;

    // 0x182257911: add r8, r10
    r8 = v6179;

    // 0x182257914: sub rdx, r10
    rdx = v6163;

    // 0x182257917: sub rax, r10
    rax = v6171;

    // 0x18225791e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2837;

    // 0x182257925: sub rcx, r8
    rcx = v6211;

    // 0x182257928: add r8, rdx
    r8 = v6207;

    // 0x18225792b: sub rcx, rdx
    rcx = v6213;

    // 0x18225792e: sub rax, rdx
    rax = v6199;

    // 0x182257935: add r8, rcx
    r8 = v6245;

    // 0x182257938: sub rax, rcx
    rax = v6237;

    // 0x18225793f: add rax, r8
    rax = v6249;

    // 0x182257958: mov rcx, r15
    rcx = v5560;

    // 0x18225795b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3197;

    // 0x18225796c: add rdi, rax
    rdi = v6300;

    // 0x182257983: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2937;

    // 0x18225798a: sub rdx, rdi
    rdx = t65;

    // 0x18225798d: mov r8, rdi
    r8 = v6322;

    // 0x182257990: sub rdx, rcx
    rdx = v6354;

    // 0x182257993: mov rdi, rdx
    rdi = v6364;

    // 0x1822579a0: add rdx, rdi
    rdx = t66;

    // 0x1822579ae: sub r15, rcx
    r15 = v6392;

    // 0x1822579b1: sub r15, rdx
    r15 = v6404;

    // 0x1822579c1: add rax, qword ptr [rbp - 0xd8]
    rax = v3217;

    // 0x1822579c8: add rax, rcx
    rax = v6430;

    // 0x1822579cb: add rax, rdx
    rax = v6438;

    // 0x1822579d2: add rax, rsi
    rax = v6446;

    // 0x1822579dd: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2911;

    // 0x1822579e1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5158;

    // 0x1822579e5: sub rdx, rcx
    rdx = t67;

    // 0x1822579e8: mov rax, rdx
    rax = v6481;

    // 0x1822579eb: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5220;

    // 0x1822579f6: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2950;

    // 0x1822579fd: sub rsi, rcx
    rsi = t68;

    // 0x182257a00: add rcx, rax
    rcx = v6479;

    // 0x182257a03: sub rsi, rax
    rsi = v6499;

    // 0x182257a06: sub rdx, rax
    rdx = v6481;

    // 0x182257a0d: add rcx, rsi
    rcx = v6507;

    // 0x182257a10: sub rdx, rsi
    rdx = v6523;

    // 0x182257a17: add rdx, rcx
    rdx = v6535;

    // 0x182257a30: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3600;

    // 0x182257a47: mov rdx, rdi
    rdx = v6491;

    // 0x182257a4a: or rdx, r9
    rdx = v5742;

    // 0x182257a4d: or rdx, rbx
    rdx = v5657;

    // 0x182257a61: add rcx, rdx
    rcx = v6625;

    // 0x182257a7a: add rax, qword ptr [rbp - 0x28]
    rax = t69;

    // 0x182257a95: add rax, qword ptr [rbp - 0xd0]
    rax = v2965;

    // 0x182257a9c: add rax, qword ptr [rbp - 0x88]
    rax = v6687;

    // 0x182257aa3: add rax, qword ptr [rbp - 0x80]
    rax = v6695;

    // 0x182257aa7: add rax, qword ptr [rbp - 0x10]
    rax = v6703;

    // 0x182257aab: add rax, qword ptr [rbp - 0x78]
    rax = v6711;

    // 0x182257aaf: add rax, qword ptr [rbp - 0x70]
    rax = v6719;

    // 0x182257ab3: add rax, qword ptr [rbp - 0x68]
    rax = v6727;

    // 0x182257acf: pop rbp
    rbp = v2057;

    // 0x18222306e: mov rsp, r12
    rsp = v5612;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v5837;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v5942;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6124;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6269;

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
    rcx = v6458;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6555;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6633;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v6841;

    // 0x18005c632: mov rsi, rdx
    rsi = v6795;

    // 0x18005c639: mov rax, rsi
    rax = v6907;

    // 0x18005c640: mov rcx, rsi
    rcx = v6907;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v6962;

    // 0x18005c697: mov rax, r11
    rax = v6992;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x777d0f12486061df;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t70;
    *(uint8_t*)0x7fff001fee4e = t71;
    *(uint8_t*)0x7fff001fee4d = t72;
    *(uint8_t*)0x7fff001fee4c = t73;
    *(uint8_t*)0x7fff001fee4b = t74;
    *(uint8_t*)0x7fff001fee4a = t75;
    *(uint8_t*)0x7fff001fee49 = t76;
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
    *(uint8_t*)0x7fff001fee6f = t77;
    *(uint8_t*)0x7fff001fee6e = t78;
    *(uint8_t*)0x7fff001fee6d = t79;
    *(uint8_t*)0x7fff001fee6c = t80;
    *(uint8_t*)0x7fff001fee6b = t81;
    *(uint8_t*)0x7fff001fee6a = t82;
    *(uint8_t*)0x7fff001fee69 = t83;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t84;
    *(uint8_t*)0x7fff001fee76 = t85;
    *(uint8_t*)0x7fff001fee75 = t86;
    *(uint8_t*)0x7fff001fee74 = t87;
    *(uint8_t*)0x7fff001fee73 = t88;
    *(uint8_t*)0x7fff001fee72 = t89;
    *(uint8_t*)0x7fff001fee71 = t90;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t91;
    *(uint8_t*)0x7fff001fee7e = t92;
    *(uint8_t*)0x7fff001fee7d = t93;
    *(uint8_t*)0x7fff001fee7c = t94;
    *(uint8_t*)0x7fff001fee7b = t95;
    *(uint8_t*)0x7fff001fee7a = t96;
    *(uint8_t*)0x7fff001fee79 = t97;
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
    *(uint8_t*)0x7fff001fee97 = t98;
    *(uint8_t*)0x7fff001fee96 = t99;
    *(uint8_t*)0x7fff001fee95 = t100;
    *(uint8_t*)0x7fff001fee94 = t101;
    *(uint8_t*)0x7fff001fee93 = t102;
    *(uint8_t*)0x7fff001fee92 = t103;
    *(uint8_t*)0x7fff001fee91 = t104;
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
    *(uint8_t*)0x7fff001feeaf = t105;
    *(uint8_t*)0x7fff001feeae = t106;
    *(uint8_t*)0x7fff001feead = t107;
    *(uint8_t*)0x7fff001feeac = t108;
    *(uint8_t*)0x7fff001feeab = t109;
    *(uint8_t*)0x7fff001feeaa = t110;
    *(uint8_t*)0x7fff001feea9 = t111;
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
    *(uint8_t*)0x7fff001fef1f = t112;
    *(uint8_t*)0x7fff001fef1e = t113;
    *(uint8_t*)0x7fff001fef1d = t114;
    *(uint8_t*)0x7fff001fef1c = t115;
    *(uint8_t*)0x7fff001fef1b = t116;
    *(uint8_t*)0x7fff001fef1a = t117;
    *(uint8_t*)0x7fff001fef19 = t118;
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
    *(uint8_t*)0x7fff001fef5f = t119;
    *(uint8_t*)0x7fff001fef5e = t120;
    *(uint8_t*)0x7fff001fef5d = t121;
    *(uint8_t*)0x7fff001fef5c = t122;
    *(uint8_t*)0x7fff001fef5b = t123;
    *(uint8_t*)0x7fff001fef5a = t124;
    *(uint8_t*)0x7fff001fef59 = t125;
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
    *(uint8_t*)0x7fff001fef77 = t126;
    *(uint8_t*)0x7fff001fef76 = t127;
    *(uint8_t*)0x7fff001fef75 = t128;
    *(uint8_t*)0x7fff001fef74 = t129;
    *(uint8_t*)0x7fff001fef73 = t130;
    *(uint8_t*)0x7fff001fef72 = t131;
    *(uint8_t*)0x7fff001fef71 = t132;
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
    *(uint8_t*)0x7fff001fefa7 = t133;
    *(uint8_t*)0x7fff001fefa6 = t134;
    *(uint8_t*)0x7fff001fefa5 = t135;
    *(uint8_t*)0x7fff001fefa4 = t136;
    *(uint8_t*)0x7fff001fefa3 = t137;
    *(uint8_t*)0x7fff001fefa2 = t138;
    *(uint8_t*)0x7fff001fefa1 = t139;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t140;
    *(uint8_t*)0x7fff001fefae = t141;
    *(uint8_t*)0x7fff001fefad = t142;
    *(uint8_t*)0x7fff001fefac = t143;
    *(uint8_t*)0x7fff001fefab = t144;
    *(uint8_t*)0x7fff001fefaa = t145;
    *(uint8_t*)0x7fff001fefa9 = t146;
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
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t70;
    *(uint8_t*)0x7fff001fee26 = t71;
    *(uint8_t*)0x7fff001fee25 = t72;
    *(uint8_t*)0x7fff001fee24 = t73;
    *(uint8_t*)0x7fff001fee23 = t74;
    *(uint8_t*)0x7fff001fee22 = t75;
    *(uint8_t*)0x7fff001fee21 = t76;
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

    // 0x18221d163: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18228e648: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18228e659: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x182256ddd: push rbp
    *(uint8_t*)0x7fff001fee37 = t126;
    *(uint8_t*)0x7fff001fee36 = t127;
    *(uint8_t*)0x7fff001fee35 = t128;
    *(uint8_t*)0x7fff001fee34 = t129;
    *(uint8_t*)0x7fff001fee33 = t130;
    *(uint8_t*)0x7fff001fee32 = t131;
    *(uint8_t*)0x7fff001fee31 = t132;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182256dec: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xcf;
    *(uint8_t*)0x7fff001fedd6 = 0xc5;
    *(uint8_t*)0x7fff001fedd5 = 0xbf;
    *(uint8_t*)0x7fff001fedd4 = 0xa;
    *(uint8_t*)0x7fff001fedd3 = 0xb2;
    *(uint8_t*)0x7fff001fedd2 = 0xb8;
    *(uint8_t*)0x7fff001fedd1 = 0x52;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x182256dff: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t147;
    *(uint8_t*)0x7fff001fed4e = t148;
    *(uint8_t*)0x7fff001fed4d = t149;
    *(uint8_t*)0x7fff001fed4c = t150;
    *(uint8_t*)0x7fff001fed4b = t151;
    *(uint8_t*)0x7fff001fed4a = t152;
    *(uint8_t*)0x7fff001fed49 = t153;
    *(uint64_t*)0x7fff001fed48 = v2809;

    // 0x182256e10: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t154;
    *(uint8_t*)0x7fff001fed56 = t155;
    *(uint8_t*)0x7fff001fed55 = t156;
    *(uint8_t*)0x7fff001fed54 = t157;
    *(uint8_t*)0x7fff001fed53 = t158;
    *(uint8_t*)0x7fff001fed52 = t159;
    *(uint8_t*)0x7fff001fed51 = t160;
    *(uint64_t*)0x7fff001fed50 = v2824;

    // 0x182256e1c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t161;
    *(uint8_t*)0x7fff001fed3e = t162;
    *(uint8_t*)0x7fff001fed3d = t163;
    *(uint8_t*)0x7fff001fed3c = t164;
    *(uint8_t*)0x7fff001fed3b = t165;
    *(uint8_t*)0x7fff001fed3a = t166;
    *(uint8_t*)0x7fff001fed39 = t167;
    *(uint64_t*)0x7fff001fed38 = v2837;

    // 0x182256e2b: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x182256e32: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t168;
    *(uint8_t*)0x7fff001fedee = t169;
    *(uint8_t*)0x7fff001feded = t170;
    *(uint8_t*)0x7fff001fedec = t171;
    *(uint8_t*)0x7fff001fedeb = t172;
    *(uint8_t*)0x7fff001fedea = t173;
    *(uint8_t*)0x7fff001fede9 = t174;
    *(uint64_t*)0x7fff001fede8 = v2850;

    // 0x182256e4a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd33faec80120224e;

    // 0x182256e69: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t175;
    *(uint8_t*)0x7fff001fede6 = t176;
    *(uint8_t*)0x7fff001fede5 = t177;
    *(uint8_t*)0x7fff001fede4 = t178;
    *(uint8_t*)0x7fff001fede3 = t179;
    *(uint8_t*)0x7fff001fede2 = t180;
    *(uint8_t*)0x7fff001fede1 = t181;
    *(uint64_t*)0x7fff001fede0 = v2911;

    // 0x182256e75: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2924;

    // 0x182256e84: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t182;
    *(uint8_t*)0x7fff001fed46 = t183;
    *(uint8_t*)0x7fff001fed45 = t184;
    *(uint8_t*)0x7fff001fed44 = t185;
    *(uint8_t*)0x7fff001fed43 = t186;
    *(uint8_t*)0x7fff001fed42 = t187;
    *(uint8_t*)0x7fff001fed41 = t188;
    *(uint64_t*)0x7fff001fed40 = v2937;

    // 0x182256e93: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t189;
    *(uint8_t*)0x7fff001fed36 = t190;
    *(uint8_t*)0x7fff001fed35 = t191;
    *(uint8_t*)0x7fff001fed34 = t192;
    *(uint8_t*)0x7fff001fed33 = t193;
    *(uint8_t*)0x7fff001fed32 = t194;
    *(uint8_t*)0x7fff001fed31 = t195;
    *(uint64_t*)0x7fff001fed30 = v2950;

    // 0x182256ec9: cmp r8, rdi
    *(bytes<0>*)<sym> = v2982;

    // 0x182256efd: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x39;
    *(uint64_t*)0x18 = v3045;

    // 0x182256f1e: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t196;
    *(uint8_t*)0x7fff001fee06 = t197;
    *(uint8_t*)0x7fff001fee05 = t198;
    *(uint8_t*)0x7fff001fee04 = t199;
    *(uint8_t*)0x7fff001fee03 = t200;
    *(uint8_t*)0x7fff001fee02 = t201;
    *(uint8_t*)0x7fff001fee01 = t202;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x182256f29: mov qword ptr [rax + rbx], rsi
    *(uint8_t*)0x7 = 0xf6;
    *(uint8_t*)0x6 = 0xd5;
    *(uint8_t*)0x5 = 0xab;
    *(uint8_t*)0x4 = 0xfe;
    *(uint8_t*)0x3 = 0xee;
    *(uint8_t*)0x2 = 0x8a;
    *(uint8_t*)0x1 = 0xf5;
    *(uint64_t*)0x0 = v3089;

    // 0x182256f40: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xbd;
    *(uint64_t*)0x7fff001fed60 = v2965;

    // 0x182256f6e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x49;
    *(uint8_t*)0x7fff001fed6e = 0x1f;
    *(uint8_t*)0x7fff001fed6d = 0xe6;
    *(uint8_t*)0x7fff001fed6c = 0x36;
    *(uint8_t*)0x7fff001fed6b = 0x8f;
    *(uint8_t*)0x7fff001fed6a = 0xc3;
    *(uint8_t*)0x7fff001fed69 = 0xc9;
    *(uint64_t*)0x7fff001fed68 = v3197;

    // 0x182256f82: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0xe9;
    *(uint8_t*)0x7fff001fed5a = 0x33;
    *(uint8_t*)0x7fff001fed59 = 0x3a;
    *(uint64_t*)0x7fff001fed58 = v3217;

    // 0x182256f93: mov qword ptr [rax + rdi], rsi
    *(uint8_t*)0x1821d3987 = 0x0;
    *(uint8_t*)0x1821d3986 = 0x0;
    *(uint8_t*)0x1821d3985 = 0x0;
    *(uint8_t*)0x1821d3984 = 0x0;
    *(uint8_t*)0x1821d3983 = 0xe9;
    *(uint8_t*)0x1821d3982 = 0x33;
    *(uint8_t*)0x1821d3981 = 0x3a;
    *(uint64_t*)0x1821d3980 = v3217;

    // 0x182256fd1: cmp r10, r8
    *(bytes<0>*)<sym> = 0x85c9d9d52eba0e56;

    // 0x182256fd7: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3306;

    // 0x18225700b: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x79a5a854339c9df2;

    // 0x182257011: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3375;

    // 0x18225704f: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x48;
    *(uint8_t*)0x7fff001fedfe = 0xf1;
    *(uint8_t*)0x7fff001fedfd = 0x3e;
    *(uint8_t*)0x7fff001fedfc = 0x89;
    *(uint8_t*)0x7fff001fedfb = 0x13;
    *(uint8_t*)0x7fff001fedfa = 0xe0;
    *(uint8_t*)0x7fff001fedf9 = 0x63;
    *(uint64_t*)0x7fff001fedf8 = v2874;

    // 0x18225707a: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t203;
    *(uint8_t*)0x7fff001fee1e = t204;
    *(uint8_t*)0x7fff001fee1d = t205;
    *(uint8_t*)0x7fff001fee1c = t206;
    *(uint8_t*)0x7fff001fee1b = t207;
    *(uint8_t*)0x7fff001fee1a = t208;
    *(uint8_t*)0x7fff001fee19 = t209;
    *(uint64_t*)0x7fff001fee18 = v2822;

    // 0x182257088: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3534;

    // 0x182257167: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3600;

    // 0x1822571d1: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x1821d398f = 0x0;
    *(uint8_t*)0x1821d398e = 0x0;
    *(uint8_t*)0x1821d398d = 0x0;
    *(uint8_t*)0x1821d398c = 0x0;
    *(uint8_t*)0x1821d398b = 0x39;
    *(uint8_t*)0x1821d398a = 0xd1;
    *(uint8_t*)0x1821d3989 = 0x89;
    *(uint64_t*)0x1821d3988 = v3505;

    // 0x1822571eb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2fd4b03f8014acd9;

    // 0x182257218: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4006;

    // 0x1822572e8: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4251;

    // 0x182257417: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4612;

    // 0x182257461: cmp r8, rax
    *(bytes<0>*)<sym> = t210;

    // 0x182257474: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4719;

    // 0x1822574aa: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t211;
    *(uint8_t*)0x7fff001fee0e = t212;
    *(uint8_t*)0x7fff001fee0d = t213;
    *(uint8_t*)0x7fff001fee0c = t214;
    *(uint8_t*)0x7fff001fee0b = t215;
    *(uint8_t*)0x7fff001fee0a = t216;
    *(uint8_t*)0x7fff001fee09 = t217;
    *(uint64_t*)0x7fff001fee08 = v4788;

    // 0x1822575d0: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5130;

    // 0x1822575ea: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xf6;
    *(uint8_t*)0x7fff001fee16 = 0xd5;
    *(uint8_t*)0x7fff001fee15 = 0xab;
    *(uint8_t*)0x7fff001fee14 = 0xfe;
    *(uint8_t*)0x7fff001fee13 = 0xee;
    *(uint8_t*)0x7fff001fee12 = 0x8a;
    *(uint8_t*)0x7fff001fee11 = 0xf5;
    *(uint64_t*)0x7fff001fee10 = v5158;

    // 0x1822575fc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5173;

    // 0x182257625: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5220;

    // 0x182257633: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v5242;

    // 0x18225769a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x7e;
    *(uint8_t*)0x7fff001fee2e = 0x93;
    *(uint8_t*)0x7fff001fee2d = 0x3c;
    *(uint8_t*)0x7fff001fee2c = 0x46;
    *(uint8_t*)0x7fff001fee2b = 0xfd;
    *(uint8_t*)0x7fff001fee2a = 0x3f;
    *(uint8_t*)0x7fff001fee29 = 0x55;
    *(uint64_t*)0x7fff001fee28 = v5391;

    // 0x1822576bf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xf7;
    *(uint8_t*)0x7fff001feda6 = 0x4f;
    *(uint8_t*)0x7fff001feda5 = 0xe7;
    *(uint8_t*)0x7fff001feda4 = 0xfa;
    *(uint8_t*)0x7fff001feda3 = 0x2;
    *(uint8_t*)0x7fff001feda2 = 0xd5;
    *(uint8_t*)0x7fff001feda1 = 0xa1;
    *(uint64_t*)0x7fff001feda0 = v5428;

    // 0x1822576f9: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5482;

    // 0x182257714: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5515;

    // 0x182257771: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5624;

    // 0x182257790: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5659;

    // 0x1822577af: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5694;

    // 0x1822577c7: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5727;

    // 0x1822577ee: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x29;
    *(uint8_t*)0x7fff001fee06 = 0xbd;
    *(uint8_t*)0x7fff001fee05 = 0xd3;
    *(uint8_t*)0x7fff001fee04 = 0x44;
    *(uint8_t*)0x7fff001fee03 = 0x5a;
    *(uint8_t*)0x7fff001fee02 = 0x98;
    *(uint8_t*)0x7fff001fee01 = 0x4b;
    *(uint64_t*)0x7fff001fee00 = v5789;

    // 0x182257810: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x7e;
    *(uint8_t*)0x7fff001fee46 = 0x93;
    *(uint8_t*)0x7fff001fee45 = 0x3c;
    *(uint8_t*)0x7fff001fee44 = 0x46;
    *(uint8_t*)0x7fff001fee43 = 0xfd;
    *(uint8_t*)0x7fff001fee42 = 0x3f;
    *(uint8_t*)0x7fff001fee41 = 0x55;
    *(uint64_t*)0x7fff001fee40 = v5845;

    // 0x182257814: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t218;
    *(uint8_t*)0x7fff001fee4e = t219;
    *(uint8_t*)0x7fff001fee4d = t220;
    *(uint8_t*)0x7fff001fee4c = t221;
    *(uint8_t*)0x7fff001fee4b = t222;
    *(uint8_t*)0x7fff001fee4a = t223;
    *(uint8_t*)0x7fff001fee49 = t224;
    *(uint64_t*)0x7fff001fee48 = v5837;

    // 0x18225785b: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v5942;

    // 0x1822578f5: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t225;
    *(uint8_t*)0x7fff001fee96 = t226;
    *(uint8_t*)0x7fff001fee95 = t227;
    *(uint8_t*)0x7fff001fee94 = t228;
    *(uint8_t*)0x7fff001fee93 = t229;
    *(uint8_t*)0x7fff001fee92 = t230;
    *(uint8_t*)0x7fff001fee91 = t231;
    *(uint64_t*)0x7fff001fee90 = v6124;

    // 0x182257942: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6269;

    // 0x1822579d5: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0xe9;
    *(uint8_t*)0x7fff001fefa2 = 0x33;
    *(uint8_t*)0x7fff001fefa1 = 0x3a;
    *(uint64_t*)0x7fff001fefa0 = v6458;

    // 0x182257a1a: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0xf6;
    *(uint8_t*)0x7fff001fefae = 0xd5;
    *(uint8_t*)0x7fff001fefad = 0xab;
    *(uint8_t*)0x7fff001fefac = 0xfe;
    *(uint8_t*)0x7fff001fefab = 0xee;
    *(uint8_t*)0x7fff001fefaa = 0x8a;
    *(uint8_t*)0x7fff001fefa9 = 0xf5;
    *(uint64_t*)0x7fff001fefa8 = v6555;

    // 0x182257a64: mov qword ptr [r12 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x80;
    *(uint8_t*)0x7fff001fefca = 0xb6;
    *(uint8_t*)0x7fff001fefc9 = 0x46;
    *(uint64_t*)0x7fff001fefc8 = v6633;

    // 0x182257a7e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t232;
    *(uint8_t*)0x7fff001fefde = t233;
    *(uint8_t*)0x7fff001fefdd = t234;
    *(uint8_t*)0x7fff001fefdc = t235;
    *(uint8_t*)0x7fff001fefdb = t236;
    *(uint8_t*)0x7fff001fefda = t237;
    *(uint8_t*)0x7fff001fefd9 = t238;
    *(uint64_t*)0x7fff001fefd8 = v6662;

    // 0x182223071: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x30;
    *(uint64_t*)0x7fff001fee38 = 0x182223076;

    // 0x18222307e: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x30;
    *(uint64_t*)0x7fff001feff8 = 0x182223083;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t239;
    *(uint8_t*)0x7fff001feff6 = t240;
    *(uint8_t*)0x7fff001feff5 = t241;
    *(uint8_t*)0x7fff001feff4 = t242;
    *(uint8_t*)0x7fff001feff3 = t243;
    *(uint8_t*)0x7fff001feff2 = t244;
    *(uint8_t*)0x7fff001feff1 = t245;
    *(uint64_t*)0x7fff001feff0 = v6831;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t246;
    *(uint8_t*)0x7fff001fefee = t247;
    *(uint8_t*)0x7fff001fefed = t248;
    *(uint8_t*)0x7fff001fefec = t249;
    *(uint8_t*)0x7fff001fefeb = t250;
    *(uint8_t*)0x7fff001fefea = t251;
    *(uint8_t*)0x7fff001fefe9 = t252;
    *(uint64_t*)0x7fff001fefe8 = v6821;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t253;
    *(uint8_t*)0x7fff001fefe6 = t254;
    *(uint8_t*)0x7fff001fefe5 = t255;
    *(uint8_t*)0x7fff001fefe4 = t256;
    *(uint8_t*)0x7fff001fefe3 = t257;
    *(uint8_t*)0x7fff001fefe2 = t258;
    *(uint8_t*)0x7fff001fefe1 = t259;
    *(uint64_t*)0x7fff001fefe0 = v6787;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v6843;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = 0x8241801cc0884414;
```
