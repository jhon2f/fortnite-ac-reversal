# Devirtualized pseudocode — chain bdll_1803c2b04

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c2b04` |
| seed | `0xfd84a1ed614a4df5` |
| insns_emulated | `3313` |
| expected_insns | `634` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8f1a0a6ab2a69fc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 676 |
| raw mem_writes | 6041 |
| stmts after lifting | 1679 |
| constant-only writes before fold | 1090 |
| constant-only writes after fold  | 1090 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 584 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0xf8f1a0a6ab2a55fa
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0xca8f3b17669fa838
   rsp = 0x7fff001fef18
   rip = 0xf8f1a0a6ab2a69fe
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
    t2 = (v4944 ^ v4952)
    t3 = (v5206 ^ v4952)
    t4 = (v5178 ^ v4952)
    t5 = (v5241 - v5234)
    t6 = (v5256 + v5234)
    t7 = (v5275 - v5260)
    t8 = (v5300 ^ v4952)
    t9 = (v5315 * v5308)
   t10 = (v5308 - v5260)
   t11 = (v5317 - v5260)
   t12 = (v6030 * v6028)
   t13 = (v6036 >> 0x20)
   t14 = (v6045 >> 0x3c)
   t15 = (v6038 >> (zext<64>(extract<7:0>(v6047)) & 0x3f))
   t16 = (v6054 ^ v6032)
   t17 = (v6065 * v6028)
   t18 = (v6072 ^ v6022)
   t19 = (v6109 * v6076)
   t20 = -(v6111)
   t21 = (v6127 * v6076)
   t22 = -(v6129)
   t23 = (v6026 * v6076)
   t24 = -(v6162)
   t25 = (v6174 * v6076)
   t26 = (v6180 ^ v6022)
   t27 = (v6182 ^ v6176)
   t28 = (v6061 * v6076)
   t29 = (v6200 - v6196)
   t30 = extract<63:56>(v2059)
   t31 = extract<55:48>(v2059)
   t32 = extract<47:40>(v2059)
   t33 = extract<39:32>(v2059)
   t34 = extract<31:24>(v2059)
   t35 = extract<23:16>(v2059)
   t36 = extract<15:8>(v2059)
   t37 = extract<63:56>(v2050)
   t38 = extract<55:48>(v2050)
   t39 = extract<47:40>(v2050)
   t40 = extract<39:32>(v2050)
   t41 = extract<31:24>(v2050)
   t42 = extract<23:16>(v2050)
   t43 = extract<15:8>(v2050)
   t44 = extract<63:56>(v2056)
   t45 = extract<55:48>(v2056)
   t46 = extract<47:40>(v2056)
   t47 = extract<39:32>(v2056)
   t48 = extract<31:24>(v2056)
   t49 = extract<23:16>(v2056)
   t50 = extract<15:8>(v2056)
   t51 = extract<63:56>(v2048)
   t52 = extract<55:48>(v2048)
   t53 = extract<47:40>(v2048)
   t54 = extract<39:32>(v2048)
   t55 = extract<31:24>(v2048)
   t56 = extract<23:16>(v2048)
   t57 = extract<15:8>(v2048)
   t58 = extract<63:56>(v2049)
   t59 = extract<55:48>(v2049)
   t60 = extract<47:40>(v2049)
   t61 = extract<39:32>(v2049)
   t62 = extract<31:24>(v2049)
   t63 = extract<23:16>(v2049)
   t64 = extract<15:8>(v2049)
   t65 = extract<63:56>(v2055)
   t66 = extract<55:48>(v2055)
   t67 = extract<47:40>(v2055)
   t68 = extract<39:32>(v2055)
   t69 = extract<31:24>(v2055)
   t70 = extract<23:16>(v2055)
   t71 = extract<15:8>(v2055)
   t72 = extract<63:56>(v2054)
   t73 = extract<55:48>(v2054)
   t74 = extract<47:40>(v2054)
   t75 = extract<39:32>(v2054)
   t76 = extract<31:24>(v2054)
   t77 = extract<23:16>(v2054)
   t78 = extract<15:8>(v2054)
   t79 = extract<63:56>(v2051)
   t80 = extract<55:48>(v2051)
   t81 = extract<47:40>(v2051)
   t82 = extract<39:32>(v2051)
   t83 = extract<31:24>(v2051)
   t84 = extract<23:16>(v2051)
   t85 = extract<15:8>(v2051)
   t86 = extract<63:56>(v2247)
   t87 = extract<55:48>(v2247)
   t88 = extract<47:40>(v2247)
   t89 = extract<39:32>(v2247)
   t90 = extract<31:24>(v2247)
   t91 = extract<23:16>(v2247)
   t92 = extract<15:8>(v2247)
   t93 = extract<63:56>(v2058)
   t94 = extract<55:48>(v2058)
   t95 = extract<47:40>(v2058)
   t96 = extract<39:32>(v2058)
   t97 = extract<31:24>(v2058)
   t98 = extract<23:16>(v2058)
   t99 = extract<15:8>(v2058)
  t100 = extract<63:56>(v2053)
  t101 = extract<55:48>(v2053)
  t102 = extract<47:40>(v2053)
  t103 = extract<39:32>(v2053)
  t104 = extract<31:24>(v2053)
  t105 = extract<23:16>(v2053)
  t106 = extract<15:8>(v2053)
  t107 = extract<63:56>(v2057)
  t108 = extract<55:48>(v2057)
  t109 = extract<47:40>(v2057)
  t110 = extract<39:32>(v2057)
  t111 = extract<31:24>(v2057)
  t112 = extract<23:16>(v2057)
  t113 = extract<15:8>(v2057)
  t114 = extract<63:56>(v2950)
  t115 = extract<55:48>(v2950)
  t116 = extract<47:40>(v2950)
  t117 = extract<39:32>(v2950)
  t118 = extract<31:24>(v2950)
  t119 = extract<23:16>(v2950)
  t120 = extract<15:8>(v2950)
  t121 = extract<63:56>(v2979)
  t122 = extract<55:48>(v2979)
  t123 = extract<47:40>(v2979)
  t124 = extract<39:32>(v2979)
  t125 = extract<31:24>(v2979)
  t126 = extract<23:16>(v2979)
  t127 = extract<15:8>(v2979)
  t128 = extract<63:56>(v3004)
  t129 = extract<55:48>(v3004)
  t130 = extract<47:40>(v3004)
  t131 = extract<39:32>(v3004)
  t132 = extract<31:24>(v3004)
  t133 = extract<23:16>(v3004)
  t134 = extract<15:8>(v3004)
  t135 = extract<63:56>(v5387)
  t136 = extract<55:48>(v5387)
  t137 = extract<47:40>(v5387)
  t138 = extract<39:32>(v5387)
  t139 = extract<31:24>(v5387)
  t140 = extract<23:16>(v5387)
  t141 = extract<15:8>(v5387)
  t142 = extract<63:56>(v5862)
  t143 = extract<55:48>(v5862)
  t144 = extract<47:40>(v5862)
  t145 = extract<39:32>(v5862)
  t146 = extract<31:24>(v5862)
  t147 = extract<23:16>(v5862)
  t148 = extract<15:8>(v5862)
  t149 = extract<63:56>(v5866)
  t150 = extract<55:48>(v5866)
  t151 = extract<47:40>(v5866)
  t152 = extract<39:32>(v5866)
  t153 = extract<31:24>(v5866)
  t154 = extract<23:16>(v5866)
  t155 = extract<15:8>(v5866)
  t156 = extract<63:56>(v5886)
  t157 = extract<55:48>(v5886)
  t158 = extract<47:40>(v5886)
  t159 = extract<39:32>(v5886)
  t160 = extract<31:24>(v5886)
  t161 = extract<23:16>(v5886)
  t162 = extract<15:8>(v5886)
  t163 = extract<63:56>(v5882)
  t164 = extract<55:48>(v5882)
  t165 = extract<47:40>(v5882)
  t166 = extract<39:32>(v5882)
  t167 = extract<31:24>(v5882)
  t168 = extract<23:16>(v5882)
  t169 = extract<15:8>(v5882)
  t170 = extract<63:56>(v5840)
  t171 = extract<55:48>(v5840)
  t172 = extract<47:40>(v5840)
  t173 = extract<39:32>(v5840)
  t174 = extract<31:24>(v5840)
  t175 = extract<23:16>(v5840)
  t176 = extract<15:8>(v5840)
  t177 = extract<63:56>(v5896)
  t178 = extract<55:48>(v5896)
  t179 = extract<47:40>(v5896)
  t180 = extract<39:32>(v5896)
  t181 = extract<31:24>(v5896)
  t182 = extract<23:16>(v5896)
  t183 = extract<15:8>(v5896)
  t184 = extract<63:56>(v5874)
  t185 = extract<55:48>(v5874)
  t186 = extract<47:40>(v5874)
  t187 = extract<39:32>(v5874)
  t188 = extract<31:24>(v5874)
  t189 = extract<23:16>(v5874)
  t190 = extract<15:8>(v5874)
  t191 = extract<63:56>(v6145)
  t192 = extract<55:48>(v6145)
  t193 = extract<47:40>(v6145)
  t194 = extract<39:32>(v6145)
  t195 = extract<31:24>(v6145)
  t196 = extract<23:16>(v6145)
  t197 = extract<15:8>(v6145)
  t198 = extract<63:56>(v6196)
  t199 = extract<55:48>(v6196)
  t200 = extract<47:40>(v6196)
  t201 = extract<39:32>(v6196)
  t202 = extract<31:24>(v6196)
  t203 = extract<23:16>(v6196)
  t204 = extract<15:8>(v6196)
  t205 = extract<7:0>(v6213)
  t206 = (0x2 * extract<7:0>(v6213))
  t207 = (0x3 * extract<7:0>(v6213))
  t208 = (0x4 * extract<7:0>(v6213))
  t209 = (0x5 * extract<7:0>(v6213))
  t210 = (0x6 * extract<7:0>(v6213))
  t211 = (0x7 * extract<7:0>(v6213))
  t212 = (0x8 * extract<7:0>(v6213))
  t213 = (0x9 * extract<7:0>(v6213))
  t214 = (0xa * extract<7:0>(v6213))
  t215 = (0xb * extract<7:0>(v6213))
  t216 = (0xc * extract<7:0>(v6213))
  t217 = (0xd * extract<7:0>(v6213))
  t218 = (0xe * extract<7:0>(v6213))
  t219 = (0xf * extract<7:0>(v6213))
  t220 = (0x10 * extract<7:0>(v6213))
  t221 = (0x11 * extract<7:0>(v6213))
  t222 = (0x12 * extract<7:0>(v6213))
  t223 = (0x13 * extract<7:0>(v6213))
  t224 = (0x14 * extract<7:0>(v6213))
  t225 = (0x15 * extract<7:0>(v6213))
  t226 = (0x16 * extract<7:0>(v6213))
  t227 = (0x17 * extract<7:0>(v6213))
  t228 = (0x18 * extract<7:0>(v6213))
  t229 = (0x19 * extract<7:0>(v6213))
  t230 = (0x1a * extract<7:0>(v6213))
  t231 = (0x1b * extract<7:0>(v6213))
  t232 = (0x1c * extract<7:0>(v6213))
  t233 = (0x1d * extract<7:0>(v6213))
  t234 = (0x1e * extract<7:0>(v6213))
  t235 = (0x1f * extract<7:0>(v6213))
  t236 = (0x20 * extract<7:0>(v6213))
  t237 = (0x21 * extract<7:0>(v6213))
  t238 = (0x22 * extract<7:0>(v6213))
  t239 = (0x23 * extract<7:0>(v6213))
  t240 = (0x24 * extract<7:0>(v6213))
  t241 = (0x25 * extract<7:0>(v6213))
  t242 = (0x26 * extract<7:0>(v6213))
  t243 = (0x27 * extract<7:0>(v6213))
  t244 = (0x28 * extract<7:0>(v6213))
  t245 = (0x29 * extract<7:0>(v6213))
  t246 = (0x2a * extract<7:0>(v6213))
  t247 = (0x2b * extract<7:0>(v6213))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808f50f0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18080e218: mov rbp, rsp
    rbp = v2770;

    // 0x18080e222: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18080e22a: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18080e236: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18080e27a: imul rdi, rdx
    rdi = v2867;

    // 0x18080e28b: setb bl
    rbx = t1;

    // 0x18080e2a0: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x18080e2b2: mov r9, r8
    r9 = v2914;

    // 0x18080e2c8: mov r9, qword ptr [r12 + 0x78]
    r9 = v2048;

    // 0x18080e2da: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x18080e2ed: add rcx, r10
    rcx = v2971;

    // 0x18080e2f0: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x18080e2ff: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x18080e347: or bl, r8b
    rbx = t1;

    // 0x18080e34e: imul r8, rcx
    r8 = v3042;

    // 0x18080e362: mov r8, r9
    r8 = v3021;

    // 0x18080e365: xor r9, rsi
    r9 = v3095;

    // 0x18080e36c: mov rcx, r9
    rcx = v3106;

    // 0x18080e373: mov rbx, r9
    rbx = v3106;

    // 0x18080e387: mov r11, r8
    r11 = v3097;

    // 0x18080e38a: mov r13, r8
    r13 = v3097;

    // 0x18080e38d: xor r11, r10
    r11 = v3135;

    // 0x18080e394: mov rcx, r11
    rcx = v3148;

    // 0x18080e39b: mov r8, r11
    r8 = v3148;

    // 0x18080e3bd: mov r10, r13
    r10 = v3139;

    // 0x18080e3c0: xor r10, r9
    r10 = v3199;

    // 0x18080e3c7: mov rcx, r10
    rcx = v3210;

    // 0x18080e3ce: mov rsi, r10
    rsi = v3210;

    // 0x18080e3ec: mov r10, r13
    r10 = v3139;

    // 0x18080e3ef: xor r10, r9
    r10 = v3257;

    // 0x18080e3f6: mov rcx, r10
    rcx = v3268;

    // 0x18080e3fd: mov r11, r10
    r11 = v3268;

    // 0x18080e451: mov r10, r13
    r10 = v3139;

    // 0x18080e454: xor r10, r9
    r10 = v3377;

    // 0x18080e45b: mov rcx, r10
    rcx = v3388;

    // 0x18080e462: mov r11, r10
    r11 = v3388;

    // 0x18080e48a: mov r11, r8
    r11 = v3452;

    // 0x18080e497: mov r10, r13
    r10 = v3139;

    // 0x18080e49a: xor r10, r9
    r10 = v3456;

    // 0x18080e4a1: mov rcx, r10
    rcx = v3467;

    // 0x18080e4a8: mov r8, r10
    r8 = v3467;

    // 0x18080e4c3: mov rbx, r11
    rbx = v3505;

    // 0x18080e4db: mov r10, r13
    r10 = v3139;

    // 0x18080e4de: xor r10, r9
    r10 = v3536;

    // 0x18080e4e5: mov rcx, r10
    rcx = v3547;

    // 0x18080e4ec: mov rdi, r10
    rdi = v3547;

    // 0x18080e4f3: shr rdi, cl
    rdi = v3562;

    // 0x18080e50a: mov r10, r13
    r10 = v3139;

    // 0x18080e50d: xor r10, r9
    r10 = v3594;

    // 0x18080e514: mov rcx, r10
    rcx = v3605;

    // 0x18080e51b: mov r11, r10
    r11 = v3605;

    // 0x18080e560: sub r8, rsi
    r8 = v3694;

    // 0x18080e56b: imul r8, r10
    r8 = v3696;

    // 0x18080e585: mov r9, r13
    r9 = v3139;

    // 0x18080e588: xor r9, rdx
    r9 = v3737;

    // 0x18080e58f: mov rcx, r9
    rcx = v3759;

    // 0x18080e596: mov r10, r9
    r10 = v3759;

    // 0x18080e5bc: mov r11, rdx
    r11 = v3823;

    // 0x18080e5c9: mov r9, r13
    r9 = v3139;

    // 0x18080e5cc: xor r9, rdx
    r9 = v3827;

    // 0x18080e5d3: mov rcx, r9
    rcx = v3838;

    // 0x18080e5da: mov r10, r9
    r10 = v3838;

    // 0x18080e5f8: add r8, rsi
    r8 = v3717;

    // 0x18080e615: mov rdi, r14
    rdi = v3017;

    // 0x18080e618: xor rdi, rdx
    rdi = v3931;

    // 0x18080e61f: mov rcx, rdi
    rcx = v3942;

    // 0x18080e626: mov rsi, rdi
    rsi = v3942;

    // 0x18080e634: add r9, r8
    r9 = v3905;

    // 0x18080e648: mov r8, r14
    r8 = v3017;

    // 0x18080e64b: xor r8, rdi
    r8 = v3994;

    // 0x18080e652: mov rcx, r8
    rcx = v4005;

    // 0x18080e659: mov rdx, r8
    rdx = v4005;

    // 0x18080e677: mov r8, r14
    r8 = v3017;

    // 0x18080e67a: xor r8, rdi
    r8 = v4052;

    // 0x18080e681: mov rcx, r8
    rcx = v4063;

    // 0x18080e688: mov r10, r8
    r10 = v4063;

    // 0x18080e6e9: mov r15, r14
    r15 = v3017;

    // 0x18080e6ec: mov rdi, r14
    rdi = v3017;

    // 0x18080e6ef: xor rdi, rax
    rdi = v4191;

    // 0x18080e6f6: mov rcx, rdi
    rcx = v4204;

    // 0x18080e6fd: mov r8, rdi
    r8 = v4204;

    // 0x18080e72b: mov rdi, rcx
    rdi = v4267;

    // 0x18080e73c: mov rdx, r14
    rdx = v3017;

    // 0x18080e73f: xor rdx, rax
    rdx = v4287;

    // 0x18080e746: mov rcx, rdx
    rcx = v4298;

    // 0x18080e74d: mov r8, rdx
    r8 = v4298;

    // 0x18080e765: mov rax, r8
    rax = v4338;

    // 0x18080e76b: sub rax, r12
    rax = v4358;

    // 0x18080e785: mov rsi, r15
    rsi = v4193;

    // 0x18080e788: xor rsi, rax
    rsi = v4384;

    // 0x18080e78f: mov rcx, rsi
    rcx = v4395;

    // 0x18080e796: mov rdx, rsi
    rdx = v4395;

    // 0x18080e7aa: mov r10, r15
    r10 = v4193;

    // 0x18080e7ad: xor r10, r8
    r10 = v4424;

    // 0x18080e7b4: mov rcx, r10
    rcx = v4435;

    // 0x18080e7bb: mov r13, r10
    r13 = v4435;

    // 0x18080e7ed: mov r8, r15
    r8 = v4193;

    // 0x18080e7f0: xor r8, rsi
    r8 = v4502;

    // 0x18080e7f7: mov rcx, r8
    rcx = v4513;

    // 0x18080e7fe: mov r10, r8
    r10 = v4513;

    // 0x18080e832: add rsi, r9
    rsi = v3975;

    // 0x18080e85e: mov rax, r15
    rax = v4193;

    // 0x18080e861: xor rax, r10
    rax = v4630;

    // 0x18080e868: mov rcx, rax
    rcx = v4641;

    // 0x18080e86f: mov r13, rax
    r13 = v4641;

    // 0x18080e898: mov r10, rcx
    r10 = v4712;

    // 0x18080e8a5: mov r13, r15
    r13 = v4193;

    // 0x18080e8ac: xor r13, rdi
    r13 = v4716;

    // 0x18080e8b3: mov rcx, r13
    rcx = v4738;

    // 0x18080e8ba: mov rax, r13
    rax = v4738;

    // 0x18080e8de: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2792;

    // 0x18080e8ef: sub rax, r12
    rax = v4825;

    // 0x18080e8f2: sub rax, r14
    rax = v4833;

    // 0x18080e8f5: sub rax, r8
    rax = v4841;

    // 0x18080e908: add rsi, r8
    rsi = v4867;

    // 0x18080e918: mov r9, r10
    r9 = v4769;

    // 0x18080e923: add rax, rdx
    rax = v4885;

    // 0x18080e926: mov r14, rax
    r14 = v4910;

    // 0x18080e937: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2818;

    // 0x18080e94b: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3004;

    // 0x18080e952: xor rax, rdi
    rax = t2;

    // 0x18080e955: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3139;

    // 0x18080e959: sub rax, rdx
    rax = v4954;

    // 0x18080e95c: mov r11, qword ptr [rbp - 0x60]
    r11 = v4158;

    // 0x18080e964: add rax, rdx
    rax = v4961;

    // 0x18080e967: mov r8, qword ptr [rbp - 0x90]
    r8 = v2950;

    // 0x18080e96e: sub r8, rax
    r8 = v4985;

    // 0x18080e971: mov r10, qword ptr [rbp - 0x18]
    r10 = v4267;

    // 0x18080e98a: sub rdx, rax
    rdx = v5001;

    // 0x18080e98d: sub rsi, rax
    rsi = v5005;

    // 0x18080e990: add rax, r8
    rax = v4997;

    // 0x18080e993: sub rdx, r8
    rdx = v5009;

    // 0x18080e996: sub rsi, r8
    rsi = v5017;

    // 0x18080e99e: add rax, rdx
    rax = v5049;

    // 0x18080e9a1: sub rsi, rdx
    rsi = v5041;

    // 0x18080e9a8: add rsi, rax
    rsi = v5053;

    // 0x18080e9ab: mov r15, qword ptr [rbp - 0x28]
    r15 = v2673;

    // 0x18080e9cf: add rsi, r8
    rsi = v5111;

    // 0x18080e9d2: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3704;

    // 0x18080e9d6: imul rsi, rdx
    rsi = v5113;

    // 0x18080e9ea: mov rax, qword ptr [rbp - 0x68]
    rax = v3869;

    // 0x18080e9f2: or rax, rdx
    rax = v5121;

    // 0x18080ea39: imul r14, rax
    r14 = v5196;

    // 0x18080ea43: xor r13, rdi
    r13 = t3;

    // 0x18080ea46: xor rdx, rdi
    rdx = t4;

    // 0x18080ea49: sub rdx, r13
    rdx = t5;

    // 0x18080ea4c: imul rdx, rax
    rdx = v5248;

    // 0x18080ea50: add rdx, r13
    rdx = t6;

    // 0x18080ea53: or r10, r11
    r10 = v4971;

    // 0x18080ea56: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2979;

    // 0x18080ea5d: sub rcx, rdx
    rcx = t7;

    // 0x18080ea7f: xor r13, rdi
    r13 = t8;

    // 0x18080ea8c: imul rax, r13
    rax = t9;

    // 0x18080ea90: sub r13, rdx
    r13 = t10;

    // 0x18080ea93: sub r13, rcx
    r13 = v5321;

    // 0x18080ea96: sub rax, rdx
    rax = t11;

    // 0x18080ea99: sub rax, rcx
    rax = v5337;

    // 0x18080ea9c: add rcx, rdx
    rcx = v5260;

    // 0x18080ea9f: mov r10, qword ptr [rbp - 0x20]
    r10 = v4604;

    // 0x18080eaa7: sub rax, r13
    rax = v5345;

    // 0x18080eaaa: add rcx, r13
    rcx = v5353;

    // 0x18080eab2: add rcx, rax
    rcx = v5375;

    // 0x18080ead9: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3333;

    // 0x18080eadd: mov rax, qword ptr [rbp - 0x58]
    rax = v4338;

    // 0x18080eaf5: sub r8, r9
    r8 = v5127;

    // 0x18080eb09: mov r15, qword ptr [rbp - 0x18]
    r15 = v4267;

    // 0x18080eb11: sub r8, rdx
    r8 = v5460;

    // 0x18080eb2f: mov rax, qword ptr [rbp - 0x40]
    rax = v4193;

    // 0x18080eb37: add rax, rcx
    rax = v5426;

    // 0x18080eb3a: or r15, r10
    r15 = v5361;

    // 0x18080eb3d: sub rax, r13
    rax = v5518;

    // 0x18080eb44: add r11, rcx
    r11 = v5426;

    // 0x18080eb47: sub r11, r13
    r11 = v5545;

    // 0x18080eb4a: add r14, r13
    r14 = v5226;

    // 0x18080eb4d: sub r11, rax
    r11 = v5553;

    // 0x18080eb50: add r14, rax
    r14 = v5561;

    // 0x18080eb53: mov r15, qword ptr [rbp - 8]
    r15 = v4769;

    // 0x18080eb5b: add r14, r11
    r14 = v5577;

    // 0x18080eb5e: mov r13, qword ptr [rbp - 0x28]
    r13 = v2673;

    // 0x18080eb69: mov rcx, rdi
    rcx = v5434;

    // 0x18080eb70: add rcx, r12
    rcx = v5614;

    // 0x18080eb80: mov r11, rcx
    r11 = v5622;

    // 0x18080eb94: add rcx, rax
    rcx = v5644;

    // 0x18080eb97: mov r12, r13
    r12 = v5599;

    // 0x18080eba1: mov rax, qword ptr [rbp - 0x50]
    rax = v4806;

    // 0x18080ebbb: add rax, qword ptr [rbp - 0xa0]
    rax = v2805;

    // 0x18080ebc2: sub r8, rbx
    r8 = v5488;

    // 0x18080ebd6: sub r8, rcx
    r8 = v5704;

    // 0x18080ebed: add rsi, r9
    rsi = v5748;

    // 0x18080ebf0: add rsi, rdx
    rsi = v5756;

    // 0x18080ebf3: add rsi, rbx
    rsi = v5764;

    // 0x18080ebf6: add rsi, rcx
    rsi = v5772;

    // 0x18080ebf9: add rsi, r10
    rsi = v5780;

    // 0x18080ec14: pop rbp
    rbp = v2057;

    // 0x1803ca6fd: mov rsp, r12
    rsp = v5664;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5073;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5387;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v5591;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801a2687: mov rbx, rdx
    rbx = v5856;

    // 0x1801a268a: mov rax, rcx
    rax = v5854;

    // 0x1801a26a1: mov r8, rbx
    r8 = v6022;

    // 0x1801a26a4: imul r8, rdx
    r8 = t12;

    // 0x1801a26a8: mov r13, r8
    r13 = v6032;

    // 0x1801a26ab: shr r13, 0x20
    r13 = t13;

    // 0x1801a26af: mov rcx, r8
    rcx = v6032;

    // 0x1801a26b2: shr rcx, 0x3c
    rcx = t14;

    // 0x1801a26b6: shr r13, cl
    r13 = t15;

    // 0x1801a26c3: movabs r15, 0xea7f9dba1b587db
    r15 = 0xea7f9dba1b587db;

    // 0x1801a26cd: xor r13, r8
    r13 = t16;

    // 0x1801a26d0: imul r13, rdx
    r13 = t17;

    // 0x1801a26d4: xor r13, rbx
    r13 = t18;

    // 0x1801a26e6: lea r14, [rsp + 0x90]
    r14 = 0x7fff001fefb0;

    // 0x1801a26fb: imul rax, r13
    rax = t19;

    // 0x1801a2706: neg rax
    rax = t20;

    // 0x1801a2709: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801a2717: imul rax, r13
    rax = t21;

    // 0x1801a2722: neg rax
    rax = t22;

    // 0x1801a2725: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x1801a2729: imul r9, r13
    r9 = t23;

    // 0x1801a2739: mov rdx, r9
    rdx = v6145;

    // 0x1801a273c: neg rdx
    rdx = t24;

    // 0x1801a273f: mov rdx, qword ptr [rax + rdx]
    rdx = 0x0;

    // 0x1801a274d: imul rax, r13
    rax = t25;

    // 0x1801a275b: xor rsi, rbx
    rsi = t26;

    // 0x1801a275e: xor rsi, rax
    rsi = t27;

    // 0x1801a2761: imul r10, r13
    r10 = t28;

    // 0x1801a2774: sub rax, r10
    rax = t29;

    // 0x1801a2777: mov r8, rsi
    r8 = v6189;

    // 0x1801a277a: call rax
    rsp = 0x7fff001fef18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t30;
    *(uint8_t*)0x7fff001fee4e = t31;
    *(uint8_t*)0x7fff001fee4d = t32;
    *(uint8_t*)0x7fff001fee4c = t33;
    *(uint8_t*)0x7fff001fee4b = t34;
    *(uint8_t*)0x7fff001fee4a = t35;
    *(uint8_t*)0x7fff001fee49 = t36;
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
    *(uint8_t*)0x7fff001fee7f = t37;
    *(uint8_t*)0x7fff001fee7e = t38;
    *(uint8_t*)0x7fff001fee7d = t39;
    *(uint8_t*)0x7fff001fee7c = t40;
    *(uint8_t*)0x7fff001fee7b = t41;
    *(uint8_t*)0x7fff001fee7a = t42;
    *(uint8_t*)0x7fff001fee79 = t43;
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
    *(uint8_t*)0x7fff001fee27 = t44;
    *(uint8_t*)0x7fff001fee26 = t45;
    *(uint8_t*)0x7fff001fee25 = t46;
    *(uint8_t*)0x7fff001fee24 = t47;
    *(uint8_t*)0x7fff001fee23 = t48;
    *(uint8_t*)0x7fff001fee22 = t49;
    *(uint8_t*)0x7fff001fee21 = t50;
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
    *(uint8_t*)0x7fff001feebf = t51;
    *(uint8_t*)0x7fff001feebe = t52;
    *(uint8_t*)0x7fff001feebd = t53;
    *(uint8_t*)0x7fff001feebc = t54;
    *(uint8_t*)0x7fff001feebb = t55;
    *(uint8_t*)0x7fff001feeba = t56;
    *(uint8_t*)0x7fff001feeb9 = t57;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t58;
    *(uint8_t*)0x7fff001feec6 = t59;
    *(uint8_t*)0x7fff001feec5 = t60;
    *(uint8_t*)0x7fff001feec4 = t61;
    *(uint8_t*)0x7fff001feec3 = t62;
    *(uint8_t*)0x7fff001feec2 = t63;
    *(uint8_t*)0x7fff001feec1 = t64;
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
    *(uint8_t*)0x7fff001feee7 = t65;
    *(uint8_t*)0x7fff001feee6 = t66;
    *(uint8_t*)0x7fff001feee5 = t67;
    *(uint8_t*)0x7fff001feee4 = t68;
    *(uint8_t*)0x7fff001feee3 = t69;
    *(uint8_t*)0x7fff001feee2 = t70;
    *(uint8_t*)0x7fff001feee1 = t71;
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
    *(uint8_t*)0x7fff001feeff = t72;
    *(uint8_t*)0x7fff001feefe = t73;
    *(uint8_t*)0x7fff001feefd = t74;
    *(uint8_t*)0x7fff001feefc = t75;
    *(uint8_t*)0x7fff001feefb = t76;
    *(uint8_t*)0x7fff001feefa = t77;
    *(uint8_t*)0x7fff001feef9 = t78;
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
    *(uint8_t*)0x7fff001fef0f = t79;
    *(uint8_t*)0x7fff001fef0e = t80;
    *(uint8_t*)0x7fff001fef0d = t81;
    *(uint8_t*)0x7fff001fef0c = t82;
    *(uint8_t*)0x7fff001fef0b = t83;
    *(uint8_t*)0x7fff001fef0a = t84;
    *(uint8_t*)0x7fff001fef09 = t85;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t86;
    *(uint8_t*)0x7fff001fef36 = t87;
    *(uint8_t*)0x7fff001fef35 = t88;
    *(uint8_t*)0x7fff001fef34 = t89;
    *(uint8_t*)0x7fff001fef33 = t90;
    *(uint8_t*)0x7fff001fef32 = t91;
    *(uint8_t*)0x7fff001fef31 = t92;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t93;
    *(uint8_t*)0x7fff001fef66 = t94;
    *(uint8_t*)0x7fff001fef65 = t95;
    *(uint8_t*)0x7fff001fef64 = t96;
    *(uint8_t*)0x7fff001fef63 = t97;
    *(uint8_t*)0x7fff001fef62 = t98;
    *(uint8_t*)0x7fff001fef61 = t99;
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
    *(uint8_t*)0x7fff001fef7f = t100;
    *(uint8_t*)0x7fff001fef7e = t101;
    *(uint8_t*)0x7fff001fef7d = t102;
    *(uint8_t*)0x7fff001fef7c = t103;
    *(uint8_t*)0x7fff001fef7b = t104;
    *(uint8_t*)0x7fff001fef7a = t105;
    *(uint8_t*)0x7fff001fef79 = t106;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t107;
    *(uint8_t*)0x7fff001fefbe = t108;
    *(uint8_t*)0x7fff001fefbd = t109;
    *(uint8_t*)0x7fff001fefbc = t110;
    *(uint8_t*)0x7fff001fefbb = t111;
    *(uint8_t*)0x7fff001fefba = t112;
    *(uint8_t*)0x7fff001fefb9 = t113;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c2b1b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808f5101: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808f5112: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18080e217: push rbp
    *(uint8_t*)0x7fff001fee37 = t107;
    *(uint8_t*)0x7fff001fee36 = t108;
    *(uint8_t*)0x7fff001fee35 = t109;
    *(uint8_t*)0x7fff001fee34 = t110;
    *(uint8_t*)0x7fff001fee33 = t111;
    *(uint8_t*)0x7fff001fee32 = t112;
    *(uint8_t*)0x7fff001fee31 = t113;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18080e226: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x88;
    *(uint8_t*)0x7fff001fedfe = 0xc4;
    *(uint8_t*)0x7fff001fedfd = 0x8f;
    *(uint8_t*)0x7fff001fedfc = 0xd7;
    *(uint8_t*)0x7fff001fedfb = 0x24;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0x99;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x18080e22f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x7f;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xb6;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x18080e257: cmp r15, rax
    *(bytes<0>*)<sym> = 0x35d935687a2ae;

    // 0x18080e288: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe3dcd100d6f3a37f;

    // 0x18080e29a: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xe3dcd100d6f3a380;

    // 0x18080e2cd: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t114;
    *(uint8_t*)0x7fff001feda6 = t115;
    *(uint8_t*)0x7fff001feda5 = t116;
    *(uint8_t*)0x7fff001feda4 = t117;
    *(uint8_t*)0x7fff001feda3 = t118;
    *(uint8_t*)0x7fff001feda2 = t119;
    *(uint8_t*)0x7fff001feda1 = t120;
    *(uint64_t*)0x7fff001feda0 = v2950;

    // 0x18080e2e2: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t121;
    *(uint8_t*)0x7fff001fed9e = t122;
    *(uint8_t*)0x7fff001fed9d = t123;
    *(uint8_t*)0x7fff001fed9c = t124;
    *(uint8_t*)0x7fff001fed9b = t125;
    *(uint8_t*)0x7fff001fed9a = t126;
    *(uint8_t*)0x7fff001fed99 = t127;
    *(uint64_t*)0x7fff001fed98 = v2979;

    // 0x18080e2f8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t128;
    *(uint8_t*)0x7fff001fedae = t129;
    *(uint8_t*)0x7fff001fedad = t130;
    *(uint8_t*)0x7fff001fedac = t131;
    *(uint8_t*)0x7fff001fedab = t132;
    *(uint8_t*)0x7fff001fedaa = t133;
    *(uint8_t*)0x7fff001feda9 = t134;
    *(uint64_t*)0x7fff001feda8 = v3004;

    // 0x18080e33c: cmp r15, r8
    *(bytes<0>*)<sym> = 0xbd97a95935a9f592;

    // 0x18080e42e: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x40;
    *(uint8_t*)0x7fff001fedb6 = 0xb3;
    *(uint8_t*)0x7fff001fedb5 = 0x52;
    *(uint8_t*)0x7fff001fedb4 = 0xfa;
    *(uint8_t*)0x7fff001fedb3 = 0x8d;
    *(uint8_t*)0x7fff001fedb2 = 0x30;
    *(uint8_t*)0x7fff001fedb1 = 0xf6;
    *(uint64_t*)0x7fff001fedb0 = v3333;

    // 0x18080e483: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8f7845baaf7fc498;

    // 0x18080e4bc: mov dword ptr [rcx + rdi], r14d
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x18080e4c6: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3505;

    // 0x18080e54f: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x91;
    *(uint8_t*)0x7fff001fee26 = 0xba;
    *(uint8_t*)0x7fff001fee25 = 0xc2;
    *(uint8_t*)0x7fff001fee24 = 0x3a;
    *(uint8_t*)0x7fff001fee23 = 0xd9;
    *(uint8_t*)0x7fff001fee22 = 0x6;
    *(uint8_t*)0x7fff001fee21 = 0xb3;
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x18080e567: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3704;

    // 0x18080e581: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3139;

    // 0x18080e5b6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe19c1b47c4e6738c;

    // 0x18080e5ea: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3869;

    // 0x18080e6bb: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x18080e6cf: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4158;

    // 0x18080e71b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x67fbd722566e6627;

    // 0x18080e72e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4267;

    // 0x18080e761: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xb7;
    *(uint8_t*)0x7fff001fedde = 0x59;
    *(uint8_t*)0x7fff001feddd = 0xb2;
    *(uint8_t*)0x7fff001feddc = 0xb1;
    *(uint8_t*)0x7fff001feddb = 0x20;
    *(uint8_t*)0x7fff001fedda = 0x43;
    *(uint8_t*)0x7fff001fedd9 = 0x6d;
    *(uint64_t*)0x7fff001fedd8 = v4338;

    // 0x18080e846: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4604;

    // 0x18080e892: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8fc0164a6f6572b8;

    // 0x18080e8a8: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4193;

    // 0x18080e8e8: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x52;
    *(uint8_t*)0x7fff001fede6 = 0xbf;
    *(uint8_t*)0x7fff001fede5 = 0x6f;
    *(uint8_t*)0x7fff001fede4 = 0xe4;
    *(uint8_t*)0x7fff001fede3 = 0x59;
    *(uint8_t*)0x7fff001fede2 = 0xab;
    *(uint8_t*)0x7fff001fede1 = 0xe5;
    *(uint64_t*)0x7fff001fede0 = v4806;

    // 0x18080e91b: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4769;

    // 0x18080e929: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x99;
    *(uint8_t*)0x7fff001fedee = 0xca;
    *(uint8_t*)0x7fff001feded = 0x9a;
    *(uint8_t*)0x7fff001fedec = 0xfa;
    *(uint8_t*)0x7fff001fedeb = 0xf1;
    *(uint8_t*)0x7fff001fedea = 0xc6;
    *(uint8_t*)0x7fff001fede9 = 0x86;
    *(uint64_t*)0x7fff001fede8 = v4910;

    // 0x18080e9af: mov qword ptr [r15], r14
    *(uint8_t*)0x7fff001fee47 = 0x99;
    *(uint8_t*)0x7fff001fee46 = 0xca;
    *(uint8_t*)0x7fff001fee45 = 0x9a;
    *(uint8_t*)0x7fff001fee44 = 0xfa;
    *(uint8_t*)0x7fff001fee43 = 0xf1;
    *(uint8_t*)0x7fff001fee42 = 0xc6;
    *(uint8_t*)0x7fff001fee41 = 0x86;
    *(uint64_t*)0x7fff001fee40 = v4918;

    // 0x18080e9b2: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v5073;

    // 0x18080eab5: mov qword ptr [r15 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t135;
    *(uint8_t*)0x7fff001feec6 = t136;
    *(uint8_t*)0x7fff001feec5 = t137;
    *(uint8_t*)0x7fff001feec4 = t138;
    *(uint8_t*)0x7fff001feec3 = t139;
    *(uint8_t*)0x7fff001feec2 = t140;
    *(uint8_t*)0x7fff001feec1 = t141;
    *(uint64_t*)0x7fff001feec0 = v5387;

    // 0x18080eb62: mov qword ptr [r13 + 0x170], r14
    *(uint64_t*)0x7fff001fefb0 = v5591;

    // 0x18080eb9a: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v5656;

    // 0x18080eba5: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5677;

    // 0x1803ca700: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xa7;
    *(uint64_t*)0x7fff001fee38 = 0x1803ca705;

    // 0x1803ca70d: call 0x1801a2674
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xa7;
    *(uint64_t*)0x7fff001feff8 = 0x1803ca712;

    // 0x1801a2674: push r15
    *(uint8_t*)0x7fff001feff7 = t142;
    *(uint8_t*)0x7fff001feff6 = t143;
    *(uint8_t*)0x7fff001feff5 = t144;
    *(uint8_t*)0x7fff001feff4 = t145;
    *(uint8_t*)0x7fff001feff3 = t146;
    *(uint8_t*)0x7fff001feff2 = t147;
    *(uint8_t*)0x7fff001feff1 = t148;
    *(uint64_t*)0x7fff001feff0 = v5862;

    // 0x1801a2676: push r14
    *(uint8_t*)0x7fff001fefef = t149;
    *(uint8_t*)0x7fff001fefee = t150;
    *(uint8_t*)0x7fff001fefed = t151;
    *(uint8_t*)0x7fff001fefec = t152;
    *(uint8_t*)0x7fff001fefeb = t153;
    *(uint8_t*)0x7fff001fefea = t154;
    *(uint8_t*)0x7fff001fefe9 = t155;
    *(uint64_t*)0x7fff001fefe8 = v5866;

    // 0x1801a2678: push r13
    *(uint8_t*)0x7fff001fefe7 = t156;
    *(uint8_t*)0x7fff001fefe6 = t157;
    *(uint8_t*)0x7fff001fefe5 = t158;
    *(uint8_t*)0x7fff001fefe4 = t159;
    *(uint8_t*)0x7fff001fefe3 = t160;
    *(uint8_t*)0x7fff001fefe2 = t161;
    *(uint8_t*)0x7fff001fefe1 = t162;
    *(uint64_t*)0x7fff001fefe0 = v5886;

    // 0x1801a267a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v5876;

    // 0x1801a267c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t163;
    *(uint8_t*)0x7fff001fefd6 = t164;
    *(uint8_t*)0x7fff001fefd5 = t165;
    *(uint8_t*)0x7fff001fefd4 = t166;
    *(uint8_t*)0x7fff001fefd3 = t167;
    *(uint8_t*)0x7fff001fefd2 = t168;
    *(uint8_t*)0x7fff001fefd1 = t169;
    *(uint64_t*)0x7fff001fefd0 = v5882;

    // 0x1801a267d: push rdi
    *(uint8_t*)0x7fff001fefcf = t170;
    *(uint8_t*)0x7fff001fefce = t171;
    *(uint8_t*)0x7fff001fefcd = t172;
    *(uint8_t*)0x7fff001fefcc = t173;
    *(uint8_t*)0x7fff001fefcb = t174;
    *(uint8_t*)0x7fff001fefca = t175;
    *(uint8_t*)0x7fff001fefc9 = t176;
    *(uint64_t*)0x7fff001fefc8 = v5840;

    // 0x1801a267e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t177;
    *(uint8_t*)0x7fff001fefc6 = t178;
    *(uint8_t*)0x7fff001fefc5 = t179;
    *(uint8_t*)0x7fff001fefc4 = t180;
    *(uint8_t*)0x7fff001fefc3 = t181;
    *(uint8_t*)0x7fff001fefc2 = t182;
    *(uint8_t*)0x7fff001fefc1 = t183;
    *(uint64_t*)0x7fff001fefc0 = v5896;

    // 0x1801a267f: push rbx
    *(uint8_t*)0x7fff001fefbf = t184;
    *(uint8_t*)0x7fff001fefbe = t185;
    *(uint8_t*)0x7fff001fefbd = t186;
    *(uint8_t*)0x7fff001fefbc = t187;
    *(uint8_t*)0x7fff001fefbb = t188;
    *(uint8_t*)0x7fff001fefba = t189;
    *(uint8_t*)0x7fff001fefb9 = t190;
    *(uint64_t*)0x7fff001fefb8 = v5874;

    // 0x1801a26df: mov qword ptr [rcx], 0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x0;

    // 0x1801a26ee: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6024;

    // 0x1801a2734: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef5f = t191;
    *(uint8_t*)0x7fff001fef5e = t192;
    *(uint8_t*)0x7fff001fef5d = t193;
    *(uint8_t*)0x7fff001fef5c = t194;
    *(uint8_t*)0x7fff001fef5b = t195;
    *(uint8_t*)0x7fff001fef5a = t196;
    *(uint8_t*)0x7fff001fef59 = t197;
    *(uint64_t*)0x7fff001fef58 = v6145;

    // 0x1801a276c: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fefa7 = t198;
    *(uint8_t*)0x7fff001fefa6 = t199;
    *(uint8_t*)0x7fff001fefa5 = t200;
    *(uint8_t*)0x7fff001fefa4 = t201;
    *(uint8_t*)0x7fff001fefa3 = t202;
    *(uint8_t*)0x7fff001fefa2 = t203;
    *(uint8_t*)0x7fff001fefa1 = t204;
    *(uint64_t*)0x7fff001fefa0 = v6196;

    // 0x1801a277a: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x27;
    *(uint64_t*)0x7fff001fef18 = 0x1801a277c;

    // 0xf8f1a0a6ab2a55fa: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t205;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t205;

    // 0xf8f1a0a6ab2a55fc: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t206;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t206;

    // 0xf8f1a0a6ab2a55fe: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t207;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t207;

    // 0xf8f1a0a6ab2a5600: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t208;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t208;

    // 0xf8f1a0a6ab2a5602: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t209;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t209;

    // 0xf8f1a0a6ab2a5604: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t210;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t210;

    // 0xf8f1a0a6ab2a5606: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t211;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t211;

    // 0xf8f1a0a6ab2a5608: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t212;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t212;

    // 0xf8f1a0a6ab2a560a: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t213;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t213;

    // 0xf8f1a0a6ab2a560c: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t214;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t214;

    // 0xf8f1a0a6ab2a560e: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t215;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t215;

    // 0xf8f1a0a6ab2a5610: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t216;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t216;

    // 0xf8f1a0a6ab2a5612: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t217;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t217;

    // 0xf8f1a0a6ab2a5614: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t218;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t218;

    // 0xf8f1a0a6ab2a5616: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t219;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t219;

    // 0xf8f1a0a6ab2a5618: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t220;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t220;

    // 0xf8f1a0a6ab2a561a: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t221;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t221;

    // 0xf8f1a0a6ab2a561c: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t222;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t222;

    // 0xf8f1a0a6ab2a561e: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t223;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t223;

    // 0xf8f1a0a6ab2a5620: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t224;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t224;

    // 0xf8f1a0a6ab2a5622: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t225;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t225;

    // 0xf8f1a0a6ab2a5624: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t226;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t226;

    // 0xf8f1a0a6ab2a5626: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t227;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t227;

    // 0xf8f1a0a6ab2a5628: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t228;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t228;

    // 0xf8f1a0a6ab2a562a: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t229;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t229;

    // 0xf8f1a0a6ab2a562c: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t230;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t230;

    // 0xf8f1a0a6ab2a562e: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t231;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t231;

    // 0xf8f1a0a6ab2a5630: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t232;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t232;

    // 0xf8f1a0a6ab2a5632: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t233;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t233;

    // 0xf8f1a0a6ab2a5634: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t234;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t234;

    // 0xf8f1a0a6ab2a5636: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t235;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t235;

    // 0xf8f1a0a6ab2a5638: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t236;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t236;

    // 0xf8f1a0a6ab2a563a: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t237;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t237;

    // 0xf8f1a0a6ab2a563c: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t238;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t238;

    // 0xf8f1a0a6ab2a563e: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t239;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t239;

    // 0xf8f1a0a6ab2a5640: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t240;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t240;

    // 0xf8f1a0a6ab2a5642: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t241;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t241;

    // 0xf8f1a0a6ab2a5644: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t242;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t242;

    // 0xf8f1a0a6ab2a5646: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t243;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t243;

    // 0xf8f1a0a6ab2a5648: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t244;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t244;

    // 0xf8f1a0a6ab2a564a: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t245;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t245;

    // 0xf8f1a0a6ab2a564c: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t246;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t246;

    // 0xf8f1a0a6ab2a564e: add byte ptr [rax], al
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t247;
    *(uint8_t*)0xf8f1a0a6ab2a55fa = t247;
```
