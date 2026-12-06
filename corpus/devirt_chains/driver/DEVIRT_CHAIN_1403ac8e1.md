# Devirtualized pseudocode — chain driver_1403ac8e1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ac8e1` |
| seed | `0x8ad2392a730343f2` |
| insns_emulated | `4000` |
| expected_insns | `888` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2425073c202139f7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 833 |
| raw mem_writes | 7304 |
| stmts after lifting | 8137 |
| constant-only writes before fold | 7507 |
| constant-only writes after fold  | 7507 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 6833 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x2425073c20212223
   rcx = 0x0
   rdx = 0x1402478dc
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2425073c202139f9
```

## CSE common sub-expressions

```
    t1 = (v5934 * v5936)
    t2 = (v5936 - v5942)
    t3 = (v5938 - v5942)
    t4 = (v5151 - v6059)
    t5 = (v6061 - v6052)
    t6 = (v6077 + v6069)
    t7 = -(v6159)
    t8 = -(v6183)
    t9 = (v6227 - v6225)
   t10 = (v6229 - v6218)
   t11 = (v6247 + v6245)
   t12 = (v6426 - v5270)
   t13 = (v6637 + v5270)
   t14 = -(v6660)
   t15 = -(v6695)
   t16 = -(v6732)
   t17 = (v6780 + v6788)
   t18 = (v6790 - v6769)
   t19 = (v6804 * v6788)
   t20 = (v6806 + v6780)
   t21 = (v6810 - v6769)
   t22 = extract<63:56>(v2048)
   t23 = extract<55:48>(v2048)
   t24 = extract<47:40>(v2048)
   t25 = extract<39:32>(v2048)
   t26 = extract<31:24>(v2048)
   t27 = extract<23:16>(v2048)
   t28 = extract<15:8>(v2048)
   t29 = extract<63:56>(v2050)
   t30 = extract<55:48>(v2050)
   t31 = extract<47:40>(v2050)
   t32 = extract<39:32>(v2050)
   t33 = extract<31:24>(v2050)
   t34 = extract<23:16>(v2050)
   t35 = extract<15:8>(v2050)
   t36 = extract<63:56>(v2054)
   t37 = extract<55:48>(v2054)
   t38 = extract<47:40>(v2054)
   t39 = extract<39:32>(v2054)
   t40 = extract<31:24>(v2054)
   t41 = extract<23:16>(v2054)
   t42 = extract<15:8>(v2054)
   t43 = extract<63:56>(v2058)
   t44 = extract<55:48>(v2058)
   t45 = extract<47:40>(v2058)
   t46 = extract<39:32>(v2058)
   t47 = extract<31:24>(v2058)
   t48 = extract<23:16>(v2058)
   t49 = extract<15:8>(v2058)
   t50 = extract<63:56>(v2056)
   t51 = extract<55:48>(v2056)
   t52 = extract<47:40>(v2056)
   t53 = extract<39:32>(v2056)
   t54 = extract<31:24>(v2056)
   t55 = extract<23:16>(v2056)
   t56 = extract<15:8>(v2056)
   t57 = extract<63:56>(v2051)
   t58 = extract<55:48>(v2051)
   t59 = extract<47:40>(v2051)
   t60 = extract<39:32>(v2051)
   t61 = extract<31:24>(v2051)
   t62 = extract<23:16>(v2051)
   t63 = extract<15:8>(v2051)
   t64 = extract<63:56>(v2053)
   t65 = extract<55:48>(v2053)
   t66 = extract<47:40>(v2053)
   t67 = extract<39:32>(v2053)
   t68 = extract<31:24>(v2053)
   t69 = extract<23:16>(v2053)
   t70 = extract<15:8>(v2053)
   t71 = extract<63:56>(v2055)
   t72 = extract<55:48>(v2055)
   t73 = extract<47:40>(v2055)
   t74 = extract<39:32>(v2055)
   t75 = extract<31:24>(v2055)
   t76 = extract<23:16>(v2055)
   t77 = extract<15:8>(v2055)
   t78 = extract<63:56>(v2057)
   t79 = extract<55:48>(v2057)
   t80 = extract<47:40>(v2057)
   t81 = extract<39:32>(v2057)
   t82 = extract<31:24>(v2057)
   t83 = extract<23:16>(v2057)
   t84 = extract<15:8>(v2057)
   t85 = extract<63:56>(v2403)
   t86 = extract<55:48>(v2403)
   t87 = extract<47:40>(v2403)
   t88 = extract<39:32>(v2403)
   t89 = extract<31:24>(v2403)
   t90 = extract<23:16>(v2403)
   t91 = extract<15:8>(v2403)
   t92 = extract<63:56>(v2059)
   t93 = extract<55:48>(v2059)
   t94 = extract<47:40>(v2059)
   t95 = extract<39:32>(v2059)
   t96 = extract<31:24>(v2059)
   t97 = extract<23:16>(v2059)
   t98 = extract<15:8>(v2059)
   t99 = extract<63:56>(v2049)
  t100 = extract<55:48>(v2049)
  t101 = extract<47:40>(v2049)
  t102 = extract<39:32>(v2049)
  t103 = extract<31:24>(v2049)
  t104 = extract<23:16>(v2049)
  t105 = extract<15:8>(v2049)
  t106 = extract<63:56>(v5138)
  t107 = extract<55:48>(v5138)
  t108 = extract<47:40>(v5138)
  t109 = extract<39:32>(v5138)
  t110 = extract<31:24>(v5138)
  t111 = extract<23:16>(v5138)
  t112 = extract<15:8>(v5138)
  t113 = extract<63:56>(v5153)
  t114 = extract<55:48>(v5153)
  t115 = extract<47:40>(v5153)
  t116 = extract<39:32>(v5153)
  t117 = extract<31:24>(v5153)
  t118 = extract<23:16>(v5153)
  t119 = extract<15:8>(v5153)
  t120 = extract<63:56>(v5166)
  t121 = extract<55:48>(v5166)
  t122 = extract<47:40>(v5166)
  t123 = extract<39:32>(v5166)
  t124 = extract<31:24>(v5166)
  t125 = extract<23:16>(v5166)
  t126 = extract<15:8>(v5166)
  t127 = extract<63:56>(v5192)
  t128 = extract<55:48>(v5192)
  t129 = extract<47:40>(v5192)
  t130 = extract<39:32>(v5192)
  t131 = extract<31:24>(v5192)
  t132 = extract<23:16>(v5192)
  t133 = extract<15:8>(v5192)
  t134 = extract<63:56>(v5205)
  t135 = extract<55:48>(v5205)
  t136 = extract<47:40>(v5205)
  t137 = extract<39:32>(v5205)
  t138 = extract<31:24>(v5205)
  t139 = extract<23:16>(v5205)
  t140 = extract<15:8>(v5205)
  t141 = extract<63:56>(v5218)
  t142 = extract<55:48>(v5218)
  t143 = extract<47:40>(v5218)
  t144 = extract<39:32>(v5218)
  t145 = extract<31:24>(v5218)
  t146 = extract<23:16>(v5218)
  t147 = extract<15:8>(v5218)
  t148 = extract<63:56>(v5231)
  t149 = extract<55:48>(v5231)
  t150 = extract<47:40>(v5231)
  t151 = extract<39:32>(v5231)
  t152 = extract<31:24>(v5231)
  t153 = extract<23:16>(v5231)
  t154 = extract<15:8>(v5231)
  t155 = extract<63:56>(v5244)
  t156 = extract<55:48>(v5244)
  t157 = extract<47:40>(v5244)
  t158 = extract<39:32>(v5244)
  t159 = extract<31:24>(v5244)
  t160 = extract<23:16>(v5244)
  t161 = extract<15:8>(v5244)
  t162 = extract<63:56>(v5257)
  t163 = extract<55:48>(v5257)
  t164 = extract<47:40>(v5257)
  t165 = extract<39:32>(v5257)
  t166 = extract<31:24>(v5257)
  t167 = extract<23:16>(v5257)
  t168 = extract<15:8>(v5257)
  t169 = extract<63:56>(v6197)
  t170 = extract<55:48>(v6197)
  t171 = extract<47:40>(v6197)
  t172 = extract<39:32>(v6197)
  t173 = extract<31:24>(v6197)
  t174 = extract<23:16>(v6197)
  t175 = extract<15:8>(v6197)
  t176 = extract<63:56>(v6428)
  t177 = extract<55:48>(v6428)
  t178 = extract<47:40>(v6428)
  t179 = extract<39:32>(v6428)
  t180 = extract<31:24>(v6428)
  t181 = extract<23:16>(v6428)
  t182 = extract<15:8>(v6428)
  t183 = extract<63:56>(v6040)
  t184 = extract<55:48>(v6040)
  t185 = extract<47:40>(v6040)
  t186 = extract<39:32>(v6040)
  t187 = extract<31:24>(v6040)
  t188 = extract<23:16>(v6040)
  t189 = extract<15:8>(v6040)
  t190 = extract<63:56>(v6173)
  t191 = extract<55:48>(v6173)
  t192 = extract<47:40>(v6173)
  t193 = extract<39:32>(v6173)
  t194 = extract<31:24>(v6173)
  t195 = extract<23:16>(v6173)
  t196 = extract<15:8>(v6173)
  t197 = extract<63:56>(v6530)
  t198 = extract<55:48>(v6530)
  t199 = extract<47:40>(v6530)
  t200 = extract<39:32>(v6530)
  t201 = extract<31:24>(v6530)
  t202 = extract<23:16>(v6530)
  t203 = extract<15:8>(v6530)
  t204 = extract<63:56>(v6641)
  t205 = extract<55:48>(v6641)
  t206 = extract<47:40>(v6641)
  t207 = extract<39:32>(v6641)
  t208 = extract<31:24>(v6641)
  t209 = extract<23:16>(v6641)
  t210 = extract<15:8>(v6641)
  t211 = extract<63:56>(v6676)
  t212 = extract<55:48>(v6676)
  t213 = extract<47:40>(v6676)
  t214 = extract<39:32>(v6676)
  t215 = extract<31:24>(v6676)
  t216 = extract<23:16>(v6676)
  t217 = extract<15:8>(v6676)
  t218 = extract<63:56>(v6711)
  t219 = extract<55:48>(v6711)
  t220 = extract<47:40>(v6711)
  t221 = extract<39:32>(v6711)
  t222 = extract<31:24>(v6711)
  t223 = extract<23:16>(v6711)
  t224 = extract<15:8>(v6711)
  t225 = extract<63:56>(v6746)
  t226 = extract<55:48>(v6746)
  t227 = extract<47:40>(v6746)
  t228 = extract<39:32>(v6746)
  t229 = extract<31:24>(v6746)
  t230 = extract<23:16>(v6746)
  t231 = extract<15:8>(v6746)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401cb0d8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409d15e7: mov rbp, rsp
    rbp = v2783;

    // 0x1409d15f1: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1409d1600: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x1409d1669: mov r11, rdx
    r11 = v2922;

    // 0x1409d1687: mov rdx, rsi
    rdx = v2805;

    // 0x1409d169b: sub rcx, rax
    rcx = v2973;

    // 0x1409d16ab: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1409d16be: add r10, rax
    r10 = v3016;

    // 0x1409d16c1: mov rsi, r9
    rsi = v2999;

    // 0x1409d16d2: mov rax, rsi
    rax = v3034;

    // 0x1409d16d8: mov rcx, rax
    rcx = v3045;

    // 0x1409d16db: add r10, rdi
    r10 = v3024;

    // 0x1409d1716: add rax, rcx
    rax = v3050;

    // 0x1409d1749: mov rsi, rax
    rsi = v3135;

    // 0x1409d1754: mov r10, rax
    r10 = v3135;

    // 0x1409d178b: mov rcx, rax
    rcx = v3135;

    // 0x1409d17ca: or rdx, rax
    rdx = v3408;

    // 0x1409d180f: mov rdx, rcx
    rdx = v3491;

    // 0x1409d182c: mov rsi, rcx
    rsi = v3512;

    // 0x1409d1849: mov r10, rcx
    r10 = v3533;

    // 0x1409d1866: mov r11, rcx
    r11 = v3554;

    // 0x1409d189d: mov r9, rcx
    r9 = v3594;

    // 0x1409d18ba: mov rdi, rcx
    rdi = v3615;

    // 0x1409d18d2: mov r15, rdx
    r15 = v3646;

    // 0x1409d18fc: mov rdx, r10
    rdx = v3721;

    // 0x1409d1906: mov rcx, rdx
    rcx = v3734;

    // 0x1409d190d: mov rsi, rdx
    rsi = v3734;

    // 0x1409d191a: mov r11, r9
    r11 = v3763;

    // 0x1409d1920: mov r14, rdi
    r14 = v3773;

    // 0x1409d1938: mov rsi, r10
    rsi = v3721;

    // 0x1409d1942: mov rcx, rsi
    rcx = v3816;

    // 0x1409d1949: mov rdx, rsi
    rdx = v3816;

    // 0x1409d195d: mov r8, r10
    r8 = v3721;

    // 0x1409d1967: mov rcx, r8
    rcx = v3856;

    // 0x1409d196e: mov r9, r8
    r9 = v3856;

    // 0x1409d19a0: mov r9, r10
    r9 = v3721;

    // 0x1409d19a3: mov rdi, r10
    rdi = v3721;

    // 0x1409d19ad: mov rcx, rdi
    rcx = v3936;

    // 0x1409d19b4: mov r8, rdi
    r8 = v3936;

    // 0x1409d19d5: mov rax, qword ptr [rbp - 0x40]
    rax = v2922;

    // 0x1409d19dd: add rbx, qword ptr [rbp - 0xa0]
    rbx = v3424;

    // 0x1409d19f0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3656;

    // 0x1409d19fc: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3675;

    // 0x1409d1a08: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3694;

    // 0x1409d1a35: mov r10, qword ptr [rbp - 0x68]
    r10 = v3790;

    // 0x1409d1a5f: mov rdi, r9
    rdi = v3925;

    // 0x1409d1a62: mov r13, r9
    r13 = v3925;

    // 0x1409d1a6c: mov rcx, rdi
    rcx = v4187;

    // 0x1409d1a73: mov r8, rdi
    r8 = v4187;

    // 0x1409d1a9e: mov rbx, rcx
    rbx = v4248;

    // 0x1409d1ab2: mov r10, qword ptr [rbp - 0x90]
    r10 = v2999;

    // 0x1409d1ab9: mov rdx, r10
    rdx = v4270;

    // 0x1409d1abc: xor rdx, r8
    rdx = v4268;

    // 0x1409d1ac3: mov rcx, rdx
    rcx = v4281;

    // 0x1409d1aca: mov rsi, rdx
    rsi = v4281;

    // 0x1409d1ae1: mov r9, r10
    r9 = v4270;

    // 0x1409d1ae4: xor r9, rdi
    r9 = v4317;

    // 0x1409d1aeb: mov rcx, r9
    rcx = v4328;

    // 0x1409d1af2: mov rdx, r9
    rdx = v4328;

    // 0x1409d1b14: mov r8, r10
    r8 = v4270;

    // 0x1409d1b17: xor r8, rdi
    r8 = v4379;

    // 0x1409d1b1e: mov rcx, r8
    rcx = v4390;

    // 0x1409d1b25: mov r9, r8
    r9 = v4390;

    // 0x1409d1b57: mov rax, qword ptr [rbp - 0x28]
    rax = v2860;

    // 0x1409d1b5d: mov r11, qword ptr [rbp - 0x38]
    r11 = v2818;

    // 0x1409d1b6e: sub r8, r15
    r8 = v4472;

    // 0x1409d1b93: mov rdi, r10
    rdi = v4270;

    // 0x1409d1b96: mov r14, r10
    r14 = v4270;

    // 0x1409d1b99: xor rdi, rsi
    rdi = v4519;

    // 0x1409d1ba0: mov rcx, rdi
    rcx = v4532;

    // 0x1409d1ba7: mov r9, rdi
    r9 = v4532;

    // 0x1409d1bdf: mov r10, rsi
    r10 = v4612;

    // 0x1409d1bf3: mov rdi, r14
    rdi = v4523;

    // 0x1409d1bf6: xor rdi, rsi
    rdi = v4632;

    // 0x1409d1bfd: mov rcx, rdi
    rcx = v4643;

    // 0x1409d1c04: mov r9, rdi
    r9 = v4643;

    // 0x1409d1c18: add r8, r15
    r8 = v4455;

    // 0x1409d1c1b: sub r9, r8
    r9 = v4683;

    // 0x1409d1c3e: mov r10, r11
    r10 = v4463;

    // 0x1409d1c44: mov r11, rcx
    r11 = v4739;

    // 0x1409d1c51: mov rsi, r13
    rsi = v4178;

    // 0x1409d1c5b: mov rcx, rsi
    rcx = v4754;

    // 0x1409d1c62: mov rax, rsi
    rax = v4754;

    // 0x1409d1c6c: add rdi, r8
    rdi = v4690;

    // 0x1409d1c80: mov r8, r13
    r8 = v4178;

    // 0x1409d1c8a: mov rcx, r8
    rcx = v4813;

    // 0x1409d1c91: mov rdx, r8
    rdx = v4813;

    // 0x1409d1caf: mov r8, r13
    r8 = v4178;

    // 0x1409d1cb9: mov rcx, r8
    rcx = v4871;

    // 0x1409d1cc0: mov r9, r8
    r9 = v4871;

    // 0x1409d1cfb: mov rsi, r13
    rsi = v4178;

    // 0x1409d1d0c: mov rcx, rsi
    rcx = v4965;

    // 0x1409d1d13: mov r9, rsi
    r9 = v4965;

    // 0x1409d1d3a: mov r10, rdi
    r10 = v4783;

    // 0x1409d1d4a: sub r9, rdi
    r9 = v5040;

    // 0x1409d1d6a: mov rsi, r13
    rsi = v4178;

    // 0x1409d1d74: mov rcx, rsi
    rcx = v5094;

    // 0x1409d1d7b: mov r14, rsi
    r14 = v5094;

    // 0x1409d1d85: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2673;

    // 0x1409d1d89: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x1409d1d93: mov rcx, qword ptr [rbx + 8]
    rcx = v2048;

    // 0x1409d1d9e: mov r13, qword ptr [rbx + 0x30]
    r13 = v2050;

    // 0x1409d1da2: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2054;

    // 0x1409d1dad: mov rcx, qword ptr [rbx + 0x88]
    rcx = v2058;

    // 0x1409d1dbb: mov rcx, qword ptr [rbx + 0xc0]
    rcx = v2390;

    // 0x1409d1dc9: mov rcx, qword ptr [rbx + 0xe8]
    rcx = v2051;

    // 0x1409d1dd7: mov rcx, qword ptr [rbx + 0x100]
    rcx = v2055;

    // 0x1409d1de2: mov rcx, qword ptr [rbx + 0x120]
    rcx = v2057;

    // 0x1409d1df0: mov rcx, qword ptr [rbx + 0x150]
    rcx = v2403;

    // 0x1409d1dfe: mov rcx, qword ptr [rbx + 0x158]
    rcx = v2059;

    // 0x1409d1e09: mov rcx, qword ptr [rbx + 0x170]
    rcx = v2049;

    // 0x1409d1e17: mov rcx, qword ptr [rbx + 0x198]
    rcx = v2729;

    // 0x1409d1e2f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3052;

    // 0x1409d1e33: mov r15, qword ptr [rbp - 0x58]
    r15 = v3998;

    // 0x1409d1e50: mov r15, r10
    r15 = v5032;

    // 0x1409d1e53: sub r15, r9
    r15 = v5347;

    // 0x1409d1e63: add rsi, r15
    rsi = v5359;

    // 0x1409d1e6a: add r9, rsi
    r9 = v5375;

    // 0x1409d1e6d: sub r10, r9
    r10 = v5032;

    // 0x1409d1e7a: add r8, r10
    r8 = v5395;

    // 0x1409d1e81: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4017;

    // 0x1409d1e90: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4034;

    // 0x1409d1e9f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4051;

    // 0x1409d1eab: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4068;

    // 0x1409d1eb7: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4083;

    // 0x1409d1ecc: mov r10, r14
    r10 = v5469;

    // 0x1409d1ecf: xor r10, r12
    r10 = v5471;

    // 0x1409d1ed6: mov rcx, r10
    rcx = v5482;

    // 0x1409d1edd: mov rax, r10
    rax = v5482;

    // 0x1409d1ef1: mov rbx, r14
    rbx = v5469;

    // 0x1409d1ef4: xor rbx, rdx
    rbx = v5511;

    // 0x1409d1efb: mov rcx, rbx
    rcx = v5522;

    // 0x1409d1f02: mov r11, rbx
    r11 = v5522;

    // 0x1409d1f34: mov r11, r14
    r11 = v5469;

    // 0x1409d1f37: xor r11, r10
    r11 = v5589;

    // 0x1409d1f3e: mov rcx, r11
    rcx = v5600;

    // 0x1409d1f45: mov rbx, r11
    rbx = v5600;

    // 0x1409d1f66: mov r10, qword ptr [rbp - 0x38]
    r10 = v2818;

    // 0x1409d1f6d: mov r11, qword ptr [rbp - 0x40]
    r11 = v2922;

    // 0x1409d1f8f: mov rbx, r14
    rbx = v5469;

    // 0x1409d1f92: xor rbx, r11
    rbx = v5691;

    // 0x1409d1f99: mov rcx, rbx
    rcx = v5702;

    // 0x1409d1fa0: mov r12, rbx
    r12 = v5702;

    // 0x1409d1fdb: mov rbx, r14
    rbx = v5469;

    // 0x1409d1fde: xor rbx, rdx
    rbx = v5772;

    // 0x1409d1fe5: mov rcx, rbx
    rcx = v5783;

    // 0x1409d1fec: mov r12, rbx
    r12 = v5783;

    // 0x1409d2004: add r15, r12
    r15 = v5823;

    // 0x1409d2007: sub r15, rsi
    r15 = v5841;

    // 0x1409d200a: sub r15, r8
    r15 = v5849;

    // 0x1409d201a: add rdi, qword ptr [rbp - 0x98]
    rdi = v5125;

    // 0x1409d2021: add rdi, r9
    rdi = v5875;

    // 0x1409d2024: add rdi, r8
    rdi = v5883;

    // 0x1409d2034: mov rdi, r11
    rdi = v5765;

    // 0x1409d203b: add rcx, rax
    rcx = v5901;

    // 0x1409d204c: mov rax, qword ptr [rbp - 0xc0]
    rax = v5138;

    // 0x1409d2053: imul r9, rax
    r9 = t1;

    // 0x1409d2057: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5244;

    // 0x1409d205b: sub rax, rsi
    rax = t2;

    // 0x1409d205e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5050;

    // 0x1409d2062: mov r11, qword ptr [rbp - 0x80]
    r11 = v4482;

    // 0x1409d2066: or rcx, r11
    rcx = v5954;

    // 0x1409d2069: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4612;

    // 0x1409d2070: or rdx, qword ptr [rbp - 0xb0]
    rdx = v4248;

    // 0x1409d2077: or rcx, qword ptr [rbp - 0x30]
    rcx = v5300;

    // 0x1409d207b: or rcx, rdx
    rcx = v5965;

    // 0x1409d2082: mov r15, rdi
    r15 = v5909;

    // 0x1409d2085: mov r8, rdi
    r8 = v5909;

    // 0x1409d208c: or r15, r10
    r15 = v5669;

    // 0x1409d208f: sub r9, rsi
    r9 = t3;

    // 0x1409d2092: sub r9, rax
    r9 = v6012;

    // 0x1409d2095: add rax, rsi
    rax = v5942;

    // 0x1409d209c: add r9, rax
    r9 = v6028;

    // 0x1409d20a9: mov r12, qword ptr [rbp - 0x38]
    r12 = v2818;

    // 0x1409d20b0: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2805;

    // 0x1409d20b7: sub r13, rbx
    r13 = t4;

    // 0x1409d20ba: sub r13, rax
    r13 = t5;

    // 0x1409d20c7: add rdi, r13
    rdi = t6;

    // 0x1409d20da: or r10, rcx
    r10 = v5979;

    // 0x1409d20dd: or r10, r8
    r10 = v5992;

    // 0x1409d20e4: add rsi, rdi
    rsi = v6097;

    // 0x1409d20e7: mov rax, qword ptr [rbp - 0xd8]
    rax = v4178;

    // 0x1409d20f5: add r14, rax
    r14 = v6131;

    // 0x1409d20f8: mov rax, qword ptr [rbp - 0x130]
    rax = v4098;

    // 0x1409d2107: mov rax, qword ptr [rbp - 0xc8]
    rax = v5153;

    // 0x1409d210e: sub r8, rax
    r8 = t7;

    // 0x1409d2115: add r8, rax
    r8 = v6159;

    // 0x1409d2118: mov rax, qword ptr [rbp - 0x10]
    rax = v5454;

    // 0x1409d211c: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5166;

    // 0x1409d2123: sub rax, rdi
    rax = t8;

    // 0x1409d212a: add rax, rdi
    rax = v6183;

    // 0x1409d213e: mov rdi, rbx
    rdi = v6059;

    // 0x1409d2141: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v5192;

    // 0x1409d2148: sub rbx, rdi
    rbx = t9;

    // 0x1409d214b: sub rbx, rax
    rbx = t10;

    // 0x1409d214e: mov r12, rbx
    r12 = v6237;

    // 0x1409d215b: add rbx, r12
    rbx = t11;

    // 0x1409d2162: mov r12, qword ptr [rbp - 0x140]
    r12 = v2950;

    // 0x1409d216d: add r12, rdi
    r12 = v6225;

    // 0x1409d2180: add rdi, rbx
    rdi = v6285;

    // 0x1409d2183: or rdx, r11
    rdx = v5954;

    // 0x1409d2190: mov r10, qword ptr [rbp - 0x90]
    r10 = v2999;

    // 0x1409d21a9: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3424;

    // 0x1409d21b7: add rbx, rdx
    rbx = v6322;

    // 0x1409d21c2: add rdx, rax
    rdx = v6352;

    // 0x1409d21c5: sub r10, rdx
    r10 = v6324;

    // 0x1409d21cb: lea rdx, [rbx + rax]
    rdx = v6336;

    // 0x1409d21cf: sub r13, rax
    r13 = v6372;

    // 0x1409d21d7: add rdx, r10
    rdx = v6380;

    // 0x1409d21da: sub r13, r10
    r13 = v6382;

    // 0x1409d21e1: add r13, rdx
    r13 = v6394;

    // 0x1409d21e4: mov rax, qword ptr [rbp - 0x38]
    rax = v2818;

    // 0x1409d21ea: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5205;

    // 0x1409d21ee: sub rdx, qword ptr [rbp - 0x88]
    rdx = t12;

    // 0x1409d21fe: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4588;

    // 0x1409d220c: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4113;

    // 0x1409d221b: mov r10, qword ptr [rbp - 0x78]
    r10 = v2673;

    // 0x1409d221f: mov r11, qword ptr [rbp - 0x18]
    r11 = v5915;

    // 0x1409d2236: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6197;

    // 0x1409d2256: mov r12, r10
    r12 = v6471;

    // 0x1409d226d: mov r10, qword ptr [rbp - 0x68]
    r10 = v4130;

    // 0x1409d2274: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5050;

    // 0x1409d227c: mov r14, qword ptr [rbp - 0x30]
    r14 = v5300;

    // 0x1409d2280: or rsi, r14
    rsi = v6612;

    // 0x1409d2287: or rax, rsi
    rax = v6621;

    // 0x1409d228a: or rax, r15
    rax = v6623;

    // 0x1409d228d: imul rax, qword ptr [rbp - 0x28]
    rax = v6428;

    // 0x1409d2292: add rax, qword ptr [rbp - 0x88]
    rax = t13;

    // 0x1409d22a1: mov rax, qword ptr [rbp - 0x100]
    rax = v5218;

    // 0x1409d22a8: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5424;

    // 0x1409d22af: sub rdi, rax
    rdi = t14;

    // 0x1409d22b6: add rdi, rax
    rdi = v6660;

    // 0x1409d22c1: mov rax, qword ptr [rbp - 0x108]
    rax = v5231;

    // 0x1409d22c8: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5409;

    // 0x1409d22cf: sub rdi, rax
    rdi = t15;

    // 0x1409d22d6: add rdi, rax
    rdi = v6695;

    // 0x1409d22e1: mov rax, qword ptr [rbp - 0x50]
    rax = v5439;

    // 0x1409d22e5: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5244;

    // 0x1409d22e9: sub rax, rdi
    rax = t16;

    // 0x1409d22f0: add rax, rdi
    rax = v6732;

    // 0x1409d2305: mov r13, qword ptr [rbp - 0x38]
    r13 = v2818;

    // 0x1409d2316: mov r11, qword ptr [rbp - 0x118]
    r11 = v5179;

    // 0x1409d2320: mov rbx, qword ptr [rbp - 0x110]
    rbx = v5257;

    // 0x1409d2327: lea r9, [rdi + rbx]
    r9 = t17;

    // 0x1409d232b: sub r9, rax
    r9 = t18;

    // 0x1409d233c: imul rcx, rbx
    rcx = t19;

    // 0x1409d2340: add rcx, rdi
    rcx = t20;

    // 0x1409d2343: sub rcx, rax
    rcx = t21;

    // 0x1409d2346: sub rcx, r9
    rcx = v6818;

    // 0x1409d234c: add rax, r9
    rax = v6834;

    // 0x1409d2360: add rdi, rcx
    rdi = v6852;

    // 0x1409d236b: add r8, r10
    r8 = v6596;

    // 0x1409d236e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5329;

    // 0x1409d2389: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5125;

    // 0x1409d2390: sub rdx, rax
    rdx = v6915;

    // 0x1409d23a6: add r8, rax
    r8 = v6951;

    // 0x1409d23ba: add rax, rcx
    rax = v6969;

    // 0x1409d240a: add rcx, rax
    rcx = v7054;

    // 0x1409d2415: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4612;

    // 0x1409d241c: or rcx, qword ptr [rbp - 0x80]
    rcx = v4482;

    // 0x1409d2431: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4248;

    // 0x1409d2446: add rax, rdi
    rax = v7106;

    // 0x1409d245b: sub rdi, rax
    rdi = v7102;

    // 0x1409d245e: add rcx, rdi
    rcx = v7120;

    // 0x1409d2465: sub rdi, rcx
    rdi = v7126;

    // 0x1409d2472: add rsi, rdi
    rsi = v7154;

    // 0x1409d2479: add rdx, r11
    rdx = v6778;

    // 0x1409d247c: add rdx, rax
    rdx = v7168;

    // 0x1409d247f: add rdx, rcx
    rdx = v7176;

    // 0x1409d2482: add rdx, rsi
    rdx = v7184;

    // 0x1409d249d: pop rbp
    rbp = v2057;

    // 0x14043ed71: mov rsp, r12
    rsp = v6576;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6040;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6123;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6145;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6173;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6530;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6293;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6414;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6641;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6676;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6711;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6746;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6864;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043ed81: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t22;
    *(uint8_t*)0x7fff001fee4e = t23;
    *(uint8_t*)0x7fff001fee4d = t24;
    *(uint8_t*)0x7fff001fee4c = t25;
    *(uint8_t*)0x7fff001fee4b = t26;
    *(uint8_t*)0x7fff001fee4a = t27;
    *(uint8_t*)0x7fff001fee49 = t28;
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
    *(uint8_t*)0x7fff001fee77 = t29;
    *(uint8_t*)0x7fff001fee76 = t30;
    *(uint8_t*)0x7fff001fee75 = t31;
    *(uint8_t*)0x7fff001fee74 = t32;
    *(uint8_t*)0x7fff001fee73 = t33;
    *(uint8_t*)0x7fff001fee72 = t34;
    *(uint8_t*)0x7fff001fee71 = t35;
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
    *(uint8_t*)0x7fff001fee97 = t36;
    *(uint8_t*)0x7fff001fee96 = t37;
    *(uint8_t*)0x7fff001fee95 = t38;
    *(uint8_t*)0x7fff001fee94 = t39;
    *(uint8_t*)0x7fff001fee93 = t40;
    *(uint8_t*)0x7fff001fee92 = t41;
    *(uint8_t*)0x7fff001fee91 = t42;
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
    *(uint8_t*)0x7fff001feecf = t43;
    *(uint8_t*)0x7fff001feece = t44;
    *(uint8_t*)0x7fff001feecd = t45;
    *(uint8_t*)0x7fff001feecc = t46;
    *(uint8_t*)0x7fff001feecb = t47;
    *(uint8_t*)0x7fff001feeca = t48;
    *(uint8_t*)0x7fff001feec9 = t49;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t50;
    *(uint8_t*)0x7fff001fee26 = t51;
    *(uint8_t*)0x7fff001fee25 = t52;
    *(uint8_t*)0x7fff001fee24 = t53;
    *(uint8_t*)0x7fff001fee23 = t54;
    *(uint8_t*)0x7fff001fee22 = t55;
    *(uint8_t*)0x7fff001fee21 = t56;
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
    *(uint8_t*)0x7fff001fef2f = t57;
    *(uint8_t*)0x7fff001fef2e = t58;
    *(uint8_t*)0x7fff001fef2d = t59;
    *(uint8_t*)0x7fff001fef2c = t60;
    *(uint8_t*)0x7fff001fef2b = t61;
    *(uint8_t*)0x7fff001fef2a = t62;
    *(uint8_t*)0x7fff001fef29 = t63;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t64;
    *(uint8_t*)0x7fff001fef3e = t65;
    *(uint8_t*)0x7fff001fef3d = t66;
    *(uint8_t*)0x7fff001fef3c = t67;
    *(uint8_t*)0x7fff001fef3b = t68;
    *(uint8_t*)0x7fff001fef3a = t69;
    *(uint8_t*)0x7fff001fef39 = t70;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t71;
    *(uint8_t*)0x7fff001fef46 = t72;
    *(uint8_t*)0x7fff001fef45 = t73;
    *(uint8_t*)0x7fff001fef44 = t74;
    *(uint8_t*)0x7fff001fef43 = t75;
    *(uint8_t*)0x7fff001fef42 = t76;
    *(uint8_t*)0x7fff001fef41 = t77;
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
    *(uint8_t*)0x7fff001fef67 = t78;
    *(uint8_t*)0x7fff001fef66 = t79;
    *(uint8_t*)0x7fff001fef65 = t80;
    *(uint8_t*)0x7fff001fef64 = t81;
    *(uint8_t*)0x7fff001fef63 = t82;
    *(uint8_t*)0x7fff001fef62 = t83;
    *(uint8_t*)0x7fff001fef61 = t84;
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
    *(uint8_t*)0x7fff001fef97 = t85;
    *(uint8_t*)0x7fff001fef96 = t86;
    *(uint8_t*)0x7fff001fef95 = t87;
    *(uint8_t*)0x7fff001fef94 = t88;
    *(uint8_t*)0x7fff001fef93 = t89;
    *(uint8_t*)0x7fff001fef92 = t90;
    *(uint8_t*)0x7fff001fef91 = t91;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t92;
    *(uint8_t*)0x7fff001fef9e = t93;
    *(uint8_t*)0x7fff001fef9d = t94;
    *(uint8_t*)0x7fff001fef9c = t95;
    *(uint8_t*)0x7fff001fef9b = t96;
    *(uint8_t*)0x7fff001fef9a = t97;
    *(uint8_t*)0x7fff001fef99 = t98;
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
    *(uint8_t*)0x7fff001fefb7 = t99;
    *(uint8_t*)0x7fff001fefb6 = t100;
    *(uint8_t*)0x7fff001fefb5 = t101;
    *(uint8_t*)0x7fff001fefb4 = t102;
    *(uint8_t*)0x7fff001fefb3 = t103;
    *(uint8_t*)0x7fff001fefb2 = t104;
    *(uint8_t*)0x7fff001fefb1 = t105;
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

    // 0x1403ac8f8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401cb0e9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401cb0f7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401cb10c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1409d15e6: push rbp
    *(uint8_t*)0x7fff001fee37 = t78;
    *(uint8_t*)0x7fff001fee36 = t79;
    *(uint8_t*)0x7fff001fee35 = t80;
    *(uint8_t*)0x7fff001fee34 = t81;
    *(uint8_t*)0x7fff001fee33 = t82;
    *(uint8_t*)0x7fff001fee32 = t83;
    *(uint8_t*)0x7fff001fee31 = t84;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409d15f9: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x1409d161f: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe86e48c146ac7799;

    // 0x1409d1622: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1409d1632: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe86e48c146ac779a;

    // 0x1409d1638: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2860;

    // 0x1409d1663: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x452f802834f2c78c;

    // 0x1409d166c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2922;

    // 0x1409d168e: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x62;
    *(uint8_t*)0x7fff001fecf6 = 0xa7;
    *(uint8_t*)0x7fff001fecf5 = 0xc8;
    *(uint8_t*)0x7fff001fecf4 = 0xa9;
    *(uint8_t*)0x7fff001fecf3 = 0xf3;
    *(uint8_t*)0x7fff001fecf2 = 0x97;
    *(uint8_t*)0x7fff001fecf1 = 0xe0;
    *(uint64_t*)0x7fff001fecf0 = v2950;

    // 0x1409d16b3: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1409d16de: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3052;

    // 0x1409d16f4: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2999;

    // 0x1409d1764: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d176a: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x20212223;

    // 0x1409d179c: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d17a6: cmp esi, edi
    *(bytes<0>*)<sym> = 0x484a0e78;

    // 0x1409d17cd: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x24;
    *(uint8_t*)0x7fff001fed96 = 0x25;
    *(uint8_t*)0x7fff001fed95 = 0x7;
    *(uint8_t*)0x7fff001fed94 = 0x3c;
    *(uint8_t*)0x7fff001fed93 = 0x20;
    *(uint8_t*)0x7fff001fed92 = 0x21;
    *(uint8_t*)0x7fff001fed91 = 0x22;
    *(uint64_t*)0x7fff001fed90 = v3424;

    // 0x1409d17fe: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x12;
    *(uint8_t*)0x7fff001fedfe = 0x31;
    *(uint8_t*)0x7fff001fedfd = 0x4f;
    *(uint8_t*)0x7fff001fedfc = 0xc8;
    *(uint8_t*)0x7fff001fedfb = 0x5f;
    *(uint8_t*)0x7fff001fedfa = 0xd2;
    *(uint8_t*)0x7fff001fedf9 = 0x42;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x1409d18d8: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3656;

    // 0x1409d18df: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3675;

    // 0x1409d18e6: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3694;

    // 0x1409d192a: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3790;

    // 0x1409d19e4: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3998;

    // 0x1409d19ec: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v4017;

    // 0x1409d19f8: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4034;

    // 0x1409d1a04: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4051;

    // 0x1409d1a10: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4068;

    // 0x1409d1a18: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4083;

    // 0x1409d1a23: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4098;

    // 0x1409d1a2e: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4113;

    // 0x1409d1a3c: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0xd2;
    *(uint8_t*)0x7fff001fedce = 0x79;
    *(uint8_t*)0x7fff001fedcd = 0x51;
    *(uint8_t*)0x7fff001fedcc = 0x75;
    *(uint8_t*)0x7fff001fedcb = 0xa1;
    *(uint8_t*)0x7fff001fedca = 0x3c;
    *(uint8_t*)0x7fff001fedc9 = 0x54;
    *(uint64_t*)0x7fff001fedc8 = v4130;

    // 0x1409d1a91: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x985800af46ec20a7;

    // 0x1409d1aa1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4248;

    // 0x1409d1b74: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4482;

    // 0x1409d1b7f: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x5b;
    *(uint8_t*)0x7fff001fed0e = 0xbe;
    *(uint8_t*)0x7fff001fed0d = 0x6b;
    *(uint8_t*)0x7fff001fed0c = 0xf5;
    *(uint8_t*)0x7fff001fed0b = 0x73;
    *(uint8_t*)0x7fff001fed0a = 0x7e;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v4499;

    // 0x1409d1bca: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xe4;
    *(uint8_t*)0x7fff001fed16 = 0x5f;
    *(uint8_t*)0x7fff001fed15 = 0x5c;
    *(uint8_t*)0x7fff001fed14 = 0x3;
    *(uint8_t*)0x7fff001fed13 = 0x75;
    *(uint8_t*)0x7fff001fed12 = 0xd8;
    *(uint8_t*)0x7fff001fed11 = 0xea;
    *(uint64_t*)0x7fff001fed10 = v4588;

    // 0x1409d1be2: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4612;

    // 0x1409d1c3b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x765bdca93342aece;

    // 0x1409d1cfe: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v4178;

    // 0x1409d1d50: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5050;

    // 0x1409d1d8c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x52;
    *(uint8_t*)0x7fff001fed9e = 0x6a;
    *(uint8_t*)0x7fff001fed9d = 0x81;
    *(uint8_t*)0x7fff001fed9c = 0x13;
    *(uint8_t*)0x7fff001fed9b = 0xe3;
    *(uint8_t*)0x7fff001fed9a = 0xce;
    *(uint8_t*)0x7fff001fed99 = 0x72;
    *(uint64_t*)0x7fff001fed98 = v5125;

    // 0x1409d1d97: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t106;
    *(uint8_t*)0x7fff001fed76 = t107;
    *(uint8_t*)0x7fff001fed75 = t108;
    *(uint8_t*)0x7fff001fed74 = t109;
    *(uint8_t*)0x7fff001fed73 = t110;
    *(uint8_t*)0x7fff001fed72 = t111;
    *(uint8_t*)0x7fff001fed71 = t112;
    *(uint64_t*)0x7fff001fed70 = v5138;

    // 0x1409d1da6: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t113;
    *(uint8_t*)0x7fff001fed6e = t114;
    *(uint8_t*)0x7fff001fed6d = t115;
    *(uint8_t*)0x7fff001fed6c = t116;
    *(uint8_t*)0x7fff001fed6b = t117;
    *(uint8_t*)0x7fff001fed6a = t118;
    *(uint8_t*)0x7fff001fed69 = t119;
    *(uint64_t*)0x7fff001fed68 = v5153;

    // 0x1409d1db4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t120;
    *(uint8_t*)0x7fff001fed66 = t121;
    *(uint8_t*)0x7fff001fed65 = t122;
    *(uint8_t*)0x7fff001fed64 = t123;
    *(uint8_t*)0x7fff001fed63 = t124;
    *(uint8_t*)0x7fff001fed62 = t125;
    *(uint8_t*)0x7fff001fed61 = t126;
    *(uint64_t*)0x7fff001fed60 = v5166;

    // 0x1409d1dc2: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v5179;

    // 0x1409d1dd0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t127;
    *(uint8_t*)0x7fff001fed56 = t128;
    *(uint8_t*)0x7fff001fed55 = t129;
    *(uint8_t*)0x7fff001fed54 = t130;
    *(uint8_t*)0x7fff001fed53 = t131;
    *(uint8_t*)0x7fff001fed52 = t132;
    *(uint8_t*)0x7fff001fed51 = t133;
    *(uint64_t*)0x7fff001fed50 = v5192;

    // 0x1409d1dde: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t134;
    *(uint8_t*)0x7fff001fee0e = t135;
    *(uint8_t*)0x7fff001fee0d = t136;
    *(uint8_t*)0x7fff001fee0c = t137;
    *(uint8_t*)0x7fff001fee0b = t138;
    *(uint8_t*)0x7fff001fee0a = t139;
    *(uint8_t*)0x7fff001fee09 = t140;
    *(uint64_t*)0x7fff001fee08 = v5205;

    // 0x1409d1de9: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t141;
    *(uint8_t*)0x7fff001fed36 = t142;
    *(uint8_t*)0x7fff001fed35 = t143;
    *(uint8_t*)0x7fff001fed34 = t144;
    *(uint8_t*)0x7fff001fed33 = t145;
    *(uint8_t*)0x7fff001fed32 = t146;
    *(uint8_t*)0x7fff001fed31 = t147;
    *(uint64_t*)0x7fff001fed30 = v5218;

    // 0x1409d1df7: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t148;
    *(uint8_t*)0x7fff001fed2e = t149;
    *(uint8_t*)0x7fff001fed2d = t150;
    *(uint8_t*)0x7fff001fed2c = t151;
    *(uint8_t*)0x7fff001fed2b = t152;
    *(uint8_t*)0x7fff001fed2a = t153;
    *(uint8_t*)0x7fff001fed29 = t154;
    *(uint64_t*)0x7fff001fed28 = v5231;

    // 0x1409d1e05: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t155;
    *(uint8_t*)0x7fff001fedc6 = t156;
    *(uint8_t*)0x7fff001fedc5 = t157;
    *(uint8_t*)0x7fff001fedc4 = t158;
    *(uint8_t*)0x7fff001fedc3 = t159;
    *(uint8_t*)0x7fff001fedc2 = t160;
    *(uint8_t*)0x7fff001fedc1 = t161;
    *(uint64_t*)0x7fff001fedc0 = v5244;

    // 0x1409d1e10: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t162;
    *(uint8_t*)0x7fff001fed26 = t163;
    *(uint8_t*)0x7fff001fed25 = t164;
    *(uint8_t*)0x7fff001fed24 = t165;
    *(uint8_t*)0x7fff001fed23 = t166;
    *(uint8_t*)0x7fff001fed22 = t167;
    *(uint8_t*)0x7fff001fed21 = t168;
    *(uint64_t*)0x7fff001fed20 = v5257;

    // 0x1409d1e1e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x25;
    *(uint8_t*)0x7fff001fedae = 0xc;
    *(uint8_t*)0x7fff001fedad = 0xb3;
    *(uint8_t*)0x7fff001fedac = 0x98;
    *(uint8_t*)0x7fff001fedab = 0xff;
    *(uint8_t*)0x7fff001fedaa = 0x70;
    *(uint8_t*)0x7fff001feda9 = 0x83;
    *(uint64_t*)0x7fff001feda8 = v5270;

    // 0x1409d1e37: mov qword ptr [rcx + rbx], r15
    *(uint8_t*)0x7fff001ff00f = 0x24;
    *(uint8_t*)0x7fff001ff00e = 0x25;
    *(uint8_t*)0x7fff001ff00d = 0x7;
    *(uint8_t*)0x7fff001ff00c = 0x3c;
    *(uint8_t*)0x7fff001ff00b = 0x20;
    *(uint8_t*)0x7fff001ff00a = 0x21;
    *(uint8_t*)0x7fff001ff009 = 0x22;
    *(uint64_t*)0x7fff001ff008 = v5287;

    // 0x1409d1e3e: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5300;

    // 0x1409d1e4c: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x6d;
    *(uint8_t*)0x7fff001fedde = 0x56;
    *(uint8_t*)0x7fff001feddd = 0x1c;
    *(uint8_t*)0x7fff001feddc = 0x33;
    *(uint8_t*)0x7fff001feddb = 0xa9;
    *(uint8_t*)0x7fff001fedda = 0x87;
    *(uint8_t*)0x7fff001fedd9 = 0x9c;
    *(uint64_t*)0x7fff001fedd8 = v5329;

    // 0x1409d1e89: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5409;

    // 0x1409d1e98: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5424;

    // 0x1409d1ea7: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5439;

    // 0x1409d1eb3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5454;

    // 0x1409d1fbe: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd7d22a06d40ff037;

    // 0x1409d2000: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0xcc;
    *(uint8_t*)0x7fff001fee16 = 0x53;
    *(uint8_t*)0x7fff001fee15 = 0x5f;
    *(uint8_t*)0x7fff001fee14 = 0x3b;
    *(uint8_t*)0x7fff001fee13 = 0x64;
    *(uint8_t*)0x7fff001fee12 = 0xad;
    *(uint8_t*)0x7fff001fee11 = 0xc2;
    *(uint64_t*)0x7fff001fee10 = v5823;

    // 0x1409d203e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x3;
    *(uint8_t*)0x7fff001fee1e = 0xed;
    *(uint8_t*)0x7fff001fee1d = 0xf0;
    *(uint8_t*)0x7fff001fee1c = 0x74;
    *(uint8_t*)0x7fff001fee1b = 0xa7;
    *(uint8_t*)0x7fff001fee1a = 0xbb;
    *(uint8_t*)0x7fff001fee19 = 0xb9;
    *(uint64_t*)0x7fff001fee18 = v5915;

    // 0x1409d2088: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5909;

    // 0x1409d212d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t169;
    *(uint8_t*)0x7fff001fee26 = t170;
    *(uint8_t*)0x7fff001fee25 = t171;
    *(uint8_t*)0x7fff001fee24 = t172;
    *(uint8_t*)0x7fff001fee23 = t173;
    *(uint8_t*)0x7fff001fee22 = t174;
    *(uint8_t*)0x7fff001fee21 = t175;
    *(uint64_t*)0x7fff001fee20 = v6197;

    // 0x1409d21f5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t176;
    *(uint8_t*)0x7fff001fee0e = t177;
    *(uint8_t*)0x7fff001fee0d = t178;
    *(uint8_t*)0x7fff001fee0c = t179;
    *(uint8_t*)0x7fff001fee0b = t180;
    *(uint8_t*)0x7fff001fee0a = t181;
    *(uint8_t*)0x7fff001fee09 = t182;
    *(uint64_t*)0x7fff001fee08 = v6428;

    // 0x1409d2223: mov qword ptr [r10], r11
    *(uint8_t*)0x7fff001fee47 = 0x3;
    *(uint8_t*)0x7fff001fee46 = 0xed;
    *(uint8_t*)0x7fff001fee45 = 0xf0;
    *(uint8_t*)0x7fff001fee44 = 0x74;
    *(uint8_t*)0x7fff001fee43 = 0xa7;
    *(uint8_t*)0x7fff001fee42 = 0xbb;
    *(uint8_t*)0x7fff001fee41 = 0xb9;
    *(uint64_t*)0x7fff001fee40 = v6473;

    // 0x1409d2226: mov qword ptr [r10 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t183;
    *(uint8_t*)0x7fff001fee4e = t184;
    *(uint8_t*)0x7fff001fee4d = t185;
    *(uint8_t*)0x7fff001fee4c = t186;
    *(uint8_t*)0x7fff001fee4b = t187;
    *(uint8_t*)0x7fff001fee4a = t188;
    *(uint8_t*)0x7fff001fee49 = t189;
    *(uint64_t*)0x7fff001fee48 = v6040;

    // 0x1409d222a: mov qword ptr [r10 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v6123;

    // 0x1409d222e: mov qword ptr [r10 + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6145;

    // 0x1409d2232: mov qword ptr [r10 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t190;
    *(uint8_t*)0x7fff001fee96 = t191;
    *(uint8_t*)0x7fff001fee95 = t192;
    *(uint8_t*)0x7fff001fee94 = t193;
    *(uint8_t*)0x7fff001fee93 = t194;
    *(uint8_t*)0x7fff001fee92 = t195;
    *(uint8_t*)0x7fff001fee91 = t196;
    *(uint64_t*)0x7fff001fee90 = v6173;

    // 0x1409d223a: mov qword ptr [r10 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t197;
    *(uint8_t*)0x7fff001feece = t198;
    *(uint8_t*)0x7fff001feecd = t199;
    *(uint8_t*)0x7fff001feecc = t200;
    *(uint8_t*)0x7fff001feecb = t201;
    *(uint8_t*)0x7fff001feeca = t202;
    *(uint8_t*)0x7fff001feec9 = t203;
    *(uint64_t*)0x7fff001feec8 = v6530;

    // 0x1409d2241: mov qword ptr [r10 + 0xa8], r12
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6267;

    // 0x1409d2248: mov qword ptr [r10 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v6293;

    // 0x1409d224f: mov qword ptr [r10 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x24;
    *(uint8_t*)0x7fff001fef36 = 0x25;
    *(uint8_t*)0x7fff001fef35 = 0x7;
    *(uint8_t*)0x7fff001fef34 = 0x3c;
    *(uint8_t*)0x7fff001fef33 = 0x20;
    *(uint8_t*)0x7fff001fef32 = 0x21;
    *(uint8_t*)0x7fff001fef31 = 0x22;
    *(uint64_t*)0x7fff001fef30 = v6414;

    // 0x1409d2299: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t204;
    *(uint8_t*)0x7fff001fef46 = t205;
    *(uint8_t*)0x7fff001fef45 = t206;
    *(uint8_t*)0x7fff001fef44 = t207;
    *(uint8_t*)0x7fff001fef43 = t208;
    *(uint8_t*)0x7fff001fef42 = t209;
    *(uint8_t*)0x7fff001fef41 = t210;
    *(uint64_t*)0x7fff001fef40 = v6641;

    // 0x1409d22b9: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t211;
    *(uint8_t*)0x7fff001fef66 = t212;
    *(uint8_t*)0x7fff001fef65 = t213;
    *(uint8_t*)0x7fff001fef64 = t214;
    *(uint8_t*)0x7fff001fef63 = t215;
    *(uint8_t*)0x7fff001fef62 = t216;
    *(uint8_t*)0x7fff001fef61 = t217;
    *(uint64_t*)0x7fff001fef60 = v6676;

    // 0x1409d22d9: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t218;
    *(uint8_t*)0x7fff001fef96 = t219;
    *(uint8_t*)0x7fff001fef95 = t220;
    *(uint8_t*)0x7fff001fef94 = t221;
    *(uint8_t*)0x7fff001fef93 = t222;
    *(uint8_t*)0x7fff001fef92 = t223;
    *(uint8_t*)0x7fff001fef91 = t224;
    *(uint64_t*)0x7fff001fef90 = v6711;

    // 0x1409d22f3: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t225;
    *(uint8_t*)0x7fff001fef9e = t226;
    *(uint8_t*)0x7fff001fef9d = t227;
    *(uint8_t*)0x7fff001fef9c = t228;
    *(uint8_t*)0x7fff001fef9b = t229;
    *(uint8_t*)0x7fff001fef9a = t230;
    *(uint8_t*)0x7fff001fef99 = t231;
    *(uint64_t*)0x7fff001fef98 = v6746;

    // 0x1409d2363: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x1;
    *(uint8_t*)0x7fff001fefb3 = 0x40;
    *(uint8_t*)0x7fff001fefb2 = 0x24;
    *(uint8_t*)0x7fff001fefb1 = 0x78;
    *(uint64_t*)0x7fff001fefb0 = v6864;

    // 0x1409d23bd: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xbf;
    *(uint8_t*)0x7fff001fefde = 0xe0;
    *(uint8_t*)0x7fff001fefdd = 0x3;
    *(uint8_t*)0x7fff001fefdc = 0x71;
    *(uint8_t*)0x7fff001fefdb = 0x2f;
    *(uint8_t*)0x7fff001fefda = 0x1;
    *(uint8_t*)0x7fff001fefd9 = 0x79;
    *(uint64_t*)0x7fff001fefd8 = v6981;

    // 0x1409d23df: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xa2;
    *(uint8_t*)0x7fff001fefe6 = 0xb6;
    *(uint8_t*)0x7fff001fefe5 = 0xbb;
    *(uint8_t*)0x7fff001fefe4 = 0x1a;
    *(uint8_t*)0x7fff001fefe3 = 0x87;
    *(uint8_t*)0x7fff001fefe2 = 0x98;
    *(uint8_t*)0x7fff001fefe1 = 0x4c;
    *(uint64_t*)0x7fff001fefe0 = v7011;

    // 0x1409d240d: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3f;
    *(uint8_t*)0x7fff001fefe9 = 0xd3;
    *(uint64_t*)0x7fff001fefe8 = v7062;

    // 0x14043ed74: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xed;
    *(uint64_t*)0x7fff001fee38 = 0x14043ed79;

    // 0x14043ed81: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xed;
    *(uint64_t*)0x7fff001feff8 = 0x14043ed85;

    // 0x2425073c202139f7: add byte ptr [rax], al
    *(uint8_t*)0x2425073c20212223 = 0x21;
```
