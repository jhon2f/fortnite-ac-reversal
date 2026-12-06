# Devirtualized pseudocode — chain bdll_1803e73a8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e73a8` |
| seed | `0xcff0c3e353149ff` |
| insns_emulated | `4000` |
| expected_insns | `712` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1934` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 685 |
| raw mem_writes | 7421 |
| stmts after lifting | 8106 |
| constant-only writes before fold | 7575 |
| constant-only writes after fold  | 7575 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 6963 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1936
```

## CSE common sub-expressions

```
    t1 = (v4904 - v4896)
    t2 = (v4914 + v4906)
    t3 = (v4933 - v4896)
    t4 = (v4935 + v4926)
    t5 = (v4951 * v4953)
    t6 = (v4943 - v5131)
    t7 = (v5143 + v5135)
    t8 = (v4916 - v5131)
    t9 = (v5131 + v4896)
   t10 = (v5153 - v5169)
   t11 = (v5161 + v5169)
   t12 = (v5189 + v5181)
   t13 = -(v5268)
   t14 = (v5025 - v5268)
   t15 = (v5270 + v5294)
   t16 = (v5286 - v5294)
   t17 = (v5376 - v5368)
   t18 = (v5378 + v5386)
   t19 = (v5400 - v5396)
   t20 = (v5408 + v5386)
   t21 = (v5388 - v5396)
   t22 = (v5396 + v5368)
   t23 = (v5424 - v5440)
   t24 = (v5432 + v5440)
   t25 = (v5460 + v5452)
   t26 = (v5550 & 0xffffffffffffff00)
   t27 = (v5559 | v5552)
   t28 = (v5568 * v5561)
   t29 = (v5570 - v5548)
   t30 = (v5588 * v5548)
   t31 = (v5633 | v5552)
   t32 = (v5642 * v5635)
   t33 = (v5608 + v5548)
   t34 = -(v5608)
   t35 = (v5658 - v5548)
   t36 = (v5660 + v5644)
   t37 = (v5648 + v5687)
   t38 = (v5668 - v5687)
   t39 = (v5650 - v5687)
   t40 = extract<63:56>(v2059)
   t41 = extract<55:48>(v2059)
   t42 = extract<47:40>(v2059)
   t43 = extract<39:32>(v2059)
   t44 = extract<31:24>(v2059)
   t45 = extract<23:16>(v2059)
   t46 = extract<15:8>(v2059)
   t47 = extract<63:56>(v2050)
   t48 = extract<55:48>(v2050)
   t49 = extract<47:40>(v2050)
   t50 = extract<39:32>(v2050)
   t51 = extract<31:24>(v2050)
   t52 = extract<23:16>(v2050)
   t53 = extract<15:8>(v2050)
   t54 = extract<63:56>(v2056)
   t55 = extract<55:48>(v2056)
   t56 = extract<47:40>(v2056)
   t57 = extract<39:32>(v2056)
   t58 = extract<31:24>(v2056)
   t59 = extract<23:16>(v2056)
   t60 = extract<15:8>(v2056)
   t61 = extract<63:56>(v2048)
   t62 = extract<55:48>(v2048)
   t63 = extract<47:40>(v2048)
   t64 = extract<39:32>(v2048)
   t65 = extract<31:24>(v2048)
   t66 = extract<23:16>(v2048)
   t67 = extract<15:8>(v2048)
   t68 = extract<63:56>(v2049)
   t69 = extract<55:48>(v2049)
   t70 = extract<47:40>(v2049)
   t71 = extract<39:32>(v2049)
   t72 = extract<31:24>(v2049)
   t73 = extract<23:16>(v2049)
   t74 = extract<15:8>(v2049)
   t75 = extract<63:56>(v2055)
   t76 = extract<55:48>(v2055)
   t77 = extract<47:40>(v2055)
   t78 = extract<39:32>(v2055)
   t79 = extract<31:24>(v2055)
   t80 = extract<23:16>(v2055)
   t81 = extract<15:8>(v2055)
   t82 = extract<63:56>(v2054)
   t83 = extract<55:48>(v2054)
   t84 = extract<47:40>(v2054)
   t85 = extract<39:32>(v2054)
   t86 = extract<31:24>(v2054)
   t87 = extract<23:16>(v2054)
   t88 = extract<15:8>(v2054)
   t89 = extract<63:56>(v2051)
   t90 = extract<55:48>(v2051)
   t91 = extract<47:40>(v2051)
   t92 = extract<39:32>(v2051)
   t93 = extract<31:24>(v2051)
   t94 = extract<23:16>(v2051)
   t95 = extract<15:8>(v2051)
   t96 = extract<63:56>(v2247)
   t97 = extract<55:48>(v2247)
   t98 = extract<47:40>(v2247)
   t99 = extract<39:32>(v2247)
  t100 = extract<31:24>(v2247)
  t101 = extract<23:16>(v2247)
  t102 = extract<15:8>(v2247)
  t103 = extract<63:56>(v2058)
  t104 = extract<55:48>(v2058)
  t105 = extract<47:40>(v2058)
  t106 = extract<39:32>(v2058)
  t107 = extract<31:24>(v2058)
  t108 = extract<23:16>(v2058)
  t109 = extract<15:8>(v2058)
  t110 = extract<63:56>(v2053)
  t111 = extract<55:48>(v2053)
  t112 = extract<47:40>(v2053)
  t113 = extract<39:32>(v2053)
  t114 = extract<31:24>(v2053)
  t115 = extract<23:16>(v2053)
  t116 = extract<15:8>(v2053)
  t117 = extract<63:56>(v2057)
  t118 = extract<55:48>(v2057)
  t119 = extract<47:40>(v2057)
  t120 = extract<39:32>(v2057)
  t121 = extract<31:24>(v2057)
  t122 = extract<23:16>(v2057)
  t123 = extract<15:8>(v2057)
  t124 = extract<63:56>(v3170)
  t125 = extract<55:48>(v3170)
  t126 = extract<47:40>(v3170)
  t127 = extract<39:32>(v3170)
  t128 = extract<31:24>(v3170)
  t129 = extract<23:16>(v3170)
  t130 = extract<15:8>(v3170)
  t131 = extract<63:56>(v3196)
  t132 = extract<55:48>(v3196)
  t133 = extract<47:40>(v3196)
  t134 = extract<39:32>(v3196)
  t135 = extract<31:24>(v3196)
  t136 = extract<23:16>(v3196)
  t137 = extract<15:8>(v3196)
  t138 = extract<63:56>(v3209)
  t139 = extract<55:48>(v3209)
  t140 = extract<47:40>(v3209)
  t141 = extract<39:32>(v3209)
  t142 = extract<31:24>(v3209)
  t143 = extract<23:16>(v3209)
  t144 = extract<15:8>(v3209)
  t145 = extract<63:56>(v3222)
  t146 = extract<55:48>(v3222)
  t147 = extract<47:40>(v3222)
  t148 = extract<39:32>(v3222)
  t149 = extract<31:24>(v3222)
  t150 = extract<23:16>(v3222)
  t151 = extract<15:8>(v3222)
  t152 = extract<63:56>(v3235)
  t153 = extract<55:48>(v3235)
  t154 = extract<47:40>(v3235)
  t155 = extract<39:32>(v3235)
  t156 = extract<31:24>(v3235)
  t157 = extract<23:16>(v3235)
  t158 = extract<15:8>(v3235)
  t159 = extract<63:56>(v5035)
  t160 = extract<55:48>(v5035)
  t161 = extract<47:40>(v5035)
  t162 = extract<39:32>(v5035)
  t163 = extract<31:24>(v5035)
  t164 = extract<23:16>(v5035)
  t165 = extract<15:8>(v5035)
  t166 = extract<63:56>(v5214)
  t167 = extract<55:48>(v5214)
  t168 = extract<47:40>(v5214)
  t169 = extract<39:32>(v5214)
  t170 = extract<31:24>(v5214)
  t171 = extract<23:16>(v5214)
  t172 = extract<15:8>(v5214)
  t173 = extract<63:56>(v5318)
  t174 = extract<55:48>(v5318)
  t175 = extract<47:40>(v5318)
  t176 = extract<39:32>(v5318)
  t177 = extract<31:24>(v5318)
  t178 = extract<23:16>(v5318)
  t179 = extract<15:8>(v5318)
  t180 = extract<63:56>(v5474)
  t181 = extract<55:48>(v5474)
  t182 = extract<47:40>(v5474)
  t183 = extract<39:32>(v5474)
  t184 = extract<31:24>(v5474)
  t185 = extract<23:16>(v5474)
  t186 = extract<15:8>(v5474)
  t187 = extract<63:56>(v5739)
  t188 = extract<55:48>(v5739)
  t189 = extract<47:40>(v5739)
  t190 = extract<39:32>(v5739)
  t191 = extract<31:24>(v5739)
  t192 = extract<23:16>(v5739)
  t193 = extract<15:8>(v5739)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811e4fa3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181518e2c: mov rbp, rsp
    rbp = v2770;

    // 0x181518e36: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x181518e3e: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x181518e6b: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181518e93: mov rax, rsi
    rax = v2862;

    // 0x181518eb1: mov rdi, r9
    rdi = v2792;

    // 0x181518eb4: mov r13, r9
    r13 = v2792;

    // 0x181518ece: add rcx, rdx
    rcx = v2929;

    // 0x181518ed1: imul rcx, r14
    rcx = v2937;

    // 0x181518f32: sub rdi, rdx
    rdi = v3039;

    // 0x181518f35: add rdx, r9
    rdx = v2951;

    // 0x181518f3f: add r10, r11
    r10 = v3067;

    // 0x181518f42: imul rdi, r8
    rdi = v3047;

    // 0x181518f60: imul rsi, r14
    rsi = v3108;

    // 0x181518f64: mov rdi, r14
    rdi = v2827;

    // 0x181518f6e: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x181518f76: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x181518f82: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x181518f8b: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x181518f94: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x181518fa3: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x181518fb2: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x181518ff8: mov rcx, r14
    rcx = v3280;

    // 0x181518ffb: sub rcx, r13
    rcx = v3282;

    // 0x181518ffe: mov r15, rbx
    r15 = v2853;

    // 0x181519005: sub rax, r13
    rax = v2894;

    // 0x181519008: sub rax, rcx
    rax = v3298;

    // 0x18151900b: sub r14, rsi
    r14 = v3280;

    // 0x18151900e: sub rsi, r13
    rsi = v3274;

    // 0x181519020: add r14, rsi
    r14 = v3322;

    // 0x181519023: sub r14, rcx
    r14 = v3356;

    // 0x181519026: add rcx, r13
    rcx = v3278;

    // 0x181519029: imul rax, r8
    rax = v3306;

    // 0x18151902d: add rcx, rax
    rcx = v3380;

    // 0x181519041: mov rsi, r13
    rsi = v3278;

    // 0x181519044: xor rsi, rax
    rsi = v3411;

    // 0x18151904b: mov rcx, rsi
    rcx = v3422;

    // 0x181519052: mov rdx, rsi
    rdx = v3422;

    // 0x181519069: mov r10, r13
    r10 = v3278;

    // 0x18151906c: xor r10, r9
    r10 = v3458;

    // 0x181519073: mov rcx, r10
    rcx = v3469;

    // 0x18151907a: mov rsi, r10
    rsi = v3469;

    // 0x181519081: shr rsi, cl
    rsi = v3484;

    // 0x18151909c: mov r10, r13
    r10 = v3278;

    // 0x18151909f: xor r10, r9
    r10 = v3520;

    // 0x1815190a6: mov rcx, r10
    rcx = v3531;

    // 0x1815190ad: mov r11, r10
    r11 = v3531;

    // 0x1815190e5: mov r10, r13
    r10 = v3278;

    // 0x1815190e8: xor r10, rsi
    r10 = v3597;

    // 0x1815190ef: mov rcx, r10
    rcx = v3608;

    // 0x1815190f6: mov r11, r10
    r11 = v3608;

    // 0x181519117: imul r14, rdi
    r14 = v3403;

    // 0x181519132: mov r10, r13
    r10 = v3278;

    // 0x181519135: xor r10, r9
    r10 = v3695;

    // 0x18151913c: mov rcx, r10
    rcx = v3706;

    // 0x181519143: mov r11, r10
    r11 = v3706;

    // 0x181519180: sub r8, rax
    r8 = v3789;

    // 0x18151918d: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2829;

    // 0x181519191: mov r10, rbx
    r10 = v3801;

    // 0x181519194: xor r10, r9
    r10 = v3799;

    // 0x18151919b: mov rcx, r10
    rcx = v3812;

    // 0x1815191a2: mov rdx, r10
    rdx = v3812;

    // 0x1815191b0: add r8, rax
    r8 = v3785;

    // 0x1815191c4: mov r9, rbx
    r9 = v3801;

    // 0x1815191c7: xor r9, rax
    r9 = v3864;

    // 0x1815191ce: mov rcx, r9
    rcx = v3875;

    // 0x1815191d5: mov r10, r9
    r10 = v3875;

    // 0x1815191e6: mov r14, qword ptr [rbp - 0x40]
    r14 = v2794;

    // 0x1815191ed: mov r15, qword ptr [rbp - 0x60]
    r15 = v3002;

    // 0x181519209: sub r12, r8
    r12 = v3950;

    // 0x18151920c: imul r12, rax
    r12 = v3952;

    // 0x181519225: mov rsi, rcx
    rsi = v3988;

    // 0x181519239: mov r9, rbx
    r9 = v3801;

    // 0x18151923c: xor r9, rax
    r9 = v4003;

    // 0x181519243: mov rcx, r9
    rcx = v4014;

    // 0x18151924a: mov r10, r9
    r10 = v4014;

    // 0x18151927f: mov r9, rbx
    r9 = v3801;

    // 0x181519282: xor r9, rax
    r9 = v4089;

    // 0x181519289: mov rcx, r9
    rcx = v4100;

    // 0x181519290: mov r10, r9
    r10 = v4100;

    // 0x1815192ce: mov r10, rbx
    r10 = v3801;

    // 0x1815192d1: xor r10, r9
    r10 = v4191;

    // 0x1815192d8: mov rcx, r10
    rcx = v4202;

    // 0x1815192df: mov r11, r10
    r11 = v4202;

    // 0x1815192e6: shr r11, cl
    r11 = v4217;

    // 0x1815192f3: sub r11, r8
    r11 = v4242;

    // 0x181519316: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2827;

    // 0x18151931d: lea rcx, [r12 + r10]
    rcx = v3960;

    // 0x181519328: lea r15, [r8 + rcx]
    r15 = v4310;

    // 0x181519343: imul r11, rax
    r11 = v4327;

    // 0x181519354: mov rax, r13
    rax = v3278;

    // 0x181519357: xor rax, rdi
    rax = v4360;

    // 0x18151935e: mov rcx, rax
    rcx = v4371;

    // 0x181519365: mov rdx, rax
    rdx = v4371;

    // 0x18151938d: mov rdi, r13
    rdi = v3278;

    // 0x181519390: xor rdi, rax
    rdi = v4421;

    // 0x181519397: mov rcx, rdi
    rcx = v4432;

    // 0x18151939e: mov r15, rdi
    r15 = v4432;

    // 0x1815193bc: mov rbx, r13
    rbx = v3278;

    // 0x1815193bf: xor rbx, rax
    rbx = v4479;

    // 0x1815193c6: mov rcx, rbx
    rcx = v4490;

    // 0x1815193cd: mov rdi, rbx
    rdi = v4490;

    // 0x1815193fd: mov r14, qword ptr [rbp - 0x30]
    r14 = v2853;

    // 0x181519422: mov r15, r13
    r15 = v3278;

    // 0x181519425: xor r15, rdi
    r15 = v4592;

    // 0x18151942c: mov rcx, r15
    rcx = v4603;

    // 0x181519433: mov rbx, r15
    rbx = v4603;

    // 0x181519447: mov r15, rsi
    r15 = v4301;

    // 0x18151945a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3384;

    // 0x18151945e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3664;

    // 0x181519477: mov rsi, rcx
    rsi = v4692;

    // 0x18151948b: mov rdi, r13
    rdi = v3278;

    // 0x18151948e: xor rdi, rax
    rdi = v4712;

    // 0x181519495: mov rcx, rdi
    rcx = v4723;

    // 0x18151949c: mov rbx, rdi
    rbx = v4723;

    // 0x1815194b0: sub rbx, r8
    rbx = v4763;

    // 0x1815194b6: sub rbx, r10
    rbx = v4778;

    // 0x1815194bc: sub rbx, r9
    rbx = v4794;

    // 0x1815194cc: add r8, qword ptr [rbp - 0x80]
    r8 = v3157;

    // 0x1815194da: add r8, r9
    r8 = v4836;

    // 0x1815194ee: add rcx, rax
    rcx = v4854;

    // 0x1815194ff: mov r10, qword ptr [rbp - 0x40]
    r10 = v2794;

    // 0x18151950a: mov rax, qword ptr [rbp - 0xb0]
    rax = v3170;

    // 0x181519511: sub rax, rdx
    rax = t1;

    // 0x18151951e: add rcx, rax
    rcx = t2;

    // 0x18151952e: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3235;

    // 0x181519535: sub r11, rdx
    r11 = t3;

    // 0x181519538: add r11, rax
    r11 = t4;

    // 0x181519545: mov r8, qword ptr [rbp - 0x20]
    r8 = v3196;

    // 0x181519549: imul rax, r8
    rax = t5;

    // 0x181519554: sub r8, r13
    r8 = v4953;

    // 0x181519557: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3767;

    // 0x18151955b: mov rsi, rdi
    rsi = v4978;

    // 0x181519562: sub rax, r13
    rax = v4955;

    // 0x181519565: sub rax, rsi
    rax = v4986;

    // 0x181519568: mov rbx, r14
    rbx = v4557;

    // 0x18151956f: add rax, rsi
    rax = v4982;

    // 0x181519572: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4277;

    // 0x181519576: or rsi, qword ptr [rbp - 0x68]
    rsi = v3921;

    // 0x18151957a: sub r8, rax
    r8 = v4970;

    // 0x18151957d: mov r9, r8
    r9 = v5025;

    // 0x181519580: imul r9, rsi
    r9 = v5033;

    // 0x181519592: mov rbx, r15
    rbx = v4650;

    // 0x181519595: mov r13, r10
    r13 = v4887;

    // 0x18151959b: or rbx, r9
    rbx = v5065;

    // 0x1815195a2: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4566;

    // 0x1815195a9: or r9, r12
    r9 = v5054;

    // 0x1815195ac: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4335;

    // 0x1815195b3: or r9, r14
    r9 = v5092;

    // 0x1815195b9: or rsi, qword ptr [rbp - 0x30]
    rsi = v5018;

    // 0x1815195bd: or rsi, rdi
    rsi = v5115;

    // 0x1815195c0: mov rdi, rsi
    rdi = v5122;

    // 0x1815195c3: imul rdi, rcx
    rdi = v4916;

    // 0x1815195c7: sub r11, rdi
    r11 = t6;

    // 0x1815195d4: add rbx, r11
    rbx = t7;

    // 0x1815195d7: sub rcx, rdi
    rcx = t8;

    // 0x1815195da: add rdi, rdx
    rdi = t9;

    // 0x1815195dd: imul rbx, r14
    rbx = v5145;

    // 0x1815195e1: sub rcx, rbx
    rcx = t10;

    // 0x1815195e4: add rdi, rbx
    rdi = t11;

    // 0x1815195f1: add rbx, rdi
    rbx = t12;

    // 0x1815195f4: mov r10, qword ptr [rbp - 0x98]
    r10 = v4692;

    // 0x1815195fb: mov rdx, r10
    rdx = v5199;

    // 0x1815195fe: or rdx, r12
    rdx = v5090;

    // 0x181519605: add rbx, rcx
    rbx = v5191;

    // 0x181519608: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2673;

    // 0x18151960f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4866;

    // 0x18151961a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3322;

    // 0x181519621: sub rcx, rax
    rcx = v5248;

    // 0x181519624: mov r15, qword ptr [rbp - 0x90]
    r15 = v3278;

    // 0x18151962b: add rax, r15
    rax = v5258;

    // 0x18151962e: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5035;

    // 0x181519632: add rax, rdi
    rax = v5268;

    // 0x181519635: sub rcx, rdi
    rcx = t13;

    // 0x181519638: sub r8, rdi
    r8 = t14;

    // 0x18151963b: imul rcx, r14
    rcx = v5278;

    // 0x18151963f: add rax, rcx
    rax = t15;

    // 0x181519642: sub r8, rcx
    r8 = t16;

    // 0x181519649: add r8, rax
    r8 = v5298;

    // 0x181519665: mov r8, r13
    r8 = v5063;

    // 0x181519671: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3209;

    // 0x181519678: sub rbx, rdi
    rbx = t17;

    // 0x181519685: add rbx, rax
    rbx = t18;

    // 0x181519688: imul rsi, rbx
    rsi = v5388;

    // 0x18151968f: sub r15, rsi
    r15 = t19;

    // 0x181519692: add r15, rax
    r15 = t20;

    // 0x181519695: sub rbx, rsi
    rbx = t21;

    // 0x181519698: add rsi, rdi
    rsi = t22;

    // 0x18151969b: imul r15, r14
    r15 = v5416;

    // 0x18151969f: sub rbx, r15
    rbx = t23;

    // 0x1815196a2: add rsi, r15
    rsi = t24;

    // 0x1815196af: add rax, rsi
    rax = t25;

    // 0x1815196b6: add rax, rbx
    rax = v5462;

    // 0x1815196c0: or r9, r10
    r9 = v5108;

    // 0x1815196cd: imul rax, r9
    rax = v5500;

    // 0x1815196de: imul rsi, qword ptr [rbp - 0x78]
    rsi = v2792;

    // 0x1815196f1: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3222;

    // 0x1815196f8: mov rsi, r9
    rsi = v5548;

    // 0x1815196fb: and rsi, 0xffffffffffffff00
    rsi = t26;

    // 0x181519705: or rax, rsi
    rax = t27;

    // 0x181519712: imul rdi, rax
    rdi = t28;

    // 0x181519716: sub rdi, r9
    rdi = t29;

    // 0x181519719: mov r15, qword ptr [rbp - 0x30]
    r15 = v2853;

    // 0x18151972b: imul rax, r9
    rax = t30;

    // 0x18151972f: sub rax, rdi
    rax = v5590;

    // 0x181519732: mov r13, qword ptr [rbp - 0x68]
    r13 = v3921;

    // 0x181519736: imul rax, r13
    rax = v5594;

    // 0x18151973a: add rax, rdi
    rax = v5604;

    // 0x181519749: or rdi, rsi
    rdi = t31;

    // 0x181519756: imul rsi, rdi
    rsi = t32;

    // 0x18151975a: lea rdi, [rax + r9]
    rdi = t33;

    // 0x18151975e: neg rax
    rax = t34;

    // 0x181519761: mov r8, rax
    r8 = v5650;

    // 0x181519764: sub r8, r9
    r8 = t35;

    // 0x181519767: add r8, rsi
    r8 = t36;

    // 0x18151976a: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4277;

    // 0x18151976e: mov rsi, rbx
    rsi = v5676;

    // 0x181519771: or rsi, r14
    rsi = v5099;

    // 0x181519774: imul rsi, rax
    rsi = v5650;

    // 0x181519778: add rdi, rsi
    rdi = t37;

    // 0x18151977b: sub r8, rsi
    r8 = t38;

    // 0x18151977e: sub rax, rsi
    rax = t39;

    // 0x181519785: add rdi, r8
    rdi = v5691;

    // 0x181519788: sub rax, r8
    rax = v5707;

    // 0x18151978f: add rax, rdi
    rax = v5719;

    // 0x18151979c: or rcx, rdx
    rcx = v5203;

    // 0x18151979f: mov rax, qword ptr [rbp - 0x58]
    rax = v2829;

    // 0x1815197a3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4673;

    // 0x1815197a7: sub rax, rdx
    rax = v5772;

    // 0x1815197ae: add rcx, rdx
    rcx = v5774;

    // 0x1815197b1: mov rax, r12
    rax = v5090;

    // 0x1815197b4: or rax, r13
    rax = v5602;

    // 0x1815197c1: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3988;

    // 0x1815197cd: or rdx, rax
    rdx = v5805;

    // 0x1815197d0: or rdx, r10
    rdx = v5837;

    // 0x1815197dd: imul rsi, rdx
    rsi = v5851;

    // 0x1815197e1: mov rax, rdx
    rax = v5844;

    // 0x1815197ee: mul rdx
    rax = v5859;

    // 0x1815197f1: add rdx, rsi
    rdx = v5853;

    // 0x181519815: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3261;

    // 0x181519820: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3248;

    // 0x18151982e: add rdx, rcx
    rdx = v5913;

    // 0x181519831: add rdx, rsi
    rdx = v5907;

    // 0x18151984c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3157;

    // 0x181519853: imul rax, r13
    rax = v5964;

    // 0x181519878: add rdx, rcx
    rdx = v5996;

    // 0x18151989a: add rcx, rax
    rcx = v6033;

    // 0x1815198bf: add rax, rcx
    rax = v6056;

    // 0x1815198da: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3767;

    // 0x1815198ec: add rax, r9
    rax = v6105;

    // 0x1815198f3: sub r9, rax
    r9 = v6101;

    // 0x181519900: add rcx, r9
    rcx = v6127;

    // 0x181519903: imul rcx, r13
    rcx = v6129;

    // 0x181519929: sub r9, rsi
    r9 = v6141;

    // 0x18151992f: imul rdi, r14
    rdi = v6177;

    // 0x181519947: sub r9, r8
    r9 = v6189;

    // 0x18151994a: mov rbx, r9
    rbx = v6211;

    // 0x18151995e: add rdx, qword ptr [rbp - 0x70]
    rdx = v3183;

    // 0x181519962: add rdx, rax
    rdx = v6235;

    // 0x181519968: add rdx, rsi
    rdx = v6251;

    // 0x18151996e: add rdx, r8
    rdx = v6267;

    // 0x181519971: add rdx, r9
    rdx = v6275;

    // 0x181519985: mov r12, r11
    r12 = v5222;

    // 0x18151998f: pop rbp
    rbp = v2057;

    // 0x1803f9141: mov rsp, r12
    rsp = v6309;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5214;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5318;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5474;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5739;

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
    rax = v5788;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803f9151: call qword ptr [rax + 0xb0]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t40;
    *(uint8_t*)0x7fff001fee4e = t41;
    *(uint8_t*)0x7fff001fee4d = t42;
    *(uint8_t*)0x7fff001fee4c = t43;
    *(uint8_t*)0x7fff001fee4b = t44;
    *(uint8_t*)0x7fff001fee4a = t45;
    *(uint8_t*)0x7fff001fee49 = t46;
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
    *(uint8_t*)0x7fff001fee7f = t47;
    *(uint8_t*)0x7fff001fee7e = t48;
    *(uint8_t*)0x7fff001fee7d = t49;
    *(uint8_t*)0x7fff001fee7c = t50;
    *(uint8_t*)0x7fff001fee7b = t51;
    *(uint8_t*)0x7fff001fee7a = t52;
    *(uint8_t*)0x7fff001fee79 = t53;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t54;
    *(uint8_t*)0x7fff001fee26 = t55;
    *(uint8_t*)0x7fff001fee25 = t56;
    *(uint8_t*)0x7fff001fee24 = t57;
    *(uint8_t*)0x7fff001fee23 = t58;
    *(uint8_t*)0x7fff001fee22 = t59;
    *(uint8_t*)0x7fff001fee21 = t60;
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
    *(uint8_t*)0x7fff001feebf = t61;
    *(uint8_t*)0x7fff001feebe = t62;
    *(uint8_t*)0x7fff001feebd = t63;
    *(uint8_t*)0x7fff001feebc = t64;
    *(uint8_t*)0x7fff001feebb = t65;
    *(uint8_t*)0x7fff001feeba = t66;
    *(uint8_t*)0x7fff001feeb9 = t67;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t68;
    *(uint8_t*)0x7fff001feec6 = t69;
    *(uint8_t*)0x7fff001feec5 = t70;
    *(uint8_t*)0x7fff001feec4 = t71;
    *(uint8_t*)0x7fff001feec3 = t72;
    *(uint8_t*)0x7fff001feec2 = t73;
    *(uint8_t*)0x7fff001feec1 = t74;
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
    *(uint8_t*)0x7fff001feee7 = t75;
    *(uint8_t*)0x7fff001feee6 = t76;
    *(uint8_t*)0x7fff001feee5 = t77;
    *(uint8_t*)0x7fff001feee4 = t78;
    *(uint8_t*)0x7fff001feee3 = t79;
    *(uint8_t*)0x7fff001feee2 = t80;
    *(uint8_t*)0x7fff001feee1 = t81;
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
    *(uint8_t*)0x7fff001feeff = t82;
    *(uint8_t*)0x7fff001feefe = t83;
    *(uint8_t*)0x7fff001feefd = t84;
    *(uint8_t*)0x7fff001feefc = t85;
    *(uint8_t*)0x7fff001feefb = t86;
    *(uint8_t*)0x7fff001feefa = t87;
    *(uint8_t*)0x7fff001feef9 = t88;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t89;
    *(uint8_t*)0x7fff001fef0e = t90;
    *(uint8_t*)0x7fff001fef0d = t91;
    *(uint8_t*)0x7fff001fef0c = t92;
    *(uint8_t*)0x7fff001fef0b = t93;
    *(uint8_t*)0x7fff001fef0a = t94;
    *(uint8_t*)0x7fff001fef09 = t95;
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
    *(uint8_t*)0x7fff001fef37 = t96;
    *(uint8_t*)0x7fff001fef36 = t97;
    *(uint8_t*)0x7fff001fef35 = t98;
    *(uint8_t*)0x7fff001fef34 = t99;
    *(uint8_t*)0x7fff001fef33 = t100;
    *(uint8_t*)0x7fff001fef32 = t101;
    *(uint8_t*)0x7fff001fef31 = t102;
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
    *(uint8_t*)0x7fff001fef67 = t103;
    *(uint8_t*)0x7fff001fef66 = t104;
    *(uint8_t*)0x7fff001fef65 = t105;
    *(uint8_t*)0x7fff001fef64 = t106;
    *(uint8_t*)0x7fff001fef63 = t107;
    *(uint8_t*)0x7fff001fef62 = t108;
    *(uint8_t*)0x7fff001fef61 = t109;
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
    *(uint8_t*)0x7fff001fef7f = t110;
    *(uint8_t*)0x7fff001fef7e = t111;
    *(uint8_t*)0x7fff001fef7d = t112;
    *(uint8_t*)0x7fff001fef7c = t113;
    *(uint8_t*)0x7fff001fef7b = t114;
    *(uint8_t*)0x7fff001fef7a = t115;
    *(uint8_t*)0x7fff001fef79 = t116;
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
    *(uint8_t*)0x7fff001fefbf = t117;
    *(uint8_t*)0x7fff001fefbe = t118;
    *(uint8_t*)0x7fff001fefbd = t119;
    *(uint8_t*)0x7fff001fefbc = t120;
    *(uint8_t*)0x7fff001fefbb = t121;
    *(uint8_t*)0x7fff001fefba = t122;
    *(uint8_t*)0x7fff001fefb9 = t123;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x1803e73bf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811e4fb4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811e4fc5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181518e2b: push rbp
    *(uint8_t*)0x7fff001fee37 = t117;
    *(uint8_t*)0x7fff001fee36 = t118;
    *(uint8_t*)0x7fff001fee35 = t119;
    *(uint8_t*)0x7fff001fee34 = t120;
    *(uint8_t*)0x7fff001fee33 = t121;
    *(uint8_t*)0x7fff001fee32 = t122;
    *(uint8_t*)0x7fff001fee31 = t123;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181518e50: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1176491136f7833d;

    // 0x181518e53: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181518e64: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1176491136f7833e;

    // 0x181518e73: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2829;

    // 0x181518eb7: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x181518f04: cmp r15, r10
    *(bytes<0>*)<sym> = 0x4e5d73e554fcecec;

    // 0x181518f07: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0xeb;
    *(uint8_t*)0x7fff001fedf6 = 0xfe;
    *(uint8_t*)0x7fff001fedf5 = 0x48;
    *(uint8_t*)0x7fff001fedf4 = 0xe3;
    *(uint8_t*)0x7fff001fedf3 = 0x6c;
    *(uint8_t*)0x7fff001fedf2 = 0x91;
    *(uint8_t*)0x7fff001fedf1 = 0x59;
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x181518f46: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3002;

    // 0x181518f67: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2827;

    // 0x181518f72: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x7d;
    *(uint8_t*)0x7fff001fedb6 = 0x9;
    *(uint8_t*)0x7fff001fedb5 = 0x8f;
    *(uint8_t*)0x7fff001fedb4 = 0x35;
    *(uint8_t*)0x7fff001fedb3 = 0x2;
    *(uint8_t*)0x7fff001fedb2 = 0x38;
    *(uint8_t*)0x7fff001fedb1 = 0xf2;
    *(uint64_t*)0x7fff001fedb0 = v3157;

    // 0x181518f7b: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t124;
    *(uint8_t*)0x7fff001fed86 = t125;
    *(uint8_t*)0x7fff001fed85 = t126;
    *(uint8_t*)0x7fff001fed84 = t127;
    *(uint8_t*)0x7fff001fed83 = t128;
    *(uint8_t*)0x7fff001fed82 = t129;
    *(uint8_t*)0x7fff001fed81 = t130;
    *(uint64_t*)0x7fff001fed80 = v3170;

    // 0x181518f87: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x7f;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v3183;

    // 0x181518f90: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t131;
    *(uint8_t*)0x7fff001fee16 = t132;
    *(uint8_t*)0x7fff001fee15 = t133;
    *(uint8_t*)0x7fff001fee14 = t134;
    *(uint8_t*)0x7fff001fee13 = t135;
    *(uint8_t*)0x7fff001fee12 = t136;
    *(uint8_t*)0x7fff001fee11 = t137;
    *(uint64_t*)0x7fff001fee10 = v3196;

    // 0x181518f9c: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t138;
    *(uint8_t*)0x7fff001fed5e = t139;
    *(uint8_t*)0x7fff001fed5d = t140;
    *(uint8_t*)0x7fff001fed5c = t141;
    *(uint8_t*)0x7fff001fed5b = t142;
    *(uint8_t*)0x7fff001fed5a = t143;
    *(uint8_t*)0x7fff001fed59 = t144;
    *(uint64_t*)0x7fff001fed58 = v3209;

    // 0x181518fab: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t145;
    *(uint8_t*)0x7fff001fed56 = t146;
    *(uint8_t*)0x7fff001fed55 = t147;
    *(uint8_t*)0x7fff001fed54 = t148;
    *(uint8_t*)0x7fff001fed53 = t149;
    *(uint8_t*)0x7fff001fed52 = t150;
    *(uint8_t*)0x7fff001fed51 = t151;
    *(uint64_t*)0x7fff001fed50 = v3222;

    // 0x181518fba: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t152;
    *(uint8_t*)0x7fff001fed7e = t153;
    *(uint8_t*)0x7fff001fed7d = t154;
    *(uint8_t*)0x7fff001fed7c = t155;
    *(uint8_t*)0x7fff001fed7b = t156;
    *(uint8_t*)0x7fff001fed7a = t157;
    *(uint8_t*)0x7fff001fed79 = t158;
    *(uint64_t*)0x7fff001fed78 = v3235;

    // 0x181518fc9: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3248;

    // 0x181518fd8: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3261;

    // 0x181519011: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3322;

    // 0x18151901c: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2853;

    // 0x181519030: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3384;

    // 0x18151911b: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3664;

    // 0x181519161: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x19b3a1a323a2303;

    // 0x18151916e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3767;

    // 0x1815191f4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3921;

    // 0x1815191f8: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x18151921f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb9237cda228eb81f;

    // 0x181519228: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3988;

    // 0x18151926a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x54b36de330504b8e;

    // 0x181519272: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1815192ba: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x59736c079f40b681;

    // 0x1815192c1: mov dword ptr [rbp - 0x34], esi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x18151930b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4277;

    // 0x181519321: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xe4;
    *(uint8_t*)0x7fff001fedae = 0xc4;
    *(uint8_t*)0x7fff001fedad = 0x1c;
    *(uint8_t*)0x7fff001fedac = 0x75;
    *(uint8_t*)0x7fff001fedab = 0x57;
    *(uint8_t*)0x7fff001fedaa = 0xd;
    *(uint8_t*)0x7fff001feda9 = 0xa6;
    *(uint64_t*)0x7fff001feda8 = v4310;

    // 0x18151933c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4335;

    // 0x181519407: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4566;

    // 0x181519457: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xea570f4e12f7938e;

    // 0x181519466: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4673;

    // 0x18151947a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4692;

    // 0x1815194f1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x95;
    *(uint8_t*)0x7fff001fee26 = 0xb;
    *(uint8_t*)0x7fff001fee25 = 0x74;
    *(uint8_t*)0x7fff001fee24 = 0xa5;
    *(uint8_t*)0x7fff001fee23 = 0x51;
    *(uint8_t*)0x7fff001fee22 = 0x76;
    *(uint8_t*)0x7fff001fee21 = 0x5a;
    *(uint64_t*)0x7fff001fee20 = v4866;

    // 0x18151954d: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3278;

    // 0x181519584: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t159;
    *(uint8_t*)0x7fff001fee16 = t160;
    *(uint8_t*)0x7fff001fee15 = t161;
    *(uint8_t*)0x7fff001fee14 = t162;
    *(uint8_t*)0x7fff001fee13 = t163;
    *(uint8_t*)0x7fff001fee12 = t164;
    *(uint8_t*)0x7fff001fee11 = t165;
    *(uint64_t*)0x7fff001fee10 = v5035;

    // 0x18151959e: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5072;

    // 0x181519613: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = 0x95;
    *(uint8_t*)0x7fff001fee46 = 0xb;
    *(uint8_t*)0x7fff001fee45 = 0x74;
    *(uint8_t*)0x7fff001fee44 = 0xa5;
    *(uint8_t*)0x7fff001fee43 = 0x51;
    *(uint8_t*)0x7fff001fee42 = 0x76;
    *(uint8_t*)0x7fff001fee41 = 0x5a;
    *(uint64_t*)0x7fff001fee40 = v5224;

    // 0x181519616: mov qword ptr [r11 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t166;
    *(uint8_t*)0x7fff001fee7e = t167;
    *(uint8_t*)0x7fff001fee7d = t168;
    *(uint8_t*)0x7fff001fee7c = t169;
    *(uint8_t*)0x7fff001fee7b = t170;
    *(uint8_t*)0x7fff001fee7a = t171;
    *(uint8_t*)0x7fff001fee79 = t172;
    *(uint64_t*)0x7fff001fee78 = v5214;

    // 0x18151964c: mov qword ptr [r11 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t173;
    *(uint8_t*)0x7fff001feebe = t174;
    *(uint8_t*)0x7fff001feebd = t175;
    *(uint8_t*)0x7fff001feebc = t176;
    *(uint8_t*)0x7fff001feebb = t177;
    *(uint8_t*)0x7fff001feeba = t178;
    *(uint8_t*)0x7fff001feeb9 = t179;
    *(uint64_t*)0x7fff001feeb8 = v5318;

    // 0x1815196b9: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t180;
    *(uint8_t*)0x7fff001feec6 = t181;
    *(uint8_t*)0x7fff001feec5 = t182;
    *(uint8_t*)0x7fff001feec4 = t183;
    *(uint8_t*)0x7fff001feec3 = t184;
    *(uint8_t*)0x7fff001feec2 = t185;
    *(uint8_t*)0x7fff001feec1 = t186;
    *(uint64_t*)0x7fff001feec0 = v5474;

    // 0x1815196e3: mov qword ptr [r11 + 0xc0], rsi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v5516;

    // 0x181519792: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t187;
    *(uint8_t*)0x7fff001fef36 = t188;
    *(uint8_t*)0x7fff001fef35 = t189;
    *(uint8_t*)0x7fff001fef34 = t190;
    *(uint8_t*)0x7fff001fef33 = t191;
    *(uint8_t*)0x7fff001fef32 = t192;
    *(uint8_t*)0x7fff001fef31 = t193;
    *(uint64_t*)0x7fff001fef30 = v5739;

    // 0x18151980e: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5788;

    // 0x181519834: mov qword ptr [r11 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v5917;

    // 0x18151983b: mov qword ptr [r11 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v5930;

    // 0x18151987b: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xe7;
    *(uint8_t*)0x7fff001fefde = 0xe9;
    *(uint8_t*)0x7fff001fefdd = 0x7c;
    *(uint8_t*)0x7fff001fefdc = 0x6a;
    *(uint8_t*)0x7fff001fefdb = 0xf7;
    *(uint8_t*)0x7fff001fefda = 0x16;
    *(uint8_t*)0x7fff001fefd9 = 0xcc;
    *(uint64_t*)0x7fff001fefd8 = v6008;

    // 0x18151989d: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xc9;
    *(uint8_t*)0x7fff001fefe6 = 0xcd;
    *(uint8_t*)0x7fff001fefe5 = 0x5f;
    *(uint8_t*)0x7fff001fefe4 = 0xce;
    *(uint8_t*)0x7fff001fefe3 = 0x6;
    *(uint8_t*)0x7fff001fefe2 = 0xb6;
    *(uint8_t*)0x7fff001fefe1 = 0xf4;
    *(uint64_t*)0x7fff001fefe0 = v6035;

    // 0x1815198c2: mov qword ptr [r11 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x2a;
    *(uint8_t*)0x7fff001fefee = 0x4;
    *(uint8_t*)0x7fff001fefed = 0x5;
    *(uint8_t*)0x7fff001fefec = 0xec;
    *(uint8_t*)0x7fff001fefeb = 0xf;
    *(uint8_t*)0x7fff001fefea = 0x5f;
    *(uint8_t*)0x7fff001fefe9 = 0x7c;
    *(uint64_t*)0x7fff001fefe8 = v6070;

    // 0x1803f9144: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x91;
    *(uint64_t*)0x7fff001fee38 = 0x1803f9149;

    // 0x1803f9151: call qword ptr [rax + 0xb0]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x91;
    *(uint64_t*)0x7fff001feff8 = 0x1803f9157;

    // 0x1934: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
