# Devirtualized pseudocode — chain bdll_1803d37f7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d37f7` |
| seed | `0xb9b057036f670684` |
| insns_emulated | `4000` |
| expected_insns | `2047` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd13c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1917 |
| raw mem_writes | 5516 |
| stmts after lifting | 3831 |
| constant-only writes before fold | 2740 |
| constant-only writes after fold  | 2740 |
| byte-stores coalesced | 197 |
| stmts killed by DCE | 1760 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.68 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd13e
```

## CSE common sub-expressions

```
    t1 = (v5792 - v5646)
    t2 = (v5805 + v5783)
    t3 = (v5813 - v5823)
    t4 = (v5835 + v5827)
    t5 = (v5849 + v5845)
    t6 = (v5997 - v5845)
    t7 = (v7223 - v7723)
    t8 = (v7725 - v7716)
    t9 = (v7741 + v7733)
   t10 = (v7761 + v7771)
   t11 = (v9065 - v9038)
   t12 = (v9067 - v9075)
   t13 = (v9057 + v9077)
   t14 = (v9108 - v9095)
   t15 = (v9124 + v9116)
   t16 = (v9134 + v9095)
   t17 = (v9142 + v9150)
   t18 = (v11775 - v11777)
   t19 = (v11896 - v11888)
   t20 = (v11906 + v11898)
   t21 = (v11908 - v11986)
   t22 = (v12042 - v12058)
   t23 = (v13258 * v13256)
   t24 = (v13264 >> 0x20)
   t25 = (v13273 >> 0x3c)
   t26 = (v13266 >> (zext<64>(extract<7:0>(v13275)) & 0x3f))
   t27 = (v13282 ^ v13260)
   t28 = (v13289 * v13256)
   t29 = (v13296 ^ v13254)
   t30 = (v13307 * v13300)
   t31 = -(v13309)
   t32 = (v13325 * v13300)
   t33 = -(v13327)
   t34 = (v13343 * v13300)
   t35 = -(v13345)
   t36 = (v13361 * v13300)
   t37 = -(v13363)
   t38 = (v13379 * v13300)
   t39 = (v13385 ^ v13254)
   t40 = (v13387 ^ v13381)
   t41 = (v13401 * v13300)
   t42 = (v13407 - v13403)
   t43 = extract<63:56>(v2059)
   t44 = extract<55:48>(v2059)
   t45 = extract<47:40>(v2059)
   t46 = extract<39:32>(v2059)
   t47 = extract<31:24>(v2059)
   t48 = extract<23:16>(v2059)
   t49 = extract<15:8>(v2059)
   t50 = extract<63:56>(v2050)
   t51 = extract<55:48>(v2050)
   t52 = extract<47:40>(v2050)
   t53 = extract<39:32>(v2050)
   t54 = extract<31:24>(v2050)
   t55 = extract<23:16>(v2050)
   t56 = extract<15:8>(v2050)
   t57 = extract<63:56>(v2056)
   t58 = extract<55:48>(v2056)
   t59 = extract<47:40>(v2056)
   t60 = extract<39:32>(v2056)
   t61 = extract<31:24>(v2056)
   t62 = extract<23:16>(v2056)
   t63 = extract<15:8>(v2056)
   t64 = extract<63:56>(v2048)
   t65 = extract<55:48>(v2048)
   t66 = extract<47:40>(v2048)
   t67 = extract<39:32>(v2048)
   t68 = extract<31:24>(v2048)
   t69 = extract<23:16>(v2048)
   t70 = extract<15:8>(v2048)
   t71 = extract<63:56>(v2049)
   t72 = extract<55:48>(v2049)
   t73 = extract<47:40>(v2049)
   t74 = extract<39:32>(v2049)
   t75 = extract<31:24>(v2049)
   t76 = extract<23:16>(v2049)
   t77 = extract<15:8>(v2049)
   t78 = extract<63:56>(v2055)
   t79 = extract<55:48>(v2055)
   t80 = extract<47:40>(v2055)
   t81 = extract<39:32>(v2055)
   t82 = extract<31:24>(v2055)
   t83 = extract<23:16>(v2055)
   t84 = extract<15:8>(v2055)
   t85 = extract<63:56>(v2054)
   t86 = extract<55:48>(v2054)
   t87 = extract<47:40>(v2054)
   t88 = extract<39:32>(v2054)
   t89 = extract<31:24>(v2054)
   t90 = extract<23:16>(v2054)
   t91 = extract<15:8>(v2054)
   t92 = extract<63:56>(v2051)
   t93 = extract<55:48>(v2051)
   t94 = extract<47:40>(v2051)
   t95 = extract<39:32>(v2051)
   t96 = extract<31:24>(v2051)
   t97 = extract<23:16>(v2051)
   t98 = extract<15:8>(v2051)
   t99 = extract<63:56>(v2247)
  t100 = extract<55:48>(v2247)
  t101 = extract<47:40>(v2247)
  t102 = extract<39:32>(v2247)
  t103 = extract<31:24>(v2247)
  t104 = extract<23:16>(v2247)
  t105 = extract<15:8>(v2247)
  t106 = extract<63:56>(v2058)
  t107 = extract<55:48>(v2058)
  t108 = extract<47:40>(v2058)
  t109 = extract<39:32>(v2058)
  t110 = extract<31:24>(v2058)
  t111 = extract<23:16>(v2058)
  t112 = extract<15:8>(v2058)
  t113 = extract<63:56>(v2053)
  t114 = extract<55:48>(v2053)
  t115 = extract<47:40>(v2053)
  t116 = extract<39:32>(v2053)
  t117 = extract<31:24>(v2053)
  t118 = extract<23:16>(v2053)
  t119 = extract<15:8>(v2053)
  t120 = extract<63:56>(v2057)
  t121 = extract<55:48>(v2057)
  t122 = extract<47:40>(v2057)
  t123 = extract<39:32>(v2057)
  t124 = extract<31:24>(v2057)
  t125 = extract<23:16>(v2057)
  t126 = extract<15:8>(v2057)
  t127 = extract<63:56>(v5792)
  t128 = extract<55:48>(v5792)
  t129 = extract<47:40>(v5792)
  t130 = extract<39:32>(v5792)
  t131 = extract<31:24>(v5792)
  t132 = extract<23:16>(v5792)
  t133 = extract<15:8>(v5792)
  t134 = extract<63:56>(v5851)
  t135 = extract<55:48>(v5851)
  t136 = extract<47:40>(v5851)
  t137 = extract<39:32>(v5851)
  t138 = extract<31:24>(v5851)
  t139 = extract<23:16>(v5851)
  t140 = extract<15:8>(v5851)
  t141 = extract<63:56>(v6136)
  t142 = extract<55:48>(v6136)
  t143 = extract<47:40>(v6136)
  t144 = extract<39:32>(v6136)
  t145 = extract<31:24>(v6136)
  t146 = extract<23:16>(v6136)
  t147 = extract<15:8>(v6136)
  t148 = extract<63:56>(v7197)
  t149 = extract<55:48>(v7197)
  t150 = extract<47:40>(v7197)
  t151 = extract<39:32>(v7197)
  t152 = extract<31:24>(v7197)
  t153 = extract<23:16>(v7197)
  t154 = extract<15:8>(v7197)
  t155 = extract<63:56>(v7210)
  t156 = extract<55:48>(v7210)
  t157 = extract<47:40>(v7210)
  t158 = extract<39:32>(v7210)
  t159 = extract<31:24>(v7210)
  t160 = extract<23:16>(v7210)
  t161 = extract<15:8>(v7210)
  t162 = extract<63:56>(v7238)
  t163 = extract<55:48>(v7238)
  t164 = extract<47:40>(v7238)
  t165 = extract<39:32>(v7238)
  t166 = extract<31:24>(v7238)
  t167 = extract<23:16>(v7238)
  t168 = extract<15:8>(v7238)
  t169 = extract<63:56>(v7303)
  t170 = extract<55:48>(v7303)
  t171 = extract<47:40>(v7303)
  t172 = extract<39:32>(v7303)
  t173 = extract<31:24>(v7303)
  t174 = extract<23:16>(v7303)
  t175 = extract<15:8>(v7303)
  t176 = extract<63:56>(v7775)
  t177 = extract<55:48>(v7775)
  t178 = extract<47:40>(v7775)
  t179 = extract<39:32>(v7775)
  t180 = extract<31:24>(v7775)
  t181 = extract<23:16>(v7775)
  t182 = extract<15:8>(v7775)
  t183 = extract<63:56>(v9154)
  t184 = extract<55:48>(v9154)
  t185 = extract<47:40>(v9154)
  t186 = extract<39:32>(v9154)
  t187 = extract<31:24>(v9154)
  t188 = extract<23:16>(v9154)
  t189 = extract<15:8>(v9154)
  t190 = extract<63:56>(v9918)
  t191 = extract<55:48>(v9918)
  t192 = extract<47:40>(v9918)
  t193 = extract<39:32>(v9918)
  t194 = extract<31:24>(v9918)
  t195 = extract<23:16>(v9918)
  t196 = extract<15:8>(v9918)
  t197 = extract<63:56>(v11836)
  t198 = extract<55:48>(v11836)
  t199 = extract<47:40>(v11836)
  t200 = extract<39:32>(v11836)
  t201 = extract<31:24>(v11836)
  t202 = extract<23:16>(v11836)
  t203 = extract<15:8>(v11836)
  t204 = extract<63:56>(v13116)
  t205 = extract<55:48>(v13116)
  t206 = extract<47:40>(v13116)
  t207 = extract<39:32>(v13116)
  t208 = extract<31:24>(v13116)
  t209 = extract<23:16>(v13116)
  t210 = extract<15:8>(v13116)
  t211 = extract<63:56>(v13120)
  t212 = extract<55:48>(v13120)
  t213 = extract<47:40>(v13120)
  t214 = extract<39:32>(v13120)
  t215 = extract<31:24>(v13120)
  t216 = extract<23:16>(v13120)
  t217 = extract<15:8>(v13120)
  t218 = extract<63:56>(v13136)
  t219 = extract<55:48>(v13136)
  t220 = extract<47:40>(v13136)
  t221 = extract<39:32>(v13136)
  t222 = extract<31:24>(v13136)
  t223 = extract<23:16>(v13136)
  t224 = extract<15:8>(v13136)
  t225 = extract<63:56>(v13094)
  t226 = extract<55:48>(v13094)
  t227 = extract<47:40>(v13094)
  t228 = extract<39:32>(v13094)
  t229 = extract<31:24>(v13094)
  t230 = extract<23:16>(v13094)
  t231 = extract<15:8>(v13094)
  t232 = extract<63:56>(v13128)
  t233 = extract<55:48>(v13128)
  t234 = extract<47:40>(v13128)
  t235 = extract<39:32>(v13128)
  t236 = extract<31:24>(v13128)
  t237 = extract<23:16>(v13128)
  t238 = extract<15:8>(v13128)
  t239 = extract<7:0>(v13403)
  t240 = (0x2 * extract<7:0>(v13403))
  t241 = (0x3 * extract<7:0>(v13403))
  t242 = (0x4 * extract<7:0>(v13403))
  t243 = (0x5 * extract<7:0>(v13403))
  t244 = (0x6 * extract<7:0>(v13403))
  t245 = (0x7 * extract<7:0>(v13403))
  t246 = (0x8 * extract<7:0>(v13403))
  t247 = (0x9 * extract<7:0>(v13403))
  t248 = (0xa * extract<7:0>(v13403))
  t249 = (0xb * extract<7:0>(v13403))
  t250 = (0xc * extract<7:0>(v13403))
  t251 = (0xd * extract<7:0>(v13403))
  t252 = (0xe * extract<7:0>(v13403))
  t253 = (0xf * extract<7:0>(v13403))
  t254 = (0x10 * extract<7:0>(v13403))
  t255 = (0x11 * extract<7:0>(v13403))
  t256 = (0x12 * extract<7:0>(v13403))
  t257 = (0x13 * extract<7:0>(v13403))
  t258 = (0x14 * extract<7:0>(v13403))
  t259 = (0x15 * extract<7:0>(v13403))
  t260 = (0x16 * extract<7:0>(v13403))
  t261 = (0x17 * extract<7:0>(v13403))
  t262 = (0x18 * extract<7:0>(v13403))
  t263 = (0x19 * extract<7:0>(v13403))
  t264 = (0x1a * extract<7:0>(v13403))
  t265 = (0x1b * extract<7:0>(v13403))
  t266 = (0x1c * extract<7:0>(v13403))
  t267 = (0x1d * extract<7:0>(v13403))
  t268 = (0x1e * extract<7:0>(v13403))
  t269 = (0x1f * extract<7:0>(v13403))
  t270 = (0x20 * extract<7:0>(v13403))
  t271 = (0x21 * extract<7:0>(v13403))
  t272 = (0x22 * extract<7:0>(v13403))
  t273 = (0x23 * extract<7:0>(v13403))
  t274 = (0x24 * extract<7:0>(v13403))
  t275 = (0x25 * extract<7:0>(v13403))
  t276 = (0x26 * extract<7:0>(v13403))
  t277 = (0x27 * extract<7:0>(v13403))
  t278 = (0x28 * extract<7:0>(v13403))
  t279 = (0x29 * extract<7:0>(v13403))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180fd055c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18067e915: mov rbp, rsp
    rbp = v2770;

    // 0x18067e91f: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x18067e938: mov rax, r14
    rax = v2792;

    // 0x18067e949: mov rdx, r14
    rdx = v2792;

    // 0x18067e96b: mov r9, r14
    r9 = v2792;

    // 0x18067e96e: xor r9, r8
    r9 = v2879;

    // 0x18067e975: mov rax, r9
    rax = v2890;

    // 0x18067e97c: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18067e98d: mov rsi, r9
    rsi = v2890;

    // 0x18067e99a: or rdx, rdi
    rdx = v2829;

    // 0x18067e9a7: mov r11, r14
    r11 = v2792;

    // 0x18067e9aa: xor r11, r10
    r11 = v2949;

    // 0x18067e9b1: mov rax, r11
    rax = v2960;

    // 0x18067e9b8: mov rdi, r11
    rdi = v2960;

    // 0x18067e9e0: mov r9, r14
    r9 = v2792;

    // 0x18067e9e3: xor r9, r8
    r9 = v3022;

    // 0x18067e9ea: mov rax, r9
    rax = v3033;

    // 0x18067e9f1: mov r10, r9
    r10 = v3033;

    // 0x18067ea44: mov r9, r14
    r9 = v2792;

    // 0x18067ea47: xor r9, r8
    r9 = v3134;

    // 0x18067ea4e: mov rax, r9
    rax = v3145;

    // 0x18067ea55: mov r10, r9
    r10 = v3145;

    // 0x18067ea8f: add r15, rdx
    r15 = v2942;

    // 0x18067eade: mov rcx, r14
    rcx = v2792;

    // 0x18067eae1: mov rdx, r14
    rdx = v2792;

    // 0x18067eb0b: or r9, rax
    r9 = v3319;

    // 0x18067eb10: mov rax, r14
    rax = v2792;

    // 0x18067eb33: mov rbx, r14
    rbx = v2792;

    // 0x18067eb36: xor rbx, r11
    rbx = v3454;

    // 0x18067eb3d: mov rax, rbx
    rax = v3465;

    // 0x18067eb4f: mov rdi, rbx
    rdi = v3465;

    // 0x18067eb69: or r9, r10
    r9 = v3517;

    // 0x18067eb7d: mov r11, r14
    r11 = v2792;

    // 0x18067eb80: xor r11, r10
    r11 = v3542;

    // 0x18067eb87: mov rax, r11
    rax = v3553;

    // 0x18067eb8e: mov rbx, r11
    rbx = v3553;

    // 0x18067ebbc: mov rbx, r14
    rbx = v2792;

    // 0x18067ebbf: xor rbx, r11
    rbx = v3613;

    // 0x18067ebc6: mov rax, rbx
    rax = v3624;

    // 0x18067ebcd: mov r14, rbx
    r14 = v3624;

    // 0x18067ec14: mov r14, rdx
    r14 = v3328;

    // 0x18067ec17: xor r14, r10
    r14 = v3714;

    // 0x18067ec1e: mov rax, r14
    rax = v3725;

    // 0x18067ec25: mov r15, r14
    r15 = v3725;

    // 0x18067ec5e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3232;

    // 0x18067ec65: add r9, r11
    r9 = v3808;

    // 0x18067eca0: sub r14, r9
    r14 = v3880;

    // 0x18067eca3: imul r14, rcx
    r14 = v3888;

    // 0x18067eca7: lea rax, [rsi + r9]
    rax = v3812;

    // 0x18067ece5: mov rsi, rdx
    rsi = v3328;

    // 0x18067ecf2: mov rcx, rdx
    rcx = v3328;

    // 0x18067ed14: or r8, rax
    r8 = v3996;

    // 0x18067ed19: mov rax, rsi
    rax = v3978;

    // 0x18067ed3c: mov r12, rsi
    r12 = v3978;

    // 0x18067ed3f: xor r12, r15
    r12 = v4127;

    // 0x18067ed46: mov rax, r12
    rax = v4138;

    // 0x18067ed56: mov rdi, r12
    rdi = v4138;

    // 0x18067ed70: or r8, r10
    r8 = v4190;

    // 0x18067ed84: mov r15, rsi
    r15 = v3978;

    // 0x18067ed87: xor r15, r10
    r15 = v4215;

    // 0x18067ed8e: mov rax, r15
    rax = v4226;

    // 0x18067ed95: mov r12, r15
    r12 = v4226;

    // 0x18067edc3: mov r12, rsi
    r12 = v3978;

    // 0x18067edc6: xor r12, r15
    r12 = v4286;

    // 0x18067edcd: mov rax, r12
    rax = v4297;

    // 0x18067edd4: mov r13, r12
    r13 = v4297;

    // 0x18067ee05: mov r15, r11
    r15 = v4361;

    // 0x18067ee0e: or rax, r10
    rax = v4279;

    // 0x18067ee1f: mov rax, rsi
    rax = v3978;

    // 0x18067ee22: xor rax, r10
    rax = v4389;

    // 0x18067ee29: mov rdx, rax
    rdx = v4400;

    // 0x18067ee30: mov r13, rax
    r13 = v4400;

    // 0x18067ee63: imul r15, rax
    r15 = v4365;

    // 0x18067ee67: mov rdi, rax
    rdi = v4465;

    // 0x18067ee6e: add r8, r15
    r8 = v4480;

    // 0x18067ee71: sub r8, r9
    r8 = v4497;

    // 0x18067ee77: mov rdx, r11
    rdx = v4361;

    // 0x18067ee7a: sub rdx, rsi
    rdx = v4521;

    // 0x18067ee7d: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3210;

    // 0x18067ee84: mov rax, rbx
    rax = v4531;

    // 0x18067ee8b: mov r13, qword ptr [rbp - 0x88]
    r13 = v3790;

    // 0x18067ee92: mov rcx, r13
    rcx = v4539;

    // 0x18067ee99: sub rcx, rax
    rcx = v4543;

    // 0x18067ee9c: mov r9, qword ptr [rbp - 0x90]
    r9 = v3282;

    // 0x18067eea7: add rcx, rax
    rcx = v4535;

    // 0x18067eeb1: sub rax, rcx
    rax = v4569;

    // 0x18067eeb4: imul rdx, rdi
    rdx = v4523;

    // 0x18067eeb8: sub rdx, rcx
    rdx = v4579;

    // 0x18067eebb: add rcx, rsi
    rcx = v3978;

    // 0x18067eebe: sub rax, rsi
    rax = v4571;

    // 0x18067eec1: mov rdi, rsi
    rdi = v3978;

    // 0x18067eec4: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3865;

    // 0x18067eecb: imul rax, r10
    rax = v4599;

    // 0x18067eecf: add rcx, rax
    rcx = v4611;

    // 0x18067eedc: mov r15, rdx
    r15 = v4634;

    // 0x18067eee9: mov r12, qword ptr [rbp - 0x38]
    r12 = v2903;

    // 0x18067ef0d: imul rdx, r9
    rdx = v4674;

    // 0x18067ef31: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2673;

    // 0x18067ef38: mov rcx, qword ptr [rcx + 0x50]
    rcx = v2234;

    // 0x18067ef53: mov rax, qword ptr [rbp - 0x58]
    rax = v3963;

    // 0x18067ef57: imul rsi, rax
    rsi = v4713;

    // 0x18067ef65: imul r8, rax
    r8 = v4513;

    // 0x18067ef70: imul r15, rax
    r15 = v4642;

    // 0x18067ef97: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2838;

    // 0x18067efa5: or rcx, rax
    rcx = v4832;

    // 0x18067efa8: mov r8, r11
    r8 = v4361;

    // 0x18067efab: mov rax, r11
    rax = v4361;

    // 0x18067efb5: add rax, rcx
    rax = v4864;

    // 0x18067efce: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3330;

    // 0x18067efd9: mov rdi, rsi
    rdi = v4927;

    // 0x18067efe0: or rcx, rdi
    rcx = v4901;

    // 0x18067eff1: mov r14, qword ptr [rbp - 0x20]
    r14 = v3411;

    // 0x18067f009: or rcx, rdi
    rcx = v4987;

    // 0x18067f00c: mov rdx, r8
    rdx = v4871;

    // 0x18067f00f: mov rbx, r8
    rbx = v4871;

    // 0x18067f01c: add rcx, rdx
    rcx = v5013;

    // 0x18067f01f: mov r8, r9
    r8 = v4555;

    // 0x18067f030: sub rsi, rcx
    rsi = v5041;

    // 0x18067f033: imul rsi, r10
    rsi = v5049;

    // 0x18067f037: lea rdx, [rax + rcx]
    rdx = v4887;

    // 0x18067f056: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4005;

    // 0x18067f05c: mov r9, rdi
    r9 = v5110;

    // 0x18067f063: or r11, r9
    r11 = v5084;

    // 0x18067f08b: or r11, r9
    r11 = v5174;

    // 0x18067f08e: mov rdx, rbx
    rdx = v5003;

    // 0x18067f097: imul rdx, qword ptr [rbp - 0x18]
    rdx = v5190;

    // 0x18067f09c: add r11, rdx
    r11 = v5206;

    // 0x18067f09f: sub r11, rcx
    r11 = v5210;

    // 0x18067f0ae: mov r13, r12
    r13 = v4646;

    // 0x18067f0d1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3963;

    // 0x18067f0d9: imul r11, rcx
    r11 = v5226;

    // 0x18067f0ea: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4607;

    // 0x18067f106: mov rsi, r15
    rsi = v4925;

    // 0x18067f10d: mov rdx, rcx
    rdx = v5396;

    // 0x18067f114: or rdi, rdx
    rdi = v5370;

    // 0x18067f124: mov r9, r14
    r9 = v4968;

    // 0x18067f13b: or rdi, rdx
    rdi = v5456;

    // 0x18067f145: mov rax, r15
    rax = v5470;

    // 0x18067f152: mov r12, qword ptr [rbp - 0x88]
    r12 = v3790;

    // 0x18067f177: sub rcx, rax
    rcx = v5521;

    // 0x18067f181: imul rcx, rax
    rcx = v5529;

    // 0x18067f1b1: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2838;

    // 0x18067f1bf: or rdx, rax
    rdx = v5593;

    // 0x18067f1c2: mov rcx, r15
    rcx = v5470;

    // 0x18067f1d0: add rcx, rdx
    rcx = v5625;

    // 0x18067f1f1: or rdi, rdx
    rdi = v5660;

    // 0x18067f20c: or rdi, rdx
    rdi = v5735;

    // 0x18067f20f: mov rdx, r15
    rdx = v5470;

    // 0x18067f212: mov r11, r15
    r11 = v5470;

    // 0x18067f21f: add rdi, rdx
    rdi = v5765;

    // 0x18067f22f: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2673;

    // 0x18067f236: mov r9, qword ptr [rsi + 0xf0]
    r9 = v2247;

    // 0x18067f244: sub r9, rcx
    r9 = t1;

    // 0x18067f247: add r9, rdx
    r9 = t2;

    // 0x18067f24a: mov r14, qword ptr [rbp - 0x90]
    r14 = v3282;

    // 0x18067f251: imul rdi, r14
    rdi = v5773;

    // 0x18067f255: sub r9, rdi
    r9 = t3;

    // 0x18067f262: add r8, r9
    r8 = t4;

    // 0x18067f265: imul r8, r10
    r8 = v5837;

    // 0x18067f26d: add rdx, r8
    rdx = t5;

    // 0x18067f285: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4005;

    // 0x18067f293: or rbx, rdx
    rbx = v5872;

    // 0x18067f29f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4084;

    // 0x18067f2bb: or rbx, rdx
    rbx = v5953;

    // 0x18067f2be: mov rdx, r11
    rdx = v5751;

    // 0x18067f2c7: imul rdx, qword ptr [rbp - 0x18]
    rdx = v5969;

    // 0x18067f2cc: add rbx, rdx
    rbx = v5985;

    // 0x18067f2d2: sub rbx, r8
    rbx = t6;

    // 0x18067f2d5: mov r11, r13
    r11 = v5245;

    // 0x18067f323: mov r14, qword ptr [rbp - 0x58]
    r14 = v3963;

    // 0x18067f327: imul rbx, r14
    rbx = v6005;

    // 0x18067f343: mov r10, r14
    r10 = v6134;

    // 0x18067f346: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4607;

    // 0x18067f361: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3330;

    // 0x18067f371: or r8, rcx
    r8 = v6184;

    // 0x18067f37a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3411;

    // 0x18067f396: or r8, rcx
    r8 = v6261;

    // 0x18067f3a4: mov rcx, r9
    rcx = v6286;

    // 0x18067f3ae: add rcx, r8
    rcx = v6268;

    // 0x18067f3bb: imul rdx, qword ptr [rbp - 0x70]
    rdx = v6312;

    // 0x18067f3c0: mov r12, rdx
    r12 = v6320;

    // 0x18067f3cd: mov r8, rdi
    r8 = v6328;

    // 0x18067f3d0: mov r15, qword ptr [rbp - 0x30]
    r15 = v4005;

    // 0x18067f3e0: or r8, rdx
    r8 = v6343;

    // 0x18067f3e7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4084;

    // 0x18067f405: or r8, rdx
    r8 = v6411;

    // 0x18067f40f: mov rdx, r9
    rdx = v6286;

    // 0x18067f415: mov r13, qword ptr [rbp - 0x18]
    r13 = v4465;

    // 0x18067f419: imul rdx, r13
    rdx = v6438;

    // 0x18067f46b: mov r12, r10
    r12 = v6174;

    // 0x18067f46e: imul rdi, r10
    rdi = v6523;

    // 0x18067f47c: imul r8, r10
    r8 = v6468;

    // 0x18067f49f: mov r10, r15
    r10 = v6345;

    // 0x18067f4a6: mov r9, rdi
    r9 = v6621;

    // 0x18067f4ad: or rcx, r9
    rcx = v6595;

    // 0x18067f4c0: mov r15, rsi
    r15 = v6388;

    // 0x18067f4cd: or rcx, r9
    rcx = v6679;

    // 0x18067f4d7: mov rdx, r11
    rdx = v6693;

    // 0x18067f4e7: mov r9, r13
    r9 = v6446;

    // 0x18067f4ea: imul rdx, r13
    rdx = v6697;

    // 0x18067f4f1: imul rdx, r12
    rdx = v6721;

    // 0x18067f512: mov rdi, rdx
    rdi = v6778;

    // 0x18067f519: or rax, rdi
    rax = v6754;

    // 0x18067f534: mov r14, rbx
    r14 = v6409;

    // 0x18067f537: or rax, rdi
    rax = v6834;

    // 0x18067f53a: mov rcx, r11
    rcx = v6693;

    // 0x18067f53d: mov r13, r11
    r13 = v6693;

    // 0x18067f546: mov r11, rsi
    r11 = v6705;

    // 0x18067f549: imul rcx, r9
    rcx = v6854;

    // 0x18067f54d: mov rsi, r9
    rsi = v6715;

    // 0x18067f553: imul rcx, r12
    rcx = v6878;

    // 0x18067f58d: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4607;

    // 0x18067f5a6: mov r9, r10
    r9 = v6619;

    // 0x18067f5ad: mov rdi, rdx
    rdi = v6989;

    // 0x18067f5b4: or rax, rdi
    rax = v6963;

    // 0x18067f5c5: mov rdx, r15
    rdx = v6662;

    // 0x18067f5d1: or rax, rdi
    rax = v7047;

    // 0x18067f5da: imul r13, rsi
    r13 = v7061;

    // 0x18067f5de: mov r11, rsi
    r11 = v6876;

    // 0x18067f5e4: imul r13, r12
    r13 = v7083;

    // 0x18067f601: mov r13, r10
    r13 = v6619;

    // 0x18067f60d: or rdi, rax
    rdi = v7110;

    // 0x18067f61f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2673;

    // 0x18067f626: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x18067f630: mov rcx, qword ptr [r10 + 0x78]
    rcx = v2048;

    // 0x18067f63b: mov rcx, qword ptr [r10 + 0x80]
    rcx = v2049;

    // 0x18067f649: mov r9, qword ptr [r10 + 0xa0]
    r9 = v2055;

    // 0x18067f650: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v2398;

    // 0x18067f65e: mov rcx, qword ptr [r10 + 0x120]
    rcx = v2058;

    // 0x18067f6a1: mov rdx, qword ptr [r10 + 0x178]
    rdx = v2057;

    // 0x18067f6c4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3902;

    // 0x18067f6cb: mov r10, qword ptr [rbp - 0x100]
    r10 = v4787;

    // 0x18067f6ea: or rdi, rax
    rdi = v7357;

    // 0x18067f6f4: mov rax, r15
    rax = v7371;

    // 0x18067f704: imul rax, r11
    rax = v7375;

    // 0x18067f70b: imul rax, r12
    rax = v7397;

    // 0x18067f727: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3330;

    // 0x18067f732: mov rdi, rdx
    rdi = v7448;

    // 0x18067f739: or r8, rdi
    r8 = v7422;

    // 0x18067f75e: or r8, rdi
    r8 = v7506;

    // 0x18067f761: mov rdi, r15
    rdi = v7371;

    // 0x18067f76f: add rdi, r8
    rdi = v7513;

    // 0x18067f772: mov rax, rcx
    rax = v7383;

    // 0x18067f778: imul rax, qword ptr [rbp - 0x70]
    rax = v7544;

    // 0x18067f77d: mov rcx, rax
    rcx = v7552;

    // 0x18067f780: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4607;

    // 0x18067f7a3: or r12, rax
    r12 = v7564;

    // 0x18067f7ac: mov rax, qword ptr [rbp - 0x10]
    rax = v4084;

    // 0x18067f7c8: or r12, rax
    r12 = v7641;

    // 0x18067f7cb: mov rax, r15
    rax = v7371;

    // 0x18067f7ce: mov rsi, r15
    rsi = v7371;

    // 0x18067f7d4: imul rax, r11
    rax = v7659;

    // 0x18067f7f6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4723;

    // 0x18067f7fa: sub r9, rcx
    r9 = t7;

    // 0x18067f7fd: sub r9, rax
    r9 = t8;

    // 0x18067f80a: add rdi, r9
    rdi = t9;

    // 0x18067f81d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3963;

    // 0x18067f821: imul rdi, rdx
    rdi = v7743;

    // 0x18067f825: add rcx, rdi
    rcx = t10;

    // 0x18067f82f: mov r15, rbx
    r15 = v7558;

    // 0x18067f843: imul r12, rdx
    r12 = v7687;

    // 0x18067f84b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2838;

    // 0x18067f859: or rdx, rax
    rdx = v7800;

    // 0x18067f85c: mov r8, rsi
    r8 = v7657;

    // 0x18067f876: mov rax, rdx
    rax = v7836;

    // 0x18067f879: mov rcx, rdx
    rcx = v7836;

    // 0x18067f886: mov rdx, rax
    rdx = v7883;

    // 0x18067f89c: mov rdi, r10
    rdi = v7921;

    // 0x18067f8a3: or r9, rdi
    r9 = v7861;

    // 0x18067f8c9: or r9, rdi
    r9 = v7978;

    // 0x18067f8cc: mov rdi, rsi
    rdi = v7657;

    // 0x18067f8cf: mov r13, rsi
    r13 = v7657;

    // 0x18067f8dd: add rdi, r9
    rdi = v7992;

    // 0x18067f8e0: mov r9, rdx
    r9 = v7891;

    // 0x18067f8e3: sub r9, r8
    r9 = v8023;

    // 0x18067f8e6: lea rax, [r8 + rcx]
    rax = v7870;

    // 0x18067f8ed: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3282;

    // 0x18067f8f4: imul rdi, rcx
    rdi = v8035;

    // 0x18067f909: imul r8, qword ptr [rbp - 0xd0]
    r8 = v8061;

    // 0x18067f927: mov r11, qword ptr [rbp - 0x30]
    r11 = v4005;

    // 0x18067f939: or rax, r10
    rax = v8096;

    // 0x18067f945: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4084;

    // 0x18067f966: or rax, r10
    rax = v8181;

    // 0x18067f969: mov rdx, r13
    rdx = v8001;

    // 0x18067f96f: imul rdx, qword ptr [rbp - 0x18]
    rdx = v8197;

    // 0x18067f980: mov r13, rdx
    r13 = v8233;

    // 0x18067f98d: mov r14, qword ptr [rbp - 0x38]
    r14 = v2903;

    // 0x18067f9b5: imul r8, rcx
    r8 = v8281;

    // 0x18067f9e9: mov r10, qword ptr [rbp - 0x58]
    r10 = v3963;

    // 0x18067f9ed: imul r9, r10
    r9 = v8320;

    // 0x18067f9fb: imul r13, r10
    r13 = v8241;

    // 0x18067fa06: mov r9, r10
    r9 = v8346;

    // 0x18067fa16: mov rcx, r11
    rcx = v8113;

    // 0x18067fa25: or rax, rdi
    rax = v8392;

    // 0x18067fa34: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4084;

    // 0x18067fa52: or rax, rdi
    rax = v8475;

    // 0x18067fa69: mov r13, qword ptr [rbp - 0x18]
    r13 = v4465;

    // 0x18067fa6d: imul rdx, r13
    rdx = v8491;

    // 0x18067fa74: imul rdx, r9
    rdx = v8515;

    // 0x18067fa78: mov rsi, r9
    rsi = v8386;

    // 0x18067faae: mov r9, rax
    r9 = v8592;

    // 0x18067fab5: or rdi, r9
    rdi = v8568;

    // 0x18067fac7: mov rdx, rbx
    rdx = v8452;

    // 0x18067fade: or rdi, r9
    rdi = v8652;

    // 0x18067fae8: mov rax, rbx
    rax = v8666;

    // 0x18067faf1: imul rax, r13
    rax = v8670;

    // 0x18067faf8: imul rax, rsi
    rax = v8690;

    // 0x18067fb1c: mov r9, rax
    r9 = v8741;

    // 0x18067fb23: or rdi, r9
    rdi = v8717;

    // 0x18067fb3f: or rdi, r9
    rdi = v8797;

    // 0x18067fb42: mov rax, rbx
    rax = v8666;

    // 0x18067fb4b: imul rax, r13
    rax = v8813;

    // 0x18067fb52: imul rax, rsi
    rax = v8833;

    // 0x18067fb56: mov rbx, rsi
    rbx = v8527;

    // 0x18067fb6d: mov rax, rcx
    rax = v8407;

    // 0x18067fb73: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4615;

    // 0x18067fb7a: mov r8, qword ptr [rbp - 0x130]
    r8 = v4768;

    // 0x18067fb81: mov r9, qword ptr [rbp - 0x128]
    r9 = v4802;

    // 0x18067fb93: or rdi, rax
    rdi = v8860;

    // 0x18067fba8: or rdi, rax
    rdi = v8939;

    // 0x18067fbb5: imul rax, r13
    rax = v8964;

    // 0x18067fbbf: mov rsi, rax
    rsi = v8984;

    // 0x18067fbcc: mov r14, qword ptr [rbp - 0x38]
    r14 = v2903;

    // 0x18067fbf0: mov r9, qword ptr [rbp - 0x90]
    r9 = v3282;

    // 0x18067fbf7: imul rdx, r9
    rdx = v9024;

    // 0x18067fc18: mov rax, qword ptr [rbp - 0x208]
    rax = v5792;

    // 0x18067fc1f: sub rax, rdx
    rax = t11;

    // 0x18067fc22: mov rcx, qword ptr [rbp - 0x188]
    rcx = v7225;

    // 0x18067fc29: sub rax, rcx
    rax = t12;

    // 0x18067fc2c: add rdi, rax
    rdi = t13;

    // 0x18067fc2f: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3865;

    // 0x18067fc36: imul rdi, r11
    rdi = v9085;

    // 0x18067fc4a: sub rax, rdi
    rax = t14;

    // 0x18067fc57: add r8, rax
    r8 = t15;

    // 0x18067fc5d: add rdx, rdi
    rdx = t16;

    // 0x18067fc60: imul r8, rbx
    r8 = v9126;

    // 0x18067fc64: add rdx, r8
    rdx = t17;

    // 0x18067fc6b: imul rsi, rbx
    rsi = v8992;

    // 0x18067fc73: mov r10, rbx
    r10 = v8845;

    // 0x18067fc76: mov r8, qword ptr [rbp - 0x40]
    r8 = v6268;

    // 0x18067fc7a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7836;

    // 0x18067fc88: mov r14, r15
    r14 = v7794;

    // 0x18067fc8b: sbb r15, r15
    r15 = v7794;

    // 0x18067fc9a: mov rdi, r8
    rdi = v9238;

    // 0x18067fc9d: add rdi, rsi
    rdi = v9192;

    // 0x18067fca0: mov rax, r15
    rax = v9234;

    // 0x18067fca6: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5063;

    // 0x18067fcb0: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v5335;

    // 0x18067fcbb: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v7290;

    // 0x18067fcc5: mov r9, rsi
    r9 = v9192;

    // 0x18067fcc8: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v7277;

    // 0x18067fcd2: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5463;

    // 0x18067fcd9: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5495;

    // 0x18067fce0: lea rbx, [rsi + rdx]
    rbx = v9294;

    // 0x18067fce4: sub rcx, r8
    rcx = v9274;

    // 0x18067fce7: sbb r13, r15
    r13 = v9286;

    // 0x18067fcea: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5550;

    // 0x18067fcf7: imul r13, r11
    r13 = v9308;

    // 0x18067fcfb: imul rcx, r11
    rcx = v9300;

    // 0x18067fd02: mov rdx, rcx
    rdx = v9331;

    // 0x18067fd08: mov rcx, r13
    rcx = v9327;

    // 0x18067fd0b: mov rbx, qword ptr [rbp - 0x168]
    rbx = v6418;

    // 0x18067fd1c: mov r13, r14
    r13 = v9213;

    // 0x18067fd1f: sbb r13, r14
    r13 = v9376;

    // 0x18067fd29: sub rbx, r8
    rbx = v9357;

    // 0x18067fd2c: sbb r13, r15
    r13 = v9378;

    // 0x18067fd32: sbb r13, rcx
    r13 = v9405;

    // 0x18067fd39: imul rbx, r10
    rbx = v9413;

    // 0x18067fd3d: add rbx, rdi
    rbx = v9433;

    // 0x18067fd47: mov rax, qword ptr [rbp - 0x200]
    rax = v6115;

    // 0x18067fd4e: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v6159;

    // 0x18067fd6a: mov rax, r14
    rax = v9213;

    // 0x18067fd6d: xor rax, r15
    rax = v9478;

    // 0x18067fd74: mov rdx, rax
    rdx = v9489;

    // 0x18067fd7b: mov rdi, rax
    rdi = v9489;

    // 0x18067fd8d: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5851;

    // 0x18067fd94: mov rdx, qword ptr [rbp - 0x210]
    rdx = v6136;

    // 0x18067fd9f: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v6476;

    // 0x18067fda6: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v6555;

    // 0x18067fdad: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v6574;

    // 0x18067fdc9: mov rsi, r14
    rsi = v9213;

    // 0x18067fdcc: xor rsi, rdx
    rsi = v9563;

    // 0x18067fdd3: mov rax, rsi
    rax = v9574;

    // 0x18067fdda: mov r15, rsi
    r15 = v9574;

    // 0x18067fe09: mov rsi, r14
    rsi = v9213;

    // 0x18067fe0c: xor rsi, rdx
    rsi = v9635;

    // 0x18067fe13: mov rax, rsi
    rax = v9646;

    // 0x18067fe1a: mov r15, rsi
    r15 = v9646;

    // 0x18067fe49: mov rax, r14
    rax = v9213;

    // 0x18067fe4c: xor rax, rdx
    rax = v9706;

    // 0x18067fe53: mov r8, rax
    r8 = v9717;

    // 0x18067fe5a: mov r15, rax
    r15 = v9717;

    // 0x18067fe69: xor r15, rax
    r15 = v9717;

    // 0x18067fe93: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v6729;

    // 0x18067feb1: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v6886;

    // 0x18067febd: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v7091;

    // 0x18067fed7: mov rsi, r14
    rsi = v9213;

    // 0x18067feda: xor rsi, rdx
    rsi = v9851;

    // 0x18067fee1: mov rax, rsi
    rax = v9862;

    // 0x18067fee8: mov r8, rsi
    r8 = v9862;

    // 0x18067fef6: mov rax, qword ptr [rbp - 0xa0]
    rax = v7405;

    // 0x18067ff02: mov rax, qword ptr [rbp - 0x70]
    rax = v7695;

    // 0x18067ff06: mov rcx, qword ptr [rbp - 0x100]
    rcx = v7775;

    // 0x18067ff11: xor r8, rsi
    r8 = v9862;

    // 0x18067ff2d: mov r8, rcx
    r8 = v9966;

    // 0x18067ff3a: mov rax, r14
    rax = v9213;

    // 0x18067ff3d: xor rax, rdx
    rax = v9970;

    // 0x18067ff44: mov rsi, rax
    rsi = v9981;

    // 0x18067ff4b: mov rdi, rax
    rdi = v9981;

    // 0x18067ff71: mov r12, r14
    r12 = v9213;

    // 0x18067ff74: xor r12, rbx
    r12 = v10034;

    // 0x18067ff7b: mov rsi, r12
    rsi = v10045;

    // 0x18067ff82: mov r15, r12
    r15 = v10045;

    // 0x18067ffa2: mov rax, qword ptr [rbp - 0x38]
    rax = v2903;

    // 0x18067ffbb: sub rdx, r11
    rdx = v10119;

    // 0x18067ffc0: mov r9, qword ptr [rbp - 0x90]
    r9 = v3282;

    // 0x18067ffce: imul rdx, rcx
    rdx = v10121;

    // 0x18067fff6: mov rdi, r14
    rdi = v9213;

    // 0x18067fff9: xor rdi, rsi
    rdi = v10190;

    // 0x180680000: mov rax, rdi
    rax = v10201;

    // 0x180680007: mov r8, rdi
    r8 = v10201;

    // 0x180680015: shr r8, cl
    r8 = v10220;

    // 0x180680018: mov rax, qword ptr [rbp - 0x20]
    rax = v8073;

    // 0x18068001c: mov rcx, qword ptr [rbp - 0x198]
    rcx = v8352;

    // 0x180680023: mov r10, qword ptr [rbp - 0x190]
    r10 = v8371;

    // 0x18068002e: mov rax, qword ptr [rbp - 0x180]
    rax = v8523;

    // 0x180680068: mov rax, qword ptr [rbp - 0x178]
    rax = v8698;

    // 0x180680074: mov rax, qword ptr [rbp - 0x170]
    rax = v8841;

    // 0x180680095: mov rdi, r14
    rdi = v9213;

    // 0x180680098: xor rdi, rsi
    rdi = v10363;

    // 0x18068009f: mov rax, rdi
    rax = v10374;

    // 0x1806800a6: mov r8, rdi
    r8 = v10374;

    // 0x1806800b1: shr r8, cl
    r8 = v10391;

    // 0x1806800ba: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9173;

    // 0x180680108: mov rdi, r14
    rdi = v9213;

    // 0x18068010b: xor rdi, rsi
    rdi = v10481;

    // 0x180680112: mov rax, rdi
    rax = v10492;

    // 0x180680119: mov r8, rdi
    r8 = v10492;

    // 0x180680131: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9154;

    // 0x18068014b: add rdx, r11
    rdx = v10151;

    // 0x18068014e: mov rax, r8
    rax = v10559;

    // 0x18068016e: add r13, rdx
    r13 = v10577;

    // 0x18068017b: mov r8, r14
    r8 = v9213;

    // 0x18068017e: xor r8, rdx
    r8 = v10637;

    // 0x180680185: mov rsi, r8
    rsi = v10648;

    // 0x18068018c: mov r9, qword ptr [rbp - 0x38]
    r9 = v2903;

    // 0x180680197: mov rdi, r8
    rdi = v10648;

    // 0x1806801b5: mov r10, r14
    r10 = v9213;

    // 0x1806801b8: xor r10, r8
    r10 = v10711;

    // 0x1806801bf: mov rsi, r10
    rsi = v10722;

    // 0x1806801c6: mov rdx, r10
    rdx = v10722;

    // 0x1806801dd: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3865;

    // 0x1806801fb: imul rsi, rcx
    rsi = v10779;

    // 0x1806801ff: mov r12, rsi
    r12 = v10800;

    // 0x18068022a: mov r15, r14
    r15 = v9213;

    // 0x18068022d: mov r8, r14
    r8 = v9213;

    // 0x180680230: xor r8, rdi
    r8 = v10841;

    // 0x180680237: mov rsi, r8
    rsi = v10854;

    // 0x18068023e: mov r11, r8
    r11 = v10854;

    // 0x18068027e: mov r11, r14
    r11 = v9213;

    // 0x180680281: xor r11, rdi
    r11 = v10942;

    // 0x180680288: mov rsi, r11
    rsi = v10953;

    // 0x18068028f: mov rbx, r11
    rbx = v10953;

    // 0x1806802d2: mov r11, r15
    r11 = v10843;

    // 0x1806802d5: xor r11, rdi
    r11 = v11034;

    // 0x1806802dc: mov rsi, r11
    rsi = v11045;

    // 0x1806802e3: mov r10, r11
    r10 = v11045;

    // 0x180680308: mov rax, r10
    rax = v11107;

    // 0x18068030b: mov r9, r13
    r9 = v10629;

    // 0x18068031b: mov r13, r12
    r13 = v10804;

    // 0x180680339: mov r12, r15
    r12 = v10843;

    // 0x18068033c: mov rsi, r15
    rsi = v10843;

    // 0x18068033f: xor rsi, rdx
    rsi = v11179;

    // 0x180680346: mov rax, rsi
    rax = v11192;

    // 0x18068034d: mov r15, rsi
    r15 = v11192;

    // 0x18068036d: mov rdi, r12
    rdi = v11181;

    // 0x180680370: xor rdi, rsi
    rdi = v11234;

    // 0x180680377: mov rax, rdi
    rax = v11245;

    // 0x18068037e: mov r11, rdi
    r11 = v11245;

    // 0x18068039a: mov r8, qword ptr [rbp - 0x58]
    r8 = v3963;

    // 0x1806803a4: lea rdx, [r10 + r13]
    rdx = v11156;

    // 0x1806803bf: imul rsi, rax
    rsi = v11320;

    // 0x1806803eb: mov r11, r12
    r11 = v11181;

    // 0x1806803ee: xor r11, rdi
    r11 = v11380;

    // 0x1806803f5: mov rax, r11
    rax = v11391;

    // 0x1806803fc: mov r14, r11
    r14 = v11391;

    // 0x18068043b: mov r14, r12
    r14 = v11181;

    // 0x18068043e: xor r14, r11
    r14 = v11479;

    // 0x180680445: mov rax, r14
    rax = v11490;

    // 0x18068044c: mov r13, r14
    r13 = v11490;

    // 0x180680456: shr r13, cl
    r13 = v11507;

    // 0x180680483: mov r11, rax
    r11 = v11564;

    // 0x180680490: mov rax, r12
    rax = v11181;

    // 0x180680493: mov r14, r12
    r14 = v11181;

    // 0x180680496: xor rax, r8
    rax = v11573;

    // 0x18068049d: mov r9, rax
    r9 = v11586;

    // 0x1806804a4: mov r13, rax
    r13 = v11586;

    // 0x1806804bf: mov rax, r13
    rax = v11637;

    // 0x1806804cd: sub rax, r10
    rax = v11654;

    // 0x1806804fb: add rax, rcx
    rax = v11706;

    // 0x180680525: mov rcx, qword ptr [rbp - 0x220]
    rcx = v7197;

    // 0x18068052c: mov rdx, qword ptr [rbp - 0x218]
    rdx = v7238;

    // 0x180680533: sub rcx, rdx
    rcx = t18;

    // 0x180680536: mov r10, qword ptr [rbp - 0x20]
    r10 = v11078;

    // 0x180680557: add r8, rdx
    r8 = v11777;

    // 0x180680564: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2903;

    // 0x180680588: mov r9, qword ptr [rbp - 0x48]
    r9 = v10133;

    // 0x18068058c: imul rax, r9
    rax = v11874;

    // 0x180680593: mov rdx, qword ptr [rbp - 0x228]
    rdx = v7210;

    // 0x18068059a: sub rdx, rax
    rdx = t19;

    // 0x1806805a7: add rcx, rdx
    rcx = t20;

    // 0x1806805aa: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10607;

    // 0x1806805c2: sub rsi, rdx
    rsi = v11931;

    // 0x1806805d2: imul rdi, qword ptr [rbp - 0x18]
    rdi = v11949;

    // 0x1806805e7: sub rsi, rdx
    rsi = v11970;

    // 0x1806805ea: add rdx, rdi
    rdx = v11957;

    // 0x1806805f0: sub rcx, rdx
    rcx = t21;

    // 0x1806805f3: mov rdi, rcx
    rdi = v12002;

    // 0x1806805fa: sub rsi, rdi
    rsi = v11994;

    // 0x18068060d: sub rcx, rdi
    rcx = v12002;

    // 0x180680610: add rax, rdi
    rax = v12034;

    // 0x180680613: imul r10, qword ptr [rbp - 0x30]
    r10 = v12026;

    // 0x180680618: sub rcx, r10
    rcx = t22;

    // 0x18068062f: add r15, rcx
    r15 = v12080;

    // 0x180680632: mov r11, qword ptr [rbp - 0x78]
    r11 = v9215;

    // 0x18068063a: mov rax, qword ptr [rbp - 0x40]
    rax = v9194;

    // 0x180680642: mov rdx, rax
    rdx = v12108;

    // 0x180680645: mov r9, rax
    r9 = v12108;

    // 0x18068064c: mov rax, qword ptr [rbp - 0x98]
    rax = v7836;

    // 0x180680653: add rdx, rax
    rdx = v12127;

    // 0x180680656: mov rsi, rdx
    rsi = v12129;

    // 0x18068065d: mov rdi, r11
    rdi = v12102;

    // 0x180680660: mov rcx, r14
    rcx = v11577;

    // 0x180680666: mov r14, qword ptr [rbp - 0xc0]
    r14 = v7264;

    // 0x180680670: mov rax, qword ptr [rbp - 0x80]
    rax = v7251;

    // 0x180680677: sub r14, r9
    r14 = v12164;

    // 0x180680681: sbb rax, r11
    rax = v12174;

    // 0x180680684: mov r9, rax
    r9 = v12201;

    // 0x18068068b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3865;

    // 0x1806806c5: mov r10, rcx
    r10 = v12292;

    // 0x1806806c8: imul r10, r9
    r10 = v12209;

    // 0x1806806cc: mov rax, rcx
    rax = v12292;

    // 0x1806806cf: mul r14
    rax = v12182;

    // 0x1806806d2: mov r9, rax
    r9 = v12307;

    // 0x1806806d5: or rdx, r10
    rdx = v12301;

    // 0x1806806d8: mov r10, rsi
    r10 = v12137;

    // 0x1806806e1: mov rax, qword ptr [rbp - 0x58]
    rax = v3963;

    // 0x1806806eb: mov rbx, qword ptr [rbp - 0x88]
    rbx = v9357;

    // 0x1806806f2: mov r14, qword ptr [rbp - 0x40]
    r14 = v12108;

    // 0x1806806f6: sub rbx, r14
    rbx = v12350;

    // 0x1806806f9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v9378;

    // 0x180680700: sbb rsi, r11
    rsi = v12362;

    // 0x180680706: sbb rsi, rdx
    rsi = v12364;

    // 0x18068070d: imul rbx, r12
    rbx = v12372;

    // 0x180680711: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x180680718: mov r11, qword ptr [rbp - 0x28]
    r11 = v11718;

    // 0x180680720: add r10, rbx
    r10 = v12392;

    // 0x180680723: mov r11, rbx
    r11 = v12392;

    // 0x180680749: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v12182;

    // 0x180680753: mov rax, qword ptr [rbp - 0x80]
    rax = v12201;

    // 0x180680768: add rbx, r10
    rbx = v12411;

    // 0x180680786: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7883;

    // 0x18068078d: sub rsi, r14
    rsi = v12560;

    // 0x180680790: mov r9, qword ptr [rbp - 0x18]
    r9 = v10787;

    // 0x180680794: mov rax, r9
    rax = v12570;

    // 0x180680797: mov r10, qword ptr [rbp - 0x20]
    r10 = v11078;

    // 0x18068079b: or rax, r10
    rax = v12572;

    // 0x18068079e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10607;

    // 0x1806807a2: or rax, rdi
    rax = v12576;

    // 0x1806807a5: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4607;

    // 0x1806807ac: lea rdx, [rsi + r14]
    rdx = v12562;

    // 0x1806807b0: imul rax, rdx
    rax = v12594;

    // 0x1806807bb: mov rdx, qword ptr [rbp - 0x78]
    rdx = v12129;

    // 0x1806807c5: mov rbx, qword ptr [rbp - 0x150]
    rbx = v11619;

    // 0x1806807cc: mov rax, rbx
    rax = v12626;

    // 0x1806807cf: mov r11, qword ptr [rbp - 0x30]
    r11 = v11328;

    // 0x1806807d3: or rax, r11
    rax = v12630;

    // 0x1806807d6: imul rsi, rax
    rsi = v12618;

    // 0x1806807da: add rsi, rdx
    rsi = v12639;

    // 0x1806807e5: mov rdx, qword ptr [rbp - 0x230]
    rdx = v7318;

    // 0x1806807ec: sub rdx, r14
    rdx = v12662;

    // 0x1806807ef: mov rax, qword ptr [rbp - 0x238]
    rax = v7305;

    // 0x1806807f6: sbb rax, 0
    rax = v12672;

    // 0x180680808: add rdx, r14
    rdx = v12592;

    // 0x180680829: mov rsi, qword ptr [rbp - 0x160]
    rsi = v7184;

    // 0x180680841: sub r13, rax
    r13 = v12766;

    // 0x18068085b: add rdx, rax
    rdx = v12792;

    // 0x180680862: mov r14, rbx
    r14 = v12626;

    // 0x180680865: add rdx, rcx
    rdx = v12794;

    // 0x180680896: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10016;

    // 0x1806808b6: add rcx, rdx
    rcx = v12870;

    // 0x1806808b9: imul rcx, qword ptr [rbp - 0x48]
    rcx = v12872;

    // 0x1806808d2: sub rdx, rsi
    rdx = v12884;

    // 0x1806808e2: imul rdi, r9
    rdi = v12916;

    // 0x1806808fa: sub rdx, r8
    rdx = v12928;

    // 0x18068090a: imul r10, r11
    r10 = v12960;

    // 0x180680922: add rax, qword ptr [rbp - 0x50]
    rax = v4723;

    // 0x180680929: add rax, rsi
    rax = v13002;

    // 0x18068092f: add rax, r8
    rax = v13018;

    // 0x180680935: add rax, rbx
    rax = v13034;

    // 0x180680950: pop rbp
    rbp = v2057;

    // 0x1803b33c5: mov rsp, r12
    rsp = v12396;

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
    rcx = v11836;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12092;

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
    rax = v12643;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v13110;

    // 0x180185aa0: mov rbx, rcx
    rbx = v13108;

    // 0x180185aad: mov rdx, rcx
    rdx = v13108;

    // 0x180185ab0: imul rdx, rax
    rdx = t23;

    // 0x180185ab4: mov r15, rdx
    r15 = v13260;

    // 0x180185ab7: shr r15, 0x20
    r15 = t24;

    // 0x180185abb: mov rcx, rdx
    rcx = v13260;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t25;

    // 0x180185ac2: shr r15, cl
    r15 = t26;

    // 0x180185ac5: xor r15, rdx
    r15 = t27;

    // 0x180185ac8: imul r15, rax
    r15 = t28;

    // 0x180185acc: xor r15, rbx
    r15 = t29;

    // 0x180185ad9: imul rax, r15
    rax = t30;

    // 0x180185ae4: neg rax
    rax = t31;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t32;

    // 0x180185b00: neg rax
    rax = t33;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t34;

    // 0x180185b1c: neg rax
    rax = t35;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t36;

    // 0x180185b38: neg rax
    rax = t37;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t38;

    // 0x180185b57: xor r8, rbx
    r8 = t39;

    // 0x180185b5a: xor r8, rax
    r8 = t40;

    // 0x180185b67: imul rax, r15
    rax = t41;

    // 0x180185b72: sub r9, rax
    r9 = t42;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t43;
    *(uint8_t*)0x7fff001fee4e = t44;
    *(uint8_t*)0x7fff001fee4d = t45;
    *(uint8_t*)0x7fff001fee4c = t46;
    *(uint8_t*)0x7fff001fee4b = t47;
    *(uint8_t*)0x7fff001fee4a = t48;
    *(uint8_t*)0x7fff001fee49 = t49;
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
    *(uint8_t*)0x7fff001fee7f = t50;
    *(uint8_t*)0x7fff001fee7e = t51;
    *(uint8_t*)0x7fff001fee7d = t52;
    *(uint8_t*)0x7fff001fee7c = t53;
    *(uint8_t*)0x7fff001fee7b = t54;
    *(uint8_t*)0x7fff001fee7a = t55;
    *(uint8_t*)0x7fff001fee79 = t56;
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
    *(uint8_t*)0x7fff001fee27 = t57;
    *(uint8_t*)0x7fff001fee26 = t58;
    *(uint8_t*)0x7fff001fee25 = t59;
    *(uint8_t*)0x7fff001fee24 = t60;
    *(uint8_t*)0x7fff001fee23 = t61;
    *(uint8_t*)0x7fff001fee22 = t62;
    *(uint8_t*)0x7fff001fee21 = t63;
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
    *(uint8_t*)0x7fff001feebf = t64;
    *(uint8_t*)0x7fff001feebe = t65;
    *(uint8_t*)0x7fff001feebd = t66;
    *(uint8_t*)0x7fff001feebc = t67;
    *(uint8_t*)0x7fff001feebb = t68;
    *(uint8_t*)0x7fff001feeba = t69;
    *(uint8_t*)0x7fff001feeb9 = t70;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t71;
    *(uint8_t*)0x7fff001feec6 = t72;
    *(uint8_t*)0x7fff001feec5 = t73;
    *(uint8_t*)0x7fff001feec4 = t74;
    *(uint8_t*)0x7fff001feec3 = t75;
    *(uint8_t*)0x7fff001feec2 = t76;
    *(uint8_t*)0x7fff001feec1 = t77;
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
    *(uint8_t*)0x7fff001feee7 = t78;
    *(uint8_t*)0x7fff001feee6 = t79;
    *(uint8_t*)0x7fff001feee5 = t80;
    *(uint8_t*)0x7fff001feee4 = t81;
    *(uint8_t*)0x7fff001feee3 = t82;
    *(uint8_t*)0x7fff001feee2 = t83;
    *(uint8_t*)0x7fff001feee1 = t84;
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
    *(uint8_t*)0x7fff001feeff = t85;
    *(uint8_t*)0x7fff001feefe = t86;
    *(uint8_t*)0x7fff001feefd = t87;
    *(uint8_t*)0x7fff001feefc = t88;
    *(uint8_t*)0x7fff001feefb = t89;
    *(uint8_t*)0x7fff001feefa = t90;
    *(uint8_t*)0x7fff001feef9 = t91;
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
    *(uint8_t*)0x7fff001fef0f = t92;
    *(uint8_t*)0x7fff001fef0e = t93;
    *(uint8_t*)0x7fff001fef0d = t94;
    *(uint8_t*)0x7fff001fef0c = t95;
    *(uint8_t*)0x7fff001fef0b = t96;
    *(uint8_t*)0x7fff001fef0a = t97;
    *(uint8_t*)0x7fff001fef09 = t98;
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
    *(uint8_t*)0x7fff001fef37 = t99;
    *(uint8_t*)0x7fff001fef36 = t100;
    *(uint8_t*)0x7fff001fef35 = t101;
    *(uint8_t*)0x7fff001fef34 = t102;
    *(uint8_t*)0x7fff001fef33 = t103;
    *(uint8_t*)0x7fff001fef32 = t104;
    *(uint8_t*)0x7fff001fef31 = t105;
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
    *(uint8_t*)0x7fff001fef67 = t106;
    *(uint8_t*)0x7fff001fef66 = t107;
    *(uint8_t*)0x7fff001fef65 = t108;
    *(uint8_t*)0x7fff001fef64 = t109;
    *(uint8_t*)0x7fff001fef63 = t110;
    *(uint8_t*)0x7fff001fef62 = t111;
    *(uint8_t*)0x7fff001fef61 = t112;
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
    *(uint8_t*)0x7fff001fef7f = t113;
    *(uint8_t*)0x7fff001fef7e = t114;
    *(uint8_t*)0x7fff001fef7d = t115;
    *(uint8_t*)0x7fff001fef7c = t116;
    *(uint8_t*)0x7fff001fef7b = t117;
    *(uint8_t*)0x7fff001fef7a = t118;
    *(uint8_t*)0x7fff001fef79 = t119;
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
    *(uint8_t*)0x7fff001fefbf = t120;
    *(uint8_t*)0x7fff001fefbe = t121;
    *(uint8_t*)0x7fff001fefbd = t122;
    *(uint8_t*)0x7fff001fefbc = t123;
    *(uint8_t*)0x7fff001fefbb = t124;
    *(uint8_t*)0x7fff001fefba = t125;
    *(uint8_t*)0x7fff001fefb9 = t126;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d380e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180fd056d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180fd057e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18067e914: push rbp
    *(uint8_t*)0x7fff001fee37 = t120;
    *(uint8_t*)0x7fff001fee36 = t121;
    *(uint8_t*)0x7fff001fee35 = t122;
    *(uint8_t*)0x7fff001fee34 = t123;
    *(uint8_t*)0x7fff001fee33 = t124;
    *(uint8_t*)0x7fff001fee32 = t125;
    *(uint8_t*)0x7fff001fee31 = t126;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18067e927: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x18067e93e: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2809;

    // 0x18067e950: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v2838;

    // 0x18067e957: cmp rdi, rax
    *(bytes<0>*)<sym> = v2829;

    // 0x18067ea77: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8508c7c4335e4699;

    // 0x18067ea84: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3210;

    // 0x18067ea92: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3232;

    // 0x18067eaa0: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa314caafcb48ab77;

    // 0x18067eab7: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa314caafcb48ab78;

    // 0x18067eabe: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3282;

    // 0x18067ead1: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x18067eae8: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3330;

    // 0x18067eaf5: mov dword ptr [rbp - 0x80], esi
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x18067eafd: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x18067eb17: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3411;

    // 0x18067eb1b: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067ec46: cmp r15, rax
    *(bytes<0>*)<sym> = 0x74b69fa68b71bc3d;

    // 0x18067ec53: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3790;

    // 0x18067ec76: cmp r13, rax
    *(bytes<0>*)<sym> = 0x81a74fd6682031c1;

    // 0x18067ec89: cmp r13, rax
    *(bytes<0>*)<sym> = 0x81a74fd6682031c2;

    // 0x18067ec8f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3865;

    // 0x18067ecae: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3902;

    // 0x18067ecbf: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2e10bb6a3f4553a3;

    // 0x18067ecc2: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18067ecd2: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2e10bb6a3f4553a4;

    // 0x18067ecd5: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0xcd;
    *(uint8_t*)0x7fff001fedfe = 0x50;
    *(uint8_t*)0x7fff001fedfd = 0xe0;
    *(uint8_t*)0x7fff001fedfc = 0xd7;
    *(uint8_t*)0x7fff001fedfb = 0x68;
    *(uint8_t*)0x7fff001fedfa = 0x32;
    *(uint8_t*)0x7fff001fedf9 = 0x2b;
    *(uint64_t*)0x7fff001fedf8 = v2903;

    // 0x18067ecdc: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3963;

    // 0x18067ecec: mov dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18067ecf9: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4005;

    // 0x18067ed03: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18067ed06: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x18067ed20: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4084;

    // 0x18067ed24: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067ee51: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067ee6a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4465;

    // 0x18067eed2: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint64_t*)0x7fff001fecf0 = v4615;

    // 0x18067ef3c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x7f;
    *(uint8_t*)0x7fff001fede2 = 0xff;
    *(uint8_t*)0x7fff001fede1 = 0xb6;
    *(uint64_t*)0x7fff001fede0 = v4723;

    // 0x18067ef5e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint64_t*)0x7fff001fed00 = v4768;

    // 0x18067ef69: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v4787;

    // 0x18067ef74: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint64_t*)0x7fff001fed08 = v4802;

    // 0x18067ef7b: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4607;

    // 0x18067ef93: cmp rax, qword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = v4832;

    // 0x18067efc8: cmp ecx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067efe5: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f03e: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xed;
    *(uint64_t*)0x7fff001fecf8 = v5063;

    // 0x18067f04f: cmp r11d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f069: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f0dd: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0xff;
    *(uint8_t*)0x7fff001fec86 = 0xff;
    *(uint8_t*)0x7fff001fec85 = 0xff;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0xff;
    *(uint8_t*)0x7fff001fec82 = 0xff;
    *(uint8_t*)0x7fff001fec81 = 0xff;
    *(uint64_t*)0x7fff001fec80 = v5335;

    // 0x18067f100: cmp edi, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f119: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f14b: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5463;

    // 0x18067f15d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5495;

    // 0x18067f17d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5537;

    // 0x18067f185: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint64_t*)0x7fff001fed18 = v5550;

    // 0x18067f1ad: cmp rax, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f1e2: cmp edi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x28;

    // 0x18067f1f7: cmp r8d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f23d: mov qword ptr [rbp - 0x208], r9
    *(uint8_t*)0x7fff001fec2f = t127;
    *(uint8_t*)0x7fff001fec2e = t128;
    *(uint8_t*)0x7fff001fec2d = t129;
    *(uint8_t*)0x7fff001fec2c = t130;
    *(uint8_t*)0x7fff001fec2b = t131;
    *(uint8_t*)0x7fff001fec2a = t132;
    *(uint8_t*)0x7fff001fec29 = t133;
    *(uint64_t*)0x7fff001fec28 = v5792;

    // 0x18067f270: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t134;
    *(uint8_t*)0x7fff001fed2e = t135;
    *(uint8_t*)0x7fff001fed2d = t136;
    *(uint8_t*)0x7fff001fed2c = t137;
    *(uint8_t*)0x7fff001fed2b = t138;
    *(uint8_t*)0x7fff001fed2a = t139;
    *(uint8_t*)0x7fff001fed29 = t140;
    *(uint64_t*)0x7fff001fed28 = v5851;

    // 0x18067f282: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x1c;

    // 0x18067f29c: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f31c: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0xe7;
    *(uint8_t*)0x7fff001fec32 = 0xa6;
    *(uint8_t*)0x7fff001fec31 = 0x88;
    *(uint64_t*)0x7fff001fec30 = v6115;

    // 0x18067f32b: mov qword ptr [rbp - 0x210], rbx
    *(uint8_t*)0x7fff001fec27 = t141;
    *(uint8_t*)0x7fff001fec26 = t142;
    *(uint8_t*)0x7fff001fec25 = t143;
    *(uint8_t*)0x7fff001fec24 = t144;
    *(uint8_t*)0x7fff001fec23 = t145;
    *(uint8_t*)0x7fff001fec22 = t146;
    *(uint8_t*)0x7fff001fec21 = t147;
    *(uint64_t*)0x7fff001fec20 = v6136;

    // 0x18067f33c: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x98;
    *(uint8_t*)0x7fff001fec3a = 0x94;
    *(uint8_t*)0x7fff001fec39 = 0x22;
    *(uint64_t*)0x7fff001fec38 = v6159;

    // 0x18067f35d: cmp r8d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x10;

    // 0x18067f377: cmp edx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f399: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v6268;

    // 0x18067f3ca: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x10;

    // 0x18067f3e5: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f408: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6418;

    // 0x18067f429: mov qword ptr [rbp - 0x1e8], r12
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x7f;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0xed;
    *(uint64_t*)0x7fff001fec48 = v6476;

    // 0x18067f475: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x1;
    *(uint8_t*)0x7fff001fec53 = 0x80;
    *(uint8_t*)0x7fff001fec52 = 0x2f;
    *(uint8_t*)0x7fff001fec51 = 0x3f;
    *(uint64_t*)0x7fff001fec50 = v6555;

    // 0x18067f480: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = 0xff;
    *(uint8_t*)0x7fff001fec5e = 0xff;
    *(uint8_t*)0x7fff001fec5d = 0xff;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0xff;
    *(uint8_t*)0x7fff001fec5a = 0xff;
    *(uint8_t*)0x7fff001fec59 = 0xff;
    *(uint64_t*)0x7fff001fec58 = v6574;

    // 0x18067f499: cmp ecx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f4b3: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f4f5: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0xff;
    *(uint8_t*)0x7fff001fec46 = 0xff;
    *(uint8_t*)0x7fff001fec45 = 0xff;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0xff;
    *(uint8_t*)0x7fff001fec42 = 0xff;
    *(uint8_t*)0x7fff001fec41 = 0xff;
    *(uint64_t*)0x7fff001fec40 = v6729;

    // 0x18067f508: cmp eax, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f51e: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f557: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0xff;
    *(uint8_t*)0x7fff001fec66 = 0xff;
    *(uint8_t*)0x7fff001fec65 = 0xff;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0xff;
    *(uint8_t*)0x7fff001fec62 = 0xff;
    *(uint8_t*)0x7fff001fec61 = 0xff;
    *(uint64_t*)0x7fff001fec60 = v6886;

    // 0x18067f57b: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v6919;

    // 0x18067f586: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v6938;

    // 0x18067f5a0: cmp eax, 0x38
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f5b9: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f5e8: mov qword ptr [rbp - 0x1b8], r13
    *(uint8_t*)0x7fff001fec7f = 0xff;
    *(uint8_t*)0x7fff001fec7e = 0xff;
    *(uint8_t*)0x7fff001fec7d = 0xff;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0xff;
    *(uint8_t*)0x7fff001fec7a = 0xff;
    *(uint8_t*)0x7fff001fec79 = 0xff;
    *(uint64_t*)0x7fff001fec78 = v7091;

    // 0x18067f5fc: cmp edi, esi
    *(bytes<0>*)<sym> = 0x48;

    // 0x18067f616: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f629: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xa8;
    *(uint8_t*)0x7fff001fecd6 = 0x6b;
    *(uint8_t*)0x7fff001fecd5 = 0x9c;
    *(uint8_t*)0x7fff001fecd4 = 0xcb;
    *(uint8_t*)0x7fff001fecd3 = 0x2c;
    *(uint8_t*)0x7fff001fecd2 = 0x25;
    *(uint8_t*)0x7fff001fecd1 = 0x4a;
    *(uint64_t*)0x7fff001fecd0 = v7184;

    // 0x18067f634: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = t148;
    *(uint8_t*)0x7fff001fec16 = t149;
    *(uint8_t*)0x7fff001fec15 = t150;
    *(uint8_t*)0x7fff001fec14 = t151;
    *(uint8_t*)0x7fff001fec13 = t152;
    *(uint8_t*)0x7fff001fec12 = t153;
    *(uint8_t*)0x7fff001fec11 = t154;
    *(uint64_t*)0x7fff001fec10 = v7197;

    // 0x18067f642: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = t155;
    *(uint8_t*)0x7fff001fec0e = t156;
    *(uint8_t*)0x7fff001fec0d = t157;
    *(uint8_t*)0x7fff001fec0c = t158;
    *(uint8_t*)0x7fff001fec0b = t159;
    *(uint8_t*)0x7fff001fec0a = t160;
    *(uint8_t*)0x7fff001fec09 = t161;
    *(uint64_t*)0x7fff001fec08 = v7210;

    // 0x18067f657: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xf0;
    *(uint64_t*)0x7fff001feca8 = v7225;

    // 0x18067f665: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t162;
    *(uint8_t*)0x7fff001fec1e = t163;
    *(uint8_t*)0x7fff001fec1d = t164;
    *(uint8_t*)0x7fff001fec1c = t165;
    *(uint8_t*)0x7fff001fec1b = t166;
    *(uint8_t*)0x7fff001fec1a = t167;
    *(uint8_t*)0x7fff001fec19 = t168;
    *(uint64_t*)0x7fff001fec18 = v7238;

    // 0x18067f673: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v7251;

    // 0x18067f67e: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v7264;

    // 0x18067f68c: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v7277;

    // 0x18067f69a: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v7290;

    // 0x18067f6af: mov qword ptr [rbp - 0x238], r15
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v7305;

    // 0x18067f6bd: mov qword ptr [rbp - 0x230], r15
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v7318;

    // 0x18067f6d2: mov qword ptr [r10 + rcx], rdx
    *(uint8_t*)0x7fff001fed47 = t169;
    *(uint8_t*)0x7fff001fed46 = t170;
    *(uint8_t*)0x7fff001fed45 = t171;
    *(uint8_t*)0x7fff001fed44 = t172;
    *(uint8_t*)0x7fff001fed43 = t173;
    *(uint8_t*)0x7fff001fed42 = t174;
    *(uint8_t*)0x7fff001fed41 = t175;
    *(uint64_t*)0x7fff001fed40 = v7303;

    // 0x18067f70f: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v7405;

    // 0x18067f720: cmp r8d, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f73e: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f793: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x58;

    // 0x18067f7a9: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f7e4: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v7695;

    // 0x18067f828: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t176;
    *(uint8_t*)0x7fff001fed36 = t177;
    *(uint8_t*)0x7fff001fed35 = t178;
    *(uint8_t*)0x7fff001fed34 = t179;
    *(uint8_t*)0x7fff001fed33 = t180;
    *(uint8_t*)0x7fff001fed32 = t181;
    *(uint8_t*)0x7fff001fed31 = t182;
    *(uint64_t*)0x7fff001fed30 = v7775;

    // 0x18067f847: cmp rax, qword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = v7800;

    // 0x18067f87c: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7836;

    // 0x18067f889: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xff;
    *(uint8_t*)0x7fff001fed86 = 0xff;
    *(uint8_t*)0x7fff001fed85 = 0xff;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0xff;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xff;
    *(uint64_t*)0x7fff001fed80 = v7883;

    // 0x18067f892: cmp r9d, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f8a8: test r10d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f914: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8073;

    // 0x18067f925: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x70;

    // 0x18067f942: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067f9f4: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v8352;

    // 0x18067f9ff: mov qword ptr [rbp - 0x190], r13
    *(uint8_t*)0x7fff001feca7 = 0xff;
    *(uint8_t*)0x7fff001feca6 = 0xff;
    *(uint8_t*)0x7fff001feca5 = 0xff;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0xff;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xff;
    *(uint64_t*)0x7fff001feca0 = v8371;

    // 0x18067fa14: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x78;

    // 0x18067fa31: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067fa7b: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0xff;
    *(uint8_t*)0x7fff001fecb6 = 0xff;
    *(uint8_t*)0x7fff001fecb5 = 0xff;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0xff;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xff;
    *(uint64_t*)0x7fff001fecb0 = v8523;

    // 0x18067fa8f: mov dword ptr [rbp - 0x154], eax
    *(uint8_t*)0x7fff001fecdf = 0x97;
    *(uint8_t*)0x7fff001fecde = 0xce;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x97ce0000;

    // 0x18067faa4: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067fabb: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067fafc: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint64_t*)0x7fff001fecb8 = v8698;

    // 0x18067fb12: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067fb29: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067fb59: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xff;
    *(uint8_t*)0x7fff001fecc6 = 0xff;
    *(uint8_t*)0x7fff001fecc5 = 0xff;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0xff;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xff;
    *(uint64_t*)0x7fff001fecc0 = v8841;

    // 0x18067fb6a: cmp edi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0xa0;

    // 0x18067fb88: mov qword ptr [r9 + rcx], r8
    *(uint64_t*)0x7fff001fed40 = v8887;

    // 0x18067fb96: cmp r11d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067fc67: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t183;
    *(uint8_t*)0x7fff001fee26 = t184;
    *(uint8_t*)0x7fff001fee25 = t185;
    *(uint8_t*)0x7fff001fee24 = t186;
    *(uint8_t*)0x7fff001fee23 = t187;
    *(uint8_t*)0x7fff001fee22 = t188;
    *(uint8_t*)0x7fff001fee21 = t189;
    *(uint64_t*)0x7fff001fee20 = v9154;

    // 0x18067fc6f: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9173;

    // 0x18067fc84: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v9194;

    // 0x18067fc8e: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v9215;

    // 0x18067fcf4: mov dword ptr [rdx + rbx], esi
    *(uint8_t*)0x7fff001fed53 = 0x5a;
    *(uint8_t*)0x7fff001fed52 = 0x4d;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint8_t*)0x7fff001fed50 = 0xe2;
    *(uint32_t*)0x7fff001fed50 = 0x5a4deee2;

    // 0x18067fd15: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9357;

    // 0x18067fd22: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9378;

    // 0x18067fd40: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v9437;

    // 0x18067fd9b: mov dword ptr [rdx + rcx], r8d
    *(uint32_t*)0x7fff001fed40 = 0x30;

    // 0x18067fdb4: mov qword ptr [rsi + rcx], rdx
    *(uint64_t*)0x7fff001fed40 = v9537;

    // 0x18067ff0d: mov qword ptr [r12 + rax], rcx
    *(uint8_t*)0x7fff001fed47 = t190;
    *(uint8_t*)0x7fff001fed46 = t191;
    *(uint8_t*)0x7fff001fed45 = t192;
    *(uint8_t*)0x7fff001fed44 = t193;
    *(uint8_t*)0x7fff001fed43 = t194;
    *(uint8_t*)0x7fff001fed42 = t195;
    *(uint8_t*)0x7fff001fed41 = t196;
    *(uint64_t*)0x7fff001fed40 = v9918;

    // 0x18067ff27: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe5e768cd1cfa57b7;

    // 0x18067ff63: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10016;

    // 0x18067ffca: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10133;

    // 0x18067ffe1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa1a03557bd710ae3;

    // 0x18067ffe9: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x18068002a: mov qword ptr [r10 + rax], rcx
    *(uint64_t*)0x7fff001fed40 = v10238;

    // 0x180680042: mov word ptr [rax + r10], cx
    *(uint16_t*)0x7fff001fed40 = 0x0;

    // 0x180680065: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2ee625091f31b171;

    // 0x18068007b: movups xmmword ptr [rax + r10], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x180680085: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1806800cc: mov dword ptr [rbp - 0x128], r9d
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x1806800e2: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdf1a7d7929b5b9bb;

    // 0x1806800f8: mov dword ptr [rbp - 0x120], ecx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x180680135: movdqu xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint8_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint128_t*)0x7fff001ff150 = 0x10;

    // 0x180680144: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xe9;
    *(uint8_t*)0x7fff001fed7e = 0xd6;
    *(uint8_t*)0x7fff001fed7d = 0x2;
    *(uint8_t*)0x7fff001fed7c = 0x40;
    *(uint8_t*)0x7fff001fed7b = 0xa5;
    *(uint8_t*)0x7fff001fed7a = 0x1;
    *(uint8_t*)0x7fff001fed79 = 0xf5;
    *(uint64_t*)0x7fff001fed78 = v10559;

    // 0x180680166: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10607;

    // 0x1806801f7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10787;

    // 0x180680211: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3f182779f9b59206;

    // 0x18068021a: mov dword ptr [rbp - 0x130], esi
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x180680267: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9e52867b547ad8fd;

    // 0x180680271: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1806802b0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa50816d4a5d7f4a2;

    // 0x1806802bc: mov dword ptr [rbp - 0x118], esi
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x1806802f3: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11078;

    // 0x180680301: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x83;
    *(uint8_t*)0x7fff001fecee = 0xa1;
    *(uint8_t*)0x7fff001feced = 0x76;
    *(uint8_t*)0x7fff001fecec = 0x2;
    *(uint8_t*)0x7fff001feceb = 0x2d;
    *(uint8_t*)0x7fff001fecea = 0x30;
    *(uint8_t*)0x7fff001fece9 = 0x23;
    *(uint64_t*)0x7fff001fece8 = v11107;

    // 0x18068030e: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0xd9;
    *(uint8_t*)0x7fff001fed96 = 0xa8;
    *(uint8_t*)0x7fff001fed95 = 0x54;
    *(uint8_t*)0x7fff001fed94 = 0x5a;
    *(uint8_t*)0x7fff001fed93 = 0x5e;
    *(uint8_t*)0x7fff001fed92 = 0xe5;
    *(uint8_t*)0x7fff001fed91 = 0x5d;
    *(uint64_t*)0x7fff001fed90 = v10629;

    // 0x18068031e: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v10804;

    // 0x1806803bb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11328;

    // 0x1806803d2: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd146738433061259;

    // 0x1806803db: mov dword ptr [rbp - 0x110], ecx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x180680425: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa7bcaa88b2ed78f3;

    // 0x18068042e: mov dword ptr [rbp - 0x5c], ecx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x18068046d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa1ce2f7e180deff7;

    // 0x180680478: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x1806804fe: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x6f;
    *(uint8_t*)0x7fff001fee0e = 0x49;
    *(uint8_t*)0x7fff001fee0d = 0x51;
    *(uint8_t*)0x7fff001fee0c = 0x9c;
    *(uint8_t*)0x7fff001fee0b = 0xc6;
    *(uint8_t*)0x7fff001fee0a = 0x41;
    *(uint8_t*)0x7fff001fee09 = 0x12;
    *(uint64_t*)0x7fff001fee08 = v11718;

    // 0x180680540: mov dword ptr [rbp - 0x68], esi
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0xb0;
    *(uint32_t*)0x7fff001fedc8 = 0xb0;

    // 0x18068054c: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v11619;

    // 0x180680648: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12108;

    // 0x180680659: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12129;

    // 0x18068067a: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0xff;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0xff;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v12182;

    // 0x180680687: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xff;
    *(uint64_t*)0x7fff001fedb0 = v12201;

    // 0x18068071c: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0x6f;
    *(uint8_t*)0x7fff001fee46 = 0x49;
    *(uint8_t*)0x7fff001fee45 = 0x51;
    *(uint8_t*)0x7fff001fee44 = 0x9c;
    *(uint8_t*)0x7fff001fee43 = 0xc6;
    *(uint8_t*)0x7fff001fee42 = 0x41;
    *(uint8_t*)0x7fff001fee41 = 0x12;
    *(uint64_t*)0x7fff001fee40 = v12398;

    // 0x180680729: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t197;
    *(uint8_t*)0x7fff001feebe = t198;
    *(uint8_t*)0x7fff001feebd = t199;
    *(uint8_t*)0x7fff001feebc = t200;
    *(uint8_t*)0x7fff001feebb = t201;
    *(uint8_t*)0x7fff001feeba = t202;
    *(uint8_t*)0x7fff001feeb9 = t203;
    *(uint64_t*)0x7fff001feeb8 = v11836;

    // 0x18068076e: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v12092;

    // 0x180680776: mov qword ptr [r12 + 0x148], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v12519;

    // 0x18068077e: mov qword ptr [r12 + 0x140], rbx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v12511;

    // 0x1806807dd: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12643;

    // 0x18068080f: mov qword ptr [r12 + 0x188], rax
    *(uint64_t*)0x7fff001fefc8 = v12712;

    // 0x180680817: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v12704;

    // 0x180680868: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v12808;

    // 0x180680884: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12837;

    // 0x1803b33c8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x33;
    *(uint64_t*)0x7fff001fee38 = 0x1803b33cd;

    // 0x1803b33d5: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x33;
    *(uint64_t*)0x7fff001feff8 = 0x1803b33da;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t204;
    *(uint8_t*)0x7fff001feff6 = t205;
    *(uint8_t*)0x7fff001feff5 = t206;
    *(uint8_t*)0x7fff001feff4 = t207;
    *(uint8_t*)0x7fff001feff3 = t208;
    *(uint8_t*)0x7fff001feff2 = t209;
    *(uint8_t*)0x7fff001feff1 = t210;
    *(uint64_t*)0x7fff001feff0 = v13116;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t211;
    *(uint8_t*)0x7fff001fefee = t212;
    *(uint8_t*)0x7fff001fefed = t213;
    *(uint8_t*)0x7fff001fefec = t214;
    *(uint8_t*)0x7fff001fefeb = t215;
    *(uint8_t*)0x7fff001fefea = t216;
    *(uint8_t*)0x7fff001fefe9 = t217;
    *(uint64_t*)0x7fff001fefe8 = v13120;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v13130;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t218;
    *(uint8_t*)0x7fff001fefde = t219;
    *(uint8_t*)0x7fff001fefdd = t220;
    *(uint8_t*)0x7fff001fefdc = t221;
    *(uint8_t*)0x7fff001fefdb = t222;
    *(uint8_t*)0x7fff001fefda = t223;
    *(uint8_t*)0x7fff001fefd9 = t224;
    *(uint64_t*)0x7fff001fefd8 = v13136;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t225;
    *(uint8_t*)0x7fff001fefd6 = t226;
    *(uint8_t*)0x7fff001fefd5 = t227;
    *(uint8_t*)0x7fff001fefd4 = t228;
    *(uint8_t*)0x7fff001fefd3 = t229;
    *(uint8_t*)0x7fff001fefd2 = t230;
    *(uint8_t*)0x7fff001fefd1 = t231;
    *(uint64_t*)0x7fff001fefd0 = v13094;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t232;
    *(uint8_t*)0x7fff001fefce = t233;
    *(uint8_t*)0x7fff001fefcd = t234;
    *(uint8_t*)0x7fff001fefcc = t235;
    *(uint8_t*)0x7fff001fefcb = t236;
    *(uint8_t*)0x7fff001fefca = t237;
    *(uint8_t*)0x7fff001fefc9 = t238;
    *(uint64_t*)0x7fff001fefc8 = v13128;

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
    *(uint8_t*)0x0 = t239;
    *(uint8_t*)0x0 = t239;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t240;
    *(uint8_t*)0x0 = t240;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t241;
    *(uint8_t*)0x0 = t241;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t242;
    *(uint8_t*)0x0 = t242;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t243;
    *(uint8_t*)0x0 = t243;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t244;
    *(uint8_t*)0x0 = t244;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t245;
    *(uint8_t*)0x0 = t245;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t246;
    *(uint8_t*)0x0 = t246;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t247;
    *(uint8_t*)0x0 = t247;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t248;
    *(uint8_t*)0x0 = t248;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t249;
    *(uint8_t*)0x0 = t249;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t250;
    *(uint8_t*)0x0 = t250;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t251;
    *(uint8_t*)0x0 = t251;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t252;
    *(uint8_t*)0x0 = t252;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t253;
    *(uint8_t*)0x0 = t253;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t254;
    *(uint8_t*)0x0 = t254;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t255;
    *(uint8_t*)0x0 = t255;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t256;
    *(uint8_t*)0x0 = t256;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t257;
    *(uint8_t*)0x0 = t257;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t258;
    *(uint8_t*)0x0 = t258;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t259;
    *(uint8_t*)0x0 = t259;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t260;
    *(uint8_t*)0x0 = t260;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t261;
    *(uint8_t*)0x0 = t261;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t262;
    *(uint8_t*)0x0 = t262;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t263;
    *(uint8_t*)0x0 = t263;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t264;
    *(uint8_t*)0x0 = t264;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t265;
    *(uint8_t*)0x0 = t265;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t266;
    *(uint8_t*)0x0 = t266;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t267;
    *(uint8_t*)0x0 = t267;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t268;
    *(uint8_t*)0x0 = t268;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t269;
    *(uint8_t*)0x0 = t269;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t270;
    *(uint8_t*)0x0 = t270;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t271;
    *(uint8_t*)0x0 = t271;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t272;
    *(uint8_t*)0x0 = t272;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t273;
    *(uint8_t*)0x0 = t273;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t274;
    *(uint8_t*)0x0 = t274;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t275;
    *(uint8_t*)0x0 = t275;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t276;
    *(uint8_t*)0x0 = t276;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t277;
    *(uint8_t*)0x0 = t277;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t278;
    *(uint8_t*)0x0 = t278;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t279;
    *(uint8_t*)0x0 = t279;
```
