# Devirtualized pseudocode — chain bdll_1803fe605

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fe605` |
| seed | `0xe77a7d34ae8e72dc` |
| insns_emulated | `935` |
| expected_insns | `843` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 834 |
| raw mem_writes | 1086 |
| stmts after lifting | 1920 |
| constant-only writes before fold | 1252 |
| constant-only writes after fold  | 1252 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 580 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x6ee940256bcdb8d0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2898 - v2894)
    t2 = (v3120 - v2923)
    t3 = (v2896 - v3016)
    t4 = (v3595 - v3611)
    t5 = (v3626 + v3618)
    t6 = (v3611 + v3016)
    t7 = concat(extract<63:8>(v3016), 0x1)
    t8 = (v5984 - v5986)
    t9 = (v6017 - v5986)
   t10 = (v6019 + v5931)
   t11 = (v6047 - v5986)
   t12 = (v6136 - v6138)
   t13 = (v6140 + v6148)
   t14 = (v6417 - v6425)
   t15 = (v6435 + v6427)
   t16 = (v6264 - v6425)
   t17 = (v6465 + v6457)
   t18 = (v6536 - v6538)
   t19 = (v6560 - v6552)
   t20 = (v6592 - v6552)
   t21 = (v6009 - v6650)
   t22 = (v6652 + v5924)
   t23 = (v5914 - v6650)
   t24 = (v7190 * v7188)
   t25 = (v7196 >> 0x20)
   t26 = (v7205 >> 0x3c)
   t27 = (v7198 >> (zext<64>(extract<7:0>(v7207)) & 0x3f))
   t28 = (v7214 ^ v7192)
   t29 = (v7221 * v7188)
   t30 = (v7228 ^ v7186)
   t31 = (v7239 * v7232)
   t32 = (v7245 ^ v7241)
   t33 = (v7232 * v7262)
   t34 = (v7268 ^ v7264)
   t35 = (v7287 * v7184)
   t36 = extract<127:64>((zext<?>(v7287) * 0xbc7acd0))
   t37 = extract<63:0>(bvudiv(concat(v7290, v7289), 0x0))
   t38 = extract<63:0>(bvurem(concat(v7290, v7289), 0x0))
   t39 = extract<63:56>(v2059)
   t40 = extract<55:48>(v2059)
   t41 = extract<47:40>(v2059)
   t42 = extract<39:32>(v2059)
   t43 = extract<31:24>(v2059)
   t44 = extract<23:16>(v2059)
   t45 = extract<15:8>(v2059)
   t46 = extract<63:56>(v2050)
   t47 = extract<55:48>(v2050)
   t48 = extract<47:40>(v2050)
   t49 = extract<39:32>(v2050)
   t50 = extract<31:24>(v2050)
   t51 = extract<23:16>(v2050)
   t52 = extract<15:8>(v2050)
   t53 = extract<63:56>(v2056)
   t54 = extract<55:48>(v2056)
   t55 = extract<47:40>(v2056)
   t56 = extract<39:32>(v2056)
   t57 = extract<31:24>(v2056)
   t58 = extract<23:16>(v2056)
   t59 = extract<15:8>(v2056)
   t60 = extract<63:56>(v2048)
   t61 = extract<55:48>(v2048)
   t62 = extract<47:40>(v2048)
   t63 = extract<39:32>(v2048)
   t64 = extract<31:24>(v2048)
   t65 = extract<23:16>(v2048)
   t66 = extract<15:8>(v2048)
   t67 = extract<63:56>(v2049)
   t68 = extract<55:48>(v2049)
   t69 = extract<47:40>(v2049)
   t70 = extract<39:32>(v2049)
   t71 = extract<31:24>(v2049)
   t72 = extract<23:16>(v2049)
   t73 = extract<15:8>(v2049)
   t74 = extract<63:56>(v2055)
   t75 = extract<55:48>(v2055)
   t76 = extract<47:40>(v2055)
   t77 = extract<39:32>(v2055)
   t78 = extract<31:24>(v2055)
   t79 = extract<23:16>(v2055)
   t80 = extract<15:8>(v2055)
   t81 = extract<63:56>(v2054)
   t82 = extract<55:48>(v2054)
   t83 = extract<47:40>(v2054)
   t84 = extract<39:32>(v2054)
   t85 = extract<31:24>(v2054)
   t86 = extract<23:16>(v2054)
   t87 = extract<15:8>(v2054)
   t88 = extract<63:56>(v2051)
   t89 = extract<55:48>(v2051)
   t90 = extract<47:40>(v2051)
   t91 = extract<39:32>(v2051)
   t92 = extract<31:24>(v2051)
   t93 = extract<23:16>(v2051)
   t94 = extract<15:8>(v2051)
   t95 = extract<63:56>(v2247)
   t96 = extract<55:48>(v2247)
   t97 = extract<47:40>(v2247)
   t98 = extract<39:32>(v2247)
   t99 = extract<31:24>(v2247)
  t100 = extract<23:16>(v2247)
  t101 = extract<15:8>(v2247)
  t102 = extract<63:56>(v2058)
  t103 = extract<55:48>(v2058)
  t104 = extract<47:40>(v2058)
  t105 = extract<39:32>(v2058)
  t106 = extract<31:24>(v2058)
  t107 = extract<23:16>(v2058)
  t108 = extract<15:8>(v2058)
  t109 = extract<63:56>(v2053)
  t110 = extract<55:48>(v2053)
  t111 = extract<47:40>(v2053)
  t112 = extract<39:32>(v2053)
  t113 = extract<31:24>(v2053)
  t114 = extract<23:16>(v2053)
  t115 = extract<15:8>(v2053)
  t116 = extract<63:56>(v2057)
  t117 = extract<55:48>(v2057)
  t118 = extract<47:40>(v2057)
  t119 = extract<39:32>(v2057)
  t120 = extract<31:24>(v2057)
  t121 = extract<23:16>(v2057)
  t122 = extract<15:8>(v2057)
  t123 = extract<63:56>(v2805)
  t124 = extract<55:48>(v2805)
  t125 = extract<47:40>(v2805)
  t126 = extract<39:32>(v2805)
  t127 = extract<31:24>(v2805)
  t128 = extract<23:16>(v2805)
  t129 = extract<15:8>(v2805)
  t130 = extract<63:56>(v2818)
  t131 = extract<55:48>(v2818)
  t132 = extract<47:40>(v2818)
  t133 = extract<39:32>(v2818)
  t134 = extract<31:24>(v2818)
  t135 = extract<23:16>(v2818)
  t136 = extract<15:8>(v2818)
  t137 = extract<63:56>(v2833)
  t138 = extract<55:48>(v2833)
  t139 = extract<47:40>(v2833)
  t140 = extract<39:32>(v2833)
  t141 = extract<31:24>(v2833)
  t142 = extract<23:16>(v2833)
  t143 = extract<15:8>(v2833)
  t144 = extract<63:56>(v2846)
  t145 = extract<55:48>(v2846)
  t146 = extract<47:40>(v2846)
  t147 = extract<39:32>(v2846)
  t148 = extract<31:24>(v2846)
  t149 = extract<23:16>(v2846)
  t150 = extract<15:8>(v2846)
  t151 = extract<63:56>(v2894)
  t152 = extract<55:48>(v2894)
  t153 = extract<47:40>(v2894)
  t154 = extract<39:32>(v2894)
  t155 = extract<31:24>(v2894)
  t156 = extract<23:16>(v2894)
  t157 = extract<15:8>(v2894)
  t158 = extract<63:56>(v2925)
  t159 = extract<55:48>(v2925)
  t160 = extract<47:40>(v2925)
  t161 = extract<39:32>(v2925)
  t162 = extract<31:24>(v2925)
  t163 = extract<23:16>(v2925)
  t164 = extract<15:8>(v2925)
  t165 = extract<63:56>(v2951)
  t166 = extract<55:48>(v2951)
  t167 = extract<47:40>(v2951)
  t168 = extract<39:32>(v2951)
  t169 = extract<31:24>(v2951)
  t170 = extract<23:16>(v2951)
  t171 = extract<15:8>(v2951)
  t172 = extract<63:56>(v2977)
  t173 = extract<55:48>(v2977)
  t174 = extract<47:40>(v2977)
  t175 = extract<39:32>(v2977)
  t176 = extract<31:24>(v2977)
  t177 = extract<23:16>(v2977)
  t178 = extract<15:8>(v2977)
  t179 = extract<63:56>(v2990)
  t180 = extract<55:48>(v2990)
  t181 = extract<47:40>(v2990)
  t182 = extract<39:32>(v2990)
  t183 = extract<31:24>(v2990)
  t184 = extract<23:16>(v2990)
  t185 = extract<15:8>(v2990)
  t186 = extract<63:56>(v2923)
  t187 = extract<55:48>(v2923)
  t188 = extract<47:40>(v2923)
  t189 = extract<39:32>(v2923)
  t190 = extract<31:24>(v2923)
  t191 = extract<23:16>(v2923)
  t192 = extract<15:8>(v2923)
  t193 = extract<63:56>(v3650)
  t194 = extract<55:48>(v3650)
  t195 = extract<47:40>(v3650)
  t196 = extract<39:32>(v3650)
  t197 = extract<31:24>(v3650)
  t198 = extract<23:16>(v3650)
  t199 = extract<15:8>(v3650)
  t200 = extract<63:56>(v6115)
  t201 = extract<55:48>(v6115)
  t202 = extract<47:40>(v6115)
  t203 = extract<39:32>(v6115)
  t204 = extract<31:24>(v6115)
  t205 = extract<23:16>(v6115)
  t206 = extract<15:8>(v6115)
  t207 = extract<63:56>(v6509)
  t208 = extract<55:48>(v6509)
  t209 = extract<47:40>(v6509)
  t210 = extract<39:32>(v6509)
  t211 = extract<31:24>(v6509)
  t212 = extract<23:16>(v6509)
  t213 = extract<15:8>(v6509)
  t214 = extract<63:56>(v6776)
  t215 = extract<55:48>(v6776)
  t216 = extract<47:40>(v6776)
  t217 = extract<39:32>(v6776)
  t218 = extract<31:24>(v6776)
  t219 = extract<23:16>(v6776)
  t220 = extract<15:8>(v6776)
  t221 = extract<63:56>(v7112)
  t222 = extract<55:48>(v7112)
  t223 = extract<47:40>(v7112)
  t224 = extract<39:32>(v7112)
  t225 = extract<31:24>(v7112)
  t226 = extract<23:16>(v7112)
  t227 = extract<15:8>(v7112)
  t228 = extract<63:56>(v7070)
  t229 = extract<55:48>(v7070)
  t230 = extract<47:40>(v7070)
  t231 = extract<39:32>(v7070)
  t232 = extract<31:24>(v7070)
  t233 = extract<23:16>(v7070)
  t234 = extract<15:8>(v7070)
  t235 = extract<63:56>(v7104)
  t236 = extract<55:48>(v7104)
  t237 = extract<47:40>(v7104)
  t238 = extract<39:32>(v7104)
  t239 = extract<31:24>(v7104)
  t240 = extract<23:16>(v7104)
  t241 = extract<15:8>(v7104)
  t242 = (v7098 & v7247)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ae09c9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d1092d: mov rbp, rsp
    rbp = v2770;

    // 0x180d10937: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180d1093f: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180d1094b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180d10954: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x180d10959: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180d10965: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180d10974: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180d109a1: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180d109b0: mov rdx, rax
    rdx = v2896;

    // 0x180d109b3: sub rdx, rsi
    rdx = t1;

    // 0x180d109c1: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x180d109c9: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180d109d5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180d109e1: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180d109fc: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180d10a08: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180d10a17: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180d10a23: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180d10a4f: or rdx, rdi
    rdx = v3024;

    // 0x180d10a6f: mov rsi, rax
    rsi = v2896;

    // 0x180d10a7d: mov rdx, rax
    rdx = v2896;

    // 0x180d10a87: sub rdx, r9
    rdx = t2;

    // 0x180d10ac7: mov rdx, rax
    rdx = v2896;

    // 0x180d10aca: mov r9, r8
    r9 = v2831;

    // 0x180d10ad0: mov rdi, rdx
    rdi = v3210;

    // 0x180d10aea: mov rbx, r9
    rbx = v3208;

    // 0x180d10aed: add rsi, r8
    rsi = v3242;

    // 0x180d10b68: add rsi, r8
    rsi = v3316;

    // 0x180d10bb7: sub r8, r9
    r8 = v3462;

    // 0x180d10bca: mov r14, rbx
    r14 = v3250;

    // 0x180d10bd4: add rsi, r9
    rsi = v3488;

    // 0x180d10bdb: add rsi, r10
    rsi = v3509;

    // 0x180d10beb: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3003;

    // 0x180d10bef: mov r9, rbx
    r9 = v3538;

    // 0x180d10c13: add r9, r10
    r9 = v3562;

    // 0x180d10c24: sub rax, rcx
    rax = t3;

    // 0x180d10c27: mov rsi, r11
    rsi = v2892;

    // 0x180d10c3b: sub rax, rdi
    rax = t4;

    // 0x180d10c48: add r8, rax
    r8 = t5;

    // 0x180d10c4b: mov rsi, qword ptr [rsi + rcx]
    rsi = v3167;

    // 0x180d10c4f: add rdi, rcx
    rdi = t6;

    // 0x180d10c56: add rdi, r8
    rdi = v3638;

    // 0x180d10c7a: mov cl, byte ptr [rbp - 1]
    rcx = t7;

    // 0x180d10c7d: or cl, r13b
    rcx = t7;

    // 0x180d10c83: imul rax, rcx
    rax = v3688;

    // 0x180d10c9b: mov r8, rsi
    r8 = v3636;

    // 0x180d10ca5: mov rcx, r8
    rcx = v3749;

    // 0x180d10cac: mov rdx, r8
    rdx = v3749;

    // 0x180d10cc0: mov r10, rsi
    r10 = v3636;

    // 0x180d10cca: mov rcx, r10
    rcx = v3789;

    // 0x180d10cd1: mov r14, r10
    r14 = v3789;

    // 0x180d10cf3: mov r9, rsi
    r9 = v3636;

    // 0x180d10cfd: mov rcx, r9
    rcx = v3851;

    // 0x180d10d04: mov rax, r9
    rax = v3851;

    // 0x180d10d22: mov r9, rsi
    r9 = v3636;

    // 0x180d10d33: mov rcx, r9
    rcx = v3920;

    // 0x180d10d3a: mov r10, r9
    r10 = v3920;

    // 0x180d10d9a: mov rcx, rsi
    rcx = v4038;

    // 0x180d10da1: mov r14, rsi
    r14 = v4038;

    // 0x180d10ddc: mov r9, rbx
    r9 = v3538;

    // 0x180d10ddf: xor r9, r8
    r9 = v4117;

    // 0x180d10de6: mov rcx, r9
    rcx = v4128;

    // 0x180d10ded: mov rdx, r9
    rdx = v4128;

    // 0x180d10e01: mov r14, rbx
    r14 = v3538;

    // 0x180d10e04: xor r14, r10
    r14 = v4157;

    // 0x180d10e0b: mov rcx, r14
    rcx = v4168;

    // 0x180d10e16: mov r12, r14
    r12 = v4168;

    // 0x180d10e48: mov rsi, rbx
    rsi = v3538;

    // 0x180d10e4b: mov r10, rbx
    r10 = v3538;

    // 0x180d10e4e: xor r10, r8
    r10 = v4246;

    // 0x180d10e55: mov rcx, r10
    rcx = v4259;

    // 0x180d10e5c: mov r14, r10
    r14 = v4259;

    // 0x180d10e95: sub r8, rax
    r8 = v4339;

    // 0x180d10ead: mov r14, rbx
    r14 = v3538;

    // 0x180d10eb0: xor r14, r10
    r14 = v4362;

    // 0x180d10eb7: mov rcx, r14
    rcx = v4373;

    // 0x180d10ebe: mov r12, r14
    r12 = v4373;

    // 0x180d10ef3: mov rdi, r9
    rdi = v4443;

    // 0x180d10f04: mov r10, rbx
    r10 = v3538;

    // 0x180d10f07: xor r10, r9
    r10 = v4463;

    // 0x180d10f0e: mov rcx, r10
    rcx = v4474;

    // 0x180d10f15: mov r11, r10
    r11 = v4474;

    // 0x180d10f29: add r8, rax
    r8 = v4315;

    // 0x180d10f2c: sub r11, r8
    r11 = v4514;

    // 0x180d10f40: add rbx, r8
    rbx = v4521;

    // 0x180d10f4d: mov r8, rsi
    r8 = v4248;

    // 0x180d10f50: xor r8, rdx
    r8 = v4559;

    // 0x180d10f57: mov rcx, r8
    rcx = v4570;

    // 0x180d10f5e: mov r9, r8
    r9 = v4570;

    // 0x180d10f72: mov r11, rsi
    r11 = v4248;

    // 0x180d10f75: xor r11, r10
    r11 = v4599;

    // 0x180d10f7c: mov rcx, r11
    rcx = v4610;

    // 0x180d10f83: mov r14, r11
    r14 = v4610;

    // 0x180d10fb5: mov r10, rsi
    r10 = v4248;

    // 0x180d10fb8: xor r10, rdx
    r10 = v4677;

    // 0x180d10fbf: mov rcx, r10
    rcx = v4688;

    // 0x180d10fc6: mov r11, r10
    r11 = v4688;

    // 0x180d10fea: mov rdx, r15
    rdx = v2859;

    // 0x180d10ff4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3371;

    // 0x180d11005: sub r15, rbx
    r15 = v4768;

    // 0x180d11028: mov r11, rsi
    r11 = v4248;

    // 0x180d1102b: xor r11, r8
    r11 = v4804;

    // 0x180d11032: mov rcx, r11
    rcx = v4815;

    // 0x180d11039: mov r14, r11
    r14 = v4815;

    // 0x180d1106c: mov r11, rsi
    r11 = v4248;

    // 0x180d1106f: xor r11, rdi
    r11 = v4888;

    // 0x180d11076: mov rcx, r11
    rcx = v4899;

    // 0x180d1107d: mov r8, r11
    r8 = v4899;

    // 0x180d1109e: sub r8, rbx
    r8 = v4959;

    // 0x180d110a1: sub r8, r15
    r8 = v4966;

    // 0x180d110ae: mov r11, rsi
    r11 = v4248;

    // 0x180d110b1: xor r11, r9
    r11 = v4982;

    // 0x180d110b8: mov rcx, r11
    rcx = v4993;

    // 0x180d110bf: mov r10, r11
    r10 = v4993;

    // 0x180d110e7: mov r11, rsi
    r11 = v4248;

    // 0x180d110ea: xor r11, r8
    r11 = v5043;

    // 0x180d110f1: mov rcx, r11
    rcx = v5054;

    // 0x180d110f8: mov r9, r11
    r9 = v5054;

    // 0x180d11123: mov r10, rsi
    r10 = v4248;

    // 0x180d11126: xor r10, r8
    r10 = v5110;

    // 0x180d1112d: mov rcx, r10
    rcx = v5121;

    // 0x180d11134: mov r14, r10
    r14 = v5121;

    // 0x180d1115c: mov rax, qword ptr [rbp - 0x18]
    rax = v3440;

    // 0x180d11167: add r8, rbx
    r8 = v4551;

    // 0x180d11174: sub r10, r8
    r10 = v5202;

    // 0x180d11194: mov r12, rsi
    r12 = v4248;

    // 0x180d11197: mov rdx, rsi
    rdx = v4248;

    // 0x180d1119a: xor r12, r14
    r12 = v5238;

    // 0x180d111a1: mov rcx, r12
    rcx = v5251;

    // 0x180d111a8: mov r13, r12
    r13 = v5251;

    // 0x180d111d6: mov rax, qword ptr [rbp - 0x30]
    rax = v3650;

    // 0x180d111e8: mov rax, qword ptr [rbp - 0x28]
    rax = v3719;

    // 0x180d11202: mov r12, rsi
    r12 = v5344;

    // 0x180d1120f: xor rdx, rsi
    rdx = v5353;

    // 0x180d11216: mov rcx, rdx
    rcx = v5362;

    // 0x180d1121d: mov rax, rdx
    rax = v5362;

    // 0x180d11235: mov rcx, rax
    rcx = v5402;

    // 0x180d11238: sub rcx, rbx
    rcx = v5420;

    // 0x180d1123b: sub rcx, r15
    rcx = v5422;

    // 0x180d1123e: sub rcx, rdi
    rcx = v5430;

    // 0x180d11241: sub rcx, r10
    rcx = v5438;

    // 0x180d11251: add r8, qword ptr [rbp - 0x80]
    r8 = v2792;

    // 0x180d11255: add r8, r10
    r8 = v5464;

    // 0x180d11269: mov rbx, r12
    rbx = v5351;

    // 0x180d11270: add rcx, rax
    rcx = v5482;

    // 0x180d11273: mov r8, rcx
    r8 = v5507;

    // 0x180d1127d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2818;

    // 0x180d11281: sub rdx, r14
    rdx = v5528;

    // 0x180d11284: mov r9, qword ptr [rbp - 0x60]
    r9 = v4099;

    // 0x180d11288: mov rax, r9
    rax = v5538;

    // 0x180d1128f: add r14, rax
    r14 = v5542;

    // 0x180d11292: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2925;

    // 0x180d11296: sub rsi, r14
    rsi = v5554;

    // 0x180d11299: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4321;

    // 0x180d112a1: add rax, rsi
    rax = v5566;

    // 0x180d112a4: sub rdx, rax
    rdx = v5530;

    // 0x180d112bf: add rax, r11
    rax = v5592;

    // 0x180d112ca: sub r11, rax
    r11 = v5588;

    // 0x180d112d7: add rax, r11
    rax = v5625;

    // 0x180d112da: mov r15, qword ptr [rbp - 0x58]
    r15 = v4443;

    // 0x180d112e6: sub r11, rax
    r11 = v5617;

    // 0x180d112f3: add rdi, r11
    rdi = v5660;

    // 0x180d112f6: mov rax, qword ptr [rbp - 0xb0]
    rax = v4778;

    // 0x180d11308: sub r11, rdi
    r11 = v5652;

    // 0x180d11315: add rdi, r11
    rdi = v5695;

    // 0x180d11318: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4930;

    // 0x180d1132a: or r12, rax
    r12 = v5670;

    // 0x180d1132d: mov rax, rdx
    rax = v5578;

    // 0x180d11334: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2964;

    // 0x180d11338: sub rdi, r14
    rdi = v5735;

    // 0x180d1133b: sub rdi, rsi
    rdi = v5737;

    // 0x180d1133e: sub rdi, rax
    rdi = v5745;

    // 0x180d11345: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2977;

    // 0x180d11349: sub rcx, r14
    rcx = v5765;

    // 0x180d1134c: sub rcx, rsi
    rcx = v5767;

    // 0x180d1134f: sub rcx, rax
    rcx = v5775;

    // 0x180d11352: sub rcx, rdi
    rcx = v5783;

    // 0x180d11355: add rdi, rax
    rdi = v5731;

    // 0x180d11358: add rsi, r14
    rsi = v5546;

    // 0x180d1135b: mov rax, rdx
    rax = v5578;

    // 0x180d1135e: sub rax, rdi
    rax = v5815;

    // 0x180d11361: add rsi, rdi
    rsi = v5799;

    // 0x180d11364: mov r10, qword ptr [rbp - 0x10]
    r10 = v5212;

    // 0x180d1136c: sub rax, rcx
    rax = v5817;

    // 0x180d1136f: add rsi, rcx
    rsi = v5835;

    // 0x180d11376: add rsi, rax
    rsi = v5855;

    // 0x180d11379: mov rax, qword ptr [rbp - 0x20]
    rax = v2673;

    // 0x180d1138e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2859;

    // 0x180d113a2: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2938;

    // 0x180d113b9: mov r14, rax
    r14 = v5924;

    // 0x180d113e7: mov rbx, r9
    rbx = v5538;

    // 0x180d113ea: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2833;

    // 0x180d113f1: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2990;

    // 0x180d113f8: sub rcx, rsi
    rcx = t8;

    // 0x180d1140f: mov r15, r9
    r15 = v6009;

    // 0x180d11412: sub r15, rsi
    r15 = t9;

    // 0x180d11415: add r15, r14
    r15 = t10;

    // 0x180d11418: sub r15, rax
    r15 = v6027;

    // 0x180d1141f: mov r14, r8
    r14 = v5914;

    // 0x180d11422: sub r14, rsi
    r14 = t11;

    // 0x180d11425: sub r14, rax
    r14 = v6049;

    // 0x180d11428: add rax, r15
    rax = v6043;

    // 0x180d1142b: sub r14, r15
    r14 = v6057;

    // 0x180d1142e: lea r15, [rax + rsi]
    r15 = v5986;

    // 0x180d11432: sub rcx, rax
    rcx = v5988;

    // 0x180d11439: add r15, r14
    r15 = v6081;

    // 0x180d1143c: sub rcx, r14
    rcx = v6083;

    // 0x180d11444: add rcx, r15
    rcx = v6095;

    // 0x180d11447: mov rax, qword ptr [rbp - 0x20]
    rax = v2673;

    // 0x180d1144f: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2846;

    // 0x180d11456: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3262;

    // 0x180d1145d: sub rcx, r10
    rcx = t12;

    // 0x180d1146a: add rcx, r14
    rcx = t13;

    // 0x180d1146d: mov rax, rbx
    rax = v5982;

    // 0x180d11474: add r10, rax
    r10 = v6138;

    // 0x180d11477: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5325;

    // 0x180d11486: sub rcx, rax
    rcx = v6150;

    // 0x180d11489: sub rcx, rbx
    rcx = v6194;

    // 0x180d1148c: mov r14, rcx
    r14 = v6202;

    // 0x180d1148f: mov rsi, rcx
    rsi = v6202;

    // 0x180d11497: mov rcx, rdx
    rcx = v5904;

    // 0x180d1149a: mov r15, rdx
    r15 = v5904;

    // 0x180d114a3: sub r15, rbx
    r15 = v6230;

    // 0x180d114a6: sub r15, r14
    r15 = v6238;

    // 0x180d114b9: mov r15, rdi
    r15 = v6264;

    // 0x180d114c3: sub r15, rbx
    r15 = v6274;

    // 0x180d114c6: sub r15, r14
    r15 = v6286;

    // 0x180d114c9: sub r15, rdx
    r15 = v6294;

    // 0x180d114d9: add rax, qword ptr [rbp - 0xd8]
    rax = v3282;

    // 0x180d114e0: add rax, rbx
    rax = v6320;

    // 0x180d114e3: sub rsi, r14
    rsi = v6212;

    // 0x180d114e6: add rax, r14
    rax = v6328;

    // 0x180d114e9: sub rsi, rdx
    rsi = v6336;

    // 0x180d114ec: add rax, rdx
    rax = v6344;

    // 0x180d114ef: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5212;

    // 0x180d114f7: sub rsi, rcx
    rsi = v6352;

    // 0x180d114fa: add rax, rcx
    rax = v6360;

    // 0x180d114fd: mov r10, qword ptr [rbp - 0x18]
    r10 = v5351;

    // 0x180d11505: add rax, rsi
    rax = v6382;

    // 0x180d11508: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2673;

    // 0x180d11517: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2923;

    // 0x180d1151e: sub r13, rdx
    r13 = t14;

    // 0x180d1152b: add rax, r13
    rax = t15;

    // 0x180d11532: sub rdi, rdx
    rdi = t16;

    // 0x180d11535: sub rdi, rax
    rdi = v6449;

    // 0x180d11542: add rcx, rdi
    rcx = t17;

    // 0x180d11549: add rcx, rax
    rcx = v6445;

    // 0x180d1154c: add rdx, rcx
    rdx = v6425;

    // 0x180d11556: mov r13, r10
    r13 = v6390;

    // 0x180d11559: add rcx, rdx
    rcx = v6487;

    // 0x180d1156d: mov rax, qword ptr [rbp - 0x60]
    rax = v4099;

    // 0x180d11575: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2951;

    // 0x180d1157c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3636;

    // 0x180d11583: sub rdx, rsi
    rdx = t18;

    // 0x180d1158a: add rsi, rax
    rsi = v6538;

    // 0x180d1158d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2977;

    // 0x180d11591: sub rdi, rsi
    rdi = t19;

    // 0x180d11594: mov r15, qword ptr [rbp - 0x50]
    r15 = v4321;

    // 0x180d1159c: add rax, rdi
    rax = v6572;

    // 0x180d1159f: sub rdx, rax
    rdx = v6540;

    // 0x180d115a2: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2805;

    // 0x180d115a9: sub rcx, rsi
    rcx = t20;

    // 0x180d115ac: sub rcx, rdi
    rcx = v6594;

    // 0x180d115af: add rdi, rsi
    rdi = v6552;

    // 0x180d115b2: mov rax, rdx
    rax = v6584;

    // 0x180d115b5: mov r14, qword ptr [rbp - 0x58]
    r14 = v4443;

    // 0x180d115bd: sub rcx, rax
    rcx = v6602;

    // 0x180d115c0: sub rdx, rax
    rdx = v6584;

    // 0x180d115c3: add rdi, rax
    rdi = v6610;

    // 0x180d115c6: mov rax, qword ptr [rbp - 0x118]
    rax = v2894;

    // 0x180d115cd: sub r9, rax
    r9 = t21;

    // 0x180d115d0: add r9, qword ptr [rbp - 0x48]
    r9 = t22;

    // 0x180d115d8: mov r10, r12
    r10 = v5722;

    // 0x180d115db: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5212;

    // 0x180d115df: or r10, rsi
    r10 = v6674;

    // 0x180d115e6: sub rdx, rcx
    rdx = v6634;

    // 0x180d115e9: add rdi, rcx
    rdi = v6642;

    // 0x180d115f0: add rdi, rdx
    rdi = v6695;

    // 0x180d115f3: mov r12, qword ptr [rbp - 0x20]
    r12 = v2673;

    // 0x180d115ff: sub r8, rax
    r8 = t23;

    // 0x180d11602: sub r8, r9
    r8 = v6728;

    // 0x180d11609: add r8, r9
    r8 = v6668;

    // 0x180d1160c: add rax, r8
    rax = v6650;

    // 0x180d11616: add r8, rax
    r8 = v6756;

    // 0x180d11621: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3003;

    // 0x180d11639: or r15, r14
    r15 = v6620;

    // 0x180d1163c: or r15, r13
    r15 = v6507;

    // 0x180d1163f: or r15, r10
    r15 = v6676;

    // 0x180d11646: add r15, qword ptr [rbp - 0x108]
    r15 = v3167;

    // 0x180d11655: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3985;

    // 0x180d1165c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5402;

    // 0x180d11674: mov rdx, rcx
    rdx = v6881;

    // 0x180d11688: add rcx, rax
    rcx = v6893;

    // 0x180d11693: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5707;

    // 0x180d1169a: sub r11, rdx
    r11 = v5687;

    // 0x180d116a7: add rax, r11
    rax = v6934;

    // 0x180d116ae: sub r11, rax
    r11 = v6926;

    // 0x180d116bb: add rcx, r11
    rcx = v6956;

    // 0x180d116c2: add rbx, qword ptr [rbp - 0xd0]
    rbx = v3250;

    // 0x180d116c9: add rbx, qword ptr [rbp - 0x40]
    rbx = v6970;

    // 0x180d116cd: add rbx, qword ptr [rbp - 0x38]
    rbx = v6978;

    // 0x180d116d1: add rbx, qword ptr [rbp - 0x98]
    rbx = v6986;

    // 0x180d116d8: add rbx, rdx
    rbx = v6994;

    // 0x180d116db: add rbx, rax
    rbx = v7002;

    // 0x180d116de: add rbx, rcx
    rbx = v7010;

    // 0x180d116fc: pop rbp
    rbp = v2057;

    // 0x1803dc2a9: mov rsp, r12
    rsp = v6715;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5859;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6115;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6396;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6509;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6707;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6776;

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
    rax = v6840;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7086;

    // 0x18014a178: mov rax, rcx
    rax = v7084;

    // 0x18014a185: mov rsi, rcx
    rsi = v7084;

    // 0x18014a188: imul rsi, r11
    rsi = t24;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7192;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t25;

    // 0x18014a193: mov rcx, rsi
    rcx = v7192;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t26;

    // 0x18014a19a: shr rdx, cl
    rdx = t27;

    // 0x18014a19d: xor rdx, rsi
    rdx = t28;

    // 0x18014a1a0: imul rdx, r11
    rdx = t29;

    // 0x18014a1a4: xor rdx, rax
    rdx = t30;

    // 0x18014a1b1: imul rax, rdx
    rax = t31;

    // 0x18014a1bf: xor rcx, rax
    rcx = t32;

    // 0x18014a1d1: imul rdx, rax
    rdx = t33;

    // 0x18014a1df: xor rsi, rdx
    rsi = t34;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7247;

    // 0x18014a1ea: mov rax, r11
    rax = v7277;

    // 0x18014a1ed: mul r10
    rax = t35;
    rdx = t36;

    // 0x18014a1f0: div r8
    rax = t37;
    rdx = t38;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t39;
    *(uint8_t*)0x7fff001fee4e = t40;
    *(uint8_t*)0x7fff001fee4d = t41;
    *(uint8_t*)0x7fff001fee4c = t42;
    *(uint8_t*)0x7fff001fee4b = t43;
    *(uint8_t*)0x7fff001fee4a = t44;
    *(uint8_t*)0x7fff001fee49 = t45;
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
    *(uint8_t*)0x7fff001fee7f = t46;
    *(uint8_t*)0x7fff001fee7e = t47;
    *(uint8_t*)0x7fff001fee7d = t48;
    *(uint8_t*)0x7fff001fee7c = t49;
    *(uint8_t*)0x7fff001fee7b = t50;
    *(uint8_t*)0x7fff001fee7a = t51;
    *(uint8_t*)0x7fff001fee79 = t52;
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
    *(uint8_t*)0x7fff001fee27 = t53;
    *(uint8_t*)0x7fff001fee26 = t54;
    *(uint8_t*)0x7fff001fee25 = t55;
    *(uint8_t*)0x7fff001fee24 = t56;
    *(uint8_t*)0x7fff001fee23 = t57;
    *(uint8_t*)0x7fff001fee22 = t58;
    *(uint8_t*)0x7fff001fee21 = t59;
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
    *(uint8_t*)0x7fff001feebf = t60;
    *(uint8_t*)0x7fff001feebe = t61;
    *(uint8_t*)0x7fff001feebd = t62;
    *(uint8_t*)0x7fff001feebc = t63;
    *(uint8_t*)0x7fff001feebb = t64;
    *(uint8_t*)0x7fff001feeba = t65;
    *(uint8_t*)0x7fff001feeb9 = t66;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t67;
    *(uint8_t*)0x7fff001feec6 = t68;
    *(uint8_t*)0x7fff001feec5 = t69;
    *(uint8_t*)0x7fff001feec4 = t70;
    *(uint8_t*)0x7fff001feec3 = t71;
    *(uint8_t*)0x7fff001feec2 = t72;
    *(uint8_t*)0x7fff001feec1 = t73;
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
    *(uint8_t*)0x7fff001feee7 = t74;
    *(uint8_t*)0x7fff001feee6 = t75;
    *(uint8_t*)0x7fff001feee5 = t76;
    *(uint8_t*)0x7fff001feee4 = t77;
    *(uint8_t*)0x7fff001feee3 = t78;
    *(uint8_t*)0x7fff001feee2 = t79;
    *(uint8_t*)0x7fff001feee1 = t80;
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
    *(uint8_t*)0x7fff001feeff = t81;
    *(uint8_t*)0x7fff001feefe = t82;
    *(uint8_t*)0x7fff001feefd = t83;
    *(uint8_t*)0x7fff001feefc = t84;
    *(uint8_t*)0x7fff001feefb = t85;
    *(uint8_t*)0x7fff001feefa = t86;
    *(uint8_t*)0x7fff001feef9 = t87;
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
    *(uint8_t*)0x7fff001fef0f = t88;
    *(uint8_t*)0x7fff001fef0e = t89;
    *(uint8_t*)0x7fff001fef0d = t90;
    *(uint8_t*)0x7fff001fef0c = t91;
    *(uint8_t*)0x7fff001fef0b = t92;
    *(uint8_t*)0x7fff001fef0a = t93;
    *(uint8_t*)0x7fff001fef09 = t94;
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
    *(uint8_t*)0x7fff001fef37 = t95;
    *(uint8_t*)0x7fff001fef36 = t96;
    *(uint8_t*)0x7fff001fef35 = t97;
    *(uint8_t*)0x7fff001fef34 = t98;
    *(uint8_t*)0x7fff001fef33 = t99;
    *(uint8_t*)0x7fff001fef32 = t100;
    *(uint8_t*)0x7fff001fef31 = t101;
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
    *(uint8_t*)0x7fff001fef67 = t102;
    *(uint8_t*)0x7fff001fef66 = t103;
    *(uint8_t*)0x7fff001fef65 = t104;
    *(uint8_t*)0x7fff001fef64 = t105;
    *(uint8_t*)0x7fff001fef63 = t106;
    *(uint8_t*)0x7fff001fef62 = t107;
    *(uint8_t*)0x7fff001fef61 = t108;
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
    *(uint8_t*)0x7fff001fef7f = t109;
    *(uint8_t*)0x7fff001fef7e = t110;
    *(uint8_t*)0x7fff001fef7d = t111;
    *(uint8_t*)0x7fff001fef7c = t112;
    *(uint8_t*)0x7fff001fef7b = t113;
    *(uint8_t*)0x7fff001fef7a = t114;
    *(uint8_t*)0x7fff001fef79 = t115;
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
    *(uint8_t*)0x7fff001fefbf = t116;
    *(uint8_t*)0x7fff001fefbe = t117;
    *(uint8_t*)0x7fff001fefbd = t118;
    *(uint8_t*)0x7fff001fefbc = t119;
    *(uint8_t*)0x7fff001fefbb = t120;
    *(uint8_t*)0x7fff001fefba = t121;
    *(uint8_t*)0x7fff001fefb9 = t122;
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

    // 0x1803fe61c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ae09da: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ae09eb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d1092c: push rbp
    *(uint8_t*)0x7fff001fee37 = t116;
    *(uint8_t*)0x7fff001fee36 = t117;
    *(uint8_t*)0x7fff001fee35 = t118;
    *(uint8_t*)0x7fff001fee34 = t119;
    *(uint8_t*)0x7fff001fee33 = t120;
    *(uint8_t*)0x7fff001fee32 = t121;
    *(uint8_t*)0x7fff001fee31 = t122;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d1093b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x21;
    *(uint8_t*)0x7fff001fedb6 = 0x44;
    *(uint8_t*)0x7fff001fedb5 = 0xba;
    *(uint8_t*)0x7fff001fedb4 = 0x4b;
    *(uint8_t*)0x7fff001fedb3 = 0xa2;
    *(uint8_t*)0x7fff001fedb2 = 0x92;
    *(uint8_t*)0x7fff001fedb1 = 0xa7;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x180d10944: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t123;
    *(uint8_t*)0x7fff001fed16 = t124;
    *(uint8_t*)0x7fff001fed15 = t125;
    *(uint8_t*)0x7fff001fed14 = t126;
    *(uint8_t*)0x7fff001fed13 = t127;
    *(uint8_t*)0x7fff001fed12 = t128;
    *(uint8_t*)0x7fff001fed11 = t129;
    *(uint64_t*)0x7fff001fed10 = v2805;

    // 0x180d10950: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t130;
    *(uint8_t*)0x7fff001fedf6 = t131;
    *(uint8_t*)0x7fff001fedf5 = t132;
    *(uint8_t*)0x7fff001fedf4 = t133;
    *(uint8_t*)0x7fff001fedf3 = t134;
    *(uint8_t*)0x7fff001fedf2 = t135;
    *(uint8_t*)0x7fff001fedf1 = t136;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x180d1095e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t137;
    *(uint8_t*)0x7fff001fed46 = t138;
    *(uint8_t*)0x7fff001fed45 = t139;
    *(uint8_t*)0x7fff001fed44 = t140;
    *(uint8_t*)0x7fff001fed43 = t141;
    *(uint8_t*)0x7fff001fed42 = t142;
    *(uint8_t*)0x7fff001fed41 = t143;
    *(uint64_t*)0x7fff001fed40 = v2833;

    // 0x180d1096d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t144;
    *(uint8_t*)0x7fff001fed3e = t145;
    *(uint8_t*)0x7fff001fed3d = t146;
    *(uint8_t*)0x7fff001fed3c = t147;
    *(uint8_t*)0x7fff001fed3b = t148;
    *(uint8_t*)0x7fff001fed3a = t149;
    *(uint8_t*)0x7fff001fed39 = t150;
    *(uint64_t*)0x7fff001fed38 = v2846;

    // 0x180d10986: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf37893ec11893405;

    // 0x180d10989: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180d1099a: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf37893ec11893406;

    // 0x180d109b6: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t151;
    *(uint8_t*)0x7fff001fed1e = t152;
    *(uint8_t*)0x7fff001fed1d = t153;
    *(uint8_t*)0x7fff001fed1c = t154;
    *(uint8_t*)0x7fff001fed1b = t155;
    *(uint8_t*)0x7fff001fed1a = t156;
    *(uint8_t*)0x7fff001fed19 = t157;
    *(uint64_t*)0x7fff001fed18 = v2894;

    // 0x180d109d1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t158;
    *(uint8_t*)0x7fff001fedfe = t159;
    *(uint8_t*)0x7fff001fedfd = t160;
    *(uint8_t*)0x7fff001fedfc = t161;
    *(uint8_t*)0x7fff001fedfb = t162;
    *(uint8_t*)0x7fff001fedfa = t163;
    *(uint8_t*)0x7fff001fedf9 = t164;
    *(uint64_t*)0x7fff001fedf8 = v2925;

    // 0x180d109dd: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2938;

    // 0x180d109e9: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t165;
    *(uint8_t*)0x7fff001fed26 = t166;
    *(uint8_t*)0x7fff001fed25 = t167;
    *(uint8_t*)0x7fff001fed24 = t168;
    *(uint8_t*)0x7fff001fed23 = t169;
    *(uint8_t*)0x7fff001fed22 = t170;
    *(uint8_t*)0x7fff001fed21 = t171;
    *(uint64_t*)0x7fff001fed20 = v2951;

    // 0x180d109f8: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2964;

    // 0x180d10a04: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t172;
    *(uint8_t*)0x7fff001fedbe = t173;
    *(uint8_t*)0x7fff001fedbd = t174;
    *(uint8_t*)0x7fff001fedbc = t175;
    *(uint8_t*)0x7fff001fedbb = t176;
    *(uint8_t*)0x7fff001fedba = t177;
    *(uint8_t*)0x7fff001fedb9 = t178;
    *(uint64_t*)0x7fff001fedb8 = v2977;

    // 0x180d10a10: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t179;
    *(uint8_t*)0x7fff001fed56 = t180;
    *(uint8_t*)0x7fff001fed55 = t181;
    *(uint8_t*)0x7fff001fed54 = t182;
    *(uint8_t*)0x7fff001fed53 = t183;
    *(uint8_t*)0x7fff001fed52 = t184;
    *(uint8_t*)0x7fff001fed51 = t185;
    *(uint64_t*)0x7fff001fed50 = v2990;

    // 0x180d10a1f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3003;

    // 0x180d10a44: cmp rdi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d10a79: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xc;
    *(uint64_t*)0x18 = v3087;

    // 0x180d10a80: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t186;
    *(uint8_t*)0x7fff001fed4e = t187;
    *(uint8_t*)0x7fff001fed4d = t188;
    *(uint8_t*)0x7fff001fed4c = t189;
    *(uint8_t*)0x7fff001fed4b = t190;
    *(uint8_t*)0x7fff001fed4a = t191;
    *(uint8_t*)0x7fff001fed49 = t192;
    *(uint64_t*)0x7fff001fed48 = v2923;

    // 0x180d10a9b: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xce;
    *(uint8_t*)0x7fff001fed36 = 0xc2;
    *(uint8_t*)0x7fff001fed35 = 0x8a;
    *(uint8_t*)0x7fff001fed34 = 0x45;
    *(uint8_t*)0x7fff001fed33 = 0xcd;
    *(uint8_t*)0x7fff001fed32 = 0x41;
    *(uint8_t*)0x7fff001fed31 = 0xcb;
    *(uint64_t*)0x7fff001fed30 = v3147;

    // 0x180d10aaf: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x94;
    *(uint8_t*)0x7fff001fed2e = 0x15;
    *(uint8_t*)0x7fff001fed2d = 0xec;
    *(uint8_t*)0x7fff001fed2c = 0x1b;
    *(uint8_t*)0x7fff001fed2b = 0xe5;
    *(uint8_t*)0x7fff001fed2a = 0xf4;
    *(uint8_t*)0x7fff001fed29 = 0x67;
    *(uint64_t*)0x7fff001fed28 = v3167;

    // 0x180d10ab6: mov qword ptr [rdx + r9], rsi
    *(uint8_t*)0x7 = 0x94;
    *(uint8_t*)0x6 = 0x15;
    *(uint8_t*)0x5 = 0xec;
    *(uint8_t*)0x4 = 0x1b;
    *(uint8_t*)0x3 = 0xe5;
    *(uint8_t*)0x2 = 0xf4;
    *(uint8_t*)0x1 = 0x67;
    *(uint64_t*)0x0 = v3167;

    // 0x180d10afd: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x61;
    *(uint8_t*)0x7fff001fed6e = 0x9;
    *(uint8_t*)0x7fff001fed6d = 0xb1;
    *(uint8_t*)0x7fff001fed6c = 0x7c;
    *(uint8_t*)0x7fff001fed6b = 0xbc;
    *(uint8_t*)0x7fff001fed6a = 0x8d;
    *(uint8_t*)0x7fff001fed69 = 0x32;
    *(uint64_t*)0x7fff001fed68 = v3262;

    // 0x180d10b11: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0xb;
    *(uint8_t*)0x7fff001fed5a = 0xc7;
    *(uint8_t*)0x7fff001fed59 = 0xac;
    *(uint64_t*)0x7fff001fed58 = v3282;

    // 0x180d10b22: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x180320a3f = 0x0;
    *(uint8_t*)0x180320a3e = 0x0;
    *(uint8_t*)0x180320a3d = 0x0;
    *(uint8_t*)0x180320a3c = 0x0;
    *(uint8_t*)0x180320a3b = 0xb;
    *(uint8_t*)0x180320a3a = 0xc7;
    *(uint8_t*)0x180320a39 = 0xac;
    *(uint64_t*)0x180320a38 = v3282;

    // 0x180d10b61: cmp r15, r9
    *(bytes<0>*)<sym> = 0xb6ef02d3310c982e;

    // 0x180d10b8c: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3371;

    // 0x180d10b9c: cmp r15, r8
    *(bytes<0>*)<sym> = 0x654614a7b365859c;

    // 0x180d10ba3: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3440;

    // 0x180d10bcd: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v3250;

    // 0x180d10c20: mov qword ptr [r8 + rsi], r9
    *(uint8_t*)0x180320a47 = 0x0;
    *(uint8_t*)0x180320a46 = 0x0;
    *(uint8_t*)0x180320a45 = 0x0;
    *(uint8_t*)0x180320a44 = 0x0;
    *(uint8_t*)0x180320a43 = 0x6a;
    *(uint8_t*)0x180320a42 = 0xaf;
    *(uint8_t*)0x180320a41 = 0x0;
    *(uint64_t*)0x180320a40 = v3574;

    // 0x180d10c59: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t193;
    *(uint8_t*)0x7fff001fee06 = t194;
    *(uint8_t*)0x7fff001fee05 = t195;
    *(uint8_t*)0x7fff001fee04 = t196;
    *(uint8_t*)0x7fff001fee03 = t197;
    *(uint8_t*)0x7fff001fee02 = t198;
    *(uint8_t*)0x7fff001fee01 = t199;
    *(uint64_t*)0x7fff001fee00 = v3650;

    // 0x180d10c8d: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3719;

    // 0x180d10d25: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x94;
    *(uint8_t*)0x7fff001fed7e = 0x15;
    *(uint8_t*)0x7fff001fed7d = 0xec;
    *(uint8_t*)0x7fff001fed7c = 0x1b;
    *(uint8_t*)0x7fff001fed7b = 0xe5;
    *(uint8_t*)0x7fff001fed7a = 0xf4;
    *(uint8_t*)0x7fff001fed79 = 0x67;
    *(uint64_t*)0x7fff001fed78 = v3636;

    // 0x180d10d6b: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0xbd;
    *(uint8_t*)0x7fff001fed76 = 0x26;
    *(uint8_t*)0x7fff001fed75 = 0x9b;
    *(uint8_t*)0x7fff001fed74 = 0x95;
    *(uint8_t*)0x7fff001fed73 = 0x82;
    *(uint8_t*)0x7fff001fed72 = 0x99;
    *(uint8_t*)0x7fff001fed71 = 0x11;
    *(uint64_t*)0x7fff001fed70 = v3985;

    // 0x180d10dbf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4756eec71e174a5f;

    // 0x180d10dce: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4099;

    // 0x180d10e12: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v2673;

    // 0x180d10e87: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4321;

    // 0x180d10edf: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa6035e7e5f9aa362;

    // 0x180d10ef6: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4443;

    // 0x180d10fed: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x2b;
    *(uint8_t*)0x7fff001fed8e = 0x85;
    *(uint8_t*)0x7fff001fed8d = 0x4e;
    *(uint8_t*)0x7fff001fed8c = 0x3a;
    *(uint8_t*)0x7fff001fed8b = 0xdc;
    *(uint8_t*)0x7fff001fed8a = 0x8a;
    *(uint8_t*)0x7fff001fed89 = 0x52;
    *(uint64_t*)0x7fff001fed88 = v2859;

    // 0x180d1100c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4778;

    // 0x180d1105c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x18e8a9c6a37fa66f;

    // 0x180d1108d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4930;

    // 0x180d1117b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5212;

    // 0x180d111c9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x23ea6eb15728c6ef;

    // 0x180d111ef: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5325;

    // 0x180d11231: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xee;
    *(uint8_t*)0x7fff001fee06 = 0xa9;
    *(uint8_t*)0x7fff001fee05 = 0xaa;
    *(uint8_t*)0x7fff001fee04 = 0xe6;
    *(uint8_t*)0x7fff001fee03 = 0x68;
    *(uint8_t*)0x7fff001fee02 = 0xc1;
    *(uint8_t*)0x7fff001fee01 = 0x4e;
    *(uint64_t*)0x7fff001fee00 = v5402;

    // 0x180d1126c: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5351;

    // 0x180d11276: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x54;
    *(uint8_t*)0x7fff001feda6 = 0xe9;
    *(uint8_t*)0x7fff001feda5 = 0x76;
    *(uint8_t*)0x7fff001feda4 = 0x49;
    *(uint8_t*)0x7fff001feda3 = 0xeb;
    *(uint8_t*)0x7fff001feda2 = 0x1c;
    *(uint8_t*)0x7fff001feda1 = 0xb5;
    *(uint64_t*)0x7fff001feda0 = v5507;

    // 0x180d112c6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5602;

    // 0x180d112e2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5637;

    // 0x180d11301: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5672;

    // 0x180d11323: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5707;

    // 0x180d1137d: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = 0x54;
    *(uint8_t*)0x7fff001fee46 = 0xe9;
    *(uint8_t*)0x7fff001fee45 = 0x76;
    *(uint8_t*)0x7fff001fee44 = 0x49;
    *(uint8_t*)0x7fff001fee43 = 0xeb;
    *(uint8_t*)0x7fff001fee42 = 0x1c;
    *(uint8_t*)0x7fff001fee41 = 0xb5;
    *(uint64_t*)0x7fff001fee40 = v5515;

    // 0x180d11380: mov qword ptr [rax + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v5859;

    // 0x180d113bc: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xcb;
    *(uint8_t*)0x7fff001fedee = 0x26;
    *(uint8_t*)0x7fff001feded = 0x1e;
    *(uint8_t*)0x7fff001fedec = 0xe5;
    *(uint8_t*)0x7fff001fedeb = 0x4b;
    *(uint8_t*)0x7fff001fedea = 0x73;
    *(uint8_t*)0x7fff001fede9 = 0x1d;
    *(uint64_t*)0x7fff001fede8 = v5924;

    // 0x180d1144b: mov qword ptr [rax + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t200;
    *(uint8_t*)0x7fff001feebe = t201;
    *(uint8_t*)0x7fff001feebd = t202;
    *(uint8_t*)0x7fff001feebc = t203;
    *(uint8_t*)0x7fff001feebb = t204;
    *(uint8_t*)0x7fff001feeba = t205;
    *(uint8_t*)0x7fff001feeb9 = t206;
    *(uint64_t*)0x7fff001feeb8 = v6115;

    // 0x180d1150c: mov qword ptr [rsi + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0xb;
    *(uint8_t*)0x7fff001feec2 = 0xc7;
    *(uint8_t*)0x7fff001feec1 = 0xac;
    *(uint64_t*)0x7fff001feec0 = v6396;

    // 0x180d1155c: mov qword ptr [rsi + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t207;
    *(uint8_t*)0x7fff001feee6 = t208;
    *(uint8_t*)0x7fff001feee5 = t209;
    *(uint8_t*)0x7fff001feee4 = t210;
    *(uint8_t*)0x7fff001feee3 = t211;
    *(uint8_t*)0x7fff001feee2 = t212;
    *(uint8_t*)0x7fff001feee1 = t213;
    *(uint64_t*)0x7fff001feee0 = v6509;

    // 0x180d115f7: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = 0x94;
    *(uint8_t*)0x7fff001fef0e = 0x15;
    *(uint8_t*)0x7fff001fef0d = 0xec;
    *(uint8_t*)0x7fff001fef0c = 0x1b;
    *(uint8_t*)0x7fff001fef0b = 0xe5;
    *(uint8_t*)0x7fff001fef0a = 0xf4;
    *(uint8_t*)0x7fff001fef09 = 0x67;
    *(uint64_t*)0x7fff001fef08 = v6707;

    // 0x180d11619: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t214;
    *(uint8_t*)0x7fff001fef36 = t215;
    *(uint8_t*)0x7fff001fef35 = t216;
    *(uint8_t*)0x7fff001fef34 = t217;
    *(uint8_t*)0x7fff001fef33 = t218;
    *(uint8_t*)0x7fff001fef32 = t219;
    *(uint8_t*)0x7fff001fef31 = t220;
    *(uint64_t*)0x7fff001fef30 = v6776;

    // 0x180d1164d: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x94;
    *(uint8_t*)0x7fff001fefb6 = 0x15;
    *(uint8_t*)0x7fff001fefb5 = 0xec;
    *(uint8_t*)0x7fff001fefb4 = 0x1b;
    *(uint8_t*)0x7fff001fefb3 = 0xe5;
    *(uint8_t*)0x7fff001fefb2 = 0xf4;
    *(uint8_t*)0x7fff001fefb1 = 0x67;
    *(uint64_t*)0x7fff001fefb0 = v6840;

    // 0x180d1168b: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xa1;
    *(uint8_t*)0x7fff001fefde = 0x20;
    *(uint8_t*)0x7fff001fefdd = 0xd7;
    *(uint8_t*)0x7fff001fefdc = 0xc3;
    *(uint8_t*)0x7fff001fefdb = 0xdb;
    *(uint8_t*)0x7fff001fefda = 0x5d;
    *(uint8_t*)0x7fff001fefd9 = 0xd3;
    *(uint64_t*)0x7fff001fefd8 = v6905;

    // 0x1803dc2ac: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xc2;
    *(uint64_t*)0x7fff001fee38 = 0x1803dc2b1;

    // 0x1803dc2b9: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xc2;
    *(uint64_t*)0x7fff001feff8 = 0x1803dc2be;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t221;
    *(uint8_t*)0x7fff001feff6 = t222;
    *(uint8_t*)0x7fff001feff5 = t223;
    *(uint8_t*)0x7fff001feff4 = t224;
    *(uint8_t*)0x7fff001feff3 = t225;
    *(uint8_t*)0x7fff001feff2 = t226;
    *(uint8_t*)0x7fff001feff1 = t227;
    *(uint64_t*)0x7fff001feff0 = v7112;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t228;
    *(uint8_t*)0x7fff001fefee = t229;
    *(uint8_t*)0x7fff001fefed = t230;
    *(uint8_t*)0x7fff001fefec = t231;
    *(uint8_t*)0x7fff001fefeb = t232;
    *(uint8_t*)0x7fff001fefea = t233;
    *(uint8_t*)0x7fff001fefe9 = t234;
    *(uint64_t*)0x7fff001fefe8 = v7070;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t235;
    *(uint8_t*)0x7fff001fefe6 = t236;
    *(uint8_t*)0x7fff001fefe5 = t237;
    *(uint8_t*)0x7fff001fefe4 = t238;
    *(uint8_t*)0x7fff001fefe3 = t239;
    *(uint8_t*)0x7fff001fefe2 = t240;
    *(uint8_t*)0x7fff001fefe1 = t241;
    *(uint64_t*)0x7fff001fefe0 = v7104;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7098;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t242;
```
