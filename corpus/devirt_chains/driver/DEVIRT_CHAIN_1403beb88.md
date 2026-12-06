# Devirtualized pseudocode — chain driver_1403beb88

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403beb88` |
| seed | `0xb8fd162dc78944e9` |
| insns_emulated | `4000` |
| expected_insns | `699` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd7ffbe321590cf1e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 672 |
| raw mem_writes | 7421 |
| stmts after lifting | 8093 |
| constant-only writes before fold | 7553 |
| constant-only writes after fold  | 7553 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 6983 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xd7ffbe321590b5d0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd7ffbe321590cf20
```

## CSE common sub-expressions

```
    t1 = (v4338 ^ v4334)
    t2 = (v4340 * v4334)
    t3 = (v4351 >> 0x3c)
    t4 = (v4360 >> 0x20)
    t5 = (v4362 >> (zext<64>(extract<7:0>(v4353)) & 0x3f))
    t6 = (v4369 ^ v4347)
    t7 = (v4385 ^ v4383)
    t8 = (v4387 * v4383)
    t9 = (v4398 >> 0x3c)
   t10 = (v4407 >> 0x20)
   t11 = (v4409 >> (zext<64>(extract<7:0>(v4400)) & 0x3f))
   t12 = (v4376 * v4334)
   t13 = (v4416 ^ v4394)
   t14 = (v4427 * v4383)
   t15 = (v4423 ^ v4434)
   t16 = (v4447 ^ v4445)
   t17 = (v4449 * v4445)
   t18 = (v4460 >> 0x3c)
   t19 = (v4469 >> 0x20)
   t20 = (v4471 >> (zext<64>(extract<7:0>(v4462)) & 0x3f))
   t21 = (v4485 ^ v4438)
   t22 = (v4478 ^ v4456)
   t23 = (v4507 * v4445)
   t24 = (v4514 ^ v4434)
   t25 = (v4525 ^ v4518)
   t26 = (v4581 | v4527)
   t27 = concat(extract<63:8>(v4494), ((v4588 == 1) ? 0x1 : 0x0))
   t28 = (v4594 ^ v4592)
   t29 = (v4596 * v4592)
   t30 = (v4607 >> 0x3c)
   t31 = (v4616 >> 0x20)
   t32 = (v4618 >> (zext<64>(extract<7:0>(v4609)) & 0x3f))
   t33 = (v4625 ^ v4603)
   t34 = (v4632 * v4592)
   t35 = (v4639 ^ v4434)
   t36 = (v4657 ^ v4650)
   t37 = concat(0x0, ((v4664 == 1) ? 0x1 : 0x0))
   t38 = (v4705 ^ v4703)
   t39 = (v4707 * v4703)
   t40 = (v4718 >> 0x3c)
   t41 = (v4727 >> 0x20)
   t42 = (v4729 >> (zext<64>(extract<7:0>(v4720)) & 0x3f))
   t43 = (v4736 ^ v4714)
   t44 = (v4743 * v4703)
   t45 = (v4750 ^ v4434)
   t46 = (v4801 + v4793)
   t47 = (v5348 * v5350)
   t48 = (v5350 - v5356)
   t49 = (v5352 - v5356)
   t50 = (v5515 | v4527)
   t51 = (v5517 | v4487)
   t52 = concat(extract<63:8>(v5460), ((v5540 == 0) ? 0x1 : 0x0))
   t53 = concat(extract<63:8>(v5460), (((v5540 == 0) ? 0x1 : 0x0) | 0x1))
   t54 = concat(extract<63:8>(v5460), ((((v5540 == 0) ? 0x1 : 0x0) | 0x1) & 0xb))
   t55 = zext<?>(v5596)
   t56 = (v5606 * v5599)
   t57 = (v5612 + v5608)
   t58 = (v5614 * v2809)
   t59 = concat(extract<63:8>(v5801), 0x1)
   t60 = (v5843 * v5845)
   t61 = (v5845 - v5851)
   t62 = (v5847 - v5851)
   t63 = (v5851 + v5870)
   t64 = (v5874 - v5870)
   t65 = (v5853 - v5870)
   t66 = (v5949 + v4754)
   t67 = extract<63:56>(v2048)
   t68 = extract<55:48>(v2048)
   t69 = extract<47:40>(v2048)
   t70 = extract<39:32>(v2048)
   t71 = extract<31:24>(v2048)
   t72 = extract<23:16>(v2048)
   t73 = extract<15:8>(v2048)
   t74 = extract<63:56>(v2050)
   t75 = extract<55:48>(v2050)
   t76 = extract<47:40>(v2050)
   t77 = extract<39:32>(v2050)
   t78 = extract<31:24>(v2050)
   t79 = extract<23:16>(v2050)
   t80 = extract<15:8>(v2050)
   t81 = extract<63:56>(v2054)
   t82 = extract<55:48>(v2054)
   t83 = extract<47:40>(v2054)
   t84 = extract<39:32>(v2054)
   t85 = extract<31:24>(v2054)
   t86 = extract<23:16>(v2054)
   t87 = extract<15:8>(v2054)
   t88 = extract<63:56>(v2058)
   t89 = extract<55:48>(v2058)
   t90 = extract<47:40>(v2058)
   t91 = extract<39:32>(v2058)
   t92 = extract<31:24>(v2058)
   t93 = extract<23:16>(v2058)
   t94 = extract<15:8>(v2058)
   t95 = extract<63:56>(v2056)
   t96 = extract<55:48>(v2056)
   t97 = extract<47:40>(v2056)
   t98 = extract<39:32>(v2056)
   t99 = extract<31:24>(v2056)
  t100 = extract<23:16>(v2056)
  t101 = extract<15:8>(v2056)
  t102 = extract<63:56>(v2051)
  t103 = extract<55:48>(v2051)
  t104 = extract<47:40>(v2051)
  t105 = extract<39:32>(v2051)
  t106 = extract<31:24>(v2051)
  t107 = extract<23:16>(v2051)
  t108 = extract<15:8>(v2051)
  t109 = extract<63:56>(v2053)
  t110 = extract<55:48>(v2053)
  t111 = extract<47:40>(v2053)
  t112 = extract<39:32>(v2053)
  t113 = extract<31:24>(v2053)
  t114 = extract<23:16>(v2053)
  t115 = extract<15:8>(v2053)
  t116 = extract<63:56>(v2055)
  t117 = extract<55:48>(v2055)
  t118 = extract<47:40>(v2055)
  t119 = extract<39:32>(v2055)
  t120 = extract<31:24>(v2055)
  t121 = extract<23:16>(v2055)
  t122 = extract<15:8>(v2055)
  t123 = extract<63:56>(v2057)
  t124 = extract<55:48>(v2057)
  t125 = extract<47:40>(v2057)
  t126 = extract<39:32>(v2057)
  t127 = extract<31:24>(v2057)
  t128 = extract<23:16>(v2057)
  t129 = extract<15:8>(v2057)
  t130 = extract<63:56>(v2403)
  t131 = extract<55:48>(v2403)
  t132 = extract<47:40>(v2403)
  t133 = extract<39:32>(v2403)
  t134 = extract<31:24>(v2403)
  t135 = extract<23:16>(v2403)
  t136 = extract<15:8>(v2403)
  t137 = extract<63:56>(v2059)
  t138 = extract<55:48>(v2059)
  t139 = extract<47:40>(v2059)
  t140 = extract<39:32>(v2059)
  t141 = extract<31:24>(v2059)
  t142 = extract<23:16>(v2059)
  t143 = extract<15:8>(v2059)
  t144 = extract<63:56>(v2049)
  t145 = extract<55:48>(v2049)
  t146 = extract<47:40>(v2049)
  t147 = extract<39:32>(v2049)
  t148 = extract<31:24>(v2049)
  t149 = extract<23:16>(v2049)
  t150 = extract<15:8>(v2049)
  t151 = extract<63:56>(v3269)
  t152 = extract<55:48>(v3269)
  t153 = extract<47:40>(v3269)
  t154 = extract<39:32>(v3269)
  t155 = extract<31:24>(v3269)
  t156 = extract<23:16>(v3269)
  t157 = extract<15:8>(v3269)
  t158 = extract<63:56>(v3282)
  t159 = extract<55:48>(v3282)
  t160 = extract<47:40>(v3282)
  t161 = extract<39:32>(v3282)
  t162 = extract<31:24>(v3282)
  t163 = extract<23:16>(v3282)
  t164 = extract<15:8>(v3282)
  t165 = extract<63:56>(v3297)
  t166 = extract<55:48>(v3297)
  t167 = extract<47:40>(v3297)
  t168 = extract<39:32>(v3297)
  t169 = extract<31:24>(v3297)
  t170 = extract<23:16>(v3297)
  t171 = extract<15:8>(v3297)
  t172 = extract<63:56>(v3310)
  t173 = extract<55:48>(v3310)
  t174 = extract<47:40>(v3310)
  t175 = extract<39:32>(v3310)
  t176 = extract<31:24>(v3310)
  t177 = extract<23:16>(v3310)
  t178 = extract<15:8>(v3310)
  t179 = extract<63:56>(v4487)
  t180 = extract<55:48>(v4487)
  t181 = extract<47:40>(v4487)
  t182 = extract<39:32>(v4487)
  t183 = extract<31:24>(v4487)
  t184 = extract<23:16>(v4487)
  t185 = extract<15:8>(v4487)
  t186 = extract<63:56>(v4527)
  t187 = extract<55:48>(v4527)
  t188 = extract<47:40>(v4527)
  t189 = extract<39:32>(v4527)
  t190 = extract<31:24>(v4527)
  t191 = extract<23:16>(v4527)
  t192 = extract<15:8>(v4527)
  t193 = extract<63:56>(v4659)
  t194 = extract<55:48>(v4659)
  t195 = extract<47:40>(v4659)
  t196 = extract<39:32>(v4659)
  t197 = extract<31:24>(v4659)
  t198 = extract<23:16>(v4659)
  t199 = extract<15:8>(v4659)
  t200 = extract<63:56>(v4754)
  t201 = extract<55:48>(v4754)
  t202 = extract<47:40>(v4754)
  t203 = extract<39:32>(v4754)
  t204 = extract<31:24>(v4754)
  t205 = extract<23:16>(v4754)
  t206 = extract<15:8>(v4754)
  t207 = extract<63:56>(v5460)
  t208 = extract<55:48>(v5460)
  t209 = extract<47:40>(v5460)
  t210 = extract<39:32>(v5460)
  t211 = extract<31:24>(v5460)
  t212 = extract<23:16>(v5460)
  t213 = extract<15:8>(v5460)
  t214 = extract<63:56>(v5511)
  t215 = extract<55:48>(v5511)
  t216 = extract<47:40>(v5511)
  t217 = extract<39:32>(v5511)
  t218 = extract<31:24>(v5511)
  t219 = extract<23:16>(v5511)
  t220 = extract<15:8>(v5511)
  t221 = ((((v5540 == 0) ? 0x1 : 0x0) | 0x1) & 0xb)
  t222 = zext<?>(v5595)
  t223 = extract<63:56>(v5622)
  t224 = extract<55:48>(v5622)
  t225 = extract<47:40>(v5622)
  t226 = extract<39:32>(v5622)
  t227 = extract<31:24>(v5622)
  t228 = extract<23:16>(v5622)
  t229 = extract<15:8>(v5622)
  t230 = extract<63:56>(v5801)
  t231 = extract<55:48>(v5801)
  t232 = extract<47:40>(v5801)
  t233 = extract<39:32>(v5801)
  t234 = extract<31:24>(v5801)
  t235 = extract<23:16>(v5801)
  t236 = extract<15:8>(v5801)
  t237 = extract<63:56>(v5930)
  t238 = extract<55:48>(v5930)
  t239 = extract<47:40>(v5930)
  t240 = extract<39:32>(v5930)
  t241 = extract<31:24>(v5930)
  t242 = extract<23:16>(v5930)
  t243 = extract<15:8>(v5930)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426e4927: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142347537: mov rbp, rsp
    rbp = v2783;

    // 0x142347541: mov r11, r12
    r11 = v2673;

    // 0x142347549: mov r14, qword ptr [r11 + 0xa8]
    r14 = v2315;

    // 0x142347550: mov r13, qword ptr [r11 + 0x1a0]
    r13 = v2744;

    // 0x142347590: mov rsi, r14
    rsi = v2809;

    // 0x1423475b0: mov rdi, r12
    rdi = v2807;

    // 0x1423475ba: mov rcx, rdi
    rcx = v2896;

    // 0x1423475c1: mov r9, rdi
    r9 = v2896;

    // 0x1423475e0: mov rdi, r12
    rdi = v2807;

    // 0x1423475ea: mov rcx, rdi
    rcx = v2951;

    // 0x1423475f1: mov r8, rdi
    r8 = v2951;

    // 0x14234761c: mov r8, r12
    r8 = v2807;

    // 0x142347626: mov rcx, r8
    rcx = v3018;

    // 0x14234762d: mov r10, r8
    r10 = v3018;

    // 0x142347661: mov r8, r12
    r8 = v2807;

    // 0x14234766b: mov rcx, r8
    rcx = v3101;

    // 0x142347672: mov r10, r8
    r10 = v3101;

    // 0x1423476b0: add rcx, qword ptr [r11 + 0xc0]
    rcx = v2390;

    // 0x1423476f2: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x1423476f9: mov rcx, qword ptr [r11 + 8]
    rcx = v2048;

    // 0x142347704: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2054;

    // 0x14234770c: mov r10, qword ptr [r11 + 0xf0]
    r10 = v2406;

    // 0x142347713: mov rcx, qword ptr [r11 + 0xf8]
    rcx = v2053;

    // 0x14234771e: mov rcx, qword ptr [r11 + 0x100]
    rcx = v2055;

    // 0x14234772c: mov rcx, qword ptr [r11 + 0x198]
    rcx = v2729;

    // 0x14234773e: mov rcx, qword ptr [rdx + rax]
    rcx = v3323;

    // 0x142347778: sub rax, rcx
    rax = v3412;

    // 0x14234778b: add rsi, rcx
    rsi = v3438;

    // 0x14234778e: mov r11, rsi
    r11 = v3446;

    // 0x142347791: mov r14, r15
    r14 = v2844;

    // 0x1423477a6: mov rsi, r10
    rsi = v3295;

    // 0x1423477b7: mov rax, rsi
    rax = v3486;

    // 0x1423477bd: mov rcx, rax
    rcx = v3497;

    // 0x1423477c0: add r11, r8
    r11 = v3454;

    // 0x1423477f2: add rax, rcx
    rax = v3502;

    // 0x142347804: add rcx, rcx
    rcx = v3587;

    // 0x142347811: lea rsi, [rax + rdx]
    rsi = v3602;

    // 0x142347815: mov rdx, rsi
    rdx = v3604;

    // 0x142347818: sub rsi, rcx
    rsi = v3604;

    // 0x142347821: mov r15, rax
    r15 = v3569;

    // 0x142347835: mov r8, rax
    r8 = v3569;

    // 0x14234786c: mov rdx, r12
    rdx = v2807;

    // 0x142347876: mov rcx, rdx
    rcx = v3743;

    // 0x14234787d: mov r8, rdx
    r8 = v3743;

    // 0x14234789e: mov r9, r12
    r9 = v2807;

    // 0x1423478a8: mov rcx, r9
    rcx = v3808;

    // 0x1423478af: mov rdx, r9
    rdx = v3808;

    // 0x1423478d7: mov r9, r12
    r9 = v2807;

    // 0x1423478e1: mov rcx, r9
    rcx = v3869;

    // 0x1423478e8: mov rsi, r9
    rsi = v3869;

    // 0x142347906: mov r9, r12
    r9 = v2807;

    // 0x142347910: mov rcx, r9
    rcx = v3927;

    // 0x142347917: mov r11, r9
    r11 = v3927;

    // 0x142347952: mov r9, r12
    r9 = v2807;

    // 0x14234795c: mov rcx, r9
    rcx = v4010;

    // 0x142347963: mov r11, r9
    r11 = v4010;

    // 0x142347984: mov r8, qword ptr [rbp - 0x48]
    r8 = v3347;

    // 0x142347996: add r8, r15
    r8 = v3772;

    // 0x1423479b4: sub r8, rax
    r8 = v4123;

    // 0x1423479d0: mov r10, r9
    r10 = v4164;

    // 0x1423479e1: mov r9, r12
    r9 = v2807;

    // 0x1423479eb: mov rcx, r9
    rcx = v4183;

    // 0x1423479f2: mov r11, r9
    r11 = v4183;

    // 0x142347a0d: add r8, rax
    r8 = v4110;

    // 0x142347a10: sub r11, r8
    r11 = v4241;

    // 0x142347a24: mov rdx, rax
    rdx = v4274;

    // 0x142347a4e: add rdx, r8
    rdx = v4248;

    // 0x142347a51: mov r10, rdx
    r10 = v4324;

    // 0x142347a5e: mov r9, qword ptr [rbp - 0x40]
    r9 = v3282;

    // 0x142347a62: mov rsi, r9
    rsi = v4336;

    // 0x142347a65: xor rsi, rdi
    rsi = t1;

    // 0x142347a68: imul rsi, rdi
    rsi = t2;

    // 0x142347a6c: mov rcx, rsi
    rcx = v4347;

    // 0x142347a6f: shr rcx, 0x3c
    rcx = t3;

    // 0x142347a73: mov rdx, rsi
    rdx = v4347;

    // 0x142347a76: shr rdx, 0x20
    rdx = t4;

    // 0x142347a7a: shr rdx, cl
    rdx = t5;

    // 0x142347a7d: xor rdx, rsi
    rdx = t6;

    // 0x142347a8a: mov r11, r9
    r11 = v4336;

    // 0x142347a8d: xor r11, r8
    r11 = t7;

    // 0x142347a90: imul r11, r8
    r11 = t8;

    // 0x142347a94: mov rcx, r11
    rcx = v4394;

    // 0x142347a97: shr rcx, 0x3c
    rcx = t9;

    // 0x142347a9b: mov rsi, r11
    rsi = v4394;

    // 0x142347a9e: shr rsi, 0x20
    rsi = t10;

    // 0x142347aa2: shr rsi, cl
    rsi = t11;

    // 0x142347aa5: imul rdx, rdi
    rdx = t12;

    // 0x142347aa9: xor rsi, r11
    rsi = t13;

    // 0x142347aac: imul rsi, r8
    rsi = t14;

    // 0x142347ab0: xor rdx, rsi
    rdx = t15;

    // 0x142347abd: mov r8, r9
    r8 = v4336;

    // 0x142347ac0: xor r8, rdi
    r8 = t16;

    // 0x142347ac3: imul r8, rdi
    r8 = t17;

    // 0x142347ac7: mov rcx, r8
    rcx = v4456;

    // 0x142347aca: shr rcx, 0x3c
    rcx = t18;

    // 0x142347ace: mov r11, r8
    r11 = v4456;

    // 0x142347ad1: shr r11, 0x20
    r11 = t19;

    // 0x142347ad5: shr r11, cl
    r11 = t20;

    // 0x142347ae2: xor rcx, rdx
    rcx = t21;

    // 0x142347ae5: mov rdx, rcx
    rdx = v4487;

    // 0x142347aec: xor r11, r8
    r11 = t22;

    // 0x142347aef: imul r11, rdi
    r11 = t23;

    // 0x142347af3: xor r11, rsi
    r11 = t24;

    // 0x142347b00: xor rdi, r11
    rdi = t25;

    // 0x142347b1d: sub r14, r10
    r14 = v4567;

    // 0x142347b24: mov rcx, rdx
    rcx = v4494;

    // 0x142347b27: or rcx, rdi
    rcx = t26;

    // 0x142347b2a: sete dl
    rdx = t27;

    // 0x142347b37: mov r11, r9
    r11 = v4336;

    // 0x142347b3a: xor r11, r8
    r11 = t28;

    // 0x142347b3d: imul r11, r8
    r11 = t29;

    // 0x142347b41: mov rcx, r11
    rcx = v4603;

    // 0x142347b44: shr rcx, 0x3c
    rcx = t30;

    // 0x142347b48: mov rbx, r11
    rbx = v4603;

    // 0x142347b4b: shr rbx, 0x20
    rbx = t31;

    // 0x142347b4f: shr rbx, cl
    rbx = t32;

    // 0x142347b52: xor rbx, r11
    rbx = t33;

    // 0x142347b55: imul rbx, r8
    rbx = t34;

    // 0x142347b5b: xor rbx, rsi
    rbx = t35;

    // 0x142347b68: xor rcx, rbx
    rcx = t36;

    // 0x142347b74: sete cl
    rcx = t37;

    // 0x142347b7c: mov rdi, rcx
    rdi = v4683;

    // 0x142347b8d: mov rdx, r9
    rdx = v4336;

    // 0x142347b90: xor rdx, rax
    rdx = t38;

    // 0x142347b93: imul rdx, rax
    rdx = t39;

    // 0x142347b97: mov rcx, rdx
    rcx = v4714;

    // 0x142347b9a: shr rcx, 0x3c
    rcx = t40;

    // 0x142347b9e: mov r8, rdx
    r8 = v4714;

    // 0x142347ba1: shr r8, 0x20
    r8 = t41;

    // 0x142347ba5: shr r8, cl
    r8 = t42;

    // 0x142347ba8: xor r8, rdx
    r8 = t43;

    // 0x142347bab: imul r8, rax
    r8 = t44;

    // 0x142347baf: xor r8, rsi
    r8 = t45;

    // 0x142347bb9: mov rax, r8
    rax = v4754;

    // 0x142347bbc: sub rax, r10
    rax = v4772;

    // 0x142347bc3: sub rax, r14
    rax = v4774;

    // 0x142347bd0: add r9, rax
    r9 = t46;

    // 0x142347bdd: mov rdx, r12
    rdx = v2807;

    // 0x142347be7: mov rcx, rdx
    rcx = v4822;

    // 0x142347bee: mov r13, rdx
    r13 = v4822;

    // 0x142347c02: mov r11, r12
    r11 = v2807;

    // 0x142347c0c: mov rcx, r11
    rcx = v4862;

    // 0x142347c13: mov rbx, r11
    rbx = v4862;

    // 0x142347c45: mov r8, r12
    r8 = v2807;

    // 0x142347c4f: mov rcx, r8
    rcx = v4940;

    // 0x142347c56: mov r11, r8
    r11 = v4940;

    // 0x142347c81: mov r11, r12
    r11 = v2807;

    // 0x142347c8b: mov rcx, r11
    rcx = v5007;

    // 0x142347c92: mov rbx, r11
    rbx = v5007;

    // 0x142347cba: mov rax, qword ptr [rbp - 0x30]
    rax = v2811;

    // 0x142347cc6: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2844;

    // 0x142347cd7: add rax, r10
    rax = v4332;

    // 0x142347ce4: sub rdx, rax
    rdx = v5110;

    // 0x142347d07: mov r8, r12
    r8 = v2807;

    // 0x142347d11: mov rcx, r8
    rcx = v5164;

    // 0x142347d18: mov r10, r8
    r10 = v5164;

    // 0x142347d2c: mov r12, qword ptr [rbp - 0x10]
    r12 = v3504;

    // 0x142347d30: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4091;

    // 0x142347d48: mov rcx, r10
    rcx = v5228;

    // 0x142347d4b: sub rcx, qword ptr [rbp - 0x60]
    rcx = v5235;

    // 0x142347d4f: sub rcx, r14
    rcx = v5237;

    // 0x142347d52: sub rcx, r9
    rcx = v5245;

    // 0x142347d55: sub rcx, rdx
    rcx = v5253;

    // 0x142347d65: add rax, qword ptr [rbp - 0x58]
    rax = v3256;

    // 0x142347d69: add rax, rdx
    rax = v5279;

    // 0x142347d7d: add rcx, rsi
    rcx = v5297;

    // 0x142347d84: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4212;

    // 0x142347d88: or rdi, qword ptr [rbp - 0x98]
    rdi = v4133;

    // 0x142347d9d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3269;

    // 0x142347da4: imul rax, r9
    rax = t47;

    // 0x142347da8: mov r13, qword ptr [rbp - 0x50]
    r13 = v3297;

    // 0x142347dac: sub r9, r13
    r9 = t48;

    // 0x142347daf: or rdi, qword ptr [rbp - 0x28]
    rdi = v3162;

    // 0x142347db3: mov rdx, rdi
    rdx = v5366;

    // 0x142347dba: sub rax, r13
    rax = t49;

    // 0x142347dbd: sub rax, rdx
    rax = v5379;

    // 0x142347dc0: sub r9, rdx
    r9 = v5358;

    // 0x142347dc3: lea rsi, [rdx + r13]
    rsi = v5356;

    // 0x142347dc7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4554;

    // 0x142347dcb: or rcx, qword ptr [rbp - 0x38]
    rcx = v4683;

    // 0x142347dd7: add rsi, rax
    rsi = v5403;

    // 0x142347dda: sub r9, rax
    r9 = v5395;

    // 0x142347ddd: mov rdx, r11
    rdx = v5210;

    // 0x142347de0: mov r13, qword ptr [rbp - 0x68]
    r13 = v5120;

    // 0x142347de4: or rdx, r13
    rdx = v5447;

    // 0x142347deb: add r9, rsi
    r9 = v5429;

    // 0x142347dfe: or rcx, r11
    rcx = v5481;

    // 0x142347e0b: imul rsi, rcx
    rsi = v5495;

    // 0x142347e1c: imul r14, qword ptr [rbp - 0x40]
    r14 = v3282;

    // 0x142347e21: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4659;

    // 0x142347e25: or rbx, qword ptr [rbp - 0x78]
    rbx = t50;

    // 0x142347e31: or rbx, qword ptr [rbp - 0x80]
    rbx = t51;

    // 0x142347e35: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2805;

    // 0x142347e3c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5309;

    // 0x142347e4e: setne r9b
    r9 = t52;

    // 0x142347e52: or r9b, al
    r9 = t53;

    // 0x142347e55: and r9b, sil
    r9 = t54;

    // 0x142347e58: movzx esi, r9b
    rsi = t55;

    // 0x142347e5c: or rsi, rdx
    rsi = v5597;

    // 0x142347e69: imul rdx, rsi
    rdx = t56;

    // 0x142347e77: add rsi, rdx
    rsi = t57;

    // 0x142347e7a: imul rsi, qword ptr [rbp - 0xc0]
    rsi = t58;

    // 0x142347e8a: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3295;

    // 0x142347ea6: add r15, rsi
    r15 = v3772;

    // 0x142347ea9: mov rdi, rsi
    rdi = v5647;

    // 0x142347ecb: mov r14, qword ptr [rbp - 0x18]
    r14 = v5407;

    // 0x142347ed6: add r15, rsi
    r15 = v5660;

    // 0x142347ed9: sub rdx, rsi
    rdx = v5700;

    // 0x142347edc: add rsi, rdi
    rsi = v5668;

    // 0x142347edf: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4068;

    // 0x142347ee6: sub rdi, rsi
    rdi = v5732;

    // 0x142347eed: add r15, rdx
    r15 = v5708;

    // 0x142347ef0: sub rdi, rdx
    rdi = v5734;

    // 0x142347ef7: add rdi, r15
    rdi = v5746;

    // 0x142347f0c: imul rdx, rcx
    rdx = v5785;

    // 0x142347f1d: imul rax, qword ptr [rbp - 0x50]
    rax = v3297;

    // 0x142347f2a: mov al, byte ptr [rbp - 4]
    rax = t59;

    // 0x142347f44: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3310;

    // 0x142347f4b: imul rax, rdx
    rax = t60;

    // 0x142347f4f: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3323;

    // 0x142347f56: sub rdx, rdi
    rdx = t61;

    // 0x142347f5c: or rsi, r14
    rsi = v5861;

    // 0x142347f5f: imul rsi, rdx
    rsi = v5853;

    // 0x142347f63: sub rax, rdi
    rax = t62;

    // 0x142347f66: add rdi, rsi
    rdi = t63;

    // 0x142347f69: sub rax, rsi
    rax = t64;

    // 0x142347f6c: sub rdx, rsi
    rdx = t65;

    // 0x142347f73: add rdi, rax
    rdi = v5882;

    // 0x142347f76: sub rdx, rax
    rdx = v5898;

    // 0x142347f7d: add rdx, rdi
    rdx = v5910;

    // 0x142347f92: add rax, qword ptr [rbp - 0xa0]
    rax = t66;

    // 0x142347fa8: sub rdx, rax
    rdx = v5963;

    // 0x142347faf: sub r10, rax
    r10 = v5228;

    // 0x142347fb2: sub r10, rdx
    r10 = v5977;

    // 0x142347fc2: add rax, qword ptr [rbp - 0x58]
    rax = v3256;

    // 0x142347fc6: add rax, rdx
    rax = v6003;

    // 0x142347fda: add rdx, rsi
    rdx = v6021;

    // 0x142347ffe: add rax, rdx
    rax = v6058;

    // 0x142348006: sub rdx, rax
    rdx = v6054;

    // 0x142348013: add rsi, rdx
    rsi = v6080;

    // 0x14234801a: sub rdx, rsi
    rdx = v6072;

    // 0x142348027: add rdi, rdx
    rdi = v6102;

    // 0x14234802e: sub rdx, rdi
    rdx = v6094;

    // 0x14234803b: add r8, rdx
    r8 = v6124;

    // 0x142348042: add rax, qword ptr [rbp - 0xe0]
    rax = v3186;

    // 0x142348049: add rax, rsi
    rax = v6138;

    // 0x14234804c: add rax, rdi
    rax = v6146;

    // 0x14234804f: add rax, r8
    rax = v6154;

    // 0x14234806a: pop rbp
    rbp = v2057;

    // 0x1403bcdea: mov rsp, r12
    rsp = v5542;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5460;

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
    r14 = v5511;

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
    rax = v5766;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5801;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5930;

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

    // 0x1403bcdfa: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t67;
    *(uint8_t*)0x7fff001fee4e = t68;
    *(uint8_t*)0x7fff001fee4d = t69;
    *(uint8_t*)0x7fff001fee4c = t70;
    *(uint8_t*)0x7fff001fee4b = t71;
    *(uint8_t*)0x7fff001fee4a = t72;
    *(uint8_t*)0x7fff001fee49 = t73;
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
    *(uint8_t*)0x7fff001fee77 = t74;
    *(uint8_t*)0x7fff001fee76 = t75;
    *(uint8_t*)0x7fff001fee75 = t76;
    *(uint8_t*)0x7fff001fee74 = t77;
    *(uint8_t*)0x7fff001fee73 = t78;
    *(uint8_t*)0x7fff001fee72 = t79;
    *(uint8_t*)0x7fff001fee71 = t80;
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
    *(uint8_t*)0x7fff001fee97 = t81;
    *(uint8_t*)0x7fff001fee96 = t82;
    *(uint8_t*)0x7fff001fee95 = t83;
    *(uint8_t*)0x7fff001fee94 = t84;
    *(uint8_t*)0x7fff001fee93 = t85;
    *(uint8_t*)0x7fff001fee92 = t86;
    *(uint8_t*)0x7fff001fee91 = t87;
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
    *(uint8_t*)0x7fff001feecf = t88;
    *(uint8_t*)0x7fff001feece = t89;
    *(uint8_t*)0x7fff001feecd = t90;
    *(uint8_t*)0x7fff001feecc = t91;
    *(uint8_t*)0x7fff001feecb = t92;
    *(uint8_t*)0x7fff001feeca = t93;
    *(uint8_t*)0x7fff001feec9 = t94;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t95;
    *(uint8_t*)0x7fff001fee26 = t96;
    *(uint8_t*)0x7fff001fee25 = t97;
    *(uint8_t*)0x7fff001fee24 = t98;
    *(uint8_t*)0x7fff001fee23 = t99;
    *(uint8_t*)0x7fff001fee22 = t100;
    *(uint8_t*)0x7fff001fee21 = t101;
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
    *(uint8_t*)0x7fff001fef2f = t102;
    *(uint8_t*)0x7fff001fef2e = t103;
    *(uint8_t*)0x7fff001fef2d = t104;
    *(uint8_t*)0x7fff001fef2c = t105;
    *(uint8_t*)0x7fff001fef2b = t106;
    *(uint8_t*)0x7fff001fef2a = t107;
    *(uint8_t*)0x7fff001fef29 = t108;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t109;
    *(uint8_t*)0x7fff001fef3e = t110;
    *(uint8_t*)0x7fff001fef3d = t111;
    *(uint8_t*)0x7fff001fef3c = t112;
    *(uint8_t*)0x7fff001fef3b = t113;
    *(uint8_t*)0x7fff001fef3a = t114;
    *(uint8_t*)0x7fff001fef39 = t115;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t116;
    *(uint8_t*)0x7fff001fef46 = t117;
    *(uint8_t*)0x7fff001fef45 = t118;
    *(uint8_t*)0x7fff001fef44 = t119;
    *(uint8_t*)0x7fff001fef43 = t120;
    *(uint8_t*)0x7fff001fef42 = t121;
    *(uint8_t*)0x7fff001fef41 = t122;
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
    *(uint8_t*)0x7fff001fef67 = t123;
    *(uint8_t*)0x7fff001fef66 = t124;
    *(uint8_t*)0x7fff001fef65 = t125;
    *(uint8_t*)0x7fff001fef64 = t126;
    *(uint8_t*)0x7fff001fef63 = t127;
    *(uint8_t*)0x7fff001fef62 = t128;
    *(uint8_t*)0x7fff001fef61 = t129;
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
    *(uint8_t*)0x7fff001fef97 = t130;
    *(uint8_t*)0x7fff001fef96 = t131;
    *(uint8_t*)0x7fff001fef95 = t132;
    *(uint8_t*)0x7fff001fef94 = t133;
    *(uint8_t*)0x7fff001fef93 = t134;
    *(uint8_t*)0x7fff001fef92 = t135;
    *(uint8_t*)0x7fff001fef91 = t136;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t137;
    *(uint8_t*)0x7fff001fef9e = t138;
    *(uint8_t*)0x7fff001fef9d = t139;
    *(uint8_t*)0x7fff001fef9c = t140;
    *(uint8_t*)0x7fff001fef9b = t141;
    *(uint8_t*)0x7fff001fef9a = t142;
    *(uint8_t*)0x7fff001fef99 = t143;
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
    *(uint8_t*)0x7fff001fefb7 = t144;
    *(uint8_t*)0x7fff001fefb6 = t145;
    *(uint8_t*)0x7fff001fefb5 = t146;
    *(uint8_t*)0x7fff001fefb4 = t147;
    *(uint8_t*)0x7fff001fefb3 = t148;
    *(uint8_t*)0x7fff001fefb2 = t149;
    *(uint8_t*)0x7fff001fefb1 = t150;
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

    // 0x1403beb9f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426e4938: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426e4946: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1426e495b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x83;
    *(uint8_t*)0x7fff001fefe6 = 0x2b;
    *(uint8_t*)0x7fff001fefe5 = 0xe1;
    *(uint8_t*)0x7fff001fefe4 = 0x79;
    *(uint8_t*)0x7fff001fefe3 = 0x52;
    *(uint8_t*)0x7fff001fefe2 = 0xef;
    *(uint8_t*)0x7fff001fefe1 = 0x28;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142347536: push rbp
    *(uint8_t*)0x7fff001fee37 = t123;
    *(uint8_t*)0x7fff001fee36 = t124;
    *(uint8_t*)0x7fff001fee35 = t125;
    *(uint8_t*)0x7fff001fee34 = t126;
    *(uint8_t*)0x7fff001fee33 = t127;
    *(uint8_t*)0x7fff001fee32 = t128;
    *(uint8_t*)0x7fff001fee31 = t129;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142347561: cmp r13, rax
    *(bytes<0>*)<sym> = 0xae6f5987fbc98415;

    // 0x142347564: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x142347575: cmp r13, rax
    *(bytes<0>*)<sym> = 0xae6f5987fbc98416;

    // 0x142347690: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xea9fcf3c8766bb07;

    // 0x14234769e: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3162;

    // 0x1423476b7: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3186;

    // 0x1423476d5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfe6f9cc06eaa940f;

    // 0x1423476d8: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1423476e8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfe6f9cc06eaa9410;

    // 0x1423476eb: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x1423476f5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x39;
    *(uint8_t*)0x7fff001fedde = 0x91;
    *(uint8_t*)0x7fff001feddd = 0xcf;
    *(uint8_t*)0x7fff001feddc = 0xe0;
    *(uint8_t*)0x7fff001feddb = 0x55;
    *(uint8_t*)0x7fff001fedda = 0xed;
    *(uint8_t*)0x7fff001fedd9 = 0x33;
    *(uint64_t*)0x7fff001fedd8 = v3256;

    // 0x1423476fd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t151;
    *(uint8_t*)0x7fff001fed86 = t152;
    *(uint8_t*)0x7fff001fed85 = t153;
    *(uint8_t*)0x7fff001fed84 = t154;
    *(uint8_t*)0x7fff001fed83 = t155;
    *(uint8_t*)0x7fff001fed82 = t156;
    *(uint8_t*)0x7fff001fed81 = t157;
    *(uint64_t*)0x7fff001fed80 = v3269;

    // 0x142347708: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t158;
    *(uint8_t*)0x7fff001fedf6 = t159;
    *(uint8_t*)0x7fff001fedf5 = t160;
    *(uint8_t*)0x7fff001fedf4 = t161;
    *(uint8_t*)0x7fff001fedf3 = t162;
    *(uint8_t*)0x7fff001fedf2 = t163;
    *(uint8_t*)0x7fff001fedf1 = t164;
    *(uint64_t*)0x7fff001fedf0 = v3282;

    // 0x14234771a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t165;
    *(uint8_t*)0x7fff001fede6 = t166;
    *(uint8_t*)0x7fff001fede5 = t167;
    *(uint8_t*)0x7fff001fede4 = t168;
    *(uint8_t*)0x7fff001fede3 = t169;
    *(uint8_t*)0x7fff001fede2 = t170;
    *(uint8_t*)0x7fff001fede1 = t171;
    *(uint64_t*)0x7fff001fede0 = v3297;

    // 0x142347725: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t172;
    *(uint8_t*)0x7fff001fed5e = t173;
    *(uint8_t*)0x7fff001fed5d = t174;
    *(uint8_t*)0x7fff001fed5c = t175;
    *(uint8_t*)0x7fff001fed5b = t176;
    *(uint8_t*)0x7fff001fed5a = t177;
    *(uint8_t*)0x7fff001fed59 = t178;
    *(uint64_t*)0x7fff001fed58 = v3310;

    // 0x142347733: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x5c;
    *(uint8_t*)0x7fff001fed66 = 0xf3;
    *(uint8_t*)0x7fff001fed65 = 0x83;
    *(uint8_t*)0x7fff001fed64 = 0xd6;
    *(uint8_t*)0x7fff001fed63 = 0xc2;
    *(uint8_t*)0x7fff001fed62 = 0x2f;
    *(uint8_t*)0x7fff001fed61 = 0xbf;
    *(uint64_t*)0x7fff001fed60 = v3323;

    // 0x14234773a: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fed4f = 0x5c;
    *(uint8_t*)0x7fff001fed4e = 0xf3;
    *(uint8_t*)0x7fff001fed4d = 0x83;
    *(uint8_t*)0x7fff001fed4c = 0xd6;
    *(uint8_t*)0x7fff001fed4b = 0xc2;
    *(uint8_t*)0x7fff001fed4a = 0x2f;
    *(uint8_t*)0x7fff001fed49 = 0xbf;
    *(uint64_t*)0x7fff001fed48 = v3323;

    // 0x142347742: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x5c;
    *(uint8_t*)0x7fff001fedee = 0xf3;
    *(uint8_t*)0x7fff001feded = 0x83;
    *(uint8_t*)0x7fff001fedec = 0xd6;
    *(uint8_t*)0x7fff001fedeb = 0xc2;
    *(uint8_t*)0x7fff001fedea = 0x2f;
    *(uint8_t*)0x7fff001fede9 = 0xbf;
    *(uint64_t*)0x7fff001fede8 = v3347;

    // 0x14234774a: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2809;

    // 0x142347794: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2844;

    // 0x14234779f: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3295;

    // 0x1423477c3: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3504;

    // 0x142347847: cmp rdx, r8
    *(bytes<0>*)<sym> = v3657;

    // 0x142347851: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14234798b: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x84;
    *(uint8_t*)0x7fff001fed8e = 0xf3;
    *(uint8_t*)0x7fff001fed8d = 0xc5;
    *(uint8_t*)0x7fff001fed8c = 0xa4;
    *(uint8_t*)0x7fff001fed8b = 0xac;
    *(uint8_t*)0x7fff001fed8a = 0x9f;
    *(uint8_t*)0x7fff001fed89 = 0x9;
    *(uint64_t*)0x7fff001fed88 = v4068;

    // 0x142347999: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0xd7;
    *(uint8_t*)0x7fff001feda6 = 0xff;
    *(uint8_t*)0x7fff001feda5 = 0xbe;
    *(uint8_t*)0x7fff001feda4 = 0x32;
    *(uint8_t*)0x7fff001feda3 = 0x15;
    *(uint8_t*)0x7fff001feda2 = 0x90;
    *(uint8_t*)0x7fff001feda1 = 0xb5;
    *(uint64_t*)0x7fff001feda0 = v4091;

    // 0x1423479bb: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4133;

    // 0x1423479d3: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1423479ff: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4212;

    // 0x142347a31: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd37f0a7c9544a37f;

    // 0x142347a34: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x142347a44: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd37f0a7c9544a380;

    // 0x142347a47: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x83;
    *(uint8_t*)0x7fff001fee06 = 0x2b;
    *(uint8_t*)0x7fff001fee05 = 0xe1;
    *(uint8_t*)0x7fff001fee04 = 0x79;
    *(uint8_t*)0x7fff001fee03 = 0x52;
    *(uint8_t*)0x7fff001fee02 = 0xef;
    *(uint8_t*)0x7fff001fee01 = 0x28;
    *(uint64_t*)0x7fff001fee00 = v2811;

    // 0x142347ae8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t179;
    *(uint8_t*)0x7fff001fedb6 = t180;
    *(uint8_t*)0x7fff001fedb5 = t181;
    *(uint8_t*)0x7fff001fedb4 = t182;
    *(uint8_t*)0x7fff001fedb3 = t183;
    *(uint8_t*)0x7fff001fedb2 = t184;
    *(uint8_t*)0x7fff001fedb1 = t185;
    *(uint64_t*)0x7fff001fedb0 = v4487;

    // 0x142347b03: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t186;
    *(uint8_t*)0x7fff001fedbe = t187;
    *(uint8_t*)0x7fff001fedbd = t188;
    *(uint8_t*)0x7fff001fedbc = t189;
    *(uint8_t*)0x7fff001fedbb = t190;
    *(uint8_t*)0x7fff001fedba = t191;
    *(uint8_t*)0x7fff001fedb9 = t192;
    *(uint64_t*)0x7fff001fedb8 = v4527;

    // 0x142347b0f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4554;

    // 0x142347b6b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t193;
    *(uint8_t*)0x7fff001fedc6 = t194;
    *(uint8_t*)0x7fff001fedc5 = t195;
    *(uint8_t*)0x7fff001fedc4 = t196;
    *(uint8_t*)0x7fff001fedc3 = t197;
    *(uint8_t*)0x7fff001fedc2 = t198;
    *(uint8_t*)0x7fff001fedc1 = t199;
    *(uint64_t*)0x7fff001fedc0 = v4659;

    // 0x142347b7f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4683;

    // 0x142347bb2: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t200;
    *(uint8_t*)0x7fff001fed96 = t201;
    *(uint8_t*)0x7fff001fed95 = t202;
    *(uint8_t*)0x7fff001fed94 = t203;
    *(uint8_t*)0x7fff001fed93 = t204;
    *(uint8_t*)0x7fff001fed92 = t205;
    *(uint8_t*)0x7fff001fed91 = t206;
    *(uint64_t*)0x7fff001fed90 = v4754;

    // 0x142347bbf: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4332;

    // 0x142347cc3: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xa;

    // 0x142347ceb: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5120;

    // 0x142347d37: mov qword ptr [rcx + r12], rbx
    *(uint8_t*)0x7fff001ff00f = 0xd7;
    *(uint8_t*)0x7fff001ff00e = 0xff;
    *(uint8_t*)0x7fff001ff00d = 0xbe;
    *(uint8_t*)0x7fff001ff00c = 0x32;
    *(uint8_t*)0x7fff001ff00b = 0x15;
    *(uint8_t*)0x7fff001ff00a = 0x90;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v5197;

    // 0x142347d80: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x2;
    *(uint8_t*)0x7fff001fee26 = 0xc6;
    *(uint8_t*)0x7fff001fee25 = 0x62;
    *(uint8_t*)0x7fff001fee24 = 0x5;
    *(uint8_t*)0x7fff001fee23 = 0xb4;
    *(uint8_t*)0x7fff001fee22 = 0x20;
    *(uint8_t*)0x7fff001fee21 = 0x1;
    *(uint64_t*)0x7fff001fee20 = v5309;

    // 0x142347d8f: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5330;

    // 0x142347dcf: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5407;

    // 0x142347e40: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0x2;
    *(uint8_t*)0x7fff001fee46 = 0xc6;
    *(uint8_t*)0x7fff001fee45 = 0x62;
    *(uint8_t*)0x7fff001fee44 = 0x5;
    *(uint8_t*)0x7fff001fee43 = 0xb4;
    *(uint8_t*)0x7fff001fee42 = 0x20;
    *(uint8_t*)0x7fff001fee41 = 0x1;
    *(uint64_t*)0x7fff001fee40 = v5544;

    // 0x142347e44: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t207;
    *(uint8_t*)0x7fff001fee4e = t208;
    *(uint8_t*)0x7fff001fee4d = t209;
    *(uint8_t*)0x7fff001fee4c = t210;
    *(uint8_t*)0x7fff001fee4b = t211;
    *(uint8_t*)0x7fff001fee4a = t212;
    *(uint8_t*)0x7fff001fee49 = t213;
    *(uint64_t*)0x7fff001fee48 = v5460;

    // 0x142347e49: mov qword ptr [r12 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t214;
    *(uint8_t*)0x7fff001fee96 = t215;
    *(uint8_t*)0x7fff001fee95 = t216;
    *(uint8_t*)0x7fff001fee94 = t217;
    *(uint8_t*)0x7fff001fee93 = t218;
    *(uint8_t*)0x7fff001fee92 = t219;
    *(uint8_t*)0x7fff001fee91 = t220;
    *(uint64_t*)0x7fff001fee90 = v5511;

    // 0x142347e58: movzx esi, r9b
    *(bytes<0>*)<sym> = t221;
    *(bytes<0>*)<sym> = t222;

    // 0x142347e82: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t223;
    *(uint8_t*)0x7fff001feeee = t224;
    *(uint8_t*)0x7fff001feeed = t225;
    *(uint8_t*)0x7fff001feeec = t226;
    *(uint8_t*)0x7fff001feeeb = t227;
    *(uint8_t*)0x7fff001feeea = t228;
    *(uint8_t*)0x7fff001feee9 = t229;
    *(uint64_t*)0x7fff001feee8 = v5622;

    // 0x142347efa: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0xd7;
    *(uint8_t*)0x7fff001fef36 = 0xff;
    *(uint8_t*)0x7fff001fef35 = 0xbe;
    *(uint8_t*)0x7fff001fef34 = 0x32;
    *(uint8_t*)0x7fff001fef33 = 0x15;
    *(uint8_t*)0x7fff001fef32 = 0x90;
    *(uint8_t*)0x7fff001fef31 = 0xb5;
    *(uint64_t*)0x7fff001fef30 = v5766;

    // 0x142347f22: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t230;
    *(uint8_t*)0x7fff001fef3e = t231;
    *(uint8_t*)0x7fff001fef3d = t232;
    *(uint8_t*)0x7fff001fef3c = t233;
    *(uint8_t*)0x7fff001fef3b = t234;
    *(uint8_t*)0x7fff001fef3a = t235;
    *(uint8_t*)0x7fff001fef39 = t236;
    *(uint64_t*)0x7fff001fef38 = v5801;

    // 0x142347f80: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t237;
    *(uint8_t*)0x7fff001fef46 = t238;
    *(uint8_t*)0x7fff001fef45 = t239;
    *(uint8_t*)0x7fff001fef44 = t240;
    *(uint8_t*)0x7fff001fef43 = t241;
    *(uint8_t*)0x7fff001fef42 = t242;
    *(uint8_t*)0x7fff001fef41 = t243;
    *(uint64_t*)0x7fff001fef40 = v5930;

    // 0x142347fdd: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x22;
    *(uint8_t*)0x7fff001fefde = 0x40;
    *(uint8_t*)0x7fff001fefdd = 0x1e;
    *(uint8_t*)0x7fff001fefdc = 0xf9;
    *(uint8_t*)0x7fff001fefdb = 0x97;
    *(uint8_t*)0x7fff001fefda = 0x4a;
    *(uint8_t*)0x7fff001fefd9 = 0xac;
    *(uint64_t*)0x7fff001fefd8 = v6033;

    // 0x1403bcded: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xcd;
    *(uint64_t*)0x7fff001fee38 = 0x1403bcdf2;

    // 0x1403bcdfa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xcd;
    *(uint64_t*)0x7fff001feff8 = 0x1403bcdfe;

    // 0xd7ffbe321590cf1e: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = 0x80;
```
