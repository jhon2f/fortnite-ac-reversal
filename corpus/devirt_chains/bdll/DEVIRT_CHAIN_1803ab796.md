# Devirtualized pseudocode — chain bdll_1803ab796

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ab796` |
| seed | `0x4fb65ffb59e15547` |
| insns_emulated | `824` |
| expected_insns | `732` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 736 |
| raw mem_writes | 992 |
| stmts after lifting | 1728 |
| constant-only writes before fold | 1105 |
| constant-only writes after fold  | 1105 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 515 |
| CSE duplicate RHS avoided | 8 |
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
    t1 = (v3188 + v3603)
    t2 = (v5307 - v5309)
    t3 = (v5335 - v5327)
    t4 = (v5365 - v5327)
    t5 = (v5517 - v5519)
    t6 = (v5537 - v5519)
    t7 = (v5479 + v5539)
    t8 = (v5539 + v5498)
    t9 = (v5829 - v5831)
   t10 = (v5667 + v5833)
   t11 = (v5833 + v5686)
   t12 = (v3603 + v5365)
   t13 = (v5940 - v5930)
   t14 = (v5942 + v5952)
   t15 = (v5736 - v5978)
   t16 = (v5479 + v5980)
   t17 = (v5980 + v5498)
   t18 = (v6534 * v6532)
   t19 = (v6540 >> 0x20)
   t20 = (v6549 >> 0x3c)
   t21 = (v6542 >> (zext<64>(extract<7:0>(v6551)) & 0x3f))
   t22 = (v6558 ^ v6536)
   t23 = (v6565 * v6532)
   t24 = (v6572 ^ v6530)
   t25 = (v6583 * v6576)
   t26 = (v6589 ^ v6585)
   t27 = (v6576 * v6606)
   t28 = (v6612 ^ v6608)
   t29 = extract<63:0>(bvudiv(0x0, zext<?>(v6420)))
   t30 = extract<63:0>(bvurem(0x0, zext<?>(v6420)))
   t31 = extract<63:56>(v2059)
   t32 = extract<55:48>(v2059)
   t33 = extract<47:40>(v2059)
   t34 = extract<39:32>(v2059)
   t35 = extract<31:24>(v2059)
   t36 = extract<23:16>(v2059)
   t37 = extract<15:8>(v2059)
   t38 = extract<63:56>(v2050)
   t39 = extract<55:48>(v2050)
   t40 = extract<47:40>(v2050)
   t41 = extract<39:32>(v2050)
   t42 = extract<31:24>(v2050)
   t43 = extract<23:16>(v2050)
   t44 = extract<15:8>(v2050)
   t45 = extract<63:56>(v2056)
   t46 = extract<55:48>(v2056)
   t47 = extract<47:40>(v2056)
   t48 = extract<39:32>(v2056)
   t49 = extract<31:24>(v2056)
   t50 = extract<23:16>(v2056)
   t51 = extract<15:8>(v2056)
   t52 = extract<63:56>(v2048)
   t53 = extract<55:48>(v2048)
   t54 = extract<47:40>(v2048)
   t55 = extract<39:32>(v2048)
   t56 = extract<31:24>(v2048)
   t57 = extract<23:16>(v2048)
   t58 = extract<15:8>(v2048)
   t59 = extract<63:56>(v2049)
   t60 = extract<55:48>(v2049)
   t61 = extract<47:40>(v2049)
   t62 = extract<39:32>(v2049)
   t63 = extract<31:24>(v2049)
   t64 = extract<23:16>(v2049)
   t65 = extract<15:8>(v2049)
   t66 = extract<63:56>(v2055)
   t67 = extract<55:48>(v2055)
   t68 = extract<47:40>(v2055)
   t69 = extract<39:32>(v2055)
   t70 = extract<31:24>(v2055)
   t71 = extract<23:16>(v2055)
   t72 = extract<15:8>(v2055)
   t73 = extract<63:56>(v2054)
   t74 = extract<55:48>(v2054)
   t75 = extract<47:40>(v2054)
   t76 = extract<39:32>(v2054)
   t77 = extract<31:24>(v2054)
   t78 = extract<23:16>(v2054)
   t79 = extract<15:8>(v2054)
   t80 = extract<63:56>(v2051)
   t81 = extract<55:48>(v2051)
   t82 = extract<47:40>(v2051)
   t83 = extract<39:32>(v2051)
   t84 = extract<31:24>(v2051)
   t85 = extract<23:16>(v2051)
   t86 = extract<15:8>(v2051)
   t87 = extract<63:56>(v2247)
   t88 = extract<55:48>(v2247)
   t89 = extract<47:40>(v2247)
   t90 = extract<39:32>(v2247)
   t91 = extract<31:24>(v2247)
   t92 = extract<23:16>(v2247)
   t93 = extract<15:8>(v2247)
   t94 = extract<63:56>(v2058)
   t95 = extract<55:48>(v2058)
   t96 = extract<47:40>(v2058)
   t97 = extract<39:32>(v2058)
   t98 = extract<31:24>(v2058)
   t99 = extract<23:16>(v2058)
  t100 = extract<15:8>(v2058)
  t101 = extract<63:56>(v2053)
  t102 = extract<55:48>(v2053)
  t103 = extract<47:40>(v2053)
  t104 = extract<39:32>(v2053)
  t105 = extract<31:24>(v2053)
  t106 = extract<23:16>(v2053)
  t107 = extract<15:8>(v2053)
  t108 = extract<63:56>(v2057)
  t109 = extract<55:48>(v2057)
  t110 = extract<47:40>(v2057)
  t111 = extract<39:32>(v2057)
  t112 = extract<31:24>(v2057)
  t113 = extract<23:16>(v2057)
  t114 = extract<15:8>(v2057)
  t115 = extract<63:56>(v2805)
  t116 = extract<55:48>(v2805)
  t117 = extract<47:40>(v2805)
  t118 = extract<39:32>(v2805)
  t119 = extract<31:24>(v2805)
  t120 = extract<23:16>(v2805)
  t121 = extract<15:8>(v2805)
  t122 = extract<63:56>(v2982)
  t123 = extract<55:48>(v2982)
  t124 = extract<47:40>(v2982)
  t125 = extract<39:32>(v2982)
  t126 = extract<31:24>(v2982)
  t127 = extract<23:16>(v2982)
  t128 = extract<15:8>(v2982)
  t129 = extract<63:56>(v3030)
  t130 = extract<55:48>(v3030)
  t131 = extract<47:40>(v3030)
  t132 = extract<39:32>(v3030)
  t133 = extract<31:24>(v3030)
  t134 = extract<23:16>(v3030)
  t135 = extract<15:8>(v3030)
  t136 = extract<63:56>(v3059)
  t137 = extract<55:48>(v3059)
  t138 = extract<47:40>(v3059)
  t139 = extract<39:32>(v3059)
  t140 = extract<31:24>(v3059)
  t141 = extract<23:16>(v3059)
  t142 = extract<15:8>(v3059)
  t143 = extract<63:56>(v3084)
  t144 = extract<55:48>(v3084)
  t145 = extract<47:40>(v3084)
  t146 = extract<39:32>(v3084)
  t147 = extract<31:24>(v3084)
  t148 = extract<23:16>(v3084)
  t149 = extract<15:8>(v3084)
  t150 = extract<63:56>(v3110)
  t151 = extract<55:48>(v3110)
  t152 = extract<47:40>(v3110)
  t153 = extract<39:32>(v3110)
  t154 = extract<31:24>(v3110)
  t155 = extract<23:16>(v3110)
  t156 = extract<15:8>(v3110)
  t157 = extract<63:56>(v3123)
  t158 = extract<55:48>(v3123)
  t159 = extract<47:40>(v3123)
  t160 = extract<39:32>(v3123)
  t161 = extract<31:24>(v3123)
  t162 = extract<23:16>(v3123)
  t163 = extract<15:8>(v3123)
  t164 = extract<63:56>(v3149)
  t165 = extract<55:48>(v3149)
  t166 = extract<47:40>(v3149)
  t167 = extract<39:32>(v3149)
  t168 = extract<31:24>(v3149)
  t169 = extract<23:16>(v3149)
  t170 = extract<15:8>(v3149)
  t171 = extract<63:56>(v3162)
  t172 = extract<55:48>(v3162)
  t173 = extract<47:40>(v3162)
  t174 = extract<39:32>(v3162)
  t175 = extract<31:24>(v3162)
  t176 = extract<23:16>(v3162)
  t177 = extract<15:8>(v3162)
  t178 = extract<63:56>(v3622)
  t179 = extract<55:48>(v3622)
  t180 = extract<47:40>(v3622)
  t181 = extract<39:32>(v3622)
  t182 = extract<31:24>(v3622)
  t183 = extract<23:16>(v3622)
  t184 = extract<15:8>(v3622)
  t185 = extract<63:56>((v3603 + v5365))
  t186 = extract<55:48>((v3603 + v5365))
  t187 = extract<47:40>((v3603 + v5365))
  t188 = extract<39:32>((v3603 + v5365))
  t189 = extract<31:24>((v3603 + v5365))
  t190 = extract<23:16>((v3603 + v5365))
  t191 = extract<15:8>((v3603 + v5365))
  t192 = extract<63:56>(v5447)
  t193 = extract<55:48>(v5447)
  t194 = extract<47:40>(v5447)
  t195 = extract<39:32>(v5447)
  t196 = extract<31:24>(v5447)
  t197 = extract<23:16>(v5447)
  t198 = extract<15:8>(v5447)
  t199 = extract<63:56>(v5633)
  t200 = extract<55:48>(v5633)
  t201 = extract<47:40>(v5633)
  t202 = extract<39:32>(v5633)
  t203 = extract<31:24>(v5633)
  t204 = extract<23:16>(v5633)
  t205 = extract<15:8>(v5633)
  t206 = extract<63:56>(v5903)
  t207 = extract<55:48>(v5903)
  t208 = extract<47:40>(v5903)
  t209 = extract<39:32>(v5903)
  t210 = extract<31:24>(v5903)
  t211 = extract<23:16>(v5903)
  t212 = extract<15:8>(v5903)
  t213 = extract<63:56>(v6136)
  t214 = extract<55:48>(v6136)
  t215 = extract<47:40>(v6136)
  t216 = extract<39:32>(v6136)
  t217 = extract<31:24>(v6136)
  t218 = extract<23:16>(v6136)
  t219 = extract<15:8>(v6136)
  t220 = extract<63:56>(v6456)
  t221 = extract<55:48>(v6456)
  t222 = extract<47:40>(v6456)
  t223 = extract<39:32>(v6456)
  t224 = extract<31:24>(v6456)
  t225 = extract<23:16>(v6456)
  t226 = extract<15:8>(v6456)
  t227 = extract<63:56>(v6414)
  t228 = extract<55:48>(v6414)
  t229 = extract<47:40>(v6414)
  t230 = extract<39:32>(v6414)
  t231 = extract<31:24>(v6414)
  t232 = extract<23:16>(v6414)
  t233 = extract<15:8>(v6414)
  t234 = extract<63:56>(v6448)
  t235 = extract<55:48>(v6448)
  t236 = extract<47:40>(v6448)
  t237 = extract<39:32>(v6448)
  t238 = extract<31:24>(v6448)
  t239 = extract<23:16>(v6448)
  t240 = extract<15:8>(v6448)
  t241 = (v6442 & v6591)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18003b08b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18127875e: mov rbp, rsp
    rbp = v2770;

    // 0x181278768: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181278770: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181278779: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1812787a0: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x1812787e5: add rcx, rsi
    rcx = v2822;

    // 0x181278814: mov r11, r8
    r11 = v2967;

    // 0x18127881b: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x181278837: sub rdi, rsi
    rdi = v3004;

    // 0x181278847: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x181278859: add rcx, rsi
    rcx = v3043;

    // 0x18127885c: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x18127886f: add rcx, r8
    rcx = v3051;

    // 0x181278872: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x181278881: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x181278890: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x18127889f: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x1812788bd: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1812788cc: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x1812788e2: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x1812788ea: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x18127893c: sub rsi, rdi
    rsi = v3245;

    // 0x181278952: add rcx, rdi
    rcx = v3290;

    // 0x181278959: add rcx, r8
    rcx = v3298;

    // 0x181278973: mov r8, rcx
    r8 = v3320;

    // 0x181278976: mov r9, rcx
    r9 = v3320;

    // 0x181278979: xor r8, rsi
    r8 = v3322;

    // 0x181278980: mov rcx, r8
    rcx = v3335;

    // 0x181278987: mov rdi, r8
    rdi = v3335;

    // 0x1812789a2: mov r8, r9
    r8 = v3326;

    // 0x1812789a5: mov r15, r9
    r15 = v3326;

    // 0x1812789a8: xor r8, rsi
    r8 = v3375;

    // 0x1812789af: mov rcx, r8
    rcx = v3388;

    // 0x1812789b6: mov r9, r8
    r9 = v3388;

    // 0x1812789d4: mov rbx, r15
    rbx = v3379;

    // 0x1812789d7: xor rbx, r11
    rbx = v3435;

    // 0x1812789de: mov rcx, rbx
    rcx = v3446;

    // 0x1812789e5: mov r8, rbx
    r8 = v3446;

    // 0x181278a10: mov r11, r15
    r11 = v3379;

    // 0x181278a13: xor r11, r9
    r11 = v3503;

    // 0x181278a1a: mov rcx, r11
    rcx = v3514;

    // 0x181278a21: mov rbx, r11
    rbx = v3514;

    // 0x181278a63: mov rax, r10
    rax = v2818;

    // 0x181278a77: add r14, r9
    r14 = t1;

    // 0x181278a93: mov r9, r15
    r9 = v3379;

    // 0x181278a96: xor r9, r8
    r9 = v3657;

    // 0x181278a9d: mov rcx, r9
    rcx = v3668;

    // 0x181278aa4: mov r11, r9
    r11 = v3668;

    // 0x181278acf: mov r10, rcx
    r10 = v3729;

    // 0x181278ae0: mov r9, r15
    r9 = v3379;

    // 0x181278ae3: xor r9, r8
    r9 = v3749;

    // 0x181278aea: mov rcx, r9
    rcx = v3760;

    // 0x181278af1: mov rdi, r9
    rdi = v3760;

    // 0x181278b05: mov rbx, r15
    rbx = v3379;

    // 0x181278b08: xor rbx, r11
    rbx = v3789;

    // 0x181278b0f: mov rcx, rbx
    rcx = v3800;

    // 0x181278b16: mov r14, rbx
    r14 = v3800;

    // 0x181278b48: mov r11, r15
    r11 = v3379;

    // 0x181278b4b: xor r11, r8
    r11 = v3867;

    // 0x181278b52: mov rcx, r11
    rcx = v3878;

    // 0x181278b59: mov rbx, r11
    rbx = v3878;

    // 0x181278b92: sub r8, rsi
    r8 = v3958;

    // 0x181278ba9: mov r11, r15
    r11 = v3379;

    // 0x181278bb3: xor r11, r9
    r11 = v3981;

    // 0x181278bba: mov rcx, r11
    rcx = v4003;

    // 0x181278bc1: mov r14, r11
    r14 = v4003;

    // 0x181278bf4: mov r11, r9
    r11 = v4073;

    // 0x181278c05: mov r9, r15
    r9 = v3379;

    // 0x181278c08: xor r9, rdx
    r9 = v4093;

    // 0x181278c0f: mov rcx, r9
    rcx = v4104;

    // 0x181278c16: mov r10, r9
    r10 = v4104;

    // 0x181278c2e: add r8, rsi
    r8 = v3934;

    // 0x181278c31: mov rcx, r10
    rcx = v4144;

    // 0x181278c34: sub rcx, r8
    rcx = v4170;

    // 0x181278c4e: mov r9, r13
    r9 = v3186;

    // 0x181278c51: xor r9, rdi
    r9 = v4190;

    // 0x181278c58: mov rcx, r9
    rcx = v4201;

    // 0x181278c5f: mov rdx, r9
    rdx = v4201;

    // 0x181278c6d: add r12, r8
    r12 = v4162;

    // 0x181278c81: mov r9, r13
    r9 = v3186;

    // 0x181278c84: xor r9, rdi
    r9 = v4253;

    // 0x181278c8b: mov rcx, r9
    rcx = v4264;

    // 0x181278c92: mov r8, r9
    r8 = v4264;

    // 0x181278cb0: mov r9, r13
    r9 = v3186;

    // 0x181278cb3: xor r9, rdi
    r9 = v4311;

    // 0x181278cba: mov rcx, r9
    rcx = v4322;

    // 0x181278cc1: mov r11, r9
    r11 = v4322;

    // 0x181278cef: mov rsi, qword ptr [rbp - 8]
    rsi = v2898;

    // 0x181278cf7: mov r10, rax
    r10 = v3599;

    // 0x181278d08: sub rdi, r12
    rdi = v4411;

    // 0x181278d2c: mov r9, r13
    r9 = v3186;

    // 0x181278d2f: xor r9, rax
    r9 = v4454;

    // 0x181278d36: mov rcx, r9
    rcx = v4465;

    // 0x181278d3d: mov r11, r9
    r11 = v4465;

    // 0x181278d6b: mov rdx, rcx
    rdx = v4528;

    // 0x181278d78: mov r9, r13
    r9 = v3186;

    // 0x181278d7b: xor r9, rax
    r9 = v4537;

    // 0x181278d82: mov rcx, r9
    rcx = v4548;

    // 0x181278d89: mov rsi, r9
    rsi = v4548;

    // 0x181278d9d: mov rax, rsi
    rax = v4588;

    // 0x181278da0: sub rax, r12
    rax = v4595;

    // 0x181278da3: sub rax, rdi
    rax = v4597;

    // 0x181278dbd: mov rbx, r13
    rbx = v3186;

    // 0x181278dc0: xor rbx, r8
    rbx = v4623;

    // 0x181278dc7: mov rcx, rbx
    rcx = v4634;

    // 0x181278dce: mov r11, rbx
    r11 = v4634;

    // 0x181278de2: mov r15, r13
    r15 = v3186;

    // 0x181278de5: xor r15, r14
    r15 = v4663;

    // 0x181278dec: mov rcx, r15
    rcx = v4674;

    // 0x181278df3: mov rax, r15
    rax = v4674;

    // 0x181278e25: mov rbx, r13
    rbx = v3186;

    // 0x181278e28: xor rbx, r11
    rbx = v4741;

    // 0x181278e2f: mov rcx, rbx
    rcx = v4752;

    // 0x181278e36: mov r14, rbx
    r14 = v4752;

    // 0x181278e5b: mov r15, rdx
    r15 = v4535;

    // 0x181278e61: mov r10, qword ptr [rbp - 0x10]
    r10 = v2967;

    // 0x181278e6c: add rdx, r12
    rdx = v4234;

    // 0x181278e79: sub r11, rdx
    r11 = v4835;

    // 0x181278e9a: mov r10, r13
    r10 = v3186;

    // 0x181278e9d: xor r10, r8
    r10 = v4878;

    // 0x181278ea4: mov rcx, r10
    rcx = v4889;

    // 0x181278eab: mov r14, r10
    r14 = v4889;

    // 0x181278edc: mov r14, r8
    r14 = v4952;

    // 0x181278ee9: xor r13, r10
    r13 = v4961;

    // 0x181278ef0: mov rcx, r13
    rcx = v4970;

    // 0x181278ef7: mov r8, r13
    r8 = v4970;

    // 0x181278f0f: mov rax, r8
    rax = v5010;

    // 0x181278f12: sub rax, r12
    rax = v5028;

    // 0x181278f15: sub rax, rdi
    rax = v5030;

    // 0x181278f18: sub rax, r9
    rax = v5038;

    // 0x181278f1b: sub rax, r11
    rax = v5046;

    // 0x181278f2b: add rdx, qword ptr [rbp - 0x50]
    rdx = v2792;

    // 0x181278f2f: add rdx, r11
    rdx = v5072;

    // 0x181278f36: add rdx, rcx
    rdx = v5080;

    // 0x181278f50: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2673;

    // 0x181278f8c: add r10, rsi
    r10 = v5181;

    // 0x181278f94: sub rsi, r10
    rsi = v5177;

    // 0x181278fa1: add rax, rsi
    rax = v5203;

    // 0x181278fa4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4073;

    // 0x181278fb0: sub rsi, rax
    rsi = v5195;

    // 0x181278fbd: add rcx, rsi
    rcx = v5238;

    // 0x181278fc0: mov rax, qword ptr [rbp - 0x88]
    rax = v4421;

    // 0x181278fcf: sub rsi, rcx
    rsi = v5230;

    // 0x181278fdc: add rcx, rsi
    rcx = v5273;

    // 0x181278fe7: mov r13, r15
    r13 = v4812;

    // 0x181278fea: or r13, rax
    r13 = v5248;

    // 0x181278fed: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2805;

    // 0x181278ff1: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3084;

    // 0x181278ff8: sub rcx, rdi
    rcx = t2;

    // 0x181278ffb: mov rax, rdx
    rax = v5213;

    // 0x181278ffe: mov r8, rdx
    r8 = v5213;

    // 0x181279005: add rdi, rax
    rdi = v5309;

    // 0x181279008: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3136;

    // 0x18127900f: sub rdx, rdi
    rdx = t3;

    // 0x181279016: add rax, rdx
    rax = v5345;

    // 0x181279019: sub rcx, rax
    rcx = v5311;

    // 0x18127901c: mov rax, qword ptr [rbp - 0xc0]
    rax = v3149;

    // 0x181279027: sub rax, rdi
    rax = t4;

    // 0x18127902a: sub rax, rdx
    rax = v5384;

    // 0x18127902d: add rdx, rdi
    rdx = v5327;

    // 0x181279030: mov r15, qword ptr [rbp - 8]
    r15 = v4845;

    // 0x181279038: sub rcx, rax
    rcx = v5357;

    // 0x18127903b: add rdx, rax
    rdx = v5400;

    // 0x18127903e: mov r9, r14
    r9 = v4959;

    // 0x181279049: add rdx, rcx
    rdx = v5422;

    // 0x18127905a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3599;

    // 0x18127908c: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2982;

    // 0x181279093: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3162;

    // 0x18127909a: sub rcx, rdx
    rcx = t5;

    // 0x18127909d: mov rax, r8
    rax = v5321;

    // 0x1812790a4: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3097;

    // 0x1812790ab: mov r14, r8
    r14 = v5535;

    // 0x1812790ae: sub r14, rdx
    r14 = t6;

    // 0x1812790b1: lea r12, [r11 + r14]
    r12 = t7;

    // 0x1812790b5: sub r12, rax
    r12 = v5547;

    // 0x1812790bc: add r14, rdi
    r14 = t8;

    // 0x1812790bf: sub r14, rax
    r14 = v5561;

    // 0x1812790c2: add rax, r12
    rax = v5557;

    // 0x1812790c5: sub r14, r12
    r14 = v5569;

    // 0x1812790c8: add rdx, rax
    rdx = v5519;

    // 0x1812790cb: sub rcx, rax
    rcx = v5521;

    // 0x1812790d2: add rdx, r14
    rdx = v5593;

    // 0x1812790d5: sub rcx, r14
    rcx = v5601;

    // 0x1812790dc: add rcx, rdx
    rcx = v5613;

    // 0x1812790e3: mov r15, rbx
    r15 = v5129;

    // 0x1812790f0: mov rax, qword ptr [rbp - 0x28]
    rax = v3599;

    // 0x18127911e: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3030;

    // 0x181279125: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3379;

    // 0x18127912c: sub r9, rdi
    r9 = v5694;

    // 0x18127912f: mov r14, qword ptr [rbp - 0x20]
    r14 = v4073;

    // 0x18127913b: sub rcx, rdi
    rcx = v5712;

    // 0x18127913e: sub rcx, r14
    rcx = v5714;

    // 0x181279149: mov rbx, r8
    rbx = v5535;

    // 0x18127914c: sub rax, rdi
    rax = v5734;

    // 0x18127914f: sub rax, r14
    rax = v5738;

    // 0x181279152: add r14, rcx
    r14 = v5730;

    // 0x181279155: sub rax, rcx
    rax = v5746;

    // 0x18127915c: sub r9, r14
    r9 = v5698;

    // 0x18127915f: mov rdi, qword ptr [rbp - 8]
    rdi = v4845;

    // 0x181279167: add rcx, rax
    rcx = v5782;

    // 0x18127916a: sub r9, rax
    r9 = v5772;

    // 0x18127916d: mov r8, qword ptr [rbp - 0x58]
    r8 = v4959;

    // 0x181279175: add r9, rcx
    r9 = v5786;

    // 0x181279178: mov r14, r15
    r14 = v5652;

    // 0x181279182: mov rax, rbx
    rax = v5736;

    // 0x181279185: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3059;

    // 0x18127918c: sub rax, rcx
    rax = t9;

    // 0x18127918f: add rdx, rax
    rdx = t10;

    // 0x181279192: add rax, r12
    rax = t11;

    // 0x181279199: sub rax, rdx
    rax = v5849;

    // 0x1812791a0: mov r15, rdi
    r15 = v5780;

    // 0x1812791a3: add rax, rdx
    rax = v5857;

    // 0x1812791a6: add rcx, rax
    rcx = v5831;

    // 0x1812791b0: add rax, rcx
    rax = v5883;

    // 0x1812791ba: mov rcx, qword ptr [rbp - 0x48]
    rcx = t12;

    // 0x1812791c3: mov rax, qword ptr [rbp - 0xa0]
    rax = v3581;

    // 0x1812791ca: add rax, rcx
    rax = v5928;

    // 0x1812791cd: mov rdx, rcx
    rdx = v5924;

    // 0x1812791d0: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3110;

    // 0x1812791d7: sub r12, rax
    r12 = t13;

    // 0x1812791da: mov rdi, rax
    rdi = v5930;

    // 0x1812791e7: add r12, rax
    r12 = t14;

    // 0x1812791ea: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3622;

    // 0x1812791f1: sub rcx, rdx
    rcx = v5962;

    // 0x1812791f4: mov rax, qword ptr [rbp - 0x20]
    rax = v4073;

    // 0x1812791fc: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3123;

    // 0x181279203: sub rbx, rdx
    rbx = t15;

    // 0x181279206: add r11, rbx
    r11 = t16;

    // 0x18127920d: or r13, r15
    r13 = v5873;

    // 0x181279210: sub rcx, rax
    rcx = v5964;

    // 0x181279217: sub r12, rax
    r12 = v5954;

    // 0x18127921a: add rax, rdi
    rax = v5950;

    // 0x18127921d: sub r12, rcx
    r12 = v6019;

    // 0x181279220: add rax, rcx
    rax = v6027;

    // 0x181279234: add rcx, r12
    rcx = v6053;

    // 0x18127923e: add rbx, qword ptr [rbp - 0x18]
    rbx = t17;

    // 0x181279242: sub rbx, r11
    rbx = v6084;

    // 0x181279249: add rbx, r11
    rbx = v5996;

    // 0x18127924c: mov rcx, rdx
    rcx = v5978;

    // 0x18127924f: add rcx, rbx
    rcx = v6112;

    // 0x181279259: mov rdi, r8
    rdi = v5802;

    // 0x18127925c: add rbx, rcx
    rbx = v6114;

    // 0x181279266: mov r12, r14
    r12 = v5816;

    // 0x181279269: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4144;

    // 0x18127926d: mov rax, qword ptr [rbp - 0x10]
    rax = v5010;

    // 0x181279274: mov r9, qword ptr [rbp - 0x78]
    r9 = v5160;

    // 0x181279278: sub rax, r9
    rax = v6161;

    // 0x18127927b: mov rdx, rax
    rdx = v6171;

    // 0x18127928f: add rcx, r9
    rcx = v6191;

    // 0x181279292: mov rdx, rcx
    rdx = v6199;

    // 0x1812792a6: add rcx, rax
    rcx = v6211;

    // 0x1812792bf: mov r8, qword ptr [rbp - 0x60]
    r8 = v5283;

    // 0x1812792c3: sub rsi, r8
    rsi = v5265;

    // 0x1812792d0: add rcx, rsi
    rcx = v6258;

    // 0x1812792d7: mov r9, qword ptr [rbp - 0x80]
    r9 = v5092;

    // 0x1812792e8: sub rsi, rcx
    rsi = v6250;

    // 0x1812792eb: add rsi, rdx
    rsi = v6274;

    // 0x1812792f2: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2848;

    // 0x181279303: add r10, rax
    r10 = v6244;

    // 0x181279306: add r10, qword ptr [rbp - 0x70]
    r10 = v5215;

    // 0x18127930a: add r10, qword ptr [rbp - 0x68]
    r10 = v5250;

    // 0x18127930e: add r10, r8
    r10 = v6248;

    // 0x181279311: add r10, rcx
    r10 = v6268;

    // 0x181279314: add r10, rsi
    r10 = v6300;

    // 0x181279321: add rax, r10
    rax = v6370;

    // 0x18127932e: pop rbp
    rbp = v2057;

    // 0x180405d1c: mov rsp, r12
    rsp = v6155;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5447;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5633;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5808;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5903;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6065;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6136;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6430;

    // 0x18014a178: mov rax, rcx
    rax = v6428;

    // 0x18014a185: mov rsi, rcx
    rsi = v6428;

    // 0x18014a188: imul rsi, r11
    rsi = t18;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6536;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t19;

    // 0x18014a193: mov rcx, rsi
    rcx = v6536;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t20;

    // 0x18014a19a: shr rdx, cl
    rdx = t21;

    // 0x18014a19d: xor rdx, rsi
    rdx = t22;

    // 0x18014a1a0: imul rdx, r11
    rdx = t23;

    // 0x18014a1a4: xor rdx, rax
    rdx = t24;

    // 0x18014a1b1: imul rax, rdx
    rax = t25;

    // 0x18014a1bf: xor rcx, rax
    rcx = t26;

    // 0x18014a1d1: imul rdx, rax
    rdx = t27;

    // 0x18014a1df: xor rsi, rdx
    rsi = t28;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6591;

    // 0x18014a1ea: mov rax, r11
    rax = v6621;

    // 0x18014a1f0: div r8
    rax = t29;
    rdx = t30;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t31;
    *(uint8_t*)0x7fff001fee4e = t32;
    *(uint8_t*)0x7fff001fee4d = t33;
    *(uint8_t*)0x7fff001fee4c = t34;
    *(uint8_t*)0x7fff001fee4b = t35;
    *(uint8_t*)0x7fff001fee4a = t36;
    *(uint8_t*)0x7fff001fee49 = t37;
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
    *(uint8_t*)0x7fff001fee7f = t38;
    *(uint8_t*)0x7fff001fee7e = t39;
    *(uint8_t*)0x7fff001fee7d = t40;
    *(uint8_t*)0x7fff001fee7c = t41;
    *(uint8_t*)0x7fff001fee7b = t42;
    *(uint8_t*)0x7fff001fee7a = t43;
    *(uint8_t*)0x7fff001fee79 = t44;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t45;
    *(uint8_t*)0x7fff001fee26 = t46;
    *(uint8_t*)0x7fff001fee25 = t47;
    *(uint8_t*)0x7fff001fee24 = t48;
    *(uint8_t*)0x7fff001fee23 = t49;
    *(uint8_t*)0x7fff001fee22 = t50;
    *(uint8_t*)0x7fff001fee21 = t51;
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
    *(uint8_t*)0x7fff001feebf = t52;
    *(uint8_t*)0x7fff001feebe = t53;
    *(uint8_t*)0x7fff001feebd = t54;
    *(uint8_t*)0x7fff001feebc = t55;
    *(uint8_t*)0x7fff001feebb = t56;
    *(uint8_t*)0x7fff001feeba = t57;
    *(uint8_t*)0x7fff001feeb9 = t58;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t59;
    *(uint8_t*)0x7fff001feec6 = t60;
    *(uint8_t*)0x7fff001feec5 = t61;
    *(uint8_t*)0x7fff001feec4 = t62;
    *(uint8_t*)0x7fff001feec3 = t63;
    *(uint8_t*)0x7fff001feec2 = t64;
    *(uint8_t*)0x7fff001feec1 = t65;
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
    *(uint8_t*)0x7fff001feee7 = t66;
    *(uint8_t*)0x7fff001feee6 = t67;
    *(uint8_t*)0x7fff001feee5 = t68;
    *(uint8_t*)0x7fff001feee4 = t69;
    *(uint8_t*)0x7fff001feee3 = t70;
    *(uint8_t*)0x7fff001feee2 = t71;
    *(uint8_t*)0x7fff001feee1 = t72;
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
    *(uint8_t*)0x7fff001feeff = t73;
    *(uint8_t*)0x7fff001feefe = t74;
    *(uint8_t*)0x7fff001feefd = t75;
    *(uint8_t*)0x7fff001feefc = t76;
    *(uint8_t*)0x7fff001feefb = t77;
    *(uint8_t*)0x7fff001feefa = t78;
    *(uint8_t*)0x7fff001feef9 = t79;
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
    *(uint8_t*)0x7fff001fef0f = t80;
    *(uint8_t*)0x7fff001fef0e = t81;
    *(uint8_t*)0x7fff001fef0d = t82;
    *(uint8_t*)0x7fff001fef0c = t83;
    *(uint8_t*)0x7fff001fef0b = t84;
    *(uint8_t*)0x7fff001fef0a = t85;
    *(uint8_t*)0x7fff001fef09 = t86;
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
    *(uint8_t*)0x7fff001fef37 = t87;
    *(uint8_t*)0x7fff001fef36 = t88;
    *(uint8_t*)0x7fff001fef35 = t89;
    *(uint8_t*)0x7fff001fef34 = t90;
    *(uint8_t*)0x7fff001fef33 = t91;
    *(uint8_t*)0x7fff001fef32 = t92;
    *(uint8_t*)0x7fff001fef31 = t93;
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
    *(uint8_t*)0x7fff001fef67 = t94;
    *(uint8_t*)0x7fff001fef66 = t95;
    *(uint8_t*)0x7fff001fef65 = t96;
    *(uint8_t*)0x7fff001fef64 = t97;
    *(uint8_t*)0x7fff001fef63 = t98;
    *(uint8_t*)0x7fff001fef62 = t99;
    *(uint8_t*)0x7fff001fef61 = t100;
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
    *(uint8_t*)0x7fff001fef7f = t101;
    *(uint8_t*)0x7fff001fef7e = t102;
    *(uint8_t*)0x7fff001fef7d = t103;
    *(uint8_t*)0x7fff001fef7c = t104;
    *(uint8_t*)0x7fff001fef7b = t105;
    *(uint8_t*)0x7fff001fef7a = t106;
    *(uint8_t*)0x7fff001fef79 = t107;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t108;
    *(uint8_t*)0x7fff001fefbe = t109;
    *(uint8_t*)0x7fff001fefbd = t110;
    *(uint8_t*)0x7fff001fefbc = t111;
    *(uint8_t*)0x7fff001fefbb = t112;
    *(uint8_t*)0x7fff001fefba = t113;
    *(uint8_t*)0x7fff001fefb9 = t114;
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

    // 0x1803ab7ad: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18003b09c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18003b0ad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18127875d: push rbp
    *(uint8_t*)0x7fff001fee37 = t108;
    *(uint8_t*)0x7fff001fee36 = t109;
    *(uint8_t*)0x7fff001fee35 = t110;
    *(uint8_t*)0x7fff001fee34 = t111;
    *(uint8_t*)0x7fff001fee33 = t112;
    *(uint8_t*)0x7fff001fee32 = t113;
    *(uint8_t*)0x7fff001fee31 = t114;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18127876c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xe1;
    *(uint8_t*)0x7fff001fede6 = 0xc7;
    *(uint8_t*)0x7fff001fede5 = 0x8a;
    *(uint8_t*)0x7fff001fede4 = 0xd4;
    *(uint8_t*)0x7fff001fede3 = 0x70;
    *(uint8_t*)0x7fff001fede2 = 0xb6;
    *(uint8_t*)0x7fff001fede1 = 0x8;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x181278775: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t115;
    *(uint8_t*)0x7fff001fee1e = t116;
    *(uint8_t*)0x7fff001fee1d = t117;
    *(uint8_t*)0x7fff001fee1c = t118;
    *(uint8_t*)0x7fff001fee1b = t119;
    *(uint8_t*)0x7fff001fee1a = t120;
    *(uint8_t*)0x7fff001fee19 = t121;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x18127879a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa05c85cf93348f22;

    // 0x1812787d2: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x426fa2c39a921574;

    // 0x1812787fc: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2898;

    // 0x18127880d: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x1e6d8fad4b6a9c3a;

    // 0x181278817: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2967;

    // 0x181278820: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t122;
    *(uint8_t*)0x7fff001fed5e = t123;
    *(uint8_t*)0x7fff001fed5d = t124;
    *(uint8_t*)0x7fff001fed5c = t125;
    *(uint8_t*)0x7fff001fed5b = t126;
    *(uint8_t*)0x7fff001fed5a = t127;
    *(uint8_t*)0x7fff001fed59 = t128;
    *(uint64_t*)0x7fff001fed58 = v2982;

    // 0x18127884f: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t129;
    *(uint8_t*)0x7fff001fed56 = t130;
    *(uint8_t*)0x7fff001fed55 = t131;
    *(uint8_t*)0x7fff001fed54 = t132;
    *(uint8_t*)0x7fff001fed53 = t133;
    *(uint8_t*)0x7fff001fed52 = t134;
    *(uint8_t*)0x7fff001fed51 = t135;
    *(uint64_t*)0x7fff001fed50 = v3030;

    // 0x181278864: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t136;
    *(uint8_t*)0x7fff001fed4e = t137;
    *(uint8_t*)0x7fff001fed4d = t138;
    *(uint8_t*)0x7fff001fed4c = t139;
    *(uint8_t*)0x7fff001fed4b = t140;
    *(uint8_t*)0x7fff001fed4a = t141;
    *(uint8_t*)0x7fff001fed49 = t142;
    *(uint64_t*)0x7fff001fed48 = v3059;

    // 0x18127887a: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t143;
    *(uint8_t*)0x7fff001fed7e = t144;
    *(uint8_t*)0x7fff001fed7d = t145;
    *(uint8_t*)0x7fff001fed7c = t146;
    *(uint8_t*)0x7fff001fed7b = t147;
    *(uint8_t*)0x7fff001fed7a = t148;
    *(uint8_t*)0x7fff001fed79 = t149;
    *(uint64_t*)0x7fff001fed78 = v3084;

    // 0x181278889: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v3097;

    // 0x181278898: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t150;
    *(uint8_t*)0x7fff001fed46 = t151;
    *(uint8_t*)0x7fff001fed45 = t152;
    *(uint8_t*)0x7fff001fed44 = t153;
    *(uint8_t*)0x7fff001fed43 = t154;
    *(uint8_t*)0x7fff001fed42 = t155;
    *(uint8_t*)0x7fff001fed41 = t156;
    *(uint64_t*)0x7fff001fed40 = v3110;

    // 0x1812788a7: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t157;
    *(uint8_t*)0x7fff001fed3e = t158;
    *(uint8_t*)0x7fff001fed3d = t159;
    *(uint8_t*)0x7fff001fed3c = t160;
    *(uint8_t*)0x7fff001fed3b = t161;
    *(uint8_t*)0x7fff001fed3a = t162;
    *(uint8_t*)0x7fff001fed39 = t163;
    *(uint64_t*)0x7fff001fed38 = v3123;

    // 0x1812788b6: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v3136;

    // 0x1812788c5: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t164;
    *(uint8_t*)0x7fff001fed76 = t165;
    *(uint8_t*)0x7fff001fed75 = t166;
    *(uint8_t*)0x7fff001fed74 = t167;
    *(uint8_t*)0x7fff001fed73 = t168;
    *(uint8_t*)0x7fff001fed72 = t169;
    *(uint8_t*)0x7fff001fed71 = t170;
    *(uint64_t*)0x7fff001fed70 = v3149;

    // 0x1812788d4: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t171;
    *(uint8_t*)0x7fff001fed6e = t172;
    *(uint8_t*)0x7fff001fed6d = t173;
    *(uint8_t*)0x7fff001fed6c = t174;
    *(uint8_t*)0x7fff001fed6b = t175;
    *(uint8_t*)0x7fff001fed6a = t176;
    *(uint8_t*)0x7fff001fed69 = t177;
    *(uint64_t*)0x7fff001fed68 = v3162;

    // 0x1812788db: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1812788f9: mov qword ptr [rsi + rcx], r13
    *(uint8_t*)0x1803208bf = 0x0;
    *(uint8_t*)0x1803208be = 0x0;
    *(uint8_t*)0x1803208bd = 0x0;
    *(uint8_t*)0x1803208bc = 0x0;
    *(uint8_t*)0x1803208bb = 0x0;
    *(uint8_t*)0x1803208ba = 0x0;
    *(uint8_t*)0x1803208b9 = 0x0;
    *(uint64_t*)0x1803208b8 = v3186;

    // 0x181278935: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v2848;

    // 0x181278a5c: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x1c;
    *(uint8_t*)0x7fff001fed96 = 0xfb;
    *(uint8_t*)0x7fff001fed95 = 0x33;
    *(uint8_t*)0x7fff001fed94 = 0x9d;
    *(uint8_t*)0x7fff001fed93 = 0x87;
    *(uint8_t*)0x7fff001fed92 = 0x5b;
    *(uint8_t*)0x7fff001fed91 = 0xc;
    *(uint64_t*)0x7fff001fed90 = v3581;

    // 0x181278a73: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3603;

    // 0x181278a7a: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t178;
    *(uint8_t*)0x7fff001fed8e = t179;
    *(uint8_t*)0x7fff001fed8d = t180;
    *(uint8_t*)0x7fff001fed8c = t181;
    *(uint8_t*)0x7fff001fed8b = t182;
    *(uint8_t*)0x7fff001fed8a = t183;
    *(uint8_t*)0x7fff001fed89 = t184;
    *(uint64_t*)0x7fff001fed88 = v3622;

    // 0x181278ac2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3a1e2c686e457d4d;

    // 0x181278ad2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3729;

    // 0x181278b84: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3940;

    // 0x181278bac: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3379;

    // 0x181278be1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5a00020f423fd146;

    // 0x181278bf7: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4073;

    // 0x181278c2a: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0xe3;
    *(uint8_t*)0x7fff001fee06 = 0x9d;
    *(uint8_t*)0x7fff001fee05 = 0x27;
    *(uint8_t*)0x7fff001fee04 = 0xfb;
    *(uint8_t*)0x7fff001fee03 = 0xaa;
    *(uint8_t*)0x7fff001fee02 = 0xd9;
    *(uint8_t*)0x7fff001fee01 = 0xe;
    *(uint64_t*)0x7fff001fee00 = v4144;

    // 0x181278cfa: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x17;
    *(uint8_t*)0x7fff001fee0e = 0x6e;
    *(uint8_t*)0x7fff001fee0d = 0x58;
    *(uint8_t*)0x7fff001fee0c = 0x66;
    *(uint8_t*)0x7fff001fee0b = 0xa5;
    *(uint8_t*)0x7fff001fee0a = 0x6f;
    *(uint8_t*)0x7fff001fee09 = 0xf7;
    *(uint64_t*)0x7fff001fee08 = v3599;

    // 0x181278d0e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4421;

    // 0x181278d5b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2f5540f3986597f2;

    // 0x181278e7f: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4845;

    // 0x181278ec9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3ac1fc123ec45ea8;

    // 0x181278f0b: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x2f;
    *(uint8_t*)0x7fff001fee26 = 0x5;
    *(uint8_t*)0x7fff001fee25 = 0xae;
    *(uint8_t*)0x7fff001fee24 = 0xac;
    *(uint8_t*)0x7fff001fee23 = 0x1a;
    *(uint8_t*)0x7fff001fee22 = 0x65;
    *(uint8_t*)0x7fff001fee21 = 0x9b;
    *(uint64_t*)0x7fff001fee20 = v5010;

    // 0x181278f39: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xe1;
    *(uint8_t*)0x7fff001fedb6 = 0xc7;
    *(uint8_t*)0x7fff001fedb5 = 0x8a;
    *(uint8_t*)0x7fff001fedb4 = 0xd4;
    *(uint8_t*)0x7fff001fedb3 = 0x70;
    *(uint8_t*)0x7fff001fedb2 = 0xb6;
    *(uint8_t*)0x7fff001fedb1 = 0x8;
    *(uint64_t*)0x7fff001fedb0 = v5092;

    // 0x181278f57: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = 0xfe;
    *(uint8_t*)0x7fff001fee46 = 0xb3;
    *(uint8_t*)0x7fff001fee45 = 0x84;
    *(uint8_t*)0x7fff001fee44 = 0xe6;
    *(uint8_t*)0x7fff001fee43 = 0xdd;
    *(uint8_t*)0x7fff001fee42 = 0x48;
    *(uint8_t*)0x7fff001fee41 = 0x74;
    *(uint64_t*)0x7fff001fee40 = v5121;

    // 0x181278f6f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5160;

    // 0x181278fac: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5215;

    // 0x181278fcb: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5250;

    // 0x181278fe3: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5283;

    // 0x181279023: add qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t185;
    *(uint8_t*)0x7fff001fedee = t186;
    *(uint8_t*)0x7fff001feded = t187;
    *(uint8_t*)0x7fff001fedec = t188;
    *(uint8_t*)0x7fff001fedeb = t189;
    *(uint8_t*)0x7fff001fedea = t190;
    *(uint8_t*)0x7fff001fede9 = t191;
    *(uint64_t*)0x7fff001fede8 = t12;

    // 0x181279041: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4959;

    // 0x18127904c: mov qword ptr [rbx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t192;
    *(uint8_t*)0x7fff001fee7e = t193;
    *(uint8_t*)0x7fff001fee7d = t194;
    *(uint8_t*)0x7fff001fee7c = t195;
    *(uint8_t*)0x7fff001fee7b = t196;
    *(uint8_t*)0x7fff001fee7a = t197;
    *(uint8_t*)0x7fff001fee79 = t198;
    *(uint64_t*)0x7fff001fee78 = v5447;

    // 0x181279088: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x6b;
    *(uint8_t*)0x7fff001fee1e = 0x49;
    *(uint8_t*)0x7fff001fee1d = 0x30;
    *(uint8_t*)0x7fff001fee1c = 0x29;
    *(uint8_t*)0x7fff001fee1b = 0xc3;
    *(uint8_t*)0x7fff001fee1a = 0xcc;
    *(uint8_t*)0x7fff001fee19 = 0x31;
    *(uint64_t*)0x7fff001fee18 = v5498;

    // 0x1812790df: mov qword ptr [rbx + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t199;
    *(uint8_t*)0x7fff001feebe = t200;
    *(uint8_t*)0x7fff001feebd = t201;
    *(uint8_t*)0x7fff001feebc = t202;
    *(uint8_t*)0x7fff001feebb = t203;
    *(uint8_t*)0x7fff001feeba = t204;
    *(uint8_t*)0x7fff001feeb9 = t205;
    *(uint64_t*)0x7fff001feeb8 = v5633;

    // 0x18127917b: mov qword ptr [r15 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v5808;

    // 0x1812791b3: mov qword ptr [r14 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t206;
    *(uint8_t*)0x7fff001feee6 = t207;
    *(uint8_t*)0x7fff001feee5 = t208;
    *(uint8_t*)0x7fff001feee4 = t209;
    *(uint8_t*)0x7fff001feee3 = t210;
    *(uint8_t*)0x7fff001feee2 = t211;
    *(uint8_t*)0x7fff001feee1 = t212;
    *(uint64_t*)0x7fff001feee0 = v5903;

    // 0x181279237: mov qword ptr [r14 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0x3;
    *(uint8_t*)0x7fff001fef0e = 0x5f;
    *(uint8_t*)0x7fff001fef0d = 0xeb;
    *(uint8_t*)0x7fff001fef0c = 0x69;
    *(uint8_t*)0x7fff001fef0b = 0x6c;
    *(uint8_t*)0x7fff001fef0a = 0x30;
    *(uint8_t*)0x7fff001fef09 = 0x9e;
    *(uint64_t*)0x7fff001fef08 = v6065;

    // 0x18127925f: mov qword ptr [r14 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t213;
    *(uint8_t*)0x7fff001fef36 = t214;
    *(uint8_t*)0x7fff001fef35 = t215;
    *(uint8_t*)0x7fff001fef34 = t216;
    *(uint8_t*)0x7fff001fef33 = t217;
    *(uint8_t*)0x7fff001fef32 = t218;
    *(uint8_t*)0x7fff001fef31 = t219;
    *(uint64_t*)0x7fff001fef30 = v6136;

    // 0x1812792a9: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xbc;
    *(uint8_t*)0x7fff001fefde = 0x8e;
    *(uint8_t*)0x7fff001fefdd = 0x2e;
    *(uint8_t*)0x7fff001fefdc = 0xc;
    *(uint8_t*)0x7fff001fefdb = 0xb1;
    *(uint8_t*)0x7fff001fefda = 0x81;
    *(uint8_t*)0x7fff001fefd9 = 0xd0;
    *(uint64_t*)0x7fff001fefd8 = v6223;

    // 0x180405d1f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x5d;
    *(uint64_t*)0x7fff001fee38 = 0x180405d24;

    // 0x180405d2c: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x5d;
    *(uint64_t*)0x7fff001feff8 = 0x180405d31;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t220;
    *(uint8_t*)0x7fff001feff6 = t221;
    *(uint8_t*)0x7fff001feff5 = t222;
    *(uint8_t*)0x7fff001feff4 = t223;
    *(uint8_t*)0x7fff001feff3 = t224;
    *(uint8_t*)0x7fff001feff2 = t225;
    *(uint8_t*)0x7fff001feff1 = t226;
    *(uint64_t*)0x7fff001feff0 = v6456;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t227;
    *(uint8_t*)0x7fff001fefee = t228;
    *(uint8_t*)0x7fff001fefed = t229;
    *(uint8_t*)0x7fff001fefec = t230;
    *(uint8_t*)0x7fff001fefeb = t231;
    *(uint8_t*)0x7fff001fefea = t232;
    *(uint8_t*)0x7fff001fefe9 = t233;
    *(uint64_t*)0x7fff001fefe8 = v6414;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t234;
    *(uint8_t*)0x7fff001fefe6 = t235;
    *(uint8_t*)0x7fff001fefe5 = t236;
    *(uint8_t*)0x7fff001fefe4 = t237;
    *(uint8_t*)0x7fff001fefe3 = t238;
    *(uint8_t*)0x7fff001fefe2 = t239;
    *(uint8_t*)0x7fff001fefe1 = t240;
    *(uint64_t*)0x7fff001fefe0 = v6448;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6442;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t241;
```
