# Devirtualized pseudocode — chain adll_18221feca

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221feca` |
| seed | `0xb66c1f81746ddae2` |
| insns_emulated | `1073` |
| expected_insns | `982` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 962 |
| raw mem_writes | 1144 |
| stmts after lifting | 2106 |
| constant-only writes before fold | 1377 |
| constant-only writes after fold  | 1377 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 673 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xd1464f094c30babf
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2824 - v2818)
    t2 = (v3634 - v3636)
    t3 = (v4225 - v4227)
    t4 = (v4229 - v4254)
    t5 = (v4269 + v4261)
    t6 = (v4254 + v4227)
    t7 = (v5334 ^ v5330)
    t8 = (v5336 * v5330)
    t9 = (v5347 >> 0x3c)
   t10 = (v5356 >> 0x20)
   t11 = (v5358 >> (zext<64>(extract<7:0>(v5349)) & 0x3f))
   t12 = (v5365 ^ v5343)
   t13 = (v5381 ^ v5379)
   t14 = (v5383 * v5379)
   t15 = (v5394 >> 0x3c)
   t16 = (v5403 >> 0x20)
   t17 = (v5405 >> (zext<64>(extract<7:0>(v5396)) & 0x3f))
   t18 = (v5372 * v5330)
   t19 = (v5412 ^ v5390)
   t20 = (v5423 * v5379)
   t21 = (v5419 ^ v5430)
   t22 = (v5443 ^ v5441)
   t23 = (v5445 * v5441)
   t24 = (v5456 >> 0x3c)
   t25 = (v5465 >> 0x20)
   t26 = (v5467 >> (zext<64>(extract<7:0>(v5458)) & 0x3f))
   t27 = (v5481 ^ v5434)
   t28 = (v5474 ^ v5452)
   t29 = (v5490 * v5441)
   t30 = (v5497 ^ v5430)
   t31 = (v5508 ^ v5501)
   t32 = (v5510 | v5483)
   t33 = concat(0x0, ((v5562 == 1) ? 0x1 : 0x0))
   t34 = (v5575 ^ v5573)
   t35 = (v5577 * v5573)
   t36 = (v5588 >> 0x3c)
   t37 = (v5597 >> 0x20)
   t38 = (v5599 >> (zext<64>(extract<7:0>(v5590)) & 0x3f))
   t39 = (v5606 ^ v5584)
   t40 = (v5613 * v5573)
   t41 = (v5620 ^ v5430)
   t42 = concat(0x0, ((v5646 == 1) ? 0x1 : 0x0))
   t43 = (v5690 ^ v5688)
   t44 = (v5692 * v5688)
   t45 = (v5703 >> 0x3c)
   t46 = (v5712 >> 0x20)
   t47 = (v5714 >> (zext<64>(extract<7:0>(v5705)) & 0x3f))
   t48 = (v5721 ^ v5699)
   t49 = (v5750 * v5688)
   t50 = (v5757 ^ v5430)
   t51 = (v5784 + v5776)
   t52 = (v6344 - v6342)
   t53 = (v6346 - v6335)
   t54 = (v6366 + v6364)
   t55 = (v6504 + v6498)
   t56 = (v6654 - v6342)
   t57 = (v6694 - v6676)
   t58 = (v6658 - v6813)
   t59 = (v6828 + v6820)
   t60 = (v6838 + v6842)
   t61 = (v7026 - v7028)
   t62 = (v7030 + v7038)
   t63 = (v7088 + v7042)
   t64 = (v7221 - v7223)
   t65 = (v7239 - v7237)
   t66 = (v7271 - v7223)
   t67 = extract<63:56>(v2056)
   t68 = extract<55:48>(v2056)
   t69 = extract<47:40>(v2056)
   t70 = extract<39:32>(v2056)
   t71 = extract<31:24>(v2056)
   t72 = extract<23:16>(v2056)
   t73 = extract<15:8>(v2056)
   t74 = extract<63:56>(v2055)
   t75 = extract<55:48>(v2055)
   t76 = extract<47:40>(v2055)
   t77 = extract<39:32>(v2055)
   t78 = extract<31:24>(v2055)
   t79 = extract<23:16>(v2055)
   t80 = extract<15:8>(v2055)
   t81 = extract<63:56>(v2049)
   t82 = extract<55:48>(v2049)
   t83 = extract<47:40>(v2049)
   t84 = extract<39:32>(v2049)
   t85 = extract<31:24>(v2049)
   t86 = extract<23:16>(v2049)
   t87 = extract<15:8>(v2049)
   t88 = extract<63:56>(v2053)
   t89 = extract<55:48>(v2053)
   t90 = extract<47:40>(v2053)
   t91 = extract<39:32>(v2053)
   t92 = extract<31:24>(v2053)
   t93 = extract<23:16>(v2053)
   t94 = extract<15:8>(v2053)
   t95 = extract<63:56>(v2054)
   t96 = extract<55:48>(v2054)
   t97 = extract<47:40>(v2054)
   t98 = extract<39:32>(v2054)
   t99 = extract<31:24>(v2054)
  t100 = extract<23:16>(v2054)
  t101 = extract<15:8>(v2054)
  t102 = extract<63:56>(v2050)
  t103 = extract<55:48>(v2050)
  t104 = extract<47:40>(v2050)
  t105 = extract<39:32>(v2050)
  t106 = extract<31:24>(v2050)
  t107 = extract<23:16>(v2050)
  t108 = extract<15:8>(v2050)
  t109 = extract<63:56>(v2059)
  t110 = extract<55:48>(v2059)
  t111 = extract<47:40>(v2059)
  t112 = extract<39:32>(v2059)
  t113 = extract<31:24>(v2059)
  t114 = extract<23:16>(v2059)
  t115 = extract<15:8>(v2059)
  t116 = extract<63:56>(v2058)
  t117 = extract<55:48>(v2058)
  t118 = extract<47:40>(v2058)
  t119 = extract<39:32>(v2058)
  t120 = extract<31:24>(v2058)
  t121 = extract<23:16>(v2058)
  t122 = extract<15:8>(v2058)
  t123 = extract<63:56>(v2057)
  t124 = extract<55:48>(v2057)
  t125 = extract<47:40>(v2057)
  t126 = extract<39:32>(v2057)
  t127 = extract<31:24>(v2057)
  t128 = extract<23:16>(v2057)
  t129 = extract<15:8>(v2057)
  t130 = extract<63:56>(v2048)
  t131 = extract<55:48>(v2048)
  t132 = extract<47:40>(v2048)
  t133 = extract<39:32>(v2048)
  t134 = extract<31:24>(v2048)
  t135 = extract<23:16>(v2048)
  t136 = extract<15:8>(v2048)
  t137 = extract<63:56>(v2051)
  t138 = extract<55:48>(v2051)
  t139 = extract<47:40>(v2051)
  t140 = extract<39:32>(v2051)
  t141 = extract<31:24>(v2051)
  t142 = extract<23:16>(v2051)
  t143 = extract<15:8>(v2051)
  t144 = extract<63:56>(v2805)
  t145 = extract<55:48>(v2805)
  t146 = extract<47:40>(v2805)
  t147 = extract<39:32>(v2805)
  t148 = extract<31:24>(v2805)
  t149 = extract<23:16>(v2805)
  t150 = extract<15:8>(v2805)
  t151 = extract<63:56>(v2818)
  t152 = extract<55:48>(v2818)
  t153 = extract<47:40>(v2818)
  t154 = extract<39:32>(v2818)
  t155 = extract<31:24>(v2818)
  t156 = extract<23:16>(v2818)
  t157 = extract<15:8>(v2818)
  t158 = extract<63:56>(v2982)
  t159 = extract<55:48>(v2982)
  t160 = extract<47:40>(v2982)
  t161 = extract<39:32>(v2982)
  t162 = extract<31:24>(v2982)
  t163 = extract<23:16>(v2982)
  t164 = extract<15:8>(v2982)
  t165 = extract<63:56>(v2995)
  t166 = extract<55:48>(v2995)
  t167 = extract<47:40>(v2995)
  t168 = extract<39:32>(v2995)
  t169 = extract<31:24>(v2995)
  t170 = extract<23:16>(v2995)
  t171 = extract<15:8>(v2995)
  t172 = extract<63:56>(v3008)
  t173 = extract<55:48>(v3008)
  t174 = extract<47:40>(v3008)
  t175 = extract<39:32>(v3008)
  t176 = extract<31:24>(v3008)
  t177 = extract<23:16>(v3008)
  t178 = extract<15:8>(v3008)
  t179 = extract<63:56>(v3021)
  t180 = extract<55:48>(v3021)
  t181 = extract<47:40>(v3021)
  t182 = extract<39:32>(v3021)
  t183 = extract<31:24>(v3021)
  t184 = extract<23:16>(v3021)
  t185 = extract<15:8>(v3021)
  t186 = extract<63:56>(v3034)
  t187 = extract<55:48>(v3034)
  t188 = extract<47:40>(v3034)
  t189 = extract<39:32>(v3034)
  t190 = extract<31:24>(v3034)
  t191 = extract<23:16>(v3034)
  t192 = extract<15:8>(v3034)
  t193 = extract<63:56>(v3047)
  t194 = extract<55:48>(v3047)
  t195 = extract<47:40>(v3047)
  t196 = extract<39:32>(v3047)
  t197 = extract<31:24>(v3047)
  t198 = extract<23:16>(v3047)
  t199 = extract<15:8>(v3047)
  t200 = extract<63:56>(v3073)
  t201 = extract<55:48>(v3073)
  t202 = extract<47:40>(v3073)
  t203 = extract<39:32>(v3073)
  t204 = extract<31:24>(v3073)
  t205 = extract<23:16>(v3073)
  t206 = extract<15:8>(v3073)
  t207 = extract<63:56>(v3086)
  t208 = extract<55:48>(v3086)
  t209 = extract<47:40>(v3086)
  t210 = extract<39:32>(v3086)
  t211 = extract<31:24>(v3086)
  t212 = extract<23:16>(v3086)
  t213 = extract<15:8>(v3086)
  t214 = (v5624 - v5631)
  t215 = extract<63:56>(v6512)
  t216 = extract<55:48>(v6512)
  t217 = extract<47:40>(v6512)
  t218 = extract<39:32>(v6512)
  t219 = extract<31:24>(v6512)
  t220 = extract<23:16>(v6512)
  t221 = extract<15:8>(v6512)
  t222 = extract<63:56>(v6850)
  t223 = extract<55:48>(v6850)
  t224 = extract<47:40>(v6850)
  t225 = extract<39:32>(v6850)
  t226 = extract<31:24>(v6850)
  t227 = extract<23:16>(v6850)
  t228 = extract<15:8>(v6850)
  t229 = extract<63:56>(v7820)
  t230 = extract<55:48>(v7820)
  t231 = extract<47:40>(v7820)
  t232 = extract<39:32>(v7820)
  t233 = extract<31:24>(v7820)
  t234 = extract<23:16>(v7820)
  t235 = extract<15:8>(v7820)
  t236 = extract<63:56>(v7810)
  t237 = extract<55:48>(v7810)
  t238 = extract<47:40>(v7810)
  t239 = extract<39:32>(v7810)
  t240 = extract<31:24>(v7810)
  t241 = extract<23:16>(v7810)
  t242 = extract<15:8>(v7810)
  t243 = extract<63:56>(v7776)
  t244 = extract<55:48>(v7776)
  t245 = extract<47:40>(v7776)
  t246 = extract<39:32>(v7776)
  t247 = extract<31:24>(v7776)
  t248 = extract<23:16>(v7776)
  t249 = extract<15:8>(v7776)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1800c7f80: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822ed1b3: mov rbp, rsp
    rbp = v2770;

    // 0x1822ed1bd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822ed1c5: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x1822ed1ce: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1822ed1d3: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1822ed1e2: mov rax, rdx
    rax = v2822;

    // 0x1822ed1e5: mov r13, rdx
    r13 = v2822;

    // 0x1822ed1e8: sub rax, rcx
    rax = t1;

    // 0x1822ed1eb: mov rdx, rcx
    rdx = v2818;

    // 0x1822ed22d: mov r9, rdi
    r9 = v2899;

    // 0x1822ed243: mov r11, rdi
    r11 = v2920;

    // 0x1822ed26a: mov rbx, r9
    rbx = v2901;

    // 0x1822ed26d: or rcx, r10
    rcx = v2866;

    // 0x1822ed278: mov rcx, qword ptr [r12 + 0x28]
    rcx = v2055;

    // 0x1822ed284: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2049;

    // 0x1822ed290: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2053;

    // 0x1822ed299: mov rcx, qword ptr [r12 + 0x68]
    rcx = v2050;

    // 0x1822ed2a5: mov rcx, qword ptr [r12 + 0x118]
    rcx = v2058;

    // 0x1822ed2b4: mov rcx, qword ptr [r12 + 0x130]
    rcx = v2057;

    // 0x1822ed2c0: mov rcx, qword ptr [r12 + 0x148]
    rcx = v2484;

    // 0x1822ed2cf: mov rcx, qword ptr [r12 + 0x160]
    rcx = v2048;

    // 0x1822ed2de: mov rcx, qword ptr [r12 + 0x168]
    rcx = v2051;

    // 0x1822ed2ed: mov rcx, qword ptr [r12 + 0x188]
    rcx = v2598;

    // 0x1822ed2f9: mov rsi, qword ptr [r12 + 0x190]
    rsi = v2652;

    // 0x1822ed317: mov r14, rcx
    r14 = v3114;

    // 0x1822ed332: or rax, r14
    rax = v3131;

    // 0x1822ed335: mov r9, rcx
    r9 = v3114;

    // 0x1822ed358: or rdi, rax
    rdi = v3220;

    // 0x1822ed35b: mov rax, r13
    rax = v2826;

    // 0x1822ed361: mov r9, rax
    r9 = v3245;

    // 0x1822ed36e: mov r15, rcx
    r15 = v3114;

    // 0x1822ed386: mov r12, r15
    r12 = v3292;

    // 0x1822ed38d: or rdx, r12
    rdx = v3259;

    // 0x1822ed390: mov r12, rcx
    r12 = v3114;

    // 0x1822ed3bf: or r12, r13
    r12 = v3369;

    // 0x1822ed3de: btr r12, 0x3f
    r12 = v3390;

    // 0x1822ed3e6: add r12, rcx
    r12 = v3429;

    // 0x1822ed3e9: lea rcx, [r9 + rdi]
    rcx = v3236;

    // 0x1822ed3ed: sub r12, r9
    r12 = v3447;

    // 0x1822ed3f0: sub rax, r9
    rax = v3245;

    // 0x1822ed3f7: add rcx, r12
    rcx = v3455;

    // 0x1822ed3fa: sub rax, r12
    rax = v3465;

    // 0x1822ed43b: add rdi, r9
    rdi = v3539;

    // 0x1822ed481: add rcx, rdx
    rcx = v3612;

    // 0x1822ed48b: mov rax, rdi
    rax = v3632;

    // 0x1822ed48e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2805;

    // 0x1822ed492: sub rax, rdx
    rax = t2;

    // 0x1822ed495: mov r12, qword ptr [rbp - 8]
    r12 = v2960;

    // 0x1822ed4ae: mov rdx, rdi
    rdx = v3632;

    // 0x1822ed4b1: mov r13, rdi
    r13 = v3632;

    // 0x1822ed4c7: mov rdx, rcx
    rdx = v3694;

    // 0x1822ed4de: sub rdi, rdx
    rdi = v3717;

    // 0x1822ed4ee: sub rcx, rdx
    rcx = v3694;

    // 0x1822ed4f4: mov r14, rsi
    r14 = v3112;

    // 0x1822ed4f7: add rax, rdx
    rax = v3751;

    // 0x1822ed4fe: sub rcx, r9
    rcx = v3743;

    // 0x1822ed501: add rax, r9
    rax = v3761;

    // 0x1822ed508: add rax, rcx
    rax = v3781;

    // 0x1822ed543: mov rcx, rdx
    rcx = v3840;

    // 0x1822ed55e: add rcx, rdx
    rcx = v3867;

    // 0x1822ed589: mov r15, r8
    r15 = v2820;

    // 0x1822ed5a0: add rsi, rcx
    rsi = v3909;

    // 0x1822ed5d4: sub rcx, rdx
    rcx = v3997;

    // 0x1822ed5e4: mov rax, r14
    rax = v3759;

    // 0x1822ed5f1: add rsi, rdx
    rsi = v4036;

    // 0x1822ed5f8: add rsi, rdi
    rsi = v4044;

    // 0x1822ed608: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3099;

    // 0x1822ed61c: mov rdi, rcx
    rdi = v4085;

    // 0x1822ed63e: sub r9, rdi
    r9 = v4130;

    // 0x1822ed64e: sub rcx, rdi
    rcx = v4085;

    // 0x1822ed651: add rdi, rdx
    rdi = v4066;

    // 0x1822ed65c: sub rcx, r14
    rcx = v4156;

    // 0x1822ed65f: add rdi, r14
    rdi = v4164;

    // 0x1822ed673: add r8, rcx
    r8 = v4205;

    // 0x1822ed676: mov rdi, r13
    rdi = v3674;

    // 0x1822ed679: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3008;

    // 0x1822ed67d: sub rdi, rdx
    rdi = t3;

    // 0x1822ed695: sub rdi, r14
    rdi = t4;

    // 0x1822ed6a2: add rcx, rdi
    rcx = t5;

    // 0x1822ed6a5: mov rdi, rcx
    rdi = v4271;

    // 0x1822ed6b9: mov rbx, r15
    rbx = v3925;

    // 0x1822ed6c3: sub r9, rdi
    r9 = v4307;

    // 0x1822ed6d3: sub rcx, rdi
    rcx = v4271;

    // 0x1822ed6d6: add r14, rdx
    r14 = t6;

    // 0x1822ed6d9: add r14, rdi
    r14 = v4341;

    // 0x1822ed6e0: sub rcx, r15
    rcx = v4333;

    // 0x1822ed6e3: add r14, r15
    r14 = v4349;

    // 0x1822ed6ee: add r14, rcx
    r14 = v4369;

    // 0x1822ed6fe: mov rdi, rax
    rdi = v4023;

    // 0x1822ed711: mov r11, qword ptr [rbp - 0x68]
    r11 = v3099;

    // 0x1822ed715: mov r12, r11
    r12 = v4429;

    // 0x1822ed718: xor r12, r9
    r12 = v4427;

    // 0x1822ed71f: mov rcx, r12
    rcx = v4440;

    // 0x1822ed726: mov rbx, r12
    rbx = v4440;

    // 0x1822ed72d: shr rbx, cl
    rbx = v4455;

    // 0x1822ed74e: mov r12, r11
    r12 = v4429;

    // 0x1822ed751: xor r12, r9
    r12 = v4490;

    // 0x1822ed758: mov rcx, r12
    rcx = v4501;

    // 0x1822ed75f: mov rdi, r12
    rdi = v4501;

    // 0x1822ed773: mov rdx, r11
    rdx = v4429;

    // 0x1822ed776: xor rdx, r13
    rdx = v4530;

    // 0x1822ed77d: mov rcx, rdx
    rcx = v4541;

    // 0x1822ed784: mov rax, rdx
    rax = v4541;

    // 0x1822ed7b6: mov rdx, r11
    rdx = v4429;

    // 0x1822ed7b9: xor rdx, rax
    rdx = v4608;

    // 0x1822ed7c0: mov rcx, rdx
    rcx = v4619;

    // 0x1822ed7c7: mov r9, rdx
    r9 = v4619;

    // 0x1822ed814: mov rdx, r11
    rdx = v4429;

    // 0x1822ed817: xor rdx, rax
    rdx = v4723;

    // 0x1822ed81e: mov rcx, rdx
    rcx = v4734;

    // 0x1822ed825: mov r12, rdx
    r12 = v4734;

    // 0x1822ed859: mov r8, rcx
    r8 = v4811;

    // 0x1822ed866: mov rsi, r11
    rsi = v4429;

    // 0x1822ed869: xor rsi, rdx
    rsi = v4815;

    // 0x1822ed870: mov rcx, rsi
    rcx = v4826;

    // 0x1822ed877: mov rax, rsi
    rax = v4826;

    // 0x1822ed884: mov r10, r8
    r10 = v4855;

    // 0x1822ed89f: mov rsi, r11
    rsi = v4429;

    // 0x1822ed8a2: mov r8, r11
    r8 = v4429;

    // 0x1822ed8a5: xor rsi, rdx
    rsi = v4886;

    // 0x1822ed8ac: mov rcx, rsi
    rcx = v4899;

    // 0x1822ed8b3: mov rdi, rsi
    rdi = v4899;

    // 0x1822ed8d4: mov r11, rcx
    r11 = v4948;

    // 0x1822ed8e5: mov rsi, r8
    rsi = v4890;

    // 0x1822ed8e8: xor rsi, rdx
    rsi = v4968;

    // 0x1822ed8ef: mov rcx, rsi
    rcx = v4979;

    // 0x1822ed8f6: mov rdi, rsi
    rdi = v4979;

    // 0x1822ed922: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2958;

    // 0x1822ed928: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3925;

    // 0x1822ed938: sub rdi, r9
    rdi = v5063;

    // 0x1822ed949: mov rcx, r11
    rcx = v4955;

    // 0x1822ed960: mov rsi, r8
    rsi = v4890;

    // 0x1822ed963: mov r10, r8
    r10 = v4890;

    // 0x1822ed966: xor rsi, rdx
    rsi = v5108;

    // 0x1822ed96d: mov rcx, rsi
    rcx = v5121;

    // 0x1822ed974: mov r8, rsi
    r8 = v5121;

    // 0x1822ed99e: mov r11, rcx
    r11 = v5195;

    // 0x1822ed9ab: mov r8, r10
    r8 = v5112;

    // 0x1822ed9ae: xor r8, rdx
    r8 = v5199;

    // 0x1822ed9b5: mov rcx, r8
    rcx = v5210;

    // 0x1822ed9bc: mov rsi, r8
    rsi = v5210;

    // 0x1822ed9e2: add rdi, r9
    rdi = v5046;

    // 0x1822ed9e5: mov rax, rsi
    rax = v5270;

    // 0x1822ed9e8: sub rax, rdi
    rax = v5296;

    // 0x1822ed9fc: add rcx, rdi
    rcx = v5288;

    // 0x1822ed9ff: mov rdx, rcx
    rdx = v5320;

    // 0x1822eda0c: mov r12, qword ptr [rbp - 0x70]
    r12 = v3047;

    // 0x1822eda10: mov rdi, r12
    rdi = v5332;

    // 0x1822eda13: xor rdi, rax
    rdi = t7;

    // 0x1822eda16: imul rdi, rax
    rdi = t8;

    // 0x1822eda1a: mov rcx, rdi
    rcx = v5343;

    // 0x1822eda1d: shr rcx, 0x3c
    rcx = t9;

    // 0x1822eda21: mov r9, rdi
    r9 = v5343;

    // 0x1822eda24: shr r9, 0x20
    r9 = t10;

    // 0x1822eda28: shr r9, cl
    r9 = t11;

    // 0x1822eda2b: xor r9, rdi
    r9 = t12;

    // 0x1822eda38: mov r10, r12
    r10 = v5332;

    // 0x1822eda3b: xor r10, r8
    r10 = t13;

    // 0x1822eda3e: imul r10, r8
    r10 = t14;

    // 0x1822eda42: mov rcx, r10
    rcx = v5390;

    // 0x1822eda45: shr rcx, 0x3c
    rcx = t15;

    // 0x1822eda49: mov rdi, r10
    rdi = v5390;

    // 0x1822eda4c: shr rdi, 0x20
    rdi = t16;

    // 0x1822eda50: shr rdi, cl
    rdi = t17;

    // 0x1822eda53: imul r9, rax
    r9 = t18;

    // 0x1822eda57: xor rdi, r10
    rdi = t19;

    // 0x1822eda5a: imul rdi, r8
    rdi = t20;

    // 0x1822eda5e: xor r9, rdi
    r9 = t21;

    // 0x1822eda6b: mov r8, r12
    r8 = v5332;

    // 0x1822eda6e: xor r8, rax
    r8 = t22;

    // 0x1822eda71: imul r8, rax
    r8 = t23;

    // 0x1822eda75: mov rcx, r8
    rcx = v5452;

    // 0x1822eda78: shr rcx, 0x3c
    rcx = t24;

    // 0x1822eda7c: mov r10, r8
    r10 = v5452;

    // 0x1822eda7f: shr r10, 0x20
    r10 = t25;

    // 0x1822eda83: shr r10, cl
    r10 = t26;

    // 0x1822eda90: xor rcx, r9
    rcx = t27;

    // 0x1822eda93: xor r10, r8
    r10 = t28;

    // 0x1822eda96: imul r10, rax
    r10 = t29;

    // 0x1822eda9a: xor r10, rdi
    r10 = t30;

    // 0x1822edaa7: xor rax, r10
    rax = t31;

    // 0x1822edaaa: mov r10, qword ptr [rbp - 0x50]
    r10 = v2922;

    // 0x1822edabe: mov rsi, rdx
    rsi = v5328;

    // 0x1822edac1: sub r9, rdx
    r9 = v5528;

    // 0x1822edad0: or rax, rcx
    rax = t32;

    // 0x1822edad3: sete r13b
    r13 = t33;

    // 0x1822edae4: mov r8, r12
    r8 = v5332;

    // 0x1822edae7: xor r8, rax
    r8 = t34;

    // 0x1822edaea: imul r8, rax
    r8 = t35;

    // 0x1822edaee: mov rcx, r8
    rcx = v5584;

    // 0x1822edaf1: shr rcx, 0x3c
    rcx = t36;

    // 0x1822edaf5: mov r10, r8
    r10 = v5584;

    // 0x1822edaf8: shr r10, 0x20
    r10 = t37;

    // 0x1822edafc: shr r10, cl
    r10 = t38;

    // 0x1822edaff: xor r10, r8
    r10 = t39;

    // 0x1822edb02: imul r10, rax
    r10 = t40;

    // 0x1822edb06: xor r10, rdi
    r10 = t41;

    // 0x1822edb18: mov rax, qword ptr [rbp - 8]
    rax = v4237;

    // 0x1822edb1c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3008;

    // 0x1822edb20: mov rax, qword ptr [rax + rdx]
    rax = v3624;

    // 0x1822edb45: sete cl
    rcx = t42;

    // 0x1822edb48: mov r11, rcx
    r11 = v5684;

    // 0x1822edb55: mov r8, r12
    r8 = v5332;

    // 0x1822edb58: xor r8, rax
    r8 = t43;

    // 0x1822edb5b: imul r8, rax
    r8 = t44;

    // 0x1822edb5f: mov rcx, r8
    rcx = v5699;

    // 0x1822edb62: shr rcx, 0x3c
    rcx = t45;

    // 0x1822edb66: mov r10, r8
    r10 = v5699;

    // 0x1822edb69: shr r10, 0x20
    r10 = t46;

    // 0x1822edb6d: shr r10, cl
    r10 = t47;

    // 0x1822edb77: mov rdx, r11
    rdx = v5730;

    // 0x1822edb7e: xor r10, r8
    r10 = t48;

    // 0x1822edb81: imul r10, rax
    r10 = t49;

    // 0x1822edb85: xor r10, rdi
    r10 = t50;

    // 0x1822edb88: sub r10, rsi
    r10 = v5761;

    // 0x1822edb8b: sub r10, r9
    r10 = v5768;

    // 0x1822edb98: add rdi, r10
    rdi = t51;

    // 0x1822edba5: mov rbx, r14
    rbx = v5682;

    // 0x1822edba8: xor rbx, rax
    rbx = v5794;

    // 0x1822edbaf: mov rcx, rbx
    rcx = v5805;

    // 0x1822edbb6: mov r10, rbx
    r10 = v5805;

    // 0x1822edbca: mov r11, r14
    r11 = v5682;

    // 0x1822edbcd: mov r12, r14
    r12 = v5682;

    // 0x1822edbd0: xor r11, r8
    r11 = v5834;

    // 0x1822edbd7: mov rcx, r11
    rcx = v5847;

    // 0x1822edbde: mov r14, r11
    r14 = v5847;

    // 0x1822edc10: mov r14, r12
    r14 = v5838;

    // 0x1822edc13: mov r11, r12
    r11 = v5838;

    // 0x1822edc16: xor r11, r8
    r11 = v5914;

    // 0x1822edc1d: mov rcx, r11
    rcx = v5927;

    // 0x1822edc24: mov rbx, r11
    rbx = v5927;

    // 0x1822edc49: mov r11, qword ptr [rbp - 0x40]
    r11 = v2866;

    // 0x1822edc50: mov r13, qword ptr [rbp - 0x60]
    r13 = v3925;

    // 0x1822edc5b: add rbx, rsi
    rbx = v5530;

    // 0x1822edc5e: mov r12, rsi
    r12 = v5530;

    // 0x1822edc6b: sub r15, rbx
    r15 = v6012;

    // 0x1822edc90: mov r11, r14
    r11 = v5916;

    // 0x1822edc93: mov rdx, r14
    rdx = v5916;

    // 0x1822edc9d: xor r11, r8
    r11 = v6055;

    // 0x1822edca4: mov rcx, r11
    rcx = v6079;

    // 0x1822edcab: mov r14, r11
    r14 = v6079;

    // 0x1822edcdc: mov r11, rdx
    r11 = v6059;

    // 0x1822edcdf: xor r11, r8
    r11 = v6145;

    // 0x1822edce6: mov rcx, r11
    rcx = v6156;

    // 0x1822edced: mov rdx, r11
    rdx = v6156;

    // 0x1822edd0d: mov rax, rdx
    rax = v6205;

    // 0x1822edd10: sub rax, r12
    rax = v6223;

    // 0x1822edd13: sub rax, r9
    rax = v6225;

    // 0x1822edd16: sub rax, rdi
    rax = v6233;

    // 0x1822edd19: sub rax, r15
    rax = v6241;

    // 0x1822edd29: add rbx, qword ptr [rbp - 0x80]
    rbx = v2792;

    // 0x1822edd2d: add rbx, r15
    rbx = v6267;

    // 0x1822edd41: mov r11, rsi
    r11 = v6187;

    // 0x1822edd4b: add rax, rcx
    rax = v6285;

    // 0x1822edd4e: mov rsi, rax
    rsi = v6310;

    // 0x1822edd5f: mov r14, r13
    r14 = v5991;

    // 0x1822edd65: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3060;

    // 0x1822edd6c: mov rax, qword ptr [rbp - 0x10]
    rax = v2805;

    // 0x1822edd70: sub rax, r8
    rax = t52;

    // 0x1822edd73: sub rax, rcx
    rax = t53;

    // 0x1822edd76: mov rdi, rcx
    rdi = v6335;

    // 0x1822edd79: mov rcx, rax
    rcx = v6354;

    // 0x1822edd86: add rax, rcx
    rax = t54;

    // 0x1822edd89: mov r9, qword ptr [rbp - 0x30]
    r9 = v5177;

    // 0x1822edd94: mov rbx, rdi
    rbx = v6385;

    // 0x1822edd9b: mov r15, qword ptr [rbp - 8]
    r15 = v5730;

    // 0x1822edd9f: or r15, qword ptr [rbp - 0x20]
    r15 = v5540;

    // 0x1822edda7: mov r13, qword ptr [rbp - 0x90]
    r13 = v6022;

    // 0x1822eddae: or r15, r13
    r15 = v6426;

    // 0x1822eddcf: or rcx, r15
    rcx = v6471;

    // 0x1822eddd2: or rcx, r11
    rcx = v6473;

    // 0x1822eddd9: imul rax, rcx
    rax = v6368;

    // 0x1822eddea: add rcx, rax
    rcx = t55;

    // 0x1822edded: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x1822eddf8: mov rax, qword ptr [rbp - 0x48]
    rax = v5270;

    // 0x1822ede0d: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5241;

    // 0x1822ede22: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4855;

    // 0x1822ede37: add rcx, r9
    rcx = v6578;

    // 0x1822ede3a: mov rax, qword ptr [rbp - 0xc0]
    rax = v5073;

    // 0x1822ede49: sub r9, rcx
    r9 = v6574;

    // 0x1822ede56: add rcx, r9
    rcx = v6613;

    // 0x1822ede61: or r11, rax
    r11 = v6588;

    // 0x1822ede71: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2818;

    // 0x1822ede78: mov rdx, r8
    rdx = v6342;

    // 0x1822ede7b: sub rdi, r8
    rdi = t56;

    // 0x1822ede8b: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2934;

    // 0x1822ede98: mov r10, qword ptr [rbp - 0x108]
    r10 = v2995;

    // 0x1822ede9f: sub r10, rsi
    r10 = t57;

    // 0x1822edea2: mov rcx, rbx
    rcx = v6572;

    // 0x1822edea9: sub rdx, rcx
    rdx = v6686;

    // 0x1822edebd: add r8, rcx
    r8 = v6706;

    // 0x1822edec0: add rsi, r8
    rsi = v6676;

    // 0x1822edec3: sub r10, r8
    r10 = v6696;

    // 0x1822edecd: add rsi, r8
    rsi = v6740;

    // 0x1822eded0: sub r10, r8
    r10 = v6748;

    // 0x1822eded3: mov r15, qword ptr [rbp - 0x98]
    r15 = v6187;

    // 0x1822edede: add r10, rsi
    r10 = v6768;

    // 0x1822edee1: mov r8, qword ptr [rbp - 0x28]
    r8 = v2673;

    // 0x1822edef6: sub rdi, rcx
    rdi = t58;

    // 0x1822edf03: add rdx, rdi
    rdx = t59;

    // 0x1822edf06: imul rdx, qword ptr [rbp - 0x58]
    rdx = v6830;

    // 0x1822edf0e: add rdx, rax
    rdx = t60;

    // 0x1822edf15: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3021;

    // 0x1822edf1c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5667;

    // 0x1822edf20: sub rdx, rsi
    rdx = v6869;

    // 0x1822edf23: mov r10, rbx
    r10 = v6572;

    // 0x1822edf26: mov rcx, rbx
    rcx = v6572;

    // 0x1822edf2d: sub rax, rsi
    rax = v6842;

    // 0x1822edf30: sub rax, rcx
    rax = v6889;

    // 0x1822edf37: add rax, rcx
    rax = v6885;

    // 0x1822edf3a: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3034;

    // 0x1822edf41: sub rdi, rax
    rdi = v6917;

    // 0x1822edf44: sub rdi, rsi
    rdi = v6919;

    // 0x1822edf4b: sub rdx, rax
    rdx = v6873;

    // 0x1822edf51: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6408;

    // 0x1822edf59: add rcx, rax
    rcx = v6955;

    // 0x1822edf5c: sub rdi, rax
    rdi = v6927;

    // 0x1822edf5f: sub rdx, rax
    rdx = v6937;

    // 0x1822edf66: add rcx, rdi
    rcx = v6983;

    // 0x1822edf69: sub rdx, rdi
    rdx = v6975;

    // 0x1822edf70: add rdx, rcx
    rdx = v6987;

    // 0x1822edf77: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3073;

    // 0x1822edf7e: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3803;

    // 0x1822edf85: sub rdx, rsi
    rdx = t61;

    // 0x1822edf92: lea rcx, [rdx + rax]
    rcx = t62;

    // 0x1822edf96: mov r8, rdx
    r8 = v7030;

    // 0x1822edf9d: mov r14, qword ptr [rbp - 0x30]
    r14 = v6385;

    // 0x1822edfa4: sub r14, rcx
    r14 = v7050;

    // 0x1822edfb8: add rdx, rcx
    rdx = v7044;

    // 0x1822edfbb: sub rax, rdx
    rax = v7038;

    // 0x1822edfbe: mov rcx, rax
    rcx = v7088;

    // 0x1822edfc4: add rcx, qword ptr [rbp - 0xb0]
    rcx = v7098;

    // 0x1822edfcb: add rax, r8
    rax = t63;

    // 0x1822edfce: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3840;

    // 0x1822edfd5: sub rsi, rdx
    rsi = v7122;

    // 0x1822edfd8: add rdx, qword ptr [rbp - 0xf0]
    rdx = v3867;

    // 0x1822edfe3: sub rcx, rsi
    rcx = v7106;

    // 0x1822edfe6: sub rax, rsi
    rax = v7114;

    // 0x1822edfe9: add rdx, rsi
    rdx = v7132;

    // 0x1822edff0: sub rax, rcx
    rax = v7152;

    // 0x1822edff3: add rdx, rcx
    rdx = v7160;

    // 0x1822edffa: add rdx, rax
    rdx = v7180;

    // 0x1822edffd: mov r14, qword ptr [rbp - 0x28]
    r14 = v2673;

    // 0x1822ee012: mov rax, r10
    rax = v6881;

    // 0x1822ee019: mov r8, qword ptr [rbp - 0x130]
    r8 = v3086;

    // 0x1822ee020: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5652;

    // 0x1822ee024: sub r8, rsi
    r8 = t64;

    // 0x1822ee02b: lea rcx, [rax + rsi]
    rcx = v7223;

    // 0x1822ee02f: mov r10, qword ptr [rbp - 0x70]
    r10 = v3047;

    // 0x1822ee033: sub r10, rcx
    r10 = t65;

    // 0x1822ee03a: add rcx, r10
    rcx = v7237;

    // 0x1822ee03d: add r10, rax
    r10 = v7233;

    // 0x1822ee040: mov rdx, qword ptr [rbp - 0x138]
    rdx = v2982;

    // 0x1822ee047: sub rdx, r10
    rdx = v7269;

    // 0x1822ee04a: sub rdx, rsi
    rdx = t66;

    // 0x1822ee04d: sub r8, r10
    r8 = v7225;

    // 0x1822ee050: mov rax, r10
    rax = v7261;

    // 0x1822ee05a: add rcx, rax
    rcx = v7253;

    // 0x1822ee05d: sub rdx, rax
    rdx = v7279;

    // 0x1822ee060: sub r8, rax
    r8 = v7287;

    // 0x1822ee067: add rcx, rdx
    rcx = v7309;

    // 0x1822ee06a: sub r8, rdx
    r8 = v7325;

    // 0x1822ee071: mov rsi, r15
    rsi = v6784;

    // 0x1822ee074: add r8, rcx
    r8 = v7337;

    // 0x1822ee08c: mov rax, qword ptr [rbp - 0x68]
    rax = v3099;

    // 0x1822ee0a4: mov rax, qword ptr [rbp - 0xe0]
    rax = v4112;

    // 0x1822ee0ae: sub rax, r11
    rax = v7413;

    // 0x1822ee0c2: add r12, qword ptr [rbp - 0x78]
    r12 = v4679;

    // 0x1822ee0c6: mov rax, qword ptr [rbp - 0xa0]
    rax = v6205;

    // 0x1822ee0dd: sub r9, qword ptr [rbp - 0x10]
    r9 = v6605;

    // 0x1822ee0eb: add r10, r9
    r10 = v7479;

    // 0x1822ee0f3: sub r9, r10
    r9 = v7471;

    // 0x1822ee100: add r14, r9
    r14 = v7501;

    // 0x1822ee108: sub r9, r14
    r9 = v7493;

    // 0x1822ee115: add rax, r9
    rax = v7523;

    // 0x1822ee11c: sub r9, rax
    r9 = v7515;

    // 0x1822ee129: add rdx, r9
    rdx = v7545;

    // 0x1822ee134: or rsi, r13
    rsi = v6426;

    // 0x1822ee137: sub r8, r11
    r8 = v7399;

    // 0x1822ee13a: sub r8, rcx
    r8 = v7570;

    // 0x1822ee141: add r11, r15
    r11 = v7380;

    // 0x1822ee144: add r11, rcx
    r11 = v7590;

    // 0x1822ee154: add rcx, r8
    rcx = v7608;

    // 0x1822ee157: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2673;

    // 0x1822ee173: add rcx, rbx
    rcx = v7647;

    // 0x1822ee17d: mov r12, rsi
    r12 = v7624;

    // 0x1822ee180: add rdi, qword ptr [rbp - 0xd8]
    rdi = v3759;

    // 0x1822ee187: add rdi, qword ptr [rbp - 0x48]
    rdi = v7676;

    // 0x1822ee18b: add rdi, qword ptr [rbp - 0x10]
    rdi = v7684;

    // 0x1822ee18f: add rdi, r10
    rdi = v7692;

    // 0x1822ee192: add rdi, r14
    rdi = v7700;

    // 0x1822ee195: add rdi, rax
    rdi = v7708;

    // 0x1822ee198: add rdi, rdx
    rdi = v7716;

    // 0x1822ee1b3: pop rbp
    rbp = v2057;

    // 0x18221d8e0: mov rsp, r12
    rsp = v7674;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6512;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6790;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6850;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7007;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7192;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7359;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7616;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7830;

    // 0x18005c632: mov rsi, rdx
    rsi = v7784;

    // 0x18005c639: mov rax, rsi
    rax = v7896;

    // 0x18005c640: mov rcx, rsi
    rcx = v7896;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7951;

    // 0x18005c697: mov rax, r11
    rax = v7981;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0xd1464f094c30babf;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t67;
    *(uint8_t*)0x7fff001fee4e = t68;
    *(uint8_t*)0x7fff001fee4d = t69;
    *(uint8_t*)0x7fff001fee4c = t70;
    *(uint8_t*)0x7fff001fee4b = t71;
    *(uint8_t*)0x7fff001fee4a = t72;
    *(uint8_t*)0x7fff001fee49 = t73;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t74;
    *(uint8_t*)0x7fff001fee6e = t75;
    *(uint8_t*)0x7fff001fee6d = t76;
    *(uint8_t*)0x7fff001fee6c = t77;
    *(uint8_t*)0x7fff001fee6b = t78;
    *(uint8_t*)0x7fff001fee6a = t79;
    *(uint8_t*)0x7fff001fee69 = t80;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t81;
    *(uint8_t*)0x7fff001fee76 = t82;
    *(uint8_t*)0x7fff001fee75 = t83;
    *(uint8_t*)0x7fff001fee74 = t84;
    *(uint8_t*)0x7fff001fee73 = t85;
    *(uint8_t*)0x7fff001fee72 = t86;
    *(uint8_t*)0x7fff001fee71 = t87;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t88;
    *(uint8_t*)0x7fff001fee7e = t89;
    *(uint8_t*)0x7fff001fee7d = t90;
    *(uint8_t*)0x7fff001fee7c = t91;
    *(uint8_t*)0x7fff001fee7b = t92;
    *(uint8_t*)0x7fff001fee7a = t93;
    *(uint8_t*)0x7fff001fee79 = t94;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t95;
    *(uint8_t*)0x7fff001fee96 = t96;
    *(uint8_t*)0x7fff001fee95 = t97;
    *(uint8_t*)0x7fff001fee94 = t98;
    *(uint8_t*)0x7fff001fee93 = t99;
    *(uint8_t*)0x7fff001fee92 = t100;
    *(uint8_t*)0x7fff001fee91 = t101;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t102;
    *(uint8_t*)0x7fff001feeae = t103;
    *(uint8_t*)0x7fff001feead = t104;
    *(uint8_t*)0x7fff001feeac = t105;
    *(uint8_t*)0x7fff001feeab = t106;
    *(uint8_t*)0x7fff001feeaa = t107;
    *(uint8_t*)0x7fff001feea9 = t108;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t109;
    *(uint8_t*)0x7fff001fef1e = t110;
    *(uint8_t*)0x7fff001fef1d = t111;
    *(uint8_t*)0x7fff001fef1c = t112;
    *(uint8_t*)0x7fff001fef1b = t113;
    *(uint8_t*)0x7fff001fef1a = t114;
    *(uint8_t*)0x7fff001fef19 = t115;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t116;
    *(uint8_t*)0x7fff001fef5e = t117;
    *(uint8_t*)0x7fff001fef5d = t118;
    *(uint8_t*)0x7fff001fef5c = t119;
    *(uint8_t*)0x7fff001fef5b = t120;
    *(uint8_t*)0x7fff001fef5a = t121;
    *(uint8_t*)0x7fff001fef59 = t122;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t123;
    *(uint8_t*)0x7fff001fef76 = t124;
    *(uint8_t*)0x7fff001fef75 = t125;
    *(uint8_t*)0x7fff001fef74 = t126;
    *(uint8_t*)0x7fff001fef73 = t127;
    *(uint8_t*)0x7fff001fef72 = t128;
    *(uint8_t*)0x7fff001fef71 = t129;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t130;
    *(uint8_t*)0x7fff001fefa6 = t131;
    *(uint8_t*)0x7fff001fefa5 = t132;
    *(uint8_t*)0x7fff001fefa4 = t133;
    *(uint8_t*)0x7fff001fefa3 = t134;
    *(uint8_t*)0x7fff001fefa2 = t135;
    *(uint8_t*)0x7fff001fefa1 = t136;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t137;
    *(uint8_t*)0x7fff001fefae = t138;
    *(uint8_t*)0x7fff001fefad = t139;
    *(uint8_t*)0x7fff001fefac = t140;
    *(uint8_t*)0x7fff001fefab = t141;
    *(uint8_t*)0x7fff001fefaa = t142;
    *(uint8_t*)0x7fff001fefa9 = t143;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t67;
    *(uint8_t*)0x7fff001fee26 = t68;
    *(uint8_t*)0x7fff001fee25 = t69;
    *(uint8_t*)0x7fff001fee24 = t70;
    *(uint8_t*)0x7fff001fee23 = t71;
    *(uint8_t*)0x7fff001fee22 = t72;
    *(uint8_t*)0x7fff001fee21 = t73;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221fee1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800c7f91: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800c7fa2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822ed1b2: push rbp
    *(uint8_t*)0x7fff001fee37 = t123;
    *(uint8_t*)0x7fff001fee36 = t124;
    *(uint8_t*)0x7fff001fee35 = t125;
    *(uint8_t*)0x7fff001fee34 = t126;
    *(uint8_t*)0x7fff001fee33 = t127;
    *(uint8_t*)0x7fff001fee32 = t128;
    *(uint8_t*)0x7fff001fee31 = t129;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822ed1c1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x4c;
    *(uint8_t*)0x7fff001fedb6 = 0xce;
    *(uint8_t*)0x7fff001fedb5 = 0xf0;
    *(uint8_t*)0x7fff001fedb4 = 0xc5;
    *(uint8_t*)0x7fff001fedb3 = 0x3c;
    *(uint8_t*)0x7fff001fedb2 = 0x26;
    *(uint8_t*)0x7fff001fedb1 = 0xcf;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1822ed1ca: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t144;
    *(uint8_t*)0x7fff001fee26 = t145;
    *(uint8_t*)0x7fff001fee25 = t146;
    *(uint8_t*)0x7fff001fee24 = t147;
    *(uint8_t*)0x7fff001fee23 = t148;
    *(uint8_t*)0x7fff001fee22 = t149;
    *(uint8_t*)0x7fff001fee21 = t150;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x1822ed1ee: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t151;
    *(uint8_t*)0x7fff001fed36 = t152;
    *(uint8_t*)0x7fff001fed35 = t153;
    *(uint8_t*)0x7fff001fed34 = t154;
    *(uint8_t*)0x7fff001fed33 = t155;
    *(uint8_t*)0x7fff001fed32 = t156;
    *(uint8_t*)0x7fff001fed31 = t157;
    *(uint64_t*)0x7fff001fed30 = v2818;

    // 0x1822ed202: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa8f5f3a65a19dd52;

    // 0x1822ed213: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xde27cde4558de19b;

    // 0x1822ed226: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xde27cde4558de19c;

    // 0x1822ed23c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa9276e7ca85b73f0;

    // 0x1822ed250: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa9276e7ca85b73ef;

    // 0x1822ed258: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v2934;

    // 0x1822ed270: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2960;

    // 0x1822ed27d: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t158;
    *(uint8_t*)0x7fff001fecfe = t159;
    *(uint8_t*)0x7fff001fecfd = t160;
    *(uint8_t*)0x7fff001fecfc = t161;
    *(uint8_t*)0x7fff001fecfb = t162;
    *(uint8_t*)0x7fff001fecfa = t163;
    *(uint8_t*)0x7fff001fecf9 = t164;
    *(uint64_t*)0x7fff001fecf8 = v2982;

    // 0x1822ed289: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t165;
    *(uint8_t*)0x7fff001fed2e = t166;
    *(uint8_t*)0x7fff001fed2d = t167;
    *(uint8_t*)0x7fff001fed2c = t168;
    *(uint8_t*)0x7fff001fed2b = t169;
    *(uint8_t*)0x7fff001fed2a = t170;
    *(uint8_t*)0x7fff001fed29 = t171;
    *(uint64_t*)0x7fff001fed28 = v2995;

    // 0x1822ed295: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t172;
    *(uint8_t*)0x7fff001fee1e = t173;
    *(uint8_t*)0x7fff001fee1d = t174;
    *(uint8_t*)0x7fff001fee1c = t175;
    *(uint8_t*)0x7fff001fee1b = t176;
    *(uint8_t*)0x7fff001fee1a = t177;
    *(uint8_t*)0x7fff001fee19 = t178;
    *(uint64_t*)0x7fff001fee18 = v3008;

    // 0x1822ed29e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t179;
    *(uint8_t*)0x7fff001fed1e = t180;
    *(uint8_t*)0x7fff001fed1d = t181;
    *(uint8_t*)0x7fff001fed1c = t182;
    *(uint8_t*)0x7fff001fed1b = t183;
    *(uint8_t*)0x7fff001fed1a = t184;
    *(uint8_t*)0x7fff001fed19 = t185;
    *(uint64_t*)0x7fff001fed18 = v3021;

    // 0x1822ed2ad: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t186;
    *(uint8_t*)0x7fff001fed16 = t187;
    *(uint8_t*)0x7fff001fed15 = t188;
    *(uint8_t*)0x7fff001fed14 = t189;
    *(uint8_t*)0x7fff001fed13 = t190;
    *(uint8_t*)0x7fff001fed12 = t191;
    *(uint8_t*)0x7fff001fed11 = t192;
    *(uint64_t*)0x7fff001fed10 = v3034;

    // 0x1822ed2bc: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t193;
    *(uint8_t*)0x7fff001fedc6 = t194;
    *(uint8_t*)0x7fff001fedc5 = t195;
    *(uint8_t*)0x7fff001fedc4 = t196;
    *(uint8_t*)0x7fff001fedc3 = t197;
    *(uint8_t*)0x7fff001fedc2 = t198;
    *(uint8_t*)0x7fff001fedc1 = t199;
    *(uint64_t*)0x7fff001fedc0 = v3047;

    // 0x1822ed2c8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v3060;

    // 0x1822ed2d7: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t200;
    *(uint8_t*)0x7fff001fed0e = t201;
    *(uint8_t*)0x7fff001fed0d = t202;
    *(uint8_t*)0x7fff001fed0c = t203;
    *(uint8_t*)0x7fff001fed0b = t204;
    *(uint8_t*)0x7fff001fed0a = t205;
    *(uint8_t*)0x7fff001fed09 = t206;
    *(uint64_t*)0x7fff001fed08 = v3073;

    // 0x1822ed2e6: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t207;
    *(uint8_t*)0x7fff001fed06 = t208;
    *(uint8_t*)0x7fff001fed05 = t209;
    *(uint8_t*)0x7fff001fed04 = t210;
    *(uint8_t*)0x7fff001fed03 = t211;
    *(uint8_t*)0x7fff001fed02 = t212;
    *(uint8_t*)0x7fff001fed01 = t213;
    *(uint64_t*)0x7fff001fed00 = v3086;

    // 0x1822ed2f5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3099;

    // 0x1822ed324: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1822ed33c: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822ed378: cmp edx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822ed382: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x1822ed39a: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822ed3c6: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822ed442: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x36;
    *(uint64_t*)0x18 = v3551;

    // 0x1822ed49d: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7 = 0xdf;
    *(uint8_t*)0x6 = 0x66;
    *(uint8_t*)0x5 = 0xfc;
    *(uint8_t*)0x4 = 0x89;
    *(uint8_t*)0x3 = 0x29;
    *(uint8_t*)0x2 = 0xee;
    *(uint8_t*)0x1 = 0x23;
    *(uint64_t*)0x0 = v3624;

    // 0x1822ed518: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0xe2;
    *(uint8_t*)0x7fff001fed4e = 0xfd;
    *(uint8_t*)0x7fff001fed4d = 0xe9;
    *(uint8_t*)0x7fff001fed4c = 0x2a;
    *(uint8_t*)0x7fff001fed4b = 0x97;
    *(uint8_t*)0x7fff001fed4a = 0xac;
    *(uint8_t*)0x7fff001fed49 = 0x2b;
    *(uint64_t*)0x7fff001fed48 = v3803;

    // 0x1822ed53c: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x56;
    *(uint8_t*)0x7fff001fed3e = 0x91;
    *(uint8_t*)0x7fff001fed3d = 0xd6;
    *(uint8_t*)0x7fff001fed3c = 0x7a;
    *(uint8_t*)0x7fff001fed3b = 0x31;
    *(uint8_t*)0x7fff001fed3a = 0x71;
    *(uint8_t*)0x7fff001fed39 = 0x14;
    *(uint64_t*)0x7fff001fed38 = v3840;

    // 0x1822ed557: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0xef;
    *(uint8_t*)0x7fff001fed42 = 0x3d;
    *(uint8_t*)0x7fff001fed41 = 0xcb;
    *(uint64_t*)0x7fff001fed40 = v3867;

    // 0x1822ed56b: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x1821d36e7 = 0x0;
    *(uint8_t*)0x1821d36e6 = 0x0;
    *(uint8_t*)0x1821d36e5 = 0x0;
    *(uint8_t*)0x1821d36e4 = 0x0;
    *(uint8_t*)0x1821d36e3 = 0xef;
    *(uint8_t*)0x1821d36e2 = 0x3d;
    *(uint8_t*)0x1821d36e1 = 0xcb;
    *(uint64_t*)0x1821d36e0 = v3886;

    // 0x1822ed5e7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xbd;
    *(uint64_t*)0x7fff001fed58 = v3759;

    // 0x1822ed623: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2958;

    // 0x1822ed634: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0xee;
    *(uint8_t*)0x7fff001fed56 = 0x54;
    *(uint8_t*)0x7fff001fed55 = 0xf5;
    *(uint8_t*)0x7fff001fed54 = 0x60;
    *(uint8_t*)0x7fff001fed53 = 0x9f;
    *(uint8_t*)0x7fff001fed52 = 0x9d;
    *(uint8_t*)0x7fff001fed51 = 0x4e;
    *(uint64_t*)0x7fff001fed50 = v4112;

    // 0x1822ed654: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v2922;

    // 0x1822ed684: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v4237;

    // 0x1822ed6bc: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x2b;
    *(uint8_t*)0x7fff001fedd6 = 0xc8;
    *(uint8_t*)0x7fff001fedd5 = 0x9;
    *(uint8_t*)0x7fff001fedd4 = 0xcd;
    *(uint8_t*)0x7fff001fedd3 = 0x20;
    *(uint8_t*)0x7fff001fedd2 = 0xd9;
    *(uint8_t*)0x7fff001fedd1 = 0x38;
    *(uint64_t*)0x7fff001fedd0 = v3925;

    // 0x1822ed6ea: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2866;

    // 0x1822ed7ef: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0xb7;
    *(uint8_t*)0x7fff001fedbe = 0x17;
    *(uint8_t*)0x7fff001fedbd = 0x9e;
    *(uint8_t*)0x7fff001fedbc = 0xdf;
    *(uint8_t*)0x7fff001fedbb = 0x9e;
    *(uint8_t*)0x7fff001fedba = 0x94;
    *(uint8_t*)0x7fff001fedb9 = 0x2e;
    *(uint64_t*)0x7fff001fedb8 = v4679;

    // 0x1822ed839: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x1821d36ef = 0x0;
    *(uint8_t*)0x1821d36ee = 0x0;
    *(uint8_t*)0x1821d36ed = 0x0;
    *(uint8_t*)0x1821d36ec = 0x0;
    *(uint8_t*)0x1821d36eb = 0x29;
    *(uint8_t*)0x1821d36ea = 0x3a;
    *(uint8_t*)0x1821d36e9 = 0x50;
    *(uint64_t*)0x1821d36e8 = v4217;

    // 0x1822ed853: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4df558e7243e9431;

    // 0x1822ed887: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4855;

    // 0x1822ed8d7: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4948;

    // 0x1822ed917: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xda;
    *(uint8_t*)0x7fff001fed8e = 0xb0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x88;
    *(uint8_t*)0x7fff001fed8b = 0x55;
    *(uint8_t*)0x7fff001fed8a = 0x7f;
    *(uint8_t*)0x7fff001fed89 = 0x53;
    *(uint64_t*)0x7fff001fed88 = v5028;

    // 0x1822ed93e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5073;

    // 0x1822ed997: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5177;

    // 0x1822ed9cd: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5241;

    // 0x1822ed9de: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v5270;

    // 0x1822edac8: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5540;

    // 0x1822edb15: cmp r10, rax
    *(bytes<0>*)<sym> = t214;

    // 0x1822edb24: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xdf;
    *(uint8_t*)0x7fff001fee1e = 0x66;
    *(uint8_t*)0x7fff001fee1d = 0xfc;
    *(uint8_t*)0x7fff001fee1c = 0x89;
    *(uint8_t*)0x7fff001fee1b = 0x29;
    *(uint8_t*)0x7fff001fee1a = 0xee;
    *(uint8_t*)0x7fff001fee19 = 0x23;
    *(uint64_t*)0x7fff001fee18 = v5652;

    // 0x1822edb36: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5667;

    // 0x1822edb7a: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5730;

    // 0x1822edc72: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6022;

    // 0x1822edc96: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5916;

    // 0x1822edccb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7e0a3c967c75b8f8;

    // 0x1822edd06: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x75;
    *(uint8_t*)0x7fff001fed96 = 0x13;
    *(uint8_t*)0x7fff001fed95 = 0x34;
    *(uint8_t*)0x7fff001fed94 = 0xb6;
    *(uint8_t*)0x7fff001fed93 = 0x73;
    *(uint8_t*)0x7fff001fed92 = 0x1;
    *(uint8_t*)0x7fff001fed91 = 0x12;
    *(uint64_t*)0x7fff001fed90 = v6205;

    // 0x1822edd44: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6187;

    // 0x1822edd51: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xf5;
    *(uint8_t*)0x7fff001fedf6 = 0xcc;
    *(uint8_t*)0x7fff001fedf5 = 0x97;
    *(uint8_t*)0x7fff001fedf4 = 0x40;
    *(uint8_t*)0x7fff001fedf3 = 0x8a;
    *(uint8_t*)0x7fff001fedf2 = 0xd2;
    *(uint8_t*)0x7fff001fedf1 = 0x6b;
    *(uint64_t*)0x7fff001fedf0 = v6310;

    // 0x1822edd97: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x9d;
    *(uint8_t*)0x7fff001fee06 = 0x8f;
    *(uint8_t*)0x7fff001fee05 = 0xfd;
    *(uint8_t*)0x7fff001fee04 = 0x81;
    *(uint8_t*)0x7fff001fee03 = 0x76;
    *(uint8_t*)0x7fff001fee02 = 0x9d;
    *(uint8_t*)0x7fff001fee01 = 0x43;
    *(uint64_t*)0x7fff001fee00 = v6385;

    // 0x1822edda3: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6408;

    // 0x1822eddd5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6480;

    // 0x1822eddf1: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = 0xf5;
    *(uint8_t*)0x7fff001fee46 = 0xcc;
    *(uint8_t*)0x7fff001fee45 = 0x97;
    *(uint8_t*)0x7fff001fee44 = 0x40;
    *(uint8_t*)0x7fff001fee43 = 0x8a;
    *(uint8_t*)0x7fff001fee42 = 0xd2;
    *(uint8_t*)0x7fff001fee41 = 0x6b;
    *(uint64_t*)0x7fff001fee40 = v6318;

    // 0x1822eddf4: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
    *(uint64_t*)0x7fff001fee48 = v6512;

    // 0x1822ede45: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6590;

    // 0x1822ede5d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6623;

    // 0x1822edee5: mov qword ptr [r8 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6790;

    // 0x1822edf11: mov qword ptr [r8 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t222;
    *(uint8_t*)0x7fff001fee96 = t223;
    *(uint8_t*)0x7fff001fee95 = t224;
    *(uint8_t*)0x7fff001fee94 = t225;
    *(uint8_t*)0x7fff001fee93 = t226;
    *(uint8_t*)0x7fff001fee92 = t227;
    *(uint8_t*)0x7fff001fee91 = t228;
    *(uint64_t*)0x7fff001fee90 = v6850;

    // 0x1822edf73: mov qword ptr [r8 + 0x68], rdx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v7007;

    // 0x1822ee001: mov qword ptr [r14 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0xef;
    *(uint8_t*)0x7fff001fefa2 = 0x3d;
    *(uint8_t*)0x7fff001fefa1 = 0xcb;
    *(uint64_t*)0x7fff001fefa0 = v7192;

    // 0x1822ee077: mov qword ptr [r14 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = 0xdf;
    *(uint8_t*)0x7fff001fefae = 0x66;
    *(uint8_t*)0x7fff001fefad = 0xfc;
    *(uint8_t*)0x7fff001fefac = 0x89;
    *(uint8_t*)0x7fff001fefab = 0x29;
    *(uint8_t*)0x7fff001fefaa = 0xee;
    *(uint8_t*)0x7fff001fefa9 = 0x23;
    *(uint64_t*)0x7fff001fefa8 = v7359;

    // 0x1822ee15b: mov qword ptr [rsi + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x80;
    *(uint8_t*)0x7fff001fefca = 0xb6;
    *(uint8_t*)0x7fff001fefc9 = 0x46;
    *(uint64_t*)0x7fff001fefc8 = v7616;

    // 0x1822ee176: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x43;
    *(uint8_t*)0x7fff001fefde = 0xb4;
    *(uint8_t*)0x7fff001fefdd = 0x2d;
    *(uint8_t*)0x7fff001fefdc = 0xef;
    *(uint8_t*)0x7fff001fefdb = 0x95;
    *(uint8_t*)0x7fff001fefda = 0xc4;
    *(uint8_t*)0x7fff001fefd9 = 0x2f;
    *(uint64_t*)0x7fff001fefd8 = v7655;

    // 0x18221d8e3: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xd8;
    *(uint64_t*)0x7fff001fee38 = 0x18221d8e8;

    // 0x18221d8f0: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xd8;
    *(uint64_t*)0x7fff001feff8 = 0x18221d8f5;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t229;
    *(uint8_t*)0x7fff001feff6 = t230;
    *(uint8_t*)0x7fff001feff5 = t231;
    *(uint8_t*)0x7fff001feff4 = t232;
    *(uint8_t*)0x7fff001feff3 = t233;
    *(uint8_t*)0x7fff001feff2 = t234;
    *(uint8_t*)0x7fff001feff1 = t235;
    *(uint64_t*)0x7fff001feff0 = v7820;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t236;
    *(uint8_t*)0x7fff001fefee = t237;
    *(uint8_t*)0x7fff001fefed = t238;
    *(uint8_t*)0x7fff001fefec = t239;
    *(uint8_t*)0x7fff001fefeb = t240;
    *(uint8_t*)0x7fff001fefea = t241;
    *(uint8_t*)0x7fff001fefe9 = t242;
    *(uint64_t*)0x7fff001fefe8 = v7810;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t243;
    *(uint8_t*)0x7fff001fefe6 = t244;
    *(uint8_t*)0x7fff001fefe5 = t245;
    *(uint8_t*)0x7fff001fefe4 = t246;
    *(uint8_t*)0x7fff001fefe3 = t247;
    *(uint8_t*)0x7fff001fefe2 = t248;
    *(uint8_t*)0x7fff001fefe1 = t249;
    *(uint64_t*)0x7fff001fefe0 = v7776;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7832;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = 0x8b40c40801cc0204;
```
