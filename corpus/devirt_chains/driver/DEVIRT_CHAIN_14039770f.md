# Devirtualized pseudocode — chain driver_14039770f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039770f` |
| seed | `0x9184f82a5e1f81e8` |
| insns_emulated | `10000` |
| expected_insns | `1245` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb15fc12df076b834` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1155 |
| raw mem_writes | 18566 |
| stmts after lifting | 19721 |
| constant-only writes before fold | 19090 |
| constant-only writes after fold  | 19090 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 18324 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.46 |

## Final register state (meta.final_regs)

```
   rax = 0xb15fc12df076744a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb15fc12df076b836
```

## CSE common sub-expressions

```
    t1 = (v6368 * v6370)
    t2 = (v6467 - v6471)
    t3 = (v6481 + v6473)
    t4 = (v6497 - v6471)
    t5 = (v6517 + v6509)
    t6 = (v6604 - v6611)
    t7 = (v6621 + v6613)
    t8 = (v6653 * v6611)
    t9 = concat(0xcd4437, (0x13 - extract<7:0>(v7965)))
   t10 = concat(0x0, extract<7:0>(v7965))
   t11 = concat(0x838000, (0x42 - extract<7:0>(v7965)))
   t12 = concat(0xe628aa, (0xa5 - extract<7:0>(v7965)))
   t13 = concat(0xe126b, (0x24 - extract<7:0>(v7965)))
   t14 = zext<?>(v8150)
   t15 = concat(extract<63:16>(v8151), 0x0)
   t16 = zext<?>(v8157)
   t17 = concat(0xac86ed, (0xed - extract<7:0>(v7965)))
   t18 = (v8311 - v8313)
   t19 = (v8315 + v8302)
   t20 = (v8335 - v8349)
   t21 = (v8341 - v8349)
   t22 = zext<?>(v8452)
   t23 = concat(extract<63:8>(v8453), extract<7:0>(v7965))
   t24 = concat(0xe62800, extract<7:0>(v7965))
   t25 = extract<63:56>(v2048)
   t26 = extract<55:48>(v2048)
   t27 = extract<47:40>(v2048)
   t28 = extract<39:32>(v2048)
   t29 = extract<31:24>(v2048)
   t30 = extract<23:16>(v2048)
   t31 = extract<15:8>(v2048)
   t32 = extract<63:56>(v2050)
   t33 = extract<55:48>(v2050)
   t34 = extract<47:40>(v2050)
   t35 = extract<39:32>(v2050)
   t36 = extract<31:24>(v2050)
   t37 = extract<23:16>(v2050)
   t38 = extract<15:8>(v2050)
   t39 = extract<63:56>(v2054)
   t40 = extract<55:48>(v2054)
   t41 = extract<47:40>(v2054)
   t42 = extract<39:32>(v2054)
   t43 = extract<31:24>(v2054)
   t44 = extract<23:16>(v2054)
   t45 = extract<15:8>(v2054)
   t46 = extract<63:56>(v2058)
   t47 = extract<55:48>(v2058)
   t48 = extract<47:40>(v2058)
   t49 = extract<39:32>(v2058)
   t50 = extract<31:24>(v2058)
   t51 = extract<23:16>(v2058)
   t52 = extract<15:8>(v2058)
   t53 = extract<63:56>(v2056)
   t54 = extract<55:48>(v2056)
   t55 = extract<47:40>(v2056)
   t56 = extract<39:32>(v2056)
   t57 = extract<31:24>(v2056)
   t58 = extract<23:16>(v2056)
   t59 = extract<15:8>(v2056)
   t60 = extract<63:56>(v2051)
   t61 = extract<55:48>(v2051)
   t62 = extract<47:40>(v2051)
   t63 = extract<39:32>(v2051)
   t64 = extract<31:24>(v2051)
   t65 = extract<23:16>(v2051)
   t66 = extract<15:8>(v2051)
   t67 = extract<63:56>(v2053)
   t68 = extract<55:48>(v2053)
   t69 = extract<47:40>(v2053)
   t70 = extract<39:32>(v2053)
   t71 = extract<31:24>(v2053)
   t72 = extract<23:16>(v2053)
   t73 = extract<15:8>(v2053)
   t74 = extract<63:56>(v2055)
   t75 = extract<55:48>(v2055)
   t76 = extract<47:40>(v2055)
   t77 = extract<39:32>(v2055)
   t78 = extract<31:24>(v2055)
   t79 = extract<23:16>(v2055)
   t80 = extract<15:8>(v2055)
   t81 = extract<63:56>(v2057)
   t82 = extract<55:48>(v2057)
   t83 = extract<47:40>(v2057)
   t84 = extract<39:32>(v2057)
   t85 = extract<31:24>(v2057)
   t86 = extract<23:16>(v2057)
   t87 = extract<15:8>(v2057)
   t88 = extract<63:56>(v2403)
   t89 = extract<55:48>(v2403)
   t90 = extract<47:40>(v2403)
   t91 = extract<39:32>(v2403)
   t92 = extract<31:24>(v2403)
   t93 = extract<23:16>(v2403)
   t94 = extract<15:8>(v2403)
   t95 = extract<63:56>(v2059)
   t96 = extract<55:48>(v2059)
   t97 = extract<47:40>(v2059)
   t98 = extract<39:32>(v2059)
   t99 = extract<31:24>(v2059)
  t100 = extract<23:16>(v2059)
  t101 = extract<15:8>(v2059)
  t102 = extract<63:56>(v2049)
  t103 = extract<55:48>(v2049)
  t104 = extract<47:40>(v2049)
  t105 = extract<39:32>(v2049)
  t106 = extract<31:24>(v2049)
  t107 = extract<23:16>(v2049)
  t108 = extract<15:8>(v2049)
  t109 = extract<63:56>(v4259)
  t110 = extract<55:48>(v4259)
  t111 = extract<47:40>(v4259)
  t112 = extract<39:32>(v4259)
  t113 = extract<31:24>(v4259)
  t114 = extract<23:16>(v4259)
  t115 = extract<15:8>(v4259)
  t116 = extract<63:56>(v4272)
  t117 = extract<55:48>(v4272)
  t118 = extract<47:40>(v4272)
  t119 = extract<39:32>(v4272)
  t120 = extract<31:24>(v4272)
  t121 = extract<23:16>(v4272)
  t122 = extract<15:8>(v4272)
  t123 = extract<63:56>(v4285)
  t124 = extract<55:48>(v4285)
  t125 = extract<47:40>(v4285)
  t126 = extract<39:32>(v4285)
  t127 = extract<31:24>(v4285)
  t128 = extract<23:16>(v4285)
  t129 = extract<15:8>(v4285)
  t130 = extract<63:56>(v4298)
  t131 = extract<55:48>(v4298)
  t132 = extract<47:40>(v4298)
  t133 = extract<39:32>(v4298)
  t134 = extract<31:24>(v4298)
  t135 = extract<23:16>(v4298)
  t136 = extract<15:8>(v4298)
  t137 = extract<63:56>(v6581)
  t138 = extract<55:48>(v6581)
  t139 = extract<47:40>(v6581)
  t140 = extract<39:32>(v6581)
  t141 = extract<31:24>(v6581)
  t142 = extract<23:16>(v6581)
  t143 = extract<15:8>(v6581)
  t144 = extract<63:56>(v6679)
  t145 = extract<55:48>(v6679)
  t146 = extract<47:40>(v6679)
  t147 = extract<39:32>(v6679)
  t148 = extract<31:24>(v6679)
  t149 = extract<23:16>(v6679)
  t150 = extract<15:8>(v6679)
  t151 = extract<31:0>(v8142)
  t152 = extract<31:0>(v8153)
  t153 = extract<63:56>(v8263)
  t154 = extract<55:48>(v8263)
  t155 = extract<47:40>(v8263)
  t156 = extract<39:32>(v8263)
  t157 = extract<31:24>(v8263)
  t158 = extract<23:16>(v8263)
  t159 = extract<15:8>(v8263)
  t160 = extract<63:56>(v8276)
  t161 = extract<55:48>(v8276)
  t162 = extract<47:40>(v8276)
  t163 = extract<39:32>(v8276)
  t164 = extract<31:24>(v8276)
  t165 = extract<23:16>(v8276)
  t166 = extract<15:8>(v8276)
  t167 = extract<31:0>(v7981)
  t168 = extract<63:56>(v8442)
  t169 = extract<55:48>(v8442)
  t170 = extract<47:40>(v8442)
  t171 = extract<39:32>(v8442)
  t172 = extract<31:24>(v8442)
  t173 = extract<23:16>(v8442)
  t174 = extract<15:8>(v8442)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142916e70: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b8975b: mov rbp, rsp
    rbp = v2770;

    // 0x142b89765: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x142b8976d: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x142b89775: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x142b8978f: mov rdi, rcx
    rdi = v2815;

    // 0x142b897b0: mov rdx, rcx
    rdx = v2828;

    // 0x142b897c7: mov r10, rdi
    r10 = v2817;

    // 0x142b897d1: lea rdx, [rsi + rax]
    rdx = v2847;

    // 0x142b897ec: mov r9, rdi
    r9 = v2916;

    // 0x142b89800: mov rdi, rbx
    rdi = v2792;

    // 0x142b89809: sub rdi, rsi
    rdi = v2950;

    // 0x142b89851: sub rax, rsi
    rax = v3041;

    // 0x142b89865: add rsi, rdx
    rsi = v3011;

    // 0x142b89868: add rsi, rcx
    rsi = v3071;

    // 0x142b8987b: mov r15, r13
    r15 = v2794;

    // 0x142b8988f: mov r11, rdi
    r11 = v3134;

    // 0x142b8989d: add r11, r9
    r11 = v3147;

    // 0x142b898ae: mov r8, r12
    r8 = v3170;

    // 0x142b898b5: add r8, r11
    r8 = v3151;

    // 0x142b898fa: mov r14, r8
    r14 = v3183;

    // 0x142b89941: add r15, rax
    r15 = v3379;

    // 0x142b89948: add r12, r15
    r12 = v3387;

    // 0x142b8994f: mov r13, qword ptr [rbp - 0x18]
    r13 = v2794;

    // 0x142b89953: mov rax, r13
    rax = v3417;

    // 0x142b89961: add rax, rdi
    rax = v3410;

    // 0x142b89964: add rax, r12
    rax = v3402;

    // 0x142b8996c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3200;

    // 0x142b89970: mov r15, rdi
    r15 = v3462;

    // 0x142b89984: mov r11, rdi
    r11 = v3462;

    // 0x142b8998d: mov r9, r12
    r9 = v3500;

    // 0x142b89a0c: mov r9, qword ptr [rbp - 0x60]
    r9 = v2796;

    // 0x142b89a44: btr r14, 0x3f
    r14 = v3705;

    // 0x142b89a59: mov r11, r9
    r11 = v3721;

    // 0x142b89a70: mov rsi, r13
    rsi = v3417;

    // 0x142b89a73: xor rsi, rdx
    rsi = v3865;

    // 0x142b89a7a: mov rcx, rsi
    rcx = v3876;

    // 0x142b89a81: mov rdi, rsi
    rdi = v3876;

    // 0x142b89aa9: mov rdx, r13
    rdx = v3417;

    // 0x142b89aac: xor rdx, rax
    rdx = v3926;

    // 0x142b89ab3: mov rcx, rdx
    rcx = v3937;

    // 0x142b89aba: mov rsi, rdx
    rsi = v3937;

    // 0x142b89ae5: mov rsi, r13
    rsi = v3417;

    // 0x142b89ae8: xor rsi, rdx
    rsi = v3994;

    // 0x142b89aef: mov rcx, rsi
    rcx = v4005;

    // 0x142b89af6: mov rax, rsi
    rax = v4005;

    // 0x142b89b14: mov rsi, r13
    rsi = v3417;

    // 0x142b89b17: xor rsi, rdx
    rsi = v4052;

    // 0x142b89b1e: mov rcx, rsi
    rcx = v4063;

    // 0x142b89b25: mov r10, rsi
    r10 = v4063;

    // 0x142b89b53: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2817;

    // 0x142b89b5e: add r9, r14
    r9 = v3828;

    // 0x142b89b7c: mov rdx, r13
    rdx = v3417;

    // 0x142b89b7f: xor rdx, rax
    rdx = v4169;

    // 0x142b89b86: mov rcx, rdx
    rcx = v4180;

    // 0x142b89b8d: mov rsi, rdx
    rsi = v4180;

    // 0x142b89bb0: mov rax, qword ptr [rbp - 0xc0]
    rax = v2673;

    // 0x142b89bb7: mov rdx, qword ptr [rax]
    rdx = v2710;

    // 0x142b89bc1: mov rdx, qword ptr [rax + 8]
    rdx = v2048;

    // 0x142b89bc9: mov rdx, qword ptr [rax + 0x50]
    rdx = v2054;

    // 0x142b89bd4: mov rdx, qword ptr [rax + 0x88]
    rdx = v2058;

    // 0x142b89bdf: mov rdx, qword ptr [rax + 0x100]
    rdx = v2055;

    // 0x142b89bed: mov rax, qword ptr [rbp - 0x30]
    rax = v2886;

    // 0x142b89bf1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2987;

    // 0x142b89bfc: mov rdi, rcx
    rdi = v4317;

    // 0x142b89c09: mov rsi, r14
    rsi = v4315;

    // 0x142b89c0c: xor rsi, rax
    rsi = v4321;

    // 0x142b89c13: mov rcx, rsi
    rcx = v4332;

    // 0x142b89c1a: mov rdx, rsi
    rdx = v4332;

    // 0x142b89c3f: mov rsi, r14
    rsi = v4315;

    // 0x142b89c42: xor rsi, rax
    rsi = v4390;

    // 0x142b89c49: mov rcx, rsi
    rcx = v4401;

    // 0x142b89c50: mov r10, rsi
    r10 = v4401;

    // 0x142b89c68: mov rdi, rbx
    rdi = v4128;

    // 0x142b89c7e: sub rsi, r8
    rsi = v4467;

    // 0x142b89c9a: mov r9, rcx
    r9 = v4505;

    // 0x142b89cae: mov rdx, r14
    rdx = v4315;

    // 0x142b89cb1: xor rdx, rax
    rdx = v4520;

    // 0x142b89cb8: mov rcx, rdx
    rcx = v4531;

    // 0x142b89cbf: mov r11, rdx
    r11 = v4531;

    // 0x142b89cf8: mov rdx, r14
    rdx = v4315;

    // 0x142b89cfb: xor rdx, rax
    rdx = v4606;

    // 0x142b89d02: mov rcx, rdx
    rcx = v4617;

    // 0x142b89d09: mov rbx, rdx
    rbx = v4617;

    // 0x142b89d4e: mov rdx, r14
    rdx = v4315;

    // 0x142b89d51: xor rdx, rax
    rdx = v4714;

    // 0x142b89d58: mov rcx, rdx
    rcx = v4725;

    // 0x142b89d5f: mov rbx, rdx
    rbx = v4725;

    // 0x142b89d7a: add rsi, r8
    rsi = v4441;

    // 0x142b89d7d: mov rax, rbx
    rax = v4765;

    // 0x142b89d80: sub rax, rsi
    rax = v4791;

    // 0x142b89d9a: mov rdx, r14
    rdx = v4315;

    // 0x142b89d9d: xor rdx, rax
    rdx = v4811;

    // 0x142b89da4: mov rcx, rdx
    rcx = v4822;

    // 0x142b89dab: mov r8, rdx
    r8 = v4822;

    // 0x142b89dbf: mov rbx, r14
    rbx = v4315;

    // 0x142b89dc2: xor rbx, r10
    rbx = v4851;

    // 0x142b89dc9: mov rcx, rbx
    rcx = v4862;

    // 0x142b89dd0: mov r15, rbx
    r15 = v4862;

    // 0x142b89e1e: mov rdx, r14
    rdx = v4315;

    // 0x142b89e21: xor rdx, rax
    rdx = v4972;

    // 0x142b89e28: mov rcx, rdx
    rcx = v4983;

    // 0x142b89e2f: mov r10, rdx
    r10 = v4983;

    // 0x142b89e55: mov r9, rcx
    r9 = v5047;

    // 0x142b89e69: mov rdx, r14
    rdx = v4315;

    // 0x142b89e6c: xor rdx, rax
    rdx = v5062;

    // 0x142b89e73: mov rcx, rdx
    rcx = v5073;

    // 0x142b89e7a: mov r11, rdx
    r11 = v5073;

    // 0x142b89eb9: mov rdx, r14
    rdx = v4315;

    // 0x142b89ebc: xor rdx, rax
    rdx = v5164;

    // 0x142b89ec3: mov rcx, rdx
    rcx = v5175;

    // 0x142b89eca: mov rdi, rdx
    rdi = v5175;

    // 0x142b89ee5: add r13, rsi
    r13 = v4783;

    // 0x142b89ee8: mov rax, rdi
    rax = v5215;

    // 0x142b89eeb: sub rax, r13
    rax = v5241;

    // 0x142b89f09: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2794;

    // 0x142b89f0d: mov rdx, rdi
    rdx = v5274;

    // 0x142b89f10: xor rdx, rax
    rdx = v5272;

    // 0x142b89f17: mov rcx, rdx
    rcx = v5285;

    // 0x142b89f1e: mov rsi, rdx
    rsi = v5285;

    // 0x142b89f32: mov r15, rdi
    r15 = v5274;

    // 0x142b89f35: mov r8, rdi
    r8 = v5274;

    // 0x142b89f38: xor r15, r11
    r15 = v5314;

    // 0x142b89f3f: mov rcx, r15
    rcx = v5327;

    // 0x142b89f46: mov rbx, r15
    rbx = v5327;

    // 0x142b89f77: mov rax, qword ptr [rbp - 0x60]
    rax = v2796;

    // 0x142b89f7b: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2918;

    // 0x142b89f90: sub r13, r15
    r13 = v5433;

    // 0x142b89fc2: mov r9, r8
    r9 = v5318;

    // 0x142b89fc5: mov rdx, r8
    rdx = v5318;

    // 0x142b89fc8: xor rdx, rax
    rdx = v5495;

    // 0x142b89fcf: mov rcx, rdx
    rcx = v5508;

    // 0x142b89fd6: mov r10, rdx
    r10 = v5508;

    // 0x142b89ffc: mov r8, rcx
    r8 = v5572;

    // 0x142b8a010: mov rdx, r9
    rdx = v5497;

    // 0x142b8a013: xor rdx, rax
    rdx = v5587;

    // 0x142b8a01a: mov rcx, rdx
    rcx = v5598;

    // 0x142b8a021: mov r10, rdx
    r10 = v5598;

    // 0x142b8a060: xor r9, rax
    r9 = v5687;

    // 0x142b8a067: mov rcx, r9
    rcx = v5696;

    // 0x142b8a06e: mov rdi, r9
    rdi = v5696;

    // 0x142b8a089: mov rax, rdi
    rax = v5736;

    // 0x142b8a08c: sub rax, qword ptr [rbp - 0x38]
    rax = v5754;

    // 0x142b8a090: sub rax, qword ptr [rbp - 0x20]
    rax = v5756;

    // 0x142b8a094: sub rax, r13
    rax = v5764;

    // 0x142b8a0ae: mov rbx, r14
    rbx = v4315;

    // 0x142b8a0b1: xor rbx, r8
    rbx = v5790;

    // 0x142b8a0b8: mov rcx, rbx
    rcx = v5801;

    // 0x142b8a0bf: mov rdx, rbx
    rdx = v5801;

    // 0x142b8a0d3: mov r10, r14
    r10 = v4315;

    // 0x142b8a0d6: xor r10, rsi
    r10 = v5830;

    // 0x142b8a0dd: mov rcx, r10
    rcx = v5841;

    // 0x142b8a0e4: mov rax, r10
    rax = v5841;

    // 0x142b8a107: mov r10, rcx
    r10 = v5894;

    // 0x142b8a132: mov rsi, r14
    rsi = v4315;

    // 0x142b8a135: xor rsi, rdx
    rsi = v5942;

    // 0x142b8a13c: mov rcx, rsi
    rcx = v5953;

    // 0x142b8a143: mov r8, rsi
    r8 = v5953;

    // 0x142b8a169: mov r9, rdx
    r9 = v6017;

    // 0x142b8a17d: mov rsi, r14
    rsi = v4315;

    // 0x142b8a180: xor rsi, rdx
    rsi = v6032;

    // 0x142b8a187: mov rcx, rsi
    rcx = v6043;

    // 0x142b8a18e: mov r8, rsi
    r8 = v6043;

    // 0x142b8a1cc: mov r8, r14
    r8 = v4315;

    // 0x142b8a1cf: xor r8, rsi
    r8 = v6134;

    // 0x142b8a1d6: mov rcx, r8
    rcx = v6145;

    // 0x142b8a1dd: mov r9, r8
    r9 = v6145;

    // 0x142b8a1e4: shr r9, cl
    r9 = v6160;

    // 0x142b8a1f8: mov rax, r9
    rax = v6185;

    // 0x142b8a1fb: sub rax, qword ptr [rbp - 0x38]
    rax = v6203;

    // 0x142b8a1ff: sub rax, qword ptr [rbp - 0x20]
    rax = v6205;

    // 0x142b8a203: sub rax, r13
    rax = v6213;

    // 0x142b8a206: sub rax, rdi
    rax = v6221;

    // 0x142b8a216: add r15, qword ptr [rbp - 0xb8]
    r15 = v4246;

    // 0x142b8a21d: add r15, r13
    r15 = v6247;

    // 0x142b8a220: add r15, rdi
    r15 = v6255;

    // 0x142b8a23f: mov r8, rdx
    r8 = v6290;

    // 0x142b8a242: add rax, rcx
    rax = v6273;

    // 0x142b8a249: mov rax, qword ptr [rbp - 0x98]
    rax = v3510;

    // 0x142b8a254: add rax, qword ptr [rbp - 0x10]
    rax = v3200;

    // 0x142b8a258: mov rdx, rax
    rdx = v6331;

    // 0x142b8a25b: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5443;

    // 0x142b8a25f: mov rax, rdi
    rax = v6341;

    // 0x142b8a262: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4449;

    // 0x142b8a269: or rax, rsi
    rax = v6345;

    // 0x142b8a26c: or rax, qword ptr [rbp - 0x30]
    rax = v4915;

    // 0x142b8a270: or rax, qword ptr [rbp - 0x28]
    rax = v5387;

    // 0x142b8a27e: mov r9, qword ptr [rbp - 0x80]
    r9 = v4259;

    // 0x142b8a282: imul rcx, r9
    rcx = t1;

    // 0x142b8a286: sub r9, rdx
    r9 = v6370;

    // 0x142b8a28d: sub rcx, rdx
    rcx = v6372;

    // 0x142b8a290: add rdx, rax
    rdx = v6384;

    // 0x142b8a293: sub rcx, rax
    rcx = v6388;

    // 0x142b8a296: sub r9, rax
    r9 = v6376;

    // 0x142b8a29d: add rdx, rcx
    rdx = v6420;

    // 0x142b8a2a0: sub r9, rcx
    r9 = v6412;

    // 0x142b8a2a7: add r9, rdx
    r9 = v6424;

    // 0x142b8a2bb: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2792;

    // 0x142b8a2c6: mov r9, qword ptr [rbp - 0x88]
    r9 = v4272;

    // 0x142b8a2cd: sub rax, r9
    rax = t2;

    // 0x142b8a2da: add rcx, rax
    rcx = t3;

    // 0x142b8a2ef: sub rax, r9
    rax = t4;

    // 0x142b8a2f2: sub rax, rcx
    rax = v6501;

    // 0x142b8a2ff: add rdx, rax
    rdx = t5;

    // 0x142b8a30d: add rdx, rcx
    rdx = v6491;

    // 0x142b8a310: add r9, rdx
    r9 = v6471;

    // 0x142b8a31e: add rdx, r9
    rdx = v6550;

    // 0x142b8a32f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2796;

    // 0x142b8a336: mov r13, qword ptr [rbp - 0x58]
    r13 = v4285;

    // 0x142b8a33a: sub rax, r13
    rax = t6;

    // 0x142b8a347: add rcx, rax
    rcx = t7;

    // 0x142b8a34a: or r10, rdi
    r10 = v6341;

    // 0x142b8a362: imul rax, r13
    rax = t8;

    // 0x142b8a366: sub rax, rcx
    rax = v6655;

    // 0x142b8a369: add rcx, r13
    rcx = v6611;

    // 0x142b8a370: add rax, rcx
    rax = v6667;

    // 0x142b8a387: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3828;

    // 0x142b8a3a2: add r8, rcx
    r8 = v6707;

    // 0x142b8a3af: mov rsi, r14
    rsi = v4315;

    // 0x142b8a3b2: xor rsi, rax
    rsi = v6739;

    // 0x142b8a3b9: mov rcx, rsi
    rcx = v6750;

    // 0x142b8a3c0: mov rdx, rsi
    rdx = v6750;

    // 0x142b8a3d7: mov rdi, r14
    rdi = v4315;

    // 0x142b8a3da: xor rdi, rsi
    rdi = v6786;

    // 0x142b8a3e1: mov rcx, rdi
    rcx = v6797;

    // 0x142b8a3e8: mov r9, rdi
    r9 = v6797;

    // 0x142b8a425: mov r13, r14
    r13 = v4315;

    // 0x142b8a43b: mov r9, r14
    r9 = v4315;

    // 0x142b8a446: mov rdi, rsi
    rdi = v6859;

    // 0x142b8a454: mov rcx, r14
    rcx = v4315;

    // 0x142b8a45f: mov r11, rsi
    r11 = v6859;

    // 0x142b8a492: mov rax, r13
    rax = v6886;

    // 0x142b8a4a0: mov r15, rsi
    r15 = v6859;

    // 0x142b8a4b4: mov rcx, r13
    rcx = v6886;

    // 0x142b8a4cc: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6925;

    // 0x142b8a522: or rdx, rax
    rdx = v7289;

    // 0x142b8a55d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2794;

    // 0x142b8a56b: lea rdi, [r8 + r9]
    rdi = v6731;

    // 0x142b8a56f: sub r10, r9
    r10 = v7338;

    // 0x142b8a572: sub rbx, r9
    rbx = v7354;

    // 0x142b8a575: sub rax, r9
    rax = v7362;

    // 0x142b8a57d: add rdi, r10
    rdi = v7370;

    // 0x142b8a580: sub rbx, r10
    rbx = v7380;

    // 0x142b8a583: sub rax, r10
    rax = v7388;

    // 0x142b8a586: mov r8, rbx
    r8 = v7408;

    // 0x142b8a58e: add rdi, r8
    rdi = v7400;

    // 0x142b8a591: sub rax, r8
    rax = v7416;

    // 0x142b8a594: sub rbx, r8
    rbx = v7408;

    // 0x142b8a59f: add rdi, rax
    rdi = v7430;

    // 0x142b8a5a2: sub rbx, rax
    rbx = v7446;

    // 0x142b8a5aa: add rbx, rdi
    rbx = v7458;

    // 0x142b8a5dd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6971;

    // 0x142b8a61c: mov r12, rdi
    r12 = v7634;

    // 0x142b8a63e: mov r9, rdx
    r9 = v7670;

    // 0x142b8a66d: mov r15, rdx
    r15 = v7748;

    // 0x142b8a695: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3079;

    // 0x142b8a69c: mov r11, qword ptr [rbp - 0x140]
    r11 = v4134;

    // 0x142b8a6a7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7545;

    // 0x142b8a6da: adc r15, 0
    r15 = v7892;

    // 0x142b8a6ec: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4246;

    // 0x142b8a70c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4285;

    // 0x142b8a710: sub cl, sil
    rcx = t9;

    // 0x142b8a718: add r14b, sil
    r14 = t10;

    // 0x142b8a73b: sub cl, r14b
    rcx = t11;

    // 0x142b8a75f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2918;

    // 0x142b8a778: sub al, r14b
    rax = t12;

    // 0x142b8a77b: mov rdx, rsi
    rdx = v8030;

    // 0x142b8a77e: sub al, dl
    rax = t12;

    // 0x142b8a783: sub sil, r14b
    rsi = t13;

    // 0x142b8a786: sub sil, dl
    rsi = t13;

    // 0x142b8a789: mov r15, rdx
    r15 = v8095;

    // 0x142b8a796: sub sil, al
    rsi = t13;

    // 0x142b8a799: mov eax, esi
    rax = t14;

    // 0x142b8a79b: mul cl
    rax = t15;

    // 0x142b8a79d: mov ecx, eax
    rcx = t16;

    // 0x142b8a7c6: sub al, r14b
    rax = t17;

    // 0x142b8a7c9: sub al, r15b
    rax = t17;

    // 0x142b8a7cc: sub al, r13b
    rax = t17;

    // 0x142b8a7cf: sub al, cl
    rax = t17;

    // 0x142b8a7d6: mov rax, qword ptr [rbp - 0xc0]
    rax = v2673;

    // 0x142b8a7dd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6303;

    // 0x142b8a7e4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6444;

    // 0x142b8a7ef: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6581;

    // 0x142b8a7f7: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6679;

    // 0x142b8a80c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7908;

    // 0x142b8a814: mov r15, qword ptr [rbp - 0x78]
    r15 = v7715;

    // 0x142b8a818: mov rdx, r15
    rdx = v8309;

    // 0x142b8a81b: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4298;

    // 0x142b8a822: sub rdx, rcx
    rdx = t18;

    // 0x142b8a825: add rdx, rbx
    rdx = t19;

    // 0x142b8a832: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7296;

    // 0x142b8a853: add rcx, rdx
    rcx = v8313;

    // 0x142b8a856: sub rbx, rcx
    rbx = t20;

    // 0x142b8a85e: sub rax, rcx
    rax = t21;

    // 0x142b8a861: add rcx, rbx
    rcx = v8349;

    // 0x142b8a864: sub rax, rbx
    rax = v8369;

    // 0x142b8a867: add rbx, rdx
    rbx = v8345;

    // 0x142b8a86f: add rcx, rax
    rcx = v8377;

    // 0x142b8a872: add rbx, rax
    rbx = v8401;

    // 0x142b8a875: mov rax, qword ptr [rbp - 0x88]
    rax = v6631;

    // 0x142b8a87c: or rax, qword ptr [rbp - 0x20]
    rax = v6301;

    // 0x142b8a887: add rbx, rcx
    rbx = v8405;

    // 0x142b8a88a: mov rax, qword ptr [rbp - 0x10]
    rax = v8095;

    // 0x142b8a88e: add eax, r14d
    rax = t22;

    // 0x142b8a891: add al, r13b
    rax = t23;

    // 0x142b8a894: add al, byte ptr [rbp - 0xa0]
    rax = t23;

    // 0x142b8a89e: add r13b, al
    r13 = t24;

    // 0x142b8a8c1: mov r14, r15
    r14 = v8515;

    // 0x142b8a8c7: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2673;

    // 0x142b8a8de: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4505;

    // 0x142b8a8eb: mov rax, qword ptr [rbp - 0xb0]
    rax = v2817;

    // 0x142b8a904: add r10, r12
    r10 = v8569;

    // 0x142b8a90c: mov rax, qword ptr [rbp - 0x138]
    rax = v5047;

    // 0x142b8a926: mov rax, qword ptr [rbp - 0x70]
    rax = v2918;

    // 0x142b8a92a: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2796;

    // 0x142b8a937: sub r9, r11
    r9 = v8692;

    // 0x142b8a93e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5572;

    // 0x142b8a956: sub r8, r11
    r8 = v8744;

    // 0x142b8a959: sub r8, r9
    r8 = v8752;

    // 0x142b8a968: mov rax, qword ptr [rbp - 0x120]
    rax = v6017;

    // 0x142b8a974: mov rcx, rax
    rcx = v8790;

    // 0x142b8a97e: lea rax, [r10 + r11]
    rax = v8622;

    // 0x142b8a982: sub rsi, r11
    rsi = v8806;

    // 0x142b8a985: add rax, r9
    rax = v8814;

    // 0x142b8a988: sub rsi, r9
    rsi = v8816;

    // 0x142b8a98b: add rax, r8
    rax = v8824;

    // 0x142b8a98e: sub rsi, r8
    rsi = v8832;

    // 0x142b8a995: add rsi, rax
    rsi = v8840;

    // 0x142b8a998: mov r12, r15
    r12 = v8542;

    // 0x142b8a9a9: mov rax, rsi
    rax = v8860;

    // 0x142b8a9cb: mov rax, qword ptr [rbp - 0x18]
    rax = v7908;

    // 0x142b8a9dd: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4246;

    // 0x142b8a9e4: mov r11, qword ptr [rbp - 0xf0]
    r11 = v2792;

    // 0x142b8aa0c: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4361;

    // 0x142b8aa2f: add rcx, rdx
    rcx = v8998;

    // 0x142b8aa3a: sub rdx, rcx
    rdx = v8994;

    // 0x142b8aa47: add rsi, rdx
    rsi = v9020;

    // 0x142b8aa4f: sub rdx, rsi
    rdx = v9012;

    // 0x142b8aa5c: add rdi, rdx
    rdi = v9042;

    // 0x142b8aa64: sub rdx, rdi
    rdx = v9034;

    // 0x142b8aa71: add r8, rdx
    r8 = v9064;

    // 0x142b8aa79: sub rdx, r8
    rdx = v9056;

    // 0x142b8aa86: add r9, rdx
    r9 = v9086;

    // 0x142b8aa91: sub rdx, r9
    rdx = v9078;

    // 0x142b8aa9e: add r10, rdx
    r10 = v9108;

    // 0x142b8aaa6: add rax, r11
    rax = v8953;

    // 0x142b8aaa9: add rax, rcx
    rax = v9122;

    // 0x142b8aaac: add rax, rsi
    rax = v9130;

    // 0x142b8aaaf: add rax, rdi
    rax = v9138;

    // 0x142b8aab2: add rax, r8
    rax = v9146;

    // 0x142b8aab5: add rax, r9
    rax = v9154;

    // 0x142b8aab8: add rax, r10
    rax = v9162;

    // 0x142b8aad3: pop rbp
    rbp = v2057;

    // 0x14046155e: mov rsp, r12
    rsp = v8868;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8250;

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
    r14 = v8263;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8276;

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
    rax = v7478;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8442;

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

    // 0x14046156e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t25;
    *(uint8_t*)0x7fff001fee4e = t26;
    *(uint8_t*)0x7fff001fee4d = t27;
    *(uint8_t*)0x7fff001fee4c = t28;
    *(uint8_t*)0x7fff001fee4b = t29;
    *(uint8_t*)0x7fff001fee4a = t30;
    *(uint8_t*)0x7fff001fee49 = t31;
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
    *(uint8_t*)0x7fff001fee77 = t32;
    *(uint8_t*)0x7fff001fee76 = t33;
    *(uint8_t*)0x7fff001fee75 = t34;
    *(uint8_t*)0x7fff001fee74 = t35;
    *(uint8_t*)0x7fff001fee73 = t36;
    *(uint8_t*)0x7fff001fee72 = t37;
    *(uint8_t*)0x7fff001fee71 = t38;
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
    *(uint8_t*)0x7fff001fee97 = t39;
    *(uint8_t*)0x7fff001fee96 = t40;
    *(uint8_t*)0x7fff001fee95 = t41;
    *(uint8_t*)0x7fff001fee94 = t42;
    *(uint8_t*)0x7fff001fee93 = t43;
    *(uint8_t*)0x7fff001fee92 = t44;
    *(uint8_t*)0x7fff001fee91 = t45;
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
    *(uint8_t*)0x7fff001feecf = t46;
    *(uint8_t*)0x7fff001feece = t47;
    *(uint8_t*)0x7fff001feecd = t48;
    *(uint8_t*)0x7fff001feecc = t49;
    *(uint8_t*)0x7fff001feecb = t50;
    *(uint8_t*)0x7fff001feeca = t51;
    *(uint8_t*)0x7fff001feec9 = t52;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t53;
    *(uint8_t*)0x7fff001fee26 = t54;
    *(uint8_t*)0x7fff001fee25 = t55;
    *(uint8_t*)0x7fff001fee24 = t56;
    *(uint8_t*)0x7fff001fee23 = t57;
    *(uint8_t*)0x7fff001fee22 = t58;
    *(uint8_t*)0x7fff001fee21 = t59;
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
    *(uint8_t*)0x7fff001fef2f = t60;
    *(uint8_t*)0x7fff001fef2e = t61;
    *(uint8_t*)0x7fff001fef2d = t62;
    *(uint8_t*)0x7fff001fef2c = t63;
    *(uint8_t*)0x7fff001fef2b = t64;
    *(uint8_t*)0x7fff001fef2a = t65;
    *(uint8_t*)0x7fff001fef29 = t66;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t67;
    *(uint8_t*)0x7fff001fef3e = t68;
    *(uint8_t*)0x7fff001fef3d = t69;
    *(uint8_t*)0x7fff001fef3c = t70;
    *(uint8_t*)0x7fff001fef3b = t71;
    *(uint8_t*)0x7fff001fef3a = t72;
    *(uint8_t*)0x7fff001fef39 = t73;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t74;
    *(uint8_t*)0x7fff001fef46 = t75;
    *(uint8_t*)0x7fff001fef45 = t76;
    *(uint8_t*)0x7fff001fef44 = t77;
    *(uint8_t*)0x7fff001fef43 = t78;
    *(uint8_t*)0x7fff001fef42 = t79;
    *(uint8_t*)0x7fff001fef41 = t80;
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
    *(uint8_t*)0x7fff001fef67 = t81;
    *(uint8_t*)0x7fff001fef66 = t82;
    *(uint8_t*)0x7fff001fef65 = t83;
    *(uint8_t*)0x7fff001fef64 = t84;
    *(uint8_t*)0x7fff001fef63 = t85;
    *(uint8_t*)0x7fff001fef62 = t86;
    *(uint8_t*)0x7fff001fef61 = t87;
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
    *(uint8_t*)0x7fff001fef97 = t88;
    *(uint8_t*)0x7fff001fef96 = t89;
    *(uint8_t*)0x7fff001fef95 = t90;
    *(uint8_t*)0x7fff001fef94 = t91;
    *(uint8_t*)0x7fff001fef93 = t92;
    *(uint8_t*)0x7fff001fef92 = t93;
    *(uint8_t*)0x7fff001fef91 = t94;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t95;
    *(uint8_t*)0x7fff001fef9e = t96;
    *(uint8_t*)0x7fff001fef9d = t97;
    *(uint8_t*)0x7fff001fef9c = t98;
    *(uint8_t*)0x7fff001fef9b = t99;
    *(uint8_t*)0x7fff001fef9a = t100;
    *(uint8_t*)0x7fff001fef99 = t101;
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
    *(uint8_t*)0x7fff001fefb7 = t102;
    *(uint8_t*)0x7fff001fefb6 = t103;
    *(uint8_t*)0x7fff001fefb5 = t104;
    *(uint8_t*)0x7fff001fefb4 = t105;
    *(uint8_t*)0x7fff001fefb3 = t106;
    *(uint8_t*)0x7fff001fefb2 = t107;
    *(uint8_t*)0x7fff001fefb1 = t108;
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

    // 0x140397726: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142916e81: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142916e92: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b8975a: push rbp
    *(uint8_t*)0x7fff001fee37 = t81;
    *(uint8_t*)0x7fff001fee36 = t82;
    *(uint8_t*)0x7fff001fee35 = t83;
    *(uint8_t*)0x7fff001fee34 = t84;
    *(uint8_t*)0x7fff001fee33 = t85;
    *(uint8_t*)0x7fff001fee32 = t86;
    *(uint8_t*)0x7fff001fee31 = t87;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b89789: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfd67d2bb35687fe0;

    // 0x142b897a2: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x142b897ca: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2817;

    // 0x142b897d5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2886;

    // 0x142b897e5: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x9b059cecf629e996;

    // 0x142b897fc: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x70;
    *(uint8_t*)0x7fff001fedd6 = 0x4f;
    *(uint8_t*)0x7fff001fedd5 = 0xab;
    *(uint8_t*)0x7fff001fedd4 = 0xc9;
    *(uint8_t*)0x7fff001fedd3 = 0xf5;
    *(uint8_t*)0x7fff001fedd2 = 0xb6;
    *(uint8_t*)0x7fff001fedd1 = 0xfe;
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x142b89819: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2918;

    // 0x142b89821: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2987;

    // 0x142b8986b: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x47;
    *(uint8_t*)0x7fff001fed96 = 0xdf;
    *(uint8_t*)0x7fff001fed95 = 0xaf;
    *(uint8_t*)0x7fff001fed94 = 0xb6;
    *(uint8_t*)0x7fff001fed93 = 0xb0;
    *(uint8_t*)0x7fff001fed92 = 0x9d;
    *(uint8_t*)0x7fff001fed91 = 0x6a;
    *(uint64_t*)0x7fff001fed90 = v3079;

    // 0x142b89877: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x142b898a0: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x142b898c8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3200;

    // 0x142b89913: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b89919: cmp eax, edx
    *(bytes<0>*)<sym> = 0x16744a;

    // 0x142b8997a: cmp r9, r11
    *(bytes<0>*)<sym> = v3147;

    // 0x142b89981: cmp rdi, r11
    *(bytes<0>*)<sym> = v3462;

    // 0x142b8999c: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x96f83;

    // 0x142b899ad: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v3510;

    // 0x142b899c3: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b899d1: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b89a13: cmp r12d, esi
    *(bytes<0>*)<sym> = 0xfff3a810;

    // 0x142b89a27: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b89a33: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b89a5f: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v3828;

    // 0x142b89b61: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0xb1;
    *(uint8_t*)0x7fff001fecf6 = 0x5f;
    *(uint8_t*)0x7fff001fecf5 = 0xc1;
    *(uint8_t*)0x7fff001fecf4 = 0x2d;
    *(uint8_t*)0x7fff001fecf3 = 0xf0;
    *(uint8_t*)0x7fff001fecf2 = 0x76;
    *(uint8_t*)0x7fff001fecf1 = 0x74;
    *(uint64_t*)0x7fff001fecf0 = v4134;

    // 0x142b89bad: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xdf93a3e1178296bf;

    // 0x142b89bba: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xdf;
    *(uint8_t*)0x7fff001fed7e = 0x24;
    *(uint8_t*)0x7fff001fed7d = 0x6;
    *(uint8_t*)0x7fff001fed7c = 0x2;
    *(uint8_t*)0x7fff001fed7b = 0xe4;
    *(uint8_t*)0x7fff001fed7a = 0xa3;
    *(uint8_t*)0x7fff001fed79 = 0x93;
    *(uint64_t*)0x7fff001fed78 = v4246;

    // 0x142b89bc5: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t109;
    *(uint8_t*)0x7fff001fedb6 = t110;
    *(uint8_t*)0x7fff001fedb5 = t111;
    *(uint8_t*)0x7fff001fedb4 = t112;
    *(uint8_t*)0x7fff001fedb3 = t113;
    *(uint8_t*)0x7fff001fedb2 = t114;
    *(uint8_t*)0x7fff001fedb1 = t115;
    *(uint64_t*)0x7fff001fedb0 = v4259;

    // 0x142b89bcd: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t116;
    *(uint8_t*)0x7fff001fedae = t117;
    *(uint8_t*)0x7fff001fedad = t118;
    *(uint8_t*)0x7fff001fedac = t119;
    *(uint8_t*)0x7fff001fedab = t120;
    *(uint8_t*)0x7fff001fedaa = t121;
    *(uint8_t*)0x7fff001feda9 = t122;
    *(uint64_t*)0x7fff001feda8 = v4272;

    // 0x142b89bdb: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t123;
    *(uint8_t*)0x7fff001fedde = t124;
    *(uint8_t*)0x7fff001feddd = t125;
    *(uint8_t*)0x7fff001feddc = t126;
    *(uint8_t*)0x7fff001feddb = t127;
    *(uint8_t*)0x7fff001fedda = t128;
    *(uint8_t*)0x7fff001fedd9 = t129;
    *(uint64_t*)0x7fff001fedd8 = v4285;

    // 0x142b89be6: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t130;
    *(uint8_t*)0x7fff001fece6 = t131;
    *(uint8_t*)0x7fff001fece5 = t132;
    *(uint8_t*)0x7fff001fece4 = t133;
    *(uint8_t*)0x7fff001fece3 = t134;
    *(uint8_t*)0x7fff001fece2 = t135;
    *(uint8_t*)0x7fff001fece1 = t136;
    *(uint64_t*)0x7fff001fece0 = v4298;

    // 0x142b89c27: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4361;

    // 0x142b89c6d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4449;

    // 0x142b89c94: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x33e17cac7403d30f;

    // 0x142b89c9d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4505;

    // 0x142b89cdf: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6b03379335ab73a5;

    // 0x142b89ce8: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x142b89d20: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142b89d38: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfb9d20faef4fd45b;

    // 0x142b89d41: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x142b89d73: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x7d;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0xfc;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0xe7;
    *(uint8_t*)0x7fff001fed02 = 0x4f;
    *(uint8_t*)0x7fff001fed01 = 0x67;
    *(uint64_t*)0x7fff001fed00 = v4765;

    // 0x142b89def: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4915;

    // 0x142b89e06: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6eeece6ff2fb3625;

    // 0x142b89e0e: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x142b89e4f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd2c71bf1ce2521a2;

    // 0x142b89e58: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5047;

    // 0x142b89ea3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3e242403cc74258d;

    // 0x142b89eac: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142b89ede: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x50;
    *(uint8_t*)0x7fff001fed0e = 0x89;
    *(uint8_t*)0x7fff001fed0d = 0x7b;
    *(uint8_t*)0x7fff001fed0c = 0x3;
    *(uint8_t*)0x7fff001fed0b = 0xae;
    *(uint8_t*)0x7fff001fed0a = 0x5c;
    *(uint8_t*)0x7fff001fed09 = 0xa1;
    *(uint64_t*)0x7fff001fed08 = v5215;

    // 0x142b89eee: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v5233;

    // 0x142b89f62: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x142b89f6b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5387;

    // 0x142b89f73: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v5405;

    // 0x142b89f96: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5443;

    // 0x142b89fad: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x3d6dd5af3708f63a;

    // 0x142b89fb5: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x142b89ff6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1dd50a7048a44a0b;

    // 0x142b89fff: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5572;

    // 0x142b8a04b: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb2383cb2b336a2ca;

    // 0x142b8a052: mov dword ptr [rbp - 0x40], r12d
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x142b8a082: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x99;
    *(uint8_t*)0x7fff001fed1e = 0x28;
    *(uint8_t*)0x7fff001fed1d = 0xac;
    *(uint8_t*)0x7fff001fed1c = 0x11;
    *(uint8_t*)0x7fff001fed1b = 0x73;
    *(uint8_t*)0x7fff001fed1a = 0x93;
    *(uint8_t*)0x7fff001fed19 = 0xa8;
    *(uint64_t*)0x7fff001fed18 = v5736;

    // 0x142b8a119: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8a122: mov dword ptr [rbp - 0xcc], esi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint32_t*)0x7fff001fed64 = 0x1;

    // 0x142b8a163: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8a16c: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6017;

    // 0x142b8a1b6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8a1bf: mov dword ptr [rbp - 0x3c], esi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint32_t*)0x7fff001fedf4 = 0x1;

    // 0x142b8a1f1: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xd4;
    *(uint8_t*)0x7fff001fed26 = 0xf1;
    *(uint8_t*)0x7fff001fed25 = 0xa5;
    *(uint8_t*)0x7fff001fed24 = 0xcc;
    *(uint8_t*)0x7fff001fed23 = 0xdd;
    *(uint8_t*)0x7fff001fed22 = 0x7a;
    *(uint8_t*)0x7fff001fed21 = 0xac;
    *(uint64_t*)0x7fff001fed20 = v6185;

    // 0x142b8a233: mov dword ptr [rbp - 0xc4], edx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x142b8a245: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x39;
    *(uint8_t*)0x7fff001fedfe = 0x56;
    *(uint8_t*)0x7fff001fedfd = 0x6e;
    *(uint8_t*)0x7fff001fedfc = 0xe;
    *(uint8_t*)0x7fff001fedfb = 0x3d;
    *(uint8_t*)0x7fff001fedfa = 0x22;
    *(uint8_t*)0x7fff001fedf9 = 0x4a;
    *(uint64_t*)0x7fff001fedf8 = v6303;

    // 0x142b8a2aa: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6444;

    // 0x142b8a306: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5905;

    // 0x142b8a316: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6301;

    // 0x142b8a321: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t137;
    *(uint8_t*)0x7fff001fedb6 = t138;
    *(uint8_t*)0x7fff001fedb5 = t139;
    *(uint8_t*)0x7fff001fedb4 = t140;
    *(uint8_t*)0x7fff001fedb3 = t141;
    *(uint8_t*)0x7fff001fedb2 = t142;
    *(uint8_t*)0x7fff001fedb1 = t143;
    *(uint64_t*)0x7fff001fedb0 = v6581;

    // 0x142b8a34d: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6631;

    // 0x142b8a373: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t144;
    *(uint8_t*)0x7fff001fed2e = t145;
    *(uint8_t*)0x7fff001fed2d = t146;
    *(uint8_t*)0x7fff001fed2c = t147;
    *(uint8_t*)0x7fff001fed2b = t148;
    *(uint8_t*)0x7fff001fed2a = t149;
    *(uint8_t*)0x7fff001fed29 = t150;
    *(uint64_t*)0x7fff001fed28 = v6679;

    // 0x142b8a442: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v6925;

    // 0x142b8a45b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6971;

    // 0x142b8a46c: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8a476: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8a499: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7083;

    // 0x142b8a4bb: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7135;

    // 0x142b8a4c6: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8a4d4: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8a4e4: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8a4f0: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8a533: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x18;
    *(uint8_t*)0x7fff001feda6 = 0x69;
    *(uint8_t*)0x7fff001feda5 = 0xe;
    *(uint8_t*)0x7fff001feda4 = 0x23;
    *(uint8_t*)0x7fff001feda3 = 0x49;
    *(uint8_t*)0x7fff001feda2 = 0xd0;
    *(uint8_t*)0x7fff001feda1 = 0xe4;
    *(uint64_t*)0x7fff001feda0 = v7296;

    // 0x142b8a5e7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7545;

    // 0x142b8a5ed: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8a5f6: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8a65f: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x3d;
    *(uint8_t*)0x7fff001fedbe = 0x1;
    *(uint8_t*)0x7fff001fedbd = 0x15;
    *(uint8_t*)0x7fff001fedbc = 0x8c;
    *(uint8_t*)0x7fff001fedbb = 0xe3;
    *(uint8_t*)0x7fff001fedba = 0xb5;
    *(uint8_t*)0x7fff001fedb9 = 0x8d;
    *(uint64_t*)0x7fff001fedb8 = v7715;

    // 0x142b8a667: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1230871080000000;

    // 0x142b8a670: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8a676: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8a685: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8a6a3: mov qword ptr [rdi + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0xb1;
    *(uint8_t*)0x7fff001ff00e = 0x5f;
    *(uint8_t*)0x7fff001ff00d = 0xc1;
    *(uint8_t*)0x7fff001ff00c = 0x2d;
    *(uint8_t*)0x7fff001ff00b = 0xf0;
    *(uint8_t*)0x7fff001ff00a = 0x76;
    *(uint8_t*)0x7fff001ff009 = 0x74;
    *(uint64_t*)0x7fff001ff008 = v7805;

    // 0x142b8a6b0: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8a6d7: cmp r13, r9
    *(bytes<0>*)<sym> = 0x1a479f9180000000;

    // 0x142b8a6de: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x24;
    *(uint8_t*)0x7fff001fee1e = 0x1b;
    *(uint8_t*)0x7fff001fee1d = 0x94;
    *(uint8_t*)0x7fff001fee1c = 0x68;
    *(uint8_t*)0x7fff001fee1b = 0x86;
    *(uint8_t*)0x7fff001fee1a = 0xca;
    *(uint8_t*)0x7fff001fee19 = 0x1d;
    *(uint64_t*)0x7fff001fee18 = v7908;

    // 0x142b8a78c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8095;

    // 0x142b8a799: mov eax, esi
    *(bytes<0>*)<sym> = t151;

    // 0x142b8a79d: mov ecx, eax
    *(bytes<0>*)<sym> = t152;

    // 0x142b8a7e1: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0x39;
    *(uint8_t*)0x7fff001fee46 = 0x56;
    *(uint8_t*)0x7fff001fee45 = 0x6e;
    *(uint8_t*)0x7fff001fee44 = 0xe;
    *(uint8_t*)0x7fff001fee43 = 0x3d;
    *(uint8_t*)0x7fff001fee42 = 0x22;
    *(uint8_t*)0x7fff001fee41 = 0x4a;
    *(uint64_t*)0x7fff001fee40 = v8237;

    // 0x142b8a7eb: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8250;

    // 0x142b8a7f3: mov qword ptr [rax + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t153;
    *(uint8_t*)0x7fff001fee96 = t154;
    *(uint8_t*)0x7fff001fee95 = t155;
    *(uint8_t*)0x7fff001fee94 = t156;
    *(uint8_t*)0x7fff001fee93 = t157;
    *(uint8_t*)0x7fff001fee92 = t158;
    *(uint8_t*)0x7fff001fee91 = t159;
    *(uint64_t*)0x7fff001fee90 = v8263;

    // 0x142b8a7fe: mov qword ptr [rax + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t160;
    *(uint8_t*)0x7fff001feece = t161;
    *(uint8_t*)0x7fff001feecd = t162;
    *(uint8_t*)0x7fff001feecc = t163;
    *(uint8_t*)0x7fff001feecb = t164;
    *(uint8_t*)0x7fff001feeca = t165;
    *(uint8_t*)0x7fff001feec9 = t166;
    *(uint64_t*)0x7fff001feec8 = v8276;

    // 0x142b8a805: mov qword ptr [rax + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = 0xb1;
    *(uint8_t*)0x7fff001fef36 = 0x5f;
    *(uint8_t*)0x7fff001fef35 = 0xc1;
    *(uint8_t*)0x7fff001fef34 = 0x2d;
    *(uint8_t*)0x7fff001fef33 = 0xf0;
    *(uint8_t*)0x7fff001fef32 = 0x76;
    *(uint8_t*)0x7fff001fef31 = 0x74;
    *(uint64_t*)0x7fff001fef30 = v7478;

    // 0x142b8a88e: add eax, r14d
    *(bytes<0>*)<sym> = t167;

    // 0x142b8a8bb: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x68;

    // 0x142b8a8ce: mov qword ptr [r15 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t168;
    *(uint8_t*)0x7fff001fef46 = t169;
    *(uint8_t*)0x7fff001fef45 = t170;
    *(uint8_t*)0x7fff001fef44 = t171;
    *(uint8_t*)0x7fff001fef43 = t172;
    *(uint8_t*)0x7fff001fef42 = t173;
    *(uint8_t*)0x7fff001fef41 = t174;
    *(uint64_t*)0x7fff001fef40 = v8442;

    // 0x142b8a9a2: mov dword ptr [r15 + 0x199], esi
    *(uint8_t*)0x7fff001fefdc = 0xe3;
    *(uint8_t*)0x7fff001fefdb = 0xb5;
    *(uint8_t*)0x7fff001fefda = 0x8d;
    *(uint8_t*)0x7fff001fefd9 = 0x77;
    *(uint32_t*)0x7fff001fefd9 = 0xe3b58d77;

    // 0x142b8a9b9: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8a9bc: mov byte ptr [r15 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = 0x1;

    // 0x142b8a9c3: mov word ptr [r15 + 0x19d], si
    *(uint8_t*)0x7fff001fefde = 0x15;
    *(uint8_t*)0x7fff001fefdd = 0x8c;
    *(uint16_t*)0x7fff001fefdd = 0x158c;

    // 0x142b8a9d6: mov byte ptr [r15 + 0x1a0], dl
    *(uint8_t*)0x7fff001fefe0 = 0xbd;

    // 0x142b8a9fb: mov qword ptr [r15 + 0x1a1], rax
    *(uint8_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x1;
    *(uint8_t*)0x7fff001fefe4 = 0x40;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0xea;
    *(uint64_t*)0x7fff001fefe1 = v8965;

    // 0x140461561: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x140461566;

    // 0x14046156e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x140461572;

    // 0xb15fc12df076b834: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = 0x1c;
```
