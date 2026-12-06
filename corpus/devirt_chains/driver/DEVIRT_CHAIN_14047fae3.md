# Devirtualized pseudocode — chain driver_14047fae3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047fae3` |
| seed | `0x12c1b7f1b85d8c8b` |
| insns_emulated | `4000` |
| expected_insns | `919` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe5ed4c0f95735844` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 880 |
| raw mem_writes | 7032 |
| stmts after lifting | 7912 |
| constant-only writes before fold | 7347 |
| constant-only writes after fold  | 7347 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 6723 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xe5ed4c0f957340ae
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe5ed4c0f95735846
```

## CSE common sub-expressions

```
    t1 = (v2850 - v2848)
    t2 = (v2922 ^ v2055)
    t3 = (v3193 - v2844)
    t4 = (v3235 + v2844)
    t5 = (v3288 - v3239)
    t6 = (v3340 + v3333)
    t7 = (v5802 ^ v5798)
    t8 = (v5804 * v5798)
    t9 = (v5815 >> 0x3c)
   t10 = (v5824 >> 0x20)
   t11 = (v5826 >> (zext<64>(extract<7:0>(v5817)) & 0x3f))
   t12 = (v5842 ^ v5840)
   t13 = (v5844 * v5840)
   t14 = (v5855 >> 0x3c)
   t15 = (v5864 >> 0x20)
   t16 = (v5866 >> (zext<64>(extract<7:0>(v5857)) & 0x3f))
   t17 = (v5833 ^ v5811)
   t18 = (v5880 * v5798)
   t19 = (v5873 ^ v5851)
   t20 = (v5891 * v5840)
   t21 = (v5898 ^ v5887)
   t22 = (v5909 ^ v5902)
   t23 = (v5920 ^ v5918)
   t24 = (v5922 * v5918)
   t25 = (v5933 >> 0x3c)
   t26 = (v5942 >> 0x20)
   t27 = (v5944 >> (zext<64>(extract<7:0>(v5935)) & 0x3f))
   t28 = (v5951 ^ v5929)
   t29 = (v5958 * v5918)
   t30 = (v5965 ^ v5887)
   t31 = (v5976 ^ v5969)
   t32 = (v5987 ^ v5985)
   t33 = (v5989 * v5985)
   t34 = (v6000 >> 0x3c)
   t35 = (v6009 >> 0x20)
   t36 = (v6011 >> (zext<64>(extract<7:0>(v6002)) & 0x3f))
   t37 = (v5978 | v5911)
   t38 = (v6018 ^ v5996)
   t39 = (v6032 * v5985)
   t40 = (v6039 ^ v5887)
   t41 = (v6050 ^ v6043)
   t42 = (v6052 | v6025)
   t43 = concat(0x0, ((v6160 == 1) ? 0x1 : 0x0))
   t44 = (v6179 ^ v6175)
   t45 = (v6181 * v6175)
   t46 = (v6192 >> 0x3c)
   t47 = (v6201 >> 0x20)
   t48 = (v6203 >> (zext<64>(extract<7:0>(v6194)) & 0x3f))
   t49 = (v6210 ^ v6188)
   t50 = (v6217 * v6175)
   t51 = (v6224 ^ v5887)
   t52 = (v6237 - v5685)
   t53 = (v6277 + v6269)
   t54 = (v6177 - v6365)
   t55 = (v6388 - v6365)
   t56 = (v6390 - v6384)
   t57 = (v6365 + v6410)
   t58 = -(v6410)
   t59 = (v6876 - v6878)
   t60 = (v6888 + v6878)
   t61 = (v6963 - v6936)
   t62 = (v6982 + v6936)
   t63 = (v6994 - v6892)
   t64 = (v6900 - v6892)
   t65 = (v7166 + v7158)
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
  t150 = extract<63:56>(v2805)
  t151 = extract<55:48>(v2805)
  t152 = extract<47:40>(v2805)
  t153 = extract<39:32>(v2805)
  t154 = extract<31:24>(v2805)
  t155 = extract<23:16>(v2805)
  t156 = extract<15:8>(v2805)
  t157 = extract<63:56>(v2831)
  t158 = extract<55:48>(v2831)
  t159 = extract<47:40>(v2831)
  t160 = extract<39:32>(v2831)
  t161 = extract<31:24>(v2831)
  t162 = extract<23:16>(v2831)
  t163 = extract<15:8>(v2831)
  t164 = extract<63:56>(v2938)
  t165 = extract<55:48>(v2938)
  t166 = extract<47:40>(v2938)
  t167 = extract<39:32>(v2938)
  t168 = extract<31:24>(v2938)
  t169 = extract<23:16>(v2938)
  t170 = extract<15:8>(v2938)
  t171 = extract<63:56>(v2982)
  t172 = extract<55:48>(v2982)
  t173 = extract<47:40>(v2982)
  t174 = extract<39:32>(v2982)
  t175 = extract<31:24>(v2982)
  t176 = extract<23:16>(v2982)
  t177 = extract<15:8>(v2982)
  t178 = extract<63:56>(v2995)
  t179 = extract<55:48>(v2995)
  t180 = extract<47:40>(v2995)
  t181 = extract<39:32>(v2995)
  t182 = extract<31:24>(v2995)
  t183 = extract<23:16>(v2995)
  t184 = extract<15:8>(v2995)
  t185 = extract<63:56>(v6458)
  t186 = extract<55:48>(v6458)
  t187 = extract<47:40>(v6458)
  t188 = extract<39:32>(v6458)
  t189 = extract<31:24>(v6458)
  t190 = extract<23:16>(v6458)
  t191 = extract<15:8>(v6458)
  t192 = extract<63:56>(v7038)
  t193 = extract<55:48>(v7038)
  t194 = extract<47:40>(v7038)
  t195 = extract<39:32>(v7038)
  t196 = extract<31:24>(v7038)
  t197 = extract<23:16>(v7038)
  t198 = extract<15:8>(v7038)
  t199 = extract<63:56>(v6986)
  t200 = extract<55:48>(v6986)
  t201 = extract<47:40>(v6986)
  t202 = extract<39:32>(v6986)
  t203 = extract<31:24>(v6986)
  t204 = extract<23:16>(v6986)
  t205 = extract<15:8>(v6986)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a24fed: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142abcaf1: mov rbp, rsp
    rbp = v2770;

    // 0x142abcafb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142abcb03: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142abcb18: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142abcb24: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142abcb2c: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x142abcb3b: mov rdx, rax
    rdx = v2844;

    // 0x142abcb3e: sub rdx, r13
    rdx = t1;

    // 0x142abcb6e: mov r8, rsi
    r8 = v2907;

    // 0x142abcb8b: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142abcb97: mov r11, r8
    r11 = v2909;

    // 0x142abcb9a: xor rsi, qword ptr [r12 + 0x100]
    rsi = t2;

    // 0x142abcba9: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142abcbb5: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x142abcbc1: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x142abcbd0: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x142abcbe8: lea rdi, [r8 + rsi]
    rdi = v3010;

    // 0x142abcc0b: add rdi, r8
    rdi = v3053;

    // 0x142abcc12: mov rbx, r11
    rbx = v2936;

    // 0x142abcc19: mov r11, r14
    r11 = v2969;

    // 0x142abcc30: add r8, r14
    r8 = v3106;

    // 0x142abcc5d: mov rdi, r13
    rdi = v2848;

    // 0x142abcc60: mov r14, r13
    r14 = v2848;

    // 0x142abcc63: sub rdi, rax
    rdi = t3;

    // 0x142abcc7e: imul rdi, r11
    rdi = v3197;

    // 0x142abcc82: add rdi, rax
    rdi = t4;

    // 0x142abcc85: mov rax, qword ptr [rdx + r13]
    rax = v3164;

    // 0x142abcc90: mov rdx, rax
    rdx = v3247;

    // 0x142abcca3: mov r8, rax
    r8 = v3247;

    // 0x142abccbe: sub rsi, rdi
    rsi = t5;

    // 0x142abccc1: add rsi, rax
    rsi = t6;

    // 0x142abccc8: mov rsi, qword ptr [rsi + rdi]
    rsi = v3164;

    // 0x142abccdd: mov r15, rcx
    r15 = v2930;

    // 0x142abcd1b: mov r11, rsi
    r11 = v3360;

    // 0x142abcd25: mov rcx, r11
    rcx = v3456;

    // 0x142abcd2c: mov rdi, r11
    rdi = v3456;

    // 0x142abcd54: mov r10, rsi
    r10 = v3360;

    // 0x142abcd5e: mov rcx, r10
    rcx = v3517;

    // 0x142abcd65: mov rax, r10
    rax = v3517;

    // 0x142abcd83: mov r10, rsi
    r10 = v3360;

    // 0x142abcd91: mov rcx, r10
    rcx = v3586;

    // 0x142abcd98: mov r11, r10
    r11 = v3586;

    // 0x142abcdca: imul rbx, qword ptr [rbp - 8]
    rbx = v3402;

    // 0x142abcdd8: or r9, rcx
    r9 = v3617;

    // 0x142abcdf0: mov rcx, rsi
    rcx = v3710;

    // 0x142abcdf7: mov r11, rsi
    r11 = v3710;

    // 0x142abce39: imul r8, rcx
    r8 = v3487;

    // 0x142abce40: mov rcx, rax
    rcx = v3819;

    // 0x142abce48: mov r8, qword ptr [rbp - 0x58]
    r8 = v2969;

    // 0x142abce4c: mov rdi, r8
    rdi = v3831;

    // 0x142abce69: mov r15, r14
    r15 = v3871;

    // 0x142abce7b: add r15, rax
    r15 = v3884;

    // 0x142abce85: mov rsi, r9
    rsi = v3907;

    // 0x142abce8c: add rsi, r15
    rsi = v3899;

    // 0x142abcec9: mov rdx, rcx
    rdx = v3937;

    // 0x142abcf27: mov rax, qword ptr [rbp - 0x58]
    rax = v2969;

    // 0x142abcf3b: mov rax, rcx
    rax = v3937;

    // 0x142abcfb6: mov r15, qword ptr [rbp - 0x60]
    r15 = v2846;

    // 0x142abcfc4: mov rbx, rcx
    rbx = v4413;

    // 0x142abcfd8: mov r8, qword ptr [rbp - 0x50]
    r8 = v3360;

    // 0x142abcfdc: mov rdi, r8
    rdi = v4462;

    // 0x142abcfe6: mov rcx, rdi
    rcx = v4473;

    // 0x142abcfed: mov r9, rdi
    r9 = v4473;

    // 0x142abd00b: mov r11, r9
    r11 = v4519;

    // 0x142abd018: mov rdi, r8
    rdi = v4462;

    // 0x142abd01b: mov r14, r8
    r14 = v4462;

    // 0x142abd025: mov rcx, rdi
    rcx = v4538;

    // 0x142abd02c: mov rax, rdi
    rax = v4538;

    // 0x142abd040: mov r9, r14
    r9 = v4529;

    // 0x142abd04a: mov rcx, r9
    rcx = v4578;

    // 0x142abd051: mov r10, r9
    r10 = v4578;

    // 0x142abd083: mov r8, r14
    r8 = v4529;

    // 0x142abd08d: mov rcx, r8
    rcx = v4656;

    // 0x142abd094: mov r9, r8
    r9 = v4656;

    // 0x142abd0ba: add rsi, rbx
    rsi = v4447;

    // 0x142abd0e7: mov r9, r14
    r9 = v4529;

    // 0x142abd0ea: mov r12, r14
    r12 = v4529;

    // 0x142abd0f4: mov rcx, r9
    rcx = v4781;

    // 0x142abd0fb: mov r10, r9
    r10 = v4781;

    // 0x142abd126: mov rbx, rax
    rbx = v4842;

    // 0x142abd137: mov r14, qword ptr [rbp - 0x48]
    r14 = v2818;

    // 0x142abd13b: mov rdi, r14
    rdi = v4864;

    // 0x142abd145: mov rcx, rdi
    rcx = v4875;

    // 0x142abd14c: mov rdx, rdi
    rdx = v4875;

    // 0x142abd160: mov r10, r14
    r10 = v4864;

    // 0x142abd16a: mov rcx, r10
    rcx = v4915;

    // 0x142abd171: mov r11, r10
    r11 = v4915;

    // 0x142abd1a3: mov r9, r14
    r9 = v4864;

    // 0x142abd1ad: mov rcx, r9
    rcx = v4993;

    // 0x142abd1b4: mov r10, r9
    r10 = v4993;

    // 0x142abd1eb: mov r9, r14
    r9 = v4864;

    // 0x142abd1f5: mov rcx, r9
    rcx = v5080;

    // 0x142abd1fc: mov r10, r9
    r10 = v5080;

    // 0x142abd206: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3666;

    // 0x142abd20a: mov r11, qword ptr [rbp - 0x20]
    r11 = v3856;

    // 0x142abd22f: mov r9, rsi
    r9 = v5159;

    // 0x142abd23c: mov rdi, r14
    rdi = v4864;

    // 0x142abd246: mov rcx, rdi
    rcx = v5174;

    // 0x142abd24d: mov r10, rdi
    r10 = v5174;

    // 0x142abd26f: mov rax, r10
    rax = v5232;

    // 0x142abd272: sub rax, r8
    rax = v5250;

    // 0x142abd28c: mov rdi, r14
    rdi = v4864;

    // 0x142abd296: mov rcx, rdi
    rcx = v5281;

    // 0x142abd29d: mov rax, rdi
    rax = v5281;

    // 0x142abd2ab: add rdx, r8
    rdx = v5049;

    // 0x142abd2bf: mov r8, r14
    r8 = v4864;

    // 0x142abd2c9: mov rcx, r8
    rcx = v5344;

    // 0x142abd2d0: mov rsi, r8
    rsi = v5344;

    // 0x142abd2ee: mov r8, r14
    r8 = v4864;

    // 0x142abd2f8: mov rcx, r8
    rcx = v5402;

    // 0x142abd2ff: mov r9, r8
    r9 = v5402;

    // 0x142abd33a: mov r8, r14
    r8 = v4864;

    // 0x142abd344: mov rcx, r8
    rcx = v5485;

    // 0x142abd34b: mov r9, r8
    r9 = v5485;

    // 0x142abd36c: mov r10, qword ptr [rbp - 8]
    r10 = v3222;

    // 0x142abd373: mov r8, r15
    r8 = v4422;

    // 0x142abd383: sub r9, rdx
    r9 = v5554;

    // 0x142abd38d: imul r9, rdi
    r9 = v5556;

    // 0x142abd391: mov rbx, r9
    rbx = v5577;

    // 0x142abd39d: mov r11, rdi
    r11 = v5597;

    // 0x142abd3aa: mov r9, r14
    r9 = v4864;

    // 0x142abd3b4: mov rcx, r9
    rcx = v5612;

    // 0x142abd3bb: mov rdi, r9
    rdi = v5612;

    // 0x142abd3d6: sub rdi, rdx
    rdi = v5670;

    // 0x142abd3d9: mov r9, rbx
    r9 = v5581;

    // 0x142abd3f6: mov rsi, r12
    rsi = v4772;

    // 0x142abd400: mov rcx, rsi
    rcx = v5716;

    // 0x142abd407: mov r15, rsi
    r15 = v5716;

    // 0x142abd415: lea rcx, [rbx + r13]
    rcx = v5581;

    // 0x142abd41d: add rcx, rdx
    rcx = v5749;

    // 0x142abd442: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2831;

    // 0x142abd446: mov r10, rdi
    r10 = v5800;

    // 0x142abd449: xor r10, rsi
    r10 = t7;

    // 0x142abd44c: imul r10, rsi
    r10 = t8;

    // 0x142abd450: mov rcx, r10
    rcx = v5811;

    // 0x142abd453: shr rcx, 0x3c
    rcx = t9;

    // 0x142abd457: mov rax, r10
    rax = v5811;

    // 0x142abd45a: shr rax, 0x20
    rax = t10;

    // 0x142abd45e: shr rax, cl
    rax = t11;

    // 0x142abd46b: mov r14, rdi
    r14 = v5800;

    // 0x142abd46e: xor r14, rbx
    r14 = t12;

    // 0x142abd471: imul r14, rbx
    r14 = t13;

    // 0x142abd475: mov rcx, r14
    rcx = v5851;

    // 0x142abd478: shr rcx, 0x3c
    rcx = t14;

    // 0x142abd47c: mov r12, r14
    r12 = v5851;

    // 0x142abd47f: shr r12, 0x20
    r12 = t15;

    // 0x142abd483: shr r12, cl
    r12 = t16;

    // 0x142abd486: xor rax, r10
    rax = t17;

    // 0x142abd489: imul rax, rsi
    rax = t18;

    // 0x142abd48d: xor r12, r14
    r12 = t19;

    // 0x142abd490: imul r12, rbx
    r12 = t20;

    // 0x142abd494: xor r12, rax
    r12 = t21;

    // 0x142abd4a1: xor r10, r12
    r10 = t22;

    // 0x142abd4ae: mov rbx, rdi
    rbx = v5800;

    // 0x142abd4b1: xor rbx, rsi
    rbx = t23;

    // 0x142abd4b4: imul rbx, rsi
    rbx = t24;

    // 0x142abd4b8: mov rcx, rbx
    rcx = v5929;

    // 0x142abd4bb: shr rcx, 0x3c
    rcx = t25;

    // 0x142abd4bf: mov r14, rbx
    r14 = v5929;

    // 0x142abd4c2: shr r14, 0x20
    r14 = t26;

    // 0x142abd4c6: shr r14, cl
    r14 = t27;

    // 0x142abd4c9: xor r14, rbx
    r14 = t28;

    // 0x142abd4cc: imul r14, rsi
    r14 = t29;

    // 0x142abd4d0: xor r14, rax
    r14 = t30;

    // 0x142abd4dd: xor rsi, r14
    rsi = t31;

    // 0x142abd4ea: mov r14, rdi
    r14 = v5800;

    // 0x142abd4ed: xor r14, rbx
    r14 = t32;

    // 0x142abd4f0: imul r14, rbx
    r14 = t33;

    // 0x142abd4f4: mov rcx, r14
    rcx = v5996;

    // 0x142abd4f7: shr rcx, 0x3c
    rcx = t34;

    // 0x142abd4fb: mov r12, r14
    r12 = v5996;

    // 0x142abd4fe: shr r12, 0x20
    r12 = t35;

    // 0x142abd502: shr r12, cl
    r12 = t36;

    // 0x142abd505: or rsi, r10
    rsi = t37;

    // 0x142abd508: xor r12, r14
    r12 = t38;

    // 0x142abd50b: imul r12, rbx
    r12 = t39;

    // 0x142abd50f: xor r12, rax
    r12 = t40;

    // 0x142abd51c: xor rcx, r12
    rcx = t41;

    // 0x142abd51f: mov r10, qword ptr [rbp - 0x10]
    r10 = v2936;

    // 0x142abd534: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3771;

    // 0x142abd53f: mov r14, r15
    r14 = v5791;

    // 0x142abd542: sub r14, rdx
    r14 = v6107;

    // 0x142abd548: sub r14, r13
    r14 = v6117;

    // 0x142abd54b: sub r14, r11
    r14 = v6125;

    // 0x142abd55f: or rcx, rsi
    rcx = t42;

    // 0x142abd567: sete cl
    rcx = t43;

    // 0x142abd56d: mov rsi, rcx
    rsi = v6166;

    // 0x142abd57a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2831;

    // 0x142abd57e: mov r12, rbx
    r12 = v6177;

    // 0x142abd581: xor r12, r10
    r12 = t44;

    // 0x142abd584: imul r12, r10
    r12 = t45;

    // 0x142abd588: mov rcx, r12
    rcx = v6188;

    // 0x142abd58b: shr rcx, 0x3c
    rcx = t46;

    // 0x142abd58f: mov r8, r12
    r8 = v6188;

    // 0x142abd592: shr r8, 0x20
    r8 = t47;

    // 0x142abd596: shr r8, cl
    r8 = t48;

    // 0x142abd599: xor r8, r12
    r8 = t49;

    // 0x142abd59c: imul r8, r10
    r8 = t50;

    // 0x142abd5a0: xor r8, rax
    r8 = t51;

    // 0x142abd5a3: mov rax, r8
    rax = v6228;

    // 0x142abd5a6: sub rax, rdx
    rax = v6235;

    // 0x142abd5a9: sub rax, r9
    rax = t52;

    // 0x142abd5ac: sub rax, r13
    rax = v6245;

    // 0x142abd5af: sub rax, r11
    rax = v6253;

    // 0x142abd5b2: sub rax, r14
    rax = v6261;

    // 0x142abd5bf: add rcx, rax
    rcx = t53;

    // 0x142abd5c2: add rdx, qword ptr [rbp - 0x70]
    rdx = v2792;

    // 0x142abd5ca: add rdx, r11
    rdx = v6295;

    // 0x142abd5cd: add rdx, r14
    rdx = v6303;

    // 0x142abd5e5: add rax, rcx
    rax = v6321;

    // 0x142abd5e8: mov rdi, rax
    rdi = v6344;

    // 0x142abd5ef: mov rax, qword ptr [rbp - 0xa8]
    rax = v2805;

    // 0x142abd5f6: sub rbx, rax
    rbx = t54;

    // 0x142abd5f9: mov r10, qword ptr [rbp - 8]
    r10 = v5641;

    // 0x142abd5fd: or r10, qword ptr [rbp - 0x20]
    r10 = v5564;

    // 0x142abd601: imul rbx, r10
    rbx = v6367;

    // 0x142abd605: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2938;

    // 0x142abd60c: sub rdx, rax
    rdx = t55;

    // 0x142abd60f: sub rdx, rbx
    rdx = t56;

    // 0x142abd617: add rdx, rbx
    rdx = v6384;

    // 0x142abd61a: add rax, rdx
    rax = t57;

    // 0x142abd61d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6089;

    // 0x142abd621: or rcx, rsi
    rcx = v6173;

    // 0x142abd628: neg rdx
    rdx = t58;

    // 0x142abd62f: add rdx, rax
    rdx = v6418;

    // 0x142abd632: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x142abd647: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2969;

    // 0x142abd64b: mov rax, rbx
    rax = v6492;

    // 0x142abd652: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4842;

    // 0x142abd656: or rcx, qword ptr [rbp - 0x28]
    rcx = v5203;

    // 0x142abd670: add r11, rax
    r11 = v6496;

    // 0x142abd67f: add r14, rdx
    r14 = v6535;

    // 0x142abd68c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3360;

    // 0x142abd690: mov rdi, rdx
    rdi = v6549;

    // 0x142abd69a: mov rcx, rdi
    rcx = v6560;

    // 0x142abd6a1: mov rsi, rdi
    rsi = v6560;

    // 0x142abd6bc: mov rcx, rdx
    rcx = v6598;

    // 0x142abd6c3: mov rax, rdx
    rax = v6598;

    // 0x142abd6f8: mov rax, qword ptr [rbp - 0x90]
    rax = v4413;

    // 0x142abd6ff: add rax, r14
    rax = v6675;

    // 0x142abd702: imul rax, r10
    rax = v6677;

    // 0x142abd706: add r11, rax
    r11 = v6685;

    // 0x142abd709: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3164;

    // 0x142abd710: add rdx, r14
    rdx = v6697;

    // 0x142abd716: mov r12, qword ptr [rbp - 0x18]
    r12 = v6070;

    // 0x142abd71e: add r11, rdx
    r11 = v6689;

    // 0x142abd721: add rbx, rcx
    rbx = v6667;

    // 0x142abd756: sub r9, rdx
    r9 = v6795;

    // 0x142abd759: sub r14, rdx
    r14 = v6803;

    // 0x142abd75c: mov r13, qword ptr [rbp - 0x40]
    r13 = v6089;

    // 0x142abd764: add r11, r9
    r11 = v6721;

    // 0x142abd767: sub r14, r9
    r14 = v6819;

    // 0x142abd76a: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6173;

    // 0x142abd772: add r14, r11
    r14 = v6833;

    // 0x142abd775: mov r11, qword ptr [rbp - 0x68]
    r11 = v2673;

    // 0x142abd780: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2982;

    // 0x142abd787: mov rax, qword ptr [rbp - 0x50]
    rax = v3360;

    // 0x142abd78b: sub rdx, rax
    rdx = t59;

    // 0x142abd78e: imul rdx, r10
    rdx = v6880;

    // 0x142abd792: add rdx, rax
    rdx = t60;

    // 0x142abd795: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3247;

    // 0x142abd7ad: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3297;

    // 0x142abd7be: mov rax, qword ptr [rbp - 0x60]
    rax = v2846;

    // 0x142abd7ca: or rax, qword ptr [rbp - 0xf0]
    rax = v2877;

    // 0x142abd7d1: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2995;

    // 0x142abd7d8: sub rcx, rdi
    rcx = t61;

    // 0x142abd7db: mov r9, qword ptr [rbp - 0x38]
    r9 = v6428;

    // 0x142abd7df: or rax, r9
    rax = v6956;

    // 0x142abd7e2: imul rax, rcx
    rax = v6965;

    // 0x142abd7e6: add rax, rdi
    rax = t62;

    // 0x142abd7e9: mov rcx, rdi
    rcx = v6936;

    // 0x142abd7ec: sub rcx, rdx
    rcx = t63;

    // 0x142abd7f3: sub rsi, rdx
    rsi = t64;

    // 0x142abd7f6: add rdx, rcx
    rdx = v6892;

    // 0x142abd7f9: sub rsi, rcx
    rsi = v7008;

    // 0x142abd7fc: mov rcx, rsi
    rcx = v7024;

    // 0x142abd803: add rcx, rdx
    rcx = v7016;

    // 0x142abd825: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4842;

    // 0x142abd82d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5232;

    // 0x142abd834: sub rdx, rcx
    rdx = v7084;

    // 0x142abd844: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5203;

    // 0x142abd84c: sub r15, rcx
    r15 = v5791;

    // 0x142abd84f: sub r15, rax
    r15 = v7110;

    // 0x142abd85f: add rax, rcx
    rax = v7080;

    // 0x142abd862: mov r9, r13
    r9 = v6827;

    // 0x142abd869: sub r8, rax
    r8 = v6228;

    // 0x142abd86c: sub r8, r15
    r8 = v7150;

    // 0x142abd879: add rcx, r8
    rcx = t65;

    // 0x142abd87c: add rax, qword ptr [rbp - 0x70]
    rax = v2792;

    // 0x142abd880: add rax, r15
    rax = v7176;

    // 0x142abd894: add rdx, rcx
    rdx = v7194;

    // 0x142abd8c4: add rcx, rdx
    rcx = v7237;

    // 0x142abd8cb: sub rdx, rcx
    rdx = v7233;

    // 0x142abd8d8: add rsi, rdx
    rsi = v7259;

    // 0x142abd8db: imul rsi, qword ptr [rbp - 0x20]
    rsi = v7261;

    // 0x142abd8f5: sub rdx, rdi
    rdx = v7273;

    // 0x142abd909: sub rdx, r8
    rdx = v7295;

    // 0x142abd910: sub rdx, r9
    rdx = v7317;

    // 0x142abd913: mov r10, r9
    r10 = v7325;

    // 0x142abd927: add rax, qword ptr [rbp - 0x78]
    rax = v2956;

    // 0x142abd92b: add rax, rcx
    rax = v7353;

    // 0x142abd931: add rax, rdi
    rax = v7369;

    // 0x142abd934: add rax, r8
    rax = v7377;

    // 0x142abd937: add rax, r10
    rax = v7385;

    // 0x142abd93a: add rax, r9
    rax = v7393;

    // 0x142abd94e: mov r12, r11
    r12 = v6863;

    // 0x142abd958: pop rbp
    rbp = v2057;

    // 0x14041dec0: mov rsp, r12
    rsp = v7427;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6458;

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
    rax = v6855;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7038;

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
    rdx = v6986;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041ded0: call qword ptr [rsp + 8]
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

    // 0x14047fafa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a24ffe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a2500f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142abcaf0: push rbp
    *(uint8_t*)0x7fff001fee37 = t122;
    *(uint8_t*)0x7fff001fee36 = t123;
    *(uint8_t*)0x7fff001fee35 = t124;
    *(uint8_t*)0x7fff001fee34 = t125;
    *(uint8_t*)0x7fff001fee33 = t126;
    *(uint8_t*)0x7fff001fee32 = t127;
    *(uint8_t*)0x7fff001fee31 = t128;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142abcaff: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x3a;
    *(uint8_t*)0x7fff001fedc6 = 0x1b;
    *(uint8_t*)0x7fff001fedc5 = 0xf8;
    *(uint8_t*)0x7fff001fedc4 = 0x95;
    *(uint8_t*)0x7fff001fedc3 = 0x61;
    *(uint8_t*)0x7fff001fedc2 = 0x46;
    *(uint8_t*)0x7fff001fedc1 = 0xe0;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x142abcb08: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t150;
    *(uint8_t*)0x7fff001fed8e = t151;
    *(uint8_t*)0x7fff001fed8d = t152;
    *(uint8_t*)0x7fff001fed8c = t153;
    *(uint8_t*)0x7fff001fed8b = t154;
    *(uint8_t*)0x7fff001fed8a = t155;
    *(uint8_t*)0x7fff001fed89 = t156;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x142abcb14: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x142abcb20: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t157;
    *(uint8_t*)0x7fff001fedfe = t158;
    *(uint8_t*)0x7fff001fedfd = t159;
    *(uint8_t*)0x7fff001fedfc = t160;
    *(uint8_t*)0x7fff001fedfb = t161;
    *(uint8_t*)0x7fff001fedfa = t162;
    *(uint8_t*)0x7fff001fedf9 = t163;
    *(uint64_t*)0x7fff001fedf8 = v2831;

    // 0x142abcb4d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xeb70e241f83cebdf;

    // 0x142abcb54: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2877;

    // 0x142abcb67: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xeb70e241f83cebe0;

    // 0x142abcba2: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t164;
    *(uint8_t*)0x7fff001fed96 = t165;
    *(uint8_t*)0x7fff001fed95 = t166;
    *(uint8_t*)0x7fff001fed94 = t167;
    *(uint8_t*)0x7fff001fed93 = t168;
    *(uint8_t*)0x7fff001fed92 = t169;
    *(uint8_t*)0x7fff001fed91 = t170;
    *(uint64_t*)0x7fff001fed90 = v2938;

    // 0x142abcbb1: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2956;

    // 0x142abcbbd: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2969;

    // 0x142abcbc9: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t171;
    *(uint8_t*)0x7fff001fed56 = t172;
    *(uint8_t*)0x7fff001fed55 = t173;
    *(uint8_t*)0x7fff001fed54 = t174;
    *(uint8_t*)0x7fff001fed53 = t175;
    *(uint8_t*)0x7fff001fed52 = t176;
    *(uint8_t*)0x7fff001fed51 = t177;
    *(uint64_t*)0x7fff001fed50 = v2982;

    // 0x142abcbd8: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t178;
    *(uint8_t*)0x7fff001fed4e = t179;
    *(uint8_t*)0x7fff001fed4d = t180;
    *(uint8_t*)0x7fff001fed4c = t181;
    *(uint8_t*)0x7fff001fed4b = t182;
    *(uint8_t*)0x7fff001fed4a = t183;
    *(uint8_t*)0x7fff001fed49 = t184;
    *(uint64_t*)0x7fff001fed48 = v2995;

    // 0x142abcbfd: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142abcc15: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2936;

    // 0x142abcc1f: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3088;

    // 0x142abcc3a: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3123;

    // 0x142abcc41: cmp r8, r11
    *(bytes<0>*)<sym> = v3116;

    // 0x142abcc52: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x8c;
    *(uint8_t*)0x7fff001fed86 = 0x6;
    *(uint8_t*)0x7fff001fed85 = 0x78;
    *(uint8_t*)0x7fff001fed84 = 0x70;
    *(uint8_t*)0x7fff001fed83 = 0xcd;
    *(uint8_t*)0x7fff001fed82 = 0xe4;
    *(uint8_t*)0x7fff001fed81 = 0xe;
    *(uint64_t*)0x7fff001fed80 = v3164;

    // 0x142abcc59: mov qword ptr [rdi + r13], r14
    *(uint8_t*)0x7fff001fed37 = 0x8c;
    *(uint8_t*)0x7fff001fed36 = 0x6;
    *(uint8_t*)0x7fff001fed35 = 0x78;
    *(uint8_t*)0x7fff001fed34 = 0x70;
    *(uint8_t*)0x7fff001fed33 = 0xcd;
    *(uint8_t*)0x7fff001fed32 = 0xe4;
    *(uint8_t*)0x7fff001fed31 = 0xe;
    *(uint64_t*)0x7fff001fed30 = v3164;

    // 0x142abcc73: cmp r9, r8
    *(bytes<0>*)<sym> = 0xc93f719ff2f6e0a;

    // 0x142abcc7a: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3222;

    // 0x142abcc89: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x8c;
    *(uint8_t*)0x7fff001fed6e = 0x6;
    *(uint8_t*)0x7fff001fed6d = 0x78;
    *(uint8_t*)0x7fff001fed6c = 0x70;
    *(uint8_t*)0x7fff001fed6b = 0xcd;
    *(uint8_t*)0x7fff001fed6a = 0xe4;
    *(uint8_t*)0x7fff001fed69 = 0xe;
    *(uint64_t*)0x7fff001fed68 = v3247;

    // 0x142abcc96: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x30;
    *(uint8_t*)0x7fff001fed63 = 0xcd;
    *(uint8_t*)0x7fff001fed62 = 0xe4;
    *(uint8_t*)0x7fff001fed61 = 0xe;
    *(uint64_t*)0x7fff001fed60 = v3262;

    // 0x142abccaa: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x2;
    *(uint8_t*)0x7fff001fed5a = 0x30;
    *(uint8_t*)0x7fff001fed59 = 0x19;
    *(uint64_t*)0x7fff001fed58 = v3297;

    // 0x142abccb1: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xd0;

    // 0x142abccd6: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x5d;
    *(uint8_t*)0x7fff001fedd6 = 0x8;
    *(uint8_t*)0x7fff001fedd5 = 0xd7;
    *(uint8_t*)0x7fff001fedd4 = 0xc7;
    *(uint8_t*)0x7fff001fedd3 = 0xe8;
    *(uint8_t*)0x7fff001fedd2 = 0x92;
    *(uint8_t*)0x7fff001fedd1 = 0x16;
    *(uint64_t*)0x7fff001fedd0 = v2846;

    // 0x142abcd86: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x8c;
    *(uint8_t*)0x7fff001fede6 = 0x6;
    *(uint8_t*)0x7fff001fede5 = 0x78;
    *(uint8_t*)0x7fff001fede4 = 0x70;
    *(uint8_t*)0x7fff001fede3 = 0xcd;
    *(uint8_t*)0x7fff001fede2 = 0xe4;
    *(uint8_t*)0x7fff001fede1 = 0xe;
    *(uint64_t*)0x7fff001fede0 = v3360;

    // 0x142abcdb9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3553;

    // 0x142abcdd2: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3666;

    // 0x142abce15: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142abce22: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3771;

    // 0x142abce5e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3856;

    // 0x142abce77: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3884;

    // 0x142abced0: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x142abcee7: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142abceee: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x7340ae;

    // 0x142abcf44: cmp qword ptr [rbp - 0x30], r15
    *(bytes<0>*)<sym> = v3884;

    // 0x142abcf4b: cmp rcx, r15
    *(bytes<0>*)<sym> = v3937;

    // 0x142abcf66: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142abcf74: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142abcf89: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x4c0f95;

    // 0x142abcfc7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xe5;
    *(uint8_t*)0x7fff001feda6 = 0xed;
    *(uint8_t*)0x7fff001feda5 = 0x4c;
    *(uint8_t*)0x7fff001feda4 = 0xf;
    *(uint8_t*)0x7fff001feda3 = 0x95;
    *(uint8_t*)0x7fff001feda2 = 0x73;
    *(uint8_t*)0x7fff001feda1 = 0x40;
    *(uint64_t*)0x7fff001feda0 = v4413;

    // 0x142abd0c0: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x2;
    *(uint8_t*)0x7fff001fed9e = 0x10;
    *(uint8_t*)0x7fff001fed9d = 0x41;
    *(uint8_t*)0x7fff001fed9c = 0x5e;
    *(uint8_t*)0x7fff001fed9b = 0xe8;
    *(uint8_t*)0x7fff001fed9a = 0x29;
    *(uint8_t*)0x7fff001fed99 = 0xfb;
    *(uint64_t*)0x7fff001fed98 = v4724;

    // 0x142abd119: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe83adb6a0c17003f;

    // 0x142abd129: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4842;

    // 0x142abd20e: mov qword ptr [r11 + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0xe5;
    *(uint8_t*)0x7fff001ff00e = 0xed;
    *(uint8_t*)0x7fff001ff00d = 0x4c;
    *(uint8_t*)0x7fff001ff00c = 0xf;
    *(uint8_t*)0x7fff001ff00b = 0x95;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0x40;
    *(uint64_t*)0x7fff001ff008 = v4716;

    // 0x142abd228: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x93c1d52612540e44;

    // 0x142abd25a: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5203;

    // 0x142abd268: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x99;
    *(uint8_t*)0x7fff001fedae = 0xc3;
    *(uint8_t*)0x7fff001fedad = 0x4d;
    *(uint8_t*)0x7fff001fedac = 0x9a;
    *(uint8_t*)0x7fff001fedab = 0x26;
    *(uint8_t*)0x7fff001fedaa = 0xa6;
    *(uint8_t*)0x7fff001feda9 = 0xa7;
    *(uint64_t*)0x7fff001feda8 = v5232;

    // 0x142abd389: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5564;

    // 0x142abd3c8: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5641;

    // 0x142abd419: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xf9;
    *(uint8_t*)0x7fff001fedee = 0xe2;
    *(uint8_t*)0x7fff001feded = 0x72;
    *(uint8_t*)0x7fff001fedec = 0x44;
    *(uint8_t*)0x7fff001fedeb = 0x1c;
    *(uint8_t*)0x7fff001fedea = 0xa6;
    *(uint8_t*)0x7fff001fede9 = 0x72;
    *(uint64_t*)0x7fff001fede8 = v5749;

    // 0x142abd52c: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6070;

    // 0x142abd53b: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6089;

    // 0x142abd5dd: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6173;

    // 0x142abd5eb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xad;
    *(uint8_t*)0x7fff001fee26 = 0x91;
    *(uint8_t*)0x7fff001fee25 = 0xae;
    *(uint8_t*)0x7fff001fee24 = 0x19;
    *(uint8_t*)0x7fff001fee23 = 0xc0;
    *(uint8_t*)0x7fff001fee22 = 0x5d;
    *(uint8_t*)0x7fff001fee21 = 0xa3;
    *(uint64_t*)0x7fff001fee20 = v6344;

    // 0x142abd624: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6428;

    // 0x142abd636: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = 0xad;
    *(uint8_t*)0x7fff001fee46 = 0x91;
    *(uint8_t*)0x7fff001fee45 = 0xae;
    *(uint8_t*)0x7fff001fee44 = 0x19;
    *(uint8_t*)0x7fff001fee43 = 0xc0;
    *(uint8_t*)0x7fff001fee42 = 0x5d;
    *(uint8_t*)0x7fff001fee41 = 0xa3;
    *(uint64_t*)0x7fff001fee40 = v6352;

    // 0x142abd639: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t185;
    *(uint8_t*)0x7fff001fee4e = t186;
    *(uint8_t*)0x7fff001fee4d = t187;
    *(uint8_t*)0x7fff001fee4c = t188;
    *(uint8_t*)0x7fff001fee4b = t189;
    *(uint8_t*)0x7fff001fee4a = t190;
    *(uint8_t*)0x7fff001fee49 = t191;
    *(uint64_t*)0x7fff001fee48 = v6458;

    // 0x142abd735: cmp rbx, qword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = v6739;

    // 0x142abd779: mov qword ptr [r11 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0xe5;
    *(uint8_t*)0x7fff001fef36 = 0xed;
    *(uint8_t*)0x7fff001fef35 = 0x4c;
    *(uint8_t*)0x7fff001fef34 = 0xf;
    *(uint8_t*)0x7fff001fef33 = 0x95;
    *(uint8_t*)0x7fff001fef32 = 0x73;
    *(uint8_t*)0x7fff001fef31 = 0x40;
    *(uint64_t*)0x7fff001fef30 = v6855;

    // 0x142abd7a6: cmp rax, qword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = 0x110;

    // 0x142abd806: mov qword ptr [r11 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t192;
    *(uint8_t*)0x7fff001fef3e = t193;
    *(uint8_t*)0x7fff001fef3d = t194;
    *(uint8_t*)0x7fff001fef3c = t195;
    *(uint8_t*)0x7fff001fef3b = t196;
    *(uint8_t*)0x7fff001fef3a = t197;
    *(uint8_t*)0x7fff001fef39 = t198;
    *(uint64_t*)0x7fff001fef38 = v7038;

    // 0x142abd80d: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t199;
    *(uint8_t*)0x7fff001fefb6 = t200;
    *(uint8_t*)0x7fff001fefb5 = t201;
    *(uint8_t*)0x7fff001fefb4 = t202;
    *(uint8_t*)0x7fff001fefb3 = t203;
    *(uint8_t*)0x7fff001fefb2 = t204;
    *(uint8_t*)0x7fff001fefb1 = t205;
    *(uint64_t*)0x7fff001fefb0 = v6986;

    // 0x142abd897: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xe4;
    *(uint8_t*)0x7fff001fefde = 0x7d;
    *(uint8_t*)0x7fff001fefdd = 0xed;
    *(uint8_t*)0x7fff001fefdc = 0x91;
    *(uint8_t*)0x7fff001fefdb = 0x1b;
    *(uint8_t*)0x7fff001fefda = 0x92;
    *(uint8_t*)0x7fff001fefd9 = 0xdd;
    *(uint64_t*)0x7fff001fefd8 = v7206;

    // 0x14041dec3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xde;
    *(uint64_t*)0x7fff001fee38 = 0x14041dec8;

    // 0x14041ded0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xde;
    *(uint64_t*)0x7fff001feff8 = 0x14041ded4;

    // 0xe5ed4c0f95735844: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = 0xa8;
```
