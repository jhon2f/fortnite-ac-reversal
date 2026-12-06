# Devirtualized pseudocode — chain driver_14041879f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041879f` |
| seed | `0xd19f78b383fb3c32` |
| insns_emulated | `4000` |
| expected_insns | `904` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d247` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 853 |
| raw mem_writes | 7196 |
| stmts after lifting | 8049 |
| constant-only writes before fold | 7455 |
| constant-only writes after fold  | 7455 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 6778 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d249
```

## CSE common sub-expressions

```
    t1 = (v6061 - v6063)
    t2 = (v6093 + v6063)
    t3 = -(v6097)
    t4 = (v6139 - v6097)
    t5 = (v6097 + v6133)
    t6 = (v6141 - v6133)
    t7 = (v6172 + v6149)
    t8 = concat(extract<63:8>(v6133), 0x0)
    t9 = (v6622 - v6614)
   t10 = (v6632 + v6614)
   t11 = (v6679 - v6672)
   t12 = (v6689 + v6681)
   t13 = (v6705 + v6699)
   t14 = (v6732 * v6734)
   t15 = -(v6764)
   t16 = (v6780 - v6776)
   t17 = (v6798 + v6776)
   t18 = (v6764 + v6802)
   t19 = -(v6802)
   t20 = (v6826 + v6810)
   t21 = (v6865 - v6859)
   t22 = (v6885 + v6881)
   t23 = -(v6881)
   t24 = (v6919 + v6901)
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
  t109 = extract<63:56>(v4686)
  t110 = extract<55:48>(v4686)
  t111 = extract<47:40>(v4686)
  t112 = extract<39:32>(v4686)
  t113 = extract<31:24>(v4686)
  t114 = extract<23:16>(v4686)
  t115 = extract<15:8>(v4686)
  t116 = extract<63:56>(v5437)
  t117 = extract<55:48>(v5437)
  t118 = extract<47:40>(v5437)
  t119 = extract<39:32>(v5437)
  t120 = extract<31:24>(v5437)
  t121 = extract<23:16>(v5437)
  t122 = extract<15:8>(v5437)
  t123 = extract<63:56>(v5450)
  t124 = extract<55:48>(v5450)
  t125 = extract<47:40>(v5450)
  t126 = extract<39:32>(v5450)
  t127 = extract<31:24>(v5450)
  t128 = extract<23:16>(v5450)
  t129 = extract<15:8>(v5450)
  t130 = extract<63:56>(v5463)
  t131 = extract<55:48>(v5463)
  t132 = extract<47:40>(v5463)
  t133 = extract<39:32>(v5463)
  t134 = extract<31:24>(v5463)
  t135 = extract<23:16>(v5463)
  t136 = extract<15:8>(v5463)
  t137 = extract<63:56>(v5476)
  t138 = extract<55:48>(v5476)
  t139 = extract<47:40>(v5476)
  t140 = extract<39:32>(v5476)
  t141 = extract<31:24>(v5476)
  t142 = extract<23:16>(v5476)
  t143 = extract<15:8>(v5476)
  t144 = extract<63:56>(v5489)
  t145 = extract<55:48>(v5489)
  t146 = extract<47:40>(v5489)
  t147 = extract<39:32>(v5489)
  t148 = extract<31:24>(v5489)
  t149 = extract<23:16>(v5489)
  t150 = extract<15:8>(v5489)
  t151 = extract<63:56>(v5502)
  t152 = extract<55:48>(v5502)
  t153 = extract<47:40>(v5502)
  t154 = extract<39:32>(v5502)
  t155 = extract<31:24>(v5502)
  t156 = extract<23:16>(v5502)
  t157 = extract<15:8>(v5502)
  t158 = extract<63:56>(v5515)
  t159 = extract<55:48>(v5515)
  t160 = extract<47:40>(v5515)
  t161 = extract<39:32>(v5515)
  t162 = extract<31:24>(v5515)
  t163 = extract<23:16>(v5515)
  t164 = extract<15:8>(v5515)
  t165 = extract<63:56>(v6176)
  t166 = extract<55:48>(v6176)
  t167 = extract<47:40>(v6176)
  t168 = extract<39:32>(v6176)
  t169 = extract<31:24>(v6176)
  t170 = extract<23:16>(v6176)
  t171 = extract<15:8>(v6176)
  t172 = extract<63:56>(v6376)
  t173 = extract<55:48>(v6376)
  t174 = extract<47:40>(v6376)
  t175 = extract<39:32>(v6376)
  t176 = extract<31:24>(v6376)
  t177 = extract<23:16>(v6376)
  t178 = extract<15:8>(v6376)
  t179 = extract<63:56>(v6636)
  t180 = extract<55:48>(v6636)
  t181 = extract<47:40>(v6636)
  t182 = extract<39:32>(v6636)
  t183 = extract<31:24>(v6636)
  t184 = extract<23:16>(v6636)
  t185 = extract<15:8>(v6636)
  t186 = extract<63:56>(v6655)
  t187 = extract<55:48>(v6655)
  t188 = extract<47:40>(v6655)
  t189 = extract<39:32>(v6655)
  t190 = extract<31:24>(v6655)
  t191 = extract<23:16>(v6655)
  t192 = extract<15:8>(v6655)
  t193 = extract<63:56>(v6713)
  t194 = extract<55:48>(v6713)
  t195 = extract<47:40>(v6713)
  t196 = extract<39:32>(v6713)
  t197 = extract<31:24>(v6713)
  t198 = extract<23:16>(v6713)
  t199 = extract<15:8>(v6713)
  t200 = extract<63:56>(v6830)
  t201 = extract<55:48>(v6830)
  t202 = extract<47:40>(v6830)
  t203 = extract<39:32>(v6830)
  t204 = extract<31:24>(v6830)
  t205 = extract<23:16>(v6830)
  t206 = extract<15:8>(v6830)
  t207 = extract<63:56>(v6923)
  t208 = extract<55:48>(v6923)
  t209 = extract<47:40>(v6923)
  t210 = extract<39:32>(v6923)
  t211 = extract<31:24>(v6923)
  t212 = extract<23:16>(v6923)
  t213 = extract<15:8>(v6923)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141fa3bf7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d3cbb8: mov rbp, rsp
    rbp = v2770;

    // 0x140d3cbc6: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140d3cbce: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140d3cbd6: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140d3cbf9: mov rax, r15
    rax = v2820;

    // 0x140d3cc45: mov r10, r8
    r10 = v2909;

    // 0x140d3cc61: imul rax, rcx
    rax = v2851;

    // 0x140d3cc9d: mov rdx, rcx
    rdx = v3001;

    // 0x140d3cca0: mov r9, rcx
    r9 = v3001;

    // 0x140d3cca3: xor rdx, rax
    rdx = v3005;

    // 0x140d3ccaa: mov rcx, rdx
    rcx = v3018;

    // 0x140d3ccb1: mov rbx, rdx
    rbx = v3018;

    // 0x140d3ccc5: mov r8, r9
    r8 = v3009;

    // 0x140d3ccc8: mov r14, r9
    r14 = v3009;

    // 0x140d3cccb: xor r8, rdi
    r8 = v3047;

    // 0x140d3ccd2: mov rcx, r8
    rcx = v3060;

    // 0x140d3ccd9: mov r9, r8
    r9 = v3060;

    // 0x140d3cd0f: mov rdi, r14
    rdi = v3051;

    // 0x140d3cd12: xor rdi, rdx
    rdi = v3127;

    // 0x140d3cd19: mov rcx, rdi
    rcx = v3149;

    // 0x140d3cd20: mov r8, rdi
    r8 = v3149;

    // 0x140d3cd6a: mov rdi, r14
    rdi = v3051;

    // 0x140d3cd6d: xor rdi, rdx
    rdi = v3267;

    // 0x140d3cd74: mov rcx, rdi
    rcx = v3278;

    // 0x140d3cd7b: mov r8, rdi
    r8 = v3278;

    // 0x140d3cd82: shr r8, cl
    r8 = v3293;

    // 0x140d3cdb5: mov r14, rdx
    r14 = v3360;

    // 0x140d3cdc9: mov rdx, rsi
    rdx = v2805;

    // 0x140d3cdcc: xor rdx, rax
    rdx = v3380;

    // 0x140d3cdd3: mov rcx, rdx
    rcx = v3391;

    // 0x140d3cdda: mov rdi, rdx
    rdi = v3391;

    // 0x140d3cde7: mov r9, rdi
    r9 = v3420;

    // 0x140d3cdf4: mov r8, rsi
    r8 = v2805;

    // 0x140d3cdf7: xor r8, rdi
    r8 = v3429;

    // 0x140d3cdfe: mov rcx, r8
    rcx = v3440;

    // 0x140d3ce05: mov rdx, r8
    rdx = v3440;

    // 0x140d3ce27: mov rdi, rsi
    rdi = v2805;

    // 0x140d3ce2a: mov r10, rsi
    r10 = v2805;

    // 0x140d3ce31: xor rdi, rax
    rdi = v3491;

    // 0x140d3ce38: mov rcx, rdi
    rcx = v3515;

    // 0x140d3ce3f: mov r8, rdi
    r8 = v3515;

    // 0x140d3ce46: shr r8, cl
    r8 = v3530;

    // 0x140d3ce67: mov rsi, r9
    rsi = v3469;

    // 0x140d3ce9f: mov r8, r10
    r8 = v3495;

    // 0x140d3cea2: xor r8, rdi
    r8 = v3644;

    // 0x140d3cea9: mov rcx, r8
    rcx = v3655;

    // 0x140d3ceb0: mov r9, r8
    r9 = v3655;

    // 0x140d3cee2: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x140d3cef5: mov r8, rax
    r8 = v3740;

    // 0x140d3ceff: mov rcx, r8
    rcx = v3753;

    // 0x140d3cf06: mov rsi, r8
    rsi = v3753;

    // 0x140d3cf2b: mov rdi, rax
    rdi = v3740;

    // 0x140d3cf35: mov rcx, rdi
    rcx = v3824;

    // 0x140d3cf3c: mov r8, rdi
    r8 = v3824;

    // 0x140d3cf67: mov r9, rax
    r9 = v3740;

    // 0x140d3cf75: mov rcx, r9
    rcx = v3902;

    // 0x140d3cf7c: mov rdi, r9
    rdi = v3902;

    // 0x140d3cfa8: mov rcx, rax
    rcx = v3969;

    // 0x140d3cfaf: mov rbx, rax
    rbx = v3969;

    // 0x140d3cfe0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2986;

    // 0x140d3cff6: mov rsi, rdi
    rsi = v4041;

    // 0x140d3d000: or r14, qword ptr [rbp - 0x78]
    r14 = v3229;

    // 0x140d3d01a: mov rdi, rdx
    rdi = v4101;

    // 0x140d3d020: or rdi, rcx
    rdi = v4129;

    // 0x140d3d023: or rdi, r10
    rdi = v4136;

    // 0x140d3d02d: mov rax, r14
    rax = v4083;

    // 0x140d3d030: or rax, rdi
    rax = v4161;

    // 0x140d3d03d: imul rcx, rax
    rcx = v4170;

    // 0x140d3d04e: mov r8, rax
    r8 = v4178;

    // 0x140d3d05e: mov rax, r15
    rax = v2820;

    // 0x140d3d074: mov r10, rsi
    r10 = v4070;

    // 0x140d3d07d: imul rcx, rax
    rcx = v4209;

    // 0x140d3d081: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2803;

    // 0x140d3d0b9: mov r9, qword ptr [rbp - 0x38]
    r9 = v2911;

    // 0x140d3d0bd: imul rdi, r9
    rdi = v4291;

    // 0x140d3d0e1: mov r11, qword ptr [rbp - 0x30]
    r11 = v2890;

    // 0x140d3d0e5: imul rcx, r11
    rcx = v4332;

    // 0x140d3d0e9: mov rax, r15
    rax = v2820;

    // 0x140d3d105: imul rdx, r10
    rdx = v4366;

    // 0x140d3d109: mov rbx, r10
    rbx = v4219;

    // 0x140d3d126: mov r10, r12
    r10 = v3738;

    // 0x140d3d136: imul r12, r9
    r12 = v4436;

    // 0x140d3d15a: imul rcx, r11
    rcx = v4475;

    // 0x140d3d184: imul rdx, rbx
    rdx = v4514;

    // 0x140d3d1a5: mov rcx, r13
    rcx = v2807;

    // 0x140d3d1bf: imul r13, r11
    r13 = v4591;

    // 0x140d3d1c9: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2805;

    // 0x140d3d1d6: mov rdi, rdx
    rdi = v4620;

    // 0x140d3d1e0: mov rdx, rsi
    rdx = v4618;

    // 0x140d3d1ed: add rax, rsi
    rax = v4655;

    // 0x140d3d1fa: add rdi, rax
    rdi = v4659;

    // 0x140d3d1fd: imul r8, qword ptr [r10 + 0x100]
    r8 = v2055;

    // 0x140d3d22e: mov rsi, rdi
    rsi = v4678;

    // 0x140d3d235: mov r8, rdi
    r8 = v4678;

    // 0x140d3d277: mov r9, rdi
    r9 = v4678;

    // 0x140d3d2e4: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2673;

    // 0x140d3d2e8: mov rax, qword ptr [rbx + 0xc0]
    rax = v2390;

    // 0x140d3d2f9: mov rax, rcx
    rax = v5053;

    // 0x140d3d30c: imul rdx, qword ptr [rbp - 0x10]
    rdx = v5114;

    // 0x140d3d328: mov r8, qword ptr [rbp - 0x20]
    r8 = v3740;

    // 0x140d3d32c: mov rsi, r8
    rsi = v5138;

    // 0x140d3d336: mov rcx, rsi
    rcx = v5149;

    // 0x140d3d33d: mov r9, rsi
    r9 = v5149;

    // 0x140d3d35b: mov rdx, r8
    rdx = v5138;

    // 0x140d3d35e: mov r10, r8
    r10 = v5138;

    // 0x140d3d368: mov rcx, rdx
    rcx = v5210;

    // 0x140d3d36f: mov r13, rdx
    r13 = v5210;

    // 0x140d3d38d: mov rcx, r8
    rcx = v5255;

    // 0x140d3d394: mov rdx, r8
    rdx = v5255;

    // 0x140d3d3b6: mov rsi, r10
    rsi = v5201;

    // 0x140d3d3c0: mov rcx, rsi
    rcx = v5317;

    // 0x140d3d3c7: mov r8, rsi
    r8 = v5317;

    // 0x140d3d411: mov rdx, qword ptr [rbx]
    rdx = v2710;

    // 0x140d3d418: mov rdx, qword ptr [rbx + 8]
    rdx = v2048;

    // 0x140d3d423: mov rdx, qword ptr [rbx + 0x88]
    rdx = v2058;

    // 0x140d3d431: mov rdx, qword ptr [rbx + 0xf8]
    rdx = v2053;

    // 0x140d3d43f: mov rdx, qword ptr [rbx + 0x120]
    rdx = v2057;

    // 0x140d3d44d: mov rdx, qword ptr [rbx + 0x150]
    rdx = v2403;

    // 0x140d3d45b: mov rdx, qword ptr [rbx + 0x158]
    rdx = v2059;

    // 0x140d3d469: mov rdx, qword ptr [rbx + 0x170]
    rdx = v2049;

    // 0x140d3d481: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2950;

    // 0x140d3d49a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4244;

    // 0x140d3d4ad: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4396;

    // 0x140d3d4ca: mov r14, r10
    r14 = v5201;

    // 0x140d3d4d4: mov rcx, r10
    rcx = v5581;

    // 0x140d3d4db: mov rbx, r10
    rbx = v5581;

    // 0x140d3d521: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3051;

    // 0x140d3d525: xor rdi, rsi
    rdi = v5662;

    // 0x140d3d52c: mov rcx, rdi
    rcx = v5673;

    // 0x140d3d533: mov r9, rdi
    r9 = v5673;

    // 0x140d3d556: sub rdi, rax
    rdi = v5724;

    // 0x140d3d559: imul rdi, qword ptr [rbp - 0x78]
    rdi = v5726;

    // 0x140d3d55e: add rdi, rax
    rdi = v5734;

    // 0x140d3d583: mov r9, qword ptr [rbp - 0x60]
    r9 = v2805;

    // 0x140d3d587: xor r9, rax
    r9 = v5768;

    // 0x140d3d58e: mov rcx, r9
    rcx = v5779;

    // 0x140d3d595: mov r10, r9
    r10 = v5779;

    // 0x140d3d59f: add rsi, rdi
    rsi = v5738;

    // 0x140d3d5bd: mov r12, qword ptr [rbp - 0x68]
    r12 = v4101;

    // 0x140d3d5c1: imul rdi, r12
    rdi = v5836;

    // 0x140d3d5c5: mov rax, r10
    rax = v5827;

    // 0x140d3d5ec: mov rcx, r14
    rcx = v5887;

    // 0x140d3d5f3: mov r9, r14
    r9 = v5887;

    // 0x140d3d60b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3784;

    // 0x140d3d613: lea rax, [rdi + rbx]
    rax = v5846;

    // 0x140d3d61a: mov rcx, r9
    rcx = v5927;

    // 0x140d3d623: sub rcx, rbx
    rcx = v5960;

    // 0x140d3d633: mov r14, qword ptr [rbp - 0x88]
    r14 = v4114;

    // 0x140d3d63a: imul rsi, r14
    rsi = v5978;

    // 0x140d3d662: mov r11, qword ptr [rbp - 0x90]
    r11 = v4063;

    // 0x140d3d66d: add r8, rdi
    r8 = v6028;

    // 0x140d3d674: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5437;

    // 0x140d3d67b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5502;

    // 0x140d3d682: sub rcx, rsi
    rcx = t1;

    // 0x140d3d685: mov rax, qword ptr [rbp - 0x70]
    rax = v4083;

    // 0x140d3d689: or rax, r13
    rax = v6073;

    // 0x140d3d690: imul rax, rcx
    rax = v6065;

    // 0x140d3d694: add rax, rsi
    rax = t2;

    // 0x140d3d697: or rdx, r12
    rdx = v5844;

    // 0x140d3d69e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5555;

    // 0x140d3d6a2: sub rcx, rax
    rcx = t3;

    // 0x140d3d6a5: imul rcx, rdx
    rcx = v6125;

    // 0x140d3d6a9: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5450;

    // 0x140d3d6b0: mov rsi, r12
    rsi = v6137;

    // 0x140d3d6b3: sub rsi, rax
    rsi = t4;

    // 0x140d3d6b6: add rax, rcx
    rax = t5;

    // 0x140d3d6b9: sub rsi, rcx
    rsi = t6;

    // 0x140d3d6bc: or r11, r14
    r11 = v5986;

    // 0x140d3d6bf: imul rsi, r11
    rsi = v6157;

    // 0x140d3d6c3: add rsi, rax
    rsi = t7;

    // 0x140d3d6c6: mov rax, qword ptr [rbp - 0x98]
    rax = v2807;

    // 0x140d3d6d4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3740;

    // 0x140d3d6d8: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5532;

    // 0x140d3d6df: sub rdx, rbx
    rdx = v6195;

    // 0x140d3d6e5: mov cl, byte ptr [rbp - 2]
    rcx = t8;

    // 0x140d3d6ea: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3336;

    // 0x140d3d706: or rcx, qword ptr [rbp - 0x108]
    rcx = v4143;

    // 0x140d3d711: mov rax, rdx
    rax = v6199;

    // 0x140d3d714: imul rax, rcx
    rax = v6263;

    // 0x140d3d718: add rax, rbx
    rax = v6265;

    // 0x140d3d71b: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3718;

    // 0x140d3d729: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4620;

    // 0x140d3d72d: sub r12, rdx
    r12 = v6137;

    // 0x140d3d73d: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2673;

    // 0x140d3d757: or rdi, r11
    rdi = v6165;

    // 0x140d3d75a: imul r12, rdi
    r12 = v6288;

    // 0x140d3d75e: add r12, rdx
    r12 = v6372;

    // 0x140d3d772: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2805;

    // 0x140d3d77a: mov r8, r13
    r8 = v5655;

    // 0x140d3d78f: add rsi, rax
    rsi = v6399;

    // 0x140d3d7d2: add r8, r13
    r8 = v6425;

    // 0x140d3d7da: sub r13, r8
    r13 = v6425;

    // 0x140d3d7dd: add r14, r13
    r14 = v6465;

    // 0x140d3d7e0: add rax, r13
    rax = v6465;

    // 0x140d3d7e3: add rcx, r13
    rcx = v6465;

    // 0x140d3d7eb: sub rax, r14
    rax = v6481;

    // 0x140d3d7ee: mov r13, qword ptr [rbp - 0x80]
    r13 = v3784;

    // 0x140d3d7f6: sub rcx, r14
    rcx = v6489;

    // 0x140d3d7f9: sub rcx, rax
    rcx = v6515;

    // 0x140d3d7fc: add rcx, qword ptr [rbp - 0xf0]
    rcx = v5053;

    // 0x140d3d803: add r8, rsi
    r8 = v6415;

    // 0x140d3d806: add r8, r14
    r8 = v6497;

    // 0x140d3d809: add r8, rax
    r8 = v6511;

    // 0x140d3d80c: imul rcx, r11
    rcx = v6531;

    // 0x140d3d810: add r8, rcx
    r8 = v6563;

    // 0x140d3d833: mov rax, qword ptr [rbp - 0xd0]
    rax = v5463;

    // 0x140d3d83a: sub rax, rsi
    rax = t9;

    // 0x140d3d83d: imul rax, rdi
    rax = v6624;

    // 0x140d3d841: add rax, rsi
    rax = t10;

    // 0x140d3d84b: mov rax, qword ptr [rbp - 0x38]
    rax = v4686;

    // 0x140d3d856: mov r12, rbx
    r12 = v6312;

    // 0x140d3d86a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5476;

    // 0x140d3d871: sub rdx, rax
    rdx = t11;

    // 0x140d3d87e: add rcx, rdx
    rcx = t12;

    // 0x140d3d881: imul rcx, qword ptr [rbp - 0x20]
    rcx = v6691;

    // 0x140d3d893: add rdi, rcx
    rdi = t13;

    // 0x140d3d8a7: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5515;

    // 0x140d3d8ae: imul rdi, rdx
    rdi = t14;

    // 0x140d3d8b2: mov rax, qword ptr [rbp - 0x18]
    rax = v5555;

    // 0x140d3d8b6: sub rdi, rax
    rdi = v6736;

    // 0x140d3d8b9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5655;

    // 0x140d3d8c1: add rdi, rax
    rdi = v6740;

    // 0x140d3d8c4: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5489;

    // 0x140d3d8cb: sub rax, r8
    rax = t15;

    // 0x140d3d8ce: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4083;

    // 0x140d3d8d2: imul rax, rcx
    rax = v6766;

    // 0x140d3d8d6: sub r15, r8
    r15 = t15;

    // 0x140d3d8d9: sub r15, rax
    r15 = t16;

    // 0x140d3d8dc: mov r14, qword ptr [rbp - 0x48]
    r14 = v6105;

    // 0x140d3d8e0: imul r15, r14
    r15 = v6788;

    // 0x140d3d8e4: add r15, rax
    r15 = t17;

    // 0x140d3d8e7: add r8, r15
    r8 = t18;

    // 0x140d3d8ea: neg r15
    r15 = t19;

    // 0x140d3d8ed: imul r15, r11
    r15 = v6818;

    // 0x140d3d8f1: add r15, r8
    r15 = t20;

    // 0x140d3d8fc: sub rdx, rdi
    rdx = v6734;

    // 0x140d3d8ff: mov rax, rcx
    rax = v6774;

    // 0x140d3d902: imul rax, rdx
    rax = v6849;

    // 0x140d3d906: mov rcx, rdx
    rcx = v6849;

    // 0x140d3d909: sub rsi, rdi
    rsi = v6614;

    // 0x140d3d90c: sub rsi, rax
    rsi = t21;

    // 0x140d3d90f: imul rsi, r14
    rsi = v6873;

    // 0x140d3d913: add rdi, rax
    rdi = v6859;

    // 0x140d3d919: add rdi, rsi
    rdi = t22;

    // 0x140d3d91c: mov rax, rcx
    rax = v6893;

    // 0x140d3d91f: sub rax, rsi
    rax = t23;

    // 0x140d3d922: imul rax, r11
    rax = v6911;

    // 0x140d3d926: add rax, rdi
    rax = t24;

    // 0x140d3d93e: mov r10, qword ptr [rbp - 0x10]
    r10 = v5424;

    // 0x140d3d942: mov r11, qword ptr [rbp - 0xf8]
    r11 = v5382;

    // 0x140d3d95a: mov r8, qword ptr [rbp - 0x78]
    r8 = v3229;

    // 0x140d3d95e: imul rdx, r8
    rdx = v6960;

    // 0x140d3d973: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5073;

    // 0x140d3d977: add rax, rdi
    rax = v6988;

    // 0x140d3d987: sub r9, rcx
    r9 = v7014;

    // 0x140d3d99a: add rdx, rcx
    rdx = v7044;

    // 0x140d3d9aa: mov r14, qword ptr [rbp - 0x90]
    r14 = v4063;

    // 0x140d3d9b5: add rcx, rdi
    rcx = v7062;

    // 0x140d3da11: add rdx, rcx
    rdx = v7148;

    // 0x140d3da14: imul rdx, r8
    rdx = v7150;

    // 0x140d3da30: sub rcx, rsi
    rcx = v7162;

    // 0x140d3da40: imul rdi, qword ptr [rbp - 0x68]
    rdi = v7194;

    // 0x140d3da59: sub rcx, r8
    rcx = v7206;

    // 0x140d3da69: imul r9, qword ptr [rbp - 0x88]
    r9 = v7238;

    // 0x140d3da88: add rax, rsi
    rax = v7272;

    // 0x140d3da8e: add rax, r8
    rax = v7288;

    // 0x140d3da94: add rax, r10
    rax = v7304;

    // 0x140d3daaf: pop rbp
    rbp = v2057;

    // 0x14044fdbb: mov rsp, r12
    rsp = v6668;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6176;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6269;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6376;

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
    rax = v6567;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6636;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6655;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6713;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6830;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6923;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044fdcb: call qword ptr [rsp + 8]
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

    // 0x1404187b6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141fa3c08: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141fa3c19: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d3cbb7: push rbp
    *(uint8_t*)0x7fff001fee37 = t81;
    *(uint8_t*)0x7fff001fee36 = t82;
    *(uint8_t*)0x7fff001fee35 = t83;
    *(uint8_t*)0x7fff001fee34 = t84;
    *(uint8_t*)0x7fff001fee33 = t85;
    *(uint8_t*)0x7fff001fee32 = t86;
    *(uint8_t*)0x7fff001fee31 = t87;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d3cbc2: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x140d3cbf5: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2803;

    // 0x140d3cc16: cmp r13, rax
    *(bytes<0>*)<sym> = 0x82e96c0d78eaf581;

    // 0x140d3cc19: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140d3cc2a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x82e96c0d78eaf582;

    // 0x140d3cc3e: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcad6f40668b1d858;

    // 0x140d3cc52: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcad6f40668b1d857;

    // 0x140d3cc58: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140d3cc6b: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2950;

    // 0x140d3cc7b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x906a9ca0994d0a0;

    // 0x140d3cc81: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2986;

    // 0x140d3cd0b: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3051;

    // 0x140d3cd34: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3096;

    // 0x140d3cd48: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2911;

    // 0x140d3cd4f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3229;

    // 0x140d3cd56: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xb8;
    *(uint8_t*)0x7fff001fecfe = 0xed;
    *(uint8_t*)0x7fff001fecfd = 0xfb;
    *(uint8_t*)0x7fff001fecfc = 0xf1;
    *(uint8_t*)0x7fff001fecfb = 0xfe;
    *(uint8_t*)0x7fff001fecfa = 0x1b;
    *(uint8_t*)0x7fff001fecf9 = 0xfc;
    *(uint64_t*)0x7fff001fecf8 = v3247;

    // 0x140d3cda1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xc3;
    *(uint8_t*)0x7fff001fed06 = 0x21;
    *(uint8_t*)0x7fff001fed05 = 0x87;
    *(uint8_t*)0x7fff001fed04 = 0x44;
    *(uint8_t*)0x7fff001fed03 = 0x23;
    *(uint8_t*)0x7fff001fed02 = 0x53;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3336;

    // 0x140d3cdb8: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3360;

    // 0x140d3ce2d: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x140d3ce56: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xfd;
    *(uint8_t*)0x7fff001fed16 = 0x3;
    *(uint8_t*)0x7fff001fed15 = 0xdc;
    *(uint8_t*)0x7fff001fed14 = 0x9c;
    *(uint8_t*)0x7fff001fed13 = 0xda;
    *(uint8_t*)0x7fff001fed12 = 0xae;
    *(uint8_t*)0x7fff001fed11 = 0x5c;
    *(uint64_t*)0x7fff001fed10 = v3546;

    // 0x140d3ce6a: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xbc;
    *(uint8_t*)0x7fff001fed26 = 0x73;
    *(uint8_t*)0x7fff001fed25 = 0x1d;
    *(uint8_t*)0x7fff001fed24 = 0xeb;
    *(uint8_t*)0x7fff001fed23 = 0x68;
    *(uint8_t*)0x7fff001fed22 = 0xd7;
    *(uint8_t*)0x7fff001fed21 = 0xc3;
    *(uint64_t*)0x7fff001fed20 = v3469;

    // 0x140d3ce7e: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x9a;
    *(uint8_t*)0x7fff001fed0e = 0x1;
    *(uint8_t*)0x7fff001fed0d = 0xef;
    *(uint8_t*)0x7fff001fed0c = 0x84;
    *(uint8_t*)0x7fff001fed0b = 0x2a;
    *(uint8_t*)0x7fff001fed0a = 0xb7;
    *(uint8_t*)0x7fff001fed09 = 0x9d;
    *(uint64_t*)0x7fff001fed08 = v3597;

    // 0x140d3ce88: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v2890;

    // 0x140d3ced7: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x6b;
    *(uint8_t*)0x7fff001fed1e = 0xa9;
    *(uint8_t*)0x7fff001fed1d = 0xc1;
    *(uint8_t*)0x7fff001fed1c = 0x4;
    *(uint8_t*)0x7fff001fed1b = 0xe4;
    *(uint8_t*)0x7fff001fed1a = 0x5a;
    *(uint8_t*)0x7fff001fed19 = 0x8f;
    *(uint64_t*)0x7fff001fed18 = v3718;

    // 0x140d3cf16: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3784;

    // 0x140d3cf6a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3740;

    // 0x140d3cf90: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xf2;
    *(uint8_t*)0x7fff001fed36 = 0xb9;
    *(uint8_t*)0x7fff001fed35 = 0xa7;
    *(uint8_t*)0x7fff001fed34 = 0x1e;
    *(uint8_t*)0x7fff001fed33 = 0x84;
    *(uint8_t*)0x7fff001fed32 = 0xb;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3809;

    // 0x140d3cff9: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4063;

    // 0x140d3d004: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4083;

    // 0x140d3d00c: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4101;

    // 0x140d3d013: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4114;

    // 0x140d3d026: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4143;

    // 0x140d3d08b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4244;

    // 0x140d3d10f: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x69;
    *(uint8_t*)0x7fff001fed6e = 0x12;
    *(uint8_t*)0x7fff001fed6d = 0x55;
    *(uint8_t*)0x7fff001fed6c = 0x8a;
    *(uint8_t*)0x7fff001fed6b = 0x3a;
    *(uint8_t*)0x7fff001fed6a = 0x50;
    *(uint8_t*)0x7fff001fed69 = 0x83;
    *(uint64_t*)0x7fff001fed68 = v4396;

    // 0x140d3d1a8: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0xe8;
    *(uint8_t*)0x7fff001fed9e = 0x75;
    *(uint8_t*)0x7fff001fed9d = 0x56;
    *(uint8_t*)0x7fff001fed9c = 0x3d;
    *(uint8_t*)0x7fff001fed9b = 0xd9;
    *(uint8_t*)0x7fff001fed9a = 0x43;
    *(uint8_t*)0x7fff001fed99 = 0xf5;
    *(uint64_t*)0x7fff001fed98 = v2807;

    // 0x140d3d1d9: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4620;

    // 0x140d3d205: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t109;
    *(uint8_t*)0x7fff001fedfe = t110;
    *(uint8_t*)0x7fff001fedfd = t111;
    *(uint8_t*)0x7fff001fedfc = t112;
    *(uint8_t*)0x7fff001fedfb = t113;
    *(uint8_t*)0x7fff001fedfa = t114;
    *(uint8_t*)0x7fff001fedf9 = t115;
    *(uint64_t*)0x7fff001fedf8 = v4686;

    // 0x140d3d246: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d3d24f: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d3d28a: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d3d291: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d3d2a1: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d3d2ae: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d3d2dd: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xb4;
    *(uint8_t*)0x7fff001fed46 = 0x73;
    *(uint8_t*)0x7fff001fed45 = 0xee;
    *(uint8_t*)0x7fff001fed44 = 0x7a;
    *(uint8_t*)0x7fff001fed43 = 0xc7;
    *(uint8_t*)0x7fff001fed42 = 0xc8;
    *(uint8_t*)0x7fff001fed41 = 0xba;
    *(uint64_t*)0x7fff001fed40 = v5053;

    // 0x140d3d2ef: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v5073;

    // 0x140d3d3f8: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0xa2;
    *(uint8_t*)0x7fff001fed3e = 0xdf;
    *(uint8_t*)0x7fff001fed3d = 0x3;
    *(uint8_t*)0x7fff001fed3c = 0x97;
    *(uint8_t*)0x7fff001fed3b = 0x6c;
    *(uint8_t*)0x7fff001fed3a = 0xad;
    *(uint8_t*)0x7fff001fed39 = 0x8;
    *(uint64_t*)0x7fff001fed38 = v5382;

    // 0x140d3d414: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x6;
    *(uint8_t*)0x7fff001fee26 = 0x1c;
    *(uint8_t*)0x7fff001fee25 = 0x4b;
    *(uint8_t*)0x7fff001fee24 = 0x82;
    *(uint8_t*)0x7fff001fee23 = 0x58;
    *(uint8_t*)0x7fff001fee22 = 0x65;
    *(uint8_t*)0x7fff001fee21 = 0x9e;
    *(uint64_t*)0x7fff001fee20 = v5424;

    // 0x140d3d41c: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t116;
    *(uint8_t*)0x7fff001fed86 = t117;
    *(uint8_t*)0x7fff001fed85 = t118;
    *(uint8_t*)0x7fff001fed84 = t119;
    *(uint8_t*)0x7fff001fed83 = t120;
    *(uint8_t*)0x7fff001fed82 = t121;
    *(uint8_t*)0x7fff001fed81 = t122;
    *(uint64_t*)0x7fff001fed80 = v5437;

    // 0x140d3d42a: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t123;
    *(uint8_t*)0x7fff001fed7e = t124;
    *(uint8_t*)0x7fff001fed7d = t125;
    *(uint8_t*)0x7fff001fed7c = t126;
    *(uint8_t*)0x7fff001fed7b = t127;
    *(uint8_t*)0x7fff001fed7a = t128;
    *(uint8_t*)0x7fff001fed79 = t129;
    *(uint64_t*)0x7fff001fed78 = v5450;

    // 0x140d3d438: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t130;
    *(uint8_t*)0x7fff001fed66 = t131;
    *(uint8_t*)0x7fff001fed65 = t132;
    *(uint8_t*)0x7fff001fed64 = t133;
    *(uint8_t*)0x7fff001fed63 = t134;
    *(uint8_t*)0x7fff001fed62 = t135;
    *(uint8_t*)0x7fff001fed61 = t136;
    *(uint64_t*)0x7fff001fed60 = v5463;

    // 0x140d3d446: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t137;
    *(uint8_t*)0x7fff001fed5e = t138;
    *(uint8_t*)0x7fff001fed5d = t139;
    *(uint8_t*)0x7fff001fed5c = t140;
    *(uint8_t*)0x7fff001fed5b = t141;
    *(uint8_t*)0x7fff001fed5a = t142;
    *(uint8_t*)0x7fff001fed59 = t143;
    *(uint64_t*)0x7fff001fed58 = v5476;

    // 0x140d3d454: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t144;
    *(uint8_t*)0x7fff001fed4e = t145;
    *(uint8_t*)0x7fff001fed4d = t146;
    *(uint8_t*)0x7fff001fed4c = t147;
    *(uint8_t*)0x7fff001fed4b = t148;
    *(uint8_t*)0x7fff001fed4a = t149;
    *(uint8_t*)0x7fff001fed49 = t150;
    *(uint64_t*)0x7fff001fed48 = v5489;

    // 0x140d3d462: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t151;
    *(uint8_t*)0x7fff001fed8e = t152;
    *(uint8_t*)0x7fff001fed8d = t153;
    *(uint8_t*)0x7fff001fed8c = t154;
    *(uint8_t*)0x7fff001fed8b = t155;
    *(uint8_t*)0x7fff001fed8a = t156;
    *(uint8_t*)0x7fff001fed89 = t157;
    *(uint64_t*)0x7fff001fed88 = v5502;

    // 0x140d3d470: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t158;
    *(uint8_t*)0x7fff001fed56 = t159;
    *(uint8_t*)0x7fff001fed55 = t160;
    *(uint8_t*)0x7fff001fed54 = t161;
    *(uint8_t*)0x7fff001fed53 = t162;
    *(uint8_t*)0x7fff001fed52 = t163;
    *(uint8_t*)0x7fff001fed51 = t164;
    *(uint64_t*)0x7fff001fed50 = v5515;

    // 0x140d3d489: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5532;

    // 0x140d3d4b8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5555;

    // 0x140d3d4ef: mov qword ptr [rcx + r12], rdi
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5178;

    // 0x140d3d507: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6493d436b634ee2a;

    // 0x140d3d670: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0xf5;
    *(uint8_t*)0x7fff001fede6 = 0xa6;
    *(uint8_t*)0x7fff001fede5 = 0x13;
    *(uint8_t*)0x7fff001fede4 = 0xe9;
    *(uint8_t*)0x7fff001fede3 = 0x24;
    *(uint8_t*)0x7fff001fede2 = 0xec;
    *(uint8_t*)0x7fff001fede1 = 0x96;
    *(uint64_t*)0x7fff001fede0 = v6042;

    // 0x140d3d68c: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5655;

    // 0x140d3d69a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6105;

    // 0x140d3d70d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6245;

    // 0x140d3d741: mov qword ptr [rbx], r8
    *(uint8_t*)0x7fff001fee47 = 0xf5;
    *(uint8_t*)0x7fff001fee46 = 0xa6;
    *(uint8_t*)0x7fff001fee45 = 0x13;
    *(uint8_t*)0x7fff001fee44 = 0xe9;
    *(uint8_t*)0x7fff001fee43 = 0x24;
    *(uint8_t*)0x7fff001fee42 = 0xec;
    *(uint8_t*)0x7fff001fee41 = 0x96;
    *(uint64_t*)0x7fff001fee40 = v6042;

    // 0x140d3d744: mov qword ptr [rbx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t165;
    *(uint8_t*)0x7fff001fee4e = t166;
    *(uint8_t*)0x7fff001fee4d = t167;
    *(uint8_t*)0x7fff001fee4c = t168;
    *(uint8_t*)0x7fff001fee4b = t169;
    *(uint8_t*)0x7fff001fee4a = t170;
    *(uint8_t*)0x7fff001fee49 = t171;
    *(uint64_t*)0x7fff001fee48 = v6176;

    // 0x140d3d748: mov qword ptr [rbx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6269;

    // 0x140d3d761: mov qword ptr [rbx + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t172;
    *(uint8_t*)0x7fff001feece = t173;
    *(uint8_t*)0x7fff001feecd = t174;
    *(uint8_t*)0x7fff001feecc = t175;
    *(uint8_t*)0x7fff001feecb = t176;
    *(uint8_t*)0x7fff001feeca = t177;
    *(uint8_t*)0x7fff001feec9 = t178;
    *(uint64_t*)0x7fff001feec8 = v6376;

    // 0x140d3d813: mov qword ptr [rbx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v6567;

    // 0x140d3d820: cmp rax, 0xe
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d3d844: mov qword ptr [rbx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t179;
    *(uint8_t*)0x7fff001fef3e = t180;
    *(uint8_t*)0x7fff001fef3d = t181;
    *(uint8_t*)0x7fff001fef3c = t182;
    *(uint8_t*)0x7fff001fef3b = t183;
    *(uint8_t*)0x7fff001fef3a = t184;
    *(uint8_t*)0x7fff001fef39 = t185;
    *(uint64_t*)0x7fff001fef38 = v6636;

    // 0x140d3d84f: mov qword ptr [rbx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t186;
    *(uint8_t*)0x7fff001fef46 = t187;
    *(uint8_t*)0x7fff001fef45 = t188;
    *(uint8_t*)0x7fff001fef44 = t189;
    *(uint8_t*)0x7fff001fef43 = t190;
    *(uint8_t*)0x7fff001fef42 = t191;
    *(uint8_t*)0x7fff001fef41 = t192;
    *(uint64_t*)0x7fff001fef40 = v6655;

    // 0x140d3d896: mov qword ptr [rbx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t193;
    *(uint8_t*)0x7fff001fef66 = t194;
    *(uint8_t*)0x7fff001fef65 = t195;
    *(uint8_t*)0x7fff001fef64 = t196;
    *(uint8_t*)0x7fff001fef63 = t197;
    *(uint8_t*)0x7fff001fef62 = t198;
    *(uint8_t*)0x7fff001fef61 = t199;
    *(uint64_t*)0x7fff001fef60 = v6713;

    // 0x140d3d8f4: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t200;
    *(uint8_t*)0x7fff001fef96 = t201;
    *(uint8_t*)0x7fff001fef95 = t202;
    *(uint8_t*)0x7fff001fef94 = t203;
    *(uint8_t*)0x7fff001fef93 = t204;
    *(uint8_t*)0x7fff001fef92 = t205;
    *(uint8_t*)0x7fff001fef91 = t206;
    *(uint64_t*)0x7fff001fef90 = v6830;

    // 0x140d3d929: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t207;
    *(uint8_t*)0x7fff001fefb6 = t208;
    *(uint8_t*)0x7fff001fefb5 = t209;
    *(uint8_t*)0x7fff001fefb4 = t210;
    *(uint8_t*)0x7fff001fefb3 = t211;
    *(uint8_t*)0x7fff001fefb2 = t212;
    *(uint8_t*)0x7fff001fefb1 = t213;
    *(uint64_t*)0x7fff001fefb0 = v6923;

    // 0x140d3d9b8: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xf9;
    *(uint8_t*)0x7fff001fefde = 0x93;
    *(uint8_t*)0x7fff001fefdd = 0x9d;
    *(uint8_t*)0x7fff001fefdc = 0xec;
    *(uint8_t*)0x7fff001fefdb = 0x6f;
    *(uint8_t*)0x7fff001fefda = 0x74;
    *(uint8_t*)0x7fff001fefd9 = 0xc9;
    *(uint64_t*)0x7fff001fefd8 = v7076;

    // 0x140d3d9ca: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x1b;
    *(uint8_t*)0x7fff001fefe6 = 0x6b;
    *(uint8_t*)0x7fff001fefe5 = 0xdb;
    *(uint8_t*)0x7fff001fefe4 = 0x61;
    *(uint8_t*)0x7fff001fefe3 = 0x38;
    *(uint8_t*)0x7fff001fefe2 = 0x6c;
    *(uint8_t*)0x7fff001fefe1 = 0xbc;
    *(uint64_t*)0x7fff001fefe0 = v7095;

    // 0x140d3d9dc: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0xb5;
    *(uint8_t*)0x7fff001fefee = 0x8a;
    *(uint8_t*)0x7fff001fefed = 0x51;
    *(uint8_t*)0x7fff001fefec = 0x1f;
    *(uint8_t*)0x7fff001fefeb = 0x9f;
    *(uint8_t*)0x7fff001fefea = 0x9f;
    *(uint8_t*)0x7fff001fefe9 = 0x2b;
    *(uint64_t*)0x7fff001fefe8 = v7108;

    // 0x140d3d9f1: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0x94;
    *(uint8_t*)0x7fff001feff6 = 0xc8;
    *(uint8_t*)0x7fff001feff5 = 0x37;
    *(uint8_t*)0x7fff001feff4 = 0x54;
    *(uint8_t*)0x7fff001feff3 = 0xff;
    *(uint8_t*)0x7fff001feff2 = 0xa5;
    *(uint8_t*)0x7fff001feff1 = 0xb6;
    *(uint64_t*)0x7fff001feff0 = v7123;

    // 0x14044fdbe: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xfd;
    *(uint64_t*)0x7fff001fee38 = 0x14044fdc3;

    // 0x14044fdcb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xfd;
    *(uint64_t*)0x7fff001feff8 = 0x14044fdcf;

    // 0xb473ee7ac7c8d247: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0xc1;
```
