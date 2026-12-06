# Devirtualized pseudocode — chain driver_1403f37d5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f37d5` |
| seed | `0xe238c3d48de57e1f` |
| insns_emulated | `4000` |
| expected_insns | `990` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13d7551e38d25952` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 929 |
| raw mem_writes | 7043 |
| stmts after lifting | 7972 |
| constant-only writes before fold | 7372 |
| constant-only writes after fold  | 7372 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 6654 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x13d7551e38d2424a
   rcx = 0x140337488
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x140337488
   rsp = 0x7fff001feff8
   rip = 0x13d7551e38d25954
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v6497 - v6499)
    t3 = (v6499 + v6527)
    t4 = (v6539 - v6531)
    t5 = -(v6531)
    t6 = -(v6581)
    t7 = (v6833 - v6840)
    t8 = (v6850 + v6842)
    t9 = (v7305 - v7303)
   t10 = (v7315 + v7307)
   t11 = -(v7327)
   t12 = (v7327 + v7337)
   t13 = (v7368 - v7360)
   t14 = (v7352 + v7370)
   t15 = -(v7396)
   t16 = -(v7360)
   t17 = (v7492 - v6457)
   t18 = (v7502 + v7494)
   t19 = extract<63:56>(v2048)
   t20 = extract<55:48>(v2048)
   t21 = extract<47:40>(v2048)
   t22 = extract<39:32>(v2048)
   t23 = extract<31:24>(v2048)
   t24 = extract<23:16>(v2048)
   t25 = extract<15:8>(v2048)
   t26 = extract<63:56>(v2050)
   t27 = extract<55:48>(v2050)
   t28 = extract<47:40>(v2050)
   t29 = extract<39:32>(v2050)
   t30 = extract<31:24>(v2050)
   t31 = extract<23:16>(v2050)
   t32 = extract<15:8>(v2050)
   t33 = extract<63:56>(v2054)
   t34 = extract<55:48>(v2054)
   t35 = extract<47:40>(v2054)
   t36 = extract<39:32>(v2054)
   t37 = extract<31:24>(v2054)
   t38 = extract<23:16>(v2054)
   t39 = extract<15:8>(v2054)
   t40 = extract<63:56>(v2058)
   t41 = extract<55:48>(v2058)
   t42 = extract<47:40>(v2058)
   t43 = extract<39:32>(v2058)
   t44 = extract<31:24>(v2058)
   t45 = extract<23:16>(v2058)
   t46 = extract<15:8>(v2058)
   t47 = extract<63:56>(v2056)
   t48 = extract<55:48>(v2056)
   t49 = extract<47:40>(v2056)
   t50 = extract<39:32>(v2056)
   t51 = extract<31:24>(v2056)
   t52 = extract<23:16>(v2056)
   t53 = extract<15:8>(v2056)
   t54 = extract<63:56>(v2051)
   t55 = extract<55:48>(v2051)
   t56 = extract<47:40>(v2051)
   t57 = extract<39:32>(v2051)
   t58 = extract<31:24>(v2051)
   t59 = extract<23:16>(v2051)
   t60 = extract<15:8>(v2051)
   t61 = extract<63:56>(v2053)
   t62 = extract<55:48>(v2053)
   t63 = extract<47:40>(v2053)
   t64 = extract<39:32>(v2053)
   t65 = extract<31:24>(v2053)
   t66 = extract<23:16>(v2053)
   t67 = extract<15:8>(v2053)
   t68 = extract<63:56>(v2055)
   t69 = extract<55:48>(v2055)
   t70 = extract<47:40>(v2055)
   t71 = extract<39:32>(v2055)
   t72 = extract<31:24>(v2055)
   t73 = extract<23:16>(v2055)
   t74 = extract<15:8>(v2055)
   t75 = extract<63:56>(v2057)
   t76 = extract<55:48>(v2057)
   t77 = extract<47:40>(v2057)
   t78 = extract<39:32>(v2057)
   t79 = extract<31:24>(v2057)
   t80 = extract<23:16>(v2057)
   t81 = extract<15:8>(v2057)
   t82 = extract<63:56>(v2403)
   t83 = extract<55:48>(v2403)
   t84 = extract<47:40>(v2403)
   t85 = extract<39:32>(v2403)
   t86 = extract<31:24>(v2403)
   t87 = extract<23:16>(v2403)
   t88 = extract<15:8>(v2403)
   t89 = extract<63:56>(v2059)
   t90 = extract<55:48>(v2059)
   t91 = extract<47:40>(v2059)
   t92 = extract<39:32>(v2059)
   t93 = extract<31:24>(v2059)
   t94 = extract<23:16>(v2059)
   t95 = extract<15:8>(v2059)
   t96 = extract<63:56>(v2049)
   t97 = extract<55:48>(v2049)
   t98 = extract<47:40>(v2049)
   t99 = extract<39:32>(v2049)
  t100 = extract<31:24>(v2049)
  t101 = extract<23:16>(v2049)
  t102 = extract<15:8>(v2049)
  t103 = extract<63:56>(v4433)
  t104 = extract<55:48>(v4433)
  t105 = extract<47:40>(v4433)
  t106 = extract<39:32>(v4433)
  t107 = extract<31:24>(v4433)
  t108 = extract<23:16>(v4433)
  t109 = extract<15:8>(v4433)
  t110 = extract<63:56>(v4446)
  t111 = extract<55:48>(v4446)
  t112 = extract<47:40>(v4446)
  t113 = extract<39:32>(v4446)
  t114 = extract<31:24>(v4446)
  t115 = extract<23:16>(v4446)
  t116 = extract<15:8>(v4446)
  t117 = extract<63:56>(v4472)
  t118 = extract<55:48>(v4472)
  t119 = extract<47:40>(v4472)
  t120 = extract<39:32>(v4472)
  t121 = extract<31:24>(v4472)
  t122 = extract<23:16>(v4472)
  t123 = extract<15:8>(v4472)
  t124 = extract<63:56>(v4485)
  t125 = extract<55:48>(v4485)
  t126 = extract<47:40>(v4485)
  t127 = extract<39:32>(v4485)
  t128 = extract<31:24>(v4485)
  t129 = extract<23:16>(v4485)
  t130 = extract<15:8>(v4485)
  t131 = extract<63:56>(v4498)
  t132 = extract<55:48>(v4498)
  t133 = extract<47:40>(v4498)
  t134 = extract<39:32>(v4498)
  t135 = extract<31:24>(v4498)
  t136 = extract<23:16>(v4498)
  t137 = extract<15:8>(v4498)
  t138 = extract<63:56>(v4511)
  t139 = extract<55:48>(v4511)
  t140 = extract<47:40>(v4511)
  t141 = extract<39:32>(v4511)
  t142 = extract<31:24>(v4511)
  t143 = extract<23:16>(v4511)
  t144 = extract<15:8>(v4511)
  t145 = extract<63:56>(v4524)
  t146 = extract<55:48>(v4524)
  t147 = extract<47:40>(v4524)
  t148 = extract<39:32>(v4524)
  t149 = extract<31:24>(v4524)
  t150 = extract<23:16>(v4524)
  t151 = extract<15:8>(v4524)
  t152 = extract<63:56>(v5037)
  t153 = extract<55:48>(v5037)
  t154 = extract<47:40>(v5037)
  t155 = extract<39:32>(v5037)
  t156 = extract<31:24>(v5037)
  t157 = extract<23:16>(v5037)
  t158 = extract<15:8>(v5037)
  t159 = extract<63:56>(v6675)
  t160 = extract<55:48>(v6675)
  t161 = extract<47:40>(v6675)
  t162 = extract<39:32>(v6675)
  t163 = extract<31:24>(v6675)
  t164 = extract<23:16>(v6675)
  t165 = extract<15:8>(v6675)
  t166 = extract<63:56>(v6864)
  t167 = extract<55:48>(v6864)
  t168 = extract<47:40>(v6864)
  t169 = extract<39:32>(v6864)
  t170 = extract<31:24>(v6864)
  t171 = extract<23:16>(v6864)
  t172 = extract<15:8>(v6864)
  t173 = extract<63:56>(v7549)
  t174 = extract<55:48>(v7549)
  t175 = extract<47:40>(v7549)
  t176 = extract<39:32>(v7549)
  t177 = extract<31:24>(v7549)
  t178 = extract<23:16>(v7549)
  t179 = extract<15:8>(v7549)
  t180 = extract<63:56>(v7584)
  t181 = extract<55:48>(v7584)
  t182 = extract<47:40>(v7584)
  t183 = extract<39:32>(v7584)
  t184 = extract<31:24>(v7584)
  t185 = extract<23:16>(v7584)
  t186 = extract<15:8>(v7584)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fdee37: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141aeb1fc: mov rbp, rsp
    rbp = v2770;

    // 0x141aeb20d: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141aeb21c: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141aeb224: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141aeb296: add rdx, rcx
    rdx = v2829;

    // 0x141aeb2dc: mov rdi, r13
    rdi = v2816;

    // 0x141aeb2df: xor rdi, rsi
    rdi = v2992;

    // 0x141aeb2e6: mov rcx, rdi
    rcx = v3003;

    // 0x141aeb2ed: mov r11, rdi
    r11 = v3003;

    // 0x141aeb301: mov r9, r13
    r9 = v2816;

    // 0x141aeb304: xor r9, r8
    r9 = v3032;

    // 0x141aeb30b: mov rcx, r9
    rcx = v3043;

    // 0x141aeb312: mov r10, r9
    r10 = v3043;

    // 0x141aeb344: mov r8, r13
    r8 = v2816;

    // 0x141aeb347: xor r8, rsi
    r8 = v3110;

    // 0x141aeb34e: mov rcx, r8
    rcx = v3121;

    // 0x141aeb355: mov r9, r8
    r9 = v3121;

    // 0x141aeb38d: mov r8, r13
    r8 = v2816;

    // 0x141aeb390: xor r8, rdi
    r8 = v3204;

    // 0x141aeb397: mov rcx, r8
    rcx = v3215;

    // 0x141aeb39e: mov r9, r8
    r9 = v3215;

    // 0x141aeb3d7: mov rdi, r13
    rdi = v2816;

    // 0x141aeb3da: xor rdi, rsi
    rdi = v3294;

    // 0x141aeb3e1: mov rcx, rdi
    rcx = v3305;

    // 0x141aeb3e8: mov r8, rdi
    r8 = v3305;

    // 0x141aeb3f5: mov r10, r8
    r10 = v3334;

    // 0x141aeb402: mov r9, r13
    r9 = v2816;

    // 0x141aeb405: xor r9, r8
    r9 = v3343;

    // 0x141aeb40c: mov rcx, r9
    rcx = v3354;

    // 0x141aeb413: mov rdi, r9
    rdi = v3354;

    // 0x141aeb435: mov r8, r13
    r8 = v2816;

    // 0x141aeb438: xor r8, rsi
    r8 = v3405;

    // 0x141aeb43f: mov rcx, r8
    rcx = v3416;

    // 0x141aeb446: mov r9, r8
    r9 = v3416;

    // 0x141aeb48f: sete bl
    rbx = t1;

    // 0x141aeb49c: mov r8, r13
    r8 = v2816;

    // 0x141aeb49f: xor r8, rdi
    r8 = v3543;

    // 0x141aeb4a6: mov rcx, r8
    rcx = v3554;

    // 0x141aeb4ad: mov r9, r8
    r9 = v3554;

    // 0x141aeb4be: and bl, al
    rbx = t1;

    // 0x141aeb4f2: mov r8, r13
    r8 = v2816;

    // 0x141aeb4f5: xor r8, rdi
    r8 = v3652;

    // 0x141aeb4fc: mov rcx, r8
    rcx = v3663;

    // 0x141aeb503: mov rbx, r8
    rbx = v3663;

    // 0x141aeb517: mov r10, r13
    r10 = v2816;

    // 0x141aeb51a: xor r10, r9
    r10 = v3692;

    // 0x141aeb521: mov rcx, r10
    rcx = v3703;

    // 0x141aeb528: mov r11, r10
    r11 = v3703;

    // 0x141aeb55a: mov r9, r13
    r9 = v2816;

    // 0x141aeb55d: xor r9, rdi
    r9 = v3770;

    // 0x141aeb564: mov rcx, r9
    rcx = v3781;

    // 0x141aeb56b: mov r10, r9
    r10 = v3781;

    // 0x141aeb57c: mov rax, rbx
    rax = v3739;

    // 0x141aeb5ad: mov r9, r13
    r9 = v2816;

    // 0x141aeb5b0: xor r9, r8
    r9 = v3879;

    // 0x141aeb5b7: mov rcx, r9
    rcx = v3890;

    // 0x141aeb5be: mov r10, r9
    r10 = v3890;

    // 0x141aeb5f2: mov r14, r8
    r14 = v3960;

    // 0x141aeb606: mov r9, r13
    r9 = v2816;

    // 0x141aeb609: xor r9, r8
    r9 = v3980;

    // 0x141aeb610: mov rcx, r9
    rcx = v3991;

    // 0x141aeb617: mov rax, r9
    rax = v3991;

    // 0x141aeb62b: mov r11, r13
    r11 = v2816;

    // 0x141aeb62e: xor r11, r10
    r11 = v4020;

    // 0x141aeb635: mov rcx, r11
    rcx = v4031;

    // 0x141aeb63c: mov rbx, r11
    rbx = v4031;

    // 0x141aeb66e: mov r10, r13
    r10 = v2816;

    // 0x141aeb671: xor r10, r9
    r10 = v4098;

    // 0x141aeb678: mov rcx, r10
    rcx = v4109;

    // 0x141aeb67f: mov r11, r10
    r11 = v4109;

    // 0x141aeb6bb: mov r10, r13
    r10 = v2816;

    // 0x141aeb6be: xor r10, r9
    r10 = v4194;

    // 0x141aeb6c5: mov rcx, r10
    rcx = v4205;

    // 0x141aeb6cc: mov r11, r10
    r11 = v4205;

    // 0x141aeb712: mov r8, r9
    r8 = v4275;

    // 0x141aeb715: or r8, rax
    r8 = v4293;

    // 0x141aeb735: or rcx, rax
    rcx = v4326;

    // 0x141aeb738: or rcx, qword ptr [rbp - 0x60]
    rcx = v4352;

    // 0x141aeb73c: or rcx, r14
    rcx = v4359;

    // 0x141aeb73f: or rcx, r8
    rcx = v4366;

    // 0x141aeb742: or rcx, qword ptr [rbp - 0x58]
    rcx = v4373;

    // 0x141aeb750: imul rsi, rcx
    rsi = v4387;

    // 0x141aeb761: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2673;

    // 0x141aeb774: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x141aeb77e: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x141aeb789: mov rax, qword ptr [rsi + 0x50]
    rax = v2054;

    // 0x141aeb794: mov rdi, qword ptr [rsi + 0xc0]
    rdi = v2390;

    // 0x141aeb79f: mov rcx, qword ptr [rsi + 0xf8]
    rcx = v2053;

    // 0x141aeb7ad: mov rax, qword ptr [rsi + 0x120]
    rax = v2057;

    // 0x141aeb7bb: mov rcx, qword ptr [rsi + 0x150]
    rcx = v2403;

    // 0x141aeb7c9: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x141aeb7d7: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x141aeb7df: mov r14, qword ptr [rsi + 0xe8]
    r14 = v2051;

    // 0x141aeb7f0: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2954;

    // 0x141aeb7f8: mov rcx, rdi
    rcx = v4459;

    // 0x141aeb84c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2803;

    // 0x141aeb866: imul r8, qword ptr [rbp - 0x18]
    r8 = v4649;

    // 0x141aeb893: mov rsi, rax
    rsi = v4706;

    // 0x141aeb8cf: add rsi, rdx
    rsi = v4714;

    // 0x141aeb8d6: sub rax, rdx
    rax = v4771;

    // 0x141aeb8e6: mov r15, rcx
    r15 = v4812;

    // 0x141aeb8ee: mov r11, r13
    r11 = v2816;

    // 0x141aeb8f4: mov r9, r13
    r9 = v2816;

    // 0x141aeb905: mov rsi, rax
    rsi = v4849;

    // 0x141aeb913: add rsi, rdx
    rsi = v4862;

    // 0x141aeb91d: mov rdi, r10
    rdi = v4874;

    // 0x141aeb924: add rdi, rsi
    rdi = v4866;

    // 0x141aeb934: add rbx, rbx
    rbx = v4897;

    // 0x141aeb941: add r8, rdi
    r8 = v4912;

    // 0x141aeb944: mov rcx, r8
    rcx = v4914;

    // 0x141aeb947: sub r8, rbx
    r8 = v4914;

    // 0x141aeb951: mov r11, r13
    r11 = v2816;

    // 0x141aeb996: add r14, r9
    r14 = v4537;

    // 0x141aeb9ab: mov r9, rsi
    r9 = v4866;

    // 0x141aeb9be: mov r10, rdi
    r10 = v4887;

    // 0x141aeb9d1: mov r11, rsi
    r11 = v5082;

    // 0x141aeba13: mov rsi, r13
    rsi = v2816;

    // 0x141aeba24: mov rax, rsi
    rax = v5242;

    // 0x141aeba2a: mov rcx, rax
    rcx = v5253;

    // 0x141aeba63: mov rsi, rax
    rsi = v5329;

    // 0x141aeba66: mov r14, rdx
    r14 = v5330;

    // 0x141aeba6c: add rsi, rcx
    rsi = v5258;

    // 0x141aeba99: mov rcx, rsi
    rcx = v5346;

    // 0x141aebaa6: mov r12, rsi
    r12 = v5346;

    // 0x141aebade: mov rax, rsi
    rax = v5346;

    // 0x141aebaf0: mov r8, rsi
    r8 = v5346;

    // 0x141aebb89: btr r12, 0x3f
    r12 = v5719;

    // 0x141aebb8e: or r12, rax
    r12 = v5846;

    // 0x141aebb91: mov rax, r12
    rax = v5848;

    // 0x141aebb94: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5260;

    // 0x141aebbaa: mov r15, qword ptr [rbp - 0x78]
    r15 = v2818;

    // 0x141aebbb1: mov r10, qword ptr [rbp - 0x80]
    r10 = v4459;

    // 0x141aebbbb: sub rcx, rax
    rcx = v5892;

    // 0x141aebbd3: add rax, rsi
    rax = v5857;

    // 0x141aebbe0: mov r8, qword ptr [rbp - 0x70]
    r8 = v2816;

    // 0x141aebbe4: mov rdi, r8
    rdi = v5932;

    // 0x141aebbe7: xor rdi, rsi
    rdi = v5930;

    // 0x141aebbee: mov rcx, rdi
    rcx = v5943;

    // 0x141aebbf5: mov r9, rdi
    r9 = v5943;

    // 0x141aebbff: add rdx, rax
    rdx = v5922;

    // 0x141aebc02: mov rax, qword ptr [rbp - 0x28]
    rax = v4783;

    // 0x141aebc06: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5056;

    // 0x141aebc22: mov rdx, r8
    rdx = v5932;

    // 0x141aebc25: xor rdx, rax
    rdx = v6006;

    // 0x141aebc2c: mov rcx, rdx
    rcx = v6017;

    // 0x141aebc33: mov rsi, rdx
    rsi = v6017;

    // 0x141aebc6c: sub rcx, rax
    rcx = v6096;

    // 0x141aebc6f: mov r11, qword ptr [rbp - 0x88]
    r11 = v4326;

    // 0x141aebc76: imul rcx, r11
    rcx = v6098;

    // 0x141aebc7a: add rcx, rax
    rcx = v6108;

    // 0x141aebc8d: mov r9, qword ptr [rbp - 0x58]
    r9 = v3634;

    // 0x141aebc95: add rax, rcx
    rax = v6112;

    // 0x141aebca2: mov rdi, r8
    rdi = v5932;

    // 0x141aebca5: xor rdi, rdx
    rdi = v6152;

    // 0x141aebcac: mov rcx, rdi
    rcx = v6163;

    // 0x141aebcb3: mov rsi, rdi
    rsi = v6163;

    // 0x141aebcd5: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4339;

    // 0x141aebce3: sub rsi, rdx
    rsi = v6226;

    // 0x141aebcf0: xor r8, rdi
    r8 = v6242;

    // 0x141aebcf7: mov rcx, r8
    rcx = v6251;

    // 0x141aebcfe: mov r13, r8
    r13 = v6251;

    // 0x141aebd24: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3960;

    // 0x141aebd33: add rsi, rax
    rsi = v6144;

    // 0x141aebd36: mov rdi, r13
    rdi = v6301;

    // 0x141aebd3c: sub rdi, rdx
    rdi = v6337;

    // 0x141aebd3f: sub rdi, rcx
    rdi = v6345;

    // 0x141aebd4f: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4293;

    // 0x141aebd5a: sub rdi, rax
    rdi = v6353;

    // 0x141aebd71: add rsi, rax
    rsi = v6395;

    // 0x141aebd81: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4275;

    // 0x141aebd8c: add rax, rcx
    rax = v6413;

    // 0x141aebd9d: mov rdx, r15
    rdx = v5873;

    // 0x141aebdbb: mov rax, rcx
    rax = v6478;

    // 0x141aebdbe: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4433;

    // 0x141aebdc5: sub rax, rsi
    rax = t2;

    // 0x141aebdc8: or r9, r11
    r9 = v6106;

    // 0x141aebdcf: imul rax, r9
    rax = v6501;

    // 0x141aebdd3: add rsi, rax
    rsi = t3;

    // 0x141aebdd6: mov r10, qword ptr [rbp - 0x100]
    r10 = v4485;

    // 0x141aebddd: sub r10, rsi
    r10 = t4;

    // 0x141aebde8: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4665;

    // 0x141aebdef: mov rdx, r11
    rdx = v6566;

    // 0x141aebdf9: add rax, r10
    rax = v6527;

    // 0x141aebdfc: sub rdx, rsi
    rdx = t5;

    // 0x141aebdff: sub rdx, r10
    rdx = v6589;

    // 0x141aebe02: add r10, rsi
    r10 = v6531;

    // 0x141aebe05: neg rax
    rax = t6;

    // 0x141aebe08: mov rcx, rax
    rcx = v6613;

    // 0x141aebe0f: sub rdx, rcx
    rdx = v6597;

    // 0x141aebe12: sub rax, rcx
    rax = v6613;

    // 0x141aebe15: add r10, rcx
    r10 = v6605;

    // 0x141aebe1c: sub rax, rdx
    rax = v6635;

    // 0x141aebe1f: add r10, rdx
    r10 = v6643;

    // 0x141aebe26: add r10, rax
    r10 = v6663;

    // 0x141aebe29: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3610;

    // 0x141aebe3c: mov rdi, r14
    rdi = v6319;

    // 0x141aebe3f: or rdi, rbx
    rdi = v6220;

    // 0x141aebe6d: or rdi, rbx
    rdi = v6765;

    // 0x141aebe70: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4524;

    // 0x141aebe78: sub rsi, rdx
    rsi = v6743;

    // 0x141aebe88: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4308;

    // 0x141aebe93: add rdx, qword ptr [rbp - 0x68]
    rdx = v2954;

    // 0x141aebe97: add rdx, rax
    rdx = v6800;

    // 0x141aebeab: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4446;

    // 0x141aebeb2: sub rax, rdx
    rax = t7;

    // 0x141aebebf: add r8, rax
    r8 = t8;

    // 0x141aebec6: add r8, rdx
    r8 = v6840;

    // 0x141aebed6: mov r9, r11
    r9 = v6566;

    // 0x141aebede: mov r13, r11
    r13 = v6566;

    // 0x141aebf25: or r9, rdx
    r9 = v6994;

    // 0x141aebf53: mov r13, qword ptr [rbp - 0x90]
    r13 = v2673;

    // 0x141aebf5a: mov rax, qword ptr [rbp - 0x10]
    rax = v6427;

    // 0x141aebf66: mov rax, qword ptr [rbp - 0x20]
    rax = v6812;

    // 0x141aebf6e: mov rax, qword ptr [rbp - 0x118]
    rax = v4405;

    // 0x141aebf90: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5001;

    // 0x141aebf97: sub rdx, rdi
    rdx = v7169;

    // 0x141aebf9a: add rdx, rcx
    rdx = v7162;

    // 0x141aebfa8: add rdx, rax
    rdx = v7197;

    // 0x141aebfab: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4308;

    // 0x141aebfb6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2954;

    // 0x141aebfba: add rdi, rcx
    rdi = v7218;

    // 0x141aebfbd: add rdi, rdx
    rdi = v7214;

    // 0x141aebfc7: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2816;

    // 0x141aebfcb: mov rax, qword ptr [rbp - 0x18]
    rax = v5260;

    // 0x141aebfcf: sub rax, rsi
    rax = v7249;

    // 0x141aebfd2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6509;

    // 0x141aebfd6: imul rax, rdx
    rax = v7251;

    // 0x141aebfda: add rsi, rax
    rsi = v7261;

    // 0x141aebfe0: mov r9, qword ptr [rbp - 0x98]
    r9 = v4339;

    // 0x141aebfeb: add rsi, r12
    rsi = v7265;

    // 0x141aebfee: add r12, rax
    r12 = v7261;

    // 0x141aebff1: mov r11, qword ptr [rbp - 0x128]
    r11 = v4498;

    // 0x141aebff8: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6725;

    // 0x141aebffc: sub rdi, r11
    rdi = t9;

    // 0x141aec009: add rax, rdi
    rax = t10;

    // 0x141aec00c: mov rdi, rcx
    rdi = v7218;

    // 0x141aec00f: mov r8, qword ptr [rbp - 0x130]
    r8 = v4511;

    // 0x141aec016: sub rdi, r8
    rdi = t11;

    // 0x141aec019: imul rdi, rdx
    rdi = v7329;

    // 0x141aec038: add r8, rdi
    r8 = t12;

    // 0x141aec03b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2803;

    // 0x141aec042: sub rcx, r8
    rcx = t13;

    // 0x141aec045: add rdx, rcx
    rdx = t14;

    // 0x141aec050: mov rcx, rdi
    rcx = v7337;

    // 0x141aec053: add rcx, rdx
    rcx = v7394;

    // 0x141aec056: neg rcx
    rcx = t15;

    // 0x141aec059: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3960;

    // 0x141aec064: mov r14, qword ptr [rbp - 0x120]
    r14 = v4693;

    // 0x141aec06b: sub r14, r8
    r14 = t16;

    // 0x141aec06e: sub r14, rdx
    r14 = v7420;

    // 0x141aec071: sub r14, rcx
    r14 = v7428;

    // 0x141aec074: mov rdi, rcx
    rdi = v7414;

    // 0x141aec077: mov rcx, r15
    rcx = v7212;

    // 0x141aec07e: mov r15, r14
    r15 = v7448;

    // 0x141aec081: or rcx, r10
    rcx = v7412;

    // 0x141aec08b: add r12, rsi
    r12 = v7287;

    // 0x141aec095: mov r14, qword ptr [rbp - 0x138]
    r14 = v4472;

    // 0x141aec09c: sub r14, qword ptr [rbp - 0x30]
    r14 = t17;

    // 0x141aec0aa: add rsi, r14
    rsi = t18;

    // 0x141aec0ad: or rbx, r9
    rbx = v7281;

    // 0x141aec0b0: or rbx, rcx
    rbx = v7454;

    // 0x141aec0b7: add rbx, qword ptr [rbp - 0x38]
    rbx = v6478;

    // 0x141aec0c2: add rax, r11
    rax = v7303;

    // 0x141aec0cc: add rdx, r8
    rdx = v7360;

    // 0x141aec0cf: add rdx, rdi
    rdx = v7568;

    // 0x141aec0d2: add rdx, r15
    rdx = v7576;

    // 0x141aec0ea: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3276;

    // 0x141aec0f2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6301;

    // 0x141aec0f6: sub rdx, rax
    rdx = v7619;

    // 0x141aec106: add rax, qword ptr [rbp - 0xc0]
    rax = v4420;

    // 0x141aec11a: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4275;

    // 0x141aec125: add rdx, rcx
    rdx = v7649;

    // 0x141aec155: add rcx, rdx
    rcx = v7694;

    // 0x141aec158: imul rcx, qword ptr [rbp - 0x88]
    rcx = v7696;

    // 0x141aec175: sub rdx, rsi
    rdx = v7708;

    // 0x141aec189: sub rdx, rdi
    rdx = v7730;

    // 0x141aec19d: sub rdx, r8
    rdx = v7752;

    // 0x141aec1b5: sub rdx, r9
    rdx = v7774;

    // 0x141aec1c9: add rax, qword ptr [rbp - 0x80]
    rax = v4459;

    // 0x141aec1d0: add rax, rsi
    rax = v7826;

    // 0x141aec1d3: add rax, rdi
    rax = v7834;

    // 0x141aec1d6: add rax, r8
    rax = v7842;

    // 0x141aec1d9: add rax, r9
    rax = v7850;

    // 0x141aec1dc: add rax, r10
    rax = v7858;

    // 0x141aec1f0: mov r12, r13
    r12 = v7088;

    // 0x141aec1fa: pop rbp
    rbp = v2057;

    // 0x1403acbcd: mov rsp, r12
    rsp = v7892;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6675;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7114;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7127;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6864;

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
    r9 = v7228;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7473;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7530;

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
    rbx = v7549;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7584;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403acbdd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t19;
    *(uint8_t*)0x7fff001fee4e = t20;
    *(uint8_t*)0x7fff001fee4d = t21;
    *(uint8_t*)0x7fff001fee4c = t22;
    *(uint8_t*)0x7fff001fee4b = t23;
    *(uint8_t*)0x7fff001fee4a = t24;
    *(uint8_t*)0x7fff001fee49 = t25;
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
    *(uint8_t*)0x7fff001fee77 = t26;
    *(uint8_t*)0x7fff001fee76 = t27;
    *(uint8_t*)0x7fff001fee75 = t28;
    *(uint8_t*)0x7fff001fee74 = t29;
    *(uint8_t*)0x7fff001fee73 = t30;
    *(uint8_t*)0x7fff001fee72 = t31;
    *(uint8_t*)0x7fff001fee71 = t32;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t33;
    *(uint8_t*)0x7fff001fee96 = t34;
    *(uint8_t*)0x7fff001fee95 = t35;
    *(uint8_t*)0x7fff001fee94 = t36;
    *(uint8_t*)0x7fff001fee93 = t37;
    *(uint8_t*)0x7fff001fee92 = t38;
    *(uint8_t*)0x7fff001fee91 = t39;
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
    *(uint8_t*)0x7fff001feecf = t40;
    *(uint8_t*)0x7fff001feece = t41;
    *(uint8_t*)0x7fff001feecd = t42;
    *(uint8_t*)0x7fff001feecc = t43;
    *(uint8_t*)0x7fff001feecb = t44;
    *(uint8_t*)0x7fff001feeca = t45;
    *(uint8_t*)0x7fff001feec9 = t46;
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
    *(uint8_t*)0x7fff001fee27 = t47;
    *(uint8_t*)0x7fff001fee26 = t48;
    *(uint8_t*)0x7fff001fee25 = t49;
    *(uint8_t*)0x7fff001fee24 = t50;
    *(uint8_t*)0x7fff001fee23 = t51;
    *(uint8_t*)0x7fff001fee22 = t52;
    *(uint8_t*)0x7fff001fee21 = t53;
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
    *(uint8_t*)0x7fff001fef2f = t54;
    *(uint8_t*)0x7fff001fef2e = t55;
    *(uint8_t*)0x7fff001fef2d = t56;
    *(uint8_t*)0x7fff001fef2c = t57;
    *(uint8_t*)0x7fff001fef2b = t58;
    *(uint8_t*)0x7fff001fef2a = t59;
    *(uint8_t*)0x7fff001fef29 = t60;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t61;
    *(uint8_t*)0x7fff001fef3e = t62;
    *(uint8_t*)0x7fff001fef3d = t63;
    *(uint8_t*)0x7fff001fef3c = t64;
    *(uint8_t*)0x7fff001fef3b = t65;
    *(uint8_t*)0x7fff001fef3a = t66;
    *(uint8_t*)0x7fff001fef39 = t67;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t68;
    *(uint8_t*)0x7fff001fef46 = t69;
    *(uint8_t*)0x7fff001fef45 = t70;
    *(uint8_t*)0x7fff001fef44 = t71;
    *(uint8_t*)0x7fff001fef43 = t72;
    *(uint8_t*)0x7fff001fef42 = t73;
    *(uint8_t*)0x7fff001fef41 = t74;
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
    *(uint8_t*)0x7fff001fef67 = t75;
    *(uint8_t*)0x7fff001fef66 = t76;
    *(uint8_t*)0x7fff001fef65 = t77;
    *(uint8_t*)0x7fff001fef64 = t78;
    *(uint8_t*)0x7fff001fef63 = t79;
    *(uint8_t*)0x7fff001fef62 = t80;
    *(uint8_t*)0x7fff001fef61 = t81;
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
    *(uint8_t*)0x7fff001fef97 = t82;
    *(uint8_t*)0x7fff001fef96 = t83;
    *(uint8_t*)0x7fff001fef95 = t84;
    *(uint8_t*)0x7fff001fef94 = t85;
    *(uint8_t*)0x7fff001fef93 = t86;
    *(uint8_t*)0x7fff001fef92 = t87;
    *(uint8_t*)0x7fff001fef91 = t88;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t89;
    *(uint8_t*)0x7fff001fef9e = t90;
    *(uint8_t*)0x7fff001fef9d = t91;
    *(uint8_t*)0x7fff001fef9c = t92;
    *(uint8_t*)0x7fff001fef9b = t93;
    *(uint8_t*)0x7fff001fef9a = t94;
    *(uint8_t*)0x7fff001fef99 = t95;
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
    *(uint8_t*)0x7fff001fefb7 = t96;
    *(uint8_t*)0x7fff001fefb6 = t97;
    *(uint8_t*)0x7fff001fefb5 = t98;
    *(uint8_t*)0x7fff001fefb4 = t99;
    *(uint8_t*)0x7fff001fefb3 = t100;
    *(uint8_t*)0x7fff001fefb2 = t101;
    *(uint8_t*)0x7fff001fefb1 = t102;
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

    // 0x1403f37ec: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fdee48: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fdee59: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141aeb1fb: push rbp
    *(uint8_t*)0x7fff001fee37 = t75;
    *(uint8_t*)0x7fff001fee36 = t76;
    *(uint8_t*)0x7fff001fee35 = t77;
    *(uint8_t*)0x7fff001fee34 = t78;
    *(uint8_t*)0x7fff001fee33 = t79;
    *(uint8_t*)0x7fff001fee32 = t80;
    *(uint8_t*)0x7fff001fee31 = t81;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141aeb206: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x141aeb215: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2803;

    // 0x141aeb260: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfdddd93eb25b28b8;

    // 0x141aeb273: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x1b6bd3f2e9c71578;

    // 0x141aeb283: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x1b6bd3f2e9c71577;

    // 0x141aeb289: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141aeb2a6: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x31;
    *(uint8_t*)0x7fff001fed6e = 0x35;
    *(uint8_t*)0x7fff001fed6d = 0xcd;
    *(uint8_t*)0x7fff001fed6c = 0xae;
    *(uint8_t*)0x7fff001fed6b = 0x51;
    *(uint8_t*)0x7fff001fed6a = 0x4e;
    *(uint8_t*)0x7fff001fed69 = 0x3e;
    *(uint64_t*)0x7fff001fed68 = v2934;

    // 0x141aeb2ba: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2954;

    // 0x141aeb2cb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb2e9350349475aee;

    // 0x141aeb366: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3079;

    // 0x141aeb3bc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2f8884e879649fbd;

    // 0x141aeb3c9: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3276;

    // 0x141aeb45d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x79;
    *(uint8_t*)0x7fff001fecee = 0x8d;
    *(uint8_t*)0x7fff001feced = 0xe0;
    *(uint8_t*)0x7fff001fecec = 0xfe;
    *(uint8_t*)0x7fff001feceb = 0x9b;
    *(uint8_t*)0x7fff001fecea = 0x52;
    *(uint8_t*)0x7fff001fece9 = 0xea;
    *(uint64_t*)0x7fff001fece8 = v3447;

    // 0x141aeb46e: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3383;

    // 0x141aeb47f: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3496;

    // 0x141aeb483: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2893;

    // 0x141aeb4d0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xa2;
    *(uint8_t*)0x7fff001fecf6 = 0x4;
    *(uint8_t*)0x7fff001fecf5 = 0x8f;
    *(uint8_t*)0x7fff001fecf4 = 0xda;
    *(uint8_t*)0x7fff001fecf3 = 0x93;
    *(uint8_t*)0x7fff001fecf2 = 0x3d;
    *(uint8_t*)0x7fff001fecf1 = 0xce;
    *(uint64_t*)0x7fff001fecf0 = v3610;

    // 0x141aeb4e4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3634;

    // 0x141aeb57f: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3739;

    // 0x141aeb596: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2874;

    // 0x141aeb5df: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3a92741652d00764;

    // 0x141aeb5f5: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3960;

    // 0x141aeb693: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4067;

    // 0x141aeb6ed: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1fb840be48a57588;

    // 0x141aeb701: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4275;

    // 0x141aeb70b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4293;

    // 0x141aeb718: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4308;

    // 0x141aeb723: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4326;

    // 0x141aeb72e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4339;

    // 0x141aeb76d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v4405;

    // 0x141aeb777: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xa5;
    *(uint8_t*)0x7fff001fed76 = 0xac;
    *(uint8_t*)0x7fff001fed75 = 0x7;
    *(uint8_t*)0x7fff001fed74 = 0xc8;
    *(uint8_t*)0x7fff001fed73 = 0xcb;
    *(uint8_t*)0x7fff001fed72 = 0xcb;
    *(uint8_t*)0x7fff001fed71 = 0xd8;
    *(uint64_t*)0x7fff001fed70 = v4420;

    // 0x141aeb782: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t103;
    *(uint8_t*)0x7fff001fed3e = t104;
    *(uint8_t*)0x7fff001fed3d = t105;
    *(uint8_t*)0x7fff001fed3c = t106;
    *(uint8_t*)0x7fff001fed3b = t107;
    *(uint8_t*)0x7fff001fed3a = t108;
    *(uint8_t*)0x7fff001fed39 = t109;
    *(uint64_t*)0x7fff001fed38 = v4433;

    // 0x141aeb78d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t110;
    *(uint8_t*)0x7fff001fed26 = t111;
    *(uint8_t*)0x7fff001fed25 = t112;
    *(uint8_t*)0x7fff001fed24 = t113;
    *(uint8_t*)0x7fff001fed23 = t114;
    *(uint8_t*)0x7fff001fed22 = t115;
    *(uint8_t*)0x7fff001fed21 = t116;
    *(uint64_t*)0x7fff001fed20 = v4446;

    // 0x141aeb79b: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v4459;

    // 0x141aeb7a6: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t117;
    *(uint8_t*)0x7fff001fecfe = t118;
    *(uint8_t*)0x7fff001fecfd = t119;
    *(uint8_t*)0x7fff001fecfc = t120;
    *(uint8_t*)0x7fff001fecfb = t121;
    *(uint8_t*)0x7fff001fecfa = t122;
    *(uint8_t*)0x7fff001fecf9 = t123;
    *(uint64_t*)0x7fff001fecf8 = v4472;

    // 0x141aeb7b4: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t124;
    *(uint8_t*)0x7fff001fed36 = t125;
    *(uint8_t*)0x7fff001fed35 = t126;
    *(uint8_t*)0x7fff001fed34 = t127;
    *(uint8_t*)0x7fff001fed33 = t128;
    *(uint8_t*)0x7fff001fed32 = t129;
    *(uint8_t*)0x7fff001fed31 = t130;
    *(uint64_t*)0x7fff001fed30 = v4485;

    // 0x141aeb7c2: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t131;
    *(uint8_t*)0x7fff001fed0e = t132;
    *(uint8_t*)0x7fff001fed0d = t133;
    *(uint8_t*)0x7fff001fed0c = t134;
    *(uint8_t*)0x7fff001fed0b = t135;
    *(uint8_t*)0x7fff001fed0a = t136;
    *(uint8_t*)0x7fff001fed09 = t137;
    *(uint64_t*)0x7fff001fed08 = v4498;

    // 0x141aeb7d0: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t138;
    *(uint8_t*)0x7fff001fed06 = t139;
    *(uint8_t*)0x7fff001fed05 = t140;
    *(uint8_t*)0x7fff001fed04 = t141;
    *(uint8_t*)0x7fff001fed03 = t142;
    *(uint8_t*)0x7fff001fed02 = t143;
    *(uint8_t*)0x7fff001fed01 = t144;
    *(uint64_t*)0x7fff001fed00 = v4511;

    // 0x141aeb7db: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t145;
    *(uint8_t*)0x7fff001fee16 = t146;
    *(uint8_t*)0x7fff001fee15 = t147;
    *(uint8_t*)0x7fff001fee14 = t148;
    *(uint8_t*)0x7fff001fee13 = t149;
    *(uint8_t*)0x7fff001fee12 = t150;
    *(uint8_t*)0x7fff001fee11 = t151;
    *(uint64_t*)0x7fff001fee10 = v4524;

    // 0x141aeb7f4: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4541;

    // 0x141aeb873: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4665;

    // 0x141aeb87e: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2990;

    // 0x141aeb889: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4693;

    // 0x141aeb8a3: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x64;
    *(uint8_t*)0x7fff001fedbe = 0x85;
    *(uint8_t*)0x7fff001fedbd = 0x51;
    *(uint8_t*)0x7fff001fedbc = 0x8c;
    *(uint8_t*)0x7fff001fedbb = 0x5;
    *(uint8_t*)0x7fff001fedba = 0x99;
    *(uint8_t*)0x7fff001fedb9 = 0x8e;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x141aeb8d2: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4783;

    // 0x141aeb98b: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5001;

    // 0x141aeb992: add qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t145;
    *(uint8_t*)0x7fff001fee16 = t146;
    *(uint8_t*)0x7fff001fee15 = t147;
    *(uint8_t*)0x7fff001fee14 = t148;
    *(uint8_t*)0x7fff001fee13 = t149;
    *(uint8_t*)0x7fff001fee12 = t150;
    *(uint8_t*)0x7fff001fee11 = t151;
    *(uint64_t*)0x7fff001fee10 = v4524;

    // 0x141aeb999: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t152;
    *(uint8_t*)0x7fff001fed4e = t153;
    *(uint8_t*)0x7fff001fed4d = t154;
    *(uint8_t*)0x7fff001fed4c = t155;
    *(uint8_t*)0x7fff001fed4b = t156;
    *(uint8_t*)0x7fff001fed4a = t157;
    *(uint8_t*)0x7fff001fed49 = t158;
    *(uint64_t*)0x7fff001fed48 = v5037;

    // 0x141aeb9a4: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5056;

    // 0x141aeb9da: cmp rdx, r9
    *(bytes<0>*)<sym> = v4862;

    // 0x141aeb9e0: cmp rsi, r9
    *(bytes<0>*)<sym> = v5082;

    // 0x141aeb9f9: cmp rcx, r10
    *(bytes<0>*)<sym> = v5100;

    // 0x141aeba02: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aeba30: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x13;
    *(uint8_t*)0x7fff001fee1e = 0xd7;
    *(uint8_t*)0x7fff001fee1d = 0x55;
    *(uint8_t*)0x7fff001fee1c = 0x1e;
    *(uint8_t*)0x7fff001fee1b = 0x38;
    *(uint8_t*)0x7fff001fee1a = 0xd2;
    *(uint8_t*)0x7fff001fee19 = 0x42;
    *(uint64_t*)0x7fff001fee18 = v5260;

    // 0x141aeba46: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2816;

    // 0x141aebab7: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aebabd: cmp edi, edx
    *(bytes<0>*)<sym> = 0xf330c;

    // 0x141aebb03: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aebb10: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aebb22: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x16ae8e;

    // 0x141aebb58: cmp r11d, eax
    *(bytes<0>*)<sym> = 0xfff449f8;

    // 0x141aebb6d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aebb78: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aebc0d: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x13;
    *(uint8_t*)0x7fff001ff00e = 0xd7;
    *(uint8_t*)0x7fff001ff00d = 0x55;
    *(uint8_t*)0x7fff001ff00c = 0x1e;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0xd2;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v5972;

    // 0x141aebc41: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0xca;
    *(uint8_t*)0x7fff001fedee = 0xe3;
    *(uint8_t*)0x7fff001feded = 0x3e;
    *(uint8_t*)0x7fff001fedec = 0x71;
    *(uint8_t*)0x7fff001fedeb = 0xd2;
    *(uint8_t*)0x7fff001fedea = 0x61;
    *(uint8_t*)0x7fff001fede9 = 0x2e;
    *(uint64_t*)0x7fff001fede8 = v6046;

    // 0x141aebd20: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0xff;
    *(uint8_t*)0x7fff001fedf6 = 0xfc;
    *(uint8_t*)0x7fff001fedf5 = 0xdd;
    *(uint8_t*)0x7fff001fedf4 = 0x60;
    *(uint8_t*)0x7fff001fedf3 = 0x73;
    *(uint8_t*)0x7fff001fedf2 = 0xa1;
    *(uint8_t*)0x7fff001fedf1 = 0x3c;
    *(uint64_t*)0x7fff001fedf0 = v6301;

    // 0x141aebd8f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xa9;
    *(uint8_t*)0x7fff001fee26 = 0x3d;
    *(uint8_t*)0x7fff001fee25 = 0x66;
    *(uint8_t*)0x7fff001fee24 = 0x49;
    *(uint8_t*)0x7fff001fee23 = 0x29;
    *(uint8_t*)0x7fff001fee22 = 0xf9;
    *(uint8_t*)0x7fff001fee21 = 0x74;
    *(uint64_t*)0x7fff001fee20 = v6427;

    // 0x141aebda6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x3b;
    *(uint8_t*)0x7fff001fee06 = 0x72;
    *(uint8_t*)0x7fff001fee05 = 0x7;
    *(uint8_t*)0x7fff001fee04 = 0xb8;
    *(uint8_t*)0x7fff001fee03 = 0x1e;
    *(uint8_t*)0x7fff001fee02 = 0xf3;
    *(uint8_t*)0x7fff001fee01 = 0x5f;
    *(uint64_t*)0x7fff001fee00 = v6457;

    // 0x141aebdb7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x33;
    *(uint8_t*)0x7fff001fedf9 = 0x74;
    *(uint64_t*)0x7fff001fedf8 = v6478;

    // 0x141aebdcb: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6509;

    // 0x141aebe5b: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xa5;
    *(uint8_t*)0x7fff001fede6 = 0x2d;
    *(uint8_t*)0x7fff001fede5 = 0xaa;
    *(uint8_t*)0x7fff001fede4 = 0x6c;
    *(uint8_t*)0x7fff001fede3 = 0xe6;
    *(uint8_t*)0x7fff001fede2 = 0xa3;
    *(uint8_t*)0x7fff001fede1 = 0xc;
    *(uint64_t*)0x7fff001fede0 = v6725;

    // 0x141aebe9a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6812;

    // 0x141aebef9: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aebf01: cmp edx, eax
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x141aebf28: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aebf34: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aebf44: test r11d, 0x3ffc0001
    *(bytes<0>*)<sym> = 0x3ffc0001;

    // 0x141aebf51: cmp esi, eax
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x141aebf5e: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = 0xa9;
    *(uint8_t*)0x7fff001fee46 = 0x3d;
    *(uint8_t*)0x7fff001fee45 = 0x66;
    *(uint8_t*)0x7fff001fee44 = 0x49;
    *(uint8_t*)0x7fff001fee43 = 0x29;
    *(uint8_t*)0x7fff001fee42 = 0xf9;
    *(uint8_t*)0x7fff001fee41 = 0x74;
    *(uint64_t*)0x7fff001fee40 = v7090;

    // 0x141aebf62: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t159;
    *(uint8_t*)0x7fff001fee4e = t160;
    *(uint8_t*)0x7fff001fee4d = t161;
    *(uint8_t*)0x7fff001fee4c = t162;
    *(uint8_t*)0x7fff001fee4b = t163;
    *(uint8_t*)0x7fff001fee4a = t164;
    *(uint8_t*)0x7fff001fee49 = t165;
    *(uint64_t*)0x7fff001fee48 = v6675;

    // 0x141aebf6a: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7114;

    // 0x141aebf75: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7127;

    // 0x141aebf7c: mov qword ptr [r13 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t166;
    *(uint8_t*)0x7fff001fee96 = t167;
    *(uint8_t*)0x7fff001fee95 = t168;
    *(uint8_t*)0x7fff001fee94 = t169;
    *(uint8_t*)0x7fff001fee93 = t170;
    *(uint8_t*)0x7fff001fee92 = t171;
    *(uint8_t*)0x7fff001fee91 = t172;
    *(uint64_t*)0x7fff001fee90 = v6864;

    // 0x141aebfc0: mov qword ptr [r13 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7228;

    // 0x141aec08e: mov qword ptr [r13 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0x13;
    *(uint8_t*)0x7fff001fef36 = 0xd7;
    *(uint8_t*)0x7fff001fef35 = 0x55;
    *(uint8_t*)0x7fff001fef34 = 0x1e;
    *(uint8_t*)0x7fff001fef33 = 0x38;
    *(uint8_t*)0x7fff001fef32 = 0xd2;
    *(uint8_t*)0x7fff001fef31 = 0x42;
    *(uint64_t*)0x7fff001fef30 = v7473;

    // 0x141aec0bb: mov qword ptr [r13 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x33;
    *(uint8_t*)0x7fff001fef39 = 0x74;
    *(uint64_t*)0x7fff001fef38 = v7530;

    // 0x141aec0c5: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t173;
    *(uint8_t*)0x7fff001fef96 = t174;
    *(uint8_t*)0x7fff001fef95 = t175;
    *(uint8_t*)0x7fff001fef94 = t176;
    *(uint8_t*)0x7fff001fef93 = t177;
    *(uint8_t*)0x7fff001fef92 = t178;
    *(uint8_t*)0x7fff001fef91 = t179;
    *(uint64_t*)0x7fff001fef90 = v7549;

    // 0x141aec0d5: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t180;
    *(uint8_t*)0x7fff001fefb6 = t181;
    *(uint8_t*)0x7fff001fefb5 = t182;
    *(uint8_t*)0x7fff001fefb4 = t183;
    *(uint8_t*)0x7fff001fefb3 = t184;
    *(uint8_t*)0x7fff001fefb2 = t185;
    *(uint8_t*)0x7fff001fefb1 = t186;
    *(uint64_t*)0x7fff001fefb0 = v7584;

    // 0x141aec128: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xb0;
    *(uint8_t*)0x7fff001fefde = 0x9e;
    *(uint8_t*)0x7fff001fefdd = 0x4;
    *(uint8_t*)0x7fff001fefdc = 0x2;
    *(uint8_t*)0x7fff001fefdb = 0xdb;
    *(uint8_t*)0x7fff001fefda = 0x2d;
    *(uint8_t*)0x7fff001fefd9 = 0x4b;
    *(uint64_t*)0x7fff001fefd8 = v7663;

    // 0x1403acbd0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xcb;
    *(uint64_t*)0x7fff001fee38 = 0x1403acbd5;

    // 0x1403acbdd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xcb;
    *(uint64_t*)0x7fff001feff8 = 0x1403acbe1;

    // 0x13d7551e38d25952: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = 0x72;
```
