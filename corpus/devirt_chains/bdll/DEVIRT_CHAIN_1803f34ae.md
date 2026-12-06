# Devirtualized pseudocode — chain bdll_1803f34ae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f34ae` |
| seed | `0xe76109a57f9d73e2` |
| insns_emulated | `4000` |
| expected_insns | `1733` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd3b0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1661 |
| raw mem_writes | 5910 |
| stmts after lifting | 3341 |
| constant-only writes before fold | 2313 |
| constant-only writes after fold  | 2313 |
| byte-stores coalesced | 160 |
| stmts killed by DCE | 1364 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.83 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd3b2
```

## CSE common sub-expressions

```
    t1 = (v5930 + v2054)
    t2 = (v9697 - v9704)
    t3 = (v9714 + v9706)
    t4 = (v9730 - v9704)
    t5 = (v9857 - v9850)
    t6 = (v9867 + v9859)
    t7 = (v10063 + v9996)
    t8 = -(v10088)
    t9 = concat(extract<63:8>(v10151), 0x1)
   t10 = (v11670 * v11668)
   t11 = (v11676 >> 0x20)
   t12 = (v11685 >> 0x3c)
   t13 = (v11678 >> (zext<64>(extract<7:0>(v11687)) & 0x3f))
   t14 = (v11694 ^ v11672)
   t15 = (v11701 * v11668)
   t16 = (v11708 ^ v11666)
   t17 = (v11719 * v11712)
   t18 = -(v11721)
   t19 = (v11737 * v11712)
   t20 = -(v11739)
   t21 = (v11755 * v11712)
   t22 = -(v11757)
   t23 = (v11773 * v11712)
   t24 = -(v11775)
   t25 = (v11791 * v11712)
   t26 = (v11797 ^ v11666)
   t27 = (v11799 ^ v11793)
   t28 = (v11813 * v11712)
   t29 = (v11819 - v11815)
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
  t114 = extract<63:56>(v5936)
  t115 = extract<55:48>(v5936)
  t116 = extract<47:40>(v5936)
  t117 = extract<39:32>(v5936)
  t118 = extract<31:24>(v5936)
  t119 = extract<23:16>(v5936)
  t120 = extract<15:8>(v5936)
  t121 = extract<63:56>(v5965)
  t122 = extract<55:48>(v5965)
  t123 = extract<47:40>(v5965)
  t124 = extract<39:32>(v5965)
  t125 = extract<31:24>(v5965)
  t126 = extract<23:16>(v5965)
  t127 = extract<15:8>(v5965)
  t128 = extract<63:56>(v6006)
  t129 = extract<55:48>(v6006)
  t130 = extract<47:40>(v6006)
  t131 = extract<39:32>(v6006)
  t132 = extract<31:24>(v6006)
  t133 = extract<23:16>(v6006)
  t134 = extract<15:8>(v6006)
  t135 = extract<63:56>(v6019)
  t136 = extract<55:48>(v6019)
  t137 = extract<47:40>(v6019)
  t138 = extract<39:32>(v6019)
  t139 = extract<31:24>(v6019)
  t140 = extract<23:16>(v6019)
  t141 = extract<15:8>(v6019)
  t142 = extract<63:56>(v6032)
  t143 = extract<55:48>(v6032)
  t144 = extract<47:40>(v6032)
  t145 = extract<39:32>(v6032)
  t146 = extract<31:24>(v6032)
  t147 = extract<23:16>(v6032)
  t148 = extract<15:8>(v6032)
  t149 = extract<63:56>(v6045)
  t150 = extract<55:48>(v6045)
  t151 = extract<47:40>(v6045)
  t152 = extract<39:32>(v6045)
  t153 = extract<31:24>(v6045)
  t154 = extract<23:16>(v6045)
  t155 = extract<15:8>(v6045)
  t156 = extract<63:56>(v6110)
  t157 = extract<55:48>(v6110)
  t158 = extract<47:40>(v6110)
  t159 = extract<39:32>(v6110)
  t160 = extract<31:24>(v6110)
  t161 = extract<23:16>(v6110)
  t162 = extract<15:8>(v6110)
  t163 = extract<63:56>(v9838)
  t164 = extract<55:48>(v9838)
  t165 = extract<47:40>(v9838)
  t166 = extract<39:32>(v9838)
  t167 = extract<31:24>(v9838)
  t168 = extract<23:16>(v9838)
  t169 = extract<15:8>(v9838)
  t170 = extract<63:56>(v10067)
  t171 = extract<55:48>(v10067)
  t172 = extract<47:40>(v10067)
  t173 = extract<39:32>(v10067)
  t174 = extract<31:24>(v10067)
  t175 = extract<23:16>(v10067)
  t176 = extract<15:8>(v10067)
  t177 = extract<63:56>(v10151)
  t178 = extract<55:48>(v10151)
  t179 = extract<47:40>(v10151)
  t180 = extract<39:32>(v10151)
  t181 = extract<31:24>(v10151)
  t182 = extract<23:16>(v10151)
  t183 = extract<15:8>(v10151)
  t184 = extract<63:56>(v10195)
  t185 = extract<55:48>(v10195)
  t186 = extract<47:40>(v10195)
  t187 = extract<39:32>(v10195)
  t188 = extract<31:24>(v10195)
  t189 = extract<23:16>(v10195)
  t190 = extract<15:8>(v10195)
  t191 = extract<63:56>(v11528)
  t192 = extract<55:48>(v11528)
  t193 = extract<47:40>(v11528)
  t194 = extract<39:32>(v11528)
  t195 = extract<31:24>(v11528)
  t196 = extract<23:16>(v11528)
  t197 = extract<15:8>(v11528)
  t198 = extract<63:56>(v11532)
  t199 = extract<55:48>(v11532)
  t200 = extract<47:40>(v11532)
  t201 = extract<39:32>(v11532)
  t202 = extract<31:24>(v11532)
  t203 = extract<23:16>(v11532)
  t204 = extract<15:8>(v11532)
  t205 = extract<63:56>(v11548)
  t206 = extract<55:48>(v11548)
  t207 = extract<47:40>(v11548)
  t208 = extract<39:32>(v11548)
  t209 = extract<31:24>(v11548)
  t210 = extract<23:16>(v11548)
  t211 = extract<15:8>(v11548)
  t212 = extract<63:56>(v11506)
  t213 = extract<55:48>(v11506)
  t214 = extract<47:40>(v11506)
  t215 = extract<39:32>(v11506)
  t216 = extract<31:24>(v11506)
  t217 = extract<23:16>(v11506)
  t218 = extract<15:8>(v11506)
  t219 = extract<63:56>(v11540)
  t220 = extract<55:48>(v11540)
  t221 = extract<47:40>(v11540)
  t222 = extract<39:32>(v11540)
  t223 = extract<31:24>(v11540)
  t224 = extract<23:16>(v11540)
  t225 = extract<15:8>(v11540)
  t226 = extract<7:0>(v11815)
  t227 = (0x2 * extract<7:0>(v11815))
  t228 = (0x3 * extract<7:0>(v11815))
  t229 = (0x4 * extract<7:0>(v11815))
  t230 = (0x5 * extract<7:0>(v11815))
  t231 = (0x6 * extract<7:0>(v11815))
  t232 = (0x7 * extract<7:0>(v11815))
  t233 = (0x8 * extract<7:0>(v11815))
  t234 = (0x9 * extract<7:0>(v11815))
  t235 = (0xa * extract<7:0>(v11815))
  t236 = (0xb * extract<7:0>(v11815))
  t237 = (0xc * extract<7:0>(v11815))
  t238 = (0xd * extract<7:0>(v11815))
  t239 = (0xe * extract<7:0>(v11815))
  t240 = (0xf * extract<7:0>(v11815))
  t241 = (0x10 * extract<7:0>(v11815))
  t242 = (0x11 * extract<7:0>(v11815))
  t243 = (0x12 * extract<7:0>(v11815))
  t244 = (0x13 * extract<7:0>(v11815))
  t245 = (0x14 * extract<7:0>(v11815))
  t246 = (0x15 * extract<7:0>(v11815))
  t247 = (0x16 * extract<7:0>(v11815))
  t248 = (0x17 * extract<7:0>(v11815))
  t249 = (0x18 * extract<7:0>(v11815))
  t250 = (0x19 * extract<7:0>(v11815))
  t251 = (0x1a * extract<7:0>(v11815))
  t252 = (0x1b * extract<7:0>(v11815))
  t253 = (0x1c * extract<7:0>(v11815))
  t254 = (0x1d * extract<7:0>(v11815))
  t255 = (0x1e * extract<7:0>(v11815))
  t256 = (0x1f * extract<7:0>(v11815))
  t257 = (0x20 * extract<7:0>(v11815))
  t258 = (0x21 * extract<7:0>(v11815))
  t259 = (0x22 * extract<7:0>(v11815))
  t260 = (0x23 * extract<7:0>(v11815))
  t261 = (0x24 * extract<7:0>(v11815))
  t262 = (0x25 * extract<7:0>(v11815))
  t263 = (0x26 * extract<7:0>(v11815))
  t264 = (0x27 * extract<7:0>(v11815))
  t265 = (0x28 * extract<7:0>(v11815))
  t266 = (0x29 * extract<7:0>(v11815))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f3e041: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181026a23: mov rbp, rsp
    rbp = v2770;

    // 0x181026a2d: mov rdi, r12
    rdi = v2673;

    // 0x181026a37: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x181026a49: mov rcx, r15
    rcx = v2805;

    // 0x181026a56: mov rsi, r15
    rsi = v2805;

    // 0x181026a68: mov r10, r12
    r10 = v2849;

    // 0x181026a83: mov r8, r15
    r8 = v2805;

    // 0x181026a86: xor r8, rdx
    r8 = v2883;

    // 0x181026a8d: mov rax, r8
    rax = v2894;

    // 0x181026a94: mov r9, qword ptr [rdi + 0x198]
    r9 = v2731;

    // 0x181026aa6: mov rdi, r8
    rdi = v2894;

    // 0x181026ab4: or rsi, r10
    rsi = v2853;

    // 0x181026ac1: mov rbx, r15
    rbx = v2805;

    // 0x181026ac4: xor rbx, r11
    rbx = v2953;

    // 0x181026acb: mov rax, rbx
    rax = v2964;

    // 0x181026ad2: mov r10, rbx
    r10 = v2964;

    // 0x181026afb: mov r8, r15
    r8 = v2805;

    // 0x181026afe: xor r8, rdx
    r8 = v3026;

    // 0x181026b05: mov rax, r8
    rax = v3037;

    // 0x181026b0c: mov r11, r8
    r11 = v3037;

    // 0x181026b55: or rcx, rax
    rcx = v3078;

    // 0x181026b66: mov r11, r15
    r11 = v2805;

    // 0x181026b69: xor r11, r10
    r11 = v3138;

    // 0x181026b70: mov rax, r11
    rax = v3149;

    // 0x181026b77: mov r14, r11
    r14 = v3149;

    // 0x181026baa: imul rdx, rax
    rdx = v3114;

    // 0x181026bff: mov rcx, r15
    rcx = v2805;

    // 0x181026c23: or rsi, rax
    rsi = v3348;

    // 0x181026c28: mov rax, r15
    rax = v2805;

    // 0x181026c4d: or rsi, rax
    rsi = v3481;

    // 0x181026c5a: mov r10, r15
    r10 = v2805;

    // 0x181026c5d: xor r10, rdx
    r10 = v3495;

    // 0x181026c64: mov rax, r10
    rax = v3506;

    // 0x181026c74: mov r8, r10
    r8 = v3506;

    // 0x181026c92: mov r10, r15
    r10 = v2805;

    // 0x181026c95: xor r10, rdi
    r10 = v3567;

    // 0x181026c9c: mov rax, r10
    rax = v3578;

    // 0x181026ca3: mov rdx, r10
    rdx = v3578;

    // 0x181026ce9: mov r10, r15
    r10 = v2805;

    // 0x181026cec: xor r10, r8
    r10 = v3665;

    // 0x181026cf3: mov rax, r10
    rax = v3676;

    // 0x181026cfa: mov r11, r10
    r11 = v3676;

    // 0x181026d40: mov r10, r15
    r10 = v2805;

    // 0x181026d43: xor r10, r8
    r10 = v3770;

    // 0x181026d4a: mov rax, r10
    rax = v3781;

    // 0x181026d51: mov r11, r10
    r11 = v3781;

    // 0x181026d96: mov r8, qword ptr [rbp - 0x28]
    r8 = v3236;

    // 0x181026d9d: add rsi, rdi
    rsi = v3888;

    // 0x181026db4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2907;

    // 0x181026dd7: mov r13, rcx
    r13 = v3968;

    // 0x181026de8: mov rcx, r15
    rcx = v2805;

    // 0x181026df5: mov rbx, r15
    rbx = v2805;

    // 0x181026e0e: or rbx, r12
    rbx = v4025;

    // 0x181026e1b: mov r11, r15
    r11 = v2805;

    // 0x181026e1e: xor r11, r9
    r11 = v4062;

    // 0x181026e25: mov rax, r11
    rax = v4073;

    // 0x181026e33: mov r10, r11
    r10 = v4073;

    // 0x181026e52: mov r11, r15
    r11 = v2805;

    // 0x181026e55: xor r11, r9
    r11 = v4126;

    // 0x181026e5c: mov rax, r11
    rax = v4137;

    // 0x181026e63: mov rdx, r11
    rdx = v4137;

    // 0x181026e71: xor rdx, r11
    rdx = v4137;

    // 0x181026e85: mov rdi, rdx
    rdi = v4177;

    // 0x181026eab: mov r11, r15
    r11 = v2805;

    // 0x181026eae: xor r11, r10
    r11 = v4226;

    // 0x181026eb5: mov rax, r11
    rax = v4237;

    // 0x181026ebc: mov r12, r11
    r12 = v4237;

    // 0x181026ed1: xor r12, r11
    r12 = v4237;

    // 0x181026ef4: mov r14, rcx
    r14 = v4322;

    // 0x181026f08: mov r11, r15
    r11 = v2805;

    // 0x181026f0b: xor r11, r10
    r11 = v4337;

    // 0x181026f12: mov rax, r11
    rax = v4348;

    // 0x181026f19: mov r12, r11
    r12 = v4348;

    // 0x181026f26: xor r12, r11
    r12 = v4348;

    // 0x181026f5c: add rbx, r9
    rbx = v4449;

    // 0x181026f5f: sub rbx, qword ptr [rbp - 0x50]
    rbx = v4457;

    // 0x181026f75: mov rdx, rax
    rdx = v4481;

    // 0x181026f78: mov rax, qword ptr [rbp - 0x10]
    rax = v3357;

    // 0x181026f85: or rdx, rax
    rdx = v4496;

    // 0x181026f8d: mov rax, qword ptr [rbp - 0x30]
    rax = v3436;

    // 0x181026faa: mov rdi, rdx
    rdi = v4560;

    // 0x181026fb7: mov r10, r15
    r10 = v2805;

    // 0x181026fba: xor r10, r9
    r10 = v4569;

    // 0x181026fc1: mov rax, r10
    rax = v4580;

    // 0x181026fc8: mov rsi, r10
    rsi = v4580;

    // 0x181026fdb: or rdi, r11
    rdi = v4567;

    // 0x181026fec: mov r12, r15
    r12 = v2805;

    // 0x181026fef: xor r12, r11
    r12 = v4633;

    // 0x181026ff6: mov rax, r12
    rax = v4644;

    // 0x181026ffd: mov r13, r12
    r13 = v4644;

    // 0x181027022: mov r8, qword ptr [rbp - 0x18]
    r8 = v2907;

    // 0x181027029: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x18102705f: mov r12, r15
    r12 = v2805;

    // 0x181027062: xor r12, r10
    r12 = v4756;

    // 0x181027069: mov rax, r12
    rax = v4767;

    // 0x181027070: mov r13, r12
    r13 = v4767;

    // 0x18102707a: shr r13, cl
    r13 = v4784;

    // 0x1810270bb: mov rax, r15
    rax = v2805;

    // 0x1810270be: xor rax, r11
    rax = v4874;

    // 0x1810270c5: mov r10, rax
    r10 = v4885;

    // 0x1810270cc: mov r13, rax
    r13 = v4885;

    // 0x181027119: mov r10, r15
    r10 = v2805;

    // 0x18102711c: xor r10, r13
    r10 = v4988;

    // 0x181027123: mov rax, r10
    rax = v4999;

    // 0x18102712a: mov r12, r10
    r12 = v4999;

    // 0x181027149: mov rax, r15
    rax = v2805;

    // 0x18102714c: xor rax, r10
    rax = v5041;

    // 0x181027153: mov rdx, rax
    rdx = v5052;

    // 0x18102715a: mov rsi, rax
    rsi = v5052;

    // 0x181027176: mov rax, qword ptr [rbp - 0x20]
    rax = v3313;

    // 0x181027183: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3864;

    // 0x181027190: mov rdi, rax
    rdi = v5102;

    // 0x1810271c2: mov r10, r15
    r10 = v2805;

    // 0x1810271c5: xor r10, rdx
    r10 = v5189;

    // 0x1810271cc: mov rax, r10
    rax = v5200;

    // 0x1810271d3: mov r13, r10
    r13 = v5200;

    // 0x181027220: mov r10, r15
    r10 = v2805;

    // 0x181027223: xor r10, rdx
    r10 = v5307;

    // 0x18102722a: mov rax, r10
    rax = v5318;

    // 0x181027231: mov r13, r10
    r13 = v5318;

    // 0x181027283: mov rdx, r15
    rdx = v2805;

    // 0x181027286: xor rdx, r12
    rdx = v5427;

    // 0x18102728d: mov rax, rdx
    rax = v5438;

    // 0x181027294: mov r13, rdx
    r13 = v5438;

    // 0x1810272a6: xor r13, rdx
    r13 = v5438;

    // 0x1810272b3: mov r10, r15
    r10 = v2805;

    // 0x1810272b6: xor r10, rdi
    r10 = v5480;

    // 0x1810272bd: mov rax, r10
    rax = v5491;

    // 0x1810272c4: mov rsi, r10
    rsi = v5491;

    // 0x1810272d2: shr rsi, cl
    rsi = v5510;

    // 0x1810272e0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3968;

    // 0x1810272ed: mov r8, rcx
    r8 = v5541;

    // 0x18102731f: mov r13, r15
    r13 = v2805;

    // 0x181027322: xor r13, rdi
    r13 = v5607;

    // 0x181027329: mov rax, r13
    rax = v5618;

    // 0x181027330: mov r10, r13
    r10 = v5618;

    // 0x18102733d: xor r10, r13
    r10 = v5618;

    // 0x181027377: mov rax, r15
    rax = v2805;

    // 0x18102737a: xor rax, r8
    rax = v5715;

    // 0x181027381: mov r11, rax
    r11 = v5726;

    // 0x181027388: mov r10, rax
    r10 = v5726;

    // 0x1810273ad: mov rax, qword ptr [rbp - 0x28]
    rax = v3236;

    // 0x1810273b1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3904;

    // 0x1810273b5: lea rax, [rax + rcx]
    rax = v5787;

    // 0x1810273d6: or r9, qword ptr [rbp - 0xb8]
    r9 = v4754;

    // 0x1810273e4: or r9, qword ptr [rbp - 0x98]
    r9 = v5838;

    // 0x1810273eb: or r14, rcx
    r14 = v5813;

    // 0x1810273fd: or r14, rcx
    r14 = v5870;

    // 0x181027407: or r9, qword ptr [rbp - 0xc0]
    r9 = v5845;

    // 0x18102740e: or r9, qword ptr [rbp - 0xd0]
    r9 = v5901;

    // 0x181027415: or r9, r14
    r9 = v5908;

    // 0x181027422: imul rcx, r9
    rcx = v5922;

    // 0x181027435: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2673;

    // 0x18102743c: add rsi, qword ptr [rdx + 0xb8]
    rsi = t1;

    // 0x181027457: imul rsi, qword ptr [rdx + 0xc8]
    rsi = v2051;

    // 0x181027466: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x181027470: mov r12, qword ptr [rdx + 0x50]
    r12 = v2234;

    // 0x181027478: mov rcx, qword ptr [rdx + 0x78]
    rcx = v2048;

    // 0x181027483: mov rcx, qword ptr [rdx + 0x80]
    rcx = v2049;

    // 0x181027491: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v2247;

    // 0x18102749f: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2058;

    // 0x1810274e5: mov rcx, qword ptr [rdx + 0x178]
    rcx = v2057;

    // 0x1810274fe: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4970;

    // 0x18102751a: mov rax, rsi
    rax = v6129;

    // 0x18102752e: add rdx, rcx
    rdx = v6155;

    // 0x181027531: sub rax, r15
    rax = v6148;

    // 0x18102753b: sbb rdx, 0
    rdx = v6159;

    // 0x181027546: add rdi, rax
    rdi = v6167;

    // 0x181027561: mov rax, r8
    rax = v6243;

    // 0x181027564: sub rax, r15
    rax = v6245;

    // 0x181027567: mov rsi, r15
    rsi = v2805;

    // 0x18102756a: mov r11, qword ptr [rbp - 0x60]
    r11 = v3214;

    // 0x18102756e: mov rcx, r11
    rcx = v6257;

    // 0x181027571: imul rcx, rax
    rcx = v6247;

    // 0x181027575: mov r15, qword ptr [rbp - 0x58]
    r15 = v3864;

    // 0x181027579: mov rdx, r15
    rdx = v6265;

    // 0x181027583: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4427;

    // 0x18102758e: add rcx, rsi
    rcx = v6261;

    // 0x181027591: mov rbx, rsi
    rbx = v6255;

    // 0x181027594: mov r10, qword ptr [rbp - 0x20]
    r10 = v3313;

    // 0x18102759c: add rcx, rdx
    rcx = v6295;

    // 0x18102759f: sub rax, rdx
    rax = v6287;

    // 0x1810275ac: mov r14, qword ptr [rbp - 0x18]
    r14 = v2907;

    // 0x1810275e4: sub rsi, r9
    rsi = v6378;

    // 0x1810275f7: add rdx, r9
    rdx = v6404;

    // 0x181027607: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3968;

    // 0x18102760f: add rsi, r10
    rsi = v6422;

    // 0x181027622: mov rcx, rax
    rcx = v6470;

    // 0x181027639: mov r12, qword ptr [rbp - 0x88]
    r12 = v2831;

    // 0x18102764a: or rdx, rcx
    rdx = v6476;

    // 0x18102764d: mov r10, r8
    r10 = v6243;

    // 0x181027650: mov rsi, r8
    rsi = v6243;

    // 0x181027656: imul rsi, r11
    rsi = v6521;

    // 0x181027670: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3357;

    // 0x18102767d: or r9, rcx
    r9 = v6545;

    // 0x181027689: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3436;

    // 0x1810276a5: or r9, rcx
    r9 = v6626;

    // 0x1810276a8: mov r11, r10
    r11 = v6517;

    // 0x1810276ab: mov rcx, r10
    rcx = v6517;

    // 0x1810276b8: add r9, rcx
    r9 = v6656;

    // 0x1810276bb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3313;

    // 0x1810276d0: mov r15, qword ptr [rbp - 0x120]
    r15 = v3987;

    // 0x1810276da: mov r10, qword ptr [rbp - 0x78]
    r10 = v4007;

    // 0x1810276e6: or r10, rax
    r10 = v6680;

    // 0x1810276e9: mov rax, r11
    rax = v6640;

    // 0x1810276f6: add r10, rax
    r10 = v6735;

    // 0x181027723: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3968;

    // 0x18102772c: sub r10, r9
    r10 = v6743;

    // 0x181027737: mov rax, qword ptr [rbp - 0x68]
    rax = v6303;

    // 0x18102773f: mov rcx, rdx
    rcx = v6870;

    // 0x18102775e: or r14, rcx
    r14 = v6876;

    // 0x181027768: mov rcx, rbx
    rcx = v6915;

    // 0x18102776e: imul rcx, qword ptr [rbp - 0x60]
    rcx = v6919;

    // 0x181027785: mov r14, qword ptr [rbp - 0x10]
    r14 = v3357;

    // 0x181027794: or r12, r14
    r12 = v6943;

    // 0x18102779d: mov rax, qword ptr [rbp - 0x30]
    rax = v3436;

    // 0x1810277a9: add r9, rsi
    r9 = v6533;

    // 0x1810277c1: or r12, rsi
    r12 = v7030;

    // 0x1810277c4: mov rsi, rbx
    rsi = v6915;

    // 0x1810277ca: mov r13, qword ptr [rbp - 0x58]
    r13 = v3864;

    // 0x1810277d5: add r12, rsi
    r12 = v7060;

    // 0x1810277d8: mov r14, qword ptr [rbp - 0x20]
    r14 = v3313;

    // 0x1810277f0: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4007;

    // 0x1810277ff: or rsi, rdx
    rsi = v7084;

    // 0x181027802: mov rax, rbx
    rax = v6915;

    // 0x181027805: mov r15, rbx
    r15 = v6915;

    // 0x181027813: add rsi, rax
    rsi = v7143;

    // 0x181027816: lea rax, [rcx + r12]
    rax = v6931;

    // 0x18102781a: sub rsi, r12
    rsi = v7151;

    // 0x18102781d: mov r8, qword ptr [rbp - 0x18]
    r8 = v2907;

    // 0x18102785c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3968;

    // 0x181027872: mov r10, rdx
    r10 = v7250;

    // 0x181027896: mov r9, rbx
    r9 = v6915;

    // 0x181027899: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4615;

    // 0x1810278a4: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3272;

    // 0x1810278ab: or rsi, r10
    rsi = v7322;

    // 0x1810278b5: mov r10, rax
    r10 = v7331;

    // 0x1810278bb: sub r10, r9
    r10 = v7335;

    // 0x1810278be: add r9, rdx
    r9 = v7308;

    // 0x1810278c1: imul r10, rsi
    r10 = v7343;

    // 0x1810278c9: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6303;

    // 0x1810278e1: mov r14, qword ptr [rbp - 0x10]
    r14 = v3357;

    // 0x1810278e9: mov r11, r10
    r11 = v7406;

    // 0x1810278f0: or rcx, r11
    rcx = v7380;

    // 0x181027904: mov r12, qword ptr [rbp - 0x30]
    r12 = v3436;

    // 0x18102791c: or rcx, r11
    rcx = v7466;

    // 0x18102791f: mov r9, r15
    r9 = v7129;

    // 0x181027929: mov r10, rax
    r10 = v7331;

    // 0x18102792f: add rcx, r9
    rcx = v7473;

    // 0x181027932: sub r10, r9
    r10 = v7496;

    // 0x181027935: imul r10, rsi
    r10 = v7512;

    // 0x181027941: mov rdi, rbx
    rdi = v7374;

    // 0x181027960: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2831;

    // 0x181027970: or rcx, rdx
    rcx = v7553;

    // 0x18102797a: mov rdx, r15
    rdx = v7129;

    // 0x18102797d: mov rax, r15
    rax = v7129;

    // 0x181027983: mov r15, qword ptr [rbp - 0x60]
    r15 = v3214;

    // 0x181027987: imul rdx, r15
    rdx = v7609;

    // 0x1810279a9: mov r14, r11
    r14 = v7659;

    // 0x1810279b0: or r9, r14
    r9 = v7635;

    // 0x1810279d8: or r9, r14
    r9 = v7717;

    // 0x1810279db: mov r10, rax
    r10 = v7607;

    // 0x1810279e8: add r9, r10
    r9 = v7745;

    // 0x1810279eb: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3313;

    // 0x1810279fa: mov r10, rax
    r10 = v7767;

    // 0x181027a00: add rdx, r9
    rdx = v7623;

    // 0x181027a03: sub r10, r9
    r10 = v7771;

    // 0x181027a20: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5993;

    // 0x181027a4b: add r11, r14
    r11 = v7851;

    // 0x181027a4e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3968;

    // 0x181027a8c: sub rdx, r10
    rdx = v7931;

    // 0x181027a8f: imul rdx, rsi
    rdx = v7939;

    // 0x181027a96: add r9, r10
    r9 = v7951;

    // 0x181027a9c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6303;

    // 0x181027ab8: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2811;

    // 0x181027acd: or r10, rsi
    r10 = v7992;

    // 0x181027ad0: mov rsi, r14
    rsi = v7907;

    // 0x181027ad3: mov rbx, r14
    rbx = v7907;

    // 0x181027ad9: imul rsi, r15
    rsi = v8037;

    // 0x181027af1: mov r11, qword ptr [rbp - 0x10]
    r11 = v3357;

    // 0x181027b00: or r10, r11
    r10 = v8061;

    // 0x181027b37: or r10, r9
    r10 = v8142;

    // 0x181027b3a: mov r9, rbx
    r9 = v8035;

    // 0x181027b47: add r10, r9
    r10 = v8170;

    // 0x181027b4a: mov r15, qword ptr [rbp - 0x20]
    r15 = v3313;

    // 0x181027b52: mov r9, rax
    r9 = v7767;

    // 0x181027b58: add rsi, r10
    rsi = v8049;

    // 0x181027b5b: sub r9, r10
    r9 = v8194;

    // 0x181027b74: mov rbx, r8
    rbx = v7169;

    // 0x181027bb1: add r13, r10
    r13 = v8226;

    // 0x181027bb4: adc r12, r14
    r12 = v8269;

    // 0x181027be5: mov r13, rdx
    r13 = v7975;

    // 0x181027bfc: mov r10, qword ptr [rbp - 0x88]
    r10 = v2831;

    // 0x181027c0b: or r10, rsi
    r10 = v8372;

    // 0x181027c15: mov r9, r11
    r9 = v8411;

    // 0x181027c1b: imul r9, qword ptr [rbp - 0x60]
    r9 = v8415;

    // 0x181027c2a: mov rdx, rax
    rdx = v8443;

    // 0x181027c2d: mov rcx, qword ptr [rbp - 0x148]
    rcx = v7538;

    // 0x181027c48: mov r8, qword ptr [rbp - 0x78]
    r8 = v4007;

    // 0x181027c56: or rsi, rcx
    rsi = v8453;

    // 0x181027c59: mov rcx, r11
    rcx = v8411;

    // 0x181027c5c: mov rax, r11
    rax = v8411;

    // 0x181027c62: mov r14, qword ptr [rbp - 0x70]
    r14 = v4427;

    // 0x181027c6d: sub rsi, rdx
    rsi = v8512;

    // 0x181027c70: add rsi, rcx
    rsi = v8520;

    // 0x181027c73: add rdx, r9
    rdx = v8427;

    // 0x181027c90: mov r15, rbx
    r15 = v8233;

    // 0x181027cb8: mov r12, qword ptr [rbp - 0x38]
    r12 = v3968;

    // 0x181027cc0: add r9, r10
    r9 = v8613;

    // 0x181027cdc: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3357;

    // 0x181027ce3: mov r11, rbx
    r11 = v8659;

    // 0x181027cea: or rcx, r11
    rcx = v8629;

    // 0x181027d12: or rcx, r11
    rcx = v8716;

    // 0x181027d15: mov rdi, rax
    rdi = v8496;

    // 0x181027d18: mov r10, rax
    r10 = v8496;

    // 0x181027d2d: mov rbx, qword ptr [rbp - 0x180]
    rbx = v4712;

    // 0x181027d3a: add rcx, r10
    rcx = v8765;

    // 0x181027d3d: mov rax, qword ptr [rbp - 0x140]
    rax = v7977;

    // 0x181027d51: mov r10, qword ptr [rbp - 0x20]
    r10 = v3313;

    // 0x181027d69: or r8, rax
    r8 = v8785;

    // 0x181027d76: add r8, rdi
    r8 = v8851;

    // 0x181027d79: sub r8, rcx
    r8 = v8859;

    // 0x181027d7c: add rcx, rbx
    rcx = v8755;

    // 0x181027d83: add rcx, r8
    rcx = v8875;

    // 0x181027d86: mov rax, qword ptr [rbp - 0x48]
    rax = v8235;

    // 0x181027d8a: mov rbx, qword ptr [rbp - 0x118]
    rbx = v7587;

    // 0x181027d94: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8256;

    // 0x181027d98: sbb rdx, r13
    rdx = v8907;

    // 0x181027da3: mov rsi, rax
    rsi = v8921;

    // 0x181027da6: add rsi, rbx
    rsi = v8897;

    // 0x181027da9: mov r8, rdx
    r8 = v8917;

    // 0x181027de1: mov r10, rdi
    r10 = v8993;

    // 0x181027de4: sbb r10, r13
    r10 = v9020;

    // 0x181027de7: sub r9, rax
    r9 = v9012;

    // 0x181027dea: sbb r10, rdx
    r10 = v9022;

    // 0x181027df5: add r9, rsi
    r9 = v8927;

    // 0x181027e22: mov rsi, r13
    rsi = v8366;

    // 0x181027e25: xor rsi, rdx
    rsi = v9097;

    // 0x181027e2c: mov rax, rsi
    rax = v9108;

    // 0x181027e33: mov rdi, rsi
    rdi = v9108;

    // 0x181027e4b: mov r8, rdi
    r8 = v9148;

    // 0x181027e58: mov rsi, r13
    rsi = v8366;

    // 0x181027e5b: xor rsi, rdx
    rsi = v9154;

    // 0x181027e62: mov rax, rsi
    rax = v9165;

    // 0x181027e69: mov r9, rsi
    r9 = v9165;

    // 0x181027eb6: sub r8, rax
    r8 = v9261;

    // 0x181027ec1: add r8, rax
    r8 = v9257;

    // 0x181027ec4: sub r9, r8
    r9 = v9229;

    // 0x181027ed1: mov rbx, r13
    rbx = v8366;

    // 0x181027ed4: xor rbx, r10
    rbx = v9291;

    // 0x181027edb: mov rax, rbx
    rax = v9302;

    // 0x181027ee2: mov rsi, rbx
    rsi = v9302;

    // 0x181027f12: add rdx, r8
    rdx = v9275;

    // 0x181027f15: sub rsi, rdx
    rsi = v9356;

    // 0x181027f22: mov r10, r13
    r10 = v8366;

    // 0x181027f25: xor r10, r9
    r10 = v9383;

    // 0x181027f2c: mov rax, r10
    rax = v9394;

    // 0x181027f33: mov r14, r10
    r14 = v9394;

    // 0x181027f52: xor r14, r10
    r14 = v9394;

    // 0x181027f67: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5409;

    // 0x181027f80: sub r10, r9
    r10 = v9476;

    // 0x181027f83: mov r11, qword ptr [rbp - 0x50]
    r11 = v5870;

    // 0x181027f8b: sub r14, rdx
    r14 = v9450;

    // 0x181027f8e: sub r14, rbx
    r14 = v9492;

    // 0x181027f91: sub r14, r10
    r14 = v9500;

    // 0x181027f9e: xor r13, rsi
    r13 = v9516;

    // 0x181027fa5: mov rax, r13
    rax = v9525;

    // 0x181027fac: mov r15, r13
    r15 = v9525;

    // 0x181027fc7: xor r15, r13
    r15 = v9525;

    // 0x181027fd5: mov rcx, r15
    rcx = v9579;

    // 0x181027fd8: sub rcx, rdx
    rcx = v9586;

    // 0x181027fdb: sub rcx, rbx
    rcx = v9588;

    // 0x181027fe6: sub rcx, r10
    rcx = v9596;

    // 0x181027fe9: sub rcx, rax
    rcx = v9608;

    // 0x181027ff9: add r9, qword ptr [rbp - 0xb0]
    r9 = v5980;

    // 0x181028000: add r9, r10
    r9 = v9634;

    // 0x181028003: add r9, rax
    r9 = v9642;

    // 0x18102801b: add rax, rdx
    rax = v9660;

    // 0x18102801e: mov r13, rax
    r13 = v9672;

    // 0x18102802f: mov r8, qword ptr [rbp - 0x18]
    r8 = v2907;

    // 0x181028036: mov rsi, qword ptr [rbp - 0x150]
    rsi = v6045;

    // 0x18102803d: sub rcx, rsi
    rcx = t2;

    // 0x18102804a: add rax, rcx
    rax = t3;

    // 0x18102804d: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5104;

    // 0x181028058: mov r12, qword ptr [rbp - 0x158]
    r12 = v6006;

    // 0x18102805f: sub r12, rsi
    r12 = t4;

    // 0x181028062: sub r12, rax
    r12 = v9732;

    // 0x181028065: mov r10, rdi
    r10 = v9468;

    // 0x181028068: mov rcx, rdi
    rcx = v9468;

    // 0x18102806b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5124;

    // 0x181028072: or rcx, rdx
    rcx = v9752;

    // 0x181028080: add rax, rcx
    rax = v9772;

    // 0x181028083: sub r12, rcx
    r12 = v9740;

    // 0x181028086: mov rcx, rsi
    rcx = v9704;

    // 0x181028089: add rcx, rax
    rcx = v9792;

    // 0x18102808f: mov rdi, r11
    rdi = v9486;

    // 0x181028096: add rcx, rax
    rcx = v9794;

    // 0x181028099: sub r12, rax
    r12 = v9784;

    // 0x18102809c: mov rsi, qword ptr [rbp - 0x170]
    rsi = v5852;

    // 0x1810280a7: add r12, rcx
    r12 = v9816;

    // 0x1810280b4: mov r11, r8
    r11 = v9695;

    // 0x1810280ba: mov rbx, qword ptr [rbp - 0x168]
    rbx = v6019;

    // 0x1810280c1: sub rbx, rax
    rbx = t5;

    // 0x1810280ce: add rcx, rbx
    rcx = t6;

    // 0x1810280d1: mov rbx, rdx
    rbx = v9752;

    // 0x1810280d4: mov r8, rdx
    r8 = v9752;

    // 0x1810280d7: or rbx, r9
    rbx = v9724;

    // 0x1810280da: mov rdx, rbx
    rdx = v9881;

    // 0x1810280dd: or rdx, r10
    rdx = v9748;

    // 0x1810280f4: sub r9, rdx
    r9 = v9910;

    // 0x181028104: sub rcx, rdx
    rcx = v9869;

    // 0x181028107: add rdx, rax
    rdx = v9850;

    // 0x18102810e: sub rcx, r14
    rcx = v9936;

    // 0x181028111: add rdx, r14
    rdx = v9944;

    // 0x181028125: add rax, rcx
    rax = v9974;

    // 0x181028148: mov r9, qword ptr [rbp - 0x138]
    r9 = v3272;

    // 0x18102814f: mov rdx, r9
    rdx = v10024;

    // 0x181028152: or rdx, r11
    rdx = v10026;

    // 0x181028155: or rdx, rdi
    rdx = v10028;

    // 0x181028158: or rdx, r8
    rdx = v10035;

    // 0x18102815b: or rdx, rsi
    rdx = v10042;

    // 0x18102815e: or rdx, r10
    rdx = v10049;

    // 0x181028161: imul rdx, qword ptr [rbp - 0x188]
    rdx = v5936;

    // 0x181028169: add rdx, rcx
    rdx = t7;

    // 0x18102816c: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v5278;

    // 0x18102817a: mov r8, qword ptr [rbp - 0x68]
    r8 = v6303;

    // 0x18102817e: mov rcx, r8
    rcx = v10084;

    // 0x181028181: mov rsi, qword ptr [rbp - 0x190]
    rsi = v6032;

    // 0x181028188: sub rcx, rsi
    rcx = t8;

    // 0x181028192: mov r14, qword ptr [rbp - 0x90]
    r14 = v2673;

    // 0x1810281ae: mov rax, qword ptr [rbp - 0x198]
    rax = v5965;

    // 0x1810281bc: setne al
    rax = t9;

    // 0x1810281bf: mov rdx, r9
    rdx = v10024;

    // 0x1810281c9: or rbx, qword ptr [rbp - 0x1a0]
    rbx = v5883;

    // 0x1810281d4: add rbx, rsi
    rbx = v10088;

    // 0x1810281d7: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4970;

    // 0x1810281de: mov r11, qword ptr [rbp - 0x118]
    r11 = v7587;

    // 0x181028201: mov rax, rsi
    rax = v10207;

    // 0x181028207: mov r10, rax
    r10 = v10221;

    // 0x18102820a: add rdx, rdi
    rdx = v10213;

    // 0x18102820d: mov r9, qword ptr [rbp - 0x98]
    r9 = v6129;

    // 0x181028218: add r12, rdx
    r12 = v10228;

    // 0x18102821b: add r10, r11
    r10 = v10205;

    // 0x181028228: mov r14, qword ptr [rbp - 0x1b0]
    r14 = v6071;

    // 0x181028232: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v6058;

    // 0x181028254: mov rax, rsi
    rax = v10207;

    // 0x18102825a: mov rbx, rax
    rbx = v10307;

    // 0x18102825d: add rdx, rdi
    rdx = v10299;

    // 0x181028264: add r13, rdx
    r13 = v10314;

    // 0x181028267: add rbx, r14
    rbx = v10279;

    // 0x18102826a: adc r13, rcx
    r13 = v10289;

    // 0x18102827f: mov r14, qword ptr [rbp - 0x20]
    r14 = v3313;

    // 0x181028288: mov r9, qword ptr [rbp - 0x18]
    r9 = v2907;

    // 0x181028296: mov rax, qword ptr [rbp - 0x38]
    rax = v3968;

    // 0x1810282ac: mov r8, r9
    r8 = v10420;

    // 0x1810282de: mov r9, qword ptr [rbp - 0x218]
    r9 = v4322;

    // 0x1810282fa: mov r14, rdi
    r14 = v10515;

    // 0x1810282fd: or r14, r8
    r14 = v10427;

    // 0x181028300: mov rax, r14
    rax = v10524;

    // 0x181028306: mov rbx, rax
    rbx = v10533;

    // 0x18102830d: add rdx, r13
    rdx = v10540;

    // 0x181028310: add rbx, r10
    rbx = v10250;

    // 0x181028316: mov r8, qword ptr [rbp - 0x90]
    r8 = v2673;

    // 0x181028324: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v6097;

    // 0x181028339: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v6084;

    // 0x181028353: mov rax, qword ptr [rbp - 0x220]
    rax = v3938;

    // 0x18102835a: or rax, qword ptr [rbp - 0x80]
    rax = v10621;

    // 0x18102835e: or rax, r9
    rax = v10623;

    // 0x181028365: mul rdx
    rax = v10605;

    // 0x181028368: or rdx, rcx
    rdx = v10637;

    // 0x1810283a7: add rax, r11
    rax = v10205;

    // 0x1810283ba: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5104;

    // 0x1810283c5: mov r11, qword ptr [rbp - 0x68]
    r11 = v6303;

    // 0x1810283c9: lea rbx, [rdx + r11]
    rbx = v10722;

    // 0x1810283cd: sub rbx, rcx
    rbx = v10748;

    // 0x1810283d0: mov r9, qword ptr [rbp - 0xa0]
    r9 = v9754;

    // 0x1810283db: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8564;

    // 0x1810283e2: sub rsi, rcx
    rsi = v10766;

    // 0x1810283e5: sub rsi, r9
    rsi = v10774;

    // 0x1810283e8: mov r10, r9
    r10 = v10760;

    // 0x181028406: add r14, rdx
    r14 = v10722;

    // 0x181028409: add rax, rcx
    rax = v10714;

    // 0x18102840c: sub r14, rcx
    r14 = v10808;

    // 0x181028414: sub r14, r10
    r14 = v10824;

    // 0x18102841b: sub r14, r9
    r14 = v10836;

    // 0x18102841e: add rax, rcx
    rax = v10816;

    // 0x181028421: sub rbx, rcx
    rbx = v10750;

    // 0x181028424: mov r11, qword ptr [rbp - 0x128]
    r11 = v5552;

    // 0x18102842f: add rax, r14
    rax = v10854;

    // 0x181028432: sub rbx, r14
    rbx = v10862;

    // 0x181028435: mov r14, qword ptr [rbp - 0x130]
    r14 = v5813;

    // 0x181028440: add rbx, rax
    rbx = v10876;

    // 0x18102844d: mov rax, qword ptr [rbp - 0x98]
    rax = v6129;

    // 0x181028465: mov r9, rax
    r9 = v10916;

    // 0x181028468: mov rcx, rdx
    rcx = v10917;

    // 0x18102846b: add rcx, r10
    rcx = v10910;

    // 0x18102846e: mov rax, qword ptr [rbp - 0x1e0]
    rax = v6167;

    // 0x181028475: add rax, qword ptr [rbp - 0x48]
    rax = v8235;

    // 0x181028479: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v6186;

    // 0x181028484: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10420;

    // 0x181028490: mov r13, qword ptr [rbp - 0x1f0]
    r13 = v6205;

    // 0x181028497: sub r13, rax
    r13 = v10963;

    // 0x18102849a: mov r10, rax
    r10 = v10959;

    // 0x18102849d: mov rax, qword ptr [rbp - 0x1f8]
    rax = v6224;

    // 0x1810284a4: sbb rax, rdx
    rax = v10975;

    // 0x1810284a7: mov r12, rdx
    r12 = v10955;

    // 0x1810284aa: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2673;

    // 0x1810284bc: mov rbx, rax
    rbx = v11000;

    // 0x1810284bf: mov rax, rdi
    rax = v10515;

    // 0x1810284c5: add rdx, rbx
    rdx = v11004;

    // 0x1810284c8: add r10, qword ptr [rbp - 0x68]
    r10 = v6303;

    // 0x1810284d0: add r10, r9
    r10 = v10921;

    // 0x1810284d6: add r10, rax
    r10 = v11008;

    // 0x1810284ea: mov r12, rsi
    r12 = v10987;

    // 0x1810284f7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9200;

    // 0x181028502: add rax, rcx
    rax = v11095;

    // 0x181028505: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9229;

    // 0x181028519: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5124;

    // 0x181028524: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9450;

    // 0x18102852e: sub rdx, rcx
    rdx = v11145;

    // 0x181028531: mov rdi, rdx
    rdi = v11153;

    // 0x181028548: sub r15, rcx
    r15 = v11177;

    // 0x18102854b: sub r15, rdx
    r15 = v11185;

    // 0x181028562: add rax, rcx
    rax = v11211;

    // 0x181028565: add rax, rdx
    rax = v11219;

    // 0x181028579: add rcx, rdi
    rcx = v11237;

    // 0x18102858d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4970;

    // 0x1810285b0: add rcx, rdx
    rcx = v11282;

    // 0x1810285b7: sub rdx, rcx
    rdx = v11278;

    // 0x1810285c4: add rsi, rdx
    rsi = v11304;

    // 0x1810285cb: sub rdx, rsi
    rdx = v11296;

    // 0x1810285d8: add rdi, rdx
    rdi = v11326;

    // 0x1810285e3: sub rdx, rdi
    rdx = v11318;

    // 0x1810285f0: add r8, rdx
    r8 = v11348;

    // 0x1810285f8: sub rdx, r8
    rdx = v11340;

    // 0x181028605: add r9, rdx
    r9 = v11370;

    // 0x18102860c: sub rdx, r9
    rdx = v11362;

    // 0x181028619: add r10, rdx
    r10 = v11392;

    // 0x181028620: add rax, qword ptr [rbp - 0x28]
    rax = v5993;

    // 0x181028624: add rax, rcx
    rax = v11406;

    // 0x181028627: add rax, rsi
    rax = v11414;

    // 0x18102862a: add rax, rdi
    rax = v11422;

    // 0x18102862d: add rax, r8
    rax = v11430;

    // 0x181028630: add rax, r9
    rax = v11438;

    // 0x181028633: add rax, r10
    rax = v11446;

    // 0x18102864e: pop rbp
    rbp = v2057;

    // 0x1803913ba: mov rsp, r12
    rsp = v11091;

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
    rcx = v9838;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9986;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10067;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10151;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10195;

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
    rax = v10898;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v11522;

    // 0x180185aa0: mov rbx, rcx
    rbx = v11520;

    // 0x180185aad: mov rdx, rcx
    rdx = v11520;

    // 0x180185ab0: imul rdx, rax
    rdx = t10;

    // 0x180185ab4: mov r15, rdx
    r15 = v11672;

    // 0x180185ab7: shr r15, 0x20
    r15 = t11;

    // 0x180185abb: mov rcx, rdx
    rcx = v11672;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t12;

    // 0x180185ac2: shr r15, cl
    r15 = t13;

    // 0x180185ac5: xor r15, rdx
    r15 = t14;

    // 0x180185ac8: imul r15, rax
    r15 = t15;

    // 0x180185acc: xor r15, rbx
    r15 = t16;

    // 0x180185ad9: imul rax, r15
    rax = t17;

    // 0x180185ae4: neg rax
    rax = t18;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t19;

    // 0x180185b00: neg rax
    rax = t20;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t21;

    // 0x180185b1c: neg rax
    rax = t22;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t23;

    // 0x180185b38: neg rax
    rax = t24;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t25;

    // 0x180185b57: xor r8, rbx
    r8 = t26;

    // 0x180185b5a: xor r8, rax
    r8 = t27;

    // 0x180185b67: imul rax, r15
    rax = t28;

    // 0x180185b72: sub r9, rax
    r9 = t29;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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

    // 0x1803f34c5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f3e052: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f3e063: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181026a22: push rbp
    *(uint8_t*)0x7fff001fee37 = t107;
    *(uint8_t*)0x7fff001fee36 = t108;
    *(uint8_t*)0x7fff001fee35 = t109;
    *(uint8_t*)0x7fff001fee34 = t110;
    *(uint8_t*)0x7fff001fee33 = t111;
    *(uint8_t*)0x7fff001fee32 = t112;
    *(uint8_t*)0x7fff001fee31 = t113;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181026a30: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x181026a4f: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2811;

    // 0x181026a5d: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x181026a6e: cmp r10, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026b98: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026ba6: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3214;

    // 0x181026bb1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3236;

    // 0x181026bc1: cmp r9, rax
    *(bytes<0>*)<sym> = 0xccb06fcd9586ca7d;

    // 0x181026bc7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3272;

    // 0x181026bdb: cmp r9, rax
    *(bytes<0>*)<sym> = 0xccb06fcd9586ca7e;

    // 0x181026bde: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2907;

    // 0x181026be6: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3313;

    // 0x181026bf6: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x181026c06: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3357;

    // 0x181026c0e: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x181026c16: cmp esi, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x181026c2f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3436;

    // 0x181026c33: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026cd1: cmp r8, rax
    *(bytes<0>*)<sym> = 0x591fa5aca1cb49cf;

    // 0x181026cd8: mov dword ptr [rbp - 0xfc], r9d
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x181026cff: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x22;

    // 0x181026d14: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0xb1;
    *(uint8_t*)0x7fff001fec26 = 0xb;
    *(uint8_t*)0x7fff001fec25 = 0xab;
    *(uint8_t*)0x7fff001fec24 = 0x98;
    *(uint8_t*)0x7fff001fec23 = 0x25;
    *(uint8_t*)0x7fff001fec22 = 0x5;
    *(uint8_t*)0x7fff001fec21 = 0x8d;
    *(uint64_t*)0x7fff001fec20 = v3618;

    // 0x181026d27: cmp r11, rax
    *(bytes<0>*)<sym> = 0xed4157c591ff99d0;

    // 0x181026d30: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x181026d78: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb681228474e657cd;

    // 0x181026d83: mov dword ptr [rbp - 0xf4], ecx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x181026d8e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3864;

    // 0x181026da4: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3904;

    // 0x181026db8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1397a47b29a21665;

    // 0x181026dbe: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3938;

    // 0x181026dd1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1397a47b29a21666;

    // 0x181026dda: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3968;

    // 0x181026dee: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3987;

    // 0x181026dfc: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v4007;

    // 0x181026e03: cmp r12, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026e94: cmp r10, rax
    *(bytes<0>*)<sym> = 0x25e5d765553a721f;

    // 0x181026e9b: mov dword ptr [rbp - 0xec], esi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x181026ec5: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x3a;

    // 0x181026edb: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0xae;
    *(uint8_t*)0x7fff001fec2e = 0xb1;
    *(uint8_t*)0x7fff001fec2d = 0x13;
    *(uint8_t*)0x7fff001fec2c = 0xf9;
    *(uint8_t*)0x7fff001fec2b = 0x15;
    *(uint8_t*)0x7fff001fec2a = 0x1c;
    *(uint8_t*)0x7fff001fec29 = 0x38;
    *(uint64_t*)0x7fff001fec28 = v4198;

    // 0x181026eee: cmp r12, rax
    *(bytes<0>*)<sym> = 0x7cc6eb79195b95ef;

    // 0x181026ef7: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v4322;

    // 0x181026f3d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x15f4da37a464b943;

    // 0x181026f48: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x181026f55: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v4427;

    // 0x181026f72: cmp eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x10;

    // 0x181026f8a: cmp ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181026fde: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4615;

    // 0x181027037: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0xa2;
    *(uint8_t*)0x7fff001fecb6 = 0x9;
    *(uint8_t*)0x7fff001fecb5 = 0x25;
    *(uint8_t*)0x7fff001fecb4 = 0xc0;
    *(uint8_t*)0x7fff001fecb3 = 0x28;
    *(uint8_t*)0x7fff001fecb2 = 0xac;
    *(uint8_t*)0x7fff001fecb1 = 0x53;
    *(uint64_t*)0x7fff001fecb0 = v4712;

    // 0x181027087: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x7f;
    *(uint8_t*)0x7fff001fec8e = 0x87;
    *(uint8_t*)0x7fff001fec8d = 0xa1;
    *(uint8_t*)0x7fff001fec8c = 0x10;
    *(uint8_t*)0x7fff001fec8b = 0x8d;
    *(uint8_t*)0x7fff001fec8a = 0xc7;
    *(uint8_t*)0x7fff001fec89 = 0x26;
    *(uint64_t*)0x7fff001fec88 = v4684;

    // 0x1810270a0: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4845;

    // 0x1810270f0: cmp r13, rax
    *(bytes<0>*)<sym> = 0x861b4b28e3058e10;

    // 0x1810270f6: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4953;

    // 0x181027108: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4970;

    // 0x18102717c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5104;

    // 0x181027189: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5124;

    // 0x1810271a5: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x2f;
    *(uint8_t*)0x7fff001fec36 = 0xa7;
    *(uint8_t*)0x7fff001fec35 = 0x41;
    *(uint8_t*)0x7fff001fec34 = 0xcb;
    *(uint8_t*)0x7fff001fec33 = 0x69;
    *(uint8_t*)0x7fff001fec32 = 0xe5;
    *(uint8_t*)0x7fff001fec31 = 0x6a;
    *(uint64_t*)0x7fff001fec30 = v5160;

    // 0x1810271b2: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1810271ee: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x76;
    *(uint8_t*)0x7fff001fecbe = 0x4b;
    *(uint8_t*)0x7fff001fecbd = 0x48;
    *(uint8_t*)0x7fff001fecbc = 0xef;
    *(uint8_t*)0x7fff001fecbb = 0xf6;
    *(uint8_t*)0x7fff001fecba = 0x5c;
    *(uint8_t*)0x7fff001fecb9 = 0x15;
    *(uint64_t*)0x7fff001fecb8 = v5096;

    // 0x181027204: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0xd8;
    *(uint8_t*)0x7fff001fec5e = 0x62;
    *(uint8_t*)0x7fff001fec5d = 0x5;
    *(uint8_t*)0x7fff001fec5c = 0x95;
    *(uint8_t*)0x7fff001fec5b = 0xec;
    *(uint8_t*)0x7fff001fec5a = 0x83;
    *(uint8_t*)0x7fff001fec59 = 0x47;
    *(uint64_t*)0x7fff001fec58 = v5278;

    // 0x181027210: mov dword ptr [rbp - 0xe4], eax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x181027256: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x1d;
    *(uint8_t*)0x7fff001fec66 = 0x19;
    *(uint8_t*)0x7fff001fec65 = 0xf4;
    *(uint8_t*)0x7fff001fec64 = 0x42;
    *(uint8_t*)0x7fff001fec63 = 0xdc;
    *(uint8_t*)0x7fff001fec62 = 0x3f;
    *(uint8_t*)0x7fff001fec61 = 0x66;
    *(uint64_t*)0x7fff001fec60 = v5371;

    // 0x181027265: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x181027272: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5409;

    // 0x1810272f0: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5552;

    // 0x181027306: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5870ddde61d01518;

    // 0x18102730f: mov dword ptr [rbp - 0xdc], ecx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x18102734d: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0xa8;
    *(uint8_t*)0x7fff001fecd6 = 0x32;
    *(uint8_t*)0x7fff001fecd5 = 0x2a;
    *(uint8_t*)0x7fff001fecd4 = 0x74;
    *(uint8_t*)0x7fff001fecd3 = 0x30;
    *(uint8_t*)0x7fff001fecd2 = 0x65;
    *(uint8_t*)0x7fff001fecd1 = 0xc6;
    *(uint64_t*)0x7fff001fecd0 = v5537;

    // 0x181027360: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd115fc1807ae8718;

    // 0x181027367: mov dword ptr [rbp - 0xd4], edi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x1810273aa: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb523b5bd2a42411;

    // 0x1810273c2: mov dword ptr [rbp - 0xd8], esi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1810273cf: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5813;

    // 0x1810273ee: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5852;

    // 0x1810273f9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5870;

    // 0x181027400: mov qword ptr [rbp - 0x1a0], r14
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5883;

    // 0x181027443: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t114;
    *(uint8_t*)0x7fff001fecae = t115;
    *(uint8_t*)0x7fff001fecad = t116;
    *(uint8_t*)0x7fff001fecac = t117;
    *(uint8_t*)0x7fff001fecab = t118;
    *(uint8_t*)0x7fff001fecaa = t119;
    *(uint8_t*)0x7fff001feca9 = t120;
    *(uint64_t*)0x7fff001feca8 = v5936;

    // 0x18102745f: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t121;
    *(uint8_t*)0x7fff001fec9e = t122;
    *(uint8_t*)0x7fff001fec9d = t123;
    *(uint8_t*)0x7fff001fec9c = t124;
    *(uint8_t*)0x7fff001fec9b = t125;
    *(uint8_t*)0x7fff001fec9a = t126;
    *(uint8_t*)0x7fff001fec99 = t127;
    *(uint64_t*)0x7fff001fec98 = v5965;

    // 0x181027469: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xb7;
    *(uint8_t*)0x7fff001fed86 = 0x64;
    *(uint8_t*)0x7fff001fed85 = 0x1c;
    *(uint8_t*)0x7fff001fed84 = 0x19;
    *(uint8_t*)0x7fff001fed83 = 0x91;
    *(uint8_t*)0x7fff001fed82 = 0x61;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5980;

    // 0x181027474: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xb6;
    *(uint64_t*)0x7fff001fee08 = v5993;

    // 0x18102747c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t128;
    *(uint8_t*)0x7fff001fecde = t129;
    *(uint8_t*)0x7fff001fecdd = t130;
    *(uint8_t*)0x7fff001fecdc = t131;
    *(uint8_t*)0x7fff001fecdb = t132;
    *(uint8_t*)0x7fff001fecda = t133;
    *(uint8_t*)0x7fff001fecd9 = t134;
    *(uint64_t*)0x7fff001fecd8 = v6006;

    // 0x18102748a: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t135;
    *(uint8_t*)0x7fff001fecce = t136;
    *(uint8_t*)0x7fff001feccd = t137;
    *(uint8_t*)0x7fff001feccc = t138;
    *(uint8_t*)0x7fff001feccb = t139;
    *(uint8_t*)0x7fff001fecca = t140;
    *(uint8_t*)0x7fff001fecc9 = t141;
    *(uint64_t*)0x7fff001fecc8 = v6019;

    // 0x181027498: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t142;
    *(uint8_t*)0x7fff001feca6 = t143;
    *(uint8_t*)0x7fff001feca5 = t144;
    *(uint8_t*)0x7fff001feca4 = t145;
    *(uint8_t*)0x7fff001feca3 = t146;
    *(uint8_t*)0x7fff001feca2 = t147;
    *(uint8_t*)0x7fff001feca1 = t148;
    *(uint64_t*)0x7fff001feca0 = v6032;

    // 0x1810274a6: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t149;
    *(uint8_t*)0x7fff001fece6 = t150;
    *(uint8_t*)0x7fff001fece5 = t151;
    *(uint8_t*)0x7fff001fece4 = t152;
    *(uint8_t*)0x7fff001fece3 = t153;
    *(uint8_t*)0x7fff001fece2 = t154;
    *(uint8_t*)0x7fff001fece1 = t155;
    *(uint64_t*)0x7fff001fece0 = v6045;

    // 0x1810274b4: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v6058;

    // 0x1810274c2: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v6071;

    // 0x1810274d0: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v6084;

    // 0x1810274de: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v6097;

    // 0x1810274fa: mov qword ptr [rbx + rax], rcx
    *(uint8_t*)0x7fff001fed27 = t156;
    *(uint8_t*)0x7fff001fed26 = t157;
    *(uint8_t*)0x7fff001fed25 = t158;
    *(uint8_t*)0x7fff001fed24 = t159;
    *(uint8_t*)0x7fff001fed23 = t160;
    *(uint8_t*)0x7fff001fed22 = t161;
    *(uint8_t*)0x7fff001fed21 = t162;
    *(uint64_t*)0x7fff001fed20 = v6110;

    // 0x181027509: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6129;

    // 0x181027534: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v6167;

    // 0x18102753f: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v6186;

    // 0x181027549: mov qword ptr [rbp - 0x1f0], rdi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v6205;

    // 0x181027553: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v6224;

    // 0x181027616: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001fed20 = v6436;

    // 0x18102761a: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6303;

    // 0x181027632: cmp rcx, qword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = v6476;

    // 0x18102766d: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x18;

    // 0x181027686: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810276d7: cmp rax, r15
    *(bytes<0>*)<sym> = v6680;

    // 0x18102774f: cmp rcx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027782: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x1c;

    // 0x18102779a: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810277ed: cmp rdx, r15
    *(bytes<0>*)<sym> = v7084;

    // 0x181027875: mov dword ptr [rsi + rax], ecx
    *(uint32_t*)0x7fff001fed20 = 0x5;

    // 0x1810278c5: mov qword ptr [r10 + r9], rcx
    *(uint8_t*)0x7fff001fec07 = 0x82;
    *(uint8_t*)0x7fff001fec06 = 0xa1;
    *(uint8_t*)0x7fff001fec05 = 0x3d;
    *(uint8_t*)0x7fff001fec04 = 0x19;
    *(uint8_t*)0x7fff001fec03 = 0x5f;
    *(uint8_t*)0x7fff001fec02 = 0x8b;
    *(uint8_t*)0x7fff001fec01 = 0x31;
    *(uint64_t*)0x7fff001fec00 = v7298;

    // 0x1810278da: cmp ecx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810278f6: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027948: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7538;

    // 0x18102795c: cmp rdx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027973: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7587;

    // 0x18102799d: cmp r9d, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810279b6: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027a56: mov qword ptr [r10 + rdx], r11
    *(uint64_t*)0x7fff001fed20 = v7863;

    // 0x181027aa4: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7977;

    // 0x181027abf: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7992;

    // 0x181027aed: cmp r10d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x30;

    // 0x181027b06: cmp r14d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027b7c: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x82;
    *(uint8_t*)0x7fff001fedee = 0xa1;
    *(uint8_t*)0x7fff001feded = 0x3d;
    *(uint8_t*)0x7fff001fedec = 0x19;
    *(uint8_t*)0x7fff001fedeb = 0x5f;
    *(uint8_t*)0x7fff001fedea = 0x8b;
    *(uint8_t*)0x7fff001fede9 = 0x31;
    *(uint64_t*)0x7fff001fede8 = v8235;

    // 0x181027b88: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8256;

    // 0x181027bdf: movdqu xmmword ptr [r9 + rsi], xmm1
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x181027bf9: cmp rsi, rcx
    *(bytes<0>*)<sym> = v8372;

    // 0x181027c41: cmp rcx, qword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = v8453;

    // 0x181027c97: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x8e;
    *(uint8_t*)0x7fff001fedd6 = 0x75;
    *(uint8_t*)0x7fff001fedd5 = 0x40;
    *(uint8_t*)0x7fff001fedd4 = 0xc8;
    *(uint8_t*)0x7fff001fedd3 = 0x43;
    *(uint8_t*)0x7fff001fedd2 = 0x3;
    *(uint8_t*)0x7fff001fedd1 = 0x5;
    *(uint64_t*)0x7fff001fedd0 = v8564;

    // 0x181027cd5: cmp ecx, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027cf0: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027d59: cmp rax, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x181027d61: mov qword ptr [rsi + rdx], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8617;

    // 0x181027dbc: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x46;
    *(uint8_t*)0x7fff001fedbe = 0x2a;
    *(uint8_t*)0x7fff001fedbd = 0x7b;
    *(uint8_t*)0x7fff001fedbc = 0xf;
    *(uint8_t*)0x7fff001fedbb = 0x63;
    *(uint8_t*)0x7fff001fedba = 0xba;
    *(uint8_t*)0x7fff001fedb9 = 0x4d;
    *(uint64_t*)0x7fff001fedb8 = v8947;

    // 0x181027dcf: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x91;
    *(uint8_t*)0x7fff001fedae = 0x28;
    *(uint8_t*)0x7fff001fedad = 0xa7;
    *(uint8_t*)0x7fff001fedac = 0x9;
    *(uint8_t*)0x7fff001fedab = 0xa4;
    *(uint8_t*)0x7fff001fedaa = 0xdc;
    *(uint8_t*)0x7fff001feda9 = 0x64;
    *(uint64_t*)0x7fff001feda8 = v8974;

    // 0x181027dda: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xff;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0xff;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xff;
    *(uint64_t*)0x7fff001fedd8 = v8993;

    // 0x181027e13: movdqu xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint8_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint128_t*)0x7fff001ff1a0 = 0x10;

    // 0x181027e81: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0xd8;
    *(uint8_t*)0x7fff001fee26 = 0xf3;
    *(uint8_t*)0x7fff001fee25 = 0x57;
    *(uint8_t*)0x7fff001fee24 = 0xa8;
    *(uint8_t*)0x7fff001fee23 = 0xb;
    *(uint8_t*)0x7fff001fee22 = 0xf6;
    *(uint8_t*)0x7fff001fee21 = 0xa0;
    *(uint64_t*)0x7fff001fee20 = v9200;

    // 0x181027e93: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x47;
    *(uint8_t*)0x7fff001fee06 = 0xa1;
    *(uint8_t*)0x7fff001fee05 = 0xbe;
    *(uint8_t*)0x7fff001fee04 = 0xd9;
    *(uint8_t*)0x7fff001fee03 = 0x10;
    *(uint8_t*)0x7fff001fee02 = 0x8e;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v9229;

    // 0x181027f60: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x73;
    *(uint8_t*)0x7fff001fed8e = 0x61;
    *(uint8_t*)0x7fff001fed8d = 0xab;
    *(uint8_t*)0x7fff001fed8c = 0x5e;
    *(uint8_t*)0x7fff001fed8b = 0xc7;
    *(uint8_t*)0x7fff001fed8a = 0x20;
    *(uint8_t*)0x7fff001fed89 = 0xec;
    *(uint64_t*)0x7fff001fed88 = v9450;

    // 0x181028021: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x11;
    *(uint8_t*)0x7fff001fedc6 = 0xbe;
    *(uint8_t*)0x7fff001fedc5 = 0x5b;
    *(uint8_t*)0x7fff001fedc4 = 0x13;
    *(uint8_t*)0x7fff001fedc3 = 0xc7;
    *(uint8_t*)0x7fff001fedc2 = 0xa4;
    *(uint8_t*)0x7fff001fedc1 = 0x45;
    *(uint64_t*)0x7fff001fedc0 = v9672;

    // 0x181028075: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9754;

    // 0x181028144: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10006;

    // 0x181028199: mov qword ptr [r14], r13
    *(uint8_t*)0x7fff001fee47 = 0x11;
    *(uint8_t*)0x7fff001fee46 = 0xbe;
    *(uint8_t*)0x7fff001fee45 = 0x5b;
    *(uint8_t*)0x7fff001fee44 = 0x13;
    *(uint8_t*)0x7fff001fee43 = 0xc7;
    *(uint8_t*)0x7fff001fee42 = 0xa4;
    *(uint8_t*)0x7fff001fee41 = 0x45;
    *(uint64_t*)0x7fff001fee40 = v9680;

    // 0x18102819c: mov qword ptr [r14 + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t163;
    *(uint8_t*)0x7fff001feebe = t164;
    *(uint8_t*)0x7fff001feebd = t165;
    *(uint8_t*)0x7fff001feebc = t166;
    *(uint8_t*)0x7fff001feebb = t167;
    *(uint8_t*)0x7fff001feeba = t168;
    *(uint8_t*)0x7fff001feeb9 = t169;
    *(uint64_t*)0x7fff001feeb8 = v9838;

    // 0x1810281a0: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v9986;

    // 0x1810281a7: mov qword ptr [r14 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t170;
    *(uint8_t*)0x7fff001feefe = t171;
    *(uint8_t*)0x7fff001feefd = t172;
    *(uint8_t*)0x7fff001feefc = t173;
    *(uint8_t*)0x7fff001feefb = t174;
    *(uint8_t*)0x7fff001feefa = t175;
    *(uint8_t*)0x7fff001feef9 = t176;
    *(uint64_t*)0x7fff001feef8 = v10067;

    // 0x1810281b5: mov qword ptr [r14 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t177;
    *(uint8_t*)0x7fff001fef0e = t178;
    *(uint8_t*)0x7fff001fef0d = t179;
    *(uint8_t*)0x7fff001fef0c = t180;
    *(uint8_t*)0x7fff001fef0b = t181;
    *(uint8_t*)0x7fff001fef0a = t182;
    *(uint8_t*)0x7fff001fef09 = t183;
    *(uint64_t*)0x7fff001fef08 = v10151;

    // 0x181028221: mov qword ptr [r14 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t184;
    *(uint8_t*)0x7fff001fef36 = t185;
    *(uint8_t*)0x7fff001fef35 = t186;
    *(uint8_t*)0x7fff001fef34 = t187;
    *(uint8_t*)0x7fff001fef33 = t188;
    *(uint8_t*)0x7fff001fef32 = t189;
    *(uint8_t*)0x7fff001fef31 = t190;
    *(uint64_t*)0x7fff001fef30 = v10195;

    // 0x1810282af: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10420;

    // 0x18102831d: mov qword ptr [r8 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v10560;

    // 0x181028376: mov qword ptr [r8 + 0x140], rbx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v10552;

    // 0x18102837d: mov qword ptr [r8 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v10661;

    // 0x181028384: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10653;

    // 0x1810284b1: mov qword ptr [rsi + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10898;

    // 0x1810284dc: mov qword ptr [rsi + 0x188], r12
    *(uint64_t*)0x7fff001fefc8 = v11061;

    // 0x1810284e3: mov qword ptr [rsi + 0x180], r10
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11053;

    // 0x18102857c: mov qword ptr [rsi + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11249;

    // 0x1803913bd: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x13;
    *(uint64_t*)0x7fff001fee38 = 0x1803913c2;

    // 0x1803913ca: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x13;
    *(uint64_t*)0x7fff001feff8 = 0x1803913cf;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t191;
    *(uint8_t*)0x7fff001feff6 = t192;
    *(uint8_t*)0x7fff001feff5 = t193;
    *(uint8_t*)0x7fff001feff4 = t194;
    *(uint8_t*)0x7fff001feff3 = t195;
    *(uint8_t*)0x7fff001feff2 = t196;
    *(uint8_t*)0x7fff001feff1 = t197;
    *(uint64_t*)0x7fff001feff0 = v11528;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t198;
    *(uint8_t*)0x7fff001fefee = t199;
    *(uint8_t*)0x7fff001fefed = t200;
    *(uint8_t*)0x7fff001fefec = t201;
    *(uint8_t*)0x7fff001fefeb = t202;
    *(uint8_t*)0x7fff001fefea = t203;
    *(uint8_t*)0x7fff001fefe9 = t204;
    *(uint64_t*)0x7fff001fefe8 = v11532;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v11542;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t205;
    *(uint8_t*)0x7fff001fefde = t206;
    *(uint8_t*)0x7fff001fefdd = t207;
    *(uint8_t*)0x7fff001fefdc = t208;
    *(uint8_t*)0x7fff001fefdb = t209;
    *(uint8_t*)0x7fff001fefda = t210;
    *(uint8_t*)0x7fff001fefd9 = t211;
    *(uint64_t*)0x7fff001fefd8 = v11548;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t212;
    *(uint8_t*)0x7fff001fefd6 = t213;
    *(uint8_t*)0x7fff001fefd5 = t214;
    *(uint8_t*)0x7fff001fefd4 = t215;
    *(uint8_t*)0x7fff001fefd3 = t216;
    *(uint8_t*)0x7fff001fefd2 = t217;
    *(uint8_t*)0x7fff001fefd1 = t218;
    *(uint64_t*)0x7fff001fefd0 = v11506;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t219;
    *(uint8_t*)0x7fff001fefce = t220;
    *(uint8_t*)0x7fff001fefcd = t221;
    *(uint8_t*)0x7fff001fefcc = t222;
    *(uint8_t*)0x7fff001fefcb = t223;
    *(uint8_t*)0x7fff001fefca = t224;
    *(uint8_t*)0x7fff001fefc9 = t225;
    *(uint64_t*)0x7fff001fefc8 = v11540;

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
    *(uint8_t*)0x0 = t226;
    *(uint8_t*)0x0 = t226;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t227;
    *(uint8_t*)0x0 = t227;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t228;
    *(uint8_t*)0x0 = t228;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t229;
    *(uint8_t*)0x0 = t229;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t230;
    *(uint8_t*)0x0 = t230;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t231;
    *(uint8_t*)0x0 = t231;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t232;
    *(uint8_t*)0x0 = t232;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t233;
    *(uint8_t*)0x0 = t233;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t234;
    *(uint8_t*)0x0 = t234;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t235;
    *(uint8_t*)0x0 = t235;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t236;
    *(uint8_t*)0x0 = t236;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t237;
    *(uint8_t*)0x0 = t237;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t238;
    *(uint8_t*)0x0 = t238;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t239;
    *(uint8_t*)0x0 = t239;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t240;
    *(uint8_t*)0x0 = t240;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t241;
    *(uint8_t*)0x0 = t241;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t242;
    *(uint8_t*)0x0 = t242;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t243;
    *(uint8_t*)0x0 = t243;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t244;
    *(uint8_t*)0x0 = t244;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t245;
    *(uint8_t*)0x0 = t245;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t246;
    *(uint8_t*)0x0 = t246;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t247;
    *(uint8_t*)0x0 = t247;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t248;
    *(uint8_t*)0x0 = t248;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t249;
    *(uint8_t*)0x0 = t249;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t250;
    *(uint8_t*)0x0 = t250;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t251;
    *(uint8_t*)0x0 = t251;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t252;
    *(uint8_t*)0x0 = t252;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t253;
    *(uint8_t*)0x0 = t253;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t254;
    *(uint8_t*)0x0 = t254;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t255;
    *(uint8_t*)0x0 = t255;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t256;
    *(uint8_t*)0x0 = t256;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t257;
    *(uint8_t*)0x0 = t257;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t258;
    *(uint8_t*)0x0 = t258;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t259;
    *(uint8_t*)0x0 = t259;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t260;
    *(uint8_t*)0x0 = t260;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t261;
    *(uint8_t*)0x0 = t261;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t262;
    *(uint8_t*)0x0 = t262;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t263;
    *(uint8_t*)0x0 = t263;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t264;
    *(uint8_t*)0x0 = t264;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t265;
    *(uint8_t*)0x0 = t265;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t266;
    *(uint8_t*)0x0 = t266;
```
