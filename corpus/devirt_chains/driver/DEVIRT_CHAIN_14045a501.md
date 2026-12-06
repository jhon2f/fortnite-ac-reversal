# Devirtualized pseudocode — chain driver_14045a501

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045a501` |
| seed | `0x1345288d7fbf3975` |
| insns_emulated | `4000` |
| expected_insns | `779` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24663fe59c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 738 |
| raw mem_writes | 7314 |
| stmts after lifting | 8052 |
| constant-only writes before fold | 7547 |
| constant-only writes after fold  | 7547 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 6958 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24663fe59e
```

## CSE common sub-expressions

```
    t1 = (v5672 - v5668)
    t2 = (v5618 - v5668)
    t3 = (v5680 + v5706)
    t4 = (v5696 - v5706)
    t5 = (v5224 - v5775)
    t6 = (v5810 + v5775)
    t7 = (v5842 - v5835)
    t8 = (v5852 + v5844)
    t9 = (v6040 & v6050)
   t10 = (v6029 >> 0x24)
   t11 = zext<?>(v6084)
   t12 = zext<?>(v6100)
   t13 = zext<?>(v6124)
   t14 = (v6125 << 0x24)
   t15 = (v6147 - v6140)
   t16 = (v6157 + v6140)
   t17 = (v6340 - v6333)
   t18 = (v6350 + v6342)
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
  t103 = extract<63:56>(v5226)
  t104 = extract<55:48>(v5226)
  t105 = extract<47:40>(v5226)
  t106 = extract<39:32>(v5226)
  t107 = extract<31:24>(v5226)
  t108 = extract<23:16>(v5226)
  t109 = extract<15:8>(v5226)
  t110 = extract<63:56>(v5241)
  t111 = extract<55:48>(v5241)
  t112 = extract<47:40>(v5241)
  t113 = extract<39:32>(v5241)
  t114 = extract<31:24>(v5241)
  t115 = extract<23:16>(v5241)
  t116 = extract<15:8>(v5241)
  t117 = extract<63:56>(v5254)
  t118 = extract<55:48>(v5254)
  t119 = extract<47:40>(v5254)
  t120 = extract<39:32>(v5254)
  t121 = extract<31:24>(v5254)
  t122 = extract<23:16>(v5254)
  t123 = extract<15:8>(v5254)
  t124 = extract<63:56>(v5267)
  t125 = extract<55:48>(v5267)
  t126 = extract<47:40>(v5267)
  t127 = extract<39:32>(v5267)
  t128 = extract<31:24>(v5267)
  t129 = extract<23:16>(v5267)
  t130 = extract<15:8>(v5267)
  t131 = extract<63:56>(v5280)
  t132 = extract<55:48>(v5280)
  t133 = extract<47:40>(v5280)
  t134 = extract<39:32>(v5280)
  t135 = extract<31:24>(v5280)
  t136 = extract<23:16>(v5280)
  t137 = extract<15:8>(v5280)
  t138 = extract<63:56>(v5293)
  t139 = extract<55:48>(v5293)
  t140 = extract<47:40>(v5293)
  t141 = extract<39:32>(v5293)
  t142 = extract<31:24>(v5293)
  t143 = extract<23:16>(v5293)
  t144 = extract<15:8>(v5293)
  t145 = extract<63:56>(v5743)
  t146 = extract<55:48>(v5743)
  t147 = extract<47:40>(v5743)
  t148 = extract<39:32>(v5743)
  t149 = extract<31:24>(v5743)
  t150 = extract<23:16>(v5743)
  t151 = extract<15:8>(v5743)
  t152 = extract<63:56>(v5814)
  t153 = extract<55:48>(v5814)
  t154 = extract<47:40>(v5814)
  t155 = extract<39:32>(v5814)
  t156 = extract<31:24>(v5814)
  t157 = extract<23:16>(v5814)
  t158 = extract<15:8>(v5814)
  t159 = extract<31:0>(v6075)
  t160 = (extract<31:0>(v6075) + zext<?>(v6094))
  t161 = (v6100 - (v6084 + zext<?>(v6118)))
  t162 = extract<63:56>(v6161)
  t163 = extract<55:48>(v6161)
  t164 = extract<47:40>(v6161)
  t165 = extract<39:32>(v6161)
  t166 = extract<31:24>(v6161)
  t167 = extract<23:16>(v6161)
  t168 = extract<15:8>(v6161)
  t169 = extract<63:56>(v6409)
  t170 = extract<55:48>(v6409)
  t171 = extract<47:40>(v6409)
  t172 = extract<39:32>(v6409)
  t173 = extract<31:24>(v6409)
  t174 = extract<23:16>(v6409)
  t175 = extract<15:8>(v6409)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b6e0a3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422fdb5d: mov rbp, rsp
    rbp = v2770;

    // 0x1422fdb67: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1422fdb6f: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1422fdb77: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1422fdbae: mov rdi, rcx
    rdi = v2819;

    // 0x1422fdbb1: mov r8, rcx
    r8 = v2819;

    // 0x1422fdbb4: xor rdi, rsi
    rdi = v2821;

    // 0x1422fdbbb: mov rcx, rdi
    rcx = v2834;

    // 0x1422fdbc2: mov rdx, rdi
    rdx = v2834;

    // 0x1422fdbe0: mov rdi, r8
    rdi = v2825;

    // 0x1422fdbe3: mov r15, r8
    r15 = v2825;

    // 0x1422fdbe6: xor rdi, rsi
    rdi = v2882;

    // 0x1422fdbed: mov rcx, rdi
    rcx = v2895;

    // 0x1422fdbf4: mov r8, rdi
    r8 = v2895;

    // 0x1422fdc08: mov r13, r8
    r13 = v2931;

    // 0x1422fdc22: mov rdi, r15
    rdi = v2886;

    // 0x1422fdc29: xor rdi, rdx
    rdi = v2953;

    // 0x1422fdc30: mov rcx, rdi
    rcx = v2975;

    // 0x1422fdc37: mov r8, rdi
    r8 = v2975;

    // 0x1422fdc3e: shr r8, cl
    r8 = v2990;

    // 0x1422fdc5e: or rcx, rsi
    rcx = v2946;

    // 0x1422fdc6e: mov rdi, r15
    rdi = v2886;

    // 0x1422fdc71: xor rdi, rsi
    rdi = v3058;

    // 0x1422fdc78: mov rcx, rdi
    rcx = v3069;

    // 0x1422fdc7f: mov r8, rdi
    r8 = v3069;

    // 0x1422fdcb3: imul rcx, rsi
    rcx = v3126;

    // 0x1422fdcdb: mov rdi, rsi
    rdi = v3185;

    // 0x1422fdd06: mov r13, r11
    r13 = v2796;

    // 0x1422fdd24: mov r15, r10
    r15 = v2792;

    // 0x1422fdd39: imul r9, rsi
    r9 = v3266;

    // 0x1422fdd4e: mov r10, r14
    r10 = v2794;

    // 0x1422fdd51: xor r10, r9
    r10 = v3337;

    // 0x1422fdd58: mov rcx, r10
    rcx = v3348;

    // 0x1422fdd5f: mov rdi, r10
    rdi = v3348;

    // 0x1422fdd73: mov rbx, r14
    rbx = v2794;

    // 0x1422fdd76: xor rbx, r11
    rbx = v3377;

    // 0x1422fdd7d: mov rcx, rbx
    rcx = v3388;

    // 0x1422fdd84: mov r8, rbx
    r8 = v3388;

    // 0x1422fddb6: mov r10, r14
    r10 = v2794;

    // 0x1422fddb9: xor r10, rdi
    r10 = v3456;

    // 0x1422fddc0: mov rcx, r10
    rcx = v3467;

    // 0x1422fddc7: mov r11, r10
    r11 = v3467;

    // 0x1422fddf2: mov r11, r14
    r11 = v2794;

    // 0x1422fddf5: xor r11, rdi
    r11 = v3523;

    // 0x1422fddfc: mov rcx, r11
    rcx = v3534;

    // 0x1422fde03: mov rbx, r11
    rbx = v3534;

    // 0x1422fde37: mov r11, r14
    r11 = v2794;

    // 0x1422fde3a: xor r11, r10
    r11 = v3606;

    // 0x1422fde41: mov rcx, r11
    rcx = v3617;

    // 0x1422fde48: mov rbx, r11
    rbx = v3617;

    // 0x1422fde77: mov r9, rcx
    r9 = v3685;

    // 0x1422fde9e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3132;

    // 0x1422fdea2: imul rax, rdi
    rax = v3721;

    // 0x1422fdea9: imul rcx, rsi
    rcx = v3743;

    // 0x1422fdec7: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1422fdef4: mov rcx, rsi
    rcx = v3799;

    // 0x1422fdf11: imul rdx, rdi
    rdx = v3840;

    // 0x1422fdf2c: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3882;

    // 0x1422fdf4b: mov rsi, rcx
    rsi = v3951;

    // 0x1422fdf52: mov rcx, r14
    rcx = v2794;

    // 0x1422fdf63: mov rax, rcx
    rax = v3974;

    // 0x1422fdf69: mov r8, rax
    r8 = v3985;

    // 0x1422fdf73: add rcx, rdx
    rcx = v3986;

    // 0x1422fdf76: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1422fdf7a: add rax, r9
    rax = v4004;

    // 0x1422fdf81: imul rsi, qword ptr [rbp - 0x18]
    rsi = v3959;

    // 0x1422fdfa7: mov r9, rax
    r9 = v4051;

    // 0x1422fdfaa: mov rdi, rdx
    rdi = v4052;

    // 0x1422fdfbe: add r9, r8
    r9 = v3990;

    // 0x1422fdfee: mov r11, r9
    r11 = v4080;

    // 0x1422fdff5: mov rax, r9
    rax = v4080;

    // 0x1422fe03c: mov rsi, r9
    rsi = v4080;

    // 0x1422fe04f: mov rsi, r9
    rsi = v4080;

    // 0x1422fe0d3: mov r10, rdi
    r10 = v4088;

    // 0x1422fe0e0: mov r9, qword ptr [rbp - 0x28]
    r9 = v3240;

    // 0x1422fe142: btr rdx, 0x3f
    rdx = v4514;

    // 0x1422fe14e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4062;

    // 0x1422fe159: mov rax, rdx
    rax = v4703;

    // 0x1422fe15f: mov rdx, rcx
    rdx = v4723;

    // 0x1422fe17c: mov r10, qword ptr [rbp - 0x18]
    r10 = v3185;

    // 0x1422fe180: imul rcx, r10
    rcx = v4745;

    // 0x1422fe18e: mov r14, qword ptr [rbp - 0x28]
    r14 = v3240;

    // 0x1422fe195: mov rax, qword ptr [rbp - 0x10]
    rax = v3217;

    // 0x1422fe19b: mov rdi, rcx
    rdi = v4794;

    // 0x1422fe1a2: mov r11, qword ptr [rbp - 0x30]
    r11 = v3132;

    // 0x1422fe1b7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2886;

    // 0x1422fe1bb: xor rdx, rax
    rdx = v4834;

    // 0x1422fe1c2: mov rcx, rdx
    rcx = v4845;

    // 0x1422fe1c9: mov rsi, rdx
    rsi = v4845;

    // 0x1422fe1e8: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3685;

    // 0x1422fe1ec: sub rdx, rbx
    rdx = v4892;

    // 0x1422fe1f6: imul rdx, rdi
    rdx = v4904;

    // 0x1422fe1fa: sub rsi, rbx
    rsi = v4885;

    // 0x1422fe201: mov rax, rsi
    rax = v4916;

    // 0x1422fe21e: mov rax, qword ptr [rbp - 0x70]
    rax = v2794;

    // 0x1422fe222: mov r8, rax
    r8 = v4957;

    // 0x1422fe225: xor r8, rdi
    r8 = v4955;

    // 0x1422fe22c: mov rcx, r8
    rcx = v4968;

    // 0x1422fe233: mov rsi, r8
    rsi = v4968;

    // 0x1422fe23d: imul r9, r11
    r9 = v4947;

    // 0x1422fe24e: sub rdx, rbx
    rdx = v5009;

    // 0x1422fe251: sub rdx, r9
    rdx = v5011;

    // 0x1422fe254: mov r15, rdx
    r15 = v5019;

    // 0x1422fe268: mov rdi, rax
    rdi = v4957;

    // 0x1422fe26b: xor rdi, rdx
    rdi = v5040;

    // 0x1422fe272: mov rcx, rdi
    rcx = v5051;

    // 0x1422fe279: mov r8, rdi
    r8 = v5051;

    // 0x1422fe2a4: mov r8, rax
    r8 = v4957;

    // 0x1422fe2a7: mov r12, rax
    r12 = v4957;

    // 0x1422fe2aa: xor r8, rdi
    r8 = v5107;

    // 0x1422fe2b1: mov rcx, r8
    rcx = v5120;

    // 0x1422fe2b8: mov r11, r8
    r11 = v5120;

    // 0x1422fe2e6: imul r15, rax
    r15 = v5027;

    // 0x1422fe2f4: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x1422fe2f8: mov rdi, qword ptr [rax + 8]
    rdi = v2048;

    // 0x1422fe2fc: mov r13, qword ptr [rax + 0x30]
    r13 = v2050;

    // 0x1422fe300: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x1422fe30b: mov r10, qword ptr [rax + 0x88]
    r10 = v2058;

    // 0x1422fe312: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1422fe320: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x1422fe32b: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1422fe339: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x1422fe347: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1422fe35c: mov rax, qword ptr [rbp - 0x68]
    rax = v3318;

    // 0x1422fe36e: mov rax, qword ptr [rbp - 0x50]
    rax = v3771;

    // 0x1422fe387: mov rdx, r12
    rdx = v5111;

    // 0x1422fe38a: mov r11, r12
    r11 = v5111;

    // 0x1422fe38d: xor rdx, r14
    rdx = v5331;

    // 0x1422fe394: mov rcx, rdx
    rcx = v5344;

    // 0x1422fe39b: mov rax, rdx
    rax = v5344;

    // 0x1422fe3a5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3922;

    // 0x1422fe3ac: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4025;

    // 0x1422fe3b3: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4769;

    // 0x1422fe3e2: mov r12, rdx
    r12 = v5436;

    // 0x1422fe3ef: xor r11, rax
    r11 = v5445;

    // 0x1422fe3f6: mov rcx, r11
    rcx = v5454;

    // 0x1422fe3fd: mov rbx, r11
    rbx = v5454;

    // 0x1422fe411: sub rbx, qword ptr [rbp - 0x20]
    rbx = v5494;

    // 0x1422fe415: mov rax, rbx
    rax = v5501;

    // 0x1422fe418: sub rax, r9
    rax = v5509;

    // 0x1422fe41b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5198;

    // 0x1422fe432: add r9, qword ptr [rbp - 0x80]
    r9 = v4006;

    // 0x1422fe446: mov r14, qword ptr [rbp - 0x28]
    r14 = v3240;

    // 0x1422fe453: mov rsi, r8
    rsi = v5310;

    // 0x1422fe45d: add rax, rdx
    rax = v5557;

    // 0x1422fe460: mov rcx, rax
    rcx = v5597;

    // 0x1422fe467: sub rdi, rsi
    rdi = v5222;

    // 0x1422fe47c: mov r9, qword ptr [rbp - 0x30]
    r9 = v4816;

    // 0x1422fe480: mov rdx, r9
    rdx = v5646;

    // 0x1422fe483: or rdx, r11
    rdx = v5648;

    // 0x1422fe48a: imul rdx, rdi
    rdx = v5618;

    // 0x1422fe48e: sub r10, rsi
    r10 = v5239;

    // 0x1422fe491: add rsi, rdx
    rsi = v5668;

    // 0x1422fe494: sub r10, rdx
    r10 = t1;

    // 0x1422fe497: sub rdi, rdx
    rdi = t2;

    // 0x1422fe49a: mov rax, qword ptr [rbp - 0x10]
    rax = v5185;

    // 0x1422fe49e: imul r10, rax
    r10 = v5688;

    // 0x1422fe4a2: add rsi, r10
    rsi = t3;

    // 0x1422fe4a5: sub rdi, r10
    rdi = t4;

    // 0x1422fe4a8: mov r10, r12
    r10 = v5443;

    // 0x1422fe4b3: add rdi, rsi
    rdi = v5710;

    // 0x1422fe4b6: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x1422fe4c3: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5280;

    // 0x1422fe4ca: sub r13, rsi
    r13 = t5;

    // 0x1422fe4cd: mov rdx, r10
    rdx = v5726;

    // 0x1422fe4d0: or rdx, rax
    rdx = v5704;

    // 0x1422fe4d3: or r11, rdx
    r11 = v5787;

    // 0x1422fe4d9: mov rcx, r9
    rcx = v5646;

    // 0x1422fe4dc: imul r13, r11
    r13 = v5777;

    // 0x1422fe4e0: add r13, rsi
    r13 = t6;

    // 0x1422fe4f5: mov rax, qword ptr [rbp - 0xa0]
    rax = v5226;

    // 0x1422fe4fc: sub rax, rsi
    rax = t7;

    // 0x1422fe509: add rdi, rax
    rdi = t8;

    // 0x1422fe527: or r15, r10
    r15 = v5726;

    // 0x1422fe52e: add r9, rdi
    r9 = v5864;

    // 0x1422fe544: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3799;

    // 0x1422fe54f: mov r13, qword ptr [rbp - 0x38]
    r13 = v4794;

    // 0x1422fe553: mov r10, r13
    r10 = v5930;

    // 0x1422fe556: imul r10, r9
    r10 = v5924;

    // 0x1422fe564: mov rsi, r10
    rsi = v5934;

    // 0x1422fe58a: imul rdi, rcx
    rdi = v5968;

    // 0x1422fe594: imul r9, rdx
    r9 = v5996;

    // 0x1422fe5a3: mov rdx, r8
    rdx = v5310;

    // 0x1422fe5a6: mov rax, qword ptr [rbp - 0xb0]
    rax = v5267;

    // 0x1422fe5ad: or rdx, rax
    rdx = v6029;

    // 0x1422fe5b0: lea rsi, [r8 + rax]
    rsi = v6029;

    // 0x1422fe5b4: mov rdi, rsi
    rdi = v6038;

    // 0x1422fe5c4: mov r9, r8
    r9 = v5310;

    // 0x1422fe5ca: and rdi, rdx
    rdi = t9;

    // 0x1422fe5d1: shr rax, 0x24
    rax = t10;

    // 0x1422fe5d8: or r10d, eax
    r10 = t11;

    // 0x1422fe5de: adc r8d, eax
    r8 = t12;

    // 0x1422fe5e7: sbb r8d, r10d
    r8 = t13;

    // 0x1422fe5ea: shl r8, 0x24
    r8 = t14;

    // 0x1422fe5ee: or r8, rsi
    r8 = v6133;

    // 0x1422fe5f1: mov rax, qword ptr [rbp - 0xb8]
    rax = v5241;

    // 0x1422fe5f8: sub rax, r8
    rax = t15;

    // 0x1422fe5fb: imul rax, r11
    rax = v6149;

    // 0x1422fe5ff: add rax, r8
    rax = t16;

    // 0x1422fe618: mov r9, qword ptr [rbp - 0x70]
    r9 = v2794;

    // 0x1422fe62e: mov rdx, r13
    rdx = v6190;

    // 0x1422fe635: add rdx, r8
    rdx = v6186;

    // 0x1422fe64a: add rdi, r13
    rdi = v6210;

    // 0x1422fe651: mov r10, rcx
    r10 = v5808;

    // 0x1422fe654: add rdx, rdi
    rdx = v6228;

    // 0x1422fe657: sub r13, rdi
    r13 = v6210;

    // 0x1422fe662: add rdi, r13
    rdi = v6242;

    // 0x1422fe665: add rdi, qword ptr [rbp - 0x48]
    rdi = v4703;

    // 0x1422fe66d: add r9, r13
    r9 = v6242;

    // 0x1422fe670: mov r8, qword ptr [rbp - 0x10]
    r8 = v5185;

    // 0x1422fe674: imul rdi, r8
    rdi = v6264;

    // 0x1422fe678: add rdx, rdi
    rdx = v6286;

    // 0x1422fe67e: mov r14, qword ptr [rbp - 0x50]
    r14 = v5443;

    // 0x1422fe686: add r9, rdx
    r9 = v6290;

    // 0x1422fe69f: mov rax, qword ptr [rbp - 0x40]
    rax = v5254;

    // 0x1422fe6a3: sub rax, rdx
    rax = t17;

    // 0x1422fe6b0: add rsi, rax
    rsi = t18;

    // 0x1422fe6c4: add rdi, rsi
    rdi = v6366;

    // 0x1422fe6cf: mov rax, qword ptr [rbp - 0x58]
    rax = v5293;

    // 0x1422fe6d3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5316;

    // 0x1422fe6d7: sub rax, rdx
    rax = v6393;

    // 0x1422fe6da: imul rax, r11
    rax = v6397;

    // 0x1422fe6de: add rax, rdx
    rax = v6405;

    // 0x1422fe6f7: imul rcx, r10
    rcx = v6430;

    // 0x1422fe720: add rsi, rdx
    rsi = v6470;

    // 0x1422fe735: mov rax, qword ptr [rbp - 0x20]
    rax = v5650;

    // 0x1422fe739: imul rsi, rax
    rsi = v6501;

    // 0x1422fe747: imul rcx, rax
    rcx = v6509;

    // 0x1422fe758: imul rax, r8
    rax = v6517;

    // 0x1422fe770: mov rcx, rsi
    rcx = v6505;

    // 0x1422fe77d: add rcx, rdx
    rcx = v6561;

    // 0x1422fe798: pop rbp
    rbp = v2057;

    // 0x1403ee68d: mov rsp, r12
    rsp = v5751;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5743;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5814;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5901;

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
    r9 = v6161;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6312;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6374;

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
    rdx = v6409;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ee69d: call qword ptr [rsp + 8]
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

    // 0x14045a518: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b6e0b4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b6e0c5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422fdb5c: push rbp
    *(uint8_t*)0x7fff001fee37 = t75;
    *(uint8_t*)0x7fff001fee36 = t76;
    *(uint8_t*)0x7fff001fee35 = t77;
    *(uint8_t*)0x7fff001fee34 = t78;
    *(uint8_t*)0x7fff001fee33 = t79;
    *(uint8_t*)0x7fff001fee32 = t80;
    *(uint8_t*)0x7fff001fee31 = t81;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422fdc25: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v2886;

    // 0x1422fdc48: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2942;

    // 0x1422fdc9d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fdcaf: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3132;

    // 0x1422fdcc1: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x6f5f1a43000e06b;

    // 0x1422fdcc4: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1422fdcd4: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x6f5f1a43000e06c;

    // 0x1422fdcde: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3185;

    // 0x1422fdcee: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x38e1e7689509c936;

    // 0x1422fdcf5: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3217;

    // 0x1422fdd03: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x38e1e7689509c935;

    // 0x1422fdd0d: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1422fdd27: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1422fdd40: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v3318;

    // 0x1422fde66: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdfa8ab1b8fd26e94;

    // 0x1422fde7a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3685;

    // 0x1422fdeb6: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3771;

    // 0x1422fdecf: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v3799;

    // 0x1422fdf25: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0xc9;
    *(uint8_t*)0x7fff001fee0e = 0x79;
    *(uint8_t*)0x7fff001fee0d = 0xc3;
    *(uint8_t*)0x7fff001fee0c = 0xf1;
    *(uint8_t*)0x7fff001fee0b = 0x18;
    *(uint8_t*)0x7fff001fee0a = 0xae;
    *(uint8_t*)0x7fff001fee09 = 0xfc;
    *(uint64_t*)0x7fff001fee08 = v3240;

    // 0x1422fdf34: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xed;
    *(uint64_t*)0x7fff001fed68 = v3922;

    // 0x1422fdf4e: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x1422fdf7d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x6a;
    *(uint8_t*)0x7fff001fedb6 = 0x1a;
    *(uint8_t*)0x7fff001fedb5 = 0xc0;
    *(uint8_t*)0x7fff001fedb4 = 0x5d;
    *(uint8_t*)0x7fff001fedb3 = 0x63;
    *(uint8_t*)0x7fff001fedb2 = 0x4;
    *(uint8_t*)0x7fff001fedb1 = 0xdb;
    *(uint64_t*)0x7fff001fedb0 = v4006;

    // 0x1422fdf86: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x2;
    *(uint64_t*)0x7fff001fed70 = v4025;

    // 0x1422fdfba: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4062;

    // 0x1422fe004: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe00c: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe014: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1422fe01a: mov dword ptr [rbp - 0x48], r8d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1422fe028: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1422fe05f: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe069: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe080: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe093: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe0e8: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0xb8;

    // 0x1422fe0f8: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe106: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe11a: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe129: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422fe14a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xe1;
    *(uint8_t*)0x7fff001fedee = 0x9d;
    *(uint8_t*)0x7fff001feded = 0x4d;
    *(uint8_t*)0x7fff001fedec = 0x24;
    *(uint8_t*)0x7fff001fedeb = 0x66;
    *(uint8_t*)0x7fff001fedea = 0x3f;
    *(uint8_t*)0x7fff001fede9 = 0xcc;
    *(uint64_t*)0x7fff001fede8 = v4703;

    // 0x1422fe187: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xe1;
    *(uint8_t*)0x7fff001fed8e = 0x9d;
    *(uint8_t*)0x7fff001fed8d = 0x4d;
    *(uint8_t*)0x7fff001fed8c = 0x24;
    *(uint8_t*)0x7fff001fed8b = 0x66;
    *(uint8_t*)0x7fff001fed8a = 0x3f;
    *(uint8_t*)0x7fff001fed89 = 0xcc;
    *(uint64_t*)0x7fff001fed88 = v4769;

    // 0x1422fe19e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4794;

    // 0x1422fe1a9: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4816;

    // 0x1422fe1fd: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x56;
    *(uint8_t*)0x7fff001fedd6 = 0xd9;
    *(uint8_t*)0x7fff001fedd5 = 0xce;
    *(uint8_t*)0x7fff001fedd4 = 0xf9;
    *(uint8_t*)0x7fff001fedd3 = 0x9c;
    *(uint8_t*)0x7fff001fedd2 = 0x1d;
    *(uint8_t*)0x7fff001fedd1 = 0xb7;
    *(uint64_t*)0x7fff001fedd0 = v4916;

    // 0x1422fe2e2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5185;

    // 0x1422fe2ea: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x8e;
    *(uint8_t*)0x7fff001feda6 = 0xb1;
    *(uint8_t*)0x7fff001feda5 = 0x49;
    *(uint8_t*)0x7fff001feda4 = 0x69;
    *(uint8_t*)0x7fff001feda3 = 0x8a;
    *(uint8_t*)0x7fff001feda2 = 0x23;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v5198;

    // 0x1422fe304: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t103;
    *(uint8_t*)0x7fff001fed96 = t104;
    *(uint8_t*)0x7fff001fed95 = t105;
    *(uint8_t*)0x7fff001fed94 = t106;
    *(uint8_t*)0x7fff001fed93 = t107;
    *(uint8_t*)0x7fff001fed92 = t108;
    *(uint8_t*)0x7fff001fed91 = t109;
    *(uint64_t*)0x7fff001fed90 = v5226;

    // 0x1422fe319: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t110;
    *(uint8_t*)0x7fff001fed7e = t111;
    *(uint8_t*)0x7fff001fed7d = t112;
    *(uint8_t*)0x7fff001fed7c = t113;
    *(uint8_t*)0x7fff001fed7b = t114;
    *(uint8_t*)0x7fff001fed7a = t115;
    *(uint8_t*)0x7fff001fed79 = t116;
    *(uint64_t*)0x7fff001fed78 = v5241;

    // 0x1422fe327: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t117;
    *(uint8_t*)0x7fff001fedf6 = t118;
    *(uint8_t*)0x7fff001fedf5 = t119;
    *(uint8_t*)0x7fff001fedf4 = t120;
    *(uint8_t*)0x7fff001fedf3 = t121;
    *(uint8_t*)0x7fff001fedf2 = t122;
    *(uint8_t*)0x7fff001fedf1 = t123;
    *(uint64_t*)0x7fff001fedf0 = v5254;

    // 0x1422fe332: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t124;
    *(uint8_t*)0x7fff001fed86 = t125;
    *(uint8_t*)0x7fff001fed85 = t126;
    *(uint8_t*)0x7fff001fed84 = t127;
    *(uint8_t*)0x7fff001fed83 = t128;
    *(uint8_t*)0x7fff001fed82 = t129;
    *(uint8_t*)0x7fff001fed81 = t130;
    *(uint64_t*)0x7fff001fed80 = v5267;

    // 0x1422fe340: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t131;
    *(uint8_t*)0x7fff001fed9e = t132;
    *(uint8_t*)0x7fff001fed9d = t133;
    *(uint8_t*)0x7fff001fed9c = t134;
    *(uint8_t*)0x7fff001fed9b = t135;
    *(uint8_t*)0x7fff001fed9a = t136;
    *(uint8_t*)0x7fff001fed99 = t137;
    *(uint64_t*)0x7fff001fed98 = v5280;

    // 0x1422fe34e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t138;
    *(uint8_t*)0x7fff001fedde = t139;
    *(uint8_t*)0x7fff001feddd = t140;
    *(uint8_t*)0x7fff001feddc = t141;
    *(uint8_t*)0x7fff001feddb = t142;
    *(uint8_t*)0x7fff001fedda = t143;
    *(uint8_t*)0x7fff001fedd9 = t144;
    *(uint64_t*)0x7fff001fedd8 = v5293;

    // 0x1422fe376: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5316;

    // 0x1422fe3ba: mov qword ptr [r12 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v5377;

    // 0x1422fe3d7: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x3bf7c950f7705b4d;

    // 0x1422fe463: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x95;
    *(uint8_t*)0x7fff001fee1e = 0xb;
    *(uint8_t*)0x7fff001fee1d = 0xc9;
    *(uint8_t*)0x7fff001fee1c = 0x9e;
    *(uint8_t*)0x7fff001fee1b = 0xef;
    *(uint8_t*)0x7fff001fee1a = 0x49;
    *(uint8_t*)0x7fff001fee19 = 0x2e;
    *(uint64_t*)0x7fff001fee18 = v5597;

    // 0x1422fe486: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5650;

    // 0x1422fe4ab: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5443;

    // 0x1422fe4ba: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x95;
    *(uint8_t*)0x7fff001fee46 = 0xb;
    *(uint8_t*)0x7fff001fee45 = 0xc9;
    *(uint8_t*)0x7fff001fee44 = 0x9e;
    *(uint8_t*)0x7fff001fee43 = 0xef;
    *(uint8_t*)0x7fff001fee42 = 0x49;
    *(uint8_t*)0x7fff001fee41 = 0x2e;
    *(uint64_t*)0x7fff001fee40 = v5605;

    // 0x1422fe4be: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t145;
    *(uint8_t*)0x7fff001fee4e = t146;
    *(uint8_t*)0x7fff001fee4d = t147;
    *(uint8_t*)0x7fff001fee4c = t148;
    *(uint8_t*)0x7fff001fee4b = t149;
    *(uint8_t*)0x7fff001fee4a = t150;
    *(uint8_t*)0x7fff001fee49 = t151;
    *(uint64_t*)0x7fff001fee48 = v5743;

    // 0x1422fe4e3: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t152;
    *(uint8_t*)0x7fff001fee76 = t153;
    *(uint8_t*)0x7fff001fee75 = t154;
    *(uint8_t*)0x7fff001fee74 = t155;
    *(uint8_t*)0x7fff001fee73 = t156;
    *(uint8_t*)0x7fff001fee72 = t157;
    *(uint8_t*)0x7fff001fee71 = t158;
    *(uint64_t*)0x7fff001fee70 = v5814;

    // 0x1422fe531: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = 0x4c;
    *(uint8_t*)0x7fff001fee96 = 0x2d;
    *(uint8_t*)0x7fff001fee95 = 0x65;
    *(uint8_t*)0x7fff001fee94 = 0x3b;
    *(uint8_t*)0x7fff001fee93 = 0x6b;
    *(uint8_t*)0x7fff001fee92 = 0x99;
    *(uint8_t*)0x7fff001fee91 = 0x78;
    *(uint64_t*)0x7fff001fee90 = v5901;

    // 0x1422fe59b: mov qword ptr [r12 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6008;

    // 0x1422fe5d8: or r10d, eax
    *(bytes<0>*)<sym> = t159;

    // 0x1422fe5db: cmp rdi, r9
    *(bytes<0>*)<sym> = v6061;

    // 0x1422fe5de: adc r8d, eax
    *(bytes<0>*)<sym> = t160;

    // 0x1422fe5e4: cmp rdi, rsi
    *(bytes<0>*)<sym> = v6061;

    // 0x1422fe5e7: sbb r8d, r10d
    *(bytes<0>*)<sym> = t161;

    // 0x1422fe602: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t162;
    *(uint8_t*)0x7fff001fef2e = t163;
    *(uint8_t*)0x7fff001fef2d = t164;
    *(uint8_t*)0x7fff001fef2c = t165;
    *(uint8_t*)0x7fff001fef2b = t166;
    *(uint8_t*)0x7fff001fef2a = t167;
    *(uint8_t*)0x7fff001fef29 = t168;
    *(uint64_t*)0x7fff001fef28 = v6161;

    // 0x1422fe689: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0xe1;
    *(uint8_t*)0x7fff001fef36 = 0x9d;
    *(uint8_t*)0x7fff001fef35 = 0x4d;
    *(uint8_t*)0x7fff001fef34 = 0x24;
    *(uint8_t*)0x7fff001fef33 = 0x66;
    *(uint8_t*)0x7fff001fef32 = 0x3f;
    *(uint8_t*)0x7fff001fef31 = 0xcc;
    *(uint64_t*)0x7fff001fef30 = v6312;

    // 0x1422fe6c7: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = 0xe1;
    *(uint8_t*)0x7fff001fef46 = 0x9d;
    *(uint8_t*)0x7fff001fef45 = 0x4d;
    *(uint8_t*)0x7fff001fef44 = 0x24;
    *(uint8_t*)0x7fff001fef43 = 0x66;
    *(uint8_t*)0x7fff001fef42 = 0x3f;
    *(uint8_t*)0x7fff001fef41 = 0xcc;
    *(uint64_t*)0x7fff001fef40 = v6374;

    // 0x1422fe6e1: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t169;
    *(uint8_t*)0x7fff001fefb6 = t170;
    *(uint8_t*)0x7fff001fefb5 = t171;
    *(uint8_t*)0x7fff001fefb4 = t172;
    *(uint8_t*)0x7fff001fefb3 = t173;
    *(uint8_t*)0x7fff001fefb2 = t174;
    *(uint8_t*)0x7fff001fefb1 = t175;
    *(uint64_t*)0x7fff001fefb0 = v6409;

    // 0x1422fe723: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x5f;
    *(uint8_t*)0x7fff001fefde = 0x97;
    *(uint8_t*)0x7fff001fefdd = 0x5d;
    *(uint8_t*)0x7fff001fefdc = 0x4;
    *(uint8_t*)0x7fff001fefdb = 0xa5;
    *(uint8_t*)0x7fff001fefda = 0x94;
    *(uint8_t*)0x7fff001fefd9 = 0x5f;
    *(uint64_t*)0x7fff001fefd8 = v6482;

    // 0x1403ee690: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xe6;
    *(uint64_t*)0x7fff001fee38 = 0x1403ee695;

    // 0x1403ee69d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xe6;
    *(uint64_t*)0x7fff001feff8 = 0x1403ee6a1;

    // 0xe19d4d24663fe59c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = 0xd0;
```
