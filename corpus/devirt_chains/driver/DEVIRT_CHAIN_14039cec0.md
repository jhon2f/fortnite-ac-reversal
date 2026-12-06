# Devirtualized pseudocode — chain driver_14039cec0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039cec0` |
| seed | `0xff00a686d276f2d6` |
| insns_emulated | `10000` |
| expected_insns | `670` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9a57ce951473db12` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 654 |
| raw mem_writes | 19368 |
| stmts after lifting | 20022 |
| constant-only writes before fold | 19522 |
| constant-only writes after fold  | 19522 |
| byte-stores coalesced | 77 |
| stmts killed by DCE | 18999 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.53 |

## Final register state (meta.final_regs)

```
   rax = 0x9a57ce95147392aa
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x9a57ce951473db14
```

## CSE common sub-expressions

```
    t1 = (v2903 - v2839)
    t2 = (v2914 + v2403)
    t3 = (v2922 + v2907)
    t4 = (v2946 + v2938)
    t5 = (v4138 ^ v4136)
    t6 = (v4140 * v4136)
    t7 = (v4151 >> 0x3c)
    t8 = (v4160 >> 0x20)
    t9 = (v4162 >> (zext<64>(extract<7:0>(v4153)) & 0x3f))
   t10 = (v4169 ^ v4147)
   t11 = (v4241 * v4136)
   t12 = (v4254 ^ v4252)
   t13 = (v4256 * v4252)
   t14 = (v4267 >> 0x3c)
   t15 = (v4276 >> 0x20)
   t16 = (v4278 >> (zext<64>(extract<7:0>(v4269)) & 0x3f))
   t17 = (v4285 ^ v4263)
   t18 = (v4292 * v4252)
   t19 = (v4299 ^ v4248)
   t20 = (v4310 + v4303)
   t21 = (v4322 ^ v4320)
   t22 = (v4324 * v4320)
   t23 = (v4335 >> 0x3c)
   t24 = (v4344 >> 0x20)
   t25 = (v4346 >> (zext<64>(extract<7:0>(v4337)) & 0x3f))
   t26 = (v4353 ^ v4331)
   t27 = (v4360 * v4320)
   t28 = (v4367 ^ v4248)
   t29 = (v4380 ^ v4378)
   t30 = (v4382 * v4378)
   t31 = (v4393 >> 0x3c)
   t32 = (v4402 >> 0x20)
   t33 = (v4404 >> (zext<64>(extract<7:0>(v4395)) & 0x3f))
   t34 = (v4418 ^ v4371)
   t35 = (v4411 ^ v4389)
   t36 = (v4427 * v4378)
   t37 = (v4434 ^ v4248)
   t38 = (v4445 ^ v4438)
   t39 = (v4447 | v4420)
   t40 = concat(0x0, ((v4466 == 1) ? 0x1 : 0x0))
   t41 = (v4134 ^ v4470)
   t42 = (v4472 * v4470)
   t43 = (v4483 >> 0x3c)
   t44 = (v4492 >> 0x20)
   t45 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t46 = (v4501 ^ v4479)
   t47 = (v4508 * v4470)
   t48 = (v4515 ^ v4248)
   t49 = concat(0x0, ((v4534 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4540)
   t51 = (v4312 * v4548)
   t52 = (v4772 - v4746)
   t53 = (v4945 - v4952)
   t54 = (v4989 + v4981)
   t55 = (v5117 - v5058)
   t56 = (v5077 - v5058)
   t57 = (v5227 + v5219)
   t58 = (v5288 - v5058)
   t59 = (v5365 - v5303)
   t60 = (v5387 + v5379)
   t61 = (v5303 + v5159)
   t62 = (v5429 - v5427)
   t63 = (v5463 * v4541)
   t64 = (v5469 + v5465)
   t65 = (v5527 + v5419)
   t66 = (v5529 + 0x3da97)
   t67 = (v5844 * v4541)
   t68 = (v5858 + v5850)
   t69 = (v5889 + v5881)
   t70 = (v5911 + v5903)
   t71 = (v5925 + v5933)
   t72 = (v5846 + v5795)
   t73 = (v5995 + v5987)
   t74 = (v5997 + v5537)
   t75 = extract<63:56>(v2048)
   t76 = extract<55:48>(v2048)
   t77 = extract<47:40>(v2048)
   t78 = extract<39:32>(v2048)
   t79 = extract<31:24>(v2048)
   t80 = extract<23:16>(v2048)
   t81 = extract<15:8>(v2048)
   t82 = extract<63:56>(v2050)
   t83 = extract<55:48>(v2050)
   t84 = extract<47:40>(v2050)
   t85 = extract<39:32>(v2050)
   t86 = extract<31:24>(v2050)
   t87 = extract<23:16>(v2050)
   t88 = extract<15:8>(v2050)
   t89 = extract<63:56>(v2054)
   t90 = extract<55:48>(v2054)
   t91 = extract<47:40>(v2054)
   t92 = extract<39:32>(v2054)
   t93 = extract<31:24>(v2054)
   t94 = extract<23:16>(v2054)
   t95 = extract<15:8>(v2054)
   t96 = extract<63:56>(v2058)
   t97 = extract<55:48>(v2058)
   t98 = extract<47:40>(v2058)
   t99 = extract<39:32>(v2058)
  t100 = extract<31:24>(v2058)
  t101 = extract<23:16>(v2058)
  t102 = extract<15:8>(v2058)
  t103 = extract<63:56>(v2056)
  t104 = extract<55:48>(v2056)
  t105 = extract<47:40>(v2056)
  t106 = extract<39:32>(v2056)
  t107 = extract<31:24>(v2056)
  t108 = extract<23:16>(v2056)
  t109 = extract<15:8>(v2056)
  t110 = extract<63:56>(v2051)
  t111 = extract<55:48>(v2051)
  t112 = extract<47:40>(v2051)
  t113 = extract<39:32>(v2051)
  t114 = extract<31:24>(v2051)
  t115 = extract<23:16>(v2051)
  t116 = extract<15:8>(v2051)
  t117 = extract<63:56>(v2053)
  t118 = extract<55:48>(v2053)
  t119 = extract<47:40>(v2053)
  t120 = extract<39:32>(v2053)
  t121 = extract<31:24>(v2053)
  t122 = extract<23:16>(v2053)
  t123 = extract<15:8>(v2053)
  t124 = extract<63:56>(v2055)
  t125 = extract<55:48>(v2055)
  t126 = extract<47:40>(v2055)
  t127 = extract<39:32>(v2055)
  t128 = extract<31:24>(v2055)
  t129 = extract<23:16>(v2055)
  t130 = extract<15:8>(v2055)
  t131 = extract<63:56>(v2057)
  t132 = extract<55:48>(v2057)
  t133 = extract<47:40>(v2057)
  t134 = extract<39:32>(v2057)
  t135 = extract<31:24>(v2057)
  t136 = extract<23:16>(v2057)
  t137 = extract<15:8>(v2057)
  t138 = extract<63:56>(v2403)
  t139 = extract<55:48>(v2403)
  t140 = extract<47:40>(v2403)
  t141 = extract<39:32>(v2403)
  t142 = extract<31:24>(v2403)
  t143 = extract<23:16>(v2403)
  t144 = extract<15:8>(v2403)
  t145 = extract<63:56>(v2059)
  t146 = extract<55:48>(v2059)
  t147 = extract<47:40>(v2059)
  t148 = extract<39:32>(v2059)
  t149 = extract<31:24>(v2059)
  t150 = extract<23:16>(v2059)
  t151 = extract<15:8>(v2059)
  t152 = extract<63:56>(v2049)
  t153 = extract<55:48>(v2049)
  t154 = extract<47:40>(v2049)
  t155 = extract<39:32>(v2049)
  t156 = extract<31:24>(v2049)
  t157 = extract<23:16>(v2049)
  t158 = extract<15:8>(v2049)
  t159 = extract<63:56>(v4119)
  t160 = extract<55:48>(v4119)
  t161 = extract<47:40>(v4119)
  t162 = extract<39:32>(v4119)
  t163 = extract<31:24>(v4119)
  t164 = extract<23:16>(v4119)
  t165 = extract<15:8>(v4119)
  t166 = extract<63:56>(v4189)
  t167 = extract<55:48>(v4189)
  t168 = extract<47:40>(v4189)
  t169 = extract<39:32>(v4189)
  t170 = extract<31:24>(v4189)
  t171 = extract<23:16>(v4189)
  t172 = extract<15:8>(v4189)
  t173 = extract<63:56>(v4202)
  t174 = extract<55:48>(v4202)
  t175 = extract<47:40>(v4202)
  t176 = extract<39:32>(v4202)
  t177 = extract<31:24>(v4202)
  t178 = extract<23:16>(v4202)
  t179 = extract<15:8>(v4202)
  t180 = (v4519 - v4526)
  t181 = (extract<31:0>(v4538) & extract<31:0>(v4468))
  t182 = extract<63:56>(v4541)
  t183 = extract<55:48>(v4541)
  t184 = extract<47:40>(v4541)
  t185 = extract<39:32>(v4541)
  t186 = extract<31:24>(v4540)
  t187 = extract<23:16>(v4540)
  t188 = extract<15:8>(v4540)
  t189 = extract<63:56>(v5537)
  t190 = extract<55:48>(v5537)
  t191 = extract<47:40>(v5537)
  t192 = extract<39:32>(v5537)
  t193 = extract<31:24>(v5537)
  t194 = extract<23:16>(v5537)
  t195 = extract<15:8>(v5537)
  t196 = extract<63:56>(v5519)
  t197 = extract<55:48>(v5519)
  t198 = extract<47:40>(v5519)
  t199 = extract<39:32>(v5519)
  t200 = extract<31:24>(v5519)
  t201 = extract<23:16>(v5519)
  t202 = extract<15:8>(v5519)
  t203 = extract<63:56>(v5699)
  t204 = extract<55:48>(v5699)
  t205 = extract<47:40>(v5699)
  t206 = extract<39:32>(v5699)
  t207 = extract<31:24>(v5699)
  t208 = extract<23:16>(v5699)
  t209 = extract<15:8>(v5699)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140228713: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d7847a: mov rbp, rsp
    rbp = v2770;

    // 0x140d78484: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140d7848c: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140d78494: mov rdi, r12
    rdi = v2673;

    // 0x140d784b3: mov r12, rdx
    r12 = v2794;

    // 0x140d784f2: mov r9, rdi
    r9 = v2796;

    // 0x140d784f9: mov rsi, qword ptr [rdi + 0x100]
    rsi = v2055;

    // 0x140d7850d: sub rsi, rcx
    rsi = t1;

    // 0x140d78510: add rsi, qword ptr [r9 + 0x150]
    rsi = t2;

    // 0x140d78517: add rsi, rdi
    rsi = t3;

    // 0x140d7851a: sub rsi, rax
    rsi = v2930;

    // 0x140d78527: add rdi, rsi
    rdi = t4;

    // 0x140d7852e: add rax, rcx
    rax = v2839;

    // 0x140d78531: add rax, rdi
    rax = v2960;

    // 0x140d78539: mov r10, r8
    r10 = v2792;

    // 0x140d78546: mov r14, r8
    r14 = v2792;

    // 0x140d78549: mov r13, r8
    r13 = v2792;

    // 0x140d7855a: mov rcx, rsi
    rcx = v3009;

    // 0x140d78568: mov r11, rbx
    r11 = v3022;

    // 0x140d7856f: add r11, rdi
    r11 = v2987;

    // 0x140d78572: mov r9, r11
    r9 = v3035;

    // 0x140d78575: add r11, rcx
    r11 = v3015;

    // 0x140d78585: add r15, r15
    r15 = v3055;

    // 0x140d78592: add rcx, r11
    rcx = v3070;

    // 0x140d78595: mov r8, rcx
    r8 = v3072;

    // 0x140d78598: sub rcx, r15
    rcx = v3072;

    // 0x140d785a2: mov r15, r13
    r15 = v2993;

    // 0x140d785da: mov rbx, r11
    rbx = v3045;

    // 0x140d785ed: mov r15, r10
    r15 = v3166;

    // 0x140d78661: add rdi, r15
    rdi = v3324;

    // 0x140d7869c: mov r10, r13
    r10 = v2993;

    // 0x140d7869f: xor r10, r9
    r10 = v3439;

    // 0x140d786a6: mov rcx, r10
    rcx = v3450;

    // 0x140d786ad: mov r8, r10
    r8 = v3450;

    // 0x140d786c8: mov r10, r13
    r10 = v2993;

    // 0x140d786cb: xor r10, r9
    r10 = v3490;

    // 0x140d786d2: mov rcx, r10
    rcx = v3501;

    // 0x140d786d9: mov r11, r10
    r11 = v3501;

    // 0x140d786e0: shr r11, cl
    r11 = v3516;

    // 0x140d786f7: mov r10, r13
    r10 = v2993;

    // 0x140d786fa: xor r10, r9
    r10 = v3548;

    // 0x140d78701: mov rcx, r10
    rcx = v3559;

    // 0x140d78708: mov rbx, r10
    rbx = v3559;

    // 0x140d78746: mov r9, r13
    r9 = v2993;

    // 0x140d78749: xor r9, r8
    r9 = v3633;

    // 0x140d78750: mov rcx, r9
    rcx = v3644;

    // 0x140d78757: mov r10, r9
    r10 = v3644;

    // 0x140d7875e: shr r10, cl
    r10 = v3659;

    // 0x140d78797: mov r10, r13
    r10 = v2993;

    // 0x140d7879a: xor r10, r9
    r10 = v3732;

    // 0x140d787a1: mov rcx, r10
    rcx = v3743;

    // 0x140d787a8: mov r8, r10
    r8 = v3743;

    // 0x140d787bc: mov r14, r13
    r14 = v2993;

    // 0x140d787bf: xor r14, rbx
    r14 = v3772;

    // 0x140d787c6: mov rcx, r14
    rcx = v3783;

    // 0x140d787cd: mov r15, r14
    r15 = v3783;

    // 0x140d787ff: mov r10, r13
    r10 = v2993;

    // 0x140d78802: xor r10, r8
    r10 = v3850;

    // 0x140d78809: mov rcx, r10
    rcx = v3861;

    // 0x140d78810: mov rbx, r10
    rbx = v3861;

    // 0x140d78847: mov r10, r13
    r10 = v2993;

    // 0x140d7884a: xor r10, r9
    r10 = v3935;

    // 0x140d78851: mov rcx, r10
    rcx = v3946;

    // 0x140d78858: mov r14, r10
    r14 = v3946;

    // 0x140d7888a: mov r9, rdx
    r9 = v4016;

    // 0x140d7889c: or rcx, qword ptr [rbp - 8]
    rcx = v3398;

    // 0x140d788a7: or rsi, rdx
    rsi = v4056;

    // 0x140d788b1: or rcx, r9
    rcx = v4049;

    // 0x140d788b4: or rcx, rsi
    rcx = v4087;

    // 0x140d788c1: imul rdx, rcx
    rdx = v4101;

    // 0x140d788d2: mov r10, qword ptr [rbp - 0x28]
    r10 = v2796;

    // 0x140d788d6: imul rcx, qword ptr [r10 + 0x170]
    rcx = v2049;

    // 0x140d788e5: mov rdx, qword ptr [r10 + 0x88]
    rdx = v2058;

    // 0x140d788f6: mov r9, rdx
    r9 = v4134;

    // 0x140d788f9: xor r9, rsi
    r9 = t5;

    // 0x140d788fc: imul r9, rsi
    r9 = t6;

    // 0x140d78900: mov rcx, r9
    rcx = v4147;

    // 0x140d78903: shr rcx, 0x3c
    rcx = t7;

    // 0x140d78907: mov r8, r9
    r8 = v4147;

    // 0x140d7890a: shr r8, 0x20
    r8 = t8;

    // 0x140d7890e: shr r8, cl
    r8 = t9;

    // 0x140d78911: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x140d78918: mov rcx, qword ptr [r10 + 8]
    rcx = v2048;

    // 0x140d78920: mov rcx, qword ptr [r10 + 0x50]
    rcx = v2054;

    // 0x140d78928: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v2390;

    // 0x140d78941: xor r8, r9
    r8 = t10;

    // 0x140d78944: imul r8, rsi
    r8 = t11;

    // 0x140d78952: mov rsi, rdx
    rsi = v4134;

    // 0x140d78955: xor rsi, rax
    rsi = t12;

    // 0x140d78958: imul rsi, rax
    rsi = t13;

    // 0x140d7895c: mov rcx, rsi
    rcx = v4263;

    // 0x140d7895f: shr rcx, 0x3c
    rcx = t14;

    // 0x140d78963: mov rdi, rsi
    rdi = v4263;

    // 0x140d78966: shr rdi, 0x20
    rdi = t15;

    // 0x140d7896a: shr rdi, cl
    rdi = t16;

    // 0x140d7896d: xor rdi, rsi
    rdi = t17;

    // 0x140d78970: imul rdi, rax
    rdi = t18;

    // 0x140d78974: xor rdi, r8
    rdi = t19;

    // 0x140d78981: add rsi, rdi
    rsi = t20;

    // 0x140d7898e: mov r9, rdx
    r9 = v4134;

    // 0x140d78991: xor r9, rdi
    r9 = t21;

    // 0x140d78994: imul r9, rdi
    r9 = t22;

    // 0x140d78998: mov rcx, r9
    rcx = v4331;

    // 0x140d7899b: shr rcx, 0x3c
    rcx = t23;

    // 0x140d7899f: mov rax, r9
    rax = v4331;

    // 0x140d789a2: shr rax, 0x20
    rax = t24;

    // 0x140d789a6: shr rax, cl
    rax = t25;

    // 0x140d789a9: xor rax, r9
    rax = t26;

    // 0x140d789ac: imul rax, rdi
    rax = t27;

    // 0x140d789b0: xor rax, r8
    rax = t28;

    // 0x140d789bd: mov r9, rdx
    r9 = v4134;

    // 0x140d789c0: xor r9, rdi
    r9 = t29;

    // 0x140d789c3: imul r9, rdi
    r9 = t30;

    // 0x140d789c7: mov rcx, r9
    rcx = v4389;

    // 0x140d789ca: shr rcx, 0x3c
    rcx = t31;

    // 0x140d789ce: mov r10, r9
    r10 = v4389;

    // 0x140d789d1: shr r10, 0x20
    r10 = t32;

    // 0x140d789d5: shr r10, cl
    r10 = t33;

    // 0x140d789e2: xor rcx, rax
    rcx = t34;

    // 0x140d789e5: xor r10, r9
    r10 = t35;

    // 0x140d789e8: imul r10, rdi
    r10 = t36;

    // 0x140d789ec: xor r10, r8
    r10 = t37;

    // 0x140d789f9: xor rdi, r10
    rdi = t38;

    // 0x140d789fe: or rdi, rcx
    rdi = t39;

    // 0x140d78a01: sete al
    rax = t40;

    // 0x140d78a0e: xor rdx, rdi
    rdx = t41;

    // 0x140d78a11: imul rdx, rdi
    rdx = t42;

    // 0x140d78a15: mov rcx, rdx
    rcx = v4479;

    // 0x140d78a18: shr rcx, 0x3c
    rcx = t43;

    // 0x140d78a1c: mov r9, rdx
    r9 = v4479;

    // 0x140d78a1f: shr r9, 0x20
    r9 = t44;

    // 0x140d78a23: shr r9, cl
    r9 = t45;

    // 0x140d78a26: xor r9, rdx
    r9 = t46;

    // 0x140d78a29: imul r9, rdi
    r9 = t47;

    // 0x140d78a2d: xor r9, r8
    r9 = t48;

    // 0x140d78a42: sete cl
    rcx = t49;

    // 0x140d78a45: and ecx, eax
    rcx = t50;

    // 0x140d78a47: mov rbx, rcx
    rbx = v4541;

    // 0x140d78a58: mov r8, r13
    r8 = v2993;

    // 0x140d78a5b: xor r8, rdx
    r8 = v4561;

    // 0x140d78a62: mov rcx, r8
    rcx = v4572;

    // 0x140d78a69: mov rax, r8
    rax = v4572;

    // 0x140d78a7d: mov r10, r13
    r10 = v2993;

    // 0x140d78a80: xor r10, r9
    r10 = v4601;

    // 0x140d78a87: mov rcx, r10
    rcx = v4612;

    // 0x140d78a8e: mov rdi, r10
    rdi = v4612;

    // 0x140d78ac0: mov rdx, r13
    rdx = v2993;

    // 0x140d78ac3: xor rdx, rax
    rdx = v4679;

    // 0x140d78aca: mov rcx, rdx
    rcx = v4690;

    // 0x140d78ad1: mov r9, rdx
    r9 = v4690;

    // 0x140d78af2: imul rsi, rbx
    rsi = t51;

    // 0x140d78af9: mov r14, qword ptr [rbp - 0x18]
    r14 = v2826;

    // 0x140d78b0e: sub rdx, rsi
    rdx = t52;

    // 0x140d78b25: mov r9, r13
    r9 = v2993;

    // 0x140d78b28: mov rbx, r13
    rbx = v2993;

    // 0x140d78b2b: xor r9, r8
    r9 = v4795;

    // 0x140d78b32: mov rcx, r9
    rcx = v4808;

    // 0x140d78b39: mov r10, r9
    r10 = v4808;

    // 0x140d78b62: mov r10, rcx
    r10 = v4879;

    // 0x140d78b6f: mov r9, r13
    r9 = v2993;

    // 0x140d78b72: xor r9, r8
    r9 = v4883;

    // 0x140d78b79: mov rcx, r9
    rcx = v4894;

    // 0x140d78b80: mov rax, r9
    rax = v4894;

    // 0x140d78b91: mov r14, r10
    r14 = v4925;

    // 0x140d78b9e: add rdx, rsi
    rdx = v4746;

    // 0x140d78bb2: sub rax, rdx
    rax = t53;

    // 0x140d78bbf: add r13, rax
    r13 = t54;

    // 0x140d78bcc: mov r10, rbx
    r10 = v4799;

    // 0x140d78bd3: mov rsi, rbx
    rsi = v4799;

    // 0x140d78bd6: xor rsi, rax
    rsi = v4999;

    // 0x140d78bdd: mov rcx, rsi
    rcx = v5023;

    // 0x140d78be4: mov rdi, rsi
    rdi = v5023;

    // 0x140d78bf2: mov rbx, r14
    rbx = v4932;

    // 0x140d78bf5: add r13, rdx
    r13 = v4952;

    // 0x140d78c1d: sub rsi, r13
    rsi = t55;

    // 0x140d78c39: mov r14, qword ptr [rbp - 0x38]
    r14 = v4176;

    // 0x140d78c3d: mov r8, r14
    r8 = v5159;

    // 0x140d78c54: sub r8, r11
    r8 = v5163;

    // 0x140d78c67: sub rdi, r13
    rdi = t56;

    // 0x140d78c6a: sub rdi, rsi
    rdi = v5211;

    // 0x140d78c77: add rdx, rdi
    rdx = t57;

    // 0x140d78c84: mov rax, r10
    rax = v5001;

    // 0x140d78c87: xor rax, rdi
    rax = v5237;

    // 0x140d78c8e: mov rcx, rax
    rcx = v5248;

    // 0x140d78c95: mov r12, rax
    r12 = v5248;

    // 0x140d78ca9: mov rax, qword ptr [rbp - 0x40]
    rax = v3714;

    // 0x140d78cb5: add r15, r13
    r15 = v5058;

    // 0x140d78cbc: sub r8, r9
    r8 = v5185;

    // 0x140d78ccf: sub r12, r13
    r12 = t58;

    // 0x140d78cd2: sub r12, rsi
    r12 = v5341;

    // 0x140d78cd5: sub r12, rdx
    r12 = v5349;

    // 0x140d78ce2: sub rax, r15
    rax = t59;

    // 0x140d78cea: sub r12, rax
    r12 = v5357;

    // 0x140d78cf7: add rcx, r12
    rcx = t60;

    // 0x140d78cfa: add r15, r14
    r15 = t61;

    // 0x140d78cfd: add r15, rax
    r15 = v5397;

    // 0x140d78d00: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4016;

    // 0x140d78d08: add r15, rcx
    r15 = v5405;

    // 0x140d78d0b: mov r12, qword ptr [rbp - 0x80]
    r12 = v4202;

    // 0x140d78d0f: mov rax, qword ptr [rbp - 0x10]
    rax = v4189;

    // 0x140d78d13: sub rax, r12
    rax = t62;

    // 0x140d78d16: mov r10, rbx
    r10 = v5056;

    // 0x140d78d1d: mov r14, rbx
    r14 = v5056;

    // 0x140d78d20: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4754;

    // 0x140d78d24: or r14, rdx
    r14 = v5454;

    // 0x140d78d31: imul rcx, qword ptr [rbp - 0x30]
    rcx = t63;

    // 0x140d78d40: add r13, rcx
    r13 = t64;

    // 0x140d78d47: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5104;

    // 0x140d78d4b: or rdx, rbx
    rdx = v5483;

    // 0x140d78d4e: or rdx, rsi
    rdx = v5413;

    // 0x140d78d51: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4069;

    // 0x140d78d58: or rdx, rsi
    rdx = v5499;

    // 0x140d78d5b: or rdx, r10
    rdx = v5439;

    // 0x140d78d62: add rdx, r12
    rdx = v5427;

    // 0x140d78d6f: add rax, r15
    rax = t65;

    // 0x140d78d72: add rax, 0x3da97
    rax = t66;

    // 0x140d78d7c: mov r10, qword ptr [rbp - 0x28]
    r10 = v2796;

    // 0x140d78d95: mov r12, qword ptr [rbp - 0x98]
    r12 = v3324;

    // 0x140d78db0: add r15, r12
    r15 = v5589;

    // 0x140d78dbd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4799;

    // 0x140d78dcf: add r15, rax
    r15 = v5613;

    // 0x140d78dd2: sub rdx, rax
    rdx = v5641;

    // 0x140d78dd5: mov r10, qword ptr [rbp - 0x48]
    r10 = v4016;

    // 0x140d78dd9: or rsi, r10
    rsi = v5665;

    // 0x140d78de0: add rdx, r15
    rdx = v5649;

    // 0x140d78de3: mov r12, qword ptr [rbp - 0x28]
    r12 = v2796;

    // 0x140d78def: mov rax, qword ptr [rbp - 0x90]
    rax = v4119;

    // 0x140d78dfe: mov r15, qword ptr [rbp - 8]
    r15 = v4056;

    // 0x140d78e06: sub r8, rdi
    r8 = v5333;

    // 0x140d78e16: add r11, qword ptr [rbp - 0x20]
    r11 = v5140;

    // 0x140d78e1a: add r11, r9
    r11 = v5736;

    // 0x140d78e1d: add r11, rdi
    r11 = v5744;

    // 0x140d78e31: mov r9, r10
    r9 = v5665;

    // 0x140d78e34: add rdx, rax
    rdx = v5762;

    // 0x140d78e3f: mov r10, qword ptr [rbp - 0x50]
    r10 = v4215;

    // 0x140d78e43: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4176;

    // 0x140d78e57: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5056;

    // 0x140d78e5b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4962;

    // 0x140d78e63: add rax, rdx
    rax = v5809;

    // 0x140d78e78: imul rax, qword ptr [rbp - 0x30]
    rax = t67;

    // 0x140d78e7d: sub rcx, r13
    rcx = v5465;

    // 0x140d78e8a: add rdx, rcx
    rdx = t68;

    // 0x140d78e91: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3714;

    // 0x140d78e95: or rsi, rbx
    rsi = v5483;

    // 0x140d78e98: sub rcx, rdx
    rcx = v5850;

    // 0x140d78ea5: add rdi, rcx
    rdi = t69;

    // 0x140d78eac: sub rcx, rdi
    rcx = v5881;

    // 0x140d78eb9: add r8, rcx
    r8 = t70;

    // 0x140d78ec0: sub rcx, r8
    rcx = v5903;

    // 0x140d78ecd: add rcx, rsi
    rcx = t71;

    // 0x140d78ed4: add rax, r10
    rax = t72;

    // 0x140d78ed7: add rax, r13
    rax = v5947;

    // 0x140d78eda: add rax, rdx
    rax = v5955;

    // 0x140d78edd: add rax, rdi
    rax = v5963;

    // 0x140d78ee0: add rax, r8
    rax = v5971;

    // 0x140d78ee3: add rax, rcx
    rax = v5979;

    // 0x140d78ef0: add rcx, rax
    rcx = t73;

    // 0x140d78ef3: add rcx, qword ptr [rbp - 0x10]
    rcx = t74;

    // 0x140d78efe: pop rbp
    rbp = v2057;

    // 0x14040ea9b: mov rsp, r12
    rsp = v5686;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5519;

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
    rax = v5678;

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
    rdx = v5699;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040eaab: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t75;
    *(uint8_t*)0x7fff001fee4e = t76;
    *(uint8_t*)0x7fff001fee4d = t77;
    *(uint8_t*)0x7fff001fee4c = t78;
    *(uint8_t*)0x7fff001fee4b = t79;
    *(uint8_t*)0x7fff001fee4a = t80;
    *(uint8_t*)0x7fff001fee49 = t81;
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
    *(uint8_t*)0x7fff001fee77 = t82;
    *(uint8_t*)0x7fff001fee76 = t83;
    *(uint8_t*)0x7fff001fee75 = t84;
    *(uint8_t*)0x7fff001fee74 = t85;
    *(uint8_t*)0x7fff001fee73 = t86;
    *(uint8_t*)0x7fff001fee72 = t87;
    *(uint8_t*)0x7fff001fee71 = t88;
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
    *(uint8_t*)0x7fff001fee97 = t89;
    *(uint8_t*)0x7fff001fee96 = t90;
    *(uint8_t*)0x7fff001fee95 = t91;
    *(uint8_t*)0x7fff001fee94 = t92;
    *(uint8_t*)0x7fff001fee93 = t93;
    *(uint8_t*)0x7fff001fee92 = t94;
    *(uint8_t*)0x7fff001fee91 = t95;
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
    *(uint8_t*)0x7fff001feecf = t96;
    *(uint8_t*)0x7fff001feece = t97;
    *(uint8_t*)0x7fff001feecd = t98;
    *(uint8_t*)0x7fff001feecc = t99;
    *(uint8_t*)0x7fff001feecb = t100;
    *(uint8_t*)0x7fff001feeca = t101;
    *(uint8_t*)0x7fff001feec9 = t102;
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
    *(uint8_t*)0x7fff001fee27 = t103;
    *(uint8_t*)0x7fff001fee26 = t104;
    *(uint8_t*)0x7fff001fee25 = t105;
    *(uint8_t*)0x7fff001fee24 = t106;
    *(uint8_t*)0x7fff001fee23 = t107;
    *(uint8_t*)0x7fff001fee22 = t108;
    *(uint8_t*)0x7fff001fee21 = t109;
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
    *(uint8_t*)0x7fff001fef2f = t110;
    *(uint8_t*)0x7fff001fef2e = t111;
    *(uint8_t*)0x7fff001fef2d = t112;
    *(uint8_t*)0x7fff001fef2c = t113;
    *(uint8_t*)0x7fff001fef2b = t114;
    *(uint8_t*)0x7fff001fef2a = t115;
    *(uint8_t*)0x7fff001fef29 = t116;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t117;
    *(uint8_t*)0x7fff001fef3e = t118;
    *(uint8_t*)0x7fff001fef3d = t119;
    *(uint8_t*)0x7fff001fef3c = t120;
    *(uint8_t*)0x7fff001fef3b = t121;
    *(uint8_t*)0x7fff001fef3a = t122;
    *(uint8_t*)0x7fff001fef39 = t123;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t124;
    *(uint8_t*)0x7fff001fef46 = t125;
    *(uint8_t*)0x7fff001fef45 = t126;
    *(uint8_t*)0x7fff001fef44 = t127;
    *(uint8_t*)0x7fff001fef43 = t128;
    *(uint8_t*)0x7fff001fef42 = t129;
    *(uint8_t*)0x7fff001fef41 = t130;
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
    *(uint8_t*)0x7fff001fef67 = t131;
    *(uint8_t*)0x7fff001fef66 = t132;
    *(uint8_t*)0x7fff001fef65 = t133;
    *(uint8_t*)0x7fff001fef64 = t134;
    *(uint8_t*)0x7fff001fef63 = t135;
    *(uint8_t*)0x7fff001fef62 = t136;
    *(uint8_t*)0x7fff001fef61 = t137;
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
    *(uint8_t*)0x7fff001fef97 = t138;
    *(uint8_t*)0x7fff001fef96 = t139;
    *(uint8_t*)0x7fff001fef95 = t140;
    *(uint8_t*)0x7fff001fef94 = t141;
    *(uint8_t*)0x7fff001fef93 = t142;
    *(uint8_t*)0x7fff001fef92 = t143;
    *(uint8_t*)0x7fff001fef91 = t144;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t145;
    *(uint8_t*)0x7fff001fef9e = t146;
    *(uint8_t*)0x7fff001fef9d = t147;
    *(uint8_t*)0x7fff001fef9c = t148;
    *(uint8_t*)0x7fff001fef9b = t149;
    *(uint8_t*)0x7fff001fef9a = t150;
    *(uint8_t*)0x7fff001fef99 = t151;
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
    *(uint8_t*)0x7fff001fefb7 = t152;
    *(uint8_t*)0x7fff001fefb6 = t153;
    *(uint8_t*)0x7fff001fefb5 = t154;
    *(uint8_t*)0x7fff001fefb4 = t155;
    *(uint8_t*)0x7fff001fefb3 = t156;
    *(uint8_t*)0x7fff001fefb2 = t157;
    *(uint8_t*)0x7fff001fefb1 = t158;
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

    // 0x14039ced7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140228724: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140228735: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d78479: push rbp
    *(uint8_t*)0x7fff001fee37 = t131;
    *(uint8_t*)0x7fff001fee36 = t132;
    *(uint8_t*)0x7fff001fee35 = t133;
    *(uint8_t*)0x7fff001fee34 = t134;
    *(uint8_t*)0x7fff001fee33 = t135;
    *(uint8_t*)0x7fff001fee32 = t136;
    *(uint8_t*)0x7fff001fee31 = t137;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d784b0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe7ec32b002921ea4;

    // 0x140d784ba: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2826;

    // 0x140d784ec: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xa8b3f5bcb27d03c6;

    // 0x140d784f5: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x140d785f7: cmp rdi, r9
    *(bytes<0>*)<sym> = v2987;

    // 0x140d785fe: cmp r10, r9
    *(bytes<0>*)<sym> = v3166;

    // 0x140d7861c: cmp r8, rbx
    *(bytes<0>*)<sym> = v3184;

    // 0x140d78625: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d78649: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x9a;
    *(uint8_t*)0x7fff001fed9e = 0x57;
    *(uint8_t*)0x7fff001fed9d = 0xce;
    *(uint8_t*)0x7fff001fed9c = 0x95;
    *(uint8_t*)0x7fff001fed9b = 0x14;
    *(uint8_t*)0x7fff001fed9a = 0x73;
    *(uint8_t*)0x7fff001fed99 = 0x92;
    *(uint64_t*)0x7fff001fed98 = v3324;

    // 0x140d78670: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xcdbc70281b5483b7;

    // 0x140d78677: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3398;

    // 0x140d78687: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xcdbc70281b5483b8;

    // 0x140d7868f: mov dword ptr [rbp - 0x20], ebx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x140d78778: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6ac753982f855d37;

    // 0x140d78789: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3714;

    // 0x140d78879: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc901b4ae0f53a93;

    // 0x140d7888d: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4016;

    // 0x140d788a3: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4056;

    // 0x140d788aa: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4069;

    // 0x140d788de: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t159;
    *(uint8_t*)0x7fff001feda6 = t160;
    *(uint8_t*)0x7fff001feda5 = t161;
    *(uint8_t*)0x7fff001feda4 = t162;
    *(uint8_t*)0x7fff001feda3 = t163;
    *(uint8_t*)0x7fff001feda2 = t164;
    *(uint8_t*)0x7fff001feda1 = t165;
    *(uint64_t*)0x7fff001feda0 = v4119;

    // 0x140d78914: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x53;
    *(uint8_t*)0x7fff001fedfe = 0xbb;
    *(uint8_t*)0x7fff001fedfd = 0x56;
    *(uint8_t*)0x7fff001fedfc = 0x3d;
    *(uint8_t*)0x7fff001fedfb = 0xa6;
    *(uint8_t*)0x7fff001fedfa = 0xd0;
    *(uint8_t*)0x7fff001fedf9 = 0x91;
    *(uint64_t*)0x7fff001fedf8 = v4176;

    // 0x140d7891c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t166;
    *(uint8_t*)0x7fff001fee26 = t167;
    *(uint8_t*)0x7fff001fee25 = t168;
    *(uint8_t*)0x7fff001fee24 = t169;
    *(uint8_t*)0x7fff001fee23 = t170;
    *(uint8_t*)0x7fff001fee22 = t171;
    *(uint8_t*)0x7fff001fee21 = t172;
    *(uint64_t*)0x7fff001fee20 = v4189;

    // 0x140d78924: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t173;
    *(uint8_t*)0x7fff001fedb6 = t174;
    *(uint8_t*)0x7fff001fedb5 = t175;
    *(uint8_t*)0x7fff001fedb4 = t176;
    *(uint8_t*)0x7fff001fedb3 = t177;
    *(uint8_t*)0x7fff001fedb2 = t178;
    *(uint8_t*)0x7fff001fedb1 = t179;
    *(uint64_t*)0x7fff001fedb0 = v4202;

    // 0x140d7892f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v4215;

    // 0x140d7893d: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0x9a;
    *(uint8_t*)0x7fff001ff00e = 0x57;
    *(uint8_t*)0x7fff001ff00d = 0xce;
    *(uint8_t*)0x7fff001ff00c = 0x95;
    *(uint8_t*)0x7fff001ff00b = 0x14;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0x92;
    *(uint64_t*)0x7fff001ff008 = v3373;

    // 0x140d78a3a: cmp r9, rcx
    *(bytes<0>*)<sym> = t180;

    // 0x140d78a45: and ecx, eax
    *(bytes<0>*)<sym> = t181;

    // 0x140d78a4a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t182;
    *(uint8_t*)0x7fff001fee06 = t183;
    *(uint8_t*)0x7fff001fee05 = t184;
    *(uint8_t*)0x7fff001fee04 = t185;
    *(uint8_t*)0x7fff001fee03 = t186;
    *(uint8_t*)0x7fff001fee02 = t187;
    *(uint8_t*)0x7fff001fee01 = t188;
    *(uint64_t*)0x7fff001fee00 = v4541;

    // 0x140d78b00: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4754;

    // 0x140d78b5c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1455444f21dca7d1;

    // 0x140d78bae: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xae;
    *(uint8_t*)0x7fff001fee1e = 0xea;
    *(uint8_t*)0x7fff001fee1d = 0xe9;
    *(uint8_t*)0x7fff001fee1c = 0xf1;
    *(uint8_t*)0x7fff001fee1b = 0x34;
    *(uint8_t*)0x7fff001fee1a = 0x2;
    *(uint8_t*)0x7fff001fee19 = 0xf5;
    *(uint64_t*)0x7fff001fee18 = v4962;

    // 0x140d78bcf: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4799;

    // 0x140d78c02: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x40;
    *(uint8_t*)0x7fff001fedc6 = 0xf8;
    *(uint8_t*)0x7fff001fedc5 = 0x57;
    *(uint8_t*)0x7fff001fedc4 = 0xce;
    *(uint8_t*)0x7fff001fedc3 = 0xa9;
    *(uint8_t*)0x7fff001fedc2 = 0x55;
    *(uint8_t*)0x7fff001fedc1 = 0x5c;
    *(uint64_t*)0x7fff001fedc0 = v2824;

    // 0x140d78c0f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5104;

    // 0x140d78c35: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0xaa;
    *(uint8_t*)0x7fff001fee16 = 0x69;
    *(uint8_t*)0x7fff001fee15 = 0xe2;
    *(uint8_t*)0x7fff001fee14 = 0x1a;
    *(uint8_t*)0x7fff001fee13 = 0x13;
    *(uint8_t*)0x7fff001fee12 = 0x55;
    *(uint8_t*)0x7fff001fee11 = 0x83;
    *(uint64_t*)0x7fff001fee10 = v5140;

    // 0x140d78d19: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5056;

    // 0x140d78d78: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t189;
    *(uint8_t*)0x7fff001fee26 = t190;
    *(uint8_t*)0x7fff001fee25 = t191;
    *(uint8_t*)0x7fff001fee24 = t192;
    *(uint8_t*)0x7fff001fee23 = t193;
    *(uint8_t*)0x7fff001fee22 = t194;
    *(uint8_t*)0x7fff001fee21 = t195;
    *(uint64_t*)0x7fff001fee20 = v5537;

    // 0x140d78d80: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t189;
    *(uint8_t*)0x7fff001fee46 = t190;
    *(uint8_t*)0x7fff001fee45 = t191;
    *(uint8_t*)0x7fff001fee44 = t192;
    *(uint8_t*)0x7fff001fee43 = t193;
    *(uint8_t*)0x7fff001fee42 = t194;
    *(uint8_t*)0x7fff001fee41 = t195;
    *(uint64_t*)0x7fff001fee40 = v5537;

    // 0x140d78d83: mov qword ptr [r10 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
    *(uint64_t*)0x7fff001fee48 = v5519;

    // 0x140d78de7: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x9a;
    *(uint8_t*)0x7fff001fef36 = 0x57;
    *(uint8_t*)0x7fff001fef35 = 0xce;
    *(uint8_t*)0x7fff001fef34 = 0x95;
    *(uint8_t*)0x7fff001fef33 = 0x14;
    *(uint8_t*)0x7fff001fef32 = 0x73;
    *(uint8_t*)0x7fff001fef31 = 0x92;
    *(uint64_t*)0x7fff001fef30 = v5678;

    // 0x140d78df6: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t203;
    *(uint8_t*)0x7fff001fefb6 = t204;
    *(uint8_t*)0x7fff001fefb5 = t205;
    *(uint8_t*)0x7fff001fefb4 = t206;
    *(uint8_t*)0x7fff001fefb3 = t207;
    *(uint8_t*)0x7fff001fefb2 = t208;
    *(uint8_t*)0x7fff001fefb1 = t209;
    *(uint64_t*)0x7fff001fefb0 = v5699;

    // 0x140d78e37: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x29;
    *(uint8_t*)0x7fff001fefde = 0xfe;
    *(uint8_t*)0x7fff001fefdd = 0x9e;
    *(uint8_t*)0x7fff001fefdc = 0xfc;
    *(uint8_t*)0x7fff001fefdb = 0xbc;
    *(uint8_t*)0x7fff001fefda = 0xf3;
    *(uint8_t*)0x7fff001fefd9 = 0x60;
    *(uint64_t*)0x7fff001fefd8 = v5776;

    // 0x140d78e66: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x43;
    *(uint8_t*)0x7fff001fefe1 = 0x85;
    *(uint64_t*)0x7fff001fefe0 = v5825;

    // 0x14040ea9e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xea;
    *(uint64_t*)0x7fff001fee38 = 0x14040eaa3;

    // 0x14040eaab: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xea;
    *(uint64_t*)0x7fff001feff8 = 0x14040eaaf;

    // 0x9a57ce951473db12: add byte ptr [rax], al
    *(uint8_t*)0x9a57ce95147392aa = 0x32;
```
