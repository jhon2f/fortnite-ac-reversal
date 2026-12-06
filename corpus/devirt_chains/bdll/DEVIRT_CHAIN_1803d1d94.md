# Devirtualized pseudocode — chain bdll_1803d1d94

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d1d94` |
| seed | `0x1d325855edfe02a5` |
| insns_emulated | `4000` |
| expected_insns | `1583` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd4dc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1509 |
| raw mem_writes | 6197 |
| stmts after lifting | 3176 |
| constant-only writes before fold | 2210 |
| constant-only writes after fold  | 2210 |
| byte-stores coalesced | 161 |
| stmts killed by DCE | 1327 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.07 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd4de
```

## CSE common sub-expressions

```
    t1 = -(v4041)
    t2 = zext<?>(v4135)
    t3 = (v6754 - v6727)
    t4 = (v6756 + v6747)
    t5 = (v6803 + v6795)
    t6 = zext<?>(v8667)
    t7 = (v9039 - v9041)
    t8 = (v9132 - v9041)
    t9 = (v9134 + v9123)
   t10 = (v9171 + v9163)
   t11 = (v9236 - v9229)
   t12 = (v9238 + v9246)
   t13 = (v9367 - v9271)
   t14 = (v9423 + v9246)
   t15 = (v10971 * v10969)
   t16 = (v10977 >> 0x20)
   t17 = (v10986 >> 0x3c)
   t18 = (v10979 >> (zext<64>(extract<7:0>(v10988)) & 0x3f))
   t19 = (v10995 ^ v10973)
   t20 = (v11002 * v10969)
   t21 = (v11009 ^ v10967)
   t22 = (v11020 * v11013)
   t23 = -(v11022)
   t24 = (v11038 * v11013)
   t25 = -(v11040)
   t26 = (v11056 * v11013)
   t27 = -(v11058)
   t28 = (v11074 * v11013)
   t29 = -(v11076)
   t30 = (v11092 * v11013)
   t31 = (v11098 ^ v10967)
   t32 = (v11100 ^ v11094)
   t33 = (v11114 * v11013)
   t34 = (v11120 - v11116)
   t35 = extract<63:56>(v2059)
   t36 = extract<55:48>(v2059)
   t37 = extract<47:40>(v2059)
   t38 = extract<39:32>(v2059)
   t39 = extract<31:24>(v2059)
   t40 = extract<23:16>(v2059)
   t41 = extract<15:8>(v2059)
   t42 = extract<63:56>(v2050)
   t43 = extract<55:48>(v2050)
   t44 = extract<47:40>(v2050)
   t45 = extract<39:32>(v2050)
   t46 = extract<31:24>(v2050)
   t47 = extract<23:16>(v2050)
   t48 = extract<15:8>(v2050)
   t49 = extract<63:56>(v2056)
   t50 = extract<55:48>(v2056)
   t51 = extract<47:40>(v2056)
   t52 = extract<39:32>(v2056)
   t53 = extract<31:24>(v2056)
   t54 = extract<23:16>(v2056)
   t55 = extract<15:8>(v2056)
   t56 = extract<63:56>(v2048)
   t57 = extract<55:48>(v2048)
   t58 = extract<47:40>(v2048)
   t59 = extract<39:32>(v2048)
   t60 = extract<31:24>(v2048)
   t61 = extract<23:16>(v2048)
   t62 = extract<15:8>(v2048)
   t63 = extract<63:56>(v2049)
   t64 = extract<55:48>(v2049)
   t65 = extract<47:40>(v2049)
   t66 = extract<39:32>(v2049)
   t67 = extract<31:24>(v2049)
   t68 = extract<23:16>(v2049)
   t69 = extract<15:8>(v2049)
   t70 = extract<63:56>(v2055)
   t71 = extract<55:48>(v2055)
   t72 = extract<47:40>(v2055)
   t73 = extract<39:32>(v2055)
   t74 = extract<31:24>(v2055)
   t75 = extract<23:16>(v2055)
   t76 = extract<15:8>(v2055)
   t77 = extract<63:56>(v2054)
   t78 = extract<55:48>(v2054)
   t79 = extract<47:40>(v2054)
   t80 = extract<39:32>(v2054)
   t81 = extract<31:24>(v2054)
   t82 = extract<23:16>(v2054)
   t83 = extract<15:8>(v2054)
   t84 = extract<63:56>(v2051)
   t85 = extract<55:48>(v2051)
   t86 = extract<47:40>(v2051)
   t87 = extract<39:32>(v2051)
   t88 = extract<31:24>(v2051)
   t89 = extract<23:16>(v2051)
   t90 = extract<15:8>(v2051)
   t91 = extract<63:56>(v2247)
   t92 = extract<55:48>(v2247)
   t93 = extract<47:40>(v2247)
   t94 = extract<39:32>(v2247)
   t95 = extract<31:24>(v2247)
   t96 = extract<23:16>(v2247)
   t97 = extract<15:8>(v2247)
   t98 = extract<63:56>(v2058)
   t99 = extract<55:48>(v2058)
  t100 = extract<47:40>(v2058)
  t101 = extract<39:32>(v2058)
  t102 = extract<31:24>(v2058)
  t103 = extract<23:16>(v2058)
  t104 = extract<15:8>(v2058)
  t105 = extract<63:56>(v2053)
  t106 = extract<55:48>(v2053)
  t107 = extract<47:40>(v2053)
  t108 = extract<39:32>(v2053)
  t109 = extract<31:24>(v2053)
  t110 = extract<23:16>(v2053)
  t111 = extract<15:8>(v2053)
  t112 = extract<63:56>(v2057)
  t113 = extract<55:48>(v2057)
  t114 = extract<47:40>(v2057)
  t115 = extract<39:32>(v2057)
  t116 = extract<31:24>(v2057)
  t117 = extract<23:16>(v2057)
  t118 = extract<15:8>(v2057)
  t119 = extract<63:56>(v4082)
  t120 = extract<55:48>(v4082)
  t121 = extract<47:40>(v4082)
  t122 = extract<39:32>(v4082)
  t123 = extract<31:24>(v4082)
  t124 = extract<23:16>(v4082)
  t125 = extract<15:8>(v4082)
  t126 = extract<63:56>(v4108)
  t127 = extract<55:48>(v4108)
  t128 = extract<47:40>(v4108)
  t129 = extract<39:32>(v4108)
  t130 = extract<31:24>(v4108)
  t131 = extract<23:16>(v4108)
  t132 = extract<15:8>(v4108)
  t133 = extract<63:56>(v4121)
  t134 = extract<55:48>(v4121)
  t135 = extract<47:40>(v4121)
  t136 = extract<39:32>(v4121)
  t137 = extract<31:24>(v4121)
  t138 = extract<23:16>(v4121)
  t139 = extract<15:8>(v4121)
  t140 = extract<15:0>(v2055)
  t141 = zext<?>(v4134)
  t142 = extract<63:56>(v4143)
  t143 = extract<55:48>(v4143)
  t144 = extract<47:40>(v4143)
  t145 = extract<39:32>(v4143)
  t146 = extract<31:24>(v4143)
  t147 = extract<23:16>(v4143)
  t148 = extract<15:8>(v4143)
  t149 = extract<63:56>(v4169)
  t150 = extract<55:48>(v4169)
  t151 = extract<47:40>(v4169)
  t152 = extract<39:32>(v4169)
  t153 = extract<31:24>(v4169)
  t154 = extract<23:16>(v4169)
  t155 = extract<15:8>(v4169)
  t156 = extract<63:56>(v4057)
  t157 = extract<55:48>(v4057)
  t158 = extract<47:40>(v4057)
  t159 = extract<39:32>(v4057)
  t160 = extract<31:24>(v4057)
  t161 = extract<23:16>(v4057)
  t162 = extract<15:8>(v4057)
  t163 = extract<63:56>(v9217)
  t164 = extract<55:48>(v9217)
  t165 = extract<47:40>(v9217)
  t166 = extract<39:32>(v9217)
  t167 = extract<31:24>(v9217)
  t168 = extract<23:16>(v9217)
  t169 = extract<15:8>(v9217)
  t170 = extract<63:56>(v9625)
  t171 = extract<55:48>(v9625)
  t172 = extract<47:40>(v9625)
  t173 = extract<39:32>(v9625)
  t174 = extract<31:24>(v9625)
  t175 = extract<23:16>(v9625)
  t176 = extract<15:8>(v9625)
  t177 = extract<63:56>(v10829)
  t178 = extract<55:48>(v10829)
  t179 = extract<47:40>(v10829)
  t180 = extract<39:32>(v10829)
  t181 = extract<31:24>(v10829)
  t182 = extract<23:16>(v10829)
  t183 = extract<15:8>(v10829)
  t184 = extract<63:56>(v10833)
  t185 = extract<55:48>(v10833)
  t186 = extract<47:40>(v10833)
  t187 = extract<39:32>(v10833)
  t188 = extract<31:24>(v10833)
  t189 = extract<23:16>(v10833)
  t190 = extract<15:8>(v10833)
  t191 = extract<63:56>(v10849)
  t192 = extract<55:48>(v10849)
  t193 = extract<47:40>(v10849)
  t194 = extract<39:32>(v10849)
  t195 = extract<31:24>(v10849)
  t196 = extract<23:16>(v10849)
  t197 = extract<15:8>(v10849)
  t198 = extract<63:56>(v10807)
  t199 = extract<55:48>(v10807)
  t200 = extract<47:40>(v10807)
  t201 = extract<39:32>(v10807)
  t202 = extract<31:24>(v10807)
  t203 = extract<23:16>(v10807)
  t204 = extract<15:8>(v10807)
  t205 = extract<63:56>(v10841)
  t206 = extract<55:48>(v10841)
  t207 = extract<47:40>(v10841)
  t208 = extract<39:32>(v10841)
  t209 = extract<31:24>(v10841)
  t210 = extract<23:16>(v10841)
  t211 = extract<15:8>(v10841)
  t212 = extract<7:0>(v11116)
  t213 = (0x2 * extract<7:0>(v11116))
  t214 = (0x3 * extract<7:0>(v11116))
  t215 = (0x4 * extract<7:0>(v11116))
  t216 = (0x5 * extract<7:0>(v11116))
  t217 = (0x6 * extract<7:0>(v11116))
  t218 = (0x7 * extract<7:0>(v11116))
  t219 = (0x8 * extract<7:0>(v11116))
  t220 = (0x9 * extract<7:0>(v11116))
  t221 = (0xa * extract<7:0>(v11116))
  t222 = (0xb * extract<7:0>(v11116))
  t223 = (0xc * extract<7:0>(v11116))
  t224 = (0xd * extract<7:0>(v11116))
  t225 = (0xe * extract<7:0>(v11116))
  t226 = (0xf * extract<7:0>(v11116))
  t227 = (0x10 * extract<7:0>(v11116))
  t228 = (0x11 * extract<7:0>(v11116))
  t229 = (0x12 * extract<7:0>(v11116))
  t230 = (0x13 * extract<7:0>(v11116))
  t231 = (0x14 * extract<7:0>(v11116))
  t232 = (0x15 * extract<7:0>(v11116))
  t233 = (0x16 * extract<7:0>(v11116))
  t234 = (0x17 * extract<7:0>(v11116))
  t235 = (0x18 * extract<7:0>(v11116))
  t236 = (0x19 * extract<7:0>(v11116))
  t237 = (0x1a * extract<7:0>(v11116))
  t238 = (0x1b * extract<7:0>(v11116))
  t239 = (0x1c * extract<7:0>(v11116))
  t240 = (0x1d * extract<7:0>(v11116))
  t241 = (0x1e * extract<7:0>(v11116))
  t242 = (0x1f * extract<7:0>(v11116))
  t243 = (0x20 * extract<7:0>(v11116))
  t244 = (0x21 * extract<7:0>(v11116))
  t245 = (0x22 * extract<7:0>(v11116))
  t246 = (0x23 * extract<7:0>(v11116))
  t247 = (0x24 * extract<7:0>(v11116))
  t248 = (0x25 * extract<7:0>(v11116))
  t249 = (0x26 * extract<7:0>(v11116))
  t250 = (0x27 * extract<7:0>(v11116))
  t251 = (0x28 * extract<7:0>(v11116))
  t252 = (0x29 * extract<7:0>(v11116))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180923db6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815906ba: mov rbp, rsp
    rbp = v2770;

    // 0x1815906c4: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x1815906d6: mov rax, rdi
    rax = v2792;

    // 0x1815906e4: mov rcx, rdi
    rcx = v2792;

    // 0x1815906ff: or rdx, rax
    rdx = v2838;

    // 0x18159070c: mov r9, rdi
    r9 = v2792;

    // 0x18159070f: xor r9, rsi
    r9 = v2877;

    // 0x181590716: mov rax, r9
    rax = v2888;

    // 0x18159071d: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x181590730: mov r8, r9
    r8 = v2888;

    // 0x18159074b: mov r11, rdi
    r11 = v2792;

    // 0x18159074e: xor r11, r10
    r11 = v2947;

    // 0x181590755: mov rax, r11
    rax = v2958;

    // 0x18159075c: mov r9, r11
    r9 = v2958;

    // 0x181590782: mov r10, rdi
    r10 = v2792;

    // 0x181590785: xor r10, rsi
    r10 = v3013;

    // 0x18159078c: mov rax, r10
    rax = v3024;

    // 0x181590793: mov r11, r10
    r11 = v3024;

    // 0x1815907d3: mov r15, r9
    r15 = v3077;

    // 0x1815907db: or rcx, rax
    rcx = v3063;

    // 0x1815907ec: mov r11, rdi
    r11 = v2792;

    // 0x1815907ef: xor r11, r10
    r11 = v3125;

    // 0x1815907f6: mov rax, r11
    rax = v3136;

    // 0x1815907fd: mov rbx, r11
    rbx = v3136;

    // 0x18159083a: imul r15, rax
    r15 = v3101;

    // 0x181590868: mov r10, r13
    r10 = v2901;

    // 0x18159087b: mov r12, rdi
    r12 = v2792;

    // 0x181590891: mov r8, rdi
    r8 = v2792;

    // 0x1815908ba: or r13, rax
    r13 = v3337;

    // 0x1815908bf: mov rax, r12
    rax = v3313;

    // 0x1815908e4: or r13, rax
    r13 = v3472;

    // 0x1815908f1: mov r8, r12
    r8 = v3313;

    // 0x1815908f4: xor r8, rsi
    r8 = v3486;

    // 0x1815908fb: mov rax, r8
    rax = v3497;

    // 0x181590906: mov rdi, r8
    rdi = v3497;

    // 0x181590925: mov r8, r12
    r8 = v3313;

    // 0x181590928: xor r8, rsi
    r8 = v3549;

    // 0x18159092f: mov rax, r8
    rax = v3560;

    // 0x181590936: mov r11, r8
    r11 = v3560;

    // 0x18159094b: mov r8, r9
    r8 = v3077;

    // 0x181590954: mov r9, rdi
    r9 = v3545;

    // 0x18159097a: mov rax, r12
    rax = v3313;

    // 0x18159097d: xor rax, rdi
    rax = v3652;

    // 0x181590984: mov rsi, rax
    rsi = v3663;

    // 0x18159098b: mov r11, rax
    r11 = v3663;

    // 0x1815909d2: mov rax, r12
    rax = v3313;

    // 0x1815909d5: xor rax, r14
    rax = v3761;

    // 0x1815909dc: mov rdi, rax
    rdi = v3772;

    // 0x1815909e3: mov r11, rax
    r11 = v3772;

    // 0x181590a36: add r13, r8
    r13 = v3892;

    // 0x181590a39: mov r9, qword ptr [rbp - 0x78]
    r9 = v3298;

    // 0x181590a4b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2901;

    // 0x181590a72: sub rsi, r13
    rsi = v3951;

    // 0x181590a79: mov r8, rcx
    r8 = v3947;

    // 0x181590a83: lea rax, [r15 + r13]
    rax = v3234;

    // 0x181590a87: add rax, rsi
    rax = v3984;

    // 0x181590a9c: mov rcx, r12
    rcx = v3313;

    // 0x181590aa2: sub rcx, r13
    rcx = v4015;

    // 0x181590aa5: sub rcx, rsi
    rcx = v4023;

    // 0x181590aa8: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2673;

    // 0x181590aaf: mov rsi, qword ptr [r14 + 0x178]
    rsi = v2057;

    // 0x181590ab6: mov rdi, r12
    rdi = v3313;

    // 0x181590ab9: sub rdi, rsi
    rdi = t1;

    // 0x181590ac0: add rdi, rsi
    rdi = v4041;

    // 0x181590ac7: mov rsi, qword ptr [r14]
    rsi = v2710;

    // 0x181590ad1: mov rsi, qword ptr [r14 + 8]
    rsi = v2059;

    // 0x181590adc: mov rsi, qword ptr [r14 + 0x50]
    rsi = v2234;

    // 0x181590ae7: mov rsi, qword ptr [r14 + 0x78]
    rsi = v2048;

    // 0x181590af2: mov rsi, qword ptr [r14 + 0x80]
    rsi = v2049;

    // 0x181590b00: movzx esi, word ptr [r14 + 0xa0]
    rsi = t2;

    // 0x181590b0f: mov rsi, qword ptr [r14 + 0xb8]
    rsi = v2054;

    // 0x181590b1d: mov rsi, qword ptr [r14 + 0xc0]
    rsi = v2398;

    // 0x181590b28: mov rsi, qword ptr [r14 + 0x120]
    rsi = v2058;

    // 0x181590b79: sub rcx, r12
    rcx = v4245;

    // 0x181590b7c: mov r14, qword ptr [rbp - 0x88]
    r14 = v3212;

    // 0x181590b83: mov rsi, r14
    rsi = v4255;

    // 0x181590b86: imul rsi, rcx
    rsi = v4247;

    // 0x181590b91: add rsi, r12
    rsi = v4259;

    // 0x181590b94: mov r13, r12
    r13 = v3313;

    // 0x181590b9b: mov r12, r9
    r12 = v3908;

    // 0x181590ba8: sub r11, rcx
    r11 = v4293;

    // 0x181590baf: lea rax, [rsi + rcx]
    rax = v4275;

    // 0x181590bb3: add rax, r11
    rax = v4313;

    // 0x181590bbd: mov rdi, r13
    rdi = v4283;

    // 0x181590bd5: mov r15, rdi
    r15 = v4369;

    // 0x181590bdc: or rdx, r15
    rdx = v4325;

    // 0x181590bdf: mov r9, r13
    r9 = v4283;

    // 0x181590c12: add rdx, rsi
    rdx = v4431;

    // 0x181590c15: sub rdx, rcx
    rdx = v4463;

    // 0x181590c18: sub rdx, r11
    rdx = v4471;

    // 0x181590c25: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2901;

    // 0x181590c4d: mov rsi, r13
    rsi = v4283;

    // 0x181590c50: mov r9, qword ptr [rbp - 0x90]
    r9 = v4095;

    // 0x181590c64: sub rsi, rdi
    rsi = v4552;

    // 0x181590c77: add rcx, rdi
    rcx = v4578;

    // 0x181590c8f: add rsi, r8
    rsi = v4596;

    // 0x181590caf: mov r9, qword ptr [rbp - 0x28]
    r9 = v2820;

    // 0x181590cbd: or rdx, rax
    rdx = v4646;

    // 0x181590cc7: mov rcx, r8
    rcx = v4687;

    // 0x181590ccd: imul rcx, r14
    rcx = v4691;

    // 0x181590cd1: mov r10, r14
    r10 = v4255;

    // 0x181590cee: mov r11, qword ptr [rbp - 0x48]
    r11 = v3346;

    // 0x181590cf6: mov rdi, rsi
    rdi = v4754;

    // 0x181590cfd: or rax, rdi
    rax = v4728;

    // 0x181590d0e: mov r14, qword ptr [rbp - 0x40]
    r14 = v3427;

    // 0x181590d26: or rax, rdi
    rax = v4814;

    // 0x181590d29: mov rdx, r8
    rdx = v4687;

    // 0x181590d2f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3870;

    // 0x181590d3a: add rax, rdx
    rax = v4844;

    // 0x181590d4b: add rcx, rax
    rcx = v4705;

    // 0x181590d4e: sub rdx, rax
    rdx = v4866;

    // 0x181590d51: mov rax, qword ptr [rbp - 0x18]
    rax = v2901;

    // 0x181590d68: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3947;

    // 0x181590d94: or rcx, rax
    rcx = v4967;

    // 0x181590d9e: mov rax, r9
    rax = v5006;

    // 0x181590da4: imul rax, r10
    rax = v5010;

    // 0x181590dcb: or rcx, rdx
    rcx = v5034;

    // 0x181590df3: or rcx, rdx
    rcx = v5115;

    // 0x181590e00: add rcx, r9
    rcx = v5141;

    // 0x181590e0e: mov rdx, r8
    rdx = v5161;

    // 0x181590e14: add rax, rcx
    rax = v5022;

    // 0x181590e17: sub rdx, rcx
    rdx = v5165;

    // 0x181590e1a: mov r10, qword ptr [rbp - 0x18]
    r10 = v2901;

    // 0x181590e58: mov rdx, r8
    rdx = v5161;

    // 0x181590e5b: mov r12, qword ptr [rbp - 0x80]
    r12 = v4156;

    // 0x181590e62: mov rax, rdx
    rax = v5269;

    // 0x181590e65: mov r14, rdx
    r14 = v5269;

    // 0x181590e8c: mov rax, r8
    rax = v5161;

    // 0x181590e8f: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4095;

    // 0x181590eb2: imul rcx, rax
    rcx = v5341;

    // 0x181590ed9: imul rsi, rax
    rsi = v5302;

    // 0x181590edd: imul r9, rax
    r9 = v5399;

    // 0x181590ef5: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4283;

    // 0x181590f1f: mov r8, qword ptr [rbp - 0x28]
    r8 = v2820;

    // 0x181590f39: or r8, rax
    r8 = v5450;

    // 0x181590f43: mov rsi, rcx
    rsi = v5514;

    // 0x181590f49: imul rsi, qword ptr [rbp - 0x88]
    rsi = v5518;

    // 0x181590f51: mov r12, r8
    r12 = v5507;

    // 0x181590f73: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3346;

    // 0x181590f81: or rax, rdi
    rax = v5568;

    // 0x181590f8a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3427;

    // 0x181590fb7: or rax, rdi
    rax = v5668;

    // 0x181590fba: mov r11, rcx
    r11 = v5514;

    // 0x181590fc5: add r11, rax
    r11 = v5675;

    // 0x181590fce: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3298;

    // 0x181590fe3: mov r13, qword ptr [rbp - 0x90]
    r13 = v4095;

    // 0x181590ff0: sub rdi, r11
    rdi = v5745;

    // 0x181591004: add rcx, r11
    rcx = v5771;

    // 0x181591007: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3947;

    // 0x181591012: add rcx, rax
    rcx = v5773;

    // 0x18159102e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4334;

    // 0x181591035: mov r15, rdi
    r15 = v5834;

    // 0x18159103c: or r14, r15
    r14 = v5808;

    // 0x181591065: add r14, rsi
    r14 = v5887;

    // 0x18159106b: sub r14, r11
    r14 = v5902;

    // 0x18159106e: sub r14, rax
    r14 = v5910;

    // 0x181591092: mov r12, r10
    r12 = v5189;

    // 0x1815910b2: mov rdi, rax
    rdi = v5977;

    // 0x1815910c0: mov r10, rdx
    r10 = v5720;

    // 0x1815910c6: sub rdi, r11
    rdi = v6001;

    // 0x1815910c9: sub rax, r11
    rax = v5987;

    // 0x1815910cf: add rsi, r11
    rsi = v6025;

    // 0x1815910d2: mov r15, qword ptr [rbp - 0x20]
    r15 = v5425;

    // 0x1815910e1: add rdi, rcx
    rdi = v6009;

    // 0x1815910e8: sub rax, rdi
    rax = v6017;

    // 0x1815910eb: add rsi, rdi
    rsi = v6033;

    // 0x1815910fb: mov r13, qword ptr [rbp - 0x70]
    r13 = v4011;

    // 0x181591103: add rcx, rax
    rcx = v6086;

    // 0x181591125: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4283;

    // 0x18159113a: mov rax, qword ptr [rbp - 0x48]
    rax = v3346;

    // 0x181591147: or rcx, rax
    rcx = v6149;

    // 0x18159114d: mov rax, qword ptr [rbp - 0x40]
    rax = v3427;

    // 0x181591169: or rcx, rax
    rcx = v6215;

    // 0x181591183: mov rsi, rax
    rsi = v6250;

    // 0x181591186: mov r14, qword ptr [rbp - 0x80]
    r14 = v4156;

    // 0x181591195: add rsi, rdx
    rsi = v6270;

    // 0x18159119f: sub rbx, rsi
    rbx = v6294;

    // 0x1815911bd: mov rbx, r8
    rbx = v5781;

    // 0x1815911c0: sub rax, rcx
    rax = v6320;

    // 0x1815911c3: sub rax, rsi
    rax = v6342;

    // 0x1815911c6: add rdi, rsi
    rdi = v6328;

    // 0x1815911c9: add rdi, rcx
    rdi = v6358;

    // 0x1815911d0: add rdi, rax
    rdi = v6366;

    // 0x18159120b: mov rax, rcx
    rax = v6408;

    // 0x18159120e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5507;

    // 0x181591215: mov rcx, rdx
    rcx = v6429;

    // 0x181591218: mov r9, r11
    r9 = v6143;

    // 0x18159121b: sbb rcx, r11
    rcx = v6460;

    // 0x181591226: mov rdx, rax
    rdx = v6476;

    // 0x181591229: add rdx, rsi
    rdx = v6450;

    // 0x18159122c: mov r11, rsi
    r11 = v6450;

    // 0x18159122f: mov rsi, rcx
    rsi = v6472;

    // 0x18159126a: sbb r10, r9
    r10 = v6534;

    // 0x18159126d: sub r8, rax
    r8 = v6553;

    // 0x181591270: sbb r10, rcx
    r10 = v6561;

    // 0x18159127b: add r8, rdx
    r8 = v6482;

    // 0x181591294: mov r14, qword ptr [rbp - 0x38]
    r14 = v4713;

    // 0x1815912a4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4334;

    // 0x1815912aa: mov rcx, rdx
    rcx = v6661;

    // 0x1815912b1: or r14, rcx
    r14 = v6635;

    // 0x1815912e0: add r14, rax
    r14 = v6729;

    // 0x1815912f0: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4143;

    // 0x1815912f7: sub rcx, rdx
    rcx = t3;

    // 0x1815912fa: add rcx, rax
    rcx = t4;

    // 0x181591308: sub rcx, r15
    rcx = v6764;

    // 0x181591315: add rax, rcx
    rax = t5;

    // 0x181591318: mov r10, rax
    r10 = v6805;

    // 0x181591328: mov r15, r9
    r15 = v6462;

    // 0x18159132b: mov rcx, r9
    rcx = v6462;

    // 0x18159134f: add rcx, rdx
    rcx = v6848;

    // 0x181591363: mov rsi, r9
    rsi = v6462;

    // 0x181591366: xor rsi, rdx
    rsi = v6879;

    // 0x18159136d: mov rax, rsi
    rax = v6890;

    // 0x181591374: mov r8, rsi
    r8 = v6890;

    // 0x181591394: xor r9, rdi
    r9 = v6932;

    // 0x18159139b: mov rax, r9
    rax = v6941;

    // 0x1815913a2: mov rsi, r9
    rsi = v6941;

    // 0x1815913c7: mov r9, r15
    r9 = v6824;

    // 0x1815913ca: xor r9, rdi
    r9 = v6996;

    // 0x1815913d1: mov rax, r9
    rax = v7007;

    // 0x1815913d8: mov r11, r9
    r11 = v7007;

    // 0x18159142e: mov r8, r15
    r8 = v6824;

    // 0x181591431: xor r8, rdi
    r8 = v7114;

    // 0x181591438: mov rax, r8
    rax = v7125;

    // 0x18159143f: mov r9, r8
    r9 = v7125;

    // 0x181591468: mov r12, rcx
    r12 = v7193;

    // 0x181591479: mov r8, r15
    r8 = v6824;

    // 0x18159147c: xor r8, rdi
    r8 = v7208;

    // 0x181591483: mov rax, r8
    rax = v7219;

    // 0x18159148a: mov r9, r8
    r9 = v7219;

    // 0x1815914cc: mov rsi, r15
    rsi = v6824;

    // 0x1815914cf: xor rsi, r9
    rsi = v7307;

    // 0x1815914d6: mov rax, rsi
    rax = v7318;

    // 0x1815914dd: mov r8, rsi
    r8 = v7318;

    // 0x1815914fc: mov r11, r15
    r11 = v6824;

    // 0x1815914ff: xor r11, rdi
    r11 = v7360;

    // 0x181591506: mov rax, r11
    rax = v7371;

    // 0x18159150d: mov rsi, r11
    rsi = v7371;

    // 0x18159155e: mov r8, r15
    r8 = v6824;

    // 0x181591561: xor r8, rdi
    r8 = v7482;

    // 0x181591568: mov rax, r8
    rax = v7493;

    // 0x18159156f: mov r9, r8
    r9 = v7493;

    // 0x1815915ab: mov r8, r15
    r8 = v6824;

    // 0x1815915ae: xor r8, rdi
    r8 = v7570;

    // 0x1815915b5: mov rax, r8
    rax = v7581;

    // 0x1815915bc: mov r9, r8
    r9 = v7581;

    // 0x1815915fd: mov rdi, r15
    rdi = v6824;

    // 0x181591600: xor rdi, rsi
    rdi = v7665;

    // 0x181591607: mov rax, rdi
    rax = v7676;

    // 0x18159160e: mov r8, rdi
    r8 = v7676;

    // 0x18159162a: mov rcx, r8
    rcx = v7720;

    // 0x18159163a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3298;

    // 0x18159164e: sub r8, rdx
    r8 = v7769;

    // 0x181591655: add r8, rdx
    r8 = v7439;

    // 0x181591658: mov rax, rcx
    rax = v7727;

    // 0x18159165b: sub rax, r8
    rax = v7791;

    // 0x18159166b: mov rax, qword ptr [rbp - 0x30]
    rax = v3870;

    // 0x181591679: mov rdi, rcx
    rdi = v7831;

    // 0x181591686: mov r10, qword ptr [rbp - 0x88]
    r10 = v6043;

    // 0x18159168d: mov rbx, r10
    rbx = v7839;

    // 0x181591690: xor rbx, r14
    rbx = v7837;

    // 0x181591697: mov rdx, rbx
    rdx = v7850;

    // 0x18159169e: mov r11, qword ptr [rbp - 0x18]
    r11 = v2901;

    // 0x1815916a9: mov r9, rbx
    r9 = v7850;

    // 0x1815916b6: add rdi, r8
    rdi = v7783;

    // 0x1815916b9: mov r12, rdi
    r12 = v7902;

    // 0x1815916c6: mov r13, r10
    r13 = v7839;

    // 0x1815916c9: xor r13, rdi
    r13 = v7912;

    // 0x1815916d0: mov rdx, r13
    rdx = v7923;

    // 0x1815916d7: mov r8, r13
    r8 = v7923;

    // 0x1815916f5: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3947;

    // 0x18159170c: sub rdx, r12
    rdx = v8000;

    // 0x18159170f: mov r13, r12
    r13 = v7910;

    // 0x181591716: mov r12, rdx
    r12 = v8012;

    // 0x18159173b: mov r9, r10
    r9 = v7839;

    // 0x18159173e: xor r9, rdi
    r9 = v8041;

    // 0x181591745: mov rdx, r9
    rdx = v8052;

    // 0x18159174c: mov r11, r9
    r11 = v8052;

    // 0x181591759: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5787;

    // 0x181591760: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6100;

    // 0x181591767: mov rbx, qword ptr [rbp - 0x178]
    rbx = v6119;

    // 0x18159178e: mov rbx, rdx
    rbx = v8137;

    // 0x18159179f: mov r9, r10
    r9 = v7839;

    // 0x1815917a2: xor r9, rdi
    r9 = v8152;

    // 0x1815917a9: mov rdx, r9
    rdx = v8163;

    // 0x1815917b0: mov r11, r9
    r11 = v8163;

    // 0x181591808: xor r10, rdi
    r10 = v8264;

    // 0x18159180f: mov rdx, r10
    rdx = v8273;

    // 0x181591816: mov r11, r10
    r11 = v8273;

    // 0x18159182d: mov rcx, qword ptr [rbp - 0x170]
    rcx = v6378;

    // 0x181591842: sub r11, r13
    r11 = v8340;

    // 0x181591845: mov rsi, r13
    rsi = v8010;

    // 0x18159184f: sub r11, r12
    r11 = v8347;

    // 0x181591870: mov r10, r15
    r10 = v6824;

    // 0x181591873: xor r10, rdi
    r10 = v8397;

    // 0x18159187a: mov rdx, r10
    rdx = v8408;

    // 0x181591881: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2901;

    // 0x18159188b: mov r8, r10
    r8 = v8408;

    // 0x1815918a9: mov r10, r15
    r10 = v6824;

    // 0x1815918ac: xor r10, rdi
    r10 = v8471;

    // 0x1815918b3: mov rdx, r10
    rdx = v8482;

    // 0x1815918ba: mov r11, r10
    r11 = v8482;

    // 0x1815918dd: mov r14, qword ptr [rbp - 0x70]
    r14 = v4011;

    // 0x1815918ea: add r9, rsi
    r9 = v8355;

    // 0x1815918f7: sub r10, r9
    r10 = v8571;

    // 0x18159192d: mov r11, r15
    r11 = v6824;

    // 0x181591930: mov rsi, r15
    rsi = v6824;

    // 0x181591933: xor r11, rdi
    r11 = v8621;

    // 0x18159193a: mov rdx, r11
    rdx = v8634;

    // 0x181591941: mov r15, r11
    r15 = v8634;

    // 0x18159194e: movzx ecx, word ptr [rbp - 0xa8]
    rcx = t6;

    // 0x18159195c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7061;

    // 0x181591980: mov rbx, rdx
    rbx = v8714;

    // 0x181591991: mov r15, rsi
    r15 = v8625;

    // 0x181591994: xor r15, rdi
    r15 = v8729;

    // 0x18159199b: mov rdx, r15
    rdx = v8740;

    // 0x1815919a2: mov r11, r15
    r11 = v8740;

    // 0x1815919dd: mov r11, rsi
    r11 = v8625;

    // 0x1815919e0: xor r11, rbx
    r11 = v8824;

    // 0x1815919e7: mov rsi, r11
    rsi = v8835;

    // 0x1815919ee: mov rdx, r11
    rdx = v8835;

    // 0x1815919f8: shr rdx, cl
    rdx = v8852;

    // 0x181591a02: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6780;

    // 0x181591a06: add rax, rcx
    rax = v8868;

    // 0x181591a09: mov rcx, qword ptr [rbp - 0x180]
    rcx = v6860;

    // 0x181591a10: mov rsi, qword ptr [rbp - 0x168]
    rsi = v7076;

    // 0x181591a25: sub rdx, qword ptr [rbp - 0x138]
    rdx = v8906;

    // 0x181591a2c: sub rdx, qword ptr [rbp - 0x140]
    rdx = v8913;

    // 0x181591a33: sub rdx, r13
    rdx = v8921;

    // 0x181591a36: sub rdx, r10
    rdx = v8929;

    // 0x181591a46: add r9, qword ptr [rbp - 0x130]
    r9 = v4069;

    // 0x181591a4d: add r9, r10
    r9 = v8955;

    // 0x181591a68: mov r10, rdx
    r10 = v8983;

    // 0x181591a72: add rcx, rax
    rcx = v8973;

    // 0x181591a79: mov r11, qword ptr [rbp - 0x18]
    r11 = v2901;

    // 0x181591a85: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v4108;

    // 0x181591a8c: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v4169;

    // 0x181591a93: sub r8, rsi
    r8 = t7;

    // 0x181591a98: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7641;

    // 0x181591ab7: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7421;

    // 0x181591abf: mov r9, qword ptr [rbp - 0x30]
    r9 = v7813;

    // 0x181591ad8: mov r13, qword ptr [rbp - 0x128]
    r13 = v4143;

    // 0x181591adf: mov rdx, r13
    rdx = v9130;

    // 0x181591ae2: sub rdx, rsi
    rdx = t8;

    // 0x181591ae5: add rdx, rcx
    rdx = t9;

    // 0x181591ae8: mov r14, qword ptr [rbp - 0x58]
    r14 = v8528;

    // 0x181591af3: sub rdx, rax
    rdx = v9142;

    // 0x181591b00: add rcx, rdx
    rcx = t10;

    // 0x181591b03: lea rdx, [rax + rsi]
    rdx = v9041;

    // 0x181591b07: sub r8, rax
    r8 = v9043;

    // 0x181591b0a: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v8581;

    // 0x181591b15: add rdx, rcx
    rdx = v9181;

    // 0x181591b18: sub r8, rcx
    r8 = v9183;

    // 0x181591b1f: add r8, rdx
    r8 = v9197;

    // 0x181591b2c: mov rcx, r11
    rcx = v9026;

    // 0x181591b32: mov r11, qword ptr [rbp - 0x1c0]
    r11 = v4121;

    // 0x181591b39: sub r11, rax
    r11 = t11;

    // 0x181591b46: add r11, rdx
    r11 = t12;

    // 0x181591b49: mov rsi, rdi
    rsi = v9092;

    // 0x181591b5d: add rax, rsi
    rax = v9229;

    // 0x181591b75: add rsi, rcx
    rsi = v9297;

    // 0x181591b78: sub r11, rsi
    r11 = v9248;

    // 0x181591b7b: mov rsi, r11
    rsi = v9309;

    // 0x181591b82: mov rdi, qword ptr [rbp - 0x198]
    rdi = v5457;

    // 0x181591b8c: sub rdi, rcx
    rdi = v9325;

    // 0x181591b8f: sub rdi, rsi
    rdi = v9333;

    // 0x181591b92: mov r9, rdi
    r9 = v9341;

    // 0x181591ba2: mov r12, qword ptr [rbp - 0x80]
    r12 = v7982;

    // 0x181591baa: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v4082;

    // 0x181591bb1: sub r9, rax
    r9 = t13;

    // 0x181591bb4: sub r9, rcx
    r9 = v9369;

    // 0x181591bb7: sub r9, rsi
    r9 = v9377;

    // 0x181591bba: add rsi, rdi
    rsi = v9363;

    // 0x181591bbd: sub r9, rdi
    r9 = v9385;

    // 0x181591bc0: sub r11, rsi
    r11 = v9309;

    // 0x181591bc3: mov rdi, r11
    rdi = v9409;

    // 0x181591bca: sub r9, rdi
    r9 = v9401;

    // 0x181591bcd: add r9, rdx
    r9 = t14;

    // 0x181591bd0: add rcx, rax
    rcx = v9271;

    // 0x181591bd3: add rcx, rsi
    rcx = v9439;

    // 0x181591bd6: sub r11, rdi
    r11 = v9409;

    // 0x181591bd9: add rcx, rdi
    rcx = v9447;

    // 0x181591be0: sub r11, r9
    r11 = v9455;

    // 0x181591be3: add rcx, r9
    rcx = v9463;

    // 0x181591bf3: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8983;

    // 0x181591bfe: add r9, r11
    r9 = v9493;

    // 0x181591c01: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3839;

    // 0x181591c0f: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4283;

    // 0x181591c16: sub r13, r11
    r13 = v9130;

    // 0x181591c20: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2673;

    // 0x181591c27: mov rax, qword ptr [rbp - 0x20]
    rax = v9007;

    // 0x181591c43: or rsi, rbx
    rsi = v9191;

    // 0x181591c46: mov r8, rsi
    r8 = v9587;

    // 0x181591c49: or r8, r12
    r8 = v9361;

    // 0x181591c4c: mov rcx, r12
    rcx = v9361;

    // 0x181591c4f: or r8, rax
    r8 = v9580;

    // 0x181591c52: or r8, r14
    r8 = v9605;

    // 0x181591c55: imul r8, r13
    r8 = v9526;

    // 0x181591c59: mov rax, r11
    rax = v9524;

    // 0x181591c5c: add r8, r11
    r8 = v9619;

    // 0x181591c5f: mov r11, qword ptr [rbp - 0x1d0]
    r11 = v4195;

    // 0x181591c6a: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v4182;

    // 0x181591c7b: mov rax, qword ptr [rbp - 0x70]
    rax = v4011;

    // 0x181591c91: mov r13, qword ptr [rbp - 0x40]
    r13 = v7193;

    // 0x181591ca2: mov r12, qword ptr [rbp - 0x78]
    r12 = v3298;

    // 0x181591cb2: mov r10, rdx
    r10 = v9720;

    // 0x181591ccb: mov rbx, qword ptr [rbp - 0x60]
    rbx = v8137;

    // 0x181591cd9: mov r14, qword ptr [rbp - 0x38]
    r14 = v8714;

    // 0x181591cfa: mov rax, rcx
    rax = v9603;

    // 0x181591cfd: or rax, r13
    rax = v9689;

    // 0x181591d00: or rax, r10
    rax = v9727;

    // 0x181591d03: or rax, r14
    rax = v9789;

    // 0x181591d06: or rax, rdx
    rax = v9825;

    // 0x181591d09: or rax, rbx
    rax = v9760;

    // 0x181591d13: mov r12, rdx
    r12 = v9885;

    // 0x181591d16: add r12, rdi
    r12 = v9880;

    // 0x181591d19: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5507;

    // 0x181591d1d: add rax, rdx
    rax = v9899;

    // 0x181591d24: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4283;

    // 0x181591d2e: mov r13, qword ptr [rbp - 0xe8]
    r13 = v2673;

    // 0x181591d3c: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4095;

    // 0x181591d4d: mov r9, r14
    r9 = v9920;

    // 0x181591d53: mov rax, rdx
    rax = v9899;

    // 0x181591d56: mov r11, qword ptr [rbp - 0x68]
    r11 = v7421;

    // 0x181591d5e: sub rdi, r11
    rdi = v9953;

    // 0x181591d77: add rax, rdi
    rax = v9971;

    // 0x181591d7a: sub r9, rdi
    r9 = v9963;

    // 0x181591d7d: mov r15, qword ptr [rbp - 0x1a8]
    r15 = v5543;

    // 0x181591d84: sub r15, r11
    r15 = v10019;

    // 0x181591d87: add r15, qword ptr [rbp - 0x88]
    r15 = v10021;

    // 0x181591d8e: sub r15, rbx
    r15 = v10029;

    // 0x181591d91: mov rdi, r9
    rdi = v10011;

    // 0x181591d99: add rax, rdi
    rax = v10003;

    // 0x181591d9c: sub r15, rdi
    r15 = v10037;

    // 0x181591d9f: sub r9, rdi
    r9 = v10011;

    // 0x181591da6: add rax, r15
    rax = v10051;

    // 0x181591da9: sub r9, r15
    r9 = v10067;

    // 0x181591dac: or rsi, qword ptr [rbp - 0x58]
    rsi = v8528;

    // 0x181591db4: add r9, rax
    r9 = v10079;

    // 0x181591db7: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v4221;

    // 0x181591dbe: sub rdi, r14
    rdi = v10114;

    // 0x181591dc1: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4208;

    // 0x181591dcd: sbb rsi, rcx
    rsi = v10124;

    // 0x181591dd7: mov r10, qword ptr [rbp - 0x40]
    r10 = v9689;

    // 0x181591ddb: mov rbx, r10
    rbx = v10147;

    // 0x181591de6: mov rsi, r10
    rsi = v10155;

    // 0x181591de9: add rsi, r14
    rsi = v9920;

    // 0x181591dec: mov r11, rbx
    r11 = v10151;

    // 0x181591df3: mov r15, r10
    r15 = v10155;

    // 0x181591df9: sbb rcx, rbx
    rcx = v10126;

    // 0x181591e03: mov r8, qword ptr [rbp - 0x190]
    r8 = v6408;

    // 0x181591e0a: sub r8, r14
    r8 = v10208;

    // 0x181591e0d: mov rax, qword ptr [rbp - 0x188]
    rax = v6429;

    // 0x181591e14: sbb rax, 0
    rax = v10218;

    // 0x181591e18: sub r8, r10
    r8 = v10210;

    // 0x181591e1b: sbb rax, rbx
    rax = v10220;

    // 0x181591e1e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9825;

    // 0x181591e2a: add rsi, r8
    rsi = v10250;

    // 0x181591e30: sub r15, r8
    r15 = v10181;

    // 0x181591e33: sbb rcx, rax
    rcx = v10189;

    // 0x181591e36: mov rdx, rax
    rdx = v10246;

    // 0x181591e39: add r15, rdi
    r15 = v10116;

    // 0x181591e47: mov rdi, rcx
    rdi = v10296;

    // 0x181591e4a: mov rax, qword ptr [rbp - 0x70]
    rax = v9720;

    // 0x181591e56: add rsi, rax
    rsi = v10323;

    // 0x181591e5c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9901;

    // 0x181591e67: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6513;

    // 0x181591e6e: sub rcx, r14
    rcx = v10356;

    // 0x181591e71: mov r14, qword ptr [rbp - 0xd8]
    r14 = v6534;

    // 0x181591e78: sbb r14, 0
    r14 = v10366;

    // 0x181591e83: sub rcx, r10
    rcx = v10358;

    // 0x181591e86: sbb r14, rbx
    r14 = v10368;

    // 0x181591e90: sub rcx, r8
    rcx = v10387;

    // 0x181591e93: sbb r14, rdx
    r14 = v10395;

    // 0x181591e96: sub rcx, rax
    rcx = v10414;

    // 0x181591e99: sbb r14, rdi
    r14 = v10422;

    // 0x181591e9c: mov r8, qword ptr [rbp - 0x80]
    r8 = v7982;

    // 0x181591ea8: add rsi, rcx
    rsi = v10452;

    // 0x181591eae: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9789;

    // 0x181591eb2: or rdx, qword ptr [rbp - 0x60]
    rdx = v9760;

    // 0x181591eb6: sub r15, rax
    r15 = v10288;

    // 0x181591eb9: mov rax, qword ptr [rbp - 0x28]
    rax = v10296;

    // 0x181591ebd: sbb rax, rdi
    rax = v10489;

    // 0x181591ec0: sub r15, rcx
    r15 = v10481;

    // 0x181591ec3: sbb rax, r14
    rax = v10491;

    // 0x181591ece: add r15, rsi
    r15 = v10456;

    // 0x181591f0b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7421;

    // 0x181591f2b: add rcx, rdx
    rcx = v10604;

    // 0x181591f33: sub rdx, rcx
    rdx = v10600;

    // 0x181591f40: add rsi, rdx
    rsi = v10626;

    // 0x181591f48: or r8, qword ptr [rbp - 0x58]
    r8 = v8528;

    // 0x181591f4c: sub rdx, rsi
    rdx = v10618;

    // 0x181591f59: add rdi, rdx
    rdi = v10655;

    // 0x181591f60: sub rdx, rdi
    rdx = v10647;

    // 0x181591f6d: add r8, rdx
    r8 = v10677;

    // 0x181591f78: sub rdx, r8
    rdx = v10669;

    // 0x181591f85: add r9, rdx
    r9 = v10699;

    // 0x181591f90: add rax, qword ptr [rbp - 0x90]
    rax = v4095;

    // 0x181591f97: add rax, rcx
    rax = v10713;

    // 0x181591f9a: add rax, rsi
    rax = v10721;

    // 0x181591f9d: add rax, rdi
    rax = v10729;

    // 0x181591fa0: add rax, r8
    rax = v10737;

    // 0x181591fa3: add rax, r9
    rax = v10745;

    // 0x181591fb7: mov r12, r13
    r12 = v9930;

    // 0x181591fc1: pop rbp
    rbp = v2057;

    // 0x1803d37e2: mov rsp, r12
    rsp = v10779;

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
    rcx = v9217;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9507;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9625;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    zmm1 = 0x10;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10106;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v10823;

    // 0x180185aa0: mov rbx, rcx
    rbx = v10821;

    // 0x180185aad: mov rdx, rcx
    rdx = v10821;

    // 0x180185ab0: imul rdx, rax
    rdx = t15;

    // 0x180185ab4: mov r15, rdx
    r15 = v10973;

    // 0x180185ab7: shr r15, 0x20
    r15 = t16;

    // 0x180185abb: mov rcx, rdx
    rcx = v10973;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t17;

    // 0x180185ac2: shr r15, cl
    r15 = t18;

    // 0x180185ac5: xor r15, rdx
    r15 = t19;

    // 0x180185ac8: imul r15, rax
    r15 = t20;

    // 0x180185acc: xor r15, rbx
    r15 = t21;

    // 0x180185ad9: imul rax, r15
    rax = t22;

    // 0x180185ae4: neg rax
    rax = t23;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t24;

    // 0x180185b00: neg rax
    rax = t25;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t26;

    // 0x180185b1c: neg rax
    rax = t27;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t28;

    // 0x180185b38: neg rax
    rax = t29;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t30;

    // 0x180185b57: xor r8, rbx
    r8 = t31;

    // 0x180185b5a: xor r8, rax
    r8 = t32;

    // 0x180185b67: imul rax, r15
    rax = t33;

    // 0x180185b72: sub r9, rax
    r9 = t34;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t35;
    *(uint8_t*)0x7fff001fee4e = t36;
    *(uint8_t*)0x7fff001fee4d = t37;
    *(uint8_t*)0x7fff001fee4c = t38;
    *(uint8_t*)0x7fff001fee4b = t39;
    *(uint8_t*)0x7fff001fee4a = t40;
    *(uint8_t*)0x7fff001fee49 = t41;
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
    *(uint8_t*)0x7fff001fee7f = t42;
    *(uint8_t*)0x7fff001fee7e = t43;
    *(uint8_t*)0x7fff001fee7d = t44;
    *(uint8_t*)0x7fff001fee7c = t45;
    *(uint8_t*)0x7fff001fee7b = t46;
    *(uint8_t*)0x7fff001fee7a = t47;
    *(uint8_t*)0x7fff001fee79 = t48;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t49;
    *(uint8_t*)0x7fff001fee26 = t50;
    *(uint8_t*)0x7fff001fee25 = t51;
    *(uint8_t*)0x7fff001fee24 = t52;
    *(uint8_t*)0x7fff001fee23 = t53;
    *(uint8_t*)0x7fff001fee22 = t54;
    *(uint8_t*)0x7fff001fee21 = t55;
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
    *(uint8_t*)0x7fff001feebf = t56;
    *(uint8_t*)0x7fff001feebe = t57;
    *(uint8_t*)0x7fff001feebd = t58;
    *(uint8_t*)0x7fff001feebc = t59;
    *(uint8_t*)0x7fff001feebb = t60;
    *(uint8_t*)0x7fff001feeba = t61;
    *(uint8_t*)0x7fff001feeb9 = t62;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t63;
    *(uint8_t*)0x7fff001feec6 = t64;
    *(uint8_t*)0x7fff001feec5 = t65;
    *(uint8_t*)0x7fff001feec4 = t66;
    *(uint8_t*)0x7fff001feec3 = t67;
    *(uint8_t*)0x7fff001feec2 = t68;
    *(uint8_t*)0x7fff001feec1 = t69;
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
    *(uint8_t*)0x7fff001feee7 = t70;
    *(uint8_t*)0x7fff001feee6 = t71;
    *(uint8_t*)0x7fff001feee5 = t72;
    *(uint8_t*)0x7fff001feee4 = t73;
    *(uint8_t*)0x7fff001feee3 = t74;
    *(uint8_t*)0x7fff001feee2 = t75;
    *(uint8_t*)0x7fff001feee1 = t76;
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
    *(uint8_t*)0x7fff001feeff = t77;
    *(uint8_t*)0x7fff001feefe = t78;
    *(uint8_t*)0x7fff001feefd = t79;
    *(uint8_t*)0x7fff001feefc = t80;
    *(uint8_t*)0x7fff001feefb = t81;
    *(uint8_t*)0x7fff001feefa = t82;
    *(uint8_t*)0x7fff001feef9 = t83;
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
    *(uint8_t*)0x7fff001fef0f = t84;
    *(uint8_t*)0x7fff001fef0e = t85;
    *(uint8_t*)0x7fff001fef0d = t86;
    *(uint8_t*)0x7fff001fef0c = t87;
    *(uint8_t*)0x7fff001fef0b = t88;
    *(uint8_t*)0x7fff001fef0a = t89;
    *(uint8_t*)0x7fff001fef09 = t90;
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
    *(uint8_t*)0x7fff001fef37 = t91;
    *(uint8_t*)0x7fff001fef36 = t92;
    *(uint8_t*)0x7fff001fef35 = t93;
    *(uint8_t*)0x7fff001fef34 = t94;
    *(uint8_t*)0x7fff001fef33 = t95;
    *(uint8_t*)0x7fff001fef32 = t96;
    *(uint8_t*)0x7fff001fef31 = t97;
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
    *(uint8_t*)0x7fff001fef67 = t98;
    *(uint8_t*)0x7fff001fef66 = t99;
    *(uint8_t*)0x7fff001fef65 = t100;
    *(uint8_t*)0x7fff001fef64 = t101;
    *(uint8_t*)0x7fff001fef63 = t102;
    *(uint8_t*)0x7fff001fef62 = t103;
    *(uint8_t*)0x7fff001fef61 = t104;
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
    *(uint8_t*)0x7fff001fef7f = t105;
    *(uint8_t*)0x7fff001fef7e = t106;
    *(uint8_t*)0x7fff001fef7d = t107;
    *(uint8_t*)0x7fff001fef7c = t108;
    *(uint8_t*)0x7fff001fef7b = t109;
    *(uint8_t*)0x7fff001fef7a = t110;
    *(uint8_t*)0x7fff001fef79 = t111;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t112;
    *(uint8_t*)0x7fff001fefbe = t113;
    *(uint8_t*)0x7fff001fefbd = t114;
    *(uint8_t*)0x7fff001fefbc = t115;
    *(uint8_t*)0x7fff001fefbb = t116;
    *(uint8_t*)0x7fff001fefba = t117;
    *(uint8_t*)0x7fff001fefb9 = t118;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d1dab: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180923dc7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180923dd8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1815906b9: push rbp
    *(uint8_t*)0x7fff001fee37 = t112;
    *(uint8_t*)0x7fff001fee36 = t113;
    *(uint8_t*)0x7fff001fee35 = t114;
    *(uint8_t*)0x7fff001fee34 = t115;
    *(uint8_t*)0x7fff001fee33 = t116;
    *(uint8_t*)0x7fff001fee32 = t117;
    *(uint8_t*)0x7fff001fee31 = t118;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815906dc: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2798;

    // 0x1815906eb: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x1815906f2: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18159081f: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x181590826: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181590833: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3212;

    // 0x18159084d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb8db152377aa3765;

    // 0x181590853: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x181590865: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb8db152377aa3766;

    // 0x18159086b: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2901;

    // 0x181590872: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3298;

    // 0x181590898: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3346;

    // 0x1815908a3: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1815908ab: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x1815908c6: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3427;

    // 0x1815908ca: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181590966: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x71;
    *(uint8_t*)0x7fff001fec46 = 0xf8;
    *(uint8_t*)0x7fff001fec45 = 0xf6;
    *(uint8_t*)0x7fff001fec44 = 0xca;
    *(uint8_t*)0x7fff001fec43 = 0xfe;
    *(uint8_t*)0x7fff001fec42 = 0x7e;
    *(uint8_t*)0x7fff001fec41 = 0xde;
    *(uint64_t*)0x7fff001fec40 = v3632;

    // 0x181590991: mov dword ptr [rbp - 0x4c], r10d
    *(uint8_t*)0x7fff001fede7 = 0x16;
    *(uint8_t*)0x7fff001fede6 = 0x16;
    *(uint8_t*)0x7fff001fede5 = 0x4b;
    *(uint32_t*)0x7fff001fede4 = 0x16164b1e;

    // 0x1815909a7: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v3621;

    // 0x1815909bd: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x4;
    *(uint8_t*)0x7fff001fec4e = 0xbc;
    *(uint8_t*)0x7fff001fec4d = 0xcf;
    *(uint8_t*)0x7fff001fec4c = 0x16;
    *(uint8_t*)0x7fff001fec4b = 0x79;
    *(uint8_t*)0x7fff001fec4a = 0x60;
    *(uint8_t*)0x7fff001fec49 = 0x5a;
    *(uint64_t*)0x7fff001fec48 = v3741;

    // 0x1815909f3: mov dword ptr [rbp - 0xfc], ebx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x181590a10: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x4;
    *(uint8_t*)0x7fff001fec56 = 0x6a;
    *(uint8_t*)0x7fff001fec55 = 0x6d;
    *(uint8_t*)0x7fff001fec54 = 0xd4;
    *(uint8_t*)0x7fff001fec53 = 0xa0;
    *(uint8_t*)0x7fff001fec52 = 0x15;
    *(uint8_t*)0x7fff001fec51 = 0x27;
    *(uint64_t*)0x7fff001fec50 = v3839;

    // 0x181590a1f: mov dword ptr [rbp - 0xf8], eax
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x181590a2f: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3870;

    // 0x181590a4f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x63a3efe0f521cb2f;

    // 0x181590a52: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x181590a62: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x63a3efe0f521cb30;

    // 0x181590a7c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3947;

    // 0x181590a96: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5a3d3fe00df4c88c;

    // 0x181590aca: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0xa0;
    *(uint8_t*)0x7fff001fed06 = 0x58;
    *(uint8_t*)0x7fff001fed05 = 0xea;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x53;
    *(uint8_t*)0x7fff001fed02 = 0xf2;
    *(uint8_t*)0x7fff001fed01 = 0x5b;
    *(uint64_t*)0x7fff001fed00 = v4069;

    // 0x181590ad5: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t119;
    *(uint8_t*)0x7fff001fec6e = t120;
    *(uint8_t*)0x7fff001fec6d = t121;
    *(uint8_t*)0x7fff001fec6c = t122;
    *(uint8_t*)0x7fff001fec6b = t123;
    *(uint8_t*)0x7fff001fec6a = t124;
    *(uint8_t*)0x7fff001fec69 = t125;
    *(uint64_t*)0x7fff001fec68 = v4082;

    // 0x181590ae0: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v4095;

    // 0x181590aeb: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t126;
    *(uint8_t*)0x7fff001fec7e = t127;
    *(uint8_t*)0x7fff001fec7d = t128;
    *(uint8_t*)0x7fff001fec7c = t129;
    *(uint8_t*)0x7fff001fec7b = t130;
    *(uint8_t*)0x7fff001fec7a = t131;
    *(uint8_t*)0x7fff001fec79 = t132;
    *(uint64_t*)0x7fff001fec78 = v4108;

    // 0x181590af9: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = t133;
    *(uint8_t*)0x7fff001fec76 = t134;
    *(uint8_t*)0x7fff001fec75 = t135;
    *(uint8_t*)0x7fff001fec74 = t136;
    *(uint8_t*)0x7fff001fec73 = t137;
    *(uint8_t*)0x7fff001fec72 = t138;
    *(uint8_t*)0x7fff001fec71 = t139;
    *(uint64_t*)0x7fff001fec70 = v4121;

    // 0x181590b00: movzx esi, word ptr [r14 + 0xa0]
    *(bytes<0>*)<sym> = t140;
    *(bytes<0>*)<sym> = t141;

    // 0x181590b08: mov word ptr [rbp - 0xa8], si
    *(uint8_t*)0x7fff001fed89 = t76;
    *(uint16_t*)0x7fff001fed88 = v4134;

    // 0x181590b16: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t142;
    *(uint8_t*)0x7fff001fed0e = t143;
    *(uint8_t*)0x7fff001fed0d = t144;
    *(uint8_t*)0x7fff001fed0c = t145;
    *(uint8_t*)0x7fff001fed0b = t146;
    *(uint8_t*)0x7fff001fed0a = t147;
    *(uint8_t*)0x7fff001fed09 = t148;
    *(uint64_t*)0x7fff001fed08 = v4143;

    // 0x181590b24: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4156;

    // 0x181590b2f: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t149;
    *(uint8_t*)0x7fff001fec86 = t150;
    *(uint8_t*)0x7fff001fec85 = t151;
    *(uint8_t*)0x7fff001fec84 = t152;
    *(uint8_t*)0x7fff001fec83 = t153;
    *(uint8_t*)0x7fff001fec82 = t154;
    *(uint8_t*)0x7fff001fec81 = t155;
    *(uint64_t*)0x7fff001fec80 = v4169;

    // 0x181590b3d: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4182;

    // 0x181590b4b: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4195;

    // 0x181590b59: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v4208;

    // 0x181590b67: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v4221;

    // 0x181590b6e: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001fed17 = t156;
    *(uint8_t*)0x7fff001fed16 = t157;
    *(uint8_t*)0x7fff001fed15 = t158;
    *(uint8_t*)0x7fff001fed14 = t159;
    *(uint8_t*)0x7fff001fed13 = t160;
    *(uint8_t*)0x7fff001fed12 = t161;
    *(uint8_t*)0x7fff001fed11 = t162;
    *(uint64_t*)0x7fff001fed10 = v4057;

    // 0x181590bc4: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4334;

    // 0x181590bcb: cmp edx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181590be6: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4395;

    // 0x181590bea: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181590c5a: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v4533;

    // 0x181590c87: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v4011;

    // 0x181590c96: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fed10 = v4619;

    // 0x181590cab: cmp rax, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = v4646;

    // 0x181590cdb: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4713;

    // 0x181590ce8: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x181590d02: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181590d78: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4283;

    // 0x181590d86: cmp rax, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181590dbc: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x1c;

    // 0x181590dd5: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181590e48: mov dword ptr [rdx + rax], ecx
    *(uint32_t*)0x7fff001fed10 = 0x3b;

    // 0x181590e68: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v5269;

    // 0x181590ef1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5425;

    // 0x181590f11: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0xe4;
    *(uint8_t*)0x7fff001fec9e = 0x82;
    *(uint8_t*)0x7fff001fec9d = 0x42;
    *(uint8_t*)0x7fff001fec9c = 0x55;
    *(uint8_t*)0x7fff001fec9b = 0x70;
    *(uint8_t*)0x7fff001fec9a = 0x94;
    *(uint8_t*)0x7fff001fec99 = 0xe7;
    *(uint64_t*)0x7fff001fec98 = v5457;

    // 0x181590f1b: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x181590f54: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v5507;

    // 0x181590f5b: mov qword ptr [rbp - 0x1a8], r12
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint64_t*)0x7fff001fec88 = v5543;

    // 0x181590f70: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x10;

    // 0x181590f87: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181590f9e: movups xmmword ptr [r15 + r11], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x181591015: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint64_t*)0x7fff001fed68 = v5787;

    // 0x181591026: cmp r14d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18159103f: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18159108b: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x31;
    *(uint8_t*)0x7fff001fec96 = 0xed;
    *(uint8_t*)0x7fff001fec95 = 0x5;
    *(uint8_t*)0x7fff001fec94 = 0xc2;
    *(uint8_t*)0x7fff001fec93 = 0xc5;
    *(uint8_t*)0x7fff001fec92 = 0x1b;
    *(uint8_t*)0x7fff001fec91 = 0x23;
    *(uint64_t*)0x7fff001fec90 = v5937;

    // 0x1815910da: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6043;

    // 0x181591106: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x80;
    *(uint8_t*)0x7fff001fed72 = 0x2f;
    *(uint8_t*)0x7fff001fed71 = 0x50;
    *(uint64_t*)0x7fff001fed70 = v6100;

    // 0x181591111: mov qword ptr [rbp - 0x178], r14
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6119;

    // 0x181591137: cmp ecx, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = 0x20;

    // 0x18159114a: cmp edx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815911d3: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0xc2;
    *(uint8_t*)0x7fff001fecc6 = 0x83;
    *(uint8_t*)0x7fff001fecc5 = 0xf0;
    *(uint8_t*)0x7fff001fecc4 = 0x5e;
    *(uint8_t*)0x7fff001fecc3 = 0x49;
    *(uint8_t*)0x7fff001fecc2 = 0xbd;
    *(uint8_t*)0x7fff001fecc1 = 0xf6;
    *(uint64_t*)0x7fff001fecc0 = v6378;

    // 0x1815911f4: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x3;
    *(uint8_t*)0x7fff001feca6 = 0xac;
    *(uint8_t*)0x7fff001feca5 = 0x15;
    *(uint8_t*)0x7fff001feca4 = 0xc3;
    *(uint8_t*)0x7fff001feca3 = 0xb3;
    *(uint8_t*)0x7fff001feca2 = 0xc8;
    *(uint8_t*)0x7fff001feca1 = 0x83;
    *(uint64_t*)0x7fff001feca0 = v6408;

    // 0x181591204: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6429;

    // 0x18159124f: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0xa3;
    *(uint8_t*)0x7fff001fed56 = 0xad;
    *(uint8_t*)0x7fff001fed55 = 0x21;
    *(uint8_t*)0x7fff001fed54 = 0x7;
    *(uint8_t*)0x7fff001fed53 = 0x1c;
    *(uint8_t*)0x7fff001fed52 = 0xb3;
    *(uint8_t*)0x7fff001fed51 = 0xb2;
    *(uint64_t*)0x7fff001fed50 = v6513;

    // 0x181591260: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6534;

    // 0x18159127e: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6593;

    // 0x181591288: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6612;

    // 0x18159129d: cmp r14d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815912b4: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181591304: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v6780;

    // 0x181591352: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xe4;
    *(uint8_t*)0x7fff001fecb6 = 0x48;
    *(uint8_t*)0x7fff001fecb5 = 0xa1;
    *(uint8_t*)0x7fff001fecb4 = 0x9;
    *(uint8_t*)0x7fff001fecb3 = 0x1d;
    *(uint8_t*)0x7fff001fecb2 = 0xb1;
    *(uint8_t*)0x7fff001fecb1 = 0x49;
    *(uint64_t*)0x7fff001fecb0 = v6860;

    // 0x1815913fd: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v7061;

    // 0x181591405: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v7076;

    // 0x181591419: cmp r11, rax
    *(bytes<0>*)<sym> = 0x66a1c511490edd8f;

    // 0x181591420: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x181591462: cmp r9, rax
    *(bytes<0>*)<sym> = 0x591970941eadc0cb;

    // 0x18159146b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7193;

    // 0x1815914b3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x58ab66968c83fe55;

    // 0x1815914bc: mov dword ptr [rbp - 0xf4], ecx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x18159152c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7421;

    // 0x181591543: cmp r8, rax
    *(bytes<0>*)<sym> = 0x35a498564ddaa905;

    // 0x181591550: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x181591594: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x22;
    *(uint8_t*)0x7fff001fece6 = 0xab;
    *(uint8_t*)0x7fff001fece5 = 0xf;
    *(uint8_t*)0x7fff001fece4 = 0x6f;
    *(uint8_t*)0x7fff001fece3 = 0xe1;
    *(uint8_t*)0x7fff001fece2 = 0x95;
    *(uint8_t*)0x7fff001fece1 = 0x89;
    *(uint64_t*)0x7fff001fece0 = v7546;

    // 0x18159159e: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1815915e4: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x8d;
    *(uint8_t*)0x7fff001fecee = 0x85;
    *(uint8_t*)0x7fff001feced = 0xf4;
    *(uint8_t*)0x7fff001fecec = 0xd7;
    *(uint8_t*)0x7fff001feceb = 0x44;
    *(uint8_t*)0x7fff001fecea = 0xa3;
    *(uint8_t*)0x7fff001fece9 = 0xd4;
    *(uint64_t*)0x7fff001fece8 = v7641;

    // 0x1815915ef: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18159162d: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xe1;
    *(uint8_t*)0x7fff001fed66 = 0x9;
    *(uint8_t*)0x7fff001fed65 = 0x83;
    *(uint8_t*)0x7fff001fed64 = 0xa3;
    *(uint8_t*)0x7fff001fed63 = 0xf1;
    *(uint8_t*)0x7fff001fed62 = 0xae;
    *(uint8_t*)0x7fff001fed61 = 0x58;
    *(uint64_t*)0x7fff001fed60 = v7720;

    // 0x181591640: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7751;

    // 0x181591671: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7813;

    // 0x1815916fe: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7982;

    // 0x181591726: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2a430d776576426f;

    // 0x18159172d: mov byte ptr [rbp - 0x4c], r14b
    *(uint8_t*)0x7fff001fede4 = 0x0;

    // 0x18159176e: mov qword ptr [rbx + rcx], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x80;
    *(uint8_t*)0x7fff001fed12 = 0x2f;
    *(uint8_t*)0x7fff001fed11 = 0x50;
    *(uint64_t*)0x7fff001fed10 = v8087;

    // 0x181591788: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x511a160e8f5ace94;

    // 0x181591791: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v8137;

    // 0x1815917dc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xedfc6b39032d1b3e;

    // 0x1815917f8: mov dword ptr [rbp - 0xc8], edx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x181591834: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint8_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint128_t*)0x7fff001ff140 = 0x10;

    // 0x181591848: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8010;

    // 0x181591852: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8016;

    // 0x1815918d5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8528;

    // 0x1815918fd: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8581;

    // 0x181591915: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x57e0e1f90d1aa219;

    // 0x18159194e: movzx ecx, word ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t141;

    // 0x181591960: mov word ptr [rbx + rdx], cx
    *(uint8_t*)0x7fff001fed21 = t76;
    *(uint16_t*)0x7fff001fed20 = v4134;

    // 0x18159197a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaae317311e0873c;

    // 0x181591983: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v8714;

    // 0x1815919cc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x312a520e4c7319b8;

    // 0x181591a17: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fed27 = 0xe4;
    *(uint8_t*)0x7fff001fed26 = 0x48;
    *(uint8_t*)0x7fff001fed25 = 0xa1;
    *(uint8_t*)0x7fff001fed24 = 0x9;
    *(uint8_t*)0x7fff001fed23 = 0x1d;
    *(uint8_t*)0x7fff001fed22 = 0xb1;
    *(uint8_t*)0x7fff001fed21 = 0x49;
    *(uint64_t*)0x7fff001fed20 = v8880;

    // 0x181591a6b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8983;

    // 0x181591a75: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xb9;
    *(uint8_t*)0x7fff001fee16 = 0xb0;
    *(uint8_t*)0x7fff001fee15 = 0x57;
    *(uint8_t*)0x7fff001fee14 = 0x3;
    *(uint8_t*)0x7fff001fee13 = 0x6f;
    *(uint8_t*)0x7fff001fee12 = 0x67;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint64_t*)0x7fff001fee10 = v9007;

    // 0x181591ab4: mov dword ptr [rbp - 0xc], edx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint32_t*)0x7fff001fee24 = 0x1;

    // 0x181591c2b: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = 0xb9;
    *(uint8_t*)0x7fff001fee46 = 0xb0;
    *(uint8_t*)0x7fff001fee45 = 0x57;
    *(uint8_t*)0x7fff001fee44 = 0x3;
    *(uint8_t*)0x7fff001fee43 = 0x6f;
    *(uint8_t*)0x7fff001fee42 = 0x67;
    *(uint8_t*)0x7fff001fee41 = 0x6;
    *(uint64_t*)0x7fff001fee40 = v9543;

    // 0x181591c2e: mov qword ptr [rcx + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t163;
    *(uint8_t*)0x7fff001feebe = t164;
    *(uint8_t*)0x7fff001feebd = t165;
    *(uint8_t*)0x7fff001feebc = t166;
    *(uint8_t*)0x7fff001feebb = t167;
    *(uint8_t*)0x7fff001feeba = t168;
    *(uint8_t*)0x7fff001feeb9 = t169;
    *(uint64_t*)0x7fff001feeb8 = v9217;

    // 0x181591c98: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9689;

    // 0x181591cb5: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9720;

    // 0x181591cd1: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9760;

    // 0x181591ce3: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9789;

    // 0x181591cf6: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9825;

    // 0x181591d20: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9901;

    // 0x181591d35: mov qword ptr [r13 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v9507;

    // 0x181591dd0: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10128;

    // 0x181591dfc: mov qword ptr [r13 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t170;
    *(uint8_t*)0x7fff001feefe = t171;
    *(uint8_t*)0x7fff001feefd = t172;
    *(uint8_t*)0x7fff001feefc = t173;
    *(uint8_t*)0x7fff001feefb = t174;
    *(uint8_t*)0x7fff001feefa = t175;
    *(uint8_t*)0x7fff001feef9 = t176;
    *(uint64_t*)0x7fff001feef8 = v9625;

    // 0x181591e43: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10296;

    // 0x181591e60: mov qword ptr [r13 + 0x140], rcx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v10343;

    // 0x181591e7c: mov qword ptr [r13 + 0x148], r12
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v9922;

    // 0x181591e89: mov qword ptr [r13 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10106;

    // 0x181591ed4: mov qword ptr [r13 + 0x180], r15
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10523;

    // 0x181591edb: mov qword ptr [r13 + 0x188], rax
    *(uint64_t*)0x7fff001fefc8 = v10531;

    // 0x181591efa: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10571;

    // 0x1803d37e5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x1803d37ea;

    // 0x1803d37f2: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x1803d37f7;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t177;
    *(uint8_t*)0x7fff001feff6 = t178;
    *(uint8_t*)0x7fff001feff5 = t179;
    *(uint8_t*)0x7fff001feff4 = t180;
    *(uint8_t*)0x7fff001feff3 = t181;
    *(uint8_t*)0x7fff001feff2 = t182;
    *(uint8_t*)0x7fff001feff1 = t183;
    *(uint64_t*)0x7fff001feff0 = v10829;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t184;
    *(uint8_t*)0x7fff001fefee = t185;
    *(uint8_t*)0x7fff001fefed = t186;
    *(uint8_t*)0x7fff001fefec = t187;
    *(uint8_t*)0x7fff001fefeb = t188;
    *(uint8_t*)0x7fff001fefea = t189;
    *(uint8_t*)0x7fff001fefe9 = t190;
    *(uint64_t*)0x7fff001fefe8 = v10833;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v10843;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t191;
    *(uint8_t*)0x7fff001fefde = t192;
    *(uint8_t*)0x7fff001fefdd = t193;
    *(uint8_t*)0x7fff001fefdc = t194;
    *(uint8_t*)0x7fff001fefdb = t195;
    *(uint8_t*)0x7fff001fefda = t196;
    *(uint8_t*)0x7fff001fefd9 = t197;
    *(uint64_t*)0x7fff001fefd8 = v10849;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t198;
    *(uint8_t*)0x7fff001fefd6 = t199;
    *(uint8_t*)0x7fff001fefd5 = t200;
    *(uint8_t*)0x7fff001fefd4 = t201;
    *(uint8_t*)0x7fff001fefd3 = t202;
    *(uint8_t*)0x7fff001fefd2 = t203;
    *(uint8_t*)0x7fff001fefd1 = t204;
    *(uint64_t*)0x7fff001fefd0 = v10807;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t205;
    *(uint8_t*)0x7fff001fefce = t206;
    *(uint8_t*)0x7fff001fefcd = t207;
    *(uint8_t*)0x7fff001fefcc = t208;
    *(uint8_t*)0x7fff001fefcb = t209;
    *(uint8_t*)0x7fff001fefca = t210;
    *(uint8_t*)0x7fff001fefc9 = t211;
    *(uint64_t*)0x7fff001fefc8 = v10841;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t212;
    *(uint8_t*)0x0 = t212;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t213;
    *(uint8_t*)0x0 = t213;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t214;
    *(uint8_t*)0x0 = t214;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t215;
    *(uint8_t*)0x0 = t215;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t216;
    *(uint8_t*)0x0 = t216;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t217;
    *(uint8_t*)0x0 = t217;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t218;
    *(uint8_t*)0x0 = t218;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t219;
    *(uint8_t*)0x0 = t219;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t220;
    *(uint8_t*)0x0 = t220;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t221;
    *(uint8_t*)0x0 = t221;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t222;
    *(uint8_t*)0x0 = t222;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t223;
    *(uint8_t*)0x0 = t223;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t224;
    *(uint8_t*)0x0 = t224;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t225;
    *(uint8_t*)0x0 = t225;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t226;
    *(uint8_t*)0x0 = t226;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t227;
    *(uint8_t*)0x0 = t227;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t228;
    *(uint8_t*)0x0 = t228;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t229;
    *(uint8_t*)0x0 = t229;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t230;
    *(uint8_t*)0x0 = t230;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t231;
    *(uint8_t*)0x0 = t231;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t232;
    *(uint8_t*)0x0 = t232;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t233;
    *(uint8_t*)0x0 = t233;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t234;
    *(uint8_t*)0x0 = t234;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t235;
    *(uint8_t*)0x0 = t235;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t236;
    *(uint8_t*)0x0 = t236;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t237;
    *(uint8_t*)0x0 = t237;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t238;
    *(uint8_t*)0x0 = t238;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t239;
    *(uint8_t*)0x0 = t239;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t240;
    *(uint8_t*)0x0 = t240;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t241;
    *(uint8_t*)0x0 = t241;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t242;
    *(uint8_t*)0x0 = t242;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t243;
    *(uint8_t*)0x0 = t243;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t244;
    *(uint8_t*)0x0 = t244;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t245;
    *(uint8_t*)0x0 = t245;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t246;
    *(uint8_t*)0x0 = t246;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t247;
    *(uint8_t*)0x0 = t247;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t248;
    *(uint8_t*)0x0 = t248;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t249;
    *(uint8_t*)0x0 = t249;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t250;
    *(uint8_t*)0x0 = t250;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t251;
    *(uint8_t*)0x0 = t251;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t252;
    *(uint8_t*)0x0 = t252;
```
