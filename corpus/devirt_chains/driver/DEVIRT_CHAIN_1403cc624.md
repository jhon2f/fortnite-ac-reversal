# Devirtualized pseudocode — chain driver_1403cc624

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cc624` |
| seed | `0xdfb68de2ad56eb15` |
| insns_emulated | `4000` |
| expected_insns | `669` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4b40642f327961` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 641 |
| raw mem_writes | 7473 |
| stmts after lifting | 8114 |
| constant-only writes before fold | 7644 |
| constant-only writes after fold  | 7644 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 7038 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0xeb4b40642f325fd7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb4b40642f327963
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3613 ^ v3611)
    t3 = (v3617 * v3611)
    t4 = (v3628 >> 0x3c)
    t5 = (v3637 >> 0x20)
    t6 = (v3639 >> (zext<64>(extract<7:0>(v3630)) & 0x3f))
    t7 = (v3646 ^ v3624)
    t8 = (v3662 ^ v3660)
    t9 = (v3664 * v3660)
   t10 = (v3675 >> 0x3c)
   t11 = (v3684 >> 0x20)
   t12 = (v3686 >> (zext<64>(extract<7:0>(v3677)) & 0x3f))
   t13 = (v3653 * v3611)
   t14 = (v3693 ^ v3671)
   t15 = (v3704 * v3660)
   t16 = (v3700 ^ v3711)
   t17 = concat(0x0, ((v3737 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3741)
   t19 = (v3764 ^ v3751)
   t20 = (v3766 * v3751)
   t21 = (v3777 >> 0x3c)
   t22 = (v3786 >> 0x20)
   t23 = (v3788 >> (zext<64>(extract<7:0>(v3779)) & 0x3f))
   t24 = (v3795 ^ v3773)
   t25 = (v3802 * v3751)
   t26 = (v3809 ^ v3711)
   t27 = concat(0x7fff001fee, ((v3839 == 1) ? 0x1 : 0x0))
   t28 = (v3849 ^ v3847)
   t29 = (v3851 * v3847)
   t30 = (v3862 >> 0x3c)
   t31 = (v3871 >> 0x20)
   t32 = (v3873 >> (zext<64>(extract<7:0>(v3864)) & 0x3f))
   t33 = (v3880 ^ v3858)
   t34 = (v3887 * v3847)
   t35 = (v3894 ^ v3711)
   t36 = concat(0x0, ((v3913 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, (((v3913 == 1) ? 0x1 : 0x0) & ((v3839 == 1) ? 0x1 : 0x0)))
   t38 = zext<?>(v5168)
   t39 = concat(extract<63:8>(v5169), (((v3737 == 1) ? 0x1 : 0x0) & ((v3839 == 1) ? 0x1 : 0x0)))
   t40 = concat(extract<63:8>(v5169), 0x0)
   t41 = (v5220 ^ v5218)
   t42 = (v5222 * v5218)
   t43 = (v5233 >> 0x3c)
   t44 = (v5242 >> 0x20)
   t45 = (v5244 >> (zext<64>(extract<7:0>(v5235)) & 0x3f))
   t46 = (v5251 ^ v5229)
   t47 = (v5258 * v5218)
   t48 = (v5265 ^ v3711)
   t49 = (v5292 - v5007)
   t50 = (v5342 + v5334)
   t51 = concat(extract<63:8>(v5401), 0x0)
   t52 = concat(extract<63:8>(v5401), 0x1)
   t53 = (v5708 - v5706)
   t54 = (v5725 + v5706)
   t55 = (v5851 + v5269)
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
  t140 = (v3715 - v3722)
  t141 = extract<31:0>(v3739)
  t142 = ((v3737 == 1) ? 0x1 : 0x0)
  t143 = extract<63:56>(v3615)
  t144 = extract<55:48>(v3615)
  t145 = extract<47:40>(v3615)
  t146 = extract<39:32>(v3615)
  t147 = extract<31:24>(v3615)
  t148 = extract<23:16>(v3615)
  t149 = extract<15:8>(v3615)
  t150 = extract<63:56>(v3711)
  t151 = extract<55:48>(v3711)
  t152 = extract<47:40>(v3711)
  t153 = extract<39:32>(v3711)
  t154 = extract<31:24>(v3711)
  t155 = extract<23:16>(v3711)
  t156 = extract<15:8>(v3711)
  t157 = (v3813 - v3831)
  t158 = ((v3839 == 1) ? 0x1 : 0x0)
  t159 = (v3898 - v3905)
  t160 = extract<63:56>(v4796)
  t161 = extract<55:48>(v4796)
  t162 = extract<47:40>(v4796)
  t163 = extract<39:32>(v4796)
  t164 = extract<31:24>(v4796)
  t165 = extract<23:16>(v4796)
  t166 = extract<15:8>(v4796)
  t167 = extract<63:56>(v4809)
  t168 = extract<55:48>(v4809)
  t169 = extract<47:40>(v4809)
  t170 = extract<39:32>(v4809)
  t171 = extract<31:24>(v4809)
  t172 = extract<23:16>(v4809)
  t173 = extract<15:8>(v4809)
  t174 = extract<63:56>(v5401)
  t175 = extract<55:48>(v5401)
  t176 = extract<47:40>(v5401)
  t177 = extract<39:32>(v5401)
  t178 = extract<31:24>(v5401)
  t179 = extract<23:16>(v5401)
  t180 = extract<15:8>(v5401)
  t181 = extract<63:56>(v5729)
  t182 = extract<55:48>(v5729)
  t183 = extract<47:40>(v5729)
  t184 = extract<39:32>(v5729)
  t185 = extract<31:24>(v5729)
  t186 = extract<23:16>(v5729)
  t187 = extract<15:8>(v5729)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141cf2b78: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14167ea89: mov rbp, rsp
    rbp = v2783;

    // 0x14167ea93: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x14167eac6: seta bl
    rbx = t1;

    // 0x14167eacc: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14167eb0a: mov r13, r12
    r13 = v2673;

    // 0x14167eb2c: add rsi, rax
    rsi = v2899;

    // 0x14167eb40: mov r8, rdi
    r8 = v2846;

    // 0x14167eb51: mov rax, rdi
    rax = v2974;

    // 0x14167eb57: mov rcx, rax
    rcx = v2985;

    // 0x14167eb6b: mov r10, r8
    r10 = v2972;

    // 0x14167eb78: mov rax, rsi
    rax = v2965;

    // 0x14167eb80: mov r8, rax
    r8 = v3032;

    // 0x14167eb83: add r8, rcx
    r8 = v2990;

    // 0x14167eb95: mov rdi, r8
    rdi = v3047;

    // 0x14167eb9b: add rdi, rdi
    rdi = v3074;

    // 0x14167eb9e: lea rax, [r8 + rcx]
    rax = v3070;

    // 0x14167eba2: mov rsi, rax
    rsi = v3089;

    // 0x14167eba5: sub rax, rdi
    rax = v3089;

    // 0x14167ebab: mov rbx, r8
    rbx = v3047;

    // 0x14167ebc8: mov rdx, r8
    rdx = v3047;

    // 0x14167ec03: mov rsi, r10
    rsi = v3026;

    // 0x14167ec06: xor rsi, rdx
    rsi = v3248;

    // 0x14167ec0d: mov rcx, rsi
    rcx = v3259;

    // 0x14167ec14: mov rax, rsi
    rax = v3259;

    // 0x14167ec28: mov r9, r10
    r9 = v3026;

    // 0x14167ec2b: xor r10, rdi
    r10 = v3288;

    // 0x14167ec32: mov rcx, r10
    rcx = v3299;

    // 0x14167ec39: mov r8, r10
    r8 = v3299;

    // 0x14167ec76: mov rdx, r9
    rdx = v3290;

    // 0x14167ec79: xor rdx, rax
    rdx = v3377;

    // 0x14167ec80: mov rcx, rdx
    rcx = v3399;

    // 0x14167ec87: mov rsi, rdx
    rsi = v3399;

    // 0x14167ecc0: mov rdx, r9
    rdx = v3290;

    // 0x14167ecc3: xor rdx, rax
    rdx = v3477;

    // 0x14167ecca: mov rcx, rdx
    rcx = v3488;

    // 0x14167ecd1: mov rsi, rdx
    rsi = v3488;

    // 0x14167ece2: mov r9, r11
    r9 = v2805;

    // 0x14167ed22: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v2051;

    // 0x14167ed33: mov rdi, rcx
    rdi = v3609;

    // 0x14167ed36: mov r8, rcx
    r8 = v3609;

    // 0x14167ed39: xor rdi, rsi
    rdi = t2;

    // 0x14167ed3c: imul rdi, rsi
    rdi = t3;

    // 0x14167ed40: mov rcx, rdi
    rcx = v3624;

    // 0x14167ed43: shr rcx, 0x3c
    rcx = t4;

    // 0x14167ed47: mov rdx, rdi
    rdx = v3624;

    // 0x14167ed4a: shr rdx, 0x20
    rdx = t5;

    // 0x14167ed4e: shr rdx, cl
    rdx = t6;

    // 0x14167ed51: xor rdx, rdi
    rdx = t7;

    // 0x14167ed5e: mov r11, r8
    r11 = v3615;

    // 0x14167ed61: xor r11, rdi
    r11 = t8;

    // 0x14167ed64: imul r11, rdi
    r11 = t9;

    // 0x14167ed68: mov rcx, r11
    rcx = v3671;

    // 0x14167ed6b: shr rcx, 0x3c
    rcx = t10;

    // 0x14167ed6f: mov r10, r11
    r10 = v3671;

    // 0x14167ed72: shr r10, 0x20
    r10 = t11;

    // 0x14167ed76: shr r10, cl
    r10 = t12;

    // 0x14167ed79: imul rdx, rsi
    rdx = t13;

    // 0x14167ed7d: xor r10, r11
    r10 = t14;

    // 0x14167ed80: imul r10, rdi
    r10 = t15;

    // 0x14167ed84: xor rdx, r10
    rdx = t16;

    // 0x14167ed96: sete sil
    rsi = t17;

    // 0x14167ed9a: mov r11d, esi
    r11 = t18;

    // 0x14167edb1: mov rsi, r8
    rsi = v3615;

    // 0x14167edb4: xor rsi, rdx
    rsi = t19;

    // 0x14167edb7: imul rsi, rdx
    rsi = t20;

    // 0x14167edbb: mov rcx, rsi
    rcx = v3773;

    // 0x14167edbe: shr rcx, 0x3c
    rcx = t21;

    // 0x14167edc2: mov rdi, rsi
    rdi = v3773;

    // 0x14167edc5: shr rdi, 0x20
    rdi = t22;

    // 0x14167edc9: shr rdi, cl
    rdi = t23;

    // 0x14167edcc: xor rdi, rsi
    rdi = t24;

    // 0x14167edcf: imul rdi, rdx
    rdi = t25;

    // 0x14167edd3: xor rdi, r10
    rdi = t26;

    // 0x14167ede7: sete r13b
    r13 = t27;

    // 0x14167edf9: mov rsi, r8
    rsi = v3615;

    // 0x14167edfc: xor rsi, rdx
    rsi = t28;

    // 0x14167edff: imul rsi, rdx
    rsi = t29;

    // 0x14167ee03: mov rcx, rsi
    rcx = v3858;

    // 0x14167ee06: shr rcx, 0x3c
    rcx = t30;

    // 0x14167ee0a: mov rdi, rsi
    rdi = v3858;

    // 0x14167ee0d: shr rdi, 0x20
    rdi = t31;

    // 0x14167ee11: shr rdi, cl
    rdi = t32;

    // 0x14167ee14: xor rdi, rsi
    rdi = t33;

    // 0x14167ee17: imul rdi, rdx
    rdi = t34;

    // 0x14167ee1b: xor rdi, r10
    rdi = t35;

    // 0x14167ee30: sete dl
    rdx = t36;

    // 0x14167ee3f: and dl, r13b
    rdx = t37;

    // 0x14167ee63: or rax, rdx
    rax = v4015;

    // 0x14167ee70: imul rcx, rax
    rcx = v4024;

    // 0x14167ee7e: mul rdx
    rax = v4030;

    // 0x14167ee81: or rdx, rcx
    rdx = v4026;

    // 0x14167ee91: mov r8, rax
    r8 = v4046;

    // 0x14167eeaf: mov r15, qword ptr [rbp - 0x50]
    r15 = v2673;

    // 0x14167eeb3: mov rcx, qword ptr [r15 + 0x198]
    rcx = v2729;

    // 0x14167eec4: mov rdx, rcx
    rdx = v4090;

    // 0x14167eec7: mov r9, rcx
    r9 = v4090;

    // 0x14167eed1: mov rcx, rdx
    rcx = v4105;

    // 0x14167eed8: mov rsi, rdx
    rsi = v4105;

    // 0x14167eef3: mov rdi, r9
    rdi = v4096;

    // 0x14167eef6: mov rbx, r9
    rbx = v4096;

    // 0x14167ef00: mov rcx, rdi
    rcx = v4158;

    // 0x14167ef07: mov rax, rdi
    rax = v4158;

    // 0x14167ef25: mov r11, rbx
    r11 = v4149;

    // 0x14167ef2f: mov rcx, r11
    rcx = v4216;

    // 0x14167ef36: mov rdi, r11
    rdi = v4216;

    // 0x14167ef61: mov r9, rbx
    r9 = v4149;

    // 0x14167ef72: mov rcx, r9
    rcx = v4295;

    // 0x14167ef79: mov r11, r9
    r11 = v4295;

    // 0x14167efcc: mov r9, rbx
    r9 = v4149;

    // 0x14167efd6: mov rcx, r9
    rcx = v4404;

    // 0x14167efdd: mov r11, r9
    r11 = v4404;

    // 0x14167f00d: mov r10, qword ptr [rbp - 0x48]
    r10 = v3290;

    // 0x14167f011: mov r11, r10
    r11 = v4472;

    // 0x14167f014: xor r11, r9
    r11 = v4470;

    // 0x14167f01b: mov rcx, r11
    rcx = v4483;

    // 0x14167f022: mov rdi, r11
    rdi = v4483;

    // 0x14167f043: mov rsi, r10
    rsi = v4472;

    // 0x14167f046: xor rsi, rdx
    rsi = v4534;

    // 0x14167f04d: mov rcx, rsi
    rcx = v4545;

    // 0x14167f054: mov r11, rsi
    r11 = v4545;

    // 0x14167f072: mov rsi, r10
    rsi = v4472;

    // 0x14167f075: xor rsi, rdx
    rsi = v4592;

    // 0x14167f07c: mov rcx, rsi
    rcx = v4603;

    // 0x14167f083: mov r9, rsi
    r9 = v4603;

    // 0x14167f09a: mov rdi, rcx
    rdi = v4634;

    // 0x14167f0bc: mov r12, qword ptr [rbp - 0x40]
    r12 = v2805;

    // 0x14167f0db: sub rdx, rax
    rdx = v4718;

    // 0x14167f0de: imul rdx, rcx
    rdx = v4720;

    // 0x14167f0e2: mov rcx, rdi
    rcx = v4641;

    // 0x14167f0f5: mov rdi, r10
    rdi = v4472;

    // 0x14167f0f8: xor rdi, rsi
    rdi = v4743;

    // 0x14167f0ff: mov rcx, rdi
    rcx = v4754;

    // 0x14167f106: mov r13, rdi
    r13 = v4754;

    // 0x14167f110: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x14167f117: mov rcx, qword ptr [r15 + 8]
    rcx = v2048;

    // 0x14167f11f: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x14167f12d: mov rcx, qword ptr [r15 + 0xc0]
    rcx = v2390;

    // 0x14167f153: mov r9, qword ptr [rbp - 0x18]
    r9 = v2944;

    // 0x14167f157: mov r14, qword ptr [rbp - 0x58]
    r14 = v3230;

    // 0x14167f192: mov rbx, r10
    rbx = v4472;

    // 0x14167f195: xor rbx, rdi
    rbx = v4919;

    // 0x14167f19c: mov rcx, rbx
    rcx = v4930;

    // 0x14167f1a3: mov r13, rbx
    r13 = v4930;

    // 0x14167f1b7: add rdx, rax
    rdx = v4728;

    // 0x14167f1ce: add rax, rdx
    rax = v4977;

    // 0x14167f1d1: mov rdi, r12
    rdi = v4692;

    // 0x14167f1f3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3459;

    // 0x14167f209: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3566;

    // 0x14167f21c: xor r10, rbx
    r10 = v5084;

    // 0x14167f223: mov rcx, r10
    rcx = v5093;

    // 0x14167f22a: mov r8, r10
    r8 = v5093;

    // 0x14167f242: mov rcx, r8
    rcx = v5133;

    // 0x14167f248: sub rcx, rdx
    rcx = v5142;

    // 0x14167f258: mov ecx, dword ptr [rbp - 0x24]
    rcx = t38;

    // 0x14167f25b: and cl, byte ptr [rbp - 3]
    rcx = t39;

    // 0x14167f266: and cl, dil
    rcx = t40;

    // 0x14167f26c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3917;

    // 0x14167f280: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3615;

    // 0x14167f287: xor r11, r9
    r11 = t41;

    // 0x14167f28a: imul r11, r9
    r11 = t42;

    // 0x14167f28e: mov rcx, r11
    rcx = v5229;

    // 0x14167f291: shr rcx, 0x3c
    rcx = t43;

    // 0x14167f295: mov r12, r11
    r12 = v5229;

    // 0x14167f298: shr r12, 0x20
    r12 = t44;

    // 0x14167f29c: shr r12, cl
    r12 = t45;

    // 0x14167f29f: xor r12, r11
    r12 = t46;

    // 0x14167f2a2: imul r12, r9
    r12 = t47;

    // 0x14167f2a6: xor r12, qword ptr [rbp - 0x80]
    r12 = t48;

    // 0x14167f2ae: mov r9, rsi
    r9 = v5077;

    // 0x14167f2b5: add rsi, rax
    rsi = v5007;

    // 0x14167f2b8: mov rcx, r12
    rcx = v5269;

    // 0x14167f2bb: sub rcx, rax
    rcx = t49;

    // 0x14167f2be: sub rcx, rdx
    rcx = v5294;

    // 0x14167f2c1: sub rcx, r13
    rcx = v5302;

    // 0x14167f2d9: sub rcx, rax
    rcx = v5310;

    // 0x14167f2e6: add rdx, rcx
    rdx = t50;

    // 0x14167f2e9: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4783;

    // 0x14167f2f0: add rsi, rax
    rsi = v5354;

    // 0x14167f304: add r13, rdx
    r13 = v5372;

    // 0x14167f30b: mov rax, qword ptr [rbp - 0x10]
    rax = v4796;

    // 0x14167f30f: sub rax, qword ptr [rbp - 0x60]
    rax = v5399;

    // 0x14167f317: mov al, byte ptr [rbp - 2]
    rax = t51;

    // 0x14167f321: setne al
    rax = t52;

    // 0x14167f324: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4705;

    // 0x14167f328: or rcx, r15
    rcx = v5440;

    // 0x14167f32b: mov rdx, r9
    rdx = v5280;

    // 0x14167f32e: mov r9, qword ptr [rbp - 0x18]
    r9 = v5038;

    // 0x14167f332: or r9, rdx
    r9 = v5449;

    // 0x14167f335: mov r14, qword ptr [rbp - 0x48]
    r14 = v3290;

    // 0x14167f339: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3230;

    // 0x14167f33d: sub rdi, r14
    rdi = v5462;

    // 0x14167f340: imul rdi, rcx
    rdi = v5464;

    // 0x14167f359: mov r11, r9
    r11 = v5453;

    // 0x14167f35c: add rsi, rdi
    rsi = v5472;

    // 0x14167f37e: add r9, rbx
    r9 = v5352;

    // 0x14167f3a2: imul rdx, rcx
    rdx = v5555;

    // 0x14167f3b3: mov r8, r11
    r8 = v5494;

    // 0x14167f3ba: sub rdx, rbx
    rdx = v5563;

    // 0x14167f3ca: mov r11, qword ptr [rbp - 0x20]
    r11 = v5200;

    // 0x14167f3ce: or r10, r11
    r10 = v5601;

    // 0x14167f3d1: add r14, rsi
    r14 = v5496;

    // 0x14167f3e3: or r10, r8
    r10 = v5577;

    // 0x14167f3e6: or al, byte ptr [rbp - 2]
    rax = t52;

    // 0x14167f3e9: and al, byte ptr [rbp - 1]
    rax = t51;

    // 0x14167f3ef: or rax, r10
    rax = v5638;

    // 0x14167f3f7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3047;

    // 0x14167f3fb: add rax, rdx
    rax = v5672;

    // 0x14167f3fe: mov r8, qword ptr [rbp - 0x50]
    r8 = v2673;

    // 0x14167f409: mov rax, qword ptr [rbp - 0xc0]
    rax = v4149;

    // 0x14167f410: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4809;

    // 0x14167f417: sub rdx, rax
    rdx = t53;

    // 0x14167f41a: or r10, rcx
    r10 = v5442;

    // 0x14167f41d: imul r10, rdx
    r10 = v5710;

    // 0x14167f421: add r10, rax
    r10 = t54;

    // 0x14167f42b: add rsi, r14
    rsi = v5610;

    // 0x14167f435: mov rax, qword ptr [rbp - 0xc8]
    rax = v4046;

    // 0x14167f43c: mov r10, qword ptr [rbp - 0x90]
    r10 = v4835;

    // 0x14167f446: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4069;

    // 0x14167f451: add rdx, rsi
    rdx = v5778;

    // 0x14167f454: add rdx, qword ptr [rbp - 0xd8]
    rdx = v4362;

    // 0x14167f476: add rax, rdi
    rax = v5822;

    // 0x14167f480: mov rsi, r8
    rsi = v5682;

    // 0x14167f48d: add rax, r12
    rax = t55;

    // 0x14167f494: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4822;

    // 0x14167f49b: mov r8, qword ptr [rbp - 0x38]
    r8 = v4783;

    // 0x14167f4af: add rdx, rax
    rdx = v5879;

    // 0x14167f4c3: imul rax, rcx
    rax = v5906;

    // 0x14167f4ca: add rax, rbx
    rax = v5912;

    // 0x14167f4cd: add rax, r15
    rax = v5920;

    // 0x14167f4e0: mov r12, rsi
    r12 = v5849;

    // 0x14167f4ea: pop rbp
    rbp = v2057;

    // 0x1403dbe8f: mov rsp, r12
    rsp = v5954;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5674;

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
    rsi = v5729;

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
    rax = v5748;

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

    // 0x1403dbe9f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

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
    *(uint8_t*)0x7fff001feecf = t77;
    *(uint8_t*)0x7fff001feece = t78;
    *(uint8_t*)0x7fff001feecd = t79;
    *(uint8_t*)0x7fff001feecc = t80;
    *(uint8_t*)0x7fff001feecb = t81;
    *(uint8_t*)0x7fff001feeca = t82;
    *(uint8_t*)0x7fff001feec9 = t83;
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

    // 0x1403cc63b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141cf2b89: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141cf2b97: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141cf2bac: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14167ea88: push rbp
    *(uint8_t*)0x7fff001fee37 = t112;
    *(uint8_t*)0x7fff001fee36 = t113;
    *(uint8_t*)0x7fff001fee35 = t114;
    *(uint8_t*)0x7fff001fee34 = t115;
    *(uint8_t*)0x7fff001fee33 = t116;
    *(uint8_t*)0x7fff001fee32 = t117;
    *(uint8_t*)0x7fff001fee31 = t118;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14167eab2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd23195ee604f5d35;

    // 0x14167eac3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd23195ee604f5d36;

    // 0x14167eac9: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x14167eae0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2dbf1d348fc4046e;

    // 0x14167eae7: mov dword ptr [rbp - 0x2c], esi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint32_t*)0x7fff001fee04 = 0x1;

    // 0x14167eaf4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2dbf1d348fc4046d;

    // 0x14167eafa: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14167eb0d: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x14167eb2f: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2944;

    // 0x14167ebae: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3047;

    // 0x14167ebd7: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167ebe0: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14167ebf5: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0xeb;
    *(uint8_t*)0x7fff001fedde = 0x4b;
    *(uint8_t*)0x7fff001feddd = 0x40;
    *(uint8_t*)0x7fff001feddc = 0x64;
    *(uint8_t*)0x7fff001feddb = 0x2f;
    *(uint8_t*)0x7fff001fedda = 0x32;
    *(uint8_t*)0x7fff001fedd9 = 0x5f;
    *(uint64_t*)0x7fff001fedd8 = v3230;

    // 0x14167ec61: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x91;
    *(uint8_t*)0x7fff001fed96 = 0xdb;
    *(uint8_t*)0x7fff001fed95 = 0x35;
    *(uint8_t*)0x7fff001fed94 = 0xb6;
    *(uint8_t*)0x7fff001fed93 = 0xed;
    *(uint8_t*)0x7fff001fed92 = 0x98;
    *(uint8_t*)0x7fff001fed91 = 0xe4;
    *(uint64_t*)0x7fff001fed90 = v3359;

    // 0x14167ec72: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3290;

    // 0x14167ec9b: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x80;
    *(uint8_t*)0x7fff001fed66 = 0xb2;
    *(uint8_t*)0x7fff001fed65 = 0x88;
    *(uint8_t*)0x7fff001fed64 = 0xfa;
    *(uint8_t*)0x7fff001fed63 = 0x47;
    *(uint8_t*)0x7fff001fed62 = 0x81;
    *(uint8_t*)0x7fff001fed61 = 0x4c;
    *(uint64_t*)0x7fff001fed60 = v3346;

    // 0x14167ecaf: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x56;
    *(uint8_t*)0x7fff001fed9e = 0xf3;
    *(uint8_t*)0x7fff001fed9d = 0x9f;
    *(uint8_t*)0x7fff001fed9c = 0x5a;
    *(uint8_t*)0x7fff001fed9b = 0x6f;
    *(uint8_t*)0x7fff001fed9a = 0x73;
    *(uint8_t*)0x7fff001fed99 = 0xb6;
    *(uint64_t*)0x7fff001fed98 = v3459;

    // 0x14167ed05: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3566;

    // 0x14167ed18: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbf75e3789d6f9a96;

    // 0x14167ed1b: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x80;
    *(uint8_t*)0x7fff001fedf6 = 0x2;
    *(uint8_t*)0x7fff001fedf5 = 0x14;
    *(uint8_t*)0x7fff001fedf4 = 0x40;
    *(uint8_t*)0x7fff001fedf3 = 0xb4;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x71;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x14167ed93: cmp rdx, rcx
    *(bytes<0>*)<sym> = t140;

    // 0x14167ed9a: mov r11d, esi
    *(bytes<0>*)<sym> = t141;

    // 0x14167ed9d: mov dword ptr [rbp - 0x24], esi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = t142;
    *(uint32_t*)0x7fff001fee0c = t141;

    // 0x14167edaa: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t143;
    *(uint8_t*)0x7fff001fed86 = t144;
    *(uint8_t*)0x7fff001fed85 = t145;
    *(uint8_t*)0x7fff001fed84 = t146;
    *(uint8_t*)0x7fff001fed83 = t147;
    *(uint8_t*)0x7fff001fed82 = t148;
    *(uint8_t*)0x7fff001fed81 = t149;
    *(uint64_t*)0x7fff001fed80 = v3615;

    // 0x14167edd6: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t150;
    *(uint8_t*)0x7fff001fedb6 = t151;
    *(uint8_t*)0x7fff001fedb5 = t152;
    *(uint8_t*)0x7fff001fedb4 = t153;
    *(uint8_t*)0x7fff001fedb3 = t154;
    *(uint8_t*)0x7fff001fedb2 = t155;
    *(uint8_t*)0x7fff001fedb1 = t156;
    *(uint64_t*)0x7fff001fedb0 = v3711;

    // 0x14167ede4: cmp rdi, rcx
    *(bytes<0>*)<sym> = t157;

    // 0x14167edeb: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = t158;
    *(uint8_t*)0x7fff001fee2d = t158;

    // 0x14167ee28: cmp rdi, rcx
    *(bytes<0>*)<sym> = t159;

    // 0x14167ee33: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3917;

    // 0x14167ee3a: mov dword ptr [rbp - 0x28], ebx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee08 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x14167ee94: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4046;

    // 0x14167eea8: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4069;

    // 0x14167ef64: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0xf3;
    *(uint8_t*)0x7fff001fed76 = 0x48;
    *(uint8_t*)0x7fff001fed75 = 0xe4;
    *(uint8_t*)0x7fff001fed74 = 0x58;
    *(uint8_t*)0x7fff001fed73 = 0x88;
    *(uint8_t*)0x7fff001fed72 = 0x35;
    *(uint8_t*)0x7fff001fed71 = 0xe2;
    *(uint64_t*)0x7fff001fed70 = v4149;

    // 0x14167efb2: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4362;

    // 0x14167effd: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb716e874451e77f6;

    // 0x14167f09d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x26;
    *(uint8_t*)0x7fff001fedc6 = 0x61;
    *(uint8_t*)0x7fff001fedc5 = 0x1b;
    *(uint8_t*)0x7fff001fedc4 = 0x79;
    *(uint8_t*)0x7fff001fedc3 = 0x1e;
    *(uint8_t*)0x7fff001fedc2 = 0x67;
    *(uint8_t*)0x7fff001fedc1 = 0xfe;
    *(uint64_t*)0x7fff001fedc0 = v4634;

    // 0x14167f0b8: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0xb9;
    *(uint8_t*)0x7fff001fedce = 0x31;
    *(uint8_t*)0x7fff001fedcd = 0xb3;
    *(uint8_t*)0x7fff001fedcc = 0x54;
    *(uint8_t*)0x7fff001fedcb = 0xfb;
    *(uint8_t*)0x7fff001fedca = 0x6d;
    *(uint8_t*)0x7fff001fedc9 = 0xb6;
    *(uint64_t*)0x7fff001fedc8 = v4674;

    // 0x14167f0cd: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4705;

    // 0x14167f113: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xf;
    *(uint8_t*)0x7fff001fedfe = 0xde;
    *(uint8_t*)0x7fff001fedfd = 0xe7;
    *(uint8_t*)0x7fff001fedfc = 0x4c;
    *(uint8_t*)0x7fff001fedfb = 0xda;
    *(uint8_t*)0x7fff001fedfa = 0xf2;
    *(uint8_t*)0x7fff001fedf9 = 0x2b;
    *(uint64_t*)0x7fff001fedf8 = v4783;

    // 0x14167f11b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t160;
    *(uint8_t*)0x7fff001fee26 = t161;
    *(uint8_t*)0x7fff001fee25 = t162;
    *(uint8_t*)0x7fff001fee24 = t163;
    *(uint8_t*)0x7fff001fee23 = t164;
    *(uint8_t*)0x7fff001fee22 = t165;
    *(uint8_t*)0x7fff001fee21 = t166;
    *(uint64_t*)0x7fff001fee20 = v4796;

    // 0x14167f126: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t167;
    *(uint8_t*)0x7fff001fedae = t168;
    *(uint8_t*)0x7fff001fedad = t169;
    *(uint8_t*)0x7fff001fedac = t170;
    *(uint8_t*)0x7fff001fedab = t171;
    *(uint8_t*)0x7fff001fedaa = t172;
    *(uint8_t*)0x7fff001feda9 = t173;
    *(uint64_t*)0x7fff001feda8 = v4809;

    // 0x14167f134: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v4822;

    // 0x14167f142: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4835;

    // 0x14167f15b: mov qword ptr [rcx + r9], r14
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0x40;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0x2f;
    *(uint8_t*)0x7fff001ff00a = 0x32;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v4852;

    // 0x14167f1eb: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5038;

    // 0x14167f258: mov ecx, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t141;

    // 0x14167f272: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5200;

    // 0x14167f313: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t174;
    *(uint8_t*)0x7fff001fee26 = t175;
    *(uint8_t*)0x7fff001fee25 = t176;
    *(uint8_t*)0x7fff001fee24 = t177;
    *(uint8_t*)0x7fff001fee23 = t178;
    *(uint8_t*)0x7fff001fee22 = t179;
    *(uint8_t*)0x7fff001fee21 = t180;
    *(uint64_t*)0x7fff001fee20 = v5401;

    // 0x14167f31a: or byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x3c;

    // 0x14167f402: mov qword ptr [r8], r13
    *(uint8_t*)0x7fff001fee47 = 0x8c;
    *(uint8_t*)0x7fff001fee46 = 0x61;
    *(uint8_t*)0x7fff001fee45 = 0xbf;
    *(uint8_t*)0x7fff001fee44 = 0x4;
    *(uint8_t*)0x7fff001fee43 = 0xa4;
    *(uint8_t*)0x7fff001fee42 = 0x9d;
    *(uint8_t*)0x7fff001fee41 = 0x68;
    *(uint64_t*)0x7fff001fee40 = v5384;

    // 0x14167f405: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5674;

    // 0x14167f424: mov qword ptr [r8 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t181;
    *(uint8_t*)0x7fff001feece = t182;
    *(uint8_t*)0x7fff001feecd = t183;
    *(uint8_t*)0x7fff001feecc = t184;
    *(uint8_t*)0x7fff001feecb = t185;
    *(uint8_t*)0x7fff001feeca = t186;
    *(uint8_t*)0x7fff001feec9 = t187;
    *(uint64_t*)0x7fff001feec8 = v5729;

    // 0x14167f42e: mov qword ptr [r8 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0xeb;
    *(uint8_t*)0x7fff001fef36 = 0x4b;
    *(uint8_t*)0x7fff001fef35 = 0x40;
    *(uint8_t*)0x7fff001fef34 = 0x64;
    *(uint8_t*)0x7fff001fef33 = 0x2f;
    *(uint8_t*)0x7fff001fef32 = 0x32;
    *(uint8_t*)0x7fff001fef31 = 0x5f;
    *(uint64_t*)0x7fff001fef30 = v5748;

    // 0x14167f45b: mov qword ptr [r8 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v5771;

    // 0x14167f462: mov qword ptr [r8 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v5790;

    // 0x14167f479: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x73;
    *(uint8_t*)0x7fff001fefde = 0xdb;
    *(uint8_t*)0x7fff001fefdd = 0x8d;
    *(uint8_t*)0x7fff001fefdc = 0x75;
    *(uint8_t*)0x7fff001fefdb = 0x60;
    *(uint8_t*)0x7fff001fefda = 0x36;
    *(uint8_t*)0x7fff001fefd9 = 0x35;
    *(uint64_t*)0x7fff001fefd8 = v5830;

    // 0x14167f4b2: mov qword ptr [rsi + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3b;
    *(uint8_t*)0x7fff001fefe1 = 0x23;
    *(uint64_t*)0x7fff001fefe0 = v5887;

    // 0x1403dbe92: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xbe;
    *(uint64_t*)0x7fff001fee38 = 0x1403dbe97;

    // 0x1403dbe9f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xbe;
    *(uint64_t*)0x7fff001feff8 = 0x1403dbea3;

    // 0xeb4b40642f327961: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = 0x4a;
```
