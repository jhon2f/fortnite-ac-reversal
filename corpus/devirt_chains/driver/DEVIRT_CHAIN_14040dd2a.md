# Devirtualized pseudocode — chain driver_14040dd2a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040dd2a` |
| seed | `0x3e6a1b7dd7600e00` |
| insns_emulated | `700` |
| expected_insns | `513` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 633 |
| raw mem_writes | 951 |
| stmts after lifting | 1584 |
| constant-only writes before fold | 1070 |
| constant-only writes after fold  | 1070 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 585 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v4246 ^ v4242)
    t2 = (v4248 * v4242)
    t3 = (v4259 >> 0x3c)
    t4 = (v4268 >> 0x20)
    t5 = (v4270 >> (zext<64>(extract<7:0>(v4261)) & 0x3f))
    t6 = (v4277 ^ v4255)
    t7 = (v4294 * v4242)
    t8 = (v4307 ^ v4305)
    t9 = (v4309 * v4305)
   t10 = (v4320 >> 0x3c)
   t11 = (v4329 >> 0x20)
   t12 = (v4331 >> (zext<64>(extract<7:0>(v4322)) & 0x3f))
   t13 = (v4338 ^ v4316)
   t14 = (v4345 * v4305)
   t15 = (v4352 ^ v4301)
   t16 = (v4363 ^ v4356)
   t17 = (v4374 ^ v4372)
   t18 = (v4376 * v4372)
   t19 = (v4387 >> 0x3c)
   t20 = (v4396 >> 0x20)
   t21 = (v4398 >> (zext<64>(extract<7:0>(v4389)) & 0x3f))
   t22 = (v4405 ^ v4383)
   t23 = (v4412 * v4372)
   t24 = (v4419 ^ v4301)
   t25 = (v4432 ^ v4430)
   t26 = (v4434 * v4430)
   t27 = (v4445 >> 0x3c)
   t28 = (v4454 >> 0x20)
   t29 = (v4456 >> (zext<64>(extract<7:0>(v4447)) & 0x3f))
   t30 = (v4470 ^ v4423)
   t31 = (v4472 | v4365)
   t32 = (v4463 ^ v4441)
   t33 = (v4486 * v4430)
   t34 = (v4493 ^ v4301)
   t35 = (v4504 ^ v4497)
   t36 = (v4506 | v4479)
   t37 = concat(0x0, ((v4558 == 1) ? 0x1 : 0x0))
   t38 = (v4571 ^ v4569)
   t39 = (v4573 * v4569)
   t40 = (v4584 >> 0x3c)
   t41 = (v4593 >> 0x20)
   t42 = (v4595 >> (zext<64>(extract<7:0>(v4586)) & 0x3f))
   t43 = (v4602 ^ v4580)
   t44 = (v4609 * v4569)
   t45 = (v4616 ^ v4301)
   t46 = (v4627 + v4620)
   t47 = (v4661 + v4653)
   t48 = (v4713 - v4720)
   t49 = (v4730 + v4722)
   t50 = (v4244 - v4720)
   t51 = (v4839 - v4831)
   t52 = (v4849 + v4841)
   t53 = (v4908 - v4901)
   t54 = (v4918 + v4910)
   t55 = (v5006 - v5004)
   t56 = extract<63:56>(v2048)
   t57 = extract<55:48>(v2048)
   t58 = extract<47:40>(v2048)
   t59 = extract<39:32>(v2048)
   t60 = extract<31:24>(v2048)
   t61 = extract<23:16>(v2048)
   t62 = extract<15:8>(v2048)
   t63 = extract<63:56>(v2050)
   t64 = extract<55:48>(v2050)
   t65 = extract<47:40>(v2050)
   t66 = extract<39:32>(v2050)
   t67 = extract<31:24>(v2050)
   t68 = extract<23:16>(v2050)
   t69 = extract<15:8>(v2050)
   t70 = extract<63:56>(v2054)
   t71 = extract<55:48>(v2054)
   t72 = extract<47:40>(v2054)
   t73 = extract<39:32>(v2054)
   t74 = extract<31:24>(v2054)
   t75 = extract<23:16>(v2054)
   t76 = extract<15:8>(v2054)
   t77 = extract<63:56>(v2058)
   t78 = extract<55:48>(v2058)
   t79 = extract<47:40>(v2058)
   t80 = extract<39:32>(v2058)
   t81 = extract<31:24>(v2058)
   t82 = extract<23:16>(v2058)
   t83 = extract<15:8>(v2058)
   t84 = extract<63:56>(v2056)
   t85 = extract<55:48>(v2056)
   t86 = extract<47:40>(v2056)
   t87 = extract<39:32>(v2056)
   t88 = extract<31:24>(v2056)
   t89 = extract<23:16>(v2056)
   t90 = extract<15:8>(v2056)
   t91 = extract<63:56>(v2051)
   t92 = extract<55:48>(v2051)
   t93 = extract<47:40>(v2051)
   t94 = extract<39:32>(v2051)
   t95 = extract<31:24>(v2051)
   t96 = extract<23:16>(v2051)
   t97 = extract<15:8>(v2051)
   t98 = extract<63:56>(v2053)
   t99 = extract<55:48>(v2053)
  t100 = extract<47:40>(v2053)
  t101 = extract<39:32>(v2053)
  t102 = extract<31:24>(v2053)
  t103 = extract<23:16>(v2053)
  t104 = extract<15:8>(v2053)
  t105 = extract<63:56>(v2055)
  t106 = extract<55:48>(v2055)
  t107 = extract<47:40>(v2055)
  t108 = extract<39:32>(v2055)
  t109 = extract<31:24>(v2055)
  t110 = extract<23:16>(v2055)
  t111 = extract<15:8>(v2055)
  t112 = extract<63:56>(v2057)
  t113 = extract<55:48>(v2057)
  t114 = extract<47:40>(v2057)
  t115 = extract<39:32>(v2057)
  t116 = extract<31:24>(v2057)
  t117 = extract<23:16>(v2057)
  t118 = extract<15:8>(v2057)
  t119 = extract<63:56>(v2403)
  t120 = extract<55:48>(v2403)
  t121 = extract<47:40>(v2403)
  t122 = extract<39:32>(v2403)
  t123 = extract<31:24>(v2403)
  t124 = extract<23:16>(v2403)
  t125 = extract<15:8>(v2403)
  t126 = extract<63:56>(v2059)
  t127 = extract<55:48>(v2059)
  t128 = extract<47:40>(v2059)
  t129 = extract<39:32>(v2059)
  t130 = extract<31:24>(v2059)
  t131 = extract<23:16>(v2059)
  t132 = extract<15:8>(v2059)
  t133 = extract<63:56>(v2049)
  t134 = extract<55:48>(v2049)
  t135 = extract<47:40>(v2049)
  t136 = extract<39:32>(v2049)
  t137 = extract<31:24>(v2049)
  t138 = extract<23:16>(v2049)
  t139 = extract<15:8>(v2049)
  t140 = extract<63:56>(v2805)
  t141 = extract<55:48>(v2805)
  t142 = extract<47:40>(v2805)
  t143 = extract<39:32>(v2805)
  t144 = extract<31:24>(v2805)
  t145 = extract<23:16>(v2805)
  t146 = extract<15:8>(v2805)
  t147 = extract<63:56>(v2818)
  t148 = extract<55:48>(v2818)
  t149 = extract<47:40>(v2818)
  t150 = extract<39:32>(v2818)
  t151 = extract<31:24>(v2818)
  t152 = extract<23:16>(v2818)
  t153 = extract<15:8>(v2818)
  t154 = extract<63:56>(v2831)
  t155 = extract<55:48>(v2831)
  t156 = extract<47:40>(v2831)
  t157 = extract<39:32>(v2831)
  t158 = extract<31:24>(v2831)
  t159 = extract<23:16>(v2831)
  t160 = extract<15:8>(v2831)
  t161 = extract<63:56>(v2972)
  t162 = extract<55:48>(v2972)
  t163 = extract<47:40>(v2972)
  t164 = extract<39:32>(v2972)
  t165 = extract<31:24>(v2972)
  t166 = extract<23:16>(v2972)
  t167 = extract<15:8>(v2972)
  t168 = extract<63:56>(v2987)
  t169 = extract<55:48>(v2987)
  t170 = extract<47:40>(v2987)
  t171 = extract<39:32>(v2987)
  t172 = extract<31:24>(v2987)
  t173 = extract<23:16>(v2987)
  t174 = extract<15:8>(v2987)
  t175 = extract<63:56>(v3000)
  t176 = extract<55:48>(v3000)
  t177 = extract<47:40>(v3000)
  t178 = extract<39:32>(v3000)
  t179 = extract<31:24>(v3000)
  t180 = extract<23:16>(v3000)
  t181 = extract<15:8>(v3000)
  t182 = extract<63:56>(v4788)
  t183 = extract<55:48>(v4788)
  t184 = extract<47:40>(v4788)
  t185 = extract<39:32>(v4788)
  t186 = extract<31:24>(v4788)
  t187 = extract<23:16>(v4788)
  t188 = extract<15:8>(v4788)
  t189 = extract<63:56>(v5020)
  t190 = extract<55:48>(v5020)
  t191 = extract<47:40>(v5020)
  t192 = extract<39:32>(v5020)
  t193 = extract<31:24>(v5020)
  t194 = extract<23:16>(v5020)
  t195 = extract<15:8>(v5020)
  t196 = extract<63:56>(v5265)
  t197 = extract<55:48>(v5265)
  t198 = extract<47:40>(v5265)
  t199 = extract<39:32>(v5265)
  t200 = extract<31:24>(v5265)
  t201 = extract<23:16>(v5265)
  t202 = extract<15:8>(v5265)
  t203 = extract<63:56>(v5241)
  t204 = extract<55:48>(v5241)
  t205 = extract<47:40>(v5241)
  t206 = extract<39:32>(v5241)
  t207 = extract<31:24>(v5241)
  t208 = extract<23:16>(v5241)
  t209 = extract<15:8>(v5241)
  t210 = extract<63:56>(v5263)
  t211 = extract<55:48>(v5263)
  t212 = extract<47:40>(v5263)
  t213 = extract<39:32>(v5263)
  t214 = extract<31:24>(v5263)
  t215 = extract<23:16>(v5263)
  t216 = extract<15:8>(v5263)
  t217 = extract<63:56>(v5249)
  t218 = extract<55:48>(v5249)
  t219 = extract<47:40>(v5249)
  t220 = extract<39:32>(v5249)
  t221 = extract<31:24>(v5249)
  t222 = extract<23:16>(v5249)
  t223 = extract<15:8>(v5249)
  t224 = extract<63:56>(v5281)
  t225 = extract<55:48>(v5281)
  t226 = extract<47:40>(v5281)
  t227 = extract<39:32>(v5281)
  t228 = extract<31:24>(v5281)
  t229 = extract<23:16>(v5281)
  t230 = extract<15:8>(v5281)
  t231 = extract<63:56>(v5271)
  t232 = extract<55:48>(v5271)
  t233 = extract<47:40>(v5271)
  t234 = extract<39:32>(v5271)
  t235 = extract<31:24>(v5271)
  t236 = extract<23:16>(v5271)
  t237 = extract<15:8>(v5271)
  t238 = extract<63:56>(v5279)
  t239 = extract<55:48>(v5279)
  t240 = extract<47:40>(v5279)
  t241 = extract<39:32>(v5279)
  t242 = extract<31:24>(v5279)
  t243 = extract<23:16>(v5279)
  t244 = extract<15:8>(v5279)
  t245 = extract<63:56>(v5285)
  t246 = extract<55:48>(v5285)
  t247 = extract<47:40>(v5285)
  t248 = extract<39:32>(v5285)
  t249 = extract<31:24>(v5285)
  t250 = extract<23:16>(v5285)
  t251 = extract<15:8>(v5285)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14236a191: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1400931ac: mov rbp, rsp
    rbp = v2770;

    // 0x1400931b3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1400931bb: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1400931c4: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1400931cd: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1400931d9: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1400931e1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140093220: mov rdi, rsi
    rdi = v2892;

    // 0x14009323a: add rdx, r8
    rdx = v2924;

    // 0x140093257: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140093263: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x14009326f: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x140093277: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140093283: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1400932aa: mov rdi, rsi
    rdi = v2892;

    // 0x1400932c4: add rdx, r8
    rdx = v3059;

    // 0x1400932f3: mov rbx, r8
    rbx = v3097;

    // 0x140093307: mov rdi, rsi
    rdi = v2892;

    // 0x140093321: add rdx, r8
    rdx = v3164;

    // 0x14009333f: mov rdi, rsi
    rdi = v2892;

    // 0x140093359: add rdx, r8
    rdx = v3226;

    // 0x1400933be: sub rsi, r8
    rsi = v3327;

    // 0x1400933d1: add rdx, r8
    rdx = v3353;

    // 0x1400933d8: add rdx, rdi
    rdx = v3361;

    // 0x140093419: add rsi, rdi
    rsi = v3427;

    // 0x140093426: mov r11, r15
    r11 = v2985;

    // 0x140093429: xor r11, r9
    r11 = v3447;

    // 0x140093430: mov rcx, r11
    rcx = v3458;

    // 0x140093437: mov r8, r11
    r8 = v3458;

    // 0x14009344b: mov r14, r15
    r14 = v2985;

    // 0x14009344e: xor r14, rbx
    r14 = v3487;

    // 0x140093455: mov rcx, r14
    rcx = v3498;

    // 0x14009345c: mov rdi, r14
    rdi = v3498;

    // 0x14009348e: mov r11, r15
    r11 = v2985;

    // 0x140093491: xor r11, r8
    r11 = v3566;

    // 0x140093498: mov rcx, r11
    rcx = v3577;

    // 0x14009349f: mov rbx, r11
    rbx = v3577;

    // 0x1400934ca: mov rbx, r15
    rbx = v2985;

    // 0x1400934cd: xor rbx, r11
    rbx = v3633;

    // 0x1400934d4: mov rcx, rbx
    rcx = v3644;

    // 0x1400934db: mov r14, rbx
    r14 = v3644;

    // 0x14009350e: mov r11, r15
    r11 = v2985;

    // 0x140093511: xor r11, r8
    r11 = v3716;

    // 0x140093518: mov rcx, r11
    rcx = v3727;

    // 0x14009351f: mov r14, r11
    r14 = v3727;

    // 0x140093566: mov rdi, r15
    rdi = v2985;

    // 0x140093569: xor rdi, rsi
    rdi = v3817;

    // 0x140093570: mov rcx, rdi
    rcx = v3828;

    // 0x140093577: mov rdx, rdi
    rdx = v3828;

    // 0x14009358e: mov r11, r15
    r11 = v2985;

    // 0x140093591: xor r11, r9
    r11 = v3864;

    // 0x140093598: mov rcx, r11
    rcx = v3875;

    // 0x14009359f: mov rdi, r11
    rdi = v3875;

    // 0x1400935a6: shr rdi, cl
    rdi = v3890;

    // 0x1400935c1: mov r9, r15
    r9 = v2985;

    // 0x1400935c4: xor r9, rsi
    r9 = v3926;

    // 0x1400935cb: mov rcx, r9
    rcx = v3937;

    // 0x1400935d2: mov r11, r9
    r11 = v3937;

    // 0x140093614: sub r14, r8
    r14 = v4022;

    // 0x140093636: mov rdi, r15
    rdi = v2985;

    // 0x140093639: xor rdi, rsi
    rdi = v4053;

    // 0x140093640: mov rcx, rdi
    rcx = v4075;

    // 0x140093647: mov r11, rdi
    r11 = v4075;

    // 0x140093670: mov r9, rsi
    r9 = v4146;

    // 0x14009367d: xor r15, rdi
    r15 = v4150;

    // 0x140093684: mov rcx, r15
    rcx = v4159;

    // 0x14009368b: mov rsi, r15
    rsi = v4159;

    // 0x1400936a9: add r14, r8
    r14 = v3813;

    // 0x1400936ac: sub rsi, r14
    rsi = v4219;

    // 0x1400936b9: mov r15, qword ptr [rbp - 0x28]
    r15 = v2805;

    // 0x1400936bd: mov rdi, r15
    rdi = v4244;

    // 0x1400936c0: xor rdi, rdx
    rdi = t1;

    // 0x1400936c3: imul rdi, rdx
    rdi = t2;

    // 0x1400936c7: mov rcx, rdi
    rcx = v4255;

    // 0x1400936ca: shr rcx, 0x3c
    rcx = t3;

    // 0x1400936ce: mov rax, rdi
    rax = v4255;

    // 0x1400936d1: shr rax, 0x20
    rax = t4;

    // 0x1400936d5: shr rax, cl
    rax = t5;

    // 0x1400936e5: xor rax, rdi
    rax = t6;

    // 0x1400936e8: imul rax, rdx
    rax = t7;

    // 0x1400936f6: mov rsi, r15
    rsi = v4244;

    // 0x1400936f9: xor rsi, rdx
    rsi = t8;

    // 0x1400936fc: imul rsi, rdx
    rsi = t9;

    // 0x140093700: mov rcx, rsi
    rcx = v4316;

    // 0x140093703: shr rcx, 0x3c
    rcx = t10;

    // 0x140093707: mov rdi, rsi
    rdi = v4316;

    // 0x14009370a: shr rdi, 0x20
    rdi = t11;

    // 0x14009370e: shr rdi, cl
    rdi = t12;

    // 0x140093711: xor rdi, rsi
    rdi = t13;

    // 0x140093714: imul rdi, rdx
    rdi = t14;

    // 0x140093718: xor rdi, rax
    rdi = t15;

    // 0x140093725: xor rdx, rdi
    rdx = t16;

    // 0x140093732: mov r8, r15
    r8 = v4244;

    // 0x140093735: xor r8, rdi
    r8 = t17;

    // 0x140093738: imul r8, rdi
    r8 = t18;

    // 0x14009373c: mov rcx, r8
    rcx = v4383;

    // 0x14009373f: shr rcx, 0x3c
    rcx = t19;

    // 0x140093743: mov rsi, r8
    rsi = v4383;

    // 0x140093746: shr rsi, 0x20
    rsi = t20;

    // 0x14009374a: shr rsi, cl
    rsi = t21;

    // 0x14009374d: xor rsi, r8
    rsi = t22;

    // 0x140093750: imul rsi, rdi
    rsi = t23;

    // 0x140093754: xor rsi, rax
    rsi = t24;

    // 0x140093761: mov r8, r15
    r8 = v4244;

    // 0x140093764: xor r8, rdi
    r8 = t25;

    // 0x140093767: imul r8, rdi
    r8 = t26;

    // 0x14009376b: mov rcx, r8
    rcx = v4441;

    // 0x14009376e: shr rcx, 0x3c
    rcx = t27;

    // 0x140093772: mov rbx, r8
    rbx = v4441;

    // 0x140093775: shr rbx, 0x20
    rbx = t28;

    // 0x140093779: shr rbx, cl
    rbx = t29;

    // 0x140093786: xor rcx, rsi
    rcx = t30;

    // 0x140093789: or rcx, rdx
    rcx = t31;

    // 0x14009378c: xor rbx, r8
    rbx = t32;

    // 0x14009378f: imul rbx, rdi
    rbx = t33;

    // 0x140093793: xor rbx, rax
    rbx = t34;

    // 0x1400937a0: xor rdx, rbx
    rdx = t35;

    // 0x1400937a7: mov rsi, r10
    rsi = v3325;

    // 0x1400937bd: sub r8, r9
    r8 = v4530;

    // 0x1400937ca: or rdx, rcx
    rdx = t36;

    // 0x1400937cd: sete r10b
    r10 = t37;

    // 0x1400937de: mov rdx, r15
    rdx = v4244;

    // 0x1400937e1: xor rdx, rdi
    rdx = t38;

    // 0x1400937e4: imul rdx, rdi
    rdx = t39;

    // 0x1400937e8: mov rcx, rdx
    rcx = v4580;

    // 0x1400937eb: shr rcx, 0x3c
    rcx = t40;

    // 0x1400937ef: mov rsi, rdx
    rsi = v4580;

    // 0x1400937f2: shr rsi, 0x20
    rsi = t41;

    // 0x1400937f6: shr rsi, cl
    rsi = t42;

    // 0x1400937f9: xor rsi, rdx
    rsi = t43;

    // 0x1400937fc: imul rsi, rdi
    rsi = t44;

    // 0x140093800: xor rsi, rax
    rsi = t45;

    // 0x14009380d: add rcx, rsi
    rcx = t46;

    // 0x140093810: sub rsi, r14
    rsi = v4620;

    // 0x140093813: sub rsi, r11
    rsi = v4637;

    // 0x140093816: sub rsi, r8
    rsi = v4645;

    // 0x140093823: add rdx, rsi
    rdx = t47;

    // 0x140093826: mov r11, qword ptr [rbp - 0x58]
    r11 = v2792;

    // 0x14009382a: add r9, r11
    r9 = v4671;

    // 0x14009382d: add r9, r8
    r9 = v4673;

    // 0x140093841: add rax, rdx
    rax = v4691;

    // 0x140093851: mov r8, qword ptr [rbp - 0x40]
    r8 = v2987;

    // 0x140093855: sub rdx, r8
    rdx = t48;

    // 0x140093862: add rsi, rdx
    rsi = t49;

    // 0x140093865: mov r14, qword ptr [rbp - 0x10]
    r14 = v4190;

    // 0x140093869: or r12, r14
    r12 = v4740;

    // 0x140093870: sub r15, r8
    r15 = t50;

    // 0x140093873: sub r15, rsi
    r15 = v4753;

    // 0x140093876: or rbx, r10
    rbx = v4562;

    // 0x14009387d: add r15, rsi
    r15 = v4749;

    // 0x140093880: add r15, r8
    r15 = v4720;

    // 0x140093883: mov r9, qword ptr [rbp - 0x20]
    r9 = v2673;

    // 0x14009389b: mov r8, qword ptr [rbp - 0x30]
    r8 = v2959;

    // 0x1400938a2: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2818;

    // 0x1400938a6: sub rdi, rdx
    rdi = t51;

    // 0x1400938b3: add rsi, rdi
    rsi = t52;

    // 0x1400938c3: or r12, rbx
    r12 = v4769;

    // 0x1400938ca: add rdi, rsi
    rdi = v4861;

    // 0x1400938de: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2972;

    // 0x1400938e2: sub rdi, rdx
    rdi = t53;

    // 0x1400938ef: add rsi, rdi
    rsi = t54;

    // 0x140093903: add rdi, rsi
    rdi = v4930;

    // 0x14009390d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2985;

    // 0x140093926: add rdx, qword ptr [rbp - 0x38]
    rdx = v3097;

    // 0x140093931: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2831;

    // 0x140093935: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3000;

    // 0x140093939: sub rsi, rdx
    rsi = t55;

    // 0x140093940: add rsi, rdx
    rsi = v5004;

    // 0x14009396f: mov rsi, r11
    rsi = v4671;

    // 0x140093982: add rdx, rcx
    rdx = v5085;

    // 0x14009399a: or rcx, r14
    rcx = v5125;

    // 0x1400939a7: imul rsi, rcx
    rsi = v5139;

    // 0x1400939b5: imul rdx, rcx
    rdx = v5145;

    // 0x1400939ca: mov rdx, rsi
    rdx = v5141;

    // 0x1400939d0: add rdx, rcx
    rdx = v5167;

    // 0x1400939e3: mov r12, r9
    r12 = v4796;

    // 0x1400939ea: pop rbp
    rbp = v2057;

    // 0x1403ee2d1: mov rsp, r12
    rsp = v5201;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4788;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v4880;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v4942;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v4985;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v5020;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v5259;

    // 0x1401c07ec: mov rsi, r8
    rsi = v5235;

    // 0x1401c07f4: mov r15, rcx
    r15 = v5229;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2951;

    // 0x1401c0824: mov r8, rbx
    r8 = v5430;

    // 0x1401c082b: mov r13, r8
    r13 = v5440;

    // 0x1401c0832: mov rcx, r8
    rcx = v5440;

    // 0x1401c0843: xor r13, rbx
    r13 = 0x8681c1b2370bded3;

    // 0x1401c0861: imul r14, rax
    r14 = 0x2cb417800;

    // 0x1401c08b8: xor rbp, rax
    rbp = 0x6e0ef6515c7010d0;

    // 0x1401c08bb: mov r9, rcx
    r9 = v5522;

    // 0x1401c08c5: imul r12, r13
    r12 = 0xc7ac1462e6ef78ba;

    // 0x1401c08d3: mov r8, rbp
    r8 = v5557;

    // 0x14014ff78: mov rsi, r8
    rsi = v5594;

    // 0x14014ff7b: mov rax, rcx
    rax = v5573;

    // 0x14014ff88: mov r10, rsi
    r10 = v5664;

    // 0x14014ff8f: mov rbx, r10
    rbx = v5672;

    // 0x14014ff96: mov rcx, r10
    rcx = v5672;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v5540;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v5566;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v5728;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v5791;

    // 0x140097d94: mov rax, rcx
    rax = v5768;

    // 0x140097da1: mov r10, rcx
    r10 = v5768;

    // 0x140097da8: mov rsi, r10
    rsi = v5849;

    // 0x140097daf: mov rcx, r10
    rcx = v5849;

    // 0x140097db6: shr rsi, cl
    rsi = v5855;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v5904;

    // 0x140097e1c: mov rax, r10
    rax = v5941;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t56;
    *(uint8_t*)0x7fff001fee4e = t57;
    *(uint8_t*)0x7fff001fee4d = t58;
    *(uint8_t*)0x7fff001fee4c = t59;
    *(uint8_t*)0x7fff001fee4b = t60;
    *(uint8_t*)0x7fff001fee4a = t61;
    *(uint8_t*)0x7fff001fee49 = t62;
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
    *(uint8_t*)0x7fff001fee77 = t63;
    *(uint8_t*)0x7fff001fee76 = t64;
    *(uint8_t*)0x7fff001fee75 = t65;
    *(uint8_t*)0x7fff001fee74 = t66;
    *(uint8_t*)0x7fff001fee73 = t67;
    *(uint8_t*)0x7fff001fee72 = t68;
    *(uint8_t*)0x7fff001fee71 = t69;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t70;
    *(uint8_t*)0x7fff001fee96 = t71;
    *(uint8_t*)0x7fff001fee95 = t72;
    *(uint8_t*)0x7fff001fee94 = t73;
    *(uint8_t*)0x7fff001fee93 = t74;
    *(uint8_t*)0x7fff001fee92 = t75;
    *(uint8_t*)0x7fff001fee91 = t76;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t77;
    *(uint8_t*)0x7fff001feece = t78;
    *(uint8_t*)0x7fff001feecd = t79;
    *(uint8_t*)0x7fff001feecc = t80;
    *(uint8_t*)0x7fff001feecb = t81;
    *(uint8_t*)0x7fff001feeca = t82;
    *(uint8_t*)0x7fff001feec9 = t83;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee27 = t84;
    *(uint8_t*)0x7fff001fee26 = t85;
    *(uint8_t*)0x7fff001fee25 = t86;
    *(uint8_t*)0x7fff001fee24 = t87;
    *(uint8_t*)0x7fff001fee23 = t88;
    *(uint8_t*)0x7fff001fee22 = t89;
    *(uint8_t*)0x7fff001fee21 = t90;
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
    *(uint8_t*)0x7fff001fef2f = t91;
    *(uint8_t*)0x7fff001fef2e = t92;
    *(uint8_t*)0x7fff001fef2d = t93;
    *(uint8_t*)0x7fff001fef2c = t94;
    *(uint8_t*)0x7fff001fef2b = t95;
    *(uint8_t*)0x7fff001fef2a = t96;
    *(uint8_t*)0x7fff001fef29 = t97;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t98;
    *(uint8_t*)0x7fff001fef3e = t99;
    *(uint8_t*)0x7fff001fef3d = t100;
    *(uint8_t*)0x7fff001fef3c = t101;
    *(uint8_t*)0x7fff001fef3b = t102;
    *(uint8_t*)0x7fff001fef3a = t103;
    *(uint8_t*)0x7fff001fef39 = t104;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t105;
    *(uint8_t*)0x7fff001fef46 = t106;
    *(uint8_t*)0x7fff001fef45 = t107;
    *(uint8_t*)0x7fff001fef44 = t108;
    *(uint8_t*)0x7fff001fef43 = t109;
    *(uint8_t*)0x7fff001fef42 = t110;
    *(uint8_t*)0x7fff001fef41 = t111;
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
    *(uint8_t*)0x7fff001fef67 = t112;
    *(uint8_t*)0x7fff001fef66 = t113;
    *(uint8_t*)0x7fff001fef65 = t114;
    *(uint8_t*)0x7fff001fef64 = t115;
    *(uint8_t*)0x7fff001fef63 = t116;
    *(uint8_t*)0x7fff001fef62 = t117;
    *(uint8_t*)0x7fff001fef61 = t118;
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
    *(uint8_t*)0x7fff001fef97 = t119;
    *(uint8_t*)0x7fff001fef96 = t120;
    *(uint8_t*)0x7fff001fef95 = t121;
    *(uint8_t*)0x7fff001fef94 = t122;
    *(uint8_t*)0x7fff001fef93 = t123;
    *(uint8_t*)0x7fff001fef92 = t124;
    *(uint8_t*)0x7fff001fef91 = t125;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t126;
    *(uint8_t*)0x7fff001fef9e = t127;
    *(uint8_t*)0x7fff001fef9d = t128;
    *(uint8_t*)0x7fff001fef9c = t129;
    *(uint8_t*)0x7fff001fef9b = t130;
    *(uint8_t*)0x7fff001fef9a = t131;
    *(uint8_t*)0x7fff001fef99 = t132;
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
    *(uint8_t*)0x7fff001fefb7 = t133;
    *(uint8_t*)0x7fff001fefb6 = t134;
    *(uint8_t*)0x7fff001fefb5 = t135;
    *(uint8_t*)0x7fff001fefb4 = t136;
    *(uint8_t*)0x7fff001fefb3 = t137;
    *(uint8_t*)0x7fff001fefb2 = t138;
    *(uint8_t*)0x7fff001fefb1 = t139;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14040dd41: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14236a1a2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14236a1b3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1400931ab: push rbp
    *(uint8_t*)0x7fff001fee37 = t112;
    *(uint8_t*)0x7fff001fee36 = t113;
    *(uint8_t*)0x7fff001fee35 = t114;
    *(uint8_t*)0x7fff001fee34 = t115;
    *(uint8_t*)0x7fff001fee33 = t116;
    *(uint8_t*)0x7fff001fee32 = t117;
    *(uint8_t*)0x7fff001fee31 = t118;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1400931b7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x2;
    *(uint8_t*)0x7fff001fedde = 0x6b;
    *(uint8_t*)0x7fff001feddd = 0xbf;
    *(uint8_t*)0x7fff001feddc = 0x96;
    *(uint8_t*)0x7fff001feddb = 0xc2;
    *(uint8_t*)0x7fff001fedda = 0x5e;
    *(uint8_t*)0x7fff001fedd9 = 0x1f;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1400931c0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t140;
    *(uint8_t*)0x7fff001fee0e = t141;
    *(uint8_t*)0x7fff001fee0d = t142;
    *(uint8_t*)0x7fff001fee0c = t143;
    *(uint8_t*)0x7fff001fee0b = t144;
    *(uint8_t*)0x7fff001fee0a = t145;
    *(uint8_t*)0x7fff001fee09 = t146;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x1400931c9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t147;
    *(uint8_t*)0x7fff001fedce = t148;
    *(uint8_t*)0x7fff001fedcd = t149;
    *(uint8_t*)0x7fff001fedcc = t150;
    *(uint8_t*)0x7fff001fedcb = t151;
    *(uint8_t*)0x7fff001fedca = t152;
    *(uint8_t*)0x7fff001fedc9 = t153;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x1400931d5: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t154;
    *(uint8_t*)0x7fff001fedc6 = t155;
    *(uint8_t*)0x7fff001fedc5 = t156;
    *(uint8_t*)0x7fff001fedc4 = t157;
    *(uint8_t*)0x7fff001fedc3 = t158;
    *(uint8_t*)0x7fff001fedc2 = t159;
    *(uint8_t*)0x7fff001fedc1 = t160;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x140093200: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe12c15d340131641;

    // 0x140093203: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140093213: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xe12c15d340131642;

    // 0x14009325f: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v2959;

    // 0x14009326b: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t161;
    *(uint8_t*)0x7fff001fede6 = t162;
    *(uint8_t*)0x7fff001fede5 = t163;
    *(uint8_t*)0x7fff001fede4 = t164;
    *(uint8_t*)0x7fff001fede3 = t165;
    *(uint8_t*)0x7fff001fede2 = t166;
    *(uint8_t*)0x7fff001fede1 = t167;
    *(uint64_t*)0x7fff001fede0 = v2972;

    // 0x14009327f: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t168;
    *(uint8_t*)0x7fff001fedf6 = t169;
    *(uint8_t*)0x7fff001fedf5 = t170;
    *(uint8_t*)0x7fff001fedf4 = t171;
    *(uint8_t*)0x7fff001fedf3 = t172;
    *(uint8_t*)0x7fff001fedf2 = t173;
    *(uint8_t*)0x7fff001fedf1 = t174;
    *(uint64_t*)0x7fff001fedf0 = v2987;

    // 0x14009328b: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t175;
    *(uint8_t*)0x7fff001fedd6 = t176;
    *(uint8_t*)0x7fff001fedd5 = t177;
    *(uint8_t*)0x7fff001fedd4 = t178;
    *(uint8_t*)0x7fff001fedd3 = t179;
    *(uint8_t*)0x7fff001fedd2 = t180;
    *(uint8_t*)0x7fff001fedd1 = t181;
    *(uint64_t*)0x7fff001fedd0 = v3000;

    // 0x140093299: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001ff03f = 0xc;
    *(uint8_t*)0x7fff001ff03e = 0x3c;
    *(uint8_t*)0x7fff001ff03d = 0xf7;
    *(uint8_t*)0x7fff001ff03c = 0xb1;
    *(uint8_t*)0x7fff001ff03b = 0x36;
    *(uint8_t*)0x7fff001ff03a = 0x9b;
    *(uint8_t*)0x7fff001ff039 = 0xd7;
    *(uint64_t*)0x7fff001ff038 = v2951;

    // 0x1400932d4: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x45;
    *(uint8_t*)0x7fff001fedee = 0x35;
    *(uint8_t*)0x7fff001feded = 0x2c;
    *(uint8_t*)0x7fff001fedec = 0x50;
    *(uint8_t*)0x7fff001fedeb = 0x44;
    *(uint8_t*)0x7fff001fedea = 0xd2;
    *(uint8_t*)0x7fff001fede9 = 0x56;
    *(uint64_t*)0x7fff001fede8 = v3077;

    // 0x1400932ef: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3097;

    // 0x1400932f6: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3097;

    // 0x14009332e: mov qword ptr [rdi + rdx], rbx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3118;

    // 0x140093375: mov dword ptr [r8 + rdx], edi
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x12;
    *(uint8_t*)0x7fff001ff021 = 0x4f;
    *(uint8_t*)0x7fff001ff020 = 0x80;
    *(uint32_t*)0x7fff001ff020 = 0x124f80;

    // 0x1400933b4: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x76fe747be725c4e4;

    // 0x140093533: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v3439;

    // 0x14009354e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x41139395857839ec;

    // 0x140093600: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v2673;

    // 0x140093632: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v2985;

    // 0x140093669: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xedc4a6e8fa6f39ef;

    // 0x14009369b: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4190;

    // 0x140093887: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = 0x5b;
    *(uint8_t*)0x7fff001fee46 = 0xfd;
    *(uint8_t*)0x7fff001fee45 = 0x34;
    *(uint8_t*)0x7fff001fee44 = 0xdc;
    *(uint8_t*)0x7fff001fee43 = 0xac;
    *(uint8_t*)0x7fff001fee42 = 0x50;
    *(uint8_t*)0x7fff001fee41 = 0x1;
    *(uint64_t*)0x7fff001fee40 = v4703;

    // 0x14009388a: mov qword ptr [r9 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t182;
    *(uint8_t*)0x7fff001fee4e = t183;
    *(uint8_t*)0x7fff001fee4d = t184;
    *(uint8_t*)0x7fff001fee4c = t185;
    *(uint8_t*)0x7fff001fee4b = t186;
    *(uint8_t*)0x7fff001fee4a = t187;
    *(uint8_t*)0x7fff001fee49 = t188;
    *(uint64_t*)0x7fff001fee48 = v4788;

    // 0x1400938cd: mov qword ptr [r9 + 0x30], rdi
    *(uint64_t*)0x7fff001fee70 = v4880;

    // 0x140093906: mov qword ptr [r9 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = 0x99;
    *(uint8_t*)0x7fff001fef2e = 0xca;
    *(uint8_t*)0x7fff001fef2d = 0x7;
    *(uint8_t*)0x7fff001fef2c = 0xdd;
    *(uint8_t*)0x7fff001fef2b = 0x46;
    *(uint8_t*)0x7fff001fef2a = 0x6b;
    *(uint8_t*)0x7fff001fef29 = 0x8f;
    *(uint64_t*)0x7fff001fef28 = v4942;

    // 0x14009392a: mov qword ptr [r9 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v4985;

    // 0x140093943: mov qword ptr [r9 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t189;
    *(uint8_t*)0x7fff001fefb6 = t190;
    *(uint8_t*)0x7fff001fefb5 = t191;
    *(uint8_t*)0x7fff001fefb4 = t192;
    *(uint8_t*)0x7fff001fefb3 = t193;
    *(uint8_t*)0x7fff001fefb2 = t194;
    *(uint8_t*)0x7fff001fefb1 = t195;
    *(uint64_t*)0x7fff001fefb0 = v5020;

    // 0x140093964: mov qword ptr [r9 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5050;

    // 0x140093985: mov qword ptr [r9 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v5093;

    // 0x1403ee2d4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xe2;
    *(uint64_t*)0x7fff001fee38 = 0x1403ee2d9;

    // 0x1403ee2e1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xe2;
    *(uint64_t*)0x7fff001feff8 = 0x1403ee2e5;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t196;
    *(uint8_t*)0x7fff001feff6 = t197;
    *(uint8_t*)0x7fff001feff5 = t198;
    *(uint8_t*)0x7fff001feff4 = t199;
    *(uint8_t*)0x7fff001feff3 = t200;
    *(uint8_t*)0x7fff001feff2 = t201;
    *(uint8_t*)0x7fff001feff1 = t202;
    *(uint64_t*)0x7fff001feff0 = v5265;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t203;
    *(uint8_t*)0x7fff001fefee = t204;
    *(uint8_t*)0x7fff001fefed = t205;
    *(uint8_t*)0x7fff001fefec = t206;
    *(uint8_t*)0x7fff001fefeb = t207;
    *(uint8_t*)0x7fff001fefea = t208;
    *(uint8_t*)0x7fff001fefe9 = t209;
    *(uint64_t*)0x7fff001fefe8 = v5241;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t210;
    *(uint8_t*)0x7fff001fefe6 = t211;
    *(uint8_t*)0x7fff001fefe5 = t212;
    *(uint8_t*)0x7fff001fefe4 = t213;
    *(uint8_t*)0x7fff001fefe3 = t214;
    *(uint8_t*)0x7fff001fefe2 = t215;
    *(uint8_t*)0x7fff001fefe1 = t216;
    *(uint64_t*)0x7fff001fefe0 = v5263;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v5239;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t217;
    *(uint8_t*)0x7fff001fefd6 = t218;
    *(uint8_t*)0x7fff001fefd5 = t219;
    *(uint8_t*)0x7fff001fefd4 = t220;
    *(uint8_t*)0x7fff001fefd3 = t221;
    *(uint8_t*)0x7fff001fefd2 = t222;
    *(uint8_t*)0x7fff001fefd1 = t223;
    *(uint64_t*)0x7fff001fefd0 = v5249;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t224;
    *(uint8_t*)0x7fff001fefce = t225;
    *(uint8_t*)0x7fff001fefcd = t226;
    *(uint8_t*)0x7fff001fefcc = t227;
    *(uint8_t*)0x7fff001fefcb = t228;
    *(uint8_t*)0x7fff001fefca = t229;
    *(uint8_t*)0x7fff001fefc9 = t230;
    *(uint64_t*)0x7fff001fefc8 = v5281;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t231;
    *(uint8_t*)0x7fff001fefc6 = t232;
    *(uint8_t*)0x7fff001fefc5 = t233;
    *(uint8_t*)0x7fff001fefc4 = t234;
    *(uint8_t*)0x7fff001fefc3 = t235;
    *(uint8_t*)0x7fff001fefc2 = t236;
    *(uint8_t*)0x7fff001fefc1 = t237;
    *(uint64_t*)0x7fff001fefc0 = v5271;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t238;
    *(uint8_t*)0x7fff001fefbe = t239;
    *(uint8_t*)0x7fff001fefbd = t240;
    *(uint8_t*)0x7fff001fefbc = t241;
    *(uint8_t*)0x7fff001fefbb = t242;
    *(uint8_t*)0x7fff001fefba = t243;
    *(uint8_t*)0x7fff001fefb9 = t244;
    *(uint64_t*)0x7fff001fefb8 = v5279;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t245;
    *(uint8_t*)0x7fff001fef16 = t246;
    *(uint8_t*)0x7fff001fef15 = t247;
    *(uint8_t*)0x7fff001fef14 = t248;
    *(uint8_t*)0x7fff001fef13 = t249;
    *(uint8_t*)0x7fff001fef12 = t250;
    *(uint8_t*)0x7fff001fef11 = t251;
    *(uint64_t*)0x7fff001fef10 = v5285;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x2;
    *(uint8_t*)0x7fff001feed3 = 0xcb;
    *(uint8_t*)0x7fff001feed2 = 0x41;
    *(uint8_t*)0x7fff001feed1 = 0x78;
    *(uint64_t*)0x7fff001feed0 = v5502;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x16;
    *(uint8_t*)0x7fff001feec9 = 0xbb;
    *(uint64_t*)0x7fff001feec8 = v5413;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = 0x99;
    *(uint8_t*)0x7fff001feec6 = 0xca;
    *(uint8_t*)0x7fff001feec5 = 0x7;
    *(uint8_t*)0x7fff001feec4 = 0xdd;
    *(uint8_t*)0x7fff001feec3 = 0x46;
    *(uint8_t*)0x7fff001feec2 = 0x6b;
    *(uint8_t*)0x7fff001feec1 = 0x8f;
    *(uint64_t*)0x7fff001feec0 = v5411;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = 0xc;
    *(uint8_t*)0x7fff001feebe = 0x3c;
    *(uint8_t*)0x7fff001feebd = 0xf7;
    *(uint8_t*)0x7fff001feebc = 0xb1;
    *(uint8_t*)0x7fff001feebb = 0x36;
    *(uint8_t*)0x7fff001feeba = 0x9b;
    *(uint8_t*)0x7fff001feeb9 = 0xd7;
    *(uint64_t*)0x7fff001feeb8 = v5430;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = 0x6e;
    *(uint8_t*)0x7fff001fee86 = 0xe;
    *(uint8_t*)0x7fff001fee85 = 0xf6;
    *(uint8_t*)0x7fff001fee84 = 0x51;
    *(uint8_t*)0x7fff001fee83 = 0x5c;
    *(uint8_t*)0x7fff001fee82 = 0x70;
    *(uint8_t*)0x7fff001fee81 = 0x10;
    *(uint64_t*)0x7fff001fee80 = v5664;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v5701;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = 0x16;
    *(uint8_t*)0x7fff001fee76 = 0xe1;
    *(uint8_t*)0x7fff001fee75 = 0x72;
    *(uint8_t*)0x7fff001fee74 = 0x3a;
    *(uint8_t*)0x7fff001fee73 = 0xc;
    *(uint8_t*)0x7fff001fee72 = 0x47;
    *(uint8_t*)0x7fff001fee71 = 0x6b;
    *(uint64_t*)0x7fff001fee70 = v5714;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
