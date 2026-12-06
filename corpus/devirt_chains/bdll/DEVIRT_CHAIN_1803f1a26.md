# Devirtualized pseudocode — chain bdll_1803f1a26

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f1a26` |
| seed | `0xd3b5e5ce65f930c` |
| insns_emulated | `4000` |
| expected_insns | `11448` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18102d676` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3500 |
| raw mem_writes | 2764 |
| stmts after lifting | 6264 |
| constant-only writes before fold | 5142 |
| constant-only writes after fold  | 5142 |
| byte-stores coalesced | 260 |
| stmts killed by DCE | 3184 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0xffffff01
   rcx = 0xe
   rdx = 0x3e61d22d
   r12 = 0xffffffff
   r13 = 0xb2bc0667bc4eefa9
   rsp = 0x7fff001fe7d0
   rip = 0x18102d678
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
   t48 = zext<?>(v13656)
   t49 = (v13647 ^ v13625)
   t50 = (v13675 * v13616)
   t51 = (v13682 ^ v13352)
   t52 = (v13712 - v13704)
   t53 = (v13722 + v13714)
   t54 = (v13724 * v13657)
   t55 = concat(extract<63:8>(v13686), 0x0)
   t56 = (v13732 + v13704)
   t57 = zext<?>(v13954)
   t58 = -(v13957)
   t59 = (v13967 - v13748)
   t60 = (v14217 + v14229)
   t61 = (v14265 + v14257)
   t62 = (v14584 + v14375)
   t63 = (v14640 + v14592)
   t64 = (v14642 + v14712)
   t65 = (v13748 + v2805)
   t66 = (v14968 + v14960)
   t67 = extract<63:56>(v2059)
   t68 = extract<55:48>(v2059)
   t69 = extract<47:40>(v2059)
   t70 = extract<39:32>(v2059)
   t71 = extract<31:24>(v2059)
   t72 = extract<23:16>(v2059)
   t73 = extract<15:8>(v2059)
   t74 = extract<63:56>(v2050)
   t75 = extract<55:48>(v2050)
   t76 = extract<47:40>(v2050)
   t77 = extract<39:32>(v2050)
   t78 = extract<31:24>(v2050)
   t79 = extract<23:16>(v2050)
   t80 = extract<15:8>(v2050)
   t81 = extract<63:56>(v2056)
   t82 = extract<55:48>(v2056)
   t83 = extract<47:40>(v2056)
   t84 = extract<39:32>(v2056)
   t85 = extract<31:24>(v2056)
   t86 = extract<23:16>(v2056)
   t87 = extract<15:8>(v2056)
   t88 = extract<63:56>(v2048)
   t89 = extract<55:48>(v2048)
   t90 = extract<47:40>(v2048)
   t91 = extract<39:32>(v2048)
   t92 = extract<31:24>(v2048)
   t93 = extract<23:16>(v2048)
   t94 = extract<15:8>(v2048)
   t95 = extract<63:56>(v2049)
   t96 = extract<55:48>(v2049)
   t97 = extract<47:40>(v2049)
   t98 = extract<39:32>(v2049)
   t99 = extract<31:24>(v2049)
  t100 = extract<23:16>(v2049)
  t101 = extract<15:8>(v2049)
  t102 = extract<63:56>(v2055)
  t103 = extract<55:48>(v2055)
  t104 = extract<47:40>(v2055)
  t105 = extract<39:32>(v2055)
  t106 = extract<31:24>(v2055)
  t107 = extract<23:16>(v2055)
  t108 = extract<15:8>(v2055)
  t109 = extract<63:56>(v2054)
  t110 = extract<55:48>(v2054)
  t111 = extract<47:40>(v2054)
  t112 = extract<39:32>(v2054)
  t113 = extract<31:24>(v2054)
  t114 = extract<23:16>(v2054)
  t115 = extract<15:8>(v2054)
  t116 = extract<63:56>(v2051)
  t117 = extract<55:48>(v2051)
  t118 = extract<47:40>(v2051)
  t119 = extract<39:32>(v2051)
  t120 = extract<31:24>(v2051)
  t121 = extract<23:16>(v2051)
  t122 = extract<15:8>(v2051)
  t123 = extract<63:56>(v2247)
  t124 = extract<55:48>(v2247)
  t125 = extract<47:40>(v2247)
  t126 = extract<39:32>(v2247)
  t127 = extract<31:24>(v2247)
  t128 = extract<23:16>(v2247)
  t129 = extract<15:8>(v2247)
  t130 = extract<63:56>(v2058)
  t131 = extract<55:48>(v2058)
  t132 = extract<47:40>(v2058)
  t133 = extract<39:32>(v2058)
  t134 = extract<31:24>(v2058)
  t135 = extract<23:16>(v2058)
  t136 = extract<15:8>(v2058)
  t137 = extract<63:56>(v2053)
  t138 = extract<55:48>(v2053)
  t139 = extract<47:40>(v2053)
  t140 = extract<39:32>(v2053)
  t141 = extract<31:24>(v2053)
  t142 = extract<23:16>(v2053)
  t143 = extract<15:8>(v2053)
  t144 = extract<63:56>(v2057)
  t145 = extract<55:48>(v2057)
  t146 = extract<47:40>(v2057)
  t147 = extract<39:32>(v2057)
  t148 = extract<31:24>(v2057)
  t149 = extract<23:16>(v2057)
  t150 = extract<15:8>(v2057)
  t151 = extract<63:56>(v2818)
  t152 = extract<55:48>(v2818)
  t153 = extract<47:40>(v2818)
  t154 = extract<39:32>(v2818)
  t155 = extract<31:24>(v2818)
  t156 = extract<23:16>(v2818)
  t157 = extract<15:8>(v2818)
  t158 = extract<63:56>(v2857)
  t159 = extract<55:48>(v2857)
  t160 = extract<47:40>(v2857)
  t161 = extract<39:32>(v2857)
  t162 = extract<31:24>(v2857)
  t163 = extract<23:16>(v2857)
  t164 = extract<15:8>(v2857)
  t165 = extract<63:56>(v2956)
  t166 = extract<55:48>(v2956)
  t167 = extract<47:40>(v2956)
  t168 = extract<39:32>(v2956)
  t169 = extract<31:24>(v2956)
  t170 = extract<23:16>(v2956)
  t171 = extract<15:8>(v2956)
  t172 = extract<63:56>(v2986)
  t173 = extract<55:48>(v2986)
  t174 = extract<47:40>(v2986)
  t175 = extract<39:32>(v2986)
  t176 = extract<31:24>(v2986)
  t177 = extract<23:16>(v2986)
  t178 = extract<15:8>(v2986)
  t179 = extract<63:56>(v3766)
  t180 = extract<55:48>(v3766)
  t181 = extract<47:40>(v3766)
  t182 = extract<39:32>(v3766)
  t183 = extract<31:24>(v3766)
  t184 = extract<23:16>(v3766)
  t185 = extract<15:8>(v3766)
  t186 = (extract<31:0>(v13654) & 0x1)
  t187 = extract<63:56>(v13657)
  t188 = extract<55:48>(v13657)
  t189 = extract<47:40>(v13657)
  t190 = extract<39:32>(v13657)
  t191 = extract<31:24>(v13656)
  t192 = extract<23:16>(v13656)
  t193 = extract<15:8>(v13656)
  t194 = extract<63:56>(v13686)
  t195 = extract<55:48>(v13686)
  t196 = extract<47:40>(v13686)
  t197 = extract<39:32>(v13686)
  t198 = extract<31:24>(v13686)
  t199 = extract<23:16>(v13686)
  t200 = extract<15:8>(v13686)
  t201 = extract<31:0>(v13746)
  t202 = extract<63:56>(v15002)
  t203 = extract<55:48>(v15002)
  t204 = extract<47:40>(v15002)
  t205 = extract<39:32>(v15002)
  t206 = extract<31:24>(v15002)
  t207 = extract<23:16>(v15002)
  t208 = extract<15:8>(v15002)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18132c645: mov rax, qword ptr [r12]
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

    // 0x18102b947: imul r12, r8
    r12 = v13588;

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

    // 0x18102b97a: and ecx, r13d
    rcx = t48;

    // 0x18102b984: xor rbx, r9
    rbx = t49;

    // 0x18102b987: imul rbx, rax
    rbx = t50;

    // 0x18102b98b: xor rbx, rdx
    rbx = t51;

    // 0x18102b995: add r12, r14
    r12 = v13596;

    // 0x18102b998: mov rax, rbx
    rax = v13686;

    // 0x18102b99b: sub rax, r12
    rax = t52;

    // 0x18102b9a8: add r10, rax
    r10 = t53;

    // 0x18102b9ab: imul r10, rcx
    r10 = t54;

    // 0x18102b9bc: seta bl
    rbx = t55;

    // 0x18102b9bf: add r10, r12
    r10 = t56;

    // 0x18102b9cc: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3064;

    // 0x18102b9d3: mov r13, rdx
    r13 = v13758;

    // 0x18102b9dd: mov rcx, r13
    rcx = v13769;

    // 0x18102b9e4: mov r12, r13
    r12 = v13769;

    // 0x18102b9f8: mov r9, rdx
    r9 = v13758;

    // 0x18102b9fb: mov r14, rdx
    r14 = v13758;

    // 0x18102ba05: mov rcx, r9
    rcx = v13811;

    // 0x18102ba0c: mov rdx, r9
    rdx = v13811;

    // 0x18102ba3e: mov r9, r14
    r9 = v13802;

    // 0x18102ba48: mov rcx, r9
    rcx = v13889;

    // 0x18102ba4f: mov r12, r9
    r12 = v13889;

    // 0x18102ba76: mov r13d, ebx
    r13 = t57;

    // 0x18102ba79: mov r12, r10
    r12 = v13748;

    // 0x18102ba7c: neg r12
    r12 = t58;

    // 0x18102ba89: sub rsi, r10
    rsi = t59;

    // 0x18102baac: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13050;

    // 0x18102bab5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v13067;

    // 0x18102babe: sete bl
    rbx = t55;

    // 0x18102bacb: mov rax, r14
    rax = v13802;

    // 0x18102bad5: mov rcx, rax
    rcx = v14052;

    // 0x18102badc: mov r9, rax
    r9 = v14052;

    // 0x18102bae6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13084;

    // 0x18102baf9: and bl, r13b
    rbx = t55;

    // 0x18102bb0c: mov rax, qword ptr [rbp - 0x20]
    rax = v13127;

    // 0x18102bb10: movdqu xmm1, xmmword ptr [rax + rsi]
    zmm1 = 0x3e61d22d;

    // 0x18102bb22: mov r11, rcx
    r11 = v14137;

    // 0x18102bb36: mov rsi, r14
    rsi = v13802;

    // 0x18102bb40: mov rcx, rsi
    rcx = v14168;

    // 0x18102bb47: mov r8, rsi
    r8 = v14168;

    // 0x18102bb68: mov r9, r12
    r9 = v13959;

    // 0x18102bb6b: mov r13, qword ptr [rbp - 0x90]
    r13 = v13990;

    // 0x18102bb72: sub r9, r13
    r9 = v14225;

    // 0x18102bb75: add rsi, r9
    rsi = t60;

    // 0x18102bb7c: add r13, rsi
    r13 = v14245;

    // 0x18102bb7f: sub r12, r13
    r12 = v13959;

    // 0x18102bb8c: add rax, r12
    rax = t61;

    // 0x18102bb99: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3596;

    // 0x18102bba0: xor r8, rbx
    r8 = v14275;

    // 0x18102bba7: mov rcx, r8
    rcx = v14286;

    // 0x18102bbae: mov rdx, r8
    rdx = v14286;

    // 0x18102bbbb: mov r8, rdx
    r8 = v14315;

    // 0x18102bbc8: mov r14, qword ptr [rbp - 0x140]
    r14 = v5690;

    // 0x18102bbd6: mov rcx, r14
    rcx = v14335;

    // 0x18102bbdd: mov r11, r14
    r11 = v14335;

    // 0x18102bbf2: mov r12, r8
    r12 = v14368;

    // 0x18102bc1b: mov rcx, r15
    rcx = v14415;

    // 0x18102bc22: mov r8, r15
    r8 = v14415;

    // 0x18102bc40: mov rcx, rdi
    rcx = v14460;

    // 0x18102bc47: mov r15, rdi
    r15 = v14460;

    // 0x18102bc76: sub r9, rsi
    r9 = v14229;

    // 0x18102bc80: mov rdx, qword ptr [rbp - 8]
    rdx = v13144;

    // 0x18102bc88: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2891;

    // 0x18102bc8f: mov r11, qword ptr [rbp - 0x148]
    r11 = v2872;

    // 0x18102bca7: sub r9, rax
    r9 = v14542;

    // 0x18102bcaa: add r9, r12
    r9 = t62;

    // 0x18102bcb7: mov r8, r14
    r8 = v14554;

    // 0x18102bcc1: mov rcx, r8
    rcx = v14611;

    // 0x18102bcc8: mov rdi, r8
    rdi = v14611;

    // 0x18102bcdc: add rdx, r9
    rdx = t63;

    // 0x18102bcf0: mov r9, r14
    r9 = v14554;

    // 0x18102bcfa: mov rcx, r9
    rcx = v14672;

    // 0x18102bd01: mov rsi, r9
    rsi = v14672;

    // 0x18102bd1c: add rdx, r15
    rdx = t64;

    // 0x18102bd3f: mov r15, r14
    r15 = v14554;

    // 0x18102bd46: mov r8, r14
    r8 = v14554;

    // 0x18102bd50: mov rcx, r8
    rcx = v14782;

    // 0x18102bd57: mov r9, r8
    r9 = v14782;

    // 0x18102bd8a: mov r8, r15
    r8 = v14760;

    // 0x18102bd94: mov rcx, r8
    rcx = v14856;

    // 0x18102bd9b: mov r9, r8
    r9 = v14856;

    // 0x18102bdcf: add r10, qword ptr [rbp - 0x420]
    r10 = t65;

    // 0x18102bdd6: add r10, r13
    r10 = v14944;

    // 0x18102bdd9: add r10, rax
    r10 = v14952;

    // 0x18102bde6: add rax, r10
    rax = t66;

    // 0x18102bde9: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2891;

    // 0x18102bdfd: add rax, rdx
    rax = v14970;

    // 0x18102be07: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x18102be0c: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x18102be30: mov r11, rcx
    r11 = v15043;

    // 0x18102be43: mov r10, rdx
    r10 = v15062;

    // 0x18102be50: mov r14, rdi
    r14 = v15105;

    // 0x18102bef1: mov rdi, rax
    rdi = v15385;

    // 0x18102befb: mov rcx, rdi
    rcx = v15398;

    // 0x18102bf02: mov rdx, rdi
    rdx = v15398;

    // 0x18102bf19: mov r8, rax
    r8 = v15385;

    // 0x18102bf23: mov rcx, r8
    rcx = v15445;

    // 0x18102bf2a: mov r9, r8
    r9 = v15445;

    // 0x18102bf61: mov rdi, rax
    rdi = v15385;

    // 0x18102bf6b: mov rcx, rdi
    rcx = v15523;

    // 0x18102bf72: mov r8, rdi
    r8 = v15523;

    // 0x18102bfaa: mov rcx, rax
    rcx = v15595;

    // 0x18102bfb1: mov rdi, rax
    rdi = v15595;

    // 0x18102c013: mov r15, r14
    r15 = v15109;

    // 0x18102c046: mov r14, r10
    r14 = v15096;

    // 0x18102c0e8: mov r11, r9
    r11 = v16091;

    // 0x18102c0f2: mov rcx, r11
    rcx = v16104;

    // 0x18102c0f9: mov rdx, r11
    rdx = v16104;

    // 0x18102c10d: mov rsi, r9
    rsi = v16091;

    // 0x18102c117: mov rcx, rsi
    rcx = v16144;

    // 0x18102c11e: mov rax, rsi
    rax = v16144;

    // 0x18102c132: mov rdi, r9
    rdi = v16091;

    // 0x18102c13c: mov rcx, rdi
    rcx = v16184;

    // 0x18102c143: mov r10, rdi
    r10 = v16184;

    // 0x18102c14a: shr r10, cl
    r10 = v16199;

    // 0x18102c15e: mov rcx, r9
    rcx = v16222;

    // 0x18102c165: mov r8, r9
    r8 = v16222;

    // 0x18102c1e6: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v15109;

    // 0x18102c1f8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v15074;

    // 0x18102c215: mov r8, qword ptr [rbp - 8]
    r8 = v15096;

    // 0x18102c227: mov r11, rsi
    r11 = v16402;

    // 0x18102c232: mov r10, rcx
    r10 = v16420;

    // 0x18102c24d: mov r14, r8
    r14 = v16456;

    // 0x18102c2e9: mov rdi, rax
    rdi = v16788;

    // 0x18102c2f3: mov rcx, rdi
    rcx = v16801;

    // 0x18102c2fa: mov rdx, rdi
    rdx = v16801;

    // 0x18102c30e: mov r9, rax
    r9 = v16788;

    // 0x18102c318: mov rcx, r9
    rcx = v16841;

    // 0x18102c31f: mov r10, r9
    r10 = v16841;

    // 0x18102c326: shr r10, cl
    r10 = v16856;

    // 0x18102c333: mov rbx, rax
    rbx = v16788;

    // 0x18102c33d: mov rcx, rbx
    rcx = v16881;

    // 0x18102c344: mov r14, rbx
    r14 = v16881;

    // 0x18102c35f: mov rcx, rax
    rcx = v16919;

    // 0x18102c366: mov r13, rax
    r13 = v16919;

    // 0x18102c3d6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v16383;

    // 0x18102c3f3: mov rdx, qword ptr [rbp - 8]
    rdx = v15096;

    // 0x18102c402: mov r9, qword ptr [rbp - 0xb8]
    r9 = v15109;

    // 0x18102c415: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v15074;

    // 0x18102c429: mov rax, r12
    rax = v15076;

    // 0x18102c437: mov rax, rdx
    rax = v17124;

    // 0x18102c43a: mov r10, rdx
    r10 = v17124;

    // 0x18102c446: mov rdx, r9
    rdx = v17144;

    // 0x18102c449: mov r14, r9
    r14 = v17144;

    // 0x18102c457: mov rdx, rdi
    rdx = v17162;

    // 0x18102c45a: mov r11, rdi
    r11 = v17162;

    // 0x18102c48d: mov rcx, r12
    rcx = v15076;

    // 0x18102c4a1: mov r10, r14
    r10 = v17231;

    // 0x18102c4f4: mov rdi, rax
    rdi = v17506;

    // 0x18102c4fe: mov rcx, rdi
    rcx = v17519;

    // 0x18102c505: mov rdx, rdi
    rdx = v17519;

    // 0x18102c519: mov r9, rax
    r9 = v17506;

    // 0x18102c523: mov rcx, r9
    rcx = v17559;

    // 0x18102c52a: mov r10, r9
    r10 = v17559;

    // 0x18102c53e: mov rbx, rax
    rbx = v17506;

    // 0x18102c548: mov rcx, rbx
    rcx = v17599;

    // 0x18102c54f: mov r14, rbx
    r14 = v17599;

    // 0x18102c556: shr r14, cl
    r14 = v17614;

    // 0x18102c56a: mov rcx, rax
    rcx = v17637;

    // 0x18102c571: mov r13, rax
    r13 = v17637;

    // 0x18102c5e0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v17089;

    // 0x18102c5f1: mov rax, r12
    rax = v15076;

    // 0x18102c5ff: mov rcx, qword ptr [rbp - 8]
    rcx = v15096;

    // 0x18102c603: mov rsi, rcx
    rsi = v17842;

    // 0x18102c60f: mov r9, qword ptr [rbp - 0xb8]
    r9 = v15109;

    // 0x18102c616: mov rax, r9
    rax = v17862;

    // 0x18102c624: mov r8, qword ptr [rbp - 0xc0]
    r8 = v15074;

    // 0x18102c62b: mov rdi, r8
    rdi = v17884;

    // 0x18102c638: mov rax, r12
    rax = v15076;

    // 0x18102c646: mov rax, rcx
    rax = v17842;

    // 0x18102c649: mov r10, rcx
    r10 = v17842;

    // 0x18102c655: mov rdx, r9
    rdx = v17862;

    // 0x18102c658: mov r14, r9
    r14 = v17862;

    // 0x18102c666: mov rdx, r8
    rdx = v17884;

    // 0x18102c669: mov r11, r8
    r11 = v17884;

    // 0x18102c69b: mov r9, r12
    r9 = v15076;

    // 0x18102c6a9: mov r9, r10
    r9 = v17933;

    // 0x18102c6b0: mov r10, r14
    r10 = v17953;

    // 0x18102c6be: mov r10, r11
    r10 = v17975;

    // 0x18102c70a: mov rsi, rax
    rsi = v18238;

    // 0x18102c70d: xor rsi, rdx
    rsi = v18240;

    // 0x18102c714: mov rcx, rsi
    rcx = v18251;

    // 0x18102c71b: mov rdi, rsi
    rdi = v18251;

    // 0x18102c72f: mov r10, rax
    r10 = v18238;

    // 0x18102c732: xor r10, r9
    r10 = v18280;

    // 0x18102c739: mov rcx, r10
    rcx = v18291;

    // 0x18102c740: mov r8, r10
    r8 = v18291;

    // 0x18102c754: mov rbx, rax
    rbx = v18238;

    // 0x18102c757: xor rbx, r11
    rbx = v18320;

    // 0x18102c75e: mov rcx, rbx
    rcx = v18331;

    // 0x18102c765: mov r14, rbx
    r14 = v18331;

    // 0x18102c779: xor rax, r15
    rax = v18360;

    // 0x18102c780: mov rcx, rax
    rcx = v18369;

    // 0x18102c787: mov r13, rax
    r13 = v18369;

    // 0x18102c7c6: or rdx, rcx
    rdx = v18429;

    // 0x18102c7e0: or rax, rdx
    rax = v18463;

    // 0x18102c7fc: mov r9, qword ptr [rbp - 0xb8]
    r9 = v15109;

    // 0x18102c803: mov rax, r9
    rax = v18551;

    // 0x18102c811: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v15074;

    // 0x18102c818: mov rcx, rdx
    rcx = v18573;

    // 0x18102c825: mov rax, r12
    rax = v15076;

    // 0x18102c833: mov rdi, qword ptr [rbp - 8]
    rdi = v15096;

    // 0x18102c837: mov r8, rdi
    r8 = v18613;

    // 0x18102c844: mov rax, r9
    rax = v18551;

    // 0x18102c847: mov r11, r9
    r11 = v18551;

    // 0x18102c855: mov rax, rdx
    rax = v18573;

    // 0x18102c858: mov r10, rdx
    r10 = v18573;

    // 0x18102c864: mov rdx, r12
    rdx = v15076;

    // 0x18102c872: mov rdx, rdi
    rdx = v18613;

    // 0x18102c875: mov r14, rdi
    r14 = v18613;

    // 0x18102c8a8: mov rcx, r11
    rcx = v18642;

    // 0x18102c8b6: mov rcx, r10
    rcx = v18664;

    // 0x18102c8bd: mov r10, r12
    r10 = v15076;

    // 0x18102c8cb: mov r10, r14
    r10 = v18704;

    // 0x18102c913: mov rsi, rax
    rsi = v18957;

    // 0x18102c916: xor rsi, rdx
    rsi = v18959;

    // 0x18102c91d: mov rcx, rsi
    rcx = v18970;

    // 0x18102c924: mov rdi, rsi
    rdi = v18970;

    // 0x18102c938: mov r10, rax
    r10 = v18957;

    // 0x18102c93b: xor r10, r9
    r10 = v18999;

    // 0x18102c942: mov rcx, r10
    rcx = v19010;

    // 0x18102c949: mov r8, r10
    r8 = v19010;

    // 0x18102c95d: mov rbx, rax
    rbx = v18957;

    // 0x18102c960: xor rbx, r11
    rbx = v19039;

    // 0x18102c967: mov rcx, rbx
    rcx = v19050;

    // 0x18102c96e: mov r14, rbx
    r14 = v19050;

    // 0x18102c982: xor rax, r15
    rax = v19079;

    // 0x18102c989: mov rcx, rax
    rcx = v19088;

    // 0x18102c990: mov r13, rax
    r13 = v19088;

    // 0x18102c9e6: or rax, rdx
    rax = v19175;

    // 0x18102c9eb: or rax, rcx
    rax = v19148;

    // 0x18102ca0a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v18527;

    // 0x18102ca18: mov rax, r12
    rax = v15076;

    // 0x18102ca26: mov rcx, qword ptr [rbp - 8]
    rcx = v15096;

    // 0x18102ca2a: mov rsi, rcx
    rsi = v19309;

    // 0x18102ca36: mov r9, qword ptr [rbp - 0xb8]
    r9 = v15109;

    // 0x18102ca3d: mov rax, r9
    rax = v19329;

    // 0x18102ca4b: mov r8, qword ptr [rbp - 0xc0]
    r8 = v15074;

    // 0x18102ca52: mov rdi, r8
    rdi = v19351;

    // 0x18102ca5f: mov rax, r12
    rax = v15076;

    // 0x18102ca6d: mov rax, rcx
    rax = v19309;

    // 0x18102ca70: mov r10, rcx
    r10 = v19309;

    // 0x18102ca7c: mov rdx, r9
    rdx = v19329;

    // 0x18102ca7f: mov r14, r9
    r14 = v19329;

    // 0x18102ca8d: mov rdx, r8
    rdx = v19351;

    // 0x18102ca90: mov r11, r8
    r11 = v19351;

    // 0x18102cac2: mov r9, r12
    r9 = v15076;

    // 0x18102cad0: mov r9, r10
    r9 = v19400;

    // 0x18102cad7: mov r10, r14
    r10 = v19420;

    // 0x18102cae5: mov r10, r11
    r10 = v19442;

    // 0x18102cb31: mov rdi, rax
    rdi = v19705;

    // 0x18102cb34: xor rdi, rsi
    rdi = v19707;

    // 0x18102cb3b: mov rcx, rdi
    rcx = v19718;

    // 0x18102cb42: mov rdx, rdi
    rdx = v19718;

    // 0x18102cb56: mov r9, rax
    r9 = v19705;

    // 0x18102cb59: xor r9, r8
    r9 = v19747;

    // 0x18102cb60: mov rcx, r9
    rcx = v19758;

    // 0x18102cb67: mov r10, r9
    r10 = v19758;

    // 0x18102cb6e: shr r10, cl
    r10 = v19773;

    // 0x18102cb7b: mov rbx, rax
    rbx = v19705;

    // 0x18102cb7e: xor rbx, r11
    rbx = v19787;

    // 0x18102cb85: mov rcx, rbx
    rcx = v19798;

    // 0x18102cb8c: mov r14, rbx
    r14 = v19798;

    // 0x18102cb93: shr r14, cl
    r14 = v19813;

    // 0x18102cba0: xor rax, r15
    rax = v19827;

    // 0x18102cba7: mov rcx, rax
    rcx = v19836;

    // 0x18102cbae: mov r13, rax
    r13 = v19836;

    // 0x18102cbed: or rsi, rcx
    rsi = v19896;

    // 0x18102cc07: or rax, rsi
    rax = v19930;

    // 0x18102cc29: mov rdx, qword ptr [rbp - 0x18]
    rdx = v19271;

    // 0x18102cc33: mov r14, rdx
    r14 = v20012;

    // 0x18102cc36: mov rdx, qword ptr [rbp - 8]
    rdx = v15096;

    // 0x18102cc3a: mov rcx, rdx
    rcx = v20021;

    // 0x18102cc49: mov rcx, r12
    rcx = v15076;

    // 0x18102cc57: mov rsi, rdx
    rsi = v20021;

    // 0x18102cc5a: mov r15, rdx
    r15 = v20021;

    // 0x18102cc61: mov r8, qword ptr [rbp - 0xb8]
    r8 = v15109;

    // 0x18102cc68: mov rcx, r8
    rcx = v20079;

    // 0x18102cc76: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v15074;

    // 0x18102cc7d: mov rcx, rdi
    rcx = v20101;

    // 0x18102cc8c: mov rdx, r12
    rdx = v15076;

    // 0x18102cc9a: mov rdx, r8
    rdx = v20079;

    // 0x18102cca2: mov r10, rdi
    r10 = v20101;

    // 0x18102cca5: mov rdi, r8
    rdi = v20079;

    // 0x18102cca8: mov r9, r8
    r9 = v20079;

    // 0x18102cce1: mov rsi, r12
    rsi = v15076;

    // 0x18102ccf3: mov rsi, r9
    rsi = v20168;

    // 0x18102ccf6: mov r11, r9
    r11 = v20168;

    // 0x18102cd04: mov rsi, r10
    rsi = v20164;

    // 0x18102cd4c: mov rdi, rax
    rdi = v20447;

    // 0x18102cd4f: xor rdi, r10
    rdi = v20449;

    // 0x18102cd56: mov rcx, rdi
    rcx = v20460;

    // 0x18102cd5d: mov rsi, rdi
    rsi = v20460;

    // 0x18102cd71: mov r9, rax
    r9 = v20447;

    // 0x18102cd74: xor r9, r8
    r9 = v20489;

    // 0x18102cd7b: mov rcx, r9
    rcx = v20500;

    // 0x18102cd82: mov rdx, r9
    rdx = v20500;

    // 0x18102cdb4: mov rdi, rax
    rdi = v20447;

    // 0x18102cdbd: xor rdi, rsi
    rdi = v20568;

    // 0x18102cdc4: mov rcx, rdi
    rcx = v20585;

    // 0x18102cdcb: mov r8, rdi
    r8 = v20585;

    // 0x18102cdfe: xor rax, rsi
    rax = v20642;

    // 0x18102ce05: mov rcx, rax
    rcx = v20657;

    // 0x18102ce0c: mov rdi, rax
    rdi = v20657;

    // 0x18102cef9: mov rdi, rax
    rdi = v21039;

    // 0x18102cefc: xor rdi, rsi
    rdi = v21041;

    // 0x18102cf03: mov rcx, rdi
    rcx = v21052;

    // 0x18102cf0a: mov rdx, rdi
    rdx = v21052;

    // 0x18102cf1e: mov r9, rax
    r9 = v21039;

    // 0x18102cf21: xor r9, r8
    r9 = v21081;

    // 0x18102cf28: mov rcx, r9
    rcx = v21092;

    // 0x18102cf2f: mov r10, r9
    r10 = v21092;

    // 0x18102cf43: mov rbx, rax
    rbx = v21039;

    // 0x18102cf46: xor rbx, r11
    rbx = v21121;

    // 0x18102cf4d: mov rcx, rbx
    rcx = v21132;

    // 0x18102cf54: mov r14, rbx
    r14 = v21132;

    // 0x18102cf68: xor rax, r15
    rax = v21161;

    // 0x18102cf6f: mov rcx, rax
    rcx = v21170;

    // 0x18102cf76: mov r12, rax
    r12 = v21170;

    // 0x18102cfb5: or rsi, rcx
    rsi = v21230;

    // 0x18102cfcf: or rax, rsi
    rax = v21264;

    // 0x18102d011: mov rdi, qword ptr [rbp - 0x2f8]
    rdi = v15815;

    // 0x18102d089: mov rdi, rax
    rdi = v21586;

    // 0x18102d08c: xor rdi, rsi
    rdi = v21588;

    // 0x18102d093: mov rcx, rdi
    rcx = v21599;

    // 0x18102d09a: mov rdx, rdi
    rdx = v21599;

    // 0x18102d0ae: mov r9, rax
    r9 = v21586;

    // 0x18102d0b1: xor r9, r8
    r9 = v21628;

    // 0x18102d0b8: mov rcx, r9
    rcx = v21639;

    // 0x18102d0bf: mov r10, r9
    r10 = v21639;

    // 0x18102d0f1: mov rdi, rax
    rdi = v21586;

    // 0x18102d0fa: xor rdi, rsi
    rdi = v21707;

    // 0x18102d101: mov rcx, rdi
    rcx = v21724;

    // 0x18102d108: mov r8, rdi
    r8 = v21724;

    // 0x18102d13b: xor rax, r8
    rax = v21781;

    // 0x18102d142: mov rcx, rax
    rcx = v21796;

    // 0x18102d149: mov rsi, rax
    rsi = v21796;

    // 0x18102d153: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v13159;

    // 0x18102d192: mov rdx, qword ptr [rbp - 0x30]
    rdx = v14554;

    // 0x18102d1b8: mov r11, r9
    r11 = v21901;

    // 0x18102d23f: mov r8, rsi
    r8 = v22165;

    // 0x18102d242: xor r8, rdi
    r8 = v22167;

    // 0x18102d249: mov rcx, r8
    rcx = v22178;

    // 0x18102d250: mov r9, r8
    r9 = v22178;

    // 0x18102d264: mov r10, rsi
    r10 = v22165;

    // 0x18102d267: xor r10, r13
    r10 = v22207;

    // 0x18102d26e: mov rcx, r10
    rcx = v22218;

    // 0x18102d275: mov rax, r10
    rax = v22218;

    // 0x18102d289: mov rbx, rsi
    rbx = v22165;

    // 0x18102d28c: xor rbx, r11
    rbx = v22247;

    // 0x18102d293: mov rcx, rbx
    rcx = v22258;

    // 0x18102d29a: mov r14, rbx
    r14 = v22258;

    // 0x18102d2ae: xor rsi, r15
    rsi = v22287;

    // 0x18102d2b5: mov rcx, rsi
    rcx = v22296;

    // 0x18102d2bc: mov r12, rsi
    r12 = v22296;

    // 0x18102d312: or rax, rcx
    rax = v22356;

    // 0x18102d315: or rax, rdi
    rax = v22383;

    // 0x18102d318: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x18102d34d: mov r10, qword ptr [rbp - 0x10]
    r10 = v21901;

    // 0x18102d36c: mov r14, r10
    r14 = v22505;

    // 0x18102d3f0: mov rax, r14
    rax = v22763;

    // 0x18102d3f3: xor rax, rcx
    rax = v22765;

    // 0x18102d3fa: mov rcx, rax
    rcx = v22776;

    // 0x18102d401: mov r10, rax
    r10 = v22776;

    // 0x18102d415: mov r8, r14
    r8 = v22763;

    // 0x18102d418: xor r8, r11
    r8 = v22805;

    // 0x18102d41f: mov rcx, r8
    rcx = v22816;

    // 0x18102d426: mov r15, r8
    r15 = v22816;

    // 0x18102d43a: mov r13, r14
    r13 = v22763;

    // 0x18102d43d: xor r13, rdi
    r13 = v22845;

    // 0x18102d440: imul r13, rdi
    r13 = 0xb2bc0667bc4eefa9;

    // 0x18102d444: mov rcx, r13
    rcx = v22856;

    // 0x18102d44b: mov r12, r13
    r12 = v22856;

    // 0x18102d45f: xor r14, rsi
    r14 = v22885;

    // 0x18102d466: mov rcx, r14
    rcx = v22894;

    // 0x18102d46d: mov r9, r14
    r9 = v22894;

    // 0x18102d4d0: or rsi, rax
    rsi = v22958;

    // 0x18102d4d3: or rsi, rcx
    rsi = v22985;

    // 0x18102d4ea: mov r12, rbx
    r12 = v23055;

    // 0x18102d4ed: mov r14, qword ptr [rbp - 0xa8]
    r14 = v22474;

    // 0x18102d4f4: mov rax, r14
    rax = v23065;

    // 0x18102d502: mov rcx, qword ptr [rbp - 0x10]
    rcx = v21901;

    // 0x18102d519: mov r15, rcx
    r15 = v23087;

    // 0x18102d5a2: mov r9, rdi
    r9 = v23369;

    // 0x18102d5a5: xor r9, r8
    r9 = v23371;

    // 0x18102d5ac: mov rcx, r9
    rcx = v23382;

    // 0x18102d5b3: mov rsi, r9
    rsi = v23382;

    // 0x18102d5ba: shr rsi, cl
    rsi = v23397;

    // 0x18102d5c7: mov r11, rdi
    r11 = v23369;

    // 0x18102d5ca: xor r11, r10
    r11 = v23411;

    // 0x18102d5cd: imul r11, r10
    r11 = 0xdd813423bb5c87a9;

    // 0x18102d5d1: mov rcx, r11
    rcx = v23422;

    // 0x18102d5d8: mov rax, r11
    rax = v23422;

    // 0x18102d60a: mov r8, rdi
    r8 = v23369;

    // 0x18102d60d: sete r10b
    r10 = 0xa9a67263b74aae01;

    // 0x18102d615: xor r8, rsi
    r8 = v23490;

    // 0x18102d61c: mov rcx, r8
    rcx = v23507;

    // 0x18102d623: mov r9, r8
    r9 = v23507;

    // 0x18102d634: xor r9, rax
    r9 = 0xa88baa6868187cbb;

    // 0x18102d644: movabs rsi, 0xcdc5976b8d192e2b
    rsi = 0xcdc5976b8d192e2b;

    // 0x18102d64e: sete bl
    rbx = 0xffffff01;

    // 0x18102d654: xor rdi, rsi
    rdi = v23564;

    // 0x18102d657: imul rdi, rsi
    rdi = 0xe17611476ab97b39;

    // 0x18102d65b: mov rcx, rdi
    rcx = v23579;

    // 0x18102d65e: shr rcx, 0x3c
    rcx = 0xe;

    // 0x18102d662: mov r8, rdi
    r8 = v23579;

    // 0x18102d673: xor r8, rax
    r8 = 0x45373a8b432b252b;

    // 0x18102d676: mov eax, ebx
    rax = 0xffffff01;

    // 0x1803f1a2e: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x1a;
    *(uint64_t*)0x7fff001fee38 = 0x1803f1a33;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t67;
    *(uint8_t*)0x7fff001fee4e = t68;
    *(uint8_t*)0x7fff001fee4d = t69;
    *(uint8_t*)0x7fff001fee4c = t70;
    *(uint8_t*)0x7fff001fee4b = t71;
    *(uint8_t*)0x7fff001fee4a = t72;
    *(uint8_t*)0x7fff001fee49 = t73;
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
    *(uint8_t*)0x7fff001fee7f = t74;
    *(uint8_t*)0x7fff001fee7e = t75;
    *(uint8_t*)0x7fff001fee7d = t76;
    *(uint8_t*)0x7fff001fee7c = t77;
    *(uint8_t*)0x7fff001fee7b = t78;
    *(uint8_t*)0x7fff001fee7a = t79;
    *(uint8_t*)0x7fff001fee79 = t80;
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
    *(uint8_t*)0x7fff001fee27 = t81;
    *(uint8_t*)0x7fff001fee26 = t82;
    *(uint8_t*)0x7fff001fee25 = t83;
    *(uint8_t*)0x7fff001fee24 = t84;
    *(uint8_t*)0x7fff001fee23 = t85;
    *(uint8_t*)0x7fff001fee22 = t86;
    *(uint8_t*)0x7fff001fee21 = t87;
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
    *(uint8_t*)0x7fff001feebf = t88;
    *(uint8_t*)0x7fff001feebe = t89;
    *(uint8_t*)0x7fff001feebd = t90;
    *(uint8_t*)0x7fff001feebc = t91;
    *(uint8_t*)0x7fff001feebb = t92;
    *(uint8_t*)0x7fff001feeba = t93;
    *(uint8_t*)0x7fff001feeb9 = t94;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t95;
    *(uint8_t*)0x7fff001feec6 = t96;
    *(uint8_t*)0x7fff001feec5 = t97;
    *(uint8_t*)0x7fff001feec4 = t98;
    *(uint8_t*)0x7fff001feec3 = t99;
    *(uint8_t*)0x7fff001feec2 = t100;
    *(uint8_t*)0x7fff001feec1 = t101;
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
    *(uint8_t*)0x7fff001feee7 = t102;
    *(uint8_t*)0x7fff001feee6 = t103;
    *(uint8_t*)0x7fff001feee5 = t104;
    *(uint8_t*)0x7fff001feee4 = t105;
    *(uint8_t*)0x7fff001feee3 = t106;
    *(uint8_t*)0x7fff001feee2 = t107;
    *(uint8_t*)0x7fff001feee1 = t108;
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
    *(uint8_t*)0x7fff001feeff = t109;
    *(uint8_t*)0x7fff001feefe = t110;
    *(uint8_t*)0x7fff001feefd = t111;
    *(uint8_t*)0x7fff001feefc = t112;
    *(uint8_t*)0x7fff001feefb = t113;
    *(uint8_t*)0x7fff001feefa = t114;
    *(uint8_t*)0x7fff001feef9 = t115;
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
    *(uint8_t*)0x7fff001fef0f = t116;
    *(uint8_t*)0x7fff001fef0e = t117;
    *(uint8_t*)0x7fff001fef0d = t118;
    *(uint8_t*)0x7fff001fef0c = t119;
    *(uint8_t*)0x7fff001fef0b = t120;
    *(uint8_t*)0x7fff001fef0a = t121;
    *(uint8_t*)0x7fff001fef09 = t122;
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
    *(uint8_t*)0x7fff001fef37 = t123;
    *(uint8_t*)0x7fff001fef36 = t124;
    *(uint8_t*)0x7fff001fef35 = t125;
    *(uint8_t*)0x7fff001fef34 = t126;
    *(uint8_t*)0x7fff001fef33 = t127;
    *(uint8_t*)0x7fff001fef32 = t128;
    *(uint8_t*)0x7fff001fef31 = t129;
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
    *(uint8_t*)0x7fff001fef67 = t130;
    *(uint8_t*)0x7fff001fef66 = t131;
    *(uint8_t*)0x7fff001fef65 = t132;
    *(uint8_t*)0x7fff001fef64 = t133;
    *(uint8_t*)0x7fff001fef63 = t134;
    *(uint8_t*)0x7fff001fef62 = t135;
    *(uint8_t*)0x7fff001fef61 = t136;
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
    *(uint8_t*)0x7fff001fef7f = t137;
    *(uint8_t*)0x7fff001fef7e = t138;
    *(uint8_t*)0x7fff001fef7d = t139;
    *(uint8_t*)0x7fff001fef7c = t140;
    *(uint8_t*)0x7fff001fef7b = t141;
    *(uint8_t*)0x7fff001fef7a = t142;
    *(uint8_t*)0x7fff001fef79 = t143;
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
    *(uint8_t*)0x7fff001fefbf = t144;
    *(uint8_t*)0x7fff001fefbe = t145;
    *(uint8_t*)0x7fff001fefbd = t146;
    *(uint8_t*)0x7fff001fefbc = t147;
    *(uint8_t*)0x7fff001fefbb = t148;
    *(uint8_t*)0x7fff001fefba = t149;
    *(uint8_t*)0x7fff001fefb9 = t150;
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

    // 0x1803f1a3d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18132c656: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xd6;
    *(uint8_t*)0x7fff001fee46 = 0x3d;
    *(uint8_t*)0x7fff001fee45 = 0xef;
    *(uint8_t*)0x7fff001fee44 = 0x17;
    *(uint8_t*)0x7fff001fee43 = 0xeb;
    *(uint8_t*)0x7fff001fee42 = 0xc8;
    *(uint8_t*)0x7fff001fee41 = 0x8c;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18132c664: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x13;
    *(uint8_t*)0x7fff001fefde = 0x51;
    *(uint8_t*)0x7fff001fefdd = 0x38;
    *(uint8_t*)0x7fff001fefdc = 0x33;
    *(uint8_t*)0x7fff001fefdb = 0x99;
    *(uint8_t*)0x7fff001fefda = 0xdc;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18132c679: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xa0;
    *(uint8_t*)0x7fff001fefe6 = 0x1e;
    *(uint8_t*)0x7fff001fefe5 = 0x8a;
    *(uint8_t*)0x7fff001fefe4 = 0xad;
    *(uint8_t*)0x7fff001fefe3 = 0xeb;
    *(uint8_t*)0x7fff001fefe2 = 0xbd;
    *(uint8_t*)0x7fff001fefe1 = 0xf9;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x181029b57: push rbp
    *(uint8_t*)0x7fff001fee37 = t144;
    *(uint8_t*)0x7fff001fee36 = t145;
    *(uint8_t*)0x7fff001fee35 = t146;
    *(uint8_t*)0x7fff001fee34 = t147;
    *(uint8_t*)0x7fff001fee33 = t148;
    *(uint8_t*)0x7fff001fee32 = t149;
    *(uint8_t*)0x7fff001fee31 = t150;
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
    *(uint8_t*)0x7fff001fec97 = t151;
    *(uint8_t*)0x7fff001fec96 = t152;
    *(uint8_t*)0x7fff001fec95 = t153;
    *(uint8_t*)0x7fff001fec94 = t154;
    *(uint8_t*)0x7fff001fec93 = t155;
    *(uint8_t*)0x7fff001fec92 = t156;
    *(uint8_t*)0x7fff001fec91 = t157;
    *(uint64_t*)0x7fff001fec90 = v2818;

    // 0x181029b7e: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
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
    *(uint8_t*)0x7fff001fec77 = t158;
    *(uint8_t*)0x7fff001fec76 = t159;
    *(uint8_t*)0x7fff001fec75 = t160;
    *(uint8_t*)0x7fff001fec74 = t161;
    *(uint8_t*)0x7fff001fec73 = t162;
    *(uint8_t*)0x7fff001fec72 = t163;
    *(uint8_t*)0x7fff001fec71 = t164;
    *(uint64_t*)0x7fff001fec70 = v2857;

    // 0x181029bb7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf083b9d1e9c351cc;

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
    *(uint8_t*)0x7fff001feb1f = t165;
    *(uint8_t*)0x7fff001feb1e = t166;
    *(uint8_t*)0x7fff001feb1d = t167;
    *(uint8_t*)0x7fff001feb1c = t168;
    *(uint8_t*)0x7fff001feb1b = t169;
    *(uint8_t*)0x7fff001feb1a = t170;
    *(uint8_t*)0x7fff001feb19 = t171;
    *(uint64_t*)0x7fff001feb18 = v2956;

    // 0x181029c14: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2973;

    // 0x181029c23: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t172;
    *(uint8_t*)0x7fff001fed1e = t173;
    *(uint8_t*)0x7fff001fed1d = t174;
    *(uint8_t*)0x7fff001fed1c = t175;
    *(uint8_t*)0x7fff001fed1b = t176;
    *(uint8_t*)0x7fff001fed1a = t177;
    *(uint8_t*)0x7fff001fed19 = t178;
    *(uint64_t*)0x7fff001fed18 = v2986;

    // 0x181029c32: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v2999;

    // 0x181029c41: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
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
    *(uint8_t*)0x7fff001fecff = 0x13;
    *(uint8_t*)0x7fff001fecfe = 0x51;
    *(uint8_t*)0x7fff001fecfd = 0x38;
    *(uint8_t*)0x7fff001fecfc = 0x33;
    *(uint8_t*)0x7fff001fecfb = 0x99;
    *(uint8_t*)0x7fff001fecfa = 0xdc;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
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
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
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
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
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
    *(uint8_t*)0x7fff001fecef = 0xa0;
    *(uint8_t*)0x7fff001fecee = 0x1e;
    *(uint8_t*)0x7fff001feced = 0x8a;
    *(uint8_t*)0x7fff001fecec = 0xad;
    *(uint8_t*)0x7fff001feceb = 0xeb;
    *(uint8_t*)0x7fff001fecea = 0xbd;
    *(uint8_t*)0x7fff001fece9 = 0xf9;
    *(uint64_t*)0x7fff001fece8 = v2872;

    // 0x181029e10: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3545;

    // 0x181029e1e: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3565;

    // 0x181029e5a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3636;

    // 0x181029ea5: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0xbe;
    *(uint8_t*)0x7fff001febae = 0xb8;
    *(uint8_t*)0x7fff001febad = 0xa0;
    *(uint8_t*)0x7fff001febac = 0x7f;
    *(uint8_t*)0x7fff001febab = 0x78;
    *(uint8_t*)0x7fff001febaa = 0x1e;
    *(uint8_t*)0x7fff001feba9 = 0x5b;
    *(uint64_t*)0x7fff001feba8 = v3726;

    // 0x181029eb9: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x4f;
    *(uint8_t*)0x7fff001fec9e = 0x25;
    *(uint8_t*)0x7fff001fec9d = 0x4c;
    *(uint8_t*)0x7fff001fec9c = 0x7c;
    *(uint8_t*)0x7fff001fec9b = 0xd8;
    *(uint8_t*)0x7fff001fec9a = 0x3c;
    *(uint8_t*)0x7fff001fec99 = 0x15;
    *(uint64_t*)0x7fff001fec98 = v3747;

    // 0x181029ec3: mov qword ptr [rbp - 0x310], r14
    *(uint8_t*)0x7fff001feb27 = t179;
    *(uint8_t*)0x7fff001feb26 = t180;
    *(uint8_t*)0x7fff001feb25 = t181;
    *(uint8_t*)0x7fff001feb24 = t182;
    *(uint8_t*)0x7fff001feb23 = t183;
    *(uint8_t*)0x7fff001feb22 = t184;
    *(uint8_t*)0x7fff001feb21 = t185;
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
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3807;

    // 0x181029ef4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181029efa: mov byte ptr [rbp - 0x278], bl
    *(uint8_t*)0x7fff001febb8 = 0x1;

    // 0x181029f10: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3596;

    // 0x181029f3c: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v3825;

    // 0x181029f4d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181029f54: mov byte ptr [rbp - 0x280], r10b
    *(uint8_t*)0x7fff001febb0 = 0x1;

    // 0x181029f99: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181029f9f: mov byte ptr [rbp - 0x270], bl
    *(uint8_t*)0x7fff001febc0 = 0x1;

    // 0x181029fac: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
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
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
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
    *(bytes<0>*)<sym> = 0x7;

    // 0x18102a044: mov qword ptr [rbp - 0x228], r8
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v4286;

    // 0x18102a04b: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x7;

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
    *(bytes<0>*)<sym> = 0x5;

    // 0x18102a0a1: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102a0ab: test cl, cl
    *(bytes<0>*)<sym> = 0x3;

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
    *(bytes<0>*)<sym> = 0x7;

    // 0x18102a129: test bl, bl
    *(bytes<0>*)<sym> = 0x7;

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
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102a17d: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x5;

    // 0x18102a187: test cl, cl
    *(bytes<0>*)<sym> = 0x5;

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
    *(bytes<0>*)<sym> = 0x2;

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
    *(bytes<0>*)<sym> = 0x6;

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
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102a26f: test r9b, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x18102a27c: test r11b, 7
    *(bytes<0>*)<sym> = 0x5;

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
    *(bytes<0>*)<sym> = 0x7;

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
    *(bytes<0>*)<sym> = 0x5;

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
    *(bytes<0>*)<sym> = 0xdd6a1e77548563c5;

    // 0x18102a465: mov dword ptr [rbp - 0x100], edi
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x18102a475: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v5690;

    // 0x18102a4a0: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v5775;

    // 0x18102a4b6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb18b8a5cf8c47239;

    // 0x18102a4bf: mov dword ptr [rbp - 0xfc], edi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x18102a4fe: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x64153de749727339;

    // 0x18102a509: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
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
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v6402;

    // 0x18102a618: mov dword ptr [rbp - 0x344], edx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint32_t*)0x7fff001feaec = 0x0;

    // 0x18102a61e: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102a624: test r10b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102a63c: mov dword ptr [rbp - 0x340], r11d
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x18102a660: test dil, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102a672: cmp bl, cl
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102a677: test r9b, 7
    *(bytes<0>*)<sym> = 0x5;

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

    // 0x18102a6ea: mov byte ptr [rbp - 0xf4], dil
    *(uint8_t*)0x7fff001fed3c = 0x0;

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
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7116;

    // 0x18102a7ce: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7143;

    // 0x18102a7e4: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7180;

    // 0x18102a7f8: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7209;

    // 0x18102a7ff: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a809: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x18102a80f: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102a823: mov dword ptr [rbp - 0xe8], r11d
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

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
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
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
    *(bytes<0>*)<sym> = 0xf9;

    // 0x18102a8f9: test sil, 7
    *(bytes<0>*)<sym> = 0x7;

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
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102a94c: cmp bl, cl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x18102a951: test sil, 7
    *(bytes<0>*)<sym> = 0x3;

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

    // 0x18102abe2: mov byte ptr [rbp - 0x240], bl
    *(uint8_t*)0x7fff001febf0 = 0x0;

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
    *(bytes<0>*)<sym> = 0x2c84c313841b39f;

    // 0x18102ace3: mov dword ptr [rbp - 0x364], ecx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint32_t*)0x7fff001feacc = 0x0;

    // 0x18102ad1e: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x66;
    *(uint8_t*)0x7fff001fed56 = 0x40;
    *(uint8_t*)0x7fff001fed55 = 0xd;
    *(uint8_t*)0x7fff001fed54 = 0x78;
    *(uint64_t*)0x7fff001fed50 = v9127;

    // 0x18102ad31: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x9b38b4eefbf3d3f2;

    // 0x18102ad39: mov dword ptr [rbp - 0x360], ecx
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint8_t*)0x7fff001fead0 = 0x0;
    *(uint32_t*)0x7fff001fead0 = 0x0;

    // 0x18102ad78: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x94cf355f69522590;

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
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x18102ae70: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ae77: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ae7d: mov qword ptr [rbp - 0x258], rdi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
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

    // 0x18102b006: mov byte ptr [rbp - 0x238], cl
    *(uint8_t*)0x7fff001febf8 = 0x0;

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
    *(bytes<0>*)<sym> = 0xfc;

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
    *(bytes<0>*)<sym> = 0xfd;

    // 0x18102b11e: test cl, 7
    *(bytes<0>*)<sym> = 0x3;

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
    *(bytes<0>*)<sym> = 0x2;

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
    *(bytes<0>*)<sym> = 0xfe;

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
    *(bytes<0>*)<sym> = 0x5;

    // 0x18102b3a8: cmp cl, al
    *(bytes<0>*)<sym> = 0xfb;

    // 0x18102b3ad: test r8b, 7
    *(bytes<0>*)<sym> = 0x5;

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
    *(bytes<0>*)<sym> = 0x33560e3b814eb4f8;

    // 0x18102b451: mov dword ptr [rbp - 0x350], ecx
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint8_t*)0x7fff001feae0 = 0x0;
    *(uint32_t*)0x7fff001feae0 = 0x0;

    // 0x18102b486: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v12104;

    // 0x18102b499: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x36a462543a6f03fc;

    // 0x18102b4a2: mov dword ptr [rbp - 0x34c], ecx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint32_t*)0x7fff001feae4 = 0x0;

    // 0x18102b4eb: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb18b27a2ef89058b;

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
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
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
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13127;

    // 0x18102b7c1: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v13144;

    // 0x18102b7c9: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v13159;

    // 0x18102b813: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2c5e22b98571117;

    // 0x18102b821: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v13262;

    // 0x18102b839: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8a136da2baf8f10;

    // 0x18102b933: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v13568;

    // 0x18102b97a: and ecx, r13d
    *(bytes<0>*)<sym> = t186;

    // 0x18102b97d: mov qword ptr [rbp - 0x3b8], rcx
    *(uint8_t*)0x7fff001fea7f = t187;
    *(uint8_t*)0x7fff001fea7e = t188;
    *(uint8_t*)0x7fff001fea7d = t189;
    *(uint8_t*)0x7fff001fea7c = t190;
    *(uint8_t*)0x7fff001fea7b = t191;
    *(uint8_t*)0x7fff001fea7a = t192;
    *(uint8_t*)0x7fff001fea79 = t193;
    *(uint64_t*)0x7fff001fea78 = v13657;

    // 0x18102b98e: mov qword ptr [rbp - 0x5f0], rbx
    *(uint8_t*)0x7fff001fe847 = t194;
    *(uint8_t*)0x7fff001fe846 = t195;
    *(uint8_t*)0x7fff001fe845 = t196;
    *(uint8_t*)0x7fff001fe844 = t197;
    *(uint8_t*)0x7fff001fe843 = t198;
    *(uint8_t*)0x7fff001fe842 = t199;
    *(uint8_t*)0x7fff001fe841 = t200;
    *(uint64_t*)0x7fff001fe840 = v13686;

    // 0x18102b9b9: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf3478d42abfbda42;

    // 0x18102ba76: mov r13d, ebx
    *(bytes<0>*)<sym> = t201;

    // 0x18102ba90: mov qword ptr [rbp - 0x5b8], r8
    *(uint8_t*)0x7fff001fe87f = 0x0;
    *(uint8_t*)0x7fff001fe87e = 0x0;
    *(uint8_t*)0x7fff001fe87d = 0x0;
    *(uint8_t*)0x7fff001fe87c = 0x0;
    *(uint8_t*)0x7fff001fe87b = 0x0;
    *(uint8_t*)0x7fff001fe87a = 0x0;
    *(uint8_t*)0x7fff001fe879 = 0x0;
    *(uint64_t*)0x7fff001fe878 = v13977;

    // 0x18102ba9b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13990;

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
    *(uint128_t*)0x7fff001fea00 = 0x619c5691;

    // 0x18102baee: mov dword ptr [rcx + rsi], r11d
    *(uint8_t*)0x7fff001fea03 = 0x3e;
    *(uint8_t*)0x7fff001fea02 = 0x61;
    *(uint8_t*)0x7fff001fea01 = 0xd2;
    *(uint32_t*)0x7fff001fea00 = 0x3e61d22d;

    // 0x18102bb09: cmp r9, rax
    *(bytes<0>*)<sym> = 0x841c8ef3e01e93a5;

    // 0x18102bb25: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v14137;

    // 0x18102bbf5: mov qword ptr [rbp - 0x5e8], r8
    *(uint8_t*)0x7fff001fe84f = 0x46;
    *(uint8_t*)0x7fff001fe84e = 0x99;
    *(uint8_t*)0x7fff001fe84d = 0xde;
    *(uint8_t*)0x7fff001fe84c = 0xc4;
    *(uint8_t*)0x7fff001fe84b = 0xd8;
    *(uint8_t*)0x7fff001fe84a = 0x93;
    *(uint8_t*)0x7fff001fe849 = 0x7c;
    *(uint64_t*)0x7fff001fe848 = v14368;

    // 0x18102bc9c: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v14567;

    // 0x18102bd15: mov qword ptr [rbp - 0x5e0], r15
    *(uint8_t*)0x7fff001fe857 = 0xb2;
    *(uint8_t*)0x7fff001fe856 = 0x72;
    *(uint8_t*)0x7fff001fe855 = 0x28;
    *(uint8_t*)0x7fff001fe854 = 0x2f;
    *(uint8_t*)0x7fff001fe853 = 0x50;
    *(uint8_t*)0x7fff001fe852 = 0x4b;
    *(uint8_t*)0x7fff001fe851 = 0xde;
    *(uint64_t*)0x7fff001fe850 = v14712;

    // 0x18102bd2c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x88620a4815efd19e;

    // 0x18102bd32: mov byte ptr [rbp - 0x42], bl
    *(uint8_t*)0x7fff001fedee = 0x0;

    // 0x18102bd42: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x3e;
    *(uint8_t*)0x7fff001fee02 = 0x61;
    *(uint8_t*)0x7fff001fee01 = 0xd2;
    *(uint64_t*)0x7fff001fee00 = v14554;

    // 0x18102bd75: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcfee33e834a72d71;

    // 0x18102bd7c: mov byte ptr [rbp - 0x41], r14b
    *(uint8_t*)0x7fff001fedef = 0x0;

    // 0x18102bdbe: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xb60c20b3ba0ecacb;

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
    *(uint64_t*)0x7fff001fea98 = v14980;

    // 0x18102be00: mov qword ptr [rbp - 0x5d0], rax
    *(uint8_t*)0x7fff001fe867 = t202;
    *(uint8_t*)0x7fff001fe866 = t203;
    *(uint8_t*)0x7fff001fe865 = t204;
    *(uint8_t*)0x7fff001fe864 = t205;
    *(uint8_t*)0x7fff001fe863 = t206;
    *(uint8_t*)0x7fff001fe862 = t207;
    *(uint8_t*)0x7fff001fe861 = t208;
    *(uint64_t*)0x7fff001fe860 = v15002;

    // 0x18102be14: mov qword ptr [rbp - 0x290], r11
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v15025;

    // 0x18102be3e: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x18102be56: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x18102be62: test al, al
    *(bytes<0>*)<sym> = 0x7;

    // 0x18102be6b: cmp al, sil
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102be93: mov dword ptr [rbp - 0x20], esi
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x18102bea4: mov dword ptr [rbp - 0x50], r9d
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18102beaf: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102beb9: test cl, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x18102bec5: test dl, dl
    *(bytes<0>*)<sym> = 0x5;

    // 0x18102bf4c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8a7c0bb9ae71a72;

    // 0x18102bf53: mov byte ptr [rbp - 0x45], r9b
    *(uint8_t*)0x7fff001fedeb = 0x0;

    // 0x18102bf90: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf4d5d177d8afb665;

    // 0x18102bf96: mov byte ptr [rbp - 0x46], bl
    *(uint8_t*)0x7fff001fedea = 0x0;

    // 0x18102bfd2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x14d175d1606a8c18;

    // 0x18102bfe8: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x18102c016: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v15109;

    // 0x18102c020: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18102c026: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x61;
    *(uint8_t*)0x7fff001fed72 = 0x9c;
    *(uint8_t*)0x7fff001fed71 = 0x56;
    *(uint64_t*)0x7fff001fed70 = v15074;

    // 0x18102c03c: mov qword ptr [rbp - 0x2f8], rdx
    *(uint64_t*)0x7fff001feb38 = v15815;

    // 0x18102c049: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x3e;
    *(uint8_t*)0x7fff001fee2a = 0x61;
    *(uint8_t*)0x7fff001fee29 = 0xd2;
    *(uint64_t*)0x7fff001fee28 = v15096;

    // 0x18102c050: test sil, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x18102c05b: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102c082: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x18102c095: mov dword ptr [rbp - 0x88], r11d
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x18102c0a3: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102c0aa: test r9b, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x18102c0b8: test dl, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x18102c1d6: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v16363;

    // 0x18102c1e2: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v16383;

    // 0x18102c1f2: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x18102c20f: mov dword ptr [rbp - 0x10c], eax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x18102c22d: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x18102c243: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v16523;

    // 0x18102c256: cmp bl, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x18102c25b: test dil, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x18102c283: mov dword ptr [rbp - 0xd8], edx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x18102c296: mov dword ptr [rbp - 0x108], r10d
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x18102c2a4: test sil, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102c2b6: cmp cl, r9b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x18102c2bc: test dil, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102c3ca: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v17056;

    // 0x18102c3e3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v17089;

    // 0x18102c3ed: mov dword ptr [rbp - 0x220], eax
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x18102c40f: mov dword ptr [rbp - 0x104], eax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x18102c430: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v17191;

    // 0x18102c450: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v17233;

    // 0x18102c464: cmp sil, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x18102c46b: test r8b, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x18102c494: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v17347;

    // 0x18102c4a8: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v17376;

    // 0x18102c4b6: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102c4bc: test r8b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x18102c4ca: test dl, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102c5d5: mov dword ptr [rbp - 0x184], ecx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x18102c5ed: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v17803;

    // 0x18102c5f8: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v17824;

    // 0x18102c61d: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v17866;

    // 0x18102c63f: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v17913;

    // 0x18102c65f: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v17955;

    // 0x18102c670: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102c67c: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102c6a2: mov qword ptr [rbp - 0x2c0], r9
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v18069;

    // 0x18102c6b7: mov qword ptr [rbp - 0x208], r10
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v18098;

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
    *(uint64_t*)0x7fff001feb30 = v18506;

    // 0x18102c7f8: add qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v18527;

    // 0x18102c80a: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v18555;

    // 0x18102c82c: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v18595;

    // 0x18102c84e: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v18644;

    // 0x18102c86b: mov qword ptr [rbp - 0x2b0], rdx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v18684;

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
    *(uint64_t*)0x7fff001fec40 = v18798;

    // 0x18102c8c4: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v18827;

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
    *(uint64_t*)0x7fff001feb40 = v19230;

    // 0x18102ca14: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v19271;

    // 0x18102ca1f: mov qword ptr [rbp - 0x478], rax
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v19291;

    // 0x18102ca44: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v19333;

    // 0x18102ca66: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v19380;

    // 0x18102ca86: mov qword ptr [rbp - 0x468], rdx
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v19422;

    // 0x18102ca97: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102caa3: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102cac9: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v19536;

    // 0x18102cade: mov qword ptr [rbp - 0x470], r10
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v19565;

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
    *(uint64_t*)0x7fff001feb48 = v19973;

    // 0x18102cc50: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v20050;

    // 0x18102cc6f: mov qword ptr [rbp - 0x448], rcx
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v20083;

    // 0x18102cc93: mov qword ptr [rbp - 0x298], rdx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v20137;

    // 0x18102ccaf: mov qword ptr [rbp - 0x450], rdi
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v20170;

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
    *(uint64_t*)0x7fff001fe9d0 = v20280;

    // 0x18102ccfd: mov qword ptr [rbp - 0x458], rsi
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v20309;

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
    *(uint8_t*)0x7fff001fecf7 = 0x20;
    *(uint8_t*)0x7fff001fecf6 = 0x19;
    *(uint8_t*)0x7fff001fecf5 = 0xe6;
    *(uint8_t*)0x7fff001fecf4 = 0x73;
    *(uint8_t*)0x7fff001fecf3 = 0x9;
    *(uint8_t*)0x7fff001fecf2 = 0xbd;
    *(uint8_t*)0x7fff001fecf1 = 0x48;
    *(uint64_t*)0x7fff001fecf0 = v20723;

    // 0x18102ce57: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0xff;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v20769;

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
    *(uint64_t*)0x7fff001fe8b0 = v20866;

    // 0x18102ceb1: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102ceb9: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102cec7: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102cede: mov byte ptr [rbp - 0x43], sil
    *(uint8_t*)0x7fff001feded = 0x0;

    // 0x18102cfda: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v21307;

    // 0x18102cfe0: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0xff;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v21320;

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
    *(uint64_t*)0x7fff001feb38 = v21425;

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
    *(uint8_t*)0x7fff001fedaf = 0x88;
    *(uint8_t*)0x7fff001fedae = 0xa2;
    *(uint8_t*)0x7fff001fedad = 0xda;
    *(uint8_t*)0x7fff001fedac = 0xb0;
    *(uint8_t*)0x7fff001fedab = 0x2b;
    *(uint8_t*)0x7fff001fedaa = 0x17;
    *(uint8_t*)0x7fff001feda9 = 0x9d;
    *(uint64_t*)0x7fff001feda8 = v21866;

    // 0x18102d1bb: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x3e;
    *(uint8_t*)0x7fff001fee22 = 0x61;
    *(uint8_t*)0x7fff001fee21 = 0xd2;
    *(uint64_t*)0x7fff001fee20 = v21901;

    // 0x18102d1c2: test r8b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102d1ce: cmp bl, sil
    *(bytes<0>*)<sym> = 0x5;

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
    *(uint64_t*)0x7fff001fed80 = v22433;

    // 0x18102d33b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v22474;

    // 0x18102d346: mov qword ptr [rbp - 0x390], rax
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v22487;

    // 0x18102d373: test r9b, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x18102d37e: cmp dil, cl
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102d3a9: test r8b, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x18102d3bb: cmp sil, r11b
    *(bytes<0>*)<sym> = 0x2;

    // 0x18102d3c2: test r10b, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x18102d4de: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v23035;

    // 0x18102d4fb: mov qword ptr [rbp - 0x388], rax
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v23069;

    // 0x18102d524: test al, al
    *(bytes<0>*)<sym> = 0x7;

    // 0x18102d52d: cmp al, dil
    *(bytes<0>*)<sym> = 0x7;

    // 0x18102d55c: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102d566: test sil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x18102d574: test cl, cl
    *(bytes<0>*)<sym> = 0x3;

    // 0x18102d5fd: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102d611: mov byte ptr [rbp - 0x37], r10b
    *(uint8_t*)0x7fff001fedf9 = 0x1;

    // 0x18102d641: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18102d651: mov byte ptr [rbp - 0x38], bl
    *(uint8_t*)0x7fff001fedf8 = 0x1;
```
