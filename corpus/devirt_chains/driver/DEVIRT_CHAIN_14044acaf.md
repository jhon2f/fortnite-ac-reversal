# Devirtualized pseudocode — chain driver_14044acaf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044acaf` |
| seed | `0x54f457263d702f76` |
| insns_emulated | `4000` |
| expected_insns | `895` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe3b36e3835aa5655` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 839 |
| raw mem_writes | 7177 |
| stmts after lifting | 8016 |
| constant-only writes before fold | 7475 |
| constant-only writes after fold  | 7475 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 6847 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0xe3b36e3835aa3e8f
   rcx = 0x0
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe3b36e3835aa5657
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v5729 - v6170)
    t3 = (v6177 + v6185)
    t4 = (v6247 - v6237)
    t5 = (v6249 + v6185)
    t6 = (v6187 - v6269)
    t7 = (v6300 - v6265)
    t8 = (v6324 + v6316)
    t9 = (v6265 + v6237)
   t10 = (v6378 + v6370)
   t11 = (v6409 - v6402)
   t12 = (v6419 + v6411)
   t13 = (v6245 - v3867)
   t14 = (v6960 + v3867)
   t15 = (v7033 - v7026)
   t16 = (v7043 + v7035)
   t17 = extract<63:56>(v2048)
   t18 = extract<55:48>(v2048)
   t19 = extract<47:40>(v2048)
   t20 = extract<39:32>(v2048)
   t21 = extract<31:24>(v2048)
   t22 = extract<23:16>(v2048)
   t23 = extract<15:8>(v2048)
   t24 = extract<63:56>(v2050)
   t25 = extract<55:48>(v2050)
   t26 = extract<47:40>(v2050)
   t27 = extract<39:32>(v2050)
   t28 = extract<31:24>(v2050)
   t29 = extract<23:16>(v2050)
   t30 = extract<15:8>(v2050)
   t31 = extract<63:56>(v2054)
   t32 = extract<55:48>(v2054)
   t33 = extract<47:40>(v2054)
   t34 = extract<39:32>(v2054)
   t35 = extract<31:24>(v2054)
   t36 = extract<23:16>(v2054)
   t37 = extract<15:8>(v2054)
   t38 = extract<63:56>(v2058)
   t39 = extract<55:48>(v2058)
   t40 = extract<47:40>(v2058)
   t41 = extract<39:32>(v2058)
   t42 = extract<31:24>(v2058)
   t43 = extract<23:16>(v2058)
   t44 = extract<15:8>(v2058)
   t45 = extract<63:56>(v2056)
   t46 = extract<55:48>(v2056)
   t47 = extract<47:40>(v2056)
   t48 = extract<39:32>(v2056)
   t49 = extract<31:24>(v2056)
   t50 = extract<23:16>(v2056)
   t51 = extract<15:8>(v2056)
   t52 = extract<63:56>(v2051)
   t53 = extract<55:48>(v2051)
   t54 = extract<47:40>(v2051)
   t55 = extract<39:32>(v2051)
   t56 = extract<31:24>(v2051)
   t57 = extract<23:16>(v2051)
   t58 = extract<15:8>(v2051)
   t59 = extract<63:56>(v2053)
   t60 = extract<55:48>(v2053)
   t61 = extract<47:40>(v2053)
   t62 = extract<39:32>(v2053)
   t63 = extract<31:24>(v2053)
   t64 = extract<23:16>(v2053)
   t65 = extract<15:8>(v2053)
   t66 = extract<63:56>(v2055)
   t67 = extract<55:48>(v2055)
   t68 = extract<47:40>(v2055)
   t69 = extract<39:32>(v2055)
   t70 = extract<31:24>(v2055)
   t71 = extract<23:16>(v2055)
   t72 = extract<15:8>(v2055)
   t73 = extract<63:56>(v2057)
   t74 = extract<55:48>(v2057)
   t75 = extract<47:40>(v2057)
   t76 = extract<39:32>(v2057)
   t77 = extract<31:24>(v2057)
   t78 = extract<23:16>(v2057)
   t79 = extract<15:8>(v2057)
   t80 = extract<63:56>(v2403)
   t81 = extract<55:48>(v2403)
   t82 = extract<47:40>(v2403)
   t83 = extract<39:32>(v2403)
   t84 = extract<31:24>(v2403)
   t85 = extract<23:16>(v2403)
   t86 = extract<15:8>(v2403)
   t87 = extract<63:56>(v2059)
   t88 = extract<55:48>(v2059)
   t89 = extract<47:40>(v2059)
   t90 = extract<39:32>(v2059)
   t91 = extract<31:24>(v2059)
   t92 = extract<23:16>(v2059)
   t93 = extract<15:8>(v2059)
   t94 = extract<63:56>(v2049)
   t95 = extract<55:48>(v2049)
   t96 = extract<47:40>(v2049)
   t97 = extract<39:32>(v2049)
   t98 = extract<31:24>(v2049)
   t99 = extract<23:16>(v2049)
  t100 = extract<15:8>(v2049)
  t101 = extract<63:56>(v5544)
  t102 = extract<55:48>(v5544)
  t103 = extract<47:40>(v5544)
  t104 = extract<39:32>(v5544)
  t105 = extract<31:24>(v5544)
  t106 = extract<23:16>(v5544)
  t107 = extract<15:8>(v5544)
  t108 = extract<63:56>(v5559)
  t109 = extract<55:48>(v5559)
  t110 = extract<47:40>(v5559)
  t111 = extract<39:32>(v5559)
  t112 = extract<31:24>(v5559)
  t113 = extract<23:16>(v5559)
  t114 = extract<15:8>(v5559)
  t115 = extract<63:56>(v5574)
  t116 = extract<55:48>(v5574)
  t117 = extract<47:40>(v5574)
  t118 = extract<39:32>(v5574)
  t119 = extract<31:24>(v5574)
  t120 = extract<23:16>(v5574)
  t121 = extract<15:8>(v5574)
  t122 = extract<63:56>(v5731)
  t123 = extract<55:48>(v5731)
  t124 = extract<47:40>(v5731)
  t125 = extract<39:32>(v5731)
  t126 = extract<31:24>(v5731)
  t127 = extract<23:16>(v5731)
  t128 = extract<15:8>(v5731)
  t129 = extract<63:56>(v5757)
  t130 = extract<55:48>(v5757)
  t131 = extract<47:40>(v5757)
  t132 = extract<39:32>(v5757)
  t133 = extract<31:24>(v5757)
  t134 = extract<23:16>(v5757)
  t135 = extract<15:8>(v5757)
  t136 = extract<63:56>(v5770)
  t137 = extract<55:48>(v5770)
  t138 = extract<47:40>(v5770)
  t139 = extract<39:32>(v5770)
  t140 = extract<31:24>(v5770)
  t141 = extract<23:16>(v5770)
  t142 = extract<15:8>(v5770)
  t143 = extract<63:56>(v6498)
  t144 = extract<55:48>(v6498)
  t145 = extract<47:40>(v6498)
  t146 = extract<39:32>(v6498)
  t147 = extract<31:24>(v6498)
  t148 = extract<23:16>(v6498)
  t149 = extract<15:8>(v6498)
  t150 = extract<63:56>(v6392)
  t151 = extract<55:48>(v6392)
  t152 = extract<47:40>(v6392)
  t153 = extract<39:32>(v6392)
  t154 = extract<31:24>(v6392)
  t155 = extract<23:16>(v6392)
  t156 = extract<15:8>(v6392)
  t157 = extract<63:56>(v6964)
  t158 = extract<55:48>(v6964)
  t159 = extract<47:40>(v6964)
  t160 = extract<39:32>(v6964)
  t161 = extract<31:24>(v6964)
  t162 = extract<23:16>(v6964)
  t163 = extract<15:8>(v6964)
  t164 = extract<63:56>(v6985)
  t165 = extract<55:48>(v6985)
  t166 = extract<47:40>(v6985)
  t167 = extract<39:32>(v6985)
  t168 = extract<31:24>(v6985)
  t169 = extract<23:16>(v6985)
  t170 = extract<15:8>(v6985)
  t171 = extract<63:56>(v6998)
  t172 = extract<55:48>(v6998)
  t173 = extract<47:40>(v6998)
  t174 = extract<39:32>(v6998)
  t175 = extract<31:24>(v6998)
  t176 = extract<23:16>(v6998)
  t177 = extract<15:8>(v6998)
  t178 = extract<63:56>(v7011)
  t179 = extract<55:48>(v7011)
  t180 = extract<47:40>(v7011)
  t181 = extract<39:32>(v7011)
  t182 = extract<31:24>(v7011)
  t183 = extract<23:16>(v7011)
  t184 = extract<15:8>(v7011)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414e9cd0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a38a69: mov rbp, rsp
    rbp = v2783;

    // 0x140a38a77: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140a38a7f: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x140a38ac7: seta bl
    rbx = t1;

    // 0x140a38afa: add rcx, rax
    rcx = v2840;

    // 0x140a38b06: mov r12, rdi
    r12 = v2816;

    // 0x140a38b09: mov r10, rdi
    r10 = v2816;

    // 0x140a38b16: mov rbx, rdi
    rbx = v2816;

    // 0x140a38b27: mov rcx, r11
    rcx = v2979;

    // 0x140a38b35: mov rax, r9
    rax = v2992;

    // 0x140a38b3c: add rax, r8
    rax = v2959;

    // 0x140a38b3f: mov r14, rax
    r14 = v3005;

    // 0x140a38b42: add rax, rcx
    rax = v2985;

    // 0x140a38b85: mov r10, r12
    r10 = v2948;

    // 0x140a38bad: mov r11, r15
    r11 = v3032;

    // 0x140a38c6e: mov rdx, r12
    rdx = v2948;

    // 0x140a38c71: xor rdx, rax
    rdx = v3504;

    // 0x140a38c78: mov rcx, rdx
    rcx = v3515;

    // 0x140a38c7f: mov rsi, rdx
    rsi = v3515;

    // 0x140a38c8c: mov r8, rsi
    r8 = v3544;

    // 0x140a38c99: mov rsi, r12
    rsi = v2948;

    // 0x140a38c9c: mov r11, r12
    r11 = v2948;

    // 0x140a38c9f: xor rsi, rdx
    rsi = v3553;

    // 0x140a38ca6: mov rcx, rsi
    rcx = v3566;

    // 0x140a38cad: mov rdi, rsi
    rdi = v3566;

    // 0x140a38ced: mov rdx, r12
    rdx = v2948;

    // 0x140a38cf0: xor rdx, rax
    rdx = v3668;

    // 0x140a38cf7: mov rcx, rdx
    rcx = v3679;

    // 0x140a38cfe: mov rsi, rdx
    rsi = v3679;

    // 0x140a38d39: mov rsi, r12
    rsi = v2948;

    // 0x140a38d3c: xor rsi, rdx
    rsi = v3766;

    // 0x140a38d43: mov rcx, rsi
    rcx = v3777;

    // 0x140a38d4a: mov rax, rsi
    rax = v3777;

    // 0x140a38d5b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2673;

    // 0x140a38d5f: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x140a38d70: mov r8, rcx
    r8 = v3819;

    // 0x140a38d73: mov rdi, rcx
    rdi = v3819;

    // 0x140a38d7d: mov rcx, r8
    rcx = v3834;

    // 0x140a38d84: mov rsi, r8
    rsi = v3834;

    // 0x140a38d98: mov r10, rdi
    r10 = v3825;

    // 0x140a38d9b: mov r9, rdi
    r9 = v3825;

    // 0x140a38da5: mov rcx, r10
    rcx = v3876;

    // 0x140a38dac: mov rdi, r10
    rdi = v3876;

    // 0x140a38dce: mov r8, r9
    r8 = v3867;

    // 0x140a38dd1: mov r10, r9
    r10 = v3867;

    // 0x140a38de2: mov rcx, r8
    rcx = v3951;

    // 0x140a38de9: mov rbx, r8
    rbx = v3951;

    // 0x140a38e04: mov rcx, r10
    rcx = v3989;

    // 0x140a38e0b: mov r14, r10
    r14 = v3989;

    // 0x140a38e2d: mov r10, r12
    r10 = v2948;

    // 0x140a38e30: xor r10, r8
    r10 = v4040;

    // 0x140a38e37: mov rcx, r10
    rcx = v4051;

    // 0x140a38e3e: mov rdx, r10
    rdx = v4051;

    // 0x140a38e52: xor r12, r9
    r12 = v4080;

    // 0x140a38e59: mov rcx, r12
    rcx = v4089;

    // 0x140a38e60: mov r13, r12
    r13 = v4089;

    // 0x140a38ec5: mov r15, rsi
    r15 = v4244;

    // 0x140a38f34: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2818;

    // 0x140a38f4b: mov r12, r11
    r12 = v3557;

    // 0x140a38f4e: xor r12, rsi
    r12 = v4379;

    // 0x140a38f55: mov rcx, r12
    rcx = v4390;

    // 0x140a38f5c: mov r10, r12
    r10 = v4390;

    // 0x140a38f7a: mov r12, r11
    r12 = v3557;

    // 0x140a38f7d: xor r12, rsi
    r12 = v4437;

    // 0x140a38f84: mov rcx, r12
    rcx = v4448;

    // 0x140a38f8b: mov r13, r12
    r13 = v4448;

    // 0x140a38ff7: mov rdi, r11
    rdi = v3557;

    // 0x140a38ffa: xor rdi, rdx
    rdi = v4608;

    // 0x140a39001: mov rcx, rdi
    rcx = v4619;

    // 0x140a39008: mov rax, rdi
    rax = v4619;

    // 0x140a3901c: mov r10, r11
    r10 = v3557;

    // 0x140a3901f: mov r13, r11
    r13 = v3557;

    // 0x140a39022: xor r10, rsi
    r10 = v4648;

    // 0x140a39029: mov rcx, r10
    rcx = v4661;

    // 0x140a39030: mov r8, r10
    r8 = v4661;

    // 0x140a3904b: mov r15, r9
    r15 = v4367;

    // 0x140a39079: mov rsi, r11
    rsi = v3557;

    // 0x140a3907c: xor rsi, rax
    rsi = v4765;

    // 0x140a39083: mov rcx, rsi
    rcx = v4776;

    // 0x140a3908a: mov r10, rsi
    r10 = v4776;

    // 0x140a390c2: mov rsi, r11
    rsi = v3557;

    // 0x140a390c5: xor rsi, rdx
    rsi = v4850;

    // 0x140a390cc: mov rcx, rsi
    rcx = v4861;

    // 0x140a390d3: mov r14, rsi
    r14 = v4861;

    // 0x140a39120: mov r14, r13
    r14 = v4652;

    // 0x140a39123: xor r14, r10
    r14 = v4958;

    // 0x140a3912a: mov rcx, r14
    rcx = v4969;

    // 0x140a39131: mov rsi, r14
    rsi = v4969;

    // 0x140a39145: mov rdx, r13
    rdx = v4652;

    // 0x140a39148: xor rdx, r12
    rdx = v4998;

    // 0x140a3914f: mov rcx, rdx
    rcx = v5009;

    // 0x140a39156: mov rax, rdx
    rax = v5009;

    // 0x140a39188: mov r10, r13
    r10 = v4652;

    // 0x140a3918b: xor r10, rax
    r10 = v5076;

    // 0x140a39192: mov rcx, r10
    rcx = v5087;

    // 0x140a39199: mov r14, r10
    r14 = v5087;

    // 0x140a391d3: mov r14, r13
    r14 = v4652;

    // 0x140a391da: xor r14, rdx
    r14 = v5163;

    // 0x140a391e1: mov rcx, r14
    rcx = v5185;

    // 0x140a391e8: mov r12, r14
    r12 = v5185;

    // 0x140a39232: or rdi, rax
    rdi = v4839;

    // 0x140a39238: or rdi, qword ptr [rbp - 0x58]
    rdi = v5304;

    // 0x140a39243: or rdi, rcx
    rdi = v5311;

    // 0x140a39250: imul rax, rdi
    rax = v5336;

    // 0x140a39261: mov r9, rdi
    r9 = v5344;

    // 0x140a39264: mov rax, qword ptr [rbp - 0x70]
    rax = v4345;

    // 0x140a3926c: mov r10, qword ptr [rbp - 0x78]
    r10 = v3753;

    // 0x140a39277: mov rax, rcx
    rax = v5255;

    // 0x140a3927a: or rax, r11
    rax = v4940;

    // 0x140a39281: or r10, rdx
    r10 = v5365;

    // 0x140a3928b: or r10, rax
    r10 = v5401;

    // 0x140a39296: mov r12, qword ptr [rbp - 0x90]
    r12 = v4590;

    // 0x140a3929d: or rax, r12
    rax = v5426;

    // 0x140a392a0: or rax, r10
    rax = v5441;

    // 0x140a392ad: imul rcx, rax
    rcx = v5455;

    // 0x140a392be: mov r10, rdx
    r10 = v5463;

    // 0x140a392cb: imul rcx, rax
    rcx = v5473;

    // 0x140a392dc: mov rbx, rax
    rbx = v5481;

    // 0x140a392e9: mov rdx, r13
    rdx = v4652;

    // 0x140a392ec: xor rdx, rax
    rdx = v5491;

    // 0x140a392f3: mov rcx, rdx
    rcx = v5502;

    // 0x140a392fa: mov r13, rdx
    r13 = v5502;

    // 0x140a3930b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2673;

    // 0x140a3930f: imul r9, qword ptr [rdx + 0x100]
    r9 = v2055;

    // 0x140a3931b: imul r10, qword ptr [rdx + 0x120]
    r10 = v2057;

    // 0x140a39327: imul rbx, qword ptr [rdx + 0x150]
    rbx = v2403;

    // 0x140a39346: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3735;

    // 0x140a39354: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4332;

    // 0x140a39387: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3867;

    // 0x140a39395: mov rcx, r10
    rcx = v5685;

    // 0x140a3939c: mov rbx, r10
    rbx = v5685;

    // 0x140a393a6: mov rcx, rdx
    rcx = v5542;

    // 0x140a393a9: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x140a393b0: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x140a393b4: mov rdx, qword ptr [rdx + 0x30]
    rdx = v2050;

    // 0x140a393bc: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2390;

    // 0x140a393c7: mov rdx, qword ptr [rcx + 0xf8]
    rdx = v2053;

    // 0x140a393d2: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x140a393ea: mov r14, qword ptr [rbp - 0x40]
    r14 = v3486;

    // 0x140a393ee: mov r15, qword ptr [rbp - 0x30]
    r15 = v2927;

    // 0x140a3940b: sub r10, r11
    r10 = v5818;

    // 0x140a3940e: imul r10, rdi
    r10 = v5820;

    // 0x140a39412: add r10, r11
    r10 = v5828;

    // 0x140a39415: mov rcx, rbx
    rcx = v5811;

    // 0x140a39432: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4652;

    // 0x140a39436: mov r15, rdx
    r15 = v5862;

    // 0x140a39439: xor r15, r14
    r15 = v5860;

    // 0x140a39440: mov rcx, r15
    rcx = v5873;

    // 0x140a39447: mov r9, r15
    r9 = v5873;

    // 0x140a39455: add r11, r10
    r11 = v5832;

    // 0x140a3946f: imul r8, qword ptr [rbp - 0x20]
    r8 = v5934;

    // 0x140a39474: mov r10, r9
    r10 = v5925;

    // 0x140a39487: mov r12, rdx
    r12 = v5862;

    // 0x140a3948a: xor r12, r15
    r12 = v5964;

    // 0x140a39491: mov rcx, r12
    rcx = v5975;

    // 0x140a39498: mov r14, r12
    r14 = v5975;

    // 0x140a394b9: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4940;

    // 0x140a394c4: lea rsi, [r8 + rcx]
    rsi = v5942;

    // 0x140a394d1: sub r14, rcx
    r14 = v6056;

    // 0x140a394e1: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5262;

    // 0x140a394ec: sub r14, rcx
    r14 = v6064;

    // 0x140a39500: add rsi, rcx
    rsi = v6106;

    // 0x140a39510: mov r14, qword ptr [rbp - 0xd0]
    r14 = v5255;

    // 0x140a3951b: add rcx, r8
    rcx = v6124;

    // 0x140a39522: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2818;

    // 0x140a3953c: sub rax, r11
    rax = t2;

    // 0x140a39549: add rax, rsi
    rax = t3;

    // 0x140a39561: or r10, qword ptr [rbp - 0x90]
    r10 = v4590;

    // 0x140a3956c: add r11, r10
    r11 = v6170;

    // 0x140a3956f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5757;

    // 0x140a39573: mov rcx, rdx
    rcx = v6245;

    // 0x140a39576: sub rcx, r11
    rcx = t4;

    // 0x140a39579: add rcx, rsi
    rcx = t5;

    // 0x140a3957c: imul rcx, qword ptr [rbp - 0x20]
    rcx = v6257;

    // 0x140a39581: add r10, rcx
    r10 = v6265;

    // 0x140a39584: sub rax, r10
    rax = t6;

    // 0x140a39587: mov rsi, rax
    rsi = v6277;

    // 0x140a3959e: sub r10, rcx
    r10 = t7;

    // 0x140a395a1: sub r10, rsi
    r10 = v6308;

    // 0x140a395ae: add r12, r10
    r12 = t8;

    // 0x140a395b1: add rcx, r11
    rcx = t9;

    // 0x140a395b4: sub rax, rsi
    rax = v6277;

    // 0x140a395b7: add rcx, rsi
    rcx = v6334;

    // 0x140a395be: sub rax, r12
    rax = v6342;

    // 0x140a395c1: add rcx, r12
    rcx = v6350;

    // 0x140a395ce: add rsi, rcx
    rsi = t10;

    // 0x140a395d5: add rsi, rax
    rsi = v6380;

    // 0x140a395e5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5731;

    // 0x140a395e9: sub rdi, rax
    rdi = t11;

    // 0x140a395f6: add rcx, rdi
    rcx = t12;

    // 0x140a395fd: or r15, qword ptr [rbp - 0xd8]
    r15 = v5284;

    // 0x140a39611: or r15, qword ptr [rbp - 0x38]
    r15 = v5376;

    // 0x140a39619: add r10, rcx
    r10 = v6460;

    // 0x140a3961c: mov rax, qword ptr [rbp - 0x28]
    rax = v4652;

    // 0x140a39620: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3486;

    // 0x140a3962b: add rax, rcx
    rax = v6474;

    // 0x140a3962e: mov rcx, rax
    rcx = v6488;

    // 0x140a39631: sub rdx, qword ptr [rbp - 0xa8]
    rdx = t13;

    // 0x140a3963e: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4517;

    // 0x140a3964c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2673;

    // 0x140a39650: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6138;

    // 0x140a39684: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4293;

    // 0x140a3969f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5626;

    // 0x140a396aa: mov rax, qword ptr [rbp - 0x10]
    rax = v5716;

    // 0x140a396ae: add rax, r10
    rax = v6649;

    // 0x140a396c2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5372;

    // 0x140a396c6: imul r14, rcx
    r14 = v6672;

    // 0x140a396ca: add r10, r14
    r10 = v6682;

    // 0x140a396dd: mov r12, qword ptr [rbp - 0x90]
    r12 = v4590;

    // 0x140a396eb: sub r9, rax
    r9 = v6718;

    // 0x140a396ee: mov r11, rax
    r11 = v6714;

    // 0x140a39710: mov rax, qword ptr [rbp - 0x60]
    rax = v5744;

    // 0x140a39714: add r9, rax
    r9 = v6763;

    // 0x140a3971a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4940;

    // 0x140a39729: sub rax, r11
    rax = v6773;

    // 0x140a3972c: sub rax, rdi
    rax = v6798;

    // 0x140a39754: add r11, rbx
    r11 = v6830;

    // 0x140a39757: imul r11, rcx
    r11 = v6832;

    // 0x140a39770: sub rbx, r13
    rbx = v6844;

    // 0x140a39780: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5426;

    // 0x140a39784: imul r12, rcx
    r12 = v6870;

    // 0x140a39792: mov rax, qword ptr [rbp - 0xc0]
    rax = v5262;

    // 0x140a3979d: sub rbx, r10
    rbx = v6884;

    // 0x140a397b1: or rax, rcx
    rax = v6878;

    // 0x140a397b4: or rax, qword ptr [rbp - 0x38]
    rax = v6932;

    // 0x140a397bc: or rax, r8
    rax = v6939;

    // 0x140a397bf: imul rax, qword ptr [rbp - 0x18]
    rax = v6498;

    // 0x140a397c4: add rax, qword ptr [rbp - 0xa8]
    rax = t14;

    // 0x140a397cb: mov r8, qword ptr [rbp - 0x48]
    r8 = v2673;

    // 0x140a397d6: mov rax, qword ptr [rbp - 0x80]
    rax = v5544;

    // 0x140a397e1: mov rax, qword ptr [rbp - 0x78]
    rax = v5559;

    // 0x140a397ec: mov rax, qword ptr [rbp - 0x70]
    rax = v5574;

    // 0x140a39808: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5770;

    // 0x140a3980f: sub rdx, rcx
    rdx = t15;

    // 0x140a3981c: add rax, rdx
    rax = t16;

    // 0x140a39830: add r15, rax
    r15 = v7059;

    // 0x140a3983e: add r14, qword ptr [rbp - 0x28]
    r14 = v7086;

    // 0x140a39842: add r14, qword ptr [rbp - 8]
    r14 = v7094;

    // 0x140a39853: add rax, rdi
    rax = v7112;

    // 0x140a39872: sub rbx, rsi
    rbx = v6910;

    // 0x140a3988d: add r9, r13
    r9 = v7182;

    // 0x140a39893: add r9, r10
    r9 = v7198;

    // 0x140a39896: add r9, rsi
    r9 = v7206;

    // 0x140a39899: add r9, rax
    r9 = v7214;

    // 0x140a398ad: mov r12, r8
    r12 = v6972;

    // 0x140a398b7: pop rbp
    rbp = v2057;

    // 0x140441b2d: mov rsp, r12
    rsp = v7248;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6392;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6464;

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
    rax = v6496;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6964;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6985;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6998;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7011;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7067;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140441b3d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t17;
    *(uint8_t*)0x7fff001fee4e = t18;
    *(uint8_t*)0x7fff001fee4d = t19;
    *(uint8_t*)0x7fff001fee4c = t20;
    *(uint8_t*)0x7fff001fee4b = t21;
    *(uint8_t*)0x7fff001fee4a = t22;
    *(uint8_t*)0x7fff001fee49 = t23;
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
    *(uint8_t*)0x7fff001fee77 = t24;
    *(uint8_t*)0x7fff001fee76 = t25;
    *(uint8_t*)0x7fff001fee75 = t26;
    *(uint8_t*)0x7fff001fee74 = t27;
    *(uint8_t*)0x7fff001fee73 = t28;
    *(uint8_t*)0x7fff001fee72 = t29;
    *(uint8_t*)0x7fff001fee71 = t30;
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
    *(uint8_t*)0x7fff001fee97 = t31;
    *(uint8_t*)0x7fff001fee96 = t32;
    *(uint8_t*)0x7fff001fee95 = t33;
    *(uint8_t*)0x7fff001fee94 = t34;
    *(uint8_t*)0x7fff001fee93 = t35;
    *(uint8_t*)0x7fff001fee92 = t36;
    *(uint8_t*)0x7fff001fee91 = t37;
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
    *(uint8_t*)0x7fff001feecf = t38;
    *(uint8_t*)0x7fff001feece = t39;
    *(uint8_t*)0x7fff001feecd = t40;
    *(uint8_t*)0x7fff001feecc = t41;
    *(uint8_t*)0x7fff001feecb = t42;
    *(uint8_t*)0x7fff001feeca = t43;
    *(uint8_t*)0x7fff001feec9 = t44;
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
    *(uint8_t*)0x7fff001fee27 = t45;
    *(uint8_t*)0x7fff001fee26 = t46;
    *(uint8_t*)0x7fff001fee25 = t47;
    *(uint8_t*)0x7fff001fee24 = t48;
    *(uint8_t*)0x7fff001fee23 = t49;
    *(uint8_t*)0x7fff001fee22 = t50;
    *(uint8_t*)0x7fff001fee21 = t51;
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
    *(uint8_t*)0x7fff001fef2f = t52;
    *(uint8_t*)0x7fff001fef2e = t53;
    *(uint8_t*)0x7fff001fef2d = t54;
    *(uint8_t*)0x7fff001fef2c = t55;
    *(uint8_t*)0x7fff001fef2b = t56;
    *(uint8_t*)0x7fff001fef2a = t57;
    *(uint8_t*)0x7fff001fef29 = t58;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t59;
    *(uint8_t*)0x7fff001fef3e = t60;
    *(uint8_t*)0x7fff001fef3d = t61;
    *(uint8_t*)0x7fff001fef3c = t62;
    *(uint8_t*)0x7fff001fef3b = t63;
    *(uint8_t*)0x7fff001fef3a = t64;
    *(uint8_t*)0x7fff001fef39 = t65;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t66;
    *(uint8_t*)0x7fff001fef46 = t67;
    *(uint8_t*)0x7fff001fef45 = t68;
    *(uint8_t*)0x7fff001fef44 = t69;
    *(uint8_t*)0x7fff001fef43 = t70;
    *(uint8_t*)0x7fff001fef42 = t71;
    *(uint8_t*)0x7fff001fef41 = t72;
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
    *(uint8_t*)0x7fff001fef67 = t73;
    *(uint8_t*)0x7fff001fef66 = t74;
    *(uint8_t*)0x7fff001fef65 = t75;
    *(uint8_t*)0x7fff001fef64 = t76;
    *(uint8_t*)0x7fff001fef63 = t77;
    *(uint8_t*)0x7fff001fef62 = t78;
    *(uint8_t*)0x7fff001fef61 = t79;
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
    *(uint8_t*)0x7fff001fef97 = t80;
    *(uint8_t*)0x7fff001fef96 = t81;
    *(uint8_t*)0x7fff001fef95 = t82;
    *(uint8_t*)0x7fff001fef94 = t83;
    *(uint8_t*)0x7fff001fef93 = t84;
    *(uint8_t*)0x7fff001fef92 = t85;
    *(uint8_t*)0x7fff001fef91 = t86;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t87;
    *(uint8_t*)0x7fff001fef9e = t88;
    *(uint8_t*)0x7fff001fef9d = t89;
    *(uint8_t*)0x7fff001fef9c = t90;
    *(uint8_t*)0x7fff001fef9b = t91;
    *(uint8_t*)0x7fff001fef9a = t92;
    *(uint8_t*)0x7fff001fef99 = t93;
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
    *(uint8_t*)0x7fff001fefb7 = t94;
    *(uint8_t*)0x7fff001fefb6 = t95;
    *(uint8_t*)0x7fff001fefb5 = t96;
    *(uint8_t*)0x7fff001fefb4 = t97;
    *(uint8_t*)0x7fff001fefb3 = t98;
    *(uint8_t*)0x7fff001fefb2 = t99;
    *(uint8_t*)0x7fff001fefb1 = t100;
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

    // 0x14044acc6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414e9ce1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414e9cef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1414e9d04: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140a38a68: push rbp
    *(uint8_t*)0x7fff001fee37 = t73;
    *(uint8_t*)0x7fff001fee36 = t74;
    *(uint8_t*)0x7fff001fee35 = t75;
    *(uint8_t*)0x7fff001fee34 = t76;
    *(uint8_t*)0x7fff001fee33 = t77;
    *(uint8_t*)0x7fff001fee32 = t78;
    *(uint8_t*)0x7fff001fee31 = t79;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a38a73: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x140a38a87: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xa7;
    *(uint8_t*)0x7fff001fed96 = 0xbc;
    *(uint8_t*)0x7fff001fed95 = 0xd3;
    *(uint8_t*)0x7fff001fed94 = 0x5a;
    *(uint8_t*)0x7fff001fed93 = 0x58;
    *(uint8_t*)0x7fff001fed92 = 0xc8;
    *(uint8_t*)0x7fff001fed91 = 0x6f;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x140a38ac4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xdea3e3981cd6adc2;

    // 0x140a38ad7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x18448f3174061964;

    // 0x140a38ae8: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x18448f3174061963;

    // 0x140a38afd: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2927;

    // 0x140a38b7a: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a38bb6: cmp r8, r14
    *(bytes<0>*)<sym> = v2959;

    // 0x140a38bbc: cmp r15, r14
    *(bytes<0>*)<sym> = v3032;

    // 0x140a38bd0: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a38c0a: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a38c18: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a38c22: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a38c2d: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a38c60: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3486;

    // 0x140a38cc5: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3595;

    // 0x140a38cd8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3637;

    // 0x140a38cdf: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3655;

    // 0x140a38d21: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3735;

    // 0x140a38d2b: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3753;

    // 0x140a38dd4: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xc5;
    *(uint8_t*)0x7fff001fed8e = 0x42;
    *(uint8_t*)0x7fff001fed8d = 0x99;
    *(uint8_t*)0x7fff001fed8c = 0xba;
    *(uint8_t*)0x7fff001fed8b = 0x3b;
    *(uint8_t*)0x7fff001fed8a = 0xef;
    *(uint8_t*)0x7fff001fed89 = 0x83;
    *(uint64_t*)0x7fff001fed88 = v3867;

    // 0x140a38e7c: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3912;

    // 0x140a38e9e: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140a38eb3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8093173a775377d2;

    // 0x140a38eba: mov dword ptr [rbp - 0xb4], r9d
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint32_t*)0x7fff001fed7c = 0x1;

    // 0x140a38ed4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xca41206751ce44ea;

    // 0x140a38edb: mov dword ptr [rbp - 0xac], esi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x140a38ef1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa337c85b27ec8785;

    // 0x140a38ef8: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4293;

    // 0x140a38f12: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x2eb6c79b958b5b3f;

    // 0x140a38f19: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4332;

    // 0x140a38f24: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4345;

    // 0x140a38f3b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4c92d3322308e8f4;

    // 0x140a38fa2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xd;
    *(uint8_t*)0x7fff001fed4e = 0x99;
    *(uint8_t*)0x7fff001fed4d = 0x2b;
    *(uint8_t*)0x7fff001fed4c = 0xea;
    *(uint8_t*)0x7fff001fed4b = 0x37;
    *(uint8_t*)0x7fff001fed4a = 0x7d;
    *(uint8_t*)0x7fff001fed49 = 0xc8;
    *(uint64_t*)0x7fff001fed48 = v4479;

    // 0x140a38fc0: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x64;
    *(uint8_t*)0x7fff001fed56 = 0x43;
    *(uint8_t*)0x7fff001fed55 = 0x80;
    *(uint8_t*)0x7fff001fed54 = 0x4a;
    *(uint8_t*)0x7fff001fed53 = 0x31;
    *(uint8_t*)0x7fff001fed52 = 0x20;
    *(uint8_t*)0x7fff001fed51 = 0x21;
    *(uint64_t*)0x7fff001fed50 = v4517;

    // 0x140a38fcc: mov dword ptr [rbp - 0x60], esi
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x140a38fe6: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4590;

    // 0x140a3906b: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4752;

    // 0x140a390f7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x77accbd2e987bf3b;

    // 0x140a3910f: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4940;

    // 0x140a391d6: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v4652;

    // 0x140a39208: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc20edd514431e0b0;

    // 0x140a3921e: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5262;

    // 0x140a3922b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5284;

    // 0x140a3923c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5255;

    // 0x140a3927d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5376;

    // 0x140a39287: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5372;

    // 0x140a39292: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5426;

    // 0x140a39317: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t101;
    *(uint8_t*)0x7fff001fedb6 = t102;
    *(uint8_t*)0x7fff001fedb5 = t103;
    *(uint8_t*)0x7fff001fedb4 = t104;
    *(uint8_t*)0x7fff001fedb3 = t105;
    *(uint8_t*)0x7fff001fedb2 = t106;
    *(uint8_t*)0x7fff001fedb1 = t107;
    *(uint64_t*)0x7fff001fedb0 = v5544;

    // 0x140a39323: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t108;
    *(uint8_t*)0x7fff001fedbe = t109;
    *(uint8_t*)0x7fff001fedbd = t110;
    *(uint8_t*)0x7fff001fedbc = t111;
    *(uint8_t*)0x7fff001fedbb = t112;
    *(uint8_t*)0x7fff001fedba = t113;
    *(uint8_t*)0x7fff001fedb9 = t114;
    *(uint64_t*)0x7fff001fedb8 = v5559;

    // 0x140a3932f: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t115;
    *(uint8_t*)0x7fff001fedc6 = t116;
    *(uint8_t*)0x7fff001fedc5 = t117;
    *(uint8_t*)0x7fff001fedc4 = t118;
    *(uint8_t*)0x7fff001fedc3 = t119;
    *(uint8_t*)0x7fff001fedc2 = t120;
    *(uint8_t*)0x7fff001fedc1 = t121;
    *(uint64_t*)0x7fff001fedc0 = v5574;

    // 0x140a3935d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5626;

    // 0x140a39374: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4c92d3322308e8f3;

    // 0x140a3937a: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x140a393ac: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xbc;
    *(uint8_t*)0x7fff001fee26 = 0x37;
    *(uint8_t*)0x7fff001fee25 = 0xee;
    *(uint8_t*)0x7fff001fee24 = 0x34;
    *(uint8_t*)0x7fff001fee23 = 0x13;
    *(uint8_t*)0x7fff001fee22 = 0xf6;
    *(uint8_t*)0x7fff001fee21 = 0xfe;
    *(uint64_t*)0x7fff001fee20 = v5716;

    // 0x140a393b8: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t122;
    *(uint8_t*)0x7fff001fede6 = t123;
    *(uint8_t*)0x7fff001fede5 = t124;
    *(uint8_t*)0x7fff001fede4 = t125;
    *(uint8_t*)0x7fff001fede3 = t126;
    *(uint8_t*)0x7fff001fede2 = t127;
    *(uint8_t*)0x7fff001fede1 = t128;
    *(uint64_t*)0x7fff001fede0 = v5731;

    // 0x140a393c3: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v5744;

    // 0x140a393ce: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t129;
    *(uint8_t*)0x7fff001fee1e = t130;
    *(uint8_t*)0x7fff001fee1d = t131;
    *(uint8_t*)0x7fff001fee1c = t132;
    *(uint8_t*)0x7fff001fee1b = t133;
    *(uint8_t*)0x7fff001fee1a = t134;
    *(uint8_t*)0x7fff001fee19 = t135;
    *(uint64_t*)0x7fff001fee18 = v5757;

    // 0x140a393d9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t136;
    *(uint8_t*)0x7fff001fedae = t137;
    *(uint8_t*)0x7fff001fedad = t138;
    *(uint8_t*)0x7fff001fedac = t139;
    *(uint8_t*)0x7fff001fedab = t140;
    *(uint8_t*)0x7fff001fedaa = t141;
    *(uint8_t*)0x7fff001feda9 = t142;
    *(uint64_t*)0x7fff001feda8 = v5770;

    // 0x140a393f2: mov qword ptr [rcx + r15], r14
    *(uint8_t*)0x7fff001ff00f = 0xe3;
    *(uint8_t*)0x7fff001ff00e = 0xb3;
    *(uint8_t*)0x7fff001ff00d = 0x6e;
    *(uint8_t*)0x7fff001ff00c = 0x38;
    *(uint8_t*)0x7fff001ff00b = 0x35;
    *(uint8_t*)0x7fff001ff00a = 0xaa;
    *(uint8_t*)0x7fff001ff009 = 0x3e;
    *(uint64_t*)0x7fff001ff008 = v5785;

    // 0x140a3951e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xfe;
    *(uint8_t*)0x7fff001fee06 = 0xda;
    *(uint8_t*)0x7fff001fee05 = 0x99;
    *(uint8_t*)0x7fff001fee04 = 0x51;
    *(uint8_t*)0x7fff001fee03 = 0x8;
    *(uint8_t*)0x7fff001fee02 = 0xe5;
    *(uint8_t*)0x7fff001fee01 = 0xb3;
    *(uint64_t*)0x7fff001fee00 = v6138;

    // 0x140a39559: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6206;

    // 0x140a39638: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t143;
    *(uint8_t*)0x7fff001fee1e = t144;
    *(uint8_t*)0x7fff001fee1d = t145;
    *(uint8_t*)0x7fff001fee1c = t146;
    *(uint8_t*)0x7fff001fee1b = t147;
    *(uint8_t*)0x7fff001fee1a = t148;
    *(uint8_t*)0x7fff001fee19 = t149;
    *(uint64_t*)0x7fff001fee18 = v6498;

    // 0x140a39654: mov qword ptr [rdx], rdi
    *(uint8_t*)0x7fff001fee47 = 0xfe;
    *(uint8_t*)0x7fff001fee46 = 0xda;
    *(uint8_t*)0x7fff001fee45 = 0x99;
    *(uint8_t*)0x7fff001fee44 = 0x51;
    *(uint8_t*)0x7fff001fee43 = 0x8;
    *(uint8_t*)0x7fff001fee42 = 0xe5;
    *(uint8_t*)0x7fff001fee41 = 0xb3;
    *(uint64_t*)0x7fff001fee40 = v6535;

    // 0x140a39657: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t150;
    *(uint8_t*)0x7fff001fee4e = t151;
    *(uint8_t*)0x7fff001fee4d = t152;
    *(uint8_t*)0x7fff001fee4c = t153;
    *(uint8_t*)0x7fff001fee4b = t154;
    *(uint8_t*)0x7fff001fee4a = t155;
    *(uint8_t*)0x7fff001fee49 = t156;
    *(uint64_t*)0x7fff001fee48 = v6392;

    // 0x140a3965b: mov qword ptr [rdx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6464;

    // 0x140a3965f: mov qword ptr [rdx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xe3;
    *(uint8_t*)0x7fff001fef36 = 0xb3;
    *(uint8_t*)0x7fff001fef35 = 0x6e;
    *(uint8_t*)0x7fff001fef34 = 0x38;
    *(uint8_t*)0x7fff001fef33 = 0x35;
    *(uint8_t*)0x7fff001fef32 = 0xaa;
    *(uint8_t*)0x7fff001fef31 = 0x3e;
    *(uint64_t*)0x7fff001fef30 = v6496;

    // 0x140a396b1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xbc;
    *(uint8_t*)0x7fff001fedf6 = 0x37;
    *(uint8_t*)0x7fff001fedf5 = 0xee;
    *(uint8_t*)0x7fff001fedf4 = 0x34;
    *(uint8_t*)0x7fff001fedf3 = 0x13;
    *(uint8_t*)0x7fff001fedf2 = 0xf6;
    *(uint8_t*)0x7fff001fedf1 = 0xfe;
    *(uint64_t*)0x7fff001fedf0 = v6651;

    // 0x140a396f1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6714;

    // 0x140a39725: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6783;

    // 0x140a397cf: mov qword ptr [r8 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t157;
    *(uint8_t*)0x7fff001fef3e = t158;
    *(uint8_t*)0x7fff001fef3d = t159;
    *(uint8_t*)0x7fff001fef3c = t160;
    *(uint8_t*)0x7fff001fef3b = t161;
    *(uint8_t*)0x7fff001fef3a = t162;
    *(uint8_t*)0x7fff001fef39 = t163;
    *(uint64_t*)0x7fff001fef38 = v6964;

    // 0x140a397da: mov qword ptr [r8 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t164;
    *(uint8_t*)0x7fff001fef46 = t165;
    *(uint8_t*)0x7fff001fef45 = t166;
    *(uint8_t*)0x7fff001fef44 = t167;
    *(uint8_t*)0x7fff001fef43 = t168;
    *(uint8_t*)0x7fff001fef42 = t169;
    *(uint8_t*)0x7fff001fef41 = t170;
    *(uint64_t*)0x7fff001fef40 = v6985;

    // 0x140a397e5: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t171;
    *(uint8_t*)0x7fff001fef66 = t172;
    *(uint8_t*)0x7fff001fef65 = t173;
    *(uint8_t*)0x7fff001fef64 = t174;
    *(uint8_t*)0x7fff001fef63 = t175;
    *(uint8_t*)0x7fff001fef62 = t176;
    *(uint8_t*)0x7fff001fef61 = t177;
    *(uint64_t*)0x7fff001fef60 = v6998;

    // 0x140a397f0: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t178;
    *(uint8_t*)0x7fff001fef96 = t179;
    *(uint8_t*)0x7fff001fef95 = t180;
    *(uint8_t*)0x7fff001fef94 = t181;
    *(uint8_t*)0x7fff001fef93 = t182;
    *(uint8_t*)0x7fff001fef92 = t183;
    *(uint8_t*)0x7fff001fef91 = t184;
    *(uint64_t*)0x7fff001fef90 = v7011;

    // 0x140a39833: mov qword ptr [r8 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7067;

    // 0x140a39856: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x4d;
    *(uint8_t*)0x7fff001fefde = 0xca;
    *(uint8_t*)0x7fff001fefdd = 0xae;
    *(uint8_t*)0x7fff001fefdc = 0x80;
    *(uint8_t*)0x7fff001fefdb = 0x83;
    *(uint8_t*)0x7fff001fefda = 0xee;
    *(uint8_t*)0x7fff001fefd9 = 0x6;
    *(uint64_t*)0x7fff001fefd8 = v7120;

    // 0x140a3986b: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x73;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x9b;
    *(uint8_t*)0x7fff001fefe4 = 0x23;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0xb6;
    *(uint8_t*)0x7fff001fefe1 = 0x25;
    *(uint64_t*)0x7fff001fefe0 = v7141;

    // 0x140441b30: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x1b;
    *(uint64_t*)0x7fff001fee38 = 0x140441b35;

    // 0x140441b3d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x1b;
    *(uint64_t*)0x7fff001feff8 = 0x140441b41;

    // 0xe3b36e3835aa5655: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = 0x5c;
```
