# Devirtualized pseudocode — chain bdll_1803b5566

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b5566` |
| seed | `0xf3eee31328645a2a` |
| insns_emulated | `10000` |
| expected_insns | `8622` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3f4c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1698 |
| raw mem_writes | 17914 |
| stmts after lifting | 19612 |
| constant-only writes before fold | 18626 |
| constant-only writes after fold  | 18626 |
| byte-stores coalesced | 174 |
| stmts killed by DCE | 17808 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.43 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3f4e
```

## CSE common sub-expressions

```
    t1 = (v5087 + v5263)
    t2 = (v6816 + v6814)
    t3 = (v6824 * v6816)
    t4 = (v6826 - v6820)
    t5 = (v6830 + v6814)
    t6 = (v6846 + v6820)
    t7 = (v6890 - v6883)
    t8 = (v6900 + v6892)
    t9 = (v6924 - v6912)
   t10 = (v6940 + v6932)
   t11 = (v6902 - v6912)
   t12 = (v6912 + v6883)
   t13 = (v6950 - v6968)
   t14 = (v6958 + v6968)
   t15 = (v6988 + v6980)
   t16 = (v6990 + v7007)
   t17 = (v7019 + v5280)
   t18 = (v7035 - v7031)
   t19 = (v7045 + v7037)
   t20 = (v7021 - v7031)
   t21 = (v7031 + v7057)
   t22 = (v7061 - v7077)
   t23 = (v7069 + v7077)
   t24 = (v7099 + v7091)
   t25 = (v7101 + v7109)
   t26 = (v8188 + v8237)
   t27 = (v8250 - v8145)
   t28 = (v8258 - v8214)
   t29 = (v8288 + v8274)
   t30 = (v9358 + v9350)
   t31 = (v9350 + v2053)
   t32 = concat(extract<63:8>(v9313), 0x0)
   t33 = zext<?>(v9604)
   t34 = concat(extract<63:8>(v9605), 0x0)
   t35 = (v10921 + v10931)
   t36 = (v10956 * v10958)
   t37 = (v10999 * v10993)
   t38 = (v11001 + v10960)
   t39 = (v10958 * v10997)
   t40 = (v11013 + v8237)
   t41 = (v10993 * v11025)
   t42 = (v11027 + v11017)
   t43 = (v11039 + v11005)
   t44 = extract<63:56>(v2059)
   t45 = extract<55:48>(v2059)
   t46 = extract<47:40>(v2059)
   t47 = extract<39:32>(v2059)
   t48 = extract<31:24>(v2059)
   t49 = extract<23:16>(v2059)
   t50 = extract<15:8>(v2059)
   t51 = extract<63:56>(v2050)
   t52 = extract<55:48>(v2050)
   t53 = extract<47:40>(v2050)
   t54 = extract<39:32>(v2050)
   t55 = extract<31:24>(v2050)
   t56 = extract<23:16>(v2050)
   t57 = extract<15:8>(v2050)
   t58 = extract<63:56>(v2056)
   t59 = extract<55:48>(v2056)
   t60 = extract<47:40>(v2056)
   t61 = extract<39:32>(v2056)
   t62 = extract<31:24>(v2056)
   t63 = extract<23:16>(v2056)
   t64 = extract<15:8>(v2056)
   t65 = extract<63:56>(v2048)
   t66 = extract<55:48>(v2048)
   t67 = extract<47:40>(v2048)
   t68 = extract<39:32>(v2048)
   t69 = extract<31:24>(v2048)
   t70 = extract<23:16>(v2048)
   t71 = extract<15:8>(v2048)
   t72 = extract<63:56>(v2049)
   t73 = extract<55:48>(v2049)
   t74 = extract<47:40>(v2049)
   t75 = extract<39:32>(v2049)
   t76 = extract<31:24>(v2049)
   t77 = extract<23:16>(v2049)
   t78 = extract<15:8>(v2049)
   t79 = extract<63:56>(v2055)
   t80 = extract<55:48>(v2055)
   t81 = extract<47:40>(v2055)
   t82 = extract<39:32>(v2055)
   t83 = extract<31:24>(v2055)
   t84 = extract<23:16>(v2055)
   t85 = extract<15:8>(v2055)
   t86 = extract<63:56>(v2054)
   t87 = extract<55:48>(v2054)
   t88 = extract<47:40>(v2054)
   t89 = extract<39:32>(v2054)
   t90 = extract<31:24>(v2054)
   t91 = extract<23:16>(v2054)
   t92 = extract<15:8>(v2054)
   t93 = extract<63:56>(v2051)
   t94 = extract<55:48>(v2051)
   t95 = extract<47:40>(v2051)
   t96 = extract<39:32>(v2051)
   t97 = extract<31:24>(v2051)
   t98 = extract<23:16>(v2051)
   t99 = extract<15:8>(v2051)
  t100 = extract<63:56>(v2247)
  t101 = extract<55:48>(v2247)
  t102 = extract<47:40>(v2247)
  t103 = extract<39:32>(v2247)
  t104 = extract<31:24>(v2247)
  t105 = extract<23:16>(v2247)
  t106 = extract<15:8>(v2247)
  t107 = extract<63:56>(v2058)
  t108 = extract<55:48>(v2058)
  t109 = extract<47:40>(v2058)
  t110 = extract<39:32>(v2058)
  t111 = extract<31:24>(v2058)
  t112 = extract<23:16>(v2058)
  t113 = extract<15:8>(v2058)
  t114 = extract<63:56>(v2053)
  t115 = extract<55:48>(v2053)
  t116 = extract<47:40>(v2053)
  t117 = extract<39:32>(v2053)
  t118 = extract<31:24>(v2053)
  t119 = extract<23:16>(v2053)
  t120 = extract<15:8>(v2053)
  t121 = extract<63:56>(v2057)
  t122 = extract<55:48>(v2057)
  t123 = extract<47:40>(v2057)
  t124 = extract<39:32>(v2057)
  t125 = extract<31:24>(v2057)
  t126 = extract<23:16>(v2057)
  t127 = extract<15:8>(v2057)
  t128 = extract<63:56>(v4954)
  t129 = extract<55:48>(v4954)
  t130 = extract<47:40>(v4954)
  t131 = extract<39:32>(v4954)
  t132 = extract<31:24>(v4954)
  t133 = extract<23:16>(v4954)
  t134 = extract<15:8>(v4954)
  t135 = extract<63:56>(v5009)
  t136 = extract<55:48>(v5009)
  t137 = extract<47:40>(v5009)
  t138 = extract<39:32>(v5009)
  t139 = extract<31:24>(v5009)
  t140 = extract<23:16>(v5009)
  t141 = extract<15:8>(v5009)
  t142 = extract<63:56>(v5035)
  t143 = extract<55:48>(v5035)
  t144 = extract<47:40>(v5035)
  t145 = extract<39:32>(v5035)
  t146 = extract<31:24>(v5035)
  t147 = extract<23:16>(v5035)
  t148 = extract<15:8>(v5035)
  t149 = extract<63:56>(v5280)
  t150 = extract<55:48>(v5280)
  t151 = extract<47:40>(v5280)
  t152 = extract<39:32>(v5280)
  t153 = extract<31:24>(v5280)
  t154 = extract<23:16>(v5280)
  t155 = extract<15:8>(v5280)
  t156 = extract<63:56>(v6783)
  t157 = extract<55:48>(v6783)
  t158 = extract<47:40>(v6783)
  t159 = extract<39:32>(v6783)
  t160 = extract<31:24>(v6783)
  t161 = extract<23:16>(v6783)
  t162 = extract<15:8>(v6783)
  t163 = extract<63:56>(v6862)
  t164 = extract<55:48>(v6862)
  t165 = extract<47:40>(v6862)
  t166 = extract<39:32>(v6862)
  t167 = extract<31:24>(v6862)
  t168 = extract<23:16>(v6862)
  t169 = extract<15:8>(v6862)
  t170 = extract<63:56>(v7011)
  t171 = extract<55:48>(v7011)
  t172 = extract<47:40>(v7011)
  t173 = extract<39:32>(v7011)
  t174 = extract<31:24>(v7011)
  t175 = extract<23:16>(v7011)
  t176 = extract<15:8>(v7011)
  t177 = extract<63:56>(v7113)
  t178 = extract<55:48>(v7113)
  t179 = extract<47:40>(v7113)
  t180 = extract<39:32>(v7113)
  t181 = extract<31:24>(v7113)
  t182 = extract<23:16>(v7113)
  t183 = extract<15:8>(v7113)
  t184 = extract<63:56>(v8112)
  t185 = extract<55:48>(v8112)
  t186 = extract<47:40>(v8112)
  t187 = extract<39:32>(v8112)
  t188 = extract<31:24>(v8112)
  t189 = extract<23:16>(v8112)
  t190 = extract<15:8>(v8112)
  t191 = extract<63:56>(v8237)
  t192 = extract<55:48>(v8237)
  t193 = extract<47:40>(v8237)
  t194 = extract<39:32>(v8237)
  t195 = extract<31:24>(v8237)
  t196 = extract<23:16>(v8237)
  t197 = extract<15:8>(v8237)
  t198 = extract<63:56>(v8296)
  t199 = extract<55:48>(v8296)
  t200 = extract<47:40>(v8296)
  t201 = extract<39:32>(v8296)
  t202 = extract<31:24>(v8296)
  t203 = extract<23:16>(v8296)
  t204 = extract<15:8>(v8296)
  t205 = extract<63:56>(v9313)
  t206 = extract<55:48>(v9313)
  t207 = extract<47:40>(v9313)
  t208 = extract<39:32>(v9313)
  t209 = extract<31:24>(v9313)
  t210 = extract<23:16>(v9313)
  t211 = extract<15:8>(v9313)
  t212 = extract<63:56>(v9360)
  t213 = extract<55:48>(v9360)
  t214 = extract<47:40>(v9360)
  t215 = extract<39:32>(v9360)
  t216 = extract<31:24>(v9360)
  t217 = extract<23:16>(v9360)
  t218 = extract<15:8>(v9360)
  t219 = extract<63:56>(v9379)
  t220 = extract<55:48>(v9379)
  t221 = extract<47:40>(v9379)
  t222 = extract<39:32>(v9379)
  t223 = extract<31:24>(v9379)
  t224 = extract<23:16>(v9379)
  t225 = extract<15:8>(v9379)
  t226 = extract<31:0>(v9540)
  t227 = extract<63:56>(v10368)
  t228 = extract<55:48>(v10368)
  t229 = extract<47:40>(v10368)
  t230 = extract<39:32>(v10368)
  t231 = extract<31:24>(v10368)
  t232 = extract<23:16>(v10368)
  t233 = extract<15:8>(v10368)
  t234 = extract<63:56>(v10381)
  t235 = extract<55:48>(v10381)
  t236 = extract<47:40>(v10381)
  t237 = extract<39:32>(v10381)
  t238 = extract<31:24>(v10381)
  t239 = extract<23:16>(v10381)
  t240 = extract<15:8>(v10381)
  t241 = extract<63:56>(v10878)
  t242 = extract<55:48>(v10878)
  t243 = extract<47:40>(v10878)
  t244 = extract<39:32>(v10878)
  t245 = extract<31:24>(v10878)
  t246 = extract<23:16>(v10878)
  t247 = extract<15:8>(v10878)
  t248 = extract<63:56>(v10935)
  t249 = extract<55:48>(v10935)
  t250 = extract<47:40>(v10935)
  t251 = extract<39:32>(v10935)
  t252 = extract<31:24>(v10935)
  t253 = extract<23:16>(v10935)
  t254 = extract<15:8>(v10935)
  t255 = extract<63:56>(v11043)
  t256 = extract<55:48>(v11043)
  t257 = extract<47:40>(v11043)
  t258 = extract<39:32>(v11043)
  t259 = extract<31:24>(v11043)
  t260 = extract<23:16>(v11043)
  t261 = extract<15:8>(v11043)
  t262 = extract<63:56>(v11212)
  t263 = extract<55:48>(v11212)
  t264 = extract<47:40>(v11212)
  t265 = extract<39:32>(v11212)
  t266 = extract<31:24>(v11212)
  t267 = extract<23:16>(v11212)
  t268 = extract<15:8>(v11212)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808d5792: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ca1f14: mov rbp, rsp
    rbp = v2770;

    // 0x180ca1f1e: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180ca1f26: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x180ca1f2e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180ca1f4d: mov r15, rax
    r15 = v2809;

    // 0x180ca1f6b: mov r8, r11
    r8 = v2794;

    // 0x180ca1f6e: xor r8, rdi
    r8 = v2832;

    // 0x180ca1f75: mov rcx, r8
    rcx = v2843;

    // 0x180ca1f7c: mov rdx, r8
    rdx = v2843;

    // 0x180ca1f9a: mov r8, r11
    r8 = v2794;

    // 0x180ca1f9d: xor r8, rdi
    r8 = v2891;

    // 0x180ca1fa4: mov rcx, r8
    rcx = v2902;

    // 0x180ca1fab: mov r9, r8
    r9 = v2902;

    // 0x180ca1fbf: mov rbx, r9
    rbx = v2938;

    // 0x180ca1fd9: mov r8, r11
    r8 = v2794;

    // 0x180ca1fdc: xor r8, rdx
    r8 = v2960;

    // 0x180ca1fe3: mov rcx, r8
    rcx = v2971;

    // 0x180ca1fea: mov r9, r8
    r9 = v2971;

    // 0x180ca2014: or rcx, rdi
    rcx = v2953;

    // 0x180ca2024: mov r8, r11
    r8 = v2794;

    // 0x180ca2027: xor r8, rdi
    r8 = v3054;

    // 0x180ca202e: mov rcx, r8
    rcx = v3065;

    // 0x180ca2035: mov r9, r8
    r9 = v3065;

    // 0x180ca2069: imul rcx, rdi
    rcx = v3094;

    // 0x180ca2080: mov r8, rdi
    r8 = v3167;

    // 0x180ca20bc: mov rdx, rdi
    rdx = v3240;

    // 0x180ca20bf: or rdx, r8
    rdx = v3169;

    // 0x180ca20e4: add r10, rax
    r10 = v3322;

    // 0x180ca20f1: mov rdx, r11
    rdx = v2794;

    // 0x180ca20f4: xor rdx, rax
    rdx = v3338;

    // 0x180ca20fb: mov rcx, rdx
    rcx = v3349;

    // 0x180ca2102: mov rsi, rdx
    rsi = v3349;

    // 0x180ca2116: mov rbx, r11
    rbx = v2794;

    // 0x180ca2119: xor rbx, r9
    rbx = v3378;

    // 0x180ca2120: mov rcx, rbx
    rcx = v3389;

    // 0x180ca2127: mov rdi, rbx
    rdi = v3389;

    // 0x180ca212e: shr rdi, cl
    rdi = v3404;

    // 0x180ca2149: mov r9, r11
    r9 = v2794;

    // 0x180ca214c: xor r9, rdx
    r9 = v3440;

    // 0x180ca2153: mov rcx, r9
    rcx = v3451;

    // 0x180ca215a: mov rax, r9
    rax = v3451;

    // 0x180ca216e: mov r14, r11
    r14 = v2794;

    // 0x180ca2171: xor r14, rbx
    r14 = v3480;

    // 0x180ca2178: mov rcx, r14
    rcx = v3491;

    // 0x180ca217f: mov r15, r14
    r15 = v3491;

    // 0x180ca222c: mov r15, r11
    r15 = v2794;

    // 0x180ca222f: xor r15, r14
    r15 = v3723;

    // 0x180ca2236: mov rcx, r15
    rcx = v3734;

    // 0x180ca223d: mov rbx, r15
    rbx = v3734;

    // 0x180ca2255: mov r13, r11
    r13 = v2794;

    // 0x180ca2258: xor r13, r12
    r13 = v3774;

    // 0x180ca225f: mov rcx, r13
    rcx = v3785;

    // 0x180ca2266: mov rax, r13
    rax = v3785;

    // 0x180ca2281: mov rdx, rax
    rdx = v3832;

    // 0x180ca22a1: mov r14, r11
    r14 = v2794;

    // 0x180ca22a4: xor r14, rbx
    r14 = v3861;

    // 0x180ca22ab: mov rcx, r14
    rcx = v3872;

    // 0x180ca22b2: mov r15, r14
    r15 = v3872;

    // 0x180ca22f2: mov r14, r11
    r14 = v2794;

    // 0x180ca22f5: xor r14, rbx
    r14 = v3958;

    // 0x180ca22fc: mov rcx, r14
    rcx = v3969;

    // 0x180ca2303: mov r15, r14
    r15 = v3969;

    // 0x180ca2340: mov r12, r11
    r12 = v2794;

    // 0x180ca2343: xor r12, r15
    r12 = v4053;

    // 0x180ca234a: mov rcx, r12
    rcx = v4064;

    // 0x180ca2351: mov r14, r12
    r14 = v4064;

    // 0x180ca236c: mov r12, r11
    r12 = v2794;

    // 0x180ca236f: xor r12, r15
    r12 = v4104;

    // 0x180ca2376: mov rcx, r12
    rcx = v4115;

    // 0x180ca237d: mov rax, r12
    rax = v4115;

    // 0x180ca238e: mov r15, rax
    r15 = v4151;

    // 0x180ca239a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2796;

    // 0x180ca239e: mov rax, qword ptr [rbp - 0x50]
    rax = v3199;

    // 0x180ca23a8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3128;

    // 0x180ca23b2: mov rdx, rax
    rdx = v4179;

    // 0x180ca23b8: mov r12, r15
    r12 = v4155;

    // 0x180ca23dd: mov r14, r11
    r14 = v2794;

    // 0x180ca23e0: xor r14, rbx
    r14 = v4256;

    // 0x180ca23e7: mov rcx, r14
    rcx = v4267;

    // 0x180ca23ee: mov r15, r14
    r15 = v4267;

    // 0x180ca2402: mov rdi, r12
    rdi = v4228;

    // 0x180ca241e: mov r12, rbx
    r12 = v4344;

    // 0x180ca2432: mov r14, r11
    r14 = v2794;

    // 0x180ca2435: xor r14, rbx
    r14 = v4359;

    // 0x180ca243c: mov rcx, r14
    rcx = v4370;

    // 0x180ca2443: mov r15, r14
    r15 = v4370;

    // 0x180ca247b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2673;

    // 0x180ca247f: mov rdx, qword ptr [rsi + 0x10]
    rdx = v2109;

    // 0x180ca248d: mov r12, rdx
    r12 = v4465;

    // 0x180ca2497: mov rcx, r12
    rcx = v4478;

    // 0x180ca249e: mov rax, r12
    rax = v4478;

    // 0x180ca24b9: mov r13, rdx
    r13 = v4465;

    // 0x180ca24c3: mov rcx, r13
    rcx = v4529;

    // 0x180ca24ca: mov r15, r13
    r15 = v4529;

    // 0x180ca24db: mov rdi, rax
    rdi = v4514;

    // 0x180ca24eb: mov rax, rdx
    rax = v4465;

    // 0x180ca24fc: mov rcx, rax
    rcx = v4600;

    // 0x180ca2503: mov r13, rax
    r13 = v4600;

    // 0x180ca254c: mov rcx, rdx
    rcx = v4692;

    // 0x180ca2553: mov r13, rdx
    r13 = v4692;

    // 0x180ca257a: mov r14, rcx
    r14 = v4750;

    // 0x180ca2584: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3167;

    // 0x180ca258a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2796;

    // 0x180ca25a2: or r9, qword ptr [rbp - 0x20]
    r9 = v3667;

    // 0x180ca25b0: mov r15, rbx
    r15 = v4770;

    // 0x180ca25b3: mov rax, qword ptr [rbp - 0x80]
    rax = v4201;

    // 0x180ca25b7: or rax, r14
    rax = v4837;

    // 0x180ca25be: mov rdx, rax
    rdx = v4839;

    // 0x180ca25d6: or rax, r12
    rax = v4817;

    // 0x180ca25e0: or r8, rax
    r8 = v4890;

    // 0x180ca25e3: or r8, rdx
    r8 = v4859;

    // 0x180ca25e6: or r9, qword ptr [rbp - 0x40]
    r9 = v4159;

    // 0x180ca25ea: or r9, r8
    r9 = v4915;

    // 0x180ca25f7: imul rax, r9
    rax = v4936;

    // 0x180ca2608: mov rax, rsi
    rax = v4463;

    // 0x180ca260b: imul rcx, qword ptr [rsi + 8]
    rcx = v2059;

    // 0x180ca2621: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2792;

    // 0x180ca2629: add rcx, qword ptr [rsi + 0x190]
    rcx = v4973;

    // 0x180ca2637: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x180ca2641: mov rcx, qword ptr [rsi + 0x38]
    rcx = v2050;

    // 0x180ca264c: mov rsi, qword ptr [rsi + 0x50]
    rsi = v2234;

    // 0x180ca2654: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x180ca2686: mov r8, qword ptr [rax + 0x80]
    r8 = v2049;

    // 0x180ca2697: mov r13, qword ptr [rbp - 0x10]
    r13 = v3564;

    // 0x180ca26ac: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2809;

    // 0x180ca26b3: mov rcx, r14
    rcx = v5113;

    // 0x180ca26b9: mov r10, rdx
    r10 = v5106;

    // 0x180ca26e0: mov r9, rbx
    r9 = v4971;

    // 0x180ca26f6: imul rdx, qword ptr [rbp - 0x18]
    rdx = v5140;

    // 0x180ca26fe: mov r9, qword ptr [rbp - 0x50]
    r9 = v3199;

    // 0x180ca2702: imul r10, r9
    r10 = v5197;

    // 0x180ca2713: mov rsi, rdx
    rsi = v5221;

    // 0x180ca272a: add r10, rdx
    r10 = v5241;

    // 0x180ca2742: mov r12, rbx
    r12 = v4971;

    // 0x180ca2745: add r8, rcx
    r8 = t1;

    // 0x180ca2756: mov rcx, r13
    rcx = v5091;

    // 0x180ca2759: sub rcx, r11
    rcx = v5310;

    // 0x180ca2760: add rcx, r11
    rcx = v2794;

    // 0x180ca2781: mov r8, rcx
    r8 = v5345;

    // 0x180ca279e: imul r15, rdx
    r15 = v5393;

    // 0x180ca27a2: mov r11, rdx
    r11 = v5386;

    // 0x180ca27a5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3275;

    // 0x180ca27af: imul rbx, r9
    rbx = v5411;

    // 0x180ca27c0: mov rcx, r12
    rcx = v5278;

    // 0x180ca2809: mov r12, qword ptr [rbp - 0x10]
    r12 = v5324;

    // 0x180ca283f: mov r12, r14
    r12 = v5113;

    // 0x180ca2846: imul r10, r11
    r10 = v5579;

    // 0x180ca284d: mov rax, rsi
    rax = v5401;

    // 0x180ca2859: imul r8, r9
    r8 = v5595;

    // 0x180ca285d: mov r14, r9
    r14 = v5205;

    // 0x180ca2886: mov rdx, r12
    rdx = v5577;

    // 0x180ca2899: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3128;

    // 0x180ca289d: imul r10, rsi
    r10 = v5677;

    // 0x180ca28cc: imul r15, r11
    r15 = v5720;

    // 0x180ca28d0: mov r9, r11
    r9 = v5399;

    // 0x180ca28e2: mov rax, r14
    rax = v5623;

    // 0x180ca28e9: sub r10, rbx
    r10 = v5760;

    // 0x180ca28ef: add rdx, rbx
    rdx = v5782;

    // 0x180ca28f2: mov r14, qword ptr [rbp - 0x60]
    r14 = v3167;

    // 0x180ca28fa: add rdx, r10
    rdx = v5790;

    // 0x180ca2938: imul rbx, rax
    rbx = v5840;

    // 0x180ca2974: mov r11, r12
    r11 = v5577;

    // 0x180ca298b: imul r15, rsi
    r15 = v5933;

    // 0x180ca299c: mov rdi, r9
    rdi = v5726;

    // 0x180ca29a6: imul rbx, r9
    rbx = v5921;

    // 0x180ca29be: sub r10, r12
    r10 = v6004;

    // 0x180ca29c4: add rdx, r12
    rdx = v6024;

    // 0x180ca29cb: add rdx, r10
    rdx = v6032;

    // 0x180ca29ce: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5106;

    // 0x180ca29e9: imul r8, rax
    r8 = v6064;

    // 0x180ca29fa: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2794;

    // 0x180ca2a01: mov r9, r10
    r9 = v6086;

    // 0x180ca2a04: xor r9, rax
    r9 = v6084;

    // 0x180ca2a0b: mov rcx, r9
    rcx = v6097;

    // 0x180ca2a12: mov rsi, r9
    rsi = v6097;

    // 0x180ca2a31: mov rax, r10
    rax = v6086;

    // 0x180ca2a34: mov r9, r10
    r9 = v6086;

    // 0x180ca2a41: xor rax, rdx
    rax = v6154;

    // 0x180ca2a48: mov rcx, rax
    rcx = v6163;

    // 0x180ca2a4f: mov r8, rax
    r8 = v6163;

    // 0x180ca2a7f: imul rax, rdi
    rax = v6230;

    // 0x180ca2a98: add rdx, rax
    rdx = v6238;

    // 0x180ca2a9b: mov rax, r10
    rax = v6086;

    // 0x180ca2aa8: xor rax, rdi
    rax = v6274;

    // 0x180ca2aaf: mov rcx, rax
    rcx = v6283;

    // 0x180ca2ab6: mov rsi, rax
    rsi = v6283;

    // 0x180ca2adf: imul r8, qword ptr [rbp - 0x48]
    r8 = v6343;

    // 0x180ca2ae4: mov rax, rsi
    rax = v6323;

    // 0x180ca2afa: mov rax, qword ptr [rbp - 0x28]
    rax = v2796;

    // 0x180ca2b08: or r14, qword ptr [rbp - 0x190]
    r14 = v3240;

    // 0x180ca2b0f: mov rax, qword ptr [rbp - 0x58]
    rax = v5048;

    // 0x180ca2b13: sub rax, r9
    rax = v6403;

    // 0x180ca2b16: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4877;

    // 0x180ca2b1d: or r14, rdi
    r14 = v6413;

    // 0x180ca2b20: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4817;

    // 0x180ca2b27: or r14, r11
    r14 = v6422;

    // 0x180ca2b2a: or r14, qword ptr [rbp - 0x20]
    r14 = v4839;

    // 0x180ca2b2e: imul rax, r14
    rax = v6405;

    // 0x180ca2b32: add rax, r9
    rax = v6438;

    // 0x180ca2b43: add rsi, r9
    rsi = v6461;

    // 0x180ca2b50: xor r9, r15
    r9 = v6471;

    // 0x180ca2b57: mov rcx, r9
    rcx = v6480;

    // 0x180ca2b5e: mov rbx, r9
    rbx = v6480;

    // 0x180ca2b76: imul r10, qword ptr [rbp - 0x80]
    r10 = v6375;

    // 0x180ca2b7b: mov rcx, rbx
    rcx = v6520;

    // 0x180ca2ba4: add rcx, r9
    rcx = v6573;

    // 0x180ca2bc2: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4465;

    // 0x180ca2bd0: mov rcx, rdi
    rcx = v6608;

    // 0x180ca2bd7: mov rax, rdi
    rax = v6608;

    // 0x180ca2bf8: sub rax, r9
    rax = v6671;

    // 0x180ca2bfb: sub rax, r12
    rax = v6679;

    // 0x180ca2c19: add rdx, r9
    rdx = v6717;

    // 0x180ca2c1c: add rdx, r12
    rdx = v6725;

    // 0x180ca2c2c: add rdi, rcx
    rdi = v6743;

    // 0x180ca2c33: mov r9, qword ptr [rbp - 0x70]
    r9 = v2673;

    // 0x180ca2c3a: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4954;

    // 0x180ca2c45: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5726;

    // 0x180ca2c4c: or rcx, qword ptr [rbp - 0x40]
    rcx = v6796;

    // 0x180ca2c50: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4859;

    // 0x180ca2c64: mov r8, qword ptr [rbp - 0x118]
    r8 = v5009;

    // 0x180ca2c6b: lea rdx, [r8 + rax]
    rdx = t2;

    // 0x180ca2c6f: imul rdi, rdx
    rdi = v6818;

    // 0x180ca2c7d: imul rdx, r8
    rdx = t3;

    // 0x180ca2c81: sub rdx, rdi
    rdx = t4;

    // 0x180ca2c84: add rdx, rax
    rdx = t5;

    // 0x180ca2c91: add rax, rdi
    rax = t6;

    // 0x180ca2c94: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4890;

    // 0x180ca2c9f: add rax, rdx
    rax = v6848;

    // 0x180ca2cb4: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5035;

    // 0x180ca2cbb: sub rdx, rax
    rdx = t7;

    // 0x180ca2cc8: add r8, rdx
    r8 = t8;

    // 0x180ca2ccb: mov rdx, rcx
    rdx = v6798;

    // 0x180ca2cce: imul rdx, r8
    rdx = v6902;

    // 0x180ca2cdc: mov r12, qword ptr [rbp - 0x78]
    r12 = v5022;

    // 0x180ca2ce7: sub r9, rdx
    r9 = t9;

    // 0x180ca2cf4: add r11, r9
    r11 = t10;

    // 0x180ca2cf7: sub r8, rdx
    r8 = t11;

    // 0x180ca2cfa: add rdx, rax
    rdx = t12;

    // 0x180ca2cfd: mov r10, qword ptr [rbp - 0x48]
    r10 = v4181;

    // 0x180ca2d01: imul r11, r10
    r11 = v6942;

    // 0x180ca2d05: sub r8, r11
    r8 = t13;

    // 0x180ca2d08: add rdx, r11
    rdx = t14;

    // 0x180ca2d15: add r15, rdx
    r15 = t15;

    // 0x180ca2d18: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4839;

    // 0x180ca2d1c: or rdx, rdi
    rdx = v6998;

    // 0x180ca2d1f: imul r8, rdx
    r8 = v6972;

    // 0x180ca2d23: add r15, r8
    r15 = t16;

    // 0x180ca2d30: add rax, qword ptr [rbp - 0x108]
    rax = t17;

    // 0x180ca2d37: mov r9, rcx
    r9 = v6798;

    // 0x180ca2d3a: imul r9, rax
    r9 = v7021;

    // 0x180ca2d3e: mov rdi, qword ptr [rbp - 0x110]
    rdi = v5263;

    // 0x180ca2d45: sub rdi, r9
    rdi = t18;

    // 0x180ca2d52: add r8, rdi
    r8 = t19;

    // 0x180ca2d64: sub rax, r9
    rax = t20;

    // 0x180ca2d67: add r9, r11
    r9 = t21;

    // 0x180ca2d6a: imul r8, r10
    r8 = v7047;

    // 0x180ca2d6e: mov r11, r10
    r11 = v6966;

    // 0x180ca2d71: sub rax, r8
    rax = t22;

    // 0x180ca2d74: add r9, r8
    r9 = t23;

    // 0x180ca2d81: add r10, r9
    r10 = t24;

    // 0x180ca2d84: imul rax, rdx
    rax = v7083;

    // 0x180ca2d88: add r10, rax
    r10 = t25;

    // 0x180ca2da3: imul rcx, rsi
    rcx = v7127;

    // 0x180ca2dbe: sub rsi, r9
    rsi = v7169;

    // 0x180ca2dd6: add rcx, r9
    rcx = v7195;

    // 0x180ca2de6: add r9, rsi
    r9 = v7185;

    // 0x180ca2de9: mov r8, qword ptr [rbp - 0x150]
    r8 = v5074;

    // 0x180ca2df0: mov r13, r8
    r13 = v7229;

    // 0x180ca2e04: mov r12, qword ptr [rbp - 0xb0]
    r12 = v5061;

    // 0x180ca2e3b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3708;

    // 0x180ca2e49: mov rsi, rcx
    rsi = v7318;

    // 0x180ca2e4c: mov rax, rcx
    rax = v7318;

    // 0x180ca2e53: mul r13
    rax = v7255;

    // 0x180ca2e56: mov r11, rax
    r11 = v7333;

    // 0x180ca2e59: mov rcx, rdx
    rcx = v7334;

    // 0x180ca2e5c: or rcx, rsi
    rcx = v7329;

    // 0x180ca2e68: mov rdi, qword ptr [rbp - 0x188]
    rdi = v4344;

    // 0x180ca2e81: mov rax, r8
    rax = v7229;

    // 0x180ca2e95: add rdx, rsi
    rdx = v7378;

    // 0x180ca2e98: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5061;

    // 0x180ca2ea3: add rsi, rdx
    rsi = v7389;

    // 0x180ca2ea6: mov r8, qword ptr [rbp - 0x80]
    r8 = v4201;

    // 0x180ca2eb3: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2673;

    // 0x180ca2ed6: mov r10, rdx
    r10 = v7436;

    // 0x180ca2ee9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6442;

    // 0x180ca2efc: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4797;

    // 0x180ca2f0c: sbb r12, rcx
    r12 = v7263;

    // 0x180ca2f0f: sub r13, rax
    r13 = v7535;

    // 0x180ca2f12: sbb r12, rsi
    r12 = v7543;

    // 0x180ca2f1d: mov rdx, qword ptr [rbp - 0x158]
    rdx = v5480;

    // 0x180ca2f35: add rdx, rax
    rdx = v7515;

    // 0x180ca2f3b: add rdx, r13
    rdx = v7571;

    // 0x180ca2f41: mov r12, r10
    r12 = v7478;

    // 0x180ca2f72: imul rcx, r14
    rcx = v7668;

    // 0x180ca2f8d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4996;

    // 0x180ca2f94: mov rax, rcx
    rax = v7709;

    // 0x180ca2fa7: mov rdi, rcx
    rdi = v7709;

    // 0x180ca2faa: mov r9, qword ptr [rbp - 0x98]
    r9 = v5726;

    // 0x180ca2fb1: imul rdx, r9
    rdx = v7723;

    // 0x180ca2fb5: mov rsi, rax
    rsi = v7713;

    // 0x180ca2fc8: mov r10, qword ptr [rbp - 0x48]
    r10 = v4181;

    // 0x180ca2fcc: imul rcx, r10
    rcx = v7751;

    // 0x180ca2fd3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6323;

    // 0x180ca2fe7: imul rdx, r8
    rdx = v7785;

    // 0x180ca3019: add rdx, rsi
    rdx = v7845;

    // 0x180ca3024: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6192;

    // 0x180ca3048: imul rcx, r10
    rcx = v7884;

    // 0x180ca3076: imul rax, r9
    rax = v7954;

    // 0x180ca3084: imul rdx, r9
    rdx = v7960;

    // 0x180ca309a: sub rdx, rcx
    rdx = v7962;

    // 0x180ca30aa: imul rsi, r10
    rsi = v7990;

    // 0x180ca30be: imul rdi, qword ptr [rbp - 0x20]
    rdi = v8012;

    // 0x180ca30df: add rax, rcx
    rax = v8046;

    // 0x180ca30e8: add rax, r8
    rax = v8070;

    // 0x180ca3103: pop rbp
    rbp = v2057;

    // 0x18058744e: mov rbp, rsp
    rbp = v8117;

    // 0x180587458: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x18058745d: mov r15, qword ptr [r12 + 0x198]
    r15 = v7853;

    // 0x180587484: mov rsi, rcx
    rsi = v8169;

    // 0x18058748b: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1805874ad: imul rdx, rsi
    rdx = v8206;

    // 0x1805874c5: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x1805874d4: add rcx, rsi
    rcx = t26;

    // 0x1805874d7: sub rcx, r10
    rcx = t27;

    // 0x1805874da: sub rcx, rdx
    rcx = t28;

    // 0x1805874dd: imul rcx, r8
    rcx = v8266;

    // 0x1805874e1: mov r14, r8
    r14 = v8235;

    // 0x1805874ea: add r10, rcx
    r10 = t29;

    // 0x180587521: mov rdi, r9
    rdi = v8139;

    // 0x18058752b: mov rcx, rdi
    rcx = v8366;

    // 0x180587532: mov rdx, rdi
    rdx = v8366;

    // 0x180587546: mov r10, r9
    r10 = v8139;

    // 0x180587549: mov r11, r9
    r11 = v8139;

    // 0x180587553: mov rcx, r10
    rcx = v8408;

    // 0x18058755a: mov r13, r10
    r13 = v8408;

    // 0x180587598: mov rsi, r9
    rsi = v8139;

    // 0x1805875a2: mov rcx, rsi
    rcx = v8504;

    // 0x1805875a9: mov rdi, rsi
    rdi = v8504;

    // 0x1805875dc: mov rsi, r11
    rsi = v8399;

    // 0x1805875e6: mov rcx, rsi
    rcx = v8578;

    // 0x1805875ed: mov rdi, rsi
    rdi = v8578;

    // 0x18058760e: mov rbx, qword ptr [r12 + 0x170]
    rbx = v7221;

    // 0x180587628: mov rdi, rbx
    rdi = v8635;

    // 0x18058762b: xor rdi, rdx
    rdi = v8643;

    // 0x180587632: mov rcx, rdi
    rcx = v8654;

    // 0x180587639: mov rsi, rdi
    rsi = v8654;

    // 0x180587654: mov rdi, rbx
    rdi = v8635;

    // 0x180587657: xor rdi, rdx
    rdi = v8694;

    // 0x18058765e: mov rcx, rdi
    rcx = v8705;

    // 0x180587665: mov r11, rdi
    r11 = v8705;

    // 0x1805876b7: mov rdi, rbx
    rdi = v8635;

    // 0x1805876ba: xor rdi, rsi
    rdi = v8824;

    // 0x1805876c1: mov rcx, rdi
    rcx = v8835;

    // 0x1805876c8: mov r8, rdi
    r8 = v8835;

    // 0x1805876f3: mov r9, rsi
    r9 = v8910;

    // 0x180587707: mov rdi, rbx
    rdi = v8635;

    // 0x18058770a: xor rdi, rsi
    rdi = v8925;

    // 0x180587711: mov rcx, rdi
    rcx = v8936;

    // 0x180587718: mov r8, rdi
    r8 = v8936;

    // 0x180587772: or rax, rcx
    rax = v9071;

    // 0x18058777c: or rsi, r10
    rsi = v8763;

    // 0x180587786: or rax, rsi
    rax = v9084;

    // 0x180587793: imul rcx, rax
    rcx = v9127;

    // 0x1805877a4: mov r11, rax
    r11 = v9135;

    // 0x1805877c2: mov rsi, rax
    rsi = v9154;

    // 0x1805877c5: mov r10, rax
    r10 = v9154;

    // 0x1805877c8: xor rsi, rdx
    rsi = v9158;

    // 0x1805877cf: mov rcx, rsi
    rcx = v9171;

    // 0x1805877d6: mov rax, rsi
    rax = v9171;

    // 0x1805877dd: shr rax, cl
    rax = v9186;

    // 0x1805877ea: mov r8, r10
    r8 = v9162;

    // 0x1805877ed: xor r8, rdi
    r8 = v9200;

    // 0x1805877f4: mov rcx, r8
    rcx = v9211;

    // 0x1805877fb: mov r9, r8
    r9 = v9211;

    // 0x180587802: shr r9, cl
    r9 = v9226;

    // 0x18058781d: mov rsi, r10
    rsi = v9162;

    // 0x180587820: xor rsi, rdx
    rsi = v9262;

    // 0x180587827: mov rcx, rsi
    rcx = v9273;

    // 0x18058782e: mov rdi, rsi
    rdi = v9273;

    // 0x18058783f: imul r11, qword ptr [r12 + 0x38]
    r11 = v6862;

    // 0x18058786d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v7011;

    // 0x180587872: add rdx, rcx
    rdx = t30;

    // 0x18058787c: add rcx, qword ptr [r12 + 0x138]
    rcx = t31;

    // 0x18058788b: mov rcx, r9
    rcx = v9258;

    // 0x1805878ce: mov rdi, r10
    rdi = v9162;

    // 0x1805878d1: xor rdi, rsi
    rdi = v9461;

    // 0x1805878d8: mov rcx, rdi
    rcx = v9483;

    // 0x1805878df: mov r8, rdi
    r8 = v9483;

    // 0x180587900: sete r11b
    r11 = t32;

    // 0x180587912: mov rdi, r10
    rdi = v9162;

    // 0x180587915: xor rdi, rsi
    rdi = v9546;

    // 0x18058791c: mov rcx, rdi
    rcx = v9557;

    // 0x180587923: mov r8, rdi
    r8 = v9557;

    // 0x180587937: mov esi, r11d
    rsi = t33;

    // 0x18058793a: and sil, dl
    rsi = t34;

    // 0x18058795e: mov r8, rbx
    r8 = v8635;

    // 0x180587961: xor r8, rdi
    r8 = v9642;

    // 0x180587968: mov rcx, r8
    rcx = v9653;

    // 0x18058796f: mov rax, r8
    rax = v9653;

    // 0x18058798a: mov r8, rbx
    r8 = v8635;

    // 0x18058798d: xor r8, rdi
    r8 = v9693;

    // 0x180587994: mov rcx, r8
    rcx = v9704;

    // 0x18058799b: mov r11, r8
    r11 = v9704;

    // 0x1805879dd: mov rdi, rbx
    rdi = v8635;

    // 0x1805879e0: xor rdi, rsi
    rdi = v9791;

    // 0x1805879e7: mov rcx, rdi
    rcx = v9802;

    // 0x1805879ee: mov r8, rdi
    r8 = v9802;

    // 0x180587a21: mov rdi, rbx
    rdi = v8635;

    // 0x180587a24: xor rdi, rsi
    rdi = v9865;

    // 0x180587a2b: mov rcx, rdi
    rcx = v9876;

    // 0x180587a32: mov r8, rdi
    r8 = v9876;

    // 0x180587a6d: mov r8, r11
    r8 = v9948;

    // 0x180587a70: xor r8, rdi
    r8 = v9950;

    // 0x180587a77: mov rcx, r8
    rcx = v9961;

    // 0x180587a7e: mov rax, r8
    rax = v9961;

    // 0x180587a99: mov r8, r11
    r8 = v9948;

    // 0x180587a9c: xor r8, rdi
    r8 = v10001;

    // 0x180587aa3: mov rcx, r8
    rcx = v10012;

    // 0x180587aaa: mov r15, r8
    r15 = v10012;

    // 0x180587ac2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8169;

    // 0x180587ad6: sub r14, r9
    r14 = v10081;

    // 0x180587ad9: imul r14, rcx
    r14 = v10083;

    // 0x180587aff: mov rdi, r11
    rdi = v9948;

    // 0x180587b02: xor rdi, rsi
    rdi = v10118;

    // 0x180587b09: mov rcx, rdi
    rcx = v10129;

    // 0x180587b10: mov r8, rdi
    r8 = v10129;

    // 0x180587b44: mov rdi, r11
    rdi = v9948;

    // 0x180587b47: xor rdi, r8
    rdi = v10202;

    // 0x180587b4e: mov rcx, rdi
    rcx = v10213;

    // 0x180587b55: mov r10, r12
    r10 = v7636;

    // 0x180587b58: mov r12, rdi
    r12 = v10213;

    // 0x180587b97: xor r11, rsi
    r11 = v10306;

    // 0x180587b9e: mov rcx, r11
    rcx = v10315;

    // 0x180587ba5: mov rdi, r11
    rdi = v10315;

    // 0x180587bac: shr rdi, cl
    rdi = v10330;

    // 0x180587bb3: mov r12, qword ptr [r10]
    r12 = v6751;

    // 0x180587bbd: mov rcx, qword ptr [r10 + 0x80]
    rcx = v7113;

    // 0x180587bcb: mov rcx, qword ptr [r10 + 0x178]
    rcx = v2057;

    // 0x180587bd9: mov rcx, qword ptr [r10 + 0x188]
    rcx = v7628;

    // 0x180587be7: mov rcx, qword ptr [r10 + 0x180]
    rcx = v7620;

    // 0x180587bff: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8296;

    // 0x180587c1f: add r14, r9
    r14 = v10091;

    // 0x180587c22: mov rax, rdi
    rax = v10448;

    // 0x180587c40: imul rdi, rax
    rdi = v10486;

    // 0x180587c4e: mov r8, qword ptr [rbp - 0x78]
    r8 = v8139;

    // 0x180587c59: mov rcx, r8
    rcx = v10529;

    // 0x180587c60: mov rax, r8
    rax = v10529;

    // 0x180587c77: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8141;

    // 0x180587c92: imul r10, rcx
    r10 = v10608;

    // 0x180587c9c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10063;

    // 0x180587ca0: mov r13, rdx
    r13 = v10636;

    // 0x180587cb1: mov r15, r13
    r15 = v10640;

    // 0x180587cc6: mov r8, rbx
    r8 = v8635;

    // 0x180587cde: xor rbx, rsi
    rbx = v10675;

    // 0x180587ce5: mov rcx, rbx
    rcx = v10684;

    // 0x180587cec: mov r14, rbx
    r14 = v10684;

    // 0x180587d15: mov rbx, qword ptr [rbp - 0x68]
    rbx = v8763;

    // 0x180587d1d: lea rax, [r10 + rcx]
    rax = v10616;

    // 0x180587d24: mov rsi, r14
    rsi = v10734;

    // 0x180587d2d: sub rsi, rcx
    rsi = v10778;

    // 0x180587d40: imul rcx, qword ptr [rbp - 0x20]
    rcx = v10796;

    // 0x180587d5d: add rdi, rax
    rdi = v10816;

    // 0x180587d64: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10226;

    // 0x180587d6b: mov rax, qword ptr [rbp - 0xe8]
    rax = v9313;

    // 0x180587d76: mov rdi, rcx
    rdi = v10865;

    // 0x180587d79: mov rax, qword ptr [rbp - 0xd0]
    rax = v9360;

    // 0x180587d88: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v9379;

    // 0x180587d8f: sub rsi, rax
    rsi = v10899;

    // 0x180587d92: add rax, qword ptr [rbp - 0xe0]
    rax = v9330;

    // 0x180587d99: mov rcx, rax
    rcx = v10909;

    // 0x180587da9: mov r14, qword ptr [rbp - 0x100]
    r14 = v9084;

    // 0x180587db0: imul rsi, r14
    rsi = v10901;

    // 0x180587db4: add rax, rsi
    rax = t35;

    // 0x180587dc9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10368;

    // 0x180587dd0: imul rdi, rcx
    rdi = t36;

    // 0x180587dd4: mov rax, rbx
    rax = v10752;

    // 0x180587dd7: or rax, qword ptr [rbp - 0x18]
    rax = v10593;

    // 0x180587ddb: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10496;

    // 0x180587ddf: mov rbx, rsi
    rbx = v10973;

    // 0x180587de5: mov r10, rbx
    r10 = v10977;

    // 0x180587de8: or r10, rax
    r10 = v10984;

    // 0x180587deb: imul r10, rcx
    r10 = v10958;

    // 0x180587dfe: imul rdx, r10
    rdx = t37;

    // 0x180587e02: add rdx, rdi
    rdx = t38;

    // 0x180587e05: imul rcx, r12
    rcx = t39;

    // 0x180587e09: add rcx, qword ptr [rbp - 0x120]
    rcx = t40;

    // 0x180587e1a: imul r10, rdi
    r10 = t41;

    // 0x180587e1e: add r10, rcx
    r10 = t42;

    // 0x180587e21: imul r10, r14
    r10 = v11031;

    // 0x180587e25: add r10, rdx
    r10 = t43;

    // 0x180587e28: mov r12, qword ptr [rbp - 0x30]
    r12 = v10226;

    // 0x180587e34: add r15, qword ptr [rbp - 0xc8]
    r15 = v9162;

    // 0x180587e49: add r9, r13
    r9 = v11074;

    // 0x180587e50: add r15, r9
    r15 = v11086;

    // 0x180587e53: sub r13, r9
    r13 = v11074;

    // 0x180587e56: add r8, r13
    r8 = v11098;

    // 0x180587e59: mov rdx, qword ptr [rbp - 0x98]
    rdx = v10424;

    // 0x180587e60: add r11, rdx
    r11 = v11114;

    // 0x180587e63: add r11, r13
    r11 = v11098;

    // 0x180587e6a: add r15, r8
    r15 = v11132;

    // 0x180587e6d: sub r11, r8
    r11 = v11124;

    // 0x180587e74: add r11, r15
    r11 = v11136;

    // 0x180587e82: mov r14, qword ptr [rbp - 0xc0]
    r14 = v9746;

    // 0x180587e89: or rax, r14
    rax = v11175;

    // 0x180587e8f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10381;

    // 0x180587e96: sub rcx, rdx
    rcx = v11198;

    // 0x180587e99: imul rax, rcx
    rax = v11200;

    // 0x180587e9d: add rax, rdx
    rax = v11208;

    // 0x180587eb2: mov r12, qword ptr [rbp - 0xa8]
    r12 = v10407;

    // 0x180587eb9: mov rax, r12
    rax = v11233;

    // 0x180587ebf: mov rcx, rax
    rcx = v11237;

    // 0x180587ecc: mov rax, r12
    rax = v11233;

    // 0x180587ed3: add rdx, rax
    rdx = v11248;

    // 0x180587ed6: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10394;

    // 0x180587ee1: add r11, rdx
    r11 = v11252;

    // 0x180587f05: mov rax, qword ptr [rbp - 0x60]
    rax = v8169;

    // 0x180587f23: mov rbx, qword ptr [rbp - 0x70]
    rbx = v8141;

    // 0x180587f32: mov rsi, rax
    rsi = v11396;

    // 0x180587f3c: mov r10, rax
    r10 = v11409;

    // 0x180587f3f: mov rdi, rdx
    rdi = v11410;

    // 0x180587f42: add rdi, rsi
    rdi = v11405;

    // 0x180587f4f: mov rsi, rdi
    rsi = v11418;

    // 0x180587f59: mov r9, rax
    r9 = v11434;

    // 0x180587f5c: mov r8, rdx
    r8 = v11435;

    // 0x180587f6d: add r8, rax
    r8 = v11445;

    // 0x180587f70: add r8, rsi
    r8 = v11430;

    // 0x180587f73: add r9, rcx
    r9 = v11242;

    // 0x180587f7f: mov rax, qword ptr [rbp - 0x110]
    rax = v8278;

    // 0x180587f86: mov rcx, rbx
    rcx = v11366;

    // 0x180587f90: mov rbx, qword ptr [rbp - 0x118]
    rbx = v8910;

    // 0x180587fb3: mov rax, r12
    rax = v11233;

    // 0x180587fb9: mov rcx, rax
    rcx = v11536;

    // 0x180587fbc: add rdx, rsi
    rdx = v11528;

    // 0x180587fbf: mov rax, r15
    rax = v11260;

    // 0x180587fc6: add rax, rdx
    rax = v11543;

    // 0x180587fc9: mov rsi, rax
    rsi = v11557;

    // 0x180587fde: mov rax, r10
    rax = v11414;

    // 0x180587fe4: add rdx, r13
    rdx = v11573;

    // 0x180587fe7: add rdx, rdi
    rdx = v11569;

    // 0x180587fea: add rax, rcx
    rax = v11541;

    // 0x180587ff8: add rax, r9
    rax = v11465;

    // 0x180587ffe: mov r12, qword ptr [rbp - 0x30]
    r12 = v10226;

    // 0x180588023: mov r8, r14
    r8 = v11182;

    // 0x180588034: sub rcx, rax
    rcx = v11680;

    // 0x180588037: mov rbx, qword ptr [rbp - 0x58]
    rbx = v10063;

    // 0x18058803b: imul rcx, rbx
    rcx = v11682;

    // 0x18058803f: add rcx, rax
    rcx = v11692;

    // 0x180588042: mov r14, qword ptr [rbp - 0x90]
    r14 = v10355;

    // 0x18058805a: mov r15, qword ptr [rbp - 0x50]
    r15 = v10496;

    // 0x18058805e: imul rax, r15
    rax = v11710;

    // 0x18058807e: mov r9, qword ptr [rbp - 0x78]
    r9 = v8139;

    // 0x180588082: add r8, r9
    r8 = v11736;

    // 0x180588098: mov r11, qword ptr [rbp - 0xb8]
    r11 = v10734;

    // 0x1805880a2: mov r9, qword ptr [rbp - 0x18]
    r9 = v10593;

    // 0x1805880a6: imul r10, r9
    r10 = v11764;

    // 0x1805880d0: mov r11, qword ptr [rbp - 0x80]
    r11 = v9044;

    // 0x1805880d8: add rdx, rcx
    rdx = v11832;

    // 0x180588109: add rax, rdi
    rax = v11894;

    // 0x18058810c: imul rax, rbx
    rax = v11896;

    // 0x180588120: imul rcx, r15
    rcx = v11918;

    // 0x180588134: imul rdx, r9
    rdx = v11940;

    // 0x18058814d: sub rdi, r9
    rdi = v11952;

    // 0x18058815d: imul r10, qword ptr [rbp - 0x20]
    r10 = v11984;

    // 0x180588175: add r8, r9
    r8 = v12032;

    // 0x18058817b: add r8, rdi
    r8 = v12048;

    // 0x180588196: pop rbp
    rbp = v8112;

    // 0x1803ce142: mov rsp, r12
    rsp = v11640;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6783;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10878;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10935;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11043;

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
    r12 = v7498;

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
    rax = v11156;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11212;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7690;

    // 0x1803ce152: call qword ptr [rax + 0xf8]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t44;
    *(uint8_t*)0x7fff001fee4e = t45;
    *(uint8_t*)0x7fff001fee4d = t46;
    *(uint8_t*)0x7fff001fee4c = t47;
    *(uint8_t*)0x7fff001fee4b = t48;
    *(uint8_t*)0x7fff001fee4a = t49;
    *(uint8_t*)0x7fff001fee49 = t50;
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
    *(uint8_t*)0x7fff001fee7f = t51;
    *(uint8_t*)0x7fff001fee7e = t52;
    *(uint8_t*)0x7fff001fee7d = t53;
    *(uint8_t*)0x7fff001fee7c = t54;
    *(uint8_t*)0x7fff001fee7b = t55;
    *(uint8_t*)0x7fff001fee7a = t56;
    *(uint8_t*)0x7fff001fee79 = t57;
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
    *(uint8_t*)0x7fff001fee27 = t58;
    *(uint8_t*)0x7fff001fee26 = t59;
    *(uint8_t*)0x7fff001fee25 = t60;
    *(uint8_t*)0x7fff001fee24 = t61;
    *(uint8_t*)0x7fff001fee23 = t62;
    *(uint8_t*)0x7fff001fee22 = t63;
    *(uint8_t*)0x7fff001fee21 = t64;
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
    *(uint8_t*)0x7fff001feebf = t65;
    *(uint8_t*)0x7fff001feebe = t66;
    *(uint8_t*)0x7fff001feebd = t67;
    *(uint8_t*)0x7fff001feebc = t68;
    *(uint8_t*)0x7fff001feebb = t69;
    *(uint8_t*)0x7fff001feeba = t70;
    *(uint8_t*)0x7fff001feeb9 = t71;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t72;
    *(uint8_t*)0x7fff001feec6 = t73;
    *(uint8_t*)0x7fff001feec5 = t74;
    *(uint8_t*)0x7fff001feec4 = t75;
    *(uint8_t*)0x7fff001feec3 = t76;
    *(uint8_t*)0x7fff001feec2 = t77;
    *(uint8_t*)0x7fff001feec1 = t78;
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
    *(uint8_t*)0x7fff001feee7 = t79;
    *(uint8_t*)0x7fff001feee6 = t80;
    *(uint8_t*)0x7fff001feee5 = t81;
    *(uint8_t*)0x7fff001feee4 = t82;
    *(uint8_t*)0x7fff001feee3 = t83;
    *(uint8_t*)0x7fff001feee2 = t84;
    *(uint8_t*)0x7fff001feee1 = t85;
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
    *(uint8_t*)0x7fff001feeff = t86;
    *(uint8_t*)0x7fff001feefe = t87;
    *(uint8_t*)0x7fff001feefd = t88;
    *(uint8_t*)0x7fff001feefc = t89;
    *(uint8_t*)0x7fff001feefb = t90;
    *(uint8_t*)0x7fff001feefa = t91;
    *(uint8_t*)0x7fff001feef9 = t92;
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
    *(uint8_t*)0x7fff001fef0f = t93;
    *(uint8_t*)0x7fff001fef0e = t94;
    *(uint8_t*)0x7fff001fef0d = t95;
    *(uint8_t*)0x7fff001fef0c = t96;
    *(uint8_t*)0x7fff001fef0b = t97;
    *(uint8_t*)0x7fff001fef0a = t98;
    *(uint8_t*)0x7fff001fef09 = t99;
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
    *(uint8_t*)0x7fff001fef37 = t100;
    *(uint8_t*)0x7fff001fef36 = t101;
    *(uint8_t*)0x7fff001fef35 = t102;
    *(uint8_t*)0x7fff001fef34 = t103;
    *(uint8_t*)0x7fff001fef33 = t104;
    *(uint8_t*)0x7fff001fef32 = t105;
    *(uint8_t*)0x7fff001fef31 = t106;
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
    *(uint8_t*)0x7fff001fef67 = t107;
    *(uint8_t*)0x7fff001fef66 = t108;
    *(uint8_t*)0x7fff001fef65 = t109;
    *(uint8_t*)0x7fff001fef64 = t110;
    *(uint8_t*)0x7fff001fef63 = t111;
    *(uint8_t*)0x7fff001fef62 = t112;
    *(uint8_t*)0x7fff001fef61 = t113;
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
    *(uint8_t*)0x7fff001fef7f = t114;
    *(uint8_t*)0x7fff001fef7e = t115;
    *(uint8_t*)0x7fff001fef7d = t116;
    *(uint8_t*)0x7fff001fef7c = t117;
    *(uint8_t*)0x7fff001fef7b = t118;
    *(uint8_t*)0x7fff001fef7a = t119;
    *(uint8_t*)0x7fff001fef79 = t120;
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
    *(uint8_t*)0x7fff001fefbf = t121;
    *(uint8_t*)0x7fff001fefbe = t122;
    *(uint8_t*)0x7fff001fefbd = t123;
    *(uint8_t*)0x7fff001fefbc = t124;
    *(uint8_t*)0x7fff001fefbb = t125;
    *(uint8_t*)0x7fff001fefba = t126;
    *(uint8_t*)0x7fff001fefb9 = t127;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b557d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808d57a3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808d57b4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ca1f13: push rbp
    *(uint8_t*)0x7fff001fee37 = t121;
    *(uint8_t*)0x7fff001fee36 = t122;
    *(uint8_t*)0x7fff001fee35 = t123;
    *(uint8_t*)0x7fff001fee34 = t124;
    *(uint8_t*)0x7fff001fee33 = t125;
    *(uint8_t*)0x7fff001fee32 = t126;
    *(uint8_t*)0x7fff001fee31 = t127;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ca1f50: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v2809;

    // 0x180ca1ffe: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = 0x53;
    *(uint8_t*)0x7fff001fecb6 = 0xd;
    *(uint8_t*)0x7fff001fecb5 = 0x72;
    *(uint8_t*)0x7fff001fecb4 = 0x97;
    *(uint8_t*)0x7fff001fecb3 = 0xc5;
    *(uint8_t*)0x7fff001fecb2 = 0x7f;
    *(uint8_t*)0x7fff001fecb1 = 0x84;
    *(uint64_t*)0x7fff001fecb0 = v2949;

    // 0x180ca2057: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca2065: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3128;

    // 0x180ca2079: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xd503feb2c61b470e;

    // 0x180ca2083: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3167;

    // 0x180ca2093: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x2ae4dd054583fb98;

    // 0x180ca209a: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3199;

    // 0x180ca20aa: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x2ae4dd054583fb97;

    // 0x180ca20ad: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x180ca20b5: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3240;

    // 0x180ca20c9: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x180ca20d0: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3275;

    // 0x180ca21a4: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0xeb;
    *(uint8_t*)0x7fff001fec9e = 0x5c;
    *(uint8_t*)0x7fff001fec9d = 0x1;
    *(uint8_t*)0x7fff001fec9c = 0x6a;
    *(uint8_t*)0x7fff001fec9b = 0x4c;
    *(uint8_t*)0x7fff001fec9a = 0xd5;
    *(uint8_t*)0x7fff001fec99 = 0xa0;
    *(uint64_t*)0x7fff001fec98 = v3544;

    // 0x180ca21b8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3564;

    // 0x180ca21bc: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x9f;
    *(uint8_t*)0x7fff001fecee = 0xfd;
    *(uint8_t*)0x7fff001feced = 0x21;
    *(uint8_t*)0x7fff001fecec = 0x7f;
    *(uint8_t*)0x7fff001feceb = 0xee;
    *(uint8_t*)0x7fff001fecea = 0x9f;
    *(uint8_t*)0x7fff001fece9 = 0x96;
    *(uint64_t*)0x7fff001fece8 = v3425;

    // 0x180ca21db: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca21e1: mov dword ptr [rbp - 0x2c], edx
    *(uint32_t*)0x7fff001fee04 = 0x1;

    // 0x180ca21f4: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca21fa: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3667;

    // 0x180ca2211: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca2217: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3708;

    // 0x180ca2247: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x180ca228e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xad97ec3d6412648c;

    // 0x180ca22c6: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v3843;

    // 0x180ca22d9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xba4f673801ebf7ef;

    // 0x180ca22e2: mov dword ptr [rbp - 0x90], ebx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180ca2328: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7bb8d794447037a2;

    // 0x180ca2330: mov dword ptr [rbp - 0x8c], eax
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x180ca2396: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4159;

    // 0x180ca23a4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4181;

    // 0x180ca23ae: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4201;

    // 0x180ca23c7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7aa69faa3cbb8d3a;

    // 0x180ca23cd: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180ca2405: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x1d;
    *(uint8_t*)0x7fff001fecce = 0xf5;
    *(uint8_t*)0x7fff001feccd = 0x73;
    *(uint8_t*)0x7fff001feccc = 0x94;
    *(uint8_t*)0x7fff001feccb = 0x5f;
    *(uint8_t*)0x7fff001fecca = 0x2b;
    *(uint8_t*)0x7fff001fecc9 = 0xd8;
    *(uint64_t*)0x7fff001fecc8 = v4228;

    // 0x180ca2418: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4273204a376e7b4f;

    // 0x180ca2421: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4344;

    // 0x180ca246c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa9079d3503eae93e;

    // 0x180ca2475: mov dword ptr [rbp - 0x84], eax
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x180ca24ee: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4465;

    // 0x180ca2524: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x82;
    *(uint8_t*)0x7fff001fecfe = 0x40;
    *(uint8_t*)0x7fff001fecfd = 0x84;
    *(uint8_t*)0x7fff001fecfc = 0x3e;
    *(uint8_t*)0x7fff001fecfb = 0xa1;
    *(uint8_t*)0x7fff001fecfa = 0x27;
    *(uint8_t*)0x7fff001fecf9 = 0x67;
    *(uint64_t*)0x7fff001fecf8 = v4569;

    // 0x180ca257d: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4750;

    // 0x180ca259b: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4797;

    // 0x180ca25a9: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v4817;

    // 0x180ca25ba: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4839;

    // 0x180ca25c5: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4859;

    // 0x180ca25cf: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4877;

    // 0x180ca25d9: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4890;

    // 0x180ca2610: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t128;
    *(uint8_t*)0x7fff001fed16 = t129;
    *(uint8_t*)0x7fff001fed15 = t130;
    *(uint8_t*)0x7fff001fed14 = t131;
    *(uint8_t*)0x7fff001fed13 = t132;
    *(uint8_t*)0x7fff001fed12 = t133;
    *(uint8_t*)0x7fff001fed11 = t134;
    *(uint64_t*)0x7fff001fed10 = v4954;

    // 0x180ca2630: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x2e;
    *(uint8_t*)0x7fff001fecbe = 0x8e;
    *(uint8_t*)0x7fff001fecbd = 0x78;
    *(uint8_t*)0x7fff001fecbc = 0x17;
    *(uint8_t*)0x7fff001fecbb = 0x91;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0xb0;
    *(uint64_t*)0x7fff001fecb8 = v4977;

    // 0x180ca263a: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4996;

    // 0x180ca2645: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t135;
    *(uint8_t*)0x7fff001fed1e = t136;
    *(uint8_t*)0x7fff001fed1d = t137;
    *(uint8_t*)0x7fff001fed1c = t138;
    *(uint8_t*)0x7fff001fed1b = t139;
    *(uint8_t*)0x7fff001fed1a = t140;
    *(uint8_t*)0x7fff001fed19 = t141;
    *(uint64_t*)0x7fff001fed18 = v5009;

    // 0x180ca2650: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v5022;

    // 0x180ca2658: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t142;
    *(uint8_t*)0x7fff001fed0e = t143;
    *(uint8_t*)0x7fff001fed0d = t144;
    *(uint8_t*)0x7fff001fed0c = t145;
    *(uint8_t*)0x7fff001fed0b = t146;
    *(uint8_t*)0x7fff001fed0a = t147;
    *(uint8_t*)0x7fff001fed09 = t148;
    *(uint64_t*)0x7fff001fed08 = v5035;

    // 0x180ca2666: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5048;

    // 0x180ca2671: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5061;

    // 0x180ca267f: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5074;

    // 0x180ca269b: mov qword ptr [rax + r10], r13
    *(uint64_t*)0x7fff001fec70 = v5091;

    // 0x180ca26bc: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v5106;

    // 0x180ca273b: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v5263;

    // 0x180ca2748: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t149;
    *(uint8_t*)0x7fff001fed2e = t150;
    *(uint8_t*)0x7fff001fed2d = t151;
    *(uint8_t*)0x7fff001fed2c = t152;
    *(uint8_t*)0x7fff001fed2b = t153;
    *(uint8_t*)0x7fff001fed2a = t154;
    *(uint8_t*)0x7fff001fed29 = t155;
    *(uint64_t*)0x7fff001fed28 = v5280;

    // 0x180ca274f: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x180ca2763: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5324;

    // 0x180ca2784: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5345;

    // 0x180ca27d6: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v5453;

    // 0x180ca27ed: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xdd;
    *(uint8_t*)0x7fff001fecde = 0x24;
    *(uint8_t*)0x7fff001fecdd = 0x12;
    *(uint8_t*)0x7fff001fecdc = 0x15;
    *(uint8_t*)0x7fff001fecdb = 0xdf;
    *(uint8_t*)0x7fff001fecda = 0x59;
    *(uint8_t*)0x7fff001fecd9 = 0xf6;
    *(uint64_t*)0x7fff001fecd8 = v5480;

    // 0x180ca27f8: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0xff;
    *(uint8_t*)0x7fff001fecd6 = 0xff;
    *(uint8_t*)0x7fff001fecd5 = 0xff;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0xff;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xff;
    *(uint64_t*)0x7fff001fecd0 = v5499;

    // 0x180ca280d: mov qword ptr [rdx + r10], r12
    *(uint64_t*)0x7fff001fec70 = v5520;

    // 0x180ca281f: movdqu xmmword ptr [rbx + r15], xmm0
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint8_t*)0x7fff001fec88 = 0xff;
    *(uint8_t*)0x7fff001fec87 = 0xdd;
    *(uint8_t*)0x7fff001fec86 = 0x24;
    *(uint8_t*)0x7fff001fec85 = 0x12;
    *(uint8_t*)0x7fff001fec84 = 0x15;
    *(uint8_t*)0x7fff001fec83 = 0xdf;
    *(uint8_t*)0x7fff001fec82 = 0x59;
    *(uint8_t*)0x7fff001fec81 = 0xf6;
    *(uint128_t*)0x7fff001fec80 = 0xffffffffffffffffdd241215df59f646;

    // 0x180ca2949: mov qword ptr [r8 + rdx], r10
    *(uint64_t*)0x7fff001fec70 = v5870;

    // 0x180ca299f: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v5726;

    // 0x180ca2a26: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xf0;
    *(uint64_t*)0x7fff001fec70 = v6076;

    // 0x180ca2a60: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6192;

    // 0x180ca2ace: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee26 = 0x44;
    *(uint8_t*)0x7fff001fee25 = 0x4b;
    *(uint8_t*)0x7fff001fee24 = 0x8e;
    *(uint64_t*)0x7fff001fee20 = v6323;

    // 0x180ca2b35: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6442;

    // 0x180ca2c2f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v6751;

    // 0x180ca2c37: mov qword ptr [r9], rdi
    *(uint64_t*)0x7fff001fee40 = v6751;

    // 0x180ca2c41: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t156;
    *(uint8_t*)0x7fff001fee4e = t157;
    *(uint8_t*)0x7fff001fee4d = t158;
    *(uint8_t*)0x7fff001fee4c = t159;
    *(uint8_t*)0x7fff001fee4b = t160;
    *(uint8_t*)0x7fff001fee4a = t161;
    *(uint8_t*)0x7fff001fee49 = t162;
    *(uint64_t*)0x7fff001fee48 = v6783;

    // 0x180ca2ca2: mov qword ptr [r9 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t163;
    *(uint8_t*)0x7fff001fee7e = t164;
    *(uint8_t*)0x7fff001fee7d = t165;
    *(uint8_t*)0x7fff001fee7c = t166;
    *(uint8_t*)0x7fff001fee7b = t167;
    *(uint8_t*)0x7fff001fee7a = t168;
    *(uint8_t*)0x7fff001fee79 = t169;
    *(uint64_t*)0x7fff001fee78 = v6862;

    // 0x180ca2eb7: mov qword ptr [rdx + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t170;
    *(uint8_t*)0x7fff001feebe = t171;
    *(uint8_t*)0x7fff001feebd = t172;
    *(uint8_t*)0x7fff001feebc = t173;
    *(uint8_t*)0x7fff001feebb = t174;
    *(uint8_t*)0x7fff001feeba = t175;
    *(uint8_t*)0x7fff001feeb9 = t176;
    *(uint64_t*)0x7fff001feeb8 = v7011;

    // 0x180ca2ecf: mov qword ptr [rdx + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t177;
    *(uint8_t*)0x7fff001feec6 = t178;
    *(uint8_t*)0x7fff001feec5 = t179;
    *(uint8_t*)0x7fff001feec4 = t180;
    *(uint8_t*)0x7fff001feec3 = t181;
    *(uint8_t*)0x7fff001feec2 = t182;
    *(uint8_t*)0x7fff001feec1 = t183;
    *(uint64_t*)0x7fff001feec0 = v7113;

    // 0x180ca2eed: mov qword ptr [r10 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7498;

    // 0x180ca2f2e: mov qword ptr [r10 + 0x170], r9
    *(uint64_t*)0x7fff001fefb0 = v7221;

    // 0x180ca2f44: mov qword ptr [r10 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v7628;

    // 0x180ca2f4b: mov qword ptr [r10 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v7620;

    // 0x180ca2f86: mov qword ptr [r10 + 0x190], rdx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v7690;

    // 0x180ca301c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7853;

    // 0x180ca304f: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7914;

    // 0x180ca3064: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x5f;
    *(uint8_t*)0x7fff001fefee = 0xb7;
    *(uint8_t*)0x7fff001fefed = 0x99;
    *(uint8_t*)0x7fff001fefec = 0x2a;
    *(uint8_t*)0x7fff001fefeb = 0x21;
    *(uint8_t*)0x7fff001fefea = 0xff;
    *(uint8_t*)0x7fff001fefe9 = 0x6a;
    *(uint64_t*)0x7fff001fefe8 = v7935;

    // 0x18058744d: push rbp
    *(uint8_t*)0x7fff001fee37 = t184;
    *(uint8_t*)0x7fff001fee36 = t185;
    *(uint8_t*)0x7fff001fee35 = t186;
    *(uint8_t*)0x7fff001fee34 = t187;
    *(uint8_t*)0x7fff001fee33 = t188;
    *(uint8_t*)0x7fff001fee32 = t189;
    *(uint8_t*)0x7fff001fee31 = t190;
    *(uint64_t*)0x7fff001fee30 = v8112;

    // 0x18058747e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7018a75f6c6b15ca;

    // 0x180587487: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8169;

    // 0x1805874be: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x12e229d35ce47164;

    // 0x1805874cd: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t191;
    *(uint8_t*)0x7fff001fed16 = t192;
    *(uint8_t*)0x7fff001fed15 = t193;
    *(uint8_t*)0x7fff001fed14 = t194;
    *(uint8_t*)0x7fff001fed13 = t195;
    *(uint8_t*)0x7fff001fed12 = t196;
    *(uint8_t*)0x7fff001fed11 = t197;
    *(uint64_t*)0x7fff001fed10 = v8237;

    // 0x1805874ed: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t198;
    *(uint8_t*)0x7fff001fee1e = t199;
    *(uint8_t*)0x7fff001fee1d = t200;
    *(uint8_t*)0x7fff001fee1c = t201;
    *(uint8_t*)0x7fff001fee1b = t202;
    *(uint8_t*)0x7fff001fee1a = t203;
    *(uint8_t*)0x7fff001fee19 = t204;
    *(uint64_t*)0x7fff001fee18 = v8296;

    // 0x1805874fb: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1bbc18b5352b8f8b;

    // 0x18058750e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1bbc18b5352b8f8c;

    // 0x180587514: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x18058757f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf278670eff32740;

    // 0x180587586: mov byte ptr [rbp - 9], r8b
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x180587594: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v8139;

    // 0x1805875c7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc66881ca3b0613fd;

    // 0x18058760b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd4762aed9eee6a06;

    // 0x18058761a: mov byte ptr [rbp - 7], r10b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x180587686: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8763;

    // 0x18058768d: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8278;

    // 0x1805876a4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa4c45c2fc1c329b8;

    // 0x1805876aa: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1805876dc: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v8741;

    // 0x1805876ec: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5b7f4004dc456891;

    // 0x1805876f6: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8910;

    // 0x18058773e: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xd52b7afd14f15491;

    // 0x180587744: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0xbf;
    *(uint8_t*)0x7fff001fedc6 = 0xc0;
    *(uint8_t*)0x7fff001fedc5 = 0xdc;
    *(uint8_t*)0x7fff001fedc4 = 0x75;
    *(uint8_t*)0x7fff001fedc3 = 0xed;
    *(uint8_t*)0x7fff001fedc2 = 0x27;
    *(uint8_t*)0x7fff001fedc1 = 0xa9;
    *(uint64_t*)0x7fff001fedc0 = v8141;

    // 0x180587754: mov dword ptr [rbp - 0x44], edi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x180587760: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9044;

    // 0x18058776e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9071;

    // 0x180587775: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9084;

    // 0x18058777f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9102;

    // 0x180587845: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t205;
    *(uint8_t*)0x7fff001fed4e = t206;
    *(uint8_t*)0x7fff001fed4d = t207;
    *(uint8_t*)0x7fff001fed4c = t208;
    *(uint8_t*)0x7fff001fed4b = t209;
    *(uint8_t*)0x7fff001fed4a = t210;
    *(uint8_t*)0x7fff001fed49 = t211;
    *(uint64_t*)0x7fff001fed48 = v9313;

    // 0x180587859: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x23;
    *(uint8_t*)0x7fff001fed56 = 0x8e;
    *(uint8_t*)0x7fff001fed55 = 0x14;
    *(uint8_t*)0x7fff001fed54 = 0xf4;
    *(uint8_t*)0x7fff001fed53 = 0x89;
    *(uint8_t*)0x7fff001fed52 = 0x62;
    *(uint8_t*)0x7fff001fed51 = 0x85;
    *(uint64_t*)0x7fff001fed50 = v9330;

    // 0x180587875: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t212;
    *(uint8_t*)0x7fff001fed66 = t213;
    *(uint8_t*)0x7fff001fed65 = t214;
    *(uint8_t*)0x7fff001fed64 = t215;
    *(uint8_t*)0x7fff001fed63 = t216;
    *(uint8_t*)0x7fff001fed62 = t217;
    *(uint8_t*)0x7fff001fed61 = t218;
    *(uint64_t*)0x7fff001fed60 = v9360;

    // 0x180587884: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t219;
    *(uint8_t*)0x7fff001fed5e = t220;
    *(uint8_t*)0x7fff001fed5d = t221;
    *(uint8_t*)0x7fff001fed5c = t222;
    *(uint8_t*)0x7fff001fed5b = t223;
    *(uint8_t*)0x7fff001fed5a = t224;
    *(uint8_t*)0x7fff001fed59 = t225;
    *(uint64_t*)0x7fff001fed58 = v9379;

    // 0x180587891: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xb4;
    *(uint8_t*)0x7fff001fed2e = 0x62;
    *(uint8_t*)0x7fff001fed2d = 0x90;
    *(uint8_t*)0x7fff001fed2c = 0x7b;
    *(uint8_t*)0x7fff001fed2b = 0x12;
    *(uint8_t*)0x7fff001fed2a = 0x87;
    *(uint8_t*)0x7fff001fed29 = 0x5c;
    *(uint64_t*)0x7fff001fed28 = v9400;

    // 0x1805878b4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe61a8d8e7f08184;

    // 0x1805878ba: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1805878c7: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9162;

    // 0x1805878fd: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa54ad652d21eb08e;

    // 0x180587904: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x180587937: mov esi, r11d
    *(bytes<0>*)<sym> = t226;

    // 0x180587949: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa67abdb337bb1780;

    // 0x180587951: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x1805879b2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9746;

    // 0x1805879ca: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x284249bdfbf0eff9;

    // 0x1805879d0: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180587a0c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7f9707fadaf7d51c;

    // 0x180587a13: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180587a56: cmp r8, rax
    *(bytes<0>*)<sym> = 0x57408ba2d3eb915a;

    // 0x180587a5c: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180587ac8: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10063;

    // 0x180587aea: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180587af1: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180587b30: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180587b37: mov dword ptr [rbp - 0x38], esi
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x180587b81: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180587b8a: mov dword ptr [rbp - 0x34], edx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint32_t*)0x7fff001fedfc = 0x1;

    // 0x180587baf: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v10226;

    // 0x180587bb6: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0xe4;
    *(uint8_t*)0x7fff001feda6 = 0xb4;
    *(uint8_t*)0x7fff001feda5 = 0x25;
    *(uint8_t*)0x7fff001feda4 = 0x58;
    *(uint8_t*)0x7fff001feda3 = 0x8a;
    *(uint8_t*)0x7fff001feda2 = 0xad;
    *(uint8_t*)0x7fff001feda1 = 0xb3;
    *(uint64_t*)0x7fff001feda0 = v10355;

    // 0x180587bc4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t227;
    *(uint8_t*)0x7fff001fedae = t228;
    *(uint8_t*)0x7fff001fedad = t229;
    *(uint8_t*)0x7fff001fedac = t230;
    *(uint8_t*)0x7fff001fedab = t231;
    *(uint8_t*)0x7fff001fedaa = t232;
    *(uint8_t*)0x7fff001feda9 = t233;
    *(uint64_t*)0x7fff001feda8 = v10368;

    // 0x180587bd2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t234;
    *(uint8_t*)0x7fff001fed96 = t235;
    *(uint8_t*)0x7fff001fed95 = t236;
    *(uint8_t*)0x7fff001fed94 = t237;
    *(uint8_t*)0x7fff001fed93 = t238;
    *(uint8_t*)0x7fff001fed92 = t239;
    *(uint8_t*)0x7fff001fed91 = t240;
    *(uint64_t*)0x7fff001fed90 = v10381;

    // 0x180587be0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10394;

    // 0x180587bee: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10407;

    // 0x180587c07: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10424;

    // 0x180587c18: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x3e;
    *(uint8_t*)0x7fff001fed46 = 0xa5;
    *(uint8_t*)0x7fff001fed45 = 0xc1;
    *(uint8_t*)0x7fff001fed44 = 0x79;
    *(uint8_t*)0x7fff001fed43 = 0xdf;
    *(uint8_t*)0x7fff001fed42 = 0xe;
    *(uint8_t*)0x7fff001fed41 = 0x48;
    *(uint64_t*)0x7fff001fed40 = v10448;

    // 0x180587c3c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10496;

    // 0x180587c81: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10593;

    // 0x180587d0e: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x63;
    *(uint8_t*)0x7fff001fed7e = 0xd5;
    *(uint8_t*)0x7fff001fed7d = 0x81;
    *(uint8_t*)0x7fff001fed7c = 0x79;
    *(uint8_t*)0x7fff001fed7b = 0x91;
    *(uint8_t*)0x7fff001fed7a = 0x75;
    *(uint8_t*)0x7fff001fed79 = 0x3e;
    *(uint64_t*)0x7fff001fed78 = v10734;

    // 0x180587d60: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0xe6;
    *(uint8_t*)0x7fff001fee0e = 0xfc;
    *(uint8_t*)0x7fff001fee0d = 0x1a;
    *(uint8_t*)0x7fff001fee0c = 0x43;
    *(uint8_t*)0x7fff001fee0b = 0xcb;
    *(uint8_t*)0x7fff001fee0a = 0x73;
    *(uint8_t*)0x7fff001fee09 = 0xca;
    *(uint64_t*)0x7fff001fee08 = v10846;

    // 0x180587d68: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = 0xe6;
    *(uint8_t*)0x7fff001fee46 = 0xfc;
    *(uint8_t*)0x7fff001fee45 = 0x1a;
    *(uint8_t*)0x7fff001fee44 = 0x43;
    *(uint8_t*)0x7fff001fee43 = 0xcb;
    *(uint8_t*)0x7fff001fee42 = 0x73;
    *(uint8_t*)0x7fff001fee41 = 0xca;
    *(uint64_t*)0x7fff001fee40 = v10846;

    // 0x180587d72: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t241;
    *(uint8_t*)0x7fff001fee7e = t242;
    *(uint8_t*)0x7fff001fee7d = t243;
    *(uint8_t*)0x7fff001fee7c = t244;
    *(uint8_t*)0x7fff001fee7b = t245;
    *(uint8_t*)0x7fff001fee7a = t246;
    *(uint8_t*)0x7fff001fee79 = t247;
    *(uint64_t*)0x7fff001fee78 = v10878;

    // 0x180587db7: mov qword ptr [rdi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t248;
    *(uint8_t*)0x7fff001feebe = t249;
    *(uint8_t*)0x7fff001feebd = t250;
    *(uint8_t*)0x7fff001feebc = t251;
    *(uint8_t*)0x7fff001feebb = t252;
    *(uint8_t*)0x7fff001feeba = t253;
    *(uint8_t*)0x7fff001feeb9 = t254;
    *(uint64_t*)0x7fff001feeb8 = v10935;

    // 0x180587e2c: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t255;
    *(uint8_t*)0x7fff001feec6 = t256;
    *(uint8_t*)0x7fff001feec5 = t257;
    *(uint8_t*)0x7fff001feec4 = t258;
    *(uint8_t*)0x7fff001feec3 = t259;
    *(uint8_t*)0x7fff001feec2 = t260;
    *(uint8_t*)0x7fff001feec1 = t261;
    *(uint64_t*)0x7fff001feec0 = v11043;

    // 0x180587e77: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11156;

    // 0x180587ea0: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t262;
    *(uint8_t*)0x7fff001fefbe = t263;
    *(uint8_t*)0x7fff001fefbd = t264;
    *(uint8_t*)0x7fff001fefbc = t265;
    *(uint8_t*)0x7fff001fefbb = t266;
    *(uint8_t*)0x7fff001fefba = t267;
    *(uint8_t*)0x7fff001fefb9 = t268;
    *(uint64_t*)0x7fff001fefb8 = v11212;

    // 0x180588002: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11624;

    // 0x18058800a: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v11632;

    // 0x1805880db: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x80;
    *(uint8_t*)0x7fff001fefda = 0x3a;
    *(uint8_t*)0x7fff001fefd9 = 0xfe;
    *(uint64_t*)0x7fff001fefd8 = v11846;

    // 0x1805880f7: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x96;
    *(uint8_t*)0x7fff001fefe6 = 0x55;
    *(uint8_t*)0x7fff001fefe5 = 0x9f;
    *(uint8_t*)0x7fff001fefe4 = 0x22;
    *(uint8_t*)0x7fff001fefe3 = 0xd6;
    *(uint8_t*)0x7fff001fefe2 = 0x68;
    *(uint8_t*)0x7fff001fefe1 = 0x6f;
    *(uint64_t*)0x7fff001fefe0 = v11875;

    // 0x1803ce145: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xe1;
    *(uint64_t*)0x7fff001fee38 = 0x1803ce14a;

    // 0x1803ce152: call qword ptr [rax + 0xf8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xe1;
    *(uint64_t*)0x7fff001feff8 = 0x1803ce158;

    // 0x3f4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
