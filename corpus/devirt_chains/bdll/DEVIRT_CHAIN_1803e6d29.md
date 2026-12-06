# Devirtualized pseudocode — chain bdll_1803e6d29

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e6d29` |
| seed | `0x2c38f74ed218e02c` |
| insns_emulated | `4000` |
| expected_insns | `1880` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd28a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1778 |
| raw mem_writes | 5726 |
| stmts after lifting | 3568 |
| constant-only writes before fold | 2516 |
| constant-only writes after fold  | 2516 |
| byte-stores coalesced | 178 |
| stmts killed by DCE | 1560 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.76 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd28c
```

## CSE common sub-expressions

```
    t1 = (v7669 + v7841)
    t2 = (v7851 - v7843)
    t3 = (v7818 + v7853)
    t4 = (v7861 + v7837)
    t5 = (v7951 + v7919)
    t6 = (v7959 - v7890)
    t7 = (v7853 + v8079)
    t8 = (v8119 - v7890)
    t9 = (v7890 + v7843)
   t10 = (v8361 - v7841)
   t11 = (v8363 - v8354)
   t12 = (v8344 + v8371)
   t13 = (v8395 + v8387)
   t14 = (v8402 - v8389)
   t15 = (v8418 + v8410)
   t16 = (v8430 + v8387)
   t17 = (v8437 - v8389)
   t18 = (v8467 + v8459)
   t19 = (v8354 + v7841)
   t20 = (v8477 + v8389)
   t21 = (v10912 - v10910)
   t22 = (v10938 + v10910)
   t23 = (v11048 - v11007)
   t24 = (v11068 + v11066)
   t25 = (v11191 & 0xffffffffffff0000)
   t26 = (v11200 | v11193)
   t27 = (v11189 - v11202)
   t28 = (v11247 + v11202)
   t29 = (v12414 * v12412)
   t30 = (v12420 >> 0x20)
   t31 = (v12429 >> 0x3c)
   t32 = (v12422 >> (zext<64>(extract<7:0>(v12431)) & 0x3f))
   t33 = (v12438 ^ v12416)
   t34 = (v12445 * v12412)
   t35 = (v12452 ^ v12410)
   t36 = (v12463 * v12456)
   t37 = -(v12465)
   t38 = (v12481 * v12456)
   t39 = -(v12483)
   t40 = (v12499 * v12456)
   t41 = -(v12501)
   t42 = (v12517 * v12456)
   t43 = -(v12519)
   t44 = (v12535 * v12456)
   t45 = (v12541 ^ v12410)
   t46 = (v12543 ^ v12537)
   t47 = (v12557 * v12456)
   t48 = (v12563 - v12559)
   t49 = extract<63:56>(v2059)
   t50 = extract<55:48>(v2059)
   t51 = extract<47:40>(v2059)
   t52 = extract<39:32>(v2059)
   t53 = extract<31:24>(v2059)
   t54 = extract<23:16>(v2059)
   t55 = extract<15:8>(v2059)
   t56 = extract<63:56>(v2050)
   t57 = extract<55:48>(v2050)
   t58 = extract<47:40>(v2050)
   t59 = extract<39:32>(v2050)
   t60 = extract<31:24>(v2050)
   t61 = extract<23:16>(v2050)
   t62 = extract<15:8>(v2050)
   t63 = extract<63:56>(v2056)
   t64 = extract<55:48>(v2056)
   t65 = extract<47:40>(v2056)
   t66 = extract<39:32>(v2056)
   t67 = extract<31:24>(v2056)
   t68 = extract<23:16>(v2056)
   t69 = extract<15:8>(v2056)
   t70 = extract<63:56>(v2048)
   t71 = extract<55:48>(v2048)
   t72 = extract<47:40>(v2048)
   t73 = extract<39:32>(v2048)
   t74 = extract<31:24>(v2048)
   t75 = extract<23:16>(v2048)
   t76 = extract<15:8>(v2048)
   t77 = extract<63:56>(v2049)
   t78 = extract<55:48>(v2049)
   t79 = extract<47:40>(v2049)
   t80 = extract<39:32>(v2049)
   t81 = extract<31:24>(v2049)
   t82 = extract<23:16>(v2049)
   t83 = extract<15:8>(v2049)
   t84 = extract<63:56>(v2055)
   t85 = extract<55:48>(v2055)
   t86 = extract<47:40>(v2055)
   t87 = extract<39:32>(v2055)
   t88 = extract<31:24>(v2055)
   t89 = extract<23:16>(v2055)
   t90 = extract<15:8>(v2055)
   t91 = extract<63:56>(v2054)
   t92 = extract<55:48>(v2054)
   t93 = extract<47:40>(v2054)
   t94 = extract<39:32>(v2054)
   t95 = extract<31:24>(v2054)
   t96 = extract<23:16>(v2054)
   t97 = extract<15:8>(v2054)
   t98 = extract<63:56>(v2051)
   t99 = extract<55:48>(v2051)
  t100 = extract<47:40>(v2051)
  t101 = extract<39:32>(v2051)
  t102 = extract<31:24>(v2051)
  t103 = extract<23:16>(v2051)
  t104 = extract<15:8>(v2051)
  t105 = extract<63:56>(v2247)
  t106 = extract<55:48>(v2247)
  t107 = extract<47:40>(v2247)
  t108 = extract<39:32>(v2247)
  t109 = extract<31:24>(v2247)
  t110 = extract<23:16>(v2247)
  t111 = extract<15:8>(v2247)
  t112 = extract<63:56>(v2058)
  t113 = extract<55:48>(v2058)
  t114 = extract<47:40>(v2058)
  t115 = extract<39:32>(v2058)
  t116 = extract<31:24>(v2058)
  t117 = extract<23:16>(v2058)
  t118 = extract<15:8>(v2058)
  t119 = extract<63:56>(v2053)
  t120 = extract<55:48>(v2053)
  t121 = extract<47:40>(v2053)
  t122 = extract<39:32>(v2053)
  t123 = extract<31:24>(v2053)
  t124 = extract<23:16>(v2053)
  t125 = extract<15:8>(v2053)
  t126 = extract<63:56>(v2057)
  t127 = extract<55:48>(v2057)
  t128 = extract<47:40>(v2057)
  t129 = extract<39:32>(v2057)
  t130 = extract<31:24>(v2057)
  t131 = extract<23:16>(v2057)
  t132 = extract<15:8>(v2057)
  t133 = extract<63:56>(v4672)
  t134 = extract<55:48>(v4672)
  t135 = extract<47:40>(v4672)
  t136 = extract<39:32>(v4672)
  t137 = extract<31:24>(v4672)
  t138 = extract<23:16>(v4672)
  t139 = extract<15:8>(v4672)
  t140 = extract<63:56>(v4685)
  t141 = extract<55:48>(v4685)
  t142 = extract<47:40>(v4685)
  t143 = extract<39:32>(v4685)
  t144 = extract<31:24>(v4685)
  t145 = extract<23:16>(v4685)
  t146 = extract<15:8>(v4685)
  t147 = extract<63:56>(v4698)
  t148 = extract<55:48>(v4698)
  t149 = extract<47:40>(v4698)
  t150 = extract<39:32>(v4698)
  t151 = extract<31:24>(v4698)
  t152 = extract<23:16>(v4698)
  t153 = extract<15:8>(v4698)
  t154 = extract<63:56>(v4711)
  t155 = extract<55:48>(v4711)
  t156 = extract<47:40>(v4711)
  t157 = extract<39:32>(v4711)
  t158 = extract<31:24>(v4711)
  t159 = extract<23:16>(v4711)
  t160 = extract<15:8>(v4711)
  t161 = extract<63:56>(v4737)
  t162 = extract<55:48>(v4737)
  t163 = extract<47:40>(v4737)
  t164 = extract<39:32>(v4737)
  t165 = extract<31:24>(v4737)
  t166 = extract<23:16>(v4737)
  t167 = extract<15:8>(v4737)
  t168 = extract<63:56>(v4638)
  t169 = extract<55:48>(v4638)
  t170 = extract<47:40>(v4638)
  t171 = extract<39:32>(v4638)
  t172 = extract<31:24>(v4638)
  t173 = extract<23:16>(v4638)
  t174 = extract<15:8>(v4638)
  t175 = extract<63:56>(v8505)
  t176 = extract<55:48>(v8505)
  t177 = extract<47:40>(v8505)
  t178 = extract<39:32>(v8505)
  t179 = extract<31:24>(v8505)
  t180 = extract<23:16>(v8505)
  t181 = extract<15:8>(v8505)
  t182 = extract<63:56>(v10942)
  t183 = extract<55:48>(v10942)
  t184 = extract<47:40>(v10942)
  t185 = extract<39:32>(v10942)
  t186 = extract<31:24>(v10942)
  t187 = extract<23:16>(v10942)
  t188 = extract<15:8>(v10942)
  t189 = extract<63:56>(v11251)
  t190 = extract<55:48>(v11251)
  t191 = extract<47:40>(v11251)
  t192 = extract<39:32>(v11251)
  t193 = extract<31:24>(v11251)
  t194 = extract<23:16>(v11251)
  t195 = extract<15:8>(v11251)
  t196 = extract<63:56>(v12272)
  t197 = extract<55:48>(v12272)
  t198 = extract<47:40>(v12272)
  t199 = extract<39:32>(v12272)
  t200 = extract<31:24>(v12272)
  t201 = extract<23:16>(v12272)
  t202 = extract<15:8>(v12272)
  t203 = extract<63:56>(v12276)
  t204 = extract<55:48>(v12276)
  t205 = extract<47:40>(v12276)
  t206 = extract<39:32>(v12276)
  t207 = extract<31:24>(v12276)
  t208 = extract<23:16>(v12276)
  t209 = extract<15:8>(v12276)
  t210 = extract<63:56>(v12292)
  t211 = extract<55:48>(v12292)
  t212 = extract<47:40>(v12292)
  t213 = extract<39:32>(v12292)
  t214 = extract<31:24>(v12292)
  t215 = extract<23:16>(v12292)
  t216 = extract<15:8>(v12292)
  t217 = extract<63:56>(v12250)
  t218 = extract<55:48>(v12250)
  t219 = extract<47:40>(v12250)
  t220 = extract<39:32>(v12250)
  t221 = extract<31:24>(v12250)
  t222 = extract<23:16>(v12250)
  t223 = extract<15:8>(v12250)
  t224 = extract<63:56>(v12284)
  t225 = extract<55:48>(v12284)
  t226 = extract<47:40>(v12284)
  t227 = extract<39:32>(v12284)
  t228 = extract<31:24>(v12284)
  t229 = extract<23:16>(v12284)
  t230 = extract<15:8>(v12284)
  t231 = extract<7:0>(v12559)
  t232 = (0x2 * extract<7:0>(v12559))
  t233 = (0x3 * extract<7:0>(v12559))
  t234 = (0x4 * extract<7:0>(v12559))
  t235 = (0x5 * extract<7:0>(v12559))
  t236 = (0x6 * extract<7:0>(v12559))
  t237 = (0x7 * extract<7:0>(v12559))
  t238 = (0x8 * extract<7:0>(v12559))
  t239 = (0x9 * extract<7:0>(v12559))
  t240 = (0xa * extract<7:0>(v12559))
  t241 = (0xb * extract<7:0>(v12559))
  t242 = (0xc * extract<7:0>(v12559))
  t243 = (0xd * extract<7:0>(v12559))
  t244 = (0xe * extract<7:0>(v12559))
  t245 = (0xf * extract<7:0>(v12559))
  t246 = (0x10 * extract<7:0>(v12559))
  t247 = (0x11 * extract<7:0>(v12559))
  t248 = (0x12 * extract<7:0>(v12559))
  t249 = (0x13 * extract<7:0>(v12559))
  t250 = (0x14 * extract<7:0>(v12559))
  t251 = (0x15 * extract<7:0>(v12559))
  t252 = (0x16 * extract<7:0>(v12559))
  t253 = (0x17 * extract<7:0>(v12559))
  t254 = (0x18 * extract<7:0>(v12559))
  t255 = (0x19 * extract<7:0>(v12559))
  t256 = (0x1a * extract<7:0>(v12559))
  t257 = (0x1b * extract<7:0>(v12559))
  t258 = (0x1c * extract<7:0>(v12559))
  t259 = (0x1d * extract<7:0>(v12559))
  t260 = (0x1e * extract<7:0>(v12559))
  t261 = (0x1f * extract<7:0>(v12559))
  t262 = (0x20 * extract<7:0>(v12559))
  t263 = (0x21 * extract<7:0>(v12559))
  t264 = (0x22 * extract<7:0>(v12559))
  t265 = (0x23 * extract<7:0>(v12559))
  t266 = (0x24 * extract<7:0>(v12559))
  t267 = (0x25 * extract<7:0>(v12559))
  t268 = (0x26 * extract<7:0>(v12559))
  t269 = (0x27 * extract<7:0>(v12559))
  t270 = (0x28 * extract<7:0>(v12559))
  t271 = (0x29 * extract<7:0>(v12559))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809af86c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18074d211: mov rbp, rsp
    rbp = v2770;

    // 0x18074d21b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18074d223: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x18074d255: mov rax, rcx
    rax = v2792;

    // 0x18074d27d: mov rax, rcx
    rax = v2792;

    // 0x18074d280: mov rsi, rcx
    rsi = v2792;

    // 0x18074d29a: mov rcx, r8
    rcx = v2885;

    // 0x18074d2b4: or rdx, rcx
    rdx = v2940;

    // 0x18074d2b7: mov rcx, rsi
    rcx = v2894;

    // 0x18074d2ea: or rdx, rax
    rdx = v3055;

    // 0x18074d2f0: mov r8, rsi
    r8 = v2894;

    // 0x18074d314: mov r14, rsi
    r14 = v2894;

    // 0x18074d317: xor r14, rbx
    r14 = v3122;

    // 0x18074d31e: mov rax, r14
    rax = v3133;

    // 0x18074d330: mov r11, r14
    r11 = v3133;

    // 0x18074d33e: btr rdx, 0x3f
    rdx = v3062;

    // 0x18074d343: or rdx, rdi
    rdx = v3184;

    // 0x18074d357: mov r14, rsi
    r14 = v2894;

    // 0x18074d35a: xor r14, rbx
    r14 = v3204;

    // 0x18074d361: mov rax, r14
    rax = v3215;

    // 0x18074d368: mov rdi, r14
    rdi = v3215;

    // 0x18074d397: mov rbx, rsi
    rbx = v2894;

    // 0x18074d39a: xor rbx, r11
    rbx = v3275;

    // 0x18074d3a1: mov rax, rbx
    rax = v3286;

    // 0x18074d3af: mov r12, rbx
    r12 = v3286;

    // 0x18074d3d8: mov r11, rdx
    r11 = v3186;

    // 0x18074d3db: sub r11, rsi
    r11 = v3361;

    // 0x18074d3e0: or rax, r14
    rax = v3268;

    // 0x18074d3f4: mov r12, rsi
    r12 = v2894;

    // 0x18074d3f7: xor r12, r14
    r12 = v3398;

    // 0x18074d3fe: mov rax, r12
    rax = v3409;

    // 0x18074d405: mov r13, r12
    r13 = v3409;

    // 0x18074d449: imul rbx, rax
    rbx = v3504;

    // 0x18074d450: imul rbx, qword ptr [rbp - 0x18]
    rbx = v3516;

    // 0x18074d47d: mov rdx, r10
    rdx = v2794;

    // 0x18074d495: mov r10, rsi
    r10 = v2894;

    // 0x18074d498: mov rax, rsi
    rax = v2894;

    // 0x18074d4a5: mov r14, rsi
    r14 = v2894;

    // 0x18074d4cd: mov r11, rsi
    r11 = v2894;

    // 0x18074d4d0: xor r11, r9
    r11 = v3677;

    // 0x18074d4d7: mov rax, r11
    rax = v3688;

    // 0x18074d4ee: mov r12, r11
    r12 = v3688;

    // 0x18074d4fc: or r14, r13
    r14 = v3647;

    // 0x18074d509: mov rax, rsi
    rax = v2894;

    // 0x18074d50c: xor rax, rdi
    rax = v3750;

    // 0x18074d513: mov rsi, rax
    rsi = v3761;

    // 0x18074d51a: mov r13, rax
    r13 = v3761;

    // 0x18074d528: xor r12, r11
    r12 = v3688;

    // 0x18074d52f: xor r13, rax
    r13 = v3761;

    // 0x18074d543: mov rsi, r10
    rsi = v3603;

    // 0x18074d546: xor rsi, r9
    rsi = v3823;

    // 0x18074d54d: mov rax, rsi
    rax = v3834;

    // 0x18074d554: mov rdi, rsi
    rdi = v3834;

    // 0x18074d573: xor rdi, rsi
    rdi = v3834;

    // 0x18074d5a8: mov rdi, r10
    rdi = v3603;

    // 0x18074d5ab: xor rdi, rsi
    rdi = v3936;

    // 0x18074d5b2: mov rax, rdi
    rax = v3947;

    // 0x18074d5b9: mov r13, rdi
    r13 = v3947;

    // 0x18074d5c7: xor r13, rdi
    r13 = v3947;

    // 0x18074d5f1: add rdx, r14
    rdx = v3743;

    // 0x18074d5f4: mov r14, qword ptr [rbp - 0x160]
    r14 = v2842;

    // 0x18074d5fe: add rbx, r10
    rbx = v3524;

    // 0x18074d609: add rbx, rdx
    rbx = v4052;

    // 0x18074d618: mov rdi, qword ptr [rbp - 8]
    rdi = v2794;

    // 0x18074d622: mov r8, rcx
    r8 = v4099;

    // 0x18074d62d: mov rcx, r10
    rcx = v3603;

    // 0x18074d646: mov rsi, rcx
    rsi = v4149;

    // 0x18074d64d: or r15, rsi
    r15 = v4105;

    // 0x18074d650: mov rsi, r10
    rsi = v3603;

    // 0x18074d680: or r15, rax
    r15 = v4228;

    // 0x18074d68d: mov rsi, r10
    rsi = v3603;

    // 0x18074d690: xor rsi, r13
    rsi = v4242;

    // 0x18074d697: mov rax, rsi
    rax = v4253;

    // 0x18074d6a9: mov r12, rsi
    r12 = v4253;

    // 0x18074d6c4: mov rdi, r10
    rdi = v3603;

    // 0x18074d6c7: xor rdi, rsi
    rdi = v4310;

    // 0x18074d6ce: mov rax, rdi
    rax = v4321;

    // 0x18074d6d5: mov r11, rdi
    r11 = v4321;

    // 0x18074d6e7: xor r11, rdi
    r11 = v4321;

    // 0x18074d6fb: mov rdi, r10
    rdi = v3603;

    // 0x18074d6fe: xor rdi, rsi
    rdi = v4376;

    // 0x18074d705: mov rax, rdi
    rax = v4387;

    // 0x18074d70c: mov r13, rdi
    r13 = v4387;

    // 0x18074d759: mov rdi, r10
    rdi = v3603;

    // 0x18074d75c: xor rdi, rsi
    rdi = v4476;

    // 0x18074d763: mov rax, rdi
    rax = v4487;

    // 0x18074d76a: mov r13, rdi
    r13 = v4487;

    // 0x18074d775: shr r13, cl
    r13 = v4504;

    // 0x18074d7a1: mov rax, rdi
    rax = v4559;

    // 0x18074d7ab: mov r9, rcx
    r9 = v4552;

    // 0x18074d7b2: add rax, r15
    rax = v4235;

    // 0x18074d7b8: sub rax, rdx
    rax = v4596;

    // 0x18074d7bb: mov r12, r8
    r12 = v4101;

    // 0x18074d7c2: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2673;

    // 0x18074d7c9: mov rcx, qword ptr [rdx + 0x178]
    rcx = v2057;

    // 0x18074d7d0: mov r8, r10
    r8 = v3603;

    // 0x18074d7d3: sub rcx, r10
    rcx = v4620;

    // 0x18074d7d6: mov r15, qword ptr [rbp - 0x18]
    r15 = v2827;

    // 0x18074d7da: imul rcx, r15
    rcx = v4624;

    // 0x18074d7de: add rcx, r10
    rcx = v4634;

    // 0x18074d7e1: mov rsi, qword ptr [rdx]
    rsi = v2710;

    // 0x18074d7eb: mov r10, qword ptr [rdx + 0x50]
    r10 = v2234;

    // 0x18074d7f6: mov rsi, qword ptr [rdx + 0x78]
    rsi = v2048;

    // 0x18074d801: mov rsi, qword ptr [rdx + 0x80]
    rsi = v2049;

    // 0x18074d80f: mov rsi, qword ptr [rdx + 0xa0]
    rsi = v2055;

    // 0x18074d81d: mov rsi, qword ptr [rdx + 0xb8]
    rsi = v2054;

    // 0x18074d82b: mov rsi, qword ptr [rdx + 0xc0]
    rsi = v2398;

    // 0x18074d839: mov rsi, qword ptr [rdx + 0x120]
    rsi = v2058;

    // 0x18074d8a1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2885;

    // 0x18074d8ab: mov r14, qword ptr [rbp - 0x10]
    r14 = v2896;

    // 0x18074d8b3: mov rax, rdx
    rax = v4860;

    // 0x18074d8ba: or rax, rsi
    rax = v4846;

    // 0x18074d8cb: mov r13, qword ptr [rbp - 0x70]
    r13 = v2990;

    // 0x18074d8e5: or rax, rsi
    rax = v4927;

    // 0x18074d8fd: btr rax, 0x3f
    rax = v4934;

    // 0x18074d902: or rax, rcx
    rax = v4974;

    // 0x18074d905: mov rcx, rdi
    rcx = v4559;

    // 0x18074d908: sub rcx, r8
    rcx = v4983;

    // 0x18074d90b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3484;

    // 0x18074d90f: imul rdx, rcx
    rdx = v4985;

    // 0x18074d913: mov rsi, r8
    rsi = v4622;

    // 0x18074d91c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4012;

    // 0x18074d924: add rdi, rsi
    rdi = v5001;

    // 0x18074d92b: add rcx, rsi
    rcx = v5001;

    // 0x18074d92e: imul rdx, r15
    rdx = v5009;

    // 0x18074d93b: mov r9, qword ptr [rbp - 0x30]
    r9 = v3588;

    // 0x18074d943: add rax, rdi
    rax = v5047;

    // 0x18074d946: sub rcx, rdi
    rcx = v5063;

    // 0x18074d949: sub r10, r8
    r10 = v4659;

    // 0x18074d956: mov rbx, qword ptr [rbp - 8]
    rbx = v2794;

    // 0x18074d98b: imul rdx, r15
    rdx = v5133;

    // 0x18074d9a5: add rdx, r8
    rdx = v5160;

    // 0x18074d9ac: add rdx, rdi
    rdx = v5197;

    // 0x18074d9af: sub r11, rdi
    r11 = v5189;

    // 0x18074d9ca: add r9, rdx
    r9 = v5209;

    // 0x18074d9f4: mov rsi, rdi
    rsi = v5289;

    // 0x18074da02: mov r11, rdi
    r11 = v5326;

    // 0x18074da09: or r11, rsi
    r11 = v5311;

    // 0x18074da33: or r11, r14
    r11 = v5391;

    // 0x18074da4d: btr r11, 0x3f
    r11 = v5398;

    // 0x18074da52: or r11, rdi
    r11 = v5438;

    // 0x18074da5c: mov rbx, r10
    rbx = v5447;

    // 0x18074da6c: imul rbx, qword ptr [rbp - 0x38]
    rbx = v5451;

    // 0x18074da74: imul rbx, r15
    rbx = v5473;

    // 0x18074da89: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3607;

    // 0x18074da93: mov r11, qword ptr [rbp - 0x50]
    r11 = v3627;

    // 0x18074daa3: or r11, rdi
    r11 = v5489;

    // 0x18074daa6: mov rax, r10
    rax = v5447;

    // 0x18074dab1: add rax, r11
    rax = v5534;

    // 0x18074dab4: mov rcx, r12
    rcx = v5264;

    // 0x18074dac1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3588;

    // 0x18074dac9: add rdi, rax
    rdi = v5573;

    // 0x18074dae3: mov r14, qword ptr [rbp - 0x98]
    r14 = v4114;

    // 0x18074daee: mov r11, r9
    r11 = v5636;

    // 0x18074daf5: or rdx, r11
    rdx = v5610;

    // 0x18074db05: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4175;

    // 0x18074db24: or rdx, rdi
    rdx = v5691;

    // 0x18074db27: mov rbx, r10
    rbx = v5447;

    // 0x18074db32: add rbx, rdx
    rbx = v5698;

    // 0x18074db38: sub rbx, rax
    rbx = v5727;

    // 0x18074db3b: mov r8, qword ptr [rbp - 8]
    r8 = v2794;

    // 0x18074db64: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4612;

    // 0x18074db7c: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4622;

    // 0x18074db99: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2896;

    // 0x18074dba0: mov r11, rdi
    r11 = v5892;

    // 0x18074dba7: or rax, r11
    rax = v5866;

    // 0x18074dbd2: or rax, r11
    rax = v5957;

    // 0x18074dbec: btr rax, 0x3f
    rax = v5964;

    // 0x18074dbf1: or rax, rcx
    rax = v6004;

    // 0x18074dbf4: mov rdx, r10
    rdx = v5447;

    // 0x18074dbf7: mov rcx, r10
    rcx = v5447;

    // 0x18074dc07: imul rcx, qword ptr [rbp - 0x38]
    rcx = v6017;

    // 0x18074dc0f: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6039;

    // 0x18074dc18: mov r10, rsi
    r10 = v5858;

    // 0x18074dc2b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3627;

    // 0x18074dc36: or rdi, rax
    rdi = v6057;

    // 0x18074dc39: mov r11, rdx
    r11 = v6013;

    // 0x18074dc44: add r11, rdi
    r11 = v6089;

    // 0x18074dc51: mov r13, qword ptr [rbp - 0x30]
    r13 = v3588;

    // 0x18074dc59: add rax, r11
    rax = v6126;

    // 0x18074dc78: mov r14, rdi
    r14 = v6187;

    // 0x18074dc7f: or r9, r14
    r9 = v6163;

    // 0x18074dca6: or r9, rcx
    r9 = v6240;

    // 0x18074dcb1: add rdx, r9
    rdx = v6247;

    // 0x18074dcb7: sub rdx, r11
    rdx = v6274;

    // 0x18074dcba: mov r8, qword ptr [rbp - 8]
    r8 = v2794;

    // 0x18074dcc7: mov rax, qword ptr [rbp - 0x78]
    rax = v3703;

    // 0x18074dcd2: mov r12, r13
    r12 = v6136;

    // 0x18074dcdc: mov r15, r8
    r15 = v6290;

    // 0x18074dcef: mov rax, qword ptr [rbp - 0x90]
    rax = v4612;

    // 0x18074dd11: mov rax, qword ptr [rbp - 0x88]
    rax = v3462;

    // 0x18074dd18: or rax, qword ptr [rbp - 0x48]
    rax = v3378;

    // 0x18074dd27: mov r14, r10
    r14 = v6053;

    // 0x18074dd45: mov rax, qword ptr [rbp - 0x10]
    rax = v2896;

    // 0x18074dd4d: mov r11, rdi
    r11 = v6472;

    // 0x18074dd54: or r8, r11
    r8 = v6446;

    // 0x18074dd67: mov r10, qword ptr [rbp - 0x70]
    r10 = v2990;

    // 0x18074dd82: or r8, r11
    r8 = v6539;

    // 0x18074dd92: mov r13, qword ptr [rbp - 0x28]
    r13 = v3078;

    // 0x18074dda1: btr r8, 0x3f
    r8 = v6546;

    // 0x18074dda6: or r8, rdi
    r8 = v6588;

    // 0x18074ddea: sub rsi, r8
    rsi = v6653;

    // 0x18074dded: add r8, r9
    r8 = v6608;

    // 0x18074de02: mov r8, qword ptr [rbp - 0x18]
    r8 = v2827;

    // 0x18074de06: imul rdi, r8
    rdi = v6643;

    // 0x18074de0a: mov rcx, r14
    rcx = v6429;

    // 0x18074de0d: add rdi, r14
    rdi = v6705;

    // 0x18074de1e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5289;

    // 0x18074de25: mov r12, rax
    r12 = v6470;

    // 0x18074de31: or rax, rdx
    rax = v6732;

    // 0x18074de48: mov r14, r10
    r14 = v6513;

    // 0x18074de61: or rax, rsi
    rax = v6810;

    // 0x18074de7c: btr rax, 0x3f
    rax = v6817;

    // 0x18074de81: or rax, rsi
    rax = v6860;

    // 0x18074de95: imul rdx, r8
    rdx = v6882;

    // 0x18074dea0: mov r8, qword ptr [rbp - 8]
    r8 = v2794;

    // 0x18074dec6: mov r11, r12
    r11 = v6742;

    // 0x18074ded2: or rax, rsi
    rax = v6935;

    // 0x18074def8: or rax, rsi
    rax = v7016;

    // 0x18074df04: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5589;

    // 0x18074df14: mov r10, r13
    r10 = v6569;

    // 0x18074df22: btr rax, 0x3f
    rax = v7023;

    // 0x18074df27: or rax, rdx
    rax = v7074;

    // 0x18074df2a: mov rcx, r9
    rcx = v6608;

    // 0x18074df30: mov rdx, rax
    rdx = v7076;

    // 0x18074df3a: mov r15, qword ptr [rbp - 0x38]
    r15 = v3484;

    // 0x18074df3e: imul rcx, r15
    rcx = v7085;

    // 0x18074df42: mov rsi, rcx
    rsi = v7108;

    // 0x18074dfa2: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4622;

    // 0x18074dfbd: mov rax, r11
    rax = v6952;

    // 0x18074dfc4: mov r11, rdi
    r11 = v7252;

    // 0x18074dfcb: or rcx, r11
    rcx = v7226;

    // 0x18074dff5: or rcx, r11
    rcx = v7317;

    // 0x18074e006: mov rsi, r10
    rsi = v7055;

    // 0x18074e010: mov rdi, rcx
    rdi = v7324;

    // 0x18074e013: btr rdi, 0x3f
    rdi = v7365;

    // 0x18074e018: or rdi, rdx
    rdi = v7368;

    // 0x18074e022: mov r8, r9
    r8 = v6608;

    // 0x18074e028: mov rcx, r15
    rcx = v7106;

    // 0x18074e02b: imul r8, r15
    r8 = v7390;

    // 0x18074e03d: mov rdx, r15
    rdx = v7415;

    // 0x18074e074: or rdx, rdi
    rdx = v7454;

    // 0x18074e082: mov r11, r14
    r11 = v6789;

    // 0x18074e09e: or rdx, rdi
    rdx = v7537;

    // 0x18074e0b8: btr rdx, 0x3f
    rdx = v7544;

    // 0x18074e0bd: or rdx, rdi
    rdx = v7587;

    // 0x18074e0ce: mov r10, rbx
    r10 = v7607;

    // 0x18074e0d4: imul r10, rcx
    r10 = v7611;

    // 0x18074e0df: mov rdi, r15
    rdi = v7415;

    // 0x18074e101: mov r13, r12
    r13 = v7220;

    // 0x18074e10f: mov r10, qword ptr [rbp - 0x10]
    r10 = v2896;

    // 0x18074e11e: or r15, r10
    r15 = v7680;

    // 0x18074e126: mov rdi, r11
    rdi = v7514;

    // 0x18074e140: or r15, rdi
    r15 = v7748;

    // 0x18074e146: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6352;

    // 0x18074e14a: mov rax, qword ptr [rbp - 0x168]
    rax = v6396;

    // 0x18074e16b: btr r15, 0x3f
    r15 = v7769;

    // 0x18074e170: or r15, rdi
    r15 = v7816;

    // 0x18074e173: mov r9, rbx
    r9 = v7607;

    // 0x18074e176: mov rdi, rbx
    rdi = v7607;

    // 0x18074e17c: imul rdi, rcx
    rdi = v7829;

    // 0x18074e180: mov r14, qword ptr [rbp - 0x1f0]
    r14 = v4711;

    // 0x18074e187: add rsi, r14
    rsi = t1;

    // 0x18074e194: sub r8, rsi
    r8 = t2;

    // 0x18074e197: add r15, r8
    r15 = t3;

    // 0x18074e19a: add r15, rdi
    r15 = t4;

    // 0x18074e1af: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2827;

    // 0x18074e1b3: imul r15, rdx
    r15 = v7869;

    // 0x18074e1be: mov rax, qword ptr [rbp - 0x50]
    rax = v3627;

    // 0x18074e1c9: or rax, rdi
    rax = v7881;

    // 0x18074e1d0: mov r10, rbx
    r10 = v7607;

    // 0x18074e1db: add r10, r8
    r10 = v7853;

    // 0x18074e1de: add r10, rax
    r10 = t5;

    // 0x18074e1e6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6431;

    // 0x18074e1ec: sub r10, r15
    r10 = t6;

    // 0x18074e1ef: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3588;

    // 0x18074e200: mov rax, qword ptr [rbp - 0x98]
    rax = v4114;

    // 0x18074e209: mov r11, rax
    r11 = v8011;

    // 0x18074e210: or rcx, r11
    rcx = v7971;

    // 0x18074e226: mov rax, rcx
    rax = v8028;

    // 0x18074e23e: or rax, rdi
    rax = v8063;

    // 0x18074e245: mov rcx, r9
    rcx = v7825;

    // 0x18074e250: add r8, rax
    r8 = t7;

    // 0x18074e253: add r8, rcx
    r8 = v8111;

    // 0x18074e256: sub r8, r15
    r8 = t8;

    // 0x18074e259: add r15, rsi
    r15 = t9;

    // 0x18074e25c: sub r8, r10
    r8 = v8127;

    // 0x18074e25f: add r15, r10
    r15 = v8135;

    // 0x18074e262: mov r12, qword ptr [rbp - 0x90]
    r12 = v4612;

    // 0x18074e26d: add r15, r8
    r15 = v8151;

    // 0x18074e27a: mov r9, qword ptr [rbp - 8]
    r9 = v2794;

    // 0x18074e281: sub rsi, r13
    rsi = v8177;

    // 0x18074e291: mov r11, rdx
    r11 = v7888;

    // 0x18074e2a5: mov rax, qword ptr [rbp - 0x60]
    rax = v5093;

    // 0x18074e2ac: sub rsi, rdi
    rsi = v8219;

    // 0x18074e2cc: sub rsi, rdi
    rsi = v8254;

    // 0x18074e2cf: add rdi, r13
    rdi = v7676;

    // 0x18074e2d6: add rdi, r8
    rdi = v8278;

    // 0x18074e2d9: sub rsi, r8
    rsi = v8262;

    // 0x18074e2ed: add rcx, rdi
    rcx = v8282;

    // 0x18074e2fe: mov rcx, r9
    rcx = v8175;

    // 0x18074e31e: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4724;

    // 0x18074e325: sub rdi, r14
    rdi = t10;

    // 0x18074e328: sub rdi, r9
    rdi = t11;

    // 0x18074e32b: add rsi, rdi
    rsi = t12;

    // 0x18074e32e: mov r10, rdi
    r10 = v8371;

    // 0x18074e331: imul rsi, rdx
    rsi = v8379;

    // 0x18074e342: add rdi, r10
    rdi = t13;

    // 0x18074e345: sub rdi, rsi
    rdi = t14;

    // 0x18074e352: add r8, rdi
    r8 = t15;

    // 0x18074e362: add rdi, r10
    rdi = t16;

    // 0x18074e369: mov rdx, rbx
    rdx = v7986;

    // 0x18074e36c: sub rdi, rsi
    rdi = t17;

    // 0x18074e36f: sub rdi, r8
    rdi = v8451;

    // 0x18074e37c: add r10, rdi
    r10 = t18;

    // 0x18074e37f: add r9, r14
    r9 = t19;

    // 0x18074e382: add r9, rsi
    r9 = t20;

    // 0x18074e385: add r9, r8
    r9 = v8485;

    // 0x18074e38c: add r9, r10
    r9 = v8493;

    // 0x18074e396: mov rax, qword ptr [rbp - 0xe8]
    rax = v4789;

    // 0x18074e39d: mov rsi, rax
    rsi = v8524;

    // 0x18074e3a8: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4776;

    // 0x18074e3af: sbb rdi, rcx
    rdi = v8536;

    // 0x18074e3b2: mov r10, qword ptr [rbp - 0x88]
    r10 = v6590;

    // 0x18074e3b9: sub r10, rax
    r10 = v8548;

    // 0x18074e3bc: mov r9, rax
    r9 = v8524;

    // 0x18074e3bf: mov r8, r13
    r8 = v7676;

    // 0x18074e3c2: sbb r8, rcx
    r8 = v8560;

    // 0x18074e3c5: mov rax, qword ptr [rbp - 0x1b8]
    rax = v6142;

    // 0x18074e3cc: mov rbx, qword ptr [rbp - 0x198]
    rbx = v6373;

    // 0x18074e3df: imul r10, r11
    r10 = v8550;

    // 0x18074e3e9: mov rbx, rsi
    rbx = v8591;

    // 0x18074e3f0: mov r14, rdi
    r14 = v8599;

    // 0x18074e405: sub rsi, rbx
    rsi = v8635;

    // 0x18074e408: sbb rdi, r14
    rdi = v8643;

    // 0x18074e413: add rbx, r9
    rbx = v8558;

    // 0x18074e419: add rbx, r10
    rbx = v8587;

    // 0x18074e41f: add rbx, rsi
    rbx = v8691;

    // 0x18074e43a: mov r10, r13
    r10 = v7676;

    // 0x18074e43d: xor r10, r8
    r10 = v8745;

    // 0x18074e444: mov rdi, r10
    rdi = v8756;

    // 0x18074e44b: mov rdx, qword ptr [rbp - 8]
    rdx = v2794;

    // 0x18074e455: mov rsi, r10
    rsi = v8756;

    // 0x18074e462: xor rsi, r10
    rsi = v8756;

    // 0x18074e46f: mov rbx, r13
    rbx = v7676;

    // 0x18074e472: xor rbx, r10
    rbx = v8815;

    // 0x18074e479: mov rdi, rbx
    rdi = v8826;

    // 0x18074e480: mov r11, rbx
    r11 = v8826;

    // 0x18074e491: xor r11, rbx
    r11 = v8826;

    // 0x18074e4a5: mov r14, r13
    r14 = v7676;

    // 0x18074e4a8: xor r14, rbx
    r14 = v8881;

    // 0x18074e4af: mov rdi, r14
    rdi = v8892;

    // 0x18074e4b6: mov r8, r14
    r8 = v8892;

    // 0x18074e4d0: xor r8, r14
    r8 = v8892;

    // 0x18074e4e4: mov rbx, r13
    rbx = v7676;

    // 0x18074e4e7: xor rbx, r11
    rbx = v8953;

    // 0x18074e4ee: mov rdi, rbx
    rdi = v8964;

    // 0x18074e4f5: mov r14, rbx
    r14 = v8964;

    // 0x18074e50f: xor r14, rbx
    r14 = v8964;

    // 0x18074e538: mov r11, r13
    r11 = v7676;

    // 0x18074e53b: xor r11, r8
    r11 = v9049;

    // 0x18074e542: mov rdi, r11
    rdi = v9060;

    // 0x18074e549: mov r14, r11
    r14 = v9060;

    // 0x18074e556: mov rax, qword ptr [rbp - 0x1d0]
    rax = v6669;

    // 0x18074e55d: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v6688;

    // 0x18074e564: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v6711;

    // 0x18074e572: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v6862;

    // 0x18074e579: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v6890;

    // 0x18074e584: xor r14, r11
    r14 = v9060;

    // 0x18074e59d: mov rax, qword ptr [rbp - 0x190]
    rax = v7076;

    // 0x18074e5a4: mov rsi, qword ptr [rbp - 0x188]
    rsi = v7108;

    // 0x18074e5c5: mov r11, rcx
    r11 = v9168;

    // 0x18074e5d2: mov r9, r13
    r9 = v7676;

    // 0x18074e5d5: xor r9, r8
    r9 = v9172;

    // 0x18074e5dc: mov rax, r9
    rax = v9183;

    // 0x18074e5e3: mov rsi, r9
    rsi = v9183;

    // 0x18074e5f5: mov rax, qword ptr [rbp - 0x1a0]
    rax = v7154;

    // 0x18074e603: mov rbx, r11
    rbx = v9239;

    // 0x18074e61e: mov r8, r13
    r8 = v7676;

    // 0x18074e621: xor r8, rdi
    r8 = v9270;

    // 0x18074e628: mov rax, r8
    rax = v9281;

    // 0x18074e62f: mov r9, r8
    r9 = v9281;

    // 0x18074e65e: mov r9, r13
    r9 = v7676;

    // 0x18074e661: xor r9, rdi
    r9 = v9341;

    // 0x18074e668: mov rax, r9
    rax = v9352;

    // 0x18074e66f: mov r11, r9
    r11 = v9352;

    // 0x18074e69a: mov r12, qword ptr [rbp - 0x18]
    r12 = v2827;

    // 0x18074e6af: sub rdi, r10
    rdi = v9438;

    // 0x18074e6b2: imul rdi, rcx
    rdi = v9440;

    // 0x18074e6c6: mov r9, r13
    r9 = v7676;

    // 0x18074e6c9: xor r9, r8
    r9 = v9461;

    // 0x18074e6d0: mov rax, r9
    rax = v9472;

    // 0x18074e6d7: mov r11, r9
    r11 = v9472;

    // 0x18074e6ec: mov rcx, r12
    rcx = v9418;

    // 0x18074e711: mov r12, r8
    r12 = v9548;

    // 0x18074e722: mov r9, r13
    r9 = v7676;

    // 0x18074e725: xor r9, r8
    r9 = v9568;

    // 0x18074e72c: mov rax, r9
    rax = v9579;

    // 0x18074e733: mov r11, r9
    r11 = v9579;

    // 0x18074e74b: add rdi, r10
    rdi = v9448;

    // 0x18074e762: add rbx, rdi
    rbx = v9630;

    // 0x18074e76f: mov r8, r13
    r8 = v7676;

    // 0x18074e772: xor r8, rdi
    r8 = v9668;

    // 0x18074e779: mov rax, r8
    rax = v9679;

    // 0x18074e780: mov rsi, r8
    rsi = v9679;

    // 0x18074e792: xor rsi, r8
    rsi = v9679;

    // 0x18074e79f: mov r9, r13
    r9 = v7676;

    // 0x18074e7a2: xor r9, r8
    r9 = v9721;

    // 0x18074e7a9: mov rax, r9
    rax = v9732;

    // 0x18074e7b0: mov r10, r9
    r10 = v9732;

    // 0x18074e7c2: xor r10, r9
    r10 = v9732;

    // 0x18074e7cb: mov r14, qword ptr [rbp - 0x30]
    r14 = v3588;

    // 0x18074e7ea: mov rdi, rcx
    rdi = v9814;

    // 0x18074e802: mov rax, qword ptr [rbp - 0xd0]
    rax = v7370;

    // 0x18074e809: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v7400;

    // 0x18074e82f: mov r10, r13
    r10 = v7676;

    // 0x18074e832: xor r10, r9
    r10 = v9879;

    // 0x18074e839: mov rax, r10
    rax = v9890;

    // 0x18074e840: mov r11, r10
    r11 = v9890;

    // 0x18074e84e: mov rax, qword ptr [rbp - 0xd8]
    rax = v7435;

    // 0x18074e85a: xor r11, r10
    r11 = v9890;

    // 0x18074e87c: mov rax, qword ptr [rbp - 0x1d8]
    rax = v7619;

    // 0x18074e883: mov rdx, qword ptr [rbp - 0x170]
    rdx = v7589;

    // 0x18074e8ad: mov r10, r13
    r10 = v7676;

    // 0x18074e8b0: xor r10, r9
    r10 = v10025;

    // 0x18074e8b7: mov rax, r10
    rax = v10036;

    // 0x18074e8be: mov r11, r10
    r11 = v10036;

    // 0x18074e8cc: mov rax, qword ptr [rbp - 0x1e8]
    rax = v7652;

    // 0x18074e8d7: xor r11, r10
    r11 = v10036;

    // 0x18074e90a: mov r11, rax
    r11 = v10158;

    // 0x18074e91b: mov r8, r13
    r8 = v7676;

    // 0x18074e91e: xor r8, rdx
    r8 = v10178;

    // 0x18074e925: mov rax, r8
    rax = v10189;

    // 0x18074e92c: mov r9, r8
    r9 = v10189;

    // 0x18074e93a: xor r9, r8
    r9 = v10189;

    // 0x18074e94b: mov rax, r9
    rax = v10233;

    // 0x18074e958: mov rdx, rdi
    rdx = v9818;

    // 0x18074e962: sub rax, rdi
    rax = v10253;

    // 0x18074e97c: mov r9, r13
    r9 = v7676;

    // 0x18074e97f: xor r9, r8
    r9 = v10303;

    // 0x18074e986: mov rax, r9
    rax = v10314;

    // 0x18074e98d: mov rsi, r9
    rsi = v10314;

    // 0x18074e9a2: xor rsi, r9
    rsi = v10314;

    // 0x18074e9b3: xor r13, r8
    r13 = v10360;

    // 0x18074e9ba: mov rax, r13
    rax = v10369;

    // 0x18074e9c1: mov r10, r13
    r10 = v10369;

    // 0x18074e9da: mov rax, qword ptr [rbp - 8]
    rax = v2794;

    // 0x18074e9de: mov r11, qword ptr [rbp - 0x90]
    r11 = v4612;

    // 0x18074e9ec: add r14, rbx
    r14 = v9660;

    // 0x18074ea2b: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4622;

    // 0x18074ea32: mov r8, rbx
    r8 = v10502;

    // 0x18074ea35: xor r8, rdx
    r8 = v10500;

    // 0x18074ea3c: mov rax, r8
    rax = v10513;

    // 0x18074ea43: mov r9, r8
    r9 = v10513;

    // 0x18074ea84: mov r9, rbx
    r9 = v10502;

    // 0x18074ea87: xor r9, r8
    r9 = v10601;

    // 0x18074ea8e: mov rax, r9
    rax = v10612;

    // 0x18074ea95: mov r11, r9
    r11 = v10612;

    // 0x18074eaad: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8312;

    // 0x18074eae2: mov r11, rax
    r11 = v10710;

    // 0x18074eaef: mov r8, rbx
    r8 = v10502;

    // 0x18074eaf2: xor r8, rsi
    r8 = v10719;

    // 0x18074eaf9: mov rax, r8
    rax = v10730;

    // 0x18074eb00: mov r9, r8
    r9 = v10730;

    // 0x18074eb0e: xor r9, r8
    r9 = v10730;

    // 0x18074eb1f: sub r9, qword ptr [rbp - 0xe8]
    r9 = v10781;

    // 0x18074eb26: sub r9, rdi
    r9 = v10789;

    // 0x18074eb29: sub r9, r13
    r9 = v10797;

    // 0x18074eb40: add r14, r13
    r14 = v10823;

    // 0x18074eb58: add rcx, rax
    rcx = v10841;

    // 0x18074eb62: mov rax, qword ptr [rbp - 0x40]
    rax = v10125;

    // 0x18074eb6d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9857;

    // 0x18074eb74: mov r15, qword ptr [rbp - 0x28]
    r15 = v10001;

    // 0x18074eb7b: mov rax, qword ptr [rbp - 0x108]
    rax = v4672;

    // 0x18074eb82: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4737;

    // 0x18074eb89: sub rcx, rax
    rcx = t21;

    // 0x18074eb8c: or r11, qword ptr [rbp - 0x10]
    r11 = v10448;

    // 0x18074eb90: or r15, r11
    r15 = v10903;

    // 0x18074eb93: mov r8, r11
    r8 = v10922;

    // 0x18074eb96: imul r15, rcx
    r15 = v10914;

    // 0x18074eb9a: add r15, rax
    r15 = t22;

    // 0x18074eba7: mov rdi, qword ptr [rbp - 8]
    rdi = v2794;

    // 0x18074ebcb: mov r10, qword ptr [rbp - 0x80]
    r10 = v9548;

    // 0x18074ebcf: mov rdx, r10
    rdx = v10988;

    // 0x18074ebd2: mov r9, qword ptr [rbp - 0x38]
    r9 = v9420;

    // 0x18074ebd6: or rdx, r9
    rdx = v10992;

    // 0x18074ebd9: imul rax, rdx
    rax = v10980;

    // 0x18074ebdd: mov r12, rdx
    r12 = v10994;

    // 0x18074ec00: mov r11, qword ptr [rbp - 0x78]
    r11 = v9801;

    // 0x18074ec08: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4685;

    // 0x18074ec0f: sub rdx, rax
    rdx = t23;

    // 0x18074ec12: sub rdx, rcx
    rdx = v11050;

    // 0x18074ec15: mov rsi, rdx
    rsi = v11058;

    // 0x18074ec22: add rdx, rsi
    rdx = t24;

    // 0x18074ec25: mov rbx, qword ptr [rbp - 0x70]
    rbx = v10158;

    // 0x18074ec3d: sub rsi, rcx
    rsi = v11093;

    // 0x18074ec40: sub rsi, rdx
    rsi = v11101;

    // 0x18074ec50: add rcx, rax
    rcx = v11007;

    // 0x18074ec53: add rcx, rdx
    rcx = v11127;

    // 0x18074ec63: mov rsi, r8
    rsi = v10936;

    // 0x18074ec71: add rax, rdi
    rax = v11145;

    // 0x18074ec7b: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v4698;

    // 0x18074ec82: mov rax, rdx
    rax = v11189;

    // 0x18074ec85: and rax, 0xffffffffffff0000
    rax = t25;

    // 0x18074ec8f: or rcx, rax
    rcx = t26;

    // 0x18074ec92: sub rdx, rcx
    rdx = t27;

    // 0x18074ec95: mov r8, r11
    r8 = v11042;

    // 0x18074ec98: or r8, r9
    r8 = v10992;

    // 0x18074ec9b: or r8, rbx
    r8 = v11219;

    // 0x18074ec9e: or r8, rsi
    r8 = v11226;

    // 0x18074eca1: or r8, r10
    r8 = v11233;

    // 0x18074eca4: imul r8, rdx
    r8 = v11209;

    // 0x18074eca8: add r8, rcx
    r8 = t28;

    // 0x18074ecab: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4763;

    // 0x18074ecb2: mov rcx, rsi
    rcx = v11259;

    // 0x18074ecbd: mov rax, qword ptr [rbp - 0x140]
    rax = v4750;

    // 0x18074ecc4: sbb rdx, rax
    rdx = v11271;

    // 0x18074ecc7: mov r14, qword ptr [rbp - 0x88]
    r14 = v6590;

    // 0x18074ecce: sub r14, rsi
    r14 = v11283;

    // 0x18074ecd1: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4622;

    // 0x18074ecd8: mov r11, rbx
    r11 = v11293;

    // 0x18074ecdb: sbb r11, rax
    r11 = v11295;

    // 0x18074ece9: imul r14, r12
    r14 = v11285;

    // 0x18074eced: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3588;

    // 0x18074ecf8: mov r9, r14
    r9 = v11320;

    // 0x18074ed0d: mov rdi, rcx
    rdi = v11355;

    // 0x18074ed14: mov rax, rdx
    rax = v11363;

    // 0x18074ed1a: mov r12, rbx
    r12 = v11293;

    // 0x18074ed4a: sub r9, rdi
    r9 = v11337;

    // 0x18074ed4d: sbb r10, rax
    r10 = v11347;

    // 0x18074ed58: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4612;

    // 0x18074ed8e: mov r13, qword ptr [rbp - 0xc0]
    r13 = v8505;

    // 0x18074ed9a: sub rcx, rdi
    rcx = v11510;

    // 0x18074ed9d: sbb rdx, rax
    rdx = v11518;

    // 0x18074eda0: sub rcx, r9
    rcx = v11549;

    // 0x18074eda3: sbb rdx, r10
    rdx = v11557;

    // 0x18074edae: add rdi, qword ptr [rbp - 0x138]
    rdi = v4763;

    // 0x18074edbc: add rdi, r14
    rdi = v11320;

    // 0x18074edc2: mov r11, qword ptr [rbp - 0x148]
    r11 = v2673;

    // 0x18074edc9: mov r14, qword ptr [rbp - 0xf8]
    r14 = v10864;

    // 0x18074edd7: add rdi, r9
    rdi = v11605;

    // 0x18074eddd: mov r9, qword ptr [rbp - 0x110]
    r9 = v11170;

    // 0x18074edeb: add rdi, rcx
    rdi = v11647;

    // 0x18074ee06: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6590;

    // 0x18074ee0d: sub rdx, r12
    rdx = v11725;

    // 0x18074ee10: mov r10, qword ptr [rbp - 0x108]
    r10 = v11005;

    // 0x18074ee17: imul rdx, r10
    rdx = v11727;

    // 0x18074ee1b: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2842;

    // 0x18074ee25: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7919;

    // 0x18074ee30: mov r8, qword ptr [rbp - 0x78]
    r8 = v9801;

    // 0x18074ee38: lea rax, [rdx + rsi]
    rax = v11737;

    // 0x18074ee3f: mov r9, qword ptr [rbp - 0x70]
    r9 = v10158;

    // 0x18074ee47: sub rcx, rsi
    rcx = v11761;

    // 0x18074ee4a: sub rcx, rax
    rcx = v11791;

    // 0x18074ee55: add rdx, r12
    rdx = v11737;

    // 0x18074ee58: add rdx, rsi
    rdx = v11811;

    // 0x18074ee5b: add rdx, rax
    rdx = v11819;

    // 0x18074ee5e: add rdx, rcx
    rdx = v11827;

    // 0x18074ee68: mov rsi, qword ptr [rbp - 0x200]
    rsi = v4815;

    // 0x18074ee6f: sub r12, rsi
    r12 = v11391;

    // 0x18074ee72: mov rcx, qword ptr [rbp - 0x208]
    rcx = v4802;

    // 0x18074ee7e: sbb rdx, rcx
    rdx = v11866;

    // 0x18074ee81: mov rax, qword ptr [rbp - 0x18]
    rax = v9857;

    // 0x18074ee88: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10001;

    // 0x18074eea7: mov rdi, rdx
    rdi = v11924;

    // 0x18074eead: add rdx, rdi
    rdx = v11928;

    // 0x18074eeb0: add rax, rsi
    rax = v11854;

    // 0x18074eeed: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9239;

    // 0x18074ef10: add rcx, rdx
    rcx = v12024;

    // 0x18074ef13: imul rcx, qword ptr [rbp - 0x38]
    rcx = v12026;

    // 0x18074ef2d: sub rdx, rsi
    rdx = v12038;

    // 0x18074ef41: sub rdx, rdi
    rdx = v12060;

    // 0x18074ef55: sub rdx, r8
    rdx = v12082;

    // 0x18074ef6a: sub rdx, r9
    rdx = v12104;

    // 0x18074ef7f: add rax, qword ptr [rbp - 0x210]
    rax = v4659;

    // 0x18074ef89: add rax, rsi
    rax = v12156;

    // 0x18074ef8c: add rax, rdi
    rax = v12164;

    // 0x18074ef8f: add rax, r8
    rax = v12172;

    // 0x18074ef92: add rax, r9
    rax = v12180;

    // 0x18074ef95: add rax, r10
    rax = v12188;

    // 0x18074efa8: mov r12, r11
    r12 = v11621;

    // 0x18074efb2: pop rbp
    rbp = v2057;

    // 0x1803c8553: mov rsp, r12
    rsp = v12222;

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
    rcx = v10942;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11663;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11251;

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
    rax = v11835;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v12266;

    // 0x180185aa0: mov rbx, rcx
    rbx = v12264;

    // 0x180185aad: mov rdx, rcx
    rdx = v12264;

    // 0x180185ab0: imul rdx, rax
    rdx = t29;

    // 0x180185ab4: mov r15, rdx
    r15 = v12416;

    // 0x180185ab7: shr r15, 0x20
    r15 = t30;

    // 0x180185abb: mov rcx, rdx
    rcx = v12416;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t31;

    // 0x180185ac2: shr r15, cl
    r15 = t32;

    // 0x180185ac5: xor r15, rdx
    r15 = t33;

    // 0x180185ac8: imul r15, rax
    r15 = t34;

    // 0x180185acc: xor r15, rbx
    r15 = t35;

    // 0x180185ad9: imul rax, r15
    rax = t36;

    // 0x180185ae4: neg rax
    rax = t37;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t38;

    // 0x180185b00: neg rax
    rax = t39;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t40;

    // 0x180185b1c: neg rax
    rax = t41;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t42;

    // 0x180185b38: neg rax
    rax = t43;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t44;

    // 0x180185b57: xor r8, rbx
    r8 = t45;

    // 0x180185b5a: xor r8, rax
    r8 = t46;

    // 0x180185b67: imul rax, r15
    rax = t47;

    // 0x180185b72: sub r9, rax
    r9 = t48;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t49;
    *(uint8_t*)0x7fff001fee4e = t50;
    *(uint8_t*)0x7fff001fee4d = t51;
    *(uint8_t*)0x7fff001fee4c = t52;
    *(uint8_t*)0x7fff001fee4b = t53;
    *(uint8_t*)0x7fff001fee4a = t54;
    *(uint8_t*)0x7fff001fee49 = t55;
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
    *(uint8_t*)0x7fff001fee7f = t56;
    *(uint8_t*)0x7fff001fee7e = t57;
    *(uint8_t*)0x7fff001fee7d = t58;
    *(uint8_t*)0x7fff001fee7c = t59;
    *(uint8_t*)0x7fff001fee7b = t60;
    *(uint8_t*)0x7fff001fee7a = t61;
    *(uint8_t*)0x7fff001fee79 = t62;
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
    *(uint8_t*)0x7fff001fee27 = t63;
    *(uint8_t*)0x7fff001fee26 = t64;
    *(uint8_t*)0x7fff001fee25 = t65;
    *(uint8_t*)0x7fff001fee24 = t66;
    *(uint8_t*)0x7fff001fee23 = t67;
    *(uint8_t*)0x7fff001fee22 = t68;
    *(uint8_t*)0x7fff001fee21 = t69;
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
    *(uint8_t*)0x7fff001feebf = t70;
    *(uint8_t*)0x7fff001feebe = t71;
    *(uint8_t*)0x7fff001feebd = t72;
    *(uint8_t*)0x7fff001feebc = t73;
    *(uint8_t*)0x7fff001feebb = t74;
    *(uint8_t*)0x7fff001feeba = t75;
    *(uint8_t*)0x7fff001feeb9 = t76;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t77;
    *(uint8_t*)0x7fff001feec6 = t78;
    *(uint8_t*)0x7fff001feec5 = t79;
    *(uint8_t*)0x7fff001feec4 = t80;
    *(uint8_t*)0x7fff001feec3 = t81;
    *(uint8_t*)0x7fff001feec2 = t82;
    *(uint8_t*)0x7fff001feec1 = t83;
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
    *(uint8_t*)0x7fff001feee7 = t84;
    *(uint8_t*)0x7fff001feee6 = t85;
    *(uint8_t*)0x7fff001feee5 = t86;
    *(uint8_t*)0x7fff001feee4 = t87;
    *(uint8_t*)0x7fff001feee3 = t88;
    *(uint8_t*)0x7fff001feee2 = t89;
    *(uint8_t*)0x7fff001feee1 = t90;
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
    *(uint8_t*)0x7fff001feeff = t91;
    *(uint8_t*)0x7fff001feefe = t92;
    *(uint8_t*)0x7fff001feefd = t93;
    *(uint8_t*)0x7fff001feefc = t94;
    *(uint8_t*)0x7fff001feefb = t95;
    *(uint8_t*)0x7fff001feefa = t96;
    *(uint8_t*)0x7fff001feef9 = t97;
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
    *(uint8_t*)0x7fff001fef0f = t98;
    *(uint8_t*)0x7fff001fef0e = t99;
    *(uint8_t*)0x7fff001fef0d = t100;
    *(uint8_t*)0x7fff001fef0c = t101;
    *(uint8_t*)0x7fff001fef0b = t102;
    *(uint8_t*)0x7fff001fef0a = t103;
    *(uint8_t*)0x7fff001fef09 = t104;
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
    *(uint8_t*)0x7fff001fef37 = t105;
    *(uint8_t*)0x7fff001fef36 = t106;
    *(uint8_t*)0x7fff001fef35 = t107;
    *(uint8_t*)0x7fff001fef34 = t108;
    *(uint8_t*)0x7fff001fef33 = t109;
    *(uint8_t*)0x7fff001fef32 = t110;
    *(uint8_t*)0x7fff001fef31 = t111;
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
    *(uint8_t*)0x7fff001fef67 = t112;
    *(uint8_t*)0x7fff001fef66 = t113;
    *(uint8_t*)0x7fff001fef65 = t114;
    *(uint8_t*)0x7fff001fef64 = t115;
    *(uint8_t*)0x7fff001fef63 = t116;
    *(uint8_t*)0x7fff001fef62 = t117;
    *(uint8_t*)0x7fff001fef61 = t118;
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
    *(uint8_t*)0x7fff001fef7f = t119;
    *(uint8_t*)0x7fff001fef7e = t120;
    *(uint8_t*)0x7fff001fef7d = t121;
    *(uint8_t*)0x7fff001fef7c = t122;
    *(uint8_t*)0x7fff001fef7b = t123;
    *(uint8_t*)0x7fff001fef7a = t124;
    *(uint8_t*)0x7fff001fef79 = t125;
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
    *(uint8_t*)0x7fff001fefbf = t126;
    *(uint8_t*)0x7fff001fefbe = t127;
    *(uint8_t*)0x7fff001fefbd = t128;
    *(uint8_t*)0x7fff001fefbc = t129;
    *(uint8_t*)0x7fff001fefbb = t130;
    *(uint8_t*)0x7fff001fefba = t131;
    *(uint8_t*)0x7fff001fefb9 = t132;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e6d40: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809af87d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809af88e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18074d210: push rbp
    *(uint8_t*)0x7fff001fee37 = t126;
    *(uint8_t*)0x7fff001fee36 = t127;
    *(uint8_t*)0x7fff001fee35 = t128;
    *(uint8_t*)0x7fff001fee34 = t129;
    *(uint8_t*)0x7fff001fee33 = t130;
    *(uint8_t*)0x7fff001fee32 = t131;
    *(uint8_t*)0x7fff001fee31 = t132;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18074d235: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc3c597f7f8bfbcf;

    // 0x18074d24b: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc3c597f7f8bfbd0;

    // 0x18074d251: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2827;

    // 0x18074d25b: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2842;

    // 0x18074d26d: mov dword ptr [rbp - 0xb8], eax
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x18074d287: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2896;

    // 0x18074d291: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18074d297: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x8;

    // 0x18074d29d: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2885;

    // 0x18074d2be: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2990;

    // 0x18074d2cd: mov dword ptr [rbp - 0x68], edi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18074d2d0: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074d2f7: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3078;

    // 0x18074d2fb: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074d3a8: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x18074d3e3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3378;

    // 0x18074d42a: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3462;

    // 0x18074d43b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3484;

    // 0x18074d461: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe4cd5d2e27b44117;

    // 0x18074d467: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3545;

    // 0x18074d47a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe4cd5d2e27b44118;

    // 0x18074d480: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x7a;
    *(uint8_t*)0x7fff001fee2e = 0xc5;
    *(uint8_t*)0x7fff001fee2d = 0xa8;
    *(uint8_t*)0x7fff001fee2c = 0x7e;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x4f;
    *(uint8_t*)0x7fff001fee29 = 0x93;
    *(uint64_t*)0x7fff001fee28 = v2794;

    // 0x18074d487: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3588;

    // 0x18074d49e: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3607;

    // 0x18074d4ac: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3627;

    // 0x18074d4b7: cmp r13, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074d4e6: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3703;

    // 0x18074d5db: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa890edc0699185da;

    // 0x18074d5e9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4012;

    // 0x18074d61c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd27ae28a50dbd2a8;

    // 0x18074d634: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4114;

    // 0x18074d63d: cmp r15d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074d657: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4175;

    // 0x18074d65e: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074d78c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe355199e65686d73;

    // 0x18074d7ae: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4552;

    // 0x18074d7e4: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x52;
    *(uint8_t*)0x7fff001fece6 = 0xa4;
    *(uint8_t*)0x7fff001fece5 = 0x54;
    *(uint8_t*)0x7fff001fece4 = 0xf7;
    *(uint8_t*)0x7fff001fece3 = 0x1e;
    *(uint8_t*)0x7fff001fece2 = 0x16;
    *(uint8_t*)0x7fff001fece1 = 0x7c;
    *(uint64_t*)0x7fff001fece0 = v4646;

    // 0x18074d7ef: mov qword ptr [rbp - 0x210], r10
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x1;
    *(uint8_t*)0x7fff001fec23 = 0x7f;
    *(uint8_t*)0x7fff001fec22 = 0xff;
    *(uint8_t*)0x7fff001fec21 = 0xb6;
    *(uint64_t*)0x7fff001fec20 = v4659;

    // 0x18074d7fa: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t133;
    *(uint8_t*)0x7fff001fed2e = t134;
    *(uint8_t*)0x7fff001fed2d = t135;
    *(uint8_t*)0x7fff001fed2c = t136;
    *(uint8_t*)0x7fff001fed2b = t137;
    *(uint8_t*)0x7fff001fed2a = t138;
    *(uint8_t*)0x7fff001fed29 = t139;
    *(uint64_t*)0x7fff001fed28 = v4672;

    // 0x18074d808: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t140;
    *(uint8_t*)0x7fff001fed26 = t141;
    *(uint8_t*)0x7fff001fed25 = t142;
    *(uint8_t*)0x7fff001fed24 = t143;
    *(uint8_t*)0x7fff001fed23 = t144;
    *(uint8_t*)0x7fff001fed22 = t145;
    *(uint8_t*)0x7fff001fed21 = t146;
    *(uint64_t*)0x7fff001fed20 = v4685;

    // 0x18074d816: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = t147;
    *(uint8_t*)0x7fff001fec3e = t148;
    *(uint8_t*)0x7fff001fec3d = t149;
    *(uint8_t*)0x7fff001fec3c = t150;
    *(uint8_t*)0x7fff001fec3b = t151;
    *(uint8_t*)0x7fff001fec3a = t152;
    *(uint8_t*)0x7fff001fec39 = t153;
    *(uint64_t*)0x7fff001fec38 = v4698;

    // 0x18074d824: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = t154;
    *(uint8_t*)0x7fff001fec46 = t155;
    *(uint8_t*)0x7fff001fec45 = t156;
    *(uint8_t*)0x7fff001fec44 = t157;
    *(uint8_t*)0x7fff001fec43 = t158;
    *(uint8_t*)0x7fff001fec42 = t159;
    *(uint8_t*)0x7fff001fec41 = t160;
    *(uint64_t*)0x7fff001fec40 = v4711;

    // 0x18074d832: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v4724;

    // 0x18074d840: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t161;
    *(uint8_t*)0x7fff001fed36 = t162;
    *(uint8_t*)0x7fff001fed35 = t163;
    *(uint8_t*)0x7fff001fed34 = t164;
    *(uint8_t*)0x7fff001fed33 = t165;
    *(uint8_t*)0x7fff001fed32 = t166;
    *(uint8_t*)0x7fff001fed31 = t167;
    *(uint64_t*)0x7fff001fed30 = v4737;

    // 0x18074d84e: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4750;

    // 0x18074d85c: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4763;

    // 0x18074d86a: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4776;

    // 0x18074d878: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v4789;

    // 0x18074d886: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v4802;

    // 0x18074d894: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v4815;

    // 0x18074d89b: mov qword ptr [rax + rbx], rcx
    *(uint8_t*)0x7fff001fed07 = t168;
    *(uint8_t*)0x7fff001fed06 = t169;
    *(uint8_t*)0x7fff001fed05 = t170;
    *(uint8_t*)0x7fff001fed04 = t171;
    *(uint8_t*)0x7fff001fed03 = t172;
    *(uint8_t*)0x7fff001fed02 = t173;
    *(uint8_t*)0x7fff001fed01 = t174;
    *(uint64_t*)0x7fff001fed00 = v4638;

    // 0x18074d8a5: cmp esi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074d8bf: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074d8e8: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074d960: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v5093;

    // 0x18074d9bf: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4612;

    // 0x18074d9df: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4622;

    // 0x18074d9f1: cmp edi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074d9f7: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5289;

    // 0x18074da0f: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074da36: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074da90: cmp rdi, r13
    *(bytes<0>*)<sym> = v5489;

    // 0x18074da9b: mov qword ptr [rcx + rax], r9
    *(uint64_t*)0x7fff001fed00 = v5250;

    // 0x18074dacc: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v5589;

    // 0x18074dadc: cmp edx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074daf8: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074db93: cmp eax, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074dbad: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074dbd5: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074dc28: cmp rax, r13
    *(bytes<0>*)<sym> = v6057;

    // 0x18074dc5c: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xed;
    *(uint64_t*)0x7fff001fec78 = v6142;

    // 0x18074dc6d: cmp r9d, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074dc82: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074dceb: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6352;

    // 0x18074dcfa: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6373;

    // 0x18074dd0a: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6396;

    // 0x18074dd2e: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v6431;

    // 0x18074dd3d: cmp r8d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074dd5a: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074dd85: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074dda9: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6590;

    // 0x18074ddf0: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x7f;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x1f;
    *(uint8_t*)0x7fff001fec61 = 0xed;
    *(uint64_t*)0x7fff001fec60 = v6669;

    // 0x18074ddfb: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v6688;

    // 0x18074de10: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint8_t*)0x7fff001fec73 = 0x80;
    *(uint8_t*)0x7fff001fec72 = 0x2e;
    *(uint8_t*)0x7fff001fec71 = 0x9f;
    *(uint64_t*)0x7fff001fec70 = v6711;

    // 0x18074de22: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x18;

    // 0x18074de42: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074de6a: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074de84: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v6862;

    // 0x18074de99: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xec;
    *(uint64_t*)0x7fff001fec88 = v6890;

    // 0x18074deb3: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = 0x405003a7;

    // 0x18074dec0: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x20;

    // 0x18074dedc: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074defd: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074df33: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v7076;

    // 0x18074df45: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xec;
    *(uint64_t*)0x7fff001feca8 = v7108;

    // 0x18074df6a: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v7154;

    // 0x18074df8b: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v7180;

    // 0x18074df9b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7201;

    // 0x18074dfb7: cmp ecx, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074dfd1: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074dff8: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074e01b: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7370;

    // 0x18074e02f: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x7f;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x1f;
    *(uint8_t*)0x7fff001fec51 = 0xec;
    *(uint64_t*)0x7fff001fec50 = v7400;

    // 0x18074e04a: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7435;

    // 0x18074e066: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x40;

    // 0x18074e080: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074e0a8: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074e0c0: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v7589;

    // 0x18074e0d8: mov qword ptr [rbp - 0x1d8], r10
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x7f;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x1f;
    *(uint8_t*)0x7fff001fec59 = 0xec;
    *(uint64_t*)0x7fff001fec58 = v7619;

    // 0x18074e0ec: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v7652;

    // 0x18074e10c: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x50;

    // 0x18074e124: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074e143: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074e158: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x16;

    // 0x18074e1b7: cmp rdi, qword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = v7881;

    // 0x18074e1cc: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7919;

    // 0x18074e1f9: cmp ecx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074e213: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074e241: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8079;

    // 0x18074e2f0: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v8312;

    // 0x18074e38f: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t175;
    *(uint8_t*)0x7fff001fed76 = t176;
    *(uint8_t*)0x7fff001fed75 = t177;
    *(uint8_t*)0x7fff001fed74 = t178;
    *(uint8_t*)0x7fff001fed73 = t179;
    *(uint8_t*)0x7fff001fed72 = t180;
    *(uint8_t*)0x7fff001fed71 = t181;
    *(uint64_t*)0x7fff001fed70 = v8505;

    // 0x18074e3d7: mov dword ptr [rbx + rax], r14d
    *(uint32_t*)0x7fff001fed00 = 0x16;

    // 0x18074e422: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8707;

    // 0x18074e42c: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8726;

    // 0x18074e56b: mov qword ptr [rcx + rax], rdi
    *(uint64_t*)0x7fff001fed00 = v9097;

    // 0x18074e580: mov word ptr [rdi + rcx], ax
    *(uint8_t*)0x7fff001fed11 = 0x3;
    *(uint8_t*)0x7fff001fed10 = 0xa7;
    *(uint16_t*)0x7fff001fed10 = 0x3a7;

    // 0x18074e59a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x82aefde604a93cdb;

    // 0x18074e606: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9239;

    // 0x18074e6a1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9420;

    // 0x18074e6fe: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2c7e5894b778db8a;

    // 0x18074e714: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9548;

    // 0x18074e7e2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9801;

    // 0x18074e7ff: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4b9d3adff119686f;

    // 0x18074e818: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9857;

    // 0x18074e81f: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x18074e879: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc4b5487fae4b88a7;

    // 0x18074e891: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10001;

    // 0x18074e89c: mov dword ptr [rbp - 0x98], r9d
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x18074e8d3: movups xmmword ptr [rax + rdx], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x18074e8ed: cmp r11, rax
    *(bytes<0>*)<sym> = 0x489ded5a99d0316d;

    // 0x18074e8f3: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10125;

    // 0x18074e8ff: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x18074e90d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10158;

    // 0x18074e944: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xfd;
    *(uint8_t*)0x7fff001fed8e = 0x12;
    *(uint8_t*)0x7fff001fed8d = 0x45;
    *(uint8_t*)0x7fff001fed8c = 0xe6;
    *(uint8_t*)0x7fff001fed8b = 0xc9;
    *(uint8_t*)0x7fff001fed8a = 0x89;
    *(uint8_t*)0x7fff001fed89 = 0xc7;
    *(uint64_t*)0x7fff001fed88 = v10233;

    // 0x18074e951: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0xc1;
    *(uint8_t*)0x7fff001fed56 = 0xb5;
    *(uint8_t*)0x7fff001fed55 = 0x5a;
    *(uint8_t*)0x7fff001fed54 = 0xca;
    *(uint8_t*)0x7fff001fed53 = 0xf3;
    *(uint8_t*)0x7fff001fed52 = 0x73;
    *(uint8_t*)0x7fff001fed51 = 0xa2;
    *(uint64_t*)0x7fff001fed50 = v9660;

    // 0x18074e95b: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9818;

    // 0x18074e9ff: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10448;

    // 0x18074ea16: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x54b36067bf967b0c;

    // 0x18074ea1e: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x18074ea6c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1f5445569ed39a94;

    // 0x18074ea74: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x18074eab1: mov qword ptr [rax + r15], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10647;

    // 0x18074eac9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x673ed77526b1828a;

    // 0x18074ead9: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x18074eb50: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10717;

    // 0x18074eb5b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0x24;
    *(uint8_t*)0x7fff001fed3d = 0x81;
    *(uint8_t*)0x7fff001fed3c = 0x6c;
    *(uint8_t*)0x7fff001fed3b = 0xb5;
    *(uint8_t*)0x7fff001fed3a = 0x17;
    *(uint8_t*)0x7fff001fed39 = 0xe4;
    *(uint64_t*)0x7fff001fed38 = v10864;

    // 0x18074ec66: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10936;

    // 0x18074ec74: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11170;

    // 0x18074ecde: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11005;

    // 0x18074ed3e: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11328;

    // 0x18074ed95: movups xmmword ptr [rsi + r13], xmm1
    *(uint8_t*)0x7fff001ff2bf = 0x0;
    *(uint8_t*)0x7fff001ff2be = 0x0;
    *(uint8_t*)0x7fff001ff2bd = 0x0;
    *(uint8_t*)0x7fff001ff2bc = 0x0;
    *(uint8_t*)0x7fff001ff2bb = 0x0;
    *(uint8_t*)0x7fff001ff2ba = 0x0;
    *(uint8_t*)0x7fff001ff2b9 = 0x0;
    *(uint8_t*)0x7fff001ff2b8 = 0x0;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint128_t*)0x7fff001ff2b0 = 0x10;

    // 0x18074edd0: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = 0xff;
    *(uint8_t*)0x7fff001fee46 = 0x24;
    *(uint8_t*)0x7fff001fee45 = 0x81;
    *(uint8_t*)0x7fff001fee44 = 0x6c;
    *(uint8_t*)0x7fff001fee43 = 0xb5;
    *(uint8_t*)0x7fff001fee42 = 0x17;
    *(uint8_t*)0x7fff001fee41 = 0xe4;
    *(uint64_t*)0x7fff001fee40 = v11623;

    // 0x18074edd3: mov qword ptr [r11 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t182;
    *(uint8_t*)0x7fff001feebe = t183;
    *(uint8_t*)0x7fff001feebd = t184;
    *(uint8_t*)0x7fff001feebc = t185;
    *(uint8_t*)0x7fff001feebb = t186;
    *(uint8_t*)0x7fff001feeba = t187;
    *(uint8_t*)0x7fff001feeb9 = t188;
    *(uint64_t*)0x7fff001feeb8 = v10942;

    // 0x18074ede4: mov qword ptr [r11 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v11663;

    // 0x18074edf1: mov qword ptr [r11 + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t189;
    *(uint8_t*)0x7fff001feee6 = t190;
    *(uint8_t*)0x7fff001feee5 = t191;
    *(uint8_t*)0x7fff001feee4 = t192;
    *(uint8_t*)0x7fff001feee3 = t193;
    *(uint8_t*)0x7fff001feee2 = t194;
    *(uint8_t*)0x7fff001feee1 = t195;
    *(uint64_t*)0x7fff001feee0 = v11251;

    // 0x18074edf8: mov qword ptr [r11 + 0x148], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v11684;

    // 0x18074edff: mov qword ptr [r11 + 0x140], rdi
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v11676;

    // 0x18074ee61: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11835;

    // 0x18074eeb6: mov qword ptr [r11 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v11951;

    // 0x18074eebd: mov qword ptr [r11 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11943;

    // 0x18074eedc: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v11991;

    // 0x1803c8556: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x85;
    *(uint64_t*)0x7fff001fee38 = 0x1803c855b;

    // 0x1803c8563: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x85;
    *(uint64_t*)0x7fff001feff8 = 0x1803c8568;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t196;
    *(uint8_t*)0x7fff001feff6 = t197;
    *(uint8_t*)0x7fff001feff5 = t198;
    *(uint8_t*)0x7fff001feff4 = t199;
    *(uint8_t*)0x7fff001feff3 = t200;
    *(uint8_t*)0x7fff001feff2 = t201;
    *(uint8_t*)0x7fff001feff1 = t202;
    *(uint64_t*)0x7fff001feff0 = v12272;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t203;
    *(uint8_t*)0x7fff001fefee = t204;
    *(uint8_t*)0x7fff001fefed = t205;
    *(uint8_t*)0x7fff001fefec = t206;
    *(uint8_t*)0x7fff001fefeb = t207;
    *(uint8_t*)0x7fff001fefea = t208;
    *(uint8_t*)0x7fff001fefe9 = t209;
    *(uint64_t*)0x7fff001fefe8 = v12276;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v12286;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t210;
    *(uint8_t*)0x7fff001fefde = t211;
    *(uint8_t*)0x7fff001fefdd = t212;
    *(uint8_t*)0x7fff001fefdc = t213;
    *(uint8_t*)0x7fff001fefdb = t214;
    *(uint8_t*)0x7fff001fefda = t215;
    *(uint8_t*)0x7fff001fefd9 = t216;
    *(uint64_t*)0x7fff001fefd8 = v12292;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t217;
    *(uint8_t*)0x7fff001fefd6 = t218;
    *(uint8_t*)0x7fff001fefd5 = t219;
    *(uint8_t*)0x7fff001fefd4 = t220;
    *(uint8_t*)0x7fff001fefd3 = t221;
    *(uint8_t*)0x7fff001fefd2 = t222;
    *(uint8_t*)0x7fff001fefd1 = t223;
    *(uint64_t*)0x7fff001fefd0 = v12250;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t224;
    *(uint8_t*)0x7fff001fefce = t225;
    *(uint8_t*)0x7fff001fefcd = t226;
    *(uint8_t*)0x7fff001fefcc = t227;
    *(uint8_t*)0x7fff001fefcb = t228;
    *(uint8_t*)0x7fff001fefca = t229;
    *(uint8_t*)0x7fff001fefc9 = t230;
    *(uint64_t*)0x7fff001fefc8 = v12284;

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
    *(uint8_t*)0x0 = t231;
    *(uint8_t*)0x0 = t231;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t232;
    *(uint8_t*)0x0 = t232;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t233;
    *(uint8_t*)0x0 = t233;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t234;
    *(uint8_t*)0x0 = t234;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t235;
    *(uint8_t*)0x0 = t235;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t236;
    *(uint8_t*)0x0 = t236;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t237;
    *(uint8_t*)0x0 = t237;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t238;
    *(uint8_t*)0x0 = t238;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t239;
    *(uint8_t*)0x0 = t239;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t240;
    *(uint8_t*)0x0 = t240;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t241;
    *(uint8_t*)0x0 = t241;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t242;
    *(uint8_t*)0x0 = t242;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t243;
    *(uint8_t*)0x0 = t243;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t244;
    *(uint8_t*)0x0 = t244;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t245;
    *(uint8_t*)0x0 = t245;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t246;
    *(uint8_t*)0x0 = t246;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t247;
    *(uint8_t*)0x0 = t247;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t248;
    *(uint8_t*)0x0 = t248;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t249;
    *(uint8_t*)0x0 = t249;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t250;
    *(uint8_t*)0x0 = t250;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t251;
    *(uint8_t*)0x0 = t251;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t252;
    *(uint8_t*)0x0 = t252;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t253;
    *(uint8_t*)0x0 = t253;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t254;
    *(uint8_t*)0x0 = t254;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t255;
    *(uint8_t*)0x0 = t255;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t256;
    *(uint8_t*)0x0 = t256;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t257;
    *(uint8_t*)0x0 = t257;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t258;
    *(uint8_t*)0x0 = t258;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t259;
    *(uint8_t*)0x0 = t259;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t260;
    *(uint8_t*)0x0 = t260;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t261;
    *(uint8_t*)0x0 = t261;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t262;
    *(uint8_t*)0x0 = t262;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t263;
    *(uint8_t*)0x0 = t263;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t264;
    *(uint8_t*)0x0 = t264;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t265;
    *(uint8_t*)0x0 = t265;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t266;
    *(uint8_t*)0x0 = t266;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t267;
    *(uint8_t*)0x0 = t267;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t268;
    *(uint8_t*)0x0 = t268;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t269;
    *(uint8_t*)0x0 = t269;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t270;
    *(uint8_t*)0x0 = t270;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t271;
    *(uint8_t*)0x0 = t271;
```
