# Devirtualized pseudocode — chain driver_14042976a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042976a` |
| seed | `0x1e27d0967d3f98f5` |
| insns_emulated | `4000` |
| expected_insns | `466` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x30517eb8e447845e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 470 |
| raw mem_writes | 7633 |
| stmts after lifting | 8103 |
| constant-only writes before fold | 7738 |
| constant-only writes after fold  | 7738 |
| byte-stores coalesced | 61 |
| stmts killed by DCE | 7264 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x30517eb8e447693e
   rcx = 0x140331f10
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x30517eb8e4478460
```

## CSE common sub-expressions

```
    t1 = (v3659 ^ v3657)
    t2 = (v3663 * v3657)
    t3 = (v3674 >> 0x3c)
    t4 = (v3683 >> 0x20)
    t5 = (v3685 >> (zext<64>(extract<7:0>(v3676)) & 0x3f))
    t6 = (v3692 ^ v3670)
    t7 = (v3760 * v3657)
    t8 = (v3773 ^ v3771)
    t9 = (v3775 * v3771)
   t10 = (v3786 >> 0x3c)
   t11 = (v3795 >> 0x20)
   t12 = (v3797 >> (zext<64>(extract<7:0>(v3788)) & 0x3f))
   t13 = (v3804 ^ v3782)
   t14 = (v3811 * v3771)
   t15 = (v3767 ^ v3818)
   t16 = (v3831 ^ v3829)
   t17 = (v3835 * v3829)
   t18 = (v3846 >> 0x3c)
   t19 = (v3855 >> 0x20)
   t20 = (v3857 >> (zext<64>(extract<7:0>(v3848)) & 0x3f))
   t21 = (v3871 ^ v3822)
   t22 = (v3864 ^ v3842)
   t23 = (v3880 * v3829)
   t24 = (v3887 ^ v3818)
   t25 = (v3898 ^ v3891)
   t26 = (v3900 | v3873)
   t27 = concat(extract<63:8>(v3949), ((v3954 == 1) ? 0x1 : 0x0))
   t28 = (v3960 ^ v3958)
   t29 = (v3973 * v3958)
   t30 = (v3984 >> 0x3c)
   t31 = (v3993 >> 0x20)
   t32 = (v3995 >> (zext<64>(extract<7:0>(v3986)) & 0x3f))
   t33 = concat(extract<63:8>(v3949), 0x0)
   t34 = (v4002 ^ v3980)
   t35 = (v4016 * v3958)
   t36 = (v4023 ^ v3818)
   t37 = concat(0x0, ((v4049 == 1) ? 0x1 : 0x0))
   t38 = (v4055 ^ v4053)
   t39 = (v4057 * v4053)
   t40 = (v4068 >> 0x3c)
   t41 = (v4077 >> 0x20)
   t42 = (v4079 >> (zext<64>(extract<7:0>(v4070)) & 0x3f))
   t43 = (v4086 ^ v4064)
   t44 = (v4102 * v4053)
   t45 = (v4109 ^ v3818)
   t46 = (v4136 + v4128)
   t47 = (v4173 ^ v4171)
   t48 = (v4175 * v4171)
   t49 = (v4186 >> 0x3c)
   t50 = (v4195 >> 0x20)
   t51 = (v4197 >> (zext<64>(extract<7:0>(v4188)) & 0x3f))
   t52 = (v4204 ^ v4182)
   t53 = (v4229 * v4171)
   t54 = (v4242 ^ v4240)
   t55 = (v4244 * v4240)
   t56 = (v4255 >> 0x3c)
   t57 = (v4264 >> 0x20)
   t58 = (v4266 >> (zext<64>(extract<7:0>(v4257)) & 0x3f))
   t59 = (v4273 ^ v4251)
   t60 = (v4280 * v4240)
   t61 = (v4287 ^ v4236)
   t62 = (v4300 ^ v4298)
   t63 = (v4302 * v4298)
   t64 = (v4313 >> 0x3c)
   t65 = (v4322 >> 0x20)
   t66 = (v4324 >> (zext<64>(extract<7:0>(v4315)) & 0x3f))
   t67 = (v4338 ^ v4291)
   t68 = (v4331 ^ v4309)
   t69 = (v4347 * v4298)
   t70 = (v4354 ^ v4236)
   t71 = (v4365 ^ v4358)
   t72 = (v4367 | v4340)
   t73 = concat(extract<63:8>(v4389), ((v4394 == 1) ? 0x1 : 0x0))
   t74 = (v4400 ^ v4398)
   t75 = (v4402 * v4398)
   t76 = (v4413 >> 0x3c)
   t77 = (v4422 >> 0x20)
   t78 = (v4424 >> (zext<64>(extract<7:0>(v4415)) & 0x3f))
   t79 = (v4431 ^ v4409)
   t80 = (v4438 * v4398)
   t81 = (v4445 ^ v4236)
   t82 = concat(0x0, ((v4478 == 1) ? 0x1 : 0x0))
   t83 = (v3712 ^ v4484)
   t84 = (v4486 * v4484)
   t85 = (v4497 >> 0x3c)
   t86 = (v4506 >> 0x20)
   t87 = (v4508 >> (zext<64>(extract<7:0>(v4499)) & 0x3f))
   t88 = (v4515 ^ v4493)
   t89 = (v4529 * v4484)
   t90 = (v4536 ^ v4236)
   t91 = (v4547 + v4540)
   t92 = (v4581 + v4573)
   t93 = (v4660 - v4652)
   t94 = (v4670 + v4662)
   t95 = extract<63:56>(v2048)
   t96 = extract<55:48>(v2048)
   t97 = extract<47:40>(v2048)
   t98 = extract<39:32>(v2048)
   t99 = extract<31:24>(v2048)
  t100 = extract<23:16>(v2048)
  t101 = extract<15:8>(v2048)
  t102 = extract<63:56>(v2050)
  t103 = extract<55:48>(v2050)
  t104 = extract<47:40>(v2050)
  t105 = extract<39:32>(v2050)
  t106 = extract<31:24>(v2050)
  t107 = extract<23:16>(v2050)
  t108 = extract<15:8>(v2050)
  t109 = extract<63:56>(v2054)
  t110 = extract<55:48>(v2054)
  t111 = extract<47:40>(v2054)
  t112 = extract<39:32>(v2054)
  t113 = extract<31:24>(v2054)
  t114 = extract<23:16>(v2054)
  t115 = extract<15:8>(v2054)
  t116 = extract<63:56>(v2058)
  t117 = extract<55:48>(v2058)
  t118 = extract<47:40>(v2058)
  t119 = extract<39:32>(v2058)
  t120 = extract<31:24>(v2058)
  t121 = extract<23:16>(v2058)
  t122 = extract<15:8>(v2058)
  t123 = extract<63:56>(v2056)
  t124 = extract<55:48>(v2056)
  t125 = extract<47:40>(v2056)
  t126 = extract<39:32>(v2056)
  t127 = extract<31:24>(v2056)
  t128 = extract<23:16>(v2056)
  t129 = extract<15:8>(v2056)
  t130 = extract<63:56>(v2051)
  t131 = extract<55:48>(v2051)
  t132 = extract<47:40>(v2051)
  t133 = extract<39:32>(v2051)
  t134 = extract<31:24>(v2051)
  t135 = extract<23:16>(v2051)
  t136 = extract<15:8>(v2051)
  t137 = extract<63:56>(v2053)
  t138 = extract<55:48>(v2053)
  t139 = extract<47:40>(v2053)
  t140 = extract<39:32>(v2053)
  t141 = extract<31:24>(v2053)
  t142 = extract<23:16>(v2053)
  t143 = extract<15:8>(v2053)
  t144 = extract<63:56>(v2055)
  t145 = extract<55:48>(v2055)
  t146 = extract<47:40>(v2055)
  t147 = extract<39:32>(v2055)
  t148 = extract<31:24>(v2055)
  t149 = extract<23:16>(v2055)
  t150 = extract<15:8>(v2055)
  t151 = extract<63:56>(v2057)
  t152 = extract<55:48>(v2057)
  t153 = extract<47:40>(v2057)
  t154 = extract<39:32>(v2057)
  t155 = extract<31:24>(v2057)
  t156 = extract<23:16>(v2057)
  t157 = extract<15:8>(v2057)
  t158 = extract<63:56>(v2403)
  t159 = extract<55:48>(v2403)
  t160 = extract<47:40>(v2403)
  t161 = extract<39:32>(v2403)
  t162 = extract<31:24>(v2403)
  t163 = extract<23:16>(v2403)
  t164 = extract<15:8>(v2403)
  t165 = extract<63:56>(v2059)
  t166 = extract<55:48>(v2059)
  t167 = extract<47:40>(v2059)
  t168 = extract<39:32>(v2059)
  t169 = extract<31:24>(v2059)
  t170 = extract<23:16>(v2059)
  t171 = extract<15:8>(v2059)
  t172 = extract<63:56>(v2049)
  t173 = extract<55:48>(v2049)
  t174 = extract<47:40>(v2049)
  t175 = extract<39:32>(v2049)
  t176 = extract<31:24>(v2049)
  t177 = extract<23:16>(v2049)
  t178 = extract<15:8>(v2049)
  t179 = extract<63:56>(v3833)
  t180 = extract<55:48>(v3833)
  t181 = extract<47:40>(v3833)
  t182 = extract<39:32>(v3833)
  t183 = extract<31:24>(v3833)
  t184 = extract<23:16>(v3833)
  t185 = extract<15:8>(v3833)
  t186 = (v4027 - v4034)
  t187 = (v4456 - v4463)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140247dd6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410ac5e7: mov rbp, rsp
    rbp = v2770;

    // 0x1410ac5ee: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1410ac61b: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x1410ac643: add r11, rax
    r11 = v2835;

    // 0x1410ac650: mov rsi, rbx
    rsi = v2833;

    // 0x1410ac661: mov rax, rsi
    rax = v2879;

    // 0x1410ac667: mov rdi, rax
    rdi = v2890;

    // 0x1410ac66a: mov r8, rdx
    r8 = v2891;

    // 0x1410ac680: mov rax, rcx
    rax = v2899;

    // 0x1410ac689: add rax, rdi
    rax = v2895;

    // 0x1410ac6bd: mov rcx, rax
    rcx = v2927;

    // 0x1410ac6c8: mov r9, rax
    r9 = v2927;

    // 0x1410ac6fc: mov r13, rax
    r13 = v2927;

    // 0x1410ac75f: mov r10, rax
    r10 = v3276;

    // 0x1410ac770: mov rdi, rbx
    rdi = v2833;

    // 0x1410ac773: xor rdi, rax
    rdi = v3296;

    // 0x1410ac77a: mov rcx, rdi
    rcx = v3307;

    // 0x1410ac781: mov rsi, rdi
    rsi = v3307;

    // 0x1410ac795: mov r9, rbx
    r9 = v2833;

    // 0x1410ac798: xor r9, r8
    r9 = v3336;

    // 0x1410ac79f: mov rcx, r9
    rcx = v3347;

    // 0x1410ac7a6: mov rdx, r9
    rdx = v3347;

    // 0x1410ac7d8: mov rdi, rbx
    rdi = v2833;

    // 0x1410ac7db: xor rdi, rsi
    rdi = v3415;

    // 0x1410ac7e2: mov rcx, rdi
    rcx = v3426;

    // 0x1410ac7e9: mov r8, rdi
    r8 = v3426;

    // 0x1410ac814: mov r8, rbx
    r8 = v2833;

    // 0x1410ac81b: xor r8, rsi
    r8 = v3482;

    // 0x1410ac822: mov rcx, r8
    rcx = v3504;

    // 0x1410ac829: mov r9, r8
    r9 = v3504;

    // 0x1410ac85d: mov r8, rbx
    r8 = v2833;

    // 0x1410ac860: xor r8, rdi
    r8 = v3576;

    // 0x1410ac867: mov rcx, r8
    rcx = v3587;

    // 0x1410ac86e: mov r9, r8
    r9 = v3587;

    // 0x1410ac878: mov rbx, qword ptr [r12 + 8]
    rbx = v2048;

    // 0x1410ac899: mov r9, rdx
    r9 = v3653;

    // 0x1410ac8a6: mov r8, rbx
    r8 = v3616;

    // 0x1410ac8a9: mov r15, rbx
    r15 = v3616;

    // 0x1410ac8ac: xor r8, rdx
    r8 = t1;

    // 0x1410ac8af: imul r8, rdx
    r8 = t2;

    // 0x1410ac8b3: mov rcx, r8
    rcx = v3670;

    // 0x1410ac8b6: shr rcx, 0x3c
    rcx = t3;

    // 0x1410ac8ba: mov rdi, r8
    rdi = v3670;

    // 0x1410ac8bd: shr rdi, 0x20
    rdi = t4;

    // 0x1410ac8c1: shr rdi, cl
    rdi = t5;

    // 0x1410ac8c4: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1410ac8cc: mov rbx, qword ptr [r12 + 0x30]
    rbx = v2050;

    // 0x1410ac8d1: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1410ac8ee: mov r10, r9
    r10 = v3740;

    // 0x1410ac8f5: xor rdi, r8
    rdi = t6;

    // 0x1410ac8f8: imul rdi, rdx
    rdi = t7;

    // 0x1410ac906: mov r8, r15
    r8 = v3661;

    // 0x1410ac909: xor r8, rsi
    r8 = t8;

    // 0x1410ac90c: imul r8, rsi
    r8 = t9;

    // 0x1410ac910: mov rcx, r8
    rcx = v3782;

    // 0x1410ac913: shr rcx, 0x3c
    rcx = t10;

    // 0x1410ac917: mov rdx, r8
    rdx = v3782;

    // 0x1410ac91a: shr rdx, 0x20
    rdx = t11;

    // 0x1410ac91e: shr rdx, cl
    rdx = t12;

    // 0x1410ac921: xor rdx, r8
    rdx = t13;

    // 0x1410ac924: imul rdx, rsi
    rdx = t14;

    // 0x1410ac928: xor rdi, rdx
    rdi = t15;

    // 0x1410ac935: mov r8, r15
    r8 = v3661;

    // 0x1410ac938: mov r11, r15
    r11 = v3661;

    // 0x1410ac93b: xor r8, rsi
    r8 = t16;

    // 0x1410ac93e: imul r8, rsi
    r8 = t17;

    // 0x1410ac942: mov rcx, r8
    rcx = v3842;

    // 0x1410ac945: shr rcx, 0x3c
    rcx = t18;

    // 0x1410ac949: mov r9, r8
    r9 = v3842;

    // 0x1410ac94c: shr r9, 0x20
    r9 = t19;

    // 0x1410ac950: shr r9, cl
    r9 = t20;

    // 0x1410ac95d: xor rcx, rdi
    rcx = t21;

    // 0x1410ac960: xor r9, r8
    r9 = t22;

    // 0x1410ac963: imul r9, rsi
    r9 = t23;

    // 0x1410ac967: xor r9, rdx
    r9 = t24;

    // 0x1410ac974: xor rsi, r9
    rsi = t25;

    // 0x1410ac97e: mov r10, qword ptr [rbp - 8]
    r10 = v2792;

    // 0x1410ac98f: sub r15, rax
    r15 = v3922;

    // 0x1410ac99e: or rsi, rcx
    rsi = t26;

    // 0x1410ac9a1: sete sil
    rsi = t27;

    // 0x1410ac9af: mov r8, r11
    r8 = v3833;

    // 0x1410ac9b6: xor r8, rdi
    r8 = t28;

    // 0x1410ac9b9: imul r8, rdi
    r8 = t29;

    // 0x1410ac9bd: mov rcx, r8
    rcx = v3980;

    // 0x1410ac9c0: shr rcx, 0x3c
    rcx = t30;

    // 0x1410ac9c4: mov r9, r8
    r9 = v3980;

    // 0x1410ac9c7: shr r9, 0x20
    r9 = t31;

    // 0x1410ac9cb: shr r9, cl
    r9 = t32;

    // 0x1410ac9ce: and sil, r14b
    rsi = t33;

    // 0x1410ac9d1: xor r9, r8
    r9 = t34;

    // 0x1410ac9d4: imul r9, rdi
    r9 = t35;

    // 0x1410ac9d8: xor r9, rdx
    r9 = t36;

    // 0x1410ac9eb: sete r14b
    r14 = t37;

    // 0x1410ac9f9: mov r8, r11
    r8 = v3833;

    // 0x1410ac9fc: xor r8, rdi
    r8 = t38;

    // 0x1410ac9ff: imul r8, rdi
    r8 = t39;

    // 0x1410aca03: mov rcx, r8
    rcx = v4064;

    // 0x1410aca06: shr rcx, 0x3c
    rcx = t40;

    // 0x1410aca0a: mov r9, r8
    r9 = v4064;

    // 0x1410aca0d: shr r9, 0x20
    r9 = t41;

    // 0x1410aca11: shr r9, cl
    r9 = t42;

    // 0x1410aca1b: xor r9, r8
    r9 = t43;

    // 0x1410aca1e: imul r9, rdi
    r9 = t44;

    // 0x1410aca22: xor r9, rdx
    r9 = t45;

    // 0x1410aca25: add r15, rax
    r15 = v3907;

    // 0x1410aca28: sub r9, r15
    r9 = v4113;

    // 0x1410aca35: add r8, r9
    r8 = t46;

    // 0x1410aca4b: mov r11, r10
    r11 = v3913;

    // 0x1410aca5b: mov r9, rbx
    r9 = v3712;

    // 0x1410aca5e: xor r9, rsi
    r9 = t47;

    // 0x1410aca61: imul r9, rsi
    r9 = t48;

    // 0x1410aca65: mov rcx, r9
    rcx = v4182;

    // 0x1410aca68: shr rcx, 0x3c
    rcx = t49;

    // 0x1410aca6c: mov rax, r9
    rax = v4182;

    // 0x1410aca6f: shr rax, 0x20
    rax = t50;

    // 0x1410aca73: shr rax, cl
    rax = t51;

    // 0x1410aca80: sub rdi, r15
    rdi = v4211;

    // 0x1410aca83: sub rdi, r8
    rdi = v4213;

    // 0x1410aca86: xor rax, r9
    rax = t52;

    // 0x1410aca89: imul rax, rsi
    rax = t53;

    // 0x1410aca97: mov r13, rbx
    r13 = v3712;

    // 0x1410aca9a: xor r13, r9
    r13 = t54;

    // 0x1410aca9d: imul r13, r9
    r13 = t55;

    // 0x1410acaa1: mov rcx, r13
    rcx = v4251;

    // 0x1410acaa4: shr rcx, 0x3c
    rcx = t56;

    // 0x1410acaa8: mov rsi, r13
    rsi = v4251;

    // 0x1410acaab: shr rsi, 0x20
    rsi = t57;

    // 0x1410acaaf: shr rsi, cl
    rsi = t58;

    // 0x1410acab2: xor rsi, r13
    rsi = t59;

    // 0x1410acab5: imul rsi, r9
    rsi = t60;

    // 0x1410acab9: xor rsi, rax
    rsi = t61;

    // 0x1410acac6: mov r10, rbx
    r10 = v3712;

    // 0x1410acac9: xor r10, r9
    r10 = t62;

    // 0x1410acacc: imul r10, r9
    r10 = t63;

    // 0x1410acad0: mov rcx, r10
    rcx = v4309;

    // 0x1410acad3: shr rcx, 0x3c
    rcx = t64;

    // 0x1410acad7: mov r13, r10
    r13 = v4309;

    // 0x1410acada: shr r13, 0x20
    r13 = t65;

    // 0x1410acade: shr r13, cl
    r13 = t66;

    // 0x1410acaeb: xor rcx, rsi
    rcx = t67;

    // 0x1410acaee: xor r13, r10
    r13 = t68;

    // 0x1410acaf1: imul r13, r9
    r13 = t69;

    // 0x1410acaf5: xor r13, rax
    r13 = t70;

    // 0x1410acb02: xor rsi, r13
    rsi = t71;

    // 0x1410acb13: or rsi, rcx
    rsi = t72;

    // 0x1410acb16: sete sil
    rsi = t73;

    // 0x1410acb24: mov r11, rbx
    r11 = v3712;

    // 0x1410acb27: xor r11, r10
    r11 = t74;

    // 0x1410acb2a: imul r11, r10
    r11 = t75;

    // 0x1410acb2e: mov rcx, r11
    rcx = v4409;

    // 0x1410acb31: shr rcx, 0x3c
    rcx = t76;

    // 0x1410acb35: mov r13, r11
    r13 = v4409;

    // 0x1410acb38: shr r13, 0x20
    r13 = t77;

    // 0x1410acb3c: shr r13, cl
    r13 = t78;

    // 0x1410acb3f: xor r13, r11
    r13 = t79;

    // 0x1410acb42: imul r13, r10
    r13 = t80;

    // 0x1410acb49: xor r13, rax
    r13 = t81;

    // 0x1410acb5b: sete sil
    rsi = t82;

    // 0x1410acb6d: xor rbx, r11
    rbx = t83;

    // 0x1410acb70: imul rbx, r11
    rbx = t84;

    // 0x1410acb74: mov rcx, rbx
    rcx = v4493;

    // 0x1410acb77: shr rcx, 0x3c
    rcx = t85;

    // 0x1410acb7b: mov rdx, rbx
    rdx = v4493;

    // 0x1410acb7e: shr rdx, 0x20
    rdx = t86;

    // 0x1410acb82: shr rdx, cl
    rdx = t87;

    // 0x1410acb88: xor rdx, rbx
    rdx = t88;

    // 0x1410acb8b: imul rdx, r11
    rdx = t89;

    // 0x1410acb8f: xor rdx, rax
    rdx = t90;

    // 0x1410acb9c: add rcx, rdx
    rcx = t91;

    // 0x1410acb9f: sub rdx, r15
    rdx = v4540;

    // 0x1410acba2: sub rdx, r8
    rdx = v4557;

    // 0x1410acba5: sub rdx, rdi
    rdx = v4565;

    // 0x1410acbb2: add r10, rdx
    r10 = t92;

    // 0x1410acbb5: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3699;

    // 0x1410acbb9: add r15, rbx
    r15 = v4591;

    // 0x1410acbbc: add r15, r8
    r15 = v4593;

    // 0x1410acbbf: add r15, rdi
    r15 = v4601;

    // 0x1410acbd3: add rax, r10
    rax = v4619;

    // 0x1410acbe0: mov r11, qword ptr [rbp - 8]
    r11 = v2792;

    // 0x1410acbe7: mov r15, qword ptr [rbp - 0x30]
    r15 = v3714;

    // 0x1410acbee: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3833;

    // 0x1410acbf2: sub rdx, rdi
    rdx = t93;

    // 0x1410acbff: add r8, rdx
    r8 = t94;

    // 0x1410acc02: or r14, qword ptr [rbp - 0x18]
    r14 = v3932;

    // 0x1410acc06: or r9, rsi
    r9 = v4522;

    // 0x1410acc2c: mov r13, r10
    r13 = v4710;

    // 0x1410acc2f: or r14, r9
    r14 = v4687;

    // 0x1410acc32: or r14, qword ptr [rbp - 0x20]
    r14 = v3740;

    // 0x1410acc47: add r10, r8
    r10 = v4732;

    // 0x1410acc53: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2833;

    // 0x1410acc57: mov r8, qword ptr [rbp - 0x38]
    r8 = v3276;

    // 0x1410acc62: add rdi, r8
    rdi = v4776;

    // 0x1410acc93: mov r8, rbx
    r8 = v4591;

    // 0x1410acca6: add rsi, rcx
    rsi = v4855;

    // 0x1410accbb: add rcx, r13
    rcx = v4882;

    // 0x1410accc2: add rdx, r15
    rdx = v4650;

    // 0x1410accc5: add rdx, rcx
    rdx = v4896;

    // 0x1410accdc: pop rbp
    rbp = v2057;

    // 0x14049e5ca: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4744;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rax = v4790;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049e5da: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t95;
    *(uint8_t*)0x7fff001fee4e = t96;
    *(uint8_t*)0x7fff001fee4d = t97;
    *(uint8_t*)0x7fff001fee4c = t98;
    *(uint8_t*)0x7fff001fee4b = t99;
    *(uint8_t*)0x7fff001fee4a = t100;
    *(uint8_t*)0x7fff001fee49 = t101;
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
    *(uint8_t*)0x7fff001fee77 = t102;
    *(uint8_t*)0x7fff001fee76 = t103;
    *(uint8_t*)0x7fff001fee75 = t104;
    *(uint8_t*)0x7fff001fee74 = t105;
    *(uint8_t*)0x7fff001fee73 = t106;
    *(uint8_t*)0x7fff001fee72 = t107;
    *(uint8_t*)0x7fff001fee71 = t108;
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
    *(uint8_t*)0x7fff001fee97 = t109;
    *(uint8_t*)0x7fff001fee96 = t110;
    *(uint8_t*)0x7fff001fee95 = t111;
    *(uint8_t*)0x7fff001fee94 = t112;
    *(uint8_t*)0x7fff001fee93 = t113;
    *(uint8_t*)0x7fff001fee92 = t114;
    *(uint8_t*)0x7fff001fee91 = t115;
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
    *(uint8_t*)0x7fff001feecf = t116;
    *(uint8_t*)0x7fff001feece = t117;
    *(uint8_t*)0x7fff001feecd = t118;
    *(uint8_t*)0x7fff001feecc = t119;
    *(uint8_t*)0x7fff001feecb = t120;
    *(uint8_t*)0x7fff001feeca = t121;
    *(uint8_t*)0x7fff001feec9 = t122;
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
    *(uint8_t*)0x7fff001fee27 = t123;
    *(uint8_t*)0x7fff001fee26 = t124;
    *(uint8_t*)0x7fff001fee25 = t125;
    *(uint8_t*)0x7fff001fee24 = t126;
    *(uint8_t*)0x7fff001fee23 = t127;
    *(uint8_t*)0x7fff001fee22 = t128;
    *(uint8_t*)0x7fff001fee21 = t129;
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
    *(uint8_t*)0x7fff001fef2f = t130;
    *(uint8_t*)0x7fff001fef2e = t131;
    *(uint8_t*)0x7fff001fef2d = t132;
    *(uint8_t*)0x7fff001fef2c = t133;
    *(uint8_t*)0x7fff001fef2b = t134;
    *(uint8_t*)0x7fff001fef2a = t135;
    *(uint8_t*)0x7fff001fef29 = t136;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t137;
    *(uint8_t*)0x7fff001fef3e = t138;
    *(uint8_t*)0x7fff001fef3d = t139;
    *(uint8_t*)0x7fff001fef3c = t140;
    *(uint8_t*)0x7fff001fef3b = t141;
    *(uint8_t*)0x7fff001fef3a = t142;
    *(uint8_t*)0x7fff001fef39 = t143;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t144;
    *(uint8_t*)0x7fff001fef46 = t145;
    *(uint8_t*)0x7fff001fef45 = t146;
    *(uint8_t*)0x7fff001fef44 = t147;
    *(uint8_t*)0x7fff001fef43 = t148;
    *(uint8_t*)0x7fff001fef42 = t149;
    *(uint8_t*)0x7fff001fef41 = t150;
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
    *(uint8_t*)0x7fff001fef67 = t151;
    *(uint8_t*)0x7fff001fef66 = t152;
    *(uint8_t*)0x7fff001fef65 = t153;
    *(uint8_t*)0x7fff001fef64 = t154;
    *(uint8_t*)0x7fff001fef63 = t155;
    *(uint8_t*)0x7fff001fef62 = t156;
    *(uint8_t*)0x7fff001fef61 = t157;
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
    *(uint8_t*)0x7fff001fef97 = t158;
    *(uint8_t*)0x7fff001fef96 = t159;
    *(uint8_t*)0x7fff001fef95 = t160;
    *(uint8_t*)0x7fff001fef94 = t161;
    *(uint8_t*)0x7fff001fef93 = t162;
    *(uint8_t*)0x7fff001fef92 = t163;
    *(uint8_t*)0x7fff001fef91 = t164;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t165;
    *(uint8_t*)0x7fff001fef9e = t166;
    *(uint8_t*)0x7fff001fef9d = t167;
    *(uint8_t*)0x7fff001fef9c = t168;
    *(uint8_t*)0x7fff001fef9b = t169;
    *(uint8_t*)0x7fff001fef9a = t170;
    *(uint8_t*)0x7fff001fef99 = t171;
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
    *(uint8_t*)0x7fff001fefb7 = t172;
    *(uint8_t*)0x7fff001fefb6 = t173;
    *(uint8_t*)0x7fff001fefb5 = t174;
    *(uint8_t*)0x7fff001fefb4 = t175;
    *(uint8_t*)0x7fff001fefb3 = t176;
    *(uint8_t*)0x7fff001fefb2 = t177;
    *(uint8_t*)0x7fff001fefb1 = t178;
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

    // 0x140429781: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140247de7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140247df8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410ac5e6: push rbp
    *(uint8_t*)0x7fff001fee37 = t151;
    *(uint8_t*)0x7fff001fee36 = t152;
    *(uint8_t*)0x7fff001fee35 = t153;
    *(uint8_t*)0x7fff001fee34 = t154;
    *(uint8_t*)0x7fff001fee33 = t155;
    *(uint8_t*)0x7fff001fee32 = t156;
    *(uint8_t*)0x7fff001fee31 = t157;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410ac5f6: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x39;
    *(uint8_t*)0x7fff001fee2e = 0x3c;
    *(uint8_t*)0x7fff001fee2d = 0x81;
    *(uint8_t*)0x7fff001fee2c = 0x26;
    *(uint8_t*)0x7fff001fee2b = 0xa7;
    *(uint8_t*)0x7fff001fee2a = 0x3e;
    *(uint8_t*)0x7fff001fee29 = 0xe0;
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x1410ac614: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf9e85c738139874c;

    // 0x1410ac6d9: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ac6e0: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x47693e;

    // 0x1410ac71f: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ac730: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ac73d: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x7d71c8;

    // 0x1410ac762: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x30;
    *(uint8_t*)0x7fff001fedfe = 0x51;
    *(uint8_t*)0x7fff001fedfd = 0x7e;
    *(uint8_t*)0x7fff001fedfc = 0xb8;
    *(uint8_t*)0x7fff001fedfb = 0xe4;
    *(uint8_t*)0x7fff001fedfa = 0x47;
    *(uint8_t*)0x7fff001fedf9 = 0x69;
    *(uint64_t*)0x7fff001fedf8 = v3276;

    // 0x1410ac817: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2833;

    // 0x1410ac893: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf35975f300a1bdc9;

    // 0x1410ac8c8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xc6;
    *(uint8_t*)0x7fff001fee0e = 0xb7;
    *(uint8_t*)0x7fff001fee0d = 0xe4;
    *(uint8_t*)0x7fff001fee0c = 0xac;
    *(uint8_t*)0x7fff001fee0b = 0x42;
    *(uint8_t*)0x7fff001fee0a = 0xaa;
    *(uint8_t*)0x7fff001fee09 = 0x87;
    *(uint64_t*)0x7fff001fee08 = v3699;

    // 0x1410ac8d9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v3714;

    // 0x1410ac8e7: mov qword ptr [rcx + r11], r10
    *(uint8_t*)0x7fff001ff00f = 0x30;
    *(uint8_t*)0x7fff001ff00e = 0x51;
    *(uint8_t*)0x7fff001ff00d = 0x7e;
    *(uint8_t*)0x7fff001ff00c = 0xb8;
    *(uint8_t*)0x7fff001ff00b = 0xe4;
    *(uint8_t*)0x7fff001ff00a = 0x47;
    *(uint8_t*)0x7fff001ff009 = 0x69;
    *(uint64_t*)0x7fff001ff008 = v3283;

    // 0x1410ac8f1: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3740;

    // 0x1410ac996: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3932;

    // 0x1410ac9b2: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t179;
    *(uint8_t*)0x7fff001fee26 = t180;
    *(uint8_t*)0x7fff001fee25 = t181;
    *(uint8_t*)0x7fff001fee24 = t182;
    *(uint8_t*)0x7fff001fee23 = t183;
    *(uint8_t*)0x7fff001fee22 = t184;
    *(uint8_t*)0x7fff001fee21 = t185;
    *(uint64_t*)0x7fff001fee20 = v3833;

    // 0x1410ac9e8: cmp r9, rcx
    *(bytes<0>*)<sym> = t186;

    // 0x1410aca48: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6022764c921e9c98;

    // 0x1410acb58: cmp r13, rcx
    *(bytes<0>*)<sym> = t187;

    // 0x1410acc4a: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x17;
    *(uint8_t*)0x7fff001fee46 = 0xdc;
    *(uint8_t*)0x7fff001fee45 = 0xb6;
    *(uint8_t*)0x7fff001fee44 = 0x8d;
    *(uint8_t*)0x7fff001fee43 = 0xf0;
    *(uint8_t*)0x7fff001fee42 = 0xeb;
    *(uint8_t*)0x7fff001fee41 = 0x20;
    *(uint64_t*)0x7fff001fee40 = v4631;

    // 0x1410acc4e: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x33;
    *(uint8_t*)0x7fff001fee49 = 0x1f;
    *(uint64_t*)0x7fff001fee48 = v4744;

    // 0x1410acc65: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x30;
    *(uint8_t*)0x7fff001fef36 = 0x51;
    *(uint8_t*)0x7fff001fef35 = 0x7e;
    *(uint8_t*)0x7fff001fef34 = 0xb8;
    *(uint8_t*)0x7fff001fef33 = 0xe4;
    *(uint8_t*)0x7fff001fef32 = 0x47;
    *(uint8_t*)0x7fff001fef31 = 0x69;
    *(uint64_t*)0x7fff001fef30 = v4790;

    // 0x1410acc87: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = 0xb2;
    *(uint8_t*)0x7fff001fefde = 0x72;
    *(uint8_t*)0x7fff001fefdd = 0x1c;
    *(uint8_t*)0x7fff001fefdc = 0xc5;
    *(uint8_t*)0x7fff001fefdb = 0xcd;
    *(uint8_t*)0x7fff001fefda = 0xd7;
    *(uint8_t*)0x7fff001fefd9 = 0x17;
    *(uint64_t*)0x7fff001fefd8 = v4820;

    // 0x1410acca9: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3d;
    *(uint8_t*)0x7fff001fefe1 = 0x27;
    *(uint64_t*)0x7fff001fefe0 = v4863;

    // 0x14049e5cd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xe5;
    *(uint64_t*)0x7fff001fee38 = 0x14049e5d2;

    // 0x14049e5da: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xe5;
    *(uint64_t*)0x7fff001feff8 = 0x14049e5de;

    // 0x30517eb8e447845e: add byte ptr [rax], al
    *(uint8_t*)0x30517eb8e447693e = 0x1e;
```
