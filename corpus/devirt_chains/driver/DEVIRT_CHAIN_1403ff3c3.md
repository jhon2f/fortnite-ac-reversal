# Devirtualized pseudocode — chain driver_1403ff3c3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ff3c3` |
| seed | `0xd4d4272d8d577ab5` |
| insns_emulated | `4000` |
| expected_insns | `975` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627ba92` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 932 |
| raw mem_writes | 6967 |
| stmts after lifting | 7899 |
| constant-only writes before fold | 7305 |
| constant-only writes after fold  | 7305 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 6654 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x1403374a0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627ba94
```

## CSE common sub-expressions

```
    t1 = (v3576 - v5970)
    t2 = (v5977 - v6051)
    t3 = (v6210 - v6212)
    t4 = (v6212 * v6258)
    t5 = (v6262 - v6254)
    t6 = (v6214 - v6254)
    t7 = (v6254 + v6260)
    t8 = (v6770 - v6610)
    t9 = concat(extract<63:8>(v7115), 0x1)
   t10 = (v7229 * v7231)
   t11 = (v7231 - v6958)
   t12 = (v7233 - v6958)
   t13 = (v7254 + v6958)
   t14 = (v7258 - v7254)
   t15 = (v7237 - v7254)
   t16 = extract<63:56>(v2048)
   t17 = extract<55:48>(v2048)
   t18 = extract<47:40>(v2048)
   t19 = extract<39:32>(v2048)
   t20 = extract<31:24>(v2048)
   t21 = extract<23:16>(v2048)
   t22 = extract<15:8>(v2048)
   t23 = extract<63:56>(v2050)
   t24 = extract<55:48>(v2050)
   t25 = extract<47:40>(v2050)
   t26 = extract<39:32>(v2050)
   t27 = extract<31:24>(v2050)
   t28 = extract<23:16>(v2050)
   t29 = extract<15:8>(v2050)
   t30 = extract<63:56>(v2054)
   t31 = extract<55:48>(v2054)
   t32 = extract<47:40>(v2054)
   t33 = extract<39:32>(v2054)
   t34 = extract<31:24>(v2054)
   t35 = extract<23:16>(v2054)
   t36 = extract<15:8>(v2054)
   t37 = extract<63:56>(v2058)
   t38 = extract<55:48>(v2058)
   t39 = extract<47:40>(v2058)
   t40 = extract<39:32>(v2058)
   t41 = extract<31:24>(v2058)
   t42 = extract<23:16>(v2058)
   t43 = extract<15:8>(v2058)
   t44 = extract<63:56>(v2056)
   t45 = extract<55:48>(v2056)
   t46 = extract<47:40>(v2056)
   t47 = extract<39:32>(v2056)
   t48 = extract<31:24>(v2056)
   t49 = extract<23:16>(v2056)
   t50 = extract<15:8>(v2056)
   t51 = extract<63:56>(v2051)
   t52 = extract<55:48>(v2051)
   t53 = extract<47:40>(v2051)
   t54 = extract<39:32>(v2051)
   t55 = extract<31:24>(v2051)
   t56 = extract<23:16>(v2051)
   t57 = extract<15:8>(v2051)
   t58 = extract<63:56>(v2053)
   t59 = extract<55:48>(v2053)
   t60 = extract<47:40>(v2053)
   t61 = extract<39:32>(v2053)
   t62 = extract<31:24>(v2053)
   t63 = extract<23:16>(v2053)
   t64 = extract<15:8>(v2053)
   t65 = extract<63:56>(v2055)
   t66 = extract<55:48>(v2055)
   t67 = extract<47:40>(v2055)
   t68 = extract<39:32>(v2055)
   t69 = extract<31:24>(v2055)
   t70 = extract<23:16>(v2055)
   t71 = extract<15:8>(v2055)
   t72 = extract<63:56>(v2057)
   t73 = extract<55:48>(v2057)
   t74 = extract<47:40>(v2057)
   t75 = extract<39:32>(v2057)
   t76 = extract<31:24>(v2057)
   t77 = extract<23:16>(v2057)
   t78 = extract<15:8>(v2057)
   t79 = extract<63:56>(v2403)
   t80 = extract<55:48>(v2403)
   t81 = extract<47:40>(v2403)
   t82 = extract<39:32>(v2403)
   t83 = extract<31:24>(v2403)
   t84 = extract<23:16>(v2403)
   t85 = extract<15:8>(v2403)
   t86 = extract<63:56>(v2059)
   t87 = extract<55:48>(v2059)
   t88 = extract<47:40>(v2059)
   t89 = extract<39:32>(v2059)
   t90 = extract<31:24>(v2059)
   t91 = extract<23:16>(v2059)
   t92 = extract<15:8>(v2059)
   t93 = extract<63:56>(v2049)
   t94 = extract<55:48>(v2049)
   t95 = extract<47:40>(v2049)
   t96 = extract<39:32>(v2049)
   t97 = extract<31:24>(v2049)
   t98 = extract<23:16>(v2049)
   t99 = extract<15:8>(v2049)
  t100 = extract<63:56>(v3578)
  t101 = extract<55:48>(v3578)
  t102 = extract<47:40>(v3578)
  t103 = extract<39:32>(v3578)
  t104 = extract<31:24>(v3578)
  t105 = extract<23:16>(v3578)
  t106 = extract<15:8>(v3578)
  t107 = extract<63:56>(v3591)
  t108 = extract<55:48>(v3591)
  t109 = extract<47:40>(v3591)
  t110 = extract<39:32>(v3591)
  t111 = extract<31:24>(v3591)
  t112 = extract<23:16>(v3591)
  t113 = extract<15:8>(v3591)
  t114 = extract<63:56>(v3604)
  t115 = extract<55:48>(v3604)
  t116 = extract<47:40>(v3604)
  t117 = extract<39:32>(v3604)
  t118 = extract<31:24>(v3604)
  t119 = extract<23:16>(v3604)
  t120 = extract<15:8>(v3604)
  t121 = extract<63:56>(v3617)
  t122 = extract<55:48>(v3617)
  t123 = extract<47:40>(v3617)
  t124 = extract<39:32>(v3617)
  t125 = extract<31:24>(v3617)
  t126 = extract<23:16>(v3617)
  t127 = extract<15:8>(v3617)
  t128 = extract<63:56>(v3630)
  t129 = extract<55:48>(v3630)
  t130 = extract<47:40>(v3630)
  t131 = extract<39:32>(v3630)
  t132 = extract<31:24>(v3630)
  t133 = extract<23:16>(v3630)
  t134 = extract<15:8>(v3630)
  t135 = extract<63:56>(v6314)
  t136 = extract<55:48>(v6314)
  t137 = extract<47:40>(v6314)
  t138 = extract<39:32>(v6314)
  t139 = extract<31:24>(v6314)
  t140 = extract<23:16>(v6314)
  t141 = extract<15:8>(v6314)
  t142 = extract<63:56>(v6363)
  t143 = extract<55:48>(v6363)
  t144 = extract<47:40>(v6363)
  t145 = extract<39:32>(v6363)
  t146 = extract<31:24>(v6363)
  t147 = extract<23:16>(v6363)
  t148 = extract<15:8>(v6363)
  t149 = extract<63:56>(v6589)
  t150 = extract<55:48>(v6589)
  t151 = extract<47:40>(v6589)
  t152 = extract<39:32>(v6589)
  t153 = extract<31:24>(v6589)
  t154 = extract<23:16>(v6589)
  t155 = extract<15:8>(v6589)
  t156 = extract<63:56>(v7102)
  t157 = extract<55:48>(v7102)
  t158 = extract<47:40>(v7102)
  t159 = extract<39:32>(v7102)
  t160 = extract<31:24>(v7102)
  t161 = extract<23:16>(v7102)
  t162 = extract<15:8>(v7102)
  t163 = extract<63:56>(v7115)
  t164 = extract<55:48>(v7115)
  t165 = extract<47:40>(v7115)
  t166 = extract<39:32>(v7115)
  t167 = extract<31:24>(v7115)
  t168 = extract<23:16>(v7115)
  t169 = extract<15:8>(v7115)
  t170 = extract<63:56>(v6824)
  t171 = extract<55:48>(v6824)
  t172 = extract<47:40>(v6824)
  t173 = extract<39:32>(v6824)
  t174 = extract<31:24>(v6824)
  t175 = extract<23:16>(v6824)
  t176 = extract<15:8>(v6824)
  t177 = extract<63:56>(v7207)
  t178 = extract<55:48>(v7207)
  t179 = extract<47:40>(v7207)
  t180 = extract<39:32>(v7207)
  t181 = extract<31:24>(v7207)
  t182 = extract<23:16>(v7207)
  t183 = extract<15:8>(v7207)
  t184 = extract<63:56>(v7310)
  t185 = extract<55:48>(v7310)
  t186 = extract<47:40>(v7310)
  t187 = extract<39:32>(v7310)
  t188 = extract<31:24>(v7310)
  t189 = extract<23:16>(v7310)
  t190 = extract<15:8>(v7310)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401e304a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141837c5b: mov rbp, rsp
    rbp = v2783;

    // 0x141837c65: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141837c71: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141837c79: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x141837ca9: mov rcx, rdx
    rcx = v2850;

    // 0x141837caf: mov rsi, rcx
    rsi = v2854;

    // 0x141837cc2: imul rdi, r10
    rdi = v2874;

    // 0x141837cfa: mov rdi, rdx
    rdi = v2941;

    // 0x141837d0d: mov rdi, rsi
    rdi = v2961;

    // 0x141837d10: imul rdi, r10
    rdi = v2969;

    // 0x141837d78: sub rsi, r9
    rsi = v3066;

    // 0x141837d7b: add r14, r9
    r14 = v3082;

    // 0x141837d82: mov r9, r15
    r9 = v3064;

    // 0x141837d85: add r14, rsi
    r14 = v3098;

    // 0x141837da9: imul rdx, r10
    rdx = v3139;

    // 0x141837dd4: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141837de0: add rsi, rdi
    rsi = v3208;

    // 0x141837dee: sub rsi, r8
    rsi = v3237;

    // 0x141837df4: add r15, r8
    r15 = v3268;

    // 0x141837df7: mov r11, r9
    r11 = v3110;

    // 0x141837e02: add r15, rsi
    r15 = v3276;

    // 0x141837e2f: imul rdi, r10
    rdi = v3337;

    // 0x141837e5e: sub rcx, rsi
    rcx = v3399;

    // 0x141837e72: add rdi, rsi
    rdi = v3425;

    // 0x141837e75: mov r9, rdi
    r9 = v3433;

    // 0x141837e7c: mov r10, qword ptr [rbp - 0x30]
    r10 = v3216;

    // 0x141837e80: mov rdi, r10
    rdi = v3447;

    // 0x141837e91: mov rax, rdi
    rax = v3451;

    // 0x141837e97: mov rsi, rax
    rsi = v3462;

    // 0x141837e9a: mov r11, rdx
    r11 = v3463;

    // 0x141837e9d: add r9, r8
    r9 = v3441;

    // 0x141837eb1: mov r8, r12
    r8 = v2673;

    // 0x141837edb: mov rdi, rax
    rdi = v3529;

    // 0x141837ede: add rdi, rsi
    rdi = v3467;

    // 0x141837eeb: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x141837ef5: mov r11, qword ptr [r8 + 8]
    r11 = v2048;

    // 0x141837ef9: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x141837f01: mov rax, qword ptr [r8 + 0x50]
    rax = v2054;

    // 0x141837f09: mov rax, qword ptr [r8 + 0xe8]
    rax = v2051;

    // 0x141837f14: mov rax, qword ptr [r8 + 0x150]
    rax = v2403;

    // 0x141837f22: mov rax, qword ptr [r8 + 0x170]
    rax = v2049;

    // 0x141837f30: mov rax, qword ptr [r8 + 0x198]
    rax = v2729;

    // 0x141837f48: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2913;

    // 0x141837f7c: mov rsi, rdi
    rsi = v3536;

    // 0x141837f88: mov rcx, rdi
    rcx = v3536;

    // 0x141837fbc: mov rax, rdi
    rax = v3536;

    // 0x141838007: mov rax, qword ptr [rax + r14]
    rax = v3658;

    // 0x14183801c: mov r14, qword ptr [rax + r15]
    r14 = v3658;

    // 0x141838044: mov rax, qword ptr [rbp - 0x48]
    rax = v2818;

    // 0x141838065: mov r15, qword ptr [rbp - 0x68]
    r15 = v2820;

    // 0x14183806f: mov r13, qword ptr [rbp - 0x18]
    r13 = v2848;

    // 0x141838073: imul rdx, r13
    rdx = v4069;

    // 0x14183809c: add rax, rsi
    rax = v4130;

    // 0x1418380b0: mov rsi, r14
    rsi = v3997;

    // 0x1418380ba: mov rcx, rsi
    rcx = v4172;

    // 0x1418380c1: mov r9, rsi
    r9 = v4172;

    // 0x1418380d5: mov r8, r14
    r8 = v3997;

    // 0x1418380df: mov rcx, r8
    rcx = v4212;

    // 0x1418380e6: mov rdx, r8
    rdx = v4212;

    // 0x141838108: mov rdi, r14
    rdi = v3997;

    // 0x141838112: mov rcx, rdi
    rcx = v4274;

    // 0x141838119: mov rax, rdi
    rax = v4274;

    // 0x141838137: mov rdi, r14
    rdi = v3997;

    // 0x141838141: mov rcx, rdi
    rcx = v4332;

    // 0x141838148: mov r8, rdi
    r8 = v4332;

    // 0x1418381a0: mov r8, r14
    r8 = v3997;

    // 0x1418381aa: mov rcx, r8
    rcx = v4452;

    // 0x1418381b1: mov r9, r8
    r9 = v4452;

    // 0x1418381b8: shr r9, cl
    r9 = v4467;

    // 0x1418381dc: mov rbx, rcx
    rbx = v4513;

    // 0x1418381ed: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3216;

    // 0x1418381f1: mov r8, rdx
    r8 = v4535;

    // 0x1418381f4: xor r8, rdi
    r8 = v4533;

    // 0x1418381fb: mov rcx, r8
    rcx = v4546;

    // 0x141838202: mov rsi, r8
    rsi = v4546;

    // 0x141838216: mov r10, rdx
    r10 = v4535;

    // 0x141838219: mov r12, rdx
    r12 = v4535;

    // 0x14183821c: xor r10, r9
    r10 = v4575;

    // 0x141838223: mov rcx, r10
    rcx = v4588;

    // 0x14183822a: mov rdx, r10
    rdx = v4588;

    // 0x14183825c: mov r8, r12
    r8 = v4579;

    // 0x14183825f: xor r8, rsi
    r8 = v4655;

    // 0x141838266: mov rcx, r8
    rcx = v4666;

    // 0x14183826d: mov r9, r8
    r9 = v4666;

    // 0x1418382a6: sub r10, rax
    r10 = v4746;

    // 0x1418382a9: imul r10, rsi
    r10 = v4748;

    // 0x1418382bd: mov rdi, r12
    rdi = v4579;

    // 0x1418382c0: xor rdi, rsi
    rdi = v4769;

    // 0x1418382c7: mov rcx, rdi
    rcx = v4780;

    // 0x1418382ce: mov r8, rdi
    r8 = v4780;

    // 0x141838301: mov r9, rsi
    r9 = v4850;

    // 0x141838312: mov rdi, r12
    rdi = v4579;

    // 0x141838315: xor rdi, rsi
    rdi = v4870;

    // 0x14183831c: mov rcx, rdi
    rcx = v4881;

    // 0x141838323: mov r8, rdi
    r8 = v4881;

    // 0x14183833e: add r10, rax
    r10 = v4756;

    // 0x141838341: mov rax, r8
    rax = v4921;

    // 0x14183835e: mov rdi, r12
    rdi = v4579;

    // 0x141838361: xor rdi, rax
    rdi = v4967;

    // 0x141838368: mov rcx, rdi
    rcx = v4978;

    // 0x14183836f: mov rsi, rdi
    rsi = v4978;

    // 0x14183837d: add rdx, r10
    rdx = v4939;

    // 0x141838391: mov r8, r12
    r8 = v4579;

    // 0x141838394: xor r8, rdi
    r8 = v5030;

    // 0x14183839b: mov rcx, r8
    rcx = v5041;

    // 0x1418383a2: mov rax, r8
    rax = v5041;

    // 0x1418383c0: mov r8, r12
    r8 = v4579;

    // 0x1418383c3: xor r8, rdi
    r8 = v5088;

    // 0x1418383ca: mov rcx, r8
    rcx = v5099;

    // 0x1418383d1: mov r9, r8
    r9 = v5099;

    // 0x141838402: mov r8, qword ptr [rbp - 0x10]
    r8 = v3006;

    // 0x14183843b: mov r9, r12
    r9 = v4579;

    // 0x14183843e: xor r9, r8
    r9 = v5229;

    // 0x141838445: mov rcx, r9
    rcx = v5240;

    // 0x14183844c: mov r10, r9
    r10 = v5240;

    // 0x141838453: shr r10, cl
    r10 = v5255;

    // 0x141838481: mov r13, rcx
    r13 = v5313;

    // 0x141838492: mov r8, r12
    r8 = v4579;

    // 0x141838495: xor r8, rax
    r8 = v5333;

    // 0x14183849c: mov rcx, r8
    rcx = v5344;

    // 0x1418384a3: mov r9, r8
    r9 = v5344;

    // 0x1418384ba: sub r9, rdi
    r9 = v5391;

    // 0x1418384d4: mov r8, r14
    r8 = v3997;

    // 0x1418384de: mov rcx, r8
    rcx = v5428;

    // 0x1418384e5: mov rax, r8
    rax = v5428;

    // 0x1418384fc: mov r9, r14
    r9 = v3997;

    // 0x141838506: mov rcx, r9
    rcx = v5475;

    // 0x14183850d: mov rbx, r9
    rbx = v5475;

    // 0x14183852f: mov r8, r14
    r8 = v3997;

    // 0x141838532: mov r12, r14
    r12 = v3997;

    // 0x14183853c: mov rcx, r8
    rcx = v5539;

    // 0x141838543: mov r9, r8
    r9 = v5539;

    // 0x141838578: mov r9, qword ptr [rbp - 0x38]
    r9 = v3110;

    // 0x141838583: add r14, rdx
    r14 = v5011;

    // 0x1418385b3: mov r9, r12
    r9 = v5530;

    // 0x1418385b6: mov r13, r12
    r13 = v5530;

    // 0x1418385c7: mov rcx, r9
    rcx = v5696;

    // 0x1418385ce: mov r12, r9
    r12 = v5696;

    // 0x141838600: mov r12, r8
    r12 = v5759;

    // 0x14183860d: mov r8, r13
    r8 = v5676;

    // 0x141838617: mov rcx, r8
    rcx = v5779;

    // 0x14183861e: mov r9, r8
    r9 = v5779;

    // 0x141838636: mov rcx, r9
    rcx = v5819;

    // 0x14183863c: sub rcx, rdi
    rcx = v5839;

    // 0x14183863f: sub rcx, r10
    rcx = v5847;

    // 0x141838642: sub rcx, rax
    rcx = v5855;

    // 0x141838659: add r14, rax
    r14 = v5881;

    // 0x14183866d: add rax, rdx
    rax = v5899;

    // 0x141838697: mov r8, qword ptr [rbp - 0x80]
    r8 = v3974;

    // 0x14183869b: mov rax, r8
    rax = v5966;

    // 0x1418386a1: sub r11, rax
    r11 = t1;

    // 0x1418386a4: mov r13, qword ptr [rbp - 0x78]
    r13 = v4513;

    // 0x1418386a8: mov rdx, r13
    rdx = v5985;

    // 0x1418386af: add rax, rdx
    rax = v5970;

    // 0x1418386b2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2818;

    // 0x1418386bc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4728;

    // 0x1418386c0: imul r14, rsi
    r14 = v6011;

    // 0x1418386cd: mov rdi, r8
    rdi = v5966;

    // 0x1418386d3: add rdx, r14
    rdx = v6021;

    // 0x1418386d6: sub r11, rdx
    r11 = t2;

    // 0x1418386e2: mov rax, r11
    rax = v6059;

    // 0x1418386e5: mov r15, qword ptr [rbp - 0x70]
    r15 = v4850;

    // 0x1418386ed: sub rdi, rax
    rdi = v6075;

    // 0x1418386f0: sub r11, rax
    r11 = v6059;

    // 0x1418386f3: add r14, rax
    r14 = v6083;

    // 0x1418386f6: mov r9, qword ptr [rbp - 0x18]
    r9 = v5185;

    // 0x1418386fe: sub r11, rdi
    r11 = v6107;

    // 0x141838701: add r14, rdi
    r14 = v6115;

    // 0x14183870b: mov r8, r12
    r8 = v5766;

    // 0x14183870e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5639;

    // 0x141838712: or r8, rcx
    r8 = v6158;

    // 0x14183871c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5313;

    // 0x141838720: or r8, rbx
    r8 = v6178;

    // 0x14183872e: add r14, r11
    r14 = v6137;

    // 0x141838731: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3578;

    // 0x141838735: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3617;

    // 0x14183873c: sub rdi, rdx
    rdi = t3;

    // 0x14183873f: or r15, rsi
    r15 = v6019;

    // 0x141838742: mov rax, r9
    rax = v6123;

    // 0x141838745: or rax, rcx
    rax = v6158;

    // 0x141838748: or rax, r15
    rax = v6222;

    // 0x14183874b: or r15, r13
    r15 = v6222;

    // 0x14183874e: mov rcx, r15
    rcx = v6245;

    // 0x141838751: imul rcx, rdi
    rcx = v6214;

    // 0x14183875f: mov rsi, rdx
    rsi = v6212;

    // 0x141838762: imul rdx, r10
    rdx = t4;

    // 0x141838766: sub rdx, rcx
    rdx = t5;

    // 0x141838769: sub rdi, rcx
    rdi = t6;

    // 0x14183876c: add rcx, rsi
    rcx = t7;

    // 0x141838773: add rcx, rdx
    rcx = v6282;

    // 0x141838776: sub rdi, rdx
    rdi = v6274;

    // 0x14183877d: add rdi, rcx
    rdi = v6294;

    // 0x141838784: or rax, rbx
    rax = v6238;

    // 0x141838787: or rax, r12
    rax = v6333;

    // 0x141838794: imul rcx, rax
    rcx = v6347;

    // 0x1418387a5: imul rax, qword ptr [rbp - 0x40]
    rax = v3591;

    // 0x1418387bd: mov r10, qword ptr [rbp - 0x80]
    r10 = v3974;

    // 0x1418387c1: mov rcx, r10
    rcx = v6384;

    // 0x1418387c4: or rcx, r9
    rcx = v6386;

    // 0x1418387c7: lea rax, [r10 + r9]
    rax = v6384;

    // 0x1418387cb: mov rdx, rax
    rdx = v6395;

    // 0x1418387d1: mov rcx, r10
    rcx = v6384;

    // 0x1418387e4: mov r11, r10
    r11 = v6384;

    // 0x1418387eb: mov r12, r9
    r12 = v6380;

    // 0x141838811: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3471;

    // 0x141838818: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4142;

    // 0x141838827: or r11, rax
    r11 = v6468;

    // 0x14183882a: mov rdx, r10
    rdx = v6384;

    // 0x14183885c: mov rax, qword ptr [rbp - 0x28]
    rax = v3604;

    // 0x141838860: sub rax, r11
    rax = v6587;

    // 0x141838867: mov r10, r15
    r10 = v6245;

    // 0x14183886a: imul r10, rax
    r10 = v6589;

    // 0x1418388c1: or rcx, rax
    rcx = v6739;

    // 0x1418388c4: sub rcx, r11
    rcx = v6763;

    // 0x1418388c7: lea rax, [r10 + r11]
    rax = v6610;

    // 0x1418388cb: sub rcx, r10
    rcx = t8;

    // 0x1418388ce: mov r13, qword ptr [rbp - 0x28]
    r13 = v6589;

    // 0x1418388d5: mov r8, qword ptr [rbp - 0x18]
    r8 = v5185;

    // 0x1418388dd: add rax, rcx
    rax = v6778;

    // 0x1418388e0: sub r13, rcx
    r13 = v6790;

    // 0x1418388eb: add r13, rax
    r13 = v6804;

    // 0x1418388f8: mov rax, qword ptr [rbp - 0x30]
    rax = v3216;

    // 0x1418388fc: mov rdi, rax
    rdi = v6834;

    // 0x14183890a: mov rax, qword ptr [rbp - 0xd8]
    rax = v4031;

    // 0x141838911: add rax, rdi
    rax = v6853;

    // 0x141838914: imul rax, qword ptr [rbp - 0x20]
    rax = v6855;

    // 0x141838919: add r9, rax
    r9 = v6863;

    // 0x141838922: mov rax, r11
    rax = v6875;

    // 0x141838925: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4850;

    // 0x141838937: mov r12, qword ptr [rbp - 0x68]
    r12 = v2820;

    // 0x141838941: sub rcx, rax
    rcx = v6910;

    // 0x141838959: add r9, rcx
    r9 = v6867;

    // 0x14183895c: sub r11, rcx
    r11 = v6875;

    // 0x14183895f: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5530;

    // 0x141838969: sub rdi, rax
    rdi = v6960;

    // 0x14183896c: sub rdi, rdx
    rdi = v6968;

    // 0x14183896f: mov rax, r11
    rax = v6950;

    // 0x141838972: mov r10, qword ptr [rbp - 0x58]
    r10 = v5313;

    // 0x14183897a: add r9, rax
    r9 = v6942;

    // 0x14183897d: sub rdi, rax
    rdi = v6976;

    // 0x141838980: sub r11, rax
    r11 = v6950;

    // 0x141838983: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5639;

    // 0x14183898b: add r9, rdi
    r9 = v6992;

    // 0x14183898e: sub r11, rdi
    r11 = v7008;

    // 0x141838991: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5766;

    // 0x14183899c: add r11, r9
    r11 = v7022;

    // 0x14183899f: mov rax, r12
    rax = v6901;

    // 0x1418389a9: mov rcx, rax
    rcx = v7058;

    // 0x1418389ac: mov rax, qword ptr [rbp - 0xb8]
    rax = v5289;

    // 0x1418389ba: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3507;

    // 0x1418389c1: mov rax, qword ptr [rbp - 0x10]
    rax = v5911;

    // 0x1418389ce: mov rax, qword ptr [rbp - 0x50]
    rax = v6314;

    // 0x1418389d7: mov rax, qword ptr [rbp - 0x40]
    rax = v6363;

    // 0x1418389f0: setne al
    rax = t9;

    // 0x1418389f3: or al, dl
    rax = t9;

    // 0x141838a00: or rax, qword ptr [rbp - 0xa8]
    rax = v7170;

    // 0x141838a11: imul rdx, rax
    rdx = v7184;

    // 0x141838a25: imul rax, qword ptr [rbp - 0x88]
    rax = v3617;

    // 0x141838a42: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3630;

    // 0x141838a49: imul rax, rcx
    rax = t10;

    // 0x141838a4d: sub rcx, r8
    rcx = t11;

    // 0x141838a53: mov r9, r10
    r9 = v6986;

    // 0x141838a56: imul r15, rcx
    r15 = v7237;

    // 0x141838a5a: sub rax, r8
    rax = t12;

    // 0x141838a5d: lea rdx, [r15 + r8]
    rdx = t13;

    // 0x141838a61: sub rax, r15
    rax = t14;

    // 0x141838a64: sub rcx, r15
    rcx = t15;

    // 0x141838a6b: add rdx, rax
    rdx = v7266;

    // 0x141838a6e: sub rcx, rax
    rcx = v7276;

    // 0x141838a71: mov r11, rdi
    r11 = v7038;

    // 0x141838a78: add rcx, rdx
    rcx = v7288;

    // 0x141838a83: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4397;

    // 0x141838a8a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4921;

    // 0x141838aa5: add rax, rcx
    rax = v7329;

    // 0x141838ab9: mov r10, rsi
    r10 = v7016;

    // 0x141838abc: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3643;

    // 0x141838ac6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3563;

    // 0x141838acd: sub rdi, rcx
    rdi = v7381;

    // 0x141838ae3: add rax, rcx
    rax = v7417;

    // 0x141838af7: add rcx, rdx
    rcx = v7435;

    // 0x141838b25: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4513;

    // 0x141838b45: lea rdx, [rsi + rcx]
    rdx = v7509;

    // 0x141838b49: imul rdx, qword ptr [rbp - 0x20]
    rdx = v7511;

    // 0x141838b62: sub rsi, rdi
    rsi = v7517;

    // 0x141838b77: sub rsi, r8
    rsi = v7539;

    // 0x141838b81: sub rsi, rcx
    rsi = v7561;

    // 0x141838b95: sub rsi, r9
    rsi = v7581;

    // 0x141838ba9: add rax, qword ptr [rbp - 0x48]
    rax = v2818;

    // 0x141838bb0: add rax, rdi
    rax = v7633;

    // 0x141838bb3: add rax, r8
    rax = v7641;

    // 0x141838bb6: add rax, rcx
    rax = v7649;

    // 0x141838bb9: add rax, r9
    rax = v7657;

    // 0x141838bbc: add rax, r10
    rax = v7665;

    // 0x141838bd7: pop rbp
    rbp = v2057;

    // 0x1403dc118: mov rsp, r12
    rsp = v7076;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6202;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7102;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7115;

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
    r9 = v6824;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7044;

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
    rbx = v7207;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7310;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403dc128: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t16;
    *(uint8_t*)0x7fff001fee4e = t17;
    *(uint8_t*)0x7fff001fee4d = t18;
    *(uint8_t*)0x7fff001fee4c = t19;
    *(uint8_t*)0x7fff001fee4b = t20;
    *(uint8_t*)0x7fff001fee4a = t21;
    *(uint8_t*)0x7fff001fee49 = t22;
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
    *(uint8_t*)0x7fff001fee77 = t23;
    *(uint8_t*)0x7fff001fee76 = t24;
    *(uint8_t*)0x7fff001fee75 = t25;
    *(uint8_t*)0x7fff001fee74 = t26;
    *(uint8_t*)0x7fff001fee73 = t27;
    *(uint8_t*)0x7fff001fee72 = t28;
    *(uint8_t*)0x7fff001fee71 = t29;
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
    *(uint8_t*)0x7fff001fee97 = t30;
    *(uint8_t*)0x7fff001fee96 = t31;
    *(uint8_t*)0x7fff001fee95 = t32;
    *(uint8_t*)0x7fff001fee94 = t33;
    *(uint8_t*)0x7fff001fee93 = t34;
    *(uint8_t*)0x7fff001fee92 = t35;
    *(uint8_t*)0x7fff001fee91 = t36;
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
    *(uint8_t*)0x7fff001feecf = t37;
    *(uint8_t*)0x7fff001feece = t38;
    *(uint8_t*)0x7fff001feecd = t39;
    *(uint8_t*)0x7fff001feecc = t40;
    *(uint8_t*)0x7fff001feecb = t41;
    *(uint8_t*)0x7fff001feeca = t42;
    *(uint8_t*)0x7fff001feec9 = t43;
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
    *(uint8_t*)0x7fff001fee27 = t44;
    *(uint8_t*)0x7fff001fee26 = t45;
    *(uint8_t*)0x7fff001fee25 = t46;
    *(uint8_t*)0x7fff001fee24 = t47;
    *(uint8_t*)0x7fff001fee23 = t48;
    *(uint8_t*)0x7fff001fee22 = t49;
    *(uint8_t*)0x7fff001fee21 = t50;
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
    *(uint8_t*)0x7fff001fef2f = t51;
    *(uint8_t*)0x7fff001fef2e = t52;
    *(uint8_t*)0x7fff001fef2d = t53;
    *(uint8_t*)0x7fff001fef2c = t54;
    *(uint8_t*)0x7fff001fef2b = t55;
    *(uint8_t*)0x7fff001fef2a = t56;
    *(uint8_t*)0x7fff001fef29 = t57;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t58;
    *(uint8_t*)0x7fff001fef3e = t59;
    *(uint8_t*)0x7fff001fef3d = t60;
    *(uint8_t*)0x7fff001fef3c = t61;
    *(uint8_t*)0x7fff001fef3b = t62;
    *(uint8_t*)0x7fff001fef3a = t63;
    *(uint8_t*)0x7fff001fef39 = t64;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t65;
    *(uint8_t*)0x7fff001fef46 = t66;
    *(uint8_t*)0x7fff001fef45 = t67;
    *(uint8_t*)0x7fff001fef44 = t68;
    *(uint8_t*)0x7fff001fef43 = t69;
    *(uint8_t*)0x7fff001fef42 = t70;
    *(uint8_t*)0x7fff001fef41 = t71;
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
    *(uint8_t*)0x7fff001fef67 = t72;
    *(uint8_t*)0x7fff001fef66 = t73;
    *(uint8_t*)0x7fff001fef65 = t74;
    *(uint8_t*)0x7fff001fef64 = t75;
    *(uint8_t*)0x7fff001fef63 = t76;
    *(uint8_t*)0x7fff001fef62 = t77;
    *(uint8_t*)0x7fff001fef61 = t78;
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
    *(uint8_t*)0x7fff001fef97 = t79;
    *(uint8_t*)0x7fff001fef96 = t80;
    *(uint8_t*)0x7fff001fef95 = t81;
    *(uint8_t*)0x7fff001fef94 = t82;
    *(uint8_t*)0x7fff001fef93 = t83;
    *(uint8_t*)0x7fff001fef92 = t84;
    *(uint8_t*)0x7fff001fef91 = t85;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t86;
    *(uint8_t*)0x7fff001fef9e = t87;
    *(uint8_t*)0x7fff001fef9d = t88;
    *(uint8_t*)0x7fff001fef9c = t89;
    *(uint8_t*)0x7fff001fef9b = t90;
    *(uint8_t*)0x7fff001fef9a = t91;
    *(uint8_t*)0x7fff001fef99 = t92;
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
    *(uint8_t*)0x7fff001fefb7 = t93;
    *(uint8_t*)0x7fff001fefb6 = t94;
    *(uint8_t*)0x7fff001fefb5 = t95;
    *(uint8_t*)0x7fff001fefb4 = t96;
    *(uint8_t*)0x7fff001fefb3 = t97;
    *(uint8_t*)0x7fff001fefb2 = t98;
    *(uint8_t*)0x7fff001fefb1 = t99;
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

    // 0x1403ff3da: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401e305b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401e3069: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401e307e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141837c5a: push rbp
    *(uint8_t*)0x7fff001fee37 = t72;
    *(uint8_t*)0x7fff001fee36 = t73;
    *(uint8_t*)0x7fff001fee35 = t74;
    *(uint8_t*)0x7fff001fee34 = t75;
    *(uint8_t*)0x7fff001fee33 = t76;
    *(uint8_t*)0x7fff001fee32 = t77;
    *(uint8_t*)0x7fff001fee31 = t78;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141837c6d: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x141837c9b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x10daf5e0cb2a2be8;

    // 0x141837ce6: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2913;

    // 0x141837d1e: cmp r13, r8
    *(bytes<0>*)<sym> = 0xe861b7e9dc77c73d;

    // 0x141837d21: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141837d31: cmp r13, r8
    *(bytes<0>*)<sym> = 0xe861b7e9dc77c73e;

    // 0x141837d68: cmp r13, r8
    *(bytes<0>*)<sym> = 0xcb3da9b7161049b4;

    // 0x141837da5: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2848;

    // 0x141837dcd: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x141837ddc: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3216;

    // 0x141837de6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3006;

    // 0x141837dfa: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3110;

    // 0x141837e43: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x69;
    *(uint8_t*)0x7fff001fedce = 0x7c;
    *(uint8_t*)0x7fff001fedcd = 0xa0;
    *(uint8_t*)0x7fff001fedcc = 0x54;
    *(uint8_t*)0x7fff001fedcb = 0xea;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xf;
    *(uint64_t*)0x7fff001fedc8 = v2820;

    // 0x141837ea0: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x34;
    *(uint8_t*)0x7fff001fed4e = 0xa4;
    *(uint8_t*)0x7fff001fed4d = 0x28;
    *(uint8_t*)0x7fff001fed4c = 0xad;
    *(uint8_t*)0x7fff001fed4b = 0x2a;
    *(uint8_t*)0x7fff001fed4a = 0x60;
    *(uint8_t*)0x7fff001fed49 = 0x72;
    *(uint64_t*)0x7fff001fed48 = v3471;

    // 0x141837ee4: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v3507;

    // 0x141837eee: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x51;
    *(uint8_t*)0x7fff001feda6 = 0x30;
    *(uint8_t*)0x7fff001feda5 = 0xf5;
    *(uint8_t*)0x7fff001feda4 = 0xf;
    *(uint8_t*)0x7fff001feda3 = 0xdd;
    *(uint8_t*)0x7fff001feda2 = 0xe3;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3563;

    // 0x141837efd: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t100;
    *(uint8_t*)0x7fff001fede6 = t101;
    *(uint8_t*)0x7fff001fede5 = t102;
    *(uint8_t*)0x7fff001fede4 = t103;
    *(uint8_t*)0x7fff001fede3 = t104;
    *(uint8_t*)0x7fff001fede2 = t105;
    *(uint8_t*)0x7fff001fede1 = t106;
    *(uint64_t*)0x7fff001fede0 = v3578;

    // 0x141837f05: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t107;
    *(uint8_t*)0x7fff001fedf6 = t108;
    *(uint8_t*)0x7fff001fedf5 = t109;
    *(uint8_t*)0x7fff001fedf4 = t110;
    *(uint8_t*)0x7fff001fedf3 = t111;
    *(uint8_t*)0x7fff001fedf2 = t112;
    *(uint8_t*)0x7fff001fedf1 = t113;
    *(uint64_t*)0x7fff001fedf0 = v3591;

    // 0x141837f10: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t114;
    *(uint8_t*)0x7fff001fee0e = t115;
    *(uint8_t*)0x7fff001fee0d = t116;
    *(uint8_t*)0x7fff001fee0c = t117;
    *(uint8_t*)0x7fff001fee0b = t118;
    *(uint8_t*)0x7fff001fee0a = t119;
    *(uint8_t*)0x7fff001fee09 = t120;
    *(uint64_t*)0x7fff001fee08 = v3604;

    // 0x141837f1b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t121;
    *(uint8_t*)0x7fff001fedae = t122;
    *(uint8_t*)0x7fff001fedad = t123;
    *(uint8_t*)0x7fff001fedac = t124;
    *(uint8_t*)0x7fff001fedab = t125;
    *(uint8_t*)0x7fff001fedaa = t126;
    *(uint8_t*)0x7fff001feda9 = t127;
    *(uint64_t*)0x7fff001feda8 = v3617;

    // 0x141837f29: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t128;
    *(uint8_t*)0x7fff001fed3e = t129;
    *(uint8_t*)0x7fff001fed3d = t130;
    *(uint8_t*)0x7fff001fed3c = t131;
    *(uint8_t*)0x7fff001fed3b = t132;
    *(uint8_t*)0x7fff001fed3a = t133;
    *(uint8_t*)0x7fff001fed39 = t134;
    *(uint64_t*)0x7fff001fed38 = v3630;

    // 0x141837f37: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xb4;
    *(uint8_t*)0x7fff001fed36 = 0xbc;
    *(uint8_t*)0x7fff001fed35 = 0x5f;
    *(uint8_t*)0x7fff001fed34 = 0x94;
    *(uint8_t*)0x7fff001fed33 = 0xd4;
    *(uint8_t*)0x7fff001fed32 = 0xdb;
    *(uint8_t*)0x7fff001fed31 = 0xbc;
    *(uint64_t*)0x7fff001fed30 = v3643;

    // 0x141837f4c: mov qword ptr [rax + rbx], rcx
    *(uint8_t*)0x7fff001fed2f = 0x24;
    *(uint8_t*)0x7fff001fed2e = 0x5c;
    *(uint8_t*)0x7fff001fed2d = 0xd1;
    *(uint8_t*)0x7fff001fed2c = 0xb8;
    *(uint8_t*)0x7fff001fed2b = 0xb3;
    *(uint8_t*)0x7fff001fed2a = 0xf1;
    *(uint8_t*)0x7fff001fed29 = 0xb3;
    *(uint64_t*)0x7fff001fed28 = v3658;

    // 0x141837f98: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141837f9f: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x27a36c;

    // 0x141837fda: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141837fe8: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141837ffb: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x11a12c;

    // 0x14183800b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x24;
    *(uint8_t*)0x7fff001fedb6 = 0x5c;
    *(uint8_t*)0x7fff001fedb5 = 0xd1;
    *(uint8_t*)0x7fff001fedb4 = 0xb8;
    *(uint8_t*)0x7fff001fedb3 = 0xb3;
    *(uint8_t*)0x7fff001fedb2 = 0xf1;
    *(uint8_t*)0x7fff001fedb1 = 0xb3;
    *(uint64_t*)0x7fff001fedb0 = v3974;

    // 0x14183803d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x51;
    *(uint8_t*)0x7fff001fed5e = 0x5a;
    *(uint8_t*)0x7fff001fed5d = 0x8;
    *(uint8_t*)0x7fff001fed5c = 0xd0;
    *(uint8_t*)0x7fff001fed5b = 0x96;
    *(uint8_t*)0x7fff001fed5a = 0x27;
    *(uint8_t*)0x7fff001fed59 = 0xa3;
    *(uint64_t*)0x7fff001fed58 = v4031;

    // 0x14183809f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x51;
    *(uint8_t*)0x7fff001fed66 = 0x5a;
    *(uint8_t*)0x7fff001fed65 = 0x8;
    *(uint8_t*)0x7fff001fed64 = 0xd0;
    *(uint8_t*)0x7fff001fed63 = 0x96;
    *(uint8_t*)0x7fff001fed62 = 0x27;
    *(uint8_t*)0x7fff001fed61 = 0xa3;
    *(uint64_t*)0x7fff001fed60 = v4142;

    // 0x141838179: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x5e;
    *(uint8_t*)0x7fff001fed56 = 0x4e;
    *(uint8_t*)0x7fff001fed55 = 0x36;
    *(uint8_t*)0x7fff001fed54 = 0x66;
    *(uint8_t*)0x7fff001fed53 = 0x85;
    *(uint8_t*)0x7fff001fed52 = 0x5a;
    *(uint8_t*)0x7fff001fed51 = 0xc7;
    *(uint64_t*)0x7fff001fed50 = v4397;

    // 0x1418381cf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5e56368a0ee83b29;

    // 0x1418381df: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4513;

    // 0x141838298: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4728;

    // 0x1418382ef: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9dc5a13dd4c1b03d;

    // 0x141838304: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4850;

    // 0x141838337: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0xa9;
    *(uint8_t*)0x7fff001fed6e = 0xf2;
    *(uint8_t*)0x7fff001fed6d = 0xa;
    *(uint8_t*)0x7fff001fed6c = 0x8;
    *(uint8_t*)0x7fff001fed6b = 0x8e;
    *(uint8_t*)0x7fff001fed6a = 0x14;
    *(uint8_t*)0x7fff001fed69 = 0xc1;
    *(uint64_t*)0x7fff001fed68 = v4921;

    // 0x141838419: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5185;

    // 0x141838424: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0xf7;
    *(uint8_t*)0x7fff001fed76 = 0x69;
    *(uint8_t*)0x7fff001fed75 = 0xf6;
    *(uint8_t*)0x7fff001fed74 = 0xfe;
    *(uint8_t*)0x7fff001fed73 = 0x93;
    *(uint8_t*)0x7fff001fed72 = 0xfc;
    *(uint8_t*)0x7fff001fed71 = 0xae;
    *(uint64_t*)0x7fff001fed70 = v5202;

    // 0x14183846d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xcd;
    *(uint8_t*)0x7fff001fed7e = 0x8c;
    *(uint8_t*)0x7fff001fed7d = 0xab;
    *(uint8_t*)0x7fff001fed7c = 0x5f;
    *(uint8_t*)0x7fff001fed7b = 0x65;
    *(uint8_t*)0x7fff001fed7a = 0xd8;
    *(uint8_t*)0x7fff001fed79 = 0xea;
    *(uint64_t*)0x7fff001fed78 = v5289;

    // 0x141838484: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5313;

    // 0x141838597: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5639;

    // 0x1418385b9: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x24;
    *(uint8_t*)0x7fff001fed86 = 0x5c;
    *(uint8_t*)0x7fff001fed85 = 0xd1;
    *(uint8_t*)0x7fff001fed84 = 0xb8;
    *(uint8_t*)0x7fff001fed83 = 0xb3;
    *(uint8_t*)0x7fff001fed82 = 0xf1;
    *(uint8_t*)0x7fff001fed81 = 0xb3;
    *(uint64_t*)0x7fff001fed80 = v5530;

    // 0x1418385ec: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x26baec761245494f;

    // 0x141838632: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xe8;
    *(uint8_t*)0x7fff001fedfe = 0x2d;
    *(uint8_t*)0x7fff001fedfd = 0xc8;
    *(uint8_t*)0x7fff001fedfc = 0x16;
    *(uint8_t*)0x7fff001fedfb = 0xf6;
    *(uint8_t*)0x7fff001fedfa = 0x76;
    *(uint8_t*)0x7fff001fedf9 = 0xcc;
    *(uint64_t*)0x7fff001fedf8 = v5819;

    // 0x141838670: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x92;
    *(uint8_t*)0x7fff001fee26 = 0x40;
    *(uint8_t*)0x7fff001fee25 = 0x18;
    *(uint8_t*)0x7fff001fee24 = 0x43;
    *(uint8_t*)0x7fff001fee23 = 0x5a;
    *(uint8_t*)0x7fff001fee22 = 0x2f;
    *(uint8_t*)0x7fff001fee21 = 0xe8;
    *(uint64_t*)0x7fff001fee20 = v5911;

    // 0x141838704: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5766;

    // 0x141838715: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6160;

    // 0x141838727: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6180;

    // 0x141838780: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t135;
    *(uint8_t*)0x7fff001fede6 = t136;
    *(uint8_t*)0x7fff001fede5 = t137;
    *(uint8_t*)0x7fff001fede4 = t138;
    *(uint8_t*)0x7fff001fede3 = t139;
    *(uint8_t*)0x7fff001fede2 = t140;
    *(uint8_t*)0x7fff001fede1 = t141;
    *(uint64_t*)0x7fff001fede0 = v6314;

    // 0x1418387aa: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t142;
    *(uint8_t*)0x7fff001fedf6 = t143;
    *(uint8_t*)0x7fff001fedf5 = t144;
    *(uint8_t*)0x7fff001fedf4 = t145;
    *(uint8_t*)0x7fff001fedf3 = t146;
    *(uint8_t*)0x7fff001fedf2 = t147;
    *(uint8_t*)0x7fff001fedf1 = t148;
    *(uint64_t*)0x7fff001fedf0 = v6363;

    // 0x1418387f8: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141838801: cmp rdx, rax
    *(bytes<0>*)<sym> = v6418;

    // 0x14183881f: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v6495;

    // 0x141838863: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t149;
    *(uint8_t*)0x7fff001fee0e = t150;
    *(uint8_t*)0x7fff001fee0d = t151;
    *(uint8_t*)0x7fff001fee0c = t152;
    *(uint8_t*)0x7fff001fee0b = t153;
    *(uint8_t*)0x7fff001fee0a = t154;
    *(uint8_t*)0x7fff001fee09 = t155;
    *(uint64_t*)0x7fff001fee08 = v6589;

    // 0x141838880: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x141838890: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xee8c0000;

    // 0x141838899: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x11740000;

    // 0x1418388a7: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x40000;

    // 0x1418389c5: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x92;
    *(uint8_t*)0x7fff001fee46 = 0x40;
    *(uint8_t*)0x7fff001fee45 = 0x18;
    *(uint8_t*)0x7fff001fee44 = 0x43;
    *(uint8_t*)0x7fff001fee43 = 0x5a;
    *(uint8_t*)0x7fff001fee42 = 0x2f;
    *(uint8_t*)0x7fff001fee41 = 0xe8;
    *(uint64_t*)0x7fff001fee40 = v7078;

    // 0x1418389c9: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x33;
    *(uint8_t*)0x7fff001fee49 = 0x74;
    *(uint64_t*)0x7fff001fee48 = v6202;

    // 0x1418389d2: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t156;
    *(uint8_t*)0x7fff001fee76 = t157;
    *(uint8_t*)0x7fff001fee75 = t158;
    *(uint8_t*)0x7fff001fee74 = t159;
    *(uint8_t*)0x7fff001fee73 = t160;
    *(uint8_t*)0x7fff001fee72 = t161;
    *(uint8_t*)0x7fff001fee71 = t162;
    *(uint64_t*)0x7fff001fee70 = v7102;

    // 0x1418389db: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t163;
    *(uint8_t*)0x7fff001fee96 = t164;
    *(uint8_t*)0x7fff001fee95 = t165;
    *(uint8_t*)0x7fff001fee94 = t166;
    *(uint8_t*)0x7fff001fee93 = t167;
    *(uint8_t*)0x7fff001fee92 = t168;
    *(uint8_t*)0x7fff001fee91 = t169;
    *(uint64_t*)0x7fff001fee90 = v7115;

    // 0x1418389e0: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t170;
    *(uint8_t*)0x7fff001fef2e = t171;
    *(uint8_t*)0x7fff001fef2d = t172;
    *(uint8_t*)0x7fff001fef2c = t173;
    *(uint8_t*)0x7fff001fef2b = t174;
    *(uint8_t*)0x7fff001fef2a = t175;
    *(uint8_t*)0x7fff001fef29 = t176;
    *(uint64_t*)0x7fff001fef28 = v6824;

    // 0x1418389e8: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x51;
    *(uint8_t*)0x7fff001fef36 = 0x5a;
    *(uint8_t*)0x7fff001fef35 = 0x8;
    *(uint8_t*)0x7fff001fef34 = 0xd0;
    *(uint8_t*)0x7fff001fef33 = 0x96;
    *(uint8_t*)0x7fff001fef32 = 0x27;
    *(uint8_t*)0x7fff001fef31 = 0xa3;
    *(uint64_t*)0x7fff001fef30 = v7044;

    // 0x141838a2d: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t177;
    *(uint8_t*)0x7fff001fef96 = t178;
    *(uint8_t*)0x7fff001fef95 = t179;
    *(uint8_t*)0x7fff001fef94 = t180;
    *(uint8_t*)0x7fff001fef93 = t181;
    *(uint8_t*)0x7fff001fef92 = t182;
    *(uint8_t*)0x7fff001fef91 = t183;
    *(uint64_t*)0x7fff001fef90 = v7207;

    // 0x141838a7b: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t184;
    *(uint8_t*)0x7fff001fefb6 = t185;
    *(uint8_t*)0x7fff001fefb5 = t186;
    *(uint8_t*)0x7fff001fefb4 = t187;
    *(uint8_t*)0x7fff001fefb3 = t188;
    *(uint8_t*)0x7fff001fefb2 = t189;
    *(uint8_t*)0x7fff001fefb1 = t190;
    *(uint64_t*)0x7fff001fefb0 = v7310;

    // 0x141838afa: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x3e;
    *(uint8_t*)0x7fff001fefde = 0x13;
    *(uint8_t*)0x7fff001fefdd = 0x67;
    *(uint8_t*)0x7fff001fefdc = 0x92;
    *(uint8_t*)0x7fff001fefdb = 0x48;
    *(uint8_t*)0x7fff001fefda = 0x70;
    *(uint8_t*)0x7fff001fefd9 = 0x8b;
    *(uint64_t*)0x7fff001fefd8 = v7447;

    // 0x141838b13: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x4f;
    *(uint8_t*)0x7fff001fefe6 = 0xf1;
    *(uint8_t*)0x7fff001fefe5 = 0xc8;
    *(uint8_t*)0x7fff001fefe4 = 0x94;
    *(uint8_t*)0x7fff001fefe3 = 0x21;
    *(uint8_t*)0x7fff001fefe2 = 0xd4;
    *(uint8_t*)0x7fff001fefe1 = 0x24;
    *(uint64_t*)0x7fff001fefe0 = v7476;

    // 0x1403dc11b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xc1;
    *(uint64_t*)0x7fff001fee38 = 0x1403dc120;

    // 0x1403dc128: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xc1;
    *(uint64_t*)0x7fff001feff8 = 0x1403dc12c;

    // 0x515a08d09627ba92: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = 0x70;
```
