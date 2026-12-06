# Devirtualized pseudocode — chain bdll_1803c412f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c412f` |
| seed | `0x340f55c06f943ab6` |
| insns_emulated | `989` |
| expected_insns | `897` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 886 |
| raw mem_writes | 1027 |
| stmts after lifting | 1913 |
| constant-only writes before fold | 1373 |
| constant-only writes after fold  | 1373 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 673 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x46efce9476d7b1dc
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v4460 + v2887)
    t2 = (v6628 - v6630)
    t3 = (v6663 - v3887)
    t4 = (v6673 + v6665)
    t5 = (v6938 - v6940)
    t6 = (v7453 * v7451)
    t7 = (v7459 >> 0x20)
    t8 = (v7468 >> 0x3c)
    t9 = (v7461 >> (zext<64>(extract<7:0>(v7470)) & 0x3f))
   t10 = (v7477 ^ v7455)
   t11 = (v7484 * v7451)
   t12 = (v7491 ^ v7449)
   t13 = (v7502 * v7495)
   t14 = (v7508 ^ v7504)
   t15 = (v7495 * v7525)
   t16 = (v7531 ^ v7527)
   t17 = (v7550 * v7447)
   t18 = extract<127:64>((zext<?>(v7550) * 0x790bf8dc))
   t19 = extract<63:0>(bvudiv(concat(v7553, v7552), 0x0))
   t20 = extract<63:0>(bvurem(concat(v7553, v7552), 0x0))
   t21 = extract<63:56>(v2059)
   t22 = extract<55:48>(v2059)
   t23 = extract<47:40>(v2059)
   t24 = extract<39:32>(v2059)
   t25 = extract<31:24>(v2059)
   t26 = extract<23:16>(v2059)
   t27 = extract<15:8>(v2059)
   t28 = extract<63:56>(v2050)
   t29 = extract<55:48>(v2050)
   t30 = extract<47:40>(v2050)
   t31 = extract<39:32>(v2050)
   t32 = extract<31:24>(v2050)
   t33 = extract<23:16>(v2050)
   t34 = extract<15:8>(v2050)
   t35 = extract<63:56>(v2056)
   t36 = extract<55:48>(v2056)
   t37 = extract<47:40>(v2056)
   t38 = extract<39:32>(v2056)
   t39 = extract<31:24>(v2056)
   t40 = extract<23:16>(v2056)
   t41 = extract<15:8>(v2056)
   t42 = extract<63:56>(v2048)
   t43 = extract<55:48>(v2048)
   t44 = extract<47:40>(v2048)
   t45 = extract<39:32>(v2048)
   t46 = extract<31:24>(v2048)
   t47 = extract<23:16>(v2048)
   t48 = extract<15:8>(v2048)
   t49 = extract<63:56>(v2049)
   t50 = extract<55:48>(v2049)
   t51 = extract<47:40>(v2049)
   t52 = extract<39:32>(v2049)
   t53 = extract<31:24>(v2049)
   t54 = extract<23:16>(v2049)
   t55 = extract<15:8>(v2049)
   t56 = extract<63:56>(v2055)
   t57 = extract<55:48>(v2055)
   t58 = extract<47:40>(v2055)
   t59 = extract<39:32>(v2055)
   t60 = extract<31:24>(v2055)
   t61 = extract<23:16>(v2055)
   t62 = extract<15:8>(v2055)
   t63 = extract<63:56>(v2054)
   t64 = extract<55:48>(v2054)
   t65 = extract<47:40>(v2054)
   t66 = extract<39:32>(v2054)
   t67 = extract<31:24>(v2054)
   t68 = extract<23:16>(v2054)
   t69 = extract<15:8>(v2054)
   t70 = extract<63:56>(v2051)
   t71 = extract<55:48>(v2051)
   t72 = extract<47:40>(v2051)
   t73 = extract<39:32>(v2051)
   t74 = extract<31:24>(v2051)
   t75 = extract<23:16>(v2051)
   t76 = extract<15:8>(v2051)
   t77 = extract<63:56>(v2247)
   t78 = extract<55:48>(v2247)
   t79 = extract<47:40>(v2247)
   t80 = extract<39:32>(v2247)
   t81 = extract<31:24>(v2247)
   t82 = extract<23:16>(v2247)
   t83 = extract<15:8>(v2247)
   t84 = extract<63:56>(v2058)
   t85 = extract<55:48>(v2058)
   t86 = extract<47:40>(v2058)
   t87 = extract<39:32>(v2058)
   t88 = extract<31:24>(v2058)
   t89 = extract<23:16>(v2058)
   t90 = extract<15:8>(v2058)
   t91 = extract<63:56>(v2053)
   t92 = extract<55:48>(v2053)
   t93 = extract<47:40>(v2053)
   t94 = extract<39:32>(v2053)
   t95 = extract<31:24>(v2053)
   t96 = extract<23:16>(v2053)
   t97 = extract<15:8>(v2053)
   t98 = extract<63:56>(v2057)
   t99 = extract<55:48>(v2057)
  t100 = extract<47:40>(v2057)
  t101 = extract<39:32>(v2057)
  t102 = extract<31:24>(v2057)
  t103 = extract<23:16>(v2057)
  t104 = extract<15:8>(v2057)
  t105 = extract<63:56>(v2803)
  t106 = extract<55:48>(v2803)
  t107 = extract<47:40>(v2803)
  t108 = extract<39:32>(v2803)
  t109 = extract<31:24>(v2803)
  t110 = extract<23:16>(v2803)
  t111 = extract<15:8>(v2803)
  t112 = extract<63:56>(v2818)
  t113 = extract<55:48>(v2818)
  t114 = extract<47:40>(v2818)
  t115 = extract<39:32>(v2818)
  t116 = extract<31:24>(v2818)
  t117 = extract<23:16>(v2818)
  t118 = extract<15:8>(v2818)
  t119 = extract<63:56>(v2831)
  t120 = extract<55:48>(v2831)
  t121 = extract<47:40>(v2831)
  t122 = extract<39:32>(v2831)
  t123 = extract<31:24>(v2831)
  t124 = extract<23:16>(v2831)
  t125 = extract<15:8>(v2831)
  t126 = extract<63:56>(v2846)
  t127 = extract<55:48>(v2846)
  t128 = extract<47:40>(v2846)
  t129 = extract<39:32>(v2846)
  t130 = extract<31:24>(v2846)
  t131 = extract<23:16>(v2846)
  t132 = extract<15:8>(v2846)
  t133 = extract<63:56>(v2861)
  t134 = extract<55:48>(v2861)
  t135 = extract<47:40>(v2861)
  t136 = extract<39:32>(v2861)
  t137 = extract<31:24>(v2861)
  t138 = extract<23:16>(v2861)
  t139 = extract<15:8>(v2861)
  t140 = extract<63:56>(v6644)
  t141 = extract<55:48>(v6644)
  t142 = extract<47:40>(v6644)
  t143 = extract<39:32>(v6644)
  t144 = extract<31:24>(v6644)
  t145 = extract<23:16>(v6644)
  t146 = extract<15:8>(v6644)
  t147 = extract<63:56>(v7375)
  t148 = extract<55:48>(v7375)
  t149 = extract<47:40>(v7375)
  t150 = extract<39:32>(v7375)
  t151 = extract<31:24>(v7375)
  t152 = extract<23:16>(v7375)
  t153 = extract<15:8>(v7375)
  t154 = extract<63:56>(v7333)
  t155 = extract<55:48>(v7333)
  t156 = extract<47:40>(v7333)
  t157 = extract<39:32>(v7333)
  t158 = extract<31:24>(v7333)
  t159 = extract<23:16>(v7333)
  t160 = extract<15:8>(v7333)
  t161 = extract<63:56>(v7367)
  t162 = extract<55:48>(v7367)
  t163 = extract<47:40>(v7367)
  t164 = extract<39:32>(v7367)
  t165 = extract<31:24>(v7367)
  t166 = extract<23:16>(v7367)
  t167 = extract<15:8>(v7367)
  t168 = (v7361 & v7510)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181017c87: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1814db934: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1814db93d: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1814db94a: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1814db94f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1814db95c: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1814db96c: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x1814db974: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1814db984: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1814db98c: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1814db99c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1814db9ac: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1814db9b9: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1814db9d1: mov rdx, r14
    rdx = v2902;

    // 0x1814db9e2: mov r10, rdx
    r10 = v2941;

    // 0x1814db9e9: or rsi, r10
    rsi = v2908;

    // 0x1814db9ec: mov r10, r14
    r10 = v2902;

    // 0x1814dba17: or rdx, r11
    rdx = v3007;

    // 0x1814dba46: mov rsi, r14
    rsi = v2902;

    // 0x1814dba58: mov r10, rsi
    r10 = v3094;

    // 0x1814dba5f: or r9, r10
    r9 = v3061;

    // 0x1814dba62: mov r10, r14
    r10 = v2902;

    // 0x1814dba8d: or r10, r11
    r10 = v3160;

    // 0x1814dbabd: mov r11, r9
    r11 = v3224;

    // 0x1814dbad1: mov rsi, r14
    rsi = v2902;

    // 0x1814dbae3: or rsi, r9
    rsi = v3232;

    // 0x1814dbae9: lea r9, [r10 + rdx]
    r9 = v3021;

    // 0x1814dbaed: sub rsi, r10
    rsi = v3278;

    // 0x1814dbaf4: mov r13, r11
    r13 = v3226;

    // 0x1814dbb49: add r10, r11
    r10 = v3304;

    // 0x1814dbb7d: sub r11, rbx
    r11 = v3423;

    // 0x1814dbb90: add r10, rbx
    r10 = v3449;

    // 0x1814dbba4: add r11, r15
    r11 = v3467;

    // 0x1814dbbc8: mov r11, rsi
    r11 = v3500;

    // 0x1814dbbf2: mov r10, r11
    r10 = v3524;

    // 0x1814dbbf5: mov rbx, r11
    rbx = v3524;

    // 0x1814dbc0f: sub r10, rsi
    r10 = v3570;

    // 0x1814dbc29: sub r11, r9
    r11 = v3618;

    // 0x1814dbc4e: add rsi, r11
    rsi = v3650;

    // 0x1814dbc51: add rsi, r9
    rsi = v3669;

    // 0x1814dbc58: add rsi, r10
    rsi = v3677;

    // 0x1814dbc8c: add r9, rsi
    r9 = v3710;

    // 0x1814dbcc0: sub rsi, rdi
    rsi = v3796;

    // 0x1814dbcdb: add r9, rdi
    r9 = v3833;

    // 0x1814dbce2: add r9, r10
    r9 = v3841;

    // 0x1814dbd02: mov r11, rdi
    r11 = v3863;

    // 0x1814dbd4f: mov rbx, r11
    rbx = v3887;

    // 0x1814dbd6f: mov rsi, rdi
    rsi = v3891;

    // 0x1814dbd76: mov rdi, r10
    rdi = v3929;

    // 0x1814dbd79: sub rdi, rsi
    rdi = v4005;

    // 0x1814dbd80: mov r10, r11
    r10 = v3980;

    // 0x1814dbd83: sub r10, rsi
    r10 = v4019;

    // 0x1814dbd86: sub r10, rdi
    r10 = v4021;

    // 0x1814dbd9e: add rsi, r11
    rsi = v4039;

    // 0x1814dbda1: add rsi, rdi
    rsi = v4058;

    // 0x1814dbda8: add rsi, r10
    rsi = v4066;

    // 0x1814dbde7: add r9, rsi
    r9 = v4101;

    // 0x1814dbe1b: sub rsi, rdi
    rsi = v4187;

    // 0x1814dbe2e: add r9, rdi
    r9 = v4213;

    // 0x1814dbe35: add r9, r10
    r9 = v4221;

    // 0x1814dbe66: add rsi, rdi
    rsi = v4243;

    // 0x1814dbea2: sub rdi, r10
    rdi = v4340;

    // 0x1814dbeb2: add r10, rsi
    r10 = v4281;

    // 0x1814dbecb: add rsi, r11
    rsi = v4376;

    // 0x1814dbf0a: add rsi, rdi
    rsi = v4422;

    // 0x1814dbf3e: sub rdi, r9
    rdi = v4508;

    // 0x1814dbf4e: add rsi, rcx
    rsi = t1;

    // 0x1814dbf51: add rsi, r9
    rsi = v4534;

    // 0x1814dbf58: add rsi, r10
    rsi = v4542;

    // 0x1814dbf5b: mov rax, qword ptr [rcx]
    rax = v3689;

    // 0x1814dbf7b: mov rdi, r15
    rdi = v4577;

    // 0x1814dbf7e: xor rdi, rsi
    rdi = v4579;

    // 0x1814dbf85: mov rcx, rdi
    rcx = v4590;

    // 0x1814dbf8c: mov r8, rdi
    r8 = v4590;

    // 0x1814dbfa7: mov rdi, r15
    rdi = v4577;

    // 0x1814dbfaa: xor rdi, rsi
    rdi = v4630;

    // 0x1814dbfb1: mov rcx, rdi
    rcx = v4641;

    // 0x1814dbfb8: mov r11, rdi
    r11 = v4641;

    // 0x1814dbfcc: mov r10, r15
    r10 = v4577;

    // 0x1814dbfcf: xor r10, r9
    r10 = v4670;

    // 0x1814dbfd6: mov rcx, r10
    rcx = v4681;

    // 0x1814dbfdd: mov rbx, r10
    rbx = v4681;

    // 0x1814dbfe4: shr rbx, cl
    rbx = v4696;

    // 0x1814dc02d: mov r9, r15
    r9 = v4577;

    // 0x1814dc030: xor r9, rdi
    r9 = v4786;

    // 0x1814dc037: mov rcx, r9
    rcx = v4797;

    // 0x1814dc03e: mov rbx, r9
    rbx = v4797;

    // 0x1814dc072: mov r9, r15
    r9 = v4577;

    // 0x1814dc075: xor r9, rdi
    r9 = v4865;

    // 0x1814dc07c: mov rcx, r9
    rcx = v4876;

    // 0x1814dc083: mov rbx, r9
    rbx = v4876;

    // 0x1814dc0bf: mov rdi, r14
    rdi = v2902;

    // 0x1814dc0c2: xor rdi, rsi
    rdi = v4963;

    // 0x1814dc0c9: mov rcx, rdi
    rcx = v4974;

    // 0x1814dc0d0: mov rbx, rdi
    rbx = v4974;

    // 0x1814dc0e4: mov r11, r14
    r11 = v2902;

    // 0x1814dc0e7: xor r11, r9
    r11 = v5003;

    // 0x1814dc0ee: mov rcx, r11
    rcx = v5014;

    // 0x1814dc0f5: mov r13, r11
    r13 = v5014;

    // 0x1814dc0fc: shr r13, cl
    r13 = v5029;

    // 0x1814dc11d: mov r13, rcx
    r13 = v5074;

    // 0x1814dc12f: mov rdi, r14
    rdi = v2902;

    // 0x1814dc132: xor rdi, rsi
    rdi = v5094;

    // 0x1814dc139: mov rcx, rdi
    rcx = v5105;

    // 0x1814dc140: mov r9, rdi
    r9 = v5105;

    // 0x1814dc161: mov rsi, rcx
    rsi = v5154;

    // 0x1814dc191: sub r11, r10
    r11 = v5218;

    // 0x1814dc198: mov rcx, r13
    rcx = v5081;

    // 0x1814dc1ac: mov r9, r14
    r9 = v2902;

    // 0x1814dc1af: xor r9, rdi
    r9 = v5243;

    // 0x1814dc1b6: mov rcx, r9
    rcx = v5254;

    // 0x1814dc1bd: mov r13, r9
    r13 = v5254;

    // 0x1814dc1f4: mov rax, rsi
    rax = v5334;

    // 0x1814dc209: xor r14, rdx
    r14 = v5354;

    // 0x1814dc210: mov rcx, r14
    rcx = v5363;

    // 0x1814dc217: mov rsi, r14
    rsi = v5363;

    // 0x1814dc22b: add r11, r10
    r11 = v5194;

    // 0x1814dc22e: sub rsi, r11
    rsi = v5403;

    // 0x1814dc24c: mov rsi, qword ptr [rsp + 0x20]
    rsi = v4562;

    // 0x1814dc251: mov rdx, rsi
    rdx = v5442;

    // 0x1814dc25b: mov rcx, rdx
    rcx = v5453;

    // 0x1814dc262: mov r13, rdx
    r13 = v5453;

    // 0x1814dc26c: add r10, r11
    r10 = v5410;

    // 0x1814dc280: mov rdx, rsi
    rdx = v5442;

    // 0x1814dc283: mov rdi, rsi
    rdi = v5442;

    // 0x1814dc28d: mov rcx, rdx
    rcx = v5514;

    // 0x1814dc294: mov rsi, rdx
    rsi = v5514;

    // 0x1814dc2b5: mov r9, rax
    r9 = v5563;

    // 0x1814dc2c7: mov rdx, rdi
    rdx = v5505;

    // 0x1814dc2ca: mov r8, rdi
    r8 = v5505;

    // 0x1814dc2d4: mov rcx, rdx
    rcx = v5596;

    // 0x1814dc2db: mov rsi, rdx
    rsi = v5596;

    // 0x1814dc312: mov rdi, rbp
    rdi = v3059;

    // 0x1814dc322: sub rbp, r10
    rbp = v5698;

    // 0x1814dc331: mov rax, r9
    rax = v5570;

    // 0x1814dc344: mov r9, r8
    r9 = v5587;

    // 0x1814dc347: mov r14, r8
    r14 = v5587;

    // 0x1814dc351: mov rcx, r9
    rcx = v5749;

    // 0x1814dc358: mov rsi, r9
    rsi = v5749;

    // 0x1814dc381: mov rdi, rcx
    rdi = v5819;

    // 0x1814dc395: mov rcx, r14
    rcx = v5832;

    // 0x1814dc39c: mov rdx, r14
    rdx = v5832;

    // 0x1814dc3ab: mov rax, rdi
    rax = v5863;

    // 0x1814dc3bd: sub rdx, r10
    rdx = v5894;

    // 0x1814dc3c0: sub rdx, rbp
    rdx = v5901;

    // 0x1814dc3cd: mov r11, r15
    r11 = v4577;

    // 0x1814dc3d0: mov r14, r15
    r14 = v4577;

    // 0x1814dc3d3: xor r14, rsi
    r14 = v5917;

    // 0x1814dc3da: mov rcx, r14
    rcx = v5930;

    // 0x1814dc3e1: mov rdi, r14
    rdi = v5930;

    // 0x1814dc409: mov r14, r15
    r14 = v4577;

    // 0x1814dc40c: xor r14, rdx
    r14 = v5980;

    // 0x1814dc413: mov rcx, r14
    rcx = v5991;

    // 0x1814dc41a: mov rsi, r14
    rsi = v5991;

    // 0x1814dc445: xor r15, rdx
    r15 = v6047;

    // 0x1814dc44c: mov rcx, r15
    rcx = v6056;

    // 0x1814dc453: mov rsi, r15
    rsi = v6056;

    // 0x1814dc47b: mov r9, qword ptr [rsp + 8]
    r9 = v3300;

    // 0x1814dc483: mov rsi, rbp
    rsi = v5721;

    // 0x1814dc486: add rsi, r13
    rsi = v6112;

    // 0x1814dc489: add rsi, r10
    rsi = v5482;

    // 0x1814dc496: sub r8, rsi
    r8 = v6145;

    // 0x1814dc4b7: mov rdx, r11
    rdx = v5919;

    // 0x1814dc4ba: xor rdx, r14
    rdx = v6181;

    // 0x1814dc4c1: mov rcx, rdx
    rcx = v6192;

    // 0x1814dc4c8: mov rax, rdx
    rax = v6192;

    // 0x1814dc4f7: mov r9, rdx
    r9 = v6267;

    // 0x1814dc504: mov rdx, r11
    rdx = v5919;

    // 0x1814dc507: xor rdx, rax
    rdx = v6276;

    // 0x1814dc50e: mov rcx, rdx
    rcx = v6287;

    // 0x1814dc515: mov r15, rdx
    r15 = v6287;

    // 0x1814dc529: sub r15, r10
    r15 = v6327;

    // 0x1814dc52c: sub r15, rbp
    r15 = v6334;

    // 0x1814dc52f: sub r15, r13
    r15 = v6342;

    // 0x1814dc532: sub r15, r8
    r15 = v6350;

    // 0x1814dc542: add rsi, qword ptr [rsp + 0x28]
    rsi = v2790;

    // 0x1814dc547: add rsi, r8
    rsi = v6376;

    // 0x1814dc557: mov r10, r9
    r10 = v6274;

    // 0x1814dc563: add rcx, rax
    rcx = v6394;

    // 0x1814dc566: mov r14, rcx
    r14 = v6419;

    // 0x1814dc573: mov r8, qword ptr [rsp + 0xe8]
    r8 = v2803;

    // 0x1814dc57b: sub r8, r11
    r8 = v6447;

    // 0x1814dc5a5: mov r9, qword ptr [rsp + 0x60]
    r9 = v5310;

    // 0x1814dc5e5: mov rdx, r8
    rdx = v6449;

    // 0x1814dc5ec: add rdx, r11
    rdx = v5919;

    // 0x1814dc5ef: mov rax, qword ptr [rsp + 0x10]
    rax = v2673;

    // 0x1814dc5fb: mov rdx, qword ptr [rsp + 0x100]
    rdx = v2818;

    // 0x1814dc603: mov rsi, qword ptr [rsp + 0xf8]
    rsi = v2861;

    // 0x1814dc60b: sub rdx, rsi
    rdx = t2;

    // 0x1814dc612: add rdx, rsi
    rdx = v6630;

    // 0x1814dc619: mov rsi, qword ptr [rsp + 0x108]
    rsi = v2831;

    // 0x1814dc621: sub rsi, qword ptr [rsp + 0xa0]
    rsi = t3;

    // 0x1814dc633: add rdx, rsi
    rdx = t4;

    // 0x1814dc640: mov r8, qword ptr [rsp + 0x90]
    r8 = v5176;

    // 0x1814dc656: add r14, r9
    r14 = v6691;

    // 0x1814dc659: mov rax, qword ptr [rsp + 0x88]
    rax = v5200;

    // 0x1814dc665: sub r9, r14
    r9 = v6687;

    // 0x1814dc672: add r11, r9
    r11 = v6715;

    // 0x1814dc675: mov rdi, qword ptr [rsp + 0x80]
    rdi = v5334;

    // 0x1814dc681: or rdi, rax
    rdi = v6701;

    // 0x1814dc684: sub r9, r11
    r9 = v6707;

    // 0x1814dc691: add rbx, r9
    rbx = v6746;

    // 0x1814dc694: mov rax, qword ptr [rsp + 0x78]
    rax = v5708;

    // 0x1814dc69d: sub r9, rbx
    r9 = v6738;

    // 0x1814dc6aa: add r15, r9
    r15 = v6770;

    // 0x1814dc6ad: mov r13, qword ptr [rsp + 0x48]
    r13 = v5863;

    // 0x1814dc6b6: or r13, rax
    r13 = v6756;

    // 0x1814dc6cb: mov rax, qword ptr [rsp + 0xc0]
    rax = v3891;

    // 0x1814dc6d3: sub rax, r8
    rax = v6803;

    // 0x1814dc6da: add rax, r8
    rax = v6799;

    // 0x1814dc6dd: mov r8, qword ptr [rsp + 0xc8]
    r8 = v3929;

    // 0x1814dc6e5: sub r8, rax
    r8 = v6825;

    // 0x1814dc6e8: mov rcx, qword ptr [rsp + 0xb8]
    rcx = v3980;

    // 0x1814dc6f0: sub rcx, rax
    rcx = v6835;

    // 0x1814dc6f3: sub rdx, rax
    rdx = v6675;

    // 0x1814dc6f6: add rax, qword ptr [rsp + 0xb0]
    rax = v4039;

    // 0x1814dc702: sub rcx, r8
    rcx = v6837;

    // 0x1814dc705: sub rdx, r8
    rdx = v6845;

    // 0x1814dc708: add rax, r8
    rax = v6853;

    // 0x1814dc70b: mov rsi, qword ptr [rsp + 0x50]
    rsi = v6155;

    // 0x1814dc714: sub rdx, rcx
    rdx = v6873;

    // 0x1814dc717: add rax, rcx
    rax = v6881;

    // 0x1814dc71a: mov rbp, qword ptr [rsp + 0x30]
    rbp = v6274;

    // 0x1814dc723: add rax, rdx
    rax = v6903;

    // 0x1814dc726: mov rcx, qword ptr [rsp + 0x10]
    rcx = v2673;

    // 0x1814dc732: mov rdx, qword ptr [rsp + 0x110]
    rdx = v2846;

    // 0x1814dc73a: mov rax, qword ptr [rsp + 0x20]
    rax = v4562;

    // 0x1814dc73f: sub rdx, rax
    rdx = t5;

    // 0x1814dc746: add rdx, rax
    rdx = v6940;

    // 0x1814dc75a: mov rcx, qword ptr [rsp + 0x58]
    rcx = v2900;

    // 0x1814dc78d: mov r8, qword ptr [rsp + 0xf0]
    r8 = v3570;

    // 0x1814dc795: sub r8, rdx
    r8 = v7016;

    // 0x1814dc7af: sub rdi, rax
    rdi = v7047;

    // 0x1814dc7bf: add r8, qword ptr [rsp + 0x118]
    r8 = v7018;

    // 0x1814dc7cb: sub r8, rax
    r8 = v7073;

    // 0x1814dc7ce: sub r8, r12
    r8 = v7085;

    // 0x1814dc7de: add rdx, qword ptr [rsp + 0xe0]
    rdx = v3650;

    // 0x1814dc7e6: add rdx, rax
    rdx = v7111;

    // 0x1814dc7e9: add rdx, r12
    rdx = v7119;

    // 0x1814dc7f0: add rdx, rdi
    rdx = v7127;

    // 0x1814dc7f3: mov r12, qword ptr [rsp + 0x10]
    r12 = v2673;

    // 0x1814dc81f: sub r9, r15
    r9 = v6762;

    // 0x1814dc82c: add rax, r9
    rax = v7197;

    // 0x1814dc833: sub r9, rax
    r9 = v7189;

    // 0x1814dc840: add rdx, r9
    rdx = v7219;

    // 0x1814dc847: add r10, qword ptr [rsp + 0xd0]
    r10 = v2816;

    // 0x1814dc84f: add r10, r14
    r10 = v7233;

    // 0x1814dc852: add r10, r11
    r10 = v7241;

    // 0x1814dc855: add r10, rbx
    r10 = v7249;

    // 0x1814dc858: add r10, r15
    r10 = v7257;

    // 0x1814dc85b: add r10, rax
    r10 = v7265;

    // 0x1814dc85e: add r10, rdx
    r10 = v7273;

    // 0x1814dc87a: pop rbp
    rbp = v2057;

    // 0x1803e5733: mov rsp, r12
    rsp = v7147;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6596;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6644;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6917;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6954;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v7139;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7349;

    // 0x18014a178: mov rax, rcx
    rax = v7347;

    // 0x18014a185: mov rsi, rcx
    rsi = v7347;

    // 0x18014a188: imul rsi, r11
    rsi = t6;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7455;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t7;

    // 0x18014a193: mov rcx, rsi
    rcx = v7455;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t8;

    // 0x18014a19a: shr rdx, cl
    rdx = t9;

    // 0x18014a19d: xor rdx, rsi
    rdx = t10;

    // 0x18014a1a0: imul rdx, r11
    rdx = t11;

    // 0x18014a1a4: xor rdx, rax
    rdx = t12;

    // 0x18014a1b1: imul rax, rdx
    rax = t13;

    // 0x18014a1bf: xor rcx, rax
    rcx = t14;

    // 0x18014a1d1: imul rdx, rax
    rdx = t15;

    // 0x18014a1df: xor rsi, rdx
    rsi = t16;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7510;

    // 0x18014a1ea: mov rax, r11
    rax = v7540;

    // 0x18014a1ed: mul r10
    rax = t17;
    rdx = t18;

    // 0x18014a1f0: div r8
    rax = t19;
    rdx = t20;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t21;
    *(uint8_t*)0x7fff001fee4e = t22;
    *(uint8_t*)0x7fff001fee4d = t23;
    *(uint8_t*)0x7fff001fee4c = t24;
    *(uint8_t*)0x7fff001fee4b = t25;
    *(uint8_t*)0x7fff001fee4a = t26;
    *(uint8_t*)0x7fff001fee49 = t27;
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
    *(uint8_t*)0x7fff001fee7f = t28;
    *(uint8_t*)0x7fff001fee7e = t29;
    *(uint8_t*)0x7fff001fee7d = t30;
    *(uint8_t*)0x7fff001fee7c = t31;
    *(uint8_t*)0x7fff001fee7b = t32;
    *(uint8_t*)0x7fff001fee7a = t33;
    *(uint8_t*)0x7fff001fee79 = t34;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t35;
    *(uint8_t*)0x7fff001fee26 = t36;
    *(uint8_t*)0x7fff001fee25 = t37;
    *(uint8_t*)0x7fff001fee24 = t38;
    *(uint8_t*)0x7fff001fee23 = t39;
    *(uint8_t*)0x7fff001fee22 = t40;
    *(uint8_t*)0x7fff001fee21 = t41;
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
    *(uint8_t*)0x7fff001feebf = t42;
    *(uint8_t*)0x7fff001feebe = t43;
    *(uint8_t*)0x7fff001feebd = t44;
    *(uint8_t*)0x7fff001feebc = t45;
    *(uint8_t*)0x7fff001feebb = t46;
    *(uint8_t*)0x7fff001feeba = t47;
    *(uint8_t*)0x7fff001feeb9 = t48;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t49;
    *(uint8_t*)0x7fff001feec6 = t50;
    *(uint8_t*)0x7fff001feec5 = t51;
    *(uint8_t*)0x7fff001feec4 = t52;
    *(uint8_t*)0x7fff001feec3 = t53;
    *(uint8_t*)0x7fff001feec2 = t54;
    *(uint8_t*)0x7fff001feec1 = t55;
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
    *(uint8_t*)0x7fff001feee7 = t56;
    *(uint8_t*)0x7fff001feee6 = t57;
    *(uint8_t*)0x7fff001feee5 = t58;
    *(uint8_t*)0x7fff001feee4 = t59;
    *(uint8_t*)0x7fff001feee3 = t60;
    *(uint8_t*)0x7fff001feee2 = t61;
    *(uint8_t*)0x7fff001feee1 = t62;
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
    *(uint8_t*)0x7fff001feeff = t63;
    *(uint8_t*)0x7fff001feefe = t64;
    *(uint8_t*)0x7fff001feefd = t65;
    *(uint8_t*)0x7fff001feefc = t66;
    *(uint8_t*)0x7fff001feefb = t67;
    *(uint8_t*)0x7fff001feefa = t68;
    *(uint8_t*)0x7fff001feef9 = t69;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t70;
    *(uint8_t*)0x7fff001fef0e = t71;
    *(uint8_t*)0x7fff001fef0d = t72;
    *(uint8_t*)0x7fff001fef0c = t73;
    *(uint8_t*)0x7fff001fef0b = t74;
    *(uint8_t*)0x7fff001fef0a = t75;
    *(uint8_t*)0x7fff001fef09 = t76;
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
    *(uint8_t*)0x7fff001fef37 = t77;
    *(uint8_t*)0x7fff001fef36 = t78;
    *(uint8_t*)0x7fff001fef35 = t79;
    *(uint8_t*)0x7fff001fef34 = t80;
    *(uint8_t*)0x7fff001fef33 = t81;
    *(uint8_t*)0x7fff001fef32 = t82;
    *(uint8_t*)0x7fff001fef31 = t83;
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
    *(uint8_t*)0x7fff001fef67 = t84;
    *(uint8_t*)0x7fff001fef66 = t85;
    *(uint8_t*)0x7fff001fef65 = t86;
    *(uint8_t*)0x7fff001fef64 = t87;
    *(uint8_t*)0x7fff001fef63 = t88;
    *(uint8_t*)0x7fff001fef62 = t89;
    *(uint8_t*)0x7fff001fef61 = t90;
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
    *(uint8_t*)0x7fff001fef7f = t91;
    *(uint8_t*)0x7fff001fef7e = t92;
    *(uint8_t*)0x7fff001fef7d = t93;
    *(uint8_t*)0x7fff001fef7c = t94;
    *(uint8_t*)0x7fff001fef7b = t95;
    *(uint8_t*)0x7fff001fef7a = t96;
    *(uint8_t*)0x7fff001fef79 = t97;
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
    *(uint8_t*)0x7fff001fefbf = t98;
    *(uint8_t*)0x7fff001fefbe = t99;
    *(uint8_t*)0x7fff001fefbd = t100;
    *(uint8_t*)0x7fff001fefbc = t101;
    *(uint8_t*)0x7fff001fefbb = t102;
    *(uint8_t*)0x7fff001fefba = t103;
    *(uint8_t*)0x7fff001fefb9 = t104;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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

    // 0x1803c4146: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181017c98: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181017ca9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1814db92c: push rbp
    *(uint8_t*)0x7fff001fee37 = t98;
    *(uint8_t*)0x7fff001fee36 = t99;
    *(uint8_t*)0x7fff001fee35 = t100;
    *(uint8_t*)0x7fff001fee34 = t101;
    *(uint8_t*)0x7fff001fee33 = t102;
    *(uint8_t*)0x7fff001fee32 = t103;
    *(uint8_t*)0x7fff001fee31 = t104;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814db938: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fed3f = 0x14;
    *(uint8_t*)0x7fff001fed3e = 0x79;
    *(uint8_t*)0x7fff001fed3d = 0x18;
    *(uint8_t*)0x7fff001fed3c = 0x3e;
    *(uint8_t*)0x7fff001fed3b = 0x12;
    *(uint8_t*)0x7fff001fed3a = 0x75;
    *(uint8_t*)0x7fff001fed39 = 0x89;
    *(uint64_t*)0x7fff001fed38 = v2790;

    // 0x1814db942: mov qword ptr [rsp + 0xe8], rax
    *(uint8_t*)0x7fff001fedff = t105;
    *(uint8_t*)0x7fff001fedfe = t106;
    *(uint8_t*)0x7fff001fedfd = t107;
    *(uint8_t*)0x7fff001fedfc = t108;
    *(uint8_t*)0x7fff001fedfb = t109;
    *(uint8_t*)0x7fff001fedfa = t110;
    *(uint8_t*)0x7fff001fedf9 = t111;
    *(uint64_t*)0x7fff001fedf8 = v2803;

    // 0x1814db954: mov qword ptr [rsp + 0x100], rax
    *(uint8_t*)0x7fff001fee17 = t112;
    *(uint8_t*)0x7fff001fee16 = t113;
    *(uint8_t*)0x7fff001fee15 = t114;
    *(uint8_t*)0x7fff001fee14 = t115;
    *(uint8_t*)0x7fff001fee13 = t116;
    *(uint8_t*)0x7fff001fee12 = t117;
    *(uint8_t*)0x7fff001fee11 = t118;
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x1814db964: mov qword ptr [rsp + 0x108], rax
    *(uint8_t*)0x7fff001fee1f = t119;
    *(uint8_t*)0x7fff001fee1e = t120;
    *(uint8_t*)0x7fff001fee1d = t121;
    *(uint8_t*)0x7fff001fee1c = t122;
    *(uint8_t*)0x7fff001fee1b = t123;
    *(uint8_t*)0x7fff001fee1a = t124;
    *(uint8_t*)0x7fff001fee19 = t125;
    *(uint64_t*)0x7fff001fee18 = v2831;

    // 0x1814db97c: mov qword ptr [rsp + 0x110], rax
    *(uint8_t*)0x7fff001fee27 = t126;
    *(uint8_t*)0x7fff001fee26 = t127;
    *(uint8_t*)0x7fff001fee25 = t128;
    *(uint8_t*)0x7fff001fee24 = t129;
    *(uint8_t*)0x7fff001fee23 = t130;
    *(uint8_t*)0x7fff001fee22 = t131;
    *(uint8_t*)0x7fff001fee21 = t132;
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x1814db994: mov qword ptr [rsp + 0xf8], rcx
    *(uint8_t*)0x7fff001fee0f = t133;
    *(uint8_t*)0x7fff001fee0e = t134;
    *(uint8_t*)0x7fff001fee0d = t135;
    *(uint8_t*)0x7fff001fee0c = t136;
    *(uint8_t*)0x7fff001fee0b = t137;
    *(uint8_t*)0x7fff001fee0a = t138;
    *(uint8_t*)0x7fff001fee09 = t139;
    *(uint64_t*)0x7fff001fee08 = v2861;

    // 0x1814db9a4: mov qword ptr [rsp + 0x118], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2874;

    // 0x1814db9b4: mov qword ptr [rsp + 0x10], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1814db9da: cmp esi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814db9f6: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814dba24: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xc50356345516cddd;

    // 0x1814dba27: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fed17 = 0x1;

    // 0x1814dba38: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xc50356345516cdde;

    // 0x1814dba4f: cmp r9d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814dba6c: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814dbaa1: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x6416a036f4565e3d;

    // 0x1814dbaa4: setb byte ptr [rsp + 6]
    *(uint8_t*)0x7fff001fed16 = 0x1;

    // 0x1814dbab6: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x6416a036f4565e3e;

    // 0x1814dbad8: cmp r9, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814dbb0e: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xf770f5cdb41deb59;

    // 0x1814dbb11: setb byte ptr [rsp + 5]
    *(uint8_t*)0x7fff001fed15 = 0x1;

    // 0x1814dbb22: cmp r12, r10
    *(bytes<0>*)<sym> = 0xf770f5cdb41deb5a;

    // 0x1814dbba7: mov qword ptr [rsi + r9], r11
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x33;
    *(uint8_t*)0x19 = 0x11;
    *(uint64_t*)0x18 = v3479;

    // 0x1814dbbf8: mov qword ptr [rsp + 0xd8], r11
    *(uint8_t*)0x7fff001fedef = 0x6e;
    *(uint8_t*)0x7fff001fedee = 0x48;
    *(uint8_t*)0x7fff001feded = 0x43;
    *(uint8_t*)0x7fff001fedec = 0x8;
    *(uint8_t*)0x7fff001fedeb = 0x30;
    *(uint8_t*)0x7fff001fedea = 0x9d;
    *(uint8_t*)0x7fff001fede9 = 0xa8;
    *(uint64_t*)0x7fff001fede8 = v3524;

    // 0x1814dbc03: mov qword ptr [rsp + 0xf0], r10
    *(uint8_t*)0x7fff001fee07 = 0x91;
    *(uint8_t*)0x7fff001fee06 = 0xb7;
    *(uint8_t*)0x7fff001fee05 = 0xbc;
    *(uint8_t*)0x7fff001fee04 = 0xf7;
    *(uint8_t*)0x7fff001fee03 = 0xcf;
    *(uint8_t*)0x7fff001fee02 = 0x62;
    *(uint8_t*)0x7fff001fee01 = 0x57;
    *(uint64_t*)0x7fff001fee00 = v3570;

    // 0x1814dbc46: mov qword ptr [rsp + 0xe0], r11
    *(uint8_t*)0x7fff001fedf7 = 0x6;
    *(uint8_t*)0x7fff001fedf6 = 0xd4;
    *(uint8_t*)0x7fff001fedf5 = 0x8;
    *(uint8_t*)0x7fff001fedf4 = 0x7e;
    *(uint8_t*)0x7fff001fedf3 = 0x59;
    *(uint8_t*)0x7fff001fedf2 = 0xb9;
    *(uint8_t*)0x7fff001fedf1 = 0xfd;
    *(uint64_t*)0x7fff001fedf0 = v3650;

    // 0x1814dbc5b: mov qword ptr [rdi], rsi
    *(uint8_t*)0x7 = 0x6;
    *(uint8_t*)0x6 = 0xd4;
    *(uint8_t*)0x5 = 0x8;
    *(uint8_t*)0x4 = 0x7e;
    *(uint8_t*)0x3 = 0x59;
    *(uint8_t*)0x2 = 0xb9;
    *(uint8_t*)0x1 = 0xfd;
    *(uint64_t*)0x0 = v3689;

    // 0x1814dbcd0: mov qword ptr [rsp + 0xd0], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x7f;
    *(uint8_t*)0x7fff001fede2 = 0xff;
    *(uint8_t*)0x7fff001fede1 = 0xb6;
    *(uint64_t*)0x7fff001fede0 = v2816;

    // 0x1814dbd12: mov qword ptr [rsp + 0xc0], rdi
    *(uint8_t*)0x7fff001fedd7 = 0xf;
    *(uint8_t*)0x7fff001fedd6 = 0x14;
    *(uint8_t*)0x7fff001fedd5 = 0x1a;
    *(uint8_t*)0x7fff001fedd4 = 0x99;
    *(uint8_t*)0x7fff001fedd3 = 0xb8;
    *(uint8_t*)0x7fff001fedd2 = 0x77;
    *(uint8_t*)0x7fff001fedd1 = 0x5b;
    *(uint64_t*)0x7fff001fedd0 = v3891;

    // 0x1814dbd37: mov qword ptr [rsp + 0xc8], r10
    *(uint8_t*)0x7fff001feddf = 0x28;
    *(uint8_t*)0x7fff001fedde = 0xac;
    *(uint8_t*)0x7fff001feddd = 0x56;
    *(uint8_t*)0x7fff001feddc = 0x64;
    *(uint8_t*)0x7fff001feddb = 0x30;
    *(uint8_t*)0x7fff001fedda = 0x86;
    *(uint8_t*)0x7fff001fedd9 = 0x9e;
    *(uint64_t*)0x7fff001fedd8 = v3929;

    // 0x1814dbd52: mov qword ptr [rsp + 0xa0], r11
    *(uint8_t*)0x7fff001fedb7 = 0xf5;
    *(uint8_t*)0x7fff001fedb6 = 0xf6;
    *(uint8_t*)0x7fff001fedb5 = 0xf2;
    *(uint8_t*)0x7fff001fedb4 = 0x66;
    *(uint8_t*)0x7fff001fedb3 = 0xdf;
    *(uint8_t*)0x7fff001fedb2 = 0x55;
    *(uint8_t*)0x7fff001fedb1 = 0xea;
    *(uint64_t*)0x7fff001fedb0 = v3887;

    // 0x1814dbd67: mov qword ptr [rsp + 0xb8], r11
    *(uint8_t*)0x7fff001fedcf = 0xca;
    *(uint8_t*)0x7fff001fedce = 0x6f;
    *(uint8_t*)0x7fff001fedcd = 0x65;
    *(uint8_t*)0x7fff001fedcc = 0xc6;
    *(uint8_t*)0x7fff001fedcb = 0x72;
    *(uint8_t*)0x7fff001fedca = 0x50;
    *(uint8_t*)0x7fff001fedc9 = 0x2f;
    *(uint64_t*)0x7fff001fedc8 = v3980;

    // 0x1814dbd96: mov qword ptr [rsp + 0xb0], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x79;
    *(uint8_t*)0x7fff001fedc2 = 0xb;
    *(uint8_t*)0x7fff001fedc1 = 0xf8;
    *(uint64_t*)0x7fff001fedc0 = v4039;

    // 0x1814dbdb5: mov qword ptr [rdi + r9], rsi
    *(uint8_t*)0x180320aaf = 0x0;
    *(uint8_t*)0x180320aae = 0x0;
    *(uint8_t*)0x180320aad = 0x0;
    *(uint8_t*)0x180320aac = 0x0;
    *(uint8_t*)0x180320aab = 0x79;
    *(uint8_t*)0x180320aaa = 0xb;
    *(uint8_t*)0x180320aa9 = 0xf8;
    *(uint64_t*)0x180320aa8 = v4078;

    // 0x1814dbe76: mov qword ptr [rsp + 0xa8], rdi
    *(uint8_t*)0x7fff001fedbf = 0x75;
    *(uint8_t*)0x7fff001fedbe = 0x56;
    *(uint8_t*)0x7fff001fedbd = 0x7;
    *(uint8_t*)0x7fff001fedbc = 0x9e;
    *(uint8_t*)0x7fff001fedbb = 0xb5;
    *(uint8_t*)0x7fff001fedba = 0x8e;
    *(uint8_t*)0x7fff001fedb9 = 0x54;
    *(uint64_t*)0x7fff001fedb8 = v4291;

    // 0x1814dbec6: mov qword ptr [rsp + 8], r13
    *(uint64_t*)0x7fff001fed18 = v3300;

    // 0x1814dbed8: mov qword ptr [rdi + r9], rsi
    *(uint8_t*)0x180320ab7 = 0x0;
    *(uint8_t*)0x180320ab6 = 0x0;
    *(uint8_t*)0x180320ab5 = 0x0;
    *(uint8_t*)0x180320ab4 = 0x0;
    *(uint8_t*)0x180320ab3 = 0x2f;
    *(uint8_t*)0x180320ab2 = 0x20;
    *(uint8_t*)0x180320ab1 = 0x5f;
    *(uint64_t*)0x180320ab0 = v4399;

    // 0x1814dbf5e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fed37 = 0x6;
    *(uint8_t*)0x7fff001fed36 = 0xd4;
    *(uint8_t*)0x7fff001fed35 = 0x8;
    *(uint8_t*)0x7fff001fed34 = 0x7e;
    *(uint8_t*)0x7fff001fed33 = 0x59;
    *(uint8_t*)0x7fff001fed32 = 0xb9;
    *(uint8_t*)0x7fff001fed31 = 0xfd;
    *(uint64_t*)0x7fff001fed30 = v4562;

    // 0x1814dbff8: mov qword ptr [rsp + 0x98], r8
    *(uint8_t*)0x7fff001fedaf = 0xb8;
    *(uint8_t*)0x7fff001fedae = 0x7e;
    *(uint8_t*)0x7fff001fedad = 0x49;
    *(uint8_t*)0x7fff001fedac = 0x2d;
    *(uint8_t*)0x7fff001fedab = 0x99;
    *(uint8_t*)0x7fff001fedaa = 0x3c;
    *(uint8_t*)0x7fff001feda9 = 0x3b;
    *(uint64_t*)0x7fff001feda8 = v4732;

    // 0x1814dc01c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x8b334ba552e8b338;

    // 0x1814dc05e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbc18014e6c32fad4;

    // 0x1814dc090: mov dword ptr [rsp + 0x1c], r8d
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x1814dc0ab: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7981c785ae68ae65;

    // 0x1814dc0b1: mov dword ptr [rsp + 0x18], eax
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x1814dc120: mov qword ptr [rsp + 0x68], rcx
    *(uint8_t*)0x7fff001fed7f = 0xb9;
    *(uint8_t*)0x7fff001fed7e = 0x22;
    *(uint8_t*)0x7fff001fed7d = 0xba;
    *(uint8_t*)0x7fff001fed7c = 0x39;
    *(uint8_t*)0x7fff001fed7b = 0x9c;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x59;
    *(uint64_t*)0x7fff001fed78 = v5074;

    // 0x1814dc164: mov qword ptr [rsp + 0x70], rcx
    *(uint8_t*)0x7fff001fed87 = 0x30;
    *(uint8_t*)0x7fff001fed86 = 0x5e;
    *(uint8_t*)0x7fff001fed85 = 0x8e;
    *(uint8_t*)0x7fff001fed84 = 0x8c;
    *(uint8_t*)0x7fff001fed83 = 0x54;
    *(uint8_t*)0x7fff001fed82 = 0x7a;
    *(uint8_t*)0x7fff001fed81 = 0xf8;
    *(uint64_t*)0x7fff001fed80 = v5154;

    // 0x1814dc16e: mov qword ptr [rsp + 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5176;

    // 0x1814dc17f: mov qword ptr [rsp + 0x88], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5200;

    // 0x1814dc1e1: mov qword ptr [rsp + 0x60], rax
    *(uint8_t*)0x7fff001fed77 = 0xf1;
    *(uint8_t*)0x7fff001fed76 = 0xbf;
    *(uint8_t*)0x7fff001fed75 = 0xc0;
    *(uint8_t*)0x7fff001fed74 = 0x91;
    *(uint8_t*)0x7fff001fed73 = 0xe9;
    *(uint8_t*)0x7fff001fed72 = 0x8b;
    *(uint8_t*)0x7fff001fed71 = 0x72;
    *(uint64_t*)0x7fff001fed70 = v5310;

    // 0x1814dc1f7: mov qword ptr [rsp + 0x80], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5334;

    // 0x1814dc2b8: mov qword ptr [rsp + 0x40], rax
    *(uint8_t*)0x7fff001fed57 = 0xa7;
    *(uint8_t*)0x7fff001fed56 = 0x6f;
    *(uint8_t*)0x7fff001fed55 = 0x69;
    *(uint8_t*)0x7fff001fed54 = 0xbf;
    *(uint8_t*)0x7fff001fed53 = 0x1c;
    *(uint8_t*)0x7fff001fed52 = 0x58;
    *(uint8_t*)0x7fff001fed51 = 0x7e;
    *(uint64_t*)0x7fff001fed50 = v5563;

    // 0x1814dc2fc: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001fed4f = 0xed;
    *(uint8_t*)0x7fff001fed4e = 0x94;
    *(uint8_t*)0x7fff001fed4d = 0x33;
    *(uint8_t*)0x7fff001fed4c = 0x60;
    *(uint8_t*)0x7fff001fed4b = 0x41;
    *(uint8_t*)0x7fff001fed4a = 0x53;
    *(uint8_t*)0x7fff001fed49 = 0x98;
    *(uint64_t*)0x7fff001fed48 = v5645;

    // 0x1814dc306: mov byte ptr [rsp + 4], al
    *(uint8_t*)0x7fff001fed14 = 0xc;

    // 0x1814dc30d: mov qword ptr [rsp + 0x58], r12
    *(uint8_t*)0x7fff001fed6f = 0x2f;
    *(uint8_t*)0x7fff001fed6e = 0xe;
    *(uint8_t*)0x7fff001fed6d = 0x2d;
    *(uint8_t*)0x7fff001fed6c = 0x9c;
    *(uint8_t*)0x7fff001fed6b = 0x23;
    *(uint8_t*)0x7fff001fed6a = 0xd5;
    *(uint8_t*)0x7fff001fed69 = 0x51;
    *(uint64_t*)0x7fff001fed68 = v2900;

    // 0x1814dc328: mov qword ptr [rsp + 0x78], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5708;

    // 0x1814dc3ae: mov qword ptr [rsp + 0x48], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5863;

    // 0x1814dc49d: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6155;

    // 0x1814dc4eb: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4e7c42ddbbc9d79a;

    // 0x1814dc55a: mov qword ptr [rsp + 0x30], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6274;

    // 0x1814dc569: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed1f = 0x4f;
    *(uint8_t*)0x7fff001fed1e = 0x21;
    *(uint8_t*)0x7fff001fed1d = 0x54;
    *(uint8_t*)0x7fff001fed1c = 0xab;
    *(uint8_t*)0x7fff001fed1b = 0xb0;
    *(uint8_t*)0x7fff001fed1a = 0xaf;
    *(uint8_t*)0x7fff001fed19 = 0x5e;
    *(uint64_t*)0x7fff001fed18 = v6419;

    // 0x1814dc5f4: mov qword ptr [rax], r14
    *(uint8_t*)0x7fff001fee47 = 0x4f;
    *(uint8_t*)0x7fff001fee46 = 0x21;
    *(uint8_t*)0x7fff001fee45 = 0x54;
    *(uint8_t*)0x7fff001fee44 = 0xab;
    *(uint8_t*)0x7fff001fee43 = 0xb0;
    *(uint8_t*)0x7fff001fee42 = 0xaf;
    *(uint8_t*)0x7fff001fee41 = 0x5e;
    *(uint64_t*)0x7fff001fee40 = v6427;

    // 0x1814dc5f7: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6596;

    // 0x1814dc615: mov qword ptr [rax + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t140;
    *(uint8_t*)0x7fff001feebe = t141;
    *(uint8_t*)0x7fff001feebd = t142;
    *(uint8_t*)0x7fff001feebc = t143;
    *(uint8_t*)0x7fff001feebb = t144;
    *(uint8_t*)0x7fff001feeba = t145;
    *(uint8_t*)0x7fff001feeb9 = t146;
    *(uint64_t*)0x7fff001feeb8 = v6644;

    // 0x1814dc72b: mov qword ptr [rcx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x79;
    *(uint8_t*)0x7fff001feec2 = 0xb;
    *(uint8_t*)0x7fff001feec1 = 0xf8;
    *(uint64_t*)0x7fff001feec0 = v6917;

    // 0x1814dc749: mov qword ptr [rcx + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = 0x6;
    *(uint8_t*)0x7fff001fef0e = 0xd4;
    *(uint8_t*)0x7fff001fef0d = 0x8;
    *(uint8_t*)0x7fff001fef0c = 0x7e;
    *(uint8_t*)0x7fff001fef0b = 0x59;
    *(uint8_t*)0x7fff001fef0a = 0xb9;
    *(uint8_t*)0x7fff001fef09 = 0xfd;
    *(uint64_t*)0x7fff001fef08 = v6954;

    // 0x1814dc7f8: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x6;
    *(uint8_t*)0x7fff001fefb6 = 0xd4;
    *(uint8_t*)0x7fff001fefb5 = 0x8;
    *(uint8_t*)0x7fff001fefb4 = 0x7e;
    *(uint8_t*)0x7fff001fefb3 = 0x59;
    *(uint8_t*)0x7fff001fefb2 = 0xb9;
    *(uint8_t*)0x7fff001fefb1 = 0xfd;
    *(uint64_t*)0x7fff001fefb0 = v7139;

    // 0x1814dc817: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xb9;
    *(uint8_t*)0x7fff001fefde = 0x68;
    *(uint8_t*)0x7fff001fefdd = 0x6;
    *(uint8_t*)0x7fff001fefdc = 0x17;
    *(uint8_t*)0x7fff001fefdb = 0x70;
    *(uint8_t*)0x7fff001fefda = 0x19;
    *(uint8_t*)0x7fff001fefd9 = 0xa3;
    *(uint64_t*)0x7fff001fefd8 = v7170;

    // 0x1803e5736: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x57;
    *(uint64_t*)0x7fff001fee38 = 0x1803e573b;

    // 0x1803e5743: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x57;
    *(uint64_t*)0x7fff001feff8 = 0x1803e5748;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t147;
    *(uint8_t*)0x7fff001feff6 = t148;
    *(uint8_t*)0x7fff001feff5 = t149;
    *(uint8_t*)0x7fff001feff4 = t150;
    *(uint8_t*)0x7fff001feff3 = t151;
    *(uint8_t*)0x7fff001feff2 = t152;
    *(uint8_t*)0x7fff001feff1 = t153;
    *(uint64_t*)0x7fff001feff0 = v7375;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t154;
    *(uint8_t*)0x7fff001fefee = t155;
    *(uint8_t*)0x7fff001fefed = t156;
    *(uint8_t*)0x7fff001fefec = t157;
    *(uint8_t*)0x7fff001fefeb = t158;
    *(uint8_t*)0x7fff001fefea = t159;
    *(uint8_t*)0x7fff001fefe9 = t160;
    *(uint64_t*)0x7fff001fefe8 = v7333;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t161;
    *(uint8_t*)0x7fff001fefe6 = t162;
    *(uint8_t*)0x7fff001fefe5 = t163;
    *(uint8_t*)0x7fff001fefe4 = t164;
    *(uint8_t*)0x7fff001fefe3 = t165;
    *(uint8_t*)0x7fff001fefe2 = t166;
    *(uint8_t*)0x7fff001fefe1 = t167;
    *(uint64_t*)0x7fff001fefe0 = v7367;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7361;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t168;
```
