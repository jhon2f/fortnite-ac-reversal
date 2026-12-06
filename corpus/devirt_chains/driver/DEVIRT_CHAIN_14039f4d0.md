# Devirtualized pseudocode — chain driver_14039f4d0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039f4d0` |
| seed | `0xbd1afc2d481fcde8` |
| insns_emulated | `10000` |
| expected_insns | `612` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x48dc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 597 |
| raw mem_writes | 19476 |
| stmts after lifting | 20073 |
| constant-only writes before fold | 19618 |
| constant-only writes after fold  | 19618 |
| byte-stores coalesced | 76 |
| stmts killed by DCE | 19078 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x48de
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2053), 0x1)
    t2 = (v3364 ^ v3362)
    t3 = (v3366 * v3362)
    t4 = (v3377 >> 0x3c)
    t5 = (v3386 >> 0x20)
    t6 = (v3388 >> (zext<64>(extract<7:0>(v3379)) & 0x3f))
    t7 = (v3404 ^ v3402)
    t8 = (v3406 * v3402)
    t9 = (v3417 >> 0x3c)
   t10 = (v3426 >> 0x20)
   t11 = (v3428 >> (zext<64>(extract<7:0>(v3419)) & 0x3f))
   t12 = (v3395 ^ v3373)
   t13 = (v3442 * v3362)
   t14 = (v3435 ^ v3413)
   t15 = (v3453 * v3402)
   t16 = (v3449 ^ v3460)
   t17 = (v3471 + v3464)
   t18 = (v3483 ^ v3481)
   t19 = (v3485 * v3481)
   t20 = (v3496 >> 0x3c)
   t21 = (v3505 >> 0x20)
   t22 = (v3507 >> (zext<64>(extract<7:0>(v3498)) & 0x3f))
   t23 = (v3514 ^ v3492)
   t24 = (v3521 * v3481)
   t25 = (v3528 ^ v3460)
   t26 = (v3539 ^ v3532)
   t27 = (v3550 ^ v3548)
   t28 = (v3552 * v3548)
   t29 = (v3563 >> 0x3c)
   t30 = (v3572 >> 0x20)
   t31 = (v3574 >> (zext<64>(extract<7:0>(v3565)) & 0x3f))
   t32 = (v3581 ^ v3559)
   t33 = (v3588 * v3548)
   t34 = (v3595 ^ v3460)
   t35 = (v3606 ^ v3599)
   t36 = (v3608 | v3541)
   t37 = concat(0x0, ((v3627 == 1) ? 0x1 : 0x0))
   t38 = (v3024 ^ v3631)
   t39 = (v3633 * v3631)
   t40 = (v3644 >> 0x3c)
   t41 = (v3653 >> 0x20)
   t42 = (v3655 >> (zext<64>(extract<7:0>(v3646)) & 0x3f))
   t43 = (v3662 ^ v3640)
   t44 = (v3669 * v3631)
   t45 = (v3676 ^ v3460)
   t46 = concat(0x0, ((v3702 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3706)
   t48 = (v3707 * v3473)
   t49 = (v3938 - v3714)
   t50 = (v3948 + v3714)
   t51 = (v4111 - v4118)
   t52 = (v4134 + v4126)
   t53 = (v4354 - v4148)
   t54 = (v4549 - v4148)
   t55 = (v4551 - v4370)
   t56 = (v4591 + v4570)
   t57 = (v4807 + v4148)
   t58 = (v4817 - v4809)
   t59 = concat(extract<63:8>(v4148), 0x0)
   t60 = (v5023 - v4148)
   t61 = (v5025 - v4370)
   t62 = (v5041 - v4840)
   t63 = (v5057 + v5049)
   t64 = (v4809 + v5067)
   t65 = (v5069 + v4840)
   t66 = (v5085 + v5077)
   t67 = (v5154 * v5156)
   t68 = (v5398 - v5396)
   t69 = (v5436 + v5396)
   t70 = (v5636 + v5099)
   t71 = extract<63:56>(v2048)
   t72 = extract<55:48>(v2048)
   t73 = extract<47:40>(v2048)
   t74 = extract<39:32>(v2048)
   t75 = extract<31:24>(v2048)
   t76 = extract<23:16>(v2048)
   t77 = extract<15:8>(v2048)
   t78 = extract<63:56>(v2050)
   t79 = extract<55:48>(v2050)
   t80 = extract<47:40>(v2050)
   t81 = extract<39:32>(v2050)
   t82 = extract<31:24>(v2050)
   t83 = extract<23:16>(v2050)
   t84 = extract<15:8>(v2050)
   t85 = extract<63:56>(v2054)
   t86 = extract<55:48>(v2054)
   t87 = extract<47:40>(v2054)
   t88 = extract<39:32>(v2054)
   t89 = extract<31:24>(v2054)
   t90 = extract<23:16>(v2054)
   t91 = extract<15:8>(v2054)
   t92 = extract<63:56>(v2058)
   t93 = extract<55:48>(v2058)
   t94 = extract<47:40>(v2058)
   t95 = extract<39:32>(v2058)
   t96 = extract<31:24>(v2058)
   t97 = extract<23:16>(v2058)
   t98 = extract<15:8>(v2058)
   t99 = extract<63:56>(v2056)
  t100 = extract<55:48>(v2056)
  t101 = extract<47:40>(v2056)
  t102 = extract<39:32>(v2056)
  t103 = extract<31:24>(v2056)
  t104 = extract<23:16>(v2056)
  t105 = extract<15:8>(v2056)
  t106 = extract<63:56>(v2051)
  t107 = extract<55:48>(v2051)
  t108 = extract<47:40>(v2051)
  t109 = extract<39:32>(v2051)
  t110 = extract<31:24>(v2051)
  t111 = extract<23:16>(v2051)
  t112 = extract<15:8>(v2051)
  t113 = extract<63:56>(v2053)
  t114 = extract<55:48>(v2053)
  t115 = extract<47:40>(v2053)
  t116 = extract<39:32>(v2053)
  t117 = extract<31:24>(v2053)
  t118 = extract<23:16>(v2053)
  t119 = extract<15:8>(v2053)
  t120 = extract<63:56>(v2055)
  t121 = extract<55:48>(v2055)
  t122 = extract<47:40>(v2055)
  t123 = extract<39:32>(v2055)
  t124 = extract<31:24>(v2055)
  t125 = extract<23:16>(v2055)
  t126 = extract<15:8>(v2055)
  t127 = extract<63:56>(v2057)
  t128 = extract<55:48>(v2057)
  t129 = extract<47:40>(v2057)
  t130 = extract<39:32>(v2057)
  t131 = extract<31:24>(v2057)
  t132 = extract<23:16>(v2057)
  t133 = extract<15:8>(v2057)
  t134 = extract<63:56>(v2403)
  t135 = extract<55:48>(v2403)
  t136 = extract<47:40>(v2403)
  t137 = extract<39:32>(v2403)
  t138 = extract<31:24>(v2403)
  t139 = extract<23:16>(v2403)
  t140 = extract<15:8>(v2403)
  t141 = extract<63:56>(v2059)
  t142 = extract<55:48>(v2059)
  t143 = extract<47:40>(v2059)
  t144 = extract<39:32>(v2059)
  t145 = extract<31:24>(v2059)
  t146 = extract<23:16>(v2059)
  t147 = extract<15:8>(v2059)
  t148 = extract<63:56>(v2049)
  t149 = extract<55:48>(v2049)
  t150 = extract<47:40>(v2049)
  t151 = extract<39:32>(v2049)
  t152 = extract<31:24>(v2049)
  t153 = extract<23:16>(v2049)
  t154 = extract<15:8>(v2049)
  t155 = extract<63:56>(v2820)
  t156 = extract<55:48>(v2820)
  t157 = extract<47:40>(v2820)
  t158 = extract<39:32>(v2820)
  t159 = extract<31:24>(v2820)
  t160 = extract<23:16>(v2820)
  t161 = extract<15:8>(v2820)
  t162 = extract<63:56>(v3011)
  t163 = extract<55:48>(v3011)
  t164 = extract<47:40>(v3011)
  t165 = extract<39:32>(v3011)
  t166 = extract<31:24>(v3011)
  t167 = extract<23:16>(v3011)
  t168 = extract<15:8>(v3011)
  t169 = (v3680 - v3687)
  t170 = (extract<31:0>(v3704) & extract<31:0>(v3629))
  t171 = extract<63:56>(v4148)
  t172 = extract<55:48>(v4148)
  t173 = extract<47:40>(v4148)
  t174 = extract<39:32>(v4148)
  t175 = extract<31:24>(v4148)
  t176 = extract<23:16>(v4148)
  t177 = extract<15:8>(v4148)
  t178 = extract<63:56>(v4370)
  t179 = extract<55:48>(v4370)
  t180 = extract<47:40>(v4370)
  t181 = extract<39:32>(v4370)
  t182 = extract<31:24>(v4370)
  t183 = extract<23:16>(v4370)
  t184 = extract<15:8>(v4370)
  t185 = extract<63:56>(v5099)
  t186 = extract<55:48>(v5099)
  t187 = extract<47:40>(v5099)
  t188 = extract<39:32>(v5099)
  t189 = extract<31:24>(v5099)
  t190 = extract<23:16>(v5099)
  t191 = extract<15:8>(v5099)
  t192 = extract<63:56>(v5166)
  t193 = extract<55:48>(v5166)
  t194 = extract<47:40>(v5166)
  t195 = extract<39:32>(v5166)
  t196 = extract<31:24>(v5166)
  t197 = extract<23:16>(v5166)
  t198 = extract<15:8>(v5166)
  t199 = extract<63:56>(v5440)
  t200 = extract<55:48>(v5440)
  t201 = extract<47:40>(v5440)
  t202 = extract<39:32>(v5440)
  t203 = extract<31:24>(v5440)
  t204 = extract<23:16>(v5440)
  t205 = extract<15:8>(v5440)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14104547a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14015ddc2: mov rbp, rsp
    rbp = v2783;

    // 0x14015ddcc: mov r9, r12
    r9 = v2673;

    // 0x14015ddcf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14015ddda: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14015dde6: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x14015de12: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14015de2e: mov rdx, rsi
    rdx = v2868;

    // 0x14015de31: mov r10, rsi
    r10 = v2868;

    // 0x14015de47: imul rsi, rdi
    rsi = v2903;

    // 0x14015de65: seta r13b
    r13 = t1;

    // 0x14015de93: mov r14, qword ptr [r9 + 0xc0]
    r14 = v2390;

    // 0x14015dea1: mov rdx, qword ptr [r9 + 0xf0]
    rdx = v2406;

    // 0x14015deac: mov rdx, qword ptr [r9 + 0x100]
    rdx = v2055;

    // 0x14015deba: mov rdx, qword ptr [r9 + 0x170]
    rdx = v2049;

    // 0x14015dec1: mov r8, qword ptr [r9 + 0x198]
    r8 = v2729;

    // 0x14015ded9: mov r15, r10
    r15 = v2883;

    // 0x14015def6: imul r8, rcx
    r8 = v3074;

    // 0x14015df24: imul r10, rdi
    r10 = v3122;

    // 0x14015df3c: mov r15, r11
    r15 = v2833;

    // 0x14015df47: mov r10, rsi
    r10 = v3191;

    // 0x14015df4a: or r10, r8
    r10 = v3193;

    // 0x14015df50: add r10, rsi
    r10 = v3204;

    // 0x14015df5a: add rsi, r8
    rsi = v3193;

    // 0x14015df7f: or rsi, r11
    rsi = v3278;

    // 0x14015dfa6: imul r8, rdi
    r8 = v3321;

    // 0x14015dfbb: mov r11, rdx
    r11 = v3024;

    // 0x14015dfbe: xor r11, r8
    r11 = t2;

    // 0x14015dfc1: imul r11, r8
    r11 = t3;

    // 0x14015dfc5: mov rcx, r11
    rcx = v3373;

    // 0x14015dfc8: shr rcx, 0x3c
    rcx = t4;

    // 0x14015dfcc: mov r10, r11
    r10 = v3373;

    // 0x14015dfcf: shr r10, 0x20
    r10 = t5;

    // 0x14015dfd3: shr r10, cl
    r10 = t6;

    // 0x14015dfe0: mov r14, rdx
    r14 = v3024;

    // 0x14015dfe3: xor r14, rbx
    r14 = t7;

    // 0x14015dfe6: imul r14, rbx
    r14 = t8;

    // 0x14015dfea: mov rcx, r14
    rcx = v3413;

    // 0x14015dfed: shr rcx, 0x3c
    rcx = t9;

    // 0x14015dff1: mov rsi, r14
    rsi = v3413;

    // 0x14015dff4: shr rsi, 0x20
    rsi = t10;

    // 0x14015dff8: shr rsi, cl
    rsi = t11;

    // 0x14015dffb: xor r10, r11
    r10 = t12;

    // 0x14015dffe: imul r10, r8
    r10 = t13;

    // 0x14015e002: xor rsi, r14
    rsi = t14;

    // 0x14015e005: imul rsi, rbx
    rsi = t15;

    // 0x14015e009: xor r10, rsi
    r10 = t16;

    // 0x14015e016: add r8, r10
    r8 = t17;

    // 0x14015e023: mov r11, rdx
    r11 = v3024;

    // 0x14015e026: xor r11, r10
    r11 = t18;

    // 0x14015e029: imul r11, r10
    r11 = t19;

    // 0x14015e02d: mov rcx, r11
    rcx = v3492;

    // 0x14015e030: shr rcx, 0x3c
    rcx = t20;

    // 0x14015e034: mov rbx, r11
    rbx = v3492;

    // 0x14015e037: shr rbx, 0x20
    rbx = t21;

    // 0x14015e03b: shr rbx, cl
    rbx = t22;

    // 0x14015e03e: xor rbx, r11
    rbx = t23;

    // 0x14015e041: imul rbx, r10
    rbx = t24;

    // 0x14015e045: xor rbx, rsi
    rbx = t25;

    // 0x14015e052: xor r10, rbx
    r10 = t26;

    // 0x14015e05f: mov rbx, rdx
    rbx = v3024;

    // 0x14015e062: xor rbx, r11
    rbx = t27;

    // 0x14015e065: imul rbx, r11
    rbx = t28;

    // 0x14015e069: mov rcx, rbx
    rcx = v3559;

    // 0x14015e06c: shr rcx, 0x3c
    rcx = t29;

    // 0x14015e070: mov r14, rbx
    r14 = v3559;

    // 0x14015e073: shr r14, 0x20
    r14 = t30;

    // 0x14015e077: shr r14, cl
    r14 = t31;

    // 0x14015e07a: xor r14, rbx
    r14 = t32;

    // 0x14015e07d: imul r14, r11
    r14 = t33;

    // 0x14015e081: xor r14, rsi
    r14 = t34;

    // 0x14015e08e: xor rcx, r14
    rcx = t35;

    // 0x14015e093: or rcx, r10
    rcx = t36;

    // 0x14015e096: sete bl
    rbx = t37;

    // 0x14015e0a3: xor rdx, r10
    rdx = t38;

    // 0x14015e0a6: imul rdx, r10
    rdx = t39;

    // 0x14015e0aa: mov rcx, rdx
    rcx = v3640;

    // 0x14015e0ad: shr rcx, 0x3c
    rcx = t40;

    // 0x14015e0b1: mov r11, rdx
    r11 = v3640;

    // 0x14015e0b4: shr r11, 0x20
    r11 = t41;

    // 0x14015e0b8: shr r11, cl
    r11 = t42;

    // 0x14015e0bb: xor r11, rdx
    r11 = t43;

    // 0x14015e0be: imul r11, r10
    r11 = t44;

    // 0x14015e0c2: xor r11, rsi
    r11 = t45;

    // 0x14015e0d4: sete dl
    rdx = t46;

    // 0x14015e0d7: and edx, ebx
    rdx = t47;

    // 0x14015e0d9: imul rdx, r8
    rdx = t48;

    // 0x14015e0e7: mov r10, rax
    r10 = v2936;

    // 0x14015e0f1: mov rcx, r10
    rcx = v3729;

    // 0x14015e0f8: mov rsi, r10
    rsi = v3729;

    // 0x14015e10c: mov rbx, rax
    rbx = v2936;

    // 0x14015e116: mov rcx, rbx
    rcx = v3769;

    // 0x14015e11d: mov r14, rbx
    r14 = v3769;

    // 0x14015e14f: mov r11, rax
    r11 = v2936;

    // 0x14015e159: mov rcx, r11
    rcx = v3847;

    // 0x14015e160: mov rbx, r11
    rbx = v3847;

    // 0x14015e181: mov r14, r15
    r14 = v3189;

    // 0x14015e1a0: sub r8, rdx
    r8 = t49;

    // 0x14015e1a3: imul r8, rdi
    r8 = v3940;

    // 0x14015e1b7: mov r11, rax
    r11 = v2936;

    // 0x14015e1c1: mov rcx, r11
    rcx = v3972;

    // 0x14015e1c8: mov r15, r11
    r15 = v3972;

    // 0x14015e1fb: mov r11, rdi
    r11 = v4042;

    // 0x14015e213: mov rcx, rax
    rcx = v4071;

    // 0x14015e21a: mov r10, rax
    r10 = v4071;

    // 0x14015e22e: add r8, rdx
    r8 = t50;

    // 0x14015e231: sub r10, r8
    r10 = t51;

    // 0x14015e23e: add rbx, r10
    rbx = t52;

    // 0x14015e245: add rbx, r8
    rbx = v4118;

    // 0x14015e252: mov r10, qword ptr [rbp - 0x58]
    r10 = v2998;

    // 0x14015e256: mov rsi, r10
    rsi = v4158;

    // 0x14015e259: xor rsi, rdx
    rsi = v4156;

    // 0x14015e260: mov rcx, rsi
    rcx = v4169;

    // 0x14015e267: mov rax, rsi
    rax = v4169;

    // 0x14015e27b: mov r8, r10
    r8 = v4158;

    // 0x14015e27e: mov r9, r10
    r9 = v4158;

    // 0x14015e281: xor r8, rdi
    r8 = v4198;

    // 0x14015e288: mov rcx, r8
    rcx = v4211;

    // 0x14015e28f: mov r10, r8
    r10 = v4211;

    // 0x14015e2c1: mov rdi, r9
    rdi = v4202;

    // 0x14015e2c4: xor rdi, rsi
    rdi = v4278;

    // 0x14015e2cb: mov rcx, rdi
    rcx = v4289;

    // 0x14015e2d2: mov r8, rdi
    r8 = v4289;

    // 0x14015e303: sub rdi, rbx
    rdi = t53;

    // 0x14015e30a: imul rdi, r14
    rdi = v4356;

    // 0x14015e30e: mov r15, rdi
    r15 = v4366;

    // 0x14015e321: mov rdi, r9
    rdi = v4202;

    // 0x14015e324: xor rdi, rsi
    rdi = v4381;

    // 0x14015e32b: mov rcx, rdi
    rcx = v4392;

    // 0x14015e332: mov r10, rdi
    r10 = v4392;

    // 0x14015e374: mov rsi, r9
    rsi = v4202;

    // 0x14015e377: xor rsi, rdx
    rsi = v4480;

    // 0x14015e37e: mov rcx, rsi
    rcx = v4491;

    // 0x14015e385: mov rdi, rsi
    rdi = v4491;

    // 0x14015e39d: mov rax, rdi
    rax = v4531;

    // 0x14015e3a0: sub rax, rbx
    rax = t54;

    // 0x14015e3a7: sub rax, r15
    rax = t55;

    // 0x14015e3aa: mov r10, r15
    r10 = v4370;

    // 0x14015e3bb: add r15, rax
    r15 = t56;

    // 0x14015e3c8: mov rdx, r9
    rdx = v4202;

    // 0x14015e3cb: mov rdi, r9
    rdi = v4202;

    // 0x14015e3ce: xor rdi, r11
    rdi = v4601;

    // 0x14015e3d5: mov rcx, rdi
    rcx = v4614;

    // 0x14015e3dc: mov rsi, rdi
    rsi = v4614;

    // 0x14015e3f0: mov rax, rdx
    rax = v4603;

    // 0x14015e3f3: mov r13, rdx
    r13 = v4603;

    // 0x14015e3f6: xor rax, r9
    rax = v4643;

    // 0x14015e3fd: mov rcx, rax
    rcx = v4656;

    // 0x14015e404: mov rdx, rax
    rdx = v4656;

    // 0x14015e436: mov rdi, r13
    rdi = v4647;

    // 0x14015e439: xor rdi, rsi
    rdi = v4723;

    // 0x14015e440: mov rcx, rdi
    rcx = v4734;

    // 0x14015e447: mov r9, rdi
    r9 = v4734;

    // 0x14015e46c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3189;

    // 0x14015e473: mov r8, qword ptr [rbp - 0x48]
    r8 = v2866;

    // 0x14015e47a: lea rsi, [r10 + r15]
    rsi = v4578;

    // 0x14015e47e: add rsi, rbx
    rsi = t57;

    // 0x14015e48b: sub rdi, rsi
    rdi = t58;

    // 0x14015e496: imul rdi, r9
    rdi = v4819;

    // 0x14015e49d: sete bl
    rbx = t59;

    // 0x14015e4aa: mov rax, r13
    rax = v4647;

    // 0x14015e4ad: mov r10, r13
    r10 = v4647;

    // 0x14015e4b0: xor rax, r9
    rax = v4853;

    // 0x14015e4b7: mov rcx, rax
    rcx = v4866;

    // 0x14015e4be: mov r11, rax
    r11 = v4866;

    // 0x14015e4d2: mov r13, qword ptr [rbp - 0x70]
    r13 = v3161;

    // 0x14015e4d6: mov r12, qword ptr [rbp - 0x68]
    r12 = v3343;

    // 0x14015e4de: and bl, r8b
    rbx = t59;

    // 0x14015e50f: mov r9, r10
    r9 = v4857;

    // 0x14015e512: xor r9, rax
    r9 = v4965;

    // 0x14015e519: mov rcx, r9
    rcx = v4976;

    // 0x14015e520: mov r11, r9
    r11 = v4976;

    // 0x14015e534: mov rax, r11
    rax = v5016;

    // 0x14015e537: sub rax, qword ptr [rbp - 0x20]
    rax = t60;

    // 0x14015e53b: sub rax, qword ptr [rbp - 0x28]
    rax = t61;

    // 0x14015e53f: sub rax, r15
    rax = v5033;

    // 0x14015e542: sub rax, rdi
    rax = t62;

    // 0x14015e54f: add rdx, rax
    rdx = t63;

    // 0x14015e552: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2807;

    // 0x14015e559: add rsi, rbx
    rsi = t64;

    // 0x14015e55c: add rsi, rdi
    rsi = t65;

    // 0x14015e569: add rcx, rsi
    rcx = t66;

    // 0x14015e570: add rcx, rdx
    rcx = v5087;

    // 0x14015e573: mov r9, qword ptr [rbp - 0x18]
    r9 = v3189;

    // 0x14015e57f: mov r8, qword ptr [rbp - 0x30]
    r8 = v4462;

    // 0x14015e583: mov rax, r8
    rax = v5120;

    // 0x14015e586: or rax, r14
    rax = v4364;

    // 0x14015e59e: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2820;

    // 0x14015e5a5: imul rsi, rdi
    rsi = t67;

    // 0x14015e5ad: add rsi, rdi
    rsi = v5156;

    // 0x14015e5b0: mov r12, qword ptr [rbp - 0x50]
    r12 = v2805;

    // 0x14015e5c7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2883;

    // 0x14015e5d3: add rsi, rdi
    rsi = v5200;

    // 0x14015e5de: mov rdx, r9
    rdx = v5107;

    // 0x14015e5e7: mov rsi, rdx
    rsi = v5238;

    // 0x14015e5ea: mov rdx, r10
    rdx = v4857;

    // 0x14015e5f8: or rsi, rdx
    rsi = v5257;

    // 0x14015e609: sub rsi, r10
    rsi = v5268;

    // 0x14015e614: imul rsi, r14
    rsi = v5272;

    // 0x14015e61f: add rdi, rsi
    rdi = v5286;

    // 0x14015e622: add rdi, r10
    rdi = v5302;

    // 0x14015e625: mov r9, qword ptr [rbp - 0x78]
    r9 = v3285;

    // 0x14015e629: mov rsi, r9
    rsi = v5318;

    // 0x14015e633: mov r15, qword ptr [rbp - 0x40]
    r15 = v4827;

    // 0x14015e637: imul rsi, r15
    rsi = v5326;

    // 0x14015e648: add r9, rdi
    r9 = v5348;

    // 0x14015e653: mov r9, qword ptr [rbp - 0x10]
    r9 = v4042;

    // 0x14015e657: or r9, qword ptr [rbp - 0x60]
    r9 = v3920;

    // 0x14015e65b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3026;

    // 0x14015e662: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3011;

    // 0x14015e669: sub rsi, rdx
    rsi = t68;

    // 0x14015e66f: or r14, r13
    r14 = v5408;

    // 0x14015e672: or r14, r9
    r14 = v5415;

    // 0x14015e675: or r14, r8
    r14 = v5422;

    // 0x14015e678: imul r14, rsi
    r14 = v5400;

    // 0x14015e67c: add r14, rdx
    r14 = t69;

    // 0x14015e699: sub r11, rdx
    r11 = v5016;

    // 0x14015e6a9: add rdx, rbx
    rdx = v5067;

    // 0x14015e6bd: add rdi, rsi
    rdi = v5501;

    // 0x14015e6d2: imul rdx, r9
    rdx = v5532;

    // 0x14015e6e7: imul r8, r9
    r8 = v5540;

    // 0x14015e6f9: imul rdi, rax
    rdi = v5554;

    // 0x14015e70d: imul rax, r15
    rax = v5570;

    // 0x14015e728: add rdx, r8
    rdx = v5618;

    // 0x14015e738: add rax, rcx
    rax = t70;

    // 0x14015e742: pop rbp
    rbp = v2057;

    // 0x140484508: mov rsp, r12
    rsp = v5174;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5166;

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
    rax = v5368;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5440;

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

    // 0x140484518: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t71;
    *(uint8_t*)0x7fff001fee4e = t72;
    *(uint8_t*)0x7fff001fee4d = t73;
    *(uint8_t*)0x7fff001fee4c = t74;
    *(uint8_t*)0x7fff001fee4b = t75;
    *(uint8_t*)0x7fff001fee4a = t76;
    *(uint8_t*)0x7fff001fee49 = t77;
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
    *(uint8_t*)0x7fff001fee77 = t78;
    *(uint8_t*)0x7fff001fee76 = t79;
    *(uint8_t*)0x7fff001fee75 = t80;
    *(uint8_t*)0x7fff001fee74 = t81;
    *(uint8_t*)0x7fff001fee73 = t82;
    *(uint8_t*)0x7fff001fee72 = t83;
    *(uint8_t*)0x7fff001fee71 = t84;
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
    *(uint8_t*)0x7fff001fee97 = t85;
    *(uint8_t*)0x7fff001fee96 = t86;
    *(uint8_t*)0x7fff001fee95 = t87;
    *(uint8_t*)0x7fff001fee94 = t88;
    *(uint8_t*)0x7fff001fee93 = t89;
    *(uint8_t*)0x7fff001fee92 = t90;
    *(uint8_t*)0x7fff001fee91 = t91;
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
    *(uint8_t*)0x7fff001feecf = t92;
    *(uint8_t*)0x7fff001feece = t93;
    *(uint8_t*)0x7fff001feecd = t94;
    *(uint8_t*)0x7fff001feecc = t95;
    *(uint8_t*)0x7fff001feecb = t96;
    *(uint8_t*)0x7fff001feeca = t97;
    *(uint8_t*)0x7fff001feec9 = t98;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t99;
    *(uint8_t*)0x7fff001fee26 = t100;
    *(uint8_t*)0x7fff001fee25 = t101;
    *(uint8_t*)0x7fff001fee24 = t102;
    *(uint8_t*)0x7fff001fee23 = t103;
    *(uint8_t*)0x7fff001fee22 = t104;
    *(uint8_t*)0x7fff001fee21 = t105;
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
    *(uint8_t*)0x7fff001fef2f = t106;
    *(uint8_t*)0x7fff001fef2e = t107;
    *(uint8_t*)0x7fff001fef2d = t108;
    *(uint8_t*)0x7fff001fef2c = t109;
    *(uint8_t*)0x7fff001fef2b = t110;
    *(uint8_t*)0x7fff001fef2a = t111;
    *(uint8_t*)0x7fff001fef29 = t112;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t113;
    *(uint8_t*)0x7fff001fef3e = t114;
    *(uint8_t*)0x7fff001fef3d = t115;
    *(uint8_t*)0x7fff001fef3c = t116;
    *(uint8_t*)0x7fff001fef3b = t117;
    *(uint8_t*)0x7fff001fef3a = t118;
    *(uint8_t*)0x7fff001fef39 = t119;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t120;
    *(uint8_t*)0x7fff001fef46 = t121;
    *(uint8_t*)0x7fff001fef45 = t122;
    *(uint8_t*)0x7fff001fef44 = t123;
    *(uint8_t*)0x7fff001fef43 = t124;
    *(uint8_t*)0x7fff001fef42 = t125;
    *(uint8_t*)0x7fff001fef41 = t126;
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
    *(uint8_t*)0x7fff001fef67 = t127;
    *(uint8_t*)0x7fff001fef66 = t128;
    *(uint8_t*)0x7fff001fef65 = t129;
    *(uint8_t*)0x7fff001fef64 = t130;
    *(uint8_t*)0x7fff001fef63 = t131;
    *(uint8_t*)0x7fff001fef62 = t132;
    *(uint8_t*)0x7fff001fef61 = t133;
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
    *(uint8_t*)0x7fff001fef97 = t134;
    *(uint8_t*)0x7fff001fef96 = t135;
    *(uint8_t*)0x7fff001fef95 = t136;
    *(uint8_t*)0x7fff001fef94 = t137;
    *(uint8_t*)0x7fff001fef93 = t138;
    *(uint8_t*)0x7fff001fef92 = t139;
    *(uint8_t*)0x7fff001fef91 = t140;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t141;
    *(uint8_t*)0x7fff001fef9e = t142;
    *(uint8_t*)0x7fff001fef9d = t143;
    *(uint8_t*)0x7fff001fef9c = t144;
    *(uint8_t*)0x7fff001fef9b = t145;
    *(uint8_t*)0x7fff001fef9a = t146;
    *(uint8_t*)0x7fff001fef99 = t147;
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
    *(uint8_t*)0x7fff001fefb7 = t148;
    *(uint8_t*)0x7fff001fefb6 = t149;
    *(uint8_t*)0x7fff001fefb5 = t150;
    *(uint8_t*)0x7fff001fefb4 = t151;
    *(uint8_t*)0x7fff001fefb3 = t152;
    *(uint8_t*)0x7fff001fefb2 = t153;
    *(uint8_t*)0x7fff001fefb1 = t154;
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

    // 0x14039f4e7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14104548b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141045499: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1410454ae: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xb9;
    *(uint8_t*)0x7fff001fefe6 = 0x65;
    *(uint8_t*)0x7fff001fefe5 = 0xd1;
    *(uint8_t*)0x7fff001fefe4 = 0x2b;
    *(uint8_t*)0x7fff001fefe3 = 0x3a;
    *(uint8_t*)0x7fff001fefe2 = 0x89;
    *(uint8_t*)0x7fff001fefe1 = 0x85;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14015ddc1: push rbp
    *(uint8_t*)0x7fff001fee37 = t127;
    *(uint8_t*)0x7fff001fee36 = t128;
    *(uint8_t*)0x7fff001fee35 = t129;
    *(uint8_t*)0x7fff001fee34 = t130;
    *(uint8_t*)0x7fff001fee33 = t131;
    *(uint8_t*)0x7fff001fee32 = t132;
    *(uint8_t*)0x7fff001fee31 = t133;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14015ddd3: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xbc;
    *(uint8_t*)0x7fff001fedae = 0xd6;
    *(uint8_t*)0x7fff001fedad = 0x36;
    *(uint8_t*)0x7fff001fedac = 0x17;
    *(uint8_t*)0x7fff001fedab = 0x1c;
    *(uint8_t*)0x7fff001fedaa = 0xb0;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2807;

    // 0x14015dddf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t155;
    *(uint8_t*)0x7fff001feda6 = t156;
    *(uint8_t*)0x7fff001feda5 = t157;
    *(uint8_t*)0x7fff001feda4 = t158;
    *(uint8_t*)0x7fff001feda3 = t159;
    *(uint8_t*)0x7fff001feda2 = t160;
    *(uint8_t*)0x7fff001feda1 = t161;
    *(uint64_t*)0x7fff001feda0 = v2820;

    // 0x14015ddf8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x36cd64017656e33f;

    // 0x14015ddfb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14015de0b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x36cd64017656e340;

    // 0x14015de62: cmp r11, rax
    *(bytes<0>*)<sym> = 0x67956ef1d1454fba;

    // 0x14015de79: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xaaeecb14100d7ef2;

    // 0x14015de7f: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x14015de8c: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xaaeecb14100d7ef1;

    // 0x14015de8f: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x14015de9a: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2985;

    // 0x14015dea8: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2998;

    // 0x14015deb3: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t162;
    *(uint8_t*)0x7fff001fed8e = t163;
    *(uint8_t*)0x7fff001fed8d = t164;
    *(uint8_t*)0x7fff001fed8c = t165;
    *(uint8_t*)0x7fff001fed8b = t166;
    *(uint8_t*)0x7fff001fed8a = t167;
    *(uint8_t*)0x7fff001fed89 = t168;
    *(uint64_t*)0x7fff001fed88 = v3011;

    // 0x14015dec8: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x43;
    *(uint8_t*)0x7fff001fed96 = 0xf3;
    *(uint8_t*)0x7fff001fed95 = 0xee;
    *(uint8_t*)0x7fff001fed94 = 0xf1;
    *(uint8_t*)0x7fff001fed93 = 0x2e;
    *(uint8_t*)0x7fff001fed92 = 0xf5;
    *(uint8_t*)0x7fff001fed91 = 0xb7;
    *(uint64_t*)0x7fff001fed90 = v3026;

    // 0x14015dedc: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2883;

    // 0x14015df20: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2866;

    // 0x14015df2b: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x6;
    *(uint8_t*)0x7fff001fedc6 = 0x1f;
    *(uint8_t*)0x7fff001fedc5 = 0xb;
    *(uint8_t*)0x7fff001fedc4 = 0x2c;
    *(uint8_t*)0x7fff001fedc3 = 0x4;
    *(uint8_t*)0x7fff001fedc2 = 0x82;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v3161;

    // 0x14015df60: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14015df67: cmp rsi, r10
    *(bytes<0>*)<sym> = v3228;

    // 0x14015df82: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3285;

    // 0x14015dfad: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3343;

    // 0x14015e0d1: cmp r11, rcx
    *(bytes<0>*)<sym> = t169;

    // 0x14015e0d7: and edx, ebx
    *(bytes<0>*)<sym> = t170;

    // 0x14015e184: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0xb9;
    *(uint8_t*)0x7fff001fee1e = 0x65;
    *(uint8_t*)0x7fff001fee1d = 0xd1;
    *(uint8_t*)0x7fff001fee1c = 0x2b;
    *(uint8_t*)0x7fff001fee1b = 0x3a;
    *(uint8_t*)0x7fff001fee1a = 0x89;
    *(uint8_t*)0x7fff001fee19 = 0x85;
    *(uint64_t*)0x7fff001fee18 = v3189;

    // 0x14015e192: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3920;

    // 0x14015e1e9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x48376180ef80e82b;

    // 0x14015e1fe: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4042;

    // 0x14015e353: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x76596d7b22d71999;

    // 0x14015e366: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4462;

    // 0x14015e399: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x22;
    *(uint8_t*)0x7fff001fedfe = 0x15;
    *(uint8_t*)0x7fff001fedfd = 0x4b;
    *(uint8_t*)0x7fff001fedfc = 0xb6;
    *(uint8_t*)0x7fff001fedfb = 0xd;
    *(uint8_t*)0x7fff001fedfa = 0x97;
    *(uint8_t*)0x7fff001fedf9 = 0x15;
    *(uint64_t*)0x7fff001fedf8 = v4531;

    // 0x14015e3a3: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t171;
    *(uint8_t*)0x7fff001fee16 = t172;
    *(uint8_t*)0x7fff001fee15 = t173;
    *(uint8_t*)0x7fff001fee14 = t174;
    *(uint8_t*)0x7fff001fee13 = t175;
    *(uint8_t*)0x7fff001fee12 = t176;
    *(uint8_t*)0x7fff001fee11 = t177;
    *(uint64_t*)0x7fff001fee10 = v4148;

    // 0x14015e3ad: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t178;
    *(uint8_t*)0x7fff001fee0e = t179;
    *(uint8_t*)0x7fff001fee0d = t180;
    *(uint8_t*)0x7fff001fee0c = t181;
    *(uint8_t*)0x7fff001fee0b = t182;
    *(uint8_t*)0x7fff001fee0a = t183;
    *(uint8_t*)0x7fff001fee09 = t184;
    *(uint64_t*)0x7fff001fee08 = v4370;

    // 0x14015e492: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4827;

    // 0x14015e4da: mov qword ptr [rcx + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4899;

    // 0x14015e4f8: cmp r11, rax
    *(bytes<0>*)<sym> = 0xaf158426a9c015cf;

    // 0x14015e5b4: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t185;
    *(uint8_t*)0x7fff001fee46 = t186;
    *(uint8_t*)0x7fff001fee45 = t187;
    *(uint8_t*)0x7fff001fee44 = t188;
    *(uint8_t*)0x7fff001fee43 = t189;
    *(uint8_t*)0x7fff001fee42 = t190;
    *(uint8_t*)0x7fff001fee41 = t191;
    *(uint64_t*)0x7fff001fee40 = v5099;

    // 0x14015e5b8: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t192;
    *(uint8_t*)0x7fff001fee4e = t193;
    *(uint8_t*)0x7fff001fee4d = t194;
    *(uint8_t*)0x7fff001fee4c = t195;
    *(uint8_t*)0x7fff001fee4b = t196;
    *(uint8_t*)0x7fff001fee4a = t197;
    *(uint8_t*)0x7fff001fee49 = t198;
    *(uint64_t*)0x7fff001fee48 = v5166;

    // 0x14015e5d6: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5210;

    // 0x14015e64b: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5368;

    // 0x14015e67f: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t199;
    *(uint8_t*)0x7fff001fef46 = t200;
    *(uint8_t*)0x7fff001fef45 = t201;
    *(uint8_t*)0x7fff001fef44 = t202;
    *(uint8_t*)0x7fff001fef43 = t203;
    *(uint8_t*)0x7fff001fef42 = t204;
    *(uint8_t*)0x7fff001fef41 = t205;
    *(uint64_t*)0x7fff001fef40 = v5440;

    // 0x14015e6c0: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x13;
    *(uint8_t*)0x7fff001fefde = 0x20;
    *(uint8_t*)0x7fff001fefdd = 0xad;
    *(uint8_t*)0x7fff001fefdc = 0xf0;
    *(uint8_t*)0x7fff001fefdb = 0x83;
    *(uint8_t*)0x7fff001fefda = 0xfb;
    *(uint8_t*)0x7fff001fefd9 = 0x44;
    *(uint64_t*)0x7fff001fefd8 = v5513;

    // 0x14048450b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x45;
    *(uint64_t*)0x7fff001fee38 = 0x140484510;

    // 0x140484518: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x45;
    *(uint64_t*)0x7fff001feff8 = 0x14048451c;

    // 0x48dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
