# Devirtualized pseudocode — chain adll_18221c905

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221c905` |
| seed | `0xff2a36eaa845e8b2` |
| insns_emulated | `1066` |
| expected_insns | `975` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 926 |
| raw mem_writes | 1444 |
| stmts after lifting | 2370 |
| constant-only writes before fold | 1591 |
| constant-only writes after fold  | 1591 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 715 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x950a556bcf0299bf
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2809 - v2792)
    t2 = (v2982 + v2963)
    t3 = (v3324 - v3027)
    t4 = (v3731 - v3068)
    t5 = (v3733 - v3749)
    t6 = (v3764 + v3756)
    t7 = (v3749 + v3068)
    t8 = (v5588 + v5621)
    t9 = (v5815 + v5834)
   t10 = (v5836 + v5838)
   t11 = (v5836 - v5907)
   t12 = (v5934 + v3070)
   t13 = (v5944 + v5936)
   t14 = (v5936 - v5988)
   t15 = (v5944 + v6001)
   t16 = (v6030 - v5973)
   t17 = (v6046 + v5944)
   t18 = (v6001 + v6075)
   t19 = (v6075 + v6046)
   t20 = (v5623 + v5606)
   t21 = (v5623 - v6162)
   t22 = (v6186 + v5606)
   t23 = (v6186 + v6254)
   t24 = (v6289 * v6291)
   t25 = (v6291 - v6297)
   t26 = (v6344 - v6325)
   t27 = (v6299 - v6371)
   t28 = (v6404 - v6325)
   t29 = (v6406 - v6356)
   t30 = (v6476 + v6474)
   t31 = (v6476 + v6526)
   t32 = (v6977 * v6979)
   t33 = (v6979 + v6985)
   t34 = (v6981 + v6985)
   t35 = (v7013 - v7009)
   t36 = (v7009 + v6969)
   t37 = (v7077 * v3055)
   t38 = (v7079 + v5815)
   t39 = (v7093 - v5892)
   t40 = (v7109 + v6526)
   t41 = (v7230 + v7228)
   t42 = (v7238 * v7228)
   t43 = (v7240 + v7230)
   t44 = (v7262 - v7234)
   t45 = (v7234 + v7254)
   t46 = (v7309 * v3070)
   t47 = (v7311 + v7230)
   t48 = (v7323 - v5973)
   t49 = (v7442 * v3096)
   t50 = (v7444 + v5608)
   t51 = (v7456 - v6158)
   t52 = (v6293 - v7575)
   t53 = (v7577 - v7585)
   t54 = (v7585 + v7575)
   t55 = extract<63:56>(v2056)
   t56 = extract<55:48>(v2056)
   t57 = extract<47:40>(v2056)
   t58 = extract<39:32>(v2056)
   t59 = extract<31:24>(v2056)
   t60 = extract<23:16>(v2056)
   t61 = extract<15:8>(v2056)
   t62 = extract<63:56>(v2055)
   t63 = extract<55:48>(v2055)
   t64 = extract<47:40>(v2055)
   t65 = extract<39:32>(v2055)
   t66 = extract<31:24>(v2055)
   t67 = extract<23:16>(v2055)
   t68 = extract<15:8>(v2055)
   t69 = extract<63:56>(v2049)
   t70 = extract<55:48>(v2049)
   t71 = extract<47:40>(v2049)
   t72 = extract<39:32>(v2049)
   t73 = extract<31:24>(v2049)
   t74 = extract<23:16>(v2049)
   t75 = extract<15:8>(v2049)
   t76 = extract<63:56>(v2053)
   t77 = extract<55:48>(v2053)
   t78 = extract<47:40>(v2053)
   t79 = extract<39:32>(v2053)
   t80 = extract<31:24>(v2053)
   t81 = extract<23:16>(v2053)
   t82 = extract<15:8>(v2053)
   t83 = extract<63:56>(v2054)
   t84 = extract<55:48>(v2054)
   t85 = extract<47:40>(v2054)
   t86 = extract<39:32>(v2054)
   t87 = extract<31:24>(v2054)
   t88 = extract<23:16>(v2054)
   t89 = extract<15:8>(v2054)
   t90 = extract<63:56>(v2050)
   t91 = extract<55:48>(v2050)
   t92 = extract<47:40>(v2050)
   t93 = extract<39:32>(v2050)
   t94 = extract<31:24>(v2050)
   t95 = extract<23:16>(v2050)
   t96 = extract<15:8>(v2050)
   t97 = extract<63:56>(v2059)
   t98 = extract<55:48>(v2059)
   t99 = extract<47:40>(v2059)
  t100 = extract<39:32>(v2059)
  t101 = extract<31:24>(v2059)
  t102 = extract<23:16>(v2059)
  t103 = extract<15:8>(v2059)
  t104 = extract<63:56>(v2058)
  t105 = extract<55:48>(v2058)
  t106 = extract<47:40>(v2058)
  t107 = extract<39:32>(v2058)
  t108 = extract<31:24>(v2058)
  t109 = extract<23:16>(v2058)
  t110 = extract<15:8>(v2058)
  t111 = extract<63:56>(v2057)
  t112 = extract<55:48>(v2057)
  t113 = extract<47:40>(v2057)
  t114 = extract<39:32>(v2057)
  t115 = extract<31:24>(v2057)
  t116 = extract<23:16>(v2057)
  t117 = extract<15:8>(v2057)
  t118 = extract<63:56>(v2048)
  t119 = extract<55:48>(v2048)
  t120 = extract<47:40>(v2048)
  t121 = extract<39:32>(v2048)
  t122 = extract<31:24>(v2048)
  t123 = extract<23:16>(v2048)
  t124 = extract<15:8>(v2048)
  t125 = extract<63:56>(v2051)
  t126 = extract<55:48>(v2051)
  t127 = extract<47:40>(v2051)
  t128 = extract<39:32>(v2051)
  t129 = extract<31:24>(v2051)
  t130 = extract<23:16>(v2051)
  t131 = extract<15:8>(v2051)
  t132 = extract<63:56>(v2792)
  t133 = extract<55:48>(v2792)
  t134 = extract<47:40>(v2792)
  t135 = extract<39:32>(v2792)
  t136 = extract<31:24>(v2792)
  t137 = extract<23:16>(v2792)
  t138 = extract<15:8>(v2792)
  t139 = extract<63:56>(v2984)
  t140 = extract<55:48>(v2984)
  t141 = extract<47:40>(v2984)
  t142 = extract<39:32>(v2984)
  t143 = extract<31:24>(v2984)
  t144 = extract<23:16>(v2984)
  t145 = extract<15:8>(v2984)
  t146 = extract<63:56>(v3042)
  t147 = extract<55:48>(v3042)
  t148 = extract<47:40>(v3042)
  t149 = extract<39:32>(v3042)
  t150 = extract<31:24>(v3042)
  t151 = extract<23:16>(v3042)
  t152 = extract<15:8>(v3042)
  t153 = extract<63:56>(v3055)
  t154 = extract<55:48>(v3055)
  t155 = extract<47:40>(v3055)
  t156 = extract<39:32>(v3055)
  t157 = extract<31:24>(v3055)
  t158 = extract<23:16>(v3055)
  t159 = extract<15:8>(v3055)
  t160 = extract<63:56>(v3070)
  t161 = extract<55:48>(v3070)
  t162 = extract<47:40>(v3070)
  t163 = extract<39:32>(v3070)
  t164 = extract<31:24>(v3070)
  t165 = extract<23:16>(v3070)
  t166 = extract<15:8>(v3070)
  t167 = extract<63:56>(v3083)
  t168 = extract<55:48>(v3083)
  t169 = extract<47:40>(v3083)
  t170 = extract<39:32>(v3083)
  t171 = extract<31:24>(v3083)
  t172 = extract<23:16>(v3083)
  t173 = extract<15:8>(v3083)
  t174 = extract<63:56>(v3096)
  t175 = extract<55:48>(v3096)
  t176 = extract<47:40>(v3096)
  t177 = extract<39:32>(v3096)
  t178 = extract<31:24>(v3096)
  t179 = extract<23:16>(v3096)
  t180 = extract<15:8>(v3096)
  t181 = extract<63:56>(v3109)
  t182 = extract<55:48>(v3109)
  t183 = extract<47:40>(v3109)
  t184 = extract<39:32>(v3109)
  t185 = extract<31:24>(v3109)
  t186 = extract<23:16>(v3109)
  t187 = extract<15:8>(v3109)
  t188 = extract<63:56>(v3027)
  t189 = extract<55:48>(v3027)
  t190 = extract<47:40>(v3027)
  t191 = extract<39:32>(v3027)
  t192 = extract<31:24>(v3027)
  t193 = extract<23:16>(v3027)
  t194 = extract<15:8>(v3027)
  t195 = extract<63:56>(v5915)
  t196 = extract<55:48>(v5915)
  t197 = extract<47:40>(v5915)
  t198 = extract<39:32>(v5915)
  t199 = extract<31:24>(v5915)
  t200 = extract<23:16>(v5915)
  t201 = extract<15:8>(v5915)
  t202 = extract<63:56>(v6083)
  t203 = extract<55:48>(v6083)
  t204 = extract<47:40>(v6083)
  t205 = extract<39:32>(v6083)
  t206 = extract<31:24>(v6083)
  t207 = extract<23:16>(v6083)
  t208 = extract<15:8>(v6083)
  t209 = extract<63:56>(v6102)
  t210 = extract<55:48>(v6102)
  t211 = extract<47:40>(v6102)
  t212 = extract<39:32>(v6102)
  t213 = extract<31:24>(v6102)
  t214 = extract<23:16>(v6102)
  t215 = extract<15:8>(v6102)
  t216 = extract<63:56>(v6325)
  t217 = extract<55:48>(v6325)
  t218 = extract<47:40>(v6325)
  t219 = extract<39:32>(v6325)
  t220 = extract<31:24>(v6325)
  t221 = extract<23:16>(v6325)
  t222 = extract<15:8>(v6325)
  t223 = extract<63:56>(v6356)
  t224 = extract<55:48>(v6356)
  t225 = extract<47:40>(v6356)
  t226 = extract<39:32>(v6356)
  t227 = extract<31:24>(v6356)
  t228 = extract<23:16>(v6356)
  t229 = extract<15:8>(v6356)
  t230 = extract<63:56>(v6422)
  t231 = extract<55:48>(v6422)
  t232 = extract<47:40>(v6422)
  t233 = extract<39:32>(v6422)
  t234 = extract<31:24>(v6422)
  t235 = extract<23:16>(v6422)
  t236 = extract<15:8>(v6422)
  t237 = extract<63:56>(v7043)
  t238 = extract<55:48>(v7043)
  t239 = extract<47:40>(v7043)
  t240 = extract<39:32>(v7043)
  t241 = extract<31:24>(v7043)
  t242 = extract<23:16>(v7043)
  t243 = extract<15:8>(v7043)
  t244 = extract<63:56>(v7290)
  t245 = extract<55:48>(v7290)
  t246 = extract<47:40>(v7290)
  t247 = extract<39:32>(v7290)
  t248 = extract<31:24>(v7290)
  t249 = extract<23:16>(v7290)
  t250 = extract<15:8>(v7290)
  t251 = extract<63:56>(v7667)
  t252 = extract<55:48>(v7667)
  t253 = extract<47:40>(v7667)
  t254 = extract<39:32>(v7667)
  t255 = extract<31:24>(v7667)
  t256 = extract<23:16>(v7667)
  t257 = extract<15:8>(v7667)
  t258 = extract<63:56>(v7965)
  t259 = extract<55:48>(v7965)
  t260 = extract<47:40>(v7965)
  t261 = extract<39:32>(v7965)
  t262 = extract<31:24>(v7965)
  t263 = extract<23:16>(v7965)
  t264 = extract<15:8>(v7965)
  t265 = extract<63:56>(v7955)
  t266 = extract<55:48>(v7955)
  t267 = extract<47:40>(v7955)
  t268 = extract<39:32>(v7955)
  t269 = extract<31:24>(v7955)
  t270 = extract<23:16>(v7955)
  t271 = extract<15:8>(v7955)
  t272 = extract<63:56>(v7921)
  t273 = extract<55:48>(v7921)
  t274 = extract<47:40>(v7921)
  t275 = extract<39:32>(v7921)
  t276 = extract<31:24>(v7921)
  t277 = extract<23:16>(v7921)
  t278 = extract<15:8>(v7921)
  t279 = (v7977 & v8096)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x182272b9a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822a794a: mov rbp, rsp
    rbp = v2770;

    // 0x1822a7954: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1822a7959: mov rsi, qword ptr [r12 + 0x148]
    rsi = v2484;

    // 0x1822a7968: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x1822a7977: sub r8, r9
    r8 = t1;

    // 0x1822a79c5: mov rcx, rdi
    rcx = v2896;

    // 0x1822a79c8: or rcx, rdx
    rcx = v2847;

    // 0x1822a79cf: mov rdi, rsi
    rdi = v2794;

    // 0x1822a79f4: mov rdx, qword ptr [r12 + 0x118]
    rdx = v2058;

    // 0x1822a79fc: add rdx, rdi
    rdx = t2;

    // 0x1822a7a0a: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1822a7a15: mov rdx, qword ptr [r12 + 8]
    rdx = v2056;

    // 0x1822a7a23: mov rsi, qword ptr [r12 + 0x28]
    rsi = v2055;

    // 0x1822a7a2c: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2049;

    // 0x1822a7a38: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2053;

    // 0x1822a7a3d: mov rdi, qword ptr [r12 + 0x68]
    rdi = v2050;

    // 0x1822a7a49: mov rdi, qword ptr [r12 + 0x130]
    rdi = v2057;

    // 0x1822a7a55: mov rdi, qword ptr [r12 + 0x160]
    rdi = v2048;

    // 0x1822a7a64: mov rdi, qword ptr [r12 + 0x168]
    rdi = v2051;

    // 0x1822a7a70: mov rdi, qword ptr [r12 + 0x188]
    rdi = v2598;

    // 0x1822a7a78: mov r15, qword ptr [r12 + 0x190]
    r15 = v2652;

    // 0x1822a7a96: mov r11, r8
    r11 = v3126;

    // 0x1822a7ab1: or r9, r11
    r9 = v3141;

    // 0x1822a7ad4: or r10, r8
    r10 = v3228;

    // 0x1822a7afb: mov r8, r11
    r8 = v3278;

    // 0x1822a7b23: mov r8, r11
    r8 = v3278;

    // 0x1822a7b2d: sub r8, rdx
    r8 = t3;

    // 0x1822a7b48: mov r9, r11
    r9 = v3278;

    // 0x1822a7b5f: add r10, r8
    r10 = v3369;

    // 0x1822a7ba8: mov rbx, rax
    rbx = v2807;

    // 0x1822a7bbb: imul r8, r13
    r8 = v3482;

    // 0x1822a7bdf: mov r14, qword ptr [rbp - 8]
    r14 = v2847;

    // 0x1822a7c09: sub r9, r10
    r9 = v3563;

    // 0x1822a7c23: add r8, r10
    r8 = v3589;

    // 0x1822a7c2a: mov r12, rax
    r12 = v3552;

    // 0x1822a7c31: add r8, r11
    r8 = v3608;

    // 0x1822a7c41: mov r10, rdi
    r10 = v3122;

    // 0x1822a7c6f: mov r9, rax
    r9 = v3662;

    // 0x1822a7c76: add r9, rdx
    r9 = v3683;

    // 0x1822a7c8e: mov r9, rdx
    r9 = v3729;

    // 0x1822a7c91: sub r9, rsi
    r9 = t4;

    // 0x1822a7c94: mov r10, rcx
    r10 = v2911;

    // 0x1822a7ca8: sub r9, r8
    r9 = t5;

    // 0x1822a7cb5: add r11, r9
    r11 = t6;

    // 0x1822a7cbc: mov rax, qword ptr [r10 + rsi]
    rax = v3316;

    // 0x1822a7cc4: add r8, rsi
    r8 = t7;

    // 0x1822a7cc7: add r8, r11
    r8 = v3791;

    // 0x1822a7cca: mov rcx, r15
    rcx = v3124;

    // 0x1822a7ccd: mov rax, rdx
    rax = v3729;

    // 0x1822a7cfd: mov r15, rbx
    r15 = v3470;

    // 0x1822a7d07: add rax, r9
    rax = v3809;

    // 0x1822a7d0e: sub rsi, r9
    rsi = v3857;

    // 0x1822a7d36: mov r8, rdi
    r8 = v3122;

    // 0x1822a7d39: xor r8, rsi
    r8 = v3910;

    // 0x1822a7d40: mov rcx, r8
    rcx = v3921;

    // 0x1822a7d47: mov rax, r8
    rax = v3921;

    // 0x1822a7d5e: mov r10, rdi
    r10 = v3122;

    // 0x1822a7d61: xor r10, r9
    r10 = v3957;

    // 0x1822a7d68: mov rcx, r10
    rcx = v3968;

    // 0x1822a7d6f: mov r8, r10
    r8 = v3968;

    // 0x1822a7d8e: mov r9, rdi
    r9 = v3122;

    // 0x1822a7d91: xor r9, rsi
    r9 = v4012;

    // 0x1822a7d98: mov rcx, r9
    rcx = v4023;

    // 0x1822a7d9f: mov r10, r9
    r10 = v4023;

    // 0x1822a7dca: mov r10, rdi
    r10 = v3122;

    // 0x1822a7dcd: xor r10, rsi
    r10 = v4079;

    // 0x1822a7dd4: mov rcx, r10
    rcx = v4090;

    // 0x1822a7ddb: mov r11, r10
    r11 = v4090;

    // 0x1822a7e0a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2963;

    // 0x1822a7e18: add r14, rdx
    r14 = v4154;

    // 0x1822a7e4a: mov r11, rdi
    r11 = v3122;

    // 0x1822a7e4d: xor r11, r9
    r11 = v4236;

    // 0x1822a7e54: mov rcx, r11
    rcx = v4247;

    // 0x1822a7e5b: mov r14, r11
    r14 = v4247;

    // 0x1822a7e95: mov r8, rdi
    r8 = v3122;

    // 0x1822a7e98: xor r8, r10
    r8 = v4326;

    // 0x1822a7e9f: mov rcx, r8
    rcx = v4337;

    // 0x1822a7ea6: mov r9, r8
    r9 = v4337;

    // 0x1822a7ebd: mov r14, rdi
    r14 = v3122;

    // 0x1822a7ec0: xor r14, r11
    r14 = v4373;

    // 0x1822a7ec7: mov rcx, r14
    rcx = v4384;

    // 0x1822a7ece: mov r8, r14
    r8 = v4384;

    // 0x1822a7ef0: mov r11, rdi
    r11 = v3122;

    // 0x1822a7ef3: xor r11, r10
    r11 = v4435;

    // 0x1822a7efa: mov rcx, r11
    rcx = v4446;

    // 0x1822a7f01: mov r14, r11
    r14 = v4446;

    // 0x1822a7f33: mov r12, r15
    r12 = v3855;

    // 0x1822a7f4d: sub r9, rsi
    r9 = v4537;

    // 0x1822a7f50: imul r9, rax
    r9 = v4539;

    // 0x1822a7f65: mov r14, rdi
    r14 = v3122;

    // 0x1822a7f68: xor r14, r11
    r14 = v4560;

    // 0x1822a7f6f: mov rcx, r14
    rcx = v4571;

    // 0x1822a7f76: mov r15, r14
    r15 = v4571;

    // 0x1822a7fb9: xor rdi, rdx
    rdi = v4659;

    // 0x1822a7fc0: mov rcx, rdi
    rcx = v4668;

    // 0x1822a7fc7: mov r10, rdi
    r10 = v4668;

    // 0x1822a7fdb: add r9, rsi
    r9 = v4547;

    // 0x1822a7ff2: mov rax, rcx
    rax = v4741;

    // 0x1822a7fff: mov r13, qword ptr [rbp - 0x10]
    r13 = v3029;

    // 0x1822a8003: mov rdi, r13
    rdi = v4749;

    // 0x1822a800d: mov rcx, rdi
    rcx = v4760;

    // 0x1822a8014: mov rdx, rdi
    rdx = v4760;

    // 0x1822a801e: add rax, r9
    rax = v4715;

    // 0x1822a8032: mov rdi, r13
    rdi = v4749;

    // 0x1822a803c: mov rcx, rdi
    rcx = v4819;

    // 0x1822a8043: mov r9, rdi
    r9 = v4819;

    // 0x1822a806e: mov r10, r13
    r10 = v4749;

    // 0x1822a8078: mov rcx, r10
    rcx = v4886;

    // 0x1822a807f: mov rdi, r10
    rdi = v4886;

    // 0x1822a809d: mov r10, r13
    r10 = v4749;

    // 0x1822a80a7: mov rcx, r10
    rcx = v4944;

    // 0x1822a80ae: mov r11, r10
    r11 = v4944;

    // 0x1822a80b5: shr r11, cl
    r11 = v4959;

    // 0x1822a80df: mov r8, qword ptr [rbp - 8]
    r8 = v2847;

    // 0x1822a80e6: mov r14, r12
    r14 = v4515;

    // 0x1822a80f6: mov r12, rax
    r12 = v4789;

    // 0x1822a810b: mov r10, r9
    r10 = v5054;

    // 0x1822a8120: mov r9, r13
    r9 = v4749;

    // 0x1822a812a: mov rcx, r9
    rcx = v5087;

    // 0x1822a8131: mov rsi, r9
    rsi = v5087;

    // 0x1822a813b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3869;

    // 0x1822a8146: mov r15, rax
    r15 = v5120;

    // 0x1822a815e: sub rsi, r10
    rsi = v5158;

    // 0x1822a816f: mov rdx, r11
    rdx = v5118;

    // 0x1822a8172: xor rdx, rax
    rdx = v5196;

    // 0x1822a8179: mov rcx, rdx
    rcx = v5207;

    // 0x1822a8180: mov rdi, rdx
    rdi = v5207;

    // 0x1822a81a8: mov rsi, r11
    rsi = v5118;

    // 0x1822a81ab: xor rsi, rdx
    rsi = v5257;

    // 0x1822a81b2: mov rcx, rsi
    rcx = v5268;

    // 0x1822a81b9: mov r8, rsi
    r8 = v5268;

    // 0x1822a81e4: mov rdi, r11
    rdi = v5118;

    // 0x1822a81e7: xor rdi, rsi
    rdi = v5324;

    // 0x1822a81ee: mov rcx, rdi
    rcx = v5335;

    // 0x1822a81f5: mov rbx, rdi
    rbx = v5335;

    // 0x1822a821d: mov rsi, r14
    rsi = v5020;

    // 0x1822a8220: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3552;

    // 0x1822a822b: add r9, r12
    r9 = v5031;

    // 0x1822a8259: mov r14, r11
    r14 = v5118;

    // 0x1822a825c: xor r14, rbx
    r14 = v5454;

    // 0x1822a8263: mov rcx, r14
    rcx = v5465;

    // 0x1822a826a: mov r15, r14
    r15 = v5465;

    // 0x1822a829c: mov r14, rdi
    r14 = v5535;

    // 0x1822a82c1: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2924;

    // 0x1822a82c8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3411;

    // 0x1822a82e4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3096;

    // 0x1822a82eb: lea r12, [rdx + rcx]
    r12 = t8;

    // 0x1822a82ef: add rdx, r11
    rdx = v5588;

    // 0x1822a82f2: mov rax, r11
    rax = v5118;

    // 0x1822a82ff: xor rax, rbx
    rax = v5635;

    // 0x1822a8306: mov rcx, rax
    rcx = v5644;

    // 0x1822a830d: mov r11, rax
    r11 = v5644;

    // 0x1822a832c: sub r11, qword ptr [rbp - 0x40]
    r11 = v5702;

    // 0x1822a8330: sub r11, r13
    r11 = v5710;

    // 0x1822a8333: sub r11, r10
    r11 = v5718;

    // 0x1822a834a: add r9, r10
    r9 = v5744;

    // 0x1822a835e: add rax, rcx
    rax = v5762;

    // 0x1822a8379: mov rax, qword ptr [rbp - 0x58]
    rax = v2924;

    // 0x1822a8384: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3055;

    // 0x1822a838b: lea r10, [rax + rcx]
    r10 = t9;

    // 0x1822a8399: lea r8, [r10 + rcx]
    r8 = t10;

    // 0x1822a839d: mov r9, qword ptr [rbp - 0x60]
    r9 = v4308;

    // 0x1822a83ac: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3029;

    // 0x1822a83b3: sub rsi, r8
    rsi = v5861;

    // 0x1822a83be: mov rsi, qword ptr [rbp - 0x190]
    rsi = v4519;

    // 0x1822a83c5: imul rax, rsi
    rax = v5888;

    // 0x1822a83d0: add rax, r8
    rax = v5892;

    // 0x1822a83d3: sub r10, rax
    r10 = t11;

    // 0x1822a83da: mov r13, qword ptr [rbp - 0x18]
    r13 = v2963;

    // 0x1822a83de: add r13, qword ptr [rbp - 0xa8]
    r13 = t12;

    // 0x1822a83ef: lea r11, [r10 + r13]
    r11 = t13;

    // 0x1822a83fe: mov rax, qword ptr [rbp - 0x70]
    rax = v4173;

    // 0x1822a8402: sub rax, r11
    rax = v5963;

    // 0x1822a8405: imul rax, rsi
    rax = v5965;

    // 0x1822a840d: lea rcx, [r11 + rax]
    rcx = v5973;

    // 0x1822a8418: sub r13, rcx
    r13 = t14;

    // 0x1822a841b: lea rbx, [r10 + r13]
    rbx = t15;

    // 0x1822a841f: mov r8, qword ptr [rbp - 0x98]
    r8 = v4641;

    // 0x1822a842e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2984;

    // 0x1822a8432: sub rcx, r11
    rcx = v6028;

    // 0x1822a8435: sub rcx, rax
    rcx = t16;

    // 0x1822a8438: sub rcx, rbx
    rcx = v6038;

    // 0x1822a843b: mov rax, r10
    rax = v5944;

    // 0x1822a843e: lea r11, [rcx + r10]
    r11 = t17;

    // 0x1822a8442: mov r10, qword ptr [rbp - 0x178]
    r10 = v5041;

    // 0x1822a8454: sub rax, r11
    rax = v6054;

    // 0x1822a8457: add r13, rax
    r13 = t18;

    // 0x1822a845e: add rax, rcx
    rax = t19;

    // 0x1822a8465: lea rcx, [r12 + r15]
    rcx = t20;

    // 0x1822a8474: mov rax, rdi
    rax = v5598;

    // 0x1822a8477: sub rax, rcx
    rax = v6138;

    // 0x1822a8487: imul rdi, rsi
    rdi = v6150;

    // 0x1822a848b: lea rax, [rcx + rdi]
    rax = v6158;

    // 0x1822a849d: sub r12, rax
    r12 = t21;

    // 0x1822a84a0: lea rax, [r12 + r15]
    rax = t22;

    // 0x1822a84ac: sub rdx, rcx
    rdx = v5625;

    // 0x1822a84b2: sub rdx, rax
    rdx = v6219;

    // 0x1822a84c4: mov rdi, r10
    rdi = v6058;

    // 0x1822a84c7: sub r15, rax
    r15 = v5606;

    // 0x1822a84ca: add r12, r15
    r12 = t23;

    // 0x1822a84de: mov r13, qword ptr [rbp - 0x68]
    r13 = v3109;

    // 0x1822a84e2: imul rbx, r13
    rbx = t24;

    // 0x1822a84e6: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3083;

    // 0x1822a84ea: sub r13, rcx
    r13 = t25;

    // 0x1822a84f7: mov rax, r9
    rax = v5842;

    // 0x1822a8510: add rcx, rax
    rcx = v6297;

    // 0x1822a8517: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3778;

    // 0x1822a851b: sub rdx, rcx
    rdx = t26;

    // 0x1822a851e: mov r15, rsi
    r15 = v5890;

    // 0x1822a8521: imul rdx, rsi
    rdx = v6346;

    // 0x1822a8529: add rax, rdx
    rax = v6356;

    // 0x1822a852c: sub r13, rax
    r13 = t27;

    // 0x1822a852f: mov rsi, r13
    rsi = v6379;

    // 0x1822a853a: mov r11, qword ptr [rbp - 0x30]
    r11 = v3042;

    // 0x1822a853e: sub r11, rcx
    r11 = t28;

    // 0x1822a8541: sub r11, rdx
    r11 = t29;

    // 0x1822a8544: sub r11, rsi
    r11 = v6414;

    // 0x1822a854b: mov rdx, rdi
    rdx = v6252;

    // 0x1822a8559: sub r13, rsi
    r13 = v6379;

    // 0x1822a855c: sub r13, r11
    r13 = v6458;

    // 0x1822a8569: mov rsi, qword ptr [rbp - 8]
    rsi = v5915;

    // 0x1822a856d: lea r14, [rsi + rdi]
    r14 = t30;

    // 0x1822a8575: mov rax, qword ptr [rbp - 0x88]
    rax = v5892;

    // 0x1822a857c: lea rcx, [rax + r14]
    rcx = v6484;

    // 0x1822a8587: mov rax, qword ptr [rbp - 0x10]
    rax = v5869;

    // 0x1822a859d: sub rdi, rcx
    rdi = v6474;

    // 0x1822a85a7: add rsi, rdi
    rsi = t31;

    // 0x1822a85aa: sub rsi, r14
    rsi = v6545;

    // 0x1822a85ad: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5120;

    // 0x1822a85bc: sub rax, rsi
    rax = v6578;

    // 0x1822a85bf: mov rsi, qword ptr [rbp - 0x188]
    rsi = v5428;

    // 0x1822a85ce: mov rax, qword ptr [rbp - 0x18]
    rax = v6083;

    // 0x1822a85d2: sub rax, qword ptr [rbp - 0x40]
    rax = v6611;

    // 0x1822a85de: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6102;

    // 0x1822a85e2: sub rdi, rax
    rdi = v6636;

    // 0x1822a85ed: sub r12, qword ptr [rbp - 0x38]
    r12 = v6262;

    // 0x1822a85fc: mov rax, qword ptr [rbp - 0x20]
    rax = v6270;

    // 0x1822a8600: sub rax, r12
    rax = v6684;

    // 0x1822a860f: mov rdi, rcx
    rdi = v6561;

    // 0x1822a861d: mov rax, qword ptr [rbp - 0x30]
    rax = v6422;

    // 0x1822a8621: sub rax, rcx
    rax = v6728;

    // 0x1822a8636: add rax, r9
    rax = v6753;

    // 0x1822a8639: imul rax, r15
    rax = v6755;

    // 0x1822a8641: mov r12, r15
    r12 = v6354;

    // 0x1822a865f: mov r15, r8
    r15 = v6011;

    // 0x1822a8662: sub r9, rax
    r9 = v6780;

    // 0x1822a867d: sub r9, rax
    r9 = v6815;

    // 0x1822a868d: mov r11, rdi
    r11 = v6713;

    // 0x1822a869b: sub r9, rax
    r9 = v6848;

    // 0x1822a86b6: or rsi, rdx
    rsi = v6441;

    // 0x1822a86b9: mov rax, qword ptr [rbp - 0x120]
    rax = v5397;

    // 0x1822a86c8: or rdi, qword ptr [rbp - 0x1d0]
    rdi = v2896;

    // 0x1822a86cf: or rdi, rsi
    rdi = v6916;

    // 0x1822a86d2: or rsi, r12
    rsi = v6778;

    // 0x1822a86df: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v2794;

    // 0x1822a86fa: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3027;

    // 0x1822a8701: imul rax, rcx
    rax = t32;

    // 0x1822a8705: mov r12, qword ptr [rbp - 0x90]
    r12 = v5608;

    // 0x1822a870c: add rcx, r12
    rcx = t33;

    // 0x1822a870f: or rsi, r11
    rsi = v6950;

    // 0x1822a8712: or rsi, r15
    rsi = v6995;

    // 0x1822a8715: imul rcx, rsi
    rcx = v6987;

    // 0x1822a8719: add rax, r12
    rax = t34;

    // 0x1822a871c: sub rax, rcx
    rax = t35;

    // 0x1822a871f: mov r12, qword ptr [rbp - 0x130]
    r12 = v5535;

    // 0x1822a872a: add rcx, rdx
    rcx = t36;

    // 0x1822a872d: add rcx, rax
    rcx = v7035;

    // 0x1822a8730: mov rax, qword ptr [rbp - 0x48]
    rax = v5774;

    // 0x1822a8734: mov r15, qword ptr [rbp - 0x198]
    r15 = v2673;

    // 0x1822a874c: imul rax, qword ptr [rbp - 0xa0]
    rax = t37;

    // 0x1822a8754: add rax, qword ptr [rbp - 0x58]
    rax = t38;

    // 0x1822a8758: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5844;

    // 0x1822a875f: sub rax, rcx
    rax = v7083;

    // 0x1822a8762: sub rax, qword ptr [rbp - 0x88]
    rax = t39;

    // 0x1822a8769: sub rax, r14
    rax = v7101;

    // 0x1822a876c: add rax, qword ptr [rbp - 0xc8]
    rax = t40;

    // 0x1822a8773: mov r11, qword ptr [rbp - 0x118]
    r11 = v5795;

    // 0x1822a877d: add r11, rcx
    r11 = v7127;

    // 0x1822a8787: add r11, qword ptr [rbp - 0xd0]
    r11 = v7143;

    // 0x1822a878e: mov rcx, qword ptr [rbp - 8]
    rcx = v6563;

    // 0x1822a8792: sub rax, rcx
    rax = v7117;

    // 0x1822a8795: add r11, rcx
    r11 = v7151;

    // 0x1822a8798: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6596;

    // 0x1822a879c: sub rax, rcx
    rax = v7161;

    // 0x1822a879f: add r11, rcx
    r11 = v7169;

    // 0x1822a87b3: add rcx, rax
    rcx = v7197;

    // 0x1822a87ba: mov r11, qword ptr [rbp - 0x1e0]
    r11 = v2792;

    // 0x1822a87c1: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v4154;

    // 0x1822a87c8: lea rax, [r14 + r11]
    rax = t41;

    // 0x1822a87cc: imul rax, rsi
    rax = v7232;

    // 0x1822a87da: imul rcx, r11
    rcx = t42;

    // 0x1822a87f2: add rcx, r14
    rcx = t43;

    // 0x1822a87f5: sub rcx, rax
    rcx = t44;

    // 0x1822a87fc: add rax, rsi
    rax = t45;

    // 0x1822a87ff: add rax, rcx
    rax = v7282;

    // 0x1822a8810: imul rax, qword ptr [rbp - 0xa8]
    rax = t46;

    // 0x1822a8818: add rax, r14
    rax = t47;

    // 0x1822a881b: sub rax, qword ptr [rbp - 0x158]
    rax = v7315;

    // 0x1822a8822: sub rax, qword ptr [rbp - 0x70]
    rax = t48;

    // 0x1822a882d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6013;

    // 0x1822a8831: sub rax, rcx
    rax = v7331;

    // 0x1822a8834: add rsi, rcx
    rsi = v7347;

    // 0x1822a8837: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6060;

    // 0x1822a883e: sub rax, rcx
    rax = v7349;

    // 0x1822a8841: add rsi, rcx
    rsi = v7365;

    // 0x1822a8844: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6621;

    // 0x1822a8848: sub rax, rcx
    rax = v7367;

    // 0x1822a884b: add rsi, rcx
    rsi = v7383;

    // 0x1822a884e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6646;

    // 0x1822a8852: sub rax, rcx
    rax = v7385;

    // 0x1822a8855: add rsi, rcx
    rsi = v7401;

    // 0x1822a885c: add rsi, rax
    rsi = v7419;

    // 0x1822a886d: imul rax, qword ptr [rbp - 0xb0]
    rax = t49;

    // 0x1822a8875: add rax, qword ptr [rbp - 0x90]
    rax = t50;

    // 0x1822a887c: sub rax, qword ptr [rbp - 0x148]
    rax = v7448;

    // 0x1822a8883: sub rax, qword ptr [rbp - 0x140]
    rax = t51;

    // 0x1822a8891: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6196;

    // 0x1822a8895: sub rax, rsi
    rax = v7464;

    // 0x1822a8898: add rdx, rsi
    rdx = v7472;

    // 0x1822a889b: mov rsi, qword ptr [rbp - 0x138]
    rsi = v6237;

    // 0x1822a88a2: sub rax, rsi
    rax = v7482;

    // 0x1822a88a5: add rdx, rsi
    rdx = v7490;

    // 0x1822a88a8: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6669;

    // 0x1822a88af: sub rax, rsi
    rax = v7500;

    // 0x1822a88b2: add rdx, rsi
    rdx = v7508;

    // 0x1822a88b5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6694;

    // 0x1822a88b9: sub rax, rsi
    rax = v7518;

    // 0x1822a88bc: add rdx, rsi
    rdx = v7526;

    // 0x1822a88c3: add rdx, rax
    rdx = v7544;

    // 0x1822a88cd: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6325;

    // 0x1822a88d1: sub rbx, rdx
    rbx = t52;

    // 0x1822a88d4: mov rax, qword ptr [rbp - 0x78]
    rax = v6356;

    // 0x1822a88d8: sub rbx, rax
    rbx = t53;

    // 0x1822a88db: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6389;

    // 0x1822a88df: sub rbx, rsi
    rbx = v7587;

    // 0x1822a88e2: sub rbx, qword ptr [rbp - 0xf0]
    rbx = v7597;

    // 0x1822a88e9: sub rbx, r13
    rbx = v7605;

    // 0x1822a88ec: add rax, rdx
    rax = t54;

    // 0x1822a88ef: add rax, rsi
    rax = v7621;

    // 0x1822a88f2: add rax, qword ptr [rbp - 0xf8]
    rax = v7629;

    // 0x1822a88f9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6738;

    // 0x1822a88fd: sub rbx, rdx
    rbx = v7613;

    // 0x1822a8900: add rax, rdx
    rax = v7637;

    // 0x1822a8907: add rax, rbx
    rax = v7655;

    // 0x1822a8911: or rdi, qword ptr [rbp - 0x50]
    rdi = v5120;

    // 0x1822a8915: or rdi, qword ptr [rbp - 0x98]
    rdi = v4641;

    // 0x1822a891c: or rdi, r12
    rdi = v7029;

    // 0x1822a8927: add rdi, qword ptr [rbp - 0x1c0]
    rdi = v3683;

    // 0x1822a8935: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4192;

    // 0x1822a893c: mov rdx, qword ptr [rbp - 0x170]
    rdx = v5684;

    // 0x1822a895a: mov rdx, rcx
    rdx = v7752;

    // 0x1822a896e: add rcx, rax
    rcx = v7764;

    // 0x1822a8978: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6901;

    // 0x1822a897f: sub r9, rcx
    r9 = v6883;

    // 0x1822a8993: add r10, qword ptr [rbp - 0x1b0]
    r10 = v3124;

    // 0x1822a899e: add r10, qword ptr [rbp - 0x110]
    r10 = v7827;

    // 0x1822a89a5: add r10, qword ptr [rbp - 0x108]
    r10 = v7835;

    // 0x1822a89ac: add r10, qword ptr [rbp - 0x100]
    r10 = v7843;

    // 0x1822a89b3: add r10, rcx
    r10 = v7851;

    // 0x1822a89b6: add r10, rax
    r10 = v7859;

    // 0x1822a89ca: mov r12, r15
    r12 = v7053;

    // 0x1822a89d4: pop rbp
    rbp = v2057;

    // 0x18221f3c7: mov rsp, r12
    rsp = v7893;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v7043;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v7209;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v7290;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7423;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7556;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7667;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7711;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7975;

    // 0x18005c632: mov rsi, rdx
    rsi = v7929;

    // 0x18005c639: mov rax, rsi
    rax = v8041;

    // 0x18005c640: mov rcx, rsi
    rcx = v8041;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v8096;

    // 0x18005c697: mov rax, r11
    rax = v8126;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x950a556bcf0299bf;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t55;
    *(uint8_t*)0x7fff001fee4e = t56;
    *(uint8_t*)0x7fff001fee4d = t57;
    *(uint8_t*)0x7fff001fee4c = t58;
    *(uint8_t*)0x7fff001fee4b = t59;
    *(uint8_t*)0x7fff001fee4a = t60;
    *(uint8_t*)0x7fff001fee49 = t61;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t62;
    *(uint8_t*)0x7fff001fee6e = t63;
    *(uint8_t*)0x7fff001fee6d = t64;
    *(uint8_t*)0x7fff001fee6c = t65;
    *(uint8_t*)0x7fff001fee6b = t66;
    *(uint8_t*)0x7fff001fee6a = t67;
    *(uint8_t*)0x7fff001fee69 = t68;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t69;
    *(uint8_t*)0x7fff001fee76 = t70;
    *(uint8_t*)0x7fff001fee75 = t71;
    *(uint8_t*)0x7fff001fee74 = t72;
    *(uint8_t*)0x7fff001fee73 = t73;
    *(uint8_t*)0x7fff001fee72 = t74;
    *(uint8_t*)0x7fff001fee71 = t75;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t76;
    *(uint8_t*)0x7fff001fee7e = t77;
    *(uint8_t*)0x7fff001fee7d = t78;
    *(uint8_t*)0x7fff001fee7c = t79;
    *(uint8_t*)0x7fff001fee7b = t80;
    *(uint8_t*)0x7fff001fee7a = t81;
    *(uint8_t*)0x7fff001fee79 = t82;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t83;
    *(uint8_t*)0x7fff001fee96 = t84;
    *(uint8_t*)0x7fff001fee95 = t85;
    *(uint8_t*)0x7fff001fee94 = t86;
    *(uint8_t*)0x7fff001fee93 = t87;
    *(uint8_t*)0x7fff001fee92 = t88;
    *(uint8_t*)0x7fff001fee91 = t89;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t90;
    *(uint8_t*)0x7fff001feeae = t91;
    *(uint8_t*)0x7fff001feead = t92;
    *(uint8_t*)0x7fff001feeac = t93;
    *(uint8_t*)0x7fff001feeab = t94;
    *(uint8_t*)0x7fff001feeaa = t95;
    *(uint8_t*)0x7fff001feea9 = t96;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t97;
    *(uint8_t*)0x7fff001fef1e = t98;
    *(uint8_t*)0x7fff001fef1d = t99;
    *(uint8_t*)0x7fff001fef1c = t100;
    *(uint8_t*)0x7fff001fef1b = t101;
    *(uint8_t*)0x7fff001fef1a = t102;
    *(uint8_t*)0x7fff001fef19 = t103;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t104;
    *(uint8_t*)0x7fff001fef5e = t105;
    *(uint8_t*)0x7fff001fef5d = t106;
    *(uint8_t*)0x7fff001fef5c = t107;
    *(uint8_t*)0x7fff001fef5b = t108;
    *(uint8_t*)0x7fff001fef5a = t109;
    *(uint8_t*)0x7fff001fef59 = t110;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t111;
    *(uint8_t*)0x7fff001fef76 = t112;
    *(uint8_t*)0x7fff001fef75 = t113;
    *(uint8_t*)0x7fff001fef74 = t114;
    *(uint8_t*)0x7fff001fef73 = t115;
    *(uint8_t*)0x7fff001fef72 = t116;
    *(uint8_t*)0x7fff001fef71 = t117;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t118;
    *(uint8_t*)0x7fff001fefa6 = t119;
    *(uint8_t*)0x7fff001fefa5 = t120;
    *(uint8_t*)0x7fff001fefa4 = t121;
    *(uint8_t*)0x7fff001fefa3 = t122;
    *(uint8_t*)0x7fff001fefa2 = t123;
    *(uint8_t*)0x7fff001fefa1 = t124;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t125;
    *(uint8_t*)0x7fff001fefae = t126;
    *(uint8_t*)0x7fff001fefad = t127;
    *(uint8_t*)0x7fff001fefac = t128;
    *(uint8_t*)0x7fff001fefab = t129;
    *(uint8_t*)0x7fff001fefaa = t130;
    *(uint8_t*)0x7fff001fefa9 = t131;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t55;
    *(uint8_t*)0x7fff001fee26 = t56;
    *(uint8_t*)0x7fff001fee25 = t57;
    *(uint8_t*)0x7fff001fee24 = t58;
    *(uint8_t*)0x7fff001fee23 = t59;
    *(uint8_t*)0x7fff001fee22 = t60;
    *(uint8_t*)0x7fff001fee21 = t61;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221c91c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x182272bab: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x182272bbc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822a7949: push rbp
    *(uint8_t*)0x7fff001fee37 = t111;
    *(uint8_t*)0x7fff001fee36 = t112;
    *(uint8_t*)0x7fff001fee35 = t113;
    *(uint8_t*)0x7fff001fee34 = t114;
    *(uint8_t*)0x7fff001fee33 = t115;
    *(uint8_t*)0x7fff001fee32 = t116;
    *(uint8_t*)0x7fff001fee31 = t117;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822a7961: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x7f;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x1f;
    *(uint8_t*)0x7fff001fec59 = 0xf0;
    *(uint64_t*)0x7fff001fec58 = v2794;

    // 0x1822a797a: mov qword ptr [rbp - 0x1e0], r9
    *(uint8_t*)0x7fff001fec57 = t132;
    *(uint8_t*)0x7fff001fec56 = t133;
    *(uint8_t*)0x7fff001fec55 = t134;
    *(uint8_t*)0x7fff001fec54 = t135;
    *(uint8_t*)0x7fff001fec53 = t136;
    *(uint8_t*)0x7fff001fec52 = t137;
    *(uint8_t*)0x7fff001fec51 = t138;
    *(uint64_t*)0x7fff001fec50 = v2792;

    // 0x1822a798d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xeacb9350d944a16a;

    // 0x1822a7993: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2847;

    // 0x1822a79a4: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x6a0ffd3b3bf60312;

    // 0x1822a79b7: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x6a0ffd3b3bf60311;

    // 0x1822a79be: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v2896;

    // 0x1822a79d5: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2924;

    // 0x1822a79e6: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0xfb;
    *(uint8_t*)0x7fff001fec4e = 0xdf;
    *(uint8_t*)0x7fff001fec4d = 0x41;
    *(uint8_t*)0x7fff001fec4c = 0x8f;
    *(uint8_t*)0x7fff001fec4b = 0x35;
    *(uint8_t*)0x7fff001fec4a = 0x19;
    *(uint8_t*)0x7fff001fec49 = 0x93;
    *(uint64_t*)0x7fff001fec48 = v2945;

    // 0x1822a79f0: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2963;

    // 0x1822a79ff: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t139;
    *(uint8_t*)0x7fff001fee0e = t140;
    *(uint8_t*)0x7fff001fee0d = t141;
    *(uint8_t*)0x7fff001fee0c = t142;
    *(uint8_t*)0x7fff001fee0b = t143;
    *(uint8_t*)0x7fff001fee0a = t144;
    *(uint8_t*)0x7fff001fee09 = t145;
    *(uint64_t*)0x7fff001fee08 = v2984;

    // 0x1822a7a03: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v2673;

    // 0x1822a7a0e: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xf9;
    *(uint8_t*)0x7fff001fed7e = 0x68;
    *(uint8_t*)0x7fff001fed7d = 0x7a;
    *(uint8_t*)0x7fff001fed7c = 0x26;
    *(uint8_t*)0x7fff001fed7b = 0xcf;
    *(uint8_t*)0x7fff001fed7a = 0xd0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3014;

    // 0x1822a7a1f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3029;

    // 0x1822a7a28: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t146;
    *(uint8_t*)0x7fff001fee06 = t147;
    *(uint8_t*)0x7fff001fee05 = t148;
    *(uint8_t*)0x7fff001fee04 = t149;
    *(uint8_t*)0x7fff001fee03 = t150;
    *(uint8_t*)0x7fff001fee02 = t151;
    *(uint8_t*)0x7fff001fee01 = t152;
    *(uint64_t*)0x7fff001fee00 = v3042;

    // 0x1822a7a31: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t153;
    *(uint8_t*)0x7fff001fed96 = t154;
    *(uint8_t*)0x7fff001fed95 = t155;
    *(uint8_t*)0x7fff001fed94 = t156;
    *(uint8_t*)0x7fff001fed93 = t157;
    *(uint8_t*)0x7fff001fed92 = t158;
    *(uint8_t*)0x7fff001fed91 = t159;
    *(uint64_t*)0x7fff001fed90 = v3055;

    // 0x1822a7a42: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t160;
    *(uint8_t*)0x7fff001fed8e = t161;
    *(uint8_t*)0x7fff001fed8d = t162;
    *(uint8_t*)0x7fff001fed8c = t163;
    *(uint8_t*)0x7fff001fed8b = t164;
    *(uint8_t*)0x7fff001fed8a = t165;
    *(uint8_t*)0x7fff001fed89 = t166;
    *(uint64_t*)0x7fff001fed88 = v3070;

    // 0x1822a7a51: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t167;
    *(uint8_t*)0x7fff001fedb6 = t168;
    *(uint8_t*)0x7fff001fedb5 = t169;
    *(uint8_t*)0x7fff001fedb4 = t170;
    *(uint8_t*)0x7fff001fedb3 = t171;
    *(uint8_t*)0x7fff001fedb2 = t172;
    *(uint8_t*)0x7fff001fedb1 = t173;
    *(uint64_t*)0x7fff001fedb0 = v3083;

    // 0x1822a7a5d: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t174;
    *(uint8_t*)0x7fff001fed86 = t175;
    *(uint8_t*)0x7fff001fed85 = t176;
    *(uint8_t*)0x7fff001fed84 = t177;
    *(uint8_t*)0x7fff001fed83 = t178;
    *(uint8_t*)0x7fff001fed82 = t179;
    *(uint8_t*)0x7fff001fed81 = t180;
    *(uint64_t*)0x7fff001fed80 = v3096;

    // 0x1822a7a6c: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t181;
    *(uint8_t*)0x7fff001fedce = t182;
    *(uint8_t*)0x7fff001fedcd = t183;
    *(uint8_t*)0x7fff001fedcc = t184;
    *(uint8_t*)0x7fff001fedcb = t185;
    *(uint8_t*)0x7fff001fedca = t186;
    *(uint8_t*)0x7fff001fedc9 = t187;
    *(uint64_t*)0x7fff001fedc8 = v3109;

    // 0x1822a7aa3: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1822a7ab8: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822a7b05: mov qword ptr [r8 + r10], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x34;
    *(uint64_t*)0x18 = v3270;

    // 0x1822a7b26: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = t188;
    *(uint8_t*)0x7fff001fec7e = t189;
    *(uint8_t*)0x7fff001fec7d = t190;
    *(uint8_t*)0x7fff001fec7c = t191;
    *(uint8_t*)0x7fff001fec7b = t192;
    *(uint8_t*)0x7fff001fec7a = t193;
    *(uint8_t*)0x7fff001fec79 = t194;
    *(uint64_t*)0x7fff001fec78 = v3027;

    // 0x1822a7b34: mov qword ptr [r8 + rdx], r9
    *(uint8_t*)0x7 = 0xb0;
    *(uint8_t*)0x6 = 0x7c;
    *(uint8_t*)0x5 = 0x3b;
    *(uint8_t*)0x4 = 0x37;
    *(uint8_t*)0x3 = 0xb2;
    *(uint8_t*)0x2 = 0x4c;
    *(uint8_t*)0x1 = 0x9e;
    *(uint64_t*)0x0 = v3316;

    // 0x1822a7b6f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3411;

    // 0x1822a7b8a: mov qword ptr [r9 + r10], r8
    *(uint8_t*)0x1821d3507 = 0x0;
    *(uint8_t*)0x1821d3506 = 0x0;
    *(uint8_t*)0x1821d3505 = 0x0;
    *(uint8_t*)0x1821d3504 = 0x0;
    *(uint8_t*)0x1821d3503 = 0x49;
    *(uint8_t*)0x1821d3502 = 0x28;
    *(uint8_t*)0x1821d3501 = 0xe;
    *(uint64_t*)0x1821d3500 = v3431;

    // 0x1822a7bf3: cmp rbx, r9
    *(bytes<0>*)<sym> = 0xce5c12a80e1c97f2;

    // 0x1822a7c1c: mov qword ptr [rbp - 0x1b0], r15
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint8_t*)0x7fff001fec83 = 0x7f;
    *(uint8_t*)0x7fff001fec82 = 0xff;
    *(uint8_t*)0x7fff001fec81 = 0xbd;
    *(uint64_t*)0x7fff001fec80 = v3124;

    // 0x1822a7c2d: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3552;

    // 0x1822a7c54: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0xff;
    *(uint8_t*)0x7fff001fec6e = 0xff;
    *(uint8_t*)0x7fff001fec6d = 0xff;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0x7e;
    *(uint8_t*)0x7fff001fec6a = 0x29;
    *(uint8_t*)0x7fff001fec69 = 0xf4;
    *(uint64_t*)0x7fff001fec68 = v3662;

    // 0x1822a7c68: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x81;
    *(uint8_t*)0x7fff001fec72 = 0xd6;
    *(uint8_t*)0x7fff001fec71 = 0xb;
    *(uint64_t*)0x7fff001fec70 = v3683;

    // 0x1822a7c83: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x1821d350f = 0x0;
    *(uint8_t*)0x1821d350e = 0x0;
    *(uint8_t*)0x1821d350d = 0x0;
    *(uint8_t*)0x1821d350c = 0x0;
    *(uint8_t*)0x1821d350b = 0x81;
    *(uint8_t*)0x1821d350a = 0xd6;
    *(uint8_t*)0x1821d3509 = 0xb;
    *(uint64_t*)0x1821d3508 = v3708;

    // 0x1822a7cc0: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3778;

    // 0x1822a7d0a: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3869;

    // 0x1822a7e11: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x67;
    *(uint8_t*)0x7fff001fec96 = 0x70;
    *(uint8_t*)0x7fff001fec95 = 0xc8;
    *(uint8_t*)0x7fff001fec94 = 0x58;
    *(uint8_t*)0x7fff001fec93 = 0x15;
    *(uint8_t*)0x7fff001fec92 = 0x76;
    *(uint8_t*)0x7fff001fec91 = 0xed;
    *(uint64_t*)0x7fff001fec90 = v4154;

    // 0x1822a7e1b: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v4173;

    // 0x1822a7e22: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0xe8;
    *(uint8_t*)0x7fff001fec8e = 0xbd;
    *(uint8_t*)0x7fff001fec8d = 0x5b;
    *(uint8_t*)0x7fff001fec8c = 0xd;
    *(uint8_t*)0x7fff001fec8b = 0x66;
    *(uint8_t*)0x7fff001fec8a = 0xd5;
    *(uint8_t*)0x7fff001fec89 = 0x81;
    *(uint64_t*)0x7fff001fec88 = v4192;

    // 0x1822a7e79: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8f6991768cb26c57;

    // 0x1822a7e87: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4308;

    // 0x1822a7f3c: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4519;

    // 0x1822a7f97: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x46343e955a9464a8;

    // 0x1822a7fa8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4641;

    // 0x1822a8100: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5041;

    // 0x1822a8149: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5120;

    // 0x1822a815a: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v5031;

    // 0x1822a8161: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v5058;

    // 0x1822a823e: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5428;

    // 0x1822a828b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7a7eabb004efde12;

    // 0x1822a829f: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5535;

    // 0x1822a82b3: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x9a;
    *(uint8_t*)0x7fff001fecb6 = 0x94;
    *(uint8_t*)0x7fff001fecb5 = 0xd0;
    *(uint8_t*)0x7fff001fecb4 = 0xf7;
    *(uint8_t*)0x7fff001fecb3 = 0x53;
    *(uint8_t*)0x7fff001fecb2 = 0x91;
    *(uint8_t*)0x7fff001fecb1 = 0xcd;
    *(uint64_t*)0x7fff001fecb0 = v5557;

    // 0x1822a82ba: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xab;
    *(uint8_t*)0x7fff001fed16 = 0xca;
    *(uint8_t*)0x7fff001fed15 = 0xcd;
    *(uint8_t*)0x7fff001fed14 = 0xd7;
    *(uint8_t*)0x7fff001fed13 = 0xe3;
    *(uint8_t*)0x7fff001fed12 = 0xf;
    *(uint8_t*)0x7fff001fed11 = 0x61;
    *(uint64_t*)0x7fff001fed10 = v5397;

    // 0x1822a82dd: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x67;
    *(uint8_t*)0x7fff001feda6 = 0x85;
    *(uint8_t*)0x7fff001feda5 = 0xc7;
    *(uint8_t*)0x7fff001feda4 = 0xa7;
    *(uint8_t*)0x7fff001feda3 = 0xd8;
    *(uint8_t*)0x7fff001feda2 = 0x86;
    *(uint8_t*)0x7fff001feda1 = 0x72;
    *(uint64_t*)0x7fff001feda0 = v5608;

    // 0x1822a8321: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x64;
    *(uint8_t*)0x7fff001fecc6 = 0x81;
    *(uint8_t*)0x7fff001fecc5 = 0xb2;
    *(uint8_t*)0x7fff001fecc4 = 0x41;
    *(uint8_t*)0x7fff001fecc3 = 0x8c;
    *(uint8_t*)0x7fff001fecc2 = 0xf9;
    *(uint8_t*)0x7fff001fecc1 = 0xc2;
    *(uint64_t*)0x7fff001fecc0 = v5684;

    // 0x1822a8361: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x50;
    *(uint8_t*)0x7fff001fedee = 0x28;
    *(uint8_t*)0x7fff001feded = 0x2a;
    *(uint8_t*)0x7fff001fedec = 0xca;
    *(uint8_t*)0x7fff001fedeb = 0x7a;
    *(uint8_t*)0x7fff001fedea = 0x42;
    *(uint8_t*)0x7fff001fede9 = 0x10;
    *(uint64_t*)0x7fff001fede8 = v5774;

    // 0x1822a8372: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x3b;
    *(uint8_t*)0x7fff001fed1e = 0xec;
    *(uint8_t*)0x7fff001fed1d = 0x6e;
    *(uint8_t*)0x7fff001fed1c = 0xea;
    *(uint8_t*)0x7fff001fed1b = 0x36;
    *(uint8_t*)0x7fff001fed1a = 0xe2;
    *(uint8_t*)0x7fff001fed19 = 0x37;
    *(uint64_t*)0x7fff001fed18 = v5795;

    // 0x1822a8380: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xc4;
    *(uint8_t*)0x7fff001fedde = 0x13;
    *(uint8_t*)0x7fff001feddd = 0x11;
    *(uint8_t*)0x7fff001feddc = 0x16;
    *(uint8_t*)0x7fff001feddb = 0xc8;
    *(uint8_t*)0x7fff001fedda = 0xfd;
    *(uint8_t*)0x7fff001fedd9 = 0xd8;
    *(uint64_t*)0x7fff001fedd8 = v5815;

    // 0x1822a83a5: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5844;

    // 0x1822a83b6: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5869;

    // 0x1822a83c9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x67;
    *(uint8_t*)0x7fff001fedae = 0x77;
    *(uint8_t*)0x7fff001fedad = 0x17;
    *(uint8_t*)0x7fff001fedac = 0x9a;
    *(uint8_t*)0x7fff001fedab = 0x12;
    *(uint8_t*)0x7fff001fedaa = 0x49;
    *(uint8_t*)0x7fff001feda9 = 0xb1;
    *(uint64_t*)0x7fff001feda8 = v5892;

    // 0x1822a83d6: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t195;
    *(uint8_t*)0x7fff001fee2e = t196;
    *(uint8_t*)0x7fff001fee2d = t197;
    *(uint8_t*)0x7fff001fee2c = t198;
    *(uint8_t*)0x7fff001fee2b = t199;
    *(uint8_t*)0x7fff001fee2a = t200;
    *(uint8_t*)0x7fff001fee29 = t201;
    *(uint64_t*)0x7fff001fee28 = v5915;

    // 0x1822a83f7: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5948;

    // 0x1822a8409: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x67;
    *(uint8_t*)0x7fff001fedc6 = 0x70;
    *(uint8_t*)0x7fff001fedc5 = 0xc8;
    *(uint8_t*)0x7fff001fedc4 = 0x58;
    *(uint8_t*)0x7fff001fedc3 = 0x15;
    *(uint8_t*)0x7fff001fedc2 = 0x76;
    *(uint8_t*)0x7fff001fedc1 = 0xed;
    *(uint64_t*)0x7fff001fedc0 = v5973;

    // 0x1822a8411: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x67;
    *(uint8_t*)0x7fff001fecce = 0x70;
    *(uint8_t*)0x7fff001feccd = 0xc8;
    *(uint8_t*)0x7fff001feccc = 0x58;
    *(uint8_t*)0x7fff001feccb = 0x15;
    *(uint8_t*)0x7fff001fecca = 0x76;
    *(uint8_t*)0x7fff001fecc9 = 0xed;
    *(uint64_t*)0x7fff001fecc8 = v5988;

    // 0x1822a842a: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6013;

    // 0x1822a844d: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6060;

    // 0x1822a845a: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t202;
    *(uint8_t*)0x7fff001fee1e = t203;
    *(uint8_t*)0x7fff001fee1d = t204;
    *(uint8_t*)0x7fff001fee1c = t205;
    *(uint8_t*)0x7fff001fee1b = t206;
    *(uint8_t*)0x7fff001fee1a = t207;
    *(uint8_t*)0x7fff001fee19 = t208;
    *(uint64_t*)0x7fff001fee18 = v6083;

    // 0x1822a8461: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t209;
    *(uint8_t*)0x7fff001fee0e = t210;
    *(uint8_t*)0x7fff001fee0d = t211;
    *(uint8_t*)0x7fff001fee0c = t212;
    *(uint8_t*)0x7fff001fee0b = t213;
    *(uint8_t*)0x7fff001fee0a = t214;
    *(uint8_t*)0x7fff001fee09 = t215;
    *(uint64_t*)0x7fff001fee08 = v6102;

    // 0x1822a846d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6123;

    // 0x1822a848f: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x67;
    *(uint8_t*)0x7fff001fecd6 = 0x85;
    *(uint8_t*)0x7fff001fecd5 = 0xc7;
    *(uint8_t*)0x7fff001fecd4 = 0xa8;
    *(uint8_t*)0x7fff001fecd3 = 0x21;
    *(uint8_t*)0x7fff001fecd2 = 0xae;
    *(uint8_t*)0x7fff001fecd1 = 0x81;
    *(uint64_t*)0x7fff001fecd0 = v6162;

    // 0x1822a8496: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x67;
    *(uint8_t*)0x7fff001fecf6 = 0x85;
    *(uint8_t*)0x7fff001fecf5 = 0xc7;
    *(uint8_t*)0x7fff001fecf4 = 0xa8;
    *(uint8_t*)0x7fff001fecf3 = 0x21;
    *(uint8_t*)0x7fff001fecf2 = 0xae;
    *(uint8_t*)0x7fff001fecf1 = 0x81;
    *(uint64_t*)0x7fff001fecf0 = v6158;

    // 0x1822a84a8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6196;

    // 0x1822a84bd: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6237;

    // 0x1822a84d0: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v6270;

    // 0x1822a8513: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t216;
    *(uint8_t*)0x7fff001fedb6 = t217;
    *(uint8_t*)0x7fff001fedb5 = t218;
    *(uint8_t*)0x7fff001fedb4 = t219;
    *(uint8_t*)0x7fff001fedb3 = t220;
    *(uint8_t*)0x7fff001fedb2 = t221;
    *(uint8_t*)0x7fff001fedb1 = t222;
    *(uint64_t*)0x7fff001fedb0 = v6325;

    // 0x1822a8525: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t223;
    *(uint8_t*)0x7fff001fedbe = t224;
    *(uint8_t*)0x7fff001fedbd = t225;
    *(uint8_t*)0x7fff001fedbc = t226;
    *(uint8_t*)0x7fff001fedbb = t227;
    *(uint8_t*)0x7fff001fedba = t228;
    *(uint8_t*)0x7fff001fedb9 = t229;
    *(uint64_t*)0x7fff001fedb8 = v6356;

    // 0x1822a8536: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6389;

    // 0x1822a8547: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t230;
    *(uint8_t*)0x7fff001fee06 = t231;
    *(uint8_t*)0x7fff001fee05 = t232;
    *(uint8_t*)0x7fff001fee04 = t233;
    *(uint8_t*)0x7fff001fee03 = t234;
    *(uint8_t*)0x7fff001fee02 = t235;
    *(uint8_t*)0x7fff001fee01 = t236;
    *(uint64_t*)0x7fff001fee00 = v6422;

    // 0x1822a8552: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6443;

    // 0x1822a8580: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x67;
    *(uint8_t*)0x7fff001fed5e = 0x77;
    *(uint8_t*)0x7fff001fed5d = 0x17;
    *(uint8_t*)0x7fff001fed5c = 0x9a;
    *(uint8_t*)0x7fff001fed5b = 0x12;
    *(uint8_t*)0x7fff001fed5a = 0x49;
    *(uint8_t*)0x7fff001fed59 = 0xb1;
    *(uint64_t*)0x7fff001fed58 = v6486;

    // 0x1822a8596: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6511;

    // 0x1822a85a0: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xa3;
    *(uint8_t*)0x7fff001fed6e = 0x63;
    *(uint8_t*)0x7fff001fed6d = 0xa6;
    *(uint8_t*)0x7fff001fed6c = 0x83;
    *(uint8_t*)0x7fff001fed6b = 0x49;
    *(uint8_t*)0x7fff001fed6a = 0x4b;
    *(uint8_t*)0x7fff001fed69 = 0xd4;
    *(uint64_t*)0x7fff001fed68 = v6526;

    // 0x1822a85b5: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6563;

    // 0x1822a85ca: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6596;

    // 0x1822a85da: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6621;

    // 0x1822a85e9: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6646;

    // 0x1822a85f5: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6669;

    // 0x1822a8607: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6694;

    // 0x1822a8616: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6715;

    // 0x1822a8628: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6738;

    // 0x1822a863d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x7f;
    *(uint8_t*)0x7fff001fedce = 0x42;
    *(uint8_t*)0x7fff001fedcd = 0xc6;
    *(uint8_t*)0x7fff001fedcc = 0x33;
    *(uint8_t*)0x7fff001fedcb = 0x98;
    *(uint8_t*)0x7fff001fedca = 0xce;
    *(uint8_t*)0x7fff001fedc9 = 0x4f;
    *(uint64_t*)0x7fff001fedc8 = v6763;

    // 0x1822a8658: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6798;

    // 0x1822a8676: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6833;

    // 0x1822a8694: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6868;

    // 0x1822a86af: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6901;

    // 0x1822a873b: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = 0x50;
    *(uint8_t*)0x7fff001fee46 = 0x28;
    *(uint8_t*)0x7fff001fee45 = 0x2a;
    *(uint8_t*)0x7fff001fee44 = 0xca;
    *(uint8_t*)0x7fff001fee43 = 0x7a;
    *(uint8_t*)0x7fff001fee42 = 0x42;
    *(uint8_t*)0x7fff001fee41 = 0x10;
    *(uint64_t*)0x7fff001fee40 = v7051;

    // 0x1822a873e: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t237;
    *(uint8_t*)0x7fff001fee4e = t238;
    *(uint8_t*)0x7fff001fee4d = t239;
    *(uint8_t*)0x7fff001fee4c = t240;
    *(uint8_t*)0x7fff001fee4b = t241;
    *(uint8_t*)0x7fff001fee4a = t242;
    *(uint8_t*)0x7fff001fee49 = t243;
    *(uint64_t*)0x7fff001fee48 = v7043;

    // 0x1822a87b6: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v7209;

    // 0x1822a8802: mov qword ptr [r15 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t244;
    *(uint8_t*)0x7fff001fee96 = t245;
    *(uint8_t*)0x7fff001fee95 = t246;
    *(uint8_t*)0x7fff001fee94 = t247;
    *(uint8_t*)0x7fff001fee93 = t248;
    *(uint8_t*)0x7fff001fee92 = t249;
    *(uint8_t*)0x7fff001fee91 = t250;
    *(uint64_t*)0x7fff001fee90 = v7290;

    // 0x1822a885f: mov qword ptr [r15 + 0x68], rsi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v7423;

    // 0x1822a88c6: mov qword ptr [r15 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x49;
    *(uint8_t*)0x7fff001fefa2 = 0x28;
    *(uint8_t*)0x7fff001fefa1 = 0xe;
    *(uint64_t*)0x7fff001fefa0 = v7556;

    // 0x1822a890a: mov qword ptr [r15 + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = t251;
    *(uint8_t*)0x7fff001fefae = t252;
    *(uint8_t*)0x7fff001fefad = t253;
    *(uint8_t*)0x7fff001fefac = t254;
    *(uint8_t*)0x7fff001fefab = t255;
    *(uint8_t*)0x7fff001fefaa = t256;
    *(uint8_t*)0x7fff001fefa9 = t257;
    *(uint64_t*)0x7fff001fefa8 = v7667;

    // 0x1822a892e: mov qword ptr [r15 + 0x188], rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x81;
    *(uint8_t*)0x7fff001fefca = 0xd6;
    *(uint8_t*)0x7fff001fefc9 = 0xb;
    *(uint64_t*)0x7fff001fefc8 = v7711;

    // 0x1822a8971: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x20;
    *(uint8_t*)0x7fff001fefde = 0x47;
    *(uint8_t*)0x7fff001fefdd = 0xf5;
    *(uint8_t*)0x7fff001fefdc = 0xe8;
    *(uint8_t*)0x7fff001fefdb = 0x54;
    *(uint8_t*)0x7fff001fefda = 0xe9;
    *(uint8_t*)0x7fff001fefd9 = 0x3c;
    *(uint64_t*)0x7fff001fefd8 = v7776;

    // 0x18221f3ca: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x18221f3cf;

    // 0x18221f3d7: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x18221f3dc;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t258;
    *(uint8_t*)0x7fff001feff6 = t259;
    *(uint8_t*)0x7fff001feff5 = t260;
    *(uint8_t*)0x7fff001feff4 = t261;
    *(uint8_t*)0x7fff001feff3 = t262;
    *(uint8_t*)0x7fff001feff2 = t263;
    *(uint8_t*)0x7fff001feff1 = t264;
    *(uint64_t*)0x7fff001feff0 = v7965;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t265;
    *(uint8_t*)0x7fff001fefee = t266;
    *(uint8_t*)0x7fff001fefed = t267;
    *(uint8_t*)0x7fff001fefec = t268;
    *(uint8_t*)0x7fff001fefeb = t269;
    *(uint8_t*)0x7fff001fefea = t270;
    *(uint8_t*)0x7fff001fefe9 = t271;
    *(uint64_t*)0x7fff001fefe8 = v7955;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t272;
    *(uint8_t*)0x7fff001fefe6 = t273;
    *(uint8_t*)0x7fff001fefe5 = t274;
    *(uint8_t*)0x7fff001fefe4 = t275;
    *(uint8_t*)0x7fff001fefe3 = t276;
    *(uint8_t*)0x7fff001fefe2 = t277;
    *(uint8_t*)0x7fff001fefe1 = t278;
    *(uint64_t*)0x7fff001fefe0 = v7921;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7977;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t279;
```
