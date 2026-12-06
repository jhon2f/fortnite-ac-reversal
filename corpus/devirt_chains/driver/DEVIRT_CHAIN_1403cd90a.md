# Devirtualized pseudocode — chain driver_1403cd90a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cd90a` |
| seed | `0xec01b4f27537b970` |
| insns_emulated | `4000` |
| expected_insns | `668` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4749e42421f72de` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 646 |
| raw mem_writes | 7405 |
| stmts after lifting | 8051 |
| constant-only writes before fold | 7608 |
| constant-only writes after fold  | 7608 |
| byte-stores coalesced | 81 |
| stmts killed by DCE | 7025 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x4749e42421f5952
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4749e42421f72e0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2058), 0x0)
    t2 = (v3523 ^ v3521)
    t3 = (v3525 * v3521)
    t4 = (v3536 >> 0x3c)
    t5 = (v3545 >> 0x20)
    t6 = (v3547 >> (zext<64>(extract<7:0>(v3538)) & 0x3f))
    t7 = (v3554 ^ v3532)
    t8 = (v3579 * v3521)
    t9 = (v3592 ^ v3590)
   t10 = (v3594 * v3590)
   t11 = (v3605 >> 0x3c)
   t12 = (v3614 >> 0x20)
   t13 = (v3616 >> (zext<64>(extract<7:0>(v3607)) & 0x3f))
   t14 = (v3623 ^ v3601)
   t15 = (v3630 * v3590)
   t16 = (v3637 ^ v3586)
   t17 = (v3648 + v3641)
   t18 = (v3660 ^ v3658)
   t19 = (v3662 * v3658)
   t20 = (v3673 >> 0x3c)
   t21 = (v3682 >> 0x20)
   t22 = (v3684 >> (zext<64>(extract<7:0>(v3675)) & 0x3f))
   t23 = (v3691 ^ v3669)
   t24 = (v3698 * v3658)
   t25 = (v3705 ^ v3586)
   t26 = (v3718 ^ v3716)
   t27 = (v3720 * v3716)
   t28 = (v3731 >> 0x3c)
   t29 = (v3740 >> 0x20)
   t30 = (v3742 >> (zext<64>(extract<7:0>(v3733)) & 0x3f))
   t31 = (v3756 ^ v3709)
   t32 = (v3749 ^ v3727)
   t33 = (v3765 * v3716)
   t34 = (v3772 ^ v3586)
   t35 = (v3783 ^ v3776)
   t36 = (v3785 | v3758)
   t37 = concat(0x0, ((v3804 == 1) ? 0x1 : 0x0))
   t38 = (v3475 ^ v3808)
   t39 = (v3810 * v3808)
   t40 = (v3821 >> 0x3c)
   t41 = (v3830 >> 0x20)
   t42 = (v3832 >> (zext<64>(extract<7:0>(v3823)) & 0x3f))
   t43 = (v3839 ^ v3817)
   t44 = (v3846 * v3808)
   t45 = (v3853 ^ v3586)
   t46 = concat(0x0, ((v3879 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3938)
   t48 = (v3939 * v3650)
   t49 = (v4119 - v3946)
   t50 = (v4121 + 0x5543a)
   t51 = (v4309 + v3946)
   t52 = (v3946 + v4137)
   t53 = (v4302 - v4341)
   t54 = (v4399 + v4349)
   t55 = concat(extract<63:8>(v4401), 0x0)
   t56 = zext<?>(v4599)
   t57 = concat(extract<63:8>(v4600), 0x0)
   t58 = (v4617 - v4609)
   t59 = (v4819 - v4609)
   t60 = (v4853 + v4845)
   t61 = (v4944 - v4936)
   t62 = (v5373 - v4609)
   t63 = (v5407 + v5399)
   t64 = (v4137 + v4322)
   t65 = (v5449 + v5441)
   t66 = (v5587 - v5585)
   t67 = (v5673 + v5585)
   t68 = (v5802 + v4322)
   t69 = (v5976 + v5463)
   t70 = extract<63:56>(v2048)
   t71 = extract<55:48>(v2048)
   t72 = extract<47:40>(v2048)
   t73 = extract<39:32>(v2048)
   t74 = extract<31:24>(v2048)
   t75 = extract<23:16>(v2048)
   t76 = extract<15:8>(v2048)
   t77 = extract<63:56>(v2050)
   t78 = extract<55:48>(v2050)
   t79 = extract<47:40>(v2050)
   t80 = extract<39:32>(v2050)
   t81 = extract<31:24>(v2050)
   t82 = extract<23:16>(v2050)
   t83 = extract<15:8>(v2050)
   t84 = extract<63:56>(v2054)
   t85 = extract<55:48>(v2054)
   t86 = extract<47:40>(v2054)
   t87 = extract<39:32>(v2054)
   t88 = extract<31:24>(v2054)
   t89 = extract<23:16>(v2054)
   t90 = extract<15:8>(v2054)
   t91 = extract<63:56>(v2058)
   t92 = extract<55:48>(v2058)
   t93 = extract<47:40>(v2058)
   t94 = extract<39:32>(v2058)
   t95 = extract<31:24>(v2058)
   t96 = extract<23:16>(v2058)
   t97 = extract<15:8>(v2058)
   t98 = extract<63:56>(v2056)
   t99 = extract<55:48>(v2056)
  t100 = extract<47:40>(v2056)
  t101 = extract<39:32>(v2056)
  t102 = extract<31:24>(v2056)
  t103 = extract<23:16>(v2056)
  t104 = extract<15:8>(v2056)
  t105 = extract<63:56>(v2051)
  t106 = extract<55:48>(v2051)
  t107 = extract<47:40>(v2051)
  t108 = extract<39:32>(v2051)
  t109 = extract<31:24>(v2051)
  t110 = extract<23:16>(v2051)
  t111 = extract<15:8>(v2051)
  t112 = extract<63:56>(v2053)
  t113 = extract<55:48>(v2053)
  t114 = extract<47:40>(v2053)
  t115 = extract<39:32>(v2053)
  t116 = extract<31:24>(v2053)
  t117 = extract<23:16>(v2053)
  t118 = extract<15:8>(v2053)
  t119 = extract<63:56>(v2055)
  t120 = extract<55:48>(v2055)
  t121 = extract<47:40>(v2055)
  t122 = extract<39:32>(v2055)
  t123 = extract<31:24>(v2055)
  t124 = extract<23:16>(v2055)
  t125 = extract<15:8>(v2055)
  t126 = extract<63:56>(v2057)
  t127 = extract<55:48>(v2057)
  t128 = extract<47:40>(v2057)
  t129 = extract<39:32>(v2057)
  t130 = extract<31:24>(v2057)
  t131 = extract<23:16>(v2057)
  t132 = extract<15:8>(v2057)
  t133 = extract<63:56>(v2403)
  t134 = extract<55:48>(v2403)
  t135 = extract<47:40>(v2403)
  t136 = extract<39:32>(v2403)
  t137 = extract<31:24>(v2403)
  t138 = extract<23:16>(v2403)
  t139 = extract<15:8>(v2403)
  t140 = extract<63:56>(v2059)
  t141 = extract<55:48>(v2059)
  t142 = extract<47:40>(v2059)
  t143 = extract<39:32>(v2059)
  t144 = extract<31:24>(v2059)
  t145 = extract<23:16>(v2059)
  t146 = extract<15:8>(v2059)
  t147 = extract<63:56>(v2049)
  t148 = extract<55:48>(v2049)
  t149 = extract<47:40>(v2049)
  t150 = extract<39:32>(v2049)
  t151 = extract<31:24>(v2049)
  t152 = extract<23:16>(v2049)
  t153 = extract<15:8>(v2049)
  t154 = (v3857 - v3864)
  t155 = (extract<31:0>(v3896) & extract<31:0>(v3806))
  t156 = extract<63:56>(v4322)
  t157 = extract<55:48>(v4322)
  t158 = extract<47:40>(v4322)
  t159 = extract<39:32>(v4322)
  t160 = extract<31:24>(v4322)
  t161 = extract<23:16>(v4322)
  t162 = extract<15:8>(v4322)
  t163 = extract<31:0>(v4597)
  t164 = extract<63:56>(v5162)
  t165 = extract<55:48>(v5162)
  t166 = extract<47:40>(v5162)
  t167 = extract<39:32>(v5162)
  t168 = extract<31:24>(v5162)
  t169 = extract<23:16>(v5162)
  t170 = extract<15:8>(v5162)
  t171 = extract<63:56>(v5463)
  t172 = extract<55:48>(v5463)
  t173 = extract<47:40>(v5463)
  t174 = extract<39:32>(v5463)
  t175 = extract<31:24>(v5463)
  t176 = extract<23:16>(v5463)
  t177 = extract<15:8>(v5463)
  t178 = extract<63:56>(v5677)
  t179 = extract<55:48>(v5677)
  t180 = extract<47:40>(v5677)
  t181 = extract<39:32>(v5677)
  t182 = extract<31:24>(v5677)
  t183 = extract<23:16>(v5677)
  t184 = extract<15:8>(v5677)
  t185 = extract<63:56>(v5810)
  t186 = extract<55:48>(v5810)
  t187 = extract<47:40>(v5810)
  t188 = extract<39:32>(v5810)
  t189 = extract<31:24>(v5810)
  t190 = extract<23:16>(v5810)
  t191 = extract<15:8>(v5810)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142ae6ad6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14169714b: mov rbp, rsp
    rbp = v2783;

    // 0x141697155: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14169715d: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141697165: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x141697198: seta sil
    rsi = t1;

    // 0x1416971e2: mov rsi, rdx
    rsi = v2916;

    // 0x1416971fc: add r9, rdi
    r9 = v2948;

    // 0x141697227: add rdi, rsi
    rdi = v3006;

    // 0x14169723e: mov rsi, r8
    rsi = v2807;

    // 0x14169724f: mov rax, rsi
    rax = v3044;

    // 0x141697255: mov rdi, rax
    rdi = v3055;

    // 0x141697260: mov rax, r8
    rax = v2807;

    // 0x141697278: mov rax, rcx
    rax = v3035;

    // 0x141697281: add rax, rdi
    rax = v3060;

    // 0x1416972b1: mov r9, rax
    r9 = v3119;

    // 0x1416972b8: mov rdi, rax
    rdi = v3119;

    // 0x1416972ff: mov r14, rax
    r14 = v3119;

    // 0x141697312: mov r13, r12
    r13 = v2673;

    // 0x141697354: mov rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x14169735b: mov r11, r13
    r11 = v3357;

    // 0x14169737a: mov r9, rsi
    r9 = v3512;

    // 0x141697387: mov r8, rax
    r8 = v3475;

    // 0x14169738a: xor r8, rdi
    r8 = t2;

    // 0x14169738d: imul r8, rdi
    r8 = t3;

    // 0x141697391: mov rcx, r8
    rcx = v3532;

    // 0x141697394: shr rcx, 0x3c
    rcx = t4;

    // 0x141697398: mov rsi, r8
    rsi = v3532;

    // 0x14169739b: shr rsi, 0x20
    rsi = t5;

    // 0x14169739f: shr rsi, cl
    rsi = t6;

    // 0x1416973a9: xor rsi, r8
    rsi = t7;

    // 0x1416973ac: imul rsi, rdi
    rsi = t8;

    // 0x1416973ba: mov rdi, rax
    rdi = v3475;

    // 0x1416973bd: xor rdi, rdx
    rdi = t9;

    // 0x1416973c0: imul rdi, rdx
    rdi = t10;

    // 0x1416973c4: mov rcx, rdi
    rcx = v3601;

    // 0x1416973c7: shr rcx, 0x3c
    rcx = t11;

    // 0x1416973cb: mov r8, rdi
    r8 = v3601;

    // 0x1416973ce: shr r8, 0x20
    r8 = t12;

    // 0x1416973d2: shr r8, cl
    r8 = t13;

    // 0x1416973d5: xor r8, rdi
    r8 = t14;

    // 0x1416973d8: imul r8, rdx
    r8 = t15;

    // 0x1416973dc: xor r8, rsi
    r8 = t16;

    // 0x1416973e9: add rdx, r8
    rdx = t17;

    // 0x1416973f6: mov r9, rax
    r9 = v3475;

    // 0x1416973f9: xor r9, r8
    r9 = t18;

    // 0x1416973fc: imul r9, r8
    r9 = t19;

    // 0x141697400: mov rcx, r9
    rcx = v3669;

    // 0x141697403: shr rcx, 0x3c
    rcx = t20;

    // 0x141697407: mov rdi, r9
    rdi = v3669;

    // 0x14169740a: shr rdi, 0x20
    rdi = t21;

    // 0x14169740e: shr rdi, cl
    rdi = t22;

    // 0x141697411: xor rdi, r9
    rdi = t23;

    // 0x141697414: imul rdi, r8
    rdi = t24;

    // 0x141697418: xor rdi, rsi
    rdi = t25;

    // 0x141697425: mov r9, rax
    r9 = v3475;

    // 0x141697428: xor r9, r8
    r9 = t26;

    // 0x14169742b: imul r9, r8
    r9 = t27;

    // 0x14169742f: mov rcx, r9
    rcx = v3727;

    // 0x141697432: shr rcx, 0x3c
    rcx = t28;

    // 0x141697436: mov r10, r9
    r10 = v3727;

    // 0x141697439: shr r10, 0x20
    r10 = t29;

    // 0x14169743d: shr r10, cl
    r10 = t30;

    // 0x14169744a: xor rcx, rdi
    rcx = t31;

    // 0x14169744d: xor r10, r9
    r10 = t32;

    // 0x141697450: imul r10, r8
    r10 = t33;

    // 0x141697454: xor r10, rsi
    r10 = t34;

    // 0x141697461: xor r8, r10
    r8 = t35;

    // 0x141697466: or r8, rcx
    r8 = t36;

    // 0x141697469: sete dil
    rdi = t37;

    // 0x141697477: xor rax, r8
    rax = t38;

    // 0x14169747a: imul rax, r8
    rax = t39;

    // 0x14169747e: mov rcx, rax
    rcx = v3817;

    // 0x141697481: shr rcx, 0x3c
    rcx = t40;

    // 0x141697485: mov r9, rax
    r9 = v3817;

    // 0x141697488: shr r9, 0x20
    r9 = t41;

    // 0x14169748c: shr r9, cl
    r9 = t42;

    // 0x14169748f: xor r9, rax
    r9 = t43;

    // 0x141697492: imul r9, r8
    r9 = t44;

    // 0x141697496: xor r9, rsi
    r9 = t45;

    // 0x1416974a9: mov r14, r11
    r14 = v3477;

    // 0x1416974b4: sete r13b
    r13 = t46;

    // 0x1416974c2: mov r8, r12
    r8 = v3894;

    // 0x1416974cc: mov rcx, r8
    rcx = v3909;

    // 0x1416974d3: mov rsi, r8
    rsi = v3909;

    // 0x1416974dd: and r13d, edi
    r13 = t47;

    // 0x1416974e0: imul r13, rdx
    r13 = t48;

    // 0x1416974f5: mov rdi, r12
    rdi = v3894;

    // 0x1416974ff: mov rcx, rdi
    rcx = v3972;

    // 0x141697506: mov rax, rdi
    rax = v3972;

    // 0x141697524: mov rdi, r12
    rdi = v3894;

    // 0x14169752e: mov rcx, rdi
    rcx = v4030;

    // 0x141697535: mov r8, rdi
    r8 = v4030;

    // 0x14169753c: shr r8, cl
    r8 = v4045;

    // 0x141697563: mov r15, qword ptr [rbp - 0x40]
    r15 = v2809;

    // 0x141697581: sub r8, r13
    r8 = t49;

    // 0x141697584: add r8, 0x5543a
    r8 = t50;

    // 0x14169758b: imul r8, rsi
    r8 = v4129;

    // 0x14169759f: mov rdi, r12
    rdi = v3894;

    // 0x1416975a9: mov rcx, rdi
    rcx = v4161;

    // 0x1416975b0: mov r9, rdi
    r9 = v4161;

    // 0x1416975e0: mov r11, rdx
    r11 = v4231;

    // 0x1416975f1: mov rdi, r12
    rdi = v3894;

    // 0x1416975fb: mov rcx, rdi
    rcx = v4262;

    // 0x141697602: mov rdx, rdi
    rdx = v4262;

    // 0x141697616: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x141697620: add rax, r13
    rax = t51;

    // 0x141697627: add r13, r8
    r13 = t52;

    // 0x14169762a: sub rdx, r13
    rdx = t53;

    // 0x141697637: mov r9, qword ptr [rbp - 0x48]
    r9 = v2807;

    // 0x14169763b: mov rdi, r9
    rdi = v4359;

    // 0x14169763e: xor rdi, rsi
    rdi = v4357;

    // 0x141697645: mov rcx, rdi
    rcx = v4370;

    // 0x14169764c: mov rax, rdi
    rax = v4370;

    // 0x141697660: add rbx, rdx
    rbx = t54;

    // 0x141697674: mov rsi, r9
    rsi = v4359;

    // 0x141697677: xor rsi, rdx
    rsi = v4420;

    // 0x14169767e: mov rcx, rsi
    rcx = v4431;

    // 0x141697685: mov rdi, rsi
    rdi = v4431;

    // 0x1416976a6: mov r14, rcx
    r14 = v4480;

    // 0x1416976ba: mov rsi, r9
    rsi = v4359;

    // 0x1416976bd: xor rsi, rdx
    rsi = v4500;

    // 0x1416976c4: mov rcx, rsi
    rcx = v4511;

    // 0x1416976cb: mov rdi, rsi
    rdi = v4511;

    // 0x1416976ec: mov rdx, rcx
    rdx = v4560;

    // 0x1416976f6: mov rsi, rbx
    rsi = v4401;

    // 0x141697704: mov bl, byte ptr [rbp - 0x10]
    rbx = t55;

    // 0x141697707: mov ecx, ebx
    rcx = t56;

    // 0x141697709: and cl, r15b
    rcx = t57;

    // 0x14169770c: add r13, rsi
    r13 = v4341;

    // 0x141697719: sub r10, r13
    r10 = t58;

    // 0x141697727: mov rcx, r14
    rcx = v4487;

    // 0x14169773a: mov r14, r9
    r14 = v4359;

    // 0x14169773d: mov rdi, r9
    rdi = v4359;

    // 0x141697740: xor rdi, rsi
    rdi = v4655;

    // 0x141697747: mov rcx, rdi
    rcx = v4668;

    // 0x14169774e: mov r9, rdi
    r9 = v4668;

    // 0x141697783: mov r11, rsi
    r11 = v4748;

    // 0x141697797: mov rsi, r14
    rsi = v4657;

    // 0x14169779a: xor rsi, rdx
    rsi = v4768;

    // 0x1416977a1: mov rcx, rsi
    rcx = v4779;

    // 0x1416977a8: mov rdi, rsi
    rdi = v4779;

    // 0x1416977bc: sub rdi, r13
    rdi = t59;

    // 0x1416977c3: sub rdi, r10
    rdi = v4826;

    // 0x1416977d0: add r9, rdi
    r9 = t60;

    // 0x1416977f6: mov r11, r12
    r11 = v3894;

    // 0x141697800: mov rcx, r11
    rcx = v4894;

    // 0x141697807: mov rax, r11
    rax = v4894;

    // 0x141697819: add rcx, r13
    rcx = v4609;

    // 0x141697826: sub rdi, rcx
    rdi = t61;

    // 0x14169783a: mov rbx, r12
    rbx = v3894;

    // 0x141697844: mov rcx, rbx
    rcx = v4976;

    // 0x14169784b: mov rdx, rbx
    rdx = v4976;

    // 0x141697869: mov r10, r12
    r10 = v3894;

    // 0x141697873: mov rcx, r10
    rcx = v5034;

    // 0x14169787a: mov rbx, r10
    rbx = v5034;

    // 0x1416978c6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3477;

    // 0x1416978ca: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x1416978ce: mov rsi, qword ptr [rcx + 0xc0]
    rsi = v2390;

    // 0x1416978d9: mov rsi, qword ptr [rcx + 0x100]
    rsi = v2055;

    // 0x1416978e4: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x1416978f9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2956;

    // 0x141697913: mov r15, r12
    r15 = v3894;

    // 0x14169791d: mov rcx, r15
    rcx = v5218;

    // 0x141697924: mov r14, r15
    r14 = v5218;

    // 0x141697938: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3014;

    // 0x14169793f: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3561;

    // 0x14169797f: mov rcx, r12
    rcx = v5326;

    // 0x141697986: mov r11, r12
    r11 = v5326;

    // 0x14169799a: mov rax, r11
    rax = v5366;

    // 0x14169799d: sub rax, r13
    rax = t62;

    // 0x1416979a0: sub rax, qword ptr [rbp - 0x68]
    rax = v5375;

    // 0x1416979a4: sub rax, r9
    rax = v5383;

    // 0x1416979a7: sub rax, rdi
    rax = v5391;

    // 0x1416979b4: add r9, rax
    r9 = t63;

    // 0x1416979b7: add r8, qword ptr [rbp - 0x38]
    r8 = t64;

    // 0x1416979bb: add r8, qword ptr [rbp - 0x90]
    r8 = v5417;

    // 0x1416979c2: add r8, qword ptr [rbp - 0x78]
    r8 = v5425;

    // 0x1416979c6: add r8, rdi
    r8 = v5433;

    // 0x1416979d3: add r14, r8
    r14 = t65;

    // 0x1416979da: add r14, r9
    r14 = v5451;

    // 0x1416979e8: or r8, qword ptr [rbp - 0xc0]
    r8 = v2892;

    // 0x1416979ef: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5192;

    // 0x1416979f3: sub rdx, rcx
    rdx = v5147;

    // 0x1416979f6: mov rdi, rsi
    rdi = v5310;

    // 0x1416979f9: mov r15, qword ptr [rbp - 0x58]
    r15 = v5121;

    // 0x1416979fd: or rdi, r15
    rdi = v5501;

    // 0x141697a00: or r8, qword ptr [rbp - 0x28]
    r8 = v4627;

    // 0x141697a04: or r8, qword ptr [rbp - 0x30]
    r8 = v4231;

    // 0x141697a08: or r8, rdi
    r8 = v5503;

    // 0x141697a0b: mov r13, qword ptr [rbp - 0x88]
    r13 = v4748;

    // 0x141697a12: or r8, r13
    r8 = v5531;

    // 0x141697a19: add rdx, rcx
    rdx = v5489;

    // 0x141697a1c: mov r9, qword ptr [rbp - 0x48]
    r9 = v2807;

    // 0x141697a20: mov r10, qword ptr [rbp - 0x50]
    r10 = v3561;

    // 0x141697a2b: add r9, r10
    r9 = v5554;

    // 0x141697a2e: mov r8, qword ptr [rbp - 0x10]
    r8 = v4724;

    // 0x141697a39: mov r10, qword ptr [rbp - 0x60]
    r10 = v5175;

    // 0x141697a3d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5162;

    // 0x141697a41: sub rcx, r10
    rcx = t66;

    // 0x141697a50: mov r12, qword ptr [rbp - 0x20]
    r12 = v3477;

    // 0x141697a6f: or rax, rdi
    rax = v5664;

    // 0x141697a72: imul rax, rcx
    rax = v5589;

    // 0x141697a76: add rax, r10
    rax = t67;

    // 0x141697a8f: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4309;

    // 0x141697aad: sub rdi, rdx
    rdi = v5725;

    // 0x141697ab0: mov r8, rdi
    r8 = v5737;

    // 0x141697ac0: add rdx, rax
    rdx = v5698;

    // 0x141697ad4: add rax, rdi
    rax = v5767;

    // 0x141697ae9: mov r11, qword ptr [rbp - 0x80]
    r11 = v5149;

    // 0x141697af0: add rax, qword ptr [rbp - 0x38]
    rax = t68;

    // 0x141697b06: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4106;

    // 0x141697b0d: imul rax, r9
    rax = v5829;

    // 0x141697b1b: imul r9, rdx
    r9 = v5837;

    // 0x141697b31: mov r8, r13
    r8 = v5531;

    // 0x141697b34: or r8, qword ptr [rbp - 0x28]
    r8 = v4627;

    // 0x141697b38: sub r9, rdx
    r9 = v5839;

    // 0x141697b4c: sub r9, rdi
    r9 = v5866;

    // 0x141697b60: sub r9, r8
    r9 = v5888;

    // 0x141697b63: mov r10, r9
    r10 = v5910;

    // 0x141697b7a: add rax, rdx
    rax = v5934;

    // 0x141697b7d: add rax, rdi
    rax = v5942;

    // 0x141697b80: add rax, r8
    rax = v5950;

    // 0x141697b83: add rax, r9
    rax = v5958;

    // 0x141697b93: add rdx, r14
    rdx = t69;

    // 0x141697b9d: pop rbp
    rbp = v2057;

    // 0x1403e2957: mov rsp, r12
    rsp = v5613;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5544;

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
    rax = v5568;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5677;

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

    // 0x1403e2967: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t70;
    *(uint8_t*)0x7fff001fee4e = t71;
    *(uint8_t*)0x7fff001fee4d = t72;
    *(uint8_t*)0x7fff001fee4c = t73;
    *(uint8_t*)0x7fff001fee4b = t74;
    *(uint8_t*)0x7fff001fee4a = t75;
    *(uint8_t*)0x7fff001fee49 = t76;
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
    *(uint8_t*)0x7fff001fee77 = t77;
    *(uint8_t*)0x7fff001fee76 = t78;
    *(uint8_t*)0x7fff001fee75 = t79;
    *(uint8_t*)0x7fff001fee74 = t80;
    *(uint8_t*)0x7fff001fee73 = t81;
    *(uint8_t*)0x7fff001fee72 = t82;
    *(uint8_t*)0x7fff001fee71 = t83;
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
    *(uint8_t*)0x7fff001fee97 = t84;
    *(uint8_t*)0x7fff001fee96 = t85;
    *(uint8_t*)0x7fff001fee95 = t86;
    *(uint8_t*)0x7fff001fee94 = t87;
    *(uint8_t*)0x7fff001fee93 = t88;
    *(uint8_t*)0x7fff001fee92 = t89;
    *(uint8_t*)0x7fff001fee91 = t90;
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
    *(uint8_t*)0x7fff001feecf = t91;
    *(uint8_t*)0x7fff001feece = t92;
    *(uint8_t*)0x7fff001feecd = t93;
    *(uint8_t*)0x7fff001feecc = t94;
    *(uint8_t*)0x7fff001feecb = t95;
    *(uint8_t*)0x7fff001feeca = t96;
    *(uint8_t*)0x7fff001feec9 = t97;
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
    *(uint8_t*)0x7fff001fee27 = t98;
    *(uint8_t*)0x7fff001fee26 = t99;
    *(uint8_t*)0x7fff001fee25 = t100;
    *(uint8_t*)0x7fff001fee24 = t101;
    *(uint8_t*)0x7fff001fee23 = t102;
    *(uint8_t*)0x7fff001fee22 = t103;
    *(uint8_t*)0x7fff001fee21 = t104;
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
    *(uint8_t*)0x7fff001fef2f = t105;
    *(uint8_t*)0x7fff001fef2e = t106;
    *(uint8_t*)0x7fff001fef2d = t107;
    *(uint8_t*)0x7fff001fef2c = t108;
    *(uint8_t*)0x7fff001fef2b = t109;
    *(uint8_t*)0x7fff001fef2a = t110;
    *(uint8_t*)0x7fff001fef29 = t111;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t112;
    *(uint8_t*)0x7fff001fef3e = t113;
    *(uint8_t*)0x7fff001fef3d = t114;
    *(uint8_t*)0x7fff001fef3c = t115;
    *(uint8_t*)0x7fff001fef3b = t116;
    *(uint8_t*)0x7fff001fef3a = t117;
    *(uint8_t*)0x7fff001fef39 = t118;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t119;
    *(uint8_t*)0x7fff001fef46 = t120;
    *(uint8_t*)0x7fff001fef45 = t121;
    *(uint8_t*)0x7fff001fef44 = t122;
    *(uint8_t*)0x7fff001fef43 = t123;
    *(uint8_t*)0x7fff001fef42 = t124;
    *(uint8_t*)0x7fff001fef41 = t125;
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
    *(uint8_t*)0x7fff001fef67 = t126;
    *(uint8_t*)0x7fff001fef66 = t127;
    *(uint8_t*)0x7fff001fef65 = t128;
    *(uint8_t*)0x7fff001fef64 = t129;
    *(uint8_t*)0x7fff001fef63 = t130;
    *(uint8_t*)0x7fff001fef62 = t131;
    *(uint8_t*)0x7fff001fef61 = t132;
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
    *(uint8_t*)0x7fff001fef97 = t133;
    *(uint8_t*)0x7fff001fef96 = t134;
    *(uint8_t*)0x7fff001fef95 = t135;
    *(uint8_t*)0x7fff001fef94 = t136;
    *(uint8_t*)0x7fff001fef93 = t137;
    *(uint8_t*)0x7fff001fef92 = t138;
    *(uint8_t*)0x7fff001fef91 = t139;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t140;
    *(uint8_t*)0x7fff001fef9e = t141;
    *(uint8_t*)0x7fff001fef9d = t142;
    *(uint8_t*)0x7fff001fef9c = t143;
    *(uint8_t*)0x7fff001fef9b = t144;
    *(uint8_t*)0x7fff001fef9a = t145;
    *(uint8_t*)0x7fff001fef99 = t146;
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
    *(uint8_t*)0x7fff001fefb7 = t147;
    *(uint8_t*)0x7fff001fefb6 = t148;
    *(uint8_t*)0x7fff001fefb5 = t149;
    *(uint8_t*)0x7fff001fefb4 = t150;
    *(uint8_t*)0x7fff001fefb3 = t151;
    *(uint8_t*)0x7fff001fefb2 = t152;
    *(uint8_t*)0x7fff001fefb1 = t153;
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

    // 0x1403cd921: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142ae6ae7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142ae6af5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142ae6b0a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14169714a: push rbp
    *(uint8_t*)0x7fff001fee37 = t126;
    *(uint8_t*)0x7fff001fee36 = t127;
    *(uint8_t*)0x7fff001fee35 = t128;
    *(uint8_t*)0x7fff001fee34 = t129;
    *(uint8_t*)0x7fff001fee33 = t130;
    *(uint8_t*)0x7fff001fee32 = t131;
    *(uint8_t*)0x7fff001fee31 = t132;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141697184: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xef0b93f2c0d20413;

    // 0x141697187: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141697195: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xef0b93f2c0d20414;

    // 0x1416971ac: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3d79ad2f428d895c;

    // 0x1416971bc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3d79ad2f428d895b;

    // 0x1416971bf: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x9c;
    *(uint8_t*)0x7fff001fedf6 = 0x83;
    *(uint8_t*)0x7fff001fedf5 = 0xe0;
    *(uint8_t*)0x7fff001fedf4 = 0x7;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x8b;
    *(uint8_t*)0x7fff001fedf1 = 0x5c;
    *(uint64_t*)0x7fff001fedf0 = v2809;

    // 0x1416971cb: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2892;

    // 0x1416971ff: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2956;

    // 0x14169722a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x23;
    *(uint8_t*)0x7fff001fed7e = 0x57;
    *(uint8_t*)0x7fff001fed7d = 0x54;
    *(uint8_t*)0x7fff001fed7c = 0x89;
    *(uint8_t*)0x7fff001fed7b = 0x7d;
    *(uint8_t*)0x7fff001fed7a = 0x55;
    *(uint8_t*)0x7fff001fed79 = 0xdc;
    *(uint64_t*)0x7fff001fed78 = v3014;

    // 0x141697263: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x1416972c8: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416972d2: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141697318: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141697321: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141697339: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141697348: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416973a5: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x4;
    *(uint8_t*)0x7fff001fede6 = 0x74;
    *(uint8_t*)0x7fff001fede5 = 0x9e;
    *(uint8_t*)0x7fff001fede4 = 0x42;
    *(uint8_t*)0x7fff001fede3 = 0x42;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0x59;
    *(uint64_t*)0x7fff001fede0 = v3561;

    // 0x1416974a6: cmp r9, rax
    *(bytes<0>*)<sym> = t154;

    // 0x1416974ac: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v3477;

    // 0x1416974dd: and r13d, edi
    *(bytes<0>*)<sym> = t155;

    // 0x141697570: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4106;

    // 0x1416975d0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1bdc19e9710ef5cc;

    // 0x1416975e3: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4231;

    // 0x141697619: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xf4;
    *(uint8_t*)0x7fff001fed8e = 0x67;
    *(uint8_t*)0x7fff001fed8d = 0xaa;
    *(uint8_t*)0x7fff001fed8c = 0x11;
    *(uint8_t*)0x7fff001fed8b = 0x25;
    *(uint8_t*)0x7fff001fed8a = 0xf2;
    *(uint8_t*)0x7fff001fed89 = 0x61;
    *(uint64_t*)0x7fff001fed88 = v4309;

    // 0x141697623: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t156;
    *(uint8_t*)0x7fff001fedfe = t157;
    *(uint8_t*)0x7fff001fedfd = t158;
    *(uint8_t*)0x7fff001fedfc = t159;
    *(uint8_t*)0x7fff001fedfb = t160;
    *(uint8_t*)0x7fff001fedfa = t161;
    *(uint8_t*)0x7fff001fedf9 = t162;
    *(uint64_t*)0x7fff001fedf8 = v4322;

    // 0x1416976a9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xde;
    *(uint8_t*)0x7fff001fed96 = 0x36;
    *(uint8_t*)0x7fff001fed95 = 0x71;
    *(uint8_t*)0x7fff001fed94 = 0xd2;
    *(uint8_t*)0x7fff001fed93 = 0x58;
    *(uint8_t*)0x7fff001fed92 = 0xa2;
    *(uint8_t*)0x7fff001fed91 = 0x6;
    *(uint64_t*)0x7fff001fed90 = v4480;

    // 0x1416976ef: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xe8;
    *(uint8_t*)0x7fff001fed9e = 0xea;
    *(uint8_t*)0x7fff001fed9d = 0xe1;
    *(uint8_t*)0x7fff001fed9c = 0x31;
    *(uint8_t*)0x7fff001fed9b = 0xe6;
    *(uint8_t*)0x7fff001fed9a = 0x62;
    *(uint8_t*)0x7fff001fed99 = 0xb9;
    *(uint64_t*)0x7fff001fed98 = v4560;

    // 0x1416976fd: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4582;

    // 0x141697707: mov ecx, ebx
    *(bytes<0>*)<sym> = t163;

    // 0x14169771f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4627;

    // 0x141697771: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x62;
    *(uint8_t*)0x7fff001fee26 = 0x1a;
    *(uint8_t*)0x7fff001fee25 = 0x51;
    *(uint8_t*)0x7fff001fee24 = 0x5e;
    *(uint8_t*)0x7fff001fee23 = 0x68;
    *(uint8_t*)0x7fff001fee22 = 0x94;
    *(uint8_t*)0x7fff001fee21 = 0xbd;
    *(uint64_t*)0x7fff001fee20 = v4724;

    // 0x141697786: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4748;

    // 0x1416977bf: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4640;

    // 0x1416977e1: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd5ac23e7e3d111be;

    // 0x1416977e8: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141697815: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4923;

    // 0x1416978ae: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x96;

    // 0x1416978bb: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5121;

    // 0x1416978d5: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v5149;

    // 0x1416978e0: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t164;
    *(uint8_t*)0x7fff001fedc6 = t165;
    *(uint8_t*)0x7fff001fedc5 = t166;
    *(uint8_t*)0x7fff001fedc4 = t167;
    *(uint8_t*)0x7fff001fedc3 = t168;
    *(uint8_t*)0x7fff001fedc2 = t169;
    *(uint8_t*)0x7fff001fedc1 = t170;
    *(uint64_t*)0x7fff001fedc0 = v5162;

    // 0x1416978eb: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xc2;
    *(uint8_t*)0x7fff001fedd6 = 0xcd;
    *(uint8_t*)0x7fff001fedd5 = 0xbf;
    *(uint8_t*)0x7fff001fedd4 = 0x8b;
    *(uint8_t*)0x7fff001fedd3 = 0xdc;
    *(uint8_t*)0x7fff001fedd2 = 0x6f;
    *(uint8_t*)0x7fff001fedd1 = 0xb4;
    *(uint64_t*)0x7fff001fedd0 = v5175;

    // 0x141697901: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5192;

    // 0x141697943: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x4;
    *(uint8_t*)0x7fff001ff00e = 0x74;
    *(uint8_t*)0x7fff001ff00d = 0x9e;
    *(uint8_t*)0x7fff001ff00c = 0x42;
    *(uint8_t*)0x7fff001ff00b = 0x42;
    *(uint8_t*)0x7fff001ff00a = 0x1f;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v5251;

    // 0x141697961: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7e99170991d99c6b;

    // 0x141697a54: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t171;
    *(uint8_t*)0x7fff001fee46 = t172;
    *(uint8_t*)0x7fff001fee45 = t173;
    *(uint8_t*)0x7fff001fee44 = t174;
    *(uint8_t*)0x7fff001fee43 = t175;
    *(uint8_t*)0x7fff001fee42 = t176;
    *(uint8_t*)0x7fff001fee41 = t177;
    *(uint64_t*)0x7fff001fee40 = v5463;

    // 0x141697a58: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5544;

    // 0x141697a5d: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x4;
    *(uint8_t*)0x7fff001fef36 = 0x74;
    *(uint8_t*)0x7fff001fef35 = 0x9e;
    *(uint8_t*)0x7fff001fef34 = 0x42;
    *(uint8_t*)0x7fff001fef33 = 0x42;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0x59;
    *(uint64_t*)0x7fff001fef30 = v5568;

    // 0x141697a79: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t178;
    *(uint8_t*)0x7fff001fef46 = t179;
    *(uint8_t*)0x7fff001fef45 = t180;
    *(uint8_t*)0x7fff001fef44 = t181;
    *(uint8_t*)0x7fff001fef43 = t182;
    *(uint8_t*)0x7fff001fef42 = t183;
    *(uint8_t*)0x7fff001fef41 = t184;
    *(uint64_t*)0x7fff001fef40 = v5677;

    // 0x141697ad7: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x72;
    *(uint8_t*)0x7fff001fefde = 0x29;
    *(uint8_t*)0x7fff001fefdd = 0xea;
    *(uint8_t*)0x7fff001fefdc = 0x3e;
    *(uint8_t*)0x7fff001fefdb = 0x1;
    *(uint8_t*)0x7fff001fefda = 0x35;
    *(uint8_t*)0x7fff001fefd9 = 0xb0;
    *(uint64_t*)0x7fff001fefd8 = v5779;

    // 0x141697af4: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t185;
    *(uint8_t*)0x7fff001fefe6 = t186;
    *(uint8_t*)0x7fff001fefe5 = t187;
    *(uint8_t*)0x7fff001fefe4 = t188;
    *(uint8_t*)0x7fff001fefe3 = t189;
    *(uint8_t*)0x7fff001fefe2 = t190;
    *(uint8_t*)0x7fff001fefe1 = t191;
    *(uint64_t*)0x7fff001fefe0 = v5810;

    // 0x1403e295a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x1403e295f;

    // 0x1403e2967: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x1403e296b;

    // 0x4749e42421f72de: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = 0xbe;
```
