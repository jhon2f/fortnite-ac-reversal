# Devirtualized pseudocode — chain bdll_18040616c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040616c` |
| seed | `0x92b5b4866f35eb48` |
| insns_emulated | `4000` |
| expected_insns | `1633` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1202` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1517 |
| raw mem_writes | 6168 |
| stmts after lifting | 7685 |
| constant-only writes before fold | 6819 |
| constant-only writes after fold  | 6819 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 5924 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1204
```

## CSE common sub-expressions

```
    t1 = (v5024 + v3593)
    t2 = (v5032 - v5020)
    t3 = (v5056 + v5064)
    t4 = -(v7704)
    t5 = concat(extract<63:8>(v7683), 0x1)
    t6 = (v7772 + v7704)
    t7 = (v7797 - v7804)
    t8 = (v7814 + v7806)
    t9 = (v7836 - v7828)
   t10 = (v7850 - v7828)
   t11 = (v7852 - v7846)
   t12 = (v7876 + v7828)
   t13 = (v7868 + v7888)
   t14 = (v7860 - v7888)
   t15 = (v7878 + v7888)
   t16 = -(v7892)
   t17 = (v7936 + v7944)
   t18 = (v9855 - v9869)
   t19 = (v9998 - v10013)
   t20 = (v10029 + v10021)
   t21 = -(v10013)
   t22 = (v10049 - v10041)
   t23 = (v10077 - v10057)
   t24 = (v10079 - v10041)
   t25 = (v10041 + v10057)
   t26 = (v10067 + v10103)
   t27 = (v10087 - v10103)
   t28 = (v10095 + v10103)
   t29 = -(v10107)
   t30 = (v10151 + v10159)
   t31 = -(v10182)
   t32 = (v10194 + v10182)
   t33 = (v10443 - v10429)
   t34 = (v10459 + v10429)
   t35 = (v10651 - v10329)
   t36 = (v10661 + v10329)
   t37 = extract<63:56>(v2059)
   t38 = extract<55:48>(v2059)
   t39 = extract<47:40>(v2059)
   t40 = extract<39:32>(v2059)
   t41 = extract<31:24>(v2059)
   t42 = extract<23:16>(v2059)
   t43 = extract<15:8>(v2059)
   t44 = extract<63:56>(v2050)
   t45 = extract<55:48>(v2050)
   t46 = extract<47:40>(v2050)
   t47 = extract<39:32>(v2050)
   t48 = extract<31:24>(v2050)
   t49 = extract<23:16>(v2050)
   t50 = extract<15:8>(v2050)
   t51 = extract<63:56>(v2056)
   t52 = extract<55:48>(v2056)
   t53 = extract<47:40>(v2056)
   t54 = extract<39:32>(v2056)
   t55 = extract<31:24>(v2056)
   t56 = extract<23:16>(v2056)
   t57 = extract<15:8>(v2056)
   t58 = extract<63:56>(v2048)
   t59 = extract<55:48>(v2048)
   t60 = extract<47:40>(v2048)
   t61 = extract<39:32>(v2048)
   t62 = extract<31:24>(v2048)
   t63 = extract<23:16>(v2048)
   t64 = extract<15:8>(v2048)
   t65 = extract<63:56>(v2049)
   t66 = extract<55:48>(v2049)
   t67 = extract<47:40>(v2049)
   t68 = extract<39:32>(v2049)
   t69 = extract<31:24>(v2049)
   t70 = extract<23:16>(v2049)
   t71 = extract<15:8>(v2049)
   t72 = extract<63:56>(v2055)
   t73 = extract<55:48>(v2055)
   t74 = extract<47:40>(v2055)
   t75 = extract<39:32>(v2055)
   t76 = extract<31:24>(v2055)
   t77 = extract<23:16>(v2055)
   t78 = extract<15:8>(v2055)
   t79 = extract<63:56>(v2054)
   t80 = extract<55:48>(v2054)
   t81 = extract<47:40>(v2054)
   t82 = extract<39:32>(v2054)
   t83 = extract<31:24>(v2054)
   t84 = extract<23:16>(v2054)
   t85 = extract<15:8>(v2054)
   t86 = extract<63:56>(v2051)
   t87 = extract<55:48>(v2051)
   t88 = extract<47:40>(v2051)
   t89 = extract<39:32>(v2051)
   t90 = extract<31:24>(v2051)
   t91 = extract<23:16>(v2051)
   t92 = extract<15:8>(v2051)
   t93 = extract<63:56>(v2247)
   t94 = extract<55:48>(v2247)
   t95 = extract<47:40>(v2247)
   t96 = extract<39:32>(v2247)
   t97 = extract<31:24>(v2247)
   t98 = extract<23:16>(v2247)
   t99 = extract<15:8>(v2247)
  t100 = extract<63:56>(v2058)
  t101 = extract<55:48>(v2058)
  t102 = extract<47:40>(v2058)
  t103 = extract<39:32>(v2058)
  t104 = extract<31:24>(v2058)
  t105 = extract<23:16>(v2058)
  t106 = extract<15:8>(v2058)
  t107 = extract<63:56>(v2053)
  t108 = extract<55:48>(v2053)
  t109 = extract<47:40>(v2053)
  t110 = extract<39:32>(v2053)
  t111 = extract<31:24>(v2053)
  t112 = extract<23:16>(v2053)
  t113 = extract<15:8>(v2053)
  t114 = extract<63:56>(v2057)
  t115 = extract<55:48>(v2057)
  t116 = extract<47:40>(v2057)
  t117 = extract<39:32>(v2057)
  t118 = extract<31:24>(v2057)
  t119 = extract<23:16>(v2057)
  t120 = extract<15:8>(v2057)
  t121 = extract<63:56>(v3463)
  t122 = extract<55:48>(v3463)
  t123 = extract<47:40>(v3463)
  t124 = extract<39:32>(v3463)
  t125 = extract<31:24>(v3463)
  t126 = extract<23:16>(v3463)
  t127 = extract<15:8>(v3463)
  t128 = extract<63:56>(v3476)
  t129 = extract<55:48>(v3476)
  t130 = extract<47:40>(v3476)
  t131 = extract<39:32>(v3476)
  t132 = extract<31:24>(v3476)
  t133 = extract<23:16>(v3476)
  t134 = extract<15:8>(v3476)
  t135 = extract<63:56>(v3502)
  t136 = extract<55:48>(v3502)
  t137 = extract<47:40>(v3502)
  t138 = extract<39:32>(v3502)
  t139 = extract<31:24>(v3502)
  t140 = extract<23:16>(v3502)
  t141 = extract<15:8>(v3502)
  t142 = extract<63:56>(v3515)
  t143 = extract<55:48>(v3515)
  t144 = extract<47:40>(v3515)
  t145 = extract<39:32>(v3515)
  t146 = extract<31:24>(v3515)
  t147 = extract<23:16>(v3515)
  t148 = extract<15:8>(v3515)
  t149 = extract<63:56>(v3528)
  t150 = extract<55:48>(v3528)
  t151 = extract<47:40>(v3528)
  t152 = extract<39:32>(v3528)
  t153 = extract<31:24>(v3528)
  t154 = extract<23:16>(v3528)
  t155 = extract<15:8>(v3528)
  t156 = extract<63:56>(v3541)
  t157 = extract<55:48>(v3541)
  t158 = extract<47:40>(v3541)
  t159 = extract<39:32>(v3541)
  t160 = extract<31:24>(v3541)
  t161 = extract<23:16>(v3541)
  t162 = extract<15:8>(v3541)
  t163 = extract<63:56>(v3567)
  t164 = extract<55:48>(v3567)
  t165 = extract<47:40>(v3567)
  t166 = extract<39:32>(v3567)
  t167 = extract<31:24>(v3567)
  t168 = extract<23:16>(v3567)
  t169 = extract<15:8>(v3567)
  t170 = extract<63:56>(v3580)
  t171 = extract<55:48>(v3580)
  t172 = extract<47:40>(v3580)
  t173 = extract<39:32>(v3580)
  t174 = extract<31:24>(v3580)
  t175 = extract<23:16>(v3580)
  t176 = extract<15:8>(v3580)
  t177 = extract<63:56>(v3593)
  t178 = extract<55:48>(v3593)
  t179 = extract<47:40>(v3593)
  t180 = extract<39:32>(v3593)
  t181 = extract<31:24>(v3593)
  t182 = extract<23:16>(v3593)
  t183 = extract<15:8>(v3593)
  t184 = extract<63:56>(v7683)
  t185 = extract<55:48>(v7683)
  t186 = extract<47:40>(v7683)
  t187 = extract<39:32>(v7683)
  t188 = extract<31:24>(v7683)
  t189 = extract<23:16>(v7683)
  t190 = extract<15:8>(v7683)
  t191 = extract<63:56>(v7776)
  t192 = extract<55:48>(v7776)
  t193 = extract<47:40>(v7776)
  t194 = extract<39:32>(v7776)
  t195 = extract<31:24>(v7776)
  t196 = extract<23:16>(v7776)
  t197 = extract<15:8>(v7776)
  t198 = extract<63:56>(v7948)
  t199 = extract<55:48>(v7948)
  t200 = extract<47:40>(v7948)
  t201 = extract<39:32>(v7948)
  t202 = extract<31:24>(v7948)
  t203 = extract<23:16>(v7948)
  t204 = extract<15:8>(v7948)
  t205 = extract<63:56>(v9726)
  t206 = extract<55:48>(v9726)
  t207 = extract<47:40>(v9726)
  t208 = extract<39:32>(v9726)
  t209 = extract<31:24>(v9726)
  t210 = extract<23:16>(v9726)
  t211 = extract<15:8>(v9726)
  t212 = extract<63:56>(v9739)
  t213 = extract<55:48>(v9739)
  t214 = extract<47:40>(v9739)
  t215 = extract<39:32>(v9739)
  t216 = extract<31:24>(v9739)
  t217 = extract<23:16>(v9739)
  t218 = extract<15:8>(v9739)
  t219 = extract<63:56>(v9752)
  t220 = extract<55:48>(v9752)
  t221 = extract<47:40>(v9752)
  t222 = extract<39:32>(v9752)
  t223 = extract<31:24>(v9752)
  t224 = extract<23:16>(v9752)
  t225 = extract<15:8>(v9752)
  t226 = extract<63:56>(v10163)
  t227 = extract<55:48>(v10163)
  t228 = extract<47:40>(v10163)
  t229 = extract<39:32>(v10163)
  t230 = extract<31:24>(v10163)
  t231 = extract<23:16>(v10163)
  t232 = extract<15:8>(v10163)
  t233 = extract<63:56>(v10198)
  t234 = extract<55:48>(v10198)
  t235 = extract<47:40>(v10198)
  t236 = extract<39:32>(v10198)
  t237 = extract<31:24>(v10198)
  t238 = extract<23:16>(v10198)
  t239 = extract<15:8>(v10198)
  t240 = extract<63:56>(v10665)
  t241 = extract<55:48>(v10665)
  t242 = extract<47:40>(v10665)
  t243 = extract<39:32>(v10665)
  t244 = extract<31:24>(v10665)
  t245 = extract<23:16>(v10665)
  t246 = extract<15:8>(v10665)
  t247 = extract<63:56>(v10433)
  t248 = extract<55:48>(v10433)
  t249 = extract<47:40>(v10433)
  t250 = extract<39:32>(v10433)
  t251 = extract<31:24>(v10433)
  t252 = extract<23:16>(v10433)
  t253 = extract<15:8>(v10433)
  t254 = extract<63:56>(v10471)
  t255 = extract<55:48>(v10471)
  t256 = extract<47:40>(v10471)
  t257 = extract<39:32>(v10471)
  t258 = extract<31:24>(v10471)
  t259 = extract<23:16>(v10471)
  t260 = extract<15:8>(v10471)
  t261 = extract<63:56>(v11016)
  t262 = extract<55:48>(v11016)
  t263 = extract<47:40>(v11016)
  t264 = extract<39:32>(v11016)
  t265 = extract<31:24>(v11016)
  t266 = extract<23:16>(v11016)
  t267 = extract<15:8>(v11016)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181648971: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a0d898: mov rbp, rsp
    rbp = v2770;

    // 0x180a0d8a2: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x180a0d8aa: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180a0d8b9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180a0d8ec: mov r15, rcx
    r15 = v2856;

    // 0x180a0d926: mov rdi, rcx
    rdi = v2908;

    // 0x180a0d929: mov r11, rcx
    r11 = v2908;

    // 0x180a0d92c: xor rdi, rsi
    rdi = v2910;

    // 0x180a0d933: mov rcx, rdi
    rcx = v2923;

    // 0x180a0d93a: mov r8, rdi
    r8 = v2923;

    // 0x180a0d94e: mov r10, r11
    r10 = v2914;

    // 0x180a0d951: mov r14, r11
    r14 = v2914;

    // 0x180a0d95b: xor r10, r9
    r10 = v2952;

    // 0x180a0d962: mov rcx, r10
    rcx = v2976;

    // 0x180a0d969: mov r11, r10
    r11 = v2976;

    // 0x180a0d98b: mov r9, r13
    r9 = v2807;

    // 0x180a0d9c0: imul rsi, r15
    rsi = v3102;

    // 0x180a0d9ed: mov rdi, r13
    rdi = v3062;

    // 0x180a0da07: imul rdi, r15
    rdi = v3191;

    // 0x180a0da25: mov rbx, r11
    rbx = v3023;

    // 0x180a0da3c: mov r11, r9
    r11 = v3269;

    // 0x180a0da50: mov r9, r14
    r9 = v2956;

    // 0x180a0da53: xor r9, r8
    r9 = v3284;

    // 0x180a0da5a: mov rcx, r9
    rcx = v3295;

    // 0x180a0da61: mov r10, r9
    r10 = v3295;

    // 0x180a0da75: mov r15, rbx
    r15 = v3250;

    // 0x180a0da99: mov r9, r14
    r9 = v2956;

    // 0x180a0da9c: xor r9, r8
    r9 = v3371;

    // 0x180a0daa3: mov rcx, r9
    rcx = v3382;

    // 0x180a0daaa: mov r10, r9
    r10 = v3382;

    // 0x180a0dad9: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x180a0dae4: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x180a0daf0: mov r8, qword ptr [r12 + 0x38]
    r8 = v2050;

    // 0x180a0dafc: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x180a0db08: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x180a0db14: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x180a0db23: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x180a0db32: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x180a0db50: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x180a0db5f: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x180a0db6e: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x180a0db98: mov r8, qword ptr [rbp - 0x18]
    r8 = v3140;

    // 0x180a0dbbe: imul rdx, rcx
    rdx = v2900;

    // 0x180a0dbcc: mov r14, qword ptr [rbp - 0x58]
    r14 = v2807;

    // 0x180a0dbed: imul rsi, qword ptr [rbp - 0x60]
    rsi = v3736;

    // 0x180a0dc14: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2871;

    // 0x180a0dc18: mov rdi, rbx
    rdi = v3796;

    // 0x180a0dc28: mov r9, r15
    r9 = v3774;

    // 0x180a0dc2b: xor r9, r8
    r9 = v3808;

    // 0x180a0dc32: mov rcx, r9
    rcx = v3819;

    // 0x180a0dc39: mov rdx, r9
    rdx = v3819;

    // 0x180a0dc61: mov r9, r15
    r9 = v3774;

    // 0x180a0dc64: xor r9, r8
    r9 = v3869;

    // 0x180a0dc6b: mov rcx, r9
    rcx = v3880;

    // 0x180a0dc72: mov rdi, r9
    rdi = v3880;

    // 0x180a0dc90: mov r9, r15
    r9 = v3774;

    // 0x180a0dc93: xor r9, r8
    r9 = v3927;

    // 0x180a0dc9a: mov rcx, r9
    rcx = v3938;

    // 0x180a0dca1: mov r10, r9
    r10 = v3938;

    // 0x180a0dcdc: mov r9, r15
    r9 = v3774;

    // 0x180a0dcdf: xor r9, r8
    r9 = v4010;

    // 0x180a0dce6: mov rcx, r9
    rcx = v4021;

    // 0x180a0dced: mov r10, r9
    r10 = v4021;

    // 0x180a0dd14: mov rdx, r15
    rdx = v3774;

    // 0x180a0dd1b: mov rdi, r15
    rdi = v3774;

    // 0x180a0dd93: mov r10, r15
    r10 = v3774;

    // 0x180a0ddba: or r11, qword ptr [rbp - 0x30]
    r11 = v4360;

    // 0x180a0ddbe: imul r11, rax
    r11 = v3850;

    // 0x180a0ddcf: mov rax, rbx
    rax = v3796;

    // 0x180a0dddf: mov rdx, r15
    rdx = v3774;

    // 0x180a0dde2: xor rdx, rdi
    rdx = v4403;

    // 0x180a0dde9: mov rcx, rdx
    rcx = v4414;

    // 0x180a0ddf0: mov rsi, rdx
    rsi = v4414;

    // 0x180a0ddf7: shr rsi, cl
    rsi = v4429;

    // 0x180a0de18: mov rdi, r15
    rdi = v3774;

    // 0x180a0de1b: xor rdi, rax
    rdi = v4464;

    // 0x180a0de22: mov rcx, rdi
    rcx = v4475;

    // 0x180a0de29: mov rdx, rdi
    rdx = v4475;

    // 0x180a0de54: mov rbx, r15
    rbx = v3774;

    // 0x180a0de57: xor rbx, rdx
    rbx = v4531;

    // 0x180a0de5e: mov rcx, rbx
    rcx = v4542;

    // 0x180a0de65: mov rax, rbx
    rax = v4542;

    // 0x180a0de83: mov r14, r15
    r14 = v3774;

    // 0x180a0de86: xor r14, rdx
    r14 = v4589;

    // 0x180a0de8d: mov rcx, r14
    rcx = v4600;

    // 0x180a0de94: mov rbx, r14
    rbx = v4600;

    // 0x180a0decb: mov rdx, r15
    rdx = v3774;

    // 0x180a0df37: imul r9, rax
    r9 = v4445;

    // 0x180a0df3b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3778;

    // 0x180a0df55: mov r15, qword ptr [rbp - 0x28]
    r15 = v2792;

    // 0x180a0df5f: mov r13, qword ptr [rbp - 0x60]
    r13 = v2858;

    // 0x180a0df67: add rcx, rax
    rcx = v4956;

    // 0x180a0df89: mov r11, qword ptr [rbp - 0x58]
    r11 = v2807;

    // 0x180a0df9d: mov r14, qword ptr [rbp - 0x10]
    r14 = v2871;

    // 0x180a0dfa5: mov r12, qword ptr [rbp - 0x30]
    r12 = v3685;

    // 0x180a0dfa9: imul rdx, r12
    rdx = v5016;

    // 0x180a0dfb0: add rcx, qword ptr [rbp - 0x68]
    rcx = t1;

    // 0x180a0dfb4: sub rcx, rdx
    rcx = t2;

    // 0x180a0dfbd: imul rcx, r13
    rcx = v5040;

    // 0x180a0dfc1: add rax, rcx
    rax = t3;

    // 0x180a0dff4: imul rdx, r12
    rdx = v5099;

    // 0x180a0e001: imul rcx, r13
    rcx = v5113;

    // 0x180a0e020: mov rdi, r10
    rdi = v5078;

    // 0x180a0e023: xor rdi, rdx
    rdi = v5162;

    // 0x180a0e02a: mov rcx, rdi
    rcx = v5173;

    // 0x180a0e031: mov rsi, rdi
    rsi = v5173;

    // 0x180a0e03b: mov rax, r14
    rax = v5014;

    // 0x180a0e060: mov r8, r10
    r8 = v5078;

    // 0x180a0e063: xor r8, rdi
    r8 = v5233;

    // 0x180a0e06a: mov rcx, r8
    rcx = v5244;

    // 0x180a0e071: mov rdx, r8
    rdx = v5244;

    // 0x180a0e08f: mov r8, r10
    r8 = v5078;

    // 0x180a0e092: xor r8, rdi
    r8 = v5291;

    // 0x180a0e099: mov rcx, r8
    rcx = v5302;

    // 0x180a0e0a0: mov r9, r8
    r9 = v5302;

    // 0x180a0e0db: mov r8, r10
    r8 = v5078;

    // 0x180a0e0de: xor r8, rdi
    r8 = v5374;

    // 0x180a0e0e5: mov rcx, r8
    rcx = v5385;

    // 0x180a0e0ec: mov r9, r8
    r9 = v5385;

    // 0x180a0e113: mov rdx, r10
    rdx = v5078;

    // 0x180a0e11a: mov r9, rdx
    r9 = v5452;

    // 0x180a0e121: mov rsi, r10
    rsi = v5078;

    // 0x180a0e12a: mov r8, rsi
    r8 = v5474;

    // 0x180a0e186: mov rsi, r10
    rsi = v5078;

    // 0x180a0e1af: mov rcx, r8
    rcx = v5711;

    // 0x180a0e1b2: or rcx, r12
    rcx = v5018;

    // 0x180a0e1b5: imul rax, rcx
    rax = v5214;

    // 0x180a0e1b9: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3191;

    // 0x180a0e1ca: imul rdx, r13
    rdx = v5728;

    // 0x180a0e1df: mov rdx, r14
    rdx = v5014;

    // 0x180a0e1f2: imul rsi, rcx
    rsi = v5780;

    // 0x180a0e21c: imul rdi, r13
    rdi = v5819;

    // 0x180a0e244: mov r9, r11
    r9 = v4995;

    // 0x180a0e25e: imul rsi, r13
    rsi = v5904;

    // 0x180a0e28e: mov rax, r10
    rax = v5958;

    // 0x180a0e291: mov r11, qword ptr [rbp - 0x108]
    r11 = v4980;

    // 0x180a0e298: sub rax, r11
    rax = v5960;

    // 0x180a0e29f: mov rdx, r8
    rdx = v5711;

    // 0x180a0e2a6: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3554;

    // 0x180a0e2ad: mov rdi, rsi
    rdi = v5989;

    // 0x180a0e2b0: sub rdi, r11
    rdi = v5991;

    // 0x180a0e2c1: add r10, rdi
    r10 = v5993;

    // 0x180a0e2c4: sub r10, rdx
    r10 = v6024;

    // 0x180a0e2c7: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4360;

    // 0x180a0e2ce: imul r10, rbx
    r10 = v6032;

    // 0x180a0e2d2: add r10, rdx
    r10 = v6042;

    // 0x180a0e2df: mov rdx, rdi
    rdx = v6062;

    // 0x180a0e2e5: lea rsi, [r10 + r11]
    rsi = v6046;

    // 0x180a0e2e9: imul rax, r12
    rax = v6054;

    // 0x180a0e2f0: sub rdx, r11
    rdx = v6066;

    // 0x180a0e2f6: mov r10, r13
    r10 = v4964;

    // 0x180a0e2f9: imul rdx, r13
    rdx = v6096;

    // 0x180a0e302: mov rdx, r14
    rdx = v5014;

    // 0x180a0e309: imul rdx, rcx
    rdx = v6114;

    // 0x180a0e317: mov r13, r9
    r13 = v5884;

    // 0x180a0e33e: imul rcx, r10
    rcx = v6155;

    // 0x180a0e358: sub rax, rsi
    rax = v6201;

    // 0x180a0e371: sbb rcx, rdx
    rcx = v6231;

    // 0x180a0e3ab: mov r14, r10
    r14 = v6104;

    // 0x180a0e3ae: add r8, rsi
    r8 = v6208;

    // 0x180a0e3cf: mov rcx, r15
    rcx = v4946;

    // 0x180a0e3e5: mov r12, rdx
    r12 = v6371;

    // 0x180a0e405: mov r11, rcx
    r11 = v6400;

    // 0x180a0e430: mov r10, qword ptr [rbp - 0x100]
    r10 = v2794;

    // 0x180a0e437: mov rax, r10
    rax = v6442;

    // 0x180a0e43a: xor rax, rsi
    rax = v6440;

    // 0x180a0e441: mov rcx, rax
    rcx = v6453;

    // 0x180a0e448: mov rdx, rax
    rdx = v6453;

    // 0x180a0e45f: mov r9, r10
    r9 = v6442;

    // 0x180a0e462: xor r9, rdi
    r9 = v6489;

    // 0x180a0e469: mov rcx, r9
    rcx = v6500;

    // 0x180a0e470: mov rax, r9
    rax = v6500;

    // 0x180a0e492: mov rdi, r10
    rdi = v6442;

    // 0x180a0e495: xor rdi, rsi
    rdi = v6551;

    // 0x180a0e49c: mov rcx, rdi
    rcx = v6562;

    // 0x180a0e4a3: mov r9, rdi
    r9 = v6562;

    // 0x180a0e4d4: mov r8, rdx
    r8 = v6627;

    // 0x180a0e4e8: mov rsi, r10
    rsi = v6442;

    // 0x180a0e4eb: xor rsi, rdx
    rsi = v6647;

    // 0x180a0e4f2: mov rcx, rsi
    rcx = v6658;

    // 0x180a0e4f9: mov rdi, rsi
    rdi = v6658;

    // 0x180a0e50d: imul r12, r14
    r12 = v6379;

    // 0x180a0e52b: imul r11, r14
    r11 = v6408;

    // 0x180a0e536: mov r12, qword ptr [rbp - 0x70]
    r12 = v5711;

    // 0x180a0e53f: mov r14, rbx
    r14 = v6040;

    // 0x180a0e56b: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2914;

    // 0x180a0e572: xor rdi, rax
    rdi = v6810;

    // 0x180a0e579: mov rcx, rdi
    rcx = v6821;

    // 0x180a0e580: mov rsi, rdi
    rsi = v6821;

    // 0x180a0e59f: mov r15, qword ptr [rbp - 0x40]
    r15 = v5078;

    // 0x180a0e5a3: mov r10, r15
    r10 = v6870;

    // 0x180a0e5a6: xor r10, rdi
    r10 = v6868;

    // 0x180a0e5ad: mov rcx, r10
    rcx = v6881;

    // 0x180a0e5b4: mov r9, r10
    r9 = v6881;

    // 0x180a0e5dc: mov r10, r15
    r10 = v6870;

    // 0x180a0e5df: xor r10, rsi
    r10 = v6931;

    // 0x180a0e5e6: mov rcx, r10
    rcx = v6942;

    // 0x180a0e5ed: mov rdi, r10
    rdi = v6942;

    // 0x180a0e61f: mov rax, rcx
    rax = v7004;

    // 0x180a0e622: or rax, rsi
    rax = v7022;

    // 0x180a0e633: mov r10, rax
    r10 = v7037;

    // 0x180a0e651: add r11, r14
    r11 = v6912;

    // 0x180a0e654: imul r11, qword ptr [rbp - 0x30]
    r11 = v7073;

    // 0x180a0e659: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2858;

    // 0x180a0e679: mov rsi, r13
    rsi = v7106;

    // 0x180a0e67c: imul rsi, rax
    rsi = v7127;

    // 0x180a0e6af: mov rbx, r15
    rbx = v6870;

    // 0x180a0e6b2: xor rbx, rdi
    rbx = v7180;

    // 0x180a0e6b9: mov rcx, rbx
    rcx = v7191;

    // 0x180a0e6c0: mov r12, rbx
    r12 = v7191;

    // 0x180a0e703: mov r12, r15
    r12 = v6870;

    // 0x180a0e706: xor r12, rdi
    r12 = v7266;

    // 0x180a0e70d: mov rcx, r12
    rcx = v7277;

    // 0x180a0e714: mov rbx, r12
    rbx = v7277;

    // 0x180a0e75e: mov rbx, r15
    rbx = v6870;

    // 0x180a0e761: xor rbx, rdi
    rbx = v7369;

    // 0x180a0e768: mov rcx, rbx
    rcx = v7380;

    // 0x180a0e76f: mov rax, rbx
    rax = v7380;

    // 0x180a0e779: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6163;

    // 0x180a0e77d: mov r15, qword ptr [rbp - 0x20]
    r15 = v6184;

    // 0x180a0e7aa: add r10, qword ptr [rbp - 0x130]
    r10 = v3450;

    // 0x180a0e7c4: mov rsi, rax
    rsi = v7521;

    // 0x180a0e7c7: sub r13, rcx
    r13 = v7503;

    // 0x180a0e7ca: add r10, rcx
    r10 = v7511;

    // 0x180a0e7da: mov rax, qword ptr [rbp - 0x118]
    rax = v4893;

    // 0x180a0e7eb: mov rdx, rax
    rdx = v7569;

    // 0x180a0e7ee: add rcx, r13
    rcx = v7552;

    // 0x180a0e7fc: mov rax, qword ptr [rbp - 0xd0]
    rax = v3463;

    // 0x180a0e803: mov r11, qword ptr [rbp - 0x40]
    r11 = v5078;

    // 0x180a0e807: sub rax, r11
    rax = v7603;

    // 0x180a0e80a: mov r9, rdx
    r9 = v7575;

    // 0x180a0e80d: or rdx, rsi
    rdx = v7575;

    // 0x180a0e817: mov r10, rsi
    r10 = v7532;

    // 0x180a0e81e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7114;

    // 0x180a0e822: mov rcx, rdi
    rcx = v7648;

    // 0x180a0e825: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3685;

    // 0x180a0e836: imul rax, rcx
    rax = v7607;

    // 0x180a0e83a: add rax, r11
    rax = v7679;

    // 0x180a0e844: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6421;

    // 0x180a0e848: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3476;

    // 0x180a0e84f: sub rbx, rdx
    rbx = t4;

    // 0x180a0e859: setne al
    rax = t5;

    // 0x180a0e85c: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2826;

    // 0x180a0e86a: mov r8, rdi
    r8 = v7648;

    // 0x180a0e87b: imul rbx, rax
    rbx = v7706;

    // 0x180a0e87f: add rbx, rdx
    rbx = t6;

    // 0x180a0e897: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3502;

    // 0x180a0e89e: sub rcx, rdi
    rcx = t7;

    // 0x180a0e8ab: add rax, rcx
    rax = t8;

    // 0x180a0e8b3: add rdi, rax
    rdi = v7804;

    // 0x180a0e8b6: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3541;

    // 0x180a0e8bd: sub rdx, rdi
    rdx = t9;

    // 0x180a0e8c0: imul rdx, rsi
    rdx = v7838;

    // 0x180a0e8c4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3593;

    // 0x180a0e8c8: sub rcx, rdi
    rcx = t10;

    // 0x180a0e8cb: sub rcx, rdx
    rcx = t11;

    // 0x180a0e8ce: add rax, rdx
    rax = v7846;

    // 0x180a0e8d1: mov rsi, rdx
    rsi = v7846;

    // 0x180a0e8d4: add rsi, rdi
    rsi = t12;

    // 0x180a0e8d7: mov rdx, rcx
    rdx = v7860;

    // 0x180a0e8da: imul rdx, r8
    rdx = v7886;

    // 0x180a0e8de: add rax, rdx
    rax = t13;

    // 0x180a0e8e1: sub rcx, rdx
    rcx = t14;

    // 0x180a0e8e4: add rsi, rdx
    rsi = t15;

    // 0x180a0e8e7: neg rax
    rax = t16;

    // 0x180a0e8ee: sub rcx, rax
    rcx = v7900;

    // 0x180a0e8f1: add rsi, rax
    rsi = v7908;

    // 0x180a0e8f4: imul rcx, r9
    rcx = v7928;

    // 0x180a0e8f8: add rsi, rcx
    rsi = t17;

    // 0x180a0e902: mov rax, r11
    rax = v7605;

    // 0x180a0e910: mov rsi, r11
    rsi = v7605;

    // 0x180a0e925: mov r8, rdx
    r8 = v8003;

    // 0x180a0e934: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5474;

    // 0x180a0e94a: mov r15, r8
    r15 = v8010;

    // 0x180a0e95f: mov r12, rcx
    r12 = v8083;

    // 0x180a0e97d: mov r8, qword ptr [rbp - 0x160]
    r8 = v6705;

    // 0x180a0e994: mov rax, qword ptr [rbp - 0x38]
    rax = v5452;

    // 0x180a0e9a6: mov r8, rax
    r8 = v8164;

    // 0x180a0ea0f: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5633;

    // 0x180a0ea23: mov rax, r12
    rax = v8093;

    // 0x180a0ea2a: add rax, r15
    rax = v8066;

    // 0x180a0ea3a: mov rax, r8
    rax = v8409;

    // 0x180a0ea41: or rbx, rax
    rbx = v8447;

    // 0x180a0ea4e: mov r9, rbx
    r9 = v8463;

    // 0x180a0ea58: mov rcx, r9
    rcx = v8481;

    // 0x180a0ea5f: mov rax, r9
    rax = v8481;

    // 0x180a0ea66: shr rax, cl
    rax = v8496;

    // 0x180a0ea76: mov r12, rbx
    r12 = v8463;

    // 0x180a0ea80: mov rcx, r12
    rcx = v8528;

    // 0x180a0ea87: mov r15, r12
    r15 = v8528;

    // 0x180a0eaa9: mov r9, rbx
    r9 = v8463;

    // 0x180a0eab3: mov rcx, r9
    rcx = v8590;

    // 0x180a0eaba: mov r12, r9
    r12 = v8590;

    // 0x180a0eaf5: mov r9, rbx
    r9 = v8463;

    // 0x180a0eaff: mov rcx, r9
    rcx = v8673;

    // 0x180a0eb06: mov r12, r9
    r12 = v8673;

    // 0x180a0eb59: imul rsi, r9
    rsi = v8757;

    // 0x180a0eb72: mov rsi, r8
    rsi = v8807;

    // 0x180a0eb7c: mov rcx, rsi
    rcx = v8820;

    // 0x180a0eb83: mov rax, rsi
    rax = v8820;

    // 0x180a0eb8d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6421;

    // 0x180a0eb98: mov r15, qword ptr [rbp - 0x168]
    r15 = v6744;

    // 0x180a0ebb4: mov rdx, r8
    rdx = v8807;

    // 0x180a0ebbe: mov rcx, rdx
    rcx = v8888;

    // 0x180a0ebc5: mov rsi, rdx
    rsi = v8888;

    // 0x180a0ebf0: mov r12, r8
    r12 = v8807;

    // 0x180a0ebfa: mov rcx, r12
    rcx = v8955;

    // 0x180a0ec01: mov rdi, r12
    rdi = v8955;

    // 0x180a0ec33: mov rcx, r8
    rcx = v9020;

    // 0x180a0ec3a: mov r12, r8
    r12 = v9020;

    // 0x180a0ed07: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5633;

    // 0x180a0ed2b: mov r8, qword ptr [rbp - 0x158]
    r8 = v8010;

    // 0x180a0ed36: mov r10, qword ptr [rbp - 0x80]
    r10 = v8083;

    // 0x180a0edbd: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8106;

    // 0x180a0edc7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8409;

    // 0x180a0ee07: mov r12, qword ptr [rbp - 0x1c8]
    r12 = v2673;

    // 0x180a0ee0e: mov r8, qword ptr [rbp - 0x20]
    r8 = v7577;

    // 0x180a0ee16: mov r8, qword ptr [rbp - 0xd0]
    r8 = v7683;

    // 0x180a0ee22: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7776;

    // 0x180a0ee2e: mov r8, qword ptr [rbp - 0xd8]
    r8 = v7948;

    // 0x180a0ee4e: mov rdi, r8
    rdi = v9791;

    // 0x180a0ee55: or rcx, rdi
    rcx = v9587;

    // 0x180a0ee7d: mov r14, qword ptr [rbp - 0x1d0]
    r14 = v3515;

    // 0x180a0ee84: sub rdx, r14
    rdx = t18;

    // 0x180a0ee91: mov r11, qword ptr [rbp - 0x120]
    r11 = v2914;

    // 0x180a0ee98: mov r9, r11
    r9 = v9881;

    // 0x180a0ee9b: xor r9, rsi
    r9 = v9879;

    // 0x180a0eea2: mov rcx, r9
    rcx = v9892;

    // 0x180a0eea9: mov r8, r9
    r8 = v9892;

    // 0x180a0eeb3: add rdx, rdi
    rdx = v9871;

    // 0x180a0eec0: xor r11, rdi
    r11 = v9929;

    // 0x180a0eec7: mov rcx, r11
    rcx = v9938;

    // 0x180a0eece: mov r10, r11
    r10 = v9938;

    // 0x180a0eef6: mov r13, qword ptr [rbp - 0x48]
    r13 = v7037;

    // 0x180a0eefe: mov rdi, r14
    rdi = v9869;

    // 0x180a0ef01: add rdi, rdx
    rdi = v10011;

    // 0x180a0ef04: sub rsi, rdi
    rsi = t19;

    // 0x180a0ef11: add rcx, rsi
    rcx = t20;

    // 0x180a0ef14: mov r15, qword ptr [rbp - 0x30]
    r15 = v3685;

    // 0x180a0ef18: imul rcx, r15
    rcx = v10031;

    // 0x180a0ef1c: mov r11, qword ptr [rbp - 0x108]
    r11 = v4980;

    // 0x180a0ef23: mov rsi, r11
    rsi = v10045;

    // 0x180a0ef26: sub rsi, rdi
    rsi = t21;

    // 0x180a0ef29: mov r8, rdi
    r8 = v10013;

    // 0x180a0ef2c: sub rsi, rcx
    rsi = t22;

    // 0x180a0ef2f: add rdx, rcx
    rdx = v10041;

    // 0x180a0ef32: mov r9, qword ptr [rbp - 0x1d8]
    r9 = v3567;

    // 0x180a0ef39: mov rdi, r9
    rdi = v10075;

    // 0x180a0ef3c: sub rdi, r8
    rdi = t23;

    // 0x180a0ef3f: sub rdi, rcx
    rdi = t24;

    // 0x180a0ef42: add rcx, r8
    rcx = t25;

    // 0x180a0ef45: imul rsi, qword ptr [rbp - 0x18]
    rsi = v10059;

    // 0x180a0ef4a: add rdx, rsi
    rdx = t26;

    // 0x180a0ef4d: sub rdi, rsi
    rdi = t27;

    // 0x180a0ef50: add rcx, rsi
    rcx = t28;

    // 0x180a0ef53: neg rdx
    rdx = t29;

    // 0x180a0ef5b: sub rdi, rdx
    rdi = v10115;

    // 0x180a0ef5e: add rcx, rdx
    rcx = v10123;

    // 0x180a0ef61: imul rdi, qword ptr [rbp - 0x10]
    rdi = v10143;

    // 0x180a0ef66: add rcx, rdi
    rcx = t30;

    // 0x180a0ef71: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v3528;

    // 0x180a0ef78: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6421;

    // 0x180a0ef7c: sub rdx, rcx
    rdx = t31;

    // 0x180a0ef7f: imul rdx, qword ptr [rbp - 0x90]
    rdx = v10186;

    // 0x180a0ef87: add rdx, rcx
    rdx = t32;

    // 0x180a0ef9c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2807;

    // 0x180a0efba: imul rax, rbx
    rax = v10246;

    // 0x180a0efbe: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5711;

    // 0x180a0efca: mov rdx, rcx
    rdx = v10260;

    // 0x180a0efda: mov r14, qword ptr [rbp - 0x180]
    r14 = v6788;

    // 0x180a0efe4: or r14, qword ptr [rbp - 0xf8]
    r14 = v4360;

    // 0x180a0eff6: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3554;

    // 0x180a0f013: mov r10, qword ptr [rbp - 0x170]
    r10 = v7661;

    // 0x180a0f01d: imul rsi, rcx
    rsi = v10339;

    // 0x180a0f024: mov rax, rdi
    rax = v10219;

    // 0x180a0f02f: or rax, qword ptr [rbp - 0x128]
    rax = v2826;

    // 0x180a0f036: or rax, qword ptr [rbp - 0x98]
    rax = v7617;

    // 0x180a0f03d: mov rsi, r9
    rsi = v10075;

    // 0x180a0f040: mov rdi, r11
    rdi = v10045;

    // 0x180a0f043: sub rsi, r11
    rsi = v10413;

    // 0x180a0f046: imul rax, rsi
    rax = v10417;

    // 0x180a0f04a: imul r14, qword ptr [rbp - 0x1a0]
    r14 = v5993;

    // 0x180a0f052: add rax, r11
    rax = v10425;

    // 0x180a0f055: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v3580;

    // 0x180a0f05c: sub r11, rdi
    r11 = v10441;

    // 0x180a0f05f: sub r11, r14
    r11 = t33;

    // 0x180a0f062: imul r11, r10
    r11 = v10451;

    // 0x180a0f066: add r11, r14
    r11 = t34;

    // 0x180a0f069: add r11, rdi
    r11 = v10463;

    // 0x180a0f06c: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v5857;

    // 0x180a0f087: add rdi, rsi
    rdi = v10479;

    // 0x180a0f08a: mov r9, qword ptr [rbp - 0x100]
    r9 = v2794;

    // 0x180a0f094: mov r10, qword ptr [rbp - 0x40]
    r10 = v5078;

    // 0x180a0f0a8: imul r15, r9
    r15 = v10533;

    // 0x180a0f0b2: add rsi, qword ptr [rbp - 0xc8]
    rsi = v5918;

    // 0x180a0f0bf: mov rdi, r10
    rdi = v10553;

    // 0x180a0f0c2: mov r13, qword ptr [rbp - 0x18]
    r13 = v7114;

    // 0x180a0f0ca: mov r8, r9
    r8 = v10569;

    // 0x180a0f0cd: sub r8, rdi
    r8 = v10593;

    // 0x180a0f0d0: sub r10, rdi
    r10 = v10553;

    // 0x180a0f0d3: add rsi, rdi
    rsi = v10589;

    // 0x180a0f0db: sub r10, r8
    r10 = v10603;

    // 0x180a0f0de: add rsi, r8
    rsi = v10619;

    // 0x180a0f0e6: add rsi, r10
    rsi = v10639;

    // 0x180a0f0e9: mov r8, qword ptr [rbp - 0x68]
    r8 = v3593;

    // 0x180a0f0ed: sub r8, rbx
    r8 = t35;

    // 0x180a0f0f0: imul r8, rcx
    r8 = v10653;

    // 0x180a0f0f4: add r8, rbx
    r8 = t36;

    // 0x180a0f0fb: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v3619;

    // 0x180a0f102: mov r14, qword ptr [rbp - 0x1b0]
    r14 = v6208;

    // 0x180a0f109: sub r9, r14
    r9 = v10684;

    // 0x180a0f10c: mov r10, qword ptr [rbp - 0x1f8]
    r10 = v3606;

    // 0x180a0f113: mov r15, qword ptr [rbp - 0x1a8]
    r15 = v6229;

    // 0x180a0f11a: sbb r10, r15
    r10 = v10696;

    // 0x180a0f131: mov r8, qword ptr [rbp - 0x200]
    r8 = v3269;

    // 0x180a0f13b: or r8, qword ptr [rbp - 0x190]
    r8 = v10732;

    // 0x180a0f142: or r8, qword ptr [rbp - 0x198]
    r8 = v10739;

    // 0x180a0f149: mov rdx, r8
    rdx = v10746;

    // 0x180a0f154: add r14, r8
    r14 = v10759;

    // 0x180a0f162: mov rbx, qword ptr [rbp - 0x1c0]
    rbx = v6254;

    // 0x180a0f169: sub rbx, r8
    rbx = v10790;

    // 0x180a0f16c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6275;

    // 0x180a0f173: sbb rcx, rdx
    rcx = v10800;

    // 0x180a0f17e: mov rdi, rcx
    rdi = v10802;

    // 0x180a0f181: mov r11, rcx
    r11 = v10802;

    // 0x180a0f188: mov rcx, rbx
    rcx = v10792;

    // 0x180a0f18f: add r14, rcx
    r14 = v10831;

    // 0x180a0f1a9: mov r13, qword ptr [rbp - 0x60]
    r13 = v2858;

    // 0x180a0f1b3: mov rax, qword ptr [rbp - 0x188]
    rax = v7167;

    // 0x180a0f1bc: sub r9, r8
    r9 = v10688;

    // 0x180a0f1bf: mov rsi, r10
    rsi = v10700;

    // 0x180a0f1c2: sbb rsi, rdx
    rsi = v10899;

    // 0x180a0f1c5: sub r9, rcx
    r9 = v10891;

    // 0x180a0f1c8: sbb rsi, rdi
    rsi = v10901;

    // 0x180a0f1d3: add r14, r9
    r14 = v10929;

    // 0x180a0f1d9: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4893;

    // 0x180a0f1e3: sub rbx, rcx
    rbx = v10792;

    // 0x180a0f1e6: mov rcx, r11
    rcx = v10823;

    // 0x180a0f1e9: sbb rcx, rdi
    rcx = v10966;

    // 0x180a0f1ec: sub rbx, r9
    rbx = v10958;

    // 0x180a0f1ef: sbb rcx, rsi
    rcx = v10968;

    // 0x180a0f1fa: add rbx, r14
    rbx = v10933;

    // 0x180a0f200: mov rax, qword ptr [rbp - 0x68]
    rax = v10665;

    // 0x180a0f23e: mov r9, qword ptr [rbp - 0x50]
    r9 = v7532;

    // 0x180a0f246: add rcx, rax
    rcx = v11063;

    // 0x180a0f25b: mov rax, qword ptr [rbp - 0x48]
    rax = v7037;

    // 0x180a0f283: add rax, rdi
    rax = v11120;

    // 0x180a0f286: imul rax, qword ptr [rbp - 0x30]
    rax = v11122;

    // 0x180a0f29c: imul rdx, qword ptr [rbp - 0x18]
    rdx = v11144;

    // 0x180a0f2b5: sub rdi, rsi
    rdi = v11150;

    // 0x180a0f2c0: mov rcx, r8
    rcx = v11100;

    // 0x180a0f2c3: add rcx, qword ptr [rbp - 0x138]
    rcx = v3489;

    // 0x180a0f2d0: add rcx, rsi
    rcx = v11210;

    // 0x180a0f2e1: add rax, rdi
    rax = v11234;

    // 0x180a0f2ee: pop rbp
    rbp = v2057;

    // 0x180392daa: mov rsp, r12
    rsp = v9711;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9726;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9739;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9752;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10163;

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
    r9 = v10198;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10378;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10433;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10471;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10643;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11016;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180392dba: call qword ptr [rax + 0x18]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t37;
    *(uint8_t*)0x7fff001fee4e = t38;
    *(uint8_t*)0x7fff001fee4d = t39;
    *(uint8_t*)0x7fff001fee4c = t40;
    *(uint8_t*)0x7fff001fee4b = t41;
    *(uint8_t*)0x7fff001fee4a = t42;
    *(uint8_t*)0x7fff001fee49 = t43;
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
    *(uint8_t*)0x7fff001fee7f = t44;
    *(uint8_t*)0x7fff001fee7e = t45;
    *(uint8_t*)0x7fff001fee7d = t46;
    *(uint8_t*)0x7fff001fee7c = t47;
    *(uint8_t*)0x7fff001fee7b = t48;
    *(uint8_t*)0x7fff001fee7a = t49;
    *(uint8_t*)0x7fff001fee79 = t50;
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
    *(uint8_t*)0x7fff001fee27 = t51;
    *(uint8_t*)0x7fff001fee26 = t52;
    *(uint8_t*)0x7fff001fee25 = t53;
    *(uint8_t*)0x7fff001fee24 = t54;
    *(uint8_t*)0x7fff001fee23 = t55;
    *(uint8_t*)0x7fff001fee22 = t56;
    *(uint8_t*)0x7fff001fee21 = t57;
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
    *(uint8_t*)0x7fff001feebf = t58;
    *(uint8_t*)0x7fff001feebe = t59;
    *(uint8_t*)0x7fff001feebd = t60;
    *(uint8_t*)0x7fff001feebc = t61;
    *(uint8_t*)0x7fff001feebb = t62;
    *(uint8_t*)0x7fff001feeba = t63;
    *(uint8_t*)0x7fff001feeb9 = t64;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t65;
    *(uint8_t*)0x7fff001feec6 = t66;
    *(uint8_t*)0x7fff001feec5 = t67;
    *(uint8_t*)0x7fff001feec4 = t68;
    *(uint8_t*)0x7fff001feec3 = t69;
    *(uint8_t*)0x7fff001feec2 = t70;
    *(uint8_t*)0x7fff001feec1 = t71;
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
    *(uint8_t*)0x7fff001feee7 = t72;
    *(uint8_t*)0x7fff001feee6 = t73;
    *(uint8_t*)0x7fff001feee5 = t74;
    *(uint8_t*)0x7fff001feee4 = t75;
    *(uint8_t*)0x7fff001feee3 = t76;
    *(uint8_t*)0x7fff001feee2 = t77;
    *(uint8_t*)0x7fff001feee1 = t78;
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
    *(uint8_t*)0x7fff001feeff = t79;
    *(uint8_t*)0x7fff001feefe = t80;
    *(uint8_t*)0x7fff001feefd = t81;
    *(uint8_t*)0x7fff001feefc = t82;
    *(uint8_t*)0x7fff001feefb = t83;
    *(uint8_t*)0x7fff001feefa = t84;
    *(uint8_t*)0x7fff001feef9 = t85;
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
    *(uint8_t*)0x7fff001fef0f = t86;
    *(uint8_t*)0x7fff001fef0e = t87;
    *(uint8_t*)0x7fff001fef0d = t88;
    *(uint8_t*)0x7fff001fef0c = t89;
    *(uint8_t*)0x7fff001fef0b = t90;
    *(uint8_t*)0x7fff001fef0a = t91;
    *(uint8_t*)0x7fff001fef09 = t92;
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
    *(uint8_t*)0x7fff001fef37 = t93;
    *(uint8_t*)0x7fff001fef36 = t94;
    *(uint8_t*)0x7fff001fef35 = t95;
    *(uint8_t*)0x7fff001fef34 = t96;
    *(uint8_t*)0x7fff001fef33 = t97;
    *(uint8_t*)0x7fff001fef32 = t98;
    *(uint8_t*)0x7fff001fef31 = t99;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t100;
    *(uint8_t*)0x7fff001fef66 = t101;
    *(uint8_t*)0x7fff001fef65 = t102;
    *(uint8_t*)0x7fff001fef64 = t103;
    *(uint8_t*)0x7fff001fef63 = t104;
    *(uint8_t*)0x7fff001fef62 = t105;
    *(uint8_t*)0x7fff001fef61 = t106;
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
    *(uint8_t*)0x7fff001fef7f = t107;
    *(uint8_t*)0x7fff001fef7e = t108;
    *(uint8_t*)0x7fff001fef7d = t109;
    *(uint8_t*)0x7fff001fef7c = t110;
    *(uint8_t*)0x7fff001fef7b = t111;
    *(uint8_t*)0x7fff001fef7a = t112;
    *(uint8_t*)0x7fff001fef79 = t113;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t114;
    *(uint8_t*)0x7fff001fefbe = t115;
    *(uint8_t*)0x7fff001fefbd = t116;
    *(uint8_t*)0x7fff001fefbc = t117;
    *(uint8_t*)0x7fff001fefbb = t118;
    *(uint8_t*)0x7fff001fefba = t119;
    *(uint8_t*)0x7fff001fefb9 = t120;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x180406183: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181648982: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181648993: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a0d897: push rbp
    *(uint8_t*)0x7fff001fee37 = t114;
    *(uint8_t*)0x7fff001fee36 = t115;
    *(uint8_t*)0x7fff001fee35 = t116;
    *(uint8_t*)0x7fff001fee34 = t117;
    *(uint8_t*)0x7fff001fee33 = t118;
    *(uint8_t*)0x7fff001fee32 = t119;
    *(uint8_t*)0x7fff001fee31 = t120;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a0d8b2: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2794;

    // 0x180a0d8cd: cmp r13, rax
    *(bytes<0>*)<sym> = 0x62a13a2db0685ddd;

    // 0x180a0d8d3: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2826;

    // 0x180a0d8e6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x62a13a2db0685dde;

    // 0x180a0d906: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2871;

    // 0x180a0d954: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2914;

    // 0x180a0d98e: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0xfd;
    *(uint8_t*)0x7fff001fedde = 0x3a;
    *(uint8_t*)0x7fff001feddd = 0xf8;
    *(uint8_t*)0x7fff001feddc = 0xcf;
    *(uint8_t*)0x7fff001feddb = 0x15;
    *(uint8_t*)0x7fff001fedda = 0x22;
    *(uint8_t*)0x7fff001fedd9 = 0xe2;
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x180a0d995: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3042;

    // 0x180a0d9a3: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3062;

    // 0x180a0d9b4: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3083;

    // 0x180a0d9bc: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2858;

    // 0x180a0d9d1: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x180a0d9d8: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3140;

    // 0x180a0d9e9: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3161;

    // 0x180a0da00: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v3191;

    // 0x180a0da1b: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v3224;

    // 0x180a0da35: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0da3f: mov qword ptr [rbp - 0x200], r9
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3269;

    // 0x180a0da78: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3250;

    // 0x180a0da86: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0da8c: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180a0dacd: cmp r10, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0dadd: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x57;
    *(uint8_t*)0x7fff001fed06 = 0x4f;
    *(uint8_t*)0x7fff001fed05 = 0x4a;
    *(uint8_t*)0x7fff001fed04 = 0x54;
    *(uint8_t*)0x7fff001fed03 = 0x10;
    *(uint8_t*)0x7fff001fed02 = 0xa8;
    *(uint8_t*)0x7fff001fed01 = 0x48;
    *(uint64_t*)0x7fff001fed00 = v3450;

    // 0x180a0dae9: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t121;
    *(uint8_t*)0x7fff001fed66 = t122;
    *(uint8_t*)0x7fff001fed65 = t123;
    *(uint8_t*)0x7fff001fed64 = t124;
    *(uint8_t*)0x7fff001fed63 = t125;
    *(uint8_t*)0x7fff001fed62 = t126;
    *(uint8_t*)0x7fff001fed61 = t127;
    *(uint64_t*)0x7fff001fed60 = v3463;

    // 0x180a0daf5: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t128;
    *(uint8_t*)0x7fff001fed86 = t129;
    *(uint8_t*)0x7fff001fed85 = t130;
    *(uint8_t*)0x7fff001fed84 = t131;
    *(uint8_t*)0x7fff001fed83 = t132;
    *(uint8_t*)0x7fff001fed82 = t133;
    *(uint8_t*)0x7fff001fed81 = t134;
    *(uint64_t*)0x7fff001fed80 = v3476;

    // 0x180a0db01: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v3489;

    // 0x180a0db0d: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t135;
    *(uint8_t*)0x7fff001fed7e = t136;
    *(uint8_t*)0x7fff001fed7d = t137;
    *(uint8_t*)0x7fff001fed7c = t138;
    *(uint8_t*)0x7fff001fed7b = t139;
    *(uint8_t*)0x7fff001fed7a = t140;
    *(uint8_t*)0x7fff001fed79 = t141;
    *(uint64_t*)0x7fff001fed78 = v3502;

    // 0x180a0db1c: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = t142;
    *(uint8_t*)0x7fff001fec66 = t143;
    *(uint8_t*)0x7fff001fec65 = t144;
    *(uint8_t*)0x7fff001fec64 = t145;
    *(uint8_t*)0x7fff001fec63 = t146;
    *(uint8_t*)0x7fff001fec62 = t147;
    *(uint8_t*)0x7fff001fec61 = t148;
    *(uint64_t*)0x7fff001fec60 = v3515;

    // 0x180a0db2b: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = t149;
    *(uint8_t*)0x7fff001fec56 = t150;
    *(uint8_t*)0x7fff001fec55 = t151;
    *(uint8_t*)0x7fff001fec54 = t152;
    *(uint8_t*)0x7fff001fec53 = t153;
    *(uint8_t*)0x7fff001fec52 = t154;
    *(uint8_t*)0x7fff001fec51 = t155;
    *(uint64_t*)0x7fff001fec50 = v3528;

    // 0x180a0db3a: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t156;
    *(uint8_t*)0x7fff001fed5e = t157;
    *(uint8_t*)0x7fff001fed5d = t158;
    *(uint8_t*)0x7fff001fed5c = t159;
    *(uint8_t*)0x7fff001fed5b = t160;
    *(uint8_t*)0x7fff001fed5a = t161;
    *(uint8_t*)0x7fff001fed59 = t162;
    *(uint64_t*)0x7fff001fed58 = v3541;

    // 0x180a0db49: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v3554;

    // 0x180a0db58: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = t163;
    *(uint8_t*)0x7fff001fec5e = t164;
    *(uint8_t*)0x7fff001fec5d = t165;
    *(uint8_t*)0x7fff001fec5c = t166;
    *(uint8_t*)0x7fff001fec5b = t167;
    *(uint8_t*)0x7fff001fec5a = t168;
    *(uint8_t*)0x7fff001fec59 = t169;
    *(uint64_t*)0x7fff001fec58 = v3567;

    // 0x180a0db67: mov qword ptr [rbp - 0x1e8], r8
    *(uint8_t*)0x7fff001fec4f = t170;
    *(uint8_t*)0x7fff001fec4e = t171;
    *(uint8_t*)0x7fff001fec4d = t172;
    *(uint8_t*)0x7fff001fec4c = t173;
    *(uint8_t*)0x7fff001fec4b = t174;
    *(uint8_t*)0x7fff001fec4a = t175;
    *(uint8_t*)0x7fff001fec49 = t176;
    *(uint64_t*)0x7fff001fec48 = v3580;

    // 0x180a0db76: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t177;
    *(uint8_t*)0x7fff001fedce = t178;
    *(uint8_t*)0x7fff001fedcd = t179;
    *(uint8_t*)0x7fff001fedcc = t180;
    *(uint8_t*)0x7fff001fedcb = t181;
    *(uint8_t*)0x7fff001fedca = t182;
    *(uint8_t*)0x7fff001fedc9 = t183;
    *(uint64_t*)0x7fff001fedc8 = v3593;

    // 0x180a0db82: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3606;

    // 0x180a0db91: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3619;

    // 0x180a0dba1: movups xmmword ptr [rdi + r13], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x180a0dbaf: mov dword ptr [rbp - 0xe4], esi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint32_t*)0x7fff001fed4c = 0x1;

    // 0x180a0dbba: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3685;

    // 0x180a0dc10: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3778;

    // 0x180a0dd46: mov qword ptr [rbp - 0x1c8], r12
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x7f;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x1f;
    *(uint8_t*)0x7fff001fec69 = 0xee;
    *(uint64_t*)0x7fff001fec68 = v2673;

    // 0x180a0dd5c: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x8;

    // 0x180a0dd6c: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0dd80: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0ddb3: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4360;

    // 0x180a0def0: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x8;

    // 0x180a0defd: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0df0d: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0df30: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4893;

    // 0x180a0df78: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4980;

    // 0x180a0e012: mov qword ptr [rcx + rax], r10
    *(uint64_t*)0x7fff001fece0 = v5078;

    // 0x180a0e11d: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5452;

    // 0x180a0e12d: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5474;

    // 0x180a0e138: mov dword ptr [rbp - 0x88], edx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180a0e143: mov dword ptr [rbp - 0x80], edx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180a0e153: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0e162: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0e182: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5078;

    // 0x180a0e18d: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5633;

    // 0x180a0e1ce: mov qword ptr [rdx + rax], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5078;

    // 0x180a0e230: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x8c;
    *(uint8_t*)0x7fff001fec7e = 0xcc;
    *(uint8_t*)0x7fff001fec7d = 0x89;
    *(uint8_t*)0x7fff001fec7c = 0x58;
    *(uint8_t*)0x7fff001fec7b = 0xa7;
    *(uint8_t*)0x7fff001fec7a = 0x77;
    *(uint8_t*)0x7fff001fec79 = 0x3d;
    *(uint64_t*)0x7fff001fec78 = v5857;

    // 0x180a0e26f: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x7d;
    *(uint8_t*)0x7fff001fed6e = 0xd3;
    *(uint8_t*)0x7fff001fed6d = 0x81;
    *(uint8_t*)0x7fff001fed6c = 0xf;
    *(uint8_t*)0x7fff001fed6b = 0x22;
    *(uint8_t*)0x7fff001fed6a = 0xc1;
    *(uint8_t*)0x7fff001fed69 = 0x20;
    *(uint64_t*)0x7fff001fed68 = v5918;

    // 0x180a0e283: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x1;
    *(uint8_t*)0x7fff001ff043 = 0x80;
    *(uint8_t*)0x7fff001ff042 = 0x33;
    *(uint8_t*)0x7fff001ff041 = 0xf;
    *(uint64_t*)0x7fff001ff040 = v5937;

    // 0x180a0e29b: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5711;

    // 0x180a0e2b3: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x60;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x4;
    *(uint64_t*)0x7fff001fec90 = v5993;

    // 0x180a0e335: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6163;

    // 0x180a0e342: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6184;

    // 0x180a0e35b: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v6208;

    // 0x180a0e374: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v6229;

    // 0x180a0e388: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v6254;

    // 0x180a0e39c: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6275;

    // 0x180a0e3b1: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v6304;

    // 0x180a0e3bb: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6323;

    // 0x180a0e422: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6421;

    // 0x180a0e4d7: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0xbf;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0x7e;
    *(uint8_t*)0x7fff001fecbc = 0xee;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xdf;
    *(uint8_t*)0x7fff001fecb9 = 0xdb;
    *(uint64_t*)0x7fff001fecb8 = v6627;

    // 0x180a0e511: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x3;
    *(uint64_t*)0x7fff001fecd0 = v6705;

    // 0x180a0e525: mov dword ptr [rbp - 0xdc], eax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x180a0e52f: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3;
    *(uint64_t*)0x7fff001fecc8 = v6744;

    // 0x180a0e554: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6788;

    // 0x180a0e603: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180a0e60e: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v7004;

    // 0x180a0e618: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v7022;

    // 0x180a0e625: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7037;

    // 0x180a0e675: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7114;

    // 0x180a0e693: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v7149;

    // 0x180a0e69e: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v7167;

    // 0x180a0e6e9: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v7242;

    // 0x180a0e74e: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x180a0e781: movups xmmword ptr [r15 + rcx], xmm1
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint128_t*)0x7fff001ff030 = 0x0;

    // 0x180a0e790: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x19;
    *(uint8_t*)0x7fff001fed8e = 0x8f;
    *(uint8_t*)0x7fff001fed8d = 0x97;
    *(uint8_t*)0x7fff001fed8c = 0xc2;
    *(uint8_t*)0x7fff001fed8b = 0x64;
    *(uint8_t*)0x7fff001fed8a = 0x19;
    *(uint8_t*)0x7fff001fed89 = 0x34;
    *(uint64_t*)0x7fff001fed88 = v7443;

    // 0x180a0e7f1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x87;
    *(uint8_t*)0x7fff001fee16 = 0xb1;
    *(uint8_t*)0x7fff001fee15 = 0x16;
    *(uint8_t*)0x7fff001fee14 = 0xc3;
    *(uint8_t*)0x7fff001fee13 = 0x13;
    *(uint8_t*)0x7fff001fee12 = 0x19;
    *(uint8_t*)0x7fff001fee11 = 0x3e;
    *(uint64_t*)0x7fff001fee10 = v7577;

    // 0x180a0e810: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7617;

    // 0x180a0e81a: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7532;

    // 0x180a0e82f: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v7661;

    // 0x180a0e83d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t184;
    *(uint8_t*)0x7fff001fed66 = t185;
    *(uint8_t*)0x7fff001fed65 = t186;
    *(uint8_t*)0x7fff001fed64 = t187;
    *(uint8_t*)0x7fff001fed63 = t188;
    *(uint8_t*)0x7fff001fed62 = t189;
    *(uint8_t*)0x7fff001fed61 = t190;
    *(uint64_t*)0x7fff001fed60 = v7683;

    // 0x180a0e870: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7743;

    // 0x180a0e877: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7615;

    // 0x180a0e882: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t191;
    *(uint8_t*)0x7fff001fed86 = t192;
    *(uint8_t*)0x7fff001fed85 = t193;
    *(uint8_t*)0x7fff001fed84 = t194;
    *(uint8_t*)0x7fff001fed83 = t195;
    *(uint8_t*)0x7fff001fed82 = t196;
    *(uint8_t*)0x7fff001fed81 = t197;
    *(uint64_t*)0x7fff001fed80 = v7776;

    // 0x180a0e8fb: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t198;
    *(uint8_t*)0x7fff001fed5e = t199;
    *(uint8_t*)0x7fff001fed5d = t200;
    *(uint8_t*)0x7fff001fed5c = t201;
    *(uint8_t*)0x7fff001fed5b = t202;
    *(uint8_t*)0x7fff001fed5a = t203;
    *(uint8_t*)0x7fff001fed59 = t204;
    *(uint64_t*)0x7fff001fed58 = v7948;

    // 0x180a0e931: cmp eax, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x7;

    // 0x180a0e947: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0e94d: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8010;

    // 0x180a0e962: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8083;

    // 0x180a0e968: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8106;

    // 0x180a0e971: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0e98a: mov dword ptr [r8 + rax], ebx
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x0;

    // 0x180a0e98e: cmp edx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0e9a3: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180a0e9be: cmp edx, 0xb
    *(bytes<0>*)<sym> = 0xfffffff9;

    // 0x180a0e9ce: cmp eax, 7
    *(bytes<0>*)<sym> = 0xfffffff9;

    // 0x180a0e9d8: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0e9f3: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x7ffffff;

    // 0x180a0ea1f: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8409;

    // 0x180a0eb5d: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x82;
    *(uint8_t*)0x7fff001fedae = 0x33;
    *(uint8_t*)0x7fff001fedad = 0x81;
    *(uint8_t*)0x7fff001fedac = 0x11;
    *(uint8_t*)0x7fff001fedab = 0x1e;
    *(uint8_t*)0x7fff001fedaa = 0xbe;
    *(uint8_t*)0x7fff001feda9 = 0xdf;
    *(uint64_t*)0x7fff001feda8 = v8792;

    // 0x180a0eb9f: mov qword ptr [r15 + rdi], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v8849;

    // 0x180a0eca5: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfffffff6;

    // 0x180a0ecb9: cmp esi, 7
    *(bytes<0>*)<sym> = 0x7fffff6;

    // 0x180a0eccd: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0ece6: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x7ffffff;

    // 0x180a0eda2: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0edb6: cmp ecx, 2
    *(bytes<0>*)<sym> = 0x14;

    // 0x180a0edfe: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0ee04: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0ee12: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = 0x87;
    *(uint8_t*)0x7fff001fee46 = 0xb1;
    *(uint8_t*)0x7fff001fee45 = 0x16;
    *(uint8_t*)0x7fff001fee44 = 0xc3;
    *(uint8_t*)0x7fff001fee43 = 0x13;
    *(uint8_t*)0x7fff001fee42 = 0x19;
    *(uint8_t*)0x7fff001fee41 = 0x3e;
    *(uint64_t*)0x7fff001fee40 = v9713;

    // 0x180a0ee1d: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
    *(uint64_t*)0x7fff001fee48 = v9726;

    // 0x180a0ee29: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t212;
    *(uint8_t*)0x7fff001fee7e = t213;
    *(uint8_t*)0x7fff001fee7d = t214;
    *(uint8_t*)0x7fff001fee7c = t215;
    *(uint8_t*)0x7fff001fee7b = t216;
    *(uint8_t*)0x7fff001fee7a = t217;
    *(uint8_t*)0x7fff001fee79 = t218;
    *(uint64_t*)0x7fff001fee78 = v9739;

    // 0x180a0ee35: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t219;
    *(uint8_t*)0x7fff001feebe = t220;
    *(uint8_t*)0x7fff001feebd = t221;
    *(uint8_t*)0x7fff001feebc = t222;
    *(uint8_t*)0x7fff001feebb = t223;
    *(uint8_t*)0x7fff001feeba = t224;
    *(uint8_t*)0x7fff001feeb9 = t225;
    *(uint64_t*)0x7fff001feeb8 = v9752;

    // 0x180a0ee5d: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a0ef69: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t226;
    *(uint8_t*)0x7fff001feec6 = t227;
    *(uint8_t*)0x7fff001feec5 = t228;
    *(uint8_t*)0x7fff001feec4 = t229;
    *(uint8_t*)0x7fff001feec3 = t230;
    *(uint8_t*)0x7fff001feec2 = t231;
    *(uint8_t*)0x7fff001feec1 = t232;
    *(uint64_t*)0x7fff001feec0 = v10163;

    // 0x180a0ef8a: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t233;
    *(uint8_t*)0x7fff001fef0e = t234;
    *(uint8_t*)0x7fff001fef0d = t235;
    *(uint8_t*)0x7fff001fef0c = t236;
    *(uint8_t*)0x7fff001fef0b = t237;
    *(uint8_t*)0x7fff001fef0a = t238;
    *(uint8_t*)0x7fff001fef09 = t239;
    *(uint64_t*)0x7fff001fef08 = v10198;

    // 0x180a0efcf: cmp qword ptr [rbp - 0x178], 0
    *(bytes<0>*)<sym> = v6627;

    // 0x180a0f0f7: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t240;
    *(uint8_t*)0x7fff001fedce = t241;
    *(uint8_t*)0x7fff001fedcd = t242;
    *(uint8_t*)0x7fff001fedcc = t243;
    *(uint8_t*)0x7fff001fedcb = t244;
    *(uint8_t*)0x7fff001fedca = t245;
    *(uint8_t*)0x7fff001fedc9 = t246;
    *(uint64_t*)0x7fff001fedc8 = v10665;

    // 0x180a0f11d: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v10378;

    // 0x180a0f15a: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t247;
    *(uint8_t*)0x7fff001fef66 = t248;
    *(uint8_t*)0x7fff001fef65 = t249;
    *(uint8_t*)0x7fff001fef64 = t250;
    *(uint8_t*)0x7fff001fef63 = t251;
    *(uint8_t*)0x7fff001fef62 = t252;
    *(uint8_t*)0x7fff001fef61 = t253;
    *(uint64_t*)0x7fff001fef60 = v10433;

    // 0x180a0f176: mov qword ptr [r12 + 0x138], r11
    *(uint8_t*)0x7fff001fef7f = t254;
    *(uint8_t*)0x7fff001fef7e = t255;
    *(uint8_t*)0x7fff001fef7d = t256;
    *(uint8_t*)0x7fff001fef7c = t257;
    *(uint8_t*)0x7fff001fef7b = t258;
    *(uint8_t*)0x7fff001fef7a = t259;
    *(uint8_t*)0x7fff001fef79 = t260;
    *(uint64_t*)0x7fff001fef78 = v10471;

    // 0x180a0f195: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10643;

    // 0x180a0f204: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t261;
    *(uint8_t*)0x7fff001fefbe = t262;
    *(uint8_t*)0x7fff001fefbd = t263;
    *(uint8_t*)0x7fff001fefbc = t264;
    *(uint8_t*)0x7fff001fefbb = t265;
    *(uint8_t*)0x7fff001fefba = t266;
    *(uint8_t*)0x7fff001fefb9 = t267;
    *(uint64_t*)0x7fff001fefb8 = v11016;

    // 0x180a0f20c: mov qword ptr [r12 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v11008;

    // 0x180a0f214: mov qword ptr [r12 + 0x180], rbx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11000;

    // 0x180a0f249: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xf6;
    *(uint8_t*)0x7fff001fefde = 0xe;
    *(uint8_t*)0x7fff001fefdd = 0x4f;
    *(uint8_t*)0x7fff001fefdc = 0xdd;
    *(uint8_t*)0x7fff001fefdb = 0xcb;
    *(uint8_t*)0x7fff001fefda = 0x7;
    *(uint8_t*)0x7fff001fefd9 = 0x41;
    *(uint64_t*)0x7fff001fefd8 = v11077;

    // 0x180392dad: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x2d;
    *(uint64_t*)0x7fff001fee38 = 0x180392db2;

    // 0x180392dba: call qword ptr [rax + 0x18]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x2d;
    *(uint64_t*)0x7fff001feff8 = 0x180392dbd;

    // 0x1202: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
