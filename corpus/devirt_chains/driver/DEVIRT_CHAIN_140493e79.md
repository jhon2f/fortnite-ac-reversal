# Devirtualized pseudocode — chain driver_140493e79

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140493e79` |
| seed | `0x96572b9d5bb6802a` |
| insns_emulated | `4000` |
| expected_insns | `1055` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x900d979bcce0fef3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1026 |
| raw mem_writes | 6915 |
| stmts after lifting | 2321 |
| constant-only writes before fold | 1505 |
| constant-only writes after fold  | 1505 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 775 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.09 |

## Final register state (meta.final_regs)

```
   rax = 0x900d979bcce0e8ab
   rcx = 0x56aa4cd9e637bc28
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x900d979bcce0fef5
```

## CSE common sub-expressions

```
    t1 = (v3197 - v3234)
    t2 = (v3245 + v3238)
    t3 = (v3261 + v3253)
    t4 = (v3519 + v3703)
    t5 = (v2794 - v3915)
    t6 = (v3840 + v3917)
    t7 = (v3933 + v3925)
    t8 = (v3962 + v3915)
    t9 = (v3581 - v3966)
   t10 = (v3954 + v3981)
   t11 = (v3999 + v3917)
   t12 = (v4006 - v3962)
   t13 = (v4044 + v4036)
   t14 = -(v6091)
   t15 = (v6101 + v6091)
   t16 = (v6113 - v6105)
   t17 = -(v6105)
   t18 = (v6944 - v6910)
   t19 = (v7218 + v7216)
   t20 = (v7337 & v7339)
   t21 = (v7327 & v7339)
   t22 = (v7362 >> 0x2a)
   t23 = zext<?>(v7373)
   t24 = zext<?>(v7389)
   t25 = zext<?>(v7413)
   t26 = (v7414 << 0x2a)
   t27 = (v7436 - v7429)
   t28 = (v7446 + v7429)
   t29 = (v7631 * v7633)
   t30 = (v7650 * v7646)
   t31 = (v7652 + v7635)
   t32 = (v7664 * v7633)
   t33 = (v7646 * v7629)
   t34 = (v7670 + v7666)
   t35 = -(v7316)
   t36 = -(v7748)
   t37 = (v7715 - v7748)
   t38 = (v8345 * v8343)
   t39 = (v8351 >> 0x20)
   t40 = (v8360 >> 0x3c)
   t41 = (v8353 >> (zext<64>(extract<7:0>(v8362)) & 0x3f))
   t42 = (v8369 ^ v8347)
   t43 = (v8376 * v8343)
   t44 = (v8383 ^ v8339)
   t45 = (v8407 * v8387)
   t46 = (v8413 ^ v8339)
   t47 = (v8415 ^ v8409)
   t48 = (v8387 * v8341)
   t49 = (v8433 - v8429)
   t50 = extract<63:56>(v2048)
   t51 = extract<55:48>(v2048)
   t52 = extract<47:40>(v2048)
   t53 = extract<39:32>(v2048)
   t54 = extract<31:24>(v2048)
   t55 = extract<23:16>(v2048)
   t56 = extract<15:8>(v2048)
   t57 = extract<63:56>(v2050)
   t58 = extract<55:48>(v2050)
   t59 = extract<47:40>(v2050)
   t60 = extract<39:32>(v2050)
   t61 = extract<31:24>(v2050)
   t62 = extract<23:16>(v2050)
   t63 = extract<15:8>(v2050)
   t64 = extract<63:56>(v2054)
   t65 = extract<55:48>(v2054)
   t66 = extract<47:40>(v2054)
   t67 = extract<39:32>(v2054)
   t68 = extract<31:24>(v2054)
   t69 = extract<23:16>(v2054)
   t70 = extract<15:8>(v2054)
   t71 = extract<63:56>(v2058)
   t72 = extract<55:48>(v2058)
   t73 = extract<47:40>(v2058)
   t74 = extract<39:32>(v2058)
   t75 = extract<31:24>(v2058)
   t76 = extract<23:16>(v2058)
   t77 = extract<15:8>(v2058)
   t78 = extract<63:56>(v2056)
   t79 = extract<55:48>(v2056)
   t80 = extract<47:40>(v2056)
   t81 = extract<39:32>(v2056)
   t82 = extract<31:24>(v2056)
   t83 = extract<23:16>(v2056)
   t84 = extract<15:8>(v2056)
   t85 = extract<63:56>(v2051)
   t86 = extract<55:48>(v2051)
   t87 = extract<47:40>(v2051)
   t88 = extract<39:32>(v2051)
   t89 = extract<31:24>(v2051)
   t90 = extract<23:16>(v2051)
   t91 = extract<15:8>(v2051)
   t92 = extract<63:56>(v2053)
   t93 = extract<55:48>(v2053)
   t94 = extract<47:40>(v2053)
   t95 = extract<39:32>(v2053)
   t96 = extract<31:24>(v2053)
   t97 = extract<23:16>(v2053)
   t98 = extract<15:8>(v2053)
   t99 = extract<63:56>(v2055)
  t100 = extract<55:48>(v2055)
  t101 = extract<47:40>(v2055)
  t102 = extract<39:32>(v2055)
  t103 = extract<31:24>(v2055)
  t104 = extract<23:16>(v2055)
  t105 = extract<15:8>(v2055)
  t106 = extract<63:56>(v2057)
  t107 = extract<55:48>(v2057)
  t108 = extract<47:40>(v2057)
  t109 = extract<39:32>(v2057)
  t110 = extract<31:24>(v2057)
  t111 = extract<23:16>(v2057)
  t112 = extract<15:8>(v2057)
  t113 = extract<63:56>(v2403)
  t114 = extract<55:48>(v2403)
  t115 = extract<47:40>(v2403)
  t116 = extract<39:32>(v2403)
  t117 = extract<31:24>(v2403)
  t118 = extract<23:16>(v2403)
  t119 = extract<15:8>(v2403)
  t120 = extract<63:56>(v2059)
  t121 = extract<55:48>(v2059)
  t122 = extract<47:40>(v2059)
  t123 = extract<39:32>(v2059)
  t124 = extract<31:24>(v2059)
  t125 = extract<23:16>(v2059)
  t126 = extract<15:8>(v2059)
  t127 = extract<63:56>(v2049)
  t128 = extract<55:48>(v2049)
  t129 = extract<47:40>(v2049)
  t130 = extract<39:32>(v2049)
  t131 = extract<31:24>(v2049)
  t132 = extract<23:16>(v2049)
  t133 = extract<15:8>(v2049)
  t134 = extract<63:56>(v3400)
  t135 = extract<55:48>(v3400)
  t136 = extract<47:40>(v3400)
  t137 = extract<39:32>(v3400)
  t138 = extract<31:24>(v3400)
  t139 = extract<23:16>(v3400)
  t140 = extract<15:8>(v3400)
  t141 = extract<63:56>(v3413)
  t142 = extract<55:48>(v3413)
  t143 = extract<47:40>(v3413)
  t144 = extract<39:32>(v3413)
  t145 = extract<31:24>(v3413)
  t146 = extract<23:16>(v3413)
  t147 = extract<15:8>(v3413)
  t148 = extract<63:56>(v3439)
  t149 = extract<55:48>(v3439)
  t150 = extract<47:40>(v3439)
  t151 = extract<39:32>(v3439)
  t152 = extract<31:24>(v3439)
  t153 = extract<23:16>(v3439)
  t154 = extract<15:8>(v3439)
  t155 = extract<63:56>(v3452)
  t156 = extract<55:48>(v3452)
  t157 = extract<47:40>(v3452)
  t158 = extract<39:32>(v3452)
  t159 = extract<31:24>(v3452)
  t160 = extract<23:16>(v3452)
  t161 = extract<15:8>(v3452)
  t162 = extract<63:56>(v3467)
  t163 = extract<55:48>(v3467)
  t164 = extract<47:40>(v3467)
  t165 = extract<39:32>(v3467)
  t166 = extract<31:24>(v3467)
  t167 = extract<23:16>(v3467)
  t168 = extract<15:8>(v3467)
  t169 = extract<63:56>(v3480)
  t170 = extract<55:48>(v3480)
  t171 = extract<47:40>(v3480)
  t172 = extract<39:32>(v3480)
  t173 = extract<31:24>(v3480)
  t174 = extract<23:16>(v3480)
  t175 = extract<15:8>(v3480)
  t176 = extract<63:56>(v3493)
  t177 = extract<55:48>(v3493)
  t178 = extract<47:40>(v3493)
  t179 = extract<39:32>(v3493)
  t180 = extract<31:24>(v3493)
  t181 = extract<23:16>(v3493)
  t182 = extract<15:8>(v3493)
  t183 = extract<63:56>(v3506)
  t184 = extract<55:48>(v3506)
  t185 = extract<47:40>(v3506)
  t186 = extract<39:32>(v3506)
  t187 = extract<31:24>(v3506)
  t188 = extract<23:16>(v3506)
  t189 = extract<15:8>(v3506)
  t190 = extract<63:56>(v3722)
  t191 = extract<55:48>(v3722)
  t192 = extract<47:40>(v3722)
  t193 = extract<39:32>(v3722)
  t194 = extract<31:24>(v3722)
  t195 = extract<23:16>(v3722)
  t196 = extract<15:8>(v3722)
  t197 = extract<63:56>(v6273)
  t198 = extract<55:48>(v6273)
  t199 = extract<47:40>(v6273)
  t200 = extract<39:32>(v6273)
  t201 = extract<31:24>(v6273)
  t202 = extract<23:16>(v6273)
  t203 = extract<15:8>(v6273)
  t204 = extract<63:56>(v7123)
  t205 = extract<55:48>(v7123)
  t206 = extract<47:40>(v7123)
  t207 = extract<39:32>(v7123)
  t208 = extract<31:24>(v7123)
  t209 = extract<23:16>(v7123)
  t210 = extract<15:8>(v7123)
  t211 = extract<63:56>(v7187)
  t212 = extract<55:48>(v7187)
  t213 = extract<47:40>(v7187)
  t214 = extract<39:32>(v7187)
  t215 = extract<31:24>(v7187)
  t216 = extract<23:16>(v7187)
  t217 = extract<15:8>(v7187)
  t218 = extract<31:0>(v7364)
  t219 = (v7348 - v7341)
  t220 = (extract<31:0>(v7364) + zext<?>(v7383))
  t221 = (v7389 - (v7373 + zext<?>(v7407)))
  t222 = extract<63:56>(v7450)
  t223 = extract<55:48>(v7450)
  t224 = extract<47:40>(v7450)
  t225 = extract<39:32>(v7450)
  t226 = extract<31:24>(v7450)
  t227 = extract<23:16>(v7450)
  t228 = extract<15:8>(v7450)
  t229 = extract<63:56>(v7686)
  t230 = extract<55:48>(v7686)
  t231 = extract<47:40>(v7686)
  t232 = extract<39:32>(v7686)
  t233 = extract<31:24>(v7686)
  t234 = extract<23:16>(v7686)
  t235 = extract<15:8>(v7686)
  t236 = extract<63:56>(v7729)
  t237 = extract<55:48>(v7729)
  t238 = extract<47:40>(v7729)
  t239 = extract<39:32>(v7729)
  t240 = extract<31:24>(v7729)
  t241 = extract<23:16>(v7729)
  t242 = extract<15:8>(v7729)
  t243 = extract<63:56>(v7792)
  t244 = extract<55:48>(v7792)
  t245 = extract<47:40>(v7792)
  t246 = extract<39:32>(v7792)
  t247 = extract<31:24>(v7792)
  t248 = extract<23:16>(v7792)
  t249 = extract<15:8>(v7792)
  t250 = extract<63:56>(v8215)
  t251 = extract<55:48>(v8215)
  t252 = extract<47:40>(v8215)
  t253 = extract<39:32>(v8215)
  t254 = extract<31:24>(v8215)
  t255 = extract<23:16>(v8215)
  t256 = extract<15:8>(v8215)
  t257 = extract<63:56>(v8255)
  t258 = extract<55:48>(v8255)
  t259 = extract<47:40>(v8255)
  t260 = extract<39:32>(v8255)
  t261 = extract<31:24>(v8255)
  t262 = extract<23:16>(v8255)
  t263 = extract<15:8>(v8255)
  t264 = extract<63:56>(v8253)
  t265 = extract<55:48>(v8253)
  t266 = extract<47:40>(v8253)
  t267 = extract<39:32>(v8253)
  t268 = extract<31:24>(v8253)
  t269 = extract<23:16>(v8253)
  t270 = extract<15:8>(v8253)
  t271 = extract<7:0>(v8435)
  t272 = (0x2 * extract<7:0>(v8435))
  t273 = (0x3 * extract<7:0>(v8435))
  t274 = (0x4 * extract<7:0>(v8435))
  t275 = (0x5 * extract<7:0>(v8435))
  t276 = (0x6 * extract<7:0>(v8435))
  t277 = (0x7 * extract<7:0>(v8435))
  t278 = (0x8 * extract<7:0>(v8435))
  t279 = (0x9 * extract<7:0>(v8435))
  t280 = (0xa * extract<7:0>(v8435))
  t281 = (0xb * extract<7:0>(v8435))
  t282 = (0xc * extract<7:0>(v8435))
  t283 = (0xd * extract<7:0>(v8435))
  t284 = (0xe * extract<7:0>(v8435))
  t285 = (0xf * extract<7:0>(v8435))
  t286 = (0x10 * extract<7:0>(v8435))
  t287 = (0x11 * extract<7:0>(v8435))
  t288 = (0x12 * extract<7:0>(v8435))
  t289 = (0x13 * extract<7:0>(v8435))
  t290 = (0x14 * extract<7:0>(v8435))
  t291 = (0x15 * extract<7:0>(v8435))
  t292 = (0x16 * extract<7:0>(v8435))
  t293 = (0x17 * extract<7:0>(v8435))
  t294 = (0x18 * extract<7:0>(v8435))
  t295 = (0x19 * extract<7:0>(v8435))
  t296 = (0x1a * extract<7:0>(v8435))
  t297 = (0x1b * extract<7:0>(v8435))
  t298 = (0x1c * extract<7:0>(v8435))
  t299 = (0x1d * extract<7:0>(v8435))
  t300 = (0x1e * extract<7:0>(v8435))
  t301 = (0x1f * extract<7:0>(v8435))
  t302 = (0x20 * extract<7:0>(v8435))
  t303 = (0x21 * extract<7:0>(v8435))
  t304 = (0x22 * extract<7:0>(v8435))
  t305 = (0x23 * extract<7:0>(v8435))
  t306 = (0x24 * extract<7:0>(v8435))
  t307 = (0x25 * extract<7:0>(v8435))
  t308 = (0x26 * extract<7:0>(v8435))
  t309 = (0x27 * extract<7:0>(v8435))
  t310 = (0x28 * extract<7:0>(v8435))
  t311 = (0x29 * extract<7:0>(v8435))
  t312 = (0x2a * extract<7:0>(v8435))
  t313 = (0x2b * extract<7:0>(v8435))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14185ea88: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14136cf32: mov rbp, rsp
    rbp = v2770;

    // 0x14136cf3c: mov rcx, r12
    rcx = v2673;

    // 0x14136cf3f: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14136cf47: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14136cf54: mov rsi, rdi
    rsi = v2796;

    // 0x14136cf61: mov rbx, rdi
    rbx = v2796;

    // 0x14136cf64: mov r15, rdi
    r15 = v2796;

    // 0x14136cf75: mov rdi, r8
    rdi = v2831;

    // 0x14136cf83: mov rax, r11
    rax = v2844;

    // 0x14136cf8a: add rax, rdx
    rax = v2809;

    // 0x14136cf97: mov r10, rax
    r10 = v2857;

    // 0x14136cf9d: add rax, rdi
    rax = v2837;

    // 0x14136cfa3: mov rdi, rax
    rdi = v2876;

    // 0x14136cfb0: mov r14, rax
    r14 = v2876;

    // 0x14136cfb6: add r14, r14
    r14 = v2897;

    // 0x14136cfb9: add rax, r9
    rax = v2893;

    // 0x14136cfbc: mov r9, rax
    r9 = v2912;

    // 0x14136cfbf: sub rax, r14
    rax = v2912;

    // 0x14136cfc2: mov r12, r15
    r12 = v2815;

    // 0x14136cfc9: mov r14, r15
    r14 = v2815;

    // 0x14136cffb: mov r14, rsi
    r14 = v2884;

    // 0x14136d011: mov r12, qword ptr [rcx + 0x198]
    r12 = v2731;

    // 0x14136d05b: mov r15, r14
    r15 = v3167;

    // 0x14136d070: mov rsi, rdx
    rsi = v3193;

    // 0x14136d073: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x14136d0b5: sub rax, r8
    rax = t1;

    // 0x14136d0b8: add rax, rdi
    rax = t2;

    // 0x14136d0c5: add rdi, rax
    rdi = t3;

    // 0x14136d0dd: mov rax, r13
    rax = v2794;

    // 0x14136d0e6: sub r9, rdi
    r9 = v3305;

    // 0x14136d0f9: mov r11, r8
    r11 = v3234;

    // 0x14136d10d: imul r11, rdx
    r11 = v3351;

    // 0x14136d118: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x14136d122: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x14136d12a: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x14136d13d: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x14136d148: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x14136d153: mov rbx, qword ptr [rcx + 0xc0]
    rbx = v2390;

    // 0x14136d15a: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x14136d168: mov rdx, qword ptr [rcx + 0xf8]
    rdx = v2053;

    // 0x14136d176: mov rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x14136d184: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x14136d192: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x14136d1a4: add rdi, r8
    rdi = v3234;

    // 0x14136d1c4: mov r10, rbx
    r10 = v3465;

    // 0x14136d1c7: mov r15, rbx
    r15 = v3465;

    // 0x14136d1f1: sub r10, rdi
    r10 = v3618;

    // 0x14136d201: add rdi, r8
    rdi = v3234;

    // 0x14136d23b: add rdx, rax
    rdx = t4;

    // 0x14136d29c: imul rsi, r9
    rsi = v3818;

    // 0x14136d2c0: mov r10, r8
    r10 = v3856;

    // 0x14136d2df: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3506;

    // 0x14136d2e6: sub r13, rdx
    r13 = t5;

    // 0x14136d2e9: add r11, r13
    r11 = t6;

    // 0x14136d2f6: add rbx, r11
    rbx = t7;

    // 0x14136d313: imul rbx, r9
    rbx = v3935;

    // 0x14136d317: lea r11, [rbx + rdx]
    r11 = t8;

    // 0x14136d31b: mov rdx, r15
    rdx = v3581;

    // 0x14136d325: sub r15, r11
    r15 = t9;

    // 0x14136d328: add r14, r15
    r14 = t10;

    // 0x14136d338: add r15, r13
    r15 = t11;

    // 0x14136d33b: sub r15, rbx
    r15 = t12;

    // 0x14136d33e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3216;

    // 0x14136d346: add r11, r14
    r11 = v3966;

    // 0x14136d349: sub r15, r14
    r15 = v4014;

    // 0x14136d356: add rcx, r15
    rcx = t13;

    // 0x14136d359: mov r14, qword ptr [rbp - 0x18]
    r14 = v3195;

    // 0x14136d372: imul rcx, qword ptr [rbp - 0x20]
    rcx = v4064;

    // 0x14136d392: sub r8, rcx
    r8 = v3899;

    // 0x14136d3a2: add rsi, rcx
    rsi = v3907;

    // 0x14136d3a9: add rsi, rax
    rsi = v4127;

    // 0x14136d3d1: sub rdx, r11
    rdx = v3968;

    // 0x14136d3e7: imul rcx, r9
    rcx = v4196;

    // 0x14136d3eb: mov rdi, r9
    rdi = v3788;

    // 0x14136d3fe: add rcx, r11
    rcx = v4221;

    // 0x14136d405: add rax, rcx
    rax = v4245;

    // 0x14136d419: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3426;

    // 0x14136d41d: mov r10, rdx
    r10 = v4278;

    // 0x14136d427: mov rcx, r10
    rcx = v4289;

    // 0x14136d42e: mov rax, r10
    rax = v4289;

    // 0x14136d442: mov rbx, rdx
    rbx = v4278;

    // 0x14136d44c: mov rcx, rbx
    rcx = v4329;

    // 0x14136d453: mov r9, rbx
    r9 = v4329;

    // 0x14136d485: mov r10, rdx
    r10 = v4278;

    // 0x14136d48f: mov rcx, r10
    rcx = v4408;

    // 0x14136d496: mov r11, r10
    r11 = v4408;

    // 0x14136d4c1: mov r11, rdx
    r11 = v4278;

    // 0x14136d4c4: mov rsi, rdx
    rsi = v4278;

    // 0x14136d4ce: mov rcx, r11
    rcx = v4477;

    // 0x14136d4d5: mov rbx, r11
    rbx = v4477;

    // 0x14136d508: mov r11, rdx
    r11 = v4278;

    // 0x14136d512: mov rcx, r11
    rcx = v4560;

    // 0x14136d519: mov rbx, r11
    rbx = v4560;

    // 0x14136d549: mov rbx, rsi
    rbx = v4468;

    // 0x14136d553: mov rcx, rbx
    rcx = v4637;

    // 0x14136d55a: mov r10, rbx
    r10 = v4637;

    // 0x14136d578: mov r13, r12
    r13 = v3042;

    // 0x14136d596: sub r15, r8
    r15 = v4734;

    // 0x14136d599: imul r15, rax
    r15 = v4736;

    // 0x14136d5c3: mov r11, rsi
    r11 = v4468;

    // 0x14136d5cd: mov rcx, r11
    rcx = v4795;

    // 0x14136d5d4: mov rbx, r11
    rbx = v4795;

    // 0x14136d60b: mov rbx, rsi
    rbx = v4468;

    // 0x14136d615: mov rcx, rbx
    rcx = v4882;

    // 0x14136d61c: mov r14, rbx
    r14 = v4882;

    // 0x14136d654: mov rdx, rax
    rdx = v4979;

    // 0x14136d661: mov r9, rsi
    r9 = v4468;

    // 0x14136d66b: mov rcx, r9
    rcx = v4994;

    // 0x14136d672: mov r11, r9
    r11 = v4994;

    // 0x14136d693: add r15, r8
    r15 = v4744;

    // 0x14136d696: mov rax, r11
    rax = v5052;

    // 0x14136d6ad: add r12, r15
    r12 = v5070;

    // 0x14136d6ba: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3557;

    // 0x14136d6be: mov rdi, rdx
    rdi = v5112;

    // 0x14136d6c1: xor rdi, r8
    rdi = v5110;

    // 0x14136d6c8: mov rcx, rdi
    rcx = v5123;

    // 0x14136d6cf: mov rax, rdi
    rax = v5123;

    // 0x14136d6e6: mov r11, rdx
    r11 = v5112;

    // 0x14136d6e9: xor r11, r9
    r11 = v5159;

    // 0x14136d6f0: mov rcx, r11
    rcx = v5170;

    // 0x14136d6f7: mov rdi, r11
    rdi = v5170;

    // 0x14136d719: mov r9, rdx
    r9 = v5112;

    // 0x14136d71c: xor r9, r8
    r9 = v5221;

    // 0x14136d723: mov rcx, r9
    rcx = v5232;

    // 0x14136d72a: mov r11, r9
    r11 = v5232;

    // 0x14136d769: mov r14, r13
    r14 = v4699;

    // 0x14136d770: mov r10, qword ptr [rbp - 0x10]
    r10 = v3216;

    // 0x14136d78f: mov rax, rcx
    rax = v5263;

    // 0x14136d7a2: mov r8, rdx
    r8 = v5112;

    // 0x14136d7a5: xor r8, rax
    r8 = v5381;

    // 0x14136d7ac: mov rcx, r8
    rcx = v5392;

    // 0x14136d7b3: mov r9, r8
    r9 = v5392;

    // 0x14136d7e3: mov r9, rax
    r9 = v5473;

    // 0x14136d7f0: mov r8, rdx
    r8 = v5112;

    // 0x14136d7f3: xor r8, rsi
    r8 = v5477;

    // 0x14136d7fa: mov rcx, r8
    rcx = v5488;

    // 0x14136d801: mov rax, r8
    rax = v5488;

    // 0x14136d811: mov rbx, r9
    rbx = v5519;

    // 0x14136d825: sub rax, r13
    rax = v5557;

    // 0x14136d832: mov r10, qword ptr [rbp - 0x58]
    r10 = v3660;

    // 0x14136d836: mov r9, r10
    r9 = v5575;

    // 0x14136d839: xor r9, r8
    r9 = v5573;

    // 0x14136d840: mov rcx, r9
    rcx = v5586;

    // 0x14136d847: mov rdi, r9
    rdi = v5586;

    // 0x14136d86f: mov r9, r10
    r9 = v5575;

    // 0x14136d872: xor r9, r8
    r9 = v5636;

    // 0x14136d879: mov rcx, r9
    rcx = v5647;

    // 0x14136d880: mov rax, r9
    rax = v5647;

    // 0x14136d8ab: mov r9, r10
    r9 = v5575;

    // 0x14136d8ae: xor r9, rdi
    r9 = v5703;

    // 0x14136d8b5: mov rcx, r9
    rcx = v5714;

    // 0x14136d8bc: mov r11, r9
    r11 = v5714;

    // 0x14136d8e4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3195;

    // 0x14136d8ef: add r14, r12
    r14 = v5102;

    // 0x14136d91a: mov r9, r10
    r9 = v5575;

    // 0x14136d91d: xor r9, r8
    r9 = v5831;

    // 0x14136d924: mov rcx, r9
    rcx = v5842;

    // 0x14136d92b: mov r11, r9
    r11 = v5842;

    // 0x14136d95e: mov r9, r10
    r9 = v5575;

    // 0x14136d961: xor r9, r8
    r9 = v5915;

    // 0x14136d968: mov rcx, r9
    rcx = v5926;

    // 0x14136d96f: mov r11, r9
    r11 = v5926;

    // 0x14136d98f: mov rax, r11
    rax = v5975;

    // 0x14136d995: sub rax, r13
    rax = v5995;

    // 0x14136d998: sub rax, r15
    rax = v6003;

    // 0x14136d99b: sub rax, rdi
    rax = v6011;

    // 0x14136d9b2: add r14, rdi
    r14 = v6037;

    // 0x14136d9b9: mov rsi, rdx
    rsi = v5957;

    // 0x14136d9c0: add r14, rcx
    r14 = v6045;

    // 0x14136d9ca: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4060;

    // 0x14136d9ce: mov rax, qword ptr [rbp - 0x70]
    rax = v3452;

    // 0x14136d9d2: sub rdi, rax
    rdi = t14;

    // 0x14136d9d5: imul rdi, qword ptr [rbp - 0x68]
    rdi = v6093;

    // 0x14136d9da: add rdi, rax
    rdi = t15;

    // 0x14136d9dd: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3400;

    // 0x14136d9e1: sub rdx, rdi
    rdx = t16;

    // 0x14136d9e4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4699;

    // 0x14136d9f1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5023;

    // 0x14136d9f9: sub r10, rdi
    r10 = t17;

    // 0x14136d9fc: add rdi, rcx
    rdi = v6105;

    // 0x14136d9ff: sub r10, rcx
    r10 = v6153;

    // 0x14136da02: sub rdx, rcx
    rdx = v6115;

    // 0x14136da05: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5519;

    // 0x14136da09: or rcx, qword ptr [rbp - 0x60]
    rcx = v5353;

    // 0x14136da15: add rdi, r10
    rdi = v6161;

    // 0x14136da18: mov rcx, rdx
    rcx = v6177;

    // 0x14136da1b: sub rcx, r10
    rcx = v6217;

    // 0x14136da1e: or rsi, qword ptr [rbp - 0x10]
    rsi = v5805;

    // 0x14136da2a: mov r8, rcx
    r8 = v6245;

    // 0x14136da2d: mov r13, qword ptr [rbp - 0x80]
    r13 = v2815;

    // 0x14136da31: mov rsi, r13
    rsi = v6251;

    // 0x14136da42: mov rax, rsi
    rax = v6255;

    // 0x14136da48: mov rcx, rax
    rcx = v6266;

    // 0x14136da4b: add r8, rdi
    r8 = v6209;

    // 0x14136da64: mov rdx, r13
    rdx = v6251;

    // 0x14136da7e: mov r14, rax
    r14 = v6334;

    // 0x14136da81: mov r9, rdx
    r9 = v6335;

    // 0x14136da87: add r14, rcx
    r14 = v6271;

    // 0x14136dab4: mov rsi, r14
    rsi = v6351;

    // 0x14136dac1: mov rcx, r14
    rcx = v6351;

    // 0x14136dae9: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4076;

    // 0x14136daf0: mov r8, qword ptr [rbp - 0x28]
    r8 = v3426;

    // 0x14136db0e: mov rax, r14
    rax = v6351;

    // 0x14136db2b: mov r8, r14
    r8 = v6351;

    // 0x14136db4f: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4139;

    // 0x14136db56: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4257;

    // 0x14136db9f: mov rsi, r14
    rsi = v6351;

    // 0x14136dbef: btr rdi, 0x3f
    rdi = v6762;

    // 0x14136dbf4: or rdi, rax
    rdi = v6908;

    // 0x14136dbf7: mov rax, qword ptr [rbp - 0x90]
    rax = v3758;

    // 0x14136dc0b: or rsi, qword ptr [rbp - 0x20]
    rsi = v5023;

    // 0x14136dc0f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3413;

    // 0x14136dc16: sub rcx, rdi
    rcx = t18;

    // 0x14136dc19: mov rax, rcx
    rax = v6946;

    // 0x14136dc1c: mov r8, rcx
    r8 = v6946;

    // 0x14136dc23: mov r14, qword ptr [rbp - 0x58]
    r14 = v3660;

    // 0x14136dc27: mov rdx, r14
    rdx = v6962;

    // 0x14136dc2a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3426;

    // 0x14136dc31: mov r13, qword ptr [rbp - 0x48]
    r13 = v6227;

    // 0x14136dc39: add rdx, rcx
    rdx = v6966;

    // 0x14136dc3f: sub rcx, rax
    rcx = v6990;

    // 0x14136dc42: sub r8, rax
    r8 = v6956;

    // 0x14136dc45: add rax, rdi
    rax = v6910;

    // 0x14136dc48: mov r11, qword ptr [rbp - 0x30]
    r11 = v6187;

    // 0x14136dc50: add rax, rcx
    rax = v7014;

    // 0x14136dc53: sub r8, rcx
    r8 = v7006;

    // 0x14136dc5a: add r8, rax
    r8 = v7028;

    // 0x14136dc5d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5455;

    // 0x14136dc6b: mov rax, qword ptr [rbp - 0x130]
    rax = v3439;

    // 0x14136dc72: mov r9, qword ptr [rbp - 0x118]
    r9 = v3521;

    // 0x14136dc79: sub rax, r9
    rax = v7065;

    // 0x14136dc93: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6070;

    // 0x14136dca6: mov r12, qword ptr [rbp - 0x100]
    r12 = v2792;

    // 0x14136dcb1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6273;

    // 0x14136dcd0: or r8, r13
    r8 = v7174;

    // 0x14136dcd3: imul rax, r8
    rax = v7069;

    // 0x14136dcd7: add rax, r9
    rax = v7183;

    // 0x14136dcf0: mov r15, qword ptr [rbp - 0x120]
    r15 = v3703;

    // 0x14136dcf7: mov rax, qword ptr [rbp - 0x70]
    rax = v3452;

    // 0x14136dcfb: add rax, r15
    rax = t19;

    // 0x14136dcfe: mov r9, r11
    r9 = v7022;

    // 0x14136dd01: or r9, rsi
    r9 = v6937;

    // 0x14136dd08: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3557;

    // 0x14136dd0c: lea r10, [r15 + rcx]
    r10 = v7216;

    // 0x14136dd10: sub r10, r9
    r10 = v7243;

    // 0x14136dd18: sub rax, r9
    rax = v7220;

    // 0x14136dd1b: sub rax, r10
    rax = v7257;

    // 0x14136dd1e: add r9, rdx
    r9 = v7208;

    // 0x14136dd21: add r9, r10
    r9 = v7273;

    // 0x14136dd29: add r9, rax
    r9 = v7281;

    // 0x14136dd34: mov rax, r14
    rax = v6962;

    // 0x14136dd37: mov r9, r14
    r9 = v6962;

    // 0x14136dd3a: mov r13, qword ptr [rbp - 0x138]
    r13 = v3493;

    // 0x14136dd41: or r9, r13
    r9 = v7316;

    // 0x14136dd44: lea r10, [r14 + r13]
    r10 = v7316;

    // 0x14136dd48: mov r11, r10
    r11 = v7325;

    // 0x14136dd4e: mov r9, r13
    r9 = v7316;

    // 0x14136dd5b: and r9, rcx
    r9 = t20;

    // 0x14136dd5e: and r11, rcx
    r11 = t21;

    // 0x14136dd65: mov rbx, r13
    rbx = v7316;

    // 0x14136dd68: shr rbx, 0x2a
    rbx = t22;

    // 0x14136dd6f: or r14d, ebx
    r14 = t23;

    // 0x14136dd75: adc eax, ebx
    rax = t24;

    // 0x14136dd7d: sbb eax, r14d
    rax = t25;

    // 0x14136dd80: shl rax, 0x2a
    rax = t26;

    // 0x14136dd84: or rax, r10
    rax = v7422;

    // 0x14136dd87: mov r9, qword ptr [rbp - 0x140]
    r9 = v3467;

    // 0x14136dd8e: sub r9, rax
    r9 = t27;

    // 0x14136dd91: imul r9, r8
    r9 = v7438;

    // 0x14136dd95: add r9, rax
    r9 = t28;

    // 0x14136dda0: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2815;

    // 0x14136dda4: sub rdi, rcx
    rdi = v6910;

    // 0x14136dda7: mov rax, qword ptr [rbp - 0x68]
    rax = v4716;

    // 0x14136ddab: imul rdi, rax
    rdi = v7471;

    // 0x14136ddc0: mov r11, qword ptr [rbp - 0x20]
    r11 = v5023;

    // 0x14136ddc8: lea r9, [rdi + rcx]
    r9 = v7481;

    // 0x14136ddcc: add r9, r8
    r9 = v7505;

    // 0x14136ddcf: add r8, rdi
    r8 = v7481;

    // 0x14136ddd2: mov r10, qword ptr [rbp - 0x150]
    r10 = v3174;

    // 0x14136dddc: sub r10, rcx
    r10 = v7525;

    // 0x14136ddf0: mov r8, r10
    r8 = v7533;

    // 0x14136ddf3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6187;

    // 0x14136ddfb: add r9, r8
    r9 = v7507;

    // 0x14136ddfe: sub rdi, r8
    rdi = v7547;

    // 0x14136de01: mov r14, qword ptr [rbp - 0x48]
    r14 = v6227;

    // 0x14136de09: add rdi, r9
    rdi = v7563;

    // 0x14136de14: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4771;

    // 0x14136de22: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v4858;

    // 0x14136de2c: or rbx, qword ptr [rbp - 0x90]
    rbx = v7615;

    // 0x14136de41: mov r10, qword ptr [rbp - 0x158]
    r10 = v3480;

    // 0x14136de48: imul r8, r10
    r8 = t29;

    // 0x14136de4c: or rbx, rcx
    rbx = v7622;

    // 0x14136de4f: imul rbx, r10
    rbx = v7633;

    // 0x14136de5d: imul r9, rbx
    r9 = t30;

    // 0x14136de61: add r9, r8
    r9 = t31;

    // 0x14136de6e: imul r8, r10
    r8 = t32;

    // 0x14136de72: imul rbx, rdi
    rbx = t33;

    // 0x14136de76: add rbx, r8
    rbx = t34;

    // 0x14136de7d: add rbx, r9
    rbx = v7656;

    // 0x14136de88: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4060;

    // 0x14136de8c: add r15, rdi
    r15 = v7216;

    // 0x14136de8f: mov r8, r13
    r8 = v7316;

    // 0x14136de92: sub rdi, r13
    rdi = t35;

    // 0x14136de99: add rdi, r13
    rdi = v7316;

    // 0x14136dea4: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3506;

    // 0x14136deab: mov r9, qword ptr [rbp - 0x38]
    r9 = v3557;

    // 0x14136deaf: sub r9, rdi
    r9 = t36;

    // 0x14136deb6: sub r8, rdi
    r8 = t37;

    // 0x14136deb9: add rdi, r9
    rdi = v7748;

    // 0x14136debc: sub r8, r9
    r8 = v7764;

    // 0x14136dec3: add r8, rdi
    r8 = v7772;

    // 0x14136dece: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3722;

    // 0x14136ded9: mov r8, r15
    r8 = v7707;

    // 0x14136dedc: sub r8, rsi
    r8 = v7817;

    // 0x14136dee3: sub rdi, rsi
    rdi = v7811;

    // 0x14136dee6: sub rdi, r8
    rdi = v7831;

    // 0x14136deed: add rsi, rdx
    rsi = v7208;

    // 0x14136def0: add rsi, r8
    rsi = v7851;

    // 0x14136def3: add rsi, rdi
    rsi = v7859;

    // 0x14136df08: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5052;

    // 0x14136df12: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5805;

    // 0x14136df1a: add rdx, rsi
    rdx = v7888;

    // 0x14136df1d: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5975;

    // 0x14136df48: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5957;

    // 0x14136df50: add rdi, rsi
    rdi = v7942;

    // 0x14136df65: mov r8, qword ptr [rbp - 0x108]
    r8 = v4666;

    // 0x14136df7a: add rsi, rdx
    rsi = v7983;

    // 0x14136df7d: imul rsi, rax
    rsi = v7985;

    // 0x14136df96: sub rdx, rdi
    rdx = v7997;

    // 0x14136dfb9: sub rdx, r9
    rdx = v8013;

    // 0x14136dfc4: sub rdx, r10
    rdx = v8041;

    // 0x14136dfd8: sub rdx, r11
    rdx = v8061;

    // 0x14136dfe2: add r8, qword ptr [rbp - 0x148]
    r8 = v3581;

    // 0x14136dfec: add r8, rdi
    r8 = v8111;

    // 0x14136dfef: add r8, r9
    r8 = v8119;

    // 0x14136dff2: add r8, r10
    r8 = v8127;

    // 0x14136dff5: add r8, r11
    r8 = v8135;

    // 0x14136dff8: add r8, rdx
    r8 = v8143;

    // 0x14136e013: pop rbp
    rbp = v2057;

    // 0x14041e9b3: mov rsp, r12
    rsp = v7110;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7123;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7048;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6982;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7187;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7293;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7450;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7585;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7686;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7729;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7792;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7867;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v8259;

    // 0x14001603c: mov rax, rcx
    rax = v8203;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v8203;

    // 0x140016056: imul r10, r9
    r10 = t38;

    // 0x14001605a: mov rbx, r10
    rbx = v8347;

    // 0x14001605d: shr rbx, 0x20
    rbx = t39;

    // 0x140016061: mov rcx, r10
    rcx = v8347;

    // 0x140016064: shr rcx, 0x3c
    rcx = t40;

    // 0x140016068: shr rbx, cl
    rbx = t41;

    // 0x14001606b: xor rbx, r10
    rbx = t42;

    // 0x14001606e: imul rbx, r9
    rbx = t43;

    // 0x140016072: xor rbx, rax
    rbx = t44;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t45;

    // 0x140016099: xor rdi, rax
    rdi = t46;

    // 0x14001609c: xor rdi, rcx
    rdi = t47;

    // 0x14001609f: imul rbx, rdx
    rbx = t48;

    // 0x1400160aa: sub rax, rbx
    rax = t49;

    // 0x1400160ad: mov rcx, rdi
    rcx = v8422;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t50;
    *(uint8_t*)0x7fff001fee4e = t51;
    *(uint8_t*)0x7fff001fee4d = t52;
    *(uint8_t*)0x7fff001fee4c = t53;
    *(uint8_t*)0x7fff001fee4b = t54;
    *(uint8_t*)0x7fff001fee4a = t55;
    *(uint8_t*)0x7fff001fee49 = t56;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t57;
    *(uint8_t*)0x7fff001fee76 = t58;
    *(uint8_t*)0x7fff001fee75 = t59;
    *(uint8_t*)0x7fff001fee74 = t60;
    *(uint8_t*)0x7fff001fee73 = t61;
    *(uint8_t*)0x7fff001fee72 = t62;
    *(uint8_t*)0x7fff001fee71 = t63;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t64;
    *(uint8_t*)0x7fff001fee96 = t65;
    *(uint8_t*)0x7fff001fee95 = t66;
    *(uint8_t*)0x7fff001fee94 = t67;
    *(uint8_t*)0x7fff001fee93 = t68;
    *(uint8_t*)0x7fff001fee92 = t69;
    *(uint8_t*)0x7fff001fee91 = t70;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t71;
    *(uint8_t*)0x7fff001feece = t72;
    *(uint8_t*)0x7fff001feecd = t73;
    *(uint8_t*)0x7fff001feecc = t74;
    *(uint8_t*)0x7fff001feecb = t75;
    *(uint8_t*)0x7fff001feeca = t76;
    *(uint8_t*)0x7fff001feec9 = t77;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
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

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t78;
    *(uint8_t*)0x7fff001fee26 = t79;
    *(uint8_t*)0x7fff001fee25 = t80;
    *(uint8_t*)0x7fff001fee24 = t81;
    *(uint8_t*)0x7fff001fee23 = t82;
    *(uint8_t*)0x7fff001fee22 = t83;
    *(uint8_t*)0x7fff001fee21 = t84;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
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

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t85;
    *(uint8_t*)0x7fff001fef2e = t86;
    *(uint8_t*)0x7fff001fef2d = t87;
    *(uint8_t*)0x7fff001fef2c = t88;
    *(uint8_t*)0x7fff001fef2b = t89;
    *(uint8_t*)0x7fff001fef2a = t90;
    *(uint8_t*)0x7fff001fef29 = t91;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t92;
    *(uint8_t*)0x7fff001fef3e = t93;
    *(uint8_t*)0x7fff001fef3d = t94;
    *(uint8_t*)0x7fff001fef3c = t95;
    *(uint8_t*)0x7fff001fef3b = t96;
    *(uint8_t*)0x7fff001fef3a = t97;
    *(uint8_t*)0x7fff001fef39 = t98;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t99;
    *(uint8_t*)0x7fff001fef46 = t100;
    *(uint8_t*)0x7fff001fef45 = t101;
    *(uint8_t*)0x7fff001fef44 = t102;
    *(uint8_t*)0x7fff001fef43 = t103;
    *(uint8_t*)0x7fff001fef42 = t104;
    *(uint8_t*)0x7fff001fef41 = t105;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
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

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t106;
    *(uint8_t*)0x7fff001fef66 = t107;
    *(uint8_t*)0x7fff001fef65 = t108;
    *(uint8_t*)0x7fff001fef64 = t109;
    *(uint8_t*)0x7fff001fef63 = t110;
    *(uint8_t*)0x7fff001fef62 = t111;
    *(uint8_t*)0x7fff001fef61 = t112;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t113;
    *(uint8_t*)0x7fff001fef96 = t114;
    *(uint8_t*)0x7fff001fef95 = t115;
    *(uint8_t*)0x7fff001fef94 = t116;
    *(uint8_t*)0x7fff001fef93 = t117;
    *(uint8_t*)0x7fff001fef92 = t118;
    *(uint8_t*)0x7fff001fef91 = t119;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t120;
    *(uint8_t*)0x7fff001fef9e = t121;
    *(uint8_t*)0x7fff001fef9d = t122;
    *(uint8_t*)0x7fff001fef9c = t123;
    *(uint8_t*)0x7fff001fef9b = t124;
    *(uint8_t*)0x7fff001fef9a = t125;
    *(uint8_t*)0x7fff001fef99 = t126;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t127;
    *(uint8_t*)0x7fff001fefb6 = t128;
    *(uint8_t*)0x7fff001fefb5 = t129;
    *(uint8_t*)0x7fff001fefb4 = t130;
    *(uint8_t*)0x7fff001fefb3 = t131;
    *(uint8_t*)0x7fff001fefb2 = t132;
    *(uint8_t*)0x7fff001fefb1 = t133;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140493e90: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14185ea99: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14185eaaa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14136cf31: push rbp
    *(uint8_t*)0x7fff001fee37 = t106;
    *(uint8_t*)0x7fff001fee36 = t107;
    *(uint8_t*)0x7fff001fee35 = t108;
    *(uint8_t*)0x7fff001fee34 = t109;
    *(uint8_t*)0x7fff001fee33 = t110;
    *(uint8_t*)0x7fff001fee32 = t111;
    *(uint8_t*)0x7fff001fee31 = t112;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14136cfc5: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2815;

    // 0x14136d00b: cmp rdx, r10
    *(bytes<0>*)<sym> = v2809;

    // 0x14136d018: cmp rsi, r10
    *(bytes<0>*)<sym> = v2884;

    // 0x14136d02b: cmp rax, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x14136d044: cmp r9, rdi
    *(bytes<0>*)<sym> = v2980;

    // 0x14136d06a: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc7c1ba0401a406ea;

    // 0x14136d087: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xfa7a80d874cba50c;

    // 0x14136d098: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xfa7a80d874cba50b;

    // 0x14136d09e: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14136d0cc: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3216;

    // 0x14136d0fc: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0xad;
    *(uint8_t*)0x7fff001fece6 = 0xb2;
    *(uint8_t*)0x7fff001fece5 = 0x35;
    *(uint8_t*)0x7fff001fece4 = 0xed;
    *(uint8_t*)0x7fff001fece3 = 0x1a;
    *(uint8_t*)0x7fff001fece2 = 0x76;
    *(uint8_t*)0x7fff001fece1 = 0x57;
    *(uint64_t*)0x7fff001fece0 = v3174;

    // 0x14136d109: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3359;

    // 0x14136d111: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x14136d11b: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x2a;
    *(uint8_t*)0x7fff001fed9e = 0xa1;
    *(uint8_t*)0x7fff001fed9d = 0x4c;
    *(uint8_t*)0x7fff001fed9c = 0x30;
    *(uint8_t*)0x7fff001fed9b = 0x51;
    *(uint8_t*)0x7fff001fed9a = 0x8f;
    *(uint8_t*)0x7fff001fed99 = 0xb4;
    *(uint64_t*)0x7fff001fed98 = v3387;

    // 0x14136d126: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t134;
    *(uint8_t*)0x7fff001fedf6 = t135;
    *(uint8_t*)0x7fff001fedf5 = t136;
    *(uint8_t*)0x7fff001fedf4 = t137;
    *(uint8_t*)0x7fff001fedf3 = t138;
    *(uint8_t*)0x7fff001fedf2 = t139;
    *(uint8_t*)0x7fff001fedf1 = t140;
    *(uint64_t*)0x7fff001fedf0 = v3400;

    // 0x14136d12e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t141;
    *(uint8_t*)0x7fff001fed26 = t142;
    *(uint8_t*)0x7fff001fed25 = t143;
    *(uint8_t*)0x7fff001fed24 = t144;
    *(uint8_t*)0x7fff001fed23 = t145;
    *(uint8_t*)0x7fff001fed22 = t146;
    *(uint8_t*)0x7fff001fed21 = t147;
    *(uint64_t*)0x7fff001fed20 = v3413;

    // 0x14136d139: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3426;

    // 0x14136d141: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t148;
    *(uint8_t*)0x7fff001fed06 = t149;
    *(uint8_t*)0x7fff001fed05 = t150;
    *(uint8_t*)0x7fff001fed04 = t151;
    *(uint8_t*)0x7fff001fed03 = t152;
    *(uint8_t*)0x7fff001fed02 = t153;
    *(uint8_t*)0x7fff001fed01 = t154;
    *(uint64_t*)0x7fff001fed00 = v3439;

    // 0x14136d14f: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t155;
    *(uint8_t*)0x7fff001fedc6 = t156;
    *(uint8_t*)0x7fff001fedc5 = t157;
    *(uint8_t*)0x7fff001fedc4 = t158;
    *(uint8_t*)0x7fff001fedc3 = t159;
    *(uint8_t*)0x7fff001fedc2 = t160;
    *(uint8_t*)0x7fff001fedc1 = t161;
    *(uint64_t*)0x7fff001fedc0 = v3452;

    // 0x14136d161: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t162;
    *(uint8_t*)0x7fff001fecf6 = t163;
    *(uint8_t*)0x7fff001fecf5 = t164;
    *(uint8_t*)0x7fff001fecf4 = t165;
    *(uint8_t*)0x7fff001fecf3 = t166;
    *(uint8_t*)0x7fff001fecf2 = t167;
    *(uint8_t*)0x7fff001fecf1 = t168;
    *(uint64_t*)0x7fff001fecf0 = v3467;

    // 0x14136d16f: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t169;
    *(uint8_t*)0x7fff001fecde = t170;
    *(uint8_t*)0x7fff001fecdd = t171;
    *(uint8_t*)0x7fff001fecdc = t172;
    *(uint8_t*)0x7fff001fecdb = t173;
    *(uint8_t*)0x7fff001fecda = t174;
    *(uint8_t*)0x7fff001fecd9 = t175;
    *(uint64_t*)0x7fff001fecd8 = v3480;

    // 0x14136d17d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t176;
    *(uint8_t*)0x7fff001fecfe = t177;
    *(uint8_t*)0x7fff001fecfd = t178;
    *(uint8_t*)0x7fff001fecfc = t179;
    *(uint8_t*)0x7fff001fecfb = t180;
    *(uint8_t*)0x7fff001fecfa = t181;
    *(uint8_t*)0x7fff001fecf9 = t182;
    *(uint64_t*)0x7fff001fecf8 = v3493;

    // 0x14136d18b: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t183;
    *(uint8_t*)0x7fff001fedae = t184;
    *(uint8_t*)0x7fff001fedad = t185;
    *(uint8_t*)0x7fff001fedac = t186;
    *(uint8_t*)0x7fff001fedab = t187;
    *(uint8_t*)0x7fff001fedaa = t188;
    *(uint8_t*)0x7fff001feda9 = t189;
    *(uint64_t*)0x7fff001feda8 = v3506;

    // 0x14136d19d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3521;

    // 0x14136d1ab: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3195;

    // 0x14136d1b3: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3557;

    // 0x14136d20c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3660;

    // 0x14136d220: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xb2;
    *(uint8_t*)0x7fff001fed0e = 0x9;
    *(uint8_t*)0x7fff001fed0d = 0xda;
    *(uint8_t*)0x7fff001fed0c = 0x9d;
    *(uint8_t*)0x7fff001fed0b = 0x58;
    *(uint8_t*)0x7fff001fed0a = 0x8a;
    *(uint8_t*)0x7fff001fed09 = 0xf1;
    *(uint64_t*)0x7fff001fed08 = v3682;

    // 0x14136d234: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0xff;
    *(uint8_t*)0x7fff001fed15 = 0x80;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0xe0;
    *(uint8_t*)0x7fff001fed11 = 0xf;
    *(uint64_t*)0x7fff001fed10 = v3703;

    // 0x14136d23e: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t190;
    *(uint8_t*)0x7fff001fecd6 = t191;
    *(uint8_t*)0x7fff001fecd5 = t192;
    *(uint8_t*)0x7fff001fecd4 = t193;
    *(uint8_t*)0x7fff001fecd3 = t194;
    *(uint8_t*)0x7fff001fecd2 = t195;
    *(uint8_t*)0x7fff001fecd1 = t196;
    *(uint64_t*)0x7fff001fecd0 = v3722;

    // 0x14136d251: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4f4c34704a4373d;

    // 0x14136d257: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3758;

    // 0x14136d26b: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4f4c34704a4373e;

    // 0x14136d31e: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v3581;

    // 0x14136d37a: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x82;
    *(uint8_t*)0x7fff001fed66 = 0x18;
    *(uint8_t*)0x7fff001fed65 = 0x70;
    *(uint8_t*)0x7fff001fed64 = 0xb0;
    *(uint8_t*)0x7fff001fed63 = 0x3d;
    *(uint8_t*)0x7fff001fed62 = 0x34;
    *(uint8_t*)0x7fff001fed61 = 0x4d;
    *(uint64_t*)0x7fff001fed60 = v4076;

    // 0x14136d3ac: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x70;
    *(uint8_t*)0x7fff001fed5e = 0xfb;
    *(uint8_t*)0x7fff001fed5d = 0xb0;
    *(uint8_t*)0x7fff001fed5c = 0x3d;
    *(uint8_t*)0x7fff001fed5b = 0xf8;
    *(uint8_t*)0x7fff001fed5a = 0x8c;
    *(uint8_t*)0x7fff001fed59 = 0x1;
    *(uint64_t*)0x7fff001fed58 = v4139;

    // 0x14136d3cd: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4060;

    // 0x14136d408: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x1;
    *(uint8_t*)0x7fff001fed69 = 0x60;
    *(uint64_t*)0x7fff001fed68 = v4257;

    // 0x14136d539: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x66312d7847611395;

    // 0x14136d566: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4666;

    // 0x14136d580: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x8;

    // 0x14136d588: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4716;

    // 0x14136d5b2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4771;

    // 0x14136d5fa: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4858;

    // 0x14136d642: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4945;

    // 0x14136d67e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5023;

    // 0x14136d68c: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x26;
    *(uint8_t*)0x7fff001fed3e = 0xd1;
    *(uint8_t*)0x7fff001fed3d = 0x8e;
    *(uint8_t*)0x7fff001fed3c = 0xe8;
    *(uint8_t*)0x7fff001fed3b = 0x82;
    *(uint8_t*)0x7fff001fed3a = 0xb7;
    *(uint8_t*)0x7fff001fed39 = 0x5b;
    *(uint64_t*)0x7fff001fed38 = v5052;

    // 0x14136d741: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xb0;
    *(uint8_t*)0x7fff001fed86 = 0x3a;
    *(uint8_t*)0x7fff001fed85 = 0x6;
    *(uint8_t*)0x7fff001fed84 = 0xc4;
    *(uint8_t*)0x7fff001fed83 = 0xad;
    *(uint8_t*)0x7fff001fed82 = 0xda;
    *(uint8_t*)0x7fff001fed81 = 0xc8;
    *(uint64_t*)0x7fff001fed80 = v5263;

    // 0x14136d75f: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x30;
    *(uint8_t*)0x7fff001fed7e = 0x3;
    *(uint8_t*)0x7fff001fed7d = 0xfd;
    *(uint8_t*)0x7fff001fed7c = 0x96;
    *(uint8_t*)0x7fff001fed7b = 0x9f;
    *(uint8_t*)0x7fff001fed7a = 0x2;
    *(uint8_t*)0x7fff001fed79 = 0xa9;
    *(uint64_t*)0x7fff001fed78 = v5301;

    // 0x14136d76c: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v4699;

    // 0x14136d787: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5353;

    // 0x14136d7d9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x98;
    *(uint8_t*)0x7fff001fed8e = 0x6c;
    *(uint8_t*)0x7fff001fed8d = 0x5c;
    *(uint8_t*)0x7fff001fed8c = 0xc;
    *(uint8_t*)0x7fff001fed8b = 0x75;
    *(uint8_t*)0x7fff001fed8a = 0xa4;
    *(uint8_t*)0x7fff001fed89 = 0x71;
    *(uint64_t*)0x7fff001fed88 = v5455;

    // 0x14136d814: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5519;

    // 0x14136d902: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5805;

    // 0x14136d94e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf849606f090fb36;

    // 0x14136d988: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0xb9;
    *(uint8_t*)0x7fff001fed76 = 0xb3;
    *(uint8_t*)0x7fff001fed75 = 0xa0;
    *(uint8_t*)0x7fff001fed74 = 0xc4;
    *(uint8_t*)0x7fff001fed73 = 0x5a;
    *(uint8_t*)0x7fff001fed72 = 0x93;
    *(uint8_t*)0x7fff001fed71 = 0x97;
    *(uint64_t*)0x7fff001fed70 = v5975;

    // 0x14136d9bc: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5957;

    // 0x14136d9c3: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0xa2;
    *(uint8_t*)0x7fff001fed96 = 0x54;
    *(uint8_t*)0x7fff001fed95 = 0x19;
    *(uint8_t*)0x7fff001fed94 = 0x81;
    *(uint8_t*)0x7fff001fed93 = 0xb0;
    *(uint8_t*)0x7fff001fed92 = 0x67;
    *(uint8_t*)0x7fff001fed91 = 0xea;
    *(uint64_t*)0x7fff001fed90 = v6070;

    // 0x14136da0d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6187;

    // 0x14136da22: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6227;

    // 0x14136da4e: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t197;
    *(uint8_t*)0x7fff001fedf6 = t198;
    *(uint8_t*)0x7fff001fedf5 = t199;
    *(uint8_t*)0x7fff001fedf4 = t200;
    *(uint8_t*)0x7fff001fedf3 = t201;
    *(uint8_t*)0x7fff001fedf2 = t202;
    *(uint8_t*)0x7fff001fedf1 = t203;
    *(uint64_t*)0x7fff001fedf0 = v6273;

    // 0x14136dad1: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14136dad7: cmp edi, edx
    *(bytes<0>*)<sym> = 0xfe44c;

    // 0x14136daf4: mov qword ptr [rdx + rdi], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v6514;

    // 0x14136db3f: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14136db5d: mov qword ptr [rdx + r15], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6650;

    // 0x14136db68: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14136db79: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x5af97;

    // 0x14136dbbf: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xffe3a7af;

    // 0x14136dbc7: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14136dbd8: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14136dca2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x38;
    *(uint8_t*)0x7fff001fee0e = 0xfb;
    *(uint8_t*)0x7fff001fee0d = 0x22;
    *(uint8_t*)0x7fff001fee0c = 0x43;
    *(uint8_t*)0x7fff001fee0b = 0xff;
    *(uint8_t*)0x7fff001fee0a = 0x75;
    *(uint8_t*)0x7fff001fee09 = 0x76;
    *(uint64_t*)0x7fff001fee08 = v7097;

    // 0x14136dcad: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x38;
    *(uint8_t*)0x7fff001fee46 = 0xfb;
    *(uint8_t*)0x7fff001fee45 = 0x22;
    *(uint8_t*)0x7fff001fee44 = 0x43;
    *(uint8_t*)0x7fff001fee43 = 0xff;
    *(uint8_t*)0x7fff001fee42 = 0x75;
    *(uint8_t*)0x7fff001fee41 = 0x76;
    *(uint64_t*)0x7fff001fee40 = v7097;

    // 0x14136dcb5: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t204;
    *(uint8_t*)0x7fff001fee4e = t205;
    *(uint8_t*)0x7fff001fee4d = t206;
    *(uint8_t*)0x7fff001fee4c = t207;
    *(uint8_t*)0x7fff001fee4b = t208;
    *(uint8_t*)0x7fff001fee4a = t209;
    *(uint8_t*)0x7fff001fee49 = t210;
    *(uint64_t*)0x7fff001fee48 = v7123;

    // 0x14136dcba: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = 0x71;
    *(uint8_t*)0x7fff001fee76 = 0x61;
    *(uint8_t*)0x7fff001fee75 = 0x44;
    *(uint8_t*)0x7fff001fee74 = 0xb5;
    *(uint8_t*)0x7fff001fee73 = 0xf2;
    *(uint8_t*)0x7fff001fee72 = 0xef;
    *(uint8_t*)0x7fff001fee71 = 0xe4;
    *(uint64_t*)0x7fff001fee70 = v7048;

    // 0x14136dcbf: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6982;

    // 0x14136dcda: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t211;
    *(uint8_t*)0x7fff001fee96 = t212;
    *(uint8_t*)0x7fff001fee95 = t213;
    *(uint8_t*)0x7fff001fee94 = t214;
    *(uint8_t*)0x7fff001fee93 = t215;
    *(uint8_t*)0x7fff001fee92 = t216;
    *(uint8_t*)0x7fff001fee91 = t217;
    *(uint64_t*)0x7fff001fee90 = v7187;

    // 0x14136dd2c: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x7f;
    *(uint8_t*)0x7fff001feecc = 0xff;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x1f;
    *(uint8_t*)0x7fff001feec9 = 0xf0;
    *(uint64_t*)0x7fff001feec8 = v7293;

    // 0x14136dd6f: or r14d, ebx
    *(bytes<0>*)<sym> = t218;

    // 0x14136dd72: cmp r11, r9
    *(bytes<0>*)<sym> = t219;

    // 0x14136dd75: adc eax, ebx
    *(bytes<0>*)<sym> = t220;

    // 0x14136dd7a: cmp r11, r10
    *(bytes<0>*)<sym> = v7348;

    // 0x14136dd7d: sbb eax, r14d
    *(bytes<0>*)<sym> = t221;

    // 0x14136dd98: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t222;
    *(uint8_t*)0x7fff001fef2e = t223;
    *(uint8_t*)0x7fff001fef2d = t224;
    *(uint8_t*)0x7fff001fef2c = t225;
    *(uint8_t*)0x7fff001fef2b = t226;
    *(uint8_t*)0x7fff001fef2a = t227;
    *(uint8_t*)0x7fff001fef29 = t228;
    *(uint64_t*)0x7fff001fef28 = v7450;

    // 0x14136de0c: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x71;
    *(uint8_t*)0x7fff001fef36 = 0x61;
    *(uint8_t*)0x7fff001fef35 = 0x44;
    *(uint8_t*)0x7fff001fef34 = 0xb5;
    *(uint8_t*)0x7fff001fef33 = 0xf2;
    *(uint8_t*)0x7fff001fef32 = 0xef;
    *(uint8_t*)0x7fff001fef31 = 0xe4;
    *(uint64_t*)0x7fff001fef30 = v7585;

    // 0x14136de80: mov qword ptr [r12 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t229;
    *(uint8_t*)0x7fff001fef3e = t230;
    *(uint8_t*)0x7fff001fef3d = t231;
    *(uint8_t*)0x7fff001fef3c = t232;
    *(uint8_t*)0x7fff001fef3b = t233;
    *(uint8_t*)0x7fff001fef3a = t234;
    *(uint8_t*)0x7fff001fef39 = t235;
    *(uint64_t*)0x7fff001fef38 = v7686;

    // 0x14136de9c: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t236;
    *(uint8_t*)0x7fff001fef46 = t237;
    *(uint8_t*)0x7fff001fef45 = t238;
    *(uint8_t*)0x7fff001fef44 = t239;
    *(uint8_t*)0x7fff001fef43 = t240;
    *(uint8_t*)0x7fff001fef42 = t241;
    *(uint8_t*)0x7fff001fef41 = t242;
    *(uint64_t*)0x7fff001fef40 = v7729;

    // 0x14136dec6: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t243;
    *(uint8_t*)0x7fff001fef9e = t244;
    *(uint8_t*)0x7fff001fef9d = t245;
    *(uint8_t*)0x7fff001fef9c = t246;
    *(uint8_t*)0x7fff001fef9b = t247;
    *(uint8_t*)0x7fff001fef9a = t248;
    *(uint8_t*)0x7fff001fef99 = t249;
    *(uint64_t*)0x7fff001fef98 = v7792;

    // 0x14136def6: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v7867;

    // 0x14136df53: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v7956;

    // 0x14041e9b6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x14041e9bb;

    // 0x14041e9c3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xe9;
    *(uint64_t*)0x7fff001feff8 = 0x14041e9c7;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t250;
    *(uint8_t*)0x7fff001feff6 = t251;
    *(uint8_t*)0x7fff001feff5 = t252;
    *(uint8_t*)0x7fff001feff4 = t253;
    *(uint8_t*)0x7fff001feff3 = t254;
    *(uint8_t*)0x7fff001feff2 = t255;
    *(uint8_t*)0x7fff001feff1 = t256;
    *(uint64_t*)0x7fff001feff0 = v8215;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x7f;
    *(uint8_t*)0x7fff001fefec = 0xff;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x1f;
    *(uint8_t*)0x7fff001fefe9 = 0xf0;
    *(uint64_t*)0x7fff001fefe8 = v8223;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t257;
    *(uint8_t*)0x7fff001fefe6 = t258;
    *(uint8_t*)0x7fff001fefe5 = t259;
    *(uint8_t*)0x7fff001fefe4 = t260;
    *(uint8_t*)0x7fff001fefe3 = t261;
    *(uint8_t*)0x7fff001fefe2 = t262;
    *(uint8_t*)0x7fff001fefe1 = t263;
    *(uint64_t*)0x7fff001fefe0 = v8255;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t264;
    *(uint8_t*)0x7fff001fefde = t265;
    *(uint8_t*)0x7fff001fefdd = t266;
    *(uint8_t*)0x7fff001fefdc = t267;
    *(uint8_t*)0x7fff001fefdb = t268;
    *(uint8_t*)0x7fff001fefda = t269;
    *(uint8_t*)0x7fff001fefd9 = t270;
    *(uint64_t*)0x7fff001fefd8 = v8253;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff067 = 0x71;
    *(uint8_t*)0x7fff001ff066 = 0x61;
    *(uint8_t*)0x7fff001ff065 = 0x44;
    *(uint8_t*)0x7fff001ff064 = 0xb5;
    *(uint8_t*)0x7fff001ff063 = 0xf2;
    *(uint8_t*)0x7fff001ff062 = 0xef;
    *(uint8_t*)0x7fff001ff061 = 0xe4;
    *(uint64_t*)0x7fff001ff060 = v8209;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x900d979bcce0e8ab: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t271;
    *(uint8_t*)0x900d979bcce0e8ab = t271;

    // 0x900d979bcce0e8ad: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t272;
    *(uint8_t*)0x900d979bcce0e8ab = t272;

    // 0x900d979bcce0e8af: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t273;
    *(uint8_t*)0x900d979bcce0e8ab = t273;

    // 0x900d979bcce0e8b1: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t274;
    *(uint8_t*)0x900d979bcce0e8ab = t274;

    // 0x900d979bcce0e8b3: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t275;
    *(uint8_t*)0x900d979bcce0e8ab = t275;

    // 0x900d979bcce0e8b5: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t276;
    *(uint8_t*)0x900d979bcce0e8ab = t276;

    // 0x900d979bcce0e8b7: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t277;
    *(uint8_t*)0x900d979bcce0e8ab = t277;

    // 0x900d979bcce0e8b9: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t278;
    *(uint8_t*)0x900d979bcce0e8ab = t278;

    // 0x900d979bcce0e8bb: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t279;
    *(uint8_t*)0x900d979bcce0e8ab = t279;

    // 0x900d979bcce0e8bd: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t280;
    *(uint8_t*)0x900d979bcce0e8ab = t280;

    // 0x900d979bcce0e8bf: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t281;
    *(uint8_t*)0x900d979bcce0e8ab = t281;

    // 0x900d979bcce0e8c1: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t282;
    *(uint8_t*)0x900d979bcce0e8ab = t282;

    // 0x900d979bcce0e8c3: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t283;
    *(uint8_t*)0x900d979bcce0e8ab = t283;

    // 0x900d979bcce0e8c5: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t284;
    *(uint8_t*)0x900d979bcce0e8ab = t284;

    // 0x900d979bcce0e8c7: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t285;
    *(uint8_t*)0x900d979bcce0e8ab = t285;

    // 0x900d979bcce0e8c9: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t286;
    *(uint8_t*)0x900d979bcce0e8ab = t286;

    // 0x900d979bcce0e8cb: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t287;
    *(uint8_t*)0x900d979bcce0e8ab = t287;

    // 0x900d979bcce0e8cd: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t288;
    *(uint8_t*)0x900d979bcce0e8ab = t288;

    // 0x900d979bcce0e8cf: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t289;
    *(uint8_t*)0x900d979bcce0e8ab = t289;

    // 0x900d979bcce0e8d1: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t290;
    *(uint8_t*)0x900d979bcce0e8ab = t290;

    // 0x900d979bcce0e8d3: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t291;
    *(uint8_t*)0x900d979bcce0e8ab = t291;

    // 0x900d979bcce0e8d5: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t292;
    *(uint8_t*)0x900d979bcce0e8ab = t292;

    // 0x900d979bcce0e8d7: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t293;
    *(uint8_t*)0x900d979bcce0e8ab = t293;

    // 0x900d979bcce0e8d9: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t294;
    *(uint8_t*)0x900d979bcce0e8ab = t294;

    // 0x900d979bcce0e8db: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t295;
    *(uint8_t*)0x900d979bcce0e8ab = t295;

    // 0x900d979bcce0e8dd: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t296;
    *(uint8_t*)0x900d979bcce0e8ab = t296;

    // 0x900d979bcce0e8df: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t297;
    *(uint8_t*)0x900d979bcce0e8ab = t297;

    // 0x900d979bcce0e8e1: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t298;
    *(uint8_t*)0x900d979bcce0e8ab = t298;

    // 0x900d979bcce0e8e3: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t299;
    *(uint8_t*)0x900d979bcce0e8ab = t299;

    // 0x900d979bcce0e8e5: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t300;
    *(uint8_t*)0x900d979bcce0e8ab = t300;

    // 0x900d979bcce0e8e7: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t301;
    *(uint8_t*)0x900d979bcce0e8ab = t301;

    // 0x900d979bcce0e8e9: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t302;
    *(uint8_t*)0x900d979bcce0e8ab = t302;

    // 0x900d979bcce0e8eb: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t303;
    *(uint8_t*)0x900d979bcce0e8ab = t303;

    // 0x900d979bcce0e8ed: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t304;
    *(uint8_t*)0x900d979bcce0e8ab = t304;

    // 0x900d979bcce0e8ef: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t305;
    *(uint8_t*)0x900d979bcce0e8ab = t305;

    // 0x900d979bcce0e8f1: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t306;
    *(uint8_t*)0x900d979bcce0e8ab = t306;

    // 0x900d979bcce0e8f3: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t307;
    *(uint8_t*)0x900d979bcce0e8ab = t307;

    // 0x900d979bcce0e8f5: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t308;
    *(uint8_t*)0x900d979bcce0e8ab = t308;

    // 0x900d979bcce0e8f7: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t309;
    *(uint8_t*)0x900d979bcce0e8ab = t309;

    // 0x900d979bcce0e8f9: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t310;
    *(uint8_t*)0x900d979bcce0e8ab = t310;

    // 0x900d979bcce0e8fb: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t311;
    *(uint8_t*)0x900d979bcce0e8ab = t311;

    // 0x900d979bcce0e8fd: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t312;
    *(uint8_t*)0x900d979bcce0e8ab = t312;

    // 0x900d979bcce0e8ff: add byte ptr [rax], al
    *(uint8_t*)0x900d979bcce0e8ab = t313;
    *(uint8_t*)0x900d979bcce0e8ab = t313;
```
