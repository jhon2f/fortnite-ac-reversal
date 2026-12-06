# Devirtualized pseudocode — chain bdll_180395672

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180395672` |
| seed | `0x3f5e6f8fb594edfc` |
| insns_emulated | `3603` |
| expected_insns | `1115` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd56a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1086 |
| raw mem_writes | 6111 |
| stmts after lifting | 2529 |
| constant-only writes before fold | 1706 |
| constant-only writes after fold  | 1706 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 1009 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd56c
```

## CSE common sub-expressions

```
    t1 = (v2997 + v2978)
    t2 = -(v3573)
    t3 = (v4637 - v4600)
    t4 = (v4628 + v4639)
    t5 = (v4663 + v4655)
    t6 = (v4675 + v4639)
    t7 = (v4712 + v4704)
    t8 = (v4836 + v4635)
    t9 = (v4843 - v4810)
   t10 = (v4878 + v4870)
   t11 = (v5026 - v4612)
   t12 = (v5019 + v5028)
   t13 = (v5044 + v5036)
   t14 = (v5097 + v5028)
   t15 = (v5112 + v5104)
   t16 = (v5154 + v5028)
   t17 = (v5169 + v5161)
   t18 = (v5211 + v5028)
   t19 = (v5226 + v5218)
   t20 = (v7413 - v7411)
   t21 = (v7423 + v7415)
   t22 = (v7478 - v7480)
   t23 = (v7523 - v7480)
   t24 = (v7554 + v7546)
   t25 = (v7656 - v7663)
   t26 = (v7673 + v7665)
   t27 = (v8488 * v8486)
   t28 = (v8494 >> 0x20)
   t29 = (v8503 >> 0x3c)
   t30 = (v8496 >> (zext<64>(extract<7:0>(v8505)) & 0x3f))
   t31 = (v8512 ^ v8490)
   t32 = (v8519 * v8486)
   t33 = (v8526 ^ v8484)
   t34 = (v8537 * v8530)
   t35 = -(v8539)
   t36 = (v8555 * v8530)
   t37 = -(v8557)
   t38 = (v8573 * v8530)
   t39 = -(v8575)
   t40 = (v8591 * v8530)
   t41 = -(v8593)
   t42 = (v8609 * v8530)
   t43 = (v8615 ^ v8484)
   t44 = (v8617 ^ v8611)
   t45 = (v8631 * v8530)
   t46 = (v8637 - v8633)
   t47 = extract<63:56>(v2059)
   t48 = extract<55:48>(v2059)
   t49 = extract<47:40>(v2059)
   t50 = extract<39:32>(v2059)
   t51 = extract<31:24>(v2059)
   t52 = extract<23:16>(v2059)
   t53 = extract<15:8>(v2059)
   t54 = extract<63:56>(v2050)
   t55 = extract<55:48>(v2050)
   t56 = extract<47:40>(v2050)
   t57 = extract<39:32>(v2050)
   t58 = extract<31:24>(v2050)
   t59 = extract<23:16>(v2050)
   t60 = extract<15:8>(v2050)
   t61 = extract<63:56>(v2056)
   t62 = extract<55:48>(v2056)
   t63 = extract<47:40>(v2056)
   t64 = extract<39:32>(v2056)
   t65 = extract<31:24>(v2056)
   t66 = extract<23:16>(v2056)
   t67 = extract<15:8>(v2056)
   t68 = extract<63:56>(v2048)
   t69 = extract<55:48>(v2048)
   t70 = extract<47:40>(v2048)
   t71 = extract<39:32>(v2048)
   t72 = extract<31:24>(v2048)
   t73 = extract<23:16>(v2048)
   t74 = extract<15:8>(v2048)
   t75 = extract<63:56>(v2049)
   t76 = extract<55:48>(v2049)
   t77 = extract<47:40>(v2049)
   t78 = extract<39:32>(v2049)
   t79 = extract<31:24>(v2049)
   t80 = extract<23:16>(v2049)
   t81 = extract<15:8>(v2049)
   t82 = extract<63:56>(v2055)
   t83 = extract<55:48>(v2055)
   t84 = extract<47:40>(v2055)
   t85 = extract<39:32>(v2055)
   t86 = extract<31:24>(v2055)
   t87 = extract<23:16>(v2055)
   t88 = extract<15:8>(v2055)
   t89 = extract<63:56>(v2054)
   t90 = extract<55:48>(v2054)
   t91 = extract<47:40>(v2054)
   t92 = extract<39:32>(v2054)
   t93 = extract<31:24>(v2054)
   t94 = extract<23:16>(v2054)
   t95 = extract<15:8>(v2054)
   t96 = extract<63:56>(v2051)
   t97 = extract<55:48>(v2051)
   t98 = extract<47:40>(v2051)
   t99 = extract<39:32>(v2051)
  t100 = extract<31:24>(v2051)
  t101 = extract<23:16>(v2051)
  t102 = extract<15:8>(v2051)
  t103 = extract<63:56>(v2247)
  t104 = extract<55:48>(v2247)
  t105 = extract<47:40>(v2247)
  t106 = extract<39:32>(v2247)
  t107 = extract<31:24>(v2247)
  t108 = extract<23:16>(v2247)
  t109 = extract<15:8>(v2247)
  t110 = extract<63:56>(v2058)
  t111 = extract<55:48>(v2058)
  t112 = extract<47:40>(v2058)
  t113 = extract<39:32>(v2058)
  t114 = extract<31:24>(v2058)
  t115 = extract<23:16>(v2058)
  t116 = extract<15:8>(v2058)
  t117 = extract<63:56>(v2053)
  t118 = extract<55:48>(v2053)
  t119 = extract<47:40>(v2053)
  t120 = extract<39:32>(v2053)
  t121 = extract<31:24>(v2053)
  t122 = extract<23:16>(v2053)
  t123 = extract<15:8>(v2053)
  t124 = extract<63:56>(v2057)
  t125 = extract<55:48>(v2057)
  t126 = extract<47:40>(v2057)
  t127 = extract<39:32>(v2057)
  t128 = extract<31:24>(v2057)
  t129 = extract<23:16>(v2057)
  t130 = extract<15:8>(v2057)
  t131 = extract<63:56>(v2999)
  t132 = extract<55:48>(v2999)
  t133 = extract<47:40>(v2999)
  t134 = extract<39:32>(v2999)
  t135 = extract<31:24>(v2999)
  t136 = extract<23:16>(v2999)
  t137 = extract<15:8>(v2999)
  t138 = extract<63:56>(v3443)
  t139 = extract<55:48>(v3443)
  t140 = extract<47:40>(v3443)
  t141 = extract<39:32>(v3443)
  t142 = extract<31:24>(v3443)
  t143 = extract<23:16>(v3443)
  t144 = extract<15:8>(v3443)
  t145 = extract<63:56>(v3469)
  t146 = extract<55:48>(v3469)
  t147 = extract<47:40>(v3469)
  t148 = extract<39:32>(v3469)
  t149 = extract<31:24>(v3469)
  t150 = extract<23:16>(v3469)
  t151 = extract<15:8>(v3469)
  t152 = extract<63:56>(v3482)
  t153 = extract<55:48>(v3482)
  t154 = extract<47:40>(v3482)
  t155 = extract<39:32>(v3482)
  t156 = extract<31:24>(v3482)
  t157 = extract<23:16>(v3482)
  t158 = extract<15:8>(v3482)
  t159 = extract<63:56>(v3495)
  t160 = extract<55:48>(v3495)
  t161 = extract<47:40>(v3495)
  t162 = extract<39:32>(v3495)
  t163 = extract<31:24>(v3495)
  t164 = extract<23:16>(v3495)
  t165 = extract<15:8>(v3495)
  t166 = extract<63:56>(v3508)
  t167 = extract<55:48>(v3508)
  t168 = extract<47:40>(v3508)
  t169 = extract<39:32>(v3508)
  t170 = extract<31:24>(v3508)
  t171 = extract<23:16>(v3508)
  t172 = extract<15:8>(v3508)
  t173 = extract<63:56>(v3845)
  t174 = extract<55:48>(v3845)
  t175 = extract<47:40>(v3845)
  t176 = extract<39:32>(v3845)
  t177 = extract<31:24>(v3845)
  t178 = extract<23:16>(v3845)
  t179 = extract<15:8>(v3845)
  t180 = extract<63:56>(v4843)
  t181 = extract<55:48>(v4843)
  t182 = extract<47:40>(v4843)
  t183 = extract<39:32>(v4843)
  t184 = extract<31:24>(v4843)
  t185 = extract<23:16>(v4843)
  t186 = extract<15:8>(v4843)
  t187 = extract<63:56>(v5046)
  t188 = extract<55:48>(v5046)
  t189 = extract<47:40>(v5046)
  t190 = extract<39:32>(v5046)
  t191 = extract<31:24>(v5046)
  t192 = extract<23:16>(v5046)
  t193 = extract<15:8>(v5046)
  t194 = extract<63:56>(v7446)
  t195 = extract<55:48>(v7446)
  t196 = extract<47:40>(v7446)
  t197 = extract<39:32>(v7446)
  t198 = extract<31:24>(v7446)
  t199 = extract<23:16>(v7446)
  t200 = extract<15:8>(v7446)
  t201 = extract<63:56>(v7568)
  t202 = extract<55:48>(v7568)
  t203 = extract<47:40>(v7568)
  t204 = extract<39:32>(v7568)
  t205 = extract<31:24>(v7568)
  t206 = extract<23:16>(v7568)
  t207 = extract<15:8>(v7568)
  t208 = extract<63:56>(v7687)
  t209 = extract<55:48>(v7687)
  t210 = extract<47:40>(v7687)
  t211 = extract<39:32>(v7687)
  t212 = extract<31:24>(v7687)
  t213 = extract<23:16>(v7687)
  t214 = extract<15:8>(v7687)
  t215 = extract<63:56>(v8346)
  t216 = extract<55:48>(v8346)
  t217 = extract<47:40>(v8346)
  t218 = extract<39:32>(v8346)
  t219 = extract<31:24>(v8346)
  t220 = extract<23:16>(v8346)
  t221 = extract<15:8>(v8346)
  t222 = extract<63:56>(v8350)
  t223 = extract<55:48>(v8350)
  t224 = extract<47:40>(v8350)
  t225 = extract<39:32>(v8350)
  t226 = extract<31:24>(v8350)
  t227 = extract<23:16>(v8350)
  t228 = extract<15:8>(v8350)
  t229 = extract<63:56>(v8366)
  t230 = extract<55:48>(v8366)
  t231 = extract<47:40>(v8366)
  t232 = extract<39:32>(v8366)
  t233 = extract<31:24>(v8366)
  t234 = extract<23:16>(v8366)
  t235 = extract<15:8>(v8366)
  t236 = extract<63:56>(v8324)
  t237 = extract<55:48>(v8324)
  t238 = extract<47:40>(v8324)
  t239 = extract<39:32>(v8324)
  t240 = extract<31:24>(v8324)
  t241 = extract<23:16>(v8324)
  t242 = extract<15:8>(v8324)
  t243 = extract<63:56>(v8358)
  t244 = extract<55:48>(v8358)
  t245 = extract<47:40>(v8358)
  t246 = extract<39:32>(v8358)
  t247 = extract<31:24>(v8358)
  t248 = extract<23:16>(v8358)
  t249 = extract<15:8>(v8358)
  t250 = extract<7:0>(v8633)
  t251 = (0x2 * extract<7:0>(v8633))
  t252 = (0x3 * extract<7:0>(v8633))
  t253 = (0x4 * extract<7:0>(v8633))
  t254 = (0x5 * extract<7:0>(v8633))
  t255 = (0x6 * extract<7:0>(v8633))
  t256 = (0x7 * extract<7:0>(v8633))
  t257 = (0x8 * extract<7:0>(v8633))
  t258 = (0x9 * extract<7:0>(v8633))
  t259 = (0xa * extract<7:0>(v8633))
  t260 = (0xb * extract<7:0>(v8633))
  t261 = (0xc * extract<7:0>(v8633))
  t262 = (0xd * extract<7:0>(v8633))
  t263 = (0xe * extract<7:0>(v8633))
  t264 = (0xf * extract<7:0>(v8633))
  t265 = (0x10 * extract<7:0>(v8633))
  t266 = (0x11 * extract<7:0>(v8633))
  t267 = (0x12 * extract<7:0>(v8633))
  t268 = (0x13 * extract<7:0>(v8633))
  t269 = (0x14 * extract<7:0>(v8633))
  t270 = (0x15 * extract<7:0>(v8633))
  t271 = (0x16 * extract<7:0>(v8633))
  t272 = (0x17 * extract<7:0>(v8633))
  t273 = (0x18 * extract<7:0>(v8633))
  t274 = (0x19 * extract<7:0>(v8633))
  t275 = (0x1a * extract<7:0>(v8633))
  t276 = (0x1b * extract<7:0>(v8633))
  t277 = (0x1c * extract<7:0>(v8633))
  t278 = (0x1d * extract<7:0>(v8633))
  t279 = (0x1e * extract<7:0>(v8633))
  t280 = (0x1f * extract<7:0>(v8633))
  t281 = (0x20 * extract<7:0>(v8633))
  t282 = (0x21 * extract<7:0>(v8633))
  t283 = (0x22 * extract<7:0>(v8633))
  t284 = (0x23 * extract<7:0>(v8633))
  t285 = (0x24 * extract<7:0>(v8633))
  t286 = (0x25 * extract<7:0>(v8633))
  t287 = (0x26 * extract<7:0>(v8633))
  t288 = (0x27 * extract<7:0>(v8633))
  t289 = (0x28 * extract<7:0>(v8633))
  t290 = (0x29 * extract<7:0>(v8633))
  t291 = (0x2a * extract<7:0>(v8633))
  t292 = (0x2b * extract<7:0>(v8633))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810e8ec3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811bcf8a: mov rbp, rsp
    rbp = v2770;

    // 0x1811bcf94: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1811bcfa3: sub rax, rcx
    rax = v2794;

    // 0x1811bcfa6: mov rdi, rax
    rdi = v2796;

    // 0x1811bcfad: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1811bcfff: imul r13, rdi
    r13 = v2804;

    // 0x1811bd030: mov r8, rdx
    r8 = v2817;

    // 0x1811bd04b: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1811bd053: add rax, rdx
    rax = t1;

    // 0x1811bd067: mov rsi, rcx
    rsi = v2792;

    // 0x1811bd06a: mov rax, rcx
    rax = v2792;

    // 0x1811bd074: mov rdi, rcx
    rdi = v2792;

    // 0x1811bd086: mov r11, rax
    r11 = v3062;

    // 0x1811bd0a1: mov r10, rcx
    r10 = v2792;

    // 0x1811bd0a4: xor r10, r9
    r10 = v3096;

    // 0x1811bd0ab: mov rdx, r10
    rdx = v3107;

    // 0x1811bd0ba: mov r14, r10
    r14 = v3107;

    // 0x1811bd0c5: shr r14, cl
    r14 = v3139;

    // 0x1811bd0c8: or rdi, r11
    rdi = v3066;

    // 0x1811bd0cb: mov r15, r12
    r15 = v2673;

    // 0x1811bd0d8: mov rdx, rsi
    rdx = v3020;

    // 0x1811bd0db: xor rdx, r12
    rdx = v3164;

    // 0x1811bd0e2: mov rbx, rdx
    rbx = v3175;

    // 0x1811bd0e9: mov r11, rdx
    r11 = v3175;

    // 0x1811bd0f4: shr r11, cl
    r11 = v3192;

    // 0x1811bd112: mov r10, rsi
    r10 = v3020;

    // 0x1811bd115: xor r10, r9
    r10 = v3237;

    // 0x1811bd11c: mov rdx, r10
    rdx = v3248;

    // 0x1811bd123: mov rbx, r10
    rbx = v3248;

    // 0x1811bd166: or rdx, rcx
    rdx = v3287;

    // 0x1811bd177: mov rdx, rsi
    rdx = v3020;

    // 0x1811bd17a: xor rdx, r9
    rdx = v3347;

    // 0x1811bd181: mov rbx, rdx
    rbx = v3358;

    // 0x1811bd188: mov r12, rdx
    r12 = v3358;

    // 0x1811bd1b4: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x1811bd1be: mov rcx, qword ptr [r15 + 0x38]
    rcx = v2050;

    // 0x1811bd1c9: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2234;

    // 0x1811bd1d4: mov rcx, qword ptr [r15 + 0x78]
    rcx = v2048;

    // 0x1811bd1df: mov rcx, qword ptr [r15 + 0xb8]
    rcx = v2054;

    // 0x1811bd1ed: mov rcx, qword ptr [r15 + 0xc8]
    rcx = v2051;

    // 0x1811bd1fb: mov rcx, qword ptr [r15 + 0x120]
    rcx = v2058;

    // 0x1811bd23b: mov r12, qword ptr [r15 + 0x178]
    r12 = v2057;

    // 0x1811bd26e: imul r11, rcx
    r11 = v3323;

    // 0x1811bd272: mov r9, rcx
    r9 = v3616;

    // 0x1811bd29f: mov r14, r8
    r14 = v3657;

    // 0x1811bd2b3: mov rdx, rsi
    rdx = v3020;

    // 0x1811bd2bc: mov r10, rsi
    r10 = v3020;

    // 0x1811bd2c6: mov r13, rdx
    r13 = v3698;

    // 0x1811bd2da: add rax, rcx
    rax = v3759;

    // 0x1811bd2dd: sub rax, rdi
    rax = v3767;

    // 0x1811bd2e0: mov rcx, rsi
    rcx = v3020;

    // 0x1811bd2e6: sub rcx, rdi
    rcx = v3785;

    // 0x1811bd2e9: add rdi, r11
    rdi = v3659;

    // 0x1811bd2ec: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2866;

    // 0x1811bd2f4: sub rcx, rax
    rcx = v3793;

    // 0x1811bd2f7: add rdi, rax
    rdi = v3801;

    // 0x1811bd2fa: mov rax, rsi
    rax = v3020;

    // 0x1811bd2fd: sub rax, r12
    rax = t2;

    // 0x1811bd304: add rax, r12
    rax = v3573;

    // 0x1811bd307: mov r15, qword ptr [rbp - 0x48]
    r15 = v2836;

    // 0x1811bd31a: sub rdi, rsi
    rdi = v3870;

    // 0x1811bd31d: imul rdi, r9
    rdi = v3872;

    // 0x1811bd321: mov r8, qword ptr [rbp - 0x40]
    r8 = v2796;

    // 0x1811bd328: add rdi, rsi
    rdi = v3880;

    // 0x1811bd34a: add r12, rax
    r12 = v3951;

    // 0x1811bd34d: sub r12, r8
    r12 = v3959;

    // 0x1811bd354: mov r14, rdx
    r14 = v3809;

    // 0x1811bd357: lea r11, [rdi + r8]
    r11 = v3894;

    // 0x1811bd35b: add r11, r12
    r11 = v3981;

    // 0x1811bd35e: mov rdx, rsi
    rdx = v3020;

    // 0x1811bd36a: mov rax, rsi
    rax = v3020;

    // 0x1811bd37c: mov r13, rax
    r13 = v4028;

    // 0x1811bd383: or rbx, r13
    rbx = v3995;

    // 0x1811bd386: mov r13, rdx
    r13 = v3991;

    // 0x1811bd3b0: add rax, rcx
    rax = v4101;

    // 0x1811bd3b3: sub rax, r8
    rax = v4116;

    // 0x1811bd3b6: sub rax, r12
    rax = v4124;

    // 0x1811bd3c3: mov r13, qword ptr [rbp - 0x30]
    r13 = v2817;

    // 0x1811bd3ca: mov r9, rdx
    r9 = v3991;

    // 0x1811bd3cd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3456;

    // 0x1811bd3d7: mov rsi, r9
    rsi = v4155;

    // 0x1811bd3fe: add rsi, r8
    rsi = v4193;

    // 0x1811bd40d: mov rdi, rdx
    rdi = v3991;

    // 0x1811bd417: mov rax, r8
    rax = v4228;

    // 0x1811bd42b: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3044;

    // 0x1811bd43c: or rcx, rax
    rcx = v4247;

    // 0x1811bd446: mov rax, rbx
    rax = v4288;

    // 0x1811bd44c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3616;

    // 0x1811bd450: imul rax, rdx
    rax = v4292;

    // 0x1811bd45b: mov rsi, r11
    rsi = v4306;

    // 0x1811bd467: mov r15, qword ptr [rbp - 0x98]
    r15 = v3657;

    // 0x1811bd491: or rcx, rax
    rcx = v4363;

    // 0x1811bd494: mov rax, rbx
    rax = v4288;

    // 0x1811bd49a: imul rax, rdx
    rax = v4404;

    // 0x1811bd49e: mov rsi, r11
    rsi = v4306;

    // 0x1811bd4d7: or r10, r8
    r10 = v4472;

    // 0x1811bd4da: mov rax, r11
    rax = v4306;

    // 0x1811bd4e0: imul rax, qword ptr [rbp - 0x18]
    rax = v4511;

    // 0x1811bd4f9: mov rax, qword ptr [rbp - 0x40]
    rax = v3906;

    // 0x1811bd504: mov rcx, rax
    rcx = v4547;

    // 0x1811bd507: mov rax, r14
    rax = v4262;

    // 0x1811bd511: or rax, rcx
    rax = v4562;

    // 0x1811bd517: imul rbx, rdx
    rbx = v4588;

    // 0x1811bd51e: mov r14, rax
    r14 = v4581;

    // 0x1811bd521: mov r10, r11
    r10 = v4306;

    // 0x1811bd524: mov r12, r11
    r12 = v4306;

    // 0x1811bd53b: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3482;

    // 0x1811bd542: mov rcx, rdi
    rcx = v4635;

    // 0x1811bd545: sub rcx, rbx
    rcx = t3;

    // 0x1811bd548: add rax, rcx
    rax = t4;

    // 0x1811bd54b: sub rax, r10
    rax = v4647;

    // 0x1811bd558: add rdx, rax
    rdx = t5;

    // 0x1811bd568: add rax, rcx
    rax = t6;

    // 0x1811bd56b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2866;

    // 0x1811bd573: sub rax, r10
    rax = v4682;

    // 0x1811bd576: sub rax, rdx
    rax = v4696;

    // 0x1811bd583: add rcx, rax
    rcx = t7;

    // 0x1811bd586: mov r11, rcx
    r11 = v4714;

    // 0x1811bd589: add r10, rbx
    r10 = v4600;

    // 0x1811bd58c: add r10, rdx
    r10 = v4724;

    // 0x1811bd5c4: add rdx, rcx
    rdx = v4777;

    // 0x1811bd5cb: mov rax, r12
    rax = v4612;

    // 0x1811bd5ce: mov rdx, qword ptr [rbp - 8]
    rdx = v2924;

    // 0x1811bd5f3: add rax, rdi
    rax = t8;

    // 0x1811bd5fa: sub rax, rdx
    rax = t9;

    // 0x1811bd5fd: sub rax, rsi
    rax = v4862;

    // 0x1811bd60a: add rcx, rax
    rcx = t10;

    // 0x1811bd60d: add rsi, rdx
    rsi = v4810;

    // 0x1811bd610: mov r8, qword ptr [rbp - 0x48]
    r8 = v2836;

    // 0x1811bd618: add rsi, rcx
    rsi = v4888;

    // 0x1811bd62e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3560;

    // 0x1811bd635: mov rax, qword ptr [rbp - 0x90]
    rax = v3991;

    // 0x1811bd63c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3547;

    // 0x1811bd64b: add rdx, r14
    rdx = v4608;

    // 0x1811bd659: mov r8, rax
    r8 = v4957;

    // 0x1811bd669: mov rsi, rdi
    rsi = v4635;

    // 0x1811bd66c: sub rsi, r12
    rsi = t11;

    // 0x1811bd66f: add rax, rsi
    rax = t12;

    // 0x1811bd67c: add rdx, rax
    rdx = t13;

    // 0x1811bd6ae: add rax, rsi
    rax = t14;

    // 0x1811bd6bb: add r15, rax
    r15 = t15;

    // 0x1811bd6e9: add rax, rsi
    rax = t16;

    // 0x1811bd6f6: add r11, rax
    r11 = t17;

    // 0x1811bd724: add rax, rsi
    rax = t18;

    // 0x1811bd731: add rdi, rax
    rdi = t19;

    // 0x1811bd73e: mov r9, r8
    r9 = v5015;

    // 0x1811bd741: xor r9, rsi
    r9 = v5236;

    // 0x1811bd748: mov rdx, r9
    rdx = v5247;

    // 0x1811bd74f: mov rax, r9
    rax = v5247;

    // 0x1811bd76c: mov r14, r8
    r14 = v5015;

    // 0x1811bd76f: xor r14, r9
    r14 = v5289;

    // 0x1811bd776: mov rdx, r14
    rdx = v5300;

    // 0x1811bd77d: mov r12, r14
    r12 = v5300;

    // 0x1811bd7a2: mov r13, r8
    r13 = v5015;

    // 0x1811bd7a5: xor r13, r9
    r13 = v5355;

    // 0x1811bd7ac: mov rdx, r13
    rdx = v5366;

    // 0x1811bd7b3: mov rsi, r13
    rsi = v5366;

    // 0x1811bd7e1: mov r12, r8
    r12 = v5015;

    // 0x1811bd7e4: xor r12, r9
    r12 = v5427;

    // 0x1811bd7eb: mov rdx, r12
    rdx = v5438;

    // 0x1811bd7f2: mov r13, r12
    r13 = v5438;

    // 0x1811bd823: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2836;

    // 0x1811bd827: mov r9, qword ptr [rbp - 8]
    r9 = v5046;

    // 0x1811bd84e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2817;

    // 0x1811bd879: mov r12, r8
    r12 = v5015;

    // 0x1811bd87c: xor r12, r9
    r12 = v5613;

    // 0x1811bd883: mov rdx, r12
    rdx = v5624;

    // 0x1811bd88a: mov r13, r12
    r13 = v5624;

    // 0x1811bd8b3: mov r15, rcx
    r15 = v5692;

    // 0x1811bd8c0: mov r13, r8
    r13 = v5015;

    // 0x1811bd8c3: xor r13, r9
    r13 = v5696;

    // 0x1811bd8ca: mov rdx, r13
    rdx = v5707;

    // 0x1811bd8d7: mov r12, r13
    r12 = v5707;

    // 0x1811bd8e4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4789;

    // 0x1811bd8e8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4921;

    // 0x1811bd90b: mov r11, r8
    r11 = v5015;

    // 0x1811bd90e: mov r9, r8
    r9 = v5015;

    // 0x1811bd911: xor r9, rsi
    r9 = v5801;

    // 0x1811bd918: mov rdx, r9
    rdx = v5814;

    // 0x1811bd91f: mov r8, r9
    r8 = v5814;

    // 0x1811bd939: mov r15, qword ptr [rbp - 0x98]
    r15 = v3657;

    // 0x1811bd951: sub rsi, r14
    rsi = v5884;

    // 0x1811bd97c: mov r10, r11
    r10 = v5803;

    // 0x1811bd97f: mov r12, r11
    r12 = v5803;

    // 0x1811bd982: xor r10, r9
    r10 = v5933;

    // 0x1811bd989: mov rdx, r10
    rdx = v5946;

    // 0x1811bd990: mov r11, r10
    r11 = v5946;

    // 0x1811bd9d5: mov r10, r12
    r10 = v5937;

    // 0x1811bd9d8: xor r10, r9
    r10 = v6031;

    // 0x1811bd9df: mov rdx, r10
    rdx = v6042;

    // 0x1811bd9e6: mov r11, r10
    r11 = v6042;

    // 0x1811bd9fd: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4902;

    // 0x1811bda3d: mov r10, r12
    r10 = v5937;

    // 0x1811bda40: xor r10, r9
    r10 = v6162;

    // 0x1811bda47: mov rdx, r10
    rdx = v6173;

    // 0x1811bda4e: mov r11, r10
    r11 = v6173;

    // 0x1811bda62: mov rax, qword ptr [rbp - 0x68]
    rax = v5076;

    // 0x1811bda66: mov rcx, qword ptr [rbp - 8]
    rcx = v5511;

    // 0x1811bda7c: add rsi, r14
    rsi = v5858;

    // 0x1811bda7f: mov rax, r11
    rax = v6234;

    // 0x1811bda82: sub rax, rsi
    rax = v6260;

    // 0x1811bdaa0: add rcx, rsi
    rcx = v6252;

    // 0x1811bdaa3: mov r11, rcx
    r11 = v6304;

    // 0x1811bdab0: mov rbx, r12
    rbx = v5937;

    // 0x1811bdab3: mov rdi, r12
    rdi = v5937;

    // 0x1811bdab6: xor rdi, rsi
    rdi = v6314;

    // 0x1811bdabd: mov rdx, rdi
    rdx = v6327;

    // 0x1811bdac4: mov r9, qword ptr [rbp - 0x30]
    r9 = v2817;

    // 0x1811bdacf: mov r14, rdi
    r14 = v6327;

    // 0x1811bdaed: mov rdi, r12
    rdi = v5937;

    // 0x1811bdaf0: xor rdi, rsi
    rdi = v6390;

    // 0x1811bdaf7: mov rdx, rdi
    rdx = v6401;

    // 0x1811bdafe: mov r8, rdi
    r8 = v6401;

    // 0x1811bdb12: mov r10, qword ptr [rbp - 0x58]
    r10 = v2866;

    // 0x1811bdb26: sub rdx, r11
    rdx = v6456;

    // 0x1811bdb29: mov r13, r11
    r13 = v6312;

    // 0x1811bdb37: mov r11, rdx
    r11 = v6481;

    // 0x1811bdb5f: mov rdi, rbx
    rdi = v6316;

    // 0x1811bdb62: xor rdi, rsi
    rdi = v6522;

    // 0x1811bdb69: mov rdx, rdi
    rdx = v6533;

    // 0x1811bdb70: mov r8, rdi
    r8 = v6533;

    // 0x1811bdb7d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5133;

    // 0x1811bdb81: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5526;

    // 0x1811bdba5: mov rsi, rdx
    rsi = v6616;

    // 0x1811bdbb6: mov r8, rbx
    r8 = v6316;

    // 0x1811bdbb9: xor r8, rdi
    r8 = v6631;

    // 0x1811bdbc0: mov rdx, r8
    rdx = v6642;

    // 0x1811bdbc7: mov r9, r8
    r9 = v6642;

    // 0x1811bdc06: mov r9, rbx
    r9 = v6316;

    // 0x1811bdc09: xor r9, rdi
    r9 = v6735;

    // 0x1811bdc10: mov rdx, r9
    rdx = v6746;

    // 0x1811bdc17: mov r10, r9
    r10 = v6746;

    // 0x1811bdc24: mov rax, qword ptr [rbp - 0x18]
    rax = v5190;

    // 0x1811bdc28: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5541;

    // 0x1811bdc3d: sub r10, r13
    r10 = v6805;

    // 0x1811bdc47: sub r10, r11
    r10 = v6812;

    // 0x1811bdc4a: mov rax, r11
    rax = v6485;

    // 0x1811bdc5e: mov rsi, rbx
    rsi = v6316;

    // 0x1811bdc61: xor rbx, r9
    rbx = v6852;

    // 0x1811bdc68: mov rdx, rbx
    rdx = v6863;

    // 0x1811bdc6f: mov r14, qword ptr [rbp - 0x30]
    r14 = v2817;

    // 0x1811bdc7e: mov r11, rbx
    r11 = v6863;

    // 0x1811bdca9: mov rbx, rsi
    rbx = v6854;

    // 0x1811bdcac: xor rbx, r9
    rbx = v6936;

    // 0x1811bdcb3: mov rdx, rbx
    rdx = v6947;

    // 0x1811bdcba: mov r10, rbx
    r10 = v6947;

    // 0x1811bdce8: mov r11, rsi
    r11 = v6854;

    // 0x1811bdceb: xor r11, r9
    r11 = v7007;

    // 0x1811bdcf2: mov rdx, r11
    rdx = v7018;

    // 0x1811bdcf9: mov rbx, r11
    rbx = v7018;

    // 0x1811bdd03: shr rbx, cl
    rbx = v7035;

    // 0x1811bdd2f: mov r14, qword ptr [rbp - 0x48]
    r14 = v2836;

    // 0x1811bdd3a: add r11, r13
    r11 = v6466;

    // 0x1811bdd47: sub rbx, r11
    rbx = v7123;

    // 0x1811bdd66: mov rax, qword ptr [rbp - 0x90]
    rax = v3991;

    // 0x1811bdd6d: mov rdx, rax
    rdx = v7161;

    // 0x1811bdd70: xor rdx, rsi
    rdx = v7159;

    // 0x1811bdd77: mov r8, rdx
    r8 = v7172;

    // 0x1811bdd7e: mov r9, rdx
    r9 = v7172;

    // 0x1811bdd8c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5556;

    // 0x1811bddcd: xor rax, r8
    rax = v7262;

    // 0x1811bddd4: mov rsi, rax
    rsi = v7271;

    // 0x1811bdddb: mov r9, rax
    r9 = v7271;

    // 0x1811bddf2: sub r9, qword ptr [rbp - 0xd8]
    r9 = v7315;

    // 0x1811bddf9: sub r9, qword ptr [rbp - 0xe0]
    r9 = v7322;

    // 0x1811bde00: sub r9, r15
    r9 = v7330;

    // 0x1811bde03: sub r9, rbx
    r9 = v7338;

    // 0x1811bde1a: add r11, qword ptr [rbp - 0xb8]
    r11 = v3430;

    // 0x1811bde21: add r11, rbx
    r11 = v7373;

    // 0x1811bde35: add rbx, rax
    rbx = v7391;

    // 0x1811bde38: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3443;

    // 0x1811bde3f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4843;

    // 0x1811bde43: sub rsi, rdx
    rsi = t20;

    // 0x1811bde50: add rax, rsi
    rax = t21;

    // 0x1811bde53: mov r13, r14
    r13 = v7366;

    // 0x1811bde56: or r13, qword ptr [rbp - 0x10]
    r13 = v7133;

    // 0x1811bde5e: add rax, rdx
    rax = v7411;

    // 0x1811bde61: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3162;

    // 0x1811bde71: mov r8, qword ptr [rbp - 0x108]
    r8 = v3469;

    // 0x1811bde78: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3508;

    // 0x1811bde7f: sub r8, rsi
    r8 = t22;

    // 0x1811bde82: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5866;

    // 0x1811bde86: or rdi, qword ptr [rbp - 0x28]
    rdi = v6468;

    // 0x1811bde8a: or rdi, qword ptr [rbp - 0x18]
    rdi = v7080;

    // 0x1811bde8e: mov rax, rdi
    rax = v7499;

    // 0x1811bde91: or rax, qword ptr [rbp - 0x20]
    rax = v6282;

    // 0x1811bdea3: mov r10, qword ptr [rbp - 0x30]
    r10 = v2817;

    // 0x1811bdeaa: sub rdx, rsi
    rdx = t23;

    // 0x1811bdead: add rsi, r8
    rsi = v7480;

    // 0x1811bdeb0: sub rdx, r8
    rdx = v7530;

    // 0x1811bdebd: add r8, rdx
    r8 = t24;

    // 0x1811bdec4: add r8, rsi
    r8 = v7538;

    // 0x1811bded4: mov rdx, qword ptr [rbp - 0x140]
    rdx = v2978;

    // 0x1811bdedb: mov r9, qword ptr [rbp - 0x90]
    r9 = v3991;

    // 0x1811bdee2: add rdx, r9
    rdx = v7591;

    // 0x1811bdee5: sub rdx, rax
    rdx = v7595;

    // 0x1811bdee8: mov rsi, rdx
    rsi = v7603;

    // 0x1811bdeeb: add rax, qword ptr [rbp - 0x148]
    rax = v2945;

    // 0x1811bdf03: add rdx, rsi
    rdx = v7623;

    // 0x1811bdf1b: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3495;

    // 0x1811bdf22: sub rax, rsi
    rax = t25;

    // 0x1811bdf2f: add rdx, rax
    rdx = t26;

    // 0x1811bdf36: add rdx, rsi
    rdx = v7663;

    // 0x1811bdf41: mov r8, qword ptr [rbp - 0x118]
    r8 = v3534;

    // 0x1811bdf48: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4608;

    // 0x1811bdf52: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3521;

    // 0x1811bdf5c: mov rdx, r10
    rdx = v7521;

    // 0x1811bdf62: mov rax, qword ptr [rbp - 0x98]
    rax = v3657;

    // 0x1811bdf6e: mov r10, qword ptr [rbp - 0x58]
    r10 = v2866;

    // 0x1811bdf8f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6616;

    // 0x1811bdfa1: mov rax, rdx
    rax = v7833;

    // 0x1811bdfa4: mov rcx, rdx
    rcx = v7833;

    // 0x1811bdfaa: add rdx, rsi
    rdx = v7840;

    // 0x1811bdfad: add rax, r11
    rax = v7708;

    // 0x1811bdfc3: or rdi, r13
    rdi = v7435;

    // 0x1811bdfc6: mov rax, r9
    rax = v7593;

    // 0x1811bdfcc: mov r8, qword ptr [rbp - 0x20]
    r8 = v6282;

    // 0x1811bdfd0: or rdi, r8
    rdi = v7916;

    // 0x1811bdfd7: add rdi, r11
    rdi = v7708;

    // 0x1811bdfda: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3588;

    // 0x1811bdfe1: sub rdx, r9
    rdx = v7937;

    // 0x1811bdfe4: mov rax, qword ptr [rbp - 0x130]
    rax = v3575;

    // 0x1811bdfeb: sbb rax, 0
    rax = v7947;

    // 0x1811bdff3: mov rsi, rax
    rsi = v7957;

    // 0x1811bdff6: mov rax, rcx
    rax = v7846;

    // 0x1811bdffc: add rax, r9
    rax = v7593;

    // 0x1811be036: sub rdx, rax
    rdx = v8033;

    // 0x1811be039: add rax, qword ptr [rbp - 0xb8]
    rax = v3430;

    // 0x1811be04d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6468;

    // 0x1811be055: add rsi, rdx
    rsi = v8053;

    // 0x1811be06a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5772;

    // 0x1811be08d: add rdx, rsi
    rdx = v8100;

    // 0x1811be095: sub rsi, rdx
    rsi = v8096;

    // 0x1811be0a2: add rdi, rsi
    rdi = v8122;

    // 0x1811be0a9: sub rsi, rdi
    rsi = v8114;

    // 0x1811be0b6: add r9, rsi
    r9 = v8144;

    // 0x1811be0bd: sub rsi, r9
    rsi = v8136;

    // 0x1811be0ca: add r8, rsi
    r8 = v8166;

    // 0x1811be0d2: sub rsi, r8
    rsi = v8158;

    // 0x1811be0df: add r10, rsi
    r10 = v8188;

    // 0x1811be0e7: sub rsi, r10
    rsi = v8180;

    // 0x1811be0f4: add r11, rsi
    r11 = v8210;

    // 0x1811be0fb: add rax, qword ptr [rbp - 0xa8]
    rax = v3456;

    // 0x1811be102: add rax, rdx
    rax = v8224;

    // 0x1811be105: add rax, rdi
    rax = v8232;

    // 0x1811be108: add rax, r9
    rax = v8240;

    // 0x1811be10b: add rax, r8
    rax = v8248;

    // 0x1811be10e: add rax, r10
    rax = v8256;

    // 0x1811be111: add rax, r11
    rax = v8264;

    // 0x1811be12b: pop rbp
    rbp = v2057;

    // 0x1803c1cd9: mov rsp, r12
    rsp = v7454;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7446;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7568;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7635;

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
    r9 = v7687;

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
    rax = v7929;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8340;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8338;

    // 0x180185aad: mov rdx, rcx
    rdx = v8338;

    // 0x180185ab0: imul rdx, rax
    rdx = t27;

    // 0x180185ab4: mov r15, rdx
    r15 = v8490;

    // 0x180185ab7: shr r15, 0x20
    r15 = t28;

    // 0x180185abb: mov rcx, rdx
    rcx = v8490;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t29;

    // 0x180185ac2: shr r15, cl
    r15 = t30;

    // 0x180185ac5: xor r15, rdx
    r15 = t31;

    // 0x180185ac8: imul r15, rax
    r15 = t32;

    // 0x180185acc: xor r15, rbx
    r15 = t33;

    // 0x180185ad9: imul rax, r15
    rax = t34;

    // 0x180185ae4: neg rax
    rax = t35;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t36;

    // 0x180185b00: neg rax
    rax = t37;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t38;

    // 0x180185b1c: neg rax
    rax = t39;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t40;

    // 0x180185b38: neg rax
    rax = t41;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t42;

    // 0x180185b57: xor r8, rbx
    r8 = t43;

    // 0x180185b5a: xor r8, rax
    r8 = t44;

    // 0x180185b67: imul rax, r15
    rax = t45;

    // 0x180185b72: sub r9, rax
    r9 = t46;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t47;
    *(uint8_t*)0x7fff001fee4e = t48;
    *(uint8_t*)0x7fff001fee4d = t49;
    *(uint8_t*)0x7fff001fee4c = t50;
    *(uint8_t*)0x7fff001fee4b = t51;
    *(uint8_t*)0x7fff001fee4a = t52;
    *(uint8_t*)0x7fff001fee49 = t53;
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
    *(uint8_t*)0x7fff001fee7f = t54;
    *(uint8_t*)0x7fff001fee7e = t55;
    *(uint8_t*)0x7fff001fee7d = t56;
    *(uint8_t*)0x7fff001fee7c = t57;
    *(uint8_t*)0x7fff001fee7b = t58;
    *(uint8_t*)0x7fff001fee7a = t59;
    *(uint8_t*)0x7fff001fee79 = t60;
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
    *(uint8_t*)0x7fff001fee27 = t61;
    *(uint8_t*)0x7fff001fee26 = t62;
    *(uint8_t*)0x7fff001fee25 = t63;
    *(uint8_t*)0x7fff001fee24 = t64;
    *(uint8_t*)0x7fff001fee23 = t65;
    *(uint8_t*)0x7fff001fee22 = t66;
    *(uint8_t*)0x7fff001fee21 = t67;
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
    *(uint8_t*)0x7fff001feebf = t68;
    *(uint8_t*)0x7fff001feebe = t69;
    *(uint8_t*)0x7fff001feebd = t70;
    *(uint8_t*)0x7fff001feebc = t71;
    *(uint8_t*)0x7fff001feebb = t72;
    *(uint8_t*)0x7fff001feeba = t73;
    *(uint8_t*)0x7fff001feeb9 = t74;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t75;
    *(uint8_t*)0x7fff001feec6 = t76;
    *(uint8_t*)0x7fff001feec5 = t77;
    *(uint8_t*)0x7fff001feec4 = t78;
    *(uint8_t*)0x7fff001feec3 = t79;
    *(uint8_t*)0x7fff001feec2 = t80;
    *(uint8_t*)0x7fff001feec1 = t81;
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
    *(uint8_t*)0x7fff001feee7 = t82;
    *(uint8_t*)0x7fff001feee6 = t83;
    *(uint8_t*)0x7fff001feee5 = t84;
    *(uint8_t*)0x7fff001feee4 = t85;
    *(uint8_t*)0x7fff001feee3 = t86;
    *(uint8_t*)0x7fff001feee2 = t87;
    *(uint8_t*)0x7fff001feee1 = t88;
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
    *(uint8_t*)0x7fff001feeff = t89;
    *(uint8_t*)0x7fff001feefe = t90;
    *(uint8_t*)0x7fff001feefd = t91;
    *(uint8_t*)0x7fff001feefc = t92;
    *(uint8_t*)0x7fff001feefb = t93;
    *(uint8_t*)0x7fff001feefa = t94;
    *(uint8_t*)0x7fff001feef9 = t95;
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
    *(uint8_t*)0x7fff001fef0f = t96;
    *(uint8_t*)0x7fff001fef0e = t97;
    *(uint8_t*)0x7fff001fef0d = t98;
    *(uint8_t*)0x7fff001fef0c = t99;
    *(uint8_t*)0x7fff001fef0b = t100;
    *(uint8_t*)0x7fff001fef0a = t101;
    *(uint8_t*)0x7fff001fef09 = t102;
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
    *(uint8_t*)0x7fff001fef37 = t103;
    *(uint8_t*)0x7fff001fef36 = t104;
    *(uint8_t*)0x7fff001fef35 = t105;
    *(uint8_t*)0x7fff001fef34 = t106;
    *(uint8_t*)0x7fff001fef33 = t107;
    *(uint8_t*)0x7fff001fef32 = t108;
    *(uint8_t*)0x7fff001fef31 = t109;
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
    *(uint8_t*)0x7fff001fef67 = t110;
    *(uint8_t*)0x7fff001fef66 = t111;
    *(uint8_t*)0x7fff001fef65 = t112;
    *(uint8_t*)0x7fff001fef64 = t113;
    *(uint8_t*)0x7fff001fef63 = t114;
    *(uint8_t*)0x7fff001fef62 = t115;
    *(uint8_t*)0x7fff001fef61 = t116;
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
    *(uint8_t*)0x7fff001fef7f = t117;
    *(uint8_t*)0x7fff001fef7e = t118;
    *(uint8_t*)0x7fff001fef7d = t119;
    *(uint8_t*)0x7fff001fef7c = t120;
    *(uint8_t*)0x7fff001fef7b = t121;
    *(uint8_t*)0x7fff001fef7a = t122;
    *(uint8_t*)0x7fff001fef79 = t123;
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
    *(uint8_t*)0x7fff001fefbf = t124;
    *(uint8_t*)0x7fff001fefbe = t125;
    *(uint8_t*)0x7fff001fefbd = t126;
    *(uint8_t*)0x7fff001fefbc = t127;
    *(uint8_t*)0x7fff001fefbb = t128;
    *(uint8_t*)0x7fff001fefba = t129;
    *(uint8_t*)0x7fff001fefb9 = t130;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180395689: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810e8ed4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810e8ee5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811bcf89: push rbp
    *(uint8_t*)0x7fff001fee37 = t124;
    *(uint8_t*)0x7fff001fee36 = t125;
    *(uint8_t*)0x7fff001fee35 = t126;
    *(uint8_t*)0x7fff001fee34 = t127;
    *(uint8_t*)0x7fff001fee33 = t128;
    *(uint8_t*)0x7fff001fee32 = t129;
    *(uint8_t*)0x7fff001fee31 = t130;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811bcfa9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x1811bcfc1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb9e8ce5aac00e8ae;

    // 0x1811bcfc8: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2836;

    // 0x1811bcfd9: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf2bf6f443fb118fe;

    // 0x1811bcfe0: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2866;

    // 0x1811bcfee: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf2bf6f443fb118fd;

    // 0x1811bcffb: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2898;

    // 0x1811bd018: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2924;

    // 0x1811bd029: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x60;
    *(uint8_t*)0x7fff001fecee = 0xe8;
    *(uint8_t*)0x7fff001feced = 0x74;
    *(uint8_t*)0x7fff001fecec = 0x65;
    *(uint8_t*)0x7fff001feceb = 0x2b;
    *(uint8_t*)0x7fff001fecea = 0x36;
    *(uint8_t*)0x7fff001fece9 = 0x94;
    *(uint64_t*)0x7fff001fece8 = v2945;

    // 0x1811bd033: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x80;
    *(uint8_t*)0x7fff001fee06 = 0xf7;
    *(uint8_t*)0x7fff001fee05 = 0x7b;
    *(uint8_t*)0x7fff001fee04 = 0x96;
    *(uint8_t*)0x7fff001fee03 = 0x4d;
    *(uint8_t*)0x7fff001fee02 = 0xb7;
    *(uint8_t*)0x7fff001fee01 = 0x7a;
    *(uint64_t*)0x7fff001fee00 = v2817;

    // 0x1811bd044: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xff;
    *(uint8_t*)0x7fff001fecf6 = 0xff;
    *(uint8_t*)0x7fff001fecf5 = 0xff;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0xff;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xff;
    *(uint64_t*)0x7fff001fecf0 = v2978;

    // 0x1811bd056: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t131;
    *(uint8_t*)0x7fff001fecfe = t132;
    *(uint8_t*)0x7fff001fecfd = t133;
    *(uint8_t*)0x7fff001fecfc = t134;
    *(uint8_t*)0x7fff001fecfb = t135;
    *(uint8_t*)0x7fff001fecfa = t136;
    *(uint8_t*)0x7fff001fecf9 = t137;
    *(uint64_t*)0x7fff001fecf8 = v2999;

    // 0x1811bd070: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3024;

    // 0x1811bd07b: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3044;

    // 0x1811bd08c: cmp r11, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd1aa: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd1ad: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v3162;

    // 0x1811bd1b7: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x6f;
    *(uint8_t*)0x7fff001fed7e = 0xaf;
    *(uint8_t*)0x7fff001fed7d = 0xec;
    *(uint8_t*)0x7fff001fed7c = 0xc0;
    *(uint8_t*)0x7fff001fed7b = 0xa6;
    *(uint8_t*)0x7fff001fed7a = 0x22;
    *(uint8_t*)0x7fff001fed79 = 0x13;
    *(uint64_t*)0x7fff001fed78 = v3430;

    // 0x1811bd1c2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t138;
    *(uint8_t*)0x7fff001fed3e = t139;
    *(uint8_t*)0x7fff001fed3d = t140;
    *(uint8_t*)0x7fff001fed3c = t141;
    *(uint8_t*)0x7fff001fed3b = t142;
    *(uint8_t*)0x7fff001fed3a = t143;
    *(uint8_t*)0x7fff001fed39 = t144;
    *(uint64_t*)0x7fff001fed38 = v3443;

    // 0x1811bd1cd: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x7f;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v3456;

    // 0x1811bd1d8: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t145;
    *(uint8_t*)0x7fff001fed2e = t146;
    *(uint8_t*)0x7fff001fed2d = t147;
    *(uint8_t*)0x7fff001fed2c = t148;
    *(uint8_t*)0x7fff001fed2b = t149;
    *(uint8_t*)0x7fff001fed2a = t150;
    *(uint8_t*)0x7fff001fed29 = t151;
    *(uint64_t*)0x7fff001fed28 = v3469;

    // 0x1811bd1e6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t152;
    *(uint8_t*)0x7fff001fedae = t153;
    *(uint8_t*)0x7fff001fedad = t154;
    *(uint8_t*)0x7fff001fedac = t155;
    *(uint8_t*)0x7fff001fedab = t156;
    *(uint8_t*)0x7fff001fedaa = t157;
    *(uint8_t*)0x7fff001feda9 = t158;
    *(uint64_t*)0x7fff001feda8 = v3482;

    // 0x1811bd1f4: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t159;
    *(uint8_t*)0x7fff001fed26 = t160;
    *(uint8_t*)0x7fff001fed25 = t161;
    *(uint8_t*)0x7fff001fed24 = t162;
    *(uint8_t*)0x7fff001fed23 = t163;
    *(uint8_t*)0x7fff001fed22 = t164;
    *(uint8_t*)0x7fff001fed21 = t165;
    *(uint64_t*)0x7fff001fed20 = v3495;

    // 0x1811bd202: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t166;
    *(uint8_t*)0x7fff001fed36 = t167;
    *(uint8_t*)0x7fff001fed35 = t168;
    *(uint8_t*)0x7fff001fed34 = t169;
    *(uint8_t*)0x7fff001fed33 = t170;
    *(uint8_t*)0x7fff001fed32 = t171;
    *(uint8_t*)0x7fff001fed31 = t172;
    *(uint64_t*)0x7fff001fed30 = v3508;

    // 0x1811bd210: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3521;

    // 0x1811bd21e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3534;

    // 0x1811bd22c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3547;

    // 0x1811bd237: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3560;

    // 0x1811bd249: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3575;

    // 0x1811bd257: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3588;

    // 0x1811bd25e: mov qword ptr [r13 + rsi], rsi
    *(uint64_t*)0x7fff001fed60 = v3020;

    // 0x1811bd275: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3616;

    // 0x1811bd286: cmp qword ptr [rbp - 0x30], rcx
    *(bytes<0>*)<sym> = 0xfb1186af1e25815a;

    // 0x1811bd2a2: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3657;

    // 0x1811bd2c3: cmp rax, rdx
    *(bytes<0>*)<sym> = v3705;

    // 0x1811bd2c9: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3698;

    // 0x1811bd30f: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001fecd7 = t173;
    *(uint8_t*)0x7fff001fecd6 = t174;
    *(uint8_t*)0x7fff001fecd5 = t175;
    *(uint8_t*)0x7fff001fecd4 = t176;
    *(uint8_t*)0x7fff001fecd3 = t177;
    *(uint8_t*)0x7fff001fecd2 = t178;
    *(uint8_t*)0x7fff001fecd1 = t179;
    *(uint64_t*)0x7fff001fecd0 = v3845;

    // 0x1811bd333: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v3906;

    // 0x1811bd33a: cmp r12, r13
    *(bytes<0>*)<sym> = v3919;

    // 0x1811bd373: cmp ebx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd38f: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd405: mov qword ptr [rax + r11], rsi
    *(uint64_t*)0x7fff001fecd0 = v4205;

    // 0x1811bd410: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3991;

    // 0x1811bd427: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd483: cmp rax, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bd4bb: mov dword ptr [rsi + rcx], eax
    *(uint32_t*)0x7fff001fecd0 = 0x1e;

    // 0x1811bd4cb: cmp r8, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = v4472;

    // 0x1811bd4f4: mov word ptr [rax + r10], cx
    *(uint16_t*)0x7fff001fed60 = 0xef41;

    // 0x1811bd500: cmp rax, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v4547;

    // 0x1811bd5c7: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint64_t*)0x7fff001fedb8 = v4789;

    // 0x1811bd5f6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t180;
    *(uint8_t*)0x7fff001fedf6 = t181;
    *(uint8_t*)0x7fff001fedf5 = t182;
    *(uint8_t*)0x7fff001fedf4 = t183;
    *(uint8_t*)0x7fff001fedf3 = t184;
    *(uint8_t*)0x7fff001fedf2 = t185;
    *(uint8_t*)0x7fff001fedf1 = t186;
    *(uint64_t*)0x7fff001fedf0 = v4843;

    // 0x1811bd61b: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4902;

    // 0x1811bd623: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4921;

    // 0x1811bd627: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4608;

    // 0x1811bd64e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4977;

    // 0x1811bd655: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4996;

    // 0x1811bd67f: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t187;
    *(uint8_t*)0x7fff001fee2e = t188;
    *(uint8_t*)0x7fff001fee2d = t189;
    *(uint8_t*)0x7fff001fee2c = t190;
    *(uint8_t*)0x7fff001fee2b = t191;
    *(uint8_t*)0x7fff001fee2a = t192;
    *(uint8_t*)0x7fff001fee29 = t193;
    *(uint64_t*)0x7fff001fee28 = v5046;

    // 0x1811bd69d: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xc9;
    *(uint8_t*)0x7fff001fedce = 0x30;
    *(uint8_t*)0x7fff001fedcd = 0x44;
    *(uint8_t*)0x7fff001fedcc = 0x80;
    *(uint64_t*)0x7fff001fedc8 = v5076;

    // 0x1811bd6d8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5133;

    // 0x1811bd713: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5190;

    // 0x1811bd82f: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5511;

    // 0x1811bd837: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v5526;

    // 0x1811bd83f: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5541;

    // 0x1811bd84a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5556;

    // 0x1811bd860: mov dword ptr [rbp - 0xb0], esi
    *(uint8_t*)0x7fff001fed83 = 0x5e;
    *(uint8_t*)0x7fff001fed82 = 0xc7;
    *(uint8_t*)0x7fff001fed81 = 0x1f;
    *(uint8_t*)0x7fff001fed80 = 0xd4;
    *(uint32_t*)0x7fff001fed80 = 0x5ec71fd4;

    // 0x1811bd8ad: cmp r13, rax
    *(bytes<0>*)<sym> = 0x51f0830984fc18be;

    // 0x1811bd8ec: mov qword ptr [rdx + r10], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x80;
    *(uint8_t*)0x7fff001fecd2 = 0x2e;
    *(uint8_t*)0x7fff001fecd1 = 0xdc;
    *(uint64_t*)0x7fff001fecd0 = v5757;

    // 0x1811bd8f3: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5772;

    // 0x1811bd943: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5866;

    // 0x1811bd967: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xed22e268ad8ab941;

    // 0x1811bd96f: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1811bd9b3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa2c6c8f395533d2;

    // 0x1811bd9c8: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1811bda01: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x0;
    *(uint8_t*)0x7fff001ff1cb = 0x0;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x0;
    *(uint8_t*)0x7fff001ff1c8 = 0x0;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint128_t*)0x7fff001ff1c0 = 0x10;

    // 0x1811bda25: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x51b27f476e11e6d;

    // 0x1811bda2d: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1811bda6a: mov qword ptr [rcx + r15], rax
    *(uint64_t*)0x7fff001fed60 = v6208;

    // 0x1811bda78: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x4d;
    *(uint8_t*)0x7fff001fedfe = 0xd3;
    *(uint8_t*)0x7fff001fedfd = 0x17;
    *(uint8_t*)0x7fff001fedfc = 0x8b;
    *(uint8_t*)0x7fff001fedfb = 0x42;
    *(uint8_t*)0x7fff001fedfa = 0xd9;
    *(uint8_t*)0x7fff001fedf9 = 0x7d;
    *(uint64_t*)0x7fff001fedf8 = v6234;

    // 0x1811bda98: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6282;

    // 0x1811bdb2f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6468;

    // 0x1811bdb49: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe6e161fbb1a2e540;

    // 0x1811bdb52: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1811bdb85: mov qword ptr [rdx + r15], rcx
    *(uint64_t*)0x7fff001fed60 = v6566;

    // 0x1811bdb9f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x66f653df5267fd75;

    // 0x1811bdba8: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6616;

    // 0x1811bdbf3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6d3fa27b7a1e0b5c;

    // 0x1811bdbf9: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1811bdc2f: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001fed67 = 0x16;
    *(uint8_t*)0x7fff001fed66 = 0xb0;
    *(uint8_t*)0x7fff001fed65 = 0x3a;
    *(uint8_t*)0x7fff001fed64 = 0x80;
    *(uint64_t*)0x7fff001fed60 = v6779;

    // 0x1811bdc40: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6466;

    // 0x1811bdc4d: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6485;

    // 0x1811bdd24: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7080;

    // 0x1811bdd4d: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7133;

    // 0x1811bdd9e: mov dword ptr [rcx + r13], r8d
    *(uint8_t*)0x7fff001fed63 = 0x5e;
    *(uint8_t*)0x7fff001fed62 = 0xc7;
    *(uint8_t*)0x7fff001fed61 = 0x1f;
    *(uint32_t*)0x7fff001fed60 = 0x5ec71fd4;

    // 0x1811bddbc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x78bb478d8b7d6aa;

    // 0x1811bde68: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0x2f;
    *(uint8_t*)0x7fff001fee46 = 0x15;
    *(uint8_t*)0x7fff001fee45 = 0xaa;
    *(uint8_t*)0x7fff001fee44 = 0xb;
    *(uint8_t*)0x7fff001fee43 = 0xec;
    *(uint8_t*)0x7fff001fee42 = 0x8;
    *(uint8_t*)0x7fff001fee41 = 0xc5;
    *(uint64_t*)0x7fff001fee40 = v7403;

    // 0x1811bde6c: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t194;
    *(uint8_t*)0x7fff001fee7e = t195;
    *(uint8_t*)0x7fff001fee7d = t196;
    *(uint8_t*)0x7fff001fee7c = t197;
    *(uint8_t*)0x7fff001fee7b = t198;
    *(uint8_t*)0x7fff001fee7a = t199;
    *(uint8_t*)0x7fff001fee79 = t200;
    *(uint64_t*)0x7fff001fee78 = v7446;

    // 0x1811bdec7: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t201;
    *(uint8_t*)0x7fff001feebe = t202;
    *(uint8_t*)0x7fff001feebd = t203;
    *(uint8_t*)0x7fff001feebc = t204;
    *(uint8_t*)0x7fff001feebb = t205;
    *(uint8_t*)0x7fff001feeba = t206;
    *(uint8_t*)0x7fff001feeb9 = t207;
    *(uint64_t*)0x7fff001feeb8 = v7568;

    // 0x1811bdf06: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v7635;

    // 0x1811bdf39: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t208;
    *(uint8_t*)0x7fff001fef0e = t209;
    *(uint8_t*)0x7fff001fef0d = t210;
    *(uint8_t*)0x7fff001fef0c = t211;
    *(uint8_t*)0x7fff001fef0b = t212;
    *(uint8_t*)0x7fff001fef0a = t213;
    *(uint8_t*)0x7fff001fef09 = t214;
    *(uint64_t*)0x7fff001fef08 = v7687;

    // 0x1811bdfb3: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v7869;

    // 0x1811bdfbb: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v7861;

    // 0x1811be002: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7929;

    // 0x1811be00a: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7978;

    // 0x1811be012: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7970;

    // 0x1811be058: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8067;

    // 0x1803c1cdc: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x1c;
    *(uint64_t*)0x7fff001fee38 = 0x1803c1ce1;

    // 0x1803c1ce9: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x1c;
    *(uint64_t*)0x7fff001feff8 = 0x1803c1cee;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t215;
    *(uint8_t*)0x7fff001feff6 = t216;
    *(uint8_t*)0x7fff001feff5 = t217;
    *(uint8_t*)0x7fff001feff4 = t218;
    *(uint8_t*)0x7fff001feff3 = t219;
    *(uint8_t*)0x7fff001feff2 = t220;
    *(uint8_t*)0x7fff001feff1 = t221;
    *(uint64_t*)0x7fff001feff0 = v8346;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t222;
    *(uint8_t*)0x7fff001fefee = t223;
    *(uint8_t*)0x7fff001fefed = t224;
    *(uint8_t*)0x7fff001fefec = t225;
    *(uint8_t*)0x7fff001fefeb = t226;
    *(uint8_t*)0x7fff001fefea = t227;
    *(uint8_t*)0x7fff001fefe9 = t228;
    *(uint64_t*)0x7fff001fefe8 = v8350;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8360;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t229;
    *(uint8_t*)0x7fff001fefde = t230;
    *(uint8_t*)0x7fff001fefdd = t231;
    *(uint8_t*)0x7fff001fefdc = t232;
    *(uint8_t*)0x7fff001fefdb = t233;
    *(uint8_t*)0x7fff001fefda = t234;
    *(uint8_t*)0x7fff001fefd9 = t235;
    *(uint64_t*)0x7fff001fefd8 = v8366;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t236;
    *(uint8_t*)0x7fff001fefd6 = t237;
    *(uint8_t*)0x7fff001fefd5 = t238;
    *(uint8_t*)0x7fff001fefd4 = t239;
    *(uint8_t*)0x7fff001fefd3 = t240;
    *(uint8_t*)0x7fff001fefd2 = t241;
    *(uint8_t*)0x7fff001fefd1 = t242;
    *(uint64_t*)0x7fff001fefd0 = v8324;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t243;
    *(uint8_t*)0x7fff001fefce = t244;
    *(uint8_t*)0x7fff001fefcd = t245;
    *(uint8_t*)0x7fff001fefcc = t246;
    *(uint8_t*)0x7fff001fefcb = t247;
    *(uint8_t*)0x7fff001fefca = t248;
    *(uint8_t*)0x7fff001fefc9 = t249;
    *(uint64_t*)0x7fff001fefc8 = v8358;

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
    *(uint8_t*)0x0 = t250;
    *(uint8_t*)0x0 = t250;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t251;
    *(uint8_t*)0x0 = t251;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t252;
    *(uint8_t*)0x0 = t252;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t253;
    *(uint8_t*)0x0 = t253;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t254;
    *(uint8_t*)0x0 = t254;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t255;
    *(uint8_t*)0x0 = t255;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t256;
    *(uint8_t*)0x0 = t256;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t257;
    *(uint8_t*)0x0 = t257;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t258;
    *(uint8_t*)0x0 = t258;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t259;
    *(uint8_t*)0x0 = t259;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t260;
    *(uint8_t*)0x0 = t260;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t261;
    *(uint8_t*)0x0 = t261;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t262;
    *(uint8_t*)0x0 = t262;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t263;
    *(uint8_t*)0x0 = t263;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t264;
    *(uint8_t*)0x0 = t264;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t265;
    *(uint8_t*)0x0 = t265;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t266;
    *(uint8_t*)0x0 = t266;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t267;
    *(uint8_t*)0x0 = t267;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t268;
    *(uint8_t*)0x0 = t268;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t269;
    *(uint8_t*)0x0 = t269;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t270;
    *(uint8_t*)0x0 = t270;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t271;
    *(uint8_t*)0x0 = t271;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t272;
    *(uint8_t*)0x0 = t272;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t273;
    *(uint8_t*)0x0 = t273;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t274;
    *(uint8_t*)0x0 = t274;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t275;
    *(uint8_t*)0x0 = t275;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t276;
    *(uint8_t*)0x0 = t276;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t277;
    *(uint8_t*)0x0 = t277;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t278;
    *(uint8_t*)0x0 = t278;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t279;
    *(uint8_t*)0x0 = t279;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t280;
    *(uint8_t*)0x0 = t280;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t281;
    *(uint8_t*)0x0 = t281;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t282;
    *(uint8_t*)0x0 = t282;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t283;
    *(uint8_t*)0x0 = t283;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t284;
    *(uint8_t*)0x0 = t284;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t285;
    *(uint8_t*)0x0 = t285;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t286;
    *(uint8_t*)0x0 = t286;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t287;
    *(uint8_t*)0x0 = t287;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t288;
    *(uint8_t*)0x0 = t288;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t289;
    *(uint8_t*)0x0 = t289;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t290;
    *(uint8_t*)0x0 = t290;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t291;
    *(uint8_t*)0x0 = t291;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t292;
    *(uint8_t*)0x0 = t292;
```
