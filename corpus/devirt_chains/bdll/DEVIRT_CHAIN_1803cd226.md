# Devirtualized pseudocode — chain bdll_1803cd226

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cd226` |
| seed | `0xf53373f18a3af6e5` |
| insns_emulated | `4000` |
| expected_insns | `1167` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfaa644fd0aa07620` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1175 |
| raw mem_writes | 6753 |
| stmts after lifting | 7928 |
| constant-only writes before fold | 7179 |
| constant-only writes after fold  | 7179 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 6430 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xfaa644fd0aa06116
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0xfaa644fd0aa07622
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
    t2 = (v3002 + v2247)
    t3 = (v2992 ^ v2057)
    t4 = zext<?>(v3948)
    t5 = concat(extract<63:8>(v3949), 0x1)
    t6 = (v5543 - v5541)
    t7 = (v5553 + v5545)
    t8 = (v5582 - v5386)
    t9 = (v5584 - v5507)
   t10 = (v5608 + v5600)
   t11 = (v5541 - v5797)
   t12 = (v5813 + v5805)
   t13 = (v7738 & 0xffffffffffffff00)
   t14 = (v7754 * v7747)
   t15 = -(v7476)
   t16 = (v7756 + v7764)
   t17 = (v7764 + v7760)
   t18 = concat(extract<63:8>(v7822), 0x1)
   t19 = (v7894 * v7896)
   t20 = (v7896 - v7902)
   t21 = (v7898 - v7902)
   t22 = (v7934 + v7902)
   t23 = (v7938 - v7934)
   t24 = (v7904 - v7934)
   t25 = (v8234 * v8236)
   t26 = (v8238 - v8002)
   t27 = (v8236 - v8002)
   t28 = -(v8457)
   t29 = (v8473 - v8457)
   t30 = (v8503 * v8457)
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
  t115 = extract<63:56>(v3011)
  t116 = extract<55:48>(v3011)
  t117 = extract<47:40>(v3011)
  t118 = extract<39:32>(v3011)
  t119 = extract<31:24>(v3011)
  t120 = extract<23:16>(v3011)
  t121 = extract<15:8>(v3011)
  t122 = extract<63:56>(v3030)
  t123 = extract<55:48>(v3030)
  t124 = extract<47:40>(v3030)
  t125 = extract<39:32>(v3030)
  t126 = extract<31:24>(v3030)
  t127 = extract<23:16>(v3030)
  t128 = extract<15:8>(v3030)
  t129 = extract<63:56>(v3050)
  t130 = extract<55:48>(v3050)
  t131 = extract<47:40>(v3050)
  t132 = extract<39:32>(v3050)
  t133 = extract<31:24>(v3050)
  t134 = extract<23:16>(v3050)
  t135 = extract<15:8>(v3050)
  t136 = extract<63:56>(v3063)
  t137 = extract<55:48>(v3063)
  t138 = extract<47:40>(v3063)
  t139 = extract<39:32>(v3063)
  t140 = extract<31:24>(v3063)
  t141 = extract<23:16>(v3063)
  t142 = extract<15:8>(v3063)
  t143 = extract<63:56>(v3089)
  t144 = extract<55:48>(v3089)
  t145 = extract<47:40>(v3089)
  t146 = extract<39:32>(v3089)
  t147 = extract<31:24>(v3089)
  t148 = extract<23:16>(v3089)
  t149 = extract<15:8>(v3089)
  t150 = extract<63:56>(v3102)
  t151 = extract<55:48>(v3102)
  t152 = extract<47:40>(v3102)
  t153 = extract<39:32>(v3102)
  t154 = extract<31:24>(v3102)
  t155 = extract<23:16>(v3102)
  t156 = extract<15:8>(v3102)
  t157 = extract<63:56>(v3115)
  t158 = extract<55:48>(v3115)
  t159 = extract<47:40>(v3115)
  t160 = extract<39:32>(v3115)
  t161 = extract<31:24>(v3115)
  t162 = extract<23:16>(v3115)
  t163 = extract<15:8>(v3115)
  t164 = extract<63:56>(v3128)
  t165 = extract<55:48>(v3128)
  t166 = extract<47:40>(v3128)
  t167 = extract<39:32>(v3128)
  t168 = extract<31:24>(v3128)
  t169 = extract<23:16>(v3128)
  t170 = extract<15:8>(v3128)
  t171 = extract<31:24>(v3154)
  t172 = extract<23:16>(v3154)
  t173 = extract<15:8>(v3154)
  t174 = extract<7:0>(v3154)
  t175 = extract<31:0>(v3154)
  t176 = extract<15:0>(v3154)
  t177 = extract<31:0>(v2861)
  t178 = extract<63:56>(v7822)
  t179 = extract<55:48>(v7822)
  t180 = extract<47:40>(v7822)
  t181 = extract<39:32>(v7822)
  t182 = extract<31:24>(v7822)
  t183 = extract<23:16>(v7822)
  t184 = extract<15:8>(v7822)
  t185 = extract<63:56>(v8195)
  t186 = extract<55:48>(v8195)
  t187 = extract<47:40>(v8195)
  t188 = extract<39:32>(v8195)
  t189 = extract<31:24>(v8195)
  t190 = extract<23:16>(v8195)
  t191 = extract<15:8>(v8195)
  t192 = extract<63:56>(v8587)
  t193 = extract<55:48>(v8587)
  t194 = extract<47:40>(v8587)
  t195 = extract<39:32>(v8587)
  t196 = extract<31:24>(v8587)
  t197 = extract<23:16>(v8587)
  t198 = extract<15:8>(v8587)
  t199 = extract<63:56>(v8834)
  t200 = extract<55:48>(v8834)
  t201 = extract<47:40>(v8834)
  t202 = extract<39:32>(v8834)
  t203 = extract<31:24>(v8834)
  t204 = extract<23:16>(v8834)
  t205 = extract<15:8>(v8834)
  t206 = extract<63:56>(v8838)
  t207 = extract<55:48>(v8838)
  t208 = extract<47:40>(v8838)
  t209 = extract<39:32>(v8838)
  t210 = extract<31:24>(v8838)
  t211 = extract<23:16>(v8838)
  t212 = extract<15:8>(v8838)
  t213 = extract<63:56>(v8858)
  t214 = extract<55:48>(v8858)
  t215 = extract<47:40>(v8858)
  t216 = extract<39:32>(v8858)
  t217 = extract<31:24>(v8858)
  t218 = extract<23:16>(v8858)
  t219 = extract<15:8>(v8858)
  t220 = extract<63:56>(v8854)
  t221 = extract<55:48>(v8854)
  t222 = extract<47:40>(v8854)
  t223 = extract<39:32>(v8854)
  t224 = extract<31:24>(v8854)
  t225 = extract<23:16>(v8854)
  t226 = extract<15:8>(v8854)
  t227 = extract<63:56>(v8812)
  t228 = extract<55:48>(v8812)
  t229 = extract<47:40>(v8812)
  t230 = extract<39:32>(v8812)
  t231 = extract<31:24>(v8812)
  t232 = extract<23:16>(v8812)
  t233 = extract<15:8>(v8812)
  t234 = extract<63:56>(v8868)
  t235 = extract<55:48>(v8868)
  t236 = extract<47:40>(v8868)
  t237 = extract<39:32>(v8868)
  t238 = extract<31:24>(v8868)
  t239 = extract<23:16>(v8868)
  t240 = extract<15:8>(v8868)
  t241 = extract<63:56>(v8846)
  t242 = extract<55:48>(v8846)
  t243 = extract<47:40>(v8846)
  t244 = extract<39:32>(v8846)
  t245 = extract<31:24>(v8846)
  t246 = extract<23:16>(v8846)
  t247 = extract<15:8>(v8846)
  t248 = concat(v1027, v1025)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e4bb41: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816ca1e6: mov rbp, rsp
    rbp = v2770;

    // 0x1816ca1f0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1816ca1fb: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1816ca237: setb bl
    rbx = t1;

    // 0x1816ca24f: mov rdi, rdx
    rdi = v2884;

    // 0x1816ca256: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1816ca270: mov rsi, rdx
    rsi = v2918;

    // 0x1816ca28a: mov rcx, r10
    rcx = v2933;

    // 0x1816ca2a4: add rax, rdx
    rax = v2965;

    // 0x1816ca2ce: mov r11, r9
    r11 = v2805;

    // 0x1816ca2d1: add rcx, qword ptr [r12 + 0xf0]
    rcx = t2;

    // 0x1816ca2dd: xor rdx, qword ptr [r12 + 0x178]
    rdx = t3;

    // 0x1816ca2f5: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1816ca301: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1816ca30a: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1816ca313: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1816ca31f: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1816ca32e: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1816ca33d: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1816ca35b: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1816ca363: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1816ca38a: mov rdx, r10
    rdx = v2933;

    // 0x1816ca3a4: add rax, r9
    rax = v3223;

    // 0x1816ca3c2: mov rdx, r10
    rdx = v2933;

    // 0x1816ca3dc: add rax, r9
    rax = v3293;

    // 0x1816ca3fa: mov rdx, r10
    rdx = v2933;

    // 0x1816ca414: add rax, r9
    rax = v3363;

    // 0x1816ca432: mov rdx, r10
    rdx = v2933;

    // 0x1816ca44c: add rax, r9
    rax = v3433;

    // 0x1816ca46a: mov rdx, r10
    rdx = v2933;

    // 0x1816ca484: add rax, r9
    rax = v3503;

    // 0x1816ca4a2: mov rdx, r10
    rdx = v2933;

    // 0x1816ca4bc: add rax, r9
    rax = v3573;

    // 0x1816ca4d9: mov rdx, r10
    rdx = v2933;

    // 0x1816ca4f3: add rax, r9
    rax = v3631;

    // 0x1816ca511: mov rdx, r10
    rdx = v2933;

    // 0x1816ca52b: add rax, r9
    rax = v3687;

    // 0x1816ca549: mov rdx, r10
    rdx = v2933;

    // 0x1816ca563: add rax, r9
    rax = v3757;

    // 0x1816ca581: mov rdx, r10
    rdx = v2933;

    // 0x1816ca59f: add rax, r9
    rax = v3838;

    // 0x1816ca5bc: mov rdx, r10
    rdx = v2933;

    // 0x1816ca5d6: add rax, r9
    rax = v3896;

    // 0x1816ca5f4: mov rcx, r10
    rcx = v2933;

    // 0x1816ca607: mov ecx, ebx
    rcx = t4;

    // 0x1816ca609: or cl, dil
    rcx = t5;

    // 0x1816ca613: imul rdx, rcx
    rdx = v3940;

    // 0x1816ca617: mov rdi, r8
    rdi = v2899;

    // 0x1816ca63f: mov r9, r11
    r9 = v3009;

    // 0x1816ca660: mov rcx, rsi
    rcx = v4006;

    // 0x1816ca678: sub rdx, rsi
    rdx = v4077;

    // 0x1816ca68b: mov r14, r9
    r14 = v4017;

    // 0x1816ca68e: mov rax, rsi
    rax = v4006;

    // 0x1816ca6aa: mov rcx, rsi
    rcx = v4006;

    // 0x1816ca6ad: mov r13, rsi
    r13 = v4006;

    // 0x1816ca6c2: mov r12, rcx
    r12 = v4168;

    // 0x1816ca6c5: mov r9, rcx
    r9 = v4168;

    // 0x1816ca6c8: xor r12, rsi
    r12 = v4179;

    // 0x1816ca6cf: mov rcx, r12
    rcx = v4203;

    // 0x1816ca6d6: mov rdx, r12
    rdx = v4203;

    // 0x1816ca6f8: mov r12, r9
    r12 = v4194;

    // 0x1816ca6fb: mov rsi, r9
    rsi = v4194;

    // 0x1816ca6fe: xor r12, rdi
    r12 = v4259;

    // 0x1816ca705: mov rcx, r12
    rcx = v4272;

    // 0x1816ca70c: mov rax, r12
    rax = v4272;

    // 0x1816ca72e: xor r9, rdi
    r9 = v4319;

    // 0x1816ca735: mov rcx, r9
    rcx = v4339;

    // 0x1816ca73c: mov r12, r9
    r12 = v4339;

    // 0x1816ca777: xor rsi, rdi
    rsi = v4411;

    // 0x1816ca77e: mov rcx, rsi
    rcx = v4420;

    // 0x1816ca785: mov r12, rsi
    r12 = v4420;

    // 0x1816ca7d8: imul r15, rax
    r15 = v4050;

    // 0x1816ca7e8: mov rax, r10
    rax = v2933;

    // 0x1816ca7ee: sub rax, rdx
    rax = v4593;

    // 0x1816ca7fe: mov r9, qword ptr [rbp - 0x30]
    r9 = v2899;

    // 0x1816ca805: add r11, rdx
    r11 = v4621;

    // 0x1816ca80d: add r11, rcx
    r11 = v4629;

    // 0x1816ca83b: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4672;

    // 0x1816ca85d: mov rdi, r12
    rdi = v4651;

    // 0x1816ca860: xor rdi, rsi
    rdi = v4709;

    // 0x1816ca867: mov rcx, rdi
    rcx = v4720;

    // 0x1816ca86e: mov rax, rdi
    rax = v4720;

    // 0x1816ca899: mov rdi, r12
    rdi = v4651;

    // 0x1816ca89c: xor rdi, rsi
    rdi = v4778;

    // 0x1816ca8a3: mov rcx, rdi
    rcx = v4789;

    // 0x1816ca8aa: mov rdx, rdi
    rdx = v4789;

    // 0x1816ca8c8: mov rdi, r12
    rdi = v4651;

    // 0x1816ca8cb: xor rdi, rsi
    rdi = v4836;

    // 0x1816ca8d2: mov rcx, rdi
    rcx = v4847;

    // 0x1816ca8d9: mov r9, rdi
    r9 = v4847;

    // 0x1816ca914: mov rdi, r12
    rdi = v4651;

    // 0x1816ca917: xor rdi, rsi
    rdi = v4919;

    // 0x1816ca91e: mov rcx, rdi
    rcx = v4930;

    // 0x1816ca925: mov r9, rdi
    r9 = v4930;

    // 0x1816ca960: mov r10, qword ptr [rbp - 0x20]
    r10 = v4021;

    // 0x1816ca96e: mov rdi, r12
    rdi = v4651;

    // 0x1816ca975: mov r13, rdi
    r13 = v5026;

    // 0x1816caa01: imul r10, rax
    r10 = v5007;

    // 0x1816caa0f: mov rbx, r14
    rbx = v4103;

    // 0x1816caa28: mov r12, qword ptr [rbp - 0x10]
    r12 = v2920;

    // 0x1816caa30: mov r13, qword ptr [rbp - 0x50]
    r13 = v2933;

    // 0x1816caa37: sub r15, rdx
    r15 = v5362;

    // 0x1816caa3d: mov r14, qword ptr [rbp - 0x30]
    r14 = v2899;

    // 0x1816caa47: add rcx, rdx
    rcx = v5396;

    // 0x1816caa4a: mov r11, qword ptr [rbp - 0x38]
    r11 = v2884;

    // 0x1816caa52: add rcx, r15
    rcx = v5404;

    // 0x1816caa77: mov rcx, r13
    rcx = v5360;

    // 0x1816caa8a: mov r10, qword ptr [rbp - 0x18]
    r10 = v3958;

    // 0x1816caa8e: imul rdx, r10
    rdx = v5462;

    // 0x1816caad0: mov r9, qword ptr [rbp - 0x60]
    r9 = v3011;

    // 0x1816caadb: sub rsi, r9
    rsi = t6;

    // 0x1816caae8: add rax, rsi
    rax = t7;

    // 0x1816caaeb: mov r15, qword ptr [rbp - 0x70]
    r15 = v3156;

    // 0x1816caafd: lea rsi, [rax + r9]
    rsi = v5541;

    // 0x1816cab01: sub rsi, r14
    rsi = t8;

    // 0x1816cab04: sub rsi, rdx
    rsi = t9;

    // 0x1816cab07: sub rsi, rcx
    rsi = v5592;

    // 0x1816cab14: add rdi, rsi
    rdi = t10;

    // 0x1816cab17: add rcx, rdx
    rcx = v5507;

    // 0x1816cab1e: mov rdx, r13
    rdx = v5360;

    // 0x1816cab24: sub rdx, rdi
    rdx = v5632;

    // 0x1816cab37: add rcx, rdi
    rcx = v5658;

    // 0x1816cab3a: mov r8, qword ptr [rbp - 0x28]
    r8 = v2838;

    // 0x1816cab42: add rcx, rsi
    rcx = v5666;

    // 0x1816cab60: mov rsi, r13
    rsi = v5360;

    // 0x1816cab73: imul rdx, r10
    rdx = v5713;

    // 0x1816cab8b: mov r13, rdi
    r13 = v5690;

    // 0x1816cabb9: add rcx, r10
    rcx = v5756;

    // 0x1816cabbc: sub r9, rcx
    r9 = t11;

    // 0x1816cabc9: add rdx, r9
    rdx = t12;

    // 0x1816cabcc: add rdx, rax
    rdx = v5815;

    // 0x1816cabdc: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3076;

    // 0x1816cabea: add rcx, rdx
    rcx = v5797;

    // 0x1816cabed: sub rsi, rdx
    rsi = v5850;

    // 0x1816cac2b: mov rsi, r15
    rsi = v5563;

    // 0x1816cac31: sub rsi, rdi
    rsi = v5930;

    // 0x1816cac56: add rdi, rsi
    rdi = v5958;

    // 0x1816cac59: add rdi, r9
    rdi = v5981;

    // 0x1816cacee: mov r8, qword ptr [rbp - 0x58]
    r8 = v4194;

    // 0x1816cacf2: mov rdi, r8
    rdi = v6156;

    // 0x1816cacf5: xor rdi, rsi
    rdi = v6154;

    // 0x1816cacfc: mov rcx, rdi
    rcx = v6167;

    // 0x1816cad03: mov rdx, rdi
    rdx = v6167;

    // 0x1816cad17: mov r10, r8
    r10 = v6156;

    // 0x1816cad1a: xor r10, r9
    r10 = v6196;

    // 0x1816cad21: mov rcx, r10
    rcx = v6207;

    // 0x1816cad28: mov rax, r10
    rax = v6207;

    // 0x1816cad2f: shr rax, cl
    rax = v6222;

    // 0x1816cad5a: mov rdi, r8
    rdi = v6156;

    // 0x1816cad5d: xor rdi, rdx
    rdi = v6274;

    // 0x1816cad64: mov rcx, rdi
    rcx = v6285;

    // 0x1816cad6b: mov r9, rdi
    r9 = v6285;

    // 0x1816cad99: xor r8, rsi
    r8 = v6348;

    // 0x1816cada0: mov rcx, r8
    rcx = v6357;

    // 0x1816cada7: mov rdi, r8
    rdi = v6357;

    // 0x1816cadcd: mov r14, rcx
    r14 = v6415;

    // 0x1816cadeb: mov rdi, r13
    rdi = v5754;

    // 0x1816cadee: xor rdi, rsi
    rdi = v6455;

    // 0x1816cadf5: mov rcx, rdi
    rcx = v6466;

    // 0x1816cadfc: mov rax, rdi
    rax = v6466;

    // 0x1816cae0c: mov r12, rcx
    r12 = v6497;

    // 0x1816cae24: mov rsi, r13
    rsi = v5754;

    // 0x1816cae27: xor rsi, rdx
    rsi = v6528;

    // 0x1816cae2e: mov rcx, rsi
    rcx = v6539;

    // 0x1816cae35: mov rdi, rsi
    rdi = v6539;

    // 0x1816cae60: mov r9, r13
    r9 = v5754;

    // 0x1816cae6a: xor r9, rdi
    r9 = v6595;

    // 0x1816cae71: mov rcx, r9
    rcx = v6617;

    // 0x1816cae78: mov rsi, r9
    rsi = v6617;

    // 0x1816cae96: xor r13, rdi
    r13 = v6664;

    // 0x1816cae9d: mov rcx, r13
    rcx = v6673;

    // 0x1816caea4: mov r10, r13
    r10 = v6673;

    // 0x1816caebb: or rcx, rdx
    rcx = v6588;

    // 0x1816caed5: or r12, r14
    r12 = v6422;

    // 0x1816caf02: mov r14, r12
    r14 = v6745;

    // 0x1816caf13: add rdi, r14
    rdi = v6790;

    // 0x1816caf28: or rax, rcx
    rax = v6711;

    // 0x1816caf33: mov r9, r15
    r9 = v5563;

    // 0x1816caf43: sub r14, rdi
    r14 = v6786;

    // 0x1816caf50: add r10, r14
    r10 = v6874;

    // 0x1816caf57: mov rax, r14
    rax = v6866;

    // 0x1816caf5a: sub rax, r10
    rax = v6888;

    // 0x1816caf67: add r11, rax
    r11 = v6898;

    // 0x1816caf74: mov r13, r9
    r13 = v6839;

    // 0x1816caf77: xor r13, r15
    r13 = v6908;

    // 0x1816caf7e: mov rcx, r13
    rcx = v6919;

    // 0x1816caf85: mov rsi, r13
    rsi = v6919;

    // 0x1816caf9c: mov r12, r9
    r12 = v6839;

    // 0x1816caf9f: xor r12, rdx
    r12 = v6955;

    // 0x1816cafa6: mov rcx, r12
    rcx = v6966;

    // 0x1816cafad: mov r13, r12
    r13 = v6966;

    // 0x1816cafcf: mov r15, r9
    r15 = v6839;

    // 0x1816cafd2: xor r15, rdx
    r15 = v7017;

    // 0x1816cafd9: mov rcx, r15
    rcx = v7028;

    // 0x1816cafe0: mov r12, r15
    r12 = v7028;

    // 0x1816cb00e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2838;

    // 0x1816cb034: mov r12, r9
    r12 = v6839;

    // 0x1816cb037: xor r12, rdx
    r12 = v7128;

    // 0x1816cb03e: mov rcx, r12
    rcx = v7139;

    // 0x1816cb045: mov r13, r12
    r13 = v7139;

    // 0x1816cb06e: mov rbx, rax
    rbx = v7210;

    // 0x1816cb07b: mov rax, r9
    rax = v6839;

    // 0x1816cb07e: xor rax, rdx
    rax = v7214;

    // 0x1816cb085: mov rcx, rax
    rcx = v7225;

    // 0x1816cb08c: mov r13, rax
    r13 = v7225;

    // 0x1816cb0a6: add r13, r14
    r13 = v7274;

    // 0x1816cb0a9: sub r13, r10
    r13 = v7281;

    // 0x1816cb0ac: sub r13, r11
    r13 = v7289;

    // 0x1816cb0bc: add r8, qword ptr [rbp - 0x90]
    r8 = v2792;

    // 0x1816cb0c3: add r8, qword ptr [rbp - 0x98]
    r8 = v7315;

    // 0x1816cb0ca: add r8, r10
    r8 = v7323;

    // 0x1816cb0cd: add r8, r11
    r8 = v7331;

    // 0x1816cb0e1: mov r12, rbx
    r12 = v7256;

    // 0x1816cb0eb: add rcx, rax
    rcx = v7349;

    // 0x1816cb0f2: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3050;

    // 0x1816cb0f9: mov rsi, r14
    rsi = v7393;

    // 0x1816cb0fc: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5754;

    // 0x1816cb103: sub rsi, rbx
    rsi = v7395;

    // 0x1816cb116: mov r13, qword ptr [rbp - 0xa0]
    r13 = v6848;

    // 0x1816cb11d: or rax, r13
    rax = v7420;

    // 0x1816cb12a: mov r8, r9
    r8 = v6839;

    // 0x1816cb12d: xor r8, rdi
    r8 = v7436;

    // 0x1816cb134: mov rcx, r8
    rcx = v7447;

    // 0x1816cb13b: mov rdx, r8
    rdx = v7447;

    // 0x1816cb145: imul rax, rsi
    rax = v7399;

    // 0x1816cb15a: mov rdi, r9
    rdi = v6839;

    // 0x1816cb15d: mov r10, r9
    r10 = v6839;

    // 0x1816cb160: xor rdi, rsi
    rdi = v7491;

    // 0x1816cb167: mov rcx, rdi
    rcx = v7504;

    // 0x1816cb16e: mov r8, rdi
    r8 = v7504;

    // 0x1816cb199: xor r9, r8
    r9 = v7560;

    // 0x1816cb1a0: mov rcx, r9
    rcx = v7569;

    // 0x1816cb1a7: mov rdi, r9
    rdi = v7569;

    // 0x1816cb1c5: mov r9, r10
    r9 = v7495;

    // 0x1816cb1c8: xor r9, r8
    r9 = v7616;

    // 0x1816cb1cf: mov rcx, r9
    rcx = v7627;

    // 0x1816cb1d6: mov r11, r9
    r11 = v7627;

    // 0x1816cb1ed: or rcx, rsi
    rcx = v7553;

    // 0x1816cb207: mov rsi, rbx
    rsi = v7397;

    // 0x1816cb20d: mov rdi, rsi
    rdi = v7701;

    // 0x1816cb216: or rdx, rcx
    rdx = v7665;

    // 0x1816cb21d: mov rdx, r14
    rdx = v7393;

    // 0x1816cb220: and rdx, 0xffffffffffffff00
    rdx = t13;

    // 0x1816cb227: or rdx, rsi
    rdx = v7740;

    // 0x1816cb234: imul rcx, rdx
    rcx = t14;

    // 0x1816cb238: mov rsi, rdx
    rsi = v7747;

    // 0x1816cb23b: mov rdx, rdi
    rdx = v7709;

    // 0x1816cb23e: sub rdx, rax
    rdx = t15;

    // 0x1816cb241: add rcx, rdx
    rcx = t16;

    // 0x1816cb244: add rdx, rsi
    rdx = t17;

    // 0x1816cb247: mov r9, qword ptr [rbp - 0xa8]
    r9 = v7102;

    // 0x1816cb252: sub rdx, rcx
    rdx = v7780;

    // 0x1816cb255: add rax, rbx
    rax = v7476;

    // 0x1816cb258: add rax, rcx
    rax = v7802;

    // 0x1816cb25f: add rax, rdx
    rax = v7810;

    // 0x1816cb262: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2673;

    // 0x1816cb266: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7374;

    // 0x1816cb271: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4551;

    // 0x1816cb27a: mov al, byte ptr [rbp - 1]
    rax = t18;

    // 0x1816cb286: mov rcx, rdx
    rcx = v7885;

    // 0x1816cb293: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3063;

    // 0x1816cb297: imul rax, rdx
    rax = t19;

    // 0x1816cb29b: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3115;

    // 0x1816cb2a2: sub rdx, rsi
    rdx = t20;

    // 0x1816cb2ac: mov r11, qword ptr [rbp - 0x50]
    r11 = v6800;

    // 0x1816cb2b0: or rcx, r11
    rcx = v7912;

    // 0x1816cb2b3: imul rcx, rdx
    rcx = v7904;

    // 0x1816cb2b7: sub rax, rsi
    rax = t21;

    // 0x1816cb2ba: lea r14, [rcx + rsi]
    r14 = t22;

    // 0x1816cb2be: sub rax, rcx
    rax = t23;

    // 0x1816cb2c1: sub rdx, rcx
    rdx = t24;

    // 0x1816cb2c8: mov r10, r13
    r10 = v7427;

    // 0x1816cb2cb: add r14, rax
    r14 = v7946;

    // 0x1816cb2ce: sub rdx, rax
    rdx = v7956;

    // 0x1816cb2d1: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3141;

    // 0x1816cb2d8: mov rax, qword ptr [rbp - 0xc0]
    rax = v5428;

    // 0x1816cb2df: sub rdi, rax
    rdi = v7986;

    // 0x1816cb2e2: imul rdi, qword ptr [rbp - 0x20]
    rdi = v7990;

    // 0x1816cb2e7: add rdi, rax
    rdi = v7998;

    // 0x1816cb2fc: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5958;

    // 0x1816cb300: mov r15, rsi
    r15 = v8022;

    // 0x1816cb306: mov r13, qword ptr [rbp - 0x10]
    r13 = v6745;

    // 0x1816cb30e: mov r12, rbx
    r12 = v7397;

    // 0x1816cb311: sub rsi, rbx
    rsi = v8022;

    // 0x1816cb33c: lea rax, [r8 + r13]
    rax = v8086;

    // 0x1816cb348: sub r13, rax
    r13 = v8082;

    // 0x1816cb355: add rbx, r13
    rbx = v8113;

    // 0x1816cb35c: sub r13, rbx
    r13 = v8105;

    // 0x1816cb369: add rsi, r13
    rsi = v8135;

    // 0x1816cb370: sub r13, rsi
    r13 = v8127;

    // 0x1816cb373: add r13, r8
    r13 = v8086;

    // 0x1816cb376: mov r8, qword ptr [rbp - 0xb8]
    r8 = v7256;

    // 0x1816cb385: or r8, r9
    r8 = v7788;

    // 0x1816cb388: mov r13, r9
    r13 = v7788;

    // 0x1816cb38f: add rdx, r14
    rdx = v7970;

    // 0x1816cb392: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x1816cb39a: mov rdx, r12
    rdx = v8040;

    // 0x1816cb3a0: sub rdx, r15
    rdx = v8218;

    // 0x1816cb3ad: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3089;

    // 0x1816cb3b4: imul r9, r14
    r9 = t25;

    // 0x1816cb3b8: sub r9, rdi
    r9 = t26;

    // 0x1816cb3bb: sub r9, r15
    r9 = v8242;

    // 0x1816cb3be: sub r14, rdi
    r14 = t27;

    // 0x1816cb3c1: sub r14, r15
    r14 = v8258;

    // 0x1816cb3c4: add r15, rdi
    r15 = v8002;

    // 0x1816cb3cb: sub r9, rdx
    r9 = v8250;

    // 0x1816cb3ce: sub r14, rdx
    r14 = v8266;

    // 0x1816cb3d1: add r15, rdx
    r15 = v8274;

    // 0x1816cb3d4: mov rdi, r10
    rdi = v7968;

    // 0x1816cb3db: sub r14, r9
    r14 = v8294;

    // 0x1816cb3de: add r15, r9
    r15 = v8302;

    // 0x1816cb3e5: add r15, r14
    r15 = v8324;

    // 0x1816cb3e8: mov r9, rax
    r9 = v8203;

    // 0x1816cb3ef: mov r10, qword ptr [rbp - 0x38]
    r10 = v7701;

    // 0x1816cb3f3: mov rax, qword ptr [rbp - 0x18]
    rax = v8050;

    // 0x1816cb3f7: sub r10, rax
    r10 = v8357;

    // 0x1816cb3fa: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3030;

    // 0x1816cb401: add rdx, r10
    rdx = v8369;

    // 0x1816cb404: add r10, qword ptr [rbp - 0xe8]
    r10 = v3102;

    // 0x1816cb40b: mov r14, r11
    r14 = v7925;

    // 0x1816cb412: mov r15, rdi
    r15 = v8310;

    // 0x1816cb415: mov rcx, rdi
    rcx = v8310;

    // 0x1816cb418: or rcx, r8
    rcx = v8182;

    // 0x1816cb41b: sub r10, rdx
    r10 = v8379;

    // 0x1816cb422: mov rcx, rax
    rcx = v8359;

    // 0x1816cb425: mov rdi, r12
    rdi = v8040;

    // 0x1816cb428: add rcx, r12
    rcx = v8040;

    // 0x1816cb42b: add rcx, rdx
    rcx = v8389;

    // 0x1816cb42e: add rcx, r10
    rcx = v8412;

    // 0x1816cb438: mov r12, r9
    r12 = v8344;

    // 0x1816cb43b: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3128;

    // 0x1816cb442: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5026;

    // 0x1816cb449: sub rcx, rdx
    rcx = t28;

    // 0x1816cb451: mov r9, qword ptr [rbp - 0x88]
    r9 = v3141;

    // 0x1816cb458: sub r9, rdx
    r9 = t29;

    // 0x1816cb45b: sub r9, rcx
    r9 = v8475;

    // 0x1816cb463: add r9, rcx
    r9 = v8469;

    // 0x1816cb470: imul rcx, rdx
    rcx = t30;

    // 0x1816cb474: add rdx, r9
    rdx = v8457;

    // 0x1816cb477: sub rcx, r9
    rcx = v8505;

    // 0x1816cb47d: mov r11, r9
    r11 = v8525;

    // 0x1816cb484: add rdx, r11
    rdx = v8509;

    // 0x1816cb487: sub rcx, r11
    rcx = v8517;

    // 0x1816cb48a: sub r9, r11
    r9 = v8525;

    // 0x1816cb491: add rdx, rcx
    rdx = v8539;

    // 0x1816cb494: sub r9, rcx
    r9 = v8555;

    // 0x1816cb49b: add r9, rdx
    r9 = v8567;

    // 0x1816cb4a6: or r8, r14
    r8 = v8387;

    // 0x1816cb4a9: or r8, qword ptr [rbp - 0x48]
    r8 = v7912;

    // 0x1816cb4ad: or r8, r15
    r8 = v8613;

    // 0x1816cb4b0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3156;

    // 0x1816cb4b4: sub rcx, rdi
    rcx = v8627;

    // 0x1816cb4bb: add r8, rdi
    r8 = v8418;

    // 0x1816cb4d0: mov r8, qword ptr [rbp - 0x90]
    r8 = v2792;

    // 0x1816cb4eb: add rdx, rcx
    rdx = v8678;

    // 0x1816cb50b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8065;

    // 0x1816cb50f: add rcx, qword ptr [rbp - 0x80]
    rcx = v3076;

    // 0x1816cb513: add rcx, qword ptr [rbp - 0x68]
    rcx = v8728;

    // 0x1816cb517: add rcx, rbx
    rcx = v8736;

    // 0x1816cb51a: add rcx, rsi
    rcx = v8744;

    // 0x1816cb51d: add rcx, qword ptr [rbp - 0x10]
    rcx = v8752;

    // 0x1816cb539: pop rbp
    rbp = v2057;

    // 0x1803af645: mov rsp, r12
    rsp = v8455;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7822;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8195;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8336;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8436;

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
    r9 = v8587;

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
    rax = v8641;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801a1b59: mov rsi, rdx
    rsi = v8828;

    // 0x1801a1b5c: mov rdi, rcx
    rdi = v8826;

    // 0x1801a1b6d: mov r12, rdx
    r12 = v9000;

    // 0x1801a1b74: mov rcx, rdx
    rcx = v9000;

    // 0x1801a1b7e: xor r12, rdx
    r12 = v9022;

    // 0x1801a1b85: xor r12, rsi
    r12 = v9036;

    // 0x1801a1b96: mov rcx, rdi
    rcx = v8996;

    // 0x18022df34: mov rax, rcx
    rax = v9066;

    // 0x18022df50: mov rax, rcx
    rax = v9099;

    // 0x1801a1bc0: xor rcx, rdx
    rcx = v9134;

    // 0x1801a1bc6: cmovb rcx, rax
    rcx = v9121;

    // 0x1801a1be8: movabs rbp, 0x8210dca0a581a152
    rbp = 0x8210dca0a581a152;

    // 0x1801a1c24: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801a1c40: mov r15, qword ptr [rdx + rax]
    r15 = 0x0;

    // 0x1801a1c4f: neg r13
    r13 = 0x0;

    // 0x1801a1c52: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x1801a1c6e: xor rdi, rsi
    rdi = v9260;

    // 0x1801a1c71: xor rdi, rax
    rdi = v9262;

    // 0x1801a1c84: sub rax, r8
    rax = v9280;

    // 0x1801a1c87: mov r8, rdi
    r8 = v9269;

    // 0x1801a1c8a: call rax
    rsp = 0x7fff001fef68;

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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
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
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t108;
    *(uint8_t*)0x7fff001fefbe = t109;
    *(uint8_t*)0x7fff001fefbd = t110;
    *(uint8_t*)0x7fff001fefbc = t111;
    *(uint8_t*)0x7fff001fefbb = t112;
    *(uint8_t*)0x7fff001fefba = t113;
    *(uint8_t*)0x7fff001fefb9 = t114;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803cd23d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e4bb52: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e4bb63: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816ca1e5: push rbp
    *(uint8_t*)0x7fff001fee37 = t108;
    *(uint8_t*)0x7fff001fee36 = t109;
    *(uint8_t*)0x7fff001fee35 = t110;
    *(uint8_t*)0x7fff001fee34 = t111;
    *(uint8_t*)0x7fff001fee33 = t112;
    *(uint8_t*)0x7fff001fee32 = t113;
    *(uint8_t*)0x7fff001fee31 = t114;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816ca1f4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xc5;
    *(uint8_t*)0x7fff001feda6 = 0x9f;
    *(uint8_t*)0x7fff001feda5 = 0xcd;
    *(uint8_t*)0x7fff001feda4 = 0x4e;
    *(uint8_t*)0x7fff001feda3 = 0x4;
    *(uint8_t*)0x7fff001feda2 = 0x16;
    *(uint8_t*)0x7fff001feda1 = 0x7c;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x1816ca20d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x935491841f21e3a9;

    // 0x1816ca210: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1816ca220: cmp r9, rax
    *(bytes<0>*)<sym> = 0x71501d213fca20be;

    // 0x1816ca226: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2838;

    // 0x1816ca234: cmp r9, rax
    *(bytes<0>*)<sym> = 0xec8faf9f96bb936b;

    // 0x1816ca23a: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1816ca249: cmp r9, rax
    *(bytes<0>*)<sym> = 0x935491841f21e3aa;

    // 0x1816ca252: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2884;

    // 0x1816ca26a: cmp r9, rax
    *(bytes<0>*)<sym> = 0xec8faf9f96bb936c;

    // 0x1816ca2d9: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t115;
    *(uint8_t*)0x7fff001fedd6 = t116;
    *(uint8_t*)0x7fff001fedd5 = t117;
    *(uint8_t*)0x7fff001fedd4 = t118;
    *(uint8_t*)0x7fff001fedd3 = t119;
    *(uint8_t*)0x7fff001fedd2 = t120;
    *(uint8_t*)0x7fff001fedd1 = t121;
    *(uint64_t*)0x7fff001fedd0 = v3011;

    // 0x1816ca2e5: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t122;
    *(uint8_t*)0x7fff001fed46 = t123;
    *(uint8_t*)0x7fff001fed45 = t124;
    *(uint8_t*)0x7fff001fed44 = t125;
    *(uint8_t*)0x7fff001fed43 = t126;
    *(uint8_t*)0x7fff001fed42 = t127;
    *(uint8_t*)0x7fff001fed41 = t128;
    *(uint64_t*)0x7fff001fed40 = v3030;

    // 0x1816ca2fa: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t129;
    *(uint8_t*)0x7fff001fed66 = t130;
    *(uint8_t*)0x7fff001fed65 = t131;
    *(uint8_t*)0x7fff001fed64 = t132;
    *(uint8_t*)0x7fff001fed63 = t133;
    *(uint8_t*)0x7fff001fed62 = t134;
    *(uint8_t*)0x7fff001fed61 = t135;
    *(uint64_t*)0x7fff001fed60 = v3050;

    // 0x1816ca306: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t136;
    *(uint8_t*)0x7fff001fedce = t137;
    *(uint8_t*)0x7fff001fedcd = t138;
    *(uint8_t*)0x7fff001fedcc = t139;
    *(uint8_t*)0x7fff001fedcb = t140;
    *(uint8_t*)0x7fff001fedca = t141;
    *(uint8_t*)0x7fff001fedc9 = t142;
    *(uint64_t*)0x7fff001fedc8 = v3063;

    // 0x1816ca30f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v3076;

    // 0x1816ca318: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t143;
    *(uint8_t*)0x7fff001fed56 = t144;
    *(uint8_t*)0x7fff001fed55 = t145;
    *(uint8_t*)0x7fff001fed54 = t146;
    *(uint8_t*)0x7fff001fed53 = t147;
    *(uint8_t*)0x7fff001fed52 = t148;
    *(uint8_t*)0x7fff001fed51 = t149;
    *(uint64_t*)0x7fff001fed50 = v3089;

    // 0x1816ca327: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t150;
    *(uint8_t*)0x7fff001fed4e = t151;
    *(uint8_t*)0x7fff001fed4d = t152;
    *(uint8_t*)0x7fff001fed4c = t153;
    *(uint8_t*)0x7fff001fed4b = t154;
    *(uint8_t*)0x7fff001fed4a = t155;
    *(uint8_t*)0x7fff001fed49 = t156;
    *(uint64_t*)0x7fff001fed48 = v3102;

    // 0x1816ca336: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t157;
    *(uint8_t*)0x7fff001fed5e = t158;
    *(uint8_t*)0x7fff001fed5d = t159;
    *(uint8_t*)0x7fff001fed5c = t160;
    *(uint8_t*)0x7fff001fed5b = t161;
    *(uint8_t*)0x7fff001fed5a = t162;
    *(uint8_t*)0x7fff001fed59 = t163;
    *(uint64_t*)0x7fff001fed58 = v3115;

    // 0x1816ca345: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t164;
    *(uint8_t*)0x7fff001fed3e = t165;
    *(uint8_t*)0x7fff001fed3d = t166;
    *(uint8_t*)0x7fff001fed3c = t167;
    *(uint8_t*)0x7fff001fed3b = t168;
    *(uint8_t*)0x7fff001fed3a = t169;
    *(uint8_t*)0x7fff001fed39 = t170;
    *(uint64_t*)0x7fff001fed38 = v3128;

    // 0x1816ca354: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v3141;

    // 0x1816ca36b: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3156;

    // 0x1816ca379: movups xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint8_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint128_t*)0x7fff001ff100 = 0x0;

    // 0x1816ca3b1: movups xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint8_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint128_t*)0x7fff001ff110 = 0x0;

    // 0x1816ca3e9: movups xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint8_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint128_t*)0x7fff001ff120 = 0x0;

    // 0x1816ca421: movups xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint8_t*)0x7fff001ff138 = 0x0;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint128_t*)0x7fff001ff130 = 0x0;

    // 0x1816ca459: movups xmmword ptr [rdx + rax], xmm0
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
    *(uint128_t*)0x7fff001ff140 = 0x0;

    // 0x1816ca491: movups xmmword ptr [rdx + rax], xmm0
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
    *(uint128_t*)0x7fff001ff150 = 0x0;

    // 0x1816ca4c9: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff163 = t171;
    *(uint8_t*)0x7fff001ff162 = t172;
    *(uint8_t*)0x7fff001ff161 = t173;
    *(uint8_t*)0x7fff001ff160 = t174;
    *(uint32_t*)0x7fff001ff160 = t175;

    // 0x1816ca500: mov word ptr [rdx + rax], cx
    *(uint8_t*)0x7fff001ff165 = t173;
    *(uint8_t*)0x7fff001ff164 = t174;
    *(uint16_t*)0x7fff001ff164 = t176;

    // 0x1816ca538: movups xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint8_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint128_t*)0x7fff001ff080 = 0x0;

    // 0x1816ca570: movups xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint8_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint128_t*)0x7fff001ff090 = 0x0;

    // 0x1816ca598: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2920;

    // 0x1816ca5ac: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff0a3 = t171;
    *(uint8_t*)0x7fff001ff0a2 = t172;
    *(uint8_t*)0x7fff001ff0a1 = t173;
    *(uint8_t*)0x7fff001ff0a0 = t174;
    *(uint32_t*)0x7fff001ff0a0 = t175;

    // 0x1816ca5e3: mov word ptr [rdx + rax], cx
    *(uint8_t*)0x7fff001ff0a5 = t173;
    *(uint8_t*)0x7fff001ff0a4 = t174;
    *(uint16_t*)0x7fff001ff0a4 = t176;

    // 0x1816ca607: mov ecx, ebx
    *(bytes<0>*)<sym> = t177;

    // 0x1816ca60f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3958;

    // 0x1816ca61a: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2899;

    // 0x1816ca64c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4021;

    // 0x1816ca695: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1816ca69c: cmp rdx, rcx
    *(bytes<0>*)<sym> = v4087;

    // 0x1816ca6be: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1816ca72a: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4194;

    // 0x1816ca7d4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4551;

    // 0x1816ca7e4: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2933;

    // 0x1816ca99f: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5026;

    // 0x1816ca9a8: cmp eax, esi
    *(bytes<0>*)<sym> = 0x8;

    // 0x1816ca9b8: mov qword ptr [rax + r11], r8
    *(uint64_t*)0x7fff001fed20 = v4759;

    // 0x1816ca9c2: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816ca9d2: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816ca9fd: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5300;

    // 0x1816caa63: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5428;

    // 0x1816caaa2: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fed20 = v5428;

    // 0x1816cab87: mov qword ptr [rdx + rcx], rdi
    *(uint64_t*)0x7fff001fed20 = v5690;

    // 0x1816cac4e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5958;

    // 0x1816cac60: mov qword ptr [rax + rcx], rdi
    *(uint64_t*)0x7fff001fed20 = v5989;

    // 0x1816cacb3: movdqu xmmword ptr [rcx + r10], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0xe9;
    *(uint8_t*)0x7fff001fed26 = 0x1a;
    *(uint8_t*)0x7fff001fed25 = 0x74;
    *(uint8_t*)0x7fff001fed24 = 0x53;
    *(uint8_t*)0x7fff001fed23 = 0xa8;
    *(uint8_t*)0x7fff001fed22 = 0x17;
    *(uint8_t*)0x7fff001fed21 = 0x52;
    *(uint128_t*)0x7fff001fed20 = 0xe91a7453a8175202;

    // 0x1816cadd0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6415;

    // 0x1816cae0f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6497;

    // 0x1816cae63: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5754;

    // 0x1816caed8: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v6745;

    // 0x1816caf19: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6800;

    // 0x1816caf21: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6813;

    // 0x1816caf3c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6848;

    // 0x1816cb018: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7102;

    // 0x1816cb068: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4dfa091d07c297b8;

    // 0x1816cb0e4: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7256;

    // 0x1816cb0ee: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x5e;
    *(uint8_t*)0x7fff001fee0e = 0x98;
    *(uint8_t*)0x7fff001fee0d = 0xb;
    *(uint8_t*)0x7fff001fee0c = 0x63;
    *(uint8_t*)0x7fff001fee0b = 0xdf;
    *(uint8_t*)0x7fff001fee0a = 0xf3;
    *(uint8_t*)0x7fff001fee09 = 0xe1;
    *(uint64_t*)0x7fff001fee08 = v7374;

    // 0x1816cb210: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7701;

    // 0x1816cb26a: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = 0x5e;
    *(uint8_t*)0x7fff001fee46 = 0x98;
    *(uint8_t*)0x7fff001fee45 = 0xb;
    *(uint8_t*)0x7fff001fee44 = 0x63;
    *(uint8_t*)0x7fff001fee43 = 0xdf;
    *(uint8_t*)0x7fff001fee42 = 0xf3;
    *(uint8_t*)0x7fff001fee41 = 0xe1;
    *(uint64_t*)0x7fff001fee40 = v7832;

    // 0x1816cb26d: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t178;
    *(uint8_t*)0x7fff001fee4e = t179;
    *(uint8_t*)0x7fff001fee4d = t180;
    *(uint8_t*)0x7fff001fee4c = t181;
    *(uint8_t*)0x7fff001fee4b = t182;
    *(uint8_t*)0x7fff001fee4a = t183;
    *(uint8_t*)0x7fff001fee49 = t184;
    *(uint64_t*)0x7fff001fee48 = v7822;

    // 0x1816cb2a8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7912;

    // 0x1816cb318: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8050;

    // 0x1816cb320: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8065;

    // 0x1816cb344: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8090;

    // 0x1816cb381: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8167;

    // 0x1816cb396: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t185;
    *(uint8_t*)0x7fff001fee7e = t186;
    *(uint8_t*)0x7fff001fee7d = t187;
    *(uint8_t*)0x7fff001fee7c = t188;
    *(uint8_t*)0x7fff001fee7b = t189;
    *(uint8_t*)0x7fff001fee7a = t190;
    *(uint8_t*)0x7fff001fee79 = t191;
    *(uint64_t*)0x7fff001fee78 = v8195;

    // 0x1816cb3eb: mov qword ptr [rax + 0x78], r15
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x60;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x4;
    *(uint64_t*)0x7fff001feeb8 = v8336;

    // 0x1816cb431: mov qword ptr [r9 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v8436;

    // 0x1816cb49e: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t192;
    *(uint8_t*)0x7fff001fef0e = t193;
    *(uint8_t*)0x7fff001fef0d = t194;
    *(uint8_t*)0x7fff001fef0c = t195;
    *(uint8_t*)0x7fff001fef0b = t196;
    *(uint8_t*)0x7fff001fef0a = t197;
    *(uint8_t*)0x7fff001fef09 = t198;
    *(uint64_t*)0x7fff001fef08 = v8587;

    // 0x1816cb4be: mov qword ptr [r12 + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v8641;

    // 0x1816cb4ee: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8686;

    // 0x1816cb503: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8707;

    // 0x1803af648: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf6;
    *(uint64_t*)0x7fff001fee38 = 0x1803af64d;

    // 0x1803af655: call 0x1801a1b49
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf6;
    *(uint64_t*)0x7fff001feff8 = 0x1803af65a;

    // 0x1801a1b49: push r15
    *(uint8_t*)0x7fff001feff7 = t199;
    *(uint8_t*)0x7fff001feff6 = t200;
    *(uint8_t*)0x7fff001feff5 = t201;
    *(uint8_t*)0x7fff001feff4 = t202;
    *(uint8_t*)0x7fff001feff3 = t203;
    *(uint8_t*)0x7fff001feff2 = t204;
    *(uint8_t*)0x7fff001feff1 = t205;
    *(uint64_t*)0x7fff001feff0 = v8834;

    // 0x1801a1b4b: push r14
    *(uint8_t*)0x7fff001fefef = t206;
    *(uint8_t*)0x7fff001fefee = t207;
    *(uint8_t*)0x7fff001fefed = t208;
    *(uint8_t*)0x7fff001fefec = t209;
    *(uint8_t*)0x7fff001fefeb = t210;
    *(uint8_t*)0x7fff001fefea = t211;
    *(uint8_t*)0x7fff001fefe9 = t212;
    *(uint64_t*)0x7fff001fefe8 = v8838;

    // 0x1801a1b4d: push r13
    *(uint8_t*)0x7fff001fefe7 = t213;
    *(uint8_t*)0x7fff001fefe6 = t214;
    *(uint8_t*)0x7fff001fefe5 = t215;
    *(uint8_t*)0x7fff001fefe4 = t216;
    *(uint8_t*)0x7fff001fefe3 = t217;
    *(uint8_t*)0x7fff001fefe2 = t218;
    *(uint8_t*)0x7fff001fefe1 = t219;
    *(uint64_t*)0x7fff001fefe0 = v8858;

    // 0x1801a1b4f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8848;

    // 0x1801a1b51: push rsi
    *(uint8_t*)0x7fff001fefd7 = t220;
    *(uint8_t*)0x7fff001fefd6 = t221;
    *(uint8_t*)0x7fff001fefd5 = t222;
    *(uint8_t*)0x7fff001fefd4 = t223;
    *(uint8_t*)0x7fff001fefd3 = t224;
    *(uint8_t*)0x7fff001fefd2 = t225;
    *(uint8_t*)0x7fff001fefd1 = t226;
    *(uint64_t*)0x7fff001fefd0 = v8854;

    // 0x1801a1b52: push rdi
    *(uint8_t*)0x7fff001fefcf = t227;
    *(uint8_t*)0x7fff001fefce = t228;
    *(uint8_t*)0x7fff001fefcd = t229;
    *(uint8_t*)0x7fff001fefcc = t230;
    *(uint8_t*)0x7fff001fefcb = t231;
    *(uint8_t*)0x7fff001fefca = t232;
    *(uint8_t*)0x7fff001fefc9 = t233;
    *(uint64_t*)0x7fff001fefc8 = v8812;

    // 0x1801a1b53: push rbp
    *(uint8_t*)0x7fff001fefc7 = t234;
    *(uint8_t*)0x7fff001fefc6 = t235;
    *(uint8_t*)0x7fff001fefc5 = t236;
    *(uint8_t*)0x7fff001fefc4 = t237;
    *(uint8_t*)0x7fff001fefc3 = t238;
    *(uint8_t*)0x7fff001fefc2 = t239;
    *(uint8_t*)0x7fff001fefc1 = t240;
    *(uint64_t*)0x7fff001fefc0 = v8868;

    // 0x1801a1b54: push rbx
    *(uint8_t*)0x7fff001fefbf = t241;
    *(uint8_t*)0x7fff001fefbe = t242;
    *(uint8_t*)0x7fff001fefbd = t243;
    *(uint8_t*)0x7fff001fefbc = t244;
    *(uint8_t*)0x7fff001fefbb = t245;
    *(uint8_t*)0x7fff001fefba = t246;
    *(uint8_t*)0x7fff001fefb9 = t247;
    *(uint64_t*)0x7fff001fefb8 = v8846;

    // 0x1801a1b88: mov qword ptr [rsp + 0x20], 0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = 0x0;

    // 0x1801a1b91: test rdi, rdi
    *(bytes<0>*)<sym> = v8996;

    // 0x18022df30: cmp word ptr [rcx], 0
    *(bytes<0>*)<sym> = t248;

    // 0x1801a1bc3: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xdae0bd5442b8424;

    // 0x1801a1c01: mov word ptr [rdx], cx
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint16_t*)0x7fff001fefa8 = 0x0;

    // 0x1801a1c04: mov word ptr [rdx + 2], ax
    *(uint8_t*)0x7fff001fefab = 0x37;
    *(uint8_t*)0x7fff001fefaa = 0xaa;
    *(uint16_t*)0x7fff001fefaa = 0x37aa;

    // 0x1801a1c08: mov qword ptr [rdx + 8], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v8996;

    // 0x1801a1c7f: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9276;

    // 0x1801a1c8a: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x1a;
    *(uint8_t*)0x7fff001fef69 = 0x1c;
    *(uint64_t*)0x7fff001fef68 = 0x1801a1c8c;

    // 0xfaa644fd0aa07620: add byte ptr [rax], al
    *(uint8_t*)0xfaa644fd0aa06116 = 0x84;
```
