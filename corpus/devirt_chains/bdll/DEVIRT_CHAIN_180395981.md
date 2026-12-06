# Devirtualized pseudocode — chain bdll_180395981

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180395981` |
| seed | `0xcf655b49fbb386ae` |
| insns_emulated | `915` |
| expected_insns | `823` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 817 |
| raw mem_writes | 1048 |
| stmts after lifting | 1865 |
| constant-only writes before fold | 1258 |
| constant-only writes after fold  | 1258 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 597 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2826 - v2820)
    t2 = (v3169 - v2970)
    t3 = (v2824 - v3714)
    t4 = (v3716 - v3732)
    t5 = (v3747 + v3739)
    t6 = (v3732 + v3714)
    t7 = (v3801 + v3757)
    t8 = (v5704 - v5706)
    t9 = (v5527 - v5706)
   t10 = (v5899 - v5897)
   t11 = (v6072 + v5897)
   t12 = (v6286 - v6000)
   t13 = (v6288 + v6296)
   t14 = (v7013 * v7011)
   t15 = (v7019 >> 0x20)
   t16 = (v7028 >> 0x3c)
   t17 = (v7021 >> (zext<64>(extract<7:0>(v7030)) & 0x3f))
   t18 = (v7037 ^ v7015)
   t19 = (v7044 * v7011)
   t20 = (v7051 ^ v7009)
   t21 = (v7062 * v7055)
   t22 = (v7068 ^ v7064)
   t23 = (v7055 * v7085)
   t24 = (v7091 ^ v7087)
   t25 = extract<63:0>(bvudiv(0x0, zext<?>(v6899)))
   t26 = extract<63:0>(bvurem(0x0, zext<?>(v6899)))
   t27 = extract<63:56>(v2059)
   t28 = extract<55:48>(v2059)
   t29 = extract<47:40>(v2059)
   t30 = extract<39:32>(v2059)
   t31 = extract<31:24>(v2059)
   t32 = extract<23:16>(v2059)
   t33 = extract<15:8>(v2059)
   t34 = extract<63:56>(v2050)
   t35 = extract<55:48>(v2050)
   t36 = extract<47:40>(v2050)
   t37 = extract<39:32>(v2050)
   t38 = extract<31:24>(v2050)
   t39 = extract<23:16>(v2050)
   t40 = extract<15:8>(v2050)
   t41 = extract<63:56>(v2056)
   t42 = extract<55:48>(v2056)
   t43 = extract<47:40>(v2056)
   t44 = extract<39:32>(v2056)
   t45 = extract<31:24>(v2056)
   t46 = extract<23:16>(v2056)
   t47 = extract<15:8>(v2056)
   t48 = extract<63:56>(v2048)
   t49 = extract<55:48>(v2048)
   t50 = extract<47:40>(v2048)
   t51 = extract<39:32>(v2048)
   t52 = extract<31:24>(v2048)
   t53 = extract<23:16>(v2048)
   t54 = extract<15:8>(v2048)
   t55 = extract<63:56>(v2049)
   t56 = extract<55:48>(v2049)
   t57 = extract<47:40>(v2049)
   t58 = extract<39:32>(v2049)
   t59 = extract<31:24>(v2049)
   t60 = extract<23:16>(v2049)
   t61 = extract<15:8>(v2049)
   t62 = extract<63:56>(v2055)
   t63 = extract<55:48>(v2055)
   t64 = extract<47:40>(v2055)
   t65 = extract<39:32>(v2055)
   t66 = extract<31:24>(v2055)
   t67 = extract<23:16>(v2055)
   t68 = extract<15:8>(v2055)
   t69 = extract<63:56>(v2054)
   t70 = extract<55:48>(v2054)
   t71 = extract<47:40>(v2054)
   t72 = extract<39:32>(v2054)
   t73 = extract<31:24>(v2054)
   t74 = extract<23:16>(v2054)
   t75 = extract<15:8>(v2054)
   t76 = extract<63:56>(v2051)
   t77 = extract<55:48>(v2051)
   t78 = extract<47:40>(v2051)
   t79 = extract<39:32>(v2051)
   t80 = extract<31:24>(v2051)
   t81 = extract<23:16>(v2051)
   t82 = extract<15:8>(v2051)
   t83 = extract<63:56>(v2247)
   t84 = extract<55:48>(v2247)
   t85 = extract<47:40>(v2247)
   t86 = extract<39:32>(v2247)
   t87 = extract<31:24>(v2247)
   t88 = extract<23:16>(v2247)
   t89 = extract<15:8>(v2247)
   t90 = extract<63:56>(v2058)
   t91 = extract<55:48>(v2058)
   t92 = extract<47:40>(v2058)
   t93 = extract<39:32>(v2058)
   t94 = extract<31:24>(v2058)
   t95 = extract<23:16>(v2058)
   t96 = extract<15:8>(v2058)
   t97 = extract<63:56>(v2053)
   t98 = extract<55:48>(v2053)
   t99 = extract<47:40>(v2053)
  t100 = extract<39:32>(v2053)
  t101 = extract<31:24>(v2053)
  t102 = extract<23:16>(v2053)
  t103 = extract<15:8>(v2053)
  t104 = extract<63:56>(v2057)
  t105 = extract<55:48>(v2057)
  t106 = extract<47:40>(v2057)
  t107 = extract<39:32>(v2057)
  t108 = extract<31:24>(v2057)
  t109 = extract<23:16>(v2057)
  t110 = extract<15:8>(v2057)
  t111 = extract<63:56>(v2805)
  t112 = extract<55:48>(v2805)
  t113 = extract<47:40>(v2805)
  t114 = extract<39:32>(v2805)
  t115 = extract<31:24>(v2805)
  t116 = extract<23:16>(v2805)
  t117 = extract<15:8>(v2805)
  t118 = extract<63:56>(v2944)
  t119 = extract<55:48>(v2944)
  t120 = extract<47:40>(v2944)
  t121 = extract<39:32>(v2944)
  t122 = extract<31:24>(v2944)
  t123 = extract<23:16>(v2944)
  t124 = extract<15:8>(v2944)
  t125 = extract<63:56>(v2957)
  t126 = extract<55:48>(v2957)
  t127 = extract<47:40>(v2957)
  t128 = extract<39:32>(v2957)
  t129 = extract<31:24>(v2957)
  t130 = extract<23:16>(v2957)
  t131 = extract<15:8>(v2957)
  t132 = extract<63:56>(v2972)
  t133 = extract<55:48>(v2972)
  t134 = extract<47:40>(v2972)
  t135 = extract<39:32>(v2972)
  t136 = extract<31:24>(v2972)
  t137 = extract<23:16>(v2972)
  t138 = extract<15:8>(v2972)
  t139 = extract<63:56>(v2985)
  t140 = extract<55:48>(v2985)
  t141 = extract<47:40>(v2985)
  t142 = extract<39:32>(v2985)
  t143 = extract<31:24>(v2985)
  t144 = extract<23:16>(v2985)
  t145 = extract<15:8>(v2985)
  t146 = extract<63:56>(v3011)
  t147 = extract<55:48>(v3011)
  t148 = extract<47:40>(v3011)
  t149 = extract<39:32>(v3011)
  t150 = extract<31:24>(v3011)
  t151 = extract<23:16>(v3011)
  t152 = extract<15:8>(v3011)
  t153 = extract<63:56>(v3026)
  t154 = extract<55:48>(v3026)
  t155 = extract<47:40>(v3026)
  t156 = extract<39:32>(v3026)
  t157 = extract<31:24>(v3026)
  t158 = extract<23:16>(v3026)
  t159 = extract<15:8>(v3026)
  t160 = extract<63:56>(v3809)
  t161 = extract<55:48>(v3809)
  t162 = extract<47:40>(v3809)
  t163 = extract<39:32>(v3809)
  t164 = extract<31:24>(v3809)
  t165 = extract<23:16>(v3809)
  t166 = extract<15:8>(v3809)
  t167 = extract<63:56>(v5882)
  t168 = extract<55:48>(v5882)
  t169 = extract<47:40>(v5882)
  t170 = extract<39:32>(v5882)
  t171 = extract<31:24>(v5882)
  t172 = extract<23:16>(v5882)
  t173 = extract<15:8>(v5882)
  t174 = extract<63:56>(v6076)
  t175 = extract<55:48>(v6076)
  t176 = extract<47:40>(v6076)
  t177 = extract<39:32>(v6076)
  t178 = extract<31:24>(v6076)
  t179 = extract<23:16>(v6076)
  t180 = extract<15:8>(v6076)
  t181 = extract<63:56>(v6935)
  t182 = extract<55:48>(v6935)
  t183 = extract<47:40>(v6935)
  t184 = extract<39:32>(v6935)
  t185 = extract<31:24>(v6935)
  t186 = extract<23:16>(v6935)
  t187 = extract<15:8>(v6935)
  t188 = extract<63:56>(v6893)
  t189 = extract<55:48>(v6893)
  t190 = extract<47:40>(v6893)
  t191 = extract<39:32>(v6893)
  t192 = extract<31:24>(v6893)
  t193 = extract<23:16>(v6893)
  t194 = extract<15:8>(v6893)
  t195 = extract<63:56>(v6927)
  t196 = extract<55:48>(v6927)
  t197 = extract<47:40>(v6927)
  t198 = extract<39:32>(v6927)
  t199 = extract<31:24>(v6927)
  t200 = extract<23:16>(v6927)
  t201 = extract<15:8>(v6927)
  t202 = (v6921 & v7070)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18017b925: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180892d92: mov rbp, rsp
    rbp = v2770;

    // 0x180892d9c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180892da4: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180892dad: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180892db2: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x180892dba: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180892dc9: mov r10, rcx
    r10 = v2824;

    // 0x180892dcc: sub r10, r8
    r10 = t1;

    // 0x180892e07: mov r15, r9
    r15 = v2886;

    // 0x180892e25: or r9, rdi
    r9 = v2907;

    // 0x180892e28: mov r14, rdi
    r14 = v2867;

    // 0x180892e2b: imul r10, r9
    r10 = v2828;

    // 0x180892e33: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180892e3f: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180892e4e: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x180892e56: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180892e65: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180892e83: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180892e92: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180892e9a: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180892eb4: mov r10, r8
    r10 = v3039;

    // 0x180892ed0: or r8, r11
    r8 = v3054;

    // 0x180892ef0: mov rax, rcx
    rax = v2824;

    // 0x180892ef6: imul rax, r9
    rax = v3127;

    // 0x180892f18: mov rax, rcx
    rax = v2824;

    // 0x180892f1b: sub rax, rdi
    rax = t2;

    // 0x180892f1e: imul rax, r9
    rax = v3171;

    // 0x180892f33: mov r10, rcx
    r10 = v2824;

    // 0x180892f39: mov rdi, r10
    rdi = v3205;

    // 0x180892f4c: imul r8, r9
    r8 = v3225;

    // 0x180892faf: mov r12, r15
    r12 = v2888;

    // 0x180892fba: add r8, rax
    r8 = v3298;

    // 0x180892fda: mov r15, r14
    r15 = v2927;

    // 0x180892ff9: mov r14, r11
    r14 = v3418;

    // 0x18089300c: sub rax, rdi
    rax = v3431;

    // 0x180893026: add r8, rdi
    r8 = v3457;

    // 0x180893031: add r8, r11
    r8 = v3476;

    // 0x180893041: mov rdi, rsi
    rdi = v3024;

    // 0x180893054: mov r13, r11
    r13 = v3528;

    // 0x180893090: add rdi, rax
    rdi = v3572;

    // 0x1808930c8: sub rax, r10
    rax = v3660;

    // 0x1808930db: add rdi, r10
    rdi = v3686;

    // 0x1808930e2: add rdi, r11
    rdi = v3694;

    // 0x1808930e5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3026;

    // 0x1808930e9: sub rcx, rdx
    rcx = t3;

    // 0x1808930ec: mov r12, r9
    r12 = v2920;

    // 0x1808930ef: imul r12, rcx
    r12 = v3716;

    // 0x180893100: sub rcx, rax
    rcx = t4;

    // 0x18089310d: add r11, rcx
    r11 = t5;

    // 0x180893110: imul r11, r9
    r11 = v3749;

    // 0x18089311e: mov r14, rsi
    r14 = v3024;

    // 0x180893121: xor r14, rbx
    r14 = v3761;

    // 0x180893128: mov rcx, r14
    rcx = v3772;

    // 0x18089312f: mov r10, r14
    r10 = v3772;

    // 0x180893136: shr r10, cl
    r10 = v3787;

    // 0x180893139: add rax, rdx
    rax = t6;

    // 0x18089313c: add rax, r11
    rax = t7;

    // 0x180893154: mov rbx, rsi
    rbx = v3024;

    // 0x180893157: xor rbx, r11
    rbx = v3839;

    // 0x18089315e: mov rcx, rbx
    rcx = v3850;

    // 0x180893165: mov rax, rbx
    rax = v3850;

    // 0x180893179: mov rdx, rsi
    rdx = v3024;

    // 0x18089317c: xor rdx, r14
    rdx = v3879;

    // 0x180893183: mov rcx, rdx
    rcx = v3890;

    // 0x18089318a: mov r15, rdx
    r15 = v3890;

    // 0x1808931a2: mov r11, r9
    r11 = v2920;

    // 0x1808931a5: imul r11, r13
    r11 = v3536;

    // 0x1808931e6: mov r14, rsi
    r14 = v3024;

    // 0x1808931e9: xor r14, rdx
    r14 = v4015;

    // 0x1808931f0: mov rcx, r14
    rcx = v4026;

    // 0x1808931f7: mov r15, r14
    r15 = v4026;

    // 0x180893234: xor rsi, rdx
    rsi = v4114;

    // 0x18089323b: mov rcx, rsi
    rcx = v4123;

    // 0x180893242: mov rbx, rsi
    rbx = v4123;

    // 0x180893281: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3026;

    // 0x180893285: mov r8, qword ptr [r12 + rcx]
    r8 = v3264;

    // 0x18089329a: mov r11, rax
    r11 = v4221;

    // 0x1808932ab: mov rax, r8
    rax = v4206;

    // 0x1808932b5: mov rcx, rax
    rcx = v4252;

    // 0x1808932bc: mov rdx, rax
    rdx = v4252;

    // 0x1808932d3: mov rsi, r8
    rsi = v4206;

    // 0x1808932d6: mov r10, r8
    r10 = v4206;

    // 0x1808932e0: mov rcx, rsi
    rcx = v4301;

    // 0x1808932e7: mov r8, rsi
    r8 = v4301;

    // 0x180893309: mov rsi, r10
    rsi = v4292;

    // 0x180893313: mov rcx, rsi
    rcx = v4363;

    // 0x18089331a: mov rdi, rsi
    rdi = v4363;

    // 0x18089335a: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2822;

    // 0x180893360: mov r11, qword ptr [rbp - 0x18]
    r11 = v2888;

    // 0x180893378: sub r8, r9
    r8 = v4478;

    // 0x18089337f: mov rax, rcx
    rax = v4394;

    // 0x180893392: mov rdi, r10
    rdi = v4292;

    // 0x180893395: mov r14, r10
    r14 = v4292;

    // 0x1808933a6: mov rcx, rdi
    rcx = v4527;

    // 0x1808933ad: mov r10, rdi
    r10 = v4527;

    // 0x1808933be: mov rsi, r11
    rsi = v4458;

    // 0x1808933e9: mov rdi, rcx
    rdi = v4609;

    // 0x1808933fa: mov rsi, r14
    rsi = v4507;

    // 0x180893404: mov rcx, rsi
    rcx = v4640;

    // 0x18089340b: mov r10, rsi
    r10 = v4640;

    // 0x180893412: shr r10, cl
    r10 = v4655;

    // 0x180893426: add r8, r9
    r8 = v4450;

    // 0x180893429: mov rax, r10
    rax = v4680;

    // 0x18089342c: sub rax, r8
    rax = v4706;

    // 0x180893446: mov rsi, r13
    rsi = v4202;

    // 0x180893449: xor rsi, rax
    rsi = v4726;

    // 0x180893450: mov rcx, rsi
    rcx = v4737;

    // 0x180893457: mov rdx, rsi
    rdx = v4737;

    // 0x180893465: add r10, r8
    r10 = v4698;

    // 0x180893479: mov rdi, r13
    rdi = v4202;

    // 0x18089347c: xor rdi, rsi
    rdi = v4789;

    // 0x180893483: mov rcx, rdi
    rcx = v4800;

    // 0x18089348a: mov rax, rdi
    rax = v4800;

    // 0x1808934a8: mov rdi, r13
    rdi = v4202;

    // 0x1808934ab: xor rdi, rsi
    rdi = v4847;

    // 0x1808934b2: mov rcx, rdi
    rcx = v4858;

    // 0x1808934b9: mov r8, rdi
    r8 = v4858;

    // 0x1808934d0: mov rdx, rcx
    rdx = v4889;

    // 0x1808934f5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2927;

    // 0x1808934fd: mov r12, rbx
    r12 = v4454;

    // 0x18089350a: sub r11, r10
    r11 = v4960;

    // 0x180893518: mov rcx, rdx
    rcx = v4896;

    // 0x18089352e: mov rdi, r13
    rdi = v4202;

    // 0x180893531: xor rdi, rsi
    rdi = v5005;

    // 0x180893538: mov rcx, rdi
    rcx = v5016;

    // 0x18089353f: mov r8, rdi
    r8 = v5016;

    // 0x180893565: mov r9, rcx
    r9 = v5079;

    // 0x180893572: mov rdi, r13
    rdi = v4202;

    // 0x180893575: xor rdi, rsi
    rdi = v5083;

    // 0x18089357c: mov rcx, rdi
    rcx = v5094;

    // 0x180893583: mov r8, rdi
    r8 = v5094;

    // 0x180893593: mov r14, r9
    r14 = v5125;

    // 0x1808935ab: mov rax, r8
    rax = v5156;

    // 0x1808935ae: sub rax, r10
    rax = v5174;

    // 0x1808935b1: sub rax, r11
    rax = v5176;

    // 0x1808935be: mov rdi, r13
    rdi = v4202;

    // 0x1808935c1: xor rdi, rdx
    rdi = v5192;

    // 0x1808935c8: mov rcx, rdi
    rcx = v5203;

    // 0x1808935cf: mov rsi, rdi
    rsi = v5203;

    // 0x1808935f7: mov rdi, r13
    rdi = v4202;

    // 0x1808935fa: xor rdi, rax
    rdi = v5253;

    // 0x180893601: mov rcx, rdi
    rcx = v5264;

    // 0x180893608: mov rdx, rdi
    rdx = v5264;

    // 0x180893633: mov rdi, r13
    rdi = v4202;

    // 0x180893636: xor rdi, rsi
    rdi = v5320;

    // 0x18089363d: mov rcx, rdi
    rcx = v5331;

    // 0x180893644: mov rbx, rdi
    rbx = v5331;

    // 0x18089366c: mov r8, qword ptr [rbp - 0x38]
    r8 = v3420;

    // 0x180893677: add rsi, r10
    rsi = v4770;

    // 0x180893684: sub rdi, rsi
    rdi = v5412;

    // 0x1808936a2: mov r12, r13
    r12 = v4202;

    // 0x1808936a5: xor r12, rax
    r12 = v5448;

    // 0x1808936ac: mov rcx, r12
    rcx = v5459;

    // 0x1808936b3: mov r14, r12
    r14 = v5459;

    // 0x1808936e1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3809;

    // 0x1808936e5: mov rax, qword ptr [rax + rcx]
    rax = v3264;

    // 0x180893703: mov r14, r13
    r14 = v4202;

    // 0x180893706: xor r14, rbx
    r14 = v5542;

    // 0x18089370d: mov rcx, r14
    rcx = v5553;

    // 0x180893714: mov r12, r14
    r12 = v5553;

    // 0x180893728: sub r12, r10
    r12 = v5593;

    // 0x18089372b: sub r12, r11
    r12 = v5600;

    // 0x18089372e: sub r12, r9
    r12 = v5608;

    // 0x180893731: sub r12, rdi
    r12 = v5616;

    // 0x180893741: add rsi, qword ptr [rbp - 0x70]
    rsi = v2792;

    // 0x180893745: add rsi, rdi
    rsi = v5642;

    // 0x18089375d: add rcx, rdx
    rcx = v5660;

    // 0x180893760: mov rdi, rcx
    rdi = v5683;

    // 0x180893767: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2805;

    // 0x18089376b: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2972;

    // 0x180893772: sub rcx, rsi
    rcx = t8;

    // 0x180893775: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4221;

    // 0x18089377d: sub rax, rsi
    rax = t9;

    // 0x180893780: sub rax, rdx
    rax = v5722;

    // 0x180893783: mov r14, qword ptr [rbp - 0x90]
    r14 = v4460;

    // 0x18089378e: add rax, rdx
    rax = v5718;

    // 0x180893791: add rsi, rax
    rsi = v5706;

    // 0x180893794: sub rcx, rax
    rcx = v5708;

    // 0x180893797: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4609;

    // 0x18089379f: add rsi, rdx
    rsi = v5752;

    // 0x1808937a2: add rax, rdx
    rax = v5770;

    // 0x1808937a5: sub rcx, rdx
    rcx = v5760;

    // 0x1808937ab: mov rdx, rax
    rdx = v5798;

    // 0x1808937ae: mov r12, qword ptr [rbp - 0x78]
    r12 = v4970;

    // 0x1808937b6: add rsi, rdx
    rsi = v5774;

    // 0x1808937b9: sub rcx, rdx
    rcx = v5790;

    // 0x1808937bc: sub rax, rdx
    rax = v5798;

    // 0x1808937bf: mov r11, qword ptr [rbp - 0x18]
    r11 = v5125;

    // 0x1808937c7: add rsi, rcx
    rsi = v5814;

    // 0x1808937ca: sub rax, rcx
    rax = v5830;

    // 0x1808937cd: or r8, qword ptr [rbp - 0x28]
    r8 = v5422;

    // 0x1808937d9: add rax, rsi
    rax = v5844;

    // 0x1808937e0: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2944;

    // 0x1808937e7: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3011;

    // 0x1808937ee: sub r8, rcx
    r8 = t10;

    // 0x180893809: mov r15, r14
    r15 = v5738;

    // 0x18089380f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4585;

    // 0x180893827: mov r14, qword ptr [rbp - 0x60]
    r14 = v2673;

    // 0x180893840: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2822;

    // 0x180893854: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2907;

    // 0x18089385b: or r9, rdi
    r9 = v6020;

    // 0x180893871: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5860;

    // 0x180893875: or rdx, rsi
    rdx = v6056;

    // 0x180893878: imul rdx, r8
    rdx = v5901;

    // 0x18089387c: add rdx, rcx
    rdx = t11;

    // 0x18089387f: mov r10, r14
    r10 = v5968;

    // 0x180893886: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2957;

    // 0x18089388d: sub rcx, r13
    rcx = v6097;

    // 0x180893890: mov r8, qword ptr [rbp - 0x58]
    r8 = v4221;

    // 0x180893894: mov rdx, r8
    rdx = v6107;

    // 0x18089389b: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3264;

    // 0x1808938a2: sub rdi, r13
    rdi = v6115;

    // 0x1808938a5: sub rdi, rdx
    rdi = v6117;

    // 0x1808938ac: add rdi, rdx
    rdi = v6111;

    // 0x1808938af: add r13, rdi
    r13 = v6137;

    // 0x1808938b2: sub rcx, rdi
    rcx = v6099;

    // 0x1808938b5: mov r14, qword ptr [rbp - 0x10]
    r14 = v4609;

    // 0x1808938b9: mov rdx, r14
    rdx = v6161;

    // 0x1808938c0: add r13, rdx
    r13 = v6165;

    // 0x1808938c3: add rdi, rdx
    rdi = v6165;

    // 0x1808938c6: sub rcx, rdx
    rcx = v6153;

    // 0x1808938cc: mov rdx, rdi
    rdx = v6193;

    // 0x1808938d3: add r13, rdx
    r13 = v6203;

    // 0x1808938d6: sub rcx, rdx
    rcx = v6185;

    // 0x1808938d9: sub rdi, rdx
    rdi = v6193;

    // 0x1808938e0: add r13, rcx
    r13 = v6231;

    // 0x1808938e3: sub rdi, rcx
    rdi = v6223;

    // 0x1808938ea: add rdi, r13
    rdi = v6235;

    // 0x180893910: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2985;

    // 0x180893917: sub rcx, rax
    rcx = t12;

    // 0x180893924: add rcx, r11
    rcx = t13;

    // 0x18089392b: add rax, r8
    rax = v6000;

    // 0x18089392e: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4292;

    // 0x18089393b: mov r13, r15
    r13 = v5936;

    // 0x180893942: add r8, rdx
    r8 = v6338;

    // 0x180893945: sub rcx, r8
    rcx = v6298;

    // 0x180893948: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3955;

    // 0x18089394f: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4680;

    // 0x180893970: add r15, rdi
    r15 = v6380;

    // 0x180893977: or r9, r12
    r9 = v6022;

    // 0x18089397a: or r9, r14
    r9 = v6394;

    // 0x180893981: sub rdi, r15
    rdi = v6282;

    // 0x18089398e: add r8, rdi
    r8 = v6420;

    // 0x180893999: mov r13, qword ptr [rbp - 0x118]
    r13 = v2998;

    // 0x1808939a3: sub r13, rdx
    r13 = v6440;

    // 0x1808939a6: sub r13, r14
    r13 = v6448;

    // 0x1808939ac: add rdx, rax
    rdx = v6310;

    // 0x1808939af: sub rcx, r14
    rcx = v6350;

    // 0x1808939b2: add rdx, r14
    rdx = v6472;

    // 0x1808939b5: mov rax, r13
    rax = v6464;

    // 0x1808939bc: sub rcx, rax
    rcx = v6480;

    // 0x1808939bf: sub r13, rax
    r13 = v6464;

    // 0x1808939c2: add rdx, rax
    rdx = v6488;

    // 0x1808939c5: mov r11, qword ptr [rbp - 0x18]
    r11 = v5125;

    // 0x1808939cd: sub r13, rcx
    r13 = v6510;

    // 0x1808939d0: add rdx, rcx
    rdx = v6518;

    // 0x1808939e0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5860;

    // 0x1808939e8: add rax, r13
    rax = v6550;

    // 0x1808939eb: mov r14, qword ptr [rbp - 0x60]
    r14 = v2673;

    // 0x1808939f6: or r9, r11
    r9 = v6401;

    // 0x1808939f9: or r9, rcx
    r9 = v6585;

    // 0x1808939fc: imul r9, qword ptr [rbp - 0xe8]
    r9 = v3528;

    // 0x180893a0f: mov rax, qword ptr [rbp - 0xb0]
    rax = v5156;

    // 0x180893a19: sub rax, rbx
    rax = v6624;

    // 0x180893a1c: mov rdx, rax
    rdx = v6632;

    // 0x180893a30: add rsi, rbx
    rsi = v6652;

    // 0x180893a33: mov rcx, rsi
    rcx = v6660;

    // 0x180893a47: add rsi, rax
    rsi = v6672;

    // 0x180893a51: sub rdi, r8
    rdi = v6412;

    // 0x180893a5e: add rax, rdi
    rax = v6711;

    // 0x180893a65: sub rdi, rax
    rdi = v6703;

    // 0x180893a72: add rsi, rdi
    rsi = v6733;

    // 0x180893a79: sub rdi, rsi
    rdi = v6725;

    // 0x180893a86: add r9, rdi
    r9 = v6755;

    // 0x180893a8e: sub rdi, r9
    rdi = v6747;

    // 0x180893a9b: add r11, rdi
    r11 = v6777;

    // 0x180893aa3: add r10, qword ptr [rbp - 0xf8]
    r10 = v2818;

    // 0x180893aaa: add r10, r15
    r10 = v6791;

    // 0x180893aad: add r10, r8
    r10 = v6799;

    // 0x180893ab0: add r10, rax
    r10 = v6807;

    // 0x180893ab3: add r10, rsi
    r10 = v6815;

    // 0x180893ab6: add r10, r9
    r10 = v6823;

    // 0x180893ab9: add r10, r11
    r10 = v6831;

    // 0x180893acd: mov r12, r14
    r12 = v6572;

    // 0x180893ad7: pop rbp
    rbp = v2057;

    // 0x1803aa1c2: mov rsp, r12
    rsp = v6865;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5882;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6076;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6255;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6564;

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
    rax = v6603;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6909;

    // 0x18014a178: mov rax, rcx
    rax = v6907;

    // 0x18014a185: mov rsi, rcx
    rsi = v6907;

    // 0x18014a188: imul rsi, r11
    rsi = t14;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7015;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t15;

    // 0x18014a193: mov rcx, rsi
    rcx = v7015;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t16;

    // 0x18014a19a: shr rdx, cl
    rdx = t17;

    // 0x18014a19d: xor rdx, rsi
    rdx = t18;

    // 0x18014a1a0: imul rdx, r11
    rdx = t19;

    // 0x18014a1a4: xor rdx, rax
    rdx = t20;

    // 0x18014a1b1: imul rax, rdx
    rax = t21;

    // 0x18014a1bf: xor rcx, rax
    rcx = t22;

    // 0x18014a1d1: imul rdx, rax
    rdx = t23;

    // 0x18014a1df: xor rsi, rdx
    rsi = t24;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7070;

    // 0x18014a1ea: mov rax, r11
    rax = v7100;

    // 0x18014a1f0: div r8
    rax = t25;
    rdx = t26;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t27;
    *(uint8_t*)0x7fff001fee4e = t28;
    *(uint8_t*)0x7fff001fee4d = t29;
    *(uint8_t*)0x7fff001fee4c = t30;
    *(uint8_t*)0x7fff001fee4b = t31;
    *(uint8_t*)0x7fff001fee4a = t32;
    *(uint8_t*)0x7fff001fee49 = t33;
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
    *(uint8_t*)0x7fff001fee7f = t34;
    *(uint8_t*)0x7fff001fee7e = t35;
    *(uint8_t*)0x7fff001fee7d = t36;
    *(uint8_t*)0x7fff001fee7c = t37;
    *(uint8_t*)0x7fff001fee7b = t38;
    *(uint8_t*)0x7fff001fee7a = t39;
    *(uint8_t*)0x7fff001fee79 = t40;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t41;
    *(uint8_t*)0x7fff001fee26 = t42;
    *(uint8_t*)0x7fff001fee25 = t43;
    *(uint8_t*)0x7fff001fee24 = t44;
    *(uint8_t*)0x7fff001fee23 = t45;
    *(uint8_t*)0x7fff001fee22 = t46;
    *(uint8_t*)0x7fff001fee21 = t47;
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
    *(uint8_t*)0x7fff001feebf = t48;
    *(uint8_t*)0x7fff001feebe = t49;
    *(uint8_t*)0x7fff001feebd = t50;
    *(uint8_t*)0x7fff001feebc = t51;
    *(uint8_t*)0x7fff001feebb = t52;
    *(uint8_t*)0x7fff001feeba = t53;
    *(uint8_t*)0x7fff001feeb9 = t54;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t55;
    *(uint8_t*)0x7fff001feec6 = t56;
    *(uint8_t*)0x7fff001feec5 = t57;
    *(uint8_t*)0x7fff001feec4 = t58;
    *(uint8_t*)0x7fff001feec3 = t59;
    *(uint8_t*)0x7fff001feec2 = t60;
    *(uint8_t*)0x7fff001feec1 = t61;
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
    *(uint8_t*)0x7fff001feee7 = t62;
    *(uint8_t*)0x7fff001feee6 = t63;
    *(uint8_t*)0x7fff001feee5 = t64;
    *(uint8_t*)0x7fff001feee4 = t65;
    *(uint8_t*)0x7fff001feee3 = t66;
    *(uint8_t*)0x7fff001feee2 = t67;
    *(uint8_t*)0x7fff001feee1 = t68;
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
    *(uint8_t*)0x7fff001feeff = t69;
    *(uint8_t*)0x7fff001feefe = t70;
    *(uint8_t*)0x7fff001feefd = t71;
    *(uint8_t*)0x7fff001feefc = t72;
    *(uint8_t*)0x7fff001feefb = t73;
    *(uint8_t*)0x7fff001feefa = t74;
    *(uint8_t*)0x7fff001feef9 = t75;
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
    *(uint8_t*)0x7fff001fef0f = t76;
    *(uint8_t*)0x7fff001fef0e = t77;
    *(uint8_t*)0x7fff001fef0d = t78;
    *(uint8_t*)0x7fff001fef0c = t79;
    *(uint8_t*)0x7fff001fef0b = t80;
    *(uint8_t*)0x7fff001fef0a = t81;
    *(uint8_t*)0x7fff001fef09 = t82;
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
    *(uint8_t*)0x7fff001fef37 = t83;
    *(uint8_t*)0x7fff001fef36 = t84;
    *(uint8_t*)0x7fff001fef35 = t85;
    *(uint8_t*)0x7fff001fef34 = t86;
    *(uint8_t*)0x7fff001fef33 = t87;
    *(uint8_t*)0x7fff001fef32 = t88;
    *(uint8_t*)0x7fff001fef31 = t89;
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
    *(uint8_t*)0x7fff001fef67 = t90;
    *(uint8_t*)0x7fff001fef66 = t91;
    *(uint8_t*)0x7fff001fef65 = t92;
    *(uint8_t*)0x7fff001fef64 = t93;
    *(uint8_t*)0x7fff001fef63 = t94;
    *(uint8_t*)0x7fff001fef62 = t95;
    *(uint8_t*)0x7fff001fef61 = t96;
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
    *(uint8_t*)0x7fff001fef7f = t97;
    *(uint8_t*)0x7fff001fef7e = t98;
    *(uint8_t*)0x7fff001fef7d = t99;
    *(uint8_t*)0x7fff001fef7c = t100;
    *(uint8_t*)0x7fff001fef7b = t101;
    *(uint8_t*)0x7fff001fef7a = t102;
    *(uint8_t*)0x7fff001fef79 = t103;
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
    *(uint8_t*)0x7fff001fefbf = t104;
    *(uint8_t*)0x7fff001fefbe = t105;
    *(uint8_t*)0x7fff001fefbd = t106;
    *(uint8_t*)0x7fff001fefbc = t107;
    *(uint8_t*)0x7fff001fefbb = t108;
    *(uint8_t*)0x7fff001fefba = t109;
    *(uint8_t*)0x7fff001fefb9 = t110;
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

    // 0x180395998: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18017b936: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18017b947: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180892d91: push rbp
    *(uint8_t*)0x7fff001fee37 = t104;
    *(uint8_t*)0x7fff001fee36 = t105;
    *(uint8_t*)0x7fff001fee35 = t106;
    *(uint8_t*)0x7fff001fee34 = t107;
    *(uint8_t*)0x7fff001fee33 = t108;
    *(uint8_t*)0x7fff001fee32 = t109;
    *(uint8_t*)0x7fff001fee31 = t110;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180892da0: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x7c;
    *(uint8_t*)0x7fff001fedc6 = 0xd6;
    *(uint8_t*)0x7fff001fedc5 = 0x5e;
    *(uint8_t*)0x7fff001fedc4 = 0x85;
    *(uint8_t*)0x7fff001fedc3 = 0xa1;
    *(uint8_t*)0x7fff001fedc2 = 0xc9;
    *(uint8_t*)0x7fff001fedc1 = 0x2a;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x180892da9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t111;
    *(uint8_t*)0x7fff001fee16 = t112;
    *(uint8_t*)0x7fff001fee15 = t113;
    *(uint8_t*)0x7fff001fee14 = t114;
    *(uint8_t*)0x7fff001fee13 = t115;
    *(uint8_t*)0x7fff001fee12 = t116;
    *(uint8_t*)0x7fff001fee11 = t117;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x180892dd9: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8285e7788e590241;

    // 0x180892dec: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8285e7788e590242;

    // 0x180892e00: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf98345ad86b67244;

    // 0x180892e17: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf98345ad86b67243;

    // 0x180892e1e: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2907;

    // 0x180892e2f: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x180892e38: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t118;
    *(uint8_t*)0x7fff001fed56 = t119;
    *(uint8_t*)0x7fff001fed55 = t120;
    *(uint8_t*)0x7fff001fed54 = t121;
    *(uint8_t*)0x7fff001fed53 = t122;
    *(uint8_t*)0x7fff001fed52 = t123;
    *(uint8_t*)0x7fff001fed51 = t124;
    *(uint64_t*)0x7fff001fed50 = v2944;

    // 0x180892e47: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t125;
    *(uint8_t*)0x7fff001fed2e = t126;
    *(uint8_t*)0x7fff001fed2d = t127;
    *(uint8_t*)0x7fff001fed2c = t128;
    *(uint8_t*)0x7fff001fed2b = t129;
    *(uint8_t*)0x7fff001fed2a = t130;
    *(uint8_t*)0x7fff001fed29 = t131;
    *(uint64_t*)0x7fff001fed28 = v2957;

    // 0x180892e5e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t132;
    *(uint8_t*)0x7fff001fed6e = t133;
    *(uint8_t*)0x7fff001fed6d = t134;
    *(uint8_t*)0x7fff001fed6c = t135;
    *(uint8_t*)0x7fff001fed6b = t136;
    *(uint8_t*)0x7fff001fed6a = t137;
    *(uint8_t*)0x7fff001fed69 = t138;
    *(uint64_t*)0x7fff001fed68 = v2972;

    // 0x180892e6d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t139;
    *(uint8_t*)0x7fff001fed26 = t140;
    *(uint8_t*)0x7fff001fed25 = t141;
    *(uint8_t*)0x7fff001fed24 = t142;
    *(uint8_t*)0x7fff001fed23 = t143;
    *(uint8_t*)0x7fff001fed22 = t144;
    *(uint8_t*)0x7fff001fed21 = t145;
    *(uint64_t*)0x7fff001fed20 = v2985;

    // 0x180892e7c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v2998;

    // 0x180892e8b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t146;
    *(uint8_t*)0x7fff001fed5e = t147;
    *(uint8_t*)0x7fff001fed5d = t148;
    *(uint8_t*)0x7fff001fed5c = t149;
    *(uint8_t*)0x7fff001fed5b = t150;
    *(uint8_t*)0x7fff001fed5a = t151;
    *(uint8_t*)0x7fff001fed59 = t152;
    *(uint64_t*)0x7fff001fed58 = v3011;

    // 0x180892ea2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t153;
    *(uint8_t*)0x7fff001fee26 = t154;
    *(uint8_t*)0x7fff001fee25 = t155;
    *(uint8_t*)0x7fff001fee24 = t156;
    *(uint8_t*)0x7fff001fee23 = t157;
    *(uint8_t*)0x7fff001fee22 = t158;
    *(uint8_t*)0x7fff001fee21 = t159;
    *(uint64_t*)0x7fff001fee20 = v3026;

    // 0x180892ec5: cmp r11, r10
    *(bytes<0>*)<sym> = v3054;

    // 0x180892efa: mov qword ptr [rax + r8], r10
    *(uint64_t*)0x7fff001fed10 = v3117;

    // 0x180892f22: mov qword ptr [rax + rdi], r8
    *(uint64_t*)0x7fff001fed10 = v3161;

    // 0x180892f70: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x70;
    *(uint8_t*)0x7fff001fed46 = 0xbb;
    *(uint8_t*)0x7fff001fed45 = 0xa5;
    *(uint8_t*)0x7fff001fed44 = 0x56;
    *(uint8_t*)0x7fff001fed43 = 0xec;
    *(uint8_t*)0x7fff001fed42 = 0x7f;
    *(uint8_t*)0x7fff001fed41 = 0x72;
    *(uint64_t*)0x7fff001fed40 = v3264;

    // 0x180892f81: mov qword ptr [rdi + rax], r8
    *(uint8_t*)0x7fff001fed17 = 0x70;
    *(uint8_t*)0x7fff001fed16 = 0xbb;
    *(uint8_t*)0x7fff001fed15 = 0xa5;
    *(uint8_t*)0x7fff001fed14 = 0x56;
    *(uint8_t*)0x7fff001fed13 = 0xec;
    *(uint8_t*)0x7fff001fed12 = 0x7f;
    *(uint8_t*)0x7fff001fed11 = 0x72;
    *(uint64_t*)0x7fff001fed10 = v3264;

    // 0x180892fb2: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2888;

    // 0x180892fdd: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2927;

    // 0x180892ff2: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x5469baeadebdbec6;

    // 0x18089301f: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x18089302d: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3420;

    // 0x180893057: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0xae;
    *(uint8_t*)0x7fff001fed4e = 0xbb;
    *(uint8_t*)0x7fff001fed4d = 0xa9;
    *(uint8_t*)0x7fff001fed4c = 0x58;
    *(uint8_t*)0x7fff001fed4b = 0xe4;
    *(uint8_t*)0x7fff001fed4a = 0xf;
    *(uint8_t*)0x7fff001fed49 = 0xdf;
    *(uint64_t*)0x7fff001fed48 = v3528;

    // 0x18089306b: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x51;
    *(uint8_t*)0x7fff001fedce = 0x44;
    *(uint8_t*)0x7fff001fedcd = 0x56;
    *(uint8_t*)0x7fff001fedcc = 0xa7;
    *(uint8_t*)0x7fff001fedcb = 0x1b;
    *(uint8_t*)0x7fff001fedca = 0xf0;
    *(uint8_t*)0x7fff001fedc9 = 0x20;
    *(uint64_t*)0x7fff001fedc8 = v3551;

    // 0x1808930c1: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x26;
    *(uint8_t*)0x7fff001fede6 = 0xe9;
    *(uint8_t*)0x7fff001fede5 = 0xfb;
    *(uint8_t*)0x7fff001fede4 = 0xf5;
    *(uint8_t*)0x7fff001fede3 = 0x20;
    *(uint8_t*)0x7fff001fede2 = 0x4b;
    *(uint8_t*)0x7fff001fede1 = 0xfb;
    *(uint64_t*)0x7fff001fede0 = v2822;

    // 0x18089313f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t160;
    *(uint8_t*)0x7fff001fee06 = t161;
    *(uint8_t*)0x7fff001fee05 = t162;
    *(uint8_t*)0x7fff001fee04 = t163;
    *(uint8_t*)0x7fff001fee03 = t164;
    *(uint8_t*)0x7fff001fee02 = t165;
    *(uint8_t*)0x7fff001fee01 = t166;
    *(uint64_t*)0x7fff001fee00 = v3809;

    // 0x1808931b0: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x22;
    *(uint8_t*)0x7fff001fed66 = 0x1e;
    *(uint8_t*)0x7fff001fed65 = 0xcd;
    *(uint8_t*)0x7fff001fed64 = 0xac;
    *(uint8_t*)0x7fff001fed63 = 0xca;
    *(uint8_t*)0x7fff001fed62 = 0xe0;
    *(uint8_t*)0x7fff001fed61 = 0x92;
    *(uint64_t*)0x7fff001fed60 = v3955;

    // 0x1808931d9: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x18089321d: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x1;
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x180893256: mov qword ptr [rcx + r8], r11
    *(uint8_t*)0x180320787 = 0x0;
    *(uint8_t*)0x180320786 = 0x0;
    *(uint8_t*)0x180320785 = 0x0;
    *(uint8_t*)0x180320784 = 0x0;
    *(uint8_t*)0x180320783 = 0x0;
    *(uint8_t*)0x180320782 = 0x0;
    *(uint8_t*)0x180320781 = 0x0;
    *(uint64_t*)0x180320780 = v3947;

    // 0x180893270: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd0f9c55f88f65ec4;

    // 0x18089328c: mov dword ptr [rbp - 0x3c], eax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint32_t*)0x7fff001fedf4 = 0x1;

    // 0x18089329d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4221;

    // 0x180893331: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x5f;
    *(uint8_t*)0x7fff001fed96 = 0x52;
    *(uint8_t*)0x7fff001fed95 = 0x7d;
    *(uint8_t*)0x7fff001fed94 = 0xd6;
    *(uint8_t*)0x7fff001fed93 = 0x4e;
    *(uint8_t*)0x7fff001fed92 = 0x62;
    *(uint8_t*)0x7fff001fed91 = 0xcb;
    *(uint64_t*)0x7fff001fed90 = v4394;

    // 0x18089334f: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x1e;
    *(uint8_t*)0x7fff001fed8e = 0x76;
    *(uint8_t*)0x7fff001fed8d = 0x70;
    *(uint8_t*)0x7fff001fed8c = 0x97;
    *(uint8_t*)0x7fff001fed8b = 0x4c;
    *(uint8_t*)0x7fff001fed8a = 0x2a;
    *(uint8_t*)0x7fff001fed89 = 0xdd;
    *(uint64_t*)0x7fff001fed88 = v4432;

    // 0x180893367: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4460;

    // 0x180893398: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x70;
    *(uint8_t*)0x7fff001fed76 = 0xbb;
    *(uint8_t*)0x7fff001fed75 = 0xa5;
    *(uint8_t*)0x7fff001fed74 = 0x56;
    *(uint8_t*)0x7fff001fed73 = 0xec;
    *(uint8_t*)0x7fff001fed72 = 0x7f;
    *(uint8_t*)0x7fff001fed71 = 0x72;
    *(uint64_t*)0x7fff001fed70 = v4292;

    // 0x1808933d4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x36;
    *(uint8_t*)0x7fff001fed9e = 0xce;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0xf8;
    *(uint8_t*)0x7fff001fed9b = 0x46;
    *(uint8_t*)0x7fff001fed9a = 0x96;
    *(uint8_t*)0x7fff001fed99 = 0xe3;
    *(uint64_t*)0x7fff001fed98 = v4585;

    // 0x1808933ec: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4609;

    // 0x18089341f: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x16;
    *(uint8_t*)0x7fff001fed7e = 0x90;
    *(uint8_t*)0x7fff001fed7d = 0xae;
    *(uint8_t*)0x7fff001fed7c = 0x7f;
    *(uint8_t*)0x7fff001fed7b = 0x86;
    *(uint8_t*)0x7fff001fed7a = 0x85;
    *(uint8_t*)0x7fff001fed79 = 0xd2;
    *(uint64_t*)0x7fff001fed78 = v4680;

    // 0x1808934d3: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xb2;
    *(uint8_t*)0x7fff001fedb6 = 0xe9;
    *(uint8_t*)0x7fff001fedb5 = 0xd9;
    *(uint8_t*)0x7fff001fedb4 = 0xf9;
    *(uint8_t*)0x7fff001fedb3 = 0x2b;
    *(uint8_t*)0x7fff001fedb2 = 0xcb;
    *(uint8_t*)0x7fff001fedb1 = 0x8a;
    *(uint64_t*)0x7fff001fedb0 = v4889;

    // 0x1808934ee: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x2c;
    *(uint8_t*)0x7fff001fedae = 0xc7;
    *(uint8_t*)0x7fff001fedad = 0x75;
    *(uint8_t*)0x7fff001fedac = 0x46;
    *(uint8_t*)0x7fff001fedab = 0x65;
    *(uint8_t*)0x7fff001fedaa = 0x20;
    *(uint8_t*)0x7fff001feda9 = 0x8c;
    *(uint64_t*)0x7fff001feda8 = v4929;

    // 0x180893510: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4970;

    // 0x180893596: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5125;

    // 0x1808935a4: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x4d;
    *(uint8_t*)0x7fff001fed86 = 0x33;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xbc;
    *(uint8_t*)0x7fff001fed83 = 0xb8;
    *(uint8_t*)0x7fff001fed82 = 0x4;
    *(uint8_t*)0x7fff001fed81 = 0xcd;
    *(uint64_t*)0x7fff001fed80 = v5156;

    // 0x18089368a: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5422;

    // 0x1808936d4: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4308b3cfd677fbe7;

    // 0x180893755: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5535;

    // 0x180893763: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x8d;
    *(uint8_t*)0x7fff001fee06 = 0xc1;
    *(uint8_t*)0x7fff001fee05 = 0x95;
    *(uint8_t*)0x7fff001fee04 = 0x6d;
    *(uint8_t*)0x7fff001fee03 = 0x49;
    *(uint8_t*)0x7fff001fee02 = 0x1c;
    *(uint8_t*)0x7fff001fee01 = 0x8c;
    *(uint64_t*)0x7fff001fee00 = v5683;

    // 0x1808937d1: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5860;

    // 0x18089382b: mov qword ptr [r14], rdi
    *(uint8_t*)0x7fff001fee47 = 0x8d;
    *(uint8_t*)0x7fff001fee46 = 0xc1;
    *(uint8_t*)0x7fff001fee45 = 0x95;
    *(uint8_t*)0x7fff001fee44 = 0x6d;
    *(uint8_t*)0x7fff001fee43 = 0x49;
    *(uint8_t*)0x7fff001fee42 = 0x1c;
    *(uint8_t*)0x7fff001fee41 = 0x8c;
    *(uint64_t*)0x7fff001fee40 = v5691;

    // 0x18089382e: mov qword ptr [r14 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t167;
    *(uint8_t*)0x7fff001fee7e = t168;
    *(uint8_t*)0x7fff001fee7d = t169;
    *(uint8_t*)0x7fff001fee7c = t170;
    *(uint8_t*)0x7fff001fee7b = t171;
    *(uint8_t*)0x7fff001fee7a = t172;
    *(uint8_t*)0x7fff001fee79 = t173;
    *(uint64_t*)0x7fff001fee78 = v5882;

    // 0x180893832: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180893882: mov qword ptr [r14 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t174;
    *(uint8_t*)0x7fff001feebe = t175;
    *(uint8_t*)0x7fff001feebd = t176;
    *(uint8_t*)0x7fff001feebc = t177;
    *(uint8_t*)0x7fff001feebb = t178;
    *(uint8_t*)0x7fff001feeba = t179;
    *(uint8_t*)0x7fff001feeb9 = t180;
    *(uint64_t*)0x7fff001feeb8 = v6076;

    // 0x1808938ed: mov qword ptr [r10 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6255;

    // 0x1808939ef: mov qword ptr [r14 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x3;
    *(uint8_t*)0x7fff001fef0e = 0x5f;
    *(uint8_t*)0x7fff001fef0d = 0xeb;
    *(uint8_t*)0x7fff001fef0c = 0x69;
    *(uint8_t*)0x7fff001fef0b = 0x6c;
    *(uint8_t*)0x7fff001fef0a = 0x30;
    *(uint8_t*)0x7fff001fef09 = 0x9e;
    *(uint64_t*)0x7fff001fef08 = v6564;

    // 0x180893a08: mov qword ptr [r14 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6603;

    // 0x180893a4a: mov qword ptr [r14 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x68;
    *(uint8_t*)0x7fff001fefde = 0x23;
    *(uint8_t*)0x7fff001fefdd = 0xa5;
    *(uint8_t*)0x7fff001fefdc = 0x5;
    *(uint8_t*)0x7fff001fefdb = 0xec;
    *(uint8_t*)0x7fff001fefda = 0x40;
    *(uint8_t*)0x7fff001fefd9 = 0xba;
    *(uint64_t*)0x7fff001fefd8 = v6684;

    // 0x1803aa1c5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xa1;
    *(uint64_t*)0x7fff001fee38 = 0x1803aa1ca;

    // 0x1803aa1d2: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xa1;
    *(uint64_t*)0x7fff001feff8 = 0x1803aa1d7;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t181;
    *(uint8_t*)0x7fff001feff6 = t182;
    *(uint8_t*)0x7fff001feff5 = t183;
    *(uint8_t*)0x7fff001feff4 = t184;
    *(uint8_t*)0x7fff001feff3 = t185;
    *(uint8_t*)0x7fff001feff2 = t186;
    *(uint8_t*)0x7fff001feff1 = t187;
    *(uint64_t*)0x7fff001feff0 = v6935;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t188;
    *(uint8_t*)0x7fff001fefee = t189;
    *(uint8_t*)0x7fff001fefed = t190;
    *(uint8_t*)0x7fff001fefec = t191;
    *(uint8_t*)0x7fff001fefeb = t192;
    *(uint8_t*)0x7fff001fefea = t193;
    *(uint8_t*)0x7fff001fefe9 = t194;
    *(uint64_t*)0x7fff001fefe8 = v6893;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t195;
    *(uint8_t*)0x7fff001fefe6 = t196;
    *(uint8_t*)0x7fff001fefe5 = t197;
    *(uint8_t*)0x7fff001fefe4 = t198;
    *(uint8_t*)0x7fff001fefe3 = t199;
    *(uint8_t*)0x7fff001fefe2 = t200;
    *(uint8_t*)0x7fff001fefe1 = t201;
    *(uint64_t*)0x7fff001fefe0 = v6927;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6921;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t202;
```
