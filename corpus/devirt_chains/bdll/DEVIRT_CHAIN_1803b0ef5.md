# Devirtualized pseudocode — chain bdll_1803b0ef5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b0ef5` |
| seed | `0xd5e26888375099b3` |
| insns_emulated | `10000` |
| expected_insns | `10139` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18103369a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 9277 |
| raw mem_writes | 4045 |
| stmts after lifting | 13322 |
| constant-only writes before fold | 10589 |
| constant-only writes after fold  | 10589 |
| byte-stores coalesced | 444 |
| stmts killed by DCE | 8314 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.28 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xb
   rdx = 0x0
   r12 = 0x1601c43e101429d9
   r13 = 0x3fff
   rsp = 0x7fff001fe7d0
   rip = 0x18103369d
```

## CSE common sub-expressions

```
    t1 = (v3092 - v2902)
    t2 = (v3094 + v3140)
    t3 = (v3184 - v2902)
    t4 = (v3186 + v3140)
    t5 = (v3088 + v3747)
    t6 = (v13307 ^ v13303)
    t7 = (v13309 * v13303)
    t8 = (v13320 >> 0x3c)
    t9 = (v13329 >> 0x20)
   t10 = (v13331 >> (zext<64>(extract<7:0>(v13322)) & 0x3f))
   t11 = (v13338 ^ v13316)
   t12 = (v13345 * v13303)
   t13 = (v13358 ^ v13356)
   t14 = (v13360 * v13356)
   t15 = (v13371 >> 0x3c)
   t16 = (v13380 >> 0x20)
   t17 = (v13382 >> (zext<64>(extract<7:0>(v13373)) & 0x3f))
   t18 = (v13389 ^ v13367)
   t19 = (v13396 * v13356)
   t20 = (v13403 ^ v13352)
   t21 = (v13414 ^ v13407)
   t22 = (v13425 ^ v13423)
   t23 = (v13427 * v13423)
   t24 = (v13438 >> 0x3c)
   t25 = (v13447 >> 0x20)
   t26 = (v13449 >> (zext<64>(extract<7:0>(v13440)) & 0x3f))
   t27 = (v13456 ^ v13434)
   t28 = (v13463 * v13423)
   t29 = (v13470 ^ v13352)
   t30 = (v13483 ^ v13481)
   t31 = (v13485 * v13481)
   t32 = (v13496 >> 0x3c)
   t33 = (v13505 >> 0x20)
   t34 = (v13507 >> (zext<64>(extract<7:0>(v13498)) & 0x3f))
   t35 = (v13521 ^ v13474)
   t36 = (v13523 | v13416)
   t37 = (v13514 ^ v13492)
   t38 = (v13537 * v13481)
   t39 = (v13544 ^ v13352)
   t40 = (v13555 ^ v13548)
   t41 = (v13557 | v13530)
   t42 = concat(0x0, ((v13612 == 1) ? 0x1 : 0x0))
   t43 = (v13305 ^ v13616)
   t44 = (v13618 * v13616)
   t45 = (v13629 >> 0x3c)
   t46 = (v13638 >> 0x20)
   t47 = (v13640 >> (zext<64>(extract<7:0>(v13631)) & 0x3f))
   t48 = (v13647 ^ v13625)
   t49 = (v13674 * v13616)
   t50 = (v13681 ^ v13352)
   t51 = (v13721 + v13713)
   t52 = concat(extract<63:8>(v13685), 0x0)
   t53 = zext<?>(v13953)
   t54 = (v43534 ^ v43542)
   t55 = (v43551 - v43544)
   t56 = (v43669 - v43671)
   t57 = (v43777 + v43779)
   t58 = extract<63:56>(v2059)
   t59 = extract<55:48>(v2059)
   t60 = extract<47:40>(v2059)
   t61 = extract<39:32>(v2059)
   t62 = extract<31:24>(v2059)
   t63 = extract<23:16>(v2059)
   t64 = extract<15:8>(v2059)
   t65 = extract<63:56>(v2050)
   t66 = extract<55:48>(v2050)
   t67 = extract<47:40>(v2050)
   t68 = extract<39:32>(v2050)
   t69 = extract<31:24>(v2050)
   t70 = extract<23:16>(v2050)
   t71 = extract<15:8>(v2050)
   t72 = extract<63:56>(v2056)
   t73 = extract<55:48>(v2056)
   t74 = extract<47:40>(v2056)
   t75 = extract<39:32>(v2056)
   t76 = extract<31:24>(v2056)
   t77 = extract<23:16>(v2056)
   t78 = extract<15:8>(v2056)
   t79 = extract<63:56>(v2048)
   t80 = extract<55:48>(v2048)
   t81 = extract<47:40>(v2048)
   t82 = extract<39:32>(v2048)
   t83 = extract<31:24>(v2048)
   t84 = extract<23:16>(v2048)
   t85 = extract<15:8>(v2048)
   t86 = extract<63:56>(v2049)
   t87 = extract<55:48>(v2049)
   t88 = extract<47:40>(v2049)
   t89 = extract<39:32>(v2049)
   t90 = extract<31:24>(v2049)
   t91 = extract<23:16>(v2049)
   t92 = extract<15:8>(v2049)
   t93 = extract<63:56>(v2055)
   t94 = extract<55:48>(v2055)
   t95 = extract<47:40>(v2055)
   t96 = extract<39:32>(v2055)
   t97 = extract<31:24>(v2055)
   t98 = extract<23:16>(v2055)
   t99 = extract<15:8>(v2055)
  t100 = extract<63:56>(v2054)
  t101 = extract<55:48>(v2054)
  t102 = extract<47:40>(v2054)
  t103 = extract<39:32>(v2054)
  t104 = extract<31:24>(v2054)
  t105 = extract<23:16>(v2054)
  t106 = extract<15:8>(v2054)
  t107 = extract<63:56>(v2051)
  t108 = extract<55:48>(v2051)
  t109 = extract<47:40>(v2051)
  t110 = extract<39:32>(v2051)
  t111 = extract<31:24>(v2051)
  t112 = extract<23:16>(v2051)
  t113 = extract<15:8>(v2051)
  t114 = extract<63:56>(v2247)
  t115 = extract<55:48>(v2247)
  t116 = extract<47:40>(v2247)
  t117 = extract<39:32>(v2247)
  t118 = extract<31:24>(v2247)
  t119 = extract<23:16>(v2247)
  t120 = extract<15:8>(v2247)
  t121 = extract<63:56>(v2058)
  t122 = extract<55:48>(v2058)
  t123 = extract<47:40>(v2058)
  t124 = extract<39:32>(v2058)
  t125 = extract<31:24>(v2058)
  t126 = extract<23:16>(v2058)
  t127 = extract<15:8>(v2058)
  t128 = extract<63:56>(v2053)
  t129 = extract<55:48>(v2053)
  t130 = extract<47:40>(v2053)
  t131 = extract<39:32>(v2053)
  t132 = extract<31:24>(v2053)
  t133 = extract<23:16>(v2053)
  t134 = extract<15:8>(v2053)
  t135 = extract<63:56>(v2057)
  t136 = extract<55:48>(v2057)
  t137 = extract<47:40>(v2057)
  t138 = extract<39:32>(v2057)
  t139 = extract<31:24>(v2057)
  t140 = extract<23:16>(v2057)
  t141 = extract<15:8>(v2057)
  t142 = extract<63:56>(v2818)
  t143 = extract<55:48>(v2818)
  t144 = extract<47:40>(v2818)
  t145 = extract<39:32>(v2818)
  t146 = extract<31:24>(v2818)
  t147 = extract<23:16>(v2818)
  t148 = extract<15:8>(v2818)
  t149 = extract<63:56>(v2857)
  t150 = extract<55:48>(v2857)
  t151 = extract<47:40>(v2857)
  t152 = extract<39:32>(v2857)
  t153 = extract<31:24>(v2857)
  t154 = extract<23:16>(v2857)
  t155 = extract<15:8>(v2857)
  t156 = extract<63:56>(v2956)
  t157 = extract<55:48>(v2956)
  t158 = extract<47:40>(v2956)
  t159 = extract<39:32>(v2956)
  t160 = extract<31:24>(v2956)
  t161 = extract<23:16>(v2956)
  t162 = extract<15:8>(v2956)
  t163 = extract<63:56>(v2986)
  t164 = extract<55:48>(v2986)
  t165 = extract<47:40>(v2986)
  t166 = extract<39:32>(v2986)
  t167 = extract<31:24>(v2986)
  t168 = extract<23:16>(v2986)
  t169 = extract<15:8>(v2986)
  t170 = extract<63:56>(v3766)
  t171 = extract<55:48>(v3766)
  t172 = extract<47:40>(v3766)
  t173 = extract<39:32>(v3766)
  t174 = extract<31:24>(v3766)
  t175 = extract<23:16>(v3766)
  t176 = extract<15:8>(v3766)
  t177 = extract<63:56>(v13685)
  t178 = extract<55:48>(v13685)
  t179 = extract<47:40>(v13685)
  t180 = extract<39:32>(v13685)
  t181 = extract<31:24>(v13685)
  t182 = extract<23:16>(v13685)
  t183 = extract<15:8>(v13685)
  t184 = extract<31:0>(v13745)
  t185 = extract<63:56>(v43634)
  t186 = extract<55:48>(v43634)
  t187 = extract<47:40>(v43634)
  t188 = extract<39:32>(v43634)
  t189 = extract<31:24>(v43634)
  t190 = extract<23:16>(v43634)
  t191 = extract<15:8>(v43634)
  t192 = extract<63:56>(v43685)
  t193 = extract<55:48>(v43685)
  t194 = extract<47:40>(v43685)
  t195 = extract<39:32>(v43685)
  t196 = extract<31:24>(v43685)
  t197 = extract<23:16>(v43685)
  t198 = extract<15:8>(v43685)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a7d54a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181029b58: mov rbp, rsp
    rbp = v2783;

    // 0x181029b5b: sub rsp, 0x660
    rsp = 0x7fff001fe7d0;

    // 0x181029b62: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181029b6d: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x181029b91: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181029b9d: mov r15, qword ptr [r12 + 0x50]
    r15 = v2234;

    // 0x181029ba2: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x181029bd2: mov rdx, r15
    rdx = v2870;

    // 0x181029be2: mov r11, rdx
    r11 = v2917;

    // 0x181029bf9: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181029c0c: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x181029c1b: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x181029c48: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181029c75: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x181029c8b: mov r14, qword ptr [r12 + 0x78]
    r14 = v2048;

    // 0x181029c96: mov rax, rsi
    rax = v2818;

    // 0x181029c99: sub rax, r9
    rax = t1;

    // 0x181029c9c: mov rcx, r10
    rcx = v2891;

    // 0x181029cb3: mov rsi, rdi
    rsi = v2872;

    // 0x181029cc6: add rax, rdx
    rax = t2;

    // 0x181029cdf: mov rax, r8
    rax = v2986;

    // 0x181029ce2: sub rax, r9
    rax = t3;

    // 0x181029ce5: mov rcx, r10
    rcx = v2891;

    // 0x181029cf2: add rax, rdx
    rax = t4;

    // 0x181029d3a: mov rdx, r8
    rdx = v3264;

    // 0x181029d49: mov rcx, r8
    rcx = v3264;

    // 0x181029d6d: mov rdx, r8
    rdx = v3264;

    // 0x181029d87: mov rdx, r8
    rdx = v3264;

    // 0x181029d99: or rcx, rdx
    rcx = v3408;

    // 0x181029db6: or rcx, rdx
    rcx = v3424;

    // 0x181029db9: mov rdx, r12
    rdx = v3262;

    // 0x181029dc7: mov rbx, rdx
    rbx = v3449;

    // 0x181029dce: or rbx, rcx
    rbx = v3440;

    // 0x181029dd1: mov rdx, r8
    rdx = v3264;

    // 0x181029dd4: mov r11, r8
    r11 = v3264;

    // 0x181029ddb: mov rcx, rdx
    rcx = v3487;

    // 0x181029dde: mov r10, rdx
    r10 = v3487;

    // 0x181029df9: or rbx, rcx
    rbx = v3509;

    // 0x181029e2f: mov r8, rbx
    r8 = v3525;

    // 0x181029e32: mov rax, rbx
    rax = v3525;

    // 0x181029e35: xor r8, rdi
    r8 = v3592;

    // 0x181029e3c: mov rcx, r8
    rcx = v3605;

    // 0x181029e43: mov rbx, r8
    rbx = v3605;

    // 0x181029e6f: mov rdi, rax
    rdi = v3596;

    // 0x181029e72: xor rdi, rdx
    rdi = v3666;

    // 0x181029e79: mov rcx, rdi
    rcx = v3677;

    // 0x181029e80: mov r8, rdi
    r8 = v3677;

    // 0x181029ec0: add r14, rcx
    r14 = t5;

    // 0x181029eca: mov rcx, r11
    rcx = v3485;

    // 0x181029ee4: mov r10, rbx
    r10 = v3662;

    // 0x181029f0a: mov rdi, rax
    rdi = v3596;

    // 0x181029f0d: mov r14, rax
    r14 = v3596;

    // 0x181029f17: xor rdi, rdx
    rdi = v3850;

    // 0x181029f1e: mov rcx, rdi
    rcx = v3874;

    // 0x181029f25: mov r8, rdi
    r8 = v3874;

    // 0x181029f39: mov rax, r10
    rax = v3825;

    // 0x181029f65: mov rdi, r14
    rdi = v3854;

    // 0x181029f68: xor rdi, rdx
    rdi = v3950;

    // 0x181029f6f: mov rcx, rdi
    rcx = v3961;

    // 0x181029f76: mov r8, rdi
    r8 = v3961;

    // 0x181029fa5: mov rdi, r12
    rdi = v3262;

    // 0x181029fba: mov rcx, r11
    rcx = v3485;

    // 0x181029fd2: mov rcx, r12
    rcx = v3262;

    // 0x181029fec: mov rcx, r11
    rcx = v3485;

    // 0x18102a01a: mov rcx, r8
    rcx = v4219;

    // 0x18102a021: or rax, rcx
    rax = v4223;

    // 0x18102a033: mov rcx, r12
    rcx = v3262;

    // 0x18102a07a: or rax, r10
    rax = v4353;

    // 0x18102a088: mov r14, r12
    r14 = v3262;

    // 0x18102a0df: or rax, rcx
    rax = v4519;

    // 0x18102a0ec: mov rcx, r8
    rcx = v4552;

    // 0x18102a100: or rax, rcx
    rax = v4556;

    // 0x18102a156: or rax, r11
    rax = v4690;

    // 0x18102a1bb: or rax, rcx
    rax = v4856;

    // 0x18102a1d5: mov rcx, r8
    rcx = v4907;

    // 0x18102a1e9: or rax, rcx
    rax = v4911;

    // 0x18102a24a: or rax, r11
    rax = v5057;

    // 0x18102a2b2: or rax, rcx
    rax = v5218;

    // 0x18102a2bc: mov r10, rdi
    r10 = v5241;

    // 0x18102a2ca: mov rcx, rdi
    rcx = v5257;

    // 0x18102a2cd: mov r9, rdi
    r9 = v5257;

    // 0x18102a2e1: or rax, rcx
    rax = v5263;

    // 0x18102a2f0: mov r11, rsi
    r11 = v5247;

    // 0x18102a309: mov r14, r10
    r14 = v5245;

    // 0x18102a32a: mov r15, r11
    r15 = v5292;

    // 0x18102a3fc: mov r9, rax
    r9 = v5679;

    // 0x18102a3ff: mov rsi, rax
    rsi = v5679;

    // 0x18102a409: mov rcx, r9
    rcx = v5699;

    // 0x18102a410: mov rax, r9
    rax = v5699;

    // 0x18102a427: mov r10, rsi
    r10 = v5690;

    // 0x18102a431: mov rcx, r10
    rcx = v5746;

    // 0x18102a438: mov r11, r10
    r11 = v5746;

    // 0x18102a47c: mov r9, rsi
    r9 = v5690;

    // 0x18102a486: mov rcx, r9
    rcx = v5847;

    // 0x18102a48d: mov r10, r9
    r10 = v5847;

    // 0x18102a4cf: mov r9, rsi
    r9 = v5690;

    // 0x18102a4d9: mov rcx, r9
    rcx = v5951;

    // 0x18102a4e0: mov r10, r9
    r10 = v5951;

    // 0x18102a518: mov rdx, r13
    rdx = v5349;

    // 0x18102a51f: mov rcx, r8
    rcx = v5309;

    // 0x18102a528: mov rdi, rdx
    rdi = v6057;

    // 0x18102a537: mov r10, r13
    r10 = v5349;

    // 0x18102a53e: mov rdx, r8
    rdx = v5309;

    // 0x18102a55a: mov rcx, r10
    rcx = v6095;

    // 0x18102a565: mov r11, rcx
    r11 = v6165;

    // 0x18102a585: mov r11, r13
    r11 = v5349;

    // 0x18102a58c: mov r14, r8
    r14 = v5309;

    // 0x18102a6d3: mov rcx, r13
    rcx = v5349;

    // 0x18102a6df: mov rax, r8
    rax = v5309;

    // 0x18102a728: mov r9, r13
    r9 = v5349;

    // 0x18102a72f: mov r10, r8
    r10 = v5309;

    // 0x18102a774: mov r9, qword ptr [rbp - 0x328]
    r9 = v5245;

    // 0x18102a77b: mov rax, r9
    rax = v7028;

    // 0x18102a782: mov rsi, qword ptr [rbp - 8]
    rsi = v5292;

    // 0x18102a786: mov r11, rsi
    r11 = v7039;

    // 0x18102a7a6: mov rax, rsi
    rax = v7039;

    // 0x18102a7a9: mov r12, rsi
    r12 = v7039;

    // 0x18102a7b8: mov rax, r8
    rax = v5309;

    // 0x18102a7c7: mov rax, r13
    rax = v5349;

    // 0x18102a7d5: mov rax, r8
    rax = v5309;

    // 0x18102a7dd: mov rsi, r8
    rsi = v5309;

    // 0x18102a7f1: mov rdi, r13
    rdi = v5349;

    // 0x18102a83d: mov r11, r9
    r11 = v7028;

    // 0x18102a844: mov rdi, r8
    rdi = v5309;

    // 0x18102a856: mov r14, r12
    r14 = v7089;

    // 0x18102a85d: mov rdi, r13
    rdi = v5349;

    // 0x18102a8ab: mov r8, r9
    r8 = v7028;

    // 0x18102a8c3: mov rax, r9
    rax = v7550;

    // 0x18102a8ca: or r15, rax
    r15 = v7554;

    // 0x18102a8d4: mov rcx, r8
    rcx = v7520;

    // 0x18102a8e0: mov rdx, r12
    rdx = v7089;

    // 0x18102a930: mov r11, r8
    r11 = v7520;

    // 0x18102a937: mov r14, r12
    r14 = v7089;

    // 0x18102a983: mov rax, r12
    rax = v7089;

    // 0x18102a98a: mov rdi, r8
    rdi = v7520;

    // 0x18102a99a: mov rax, r9
    rax = v7888;

    // 0x18102a9ae: or r15, rax
    r15 = v7901;

    // 0x18102a9b8: mov rcx, r12
    rcx = v7089;

    // 0x18102a9c4: mov rdx, r8
    rdx = v7520;

    // 0x18102aa06: or r15, rdi
    r15 = v8040;

    // 0x18102aa11: mov r10, r12
    r10 = v7089;

    // 0x18102aa18: mov r11, r8
    r11 = v7520;

    // 0x18102aa64: or r15, rax
    r15 = v8203;

    // 0x18102aa67: mov rcx, r12
    rcx = v7089;

    // 0x18102aa6e: mov rax, r8
    rax = v7520;

    // 0x18102aa7a: mov rcx, rsi
    rcx = v8243;

    // 0x18102aa8e: or r15, rcx
    r15 = v8256;

    // 0x18102aa91: mov rcx, r13
    rcx = v5349;

    // 0x18102aa9f: mov r14, qword ptr [rbp - 0x3e0]
    r14 = v5309;

    // 0x18102aaa6: mov rcx, r14
    rcx = v8290;

    // 0x18102aab8: mov r10, r13
    r10 = v5349;

    // 0x18102aabf: mov r11, r12
    r11 = v7089;

    // 0x18102aac6: mov rcx, r14
    rcx = v8290;

    // 0x18102aad4: mov rcx, r8
    rcx = v7520;

    // 0x18102ab15: or r15, rsi
    r15 = v8459;

    // 0x18102ab20: mov rsi, r13
    rsi = v5349;

    // 0x18102ab2e: mov rsi, r12
    rsi = v7089;

    // 0x18102ab35: mov rdi, r14
    rdi = v8290;

    // 0x18102ab43: mov rdi, r8
    rdi = v7520;

    // 0x18102ab91: or r15, rax
    r15 = v8665;

    // 0x18102aba5: mov rax, rcx
    rax = v8705;

    // 0x18102aba8: mov rsi, rcx
    rsi = v8705;

    // 0x18102abc3: or r15, rax
    r15 = v8731;

    // 0x18102ac11: or r15, rsi
    r15 = v8858;

    // 0x18102ac6e: or r15, rax
    r15 = v9024;

    // 0x18102ac7b: mov rdx, r15
    rdx = v9031;

    // 0x18102ac85: mov rcx, rdx
    rcx = v9049;

    // 0x18102ac8c: mov rsi, rdx
    rsi = v9049;

    // 0x18102ac99: mov r9, rsi
    r9 = v9078;

    // 0x18102aca6: mov rsi, r15
    rsi = v9031;

    // 0x18102acb0: mov rcx, rsi
    rcx = v9098;

    // 0x18102acb7: mov rdi, rsi
    rdi = v9098;

    // 0x18102acf3: mov rdx, r15
    rdx = v9031;

    // 0x18102acfd: mov rcx, rdx
    rcx = v9188;

    // 0x18102ad04: mov rsi, rdx
    rsi = v9188;

    // 0x18102ad49: mov rdx, r15
    rdx = v9031;

    // 0x18102ad53: mov rcx, rdx
    rcx = v9294;

    // 0x18102ad5a: mov rsi, rdx
    rsi = v9294;

    // 0x18102ad92: mov rax, r14
    rax = v8290;

    // 0x18102ad9e: mov rsi, r13
    rsi = v5349;

    // 0x18102ada8: mov rdi, rax
    rdi = v9409;

    // 0x18102adb5: mov rax, r14
    rax = v8290;

    // 0x18102adc1: mov rdx, r13
    rdx = v5349;

    // 0x18102ae00: mov rsi, r14
    rsi = v8290;

    // 0x18102ae07: mov r12, r13
    r12 = v5349;

    // 0x18102ae43: mov rax, qword ptr [rbp - 0x60]
    rax = v7116;

    // 0x18102ae47: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7143;

    // 0x18102ae51: mov rdi, rax
    rdi = v9701;

    // 0x18102ae5c: mov rdx, rax
    rdx = v9714;

    // 0x18102ae87: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v7180;

    // 0x18102ae91: mov r9, qword ptr [rbp - 0xd8]
    r9 = v7209;

    // 0x18102aea6: mov r8, rsi
    r8 = v9810;

    // 0x18102af44: mov r12, r14
    r12 = v8290;

    // 0x18102afcc: mov rsi, qword ptr [rbp - 0x168]
    rsi = v8272;

    // 0x18102afd3: mov rax, qword ptr [rbp - 0x160]
    rax = v8294;

    // 0x18102aff4: mov rax, rsi
    rax = v10355;

    // 0x18102affd: mov rdx, rax
    rdx = v10411;

    // 0x18102b018: mov rsi, qword ptr [rbp - 0x180]
    rsi = v8347;

    // 0x18102b024: mov r8, rsi
    r8 = v10461;

    // 0x18102b089: mov r14, qword ptr [rbp - 8]
    r14 = v5292;

    // 0x18102b093: mov rsi, qword ptr [rbp - 0x328]
    rsi = v5245;

    // 0x18102b0a5: mov rax, r8
    rax = v10690;

    // 0x18102b0ac: or rdi, rax
    rdi = v10694;

    // 0x18102b0bc: mov r11, rsi
    r11 = v10671;

    // 0x18102b0fe: or rdi, r8
    rdi = v10828;

    // 0x18102b158: or rdi, rax
    rdi = v10994;

    // 0x18102b15b: mov rax, r11
    rax = v10734;

    // 0x18102b162: mov rcx, r14
    rcx = v10660;

    // 0x18102b170: mov rax, rsi
    rax = v11036;

    // 0x18102b173: mov r8, rsi
    r8 = v11036;

    // 0x18102b187: or rdi, rax
    rdi = v11051;

    // 0x18102b18f: mov rsi, r11
    rsi = v10734;

    // 0x18102b19b: mov rax, r14
    rax = v10660;

    // 0x18102b1e0: or rdi, r9
    rdi = v11146;

    // 0x18102b1e9: mov r9, r11
    r9 = v10734;

    // 0x18102b1f0: mov r10, r14
    r10 = v10660;

    // 0x18102b23c: or rdi, rax
    rdi = v11315;

    // 0x18102b23f: mov rcx, r12
    rcx = v10090;

    // 0x18102b249: mov rax, rdx
    rax = v11367;

    // 0x18102b264: or rdi, rax
    rdi = v11391;

    // 0x18102b2aa: or rdi, rsi
    rdi = v11452;

    // 0x18102b2fe: or rdi, rax
    rdi = v11626;

    // 0x18102b314: mov rax, rcx
    rax = v11696;

    // 0x18102b317: mov r8, rcx
    r8 = v11696;

    // 0x18102b3e9: mov rdx, rdi
    rdx = v12008;

    // 0x18102b3f3: mov rcx, rdx
    rcx = v12026;

    // 0x18102b3fa: mov rsi, rdx
    rsi = v12026;

    // 0x18102b407: mov r9, rsi
    r9 = v12055;

    // 0x18102b414: mov rsi, rdi
    rsi = v12008;

    // 0x18102b41e: mov rcx, rsi
    rcx = v12075;

    // 0x18102b425: mov r8, rsi
    r8 = v12075;

    // 0x18102b461: mov rax, rdi
    rax = v12008;

    // 0x18102b46b: mov rcx, rax
    rcx = v12165;

    // 0x18102b472: mov rdx, rax
    rdx = v12165;

    // 0x18102b4b2: mov rdx, rdi
    rdx = v12008;

    // 0x18102b4bc: mov rcx, rdx
    rcx = v12262;

    // 0x18102b4c3: mov rsi, rdx
    rsi = v12262;

    // 0x18102b4f7: mov r9, qword ptr [rbp - 0x90]
    r9 = v2917;

    // 0x18102b4fe: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3545;

    // 0x18102b517: mov rax, qword ptr [rbp - 0x18]
    rax = v3636;

    // 0x18102b51f: mov r11, rcx
    r11 = v12375;

    // 0x18102b522: add rsi, rax
    rsi = v12365;

    // 0x18102b533: mov r8, qword ptr [rbp - 0x148]
    r8 = v2872;

    // 0x18102b53d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2973;

    // 0x18102b54e: mov rax, r10
    rax = v12424;

    // 0x18102b561: mov rax, rsi
    rax = v12420;

    // 0x18102b582: add rsi, rdx
    rsi = v12474;

    // 0x18102b596: mov rdx, r10
    rdx = v12424;

    // 0x18102b5bd: add rdx, rsi
    rdx = v12544;

    // 0x18102b5d1: mov rdx, r10
    rdx = v12424;

    // 0x18102b5f8: add rdx, rsi
    rdx = v12614;

    // 0x18102b634: add rax, rdx
    rax = v12682;

    // 0x18102b648: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3565;

    // 0x18102b670: add rdx, rcx
    rdx = v12763;

    // 0x18102b673: mov r13, rdx
    r13 = v12775;

    // 0x18102b680: mov r9, qword ptr [rbp - 0x320]
    r9 = v3025;

    // 0x18102b687: mov rsi, r9
    rsi = v12787;

    // 0x18102b68a: xor rsi, rdx
    rsi = v12785;

    // 0x18102b691: mov rcx, rsi
    rcx = v12798;

    // 0x18102b698: mov rax, rsi
    rax = v12798;

    // 0x18102b6af: mov r8, r9
    r8 = v12787;

    // 0x18102b6b2: mov r11, r9
    r11 = v12787;

    // 0x18102b6b5: xor r8, rcx
    r8 = v12834;

    // 0x18102b6bc: mov r9, rcx
    r9 = v12834;

    // 0x18102b6bf: mov rcx, r8
    rcx = v12847;

    // 0x18102b6c6: mov rsi, r8
    rsi = v12847;

    // 0x18102b6e8: mov r10, r11
    r10 = v12838;

    // 0x18102b6eb: xor r10, r8
    r10 = v12900;

    // 0x18102b6f2: mov rcx, r10
    rcx = v12911;

    // 0x18102b6f9: mov r12, r10
    r12 = v12911;

    // 0x18102b700: shr r12, cl
    r12 = v12926;

    // 0x18102b731: mov rdx, r11
    rdx = v12838;

    // 0x18102b734: mov rsi, r11
    rsi = v12838;

    // 0x18102b737: xor rsi, r9
    rsi = v12977;

    // 0x18102b73e: mov rcx, rsi
    rcx = v12990;

    // 0x18102b745: mov r8, rsi
    r8 = v12990;

    // 0x18102b766: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2891;

    // 0x18102b76d: mov r8, qword ptr [rbp - 0x10]
    r8 = v12390;

    // 0x18102b779: mov r8, qword ptr [rbp - 0x18]
    r8 = v12486;

    // 0x18102b785: mov r8, qword ptr [rbp - 0x30]
    r8 = v12556;

    // 0x18102b791: mov r11, qword ptr [rbp - 0x148]
    r11 = v2872;

    // 0x18102b7ad: mov r8, qword ptr [rbp - 0x20]
    r8 = v12626;

    // 0x18102b7b9: mov r8, qword ptr [rbp - 8]
    r8 = v12705;

    // 0x18102b7e4: mov rbx, rdx
    rbx = v12979;

    // 0x18102b7e7: xor rbx, r8
    rbx = v13190;

    // 0x18102b7ee: mov rcx, rbx
    rcx = v13201;

    // 0x18102b7f5: mov r12, rbx
    r12 = v13201;

    // 0x18102b84a: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v2857;

    // 0x18102b851: mov r10, r9
    r10 = v13305;

    // 0x18102b854: xor r10, r8
    r10 = t6;

    // 0x18102b857: imul r10, r8
    r10 = t7;

    // 0x18102b85b: mov rcx, r10
    rcx = v13316;

    // 0x18102b85e: shr rcx, 0x3c
    rcx = t8;

    // 0x18102b862: mov rdx, r10
    rdx = v13316;

    // 0x18102b865: shr rdx, 0x20
    rdx = t9;

    // 0x18102b869: shr rdx, cl
    rdx = t10;

    // 0x18102b86c: xor rdx, r10
    rdx = t11;

    // 0x18102b86f: imul rdx, r8
    rdx = t12;

    // 0x18102b87d: mov r10, r9
    r10 = v13305;

    // 0x18102b880: xor r10, r8
    r10 = t13;

    // 0x18102b883: imul r10, r8
    r10 = t14;

    // 0x18102b887: mov rcx, r10
    rcx = v13367;

    // 0x18102b88a: shr rcx, 0x3c
    rcx = t15;

    // 0x18102b88e: mov r12, r10
    r12 = v13367;

    // 0x18102b891: shr r12, 0x20
    r12 = t16;

    // 0x18102b895: shr r12, cl
    r12 = t17;

    // 0x18102b898: xor r12, r10
    r12 = t18;

    // 0x18102b89b: imul r12, r8
    r12 = t19;

    // 0x18102b89f: xor r12, rdx
    r12 = t20;

    // 0x18102b8ac: xor rbx, r12
    rbx = t21;

    // 0x18102b8b9: mov r12, r9
    r12 = v13305;

    // 0x18102b8bc: xor r12, r8
    r12 = t22;

    // 0x18102b8bf: imul r12, r8
    r12 = t23;

    // 0x18102b8c3: mov rcx, r12
    rcx = v13434;

    // 0x18102b8c6: shr rcx, 0x3c
    rcx = t24;

    // 0x18102b8ca: mov r10, r12
    r10 = v13434;

    // 0x18102b8cd: shr r10, 0x20
    r10 = t25;

    // 0x18102b8d1: shr r10, cl
    r10 = t26;

    // 0x18102b8d4: xor r10, r12
    r10 = t27;

    // 0x18102b8d7: imul r10, r8
    r10 = t28;

    // 0x18102b8db: xor r10, rdx
    r10 = t29;

    // 0x18102b8e8: mov rax, r9
    rax = v13305;

    // 0x18102b8eb: xor rax, r8
    rax = t30;

    // 0x18102b8ee: imul rax, r8
    rax = t31;

    // 0x18102b8f2: mov rcx, rax
    rcx = v13492;

    // 0x18102b8f5: shr rcx, 0x3c
    rcx = t32;

    // 0x18102b8f9: mov r12, rax
    r12 = v13492;

    // 0x18102b8fc: shr r12, 0x20
    r12 = t33;

    // 0x18102b900: shr r12, cl
    r12 = t34;

    // 0x18102b90d: xor rcx, r10
    rcx = t35;

    // 0x18102b910: or rcx, rbx
    rcx = t36;

    // 0x18102b913: xor r12, rax
    r12 = t37;

    // 0x18102b916: imul r12, r8
    r12 = t38;

    // 0x18102b91a: xor r12, rdx
    r12 = t39;

    // 0x18102b927: xor rax, r12
    rax = t40;

    // 0x18102b92a: mov rsi, r11
    rsi = v13099;

    // 0x18102b944: sub r12, r14
    r12 = v13586;

    // 0x18102b94e: or rax, rcx
    rax = t41;

    // 0x18102b951: sete r8b
    r8 = t42;

    // 0x18102b95f: xor r9, rax
    r9 = t43;

    // 0x18102b962: imul r9, rax
    r9 = t44;

    // 0x18102b966: mov rcx, r9
    rcx = v13625;

    // 0x18102b969: shr rcx, 0x3c
    rcx = t45;

    // 0x18102b96d: mov rbx, r9
    rbx = v13625;

    // 0x18102b970: shr rbx, 0x20
    rbx = t46;

    // 0x18102b974: shr rbx, cl
    rbx = t47;

    // 0x18102b977: mov rcx, r8
    rcx = v13614;

    // 0x18102b984: xor rbx, r9
    rbx = t48;

    // 0x18102b987: imul rbx, rax
    rbx = t49;

    // 0x18102b98b: xor rbx, rdx
    rbx = t50;

    // 0x18102b995: add r12, r14
    r12 = v13280;

    // 0x18102b998: mov rax, rbx
    rax = v13685;

    // 0x18102b99b: sub rax, r12
    rax = v13711;

    // 0x18102b9a8: add r10, rax
    r10 = t51;

    // 0x18102b9bc: seta bl
    rbx = t52;

    // 0x18102b9bf: add r10, r12
    r10 = v13703;

    // 0x18102b9cc: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3064;

    // 0x18102b9d3: mov r13, rdx
    r13 = v13757;

    // 0x18102b9dd: mov rcx, r13
    rcx = v13768;

    // 0x18102b9e4: mov r12, r13
    r12 = v13768;

    // 0x18102b9f8: mov r9, rdx
    r9 = v13757;

    // 0x18102b9fb: mov r14, rdx
    r14 = v13757;

    // 0x18102ba05: mov rcx, r9
    rcx = v13810;

    // 0x18102ba0c: mov rdx, r9
    rdx = v13810;

    // 0x18102ba3e: mov r9, r14
    r9 = v13801;

    // 0x18102ba48: mov rcx, r9
    rcx = v13888;

    // 0x18102ba4f: mov r12, r9
    r12 = v13888;

    // 0x18102ba76: mov r13d, ebx
    r13 = t53;

    // 0x18102ba79: mov r12, r10
    r12 = v13747;

    // 0x18102ba89: sub rsi, r10
    rsi = v13966;

    // 0x18102baac: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13050;

    // 0x18102bab5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v13067;

    // 0x18102babe: sete bl
    rbx = t52;

    // 0x18102bacb: mov rax, r14
    rax = v13801;

    // 0x18102bad5: mov rcx, rax
    rcx = v14051;

    // 0x18102badc: mov r9, rax
    r9 = v14051;

    // 0x18102bae6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13084;

    // 0x18102baf9: and bl, r13b
    rbx = t52;

    // 0x18102bb0c: mov rax, qword ptr [rbp - 0x20]
    rax = v13127;

    // 0x18102bb10: movdqu xmm1, xmmword ptr [rax + rsi]
    zmm1 = 0x17c5dcef;

    // 0x18102bb22: mov r11, rcx
    r11 = v14136;

    // 0x18102bb36: mov rsi, r14
    rsi = v13801;

    // 0x18102bb40: mov rcx, rsi
    rcx = v14167;

    // 0x18102bb47: mov r8, rsi
    r8 = v14167;

    // 0x18102bb68: mov r9, r12
    r9 = v13958;

    // 0x18102bb6b: mov r13, qword ptr [rbp - 0x90]
    r13 = v13989;

    // 0x18102bb72: sub r9, r13
    r9 = v14224;

    // 0x18102bb75: add rsi, r9
    rsi = v14216;

    // 0x18102bb7c: add r13, rsi
    r13 = v14244;

    // 0x18102bb7f: sub r12, r13
    r12 = v13958;

    // 0x18102bb8c: add rax, r12
    rax = v14264;

    // 0x18102bb99: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3596;

    // 0x18102bba0: xor r8, rbx
    r8 = v14274;

    // 0x18102bba7: mov rcx, r8
    rcx = v14285;

    // 0x18102bbae: mov rdx, r8
    rdx = v14285;

    // 0x18102bbbb: mov r8, rdx
    r8 = v14314;

    // 0x18102bbc8: mov r14, qword ptr [rbp - 0x140]
    r14 = v5690;

    // 0x18102bbd6: mov rcx, r14
    rcx = v14334;

    // 0x18102bbdd: mov r11, r14
    r11 = v14334;

    // 0x18102bbf2: mov r12, r8
    r12 = v14367;

    // 0x18102bc1b: mov rcx, r15
    rcx = v14414;

    // 0x18102bc22: mov r8, r15
    r8 = v14414;

    // 0x18102bc40: mov rcx, rdi
    rcx = v14459;

    // 0x18102bc47: mov r15, rdi
    r15 = v14459;

    // 0x18102bc76: sub r9, rsi
    r9 = v14228;

    // 0x18102bc80: mov rdx, qword ptr [rbp - 8]
    rdx = v13144;

    // 0x18102bc88: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2891;

    // 0x18102bc8f: mov r11, qword ptr [rbp - 0x148]
    r11 = v2872;

    // 0x18102bca7: sub r9, rax
    r9 = v14541;

    // 0x18102bcaa: add r9, r12
    r9 = v14374;

    // 0x18102bcb7: mov r8, r14
    r8 = v14553;

    // 0x18102bcc1: mov rcx, r8
    rcx = v14610;

    // 0x18102bcc8: mov rdi, r8
    rdi = v14610;

    // 0x18102bcf0: mov r9, r14
    r9 = v14553;

    // 0x18102bcfa: mov rcx, r9
    rcx = v14671;

    // 0x18102bd01: mov rsi, r9
    rsi = v14671;

    // 0x18102bd08: shr rsi, cl
    rsi = v14686;

    // 0x18102bd3f: mov r15, r14
    r15 = v14553;

    // 0x18102bd46: mov r8, r14
    r8 = v14553;

    // 0x18102bd50: mov rcx, r8
    rcx = v14781;

    // 0x18102bd57: mov r9, r8
    r9 = v14781;

    // 0x18102bd8a: mov r8, r15
    r8 = v14759;

    // 0x18102bd94: mov rcx, r8
    rcx = v14855;

    // 0x18102bd9b: mov r9, r8
    r9 = v14855;

    // 0x18102bdcf: add r10, qword ptr [rbp - 0x420]
    r10 = v2805;

    // 0x18102bdd6: add r10, r13
    r10 = v14943;

    // 0x18102bdd9: add r10, rax
    r10 = v14951;

    // 0x18102bde9: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2891;

    // 0x18102bdfd: add rax, rdx
    rax = v14969;

    // 0x18102be07: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x18102be0c: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x18102be30: mov r11, rcx
    r11 = v15042;

    // 0x18102be43: mov r10, rdx
    r10 = v15061;

    // 0x18102be50: mov r14, rdi
    r14 = v15104;

    // 0x18102bef1: mov rdi, rax
    rdi = v15384;

    // 0x18102befb: mov rcx, rdi
    rcx = v15397;

    // 0x18102bf02: mov rdx, rdi
    rdx = v15397;

    // 0x18102bf19: mov r8, rax
    r8 = v15384;

    // 0x18102bf23: mov rcx, r8
    rcx = v15444;

    // 0x18102bf2a: mov r9, r8
    r9 = v15444;

    // 0x18102bf61: mov rdi, rax
    rdi = v15384;

    // 0x18102bf6b: mov rcx, rdi
    rcx = v15522;

    // 0x18102bf72: mov r8, rdi
    r8 = v15522;

    // 0x18102bfaa: mov rcx, rax
    rcx = v15594;

    // 0x18102bfb1: mov rdi, rax
    rdi = v15594;

    // 0x18102c013: mov r15, r14
    r15 = v15108;

    // 0x18102c046: mov r14, r10
    r14 = v15095;

    // 0x18102c0e8: mov r11, r9
    r11 = v16090;

    // 0x18102c0f2: mov rcx, r11
    rcx = v16103;

    // 0x18102c0f9: mov rdx, r11
    rdx = v16103;

    // 0x18102c10d: mov rsi, r9
    rsi = v16090;

    // 0x18102c117: mov rcx, rsi
    rcx = v16143;

    // 0x18102c11e: mov rax, rsi
    rax = v16143;

    // 0x18102c132: mov rdi, r9
    rdi = v16090;

    // 0x18102c13c: mov rcx, rdi
    rcx = v16183;

    // 0x18102c143: mov r10, rdi
    r10 = v16183;

    // 0x18102c15e: mov rcx, r9
    rcx = v16221;

    // 0x18102c165: mov r8, r9
    r8 = v16221;

    // 0x18102c1e6: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v15108;

    // 0x18102c1f8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v15073;

    // 0x18102c215: mov r8, qword ptr [rbp - 8]
    r8 = v15095;

    // 0x18102c227: mov r11, rsi
    r11 = v16401;

    // 0x18102c232: mov r10, rcx
    r10 = v16419;

    // 0x18102c24d: mov r14, r8
    r14 = v16455;

    // 0x18102c2e9: mov rdi, rax
    rdi = v16787;

    // 0x18102c2f3: mov rcx, rdi
    rcx = v16800;

    // 0x18102c2fa: mov rdx, rdi
    rdx = v16800;

    // 0x18102c30e: mov r9, rax
    r9 = v16787;

    // 0x18102c318: mov rcx, r9
    rcx = v16840;

    // 0x18102c31f: mov r10, r9
    r10 = v16840;

    // 0x18102c333: mov rbx, rax
    rbx = v16787;

    // 0x18102c33d: mov rcx, rbx
    rcx = v16880;

    // 0x18102c344: mov r14, rbx
    r14 = v16880;

    // 0x18102c35f: mov rcx, rax
    rcx = v16918;

    // 0x18102c366: mov r13, rax
    r13 = v16918;

    // 0x18102c3d6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v16382;

    // 0x18102c3f3: mov rdx, qword ptr [rbp - 8]
    rdx = v15095;

    // 0x18102c402: mov r9, qword ptr [rbp - 0xb8]
    r9 = v15108;

    // 0x18102c415: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v15073;

    // 0x18102c429: mov rax, r12
    rax = v15075;

    // 0x18102c437: mov rax, rdx
    rax = v17123;

    // 0x18102c43a: mov r10, rdx
    r10 = v17123;

    // 0x18102c446: mov rdx, r9
    rdx = v17143;

    // 0x18102c449: mov r14, r9
    r14 = v17143;

    // 0x18102c457: mov rdx, rdi
    rdx = v17161;

    // 0x18102c45a: mov r11, rdi
    r11 = v17161;

    // 0x18102c48d: mov rcx, r12
    rcx = v15075;

    // 0x18102c4a1: mov r10, r14
    r10 = v17230;

    // 0x18102c4f4: mov rdi, rax
    rdi = v17505;

    // 0x18102c4fe: mov rcx, rdi
    rcx = v17518;

    // 0x18102c505: mov rdx, rdi
    rdx = v17518;

    // 0x18102c519: mov r9, rax
    r9 = v17505;

    // 0x18102c523: mov rcx, r9
    rcx = v17558;

    // 0x18102c52a: mov r10, r9
    r10 = v17558;

    // 0x18102c531: shr r10, cl
    r10 = v17573;

    // 0x18102c53e: mov rbx, rax
    rbx = v17505;

    // 0x18102c548: mov rcx, rbx
    rcx = v17598;

    // 0x18102c54f: mov r14, rbx
    r14 = v17598;

    // 0x18102c56a: mov rcx, rax
    rcx = v17636;

    // 0x18102c571: mov r13, rax
    r13 = v17636;

    // 0x18102c5e0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v17088;

    // 0x18102c5f1: mov rax, r12
    rax = v15075;

    // 0x18102c5ff: mov rcx, qword ptr [rbp - 8]
    rcx = v15095;

    // 0x18102c603: mov rsi, rcx
    rsi = v17841;

    // 0x18102c60f: mov r9, qword ptr [rbp - 0xb8]
    r9 = v15108;

    // 0x18102c616: mov rax, r9
    rax = v17861;

    // 0x18102c624: mov r8, qword ptr [rbp - 0xc0]
    r8 = v15073;

    // 0x18102c62b: mov rdi, r8
    rdi = v17883;

    // 0x18102c638: mov rax, r12
    rax = v15075;

    // 0x18102c646: mov rax, rcx
    rax = v17841;

    // 0x18102c649: mov r10, rcx
    r10 = v17841;

    // 0x18102c655: mov rdx, r9
    rdx = v17861;

    // 0x18102c658: mov r14, r9
    r14 = v17861;

    // 0x18102c666: mov rdx, r8
    rdx = v17883;

    // 0x18102c669: mov r11, r8
    r11 = v17883;

    // 0x18102c69b: mov r9, r12
    r9 = v15075;

    // 0x18102c6a9: mov r9, r10
    r9 = v17932;

    // 0x18102c6b0: mov r10, r14
    r10 = v17952;

    // 0x18102c6be: mov r10, r11
    r10 = v17974;

    // 0x18102c70a: mov rsi, rax
    rsi = v18237;

    // 0x18102c70d: xor rsi, rdx
    rsi = v18239;

    // 0x18102c714: mov rcx, rsi
    rcx = v18250;

    // 0x18102c71b: mov rdi, rsi
    rdi = v18250;

    // 0x18102c72f: mov r10, rax
    r10 = v18237;

    // 0x18102c732: xor r10, r9
    r10 = v18279;

    // 0x18102c739: mov rcx, r10
    rcx = v18290;

    // 0x18102c740: mov r8, r10
    r8 = v18290;

    // 0x18102c754: mov rbx, rax
    rbx = v18237;

    // 0x18102c757: xor rbx, r11
    rbx = v18319;

    // 0x18102c75e: mov rcx, rbx
    rcx = v18330;

    // 0x18102c765: mov r14, rbx
    r14 = v18330;

    // 0x18102c779: xor rax, r15
    rax = v18359;

    // 0x18102c780: mov rcx, rax
    rcx = v18368;

    // 0x18102c787: mov r13, rax
    r13 = v18368;

    // 0x18102c7c6: or rdx, rcx
    rdx = v18428;

    // 0x18102c7e0: or rax, rdx
    rax = v18462;

    // 0x18102c7fc: mov r9, qword ptr [rbp - 0xb8]
    r9 = v15108;

    // 0x18102c803: mov rax, r9
    rax = v18550;

    // 0x18102c811: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v15073;

    // 0x18102c818: mov rcx, rdx
    rcx = v18572;

    // 0x18102c825: mov rax, r12
    rax = v15075;

    // 0x18102c833: mov rdi, qword ptr [rbp - 8]
    rdi = v15095;

    // 0x18102c837: mov r8, rdi
    r8 = v18612;

    // 0x18102c844: mov rax, r9
    rax = v18550;

    // 0x18102c847: mov r11, r9
    r11 = v18550;

    // 0x18102c855: mov rax, rdx
    rax = v18572;

    // 0x18102c858: mov r10, rdx
    r10 = v18572;

    // 0x18102c864: mov rdx, r12
    rdx = v15075;

    // 0x18102c872: mov rdx, rdi
    rdx = v18612;

    // 0x18102c875: mov r14, rdi
    r14 = v18612;

    // 0x18102c8a8: mov rcx, r11
    rcx = v18641;

    // 0x18102c8b6: mov rcx, r10
    rcx = v18663;

    // 0x18102c8bd: mov r10, r12
    r10 = v15075;

    // 0x18102c8cb: mov r10, r14
    r10 = v18703;

    // 0x18102c913: mov rsi, rax
    rsi = v18956;

    // 0x18102c916: xor rsi, rdx
    rsi = v18958;

    // 0x18102c91d: mov rcx, rsi
    rcx = v18969;

    // 0x18102c924: mov rdi, rsi
    rdi = v18969;

    // 0x18102c938: mov r10, rax
    r10 = v18956;

    // 0x18102c93b: xor r10, r9
    r10 = v18998;

    // 0x18102c942: mov rcx, r10
    rcx = v19009;

    // 0x18102c949: mov r8, r10
    r8 = v19009;

    // 0x18102c95d: mov rbx, rax
    rbx = v18956;

    // 0x18102c960: xor rbx, r11
    rbx = v19038;

    // 0x18102c967: mov rcx, rbx
    rcx = v19049;

    // 0x18102c96e: mov r14, rbx
    r14 = v19049;

    // 0x18102c982: xor rax, r15
    rax = v19078;

    // 0x18102c989: mov rcx, rax
    rcx = v19087;

    // 0x18102c990: mov r13, rax
    r13 = v19087;

    // 0x18102c9e6: or rax, rdx
    rax = v19174;

    // 0x18102c9eb: or rax, rcx
    rax = v19147;

    // 0x18102ca0a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v18526;

    // 0x18102ca18: mov rax, r12
    rax = v15075;

    // 0x18102ca26: mov rcx, qword ptr [rbp - 8]
    rcx = v15095;

    // 0x18102ca2a: mov rsi, rcx
    rsi = v19308;

    // 0x18102ca36: mov r9, qword ptr [rbp - 0xb8]
    r9 = v15108;

    // 0x18102ca3d: mov rax, r9
    rax = v19328;

    // 0x18102ca4b: mov r8, qword ptr [rbp - 0xc0]
    r8 = v15073;

    // 0x18102ca52: mov rdi, r8
    rdi = v19350;

    // 0x18102ca5f: mov rax, r12
    rax = v15075;

    // 0x18102ca6d: mov rax, rcx
    rax = v19308;

    // 0x18102ca70: mov r10, rcx
    r10 = v19308;

    // 0x18102ca7c: mov rdx, r9
    rdx = v19328;

    // 0x18102ca7f: mov r14, r9
    r14 = v19328;

    // 0x18102ca8d: mov rdx, r8
    rdx = v19350;

    // 0x18102ca90: mov r11, r8
    r11 = v19350;

    // 0x18102cac2: mov r9, r12
    r9 = v15075;

    // 0x18102cad0: mov r9, r10
    r9 = v19399;

    // 0x18102cad7: mov r10, r14
    r10 = v19419;

    // 0x18102cae5: mov r10, r11
    r10 = v19441;

    // 0x18102cb31: mov rdi, rax
    rdi = v19704;

    // 0x18102cb34: xor rdi, rsi
    rdi = v19706;

    // 0x18102cb3b: mov rcx, rdi
    rcx = v19717;

    // 0x18102cb42: mov rdx, rdi
    rdx = v19717;

    // 0x18102cb56: mov r9, rax
    r9 = v19704;

    // 0x18102cb59: xor r9, r8
    r9 = v19746;

    // 0x18102cb60: mov rcx, r9
    rcx = v19757;

    // 0x18102cb67: mov r10, r9
    r10 = v19757;

    // 0x18102cb6e: shr r10, cl
    r10 = v19772;

    // 0x18102cb7b: mov rbx, rax
    rbx = v19704;

    // 0x18102cb7e: xor rbx, r11
    rbx = v19786;

    // 0x18102cb85: mov rcx, rbx
    rcx = v19797;

    // 0x18102cb8c: mov r14, rbx
    r14 = v19797;

    // 0x18102cb93: shr r14, cl
    r14 = v19812;

    // 0x18102cba0: xor rax, r15
    rax = v19826;

    // 0x18102cba7: mov rcx, rax
    rcx = v19835;

    // 0x18102cbae: mov r13, rax
    r13 = v19835;

    // 0x18102cbed: or rsi, rcx
    rsi = v19895;

    // 0x18102cc07: or rax, rsi
    rax = v19929;

    // 0x18102cc29: mov rdx, qword ptr [rbp - 0x18]
    rdx = v19270;

    // 0x18102cc33: mov r14, rdx
    r14 = v20011;

    // 0x18102cc36: mov rdx, qword ptr [rbp - 8]
    rdx = v15095;

    // 0x18102cc3a: mov rcx, rdx
    rcx = v20020;

    // 0x18102cc49: mov rcx, r12
    rcx = v15075;

    // 0x18102cc57: mov rsi, rdx
    rsi = v20020;

    // 0x18102cc5a: mov r15, rdx
    r15 = v20020;

    // 0x18102cc61: mov r8, qword ptr [rbp - 0xb8]
    r8 = v15108;

    // 0x18102cc68: mov rcx, r8
    rcx = v20078;

    // 0x18102cc76: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v15073;

    // 0x18102cc7d: mov rcx, rdi
    rcx = v20100;

    // 0x18102cc8c: mov rdx, r12
    rdx = v15075;

    // 0x18102cc9a: mov rdx, r8
    rdx = v20078;

    // 0x18102cca2: mov r10, rdi
    r10 = v20100;

    // 0x18102cca5: mov rdi, r8
    rdi = v20078;

    // 0x18102cca8: mov r9, r8
    r9 = v20078;

    // 0x18102cce1: mov rsi, r12
    rsi = v15075;

    // 0x18102ccf3: mov rsi, r9
    rsi = v20167;

    // 0x18102ccf6: mov r11, r9
    r11 = v20167;

    // 0x18102cd04: mov rsi, r10
    rsi = v20163;

    // 0x18102cd4c: mov rdi, rax
    rdi = v20446;

    // 0x18102cd4f: xor rdi, r10
    rdi = v20448;

    // 0x18102cd56: mov rcx, rdi
    rcx = v20459;

    // 0x18102cd5d: mov rsi, rdi
    rsi = v20459;

    // 0x18102cd71: mov r9, rax
    r9 = v20446;

    // 0x18102cd74: xor r9, r8
    r9 = v20488;

    // 0x18102cd7b: mov rcx, r9
    rcx = v20499;

    // 0x18102cd82: mov rdx, r9
    rdx = v20499;

    // 0x18102cdb4: mov rdi, rax
    rdi = v20446;

    // 0x18102cdbd: xor rdi, rsi
    rdi = v20567;

    // 0x18102cdc4: mov rcx, rdi
    rcx = v20584;

    // 0x18102cdcb: mov r8, rdi
    r8 = v20584;

    // 0x18102cdfe: xor rax, rsi
    rax = v20641;

    // 0x18102ce05: mov rcx, rax
    rcx = v20656;

    // 0x18102ce0c: mov rdi, rax
    rdi = v20656;

    // 0x18102cef9: mov rdi, rax
    rdi = v21038;

    // 0x18102cefc: xor rdi, rsi
    rdi = v21040;

    // 0x18102cf03: mov rcx, rdi
    rcx = v21051;

    // 0x18102cf0a: mov rdx, rdi
    rdx = v21051;

    // 0x18102cf1e: mov r9, rax
    r9 = v21038;

    // 0x18102cf21: xor r9, r8
    r9 = v21080;

    // 0x18102cf28: mov rcx, r9
    rcx = v21091;

    // 0x18102cf2f: mov r10, r9
    r10 = v21091;

    // 0x18102cf43: mov rbx, rax
    rbx = v21038;

    // 0x18102cf46: xor rbx, r11
    rbx = v21120;

    // 0x18102cf4d: mov rcx, rbx
    rcx = v21131;

    // 0x18102cf54: mov r14, rbx
    r14 = v21131;

    // 0x18102cf68: xor rax, r15
    rax = v21160;

    // 0x18102cf6f: mov rcx, rax
    rcx = v21169;

    // 0x18102cf76: mov r12, rax
    r12 = v21169;

    // 0x18102cfb5: or rsi, rcx
    rsi = v21229;

    // 0x18102cfcf: or rax, rsi
    rax = v21263;

    // 0x18102d011: mov rdi, qword ptr [rbp - 0x2f8]
    rdi = v15814;

    // 0x18102d089: mov rdi, rax
    rdi = v21585;

    // 0x18102d08c: xor rdi, rsi
    rdi = v21587;

    // 0x18102d093: mov rcx, rdi
    rcx = v21598;

    // 0x18102d09a: mov rdx, rdi
    rdx = v21598;

    // 0x18102d0ae: mov r9, rax
    r9 = v21585;

    // 0x18102d0b1: xor r9, r8
    r9 = v21627;

    // 0x18102d0b8: mov rcx, r9
    rcx = v21638;

    // 0x18102d0bf: mov r10, r9
    r10 = v21638;

    // 0x18102d0f1: mov rdi, rax
    rdi = v21585;

    // 0x18102d0fa: xor rdi, rsi
    rdi = v21706;

    // 0x18102d101: mov rcx, rdi
    rcx = v21723;

    // 0x18102d108: mov r8, rdi
    r8 = v21723;

    // 0x18102d13b: xor rax, r8
    rax = v21780;

    // 0x18102d142: mov rcx, rax
    rcx = v21795;

    // 0x18102d149: mov rsi, rax
    rsi = v21795;

    // 0x18102d153: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v13159;

    // 0x18102d192: mov rdx, qword ptr [rbp - 0x30]
    rdx = v14553;

    // 0x18102d1b8: mov r11, r9
    r11 = v21900;

    // 0x18102d23f: mov r8, rsi
    r8 = v22164;

    // 0x18102d242: xor r8, rdi
    r8 = v22166;

    // 0x18102d249: mov rcx, r8
    rcx = v22177;

    // 0x18102d250: mov r9, r8
    r9 = v22177;

    // 0x18102d264: mov r10, rsi
    r10 = v22164;

    // 0x18102d267: xor r10, r13
    r10 = v22206;

    // 0x18102d26e: mov rcx, r10
    rcx = v22217;

    // 0x18102d275: mov rax, r10
    rax = v22217;

    // 0x18102d289: mov rbx, rsi
    rbx = v22164;

    // 0x18102d28c: xor rbx, r11
    rbx = v22246;

    // 0x18102d293: mov rcx, rbx
    rcx = v22257;

    // 0x18102d29a: mov r14, rbx
    r14 = v22257;

    // 0x18102d2ae: xor rsi, r15
    rsi = v22286;

    // 0x18102d2b5: mov rcx, rsi
    rcx = v22295;

    // 0x18102d2bc: mov r12, rsi
    r12 = v22295;

    // 0x18102d312: or rax, rcx
    rax = v22355;

    // 0x18102d315: or rax, rdi
    rax = v22382;

    // 0x18102d318: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x18102d34d: mov r10, qword ptr [rbp - 0x10]
    r10 = v21900;

    // 0x18102d36c: mov r14, r10
    r14 = v22504;

    // 0x18102d3f0: mov rax, r14
    rax = v22762;

    // 0x18102d3f3: xor rax, rcx
    rax = v22764;

    // 0x18102d3fa: mov rcx, rax
    rcx = v22775;

    // 0x18102d401: mov r10, rax
    r10 = v22775;

    // 0x18102d415: mov r8, r14
    r8 = v22762;

    // 0x18102d418: xor r8, r11
    r8 = v22804;

    // 0x18102d41f: mov rcx, r8
    rcx = v22815;

    // 0x18102d426: mov r15, r8
    r15 = v22815;

    // 0x18102d43a: mov r13, r14
    r13 = v22762;

    // 0x18102d43d: xor r13, rdi
    r13 = v22844;

    // 0x18102d444: mov rcx, r13
    rcx = v22855;

    // 0x18102d44b: mov r12, r13
    r12 = v22855;

    // 0x18102d45f: xor r14, rsi
    r14 = v22884;

    // 0x18102d466: mov rcx, r14
    rcx = v22893;

    // 0x18102d46d: mov r9, r14
    r9 = v22893;

    // 0x18102d4d0: or rsi, rax
    rsi = v22957;

    // 0x18102d4d3: or rsi, rcx
    rsi = v22984;

    // 0x18102d4ea: mov r12, rbx
    r12 = v23054;

    // 0x18102d4ed: mov r14, qword ptr [rbp - 0xa8]
    r14 = v22473;

    // 0x18102d4f4: mov rax, r14
    rax = v23064;

    // 0x18102d502: mov rcx, qword ptr [rbp - 0x10]
    rcx = v21900;

    // 0x18102d519: mov r15, rcx
    r15 = v23086;

    // 0x18102d5a2: mov r9, rdi
    r9 = v23368;

    // 0x18102d5a5: xor r9, r8
    r9 = v23370;

    // 0x18102d5ac: mov rcx, r9
    rcx = v23381;

    // 0x18102d5b3: mov rsi, r9
    rsi = v23381;

    // 0x18102d5ba: shr rsi, cl
    rsi = v23396;

    // 0x18102d5c7: mov r11, rdi
    r11 = v23368;

    // 0x18102d5ca: xor r11, r10
    r11 = v23410;

    // 0x18102d5d1: mov rcx, r11
    rcx = v23421;

    // 0x18102d5d8: mov rax, r11
    rax = v23421;

    // 0x18102d60a: mov r8, rdi
    r8 = v23368;

    // 0x18102d615: xor r8, rsi
    r8 = v23489;

    // 0x18102d61c: mov rcx, r8
    rcx = v23506;

    // 0x18102d623: mov r9, r8
    r9 = v23506;

    // 0x18102d654: xor rdi, rsi
    rdi = v23563;

    // 0x18102d65b: mov rcx, rdi
    rcx = v23578;

    // 0x18102d662: mov r8, rdi
    r8 = v23578;

    // 0x18102d699: mov rsi, r12
    rsi = v23062;

    // 0x18102d6a7: mov rax, r14
    rax = v23064;

    // 0x18102d6cd: mov rax, r15
    rax = v23131;

    // 0x18102d759: mov r9, rdi
    r9 = v23995;

    // 0x18102d75c: xor r9, r8
    r9 = v23997;

    // 0x18102d763: mov rcx, r9
    rcx = v24008;

    // 0x18102d76a: mov r10, r9
    r10 = v24008;

    // 0x18102d771: shr r10, cl
    r10 = v24023;

    // 0x18102d77e: mov rbx, rdi
    rbx = v23995;

    // 0x18102d781: xor rbx, rax
    rbx = v24037;

    // 0x18102d788: mov rcx, rbx
    rcx = v24048;

    // 0x18102d78f: mov r11, rbx
    r11 = v24048;

    // 0x18102d7a3: mov r14, rdi
    r14 = v23995;

    // 0x18102d7a6: xor r14, rsi
    r14 = v24077;

    // 0x18102d7ad: mov rcx, r14
    rcx = v24088;

    // 0x18102d7b4: mov r15, r14
    r15 = v24088;

    // 0x18102d7c8: xor rdi, r12
    rdi = v24117;

    // 0x18102d7cf: mov rcx, rdi
    rcx = v24126;

    // 0x18102d7d6: mov r13, rdi
    r13 = v24126;

    // 0x18102d815: or rcx, rax
    rcx = v24186;

    // 0x18102d831: or rax, rcx
    rax = v24220;

    // 0x18102d838: mov rbx, rsi
    rbx = v24268;

    // 0x18102d842: mov r15, qword ptr [rbp - 0x10]
    r15 = v21900;

    // 0x18102d846: mov rdi, r15
    rdi = v24283;

    // 0x18102d860: mov rsi, rdi
    rsi = v24296;

    // 0x18102d863: xor rsi, rax
    rsi = v24303;

    // 0x18102d86a: mov rcx, rsi
    rcx = v24314;

    // 0x18102d871: mov r9, rsi
    r9 = v24314;

    // 0x18102d885: mov r10, rdi
    r10 = v24296;

    // 0x18102d888: xor r10, r8
    r10 = v24343;

    // 0x18102d88f: mov rcx, r10
    rcx = v24354;

    // 0x18102d896: mov r11, r10
    r11 = v24354;

    // 0x18102d8a5: mov rdx, qword ptr [rbp - 8]
    rdx = v23684;

    // 0x18102d8de: mov rsi, rdi
    rsi = v24296;

    // 0x18102d8e9: xor rsi, rax
    rsi = v24461;

    // 0x18102d8f0: mov rcx, rsi
    rcx = v24478;

    // 0x18102d8f7: mov r8, rsi
    r8 = v24478;

    // 0x18102d928: xor rdi, rax
    rdi = v24535;

    // 0x18102d92f: mov rcx, rdi
    rcx = v24550;

    // 0x18102d936: mov rsi, rdi
    rsi = v24550;

    // 0x18102d964: mov r10, r15
    r10 = v24283;

    // 0x18102d978: mov rax, r10
    rax = v24636;

    // 0x18102d97b: xor rax, rcx
    rax = v24643;

    // 0x18102d982: mov rcx, rax
    rcx = v24654;

    // 0x18102d989: mov r11, rax
    r11 = v24654;

    // 0x18102d99d: mov r14, r10
    r14 = v24636;

    // 0x18102d9a0: xor r14, r9
    r14 = v24683;

    // 0x18102d9a7: mov rcx, r14
    rcx = v24694;

    // 0x18102d9ae: mov r8, r14
    r8 = v24694;

    // 0x18102d9c2: mov rsi, r10
    rsi = v24636;

    // 0x18102d9c5: xor rsi, r15
    rsi = v24723;

    // 0x18102d9cc: mov rcx, rsi
    rcx = v24734;

    // 0x18102d9d3: mov r12, rsi
    r12 = v24734;

    // 0x18102d9e7: xor r10, r13
    r10 = v24763;

    // 0x18102d9ee: mov rcx, r10
    rcx = v24772;

    // 0x18102d9f5: mov rdi, r10
    rdi = v24772;

    // 0x18102da4d: or rcx, rax
    rcx = v24875;

    // 0x18102da69: or rax, rcx
    rax = v24909;

    // 0x18102da70: mov rdx, rsi
    rdx = v24957;

    // 0x18102da7a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v21900;

    // 0x18102da94: mov r11, rdi
    r11 = v24983;

    // 0x18102da97: xor r11, rax
    r11 = v24990;

    // 0x18102da9e: mov rcx, r11
    rcx = v25001;

    // 0x18102daa5: mov r9, r11
    r9 = v25001;

    // 0x18102dab9: mov r8, rdi
    r8 = v24983;

    // 0x18102dabc: xor r8, rax
    r8 = v25030;

    // 0x18102dac3: mov rcx, r8
    rcx = v25041;

    // 0x18102daca: mov rbx, r8
    rbx = v25041;

    // 0x18102dade: mov r14, rdi
    r14 = v24983;

    // 0x18102dae1: xor r14, rsi
    r14 = v25070;

    // 0x18102dae8: mov rcx, r14
    rcx = v25081;

    // 0x18102daef: mov r15, r14
    r15 = v25081;

    // 0x18102db03: xor rdi, r12
    rdi = v25110;

    // 0x18102db0a: mov rcx, rdi
    rcx = v25119;

    // 0x18102db11: mov r13, rdi
    r13 = v25119;

    // 0x18102db18: shr r13, cl
    r13 = v25134;

    // 0x18102db31: and rdx, r10
    rdx = v25165;

    // 0x18102db91: or rsi, rcx
    rsi = v25254;

    // 0x18102db96: or rsi, rax
    rsi = v25227;

    // 0x18102dba1: mov r14, qword ptr [rbp - 0x10]
    r14 = v21900;

    // 0x18102dbb3: mov r8, r14
    r8 = v25322;

    // 0x18102dbb6: xor r8, rdi
    r8 = v25329;

    // 0x18102dbbd: mov rcx, r8
    rcx = v25340;

    // 0x18102dbc4: mov rsi, r8
    rsi = v25340;

    // 0x18102dbd8: mov r9, r14
    r9 = v25322;

    // 0x18102dbdb: xor r9, r11
    r9 = v25369;

    // 0x18102dbe2: mov rcx, r9
    rcx = v25380;

    // 0x18102dbe9: mov rax, r9
    rax = v25380;

    // 0x18102dc05: mov rdx, qword ptr [rbp - 8]
    rdx = v25176;

    // 0x18102dc09: and rdx, r10
    rdx = v25426;

    // 0x18102dc3b: mov rdi, r14
    rdi = v25322;

    // 0x18102dc44: xor rdi, rsi
    rdi = v25494;

    // 0x18102dc4b: mov rcx, rdi
    rcx = v25511;

    // 0x18102dc52: mov r8, rdi
    r8 = v25511;

    // 0x18102dc83: mov r8, r14
    r8 = v25322;

    // 0x18102dc86: xor r8, rsi
    r8 = v25568;

    // 0x18102dc8d: mov rcx, r8
    rcx = v25585;

    // 0x18102dc94: mov rdi, r8
    rdi = v25585;

    // 0x18102dcc2: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v22473;

    // 0x18102dcdb: mov r9, rdx
    r9 = v25666;

    // 0x18102dcde: xor r9, rax
    r9 = v25673;

    // 0x18102dce5: mov rcx, r9
    rcx = v25684;

    // 0x18102dcec: mov r10, r9
    r10 = v25684;

    // 0x18102dd00: mov rax, rdx
    rax = v25666;

    // 0x18102dd03: xor rax, rdi
    rax = v25713;

    // 0x18102dd0a: mov rcx, rax
    rcx = v25724;

    // 0x18102dd11: mov r8, rax
    r8 = v25724;

    // 0x18102dd25: mov rsi, rdx
    rsi = v25666;

    // 0x18102dd28: xor rsi, rcx
    rsi = v25753;

    // 0x18102dd2f: mov rcx, rsi
    rcx = v25764;

    // 0x18102dd36: mov r14, rsi
    r14 = v25764;

    // 0x18102dd3d: shr r14, cl
    r14 = v25779;

    // 0x18102dd4a: xor rdx, r15
    rdx = v25793;

    // 0x18102dd51: mov rcx, rdx
    rcx = v25802;

    // 0x18102dd58: mov r12, rdx
    r12 = v25802;

    // 0x18102dd78: mov r11, qword ptr [rbp - 8]
    r11 = v25437;

    // 0x18102dd7c: and r11, rbx
    r11 = v25855;

    // 0x18102ddcb: or rcx, rax
    rcx = v25906;

    // 0x18102dde7: or rax, rcx
    rax = v25942;

    // 0x18102dded: mov r15, rdx
    r15 = v25990;

    // 0x18102ddf7: mov r10, qword ptr [rbp - 0x390]
    r10 = v22486;

    // 0x18102de10: mov rsi, r10
    rsi = v26009;

    // 0x18102de13: xor rsi, rax
    rsi = v26016;

    // 0x18102de1a: mov rcx, rsi
    rcx = v26027;

    // 0x18102de21: mov rdi, rsi
    rdi = v26027;

    // 0x18102de35: mov rbx, r10
    rbx = v26009;

    // 0x18102de38: xor rbx, rax
    rbx = v26056;

    // 0x18102de3f: mov rcx, rbx
    rcx = v26067;

    // 0x18102de46: mov r12, rbx
    r12 = v26067;

    // 0x18102de5a: mov rax, r10
    rax = v26009;

    // 0x18102de5d: xor rax, r9
    rax = v26096;

    // 0x18102de64: mov rcx, rax
    rcx = v26107;

    // 0x18102de6b: mov r13, rax
    r13 = v26107;

    // 0x18102de7f: xor r10, r14
    r10 = v26136;

    // 0x18102de86: mov rcx, r10
    rcx = v26145;

    // 0x18102de8d: mov rdx, r10
    rdx = v26145;

    // 0x18102deec: or rax, rcx
    rax = v26218;

    // 0x18102df0d: or rcx, rax
    rcx = v26252;

    // 0x18102df2c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v21319;

    // 0x18102df3f: mov rdi, r11
    rdi = v25866;

    // 0x18102df42: mov rax, qword ptr [rbp - 0x18]
    rax = v20768;

    // 0x18102df4d: mov rcx, rdx
    rcx = v26339;

    // 0x18102df60: mov rax, rdi
    rax = v26388;

    // 0x18102df6a: mov rax, rcx
    rax = v26409;

    // 0x18102df6d: sbb rax, rdx
    rax = v26463;

    // 0x18102df74: mov r9, qword ptr [rbp - 0x388]
    r9 = v23068;

    // 0x18102df8d: mov r8, r9
    r8 = v26488;

    // 0x18102df90: xor r8, r15
    r8 = v26495;

    // 0x18102df97: mov rcx, r8
    rcx = v26506;

    // 0x18102df9e: mov r10, r8
    r10 = v26506;

    // 0x18102dfb2: mov rdi, r9
    rdi = v26488;

    // 0x18102dfb5: xor rdi, r13
    rdi = v26535;

    // 0x18102dfbc: mov rcx, rdi
    rcx = v26546;

    // 0x18102dfc3: mov r11, rdi
    r11 = v26546;

    // 0x18102dfd7: mov rdx, r9
    rdx = v26488;

    // 0x18102dfda: xor rdx, r14
    rdx = v26575;

    // 0x18102dfe1: mov rcx, rdx
    rcx = v26586;

    // 0x18102dfe8: mov rax, rdx
    rax = v26586;

    // 0x18102dffc: xor r9, rbx
    r9 = v26615;

    // 0x18102e003: mov rcx, r9
    rcx = v26624;

    // 0x18102e00a: mov rsi, r9
    rsi = v26624;

    // 0x18102e069: or rax, rdx
    rax = v26723;

    // 0x18102e06e: or rax, rcx
    rax = v26696;

    // 0x18102e07b: mov rsi, qword ptr [rbp - 0x380]
    rsi = v23705;

    // 0x18102e094: mov r9, rsi
    r9 = v26795;

    // 0x18102e097: xor r9, rax
    r9 = v26802;

    // 0x18102e09e: mov rcx, r9
    rcx = v26813;

    // 0x18102e0a5: mov r10, r9
    r10 = v26813;

    // 0x18102e0b9: mov r13, rsi
    r13 = v26795;

    // 0x18102e0bc: xor r13, r11
    r13 = v26842;

    // 0x18102e0c3: mov rcx, r13
    rcx = v26853;

    // 0x18102e0ca: mov rax, r13
    rax = v26853;

    // 0x18102e0de: mov r8, rsi
    r8 = v26795;

    // 0x18102e0e1: xor r8, rdi
    r8 = v26882;

    // 0x18102e0e8: mov rcx, r8
    rcx = v26893;

    // 0x18102e0ef: mov rbx, r8
    rbx = v26893;

    // 0x18102e103: xor rsi, r14
    rsi = v26922;

    // 0x18102e10a: mov rcx, rsi
    rcx = v26931;

    // 0x18102e111: mov r15, rsi
    r15 = v26931;

    // 0x18102e166: or rdx, rcx
    rdx = v27017;

    // 0x18102e182: or rax, rdx
    rax = v27051;

    // 0x18102e188: mov rax, rcx
    rax = v27099;

    // 0x18102e18f: mov r8, qword ptr [rbp - 0xa8]
    r8 = v22473;

    // 0x18102e196: mov rsi, r8
    rsi = v27114;

    // 0x18102e1b6: mov r10, rsi
    r10 = v27138;

    // 0x18102e1b9: xor r10, rcx
    r10 = v27145;

    // 0x18102e1c0: mov rcx, r10
    rcx = v27156;

    // 0x18102e1c7: mov rdi, r10
    rdi = v27156;

    // 0x18102e1db: mov r11, rsi
    r11 = v27138;

    // 0x18102e1de: xor r11, rcx
    r11 = v27185;

    // 0x18102e1e5: mov rcx, r11
    rcx = v27196;

    // 0x18102e1ec: mov rdx, r11
    rdx = v27196;

    // 0x18102e200: mov rbx, rsi
    rbx = v27138;

    // 0x18102e203: xor rbx, r9
    rbx = v27225;

    // 0x18102e20a: mov rcx, rbx
    rcx = v27236;

    // 0x18102e211: mov r14, rbx
    r14 = v27236;

    // 0x18102e225: xor rsi, r15
    rsi = v27265;

    // 0x18102e22c: mov rcx, rsi
    rcx = v27274;

    // 0x18102e233: mov r13, rsi
    r13 = v27274;

    // 0x18102e296: or rcx, rax
    rcx = v27364;

    // 0x18102e2b2: or rax, rcx
    rax = v27398;

    // 0x18102e2c8: mov rsi, r8
    rsi = v27459;

    // 0x18102e2dd: mov rax, rsi
    rax = v27481;

    // 0x18102e2e0: xor rax, rcx
    rax = v27488;

    // 0x18102e2e7: mov rcx, rax
    rcx = v27499;

    // 0x18102e2ee: mov r9, rax
    r9 = v27499;

    // 0x18102e302: mov rdx, rsi
    rdx = v27481;

    // 0x18102e305: xor rdx, r11
    rdx = v27528;

    // 0x18102e30c: mov rcx, rdx
    rcx = v27539;

    // 0x18102e313: mov r10, rdx
    r10 = v27539;

    // 0x18102e327: mov rbx, rsi
    rbx = v27481;

    // 0x18102e32a: xor rbx, r8
    rbx = v27568;

    // 0x18102e331: mov rcx, rbx
    rcx = v27579;

    // 0x18102e338: mov r14, rbx
    r14 = v27579;

    // 0x18102e34c: xor rsi, r15
    rsi = v27608;

    // 0x18102e353: mov rcx, rsi
    rcx = v27617;

    // 0x18102e35a: mov r13, rsi
    r13 = v27617;

    // 0x18102e3ca: or rdx, rcx
    rdx = v27732;

    // 0x18102e3cf: or rdx, rax
    rdx = v27705;

    // 0x18102e3dd: mov r11, qword ptr [rbp - 0xa8]
    r11 = v22473;

    // 0x18102e3e4: mov rsi, r11
    rsi = v27798;

    // 0x18102e404: mov r8, rsi
    r8 = v27822;

    // 0x18102e407: xor r8, rdi
    r8 = v27829;

    // 0x18102e40e: mov rcx, r8
    rcx = v27840;

    // 0x18102e415: mov rdx, r8
    rdx = v27840;

    // 0x18102e429: mov r10, rsi
    r10 = v27822;

    // 0x18102e42c: xor r10, r9
    r10 = v27869;

    // 0x18102e433: mov rcx, r10
    rcx = v27880;

    // 0x18102e43a: mov rax, r10
    rax = v27880;

    // 0x18102e47f: mov rdi, rsi
    rdi = v27822;

    // 0x18102e488: xor rdi, rdx
    rdi = v27981;

    // 0x18102e48f: mov rcx, rdi
    rcx = v27998;

    // 0x18102e496: mov r8, rdi
    r8 = v27998;

    // 0x18102e4c9: xor rsi, rdx
    rsi = v28055;

    // 0x18102e4d0: mov rcx, rsi
    rcx = v28070;

    // 0x18102e4d7: mov rdi, rsi
    rdi = v28070;

    // 0x18102e509: mov rax, r11
    rax = v27798;

    // 0x18102e51a: mov r10, rax
    r10 = v28160;

    // 0x18102e51d: xor r10, rcx
    r10 = v28167;

    // 0x18102e524: mov rcx, r10
    rcx = v28178;

    // 0x18102e52b: mov rdi, r10
    rdi = v28178;

    // 0x18102e53f: mov r11, rax
    r11 = v28160;

    // 0x18102e542: xor r11, r9
    r11 = v28207;

    // 0x18102e549: mov rcx, r11
    rcx = v28218;

    // 0x18102e550: mov rdx, r11
    rdx = v28218;

    // 0x18102e564: mov rbx, rax
    rbx = v28160;

    // 0x18102e56e: xor rbx, r8
    rbx = v28247;

    // 0x18102e575: mov rcx, rbx
    rcx = v28269;

    // 0x18102e57c: mov r14, rbx
    r14 = v28269;

    // 0x18102e590: xor rax, r15
    rax = v28298;

    // 0x18102e597: mov rcx, rax
    rcx = v28307;

    // 0x18102e59e: mov r13, rax
    r13 = v28307;

    // 0x18102e5fd: or rdx, rcx
    rdx = v28400;

    // 0x18102e617: or rax, rdx
    rax = v28434;

    // 0x18102e639: and r12, rcx
    r12 = v28505;

    // 0x18102e66c: mov r8, qword ptr [rbp - 0x2d8]
    r8 = v16522;

    // 0x18102e705: mov r9, rsi
    r9 = v28798;

    // 0x18102e708: xor r9, rax
    r9 = v28800;

    // 0x18102e70f: mov rcx, r9
    rcx = v28811;

    // 0x18102e716: mov rdi, r9
    rdi = v28811;

    // 0x18102e71d: shr rdi, cl
    rdi = v28826;

    // 0x18102e72a: mov r8, rsi
    r8 = v28798;

    // 0x18102e72d: xor r8, rdx
    r8 = v28840;

    // 0x18102e734: mov rcx, r8
    rcx = v28851;

    // 0x18102e73b: mov r10, r8
    r10 = v28851;

    // 0x18102e74f: mov rbx, rsi
    rbx = v28798;

    // 0x18102e752: xor rbx, r11
    rbx = v28880;

    // 0x18102e759: mov rcx, rbx
    rcx = v28891;

    // 0x18102e760: mov r14, rbx
    r14 = v28891;

    // 0x18102e774: xor rsi, r15
    rsi = v28920;

    // 0x18102e77b: mov rcx, rsi
    rcx = v28929;

    // 0x18102e782: mov r12, rsi
    r12 = v28929;

    // 0x18102e7c1: or rcx, rax
    rcx = v28989;

    // 0x18102e7db: or rax, rcx
    rax = v29023;

    // 0x18102e830: mov rcx, qword ptr [rbp - 0x210]
    rcx = v17232;

    // 0x18102e83b: mov r8, rcx
    r8 = v29188;

    // 0x18102e83e: mov rdi, qword ptr [rbp - 0x218]
    rdi = v17190;

    // 0x18102e860: mov rsi, rdi
    rsi = v29200;

    // 0x18102e870: mov rdi, rsi
    rdi = v29265;

    // 0x18102e8b5: mov rax, rsi
    rax = v29383;

    // 0x18102e8c2: xor rax, r13
    rax = v29387;

    // 0x18102e8c9: mov rcx, rax
    rcx = v29396;

    // 0x18102e8d0: mov rdi, rax
    rdi = v29396;

    // 0x18102e8e4: mov r8, rsi
    r8 = v29383;

    // 0x18102e8e7: xor r8, rdx
    r8 = v29425;

    // 0x18102e8ee: mov rcx, r8
    rcx = v29436;

    // 0x18102e8f5: mov r9, r8
    r9 = v29436;

    // 0x18102e8ff: mov r10, rsi
    r10 = v29383;

    // 0x18102e90c: xor r10, r12
    r10 = v29467;

    // 0x18102e913: mov rcx, r10
    rcx = v29476;

    // 0x18102e91a: mov r11, r10
    r11 = v29476;

    // 0x18102e92e: xor rsi, rbx
    rsi = v29505;

    // 0x18102e935: mov rcx, rsi
    rcx = v29514;

    // 0x18102e93c: mov r14, rsi
    r14 = v29514;

    // 0x18102e992: or rdx, rax
    rdx = v29574;

    // 0x18102e995: or rdx, rcx
    rdx = v29601;

    // 0x18102e9c1: mov rcx, qword ptr [rbp - 0x2d0]
    rcx = v17823;

    // 0x18102e9cc: mov rdx, qword ptr [rbp - 0x200]
    rdx = v17865;

    // 0x18102e9de: mov rdi, rdx
    rdi = v29739;

    // 0x18102e9e1: mov r8, qword ptr [rbp - 0x2c8]
    r8 = v17912;

    // 0x18102ea01: mov rax, qword ptr [rbp - 0x1f8]
    rax = v17954;

    // 0x18102ea0f: mov r9, rax
    r9 = v29790;

    // 0x18102ea59: mov rcx, qword ptr [rbp - 0x2c0]
    rcx = v18068;

    // 0x18102ea80: mov r9, rsi
    r9 = v29971;

    // 0x18102ea83: xor r9, rax
    r9 = v29973;

    // 0x18102ea8a: mov rcx, r9
    rcx = v29984;

    // 0x18102ea91: mov rdi, r9
    rdi = v29984;

    // 0x18102eaa5: mov r8, rsi
    r8 = v29971;

    // 0x18102eaa8: xor r8, rdx
    r8 = v30013;

    // 0x18102eaaf: mov rcx, r8
    rcx = v30024;

    // 0x18102eab6: mov r10, r8
    r10 = v30024;

    // 0x18102eabd: shr r10, cl
    r10 = v30039;

    // 0x18102eaca: mov rbx, rsi
    rbx = v29971;

    // 0x18102eacd: xor rbx, r11
    rbx = v30053;

    // 0x18102ead4: mov rcx, rbx
    rcx = v30064;

    // 0x18102eadb: mov r14, rbx
    r14 = v30064;

    // 0x18102eaef: xor rsi, r12
    rsi = v30093;

    // 0x18102eaf6: mov rcx, rsi
    rcx = v30102;

    // 0x18102eafd: mov r13, rsi
    r13 = v30102;

    // 0x18102eb3c: or rcx, rax
    rcx = v30162;

    // 0x18102eb56: or rax, rcx
    rax = v30196;

    // 0x18102eb82: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v18594;

    // 0x18102eb8d: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v18554;

    // 0x18102eb97: mov rdx, rcx
    rdx = v30308;

    // 0x18102eba4: mov r8, qword ptr [rbp - 0x2b0]
    r8 = v18683;

    // 0x18102ebc4: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v18643;

    // 0x18102ebce: mov rax, r8
    rax = v30337;

    // 0x18102ebd4: mov r9, rdi
    r9 = v30378;

    // 0x18102ebd9: mov rdi, rax
    rdi = v30398;

    // 0x18102ec4a: mov r9, rsi
    r9 = v30564;

    // 0x18102ec4d: xor r9, rax
    r9 = v30566;

    // 0x18102ec54: mov rcx, r9
    rcx = v30577;

    // 0x18102ec5b: mov rdi, r9
    rdi = v30577;

    // 0x18102ec62: shr rdi, cl
    rdi = v30592;

    // 0x18102ec6f: mov r8, rsi
    r8 = v30564;

    // 0x18102ec72: xor r8, rdx
    r8 = v30606;

    // 0x18102ec79: mov rcx, r8
    rcx = v30617;

    // 0x18102ec80: mov r10, r8
    r10 = v30617;

    // 0x18102ec94: mov rbx, rsi
    rbx = v30564;

    // 0x18102ec97: xor rbx, r11
    rbx = v30646;

    // 0x18102ec9e: mov rcx, rbx
    rcx = v30657;

    // 0x18102eca5: mov r14, rbx
    r14 = v30657;

    // 0x18102ecb9: xor rsi, r12
    rsi = v30686;

    // 0x18102ecc0: mov rcx, rsi
    rcx = v30695;

    // 0x18102ecc7: mov r13, rsi
    r13 = v30695;

    // 0x18102ecce: shr r13, cl
    r13 = v30710;

    // 0x18102ed06: or rcx, rax
    rcx = v30755;

    // 0x18102ed20: or rax, rcx
    rax = v30789;

    // 0x18102ed43: mov rax, qword ptr [rbp - 0x2a8]
    rax = v19332;

    // 0x18102ed4a: mov rcx, qword ptr [rbp - 0x478]
    rcx = v19290;

    // 0x18102ed6e: mov rax, qword ptr [rbp - 0x468]
    rax = v19421;

    // 0x18102ed79: mov r8, rax
    r8 = v30944;

    // 0x18102ed7c: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v19379;

    // 0x18102ed9e: mov rsi, rdi
    rsi = v30956;

    // 0x18102edae: mov rdi, rsi
    rdi = v31021;

    // 0x18102edfc: mov rdi, rsi
    rdi = v31139;

    // 0x18102edff: xor rdi, rdx
    rdi = v31141;

    // 0x18102ee06: mov rcx, rdi
    rcx = v31152;

    // 0x18102ee0d: mov rax, rdi
    rax = v31152;

    // 0x18102ee21: mov r9, rsi
    r9 = v31139;

    // 0x18102ee24: xor r9, r8
    r9 = v31181;

    // 0x18102ee2b: mov rcx, r9
    rcx = v31192;

    // 0x18102ee32: mov r10, r9
    r10 = v31192;

    // 0x18102ee64: mov rdi, rsi
    rdi = v31139;

    // 0x18102ee70: xor rdi, rdx
    rdi = v31260;

    // 0x18102ee77: mov rcx, rdi
    rcx = v31277;

    // 0x18102ee7e: mov r8, rdi
    r8 = v31277;

    // 0x18102eeb4: xor rsi, rdx
    rsi = v31334;

    // 0x18102eebb: mov rcx, rsi
    rcx = v31349;

    // 0x18102eec2: mov rdi, rsi
    rdi = v31349;

    // 0x18102ef11: mov rax, qword ptr [rbp - 0x2a0]
    rax = v20049;

    // 0x18102ef18: mov rcx, qword ptr [rbp - 0x448]
    rcx = v20082;

    // 0x18102ef34: mov rax, rcx
    rax = v31510;

    // 0x18102ef3f: mov r8, qword ptr [rbp - 0x450]
    r8 = v20169;

    // 0x18102ef49: mov rdi, qword ptr [rbp - 0x298]
    rdi = v20136;

    // 0x18102efc4: mov rdi, rsi
    rdi = v31730;

    // 0x18102efc7: xor rdi, rax
    rdi = v31732;

    // 0x18102efce: mov rcx, rdi
    rcx = v31743;

    // 0x18102efd5: mov r9, rdi
    r9 = v31743;

    // 0x18102efe9: mov r8, rsi
    r8 = v31730;

    // 0x18102efec: xor r8, rdx
    r8 = v31772;

    // 0x18102eff3: mov rcx, r8
    rcx = v31783;

    // 0x18102effa: mov r10, r8
    r10 = v31783;

    // 0x18102f00e: mov r11, rsi
    r11 = v31730;

    // 0x18102f011: xor r11, r13
    r11 = v31812;

    // 0x18102f018: mov rcx, r11
    rcx = v31823;

    // 0x18102f01f: mov rbx, r11
    rbx = v31823;

    // 0x18102f033: xor rsi, r14
    rsi = v31852;

    // 0x18102f03a: mov rcx, rsi
    rcx = v31861;

    // 0x18102f041: mov r12, rsi
    r12 = v31861;

    // 0x18102f080: or rcx, rax
    rcx = v31921;

    // 0x18102f09a: or rax, rcx
    rax = v31955;

    // 0x18102f0bc: and r15, rcx
    r15 = v32026;

    // 0x18102f0c2: mov rax, r15
    rax = v32035;

    // 0x18102f0c5: mov rdx, qword ptr [rbp - 0x438]
    rdx = v28514;

    // 0x18102f0cf: mov rsi, qword ptr [rbp - 0x10]
    rsi = v26388;

    // 0x18102f0d7: mov rdi, qword ptr [rbp - 0x440]
    rdi = v26409;

    // 0x18102f0de: mov rcx, rdi
    rcx = v32063;

    // 0x18102f0e1: sbb rcx, qword ptr [rbp - 0x78]
    rcx = v32065;

    // 0x18102f0e8: mov rdx, qword ptr [rbp - 8]
    rdx = v26444;

    // 0x18102f0ef: mov rsi, qword ptr [rbp - 0x80]
    rsi = v26465;

    // 0x18102f0f3: sbb rdi, rsi
    rdi = v32063;

    // 0x18102f0f6: sbb r15, rax
    r15 = v32075;

    // 0x18102f102: and rsi, rax
    rsi = v32118;

    // 0x18102f112: mov rcx, rdx
    rcx = v32083;

    // 0x18102f123: mov rax, rdx
    rax = v32083;

    // 0x18102f133: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2844;

    // 0x18102f13a: sub rax, rcx
    rax = v32146;

    // 0x18102f13d: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2831;

    // 0x18102f144: sbb rsi, rdi
    rsi = v32163;

    // 0x18102f147: mov rdx, qword ptr [rbp - 0x290]
    rdx = v15024;

    // 0x18102f161: mov rdx, rax
    rdx = v32208;

    // 0x18102f164: add rdx, rcx
    rdx = v32171;

    // 0x18102f16e: mov rcx, rsi
    rcx = v32193;

    // 0x18102f17b: mov rax, qword ptr [rbp - 0x570]
    rax = v5452;

    // 0x18102f18b: mov rcx, qword ptr [rbp - 0x568]
    rcx = v5650;

    // 0x18102f1a6: mov rdi, rax
    rdi = v32305;

    // 0x18102f1b0: mov rcx, rdi
    rcx = v32318;

    // 0x18102f1b7: mov rdx, rdi
    rdx = v32318;

    // 0x18102f1cb: mov r9, rax
    r9 = v32305;

    // 0x18102f1d5: mov rcx, r9
    rcx = v32358;

    // 0x18102f1dc: mov r10, r9
    r10 = v32358;

    // 0x18102f1e3: shr r10, cl
    r10 = v32373;

    // 0x18102f1e6: mov r11, rax
    r11 = v32305;

    // 0x18102f1fa: mov rcx, r11
    rcx = v32398;

    // 0x18102f201: mov rbx, r11
    rbx = v32398;

    // 0x18102f21c: mov rcx, rax
    rcx = v32436;

    // 0x18102f223: mov r15, rax
    r15 = v32436;

    // 0x18102f282: mov rcx, qword ptr [rbp - 0x4b0]
    rcx = v11839;

    // 0x18102f292: mov rdx, qword ptr [rbp - 0x4a0]
    rdx = v11988;

    // 0x18102f2ae: mov r9, rdx
    r9 = v32613;

    // 0x18102f2b8: mov rcx, r9
    rcx = v32626;

    // 0x18102f2bf: mov rsi, r9
    rsi = v32626;

    // 0x18102f2d3: mov r10, rdx
    r10 = v32613;

    // 0x18102f2dd: mov rcx, r10
    rcx = v32666;

    // 0x18102f2e4: mov r11, r10
    r11 = v32666;

    // 0x18102f2f8: mov r14, rdx
    r14 = v32613;

    // 0x18102f302: mov rcx, r14
    rcx = v32706;

    // 0x18102f309: mov r15, r14
    r15 = v32706;

    // 0x18102f310: shr r15, cl
    r15 = v32721;

    // 0x18102f324: mov rcx, rdx
    rcx = v32744;

    // 0x18102f32b: mov r13, rdx
    r13 = v32744;

    // 0x18102f396: mov rax, qword ptr [rbp - 0x4d8]
    rax = v10815;

    // 0x18102f3a6: mov rcx, qword ptr [rbp - 0x4d0]
    rcx = v10981;

    // 0x18102f3c1: mov r10, rdi
    r10 = v32949;

    // 0x18102f3cb: mov rcx, r10
    rcx = v32962;

    // 0x18102f3d2: mov r8, r10
    r8 = v32962;

    // 0x18102f3e6: mov r11, rdi
    r11 = v32949;

    // 0x18102f3f0: mov rcx, r11
    rcx = v33002;

    // 0x18102f3f7: mov rbx, r11
    rbx = v33002;

    // 0x18102f40b: mov r14, rdi
    r14 = v32949;

    // 0x18102f415: mov rcx, r14
    rcx = v33042;

    // 0x18102f41c: mov r15, r14
    r15 = v33042;

    // 0x18102f437: mov rcx, rdi
    rcx = v33080;

    // 0x18102f43e: mov rdx, rdi
    rdx = v33080;

    // 0x18102f44b: mov rcx, qword ptr [rbp - 8]
    rcx = v32781;

    // 0x18102f4ad: mov rax, qword ptr [rbp - 0x518]
    rax = v7673;

    // 0x18102f4bd: mov rcx, qword ptr [rbp - 0x500]
    rcx = v7824;

    // 0x18102f4d9: mov rdx, r10
    rdx = v33292;

    // 0x18102f4e3: mov rcx, rdx
    rcx = v33305;

    // 0x18102f4ea: mov r8, rdx
    r8 = v33305;

    // 0x18102f4f1: shr r8, cl
    r8 = v33320;

    // 0x18102f4fe: mov rbx, r10
    rbx = v33292;

    // 0x18102f508: mov rcx, rbx
    rcx = v33345;

    // 0x18102f50f: mov r14, rbx
    r14 = v33345;

    // 0x18102f523: mov r15, r10
    r15 = v33292;

    // 0x18102f52d: mov rcx, r15
    rcx = v33385;

    // 0x18102f534: mov r12, r15
    r12 = v33385;

    // 0x18102f53b: shr r12, cl
    r12 = v33400;

    // 0x18102f54f: mov rcx, r10
    rcx = v33423;

    // 0x18102f556: mov rdi, r10
    rdi = v33423;

    // 0x18102f565: mov rax, qword ptr [rbp - 8]
    rax = v33118;

    // 0x18102f5d6: mov rax, qword ptr [rbp - 0x530]
    rax = v8018;

    // 0x18102f5e6: mov rcx, qword ptr [rbp - 0x510]
    rcx = v8181;

    // 0x18102f601: mov r9, rdi
    r9 = v33646;

    // 0x18102f604: xor r9, rax
    r9 = v33648;

    // 0x18102f60b: mov rcx, r9
    rcx = v33659;

    // 0x18102f612: mov r10, r9
    r10 = v33659;

    // 0x18102f626: mov r14, rdi
    r14 = v33646;

    // 0x18102f629: xor r14, rbx
    r14 = v33688;

    // 0x18102f630: mov rcx, r14
    rcx = v33699;

    // 0x18102f637: mov r11, r14
    r11 = v33699;

    // 0x18102f64b: mov r15, rdi
    r15 = v33646;

    // 0x18102f64e: xor r15, r8
    r15 = v33728;

    // 0x18102f655: mov rcx, r15
    rcx = v33739;

    // 0x18102f65c: mov r12, r15
    r12 = v33739;

    // 0x18102f670: xor rdi, r13
    rdi = v33768;

    // 0x18102f677: mov rcx, rdi
    rcx = v33777;

    // 0x18102f67e: mov rdx, rdi
    rdx = v33777;

    // 0x18102f68d: mov rax, qword ptr [rbp - 8]
    rax = v33470;

    // 0x18102f6db: or rax, rcx
    rax = v33876;

    // 0x18102f6f7: or rcx, rax
    rcx = v33910;

    // 0x18102f6fe: mov rax, qword ptr [rbp - 0x558]
    rax = v8437;

    // 0x18102f70e: mov rcx, qword ptr [rbp - 0x520]
    rcx = v8643;

    // 0x18102f729: mov r8, rdi
    r8 = v34000;

    // 0x18102f72c: xor r8, r13
    r8 = v34002;

    // 0x18102f733: mov rcx, r8
    rcx = v34013;

    // 0x18102f73a: mov r9, r8
    r9 = v34013;

    // 0x18102f74e: mov r14, rdi
    r14 = v34000;

    // 0x18102f751: xor r14, rbx
    r14 = v34042;

    // 0x18102f758: mov rcx, r14
    rcx = v34053;

    // 0x18102f75f: mov r10, r14
    r10 = v34053;

    // 0x18102f773: mov r15, rdi
    r15 = v34000;

    // 0x18102f776: xor r15, rax
    r15 = v34082;

    // 0x18102f77d: mov rcx, r15
    rcx = v34093;

    // 0x18102f784: mov r12, r15
    r12 = v34093;

    // 0x18102f798: xor rdi, r11
    rdi = v34122;

    // 0x18102f79f: mov rcx, rdi
    rcx = v34131;

    // 0x18102f7a6: mov rdx, rdi
    rdx = v34131;

    // 0x18102f7ef: or rax, rcx
    rax = v34223;

    // 0x18102f80b: or rcx, rax
    rcx = v34257;

    // 0x18102f812: mov rax, qword ptr [rbp - 0x4f0]
    rax = v11179;

    // 0x18102f822: mov rcx, qword ptr [rbp - 0x4e8]
    rcx = v11330;

    // 0x18102f83d: mov r9, rdi
    r9 = v34347;

    // 0x18102f840: xor r9, r8
    r9 = v34349;

    // 0x18102f847: mov rcx, r9
    rcx = v34360;

    // 0x18102f84e: mov r10, r9
    r10 = v34360;

    // 0x18102f858: mov r14, rdi
    r14 = v34347;

    // 0x18102f865: xor r14, rax
    r14 = v34391;

    // 0x18102f86c: mov rcx, r14
    rcx = v34400;

    // 0x18102f873: mov rbx, r14
    rbx = v34400;

    // 0x18102f887: mov r15, rdi
    r15 = v34347;

    // 0x18102f88a: xor r15, rax
    r15 = v34429;

    // 0x18102f891: mov rcx, r15
    rcx = v34440;

    // 0x18102f898: mov r12, r15
    r12 = v34440;

    // 0x18102f8ac: xor rdi, r11
    rdi = v34469;

    // 0x18102f8b3: mov rcx, rdi
    rcx = v34478;

    // 0x18102f8ba: mov r13, rdi
    r13 = v34478;

    // 0x18102f8d4: mov rdx, qword ptr [rbp - 8]
    rdx = v34168;

    // 0x18102f921: or rax, rcx
    rax = v34584;

    // 0x18102f93d: or rcx, rax
    rcx = v34618;

    // 0x18102f96c: mov r9, rsi
    r9 = v34708;

    // 0x18102f96f: xor r9, r8
    r9 = v34710;

    // 0x18102f976: mov rcx, r9
    rcx = v34721;

    // 0x18102f97d: mov rdi, r9
    rdi = v34721;

    // 0x18102f991: mov rbx, rsi
    rbx = v34708;

    // 0x18102f994: xor rbx, r10
    rbx = v34750;

    // 0x18102f99b: mov rcx, rbx
    rcx = v34761;

    // 0x18102f9a2: mov r14, rbx
    r14 = v34761;

    // 0x18102f9b6: mov r15, rsi
    r15 = v34708;

    // 0x18102f9b9: xor r15, rax
    r15 = v34790;

    // 0x18102f9c0: mov rcx, r15
    rcx = v34801;

    // 0x18102f9c7: mov r12, r15
    r12 = v34801;

    // 0x18102f9db: xor rsi, rcx
    rsi = v34830;

    // 0x18102f9e2: mov rcx, rsi
    rcx = v34839;

    // 0x18102f9e9: mov r11, rsi
    r11 = v34839;

    // 0x18102f9f0: shr r11, cl
    r11 = v34854;

    // 0x18102fa03: mov r13, qword ptr [rbp - 8]
    r13 = v34533;

    // 0x18102fa46: or rax, rcx
    rax = v34943;

    // 0x18102fa6c: or rcx, rax
    rcx = v34977;

    // 0x18102fa72: mov rax, qword ptr [rbp - 0x3b0]
    rax = v11489;

    // 0x18102fa83: mov rcx, qword ptr [rbp - 0x3a8]
    rcx = v11641;

    // 0x18102fa9e: mov r9, rsi
    r9 = v35064;

    // 0x18102faa1: xor r9, rax
    r9 = v35066;

    // 0x18102faa8: mov rcx, r9
    rcx = v35077;

    // 0x18102faaf: mov rdi, r9
    rdi = v35077;

    // 0x18102fac3: mov rbx, rsi
    rbx = v35064;

    // 0x18102fac6: xor rbx, r10
    rbx = v35106;

    // 0x18102facd: mov rcx, rbx
    rcx = v35117;

    // 0x18102fad4: mov r14, rbx
    r14 = v35117;

    // 0x18102fae8: mov r15, rsi
    r15 = v35064;

    // 0x18102faeb: xor r15, rax
    r15 = v35146;

    // 0x18102faf2: mov rcx, r15
    rcx = v35157;

    // 0x18102faf9: mov r12, r15
    r12 = v35157;

    // 0x18102fb0d: xor rsi, r11
    rsi = v35186;

    // 0x18102fb14: mov rcx, rsi
    rcx = v35195;

    // 0x18102fb1b: mov r13, rsi
    r13 = v35195;

    // 0x18102fb35: mov r8, qword ptr [rbp - 8]
    r8 = v34894;

    // 0x18102fb82: or rax, rcx
    rax = v35301;

    // 0x18102fb9e: or rcx, rax
    rcx = v35335;

    // 0x18102fba4: mov r13, rdx
    r13 = v35383;

    // 0x18102fba7: mov rax, qword ptr [rbp - 0x3c0]
    rax = v10166;

    // 0x18102fbd2: mov r8, rdx
    r8 = v35422;

    // 0x18102fbd5: xor r8, rdi
    r8 = v35424;

    // 0x18102fbdc: mov rcx, r8
    rcx = v35435;

    // 0x18102fbe3: mov rsi, r8
    rsi = v35435;

    // 0x18102fbf7: mov r10, rdx
    r10 = v35422;

    // 0x18102fbfa: xor r10, r9
    r10 = v35464;

    // 0x18102fc01: mov rcx, r10
    rcx = v35475;

    // 0x18102fc08: mov rbx, r10
    rbx = v35475;

    // 0x18102fc1c: mov r14, rdx
    r14 = v35422;

    // 0x18102fc1f: xor r14, rax
    r14 = v35504;

    // 0x18102fc26: mov rcx, r14
    rcx = v35515;

    // 0x18102fc2d: mov r15, r14
    r15 = v35515;

    // 0x18102fc41: xor rdx, r11
    rdx = v35544;

    // 0x18102fc48: mov rcx, rdx
    rcx = v35553;

    // 0x18102fc4f: mov r12, rdx
    r12 = v35553;

    // 0x18102fc8e: or rax, rcx
    rax = v35613;

    // 0x18102fcb4: or rcx, rax
    rcx = v35647;

    // 0x18102fcc0: mov rax, qword ptr [rbp - 0x598]
    rax = v4677;

    // 0x18102fcd0: mov rcx, qword ptr [rbp - 0x588]
    rcx = v4843;

    // 0x18102fceb: mov rdi, rdx
    rdi = v35763;

    // 0x18102fcee: xor rdi, rsi
    rdi = v35765;

    // 0x18102fcf5: mov rcx, rdi
    rcx = v35776;

    // 0x18102fcfc: mov r8, rdi
    r8 = v35776;

    // 0x18102fd10: mov rbx, rdx
    rbx = v35763;

    // 0x18102fd13: xor rbx, r10
    rbx = v35805;

    // 0x18102fd1a: mov rcx, rbx
    rcx = v35816;

    // 0x18102fd21: mov r9, rbx
    r9 = v35816;

    // 0x18102fd35: mov r14, rdx
    r14 = v35763;

    // 0x18102fd38: xor r14, rax
    r14 = v35845;

    // 0x18102fd3f: mov rcx, r14
    rcx = v35856;

    // 0x18102fd46: mov r15, r14
    r15 = v35856;

    // 0x18102fd5a: xor rdx, r11
    rdx = v35885;

    // 0x18102fd61: mov rcx, rdx
    rcx = v35894;

    // 0x18102fd68: mov r12, rdx
    r12 = v35894;

    // 0x18102fda7: or rax, rcx
    rax = v35954;

    // 0x18102fdc1: or rcx, rax
    rcx = v35988;

    // 0x18102fdc7: mov rax, qword ptr [rbp - 0x5a0]
    rax = v5044;

    // 0x18102fdd7: mov rcx, qword ptr [rbp - 0x590]
    rcx = v5205;

    // 0x18102fdf2: mov rdx, rax
    rdx = v36071;

    // 0x18102fdf5: xor rdx, r11
    rdx = v36073;

    // 0x18102fdfc: mov rcx, rdx
    rcx = v36084;

    // 0x18102fe03: mov rdi, rdx
    rdi = v36084;

    // 0x18102fe17: mov r14, rax
    r14 = v36071;

    // 0x18102fe1a: xor r14, r9
    r14 = v36113;

    // 0x18102fe21: mov rcx, r14
    rcx = v36124;

    // 0x18102fe28: mov r15, r14
    r15 = v36124;

    // 0x18102fe3c: mov rsi, rax
    rsi = v36071;

    // 0x18102fe3f: xor rsi, r8
    rsi = v36153;

    // 0x18102fe46: mov rcx, rsi
    rcx = v36164;

    // 0x18102fe4d: mov r13, rsi
    r13 = v36164;

    // 0x18102fe61: xor rax, r12
    rax = v36193;

    // 0x18102fe68: mov rcx, rax
    rcx = v36202;

    // 0x18102fe6f: mov r10, rax
    r10 = v36202;

    // 0x18102feb7: or rdx, rcx
    rdx = v36283;

    // 0x18102fed3: or rax, rdx
    rax = v36317;

    // 0x18102ff03: mov r8, rdi
    r8 = v36407;

    // 0x18102ff06: xor r8, rdx
    r8 = v36409;

    // 0x18102ff0d: mov rcx, r8
    rcx = v36420;

    // 0x18102ff14: mov r9, r8
    r9 = v36420;

    // 0x18102ff28: mov r14, rdi
    r14 = v36407;

    // 0x18102ff2b: xor r14, rbx
    r14 = v36449;

    // 0x18102ff32: mov rcx, r14
    rcx = v36460;

    // 0x18102ff39: mov r10, r14
    r10 = v36460;

    // 0x18102ff4d: mov r15, rdi
    r15 = v36407;

    // 0x18102ff50: xor r15, rax
    r15 = v36489;

    // 0x18102ff57: mov rcx, r15
    rcx = v36500;

    // 0x18102ff5e: mov r12, r15
    r12 = v36500;

    // 0x18102ff72: xor rdi, r11
    rdi = v36529;

    // 0x18102ff79: mov rcx, rdi
    rcx = v36538;

    // 0x18102ff80: mov r13, rdi
    r13 = v36538;

    // 0x18102ff8d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v36239;

    // 0x18102ffcc: or rax, rcx
    rax = v36626;

    // 0x18102ffe8: or rcx, rax
    rcx = v36660;

    // 0x18102ffef: mov rax, qword ptr [rbp - 0x5c8]
    rax = v4340;

    // 0x18102ffff: mov rcx, qword ptr [rbp - 0x5c0]
    rcx = v4506;

    // 0x18103001a: mov r9, rdi
    r9 = v36750;

    // 0x18103001d: xor r9, rax
    r9 = v36752;

    // 0x181030024: mov rcx, r9
    rcx = v36763;

    // 0x18103002b: mov rdx, r9
    rdx = v36763;

    // 0x181030035: mov r10, rdi
    r10 = v36750;

    // 0x181030042: xor r10, r13
    r10 = v36794;

    // 0x181030049: mov rcx, r10
    rcx = v36803;

    // 0x181030050: mov rbx, r10
    rbx = v36803;

    // 0x181030064: mov r14, rdi
    r14 = v36750;

    // 0x181030067: xor r14, r8
    r14 = v36832;

    // 0x18103006e: mov rcx, r14
    rcx = v36843;

    // 0x181030075: mov r15, r14
    r15 = v36843;

    // 0x181030089: xor rdi, r11
    rdi = v36872;

    // 0x181030090: mov rcx, rdi
    rcx = v36881;

    // 0x181030097: mov r12, rdi
    r12 = v36881;

    // 0x1810300a6: mov rax, qword ptr [rbp - 0x10]
    rax = v36576;

    // 0x1810300f4: or rax, rcx
    rax = v36980;

    // 0x181030110: or rcx, rax
    rcx = v37014;

    // 0x181030117: mov r13, qword ptr [rbp - 0x230]
    r13 = v4109;

    // 0x181030130: mov rdi, r13
    rdi = v37068;

    // 0x181030133: xor rdi, rax
    rdi = v37075;

    // 0x18103013a: mov rcx, rdi
    rcx = v37086;

    // 0x181030141: mov r8, rdi
    r8 = v37086;

    // 0x181030155: mov rbx, r13
    rbx = v37068;

    // 0x181030158: xor rbx, r10
    rbx = v37115;

    // 0x18103015f: mov rcx, rbx
    rcx = v37126;

    // 0x181030166: mov r9, rbx
    r9 = v37126;

    // 0x18103017a: mov r14, r13
    r14 = v37068;

    // 0x18103017d: xor r14, rdx
    r14 = v37155;

    // 0x181030184: mov rcx, r14
    rcx = v37166;

    // 0x18103018b: mov r15, r14
    r15 = v37166;

    // 0x18103019f: xor r13, r11
    r13 = v37195;

    // 0x1810301a6: mov rcx, r13
    rcx = v37204;

    // 0x1810301ad: mov r12, r13
    r12 = v37204;

    // 0x1810301bc: mov rax, qword ptr [rbp - 0x10]
    rax = v36928;

    // 0x18103020a: or rax, rcx
    rax = v37303;

    // 0x181030226: or rcx, rax
    rcx = v37337;

    // 0x18103022d: mov r12, qword ptr [rbp - 0x250]
    r12 = v3449;

    // 0x18103023c: mov rdx, r12
    rdx = v37391;

    // 0x181030249: xor rdx, r13
    rdx = v37400;

    // 0x181030250: mov rcx, rdx
    rcx = v37409;

    // 0x181030257: mov rdi, rdx
    rdi = v37409;

    // 0x18103026b: mov r10, r12
    r10 = v37391;

    // 0x18103026e: xor r10, r9
    r10 = v37438;

    // 0x181030275: mov rcx, r10
    rcx = v37449;

    // 0x18103027c: mov r8, r10
    r8 = v37449;

    // 0x181030290: mov rbx, r12
    rbx = v37391;

    // 0x181030293: xor rbx, rax
    rbx = v37478;

    // 0x18103029a: mov rcx, rbx
    rcx = v37489;

    // 0x1810302a1: mov r14, rbx
    r14 = v37489;

    // 0x1810302b5: xor r12, r11
    r12 = v37518;

    // 0x1810302bc: mov rcx, r12
    rcx = v37527;

    // 0x1810302c3: mov r15, r12
    r15 = v37527;

    // 0x18103030c: or rax, rcx
    rax = v37619;

    // 0x181030328: or rcx, rax
    rcx = v37653;

    // 0x18103032f: mov r12, qword ptr [rbp - 0x248]
    r12 = v4035;

    // 0x181030348: mov r8, r12
    r8 = v37707;

    // 0x18103034b: xor r8, rax
    r8 = v37714;

    // 0x181030352: mov rcx, r8
    rcx = v37725;

    // 0x181030359: mov rdx, r8
    rdx = v37725;

    // 0x18103036d: mov r10, r12
    r10 = v37707;

    // 0x181030370: xor r10, r9
    r10 = v37754;

    // 0x181030377: mov rcx, r10
    rcx = v37765;

    // 0x18103037e: mov rbx, r10
    rbx = v37765;

    // 0x181030388: mov rax, r12
    rax = v37707;

    // 0x181030395: xor rax, r13
    rax = v37796;

    // 0x18103039c: mov rcx, rax
    rcx = v37805;

    // 0x1810303a3: mov r14, rax
    r14 = v37805;

    // 0x1810303b7: xor r12, r11
    r12 = v37834;

    // 0x1810303be: mov rcx, r12
    rcx = v37843;

    // 0x1810303c5: mov r15, r12
    r15 = v37843;

    // 0x1810303e3: and rdi, rcx
    rdi = v37887;

    // 0x18103042c: or rax, rcx
    rax = v37949;

    // 0x181030448: or rcx, rax
    rcx = v37983;

    // 0x18103044f: mov r15, qword ptr [rbp - 0x150]
    r15 = v3268;

    // 0x181030468: mov r8, r15
    r8 = v38037;

    // 0x18103046b: xor r8, r9
    r8 = v38044;

    // 0x181030472: mov rcx, r8
    rcx = v38055;

    // 0x181030479: mov rdx, r8
    rdx = v38055;

    // 0x18103048d: mov r10, r15
    r10 = v38037;

    // 0x181030490: xor r10, rax
    r10 = v38084;

    // 0x181030497: mov rcx, r10
    rcx = v38095;

    // 0x18103049e: mov r11, r10
    r11 = v38095;

    // 0x1810304a8: mov rax, r15
    rax = v38037;

    // 0x1810304b5: xor rax, r13
    rax = v38126;

    // 0x1810304bc: mov rcx, rax
    rcx = v38135;

    // 0x1810304c3: mov rbx, rax
    rbx = v38135;

    // 0x1810304d7: xor r15, r14
    r15 = v38164;

    // 0x1810304de: mov rcx, r15
    rcx = v38173;

    // 0x1810304e5: mov rsi, r15
    rsi = v38173;

    // 0x1810304ff: mov r12, qword ptr [rbp - 0x10]
    r12 = v37898;

    // 0x181030503: and r12, rcx
    r12 = v38217;

    // 0x18103054c: or rdi, rcx
    rdi = v38279;

    // 0x181030568: or rcx, rdi
    rcx = v38313;

    // 0x18103056e: mov rdi, qword ptr [rbp - 0x3f0]
    rdi = v3485;

    // 0x181030587: mov r8, rdi
    r8 = v38367;

    // 0x18103058a: xor r8, rcx
    r8 = v38374;

    // 0x181030591: mov rcx, r8
    rcx = v38385;

    // 0x181030598: mov r9, r8
    r9 = v38385;

    // 0x1810305ac: mov rbx, rdi
    rbx = v38367;

    // 0x1810305af: xor rbx, r11
    rbx = v38414;

    // 0x1810305b6: mov rcx, rbx
    rcx = v38425;

    // 0x1810305bd: mov r10, rbx
    r10 = v38425;

    // 0x1810305d1: mov r15, rdi
    r15 = v38367;

    // 0x1810305d4: xor r15, r14
    r15 = v38454;

    // 0x1810305db: mov rcx, r15
    rcx = v38465;

    // 0x1810305e2: mov r12, r15
    r12 = v38465;

    // 0x1810305f6: xor rdi, r13
    rdi = v38494;

    // 0x1810305fd: mov rcx, rdi
    rcx = v38503;

    // 0x181030604: mov rsi, rdi
    rsi = v38503;

    // 0x18103061e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v38228;

    // 0x181030622: and rdx, rcx
    rdx = v38547;

    // 0x18103066b: or rcx, rax
    rcx = v38609;

    // 0x181030688: or rax, rcx
    rax = v38643;

    // 0x181030699: mov r15, qword ptr [rbp - 0x28]
    r15 = v3807;

    // 0x18103069d: mov rdi, r15
    rdi = v38695;

    // 0x1810306a0: xor rdi, rdx
    rdi = v38693;

    // 0x1810306a7: mov rcx, rdi
    rcx = v38706;

    // 0x1810306ae: mov rax, rdi
    rax = v38706;

    // 0x1810306b5: shr rax, cl
    rax = v38721;

    // 0x1810306b8: mov r8, r15
    r8 = v38695;

    // 0x1810306c5: xor r8, r12
    r8 = v38737;

    // 0x1810306cc: mov rcx, r8
    rcx = v38746;

    // 0x1810306d3: mov r9, r8
    r9 = v38746;

    // 0x1810306e7: mov r11, r15
    r11 = v38695;

    // 0x1810306ea: xor r11, r10
    r11 = v38775;

    // 0x1810306f1: mov rcx, r11
    rcx = v38786;

    // 0x1810306f8: mov rbx, r11
    rbx = v38786;

    // 0x18103070c: xor r15, rsi
    r15 = v38815;

    // 0x181030713: mov rcx, r15
    rcx = v38824;

    // 0x18103071a: mov r14, r15
    r14 = v38824;

    // 0x181030759: or rdx, rcx
    rdx = v38884;

    // 0x181030779: or rax, rdx
    rax = v38918;

    // 0x181030798: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v35681;

    // 0x1810307b4: mov rax, qword ptr [rbp - 0x10]
    rax = v38558;

    // 0x1810307b8: mov rsi, rax
    rsi = v39050;

    // 0x1810307bb: mov rcx, qword ptr [rbp - 8]
    rcx = v35250;

    // 0x1810307c9: mov rdi, r13
    rdi = v38994;

    // 0x1810307d9: mov rcx, r13
    rcx = v38994;

    // 0x1810307df: mov rdx, rsi
    rdx = v39056;

    // 0x1810307ec: mov rax, rdi
    rax = v39077;

    // 0x1810307ef: sbb rax, rcx
    rax = v39133;

    // 0x1810307f9: mov rdx, qword ptr [rbp - 0x400]
    rdx = v3390;

    // 0x181030812: mov r8, rdx
    r8 = v39158;

    // 0x181030815: xor r8, rdi
    r8 = v39165;

    // 0x18103081c: mov rcx, r8
    rcx = v39176;

    // 0x181030823: mov r9, r8
    r9 = v39176;

    // 0x181030837: mov rbx, rdx
    rbx = v39158;

    // 0x18103083a: xor rbx, rax
    rbx = v39205;

    // 0x181030841: mov rcx, rbx
    rcx = v39216;

    // 0x181030848: mov r10, rbx
    r10 = v39216;

    // 0x181030852: mov r14, rdx
    r14 = v39158;

    // 0x18103085f: xor r14, r13
    r14 = v39247;

    // 0x181030866: mov rcx, r14
    rcx = v39256;

    // 0x18103086d: mov r15, r14
    r15 = v39256;

    // 0x181030881: xor rdx, rsi
    rdx = v39285;

    // 0x181030888: mov rcx, rdx
    rcx = v39294;

    // 0x18103088f: mov r12, rdx
    r12 = v39294;

    // 0x1810308ce: or rcx, rax
    rcx = v39354;

    // 0x1810308ee: or rax, rcx
    rax = v39388;

    // 0x1810308f5: mov rdx, qword ptr [rbp - 0x3f8]
    rdx = v4066;

    // 0x18103090e: mov rax, rdx
    rax = v39450;

    // 0x181030911: xor rax, rcx
    rax = v39457;

    // 0x181030918: mov rcx, rax
    rcx = v39468;

    // 0x18103091f: mov r10, rax
    r10 = v39468;

    // 0x181030933: mov r8, rdx
    r8 = v39450;

    // 0x181030936: xor r8, r14
    r8 = v39497;

    // 0x18103093d: mov rcx, r8
    rcx = v39508;

    // 0x181030944: mov r15, r8
    r15 = v39508;

    // 0x181030958: mov rbx, rdx
    rbx = v39450;

    // 0x18103095b: xor rbx, r12
    rbx = v39537;

    // 0x181030962: mov rcx, rbx
    rcx = v39548;

    // 0x181030969: mov r13, rbx
    r13 = v39548;

    // 0x18103097d: xor rdx, rsi
    rdx = v39577;

    // 0x181030984: mov rcx, rdx
    rcx = v39586;

    // 0x18103098b: mov rdi, rdx
    rdi = v39586;

    // 0x1810309e6: or rcx, rax
    rcx = v39683;

    // 0x181030a03: or rax, rcx
    rax = v39717;

    // 0x181030a0a: mov rdi, qword ptr [rbp - 0x408]
    rdi = v4152;

    // 0x181030a23: mov rdx, rdi
    rdx = v39771;

    // 0x181030a26: xor rdx, rax
    rdx = v39778;

    // 0x181030a2d: mov rcx, rdx
    rcx = v39789;

    // 0x181030a34: mov r10, rdx
    r10 = v39789;

    // 0x181030a48: mov r8, rdi
    r8 = v39771;

    // 0x181030a4b: xor r8, r14
    r8 = v39818;

    // 0x181030a52: mov rcx, r8
    rcx = v39829;

    // 0x181030a59: mov r11, r8
    r11 = v39829;

    // 0x181030a6d: mov rbx, rdi
    rbx = v39771;

    // 0x181030a70: xor rbx, r15
    rbx = v39858;

    // 0x181030a77: mov rcx, rbx
    rcx = v39869;

    // 0x181030a7e: mov r12, rbx
    r12 = v39869;

    // 0x181030a92: xor rdi, rsi
    rdi = v39898;

    // 0x181030a99: mov rcx, rdi
    rcx = v39907;

    // 0x181030aa0: mov r13, rdi
    r13 = v39907;

    // 0x181030aaf: mov rax, qword ptr [rbp - 0x28]
    rax = v39631;

    // 0x181030aff: or rcx, rax
    rcx = v40006;

    // 0x181030b1c: or rax, rcx
    rax = v40040;

    // 0x181030b23: mov rdi, qword ptr [rbp - 0x410]
    rdi = v3787;

    // 0x181030b3c: mov rsi, rdi
    rsi = v40094;

    // 0x181030b3f: xor rsi, rax
    rsi = v40101;

    // 0x181030b46: mov rcx, rsi
    rcx = v40112;

    // 0x181030b4d: mov rdx, rsi
    rdx = v40112;

    // 0x181030b54: shr rdx, cl
    rdx = v40127;

    // 0x181030b61: mov r11, rdi
    r11 = v40094;

    // 0x181030b64: xor r11, r13
    r11 = v40141;

    // 0x181030b6b: mov rcx, r11
    rcx = v40152;

    // 0x181030b72: mov r10, r11
    r10 = v40152;

    // 0x181030b86: mov rbx, rdi
    rbx = v40094;

    // 0x181030b89: xor rbx, r14
    rbx = v40181;

    // 0x181030b90: mov rcx, rbx
    rcx = v40192;

    // 0x181030b97: mov r15, rbx
    r15 = v40192;

    // 0x181030b9e: shr r15, cl
    r15 = v40207;

    // 0x181030bab: xor rdi, r8
    rdi = v40221;

    // 0x181030bb2: mov rcx, rdi
    rcx = v40230;

    // 0x181030bb9: mov r12, rdi
    r12 = v40230;

    // 0x181030bc8: mov rax, qword ptr [rbp - 0x28]
    rax = v39954;

    // 0x181030c18: or rcx, rax
    rcx = v40329;

    // 0x181030c34: or rax, rcx
    rax = v40363;

    // 0x181030c3b: mov r9, qword ptr [rbp - 0x418]
    r9 = v3347;

    // 0x181030c54: mov rdx, r9
    rdx = v40417;

    // 0x181030c57: xor rdx, rax
    rdx = v40424;

    // 0x181030c5e: mov rcx, rdx
    rcx = v40435;

    // 0x181030c65: mov r10, rdx
    r10 = v40435;

    // 0x181030c6f: mov r8, r9
    r8 = v40417;

    // 0x181030c7c: xor r8, rcx
    r8 = v40466;

    // 0x181030c83: mov rcx, r8
    rcx = v40475;

    // 0x181030c8a: mov r11, r8
    r11 = v40475;

    // 0x181030c9e: mov rbx, r9
    rbx = v40417;

    // 0x181030ca1: xor rbx, r14
    rbx = v40504;

    // 0x181030ca8: mov rcx, rbx
    rcx = v40515;

    // 0x181030caf: mov r15, rbx
    r15 = v40515;

    // 0x181030cc3: xor r9, rsi
    r9 = v40544;

    // 0x181030cca: mov rcx, r9
    rcx = v40553;

    // 0x181030cd1: mov r12, r9
    r12 = v40553;

    // 0x181030ce6: mov r13, qword ptr [rbp - 0x28]
    r13 = v40277;

    // 0x181030cf0: mov rdi, r13
    rdi = v40608;

    // 0x181030d32: or rcx, rax
    rcx = v40650;

    // 0x181030d4e: or rax, rcx
    rax = v40684;

    // 0x181030d5f: mov r10, qword ptr [rbp - 0x3a0]
    r10 = v3288;

    // 0x181030d66: mov rdx, r10
    rdx = v40736;

    // 0x181030d69: xor rdx, rax
    rdx = v40734;

    // 0x181030d70: mov rcx, rdx
    rcx = v40747;

    // 0x181030d77: mov rax, rdx
    rax = v40747;

    // 0x181030d7e: shr rax, cl
    rax = v40762;

    // 0x181030d8b: mov r8, r10
    r8 = v40736;

    // 0x181030d8e: mov r14, r10
    r14 = v40736;

    // 0x181030d91: xor r8, r9
    r8 = v40776;

    // 0x181030d98: mov rcx, r8
    rcx = v40789;

    // 0x181030d9f: mov r10, r8
    r10 = v40789;

    // 0x181030db3: mov rbx, r14
    rbx = v40780;

    // 0x181030db6: mov r13, r14
    r13 = v40780;

    // 0x181030db9: xor rbx, r11
    rbx = v40818;

    // 0x181030dc0: mov rcx, rbx
    rcx = v40831;

    // 0x181030dc7: mov r14, rbx
    r14 = v40831;

    // 0x181030ddb: xor r13, r15
    r13 = v40860;

    // 0x181030de2: mov rcx, r13
    rcx = v40869;

    // 0x181030de9: mov r12, r13
    r12 = v40869;

    // 0x181030e4c: or rdx, rcx
    rdx = v40973;

    // 0x181030e68: or rax, rdx
    rax = v41007;

    // 0x181030e6f: mov rax, qword ptr [rbp - 0x3d8]
    rax = v8836;

    // 0x181030e83: mov rcx, qword ptr [rbp - 0x3d0]
    rcx = v9002;

    // 0x181030e9e: mov rdx, rdi
    rdx = v41092;

    // 0x181030ea1: xor rdx, rax
    rdx = v41094;

    // 0x181030ea8: mov rcx, rdx
    rcx = v41105;

    // 0x181030eaf: mov rax, rdx
    rax = v41105;

    // 0x181030ec3: mov r8, rdi
    r8 = v41092;

    // 0x181030ec6: xor r8, r10
    r8 = v41134;

    // 0x181030ecd: mov rcx, r8
    rcx = v41145;

    // 0x181030ed4: mov r11, r8
    r11 = v41145;

    // 0x181030ee8: mov rbx, rdi
    rbx = v41092;

    // 0x181030eeb: xor rbx, r14
    rbx = v41174;

    // 0x181030ef2: mov rcx, rbx
    rcx = v41185;

    // 0x181030ef9: mov r15, rbx
    r15 = v41185;

    // 0x181030f0d: xor rdi, r12
    rdi = v41214;

    // 0x181030f14: mov rcx, rdi
    rcx = v41223;

    // 0x181030f1b: mov r13, rdi
    r13 = v41223;

    // 0x181030f35: mov r9, qword ptr [rbp - 0x28]
    r9 = v40922;

    // 0x181030f39: and r9, rcx
    r9 = v41267;

    // 0x181030f82: or rdx, rcx
    rdx = v41329;

    // 0x181030fa9: or rax, rdx
    rax = v41363;

    // 0x181030fb0: mov rax, qword ptr [rbp - 0x3e8]
    rax = v6845;

    // 0x181030fdf: mov rax, r11
    rax = v41458;

    // 0x181030fe2: xor rax, rcx
    rax = v41460;

    // 0x181030fe9: mov rcx, rax
    rcx = v41471;

    // 0x181030ff0: mov r9, rax
    r9 = v41471;

    // 0x181031004: mov r14, r11
    r14 = v41458;

    // 0x181031007: xor r14, rcx
    r14 = v41500;

    // 0x18103100e: mov rcx, r14
    rcx = v41511;

    // 0x181031015: mov r8, r14
    r8 = v41511;

    // 0x181031029: mov r12, r11
    r12 = v41458;

    // 0x18103102c: xor r12, r15
    r12 = v41540;

    // 0x181031033: mov rcx, r12
    rcx = v41551;

    // 0x18103103a: mov rbx, r12
    rbx = v41551;

    // 0x18103104e: xor r11, rdx
    r11 = v41580;

    // 0x181031055: mov rcx, r11
    rcx = v41589;

    // 0x18103105c: mov rdi, r11
    rdi = v41589;

    // 0x1810310c1: or rcx, rax
    rcx = v41679;

    // 0x1810310e5: or rax, rcx
    rax = v41713;

    // 0x1810310eb: mov r15, qword ptr [rbp - 0x268]
    r15 = v6402;

    // 0x1810310f2: mov rax, r15
    rax = v41778;

    // 0x1810310ff: xor rax, rcx
    rax = v41782;

    // 0x181031106: mov rcx, rax
    rcx = v41791;

    // 0x18103110d: mov rdx, rax
    rdx = v41791;

    // 0x181031121: mov r8, r15
    r8 = v41778;

    // 0x181031124: xor r8, r12
    r8 = v41820;

    // 0x18103112b: mov rcx, r8
    rcx = v41831;

    // 0x181031132: mov rdi, r8
    rdi = v41831;

    // 0x181031146: mov r11, r15
    r11 = v41778;

    // 0x181031149: xor r11, rcx
    r11 = v41860;

    // 0x181031150: mov rcx, r11
    rcx = v41871;

    // 0x181031157: mov r10, r11
    r10 = v41871;

    // 0x18103116b: xor r15, r9
    r15 = v41900;

    // 0x181031172: mov rcx, r15
    rcx = v41909;

    // 0x181031179: mov r14, r15
    r14 = v41909;

    // 0x1810311dc: or rcx, rax
    rcx = v41997;

    // 0x181031201: or rax, rcx
    rax = v42033;

    // 0x181031208: mov rax, qword ptr [rbp - 0x3c8]
    rax = v10489;

    // 0x181031236: mov rax, rdx
    rax = v42133;

    // 0x181031239: xor rax, rcx
    rax = v42135;

    // 0x181031240: mov rcx, rax
    rcx = v42146;

    // 0x181031247: mov rdi, rax
    rdi = v42146;

    // 0x18103125b: mov r8, rdx
    r8 = v42133;

    // 0x18103125e: xor r8, rcx
    r8 = v42175;

    // 0x181031265: mov rcx, r8
    rcx = v42186;

    // 0x18103126c: mov r15, r8
    r15 = v42186;

    // 0x181031280: mov rbx, rdx
    rbx = v42133;

    // 0x181031283: xor rbx, r14
    rbx = v42215;

    // 0x18103128a: mov rcx, rbx
    rcx = v42226;

    // 0x181031291: mov r10, rbx
    r10 = v42226;

    // 0x1810312a5: xor rdx, r12
    rdx = v42255;

    // 0x1810312ac: mov rcx, rdx
    rcx = v42264;

    // 0x1810312b3: mov r11, rdx
    r11 = v42264;

    // 0x181031318: or rcx, rax
    rcx = v42354;

    // 0x18103133d: or rax, rcx
    rax = v42388;

    // 0x181031343: mov rax, rdx
    rax = v42455;

    // 0x181031357: mov r12, qword ptr [rbp - 0x258]
    r12 = v9765;

    // 0x18103135e: mov rdx, r12
    rdx = v42472;

    // 0x181031361: xor rdx, rcx
    rdx = v42470;

    // 0x181031368: mov rcx, rdx
    rcx = v42483;

    // 0x18103136f: mov rsi, rdx
    rsi = v42483;

    // 0x181031383: mov r8, r12
    r8 = v42472;

    // 0x181031386: xor r8, r9
    r8 = v42512;

    // 0x18103138d: mov rcx, r8
    rcx = v42523;

    // 0x181031394: mov rdi, r8
    rdi = v42523;

    // 0x1810313a8: mov rbx, r12
    rbx = v42472;

    // 0x1810313ab: xor rbx, r11
    rbx = v42552;

    // 0x1810313b2: mov rcx, rbx
    rcx = v42563;

    // 0x1810313b9: mov r10, rbx
    r10 = v42563;

    // 0x1810313cd: xor r12, r14
    r12 = v42592;

    // 0x1810313d4: mov rcx, r12
    rcx = v42601;

    // 0x1810313db: mov r15, r12
    r15 = v42601;

    // 0x181031434: or rcx, rax
    rcx = v42689;

    // 0x181031451: or rax, rcx
    rax = v42723;

    // 0x181031489: mov r11, r10
    r11 = v42824;

    // 0x18103148c: xor r11, rax
    r11 = v42826;

    // 0x181031493: mov rcx, r11
    rcx = v42837;

    // 0x18103149a: mov rax, r11
    rax = v42837;

    // 0x1810314ae: mov rdi, r10
    rdi = v42824;

    // 0x1810314b1: xor rdi, r12
    rdi = v42866;

    // 0x1810314b8: mov rcx, rdi
    rcx = v42877;

    // 0x1810314bf: mov rdx, rdi
    rdx = v42877;

    // 0x1810314d3: mov r8, r10
    r8 = v42824;

    // 0x1810314d6: xor r8, r14
    r8 = v42906;

    // 0x1810314dd: mov rcx, r8
    rcx = v42917;

    // 0x1810314e4: mov rsi, r8
    rsi = v42917;

    // 0x1810314f8: xor r10, rbx
    r10 = v42946;

    // 0x1810314ff: mov rcx, r10
    rcx = v42955;

    // 0x181031506: mov r9, r10
    r9 = v42955;

    // 0x18103151a: and r13, rcx
    r13 = v42984;

    // 0x181031568: or rdx, rcx
    rdx = v43050;

    // 0x181031584: or rax, rdx
    rax = v43084;

    // 0x18103159b: and r13, rax
    r13 = v43145;

    // 0x1810315a9: mov rax, r13
    rax = v43171;

    // 0x1810315ac: mov rdx, qword ptr [rbp - 0x28]
    rdx = v41278;

    // 0x1810315b3: mov rdi, qword ptr [rbp - 0x230]
    rdi = v39056;

    // 0x1810315be: mov rsi, qword ptr [rbp - 0x228]
    rsi = v39077;

    // 0x1810315c5: mov rcx, rsi
    rcx = v43199;

    // 0x1810315c8: sbb rcx, qword ptr [rbp - 0x250]
    rcx = v43201;

    // 0x1810315d2: mov rdx, qword ptr [rbp - 0x248]
    rdx = v39114;

    // 0x1810315dc: mov r8, qword ptr [rbp - 0x150]
    r8 = v39135;

    // 0x1810315e3: sbb rsi, r8
    rsi = v43199;

    // 0x1810315e6: sbb r13, rax
    r13 = v43211;

    // 0x1810315ee: and r8, rax
    r8 = v43247;

    // 0x181031602: mov rax, rdx
    rax = v43219;

    // 0x181031616: mov rdi, rax
    rdi = v43280;

    // 0x18103161c: mov rax, r8
    rax = v43263;

    // 0x181031626: sub rdi, qword ptr [rbp - 0x128]
    rdi = v43285;

    // 0x18103162d: sbb rax, qword ptr [rbp - 0x130]
    rax = v43301;

    // 0x181031634: sub rdi, qword ptr [rbp - 0x1c8]
    rdi = v43309;

    // 0x18103163b: sbb rax, qword ptr [rbp - 0x80]
    rax = v43317;

    // 0x18103163f: mov r8, rax
    r8 = v43333;

    // 0x1810316ba: add rdi, qword ptr [rbp - 0x1d8]
    rdi = v32225;

    // 0x1810316f4: mov r11, qword ptr [rbp - 0x118]
    r11 = v2986;

    // 0x1810316fb: xor rcx, r11
    rcx = t54;

    // 0x1810316fe: mov rax, qword ptr [rbp - 0x1c0]
    rax = v2857;

    // 0x181031705: sub rax, rcx
    rax = t55;

    // 0x181031708: mov rdi, qword ptr [rbp - 0x178]
    rdi = v13568;

    // 0x18103170f: or rdi, qword ptr [rbp - 0x3b8]
    rdi = v13656;

    // 0x181031716: mov r14, qword ptr [rbp - 0x5b8]
    r14 = v13976;

    // 0x18103171d: mov rdx, r14
    rdx = v43570;

    // 0x181031720: mov r8, qword ptr [rbp - 0x308]
    r8 = v14566;

    // 0x181031727: or rdx, r8
    rdx = v43574;

    // 0x18103172a: mov rbx, qword ptr [rbp - 0x180]
    rbx = v13262;

    // 0x181031731: or rdx, rbx
    rdx = v43583;

    // 0x181031734: mov r15, qword ptr [rbp - 0x168]
    r15 = v14136;

    // 0x18103173b: or rdx, r15
    rdx = v43592;

    // 0x18103173e: or rdx, rdi
    rdx = v43563;

    // 0x181031741: mov rsi, rdi
    rsi = v43563;

    // 0x18103174b: mov r9, qword ptr [rbp - 0x398]
    r9 = v14979;

    // 0x181031752: or rdx, r9
    rdx = v43621;

    // 0x181031759: add rax, rcx
    rax = v43544;

    // 0x181031774: mov rdi, qword ptr [rbp - 0x310]
    rdi = v3766;

    // 0x18103177f: mov rcx, qword ptr [rbp - 0x318]
    rcx = v2956;

    // 0x181031786: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v2818;

    // 0x18103178d: sub rcx, r10
    rcx = t56;

    // 0x181031794: add rcx, r10
    rcx = v43671;

    // 0x18103179e: mov rdx, r9
    rdx = v43621;

    // 0x1810317a1: or rdx, r8
    rdx = v43574;

    // 0x1810317ae: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2973;

    // 0x1810317bd: mov r10, rdx
    r10 = v43706;

    // 0x1810317c7: add r8, rcx
    r8 = v43715;

    // 0x1810317d1: mov rdx, r15
    rdx = v43592;

    // 0x1810317d4: or rdx, r14
    rdx = v43570;

    // 0x1810317de: mov r8, r11
    r8 = v43542;

    // 0x1810317e1: mov r9, qword ptr [rbp - 0x198]
    r9 = v3747;

    // 0x1810317e8: add r8, r9
    r8 = t57;

    // 0x1810317f2: add rdi, rax
    rdi = v43655;

    // 0x1810317fc: mov rcx, rbx
    rcx = v43583;

    // 0x1810317ff: or rcx, rsi
    rcx = v43608;

    // 0x181031806: sub r9, rcx
    r9 = v43789;

    // 0x181031809: sub r8, rcx
    r8 = v43781;

    // 0x18103180c: add rcx, rax
    rcx = v43655;

    // 0x181031813: sub r8, r9
    r8 = v43837;

    // 0x181031816: add rcx, r9
    rcx = v43845;

    // 0x18103181d: add rcx, r8
    rcx = v43865;

    // 0x181031835: mov rbx, qword ptr [rbp - 0x78]
    rbx = v26365;

    // 0x18103184f: mov rax, qword ptr [rbp - 0x480]
    rax = v30276;

    // 0x181031867: and rbx, r12
    rbx = v43964;

    // 0x18103186a: mov rax, qword ptr [rbp - 0xd0]
    rax = v30832;

    // 0x181031882: and rbx, r11
    rbx = v43990;

    // 0x181031885: mov rax, qword ptr [rbp - 0x1e0]
    rax = v31435;

    // 0x18103189d: and rbx, r13
    rbx = v44016;

    // 0x1810318a0: mov rax, qword ptr [rbp - 0xd8]
    rax = v31998;

    // 0x1810318b8: mov rax, qword ptr [rbp - 0x18]
    rax = v20768;

    // 0x1810318bc: mov r9, rax
    r9 = v44044;

    // 0x1810318d0: mov rcx, rax
    rcx = v44054;

    // 0x1810318dd: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v3012;

    // 0x1810318e4: sub rcx, r14
    rcx = v44059;

    // 0x1810318e7: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v2999;

    // 0x1810318ee: sbb rbx, r9
    rbx = v44073;

    // 0x1810318f1: mov rax, qword ptr [rbp - 0x290]
    rax = v15024;

    // 0x181031900: mov r10, rcx
    r10 = v44107;

    // 0x181031903: add r10, r14
    r10 = v44081;

    // 0x181031906: mov rsi, rbx
    rsi = v44103;

    // 0x181031915: mov rax, qword ptr [rbp - 0xa0]
    rax = v39031;

    // 0x181031939: mov rdx, qword ptr [rbp - 0x240]
    rdx = v42422;

    // 0x181031947: and rax, r12
    rax = v43964;

    // 0x18103194a: mov rdx, qword ptr [rbp - 0x238]
    rdx = v42455;

    // 0x181031958: and rax, r11
    rax = v43990;

    // 0x18103195b: mov rdx, qword ptr [rbp - 0x258]
    rdx = v42771;

    // 0x181031969: and rax, r13
    rax = v44016;

    // 0x18103196c: mov rdx, qword ptr [rbp - 0x260]
    rdx = v43132;

    // 0x18103197a: mov r11, rax
    r11 = v44263;

    // 0x18103197d: mov rax, qword ptr [rbp - 8]
    rax = v35250;

    // 0x181031992: mov rdx, rax
    rdx = v44279;

    // 0x181031995: sub rdx, r14
    rdx = v44304;

    // 0x181031998: sbb r11, r9
    r11 = v44296;

    // 0x18103199b: sub rdx, rcx
    rdx = v44306;

    // 0x18103199e: sbb r11, rbx
    r11 = v44314;

    // 0x1810319a1: mov rax, qword ptr [rbp - 0xe8]
    rax = v43459;

    // 0x1810319b0: add rdx, r10
    rdx = v44113;

    // 0x1810319c4: mov r11, qword ptr [rbp - 0x4c8]
    r11 = v24614;

    // 0x1810319d3: mov r15, r11
    r15 = v44395;

    // 0x1810319d6: mov r10, qword ptr [rbp - 0x4a8]
    r10 = v25649;

    // 0x1810319e5: mov rax, qword ptr [rbp - 0x68]
    rax = v28136;

    // 0x1810319ef: mov r11, rax
    r11 = v44429;

    // 0x1810319f6: mov rdi, qword ptr [rbp - 0x20]
    rdi = v27446;

    // 0x1810319fc: mov rcx, qword ptr [rbp - 0x490]
    rcx = v26778;

    // 0x181031a0a: mov r9, rdx
    r9 = v44455;

    // 0x181031a14: mov rax, qword ptr [rbp - 0x498]
    rax = v25990;

    // 0x181031a20: mov r14, qword ptr [rbp - 0x4c0]
    r14 = v24957;

    // 0x181031a27: mov rdx, qword ptr [rbp - 0x488]
    rdx = v28477;

    // 0x181031a54: mov rax, qword ptr [rbp - 0x30]
    rax = v27099;

    // 0x181031a75: mov rax, qword ptr [rbp - 0x60]
    rax = v31415;

    // 0x181031a89: mov r9, qword ptr [rbp - 0x140]
    r9 = v20722;

    // 0x181031ad0: mov r14, rdx
    r14 = v44745;

    // 0x181031af8: mov r10, qword ptr [rbp - 0x70]
    r10 = v23644;

    // 0x181031b1b: mov r11, qword ptr [rbp - 0x30]
    r11 = v27099;

    // 0x181031b28: mov rax, qword ptr [rbp - 0x10]
    rax = v44455;

    // 0x181031b52: mov r11, rdi
    r11 = v44449;

    // 0x181031b65: mov rdi, qword ptr [rbp - 0x18]
    rdi = v44604;

    // 0x181031b93: mov r13, qword ptr [rbp - 0x30]
    r13 = v45041;

    // 0x181031bb5: mov r9, qword ptr [rbp - 0x88]
    r9 = v21865;

    // 0x181031bc8: mov r15, r8
    r15 = v44794;

    // 0x181031be9: mov rdx, qword ptr [rbp - 0x50]
    rdx = v21306;

    // 0x181031bf1: mov rax, qword ptr [rbp - 0xf0]
    rax = v29651;

    // 0x181031c0d: mov r8, r11
    r8 = v45200;

    // 0x181031c2a: mov rcx, r8
    rcx = v45386;

    // 0x181031c37: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v30832;

    // 0x181031c43: mov r8, rsi
    r8 = v45471;

    // 0x181031c53: mov rax, r12
    rax = v44841;

    // 0x181031c95: mov rsi, qword ptr [rbp - 0x88]
    rsi = v45247;

    // 0x181031ca3: mov r8, qword ptr [rbp - 0x138]
    r8 = v45341;

    // 0x181031cad: mov rbx, qword ptr [rbp - 0x18]
    rbx = v45119;

    // 0x181031cb3: mov rcx, qword ptr [rbp - 0x60]
    rcx = v44632;

    // 0x181031cbe: mov r14, rax
    r14 = v45511;

    // 0x181031cde: mov rdx, qword ptr [rbp - 0x140]
    rdx = v44659;

    // 0x181031ce5: mov rdi, qword ptr [rbp - 0x70]
    rdi = v45207;

    // 0x181031d20: mov r8, qword ptr [rbp - 0xd0]
    r8 = v30832;

    // 0x181031d31: mov rcx, rax
    rcx = v45842;

    // 0x181031d34: mov rax, qword ptr [rbp - 0x2e0]
    rax = v23034;

    // 0x181031d46: mov r8, qword ptr [rbp - 0x2e8]
    r8 = v19972;

    // 0x181031d50: mov r10, qword ptr [rbp - 0x130]
    r10 = v44784;

    // 0x181031d5a: mov r9, r15
    r9 = v45256;

    // 0x181031d60: mov r15, r14
    r15 = v45683;

    // 0x181031d69: mov rax, qword ptr [rbp - 0xb0]
    rax = v22432;

    // 0x181031d7b: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v24268;

    // 0x181031dac: mov rdx, rcx
    rdx = v45999;

    // 0x181031db6: mov r11, qword ptr [rbp - 0x2f0]
    r11 = v19229;

    // 0x181031dc8: mov rdx, qword ptr [rbp - 0x300]
    rdx = v18505;

    // 0x181031de7: mov rsi, r15
    rsi = v45912;

    // 0x181031e01: mov rcx, qword ptr [rbp - 0x158]
    rcx = v29066;

    // 0x181031e1f: mov r12, qword ptr [rbp - 0x20]
    r12 = v45386;

    // 0x181031e39: mov r11, qword ptr [rbp - 0x50]
    r11 = v45607;

    // 0x181031e4d: mov r8, qword ptr [rbp - 0xb0]
    r8 = v22432;

    // 0x181031e99: mov rsi, qword ptr [rbp - 0x30]
    rsi = v45041;

    // 0x181031ea0: mov r8, qword ptr [rbp - 0x20]
    r8 = v45386;

    // 0x181031f1e: mov rax, r11
    rax = v46213;

    // 0x181031f4e: mov r13, qword ptr [rbp - 0x120]
    r13 = v45980;

    // 0x181031f58: mov r15, rsi
    r15 = v46369;

    // 0x181031f5b: mov r10, qword ptr [rbp - 0x20]
    r10 = v45386;

    // 0x181031f8f: mov rax, qword ptr [rbp - 0xc8]
    rax = v45945;

    // 0x181031fa8: mov rdx, r15
    rdx = v46691;

    // 0x181032016: mov r9, qword ptr [rbp - 0x50]
    r9 = v45607;

    // 0x18103203b: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v46944;

    // 0x181032045: mov rcx, qword ptr [rbp - 0x300]
    rcx = v18505;

    // 0x181032057: mov rax, qword ptr [rbp - 0x30]
    rax = v45041;

    // 0x1810320a9: mov rax, qword ptr [rbp - 0xb0]
    rax = v22432;

    // 0x1810320b0: mov r12, qword ptr [rbp - 0xe0]
    r12 = v24268;

    // 0x1810320d8: mov r12, qword ptr [rbp - 0x198]
    r12 = v45999;

    // 0x18103211d: mov rax, qword ptr [rbp - 0x70]
    rax = v45207;

    // 0x181032124: mov r14, qword ptr [rbp - 0x170]
    r14 = v16362;

    // 0x18103212e: mov r11, qword ptr [rbp - 0x160]
    r11 = v17055;

    // 0x181032138: mov rcx, qword ptr [rbp - 0x2f0]
    rcx = v19229;

    // 0x181032141: mov rsi, rax
    rsi = v47488;

    // 0x181032144: mov rax, rcx
    rax = v47486;

    // 0x181032159: mov r8, qword ptr [rbp - 0xd0]
    r8 = v30832;

    // 0x181032163: mov rax, qword ptr [rbp - 0x300]
    rax = v18505;

    // 0x181032179: mov rcx, qword ptr [rbp - 0x88]
    rcx = v45247;

    // 0x18103218d: mov rax, rcx
    rax = v47588;

    // 0x181032190: mov r13, qword ptr [rbp - 0x158]
    r13 = v29066;

    // 0x1810321b4: mov r8, qword ptr [rbp - 0x130]
    r8 = v44784;

    // 0x1810321c7: mov r8, qword ptr [rbp - 0x2e0]
    r8 = v23034;

    // 0x1810321d6: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v45902;

    // 0x1810321e4: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v45912;

    // 0x18103220a: mov rcx, r13
    rcx = v47792;

    // 0x181032225: mov r9, qword ptr [rbp - 0x30]
    r9 = v45041;

    // 0x181032244: mov r13, r14
    r13 = v47572;

    // 0x181032263: mov rdx, r9
    rdx = v47838;

    // 0x18103226d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v45386;

    // 0x1810322aa: mov rdx, qword ptr [rbp - 0x50]
    rdx = v45607;

    // 0x1810322f4: mov r13, qword ptr [rbp - 0x120]
    r13 = v46785;

    // 0x1810322fe: mov r9, qword ptr [rbp - 0xc8]
    r9 = v46944;

    // 0x181032444: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v22473;

    // 0x18103248e: mov r9, rbx
    r9 = v49075;

    // 0x181032491: xor r9, r8
    r9 = v49082;

    // 0x181032498: mov rcx, r9
    rcx = v49093;

    // 0x18103249f: mov rdi, r9
    rdi = v49093;

    // 0x1810324b3: mov r11, rbx
    r11 = v49075;

    // 0x1810324b6: xor r11, r10
    r11 = v49122;

    // 0x1810324bd: mov rcx, r11
    rcx = v49133;

    // 0x1810324c4: mov rsi, r11
    rsi = v49133;

    // 0x1810324cb: shr rsi, cl
    rsi = v49148;

    // 0x1810324f6: mov r9, rbx
    r9 = v49075;

    // 0x1810324f9: xor r9, rdi
    r9 = v49200;

    // 0x181032500: mov rcx, r9
    rcx = v49211;

    // 0x181032507: mov r10, r9
    r10 = v49211;

    // 0x181032528: or rdi, r8
    rdi = v49193;

    // 0x181032535: xor rbx, r8
    rbx = v49274;

    // 0x18103253c: mov rcx, rbx
    rcx = v49283;

    // 0x181032543: mov r9, rbx
    r9 = v49283;

    // 0x18103254a: shr r9, cl
    r9 = v49298;

    // 0x18103256e: or rcx, rdi
    rcx = v49267;

    // 0x18103257e: mov r11, qword ptr [rbp - 0x390]
    r11 = v22486;

    // 0x1810325c7: mov rdi, r11
    rdi = v49452;

    // 0x1810325ca: xor rdi, rsi
    rdi = v49461;

    // 0x1810325d1: mov rcx, rdi
    rcx = v49472;

    // 0x1810325d8: mov rax, rdi
    rax = v49472;

    // 0x1810325f3: mov rdi, r11
    rdi = v49452;

    // 0x1810325f6: xor rdi, rsi
    rdi = v49512;

    // 0x1810325fd: mov rcx, rdi
    rcx = v49523;

    // 0x181032604: mov r8, rdi
    r8 = v49523;

    // 0x18103262f: mov r8, r11
    r8 = v49452;

    // 0x181032632: xor r8, rdi
    r8 = v49579;

    // 0x181032639: mov rcx, r8
    rcx = v49590;

    // 0x181032640: mov r9, r8
    r9 = v49590;

    // 0x181032661: or rdi, rsi
    rdi = v49572;

    // 0x18103266e: xor r11, r8
    r11 = v49653;

    // 0x181032675: mov rcx, r11
    rcx = v49662;

    // 0x18103267c: mov rsi, r11
    rsi = v49662;

    // 0x18103269d: or rax, rdi
    rax = v49646;

    // 0x1810326ad: mov r15, qword ptr [rbp - 0x388]
    r15 = v23068;

    // 0x1810326f2: mov r8, r15
    r8 = v49802;

    // 0x1810326f5: xor r8, rsi
    r8 = v49809;

    // 0x1810326fc: mov rcx, r8
    rcx = v49820;

    // 0x181032703: mov rdi, r8
    rdi = v49820;

    // 0x18103271e: mov r9, r15
    r9 = v49802;

    // 0x181032721: xor r9, r8
    r9 = v49860;

    // 0x181032728: mov rcx, r9
    rcx = v49871;

    // 0x18103272f: mov rsi, r9
    rsi = v49871;

    // 0x18103274d: mov r9, r15
    r9 = v49802;

    // 0x181032750: xor r9, r8
    r9 = v49918;

    // 0x181032757: mov rcx, r9
    rcx = v49929;

    // 0x18103275e: mov r10, r9
    r10 = v49929;

    // 0x18103277f: xor r15, rdi
    r15 = v49967;

    // 0x181032786: mov rcx, r15
    rcx = v49976;

    // 0x18103278d: mov r14, r15
    r14 = v49976;

    // 0x1810327ae: or rcx, r11
    rcx = v49960;

    // 0x1810327cc: or rsi, rcx
    rsi = v50032;

    // 0x1810327dc: mov r14, qword ptr [rbp - 0x380]
    r14 = v23705;

    // 0x181032832: mov r8, r14
    r8 = v50169;

    // 0x181032835: xor r8, rsi
    r8 = v50178;

    // 0x18103283c: mov rcx, r8
    rcx = v50189;

    // 0x181032843: mov rdi, r8
    rdi = v50189;

    // 0x18103285e: mov r9, r14
    r9 = v50169;

    // 0x181032861: xor r9, r8
    r9 = v50229;

    // 0x181032868: mov rcx, r9
    rcx = v50240;

    // 0x18103286f: mov rsi, r9
    rsi = v50240;

    // 0x18103288d: mov r9, r14
    r9 = v50169;

    // 0x181032890: xor r9, r8
    r9 = v50287;

    // 0x181032897: mov rcx, r9
    rcx = v50298;

    // 0x18103289e: mov r10, r9
    r10 = v50298;

    // 0x1810328d6: xor r14, r9
    r14 = v50363;

    // 0x1810328dd: mov rcx, r14
    rcx = v50372;

    // 0x1810328e4: mov r8, r14
    r8 = v50372;

    // 0x1810328eb: shr r8, cl
    r8 = v50387;

    // 0x1810328ee: or rdi, r11
    rdi = v50329;

    // 0x18103290d: or rcx, rdi
    rcx = v50401;

    // 0x18103291d: mov r14, qword ptr [rbp - 0x538]
    r14 = v27118;

    // 0x18103295c: mov r8, r14
    r8 = v50531;

    // 0x18103295f: xor r8, rdi
    r8 = v50538;

    // 0x181032966: mov rcx, r8
    rcx = v50549;

    // 0x18103296d: mov rsi, r8
    rsi = v50549;

    // 0x181032984: mov r9, r14
    r9 = v50531;

    // 0x181032987: xor r9, r8
    r9 = v50585;

    // 0x18103298e: mov rcx, r9
    rcx = v50596;

    // 0x181032995: mov r10, r9
    r10 = v50596;

    // 0x1810329ad: mov rdi, r14
    rdi = v50531;

    // 0x1810329ba: xor rdi, r15
    rdi = v50649;

    // 0x1810329c1: mov rcx, rdi
    rcx = v50658;

    // 0x1810329c8: mov r8, rdi
    r8 = v50658;

    // 0x1810329e9: xor r14, r10
    r14 = v50696;

    // 0x1810329f0: mov rcx, r14
    rcx = v50705;

    // 0x1810329f7: mov r11, r14
    r11 = v50705;

    // 0x181032a18: or rcx, r9
    rcx = v50689;

    // 0x181032a37: or rsi, rcx
    rsi = v50761;

    // 0x181032a47: mov r11, qword ptr [rbp - 0x548]
    r11 = v27459;

    // 0x181032a98: mov rdi, r11
    rdi = v50897;

    // 0x181032a9b: xor rdi, rsi
    rdi = v50904;

    // 0x181032aa2: mov rcx, rdi
    rcx = v50915;

    // 0x181032aa9: mov r8, rdi
    r8 = v50915;

    // 0x181032ac4: mov r9, r11
    r9 = v50897;

    // 0x181032ac7: xor r9, rdi
    r9 = v50955;

    // 0x181032ace: mov rcx, r9
    rcx = v50966;

    // 0x181032ad5: mov rsi, r9
    rsi = v50966;

    // 0x181032adc: shr rsi, cl
    rsi = v50981;

    // 0x181032b00: mov r9, r11
    r9 = v50897;

    // 0x181032b03: xor r9, r8
    r9 = v51022;

    // 0x181032b0a: mov rcx, r9
    rcx = v51033;

    // 0x181032b11: mov r10, r9
    r10 = v51033;

    // 0x181032b3c: xor r11, r9
    r11 = v51089;

    // 0x181032b43: mov rcx, r11
    rcx = v51098;

    // 0x181032b4a: mov r10, r11
    r10 = v51098;

    // 0x181032b54: or r8, rdi
    r8 = v51015;

    // 0x181032b73: or rcx, r8
    rcx = v51127;

    // 0x181032b83: mov r11, qword ptr [rbp - 0x540]
    r11 = v27802;

    // 0x181032bc3: mov r8, r11
    r8 = v51257;

    // 0x181032bc6: xor r8, rdi
    r8 = v51264;

    // 0x181032bcd: mov rcx, r8
    rcx = v51275;

    // 0x181032bd4: mov rsi, r8
    rsi = v51275;

    // 0x181032beb: mov r10, r11
    r10 = v51257;

    // 0x181032bee: xor r10, r9
    r10 = v51311;

    // 0x181032bf5: mov rcx, r10
    rcx = v51322;

    // 0x181032bfc: mov r8, r10
    r8 = v51322;

    // 0x181032c1e: mov r9, r11
    r9 = v51257;

    // 0x181032c21: xor r9, rdi
    r9 = v51373;

    // 0x181032c28: mov rcx, r9
    rcx = v51384;

    // 0x181032c2f: mov r10, r9
    r10 = v51384;

    // 0x181032c5d: or rdi, rcx
    rdi = v51415;

    // 0x181032c6a: xor r11, r8
    r11 = v51456;

    // 0x181032c71: mov rcx, r11
    rcx = v51465;

    // 0x181032c78: mov r9, r11
    r9 = v51465;

    // 0x181032c9e: or rcx, rdi
    rcx = v51449;

    // 0x181032cae: mov r14, qword ptr [rbp - 0x508]
    r14 = v28160;

    // 0x181032ce5: mov r8, r14
    r8 = v51608;

    // 0x181032ce8: xor r8, rdi
    r8 = v51615;

    // 0x181032cef: mov rcx, r8
    rcx = v51626;

    // 0x181032cf6: mov rsi, r8
    rsi = v51626;

    // 0x181032cfd: shr rsi, cl
    rsi = v51641;

    // 0x181032d11: mov r9, r14
    r9 = v51608;

    // 0x181032d14: xor r9, rdi
    r9 = v51666;

    // 0x181032d1b: mov rcx, r9
    rcx = v51677;

    // 0x181032d22: mov r8, r9
    r8 = v51677;

    // 0x181032d40: mov r10, r14
    r10 = v51608;

    // 0x181032d43: xor r10, r9
    r10 = v51724;

    // 0x181032d4a: mov rcx, r10
    rcx = v51735;

    // 0x181032d51: mov rdi, r10
    rdi = v51735;

    // 0x181032d7c: xor r14, r8
    r14 = v51791;

    // 0x181032d83: mov rcx, r14
    rcx = v51800;

    // 0x181032d8a: mov r9, r14
    r9 = v51800;

    // 0x181032da1: or rcx, r11
    rcx = v51766;

    // 0x181032dbe: or rsi, rcx
    rsi = v51838;

    // 0x181032dd4: or rdx, rax
    rdx = v51911;

    // 0x181032dd7: mov rax, qword ptr [rbp - 0x5d8]
    rax = v11367;

    // 0x181032de1: mov r10, qword ptr [rbp - 0x3f0]
    r10 = v3485;

    // 0x181032df4: mov rax, qword ptr [rbp - 0x3b0]
    rax = v11489;

    // 0x181032e0a: mov rax, qword ptr [rbp - 0x3a8]
    rax = v11641;

    // 0x181032e33: mov rax, r10
    rax = v52006;

    // 0x181032e36: xor rax, rdi
    rax = v52013;

    // 0x181032e3d: mov rcx, rax
    rcx = v52024;

    // 0x181032e44: mov rsi, rax
    rsi = v52024;

    // 0x181032e5b: mov r9, r10
    r9 = v52006;

    // 0x181032e5e: xor r9, r8
    r9 = v52060;

    // 0x181032e65: mov rcx, r9
    rcx = v52071;

    // 0x181032e6c: mov rax, r9
    rax = v52071;

    // 0x181032e8e: mov r8, r10
    r8 = v52006;

    // 0x181032e91: xor r8, rdi
    r8 = v52122;

    // 0x181032e98: mov rcx, r8
    rcx = v52133;

    // 0x181032e9f: mov r9, r8
    r9 = v52133;

    // 0x181032ecd: or rsi, rcx
    rsi = v52164;

    // 0x181032eda: xor r10, rdi
    r10 = v52205;

    // 0x181032ee1: mov rcx, r10
    rcx = v52214;

    // 0x181032ee8: mov r8, r10
    r8 = v52214;

    // 0x181032f17: sub rdx, qword ptr [rbp - 0x320]
    rdx = v52272;

    // 0x181032f1e: imul rdx, qword ptr [rbp - 0x308]
    rdx = 0x0;

    // 0x181032f26: mov rax, qword ptr [rbp - 0x148]
    rax = v2872;

    // 0x181032f34: or rcx, rsi
    rcx = v52198;

    // 0x181032f44: mov rax, qword ptr [rbp - 0x630]
    rax = v3487;

    // 0x181032f56: mov rcx, qword ptr [rbp - 0x3c0]
    rcx = v10166;

    // 0x181032f8b: mov rsi, rax
    rsi = v52393;

    // 0x181032f8e: xor rsi, r9
    rsi = v52402;

    // 0x181032f95: mov rcx, rsi
    rcx = v52413;

    // 0x181032f9c: mov r8, rsi
    r8 = v52413;

    // 0x181032fa3: shr r8, cl
    r8 = v52428;

    // 0x181032fb3: mov r11, rax
    r11 = v52393;

    // 0x181032fb6: xor r11, r10
    r11 = v52449;

    // 0x181032fbd: mov rcx, r11
    rcx = v52460;

    // 0x181032fc4: mov rsi, r11
    rsi = v52460;

    // 0x181032fe6: mov r10, rax
    r10 = v52393;

    // 0x181032fe9: xor r10, r9
    r10 = v52511;

    // 0x181032ff0: mov rcx, r10
    rcx = v52522;

    // 0x181032ff7: mov r11, r10
    r11 = v52522;

    // 0x181033025: or r8, rcx
    r8 = v52553;

    // 0x181033032: xor rax, r9
    rax = v52594;

    // 0x181033039: mov rcx, rax
    rcx = v52603;

    // 0x181033040: mov r10, rax
    r10 = v52603;

    // 0x181033061: or rcx, r8
    rcx = v52587;

    // 0x181033068: mov rcx, qword ptr [rbp - 0x5f8]
    rcx = v8705;

    // 0x181033072: mov rax, qword ptr [rbp - 0x400]
    rax = v3390;

    // 0x181033084: mov rcx, qword ptr [rbp - 0x3d8]
    rcx = v8836;

    // 0x181033099: mov rcx, qword ptr [rbp - 0x3d0]
    rcx = v9002;

    // 0x1810330b4: mov r9, rax
    r9 = v52743;

    // 0x1810330b7: xor r9, r8
    r9 = v52750;

    // 0x1810330be: mov rcx, r9
    rcx = v52761;

    // 0x1810330c5: mov r10, r9
    r10 = v52761;

    // 0x1810330e0: mov r11, rax
    r11 = v52743;

    // 0x1810330e3: xor r11, r9
    r11 = v52801;

    // 0x1810330ea: mov rcx, r11
    rcx = v52812;

    // 0x1810330f1: mov r8, r11
    r8 = v52812;

    // 0x18103311c: mov r11, rax
    r11 = v52743;

    // 0x18103311f: xor r11, r10
    r11 = v52868;

    // 0x181033126: mov rcx, r11
    rcx = v52879;

    // 0x18103312d: mov r14, r11
    r14 = v52879;

    // 0x181033158: xor rax, r11
    rax = v52935;

    // 0x18103315f: mov rcx, rax
    rcx = v52944;

    // 0x181033166: mov r14, rax
    r14 = v52944;

    // 0x181033170: or r10, r9
    r10 = v52861;

    // 0x181033190: or rcx, r10
    rcx = v52973;

    // 0x1810331a0: mov rax, qword ptr [rbp - 0x3f8]
    rax = v4066;

    // 0x1810331b2: mov rcx, qword ptr [rbp - 0x3e8]
    rcx = v6845;

    // 0x1810331db: mov r10, rax
    r10 = v53104;

    // 0x1810331de: xor r10, r8
    r10 = v53111;

    // 0x1810331e5: mov rcx, r10
    rcx = v53122;

    // 0x1810331ec: mov r9, r10
    r9 = v53122;

    // 0x1810331f3: shr r9, cl
    r9 = v53137;

    // 0x181033207: mov r11, rax
    r11 = v53104;

    // 0x18103320a: xor r11, r10
    r11 = v53162;

    // 0x181033211: mov rcx, r11
    rcx = v53173;

    // 0x181033218: mov r8, r11
    r8 = v53173;

    // 0x181033236: mov r11, rax
    r11 = v53104;

    // 0x181033239: xor r11, r10
    r11 = v53220;

    // 0x181033240: mov rcx, r11
    rcx = v53231;

    // 0x181033247: mov r14, r11
    r14 = v53231;

    // 0x181033268: xor rax, r9
    rax = v53269;

    // 0x18103326f: mov rcx, rax
    rcx = v53278;

    // 0x181033276: mov r12, rax
    r12 = v53278;

    // 0x18103327d: shr r12, cl
    r12 = v53293;

    // 0x181033297: or rcx, r15
    rcx = v53262;

    // 0x1810332b8: or r8, rcx
    r8 = v53334;

    // 0x1810332c9: mov rax, qword ptr [rbp - 0x408]
    rax = v4152;

    // 0x181033302: movabs rbx, 0x2222ddac45cd9991
    rbx = 0x2222ddac45cd9991;

    // 0x18103330c: mov r10, rax
    r10 = v53468;

    // 0x18103330f: xor r10, rbx
    r10 = v53475;

    // 0x181033316: mov rcx, r10
    rcx = v53486;

    // 0x18103331d: mov r9, r10
    r9 = v53486;

    // 0x181033331: mov r14, rax
    r14 = v53468;

    // 0x181033334: xor r14, r11
    r14 = v53515;

    // 0x18103333b: mov rcx, r14
    rcx = v53526;

    // 0x181033342: mov r15, r14
    r15 = v53526;

    // 0x181033374: mov r14, rax
    r14 = v53468;

    // 0x181033377: xor r14, r11
    r14 = v53593;

    // 0x18103337e: mov rcx, r14
    rcx = v53604;

    // 0x181033385: mov r15, r14
    r15 = v53604;

    // 0x1810333b0: xor rax, r14
    rax = v53660;

    // 0x1810333b7: mov rcx, rax
    rcx = v53669;

    // 0x1810333be: mov r15, rax
    r15 = v53669;

    // 0x1810333c8: or r11, r10
    r11 = v53586;

    // 0x1810333e9: or rcx, r11
    rcx = v53698;

    // 0x1810333f9: mov rax, qword ptr [rbp - 0x410]
    rax = v3787;

    // 0x18103340b: mov rcx, qword ptr [rbp - 0x3c8]
    rcx = v10489;

    // 0x181033434: mov r11, rax
    r11 = v53828;

    // 0x181033437: xor r11, r9
    r11 = v53835;

    // 0x18103343e: mov rcx, r11
    rcx = v53846;

    // 0x181033445: mov r10, r11
    r10 = v53846;

    // 0x181033460: mov r14, rax
    r14 = v53828;

    // 0x181033463: xor r14, r11
    r14 = v53886;

    // 0x18103346a: mov rcx, r14
    rcx = v53897;

    // 0x181033471: mov r9, r14
    r9 = v53897;

    // 0x18103348f: mov r14, rax
    r14 = v53828;

    // 0x181033492: xor r14, r11
    r14 = v53944;

    // 0x181033499: mov rcx, r14
    rcx = v53955;

    // 0x1810334a0: mov r15, r14
    r15 = v53955;

    // 0x1810334c1: xor rax, r10
    rax = v53993;

    // 0x1810334c8: mov rcx, rax
    rcx = v54002;

    // 0x1810334cf: mov r13, rax
    r13 = v54002;

    // 0x1810334f0: or rcx, r12
    rcx = v53986;

    // 0x181033511: or r9, rcx
    r9 = v54058;

    // 0x181033549: mov r13d, 0x3fff
    r13 = 0x3fff;

    // 0x18103355d: mov esi, 0xffff
    rsi = 0xffff;

    // 0x18103356c: mov r11, r12
    r11 = v54190;

    // 0x18103356f: xor r11, r10
    r11 = v54199;

    // 0x181033576: mov rcx, r11
    rcx = v54210;

    // 0x18103357d: mov r9, r11
    r9 = v54210;

    // 0x181033598: mov r11, r12
    r11 = v54190;

    // 0x18103359b: xor r11, r10
    r11 = v54250;

    // 0x1810335a2: mov rcx, r11
    rcx = v54261;

    // 0x1810335a9: mov r14, r11
    r14 = v54261;

    // 0x1810335d4: mov r14, r12
    r14 = v54190;

    // 0x1810335d7: xor r14, r11
    r14 = v54317;

    // 0x1810335de: mov rcx, r14
    rcx = v54328;

    // 0x1810335e5: mov r15, r14
    r15 = v54328;

    // 0x181033606: movabs r14, 0x717234cbae98ed65
    r14 = 0x717234cbae98ed65;

    // 0x181033610: xor r12, r14
    r12 = v54384;

    // 0x181033613: imul r12, r14
    r12 = 0x1601c43e101429d9;

    // 0x181033617: mov rcx, r12
    rcx = v54393;

    // 0x18103361e: mov r15, r12
    r15 = v54393;

    // 0x181033628: or r11, r10
    r11 = v54310;

    // 0x181033632: xor r15, r9
    r15 = 0x333e1f6fa5bea67e;

    // 0x181033646: or r8b, dil
    r8 = 0x3f;

    // 0x181033649: or rcx, r11
    rcx = v54422;

    // 0x18103364c: sete dil
    rdi = 0xd6d39ba593557701;

    // 0x181033650: mov rax, qword ptr [rbp - 0x610]
    rax = v9714;

    // 0x181033673: and eax, esi
    rax = 0x0;

    // 0x181033675: movabs r10, 0x4b2225a465b2a28b
    r10 = 0x4b2225a465b2a28b;

    // 0x18103367f: mov r11, rax
    r11 = v54521;

    // 0x181033682: xor r11, r10
    r11 = v54528;

    // 0x181033685: imul r11, r10
    r11 = 0xb72ee1001e803779;

    // 0x181033689: mov rcx, r11
    rcx = v54539;

    // 0x18103368c: shr rcx, 0x3c
    rcx = 0xb;

    // 0x181033690: mov r9, r11
    r9 = v54539;

    // 0x18103369a: xor r9, r11
    r9 = 0xb72ee1001e96d2a5;

    // 0x1803b0efd: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x1803b0f02;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t58;
    *(uint8_t*)0x7fff001fee4e = t59;
    *(uint8_t*)0x7fff001fee4d = t60;
    *(uint8_t*)0x7fff001fee4c = t61;
    *(uint8_t*)0x7fff001fee4b = t62;
    *(uint8_t*)0x7fff001fee4a = t63;
    *(uint8_t*)0x7fff001fee49 = t64;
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
    *(uint8_t*)0x7fff001fee7f = t65;
    *(uint8_t*)0x7fff001fee7e = t66;
    *(uint8_t*)0x7fff001fee7d = t67;
    *(uint8_t*)0x7fff001fee7c = t68;
    *(uint8_t*)0x7fff001fee7b = t69;
    *(uint8_t*)0x7fff001fee7a = t70;
    *(uint8_t*)0x7fff001fee79 = t71;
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
    *(uint8_t*)0x7fff001fee27 = t72;
    *(uint8_t*)0x7fff001fee26 = t73;
    *(uint8_t*)0x7fff001fee25 = t74;
    *(uint8_t*)0x7fff001fee24 = t75;
    *(uint8_t*)0x7fff001fee23 = t76;
    *(uint8_t*)0x7fff001fee22 = t77;
    *(uint8_t*)0x7fff001fee21 = t78;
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
    *(uint8_t*)0x7fff001feebf = t79;
    *(uint8_t*)0x7fff001feebe = t80;
    *(uint8_t*)0x7fff001feebd = t81;
    *(uint8_t*)0x7fff001feebc = t82;
    *(uint8_t*)0x7fff001feebb = t83;
    *(uint8_t*)0x7fff001feeba = t84;
    *(uint8_t*)0x7fff001feeb9 = t85;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t86;
    *(uint8_t*)0x7fff001feec6 = t87;
    *(uint8_t*)0x7fff001feec5 = t88;
    *(uint8_t*)0x7fff001feec4 = t89;
    *(uint8_t*)0x7fff001feec3 = t90;
    *(uint8_t*)0x7fff001feec2 = t91;
    *(uint8_t*)0x7fff001feec1 = t92;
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
    *(uint8_t*)0x7fff001feee7 = t93;
    *(uint8_t*)0x7fff001feee6 = t94;
    *(uint8_t*)0x7fff001feee5 = t95;
    *(uint8_t*)0x7fff001feee4 = t96;
    *(uint8_t*)0x7fff001feee3 = t97;
    *(uint8_t*)0x7fff001feee2 = t98;
    *(uint8_t*)0x7fff001feee1 = t99;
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
    *(uint8_t*)0x7fff001feeff = t100;
    *(uint8_t*)0x7fff001feefe = t101;
    *(uint8_t*)0x7fff001feefd = t102;
    *(uint8_t*)0x7fff001feefc = t103;
    *(uint8_t*)0x7fff001feefb = t104;
    *(uint8_t*)0x7fff001feefa = t105;
    *(uint8_t*)0x7fff001feef9 = t106;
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
    *(uint8_t*)0x7fff001fef0f = t107;
    *(uint8_t*)0x7fff001fef0e = t108;
    *(uint8_t*)0x7fff001fef0d = t109;
    *(uint8_t*)0x7fff001fef0c = t110;
    *(uint8_t*)0x7fff001fef0b = t111;
    *(uint8_t*)0x7fff001fef0a = t112;
    *(uint8_t*)0x7fff001fef09 = t113;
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
    *(uint8_t*)0x7fff001fef37 = t114;
    *(uint8_t*)0x7fff001fef36 = t115;
    *(uint8_t*)0x7fff001fef35 = t116;
    *(uint8_t*)0x7fff001fef34 = t117;
    *(uint8_t*)0x7fff001fef33 = t118;
    *(uint8_t*)0x7fff001fef32 = t119;
    *(uint8_t*)0x7fff001fef31 = t120;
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
    *(uint8_t*)0x7fff001fef67 = t121;
    *(uint8_t*)0x7fff001fef66 = t122;
    *(uint8_t*)0x7fff001fef65 = t123;
    *(uint8_t*)0x7fff001fef64 = t124;
    *(uint8_t*)0x7fff001fef63 = t125;
    *(uint8_t*)0x7fff001fef62 = t126;
    *(uint8_t*)0x7fff001fef61 = t127;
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
    *(uint8_t*)0x7fff001fef7f = t128;
    *(uint8_t*)0x7fff001fef7e = t129;
    *(uint8_t*)0x7fff001fef7d = t130;
    *(uint8_t*)0x7fff001fef7c = t131;
    *(uint8_t*)0x7fff001fef7b = t132;
    *(uint8_t*)0x7fff001fef7a = t133;
    *(uint8_t*)0x7fff001fef79 = t134;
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
    *(uint8_t*)0x7fff001fefbf = t135;
    *(uint8_t*)0x7fff001fefbe = t136;
    *(uint8_t*)0x7fff001fefbd = t137;
    *(uint8_t*)0x7fff001fefbc = t138;
    *(uint8_t*)0x7fff001fefbb = t139;
    *(uint8_t*)0x7fff001fefba = t140;
    *(uint8_t*)0x7fff001fefb9 = t141;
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

    // 0x1803b0f0c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a7d55b: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xd6;
    *(uint8_t*)0x7fff001fee46 = 0x3d;
    *(uint8_t*)0x7fff001fee45 = 0xef;
    *(uint8_t*)0x7fff001fee44 = 0x17;
    *(uint8_t*)0x7fff001fee43 = 0xeb;
    *(uint8_t*)0x7fff001fee42 = 0xc8;
    *(uint8_t*)0x7fff001fee41 = 0x8c;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a7d569: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x81;
    *(uint8_t*)0x7fff001fefde = 0xd4;
    *(uint8_t*)0x7fff001fefdd = 0xb4;
    *(uint8_t*)0x7fff001fefdc = 0x63;
    *(uint8_t*)0x7fff001fefdb = 0x3d;
    *(uint8_t*)0x7fff001fefda = 0x11;
    *(uint8_t*)0x7fff001fefd9 = 0xbb;
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180a7d57e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x13;
    *(uint8_t*)0x7fff001fefe6 = 0x7b;
    *(uint8_t*)0x7fff001fefe5 = 0x46;
    *(uint8_t*)0x7fff001fefe4 = 0xd1;
    *(uint8_t*)0x7fff001fefe3 = 0xcc;
    *(uint8_t*)0x7fff001fefe2 = 0x19;
    *(uint8_t*)0x7fff001fefe1 = 0xe2;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x181029b57: push rbp
    *(uint8_t*)0x7fff001fee37 = t135;
    *(uint8_t*)0x7fff001fee36 = t136;
    *(uint8_t*)0x7fff001fee35 = t137;
    *(uint8_t*)0x7fff001fee34 = t138;
    *(uint8_t*)0x7fff001fee33 = t139;
    *(uint8_t*)0x7fff001fee32 = t140;
    *(uint8_t*)0x7fff001fee31 = t141;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181029b66: mov qword ptr [rbp - 0x420], rax
    *(uint8_t*)0x7fff001fea17 = 0xd6;
    *(uint8_t*)0x7fff001fea16 = 0x3d;
    *(uint8_t*)0x7fff001fea15 = 0xef;
    *(uint8_t*)0x7fff001fea14 = 0x17;
    *(uint8_t*)0x7fff001fea13 = 0xeb;
    *(uint8_t*)0x7fff001fea12 = 0xc8;
    *(uint8_t*)0x7fff001fea11 = 0x8c;
    *(uint64_t*)0x7fff001fea10 = v2805;

    // 0x181029b72: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t142;
    *(uint8_t*)0x7fff001fec96 = t143;
    *(uint8_t*)0x7fff001fec95 = t144;
    *(uint8_t*)0x7fff001fec94 = t145;
    *(uint8_t*)0x7fff001fec93 = t146;
    *(uint8_t*)0x7fff001fec92 = t147;
    *(uint8_t*)0x7fff001fec91 = t148;
    *(uint64_t*)0x7fff001fec90 = v2818;

    // 0x181029b7e: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v2831;

    // 0x181029b8a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2844;

    // 0x181029b96: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t149;
    *(uint8_t*)0x7fff001fec76 = t150;
    *(uint8_t*)0x7fff001fec75 = t151;
    *(uint8_t*)0x7fff001fec74 = t152;
    *(uint8_t*)0x7fff001fec73 = t153;
    *(uint8_t*)0x7fff001fec72 = t154;
    *(uint8_t*)0x7fff001fec71 = t155;
    *(uint64_t*)0x7fff001fec70 = v2857;

    // 0x181029bb7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x63e075f5ca1f3b0a;

    // 0x181029bd5: mov qword ptr [rbp - 0x638], r15
    *(uint8_t*)0x7fff001fe7ff = 0x0;
    *(uint8_t*)0x7fff001fe7fe = 0x0;
    *(uint8_t*)0x7fff001fe7fd = 0x0;
    *(uint8_t*)0x7fff001fe7fc = 0x1;
    *(uint8_t*)0x7fff001fe7fb = 0x7f;
    *(uint8_t*)0x7fff001fe7fa = 0xff;
    *(uint8_t*)0x7fff001fe7f9 = 0xb6;
    *(uint64_t*)0x7fff001fe7f8 = v2870;

    // 0x181029be5: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v2917;

    // 0x181029c01: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = t156;
    *(uint8_t*)0x7fff001feb1e = t157;
    *(uint8_t*)0x7fff001feb1d = t158;
    *(uint8_t*)0x7fff001feb1c = t159;
    *(uint8_t*)0x7fff001feb1b = t160;
    *(uint8_t*)0x7fff001feb1a = t161;
    *(uint8_t*)0x7fff001feb19 = t162;
    *(uint64_t*)0x7fff001feb18 = v2956;

    // 0x181029c14: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v2973;

    // 0x181029c23: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t163;
    *(uint8_t*)0x7fff001fed1e = t164;
    *(uint8_t*)0x7fff001fed1d = t165;
    *(uint8_t*)0x7fff001fed1c = t166;
    *(uint8_t*)0x7fff001fed1b = t167;
    *(uint8_t*)0x7fff001fed1a = t168;
    *(uint8_t*)0x7fff001fed19 = t169;
    *(uint64_t*)0x7fff001fed18 = v2986;

    // 0x181029c32: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v2999;

    // 0x181029c41: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v3012;

    // 0x181029c50: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v3025;

    // 0x181029c5f: mov qword ptr [rbp - 0x648], rax
    *(uint8_t*)0x7fff001fe7ef = 0x0;
    *(uint8_t*)0x7fff001fe7ee = 0x0;
    *(uint8_t*)0x7fff001fe7ed = 0x0;
    *(uint8_t*)0x7fff001fe7ec = 0x0;
    *(uint8_t*)0x7fff001fe7eb = 0x0;
    *(uint8_t*)0x7fff001fe7ea = 0x0;
    *(uint8_t*)0x7fff001fe7e9 = 0x0;
    *(uint64_t*)0x7fff001fe7e8 = v3038;

    // 0x181029c6e: mov qword ptr [rbp - 0x640], rax
    *(uint8_t*)0x7fff001fe7f7 = 0x0;
    *(uint8_t*)0x7fff001fe7f6 = 0x0;
    *(uint8_t*)0x7fff001fe7f5 = 0x0;
    *(uint8_t*)0x7fff001fe7f4 = 0x0;
    *(uint8_t*)0x7fff001fe7f3 = 0x0;
    *(uint8_t*)0x7fff001fe7f2 = 0x0;
    *(uint8_t*)0x7fff001fe7f1 = 0x0;
    *(uint64_t*)0x7fff001fe7f0 = v3051;

    // 0x181029c7d: mov qword ptr [rbp - 0x618], r12
    *(uint8_t*)0x7fff001fe81f = 0x0;
    *(uint8_t*)0x7fff001fe81e = 0x0;
    *(uint8_t*)0x7fff001fe81d = 0x7f;
    *(uint8_t*)0x7fff001fe81c = 0xff;
    *(uint8_t*)0x7fff001fe81b = 0x0;
    *(uint8_t*)0x7fff001fe81a = 0x1f;
    *(uint8_t*)0x7fff001fe819 = 0xee;
    *(uint64_t*)0x7fff001fe818 = v2673;

    // 0x181029c84: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3064;

    // 0x181029d12: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2891;

    // 0x181029d42: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v3268;

    // 0x181029d50: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v3288;

    // 0x181029d74: mov qword ptr [rbp - 0x418], rdx
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v3347;

    // 0x181029d8e: mov qword ptr [rbp - 0x400], rdx
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v3390;

    // 0x181029dc0: mov qword ptr [rbp - 0x250], rdx
    *(uint64_t*)0x7fff001febe0 = v3449;

    // 0x181029de1: mov qword ptr [rbp - 0x630], rdx
    *(uint8_t*)0x7fff001fe807 = 0x0;
    *(uint8_t*)0x7fff001fe806 = 0x0;
    *(uint8_t*)0x7fff001fe805 = 0x0;
    *(uint8_t*)0x7fff001fe804 = 0x0;
    *(uint8_t*)0x7fff001fe803 = 0x0;
    *(uint8_t*)0x7fff001fe802 = 0x0;
    *(uint8_t*)0x7fff001fe801 = 0x0;
    *(uint64_t*)0x7fff001fe800 = v3487;

    // 0x181029e06: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x13;
    *(uint8_t*)0x7fff001fecee = 0x7b;
    *(uint8_t*)0x7fff001feced = 0x46;
    *(uint8_t*)0x7fff001fecec = 0xd1;
    *(uint8_t*)0x7fff001feceb = 0xcc;
    *(uint8_t*)0x7fff001fecea = 0x19;
    *(uint8_t*)0x7fff001fece9 = 0xe2;
    *(uint64_t*)0x7fff001fece8 = v2872;

    // 0x181029e10: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3545;

    // 0x181029e1e: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3565;

    // 0x181029e5a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3636;

    // 0x181029ea5: mov qword ptr [rbp - 0x288], rdx
    *(uint64_t*)0x7fff001feba8 = v3726;

    // 0x181029eb9: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v3747;

    // 0x181029ec3: mov qword ptr [rbp - 0x310], r14
    *(uint8_t*)0x7fff001feb27 = t170;
    *(uint8_t*)0x7fff001feb26 = t171;
    *(uint8_t*)0x7fff001feb25 = t172;
    *(uint8_t*)0x7fff001feb24 = t173;
    *(uint8_t*)0x7fff001feb23 = t174;
    *(uint8_t*)0x7fff001feb22 = t175;
    *(uint8_t*)0x7fff001feb21 = t176;
    *(uint64_t*)0x7fff001feb20 = v3766;

    // 0x181029ed1: mov qword ptr [rbp - 0x410], rcx
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v3787;

    // 0x181029ee0: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3807;

    // 0x181029ef4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181029f10: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3596;

    // 0x181029f3c: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v3825;

    // 0x181029f4d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181029f99: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181029fac: mov qword ptr [rbp - 0x248], rdi
    *(uint64_t*)0x7fff001febe8 = v4035;

    // 0x181029fb3: mov qword ptr [rbp - 0x3f0], r11
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v3485;

    // 0x181029fc1: mov qword ptr [rbp - 0x3f8], rcx
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v4066;

    // 0x181029fd9: mov qword ptr [rbp - 0x230], rcx
    *(uint64_t*)0x7fff001fec00 = v4109;

    // 0x181029ff3: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v4152;

    // 0x18102a03a: test r9b, r9b
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102a044: mov qword ptr [rbp - 0x228], r8
    *(uint64_t*)0x7fff001fec08 = v4286;

    // 0x18102a04b: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102a062: mov qword ptr [rbp - 0x5c8], r10
    *(uint8_t*)0x7fff001fe86f = 0x0;
    *(uint8_t*)0x7fff001fe86e = 0x0;
    *(uint8_t*)0x7fff001fe86d = 0x0;
    *(uint8_t*)0x7fff001fe86c = 0x0;
    *(uint8_t*)0x7fff001fe86b = 0x0;
    *(uint8_t*)0x7fff001fe86a = 0x0;
    *(uint8_t*)0x7fff001fe869 = 0x0;
    *(uint64_t*)0x7fff001fe868 = v4340;

    // 0x18102a08f: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a0a1: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a0ab: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a0c7: mov qword ptr [rbp - 0x5c0], rcx
    *(uint8_t*)0x7fff001fe877 = 0x0;
    *(uint8_t*)0x7fff001fe876 = 0x0;
    *(uint8_t*)0x7fff001fe875 = 0x0;
    *(uint8_t*)0x7fff001fe874 = 0x0;
    *(uint8_t*)0x7fff001fe873 = 0x0;
    *(uint8_t*)0x7fff001fe872 = 0x0;
    *(uint8_t*)0x7fff001fe871 = 0x0;
    *(uint64_t*)0x7fff001fe870 = v4506;

    // 0x18102a11b: mov qword ptr [rbp - 0x5a8], r8
    *(uint8_t*)0x7fff001fe88f = 0x0;
    *(uint8_t*)0x7fff001fe88e = 0x0;
    *(uint8_t*)0x7fff001fe88d = 0x0;
    *(uint8_t*)0x7fff001fe88c = 0x0;
    *(uint8_t*)0x7fff001fe88b = 0x0;
    *(uint8_t*)0x7fff001fe88a = 0x0;
    *(uint8_t*)0x7fff001fe889 = 0x0;
    *(uint64_t*)0x7fff001fe888 = v4614;

    // 0x18102a122: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x18102a129: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x18102a13e: mov qword ptr [rbp - 0x598], r11
    *(uint8_t*)0x7fff001fe89f = 0x0;
    *(uint8_t*)0x7fff001fe89e = 0x0;
    *(uint8_t*)0x7fff001fe89d = 0x0;
    *(uint8_t*)0x7fff001fe89c = 0x0;
    *(uint8_t*)0x7fff001fe89b = 0x0;
    *(uint8_t*)0x7fff001fe89a = 0x0;
    *(uint8_t*)0x7fff001fe899 = 0x0;
    *(uint64_t*)0x7fff001fe898 = v4677;

    // 0x18102a16b: test dil, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102a17d: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x6;

    // 0x18102a187: test cl, cl
    *(bytes<0>*)<sym> = 0x6;

    // 0x18102a1a3: mov qword ptr [rbp - 0x588], rcx
    *(uint8_t*)0x7fff001fe8af = 0x0;
    *(uint8_t*)0x7fff001fe8ae = 0x0;
    *(uint8_t*)0x7fff001fe8ad = 0x0;
    *(uint8_t*)0x7fff001fe8ac = 0x0;
    *(uint8_t*)0x7fff001fe8ab = 0x0;
    *(uint8_t*)0x7fff001fe8aa = 0x0;
    *(uint8_t*)0x7fff001fe8a9 = 0x0;
    *(uint64_t*)0x7fff001fe8a8 = v4843;

    // 0x18102a20d: test r11b, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x18102a218: mov qword ptr [rbp - 0x5b0], r8
    *(uint8_t*)0x7fff001fe887 = 0x0;
    *(uint8_t*)0x7fff001fe886 = 0x0;
    *(uint8_t*)0x7fff001fe885 = 0x0;
    *(uint8_t*)0x7fff001fe884 = 0x0;
    *(uint8_t*)0x7fff001fe883 = 0x0;
    *(uint8_t*)0x7fff001fe882 = 0x0;
    *(uint8_t*)0x7fff001fe881 = 0x0;
    *(uint64_t*)0x7fff001fe880 = v4992;

    // 0x18102a21f: cmp r10b, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x18102a232: mov qword ptr [rbp - 0x5a0], r11
    *(uint8_t*)0x7fff001fe897 = 0x0;
    *(uint8_t*)0x7fff001fe896 = 0x0;
    *(uint8_t*)0x7fff001fe895 = 0x0;
    *(uint8_t*)0x7fff001fe894 = 0x0;
    *(uint8_t*)0x7fff001fe893 = 0x0;
    *(uint8_t*)0x7fff001fe892 = 0x0;
    *(uint8_t*)0x7fff001fe891 = 0x0;
    *(uint64_t*)0x7fff001fe890 = v5044;

    // 0x18102a262: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102a26f: test r9b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102a27c: test r11b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102a29a: mov qword ptr [rbp - 0x590], rcx
    *(uint8_t*)0x7fff001fe8a7 = 0x0;
    *(uint8_t*)0x7fff001fe8a6 = 0x0;
    *(uint8_t*)0x7fff001fe8a5 = 0x0;
    *(uint8_t*)0x7fff001fe8a4 = 0x0;
    *(uint8_t*)0x7fff001fe8a3 = 0x0;
    *(uint8_t*)0x7fff001fe8a2 = 0x0;
    *(uint8_t*)0x7fff001fe8a1 = 0x0;
    *(uint64_t*)0x7fff001fe8a0 = v5205;

    // 0x18102a303: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x18102a30c: mov qword ptr [rbp - 0x328], r10
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v5245;

    // 0x18102a321: mov dword ptr [rbp - 0xb0], esi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18102a32d: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v5292;

    // 0x18102a338: mov qword ptr [rbp - 0x578], r9
    *(uint8_t*)0x7fff001fe8bf = 0x0;
    *(uint8_t*)0x7fff001fe8be = 0x0;
    *(uint8_t*)0x7fff001fe8bd = 0x0;
    *(uint8_t*)0x7fff001fe8bc = 0x0;
    *(uint8_t*)0x7fff001fe8bb = 0x0;
    *(uint8_t*)0x7fff001fe8ba = 0x0;
    *(uint8_t*)0x7fff001fe8b9 = 0x0;
    *(uint64_t*)0x7fff001fe8b8 = v5389;

    // 0x18102a33f: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a346: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x18102a35b: mov qword ptr [rbp - 0x570], r11
    *(uint8_t*)0x7fff001fe8c7 = 0x0;
    *(uint8_t*)0x7fff001fe8c6 = 0x0;
    *(uint8_t*)0x7fff001fe8c5 = 0x0;
    *(uint8_t*)0x7fff001fe8c4 = 0x0;
    *(uint8_t*)0x7fff001fe8c3 = 0x0;
    *(uint8_t*)0x7fff001fe8c2 = 0x0;
    *(uint8_t*)0x7fff001fe8c1 = 0x0;
    *(uint64_t*)0x7fff001fe8c0 = v5452;

    // 0x18102a3a7: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a3ae: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a3ba: test dil, dil
    *(bytes<0>*)<sym> = 0x6;

    // 0x18102a3d7: mov qword ptr [rbp - 0x568], rcx
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint64_t*)0x7fff001fe8c8 = v5650;

    // 0x18102a45c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe3740effbba93d62;

    // 0x18102a475: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v5690;

    // 0x18102a4a0: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v5775;

    // 0x18102a4b6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc318b981fbd53ddb;

    // 0x18102a4fe: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1fa89e9de999cbf4;

    // 0x18102a509: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x18102a52b: mov qword ptr [rbp - 0x628], rdx
    *(uint8_t*)0x7fff001fe80f = 0x0;
    *(uint8_t*)0x7fff001fe80e = 0x0;
    *(uint8_t*)0x7fff001fe80d = 0x0;
    *(uint8_t*)0x7fff001fe80c = 0x0;
    *(uint8_t*)0x7fff001fe80b = 0x0;
    *(uint8_t*)0x7fff001fe80a = 0x0;
    *(uint8_t*)0x7fff001fe809 = 0x0;
    *(uint64_t*)0x7fff001fe808 = v6057;

    // 0x18102a545: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a551: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a568: mov qword ptr [rbp - 0x620], rcx
    *(uint8_t*)0x7fff001fe817 = 0x0;
    *(uint8_t*)0x7fff001fe816 = 0x0;
    *(uint8_t*)0x7fff001fe815 = 0x0;
    *(uint8_t*)0x7fff001fe814 = 0x0;
    *(uint8_t*)0x7fff001fe813 = 0x0;
    *(uint8_t*)0x7fff001fe812 = 0x0;
    *(uint8_t*)0x7fff001fe811 = 0x0;
    *(uint64_t*)0x7fff001fe810 = v6165;

    // 0x18102a593: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a59e: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a5a8: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a5c3: mov byte ptr [rbp - 0x48], dl
    *(uint8_t*)0x7fff001fede8 = 0x0;

    // 0x18102a5fb: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint64_t*)0x7fff001febc8 = v6402;

    // 0x18102a618: mov dword ptr [rbp - 0x344], edx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint32_t*)0x7fff001feaec = 0x0;

    // 0x18102a61e: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a624: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a63c: mov dword ptr [rbp - 0x340], r11d
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x18102a660: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a672: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a677: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a68e: mov dword ptr [rbp - 0x33c], eax
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint32_t*)0x7fff001feaf4 = 0x0;

    // 0x18102a6b9: mov dword ptr [rbp - 0x378], ecx
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint8_t*)0x7fff001feab8 = 0x0;
    *(uint32_t*)0x7fff001feab8 = 0x0;

    // 0x18102a6f1: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a6f8: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a70c: mov qword ptr [rbp - 0x3e8], r9
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v6845;

    // 0x18102a736: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a73b: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a747: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a760: mov dword ptr [rbp - 0x190], eax
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x18102a7bf: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7116;

    // 0x18102a7ce: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v7143;

    // 0x18102a7e4: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v7180;

    // 0x18102a7f8: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v7209;

    // 0x18102a7ff: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a809: mov dword ptr [rbp - 0xa0], edx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x18102a80f: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a847: mov qword ptr [rbp - 0x3e0], r8
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v5309;

    // 0x18102a852: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v7355;

    // 0x18102a864: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v7384;

    // 0x18102a868: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a86e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a879: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a897: mov dword ptr [rbp - 0x338], eax
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint8_t*)0x7fff001feaf8 = 0x0;
    *(uint32_t*)0x7fff001feaf8 = 0x0;

    // 0x18102a8eb: mov qword ptr [rbp - 0x528], r9
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint64_t*)0x7fff001fe908 = v7610;

    // 0x18102a8f2: cmp dil, r9b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x18102a8f9: test sil, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102a910: mov qword ptr [rbp - 0x518], r11
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x0;
    *(uint8_t*)0x7fff001fe91c = 0x0;
    *(uint8_t*)0x7fff001fe91b = 0x0;
    *(uint8_t*)0x7fff001fe91a = 0x0;
    *(uint8_t*)0x7fff001fe919 = 0x0;
    *(uint64_t*)0x7fff001fe918 = v7673;

    // 0x18102a93e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a94c: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a951: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a968: mov qword ptr [rbp - 0x500], rax
    *(uint8_t*)0x7fff001fe937 = 0x0;
    *(uint8_t*)0x7fff001fe936 = 0x0;
    *(uint8_t*)0x7fff001fe935 = 0x0;
    *(uint8_t*)0x7fff001fe934 = 0x0;
    *(uint8_t*)0x7fff001fe933 = 0x0;
    *(uint8_t*)0x7fff001fe932 = 0x0;
    *(uint8_t*)0x7fff001fe931 = 0x0;
    *(uint64_t*)0x7fff001fe930 = v7824;

    // 0x18102a9cb: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a9d6: mov qword ptr [rbp - 0x550], r9
    *(uint8_t*)0x7fff001fe8e7 = 0x0;
    *(uint8_t*)0x7fff001fe8e6 = 0x0;
    *(uint8_t*)0x7fff001fe8e5 = 0x0;
    *(uint8_t*)0x7fff001fe8e4 = 0x0;
    *(uint8_t*)0x7fff001fe8e3 = 0x0;
    *(uint8_t*)0x7fff001fe8e2 = 0x0;
    *(uint8_t*)0x7fff001fe8e1 = 0x0;
    *(uint64_t*)0x7fff001fe8e0 = v7966;

    // 0x18102a9dd: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a9ee: mov qword ptr [rbp - 0x530], rdi
    *(uint8_t*)0x7fff001fe907 = 0x0;
    *(uint8_t*)0x7fff001fe906 = 0x0;
    *(uint8_t*)0x7fff001fe905 = 0x0;
    *(uint8_t*)0x7fff001fe904 = 0x0;
    *(uint8_t*)0x7fff001fe903 = 0x0;
    *(uint8_t*)0x7fff001fe902 = 0x0;
    *(uint8_t*)0x7fff001fe901 = 0x0;
    *(uint64_t*)0x7fff001fe900 = v8018;

    // 0x18102aa1f: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102aa28: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102aa33: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102aa4c: mov qword ptr [rbp - 0x510], rax
    *(uint8_t*)0x7fff001fe927 = 0x0;
    *(uint8_t*)0x7fff001fe926 = 0x0;
    *(uint8_t*)0x7fff001fe925 = 0x0;
    *(uint8_t*)0x7fff001fe924 = 0x0;
    *(uint8_t*)0x7fff001fe923 = 0x0;
    *(uint8_t*)0x7fff001fe922 = 0x0;
    *(uint8_t*)0x7fff001fe921 = 0x0;
    *(uint64_t*)0x7fff001fe920 = v8181;

    // 0x18102aa98: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v8272;

    // 0x18102aaad: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v8294;

    // 0x18102aacd: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v8347;

    // 0x18102aadb: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102aae4: mov qword ptr [rbp - 0x560], rsi
    *(uint8_t*)0x7fff001fe8d7 = 0x0;
    *(uint8_t*)0x7fff001fe8d6 = 0x0;
    *(uint8_t*)0x7fff001fe8d5 = 0x0;
    *(uint8_t*)0x7fff001fe8d4 = 0x0;
    *(uint8_t*)0x7fff001fe8d3 = 0x0;
    *(uint8_t*)0x7fff001fe8d2 = 0x0;
    *(uint8_t*)0x7fff001fe8d1 = 0x0;
    *(uint64_t*)0x7fff001fe8d0 = v8383;

    // 0x18102aaeb: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102aafd: mov qword ptr [rbp - 0x558], rsi
    *(uint8_t*)0x7fff001fe8df = 0x0;
    *(uint8_t*)0x7fff001fe8de = 0x0;
    *(uint8_t*)0x7fff001fe8dd = 0x0;
    *(uint8_t*)0x7fff001fe8dc = 0x0;
    *(uint8_t*)0x7fff001fe8db = 0x0;
    *(uint8_t*)0x7fff001fe8da = 0x0;
    *(uint8_t*)0x7fff001fe8d9 = 0x0;
    *(uint64_t*)0x7fff001fe8d8 = v8437;

    // 0x18102ab27: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v8497;

    // 0x18102ab3c: mov qword ptr [rbp - 0x170], rdi
    *(uint64_t*)0x7fff001fecc0 = v8526;

    // 0x18102ab4a: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ab52: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ab60: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ab79: mov qword ptr [rbp - 0x520], rax
    *(uint8_t*)0x7fff001fe917 = 0x0;
    *(uint8_t*)0x7fff001fe916 = 0x0;
    *(uint8_t*)0x7fff001fe915 = 0x0;
    *(uint8_t*)0x7fff001fe914 = 0x0;
    *(uint8_t*)0x7fff001fe913 = 0x0;
    *(uint8_t*)0x7fff001fe912 = 0x0;
    *(uint8_t*)0x7fff001fe911 = 0x0;
    *(uint64_t*)0x7fff001fe910 = v8643;

    // 0x18102abab: mov qword ptr [rbp - 0x5f8], rcx
    *(uint8_t*)0x7fff001fe83f = 0x0;
    *(uint8_t*)0x7fff001fe83e = 0x0;
    *(uint8_t*)0x7fff001fe83d = 0x0;
    *(uint8_t*)0x7fff001fe83c = 0x0;
    *(uint8_t*)0x7fff001fe83b = 0x0;
    *(uint8_t*)0x7fff001fe83a = 0x0;
    *(uint8_t*)0x7fff001fe839 = 0x0;
    *(uint64_t*)0x7fff001fe838 = v8705;

    // 0x18102abd8: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102abe8: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102abf9: mov qword ptr [rbp - 0x3d8], rsi
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v8836;

    // 0x18102ac27: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ac2f: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ac3d: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ac56: mov qword ptr [rbp - 0x3d0], rax
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v9002;

    // 0x18102acdb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfe4f3dd566673057;

    // 0x18102ace3: mov dword ptr [rbp - 0x364], ecx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint32_t*)0x7fff001feacc = 0x0;

    // 0x18102ad1e: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v9127;

    // 0x18102ad31: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfdeb31a3fc495a65;

    // 0x18102ad39: mov dword ptr [rbp - 0x360], ecx
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint8_t*)0x7fff001fead0 = 0x0;
    *(uint32_t*)0x7fff001fead0 = 0x0;

    // 0x18102ad78: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe794b4a01f46ea;

    // 0x18102ad83: mov dword ptr [rbp - 0x35c], eax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint32_t*)0x7fff001fead4 = 0x0;

    // 0x18102adab: mov qword ptr [rbp - 0x608], rax
    *(uint8_t*)0x7fff001fe82f = 0x0;
    *(uint8_t*)0x7fff001fe82e = 0x0;
    *(uint8_t*)0x7fff001fe82d = 0x0;
    *(uint8_t*)0x7fff001fe82c = 0x0;
    *(uint8_t*)0x7fff001fe82b = 0x0;
    *(uint8_t*)0x7fff001fe82a = 0x0;
    *(uint8_t*)0x7fff001fe829 = 0x0;
    *(uint64_t*)0x7fff001fe828 = v9409;

    // 0x18102adc8: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102add4: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ade7: mov qword ptr [rbp - 0x600], rax
    *(uint8_t*)0x7fff001fe837 = 0x0;
    *(uint8_t*)0x7fff001fe836 = 0x0;
    *(uint8_t*)0x7fff001fe835 = 0x0;
    *(uint8_t*)0x7fff001fe834 = 0x0;
    *(uint8_t*)0x7fff001fe833 = 0x0;
    *(uint8_t*)0x7fff001fe832 = 0x0;
    *(uint8_t*)0x7fff001fe831 = 0x0;
    *(uint64_t*)0x7fff001fe830 = v9509;

    // 0x18102ae0e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ae1c: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ae22: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ae36: mov byte ptr [rbp - 0x47], bl
    *(uint8_t*)0x7fff001fede9 = 0x0;

    // 0x18102ae5f: mov qword ptr [rbp - 0x610], rax
    *(uint8_t*)0x7fff001fe827 = 0x0;
    *(uint8_t*)0x7fff001fe826 = 0x0;
    *(uint8_t*)0x7fff001fe825 = 0x0;
    *(uint8_t*)0x7fff001fe824 = 0x0;
    *(uint8_t*)0x7fff001fe823 = 0x0;
    *(uint8_t*)0x7fff001fe822 = 0x0;
    *(uint8_t*)0x7fff001fe821 = 0x0;
    *(uint64_t*)0x7fff001fe820 = v9714;

    // 0x18102ae6a: mov dword ptr [rbp - 0x260], esi
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x18102ae70: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ae77: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ae7d: mov qword ptr [rbp - 0x258], rdi
    *(uint64_t*)0x7fff001febd8 = v9765;

    // 0x18102aeb0: mov dword ptr [rbp - 0x358], esi
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint8_t*)0x7fff001fead8 = 0x0;
    *(uint32_t*)0x7fff001fead8 = 0x0;

    // 0x18102aebd: mov dword ptr [rbp - 0x374], esi
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint32_t*)0x7fff001feabc = 0x0;

    // 0x18102aece: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102aed7: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102aedf: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102aef7: mov dword ptr [rbp - 0x354], eax
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint32_t*)0x7fff001feadc = 0x0;

    // 0x18102af00: mov dword ptr [rbp - 0x370], eax
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint8_t*)0x7fff001feac0 = 0x0;
    *(uint32_t*)0x7fff001feac0 = 0x0;

    // 0x18102af24: mov dword ptr [rbp - 0x368], ecx
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint8_t*)0x7fff001feac8 = 0x0;
    *(uint32_t*)0x7fff001feac8 = 0x0;

    // 0x18102af4f: mov byte ptr [rbp - 0x3b], bl
    *(uint8_t*)0x7fff001fedf5 = 0x0;

    // 0x18102af52: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102af58: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102af70: mov qword ptr [rbp - 0x3c0], rsi
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v10166;

    // 0x18102af90: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102af98: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102afa3: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102afc1: mov dword ptr [rbp - 0x188], eax
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x18102afe2: mov dword ptr [rbp - 0x36c], ecx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint32_t*)0x7fff001feac4 = 0x0;

    // 0x18102affb: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b00c: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b02f: mov qword ptr [rbp - 0x3c8], rsi
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v10489;

    // 0x18102b03e: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b051: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b059: test r10b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b07e: mov dword ptr [rbp - 0x18c], eax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x18102b0c6: mov qword ptr [rbp - 0x4e0], r8
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x0;
    *(uint8_t*)0x7fff001fe954 = 0x0;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x0;
    *(uint8_t*)0x7fff001fe951 = 0x0;
    *(uint64_t*)0x7fff001fe950 = v10743;

    // 0x18102b0cd: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b0d4: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b0f3: mov qword ptr [rbp - 0x4d8], r8
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint64_t*)0x7fff001fe958 = v10815;

    // 0x18102b116: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b11e: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b129: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b14d: mov qword ptr [rbp - 0x4d0], rax
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint64_t*)0x7fff001fe960 = v10981;

    // 0x18102b1a2: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b1ac: mov qword ptr [rbp - 0x4f8], r8
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x0;
    *(uint8_t*)0x7fff001fe93b = 0x0;
    *(uint8_t*)0x7fff001fe93a = 0x0;
    *(uint8_t*)0x7fff001fe939 = 0x0;
    *(uint64_t*)0x7fff001fe938 = v11116;

    // 0x18102b1b3: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b1d5: mov qword ptr [rbp - 0x4f0], r9
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x0;
    *(uint8_t*)0x7fff001fe941 = 0x0;
    *(uint64_t*)0x7fff001fe940 = v11179;

    // 0x18102b1f7: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b1fd: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b20b: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b231: mov qword ptr [rbp - 0x4e8], rax
    *(uint8_t*)0x7fff001fe94f = 0x0;
    *(uint8_t*)0x7fff001fe94e = 0x0;
    *(uint8_t*)0x7fff001fe94d = 0x0;
    *(uint8_t*)0x7fff001fe94c = 0x0;
    *(uint8_t*)0x7fff001fe94b = 0x0;
    *(uint8_t*)0x7fff001fe94a = 0x0;
    *(uint8_t*)0x7fff001fe949 = 0x0;
    *(uint64_t*)0x7fff001fe948 = v11330;

    // 0x18102b24c: mov qword ptr [rbp - 0x5d8], rdx
    *(uint8_t*)0x7fff001fe85f = 0x0;
    *(uint8_t*)0x7fff001fe85e = 0x0;
    *(uint8_t*)0x7fff001fe85d = 0x0;
    *(uint8_t*)0x7fff001fe85c = 0x0;
    *(uint8_t*)0x7fff001fe85b = 0x0;
    *(uint8_t*)0x7fff001fe85a = 0x0;
    *(uint8_t*)0x7fff001fe859 = 0x0;
    *(uint64_t*)0x7fff001fe858 = v11367;

    // 0x18102b26c: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b274: mov byte ptr [rbp - 0x39], dl
    *(uint8_t*)0x7fff001fedf7 = 0x0;

    // 0x18102b277: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b29f: mov qword ptr [rbp - 0x3b0], rsi
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v11489;

    // 0x18102b2b5: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b2c1: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b2cb: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102b2f3: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v11641;

    // 0x18102b344: test dl, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x18102b34e: mov qword ptr [rbp - 0x4b8], r8
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x0;
    *(uint8_t*)0x7fff001fe97b = 0x0;
    *(uint8_t*)0x7fff001fe97a = 0x0;
    *(uint8_t*)0x7fff001fe979 = 0x0;
    *(uint64_t*)0x7fff001fe978 = v11776;

    // 0x18102b355: cmp bl, r8b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x18102b378: mov qword ptr [rbp - 0x4b0], r9
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x0;
    *(uint8_t*)0x7fff001fe981 = 0x0;
    *(uint64_t*)0x7fff001fe980 = v11839;

    // 0x18102b396: test sil, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102b3a8: cmp cl, al
    *(bytes<0>*)<sym> = 0xfd;

    // 0x18102b3ad: test r8b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102b3d1: mov qword ptr [rbp - 0x4a0], rax
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x0;
    *(uint8_t*)0x7fff001fe991 = 0x0;
    *(uint64_t*)0x7fff001fe990 = v11988;

    // 0x18102b449: cmp r8, rax
    *(bytes<0>*)<sym> = 0x440d1496bb9c762c;

    // 0x18102b451: mov dword ptr [rbp - 0x350], ecx
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint8_t*)0x7fff001feae0 = 0x0;
    *(uint32_t*)0x7fff001feae0 = 0x0;

    // 0x18102b486: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v12104;

    // 0x18102b499: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xee65c4fbc828b824;

    // 0x18102b4a2: mov dword ptr [rbp - 0x34c], ecx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint32_t*)0x7fff001feae4 = 0x0;

    // 0x18102b4eb: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa10574db6c6d8826;

    // 0x18102b4f1: mov dword ptr [rbp - 0x348], edx
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x0;
    *(uint32_t*)0x7fff001feae8 = 0x0;

    // 0x18102b525: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v12390;

    // 0x18102b585: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v12486;

    // 0x18102b5c0: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v12556;

    // 0x18102b5fb: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v12626;

    // 0x18102b62c: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v12388;

    // 0x18102b637: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v12705;

    // 0x18102b775: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v13050;

    // 0x18102b781: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v13067;

    // 0x18102b78d: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v13084;

    // 0x18102b7b5: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v13127;

    // 0x18102b7c1: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v13144;

    // 0x18102b7c9: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v13159;

    // 0x18102b813: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2c5e22b98571117;

    // 0x18102b821: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v13262;

    // 0x18102b839: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7bfdf2fe0c0b784e;

    // 0x18102b933: mov qword ptr [rbp - 0x178], r8
    *(uint64_t*)0x7fff001fecb8 = v13568;

    // 0x18102b97d: mov qword ptr [rbp - 0x3b8], rcx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v13656;

    // 0x18102b98e: mov qword ptr [rbp - 0x5f0], rbx
    *(uint8_t*)0x7fff001fe847 = t177;
    *(uint8_t*)0x7fff001fe846 = t178;
    *(uint8_t*)0x7fff001fe845 = t179;
    *(uint8_t*)0x7fff001fe844 = t180;
    *(uint8_t*)0x7fff001fe843 = t181;
    *(uint8_t*)0x7fff001fe842 = t182;
    *(uint8_t*)0x7fff001fe841 = t183;
    *(uint64_t*)0x7fff001fe840 = v13685;

    // 0x18102b9b9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x66a449668c57c380;

    // 0x18102ba76: mov r13d, ebx
    *(bytes<0>*)<sym> = t184;

    // 0x18102ba90: mov qword ptr [rbp - 0x5b8], r8
    *(uint8_t*)0x7fff001fe87f = 0x0;
    *(uint8_t*)0x7fff001fe87e = 0x0;
    *(uint8_t*)0x7fff001fe87d = 0x0;
    *(uint8_t*)0x7fff001fe87c = 0x0;
    *(uint8_t*)0x7fff001fe87b = 0x0;
    *(uint8_t*)0x7fff001fe87a = 0x0;
    *(uint8_t*)0x7fff001fe879 = 0x0;
    *(uint64_t*)0x7fff001fe878 = v13976;

    // 0x18102ba9b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13989;

    // 0x18102bab9: movdqu xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint8_t*)0x7fff001fea08 = 0x0;
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint128_t*)0x7fff001fea00 = 0x7e40614f;

    // 0x18102baee: mov dword ptr [rcx + rsi], r11d
    *(uint8_t*)0x7fff001fea03 = 0x17;
    *(uint8_t*)0x7fff001fea02 = 0xc5;
    *(uint8_t*)0x7fff001fea01 = 0xdc;
    *(uint32_t*)0x7fff001fea00 = 0x17c5dcef;

    // 0x18102bb09: cmp r9, rax
    *(bytes<0>*)<sym> = 0x78f244c2e6fd9358;

    // 0x18102bb25: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v14136;

    // 0x18102bbf5: mov qword ptr [rbp - 0x5e8], r8
    *(uint8_t*)0x7fff001fe84f = 0x46;
    *(uint8_t*)0x7fff001fe84e = 0x99;
    *(uint8_t*)0x7fff001fe84d = 0xde;
    *(uint8_t*)0x7fff001fe84c = 0xc4;
    *(uint8_t*)0x7fff001fe84b = 0xd8;
    *(uint8_t*)0x7fff001fe84a = 0x93;
    *(uint8_t*)0x7fff001fe849 = 0x7c;
    *(uint64_t*)0x7fff001fe848 = v14367;

    // 0x18102bc9c: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v14566;

    // 0x18102bd15: mov qword ptr [rbp - 0x5e0], r15
    *(uint8_t*)0x7fff001fe857 = 0x97;
    *(uint8_t*)0x7fff001fe856 = 0xa7;
    *(uint8_t*)0x7fff001fe855 = 0x8;
    *(uint8_t*)0x7fff001fe854 = 0x83;
    *(uint8_t*)0x7fff001fe853 = 0x20;
    *(uint8_t*)0x7fff001fe852 = 0xc8;
    *(uint8_t*)0x7fff001fe851 = 0x30;
    *(uint64_t*)0x7fff001fe850 = v14711;

    // 0x18102bd2c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf8279b2905a70841;

    // 0x18102bd32: mov byte ptr [rbp - 0x42], bl
    *(uint8_t*)0x7fff001fedee = 0x0;

    // 0x18102bd42: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v14553;

    // 0x18102bd75: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1b7543c171a56e24;

    // 0x18102bd7c: mov byte ptr [rbp - 0x41], r14b
    *(uint8_t*)0x7fff001fedef = 0x0;

    // 0x18102bdbe: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xf67d0c0b75219872;

    // 0x18102bdc4: mov byte ptr [rbp - 0x40], bl
    *(uint8_t*)0x7fff001fedf0 = 0x0;

    // 0x18102bdf2: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v14979;

    // 0x18102be00: mov qword ptr [rbp - 0x5d0], rax
    *(uint8_t*)0x7fff001fe867 = 0x47;
    *(uint8_t*)0x7fff001fe866 = 0xd8;
    *(uint8_t*)0x7fff001fe865 = 0x6f;
    *(uint8_t*)0x7fff001fe864 = 0x84;
    *(uint8_t*)0x7fff001fe863 = 0x59;
    *(uint8_t*)0x7fff001fe862 = 0x58;
    *(uint8_t*)0x7fff001fe861 = 0x46;
    *(uint64_t*)0x7fff001fe860 = v15001;

    // 0x18102be14: mov qword ptr [rbp - 0x290], r11
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v15024;

    // 0x18102be3e: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x18102be56: mov dword ptr [rbp - 0xe0], edx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x18102be62: test al, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x18102be6b: cmp al, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x18102be93: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x18102bea4: mov dword ptr [rbp - 0x50], r9d
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18102beaf: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102beb9: test cl, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x18102bec5: test dl, dl
    *(bytes<0>*)<sym> = 0x6;

    // 0x18102bf4c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x96a694e1efff6f07;

    // 0x18102bf53: mov byte ptr [rbp - 0x45], r9b
    *(uint8_t*)0x7fff001fedeb = 0x0;

    // 0x18102bf90: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7ec9d6860679fa2a;

    // 0x18102bf96: mov byte ptr [rbp - 0x46], bl
    *(uint8_t*)0x7fff001fedea = 0x0;

    // 0x18102bfd2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x205e6a7ba9c008c6;

    // 0x18102bfe8: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x18102c016: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v15108;

    // 0x18102c026: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x7e;
    *(uint8_t*)0x7fff001fed72 = 0x40;
    *(uint8_t*)0x7fff001fed71 = 0x61;
    *(uint64_t*)0x7fff001fed70 = v15073;

    // 0x18102c03c: mov qword ptr [rbp - 0x2f8], rdx
    *(uint64_t*)0x7fff001feb38 = v15814;

    // 0x18102c049: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v15095;

    // 0x18102c050: test sil, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102c05b: cmp r8b, cl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x18102c082: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x18102c095: mov dword ptr [rbp - 0x88], r11d
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x18102c0a3: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102c0aa: test r9b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102c0b8: test dl, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102c1d6: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v16362;

    // 0x18102c1e2: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v16382;

    // 0x18102c1f2: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x18102c243: mov qword ptr [rbp - 0x2d8], rsi
    *(uint64_t*)0x7fff001feb58 = v16522;

    // 0x18102c256: cmp bl, dl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x18102c25b: test dil, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102c283: mov dword ptr [rbp - 0xd8], edx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x18102c2a4: test sil, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x18102c2b6: cmp cl, r9b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x18102c2bc: test dil, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x18102c3ca: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v17055;

    // 0x18102c3e3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v17088;

    // 0x18102c3ed: mov dword ptr [rbp - 0x220], eax
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x18102c430: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v17190;

    // 0x18102c450: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v17232;

    // 0x18102c464: cmp sil, cl
    *(bytes<0>*)<sym> = 0x6;

    // 0x18102c46b: test r8b, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102c494: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint64_t*)0x7fff001fec78 = v17346;

    // 0x18102c4a8: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v17375;

    // 0x18102c4b6: cmp bl, r9b
    *(bytes<0>*)<sym> = 0xff;

    // 0x18102c4bc: test r8b, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x18102c4ca: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102c5d5: mov dword ptr [rbp - 0x184], ecx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x18102c5ed: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v17802;

    // 0x18102c5f8: mov qword ptr [rbp - 0x2d0], rax
    *(uint64_t*)0x7fff001feb60 = v17823;

    // 0x18102c61d: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v17865;

    // 0x18102c63f: mov qword ptr [rbp - 0x2c8], rax
    *(uint64_t*)0x7fff001feb68 = v17912;

    // 0x18102c65f: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v17954;

    // 0x18102c670: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102c67c: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102c6a2: mov qword ptr [rbp - 0x2c0], r9
    *(uint64_t*)0x7fff001feb70 = v18068;

    // 0x18102c6b7: mov qword ptr [rbp - 0x208], r10
    *(uint64_t*)0x7fff001fec28 = v18097;

    // 0x18102c6c5: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102c6d7: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102c6e2: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102c7eb: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v18505;

    // 0x18102c7f8: add qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v18526;

    // 0x18102c80a: mov qword ptr [rbp - 0x1e0], rax
    *(uint64_t*)0x7fff001fec50 = v18554;

    // 0x18102c82c: mov qword ptr [rbp - 0x2b8], rax
    *(uint64_t*)0x7fff001feb78 = v18594;

    // 0x18102c84e: mov qword ptr [rbp - 0x1d8], rax
    *(uint64_t*)0x7fff001fec58 = v18643;

    // 0x18102c86b: mov qword ptr [rbp - 0x2b0], rdx
    *(uint64_t*)0x7fff001feb80 = v18683;

    // 0x18102c87f: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102c886: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102c8af: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v18797;

    // 0x18102c8c4: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v18826;

    // 0x18102c8d2: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102c8d8: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102c8e6: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102c9f1: mov qword ptr [rbp - 0x2f0], rdx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v19229;

    // 0x18102ca14: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v19270;

    // 0x18102ca1f: mov qword ptr [rbp - 0x478], rax
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v19290;

    // 0x18102ca44: mov qword ptr [rbp - 0x2a8], rax
    *(uint64_t*)0x7fff001feb88 = v19332;

    // 0x18102ca66: mov qword ptr [rbp - 0x1c8], rax
    *(uint64_t*)0x7fff001fec68 = v19379;

    // 0x18102ca86: mov qword ptr [rbp - 0x468], rdx
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v19421;

    // 0x18102ca97: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102caa3: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102cac9: mov qword ptr [rbp - 0x1d0], r9
    *(uint64_t*)0x7fff001fec60 = v19535;

    // 0x18102cade: mov qword ptr [rbp - 0x470], r10
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v19564;

    // 0x18102caec: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102cafe: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102cb09: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102cc12: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v19972;

    // 0x18102cc50: mov qword ptr [rbp - 0x2a0], rcx
    *(uint64_t*)0x7fff001feb90 = v20049;

    // 0x18102cc6f: mov qword ptr [rbp - 0x448], rcx
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v20082;

    // 0x18102cc93: mov qword ptr [rbp - 0x298], rdx
    *(uint64_t*)0x7fff001feb98 = v20136;

    // 0x18102ccaf: mov qword ptr [rbp - 0x450], rdi
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v20169;

    // 0x18102ccb6: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ccbf: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102cce8: mov qword ptr [rbp - 0x460], rsi
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v20279;

    // 0x18102ccfd: mov qword ptr [rbp - 0x458], rsi
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v20308;

    // 0x18102cd0e: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102cd16: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102cd20: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102cda7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102cdba: mov byte ptr [rbp - 0x3d], bl
    *(uint8_t*)0x7fff001fedf3 = 0x1;

    // 0x18102cde9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102cdfa: mov byte ptr [rbp - 0x3e], r8b
    *(uint8_t*)0x7fff001fedf2 = 0x1;

    // 0x18102ce2f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ce35: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v20722;

    // 0x18102ce57: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v20768;

    // 0x18102ce61: mov byte ptr [rbp - 0x44], bl
    *(uint8_t*)0x7fff001fedec = 0x0;

    // 0x18102ce6b: test r12b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ce74: cmp r12b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ce90: mov qword ptr [rbp - 0x580], rsi
    *(uint8_t*)0x7fff001fe8b7 = 0x0;
    *(uint8_t*)0x7fff001fe8b6 = 0x0;
    *(uint8_t*)0x7fff001fe8b5 = 0x0;
    *(uint8_t*)0x7fff001fe8b4 = 0x0;
    *(uint8_t*)0x7fff001fe8b3 = 0x0;
    *(uint8_t*)0x7fff001fe8b2 = 0x0;
    *(uint8_t*)0x7fff001fe8b1 = 0x0;
    *(uint64_t*)0x7fff001fe8b0 = v20865;

    // 0x18102ceb1: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ceb9: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102cec7: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102cede: mov byte ptr [rbp - 0x43], sil
    *(uint8_t*)0x7fff001feded = 0x0;

    // 0x18102cfda: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v21306;

    // 0x18102cfe0: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v21319;

    // 0x18102cfef: mov dword ptr [rbp - 0x110], ecx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x18102cff9: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102d005: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102d021: mov qword ptr [rbp - 0x2f8], rdi
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v21424;

    // 0x18102d03d: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102d043: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102d051: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102d06e: mov byte ptr [rbp - 0x3f], sil
    *(uint8_t*)0x7fff001fedf1 = 0x0;

    // 0x18102d0e4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102d0f7: mov byte ptr [rbp - 0x3a], bl
    *(uint8_t*)0x7fff001fedf6 = 0x1;

    // 0x18102d126: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102d137: mov byte ptr [rbp - 0x3c], dil
    *(uint8_t*)0x7fff001fedf4 = 0x1;

    // 0x18102d17e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102d184: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v21865;

    // 0x18102d1bb: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v21900;

    // 0x18102d1c2: test r8b, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x18102d1ce: cmp bl, sil
    *(bytes<0>*)<sym> = 0x7;

    // 0x18102d1fa: test dil, 7
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102d20c: cmp cl, r10b
    *(bytes<0>*)<sym> = 0x5;

    // 0x18102d212: test r9b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102d320: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v22432;

    // 0x18102d33b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v22473;

    // 0x18102d346: mov qword ptr [rbp - 0x390], rax
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v22486;

    // 0x18102d373: test r9b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102d37e: cmp dil, cl
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102d3a9: test r8b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102d3bb: cmp sil, r11b
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102d3c2: test r10b, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x18102d4de: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v23034;

    // 0x18102d4fb: mov qword ptr [rbp - 0x388], rax
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v23068;

    // 0x18102d524: test al, al
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102d52d: cmp al, dil
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102d55c: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x7;

    // 0x18102d566: test sil, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x18102d574: test cl, cl
    *(bytes<0>*)<sym> = 0x7;

    // 0x18102d5fd: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102d611: mov byte ptr [rbp - 0x37], r10b
    *(uint8_t*)0x7fff001fedf9 = 0x1;

    // 0x18102d641: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102d651: mov byte ptr [rbp - 0x38], bl
    *(uint8_t*)0x7fff001fedf8 = 0x1;

    // 0x18102d685: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102d68b: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v23644;

    // 0x18102d6a3: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v23684;

    // 0x18102d6ae: mov qword ptr [rbp - 0x380], rax
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v23705;

    // 0x18102d6e2: cmp bl, cl
    *(bytes<0>*)<sym> = 0x7;

    // 0x18102d6e8: test r9b, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x18102d713: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102d71a: test r9b, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x18102d728: test sil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x18102d83b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v24268;

    // 0x18102d8b2: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v24403;

    // 0x18102d8d1: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102d8e5: mov byte ptr [rbp - 0x35], r10b
    *(uint8_t*)0x7fff001fedfb = 0x1;

    // 0x18102d915: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102d925: mov byte ptr [rbp - 0x36], bl
    *(uint8_t*)0x7fff001fedfa = 0x1;

    // 0x18102d957: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102d95d: mov qword ptr [rbp - 0x4c8], rdx
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0xff;
    *(uint8_t*)0x7fff001fe96a = 0xff;
    *(uint8_t*)0x7fff001fe969 = 0xff;
    *(uint64_t*)0x7fff001fe968 = v24614;

    // 0x18102da73: mov qword ptr [rbp - 0x4c0], rsi
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x0;
    *(uint64_t*)0x7fff001fe970 = v24957;

    // 0x18102db37: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v25176;

    // 0x18102db9e: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x18102dc0f: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v25437;

    // 0x18102dc2e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102dc41: mov byte ptr [rbp - 0x33], dl
    *(uint8_t*)0x7fff001fedfd = 0x1;

    // 0x18102dc70: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102dc80: mov byte ptr [rbp - 0x34], bl
    *(uint8_t*)0x7fff001fedfc = 0x1;

    // 0x18102dcb4: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102dcbb: mov qword ptr [rbp - 0x4a8], r13
    *(uint8_t*)0x7fff001fe98f = 0x61;
    *(uint8_t*)0x7fff001fe98e = 0x3f;
    *(uint8_t*)0x7fff001fe98d = 0x3d;
    *(uint8_t*)0x7fff001fe98c = 0xef;
    *(uint8_t*)0x7fff001fe98b = 0x64;
    *(uint8_t*)0x7fff001fe98a = 0x8f;
    *(uint8_t*)0x7fff001fe989 = 0xbd;
    *(uint64_t*)0x7fff001fe988 = v25649;

    // 0x18102ddf0: mov qword ptr [rbp - 0x498], rdx
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x0;
    *(uint8_t*)0x7fff001fe99b = 0x0;
    *(uint8_t*)0x7fff001fe99a = 0x0;
    *(uint8_t*)0x7fff001fe999 = 0x0;
    *(uint64_t*)0x7fff001fe998 = v25990;

    // 0x18102de9c: mov dword ptr [rbp - 0x158], r8d
    *(uint32_t*)0x7fff001fecd8 = 0x1;

    // 0x18102df20: mov dword ptr [rbp - 0x334], esi
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x1;
    *(uint32_t*)0x7fff001feafc = 0x1;

    // 0x18102df3b: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xff;
    *(uint8_t*)0x7fff001fedbe = 0xff;
    *(uint8_t*)0x7fff001fedbd = 0xff;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0xff;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v26365;

    // 0x18102df49: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v26388;

    // 0x18102df53: mov qword ptr [rbp - 0x440], rcx
    *(uint8_t*)0x7fff001fe9f7 = 0xff;
    *(uint8_t*)0x7fff001fe9f6 = 0xff;
    *(uint8_t*)0x7fff001fe9f5 = 0xff;
    *(uint8_t*)0x7fff001fe9f4 = 0xff;
    *(uint8_t*)0x7fff001fe9f3 = 0xff;
    *(uint8_t*)0x7fff001fe9f2 = 0xff;
    *(uint8_t*)0x7fff001fe9f1 = 0xff;
    *(uint64_t*)0x7fff001fe9f0 = v26409;

    // 0x18102df66: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v26444;

    // 0x18102df70: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v26465;

    // 0x18102e074: mov qword ptr [rbp - 0x490], rdx
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x0;
    *(uint64_t*)0x7fff001fe9a0 = v26778;

    // 0x18102e18b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v27099;

    // 0x18102e19d: mov qword ptr [rbp - 0x538], rsi
    *(uint8_t*)0x7fff001fe8ff = 0x0;
    *(uint8_t*)0x7fff001fe8fe = 0x0;
    *(uint8_t*)0x7fff001fe8fd = 0x0;
    *(uint8_t*)0x7fff001fe8fc = 0x0;
    *(uint8_t*)0x7fff001fe8fb = 0x0;
    *(uint8_t*)0x7fff001fe8fa = 0x0;
    *(uint8_t*)0x7fff001fe8f9 = 0x0;
    *(uint64_t*)0x7fff001fe8f8 = v27118;

    // 0x18102e2b9: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v27446;

    // 0x18102e2c1: mov qword ptr [rbp - 0x548], r8
    *(uint8_t*)0x7fff001fe8ef = 0x0;
    *(uint8_t*)0x7fff001fe8ee = 0x0;
    *(uint8_t*)0x7fff001fe8ed = 0x0;
    *(uint8_t*)0x7fff001fe8ec = 0x0;
    *(uint8_t*)0x7fff001fe8eb = 0x0;
    *(uint8_t*)0x7fff001fe8ea = 0x0;
    *(uint8_t*)0x7fff001fe8e9 = 0x0;
    *(uint64_t*)0x7fff001fe8e8 = v27459;

    // 0x18102e3d7: mov dword ptr [rbp - 0x120], ecx
    *(uint32_t*)0x7fff001fed10 = 0x1;

    // 0x18102e3eb: mov qword ptr [rbp - 0x540], rsi
    *(uint8_t*)0x7fff001fe8f7 = 0x0;
    *(uint8_t*)0x7fff001fe8f6 = 0x0;
    *(uint8_t*)0x7fff001fe8f5 = 0x0;
    *(uint8_t*)0x7fff001fe8f4 = 0x0;
    *(uint8_t*)0x7fff001fe8f3 = 0x0;
    *(uint8_t*)0x7fff001fe8f2 = 0x0;
    *(uint8_t*)0x7fff001fe8f1 = 0x0;
    *(uint64_t*)0x7fff001fe8f0 = v27802;

    // 0x18102e472: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102e485: mov byte ptr [rbp - 0x31], bl
    *(uint8_t*)0x7fff001fedff = 0x1;

    // 0x18102e4b4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102e4c5: mov byte ptr [rbp - 0x32], r8b
    *(uint8_t*)0x7fff001fedfe = 0x1;

    // 0x18102e4fa: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102e500: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v28136;

    // 0x18102e567: mov qword ptr [rbp - 0x508], rax
    *(uint8_t*)0x7fff001fe92f = 0x0;
    *(uint8_t*)0x7fff001fe92e = 0x0;
    *(uint8_t*)0x7fff001fe92d = 0x0;
    *(uint8_t*)0x7fff001fe92c = 0x0;
    *(uint8_t*)0x7fff001fe92b = 0x0;
    *(uint8_t*)0x7fff001fe92a = 0x0;
    *(uint8_t*)0x7fff001fe929 = 0x0;
    *(uint64_t*)0x7fff001fe928 = v28160;

    // 0x18102e622: mov qword ptr [rbp - 0x488], rax
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint64_t*)0x7fff001fe9a8 = v28477;

    // 0x18102e63f: mov qword ptr [rbp - 0x438], r12
    *(uint8_t*)0x7fff001fe9ff = 0xff;
    *(uint8_t*)0x7fff001fe9fe = 0xff;
    *(uint8_t*)0x7fff001fe9fd = 0xff;
    *(uint8_t*)0x7fff001fe9fc = 0xff;
    *(uint8_t*)0x7fff001fe9fb = 0xff;
    *(uint8_t*)0x7fff001fe9fa = 0xff;
    *(uint8_t*)0x7fff001fe9f9 = 0xff;
    *(uint64_t*)0x7fff001fe9f8 = v28514;

    // 0x18102e662: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x18102e67f: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102e685: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102e69c: mov qword ptr [rbp - 0x2d8], r8
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v28641;

    // 0x18102e6b8: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102e6be: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102e6cc: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102e6eb: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x18102e7e6: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v29066;

    // 0x18102e801: mov dword ptr [rbp - 0x330], eax
    *(uint8_t*)0x7fff001feb03 = 0xff;
    *(uint8_t*)0x7fff001feb02 = 0xff;
    *(uint8_t*)0x7fff001feb01 = 0xff;
    *(uint8_t*)0x7fff001feb00 = 0xff;
    *(uint32_t*)0x7fff001feb00 = 0xffffffff;

    // 0x18102e815: mov dword ptr [rbp - 0x104], ecx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x18102e81f: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102e82b: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102e84b: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v29210;

    // 0x18102e86d: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102e876: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102e884: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102e9a0: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v29651;

    // 0x18102e9bb: mov dword ptr [rbp - 0x32c], eax
    *(uint8_t*)0x7fff001feb07 = 0xff;
    *(uint8_t*)0x7fff001feb06 = 0xff;
    *(uint8_t*)0x7fff001feb05 = 0xff;
    *(uint8_t*)0x7fff001feb04 = 0xff;
    *(uint32_t*)0x7fff001feb04 = 0xffffffff;

    // 0x18102e9d5: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v29720;

    // 0x18102e9f4: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102e9fa: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ea15: mov qword ptr [rbp - 0x2c8], r8
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v29810;

    // 0x18102ea31: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ea37: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ea45: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ea65: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v29931;

    // 0x18102eb61: mov dword ptr [rbp - 0x1b8], ecx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x1;

    // 0x18102eb7b: mov qword ptr [rbp - 0x480], rax
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0xff;
    *(uint8_t*)0x7fff001fe9b2 = 0xff;
    *(uint8_t*)0x7fff001fe9b1 = 0xff;
    *(uint64_t*)0x7fff001fe9b0 = v30276;

    // 0x18102eb9a: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v30308;

    // 0x18102ebb1: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ebbe: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ebdc: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v30398;

    // 0x18102ebf7: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ec09: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ec14: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ed2b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v30832;

    // 0x18102ed53: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v30880;

    // 0x18102ed64: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ed69: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ed89: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v30966;

    // 0x18102edab: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102edb4: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102edc2: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ee57: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ee9c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102eee5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102eeeb: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v31415;

    // 0x18102eef4: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v31435;

    // 0x18102ef21: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v31483;

    // 0x18102ef32: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ef3a: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ef59: mov qword ptr [rbp - 0x298], rdi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v31569;

    // 0x18102ef75: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ef7b: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ef89: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102f0a5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v31998;

    // 0x18102f0d3: cmp rsi, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18102f0ec: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18102f152: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v32193;

    // 0x18102f15a: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v32208;

    // 0x18102f167: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v32225;

    // 0x18102f174: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v32246;

    // 0x18102f33a: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v32781;

    // 0x18102f451: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v33118;

    // 0x18102f570: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v33470;

    // 0x18102f698: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v33824;

    // 0x18102f7b6: add qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v34168;

    // 0x18102f8de: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v34533;

    // 0x18102fa0d: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v34894;

    // 0x18102fb3f: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0xff;
    *(uint8_t*)0x7fff001fee2e = 0xff;
    *(uint8_t*)0x7fff001fee2d = 0xff;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint64_t*)0x7fff001fee28 = v35250;

    // 0x18102fcab: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v35681;

    // 0x18102fcba: mov dword ptr [rbp - 0xe8], edx
    *(uint32_t*)0x7fff001fed48 = 0x1;

    // 0x18102fe7e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v36239;

    // 0x18102ff93: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v36576;

    // 0x1810300b1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v36928;

    // 0x1810301c7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v37251;

    // 0x1810303e9: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v37898;

    // 0x181030509: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v38228;

    // 0x181030628: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v38558;

    // 0x181030791: mov qword ptr [rbp - 0x250], r13
    *(uint8_t*)0x7fff001febe7 = 0xff;
    *(uint8_t*)0x7fff001febe6 = 0xff;
    *(uint8_t*)0x7fff001febe5 = 0xff;
    *(uint8_t*)0x7fff001febe4 = 0xff;
    *(uint8_t*)0x7fff001febe3 = 0xff;
    *(uint8_t*)0x7fff001febe2 = 0xff;
    *(uint8_t*)0x7fff001febe1 = 0xff;
    *(uint64_t*)0x7fff001febe0 = v38994;

    // 0x1810307ad: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v39031;

    // 0x1810307c2: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0xff;
    *(uint8_t*)0x7fff001fec06 = 0xff;
    *(uint8_t*)0x7fff001fec05 = 0xff;
    *(uint8_t*)0x7fff001fec04 = 0xfe;
    *(uint8_t*)0x7fff001fec03 = 0xff;
    *(uint8_t*)0x7fff001fec02 = 0xff;
    *(uint8_t*)0x7fff001fec01 = 0xff;
    *(uint64_t*)0x7fff001fec00 = v39056;

    // 0x1810307cf: mov qword ptr [rbp - 0x228], rdi
    *(uint8_t*)0x7fff001fec0f = 0xff;
    *(uint8_t*)0x7fff001fec0e = 0xff;
    *(uint8_t*)0x7fff001fec0d = 0xff;
    *(uint8_t*)0x7fff001fec0c = 0xff;
    *(uint8_t*)0x7fff001fec0b = 0xff;
    *(uint8_t*)0x7fff001fec0a = 0xff;
    *(uint8_t*)0x7fff001fec09 = 0xff;
    *(uint64_t*)0x7fff001fec08 = v39077;

    // 0x1810307e5: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0xff;
    *(uint8_t*)0x7fff001febee = 0xff;
    *(uint8_t*)0x7fff001febed = 0xff;
    *(uint8_t*)0x7fff001febec = 0xff;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v39114;

    // 0x1810307f2: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v39135;

    // 0x1810309a3: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v39631;

    // 0x181030abc: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v39954;

    // 0x181030bd5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v40277;

    // 0x181030e09: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v40922;

    // 0x181030f3f: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v41278;

    // 0x1810310dd: mov dword ptr [rbp - 0xf4], esi
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint32_t*)0x7fff001fed3c = 0xffffffff;

    // 0x1810311f8: mov dword ptr [rbp - 0x268], esi
    *(uint8_t*)0x7fff001febcb = 0xff;
    *(uint8_t*)0x7fff001febca = 0xff;
    *(uint8_t*)0x7fff001febc9 = 0xff;
    *(uint32_t*)0x7fff001febc8 = 0xffffffff;

    // 0x181031334: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0xff;
    *(uint8_t*)0x7fff001febf2 = 0xff;
    *(uint8_t*)0x7fff001febf1 = 0xff;
    *(uint64_t*)0x7fff001febf0 = v42422;

    // 0x181031346: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v42455;

    // 0x181031458: mov qword ptr [rbp - 0x258], r15
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v42771;

    // 0x18103158a: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v43132;

    // 0x1810315ba: cmp rdi, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0xffffffff00000000;

    // 0x1810315d9: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1810316ab: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v43459;

    // 0x1810316c1: mov qword ptr [rbp - 0x280], rdi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v43485;

    // 0x1810316cf: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v43504;

    // 0x181031744: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v43563;

    // 0x18103175c: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t185;
    *(uint8_t*)0x7fff001fec76 = t186;
    *(uint8_t*)0x7fff001fec75 = t187;
    *(uint8_t*)0x7fff001fec74 = t188;
    *(uint8_t*)0x7fff001fec73 = t189;
    *(uint8_t*)0x7fff001fec72 = t190;
    *(uint8_t*)0x7fff001fec71 = t191;
    *(uint64_t*)0x7fff001fec70 = v43634;

    // 0x181031797: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = t192;
    *(uint8_t*)0x7fff001feb1e = t193;
    *(uint8_t*)0x7fff001feb1d = t194;
    *(uint8_t*)0x7fff001feb1c = t195;
    *(uint8_t*)0x7fff001feb1b = t196;
    *(uint8_t*)0x7fff001feb1a = t197;
    *(uint8_t*)0x7fff001feb19 = t198;
    *(uint64_t*)0x7fff001feb18 = v43685;

    // 0x1810317c0: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v43706;

    // 0x1810317ca: mov qword ptr [rbp - 0x278], r8
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x7f;
    *(uint8_t*)0x7fff001febbc = 0xff;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x1f;
    *(uint8_t*)0x7fff001febb9 = 0xf0;
    *(uint64_t*)0x7fff001febb8 = v43738;

    // 0x1810317d7: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v43759;

    // 0x1810317f5: mov qword ptr [rbp - 0x310], rdi
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x7f;
    *(uint8_t*)0x7fff001feb24 = 0xff;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x1f;
    *(uint8_t*)0x7fff001feb21 = 0xf0;
    *(uint64_t*)0x7fff001feb20 = v43797;

    // 0x181031820: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xf0;
    *(uint64_t*)0x7fff001fecb0 = v43877;

    // 0x1810319b3: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v44348;

    // 0x1810319bd: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v44367;

    // 0x1810319f2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x3a;
    *(uint8_t*)0x7fff001fedce = 0x4a;
    *(uint8_t*)0x7fff001fedcd = 0x9e;
    *(uint8_t*)0x7fff001fedcc = 0x71;
    *(uint64_t*)0x7fff001fedc8 = v44429;

    // 0x181031a0d: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v44455;

    // 0x181031a5b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0xb2;
    *(uint8_t*)0x7fff001fee0a = 0x4a;
    *(uint8_t*)0x7fff001fee09 = 0xa7;
    *(uint64_t*)0x7fff001fee08 = v44559;

    // 0x181031a71: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v44604;

    // 0x181031a85: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x29;
    *(uint8_t*)0x7fff001fedd6 = 0x36;
    *(uint8_t*)0x7fff001fedd5 = 0xb4;
    *(uint8_t*)0x7fff001fedd4 = 0xe0;
    *(uint64_t*)0x7fff001fedd0 = v44632;

    // 0x181031a98: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x20;
    *(uint8_t*)0x7fff001fecf6 = 0x19;
    *(uint8_t*)0x7fff001fecf5 = 0xe6;
    *(uint8_t*)0x7fff001fecf4 = 0x73;
    *(uint8_t*)0x7fff001fecf3 = 0x9;
    *(uint8_t*)0x7fff001fecf2 = 0xbd;
    *(uint8_t*)0x7fff001fecf1 = 0x48;
    *(uint64_t*)0x7fff001fecf0 = v44659;

    // 0x181031b4e: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v45041;

    // 0x181031b8d: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x181031ba2: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x45;
    *(uint8_t*)0x7fff001fedc6 = 0x37;
    *(uint8_t*)0x7fff001fedc5 = 0x3a;
    *(uint8_t*)0x7fff001fedc4 = 0x8b;
    *(uint8_t*)0x7fff001fedc3 = 0x43;
    *(uint8_t*)0x7fff001fedc2 = 0x2b;
    *(uint8_t*)0x7fff001fedc1 = 0x25;
    *(uint64_t*)0x7fff001fedc0 = v45207;

    // 0x181031bd6: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0xb2;
    *(uint8_t*)0x7fff001fee1a = 0x4a;
    *(uint8_t*)0x7fff001fee19 = 0xa7;
    *(uint64_t*)0x7fff001fee18 = v45119;

    // 0x181031be0: mov dword ptr [rbp - 0x1b0], edx
    *(uint8_t*)0x7fff001fec83 = 0xc9;
    *(uint8_t*)0x7fff001fec82 = 0x1f;
    *(uint8_t*)0x7fff001fec81 = 0x7a;
    *(uint32_t*)0x7fff001fec80 = 0xc91f7a06;

    // 0x181031bfa: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v45341;

    // 0x181031c16: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x88;
    *(uint8_t*)0x7fff001fedae = 0xa2;
    *(uint8_t*)0x7fff001fedad = 0xda;
    *(uint8_t*)0x7fff001fedac = 0xb0;
    *(uint8_t*)0x7fff001fedab = 0x2b;
    *(uint8_t*)0x7fff001fedaa = 0x17;
    *(uint8_t*)0x7fff001feda9 = 0x9d;
    *(uint64_t*)0x7fff001feda8 = v45247;

    // 0x181031c2d: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v45386;

    // 0x181031c46: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x64;
    *(uint8_t*)0x7fff001fed02 = 0x8f;
    *(uint8_t*)0x7fff001fed01 = 0xbd;
    *(uint64_t*)0x7fff001fed00 = v44784;

    // 0x181031c88: mov byte ptr [rbp - 0x54], bl
    *(uint8_t*)0x7fff001feddc = 0x1;

    // 0x181031c91: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v45607;

    // 0x181031cdb: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x2b;
    *(uint8_t*)0x7fff001fedca = 0x17;
    *(uint8_t*)0x7fff001fedc9 = 0x9d;
    *(uint32_t*)0x7fff001fedc8 = 0x2b179d01;

    // 0x181031cf0: mov dword ptr [rbp - 0xf0], edx
    *(uint8_t*)0x7fff001fed43 = 0x4c;
    *(uint8_t*)0x7fff001fed42 = 0xe8;
    *(uint8_t*)0x7fff001fed41 = 0x6d;
    *(uint32_t*)0x7fff001fed40 = 0x4ce86d0d;

    // 0x181031cf9: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v45798;

    // 0x181031d2b: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x2b;
    *(uint8_t*)0x7fff001fed1a = 0x17;
    *(uint8_t*)0x7fff001fed19 = 0x9d;
    *(uint32_t*)0x7fff001fed18 = 0x2b179d0d;

    // 0x181031d3e: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x2;
    *(uint32_t*)0x7fff001fed30 = 0x2;

    // 0x181031d85: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v45945;

    // 0x181031d9f: mov qword ptr [rbp - 0x120], r11
    *(uint64_t*)0x7fff001fed10 = v45980;

    // 0x181031daf: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x2b;
    *(uint8_t*)0x7fff001fec9a = 0x17;
    *(uint8_t*)0x7fff001fec99 = 0x9d;
    *(uint64_t*)0x7fff001fec98 = v45999;

    // 0x181031de0: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x64;
    *(uint8_t*)0x7fff001fec92 = 0x8f;
    *(uint8_t*)0x7fff001fec91 = 0xbd;
    *(uint64_t*)0x7fff001fec90 = v45902;

    // 0x181031dea: mov qword ptr [rbp - 0x1a8], r15
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v45912;

    // 0x181031ef1: mov byte ptr [rbp - 0xf8], r15b
    *(uint8_t*)0x7fff001fed38 = 0x1;

    // 0x181031f4a: mov dword ptr [rbp - 0x80], r13d
    *(uint8_t*)0x7fff001fedb3 = 0x2b;
    *(uint8_t*)0x7fff001fedb2 = 0x17;
    *(uint8_t*)0x7fff001fedb1 = 0x9e;
    *(uint32_t*)0x7fff001fedb0 = 0x2b179e01;

    // 0x181031ff8: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v46944;

    // 0x181032091: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x2b;
    *(uint8_t*)0x7fff001fed12 = 0x17;
    *(uint8_t*)0x7fff001fed11 = 0x9d;
    *(uint64_t*)0x7fff001fed10 = v46785;

    // 0x1810320a5: mov dword ptr [rbp - 0x60], r12d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x1810320ba: mov dword ptr [rbp - 0xfc], eax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x2;
    *(uint32_t*)0x7fff001fed34 = 0x2;

    // 0x1810323e1: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810323eb: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181032402: cmp al, bl
    *(bytes<0>*)<sym> = 0xff;

    // 0x181032407: cmp r9b, bl
    *(bytes<0>*)<sym> = 0xff;

    // 0x181032420: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103242c: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181032438: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;
```
