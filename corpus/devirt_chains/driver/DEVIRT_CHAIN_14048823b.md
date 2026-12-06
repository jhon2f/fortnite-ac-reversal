# Devirtualized pseudocode — chain driver_14048823b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048823b` |
| seed | `0x8f380a386166bc4c` |
| insns_emulated | `4000` |
| expected_insns | `409` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046efb48` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 408 |
| raw mem_writes | 7786 |
| stmts after lifting | 8194 |
| constant-only writes before fold | 7824 |
| constant-only writes after fold  | 7824 |
| byte-stores coalesced | 67 |
| stmts killed by DCE | 7383 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x0
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046efb4a
```

## CSE common sub-expressions

```
    t1 = (v3364 ^ v3362)
    t2 = (v3366 * v3362)
    t3 = (v3377 >> 0x3c)
    t4 = (v3386 >> 0x20)
    t5 = (v3388 >> (zext<64>(extract<7:0>(v3379)) & 0x3f))
    t6 = (v3395 ^ v3373)
    t7 = (v3422 * v3362)
    t8 = (v3435 ^ v3433)
    t9 = (v3437 * v3433)
   t10 = (v3448 >> 0x3c)
   t11 = (v3457 >> 0x20)
   t12 = (v3459 >> (zext<64>(extract<7:0>(v3450)) & 0x3f))
   t13 = (v3466 ^ v3444)
   t14 = (v3482 ^ v3480)
   t15 = (v3484 * v3480)
   t16 = (v3495 >> 0x3c)
   t17 = (v3504 >> 0x20)
   t18 = (v3506 >> (zext<64>(extract<7:0>(v3497)) & 0x3f))
   t19 = (v3473 * v3433)
   t20 = (v3513 ^ v3491)
   t21 = (v3524 * v3480)
   t22 = (v3531 ^ v3429)
   t23 = (v3544 ^ v3542)
   t24 = (v3546 * v3542)
   t25 = (v3557 >> 0x3c)
   t26 = (v3566 >> 0x20)
   t27 = (v3568 >> (zext<64>(extract<7:0>(v3559)) & 0x3f))
   t28 = (v3582 ^ v3535)
   t29 = (v3575 ^ v3553)
   t30 = (v3520 ^ v3429)
   t31 = (v3591 * v3542)
   t32 = (v3605 ^ v3429)
   t33 = (v3616 ^ v3609)
   t34 = (v3625 + v3598)
   t35 = (v3618 | v3584)
   t36 = concat(0x0, ((v3647 == 1) ? 0x1 : 0x0))
   t37 = (v3304 ^ v3651)
   t38 = (v3653 * v3651)
   t39 = (v3664 >> 0x3c)
   t40 = (v3673 >> 0x20)
   t41 = (v3675 >> (zext<64>(extract<7:0>(v3666)) & 0x3f))
   t42 = (v3682 ^ v3660)
   t43 = (v3689 * v3651)
   t44 = (v3696 ^ v3429)
   t45 = concat(0x0, ((v3715 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3721)
   t47 = (v3627 * v3729)
   t48 = (v3957 - v3931)
   t49 = (v4242 - v3931)
   t50 = (v4265 + v4257)
   t51 = (v3931 + v4124)
   t52 = (v4291 + v4283)
   t53 = (v4165 + v4305)
   t54 = (v4343 * v4345)
   t55 = (v4351 + v4347)
   t56 = (v4375 + v4367)
   t57 = (v4137 - v4385)
   t58 = (v4509 - v4184)
   t59 = (v4519 + v4511)
   t60 = (v4562 - v3598)
   t61 = (v3598 + v4124)
   t62 = (v4584 + v4576)
   t63 = (v4613 * v4345)
   t64 = (v4635 + v4627)
   t65 = (v4637 + v4313)
   t66 = extract<63:56>(v2048)
   t67 = extract<55:48>(v2048)
   t68 = extract<47:40>(v2048)
   t69 = extract<39:32>(v2048)
   t70 = extract<31:24>(v2048)
   t71 = extract<23:16>(v2048)
   t72 = extract<15:8>(v2048)
   t73 = extract<63:56>(v2050)
   t74 = extract<55:48>(v2050)
   t75 = extract<47:40>(v2050)
   t76 = extract<39:32>(v2050)
   t77 = extract<31:24>(v2050)
   t78 = extract<23:16>(v2050)
   t79 = extract<15:8>(v2050)
   t80 = extract<63:56>(v2054)
   t81 = extract<55:48>(v2054)
   t82 = extract<47:40>(v2054)
   t83 = extract<39:32>(v2054)
   t84 = extract<31:24>(v2054)
   t85 = extract<23:16>(v2054)
   t86 = extract<15:8>(v2054)
   t87 = extract<63:56>(v2058)
   t88 = extract<55:48>(v2058)
   t89 = extract<47:40>(v2058)
   t90 = extract<39:32>(v2058)
   t91 = extract<31:24>(v2058)
   t92 = extract<23:16>(v2058)
   t93 = extract<15:8>(v2058)
   t94 = extract<63:56>(v2056)
   t95 = extract<55:48>(v2056)
   t96 = extract<47:40>(v2056)
   t97 = extract<39:32>(v2056)
   t98 = extract<31:24>(v2056)
   t99 = extract<23:16>(v2056)
  t100 = extract<15:8>(v2056)
  t101 = extract<63:56>(v2051)
  t102 = extract<55:48>(v2051)
  t103 = extract<47:40>(v2051)
  t104 = extract<39:32>(v2051)
  t105 = extract<31:24>(v2051)
  t106 = extract<23:16>(v2051)
  t107 = extract<15:8>(v2051)
  t108 = extract<63:56>(v2053)
  t109 = extract<55:48>(v2053)
  t110 = extract<47:40>(v2053)
  t111 = extract<39:32>(v2053)
  t112 = extract<31:24>(v2053)
  t113 = extract<23:16>(v2053)
  t114 = extract<15:8>(v2053)
  t115 = extract<63:56>(v2055)
  t116 = extract<55:48>(v2055)
  t117 = extract<47:40>(v2055)
  t118 = extract<39:32>(v2055)
  t119 = extract<31:24>(v2055)
  t120 = extract<23:16>(v2055)
  t121 = extract<15:8>(v2055)
  t122 = extract<63:56>(v2057)
  t123 = extract<55:48>(v2057)
  t124 = extract<47:40>(v2057)
  t125 = extract<39:32>(v2057)
  t126 = extract<31:24>(v2057)
  t127 = extract<23:16>(v2057)
  t128 = extract<15:8>(v2057)
  t129 = extract<63:56>(v2403)
  t130 = extract<55:48>(v2403)
  t131 = extract<47:40>(v2403)
  t132 = extract<39:32>(v2403)
  t133 = extract<31:24>(v2403)
  t134 = extract<23:16>(v2403)
  t135 = extract<15:8>(v2403)
  t136 = extract<63:56>(v2059)
  t137 = extract<55:48>(v2059)
  t138 = extract<47:40>(v2059)
  t139 = extract<39:32>(v2059)
  t140 = extract<31:24>(v2059)
  t141 = extract<23:16>(v2059)
  t142 = extract<15:8>(v2059)
  t143 = extract<63:56>(v2049)
  t144 = extract<55:48>(v2049)
  t145 = extract<47:40>(v2049)
  t146 = extract<39:32>(v2049)
  t147 = extract<31:24>(v2049)
  t148 = extract<23:16>(v2049)
  t149 = extract<15:8>(v2049)
  t150 = (v3700 - v3707)
  t151 = (extract<31:0>(v3719) & extract<31:0>(v3649))
  t152 = extract<63:56>(v3722)
  t153 = extract<55:48>(v3722)
  t154 = extract<47:40>(v3722)
  t155 = extract<39:32>(v3722)
  t156 = extract<31:24>(v3721)
  t157 = extract<23:16>(v3721)
  t158 = extract<15:8>(v3721)
  t159 = extract<63:56>(v4139)
  t160 = extract<55:48>(v4139)
  t161 = extract<47:40>(v4139)
  t162 = extract<39:32>(v4139)
  t163 = extract<31:24>(v4139)
  t164 = extract<23:16>(v4139)
  t165 = extract<15:8>(v4139)
  t166 = extract<63:56>(v4152)
  t167 = extract<55:48>(v4152)
  t168 = extract<47:40>(v4152)
  t169 = extract<39:32>(v4152)
  t170 = extract<31:24>(v4152)
  t171 = extract<23:16>(v4152)
  t172 = extract<15:8>(v4152)
  t173 = extract<63:56>(v4313)
  t174 = extract<55:48>(v4313)
  t175 = extract<47:40>(v4313)
  t176 = extract<39:32>(v4313)
  t177 = extract<31:24>(v4313)
  t178 = extract<23:16>(v4313)
  t179 = extract<15:8>(v4313)
  t180 = extract<63:56>(v4305)
  t181 = extract<55:48>(v4305)
  t182 = extract<47:40>(v4305)
  t183 = extract<39:32>(v4305)
  t184 = extract<31:24>(v4305)
  t185 = extract<23:16>(v4305)
  t186 = extract<15:8>(v4305)
  t187 = extract<63:56>(v4452)
  t188 = extract<55:48>(v4452)
  t189 = extract<47:40>(v4452)
  t190 = extract<39:32>(v4452)
  t191 = extract<31:24>(v4452)
  t192 = extract<23:16>(v4452)
  t193 = extract<15:8>(v4452)
  t194 = extract<63:56>(v4594)
  t195 = extract<55:48>(v4594)
  t196 = extract<47:40>(v4594)
  t197 = extract<39:32>(v4594)
  t198 = extract<31:24>(v4594)
  t199 = extract<23:16>(v4594)
  t200 = extract<15:8>(v4594)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a4d0b2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140039d71: mov rbp, rsp
    rbp = v2770;

    // 0x140039d78: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140039dbe: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140039dde: add rsi, rax
    rsi = v2847;

    // 0x140039def: mov rsi, rdx
    rsi = v2855;

    // 0x140039e07: mov rax, rsi
    rax = v2922;

    // 0x140039e0d: mov rdi, rax
    rdi = v2933;

    // 0x140039e22: mov rax, rcx
    rax = v2915;

    // 0x140039e28: add rax, rdi
    rax = v2938;

    // 0x140039e59: mov r9, rax
    r9 = v2961;

    // 0x140039e60: mov rsi, rax
    rsi = v2961;

    // 0x140039e95: mov r8, r12
    r8 = v2673;

    // 0x140039ea9: mov r10, rax
    r10 = v2961;

    // 0x140039ef9: mov r9, qword ptr [r8 + 0x158]
    r9 = v2059;

    // 0x140039f24: mov rdi, rax
    rdi = v3353;

    // 0x140039f31: mov rsi, r9
    rsi = v3304;

    // 0x140039f34: xor rsi, rdx
    rsi = t1;

    // 0x140039f37: imul rsi, rdx
    rsi = t2;

    // 0x140039f3b: mov rcx, rsi
    rcx = v3373;

    // 0x140039f3e: shr rcx, 0x3c
    rcx = t3;

    // 0x140039f42: mov rax, rsi
    rax = v3373;

    // 0x140039f45: shr rax, 0x20
    rax = t4;

    // 0x140039f49: shr rax, cl
    rax = t5;

    // 0x140039f4f: mov r12, rdi
    r12 = v3402;

    // 0x140039f56: xor rax, rsi
    rax = t6;

    // 0x140039f59: imul rax, rdx
    rax = t7;

    // 0x140039f67: mov rsi, r9
    rsi = v3304;

    // 0x140039f6a: xor rsi, rdx
    rsi = t8;

    // 0x140039f6d: imul rsi, rdx
    rsi = t9;

    // 0x140039f71: mov rcx, rsi
    rcx = v3444;

    // 0x140039f74: shr rcx, 0x3c
    rcx = t10;

    // 0x140039f78: mov r14, rsi
    r14 = v3444;

    // 0x140039f7b: shr r14, 0x20
    r14 = t11;

    // 0x140039f7f: shr r14, cl
    r14 = t12;

    // 0x140039f82: xor r14, rsi
    r14 = t13;

    // 0x140039f8f: mov rbx, r9
    rbx = v3304;

    // 0x140039f92: xor rbx, rdi
    rbx = t14;

    // 0x140039f95: imul rbx, rdi
    rbx = t15;

    // 0x140039f99: mov rcx, rbx
    rcx = v3491;

    // 0x140039f9c: shr rcx, 0x3c
    rcx = t16;

    // 0x140039fa0: mov rsi, rbx
    rsi = v3491;

    // 0x140039fa3: shr rsi, 0x20
    rsi = t17;

    // 0x140039fa7: shr rsi, cl
    rsi = t18;

    // 0x140039faa: imul r14, rdx
    r14 = t19;

    // 0x140039fae: xor rsi, rbx
    rsi = t20;

    // 0x140039fb1: imul rsi, rdi
    rsi = t21;

    // 0x140039fb5: xor rsi, rax
    rsi = t22;

    // 0x140039fc2: mov rdi, r9
    rdi = v3304;

    // 0x140039fc5: xor rdi, rdx
    rdi = t23;

    // 0x140039fc8: imul rdi, rdx
    rdi = t24;

    // 0x140039fcc: mov rcx, rdi
    rcx = v3553;

    // 0x140039fcf: shr rcx, 0x3c
    rcx = t25;

    // 0x140039fd3: mov rbx, rdi
    rbx = v3553;

    // 0x140039fd6: shr rbx, 0x20
    rbx = t26;

    // 0x140039fda: shr rbx, cl
    rbx = t27;

    // 0x140039fe7: xor rcx, rsi
    rcx = t28;

    // 0x140039fea: xor rbx, rdi
    rbx = t29;

    // 0x140039fed: xor r14, rax
    r14 = t30;

    // 0x140039ff0: imul rbx, rdx
    rbx = t31;

    // 0x140039ff4: xor rbx, rax
    rbx = t32;

    // 0x14003a001: xor rsi, rbx
    rsi = t33;

    // 0x14003a00e: add r8, r14
    r8 = t34;

    // 0x14003a013: or rsi, rcx
    rsi = t35;

    // 0x14003a016: sete dl
    rdx = t36;

    // 0x14003a023: xor r9, rsi
    r9 = t37;

    // 0x14003a026: imul r9, rsi
    r9 = t38;

    // 0x14003a02a: mov rcx, r9
    rcx = v3660;

    // 0x14003a02d: shr rcx, 0x3c
    rcx = t39;

    // 0x14003a031: mov rbx, r9
    rbx = v3660;

    // 0x14003a034: shr rbx, 0x20
    rbx = t40;

    // 0x14003a038: shr rbx, cl
    rbx = t41;

    // 0x14003a03b: xor rbx, r9
    rbx = t42;

    // 0x14003a03e: imul rbx, rsi
    rbx = t43;

    // 0x14003a042: xor rbx, rax
    rbx = t44;

    // 0x14003a057: sete al
    rax = t45;

    // 0x14003a05a: and eax, edx
    rax = t46;

    // 0x14003a05c: mov r10, rax
    r10 = v3722;

    // 0x14003a06d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2855;

    // 0x14003a071: mov rdx, rdi
    rdx = v3744;

    // 0x14003a074: xor rdx, rax
    rdx = v3742;

    // 0x14003a07b: mov rcx, rdx
    rcx = v3755;

    // 0x14003a082: mov r15, rdx
    r15 = v3755;

    // 0x14003a096: mov r9, rdi
    r9 = v3744;

    // 0x14003a099: xor r9, rsi
    r9 = v3784;

    // 0x14003a0a0: mov rcx, r9
    rcx = v3795;

    // 0x14003a0a7: mov rbx, r9
    rbx = v3795;

    // 0x14003a0d9: mov rbx, rdi
    rbx = v3744;

    // 0x14003a0dc: mov rsi, rdi
    rsi = v3744;

    // 0x14003a0df: xor rsi, rdx
    rsi = v3862;

    // 0x14003a0e6: mov rcx, rsi
    rcx = v3875;

    // 0x14003a0ed: mov r9, rsi
    r9 = v3875;

    // 0x14003a10e: imul r8, r10
    r8 = t47;

    // 0x14003a112: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2792;

    // 0x14003a129: sub r10, r8
    r10 = t48;

    // 0x14003a140: mov r9, rbx
    r9 = v3864;

    // 0x14003a143: xor r9, rdx
    r9 = v3980;

    // 0x14003a14a: mov rcx, r9
    rcx = v3991;

    // 0x14003a151: mov rbx, r9
    rbx = v3991;

    // 0x14003a185: mov r11, rdi
    r11 = v3935;

    // 0x14003a193: or rax, r13
    rax = v4088;

    // 0x14003a1a0: imul rcx, rax
    rcx = v4102;

    // 0x14003a1b1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2673;

    // 0x14003a1bd: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x14003a1c4: mov rdx, qword ptr [rdi + 8]
    rdx = v2048;

    // 0x14003a1c8: mov rax, qword ptr [rdi + 0x50]
    rax = v2054;

    // 0x14003a1d0: mov rax, qword ptr [rdi + 0x170]
    rax = v2049;

    // 0x14003a1db: mov rsi, qword ptr [rdi + 0xc0]
    rsi = v2390;

    // 0x14003a1ec: mov rax, qword ptr [rbp - 0x10]
    rax = v2881;

    // 0x14003a20b: mov rax, qword ptr [rbp - 0x18]
    rax = v2855;

    // 0x14003a20f: xor rax, r12
    rax = v4191;

    // 0x14003a216: mov rcx, rax
    rcx = v4202;

    // 0x14003a21d: mov r11, rax
    r11 = v4202;

    // 0x14003a231: sub r11, r8
    r11 = t49;

    // 0x14003a234: sub r11, r10
    r11 = v4249;

    // 0x14003a241: add rax, r11
    rax = t50;

    // 0x14003a244: add r8, qword ptr [rbp - 8]
    r8 = t51;

    // 0x14003a248: add r8, r10
    r8 = v4275;

    // 0x14003a255: add rcx, r8
    rcx = t52;

    // 0x14003a25c: add rcx, rax
    rcx = v4293;

    // 0x14003a25f: add rsi, rcx
    rsi = t53;

    // 0x14003a273: mov r15, qword ptr [rbp - 0x40]
    r15 = v3722;

    // 0x14003a277: imul rax, r15
    rax = t54;

    // 0x14003a285: add rcx, rax
    rcx = t55;

    // 0x14003a288: mov r12, qword ptr [rbp - 0x38]
    r12 = v3939;

    // 0x14003a290: sub rax, rcx
    rax = v4347;

    // 0x14003a29d: add rsi, rax
    rsi = t56;

    // 0x14003a2a0: mov r10, qword ptr [rbp - 0x28]
    r10 = v4139;

    // 0x14003a2a4: sub rdx, r10
    rdx = t57;

    // 0x14003a2b1: mov r8, qword ptr [rbp - 0x18]
    r8 = v2855;

    // 0x14003a2b9: mov r11, qword ptr [rbp - 0x20]
    r11 = v3402;

    // 0x14003a2c7: sub r8, rax
    r8 = v4417;

    // 0x14003a2d2: or r13, r12
    r13 = v4361;

    // 0x14003a2d9: add rdx, r10
    rdx = v4385;

    // 0x14003a2e0: add rax, r11
    rax = v4403;

    // 0x14003a2e3: add r8, rax
    r8 = v4471;

    // 0x14003a2f4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4152;

    // 0x14003a2f8: sub rdx, r9
    rdx = t58;

    // 0x14003a305: add rax, rdx
    rax = t59;

    // 0x14003a319: add rdx, rax
    rdx = v4535;

    // 0x14003a32d: sub rax, r14
    rax = t60;

    // 0x14003a334: add r14, qword ptr [rbp - 8]
    r14 = t61;

    // 0x14003a342: add rdx, r14
    rdx = t62;

    // 0x14003a345: add rdx, rax
    rdx = v4586;

    // 0x14003a359: imul rax, r15
    rax = t63;

    // 0x14003a35d: add rcx, rax
    rcx = v4615;

    // 0x14003a360: add rcx, rsi
    rcx = v4619;

    // 0x14003a36d: add rax, rcx
    rax = t64;

    // 0x14003a370: add rax, qword ptr [rbp - 0x10]
    rax = t65;

    // 0x14003a374: mov r12, rdi
    r12 = v4118;

    // 0x14003a37b: pop rbp
    rbp = v2057;

    // 0x1403c10e4: mov rsp, r12
    rsp = v4653;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4452;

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
    rax = v4479;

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
    r10 = v4120;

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
    rdx = v4543;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c10f4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t66;
    *(uint8_t*)0x7fff001fee4e = t67;
    *(uint8_t*)0x7fff001fee4d = t68;
    *(uint8_t*)0x7fff001fee4c = t69;
    *(uint8_t*)0x7fff001fee4b = t70;
    *(uint8_t*)0x7fff001fee4a = t71;
    *(uint8_t*)0x7fff001fee49 = t72;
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
    *(uint8_t*)0x7fff001fee77 = t73;
    *(uint8_t*)0x7fff001fee76 = t74;
    *(uint8_t*)0x7fff001fee75 = t75;
    *(uint8_t*)0x7fff001fee74 = t76;
    *(uint8_t*)0x7fff001fee73 = t77;
    *(uint8_t*)0x7fff001fee72 = t78;
    *(uint8_t*)0x7fff001fee71 = t79;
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
    *(uint8_t*)0x7fff001fee97 = t80;
    *(uint8_t*)0x7fff001fee96 = t81;
    *(uint8_t*)0x7fff001fee95 = t82;
    *(uint8_t*)0x7fff001fee94 = t83;
    *(uint8_t*)0x7fff001fee93 = t84;
    *(uint8_t*)0x7fff001fee92 = t85;
    *(uint8_t*)0x7fff001fee91 = t86;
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
    *(uint8_t*)0x7fff001feecf = t87;
    *(uint8_t*)0x7fff001feece = t88;
    *(uint8_t*)0x7fff001feecd = t89;
    *(uint8_t*)0x7fff001feecc = t90;
    *(uint8_t*)0x7fff001feecb = t91;
    *(uint8_t*)0x7fff001feeca = t92;
    *(uint8_t*)0x7fff001feec9 = t93;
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
    *(uint8_t*)0x7fff001fee27 = t94;
    *(uint8_t*)0x7fff001fee26 = t95;
    *(uint8_t*)0x7fff001fee25 = t96;
    *(uint8_t*)0x7fff001fee24 = t97;
    *(uint8_t*)0x7fff001fee23 = t98;
    *(uint8_t*)0x7fff001fee22 = t99;
    *(uint8_t*)0x7fff001fee21 = t100;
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
    *(uint8_t*)0x7fff001fef2f = t101;
    *(uint8_t*)0x7fff001fef2e = t102;
    *(uint8_t*)0x7fff001fef2d = t103;
    *(uint8_t*)0x7fff001fef2c = t104;
    *(uint8_t*)0x7fff001fef2b = t105;
    *(uint8_t*)0x7fff001fef2a = t106;
    *(uint8_t*)0x7fff001fef29 = t107;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t108;
    *(uint8_t*)0x7fff001fef3e = t109;
    *(uint8_t*)0x7fff001fef3d = t110;
    *(uint8_t*)0x7fff001fef3c = t111;
    *(uint8_t*)0x7fff001fef3b = t112;
    *(uint8_t*)0x7fff001fef3a = t113;
    *(uint8_t*)0x7fff001fef39 = t114;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t115;
    *(uint8_t*)0x7fff001fef46 = t116;
    *(uint8_t*)0x7fff001fef45 = t117;
    *(uint8_t*)0x7fff001fef44 = t118;
    *(uint8_t*)0x7fff001fef43 = t119;
    *(uint8_t*)0x7fff001fef42 = t120;
    *(uint8_t*)0x7fff001fef41 = t121;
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
    *(uint8_t*)0x7fff001fef67 = t122;
    *(uint8_t*)0x7fff001fef66 = t123;
    *(uint8_t*)0x7fff001fef65 = t124;
    *(uint8_t*)0x7fff001fef64 = t125;
    *(uint8_t*)0x7fff001fef63 = t126;
    *(uint8_t*)0x7fff001fef62 = t127;
    *(uint8_t*)0x7fff001fef61 = t128;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t129;
    *(uint8_t*)0x7fff001fef96 = t130;
    *(uint8_t*)0x7fff001fef95 = t131;
    *(uint8_t*)0x7fff001fef94 = t132;
    *(uint8_t*)0x7fff001fef93 = t133;
    *(uint8_t*)0x7fff001fef92 = t134;
    *(uint8_t*)0x7fff001fef91 = t135;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t136;
    *(uint8_t*)0x7fff001fef9e = t137;
    *(uint8_t*)0x7fff001fef9d = t138;
    *(uint8_t*)0x7fff001fef9c = t139;
    *(uint8_t*)0x7fff001fef9b = t140;
    *(uint8_t*)0x7fff001fef9a = t141;
    *(uint8_t*)0x7fff001fef99 = t142;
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
    *(uint8_t*)0x7fff001fefb7 = t143;
    *(uint8_t*)0x7fff001fefb6 = t144;
    *(uint8_t*)0x7fff001fefb5 = t145;
    *(uint8_t*)0x7fff001fefb4 = t146;
    *(uint8_t*)0x7fff001fefb3 = t147;
    *(uint8_t*)0x7fff001fefb2 = t148;
    *(uint8_t*)0x7fff001fefb1 = t149;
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

    // 0x140488252: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a4d0c3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a4d0d4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140039d70: push rbp
    *(uint8_t*)0x7fff001fee37 = t122;
    *(uint8_t*)0x7fff001fee36 = t123;
    *(uint8_t*)0x7fff001fee35 = t124;
    *(uint8_t*)0x7fff001fee34 = t125;
    *(uint8_t*)0x7fff001fee33 = t126;
    *(uint8_t*)0x7fff001fee32 = t127;
    *(uint8_t*)0x7fff001fee31 = t128;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140039d80: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x1f;
    *(uint8_t*)0x7fff001fede6 = 0xe0;
    *(uint8_t*)0x7fff001fede5 = 0x92;
    *(uint8_t*)0x7fff001fede4 = 0x53;
    *(uint8_t*)0x7fff001fede3 = 0x5c;
    *(uint8_t*)0x7fff001fede2 = 0x7a;
    *(uint8_t*)0x7fff001fede1 = 0xed;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x140039d9b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xaa6a19bd89aaec35;

    // 0x140039daf: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xaa6a19bd89aaec36;

    // 0x140039de1: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2881;

    // 0x140039df2: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v2855;

    // 0x140039e6f: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140039e77: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140039e98: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x140039ec2: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140039ed3: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140039edf: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140039eec: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140039f52: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x45;
    *(uint8_t*)0x7fff001fee16 = 0x8b;
    *(uint8_t*)0x7fff001fee15 = 0x65;
    *(uint8_t*)0x7fff001fee14 = 0xc3;
    *(uint8_t*)0x7fff001fee13 = 0x4;
    *(uint8_t*)0x7fff001fee12 = 0x6e;
    *(uint8_t*)0x7fff001fee11 = 0xdf;
    *(uint64_t*)0x7fff001fee10 = v3402;

    // 0x14003a04f: cmp rbx, rax
    *(bytes<0>*)<sym> = t150;

    // 0x14003a05a: and eax, edx
    *(bytes<0>*)<sym> = t151;

    // 0x14003a05f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t152;
    *(uint8_t*)0x7fff001fedf6 = t153;
    *(uint8_t*)0x7fff001fedf5 = t154;
    *(uint8_t*)0x7fff001fedf4 = t155;
    *(uint8_t*)0x7fff001fedf3 = t156;
    *(uint8_t*)0x7fff001fedf2 = t157;
    *(uint8_t*)0x7fff001fedf1 = t158;
    *(uint64_t*)0x7fff001fedf0 = v3722;

    // 0x14003a11b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3939;

    // 0x14003a175: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4826afb808029232;

    // 0x14003a1c0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x24;
    *(uint8_t*)0x7fff001fee2e = 0xa0;
    *(uint8_t*)0x7fff001fee2d = 0xce;
    *(uint8_t*)0x7fff001fee2c = 0x85;
    *(uint8_t*)0x7fff001fee2b = 0x5e;
    *(uint8_t*)0x7fff001fee2a = 0xe5;
    *(uint8_t*)0x7fff001fee29 = 0x9a;
    *(uint64_t*)0x7fff001fee28 = v4124;

    // 0x14003a1cc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t159;
    *(uint8_t*)0x7fff001fee0e = t160;
    *(uint8_t*)0x7fff001fee0d = t161;
    *(uint8_t*)0x7fff001fee0c = t162;
    *(uint8_t*)0x7fff001fee0b = t163;
    *(uint8_t*)0x7fff001fee0a = t164;
    *(uint8_t*)0x7fff001fee09 = t165;
    *(uint64_t*)0x7fff001fee08 = v4139;

    // 0x14003a1d7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t166;
    *(uint8_t*)0x7fff001fee06 = t167;
    *(uint8_t*)0x7fff001fee05 = t168;
    *(uint8_t*)0x7fff001fee04 = t169;
    *(uint8_t*)0x7fff001fee03 = t170;
    *(uint8_t*)0x7fff001fee02 = t171;
    *(uint8_t*)0x7fff001fee01 = t172;
    *(uint64_t*)0x7fff001fee00 = v4152;

    // 0x14003a1f0: mov qword ptr [rcx + rax], r12
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v3409;

    // 0x14003a262: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t173;
    *(uint8_t*)0x7fff001fee26 = t174;
    *(uint8_t*)0x7fff001fee25 = t175;
    *(uint8_t*)0x7fff001fee24 = t176;
    *(uint8_t*)0x7fff001fee23 = t177;
    *(uint8_t*)0x7fff001fee22 = t178;
    *(uint8_t*)0x7fff001fee21 = t179;
    *(uint64_t*)0x7fff001fee20 = v4313;

    // 0x14003a266: mov qword ptr [rdi], rcx
    *(uint8_t*)0x7fff001fee47 = t180;
    *(uint8_t*)0x7fff001fee46 = t181;
    *(uint8_t*)0x7fff001fee45 = t182;
    *(uint8_t*)0x7fff001fee44 = t183;
    *(uint8_t*)0x7fff001fee43 = t184;
    *(uint8_t*)0x7fff001fee42 = t185;
    *(uint8_t*)0x7fff001fee41 = t186;
    *(uint64_t*)0x7fff001fee40 = v4305;

    // 0x14003a2dc: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t187;
    *(uint8_t*)0x7fff001fee4e = t188;
    *(uint8_t*)0x7fff001fee4d = t189;
    *(uint8_t*)0x7fff001fee4c = t190;
    *(uint8_t*)0x7fff001fee4b = t191;
    *(uint8_t*)0x7fff001fee4a = t192;
    *(uint8_t*)0x7fff001fee49 = t193;
    *(uint64_t*)0x7fff001fee48 = v4452;

    // 0x14003a2e6: mov qword ptr [rdi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x45;
    *(uint8_t*)0x7fff001fef36 = 0x8b;
    *(uint8_t*)0x7fff001fef35 = 0x65;
    *(uint8_t*)0x7fff001fef34 = 0xc3;
    *(uint8_t*)0x7fff001fef33 = 0x4;
    *(uint8_t*)0x7fff001fef32 = 0x6e;
    *(uint8_t*)0x7fff001fef31 = 0xdf;
    *(uint64_t*)0x7fff001fef30 = v4479;

    // 0x14003a2ed: mov qword ptr [rdi + 0x128], rbx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v4120;

    // 0x14003a31c: mov qword ptr [rdi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x10;
    *(uint64_t*)0x7fff001fefb0 = v4543;

    // 0x14003a348: mov qword ptr [rdi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t194;
    *(uint8_t*)0x7fff001fefde = t195;
    *(uint8_t*)0x7fff001fefdd = t196;
    *(uint8_t*)0x7fff001fefdc = t197;
    *(uint8_t*)0x7fff001fefdb = t198;
    *(uint8_t*)0x7fff001fefda = t199;
    *(uint8_t*)0x7fff001fefd9 = t200;
    *(uint64_t*)0x7fff001fefd8 = v4594;

    // 0x1403c10e7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x10;
    *(uint64_t*)0x7fff001fee38 = 0x1403c10ec;

    // 0x1403c10f4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x10;
    *(uint64_t*)0x7fff001feff8 = 0x1403c10f8;

    // 0x458b65c3046efb48: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = 0x9c;
```
