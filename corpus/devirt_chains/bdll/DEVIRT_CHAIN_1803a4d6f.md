# Devirtualized pseudocode — chain bdll_1803a4d6f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a4d6f` |
| seed | `0xdf6891d1572becb7` |
| insns_emulated | `1019` |
| expected_insns | `927` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 917 |
| raw mem_writes | 1032 |
| stmts after lifting | 1949 |
| constant-only writes before fold | 1249 |
| constant-only writes after fold  | 1249 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 598 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xa09a259feea742a6
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2826 - v2818)
    t2 = (v3510 - v3027)
    t3 = (v2824 - v4112)
    t4 = (v4114 - v4128)
    t5 = (v4143 + v4135)
    t6 = (v4128 + v4112)
    t7 = (v4770 ^ v4766)
    t8 = (v4772 * v4766)
    t9 = (v4783 >> 0x3c)
   t10 = (v4792 >> 0x20)
   t11 = (v4794 >> (zext<64>(extract<7:0>(v4785)) & 0x3f))
   t12 = (v4801 ^ v4779)
   t13 = (v4808 * v4766)
   t14 = (v4821 ^ v4819)
   t15 = (v4825 * v4819)
   t16 = (v4836 >> 0x3c)
   t17 = (v4845 >> 0x20)
   t18 = (v4847 >> (zext<64>(extract<7:0>(v4838)) & 0x3f))
   t19 = (v4854 ^ v4832)
   t20 = (v4861 * v4819)
   t21 = (v4815 ^ v4868)
   t22 = (v4879 ^ v4872)
   t23 = (v4903 ^ v4901)
   t24 = (v4905 * v4901)
   t25 = (v4916 >> 0x3c)
   t26 = (v4925 >> 0x20)
   t27 = (v4927 >> (zext<64>(extract<7:0>(v4918)) & 0x3f))
   t28 = (v4934 ^ v4912)
   t29 = (v4941 * v4901)
   t30 = (v4948 ^ v4868)
   t31 = (v4959 ^ v4952)
   t32 = (v5039 | v4961)
   t33 = concat(extract<63:8>(v5041), ((v5046 == 1) ? 0x1 : 0x0))
   t34 = (v5052 ^ v5050)
   t35 = (v5054 * v5050)
   t36 = (v5065 >> 0x3c)
   t37 = (v5074 >> 0x20)
   t38 = (v5076 >> (zext<64>(extract<7:0>(v5067)) & 0x3f))
   t39 = (v5083 ^ v5061)
   t40 = (v5090 * v5050)
   t41 = (v5097 ^ v4868)
   t42 = (v5115 ^ v5108)
   t43 = concat(0x0, ((v5122 == 1) ? 0x1 : 0x0))
   t44 = (v5163 ^ v5161)
   t45 = (v5165 * v5161)
   t46 = (v5176 >> 0x3c)
   t47 = (v5185 >> 0x20)
   t48 = (v5187 >> (zext<64>(extract<7:0>(v5178)) & 0x3f))
   t49 = (v5194 ^ v5172)
   t50 = (v5201 * v5161)
   t51 = (v5208 ^ v4868)
   t52 = (v5235 + v5227)
   t53 = (v6378 | v4961)
   t54 = (v6387 - v6389)
   t55 = (v6380 | v4881)
   t56 = concat(0x0, ((v6433 == 0) ? 0x1 : 0x0))
   t57 = concat(0x0, (((v6433 == 0) ? 0x1 : 0x0) | 0x1))
   t58 = zext<?>(v6486)
   t59 = zext<?>(v6489)
   t60 = (v6572 - v6574)
   t61 = (v6576 + v6592)
   t62 = (v6664 + v6592)
   t63 = (v6793 - v6795)
   t64 = (v7555 * v7553)
   t65 = (v7561 >> 0x20)
   t66 = (v7570 >> 0x3c)
   t67 = (v7563 >> (zext<64>(extract<7:0>(v7572)) & 0x3f))
   t68 = (v7579 ^ v7557)
   t69 = (v7586 * v7553)
   t70 = (v7593 ^ v7551)
   t71 = (v7604 * v7597)
   t72 = (v7610 ^ v7606)
   t73 = (v7597 * v7627)
   t74 = (v7633 ^ v7629)
   t75 = (v7652 * v7549)
   t76 = extract<127:64>((zext<?>(v7652) * 0x9f337426))
   t77 = extract<63:0>(bvudiv(concat(v7655, v7654), 0x0))
   t78 = extract<63:0>(bvurem(concat(v7655, v7654), 0x0))
   t79 = extract<63:56>(v2059)
   t80 = extract<55:48>(v2059)
   t81 = extract<47:40>(v2059)
   t82 = extract<39:32>(v2059)
   t83 = extract<31:24>(v2059)
   t84 = extract<23:16>(v2059)
   t85 = extract<15:8>(v2059)
   t86 = extract<63:56>(v2050)
   t87 = extract<55:48>(v2050)
   t88 = extract<47:40>(v2050)
   t89 = extract<39:32>(v2050)
   t90 = extract<31:24>(v2050)
   t91 = extract<23:16>(v2050)
   t92 = extract<15:8>(v2050)
   t93 = extract<63:56>(v2056)
   t94 = extract<55:48>(v2056)
   t95 = extract<47:40>(v2056)
   t96 = extract<39:32>(v2056)
   t97 = extract<31:24>(v2056)
   t98 = extract<23:16>(v2056)
   t99 = extract<15:8>(v2056)
  t100 = extract<63:56>(v2048)
  t101 = extract<55:48>(v2048)
  t102 = extract<47:40>(v2048)
  t103 = extract<39:32>(v2048)
  t104 = extract<31:24>(v2048)
  t105 = extract<23:16>(v2048)
  t106 = extract<15:8>(v2048)
  t107 = extract<63:56>(v2049)
  t108 = extract<55:48>(v2049)
  t109 = extract<47:40>(v2049)
  t110 = extract<39:32>(v2049)
  t111 = extract<31:24>(v2049)
  t112 = extract<23:16>(v2049)
  t113 = extract<15:8>(v2049)
  t114 = extract<63:56>(v2055)
  t115 = extract<55:48>(v2055)
  t116 = extract<47:40>(v2055)
  t117 = extract<39:32>(v2055)
  t118 = extract<31:24>(v2055)
  t119 = extract<23:16>(v2055)
  t120 = extract<15:8>(v2055)
  t121 = extract<63:56>(v2054)
  t122 = extract<55:48>(v2054)
  t123 = extract<47:40>(v2054)
  t124 = extract<39:32>(v2054)
  t125 = extract<31:24>(v2054)
  t126 = extract<23:16>(v2054)
  t127 = extract<15:8>(v2054)
  t128 = extract<63:56>(v2051)
  t129 = extract<55:48>(v2051)
  t130 = extract<47:40>(v2051)
  t131 = extract<39:32>(v2051)
  t132 = extract<31:24>(v2051)
  t133 = extract<23:16>(v2051)
  t134 = extract<15:8>(v2051)
  t135 = extract<63:56>(v2247)
  t136 = extract<55:48>(v2247)
  t137 = extract<47:40>(v2247)
  t138 = extract<39:32>(v2247)
  t139 = extract<31:24>(v2247)
  t140 = extract<23:16>(v2247)
  t141 = extract<15:8>(v2247)
  t142 = extract<63:56>(v2058)
  t143 = extract<55:48>(v2058)
  t144 = extract<47:40>(v2058)
  t145 = extract<39:32>(v2058)
  t146 = extract<31:24>(v2058)
  t147 = extract<23:16>(v2058)
  t148 = extract<15:8>(v2058)
  t149 = extract<63:56>(v2053)
  t150 = extract<55:48>(v2053)
  t151 = extract<47:40>(v2053)
  t152 = extract<39:32>(v2053)
  t153 = extract<31:24>(v2053)
  t154 = extract<23:16>(v2053)
  t155 = extract<15:8>(v2053)
  t156 = extract<63:56>(v2057)
  t157 = extract<55:48>(v2057)
  t158 = extract<47:40>(v2057)
  t159 = extract<39:32>(v2057)
  t160 = extract<31:24>(v2057)
  t161 = extract<23:16>(v2057)
  t162 = extract<15:8>(v2057)
  t163 = extract<63:56>(v2805)
  t164 = extract<55:48>(v2805)
  t165 = extract<47:40>(v2805)
  t166 = extract<39:32>(v2805)
  t167 = extract<31:24>(v2805)
  t168 = extract<23:16>(v2805)
  t169 = extract<15:8>(v2805)
  t170 = extract<63:56>(v3001)
  t171 = extract<55:48>(v3001)
  t172 = extract<47:40>(v3001)
  t173 = extract<39:32>(v3001)
  t174 = extract<31:24>(v3001)
  t175 = extract<23:16>(v3001)
  t176 = extract<15:8>(v3001)
  t177 = extract<63:56>(v3014)
  t178 = extract<55:48>(v3014)
  t179 = extract<47:40>(v3014)
  t180 = extract<39:32>(v3014)
  t181 = extract<31:24>(v3014)
  t182 = extract<23:16>(v3014)
  t183 = extract<15:8>(v3014)
  t184 = extract<63:56>(v3029)
  t185 = extract<55:48>(v3029)
  t186 = extract<47:40>(v3029)
  t187 = extract<39:32>(v3029)
  t188 = extract<31:24>(v3029)
  t189 = extract<23:16>(v3029)
  t190 = extract<15:8>(v3029)
  t191 = extract<63:56>(v3042)
  t192 = extract<55:48>(v3042)
  t193 = extract<47:40>(v3042)
  t194 = extract<39:32>(v3042)
  t195 = extract<31:24>(v3042)
  t196 = extract<23:16>(v3042)
  t197 = extract<15:8>(v3042)
  t198 = extract<63:56>(v3068)
  t199 = extract<55:48>(v3068)
  t200 = extract<47:40>(v3068)
  t201 = extract<39:32>(v3068)
  t202 = extract<31:24>(v3068)
  t203 = extract<23:16>(v3068)
  t204 = extract<15:8>(v3068)
  t205 = extract<63:56>(v3094)
  t206 = extract<55:48>(v3094)
  t207 = extract<47:40>(v3094)
  t208 = extract<39:32>(v3094)
  t209 = extract<31:24>(v3094)
  t210 = extract<23:16>(v3094)
  t211 = extract<15:8>(v3094)
  t212 = extract<63:56>(v4881)
  t213 = extract<55:48>(v4881)
  t214 = extract<47:40>(v4881)
  t215 = extract<39:32>(v4881)
  t216 = extract<31:24>(v4881)
  t217 = extract<23:16>(v4881)
  t218 = extract<15:8>(v4881)
  t219 = extract<63:56>(v4961)
  t220 = extract<55:48>(v4961)
  t221 = extract<47:40>(v4961)
  t222 = extract<39:32>(v4961)
  t223 = extract<31:24>(v4961)
  t224 = extract<23:16>(v4961)
  t225 = extract<15:8>(v4961)
  t226 = extract<63:56>(v5117)
  t227 = extract<55:48>(v5117)
  t228 = extract<47:40>(v5117)
  t229 = extract<39:32>(v5117)
  t230 = extract<31:24>(v5117)
  t231 = extract<23:16>(v5117)
  t232 = extract<15:8>(v5117)
  t233 = (((v6433 == 0) ? 0x1 : 0x0) | 0x1)
  t234 = zext<?>(v6485)
  t235 = (v6486 & 0xb1)
  t236 = extract<63:56>(v6551)
  t237 = extract<55:48>(v6551)
  t238 = extract<47:40>(v6551)
  t239 = extract<39:32>(v6551)
  t240 = extract<31:24>(v6551)
  t241 = extract<23:16>(v6551)
  t242 = extract<15:8>(v6551)
  t243 = extract<63:56>(v7477)
  t244 = extract<55:48>(v7477)
  t245 = extract<47:40>(v7477)
  t246 = extract<39:32>(v7477)
  t247 = extract<31:24>(v7477)
  t248 = extract<23:16>(v7477)
  t249 = extract<15:8>(v7477)
  t250 = extract<63:56>(v7435)
  t251 = extract<55:48>(v7435)
  t252 = extract<47:40>(v7435)
  t253 = extract<39:32>(v7435)
  t254 = extract<31:24>(v7435)
  t255 = extract<23:16>(v7435)
  t256 = extract<15:8>(v7435)
  t257 = extract<63:56>(v7469)
  t258 = extract<55:48>(v7469)
  t259 = extract<47:40>(v7469)
  t260 = extract<39:32>(v7469)
  t261 = extract<31:24>(v7469)
  t262 = extract<23:16>(v7469)
  t263 = extract<15:8>(v7469)
  t264 = (v7463 & v7612)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b767a9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181241b58: mov rbp, rsp
    rbp = v2770;

    // 0x181241b62: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181241b6a: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181241b76: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x181241b7e: mov rdi, r12
    rdi = v2673;

    // 0x181241b81: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x181241b90: mov r8, r14
    r8 = v2824;

    // 0x181241b93: sub r8, rax
    r8 = t1;

    // 0x181241bba: mov r10, rsi
    r10 = v2867;

    // 0x181241be4: mov r11, rdx
    r11 = v2913;

    // 0x181241bfb: mov rdx, r9
    rdx = v2934;

    // 0x181241c19: mov rcx, r11
    rcx = v2915;

    // 0x181241c1c: or r9, r10
    r9 = v2869;

    // 0x181241c23: mov r10, rdi
    r10 = v2820;

    // 0x181241c2a: mov r11, qword ptr [rdi + 0x50]
    r11 = v2234;

    // 0x181241c2e: mov rsi, qword ptr [rdi + 0x78]
    rsi = v2048;

    // 0x181241c39: mov rsi, qword ptr [rdi + 0x80]
    rsi = v2049;

    // 0x181241c47: mov rdi, qword ptr [rdi + 0xa0]
    rdi = v2055;

    // 0x181241c4e: mov rsi, qword ptr [r10 + 0xb8]
    rsi = v2054;

    // 0x181241c59: mov rsi, qword ptr [r10 + 0xc8]
    rsi = v2051;

    // 0x181241c75: mov rsi, qword ptr [r10 + 0x138]
    rsi = v2053;

    // 0x181241c83: mov rsi, qword ptr [r10 + 0x170]
    rsi = v2411;

    // 0x181241c8e: mov rsi, qword ptr [r10 + 0x178]
    rsi = v2057;

    // 0x181241ca8: mov r10, rax
    r10 = v3107;

    // 0x181241cbb: mov r15, r10
    r15 = v3144;

    // 0x181241cc2: or r8, r15
    r8 = v3111;

    // 0x181241cc5: mov r15, rax
    r15 = v3107;

    // 0x181241cf1: or r10, r13
    r10 = v3210;

    // 0x181241cfe: mov rbx, rax
    rbx = v3107;

    // 0x181241d0f: mov r8, r14
    r8 = v2824;

    // 0x181241d15: mov r13, r8
    r13 = v3264;

    // 0x181241d2a: or rax, r15
    rax = v3255;

    // 0x181241d30: add r10, r13
    r10 = v3224;

    // 0x181241d33: sub rax, r13
    rax = v3315;

    // 0x181241d36: sub r8, r13
    r8 = v3264;

    // 0x181241d39: mov rsi, rdx
    rsi = v2936;

    // 0x181241d40: add r10, rax
    r10 = v3323;

    // 0x181241d43: sub r8, rax
    r8 = v3339;

    // 0x181241d84: add rbx, r15
    rbx = v3415;

    // 0x181241d87: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2867;

    // 0x181241dce: add r8, r10
    r8 = v3490;

    // 0x181241dd1: mov rax, r14
    rax = v2824;

    // 0x181241dd4: sub rax, rdi
    rax = t2;

    // 0x181241dec: mov r8, r14
    r8 = v2824;

    // 0x181241df2: mov rax, r8
    rax = v3546;

    // 0x181241e05: mov rax, r10
    rax = v3566;

    // 0x181241e1c: sub rbx, rax
    rbx = v3589;

    // 0x181241e2c: sub r10, rax
    r10 = v3566;

    // 0x181241e32: add rdi, rax
    rdi = v3623;

    // 0x181241e39: sub r10, r15
    r10 = v3615;

    // 0x181241e3c: add rdi, r15
    rdi = v3631;

    // 0x181241e43: add rdi, r10
    rdi = v3651;

    // 0x181241e7e: mov rax, r10
    rax = v3710;

    // 0x181241e99: add rax, r10
    rax = v3737;

    // 0x181241ed8: add rdi, rax
    rdi = v3779;

    // 0x181241f0c: sub rax, r10
    rax = v3865;

    // 0x181241f26: add rdi, r10
    rdi = v3891;

    // 0x181241f2d: add rdi, rbx
    rdi = v3910;

    // 0x181241f3d: mov rax, qword ptr [rbp - 0x28]
    rax = v3081;

    // 0x181241f44: mov r13, r10
    r13 = v3932;

    // 0x181241f54: mov r10, rbx
    r10 = v3953;

    // 0x181241f57: mov r15, rbx
    r15 = v3953;

    // 0x181241f79: sub rax, r10
    rax = v3989;

    // 0x181241f8d: mov rax, r15
    rax = v3963;

    // 0x181241f90: sub rax, r10
    rax = v4030;

    // 0x181241f93: sub rax, rbx
    rax = v4032;

    // 0x181241faa: add r10, r15
    r10 = v4050;

    // 0x181241fad: add r10, rbx
    r10 = v4069;

    // 0x181241fb0: mov r15, rdx
    r15 = v3435;

    // 0x181241fb7: add r10, rax
    r10 = v4077;

    // 0x181241fc8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3094;

    // 0x181241fcc: sub r14, rdx
    r14 = t3;

    // 0x181241fe0: sub r14, rdi
    r14 = t4;

    // 0x181241fed: add r10, r14
    r10 = t5;

    // 0x181241ff0: mov rax, r10
    rax = v4145;

    // 0x181241ff7: mov r14, rcx
    r14 = v2973;

    // 0x18124200a: sub rcx, rax
    rcx = v4170;

    // 0x18124201a: mov rcx, qword ptr [r9 + rdx]
    rcx = v3502;

    // 0x181242025: add rdi, rdx
    rdi = t6;

    // 0x181242028: sub r10, rax
    r10 = v4145;

    // 0x18124202b: add rdi, rax
    rdi = v4209;

    // 0x181242032: sub r10, rbx
    r10 = v4217;

    // 0x181242035: add rdi, rbx
    rdi = v4225;

    // 0x18124203c: mov r9, r15
    r9 = v4085;

    // 0x18124203f: add rdi, r10
    rdi = v4245;

    // 0x181242073: mov r13, rsi
    r13 = v3347;

    // 0x181242079: imul rcx, rax
    rcx = v4290;

    // 0x1812420a3: mov rdx, rdi
    rdx = v4358;

    // 0x1812420b0: mov rdi, r15
    rdi = v4269;

    // 0x1812420b3: xor rdi, rax
    rdi = v4368;

    // 0x1812420ba: mov rcx, rdi
    rcx = v4379;

    // 0x1812420c1: mov r8, rdi
    r8 = v4379;

    // 0x1812420cf: add rdx, rsi
    rdx = v4366;

    // 0x1812420ea: mov rsi, r15
    rsi = v4269;

    // 0x1812420ed: xor rsi, rax
    rsi = v4442;

    // 0x1812420f4: mov rcx, rsi
    rcx = v4453;

    // 0x1812420fb: mov rdi, rsi
    rdi = v4453;

    // 0x181242119: mov r9, r15
    r9 = v4269;

    // 0x18124211c: xor r9, rax
    r9 = v4500;

    // 0x181242123: mov rcx, r9
    rcx = v4511;

    // 0x18124212a: mov r10, r9
    r10 = v4511;

    // 0x181242167: mov r8, r15
    r8 = v4269;

    // 0x18124216a: xor r8, rax
    r8 = v4587;

    // 0x181242171: mov rcx, r8
    rcx = v4598;

    // 0x181242178: mov r9, r8
    r9 = v4598;

    // 0x1812421aa: mov r8, r15
    r8 = v4269;

    // 0x1812421ad: xor r8, rax
    r8 = v4666;

    // 0x1812421b4: mov rcx, r8
    rcx = v4677;

    // 0x1812421bb: mov r9, r8
    r9 = v4677;

    // 0x1812421f5: mov r10, qword ptr [rbp - 0x50]
    r10 = v3029;

    // 0x1812421f9: mov rdi, r10
    rdi = v4768;

    // 0x1812421fc: xor rdi, rax
    rdi = t7;

    // 0x1812421ff: imul rdi, rax
    rdi = t8;

    // 0x181242203: mov rcx, rdi
    rcx = v4779;

    // 0x181242206: shr rcx, 0x3c
    rcx = t9;

    // 0x18124220a: mov r8, rdi
    r8 = v4779;

    // 0x18124220d: shr r8, 0x20
    r8 = t10;

    // 0x181242211: shr r8, cl
    r8 = t11;

    // 0x181242214: xor r8, rdi
    r8 = t12;

    // 0x181242217: imul r8, rax
    r8 = t13;

    // 0x181242225: mov r9, r10
    r9 = v4768;

    // 0x181242228: mov r11, r10
    r11 = v4768;

    // 0x18124222b: xor r9, rax
    r9 = t14;

    // 0x18124222e: imul r9, rax
    r9 = t15;

    // 0x181242232: mov rcx, r9
    rcx = v4832;

    // 0x181242235: shr rcx, 0x3c
    rcx = t16;

    // 0x181242239: mov rdi, r9
    rdi = v4832;

    // 0x18124223c: shr rdi, 0x20
    rdi = t17;

    // 0x181242240: shr rdi, cl
    rdi = t18;

    // 0x181242243: xor rdi, r9
    rdi = t19;

    // 0x181242246: imul rdi, rax
    rdi = t20;

    // 0x18124224a: xor r8, rdi
    r8 = t21;

    // 0x181242257: xor rax, r8
    rax = t22;

    // 0x18124225a: mov r10, rax
    r10 = v4881;

    // 0x18124226e: mov r8, r11
    r8 = v4823;

    // 0x181242271: xor r8, rax
    r8 = t23;

    // 0x181242274: imul r8, rax
    r8 = t24;

    // 0x181242278: mov rcx, r8
    rcx = v4912;

    // 0x18124227b: shr rcx, 0x3c
    rcx = t25;

    // 0x18124227f: mov r9, r8
    r9 = v4912;

    // 0x181242282: shr r9, 0x20
    r9 = t26;

    // 0x181242286: shr r9, cl
    r9 = t27;

    // 0x181242289: xor r9, r8
    r9 = t28;

    // 0x18124228c: imul r9, rax
    r9 = t29;

    // 0x181242290: xor r9, rdi
    r9 = t30;

    // 0x18124229d: xor rcx, r9
    rcx = t31;

    // 0x1812422b6: mov rdx, r14
    rdx = v4159;

    // 0x1812422c9: sub r8, rsi
    r8 = v5025;

    // 0x1812422d0: mov rax, r10
    rax = v4888;

    // 0x1812422d3: or rax, rcx
    rax = t32;

    // 0x1812422d6: sete al
    rax = t33;

    // 0x1812422e3: mov r10, r11
    r10 = v4823;

    // 0x1812422e6: xor r10, r9
    r10 = t34;

    // 0x1812422e9: imul r10, r9
    r10 = t35;

    // 0x1812422ed: mov rcx, r10
    rcx = v5061;

    // 0x1812422f0: shr rcx, 0x3c
    rcx = t36;

    // 0x1812422f4: mov rbx, r10
    rbx = v5061;

    // 0x1812422f7: shr rbx, 0x20
    rbx = t37;

    // 0x1812422fb: shr rbx, cl
    rbx = t38;

    // 0x1812422fe: xor rbx, r10
    rbx = t39;

    // 0x181242301: imul rbx, r9
    rbx = t40;

    // 0x181242307: xor rbx, rdi
    rbx = t41;

    // 0x181242314: xor rax, rbx
    rax = t42;

    // 0x181242323: sete cl
    rcx = t43;

    // 0x18124232b: mov r9, rcx
    r9 = v5141;

    // 0x18124233c: mov rdx, r11
    rdx = v4823;

    // 0x18124233f: xor rdx, rax
    rdx = t44;

    // 0x181242342: imul rdx, rax
    rdx = t45;

    // 0x181242346: mov rcx, rdx
    rcx = v5172;

    // 0x181242349: shr rcx, 0x3c
    rcx = t46;

    // 0x18124234d: mov r10, rdx
    r10 = v5172;

    // 0x181242350: shr r10, 0x20
    r10 = t47;

    // 0x181242354: shr r10, cl
    r10 = t48;

    // 0x181242357: xor r10, rdx
    r10 = t49;

    // 0x18124235a: imul r10, rax
    r10 = t50;

    // 0x18124235e: xor r10, rdi
    r10 = t51;

    // 0x181242361: add r8, rsi
    r8 = v4999;

    // 0x181242364: sub r10, r8
    r10 = v5212;

    // 0x181242371: add r11, r10
    r11 = t52;

    // 0x181242378: add r11, r8
    r11 = v5219;

    // 0x181242385: mov r9, qword ptr [rbp - 0x20]
    r9 = v3107;

    // 0x181242389: mov r8, r9
    r8 = v5259;

    // 0x18124238c: xor r8, rsi
    r8 = v5257;

    // 0x181242393: mov rcx, r8
    rcx = v5270;

    // 0x18124239a: mov rdi, r8
    rdi = v5270;

    // 0x1812423ae: mov r10, r9
    r10 = v5259;

    // 0x1812423b1: xor r10, rax
    r10 = v5299;

    // 0x1812423b8: mov rcx, r10
    rcx = v5310;

    // 0x1812423bf: mov rdx, r10
    rdx = v5310;

    // 0x1812423f1: mov rdi, r9
    rdi = v5259;

    // 0x1812423f4: xor rdi, rax
    rdi = v5377;

    // 0x1812423fb: mov rcx, rdi
    rcx = v5388;

    // 0x181242402: mov r8, rdi
    r8 = v5388;

    // 0x181242440: sub rbx, r11
    rbx = v5477;

    // 0x181242461: mov rdi, r9
    rdi = v5259;

    // 0x181242464: xor rdi, rsi
    rdi = v5520;

    // 0x18124246b: mov rcx, rdi
    rcx = v5531;

    // 0x181242472: mov r10, rdi
    r10 = v5531;

    // 0x1812424a0: mov r8, rcx
    r8 = v5594;

    // 0x1812424b1: mov rdi, r9
    rdi = v5259;

    // 0x1812424b4: xor rdi, rax
    rdi = v5614;

    // 0x1812424bb: mov rcx, rdi
    rcx = v5625;

    // 0x1812424c2: mov rsi, rdi
    rsi = v5625;

    // 0x1812424c9: shr rsi, cl
    rsi = v5640;

    // 0x1812424dd: mov rax, rsi
    rax = v5665;

    // 0x1812424e0: sub rax, r11
    rax = v5683;

    // 0x1812424e3: sub rax, rbx
    rax = v5685;

    // 0x1812424fd: mov r10, qword ptr [rbp - 0x28]
    r10 = v3081;

    // 0x181242501: mov rsi, r10
    rsi = v5713;

    // 0x181242504: xor rsi, rdx
    rsi = v5711;

    // 0x18124250b: mov rcx, rsi
    rcx = v5724;

    // 0x181242512: mov rax, rsi
    rax = v5724;

    // 0x181242529: mov r14, r10
    r14 = v5713;

    // 0x18124252c: xor r14, rsi
    r14 = v5760;

    // 0x181242533: mov rcx, r14
    rcx = v5771;

    // 0x18124253a: mov r13, r14
    r13 = v5771;

    // 0x18124255c: mov rsi, r10
    rsi = v5713;

    // 0x18124255f: xor rsi, rdx
    rsi = v5822;

    // 0x181242566: mov rcx, rsi
    rcx = v5833;

    // 0x18124256d: mov r14, rsi
    r14 = v5833;

    // 0x1812425a2: mov rax, qword ptr [rbp - 0x10]
    rax = v2867;

    // 0x1812425ad: add rdi, r11
    rdi = v5249;

    // 0x1812425ba: sub r8, rdi
    r8 = v5923;

    // 0x1812425dd: mov rdx, r10
    rdx = v5713;

    // 0x1812425e0: xor rdx, r14
    rdx = v5966;

    // 0x1812425e7: mov rcx, rdx
    rcx = v5977;

    // 0x1812425ee: mov rax, rdx
    rax = v5977;

    // 0x181242627: xor r10, rax
    r10 = v6052;

    // 0x18124262e: mov rcx, r10
    rcx = v6061;

    // 0x181242635: mov rsi, r10
    rsi = v6061;

    // 0x181242649: mov rax, rsi
    rax = v6101;

    // 0x18124264c: sub rax, r11
    rax = v6108;

    // 0x18124264f: sub rax, rbx
    rax = v6110;

    // 0x181242652: sub rax, r9
    rax = v6118;

    // 0x181242655: sub rax, r8
    rax = v6126;

    // 0x181242665: add rdi, qword ptr [rbp - 0x78]
    rdi = v2792;

    // 0x181242669: add rdi, r8
    rdi = v6152;

    // 0x18124267d: add r10, rdx
    r10 = v6170;

    // 0x181242684: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2805;

    // 0x18124268b: sub rcx, r15
    rcx = v6201;

    // 0x18124268e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4981;

    // 0x181242696: mov r8, qword ptr [rbp - 0x50]
    r8 = v3029;

    // 0x18124269a: sub r8, r15
    r8 = v6217;

    // 0x1812426a1: mov r15, qword ptr [rbp - 0x58]
    r15 = v5141;

    // 0x1812426a5: or r15, qword ptr [rbp - 0x60]
    r15 = v5007;

    // 0x1812426a9: sub r8, rdx
    r8 = v6219;

    // 0x1812426ac: mov rdi, r8
    rdi = v6238;

    // 0x1812426b3: add rdx, rdi
    rdx = v6248;

    // 0x1812426b6: sub rcx, rdx
    rcx = v6203;

    // 0x1812426c1: add rdi, rdx
    rdi = v6276;

    // 0x1812426c4: sub rcx, rdx
    rcx = v6260;

    // 0x1812426c7: add rax, rdi
    rax = v6280;

    // 0x1812426ca: sub r8, rdi
    r8 = v6238;

    // 0x1812426cd: mov rdx, rcx
    rdx = v6288;

    // 0x1812426d0: mov r14, qword ptr [rbp - 0x48]
    r14 = v5594;

    // 0x1812426d8: add rax, rdx
    rax = v6316;

    // 0x1812426db: sub r8, rdx
    r8 = v6304;

    // 0x1812426de: sub rcx, rdx
    rcx = v6288;

    // 0x1812426e6: add rax, r8
    rax = v6344;

    // 0x1812426e9: sub rcx, r8
    rcx = v6336;

    // 0x1812426f0: add rcx, rax
    rcx = v6348;

    // 0x1812426f3: mov rdi, rcx
    rdi = v6368;

    // 0x1812426f6: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5117;

    // 0x1812426fd: or rcx, qword ptr [rbp - 0x90]
    rcx = t53;

    // 0x181242704: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3001;

    // 0x18124270b: mov r13, qword ptr [rbp - 0xf0]
    r13 = v3068;

    // 0x181242712: sub r11, r13
    r11 = t54;

    // 0x18124272b: or rcx, qword ptr [rbp - 0x98]
    rcx = t55;

    // 0x18124273c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4412;

    // 0x181242746: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2820;

    // 0x181242754: setne bl
    rbx = t56;

    // 0x18124275c: or bl, r9b
    rbx = t57;

    // 0x18124275f: movzx eax, bl
    rax = t58;

    // 0x181242762: and eax, edi
    rax = t59;

    // 0x181242782: add rax, r13
    rax = v6389;

    // 0x181242789: mov rbx, rcx
    rbx = v6441;

    // 0x18124278c: mov r9, qword ptr [rbp - 0x100]
    r9 = v3014;

    // 0x181242793: mov rax, qword ptr [rbp - 0xb8]
    rax = v3673;

    // 0x18124279a: sub r9, rax
    r9 = t60;

    // 0x1812427aa: lea rax, [r9 + rdi]
    rax = t61;

    // 0x1812427ae: mov r10, qword ptr [rbp - 0x18]
    r10 = v4981;

    // 0x1812427b6: sub rdx, rax
    rdx = v6584;

    // 0x1812427bc: mov r8, rdx
    r8 = v6610;

    // 0x1812427c3: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3710;

    // 0x1812427ca: sub r11, rax
    r11 = v6624;

    // 0x1812427cd: sub r11, r8
    r11 = v6626;

    // 0x1812427d0: mov r13, qword ptr [rbp - 0x30]
    r13 = v5487;

    // 0x1812427d8: add rax, r8
    rax = v6620;

    // 0x1812427db: sub r9, rax
    r9 = v6576;

    // 0x1812427de: sub r9, r11
    r9 = v6656;

    // 0x1812427e1: add r9, rdi
    r9 = t62;

    // 0x1812427e4: sub rdx, r8
    rdx = v6610;

    // 0x1812427e7: add rax, qword ptr [rbp - 0xc8]
    rax = v3737;

    // 0x1812427ee: sub rdx, r11
    rdx = v6680;

    // 0x1812427f1: add rax, r11
    rax = v6688;

    // 0x1812427f4: mov r8, r9
    r8 = v6672;

    // 0x1812427f7: mov rdi, r9
    rdi = v6672;

    // 0x1812427fa: mov r9, r14
    r9 = v6314;

    // 0x181242801: sub rdx, rdi
    rdx = v6696;

    // 0x181242804: sub r8, rdi
    r8 = v6712;

    // 0x181242807: add rax, rdi
    rax = v6704;

    // 0x18124280a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5933;

    // 0x181242812: sub r8, rdx
    r8 = v6730;

    // 0x181242815: add rax, rdx
    rax = v6738;

    // 0x18124281c: add rax, r8
    rax = v6760;

    // 0x181242826: mov r14, rbx
    r14 = v6570;

    // 0x181242829: mov r11, qword ptr [rbp - 0x108]
    r11 = v3042;

    // 0x181242830: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4196;

    // 0x181242837: sub r11, r8
    r11 = t63;

    // 0x18124283a: mov rdx, r10
    rdx = v6596;

    // 0x181242841: lea rax, [r8 + rdx]
    rax = v6795;

    // 0x181242845: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3055;

    // 0x181242853: add rdx, rbx
    rdx = v6823;

    // 0x181242860: mov r12, qword ptr [rbp - 0x80]
    r12 = v2822;

    // 0x181242867: sub rdi, rdx
    rdi = v6839;

    // 0x18124286d: sub r11, rdx
    r11 = v6797;

    // 0x181242877: sub r11, rdx
    r11 = v6862;

    // 0x18124287a: mov r8, r11
    r8 = v6882;

    // 0x181242881: sub rdi, rdx
    rdi = v6854;

    // 0x181242884: sub rdi, r8
    rdi = v6896;

    // 0x181242894: mov rdi, rbx
    rdi = v6823;

    // 0x181242897: add rdi, rax
    rdi = v6811;

    // 0x18124289a: add rdi, rdx
    rdi = v6924;

    // 0x18124289d: mov rax, r11
    rax = v6882;

    // 0x1812428a0: sub rax, r8
    rax = v6940;

    // 0x1812428a3: add rdi, r8
    rdi = v6932;

    // 0x1812428aa: mov r13, rcx
    r13 = v6746;

    // 0x1812428ad: sub rax, r9
    rax = v6942;

    // 0x1812428b0: add rdi, r9
    rdi = v6950;

    // 0x1812428b8: add rdi, rax
    rdi = v6972;

    // 0x1812428d6: mov rcx, r10
    rcx = v6596;

    // 0x1812428d9: or r15, r10
    r15 = v6596;

    // 0x1812428e1: sub rax, r15
    rax = v7012;

    // 0x1812428f1: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5665;

    // 0x181242920: add rsi, r11
    rsi = v7077;

    // 0x181242928: sub r11, rsi
    r11 = v7073;

    // 0x181242935: add rdi, r11
    rdi = v7099;

    // 0x18124293d: mov r9, qword ptr [rbp - 0x30]
    r9 = v5487;

    // 0x181242945: sub r11, rdi
    r11 = v7091;

    // 0x181242952: add r8, r11
    r8 = v7127;

    // 0x181242959: sub r11, r8
    r11 = v7119;

    // 0x181242966: add r9, r11
    r9 = v7149;

    // 0x181242969: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5594;

    // 0x181242971: sub r11, r9
    r11 = v7141;

    // 0x18124297e: add r12, r11
    r12 = v7173;

    // 0x181242981: mov rax, r13
    rax = v6962;

    // 0x181242988: sub r11, r12
    r11 = v7165;

    // 0x181242995: add r13, r11
    r13 = v7197;

    // 0x181242998: mov r14, qword ptr [rbp - 0x10]
    r14 = v6045;

    // 0x1812429a4: or r14, rax
    r14 = v7183;

    // 0x1812429a7: or r14, rcx
    r14 = v7159;

    // 0x1812429aa: mov r11, qword ptr [rbp - 0x68]
    r11 = v3953;

    // 0x1812429ae: sub r11, r15
    r11 = v7231;

    // 0x1812429b1: sub r11, rdx
    r11 = v7233;

    // 0x1812429b8: add r15, qword ptr [rbp - 0xe8]
    r15 = v4050;

    // 0x1812429bf: add r15, rdx
    r15 = v7253;

    // 0x1812429c2: add r15, r11
    r15 = v7261;

    // 0x1812429c5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2820;

    // 0x1812429e1: add rdx, r10
    rdx = v7300;

    // 0x1812429fa: add rax, qword ptr [rbp - 0xd8]
    rax = v2999;

    // 0x181242a01: add rax, rsi
    rax = v7333;

    // 0x181242a04: add rax, rdi
    rax = v7341;

    // 0x181242a07: add rax, r8
    rax = v7349;

    // 0x181242a0a: add rax, r9
    rax = v7357;

    // 0x181242a0d: add rax, r12
    rax = v7365;

    // 0x181242a10: add rax, r13
    rax = v7373;

    // 0x181242a24: mov r12, rcx
    r12 = v7277;

    // 0x181242a2e: pop rbp
    rbp = v2057;

    // 0x180399476: mov rsp, r12
    rsp = v7407;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6376;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6551;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6772;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6984;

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
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7269;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7451;

    // 0x18014a178: mov rax, rcx
    rax = v7449;

    // 0x18014a185: mov rsi, rcx
    rsi = v7449;

    // 0x18014a188: imul rsi, r11
    rsi = t64;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7557;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t65;

    // 0x18014a193: mov rcx, rsi
    rcx = v7557;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t66;

    // 0x18014a19a: shr rdx, cl
    rdx = t67;

    // 0x18014a19d: xor rdx, rsi
    rdx = t68;

    // 0x18014a1a0: imul rdx, r11
    rdx = t69;

    // 0x18014a1a4: xor rdx, rax
    rdx = t70;

    // 0x18014a1b1: imul rax, rdx
    rax = t71;

    // 0x18014a1bf: xor rcx, rax
    rcx = t72;

    // 0x18014a1d1: imul rdx, rax
    rdx = t73;

    // 0x18014a1df: xor rsi, rdx
    rsi = t74;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7612;

    // 0x18014a1ea: mov rax, r11
    rax = v7642;

    // 0x18014a1ed: mul r10
    rax = t75;
    rdx = t76;

    // 0x18014a1f0: div r8
    rax = t77;
    rdx = t78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t79;
    *(uint8_t*)0x7fff001fee4e = t80;
    *(uint8_t*)0x7fff001fee4d = t81;
    *(uint8_t*)0x7fff001fee4c = t82;
    *(uint8_t*)0x7fff001fee4b = t83;
    *(uint8_t*)0x7fff001fee4a = t84;
    *(uint8_t*)0x7fff001fee49 = t85;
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
    *(uint8_t*)0x7fff001fee7f = t86;
    *(uint8_t*)0x7fff001fee7e = t87;
    *(uint8_t*)0x7fff001fee7d = t88;
    *(uint8_t*)0x7fff001fee7c = t89;
    *(uint8_t*)0x7fff001fee7b = t90;
    *(uint8_t*)0x7fff001fee7a = t91;
    *(uint8_t*)0x7fff001fee79 = t92;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t93;
    *(uint8_t*)0x7fff001fee26 = t94;
    *(uint8_t*)0x7fff001fee25 = t95;
    *(uint8_t*)0x7fff001fee24 = t96;
    *(uint8_t*)0x7fff001fee23 = t97;
    *(uint8_t*)0x7fff001fee22 = t98;
    *(uint8_t*)0x7fff001fee21 = t99;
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
    *(uint8_t*)0x7fff001feebf = t100;
    *(uint8_t*)0x7fff001feebe = t101;
    *(uint8_t*)0x7fff001feebd = t102;
    *(uint8_t*)0x7fff001feebc = t103;
    *(uint8_t*)0x7fff001feebb = t104;
    *(uint8_t*)0x7fff001feeba = t105;
    *(uint8_t*)0x7fff001feeb9 = t106;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t107;
    *(uint8_t*)0x7fff001feec6 = t108;
    *(uint8_t*)0x7fff001feec5 = t109;
    *(uint8_t*)0x7fff001feec4 = t110;
    *(uint8_t*)0x7fff001feec3 = t111;
    *(uint8_t*)0x7fff001feec2 = t112;
    *(uint8_t*)0x7fff001feec1 = t113;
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
    *(uint8_t*)0x7fff001feee7 = t114;
    *(uint8_t*)0x7fff001feee6 = t115;
    *(uint8_t*)0x7fff001feee5 = t116;
    *(uint8_t*)0x7fff001feee4 = t117;
    *(uint8_t*)0x7fff001feee3 = t118;
    *(uint8_t*)0x7fff001feee2 = t119;
    *(uint8_t*)0x7fff001feee1 = t120;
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
    *(uint8_t*)0x7fff001feeff = t121;
    *(uint8_t*)0x7fff001feefe = t122;
    *(uint8_t*)0x7fff001feefd = t123;
    *(uint8_t*)0x7fff001feefc = t124;
    *(uint8_t*)0x7fff001feefb = t125;
    *(uint8_t*)0x7fff001feefa = t126;
    *(uint8_t*)0x7fff001feef9 = t127;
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
    *(uint8_t*)0x7fff001fef0f = t128;
    *(uint8_t*)0x7fff001fef0e = t129;
    *(uint8_t*)0x7fff001fef0d = t130;
    *(uint8_t*)0x7fff001fef0c = t131;
    *(uint8_t*)0x7fff001fef0b = t132;
    *(uint8_t*)0x7fff001fef0a = t133;
    *(uint8_t*)0x7fff001fef09 = t134;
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
    *(uint8_t*)0x7fff001fef37 = t135;
    *(uint8_t*)0x7fff001fef36 = t136;
    *(uint8_t*)0x7fff001fef35 = t137;
    *(uint8_t*)0x7fff001fef34 = t138;
    *(uint8_t*)0x7fff001fef33 = t139;
    *(uint8_t*)0x7fff001fef32 = t140;
    *(uint8_t*)0x7fff001fef31 = t141;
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
    *(uint8_t*)0x7fff001fef67 = t142;
    *(uint8_t*)0x7fff001fef66 = t143;
    *(uint8_t*)0x7fff001fef65 = t144;
    *(uint8_t*)0x7fff001fef64 = t145;
    *(uint8_t*)0x7fff001fef63 = t146;
    *(uint8_t*)0x7fff001fef62 = t147;
    *(uint8_t*)0x7fff001fef61 = t148;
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
    *(uint8_t*)0x7fff001fef7f = t149;
    *(uint8_t*)0x7fff001fef7e = t150;
    *(uint8_t*)0x7fff001fef7d = t151;
    *(uint8_t*)0x7fff001fef7c = t152;
    *(uint8_t*)0x7fff001fef7b = t153;
    *(uint8_t*)0x7fff001fef7a = t154;
    *(uint8_t*)0x7fff001fef79 = t155;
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
    *(uint8_t*)0x7fff001fefbf = t156;
    *(uint8_t*)0x7fff001fefbe = t157;
    *(uint8_t*)0x7fff001fefbd = t158;
    *(uint8_t*)0x7fff001fefbc = t159;
    *(uint8_t*)0x7fff001fefbb = t160;
    *(uint8_t*)0x7fff001fefba = t161;
    *(uint8_t*)0x7fff001fefb9 = t162;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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

    // 0x1803a4d86: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b767ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b767cb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181241b57: push rbp
    *(uint8_t*)0x7fff001fee37 = t156;
    *(uint8_t*)0x7fff001fee36 = t157;
    *(uint8_t*)0x7fff001fee35 = t158;
    *(uint8_t*)0x7fff001fee34 = t159;
    *(uint8_t*)0x7fff001fee33 = t160;
    *(uint8_t*)0x7fff001fee32 = t161;
    *(uint8_t*)0x7fff001fee31 = t162;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181241b66: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x49;
    *(uint8_t*)0x7fff001fedbe = 0x1b;
    *(uint8_t*)0x7fff001fedbd = 0x56;
    *(uint8_t*)0x7fff001fedbc = 0xa4;
    *(uint8_t*)0x7fff001fedbb = 0xfa;
    *(uint8_t*)0x7fff001fedba = 0x18;
    *(uint8_t*)0x7fff001fedb9 = 0xf1;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x181241b6f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t163;
    *(uint8_t*)0x7fff001fed56 = t164;
    *(uint8_t*)0x7fff001fed55 = t165;
    *(uint8_t*)0x7fff001fed54 = t166;
    *(uint8_t*)0x7fff001fed53 = t167;
    *(uint8_t*)0x7fff001fed52 = t168;
    *(uint8_t*)0x7fff001fed51 = t169;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x181241ba0: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x9f210353208b9e87;

    // 0x181241ba3: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x181241bb3: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x9f210353208b9e88;

    // 0x181241bbd: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2867;

    // 0x181241bcb: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xec049d4f83fd3efb;

    // 0x181241bce: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x181241bde: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xec049d4f83fd3efc;

    // 0x181241bf4: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xacfde3a95ba5b8e0;

    // 0x181241c0a: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xacfde3a95ba5b8df;

    // 0x181241c10: mov dword ptr [rbp - 0x3c], ebx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint32_t*)0x7fff001fedf4 = 0x1;

    // 0x181241c26: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2820;

    // 0x181241c32: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t170;
    *(uint8_t*)0x7fff001fed3e = t171;
    *(uint8_t*)0x7fff001fed3d = t172;
    *(uint8_t*)0x7fff001fed3c = t173;
    *(uint8_t*)0x7fff001fed3b = t174;
    *(uint8_t*)0x7fff001fed3a = t175;
    *(uint8_t*)0x7fff001fed39 = t176;
    *(uint64_t*)0x7fff001fed38 = v3001;

    // 0x181241c40: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t177;
    *(uint8_t*)0x7fff001fed36 = t178;
    *(uint8_t*)0x7fff001fed35 = t179;
    *(uint8_t*)0x7fff001fed34 = t180;
    *(uint8_t*)0x7fff001fed33 = t181;
    *(uint8_t*)0x7fff001fed32 = t182;
    *(uint8_t*)0x7fff001fed31 = t183;
    *(uint64_t*)0x7fff001fed30 = v3014;

    // 0x181241c55: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t184;
    *(uint8_t*)0x7fff001fede6 = t185;
    *(uint8_t*)0x7fff001fede5 = t186;
    *(uint8_t*)0x7fff001fede4 = t187;
    *(uint8_t*)0x7fff001fede3 = t188;
    *(uint8_t*)0x7fff001fede2 = t189;
    *(uint8_t*)0x7fff001fede1 = t190;
    *(uint64_t*)0x7fff001fede0 = v3029;

    // 0x181241c60: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t191;
    *(uint8_t*)0x7fff001fed2e = t192;
    *(uint8_t*)0x7fff001fed2d = t193;
    *(uint8_t*)0x7fff001fed2c = t194;
    *(uint8_t*)0x7fff001fed2b = t195;
    *(uint8_t*)0x7fff001fed2a = t196;
    *(uint8_t*)0x7fff001fed29 = t197;
    *(uint64_t*)0x7fff001fed28 = v3042;

    // 0x181241c6e: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v3055;

    // 0x181241c7c: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t198;
    *(uint8_t*)0x7fff001fed46 = t199;
    *(uint8_t*)0x7fff001fed45 = t200;
    *(uint8_t*)0x7fff001fed44 = t201;
    *(uint8_t*)0x7fff001fed43 = t202;
    *(uint8_t*)0x7fff001fed42 = t203;
    *(uint8_t*)0x7fff001fed41 = t204;
    *(uint64_t*)0x7fff001fed40 = v3068;

    // 0x181241c8a: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3081;

    // 0x181241c95: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t205;
    *(uint8_t*)0x7fff001fee1e = t206;
    *(uint8_t*)0x7fff001fee1d = t207;
    *(uint8_t*)0x7fff001fee1c = t208;
    *(uint8_t*)0x7fff001fee1b = t209;
    *(uint8_t*)0x7fff001fee1a = t210;
    *(uint8_t*)0x7fff001fee19 = t211;
    *(uint64_t*)0x7fff001fee18 = v3094;

    // 0x181241cb1: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x181241ccf: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181241d08: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3107;

    // 0x181241d20: cmp r15, rbx
    *(bytes<0>*)<sym> = v3255;

    // 0x181241d8f: mov qword ptr [r8 + r10], rbx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x9;
    *(uint64_t*)0x18 = v3427;

    // 0x181241ddb: mov qword ptr [rax + rdi], r8
    *(uint8_t*)0x7 = 0x25;
    *(uint8_t*)0x6 = 0x65;
    *(uint8_t*)0x5 = 0x89;
    *(uint8_t*)0x4 = 0x53;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x6b;
    *(uint8_t*)0x1 = 0xc6;
    *(uint64_t*)0x0 = v3502;

    // 0x181241e53: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x79;
    *(uint8_t*)0x7fff001fed7e = 0x1c;
    *(uint8_t*)0x7fff001fed7d = 0xf4;
    *(uint8_t*)0x7fff001fed7c = 0xb9;
    *(uint8_t*)0x7fff001fed7b = 0xfd;
    *(uint8_t*)0x7fff001fed7a = 0xa4;
    *(uint8_t*)0x7fff001fed79 = 0x33;
    *(uint64_t*)0x7fff001fed78 = v3673;

    // 0x181241e77: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0xc4;
    *(uint8_t*)0x7fff001fed76 = 0x1a;
    *(uint8_t*)0x7fff001fed75 = 0xce;
    *(uint8_t*)0x7fff001fed74 = 0x61;
    *(uint8_t*)0x7fff001fed73 = 0xa6;
    *(uint8_t*)0x7fff001fed72 = 0x9b;
    *(uint8_t*)0x7fff001fed71 = 0x5;
    *(uint64_t*)0x7fff001fed70 = v3710;

    // 0x181241e92: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x9f;
    *(uint8_t*)0x7fff001fed6a = 0x33;
    *(uint8_t*)0x7fff001fed69 = 0x74;
    *(uint64_t*)0x7fff001fed68 = v3737;

    // 0x181241ea6: mov qword ptr [r10 + rdi], rax
    *(uint8_t*)0x180320d0f = 0x0;
    *(uint8_t*)0x180320d0e = 0x0;
    *(uint8_t*)0x180320d0d = 0x0;
    *(uint8_t*)0x180320d0c = 0x0;
    *(uint8_t*)0x180320d0b = 0x9f;
    *(uint8_t*)0x180320d0a = 0x33;
    *(uint8_t*)0x180320d09 = 0x74;
    *(uint64_t*)0x180320d08 = v3756;

    // 0x181241f1f: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v2999;

    // 0x181241f5a: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0xff;
    *(uint8_t*)0x7fff001fedce = 0xff;
    *(uint8_t*)0x7fff001fedcd = 0xff;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x21;
    *(uint8_t*)0x7fff001fedca = 0x63;
    *(uint8_t*)0x7fff001fedc9 = 0x22;
    *(uint64_t*)0x7fff001fedc8 = v3953;

    // 0x181241f72: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x82;
    *(uint8_t*)0x7fff001fed66 = 0x18;
    *(uint8_t*)0x7fff001fed65 = 0xcf;
    *(uint8_t*)0x7fff001fed64 = 0xa;
    *(uint8_t*)0x7fff001fed63 = 0x24;
    *(uint8_t*)0x7fff001fed62 = 0x1a;
    *(uint8_t*)0x7fff001fed61 = 0x72;
    *(uint64_t*)0x7fff001fed60 = v3949;

    // 0x181241fa3: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xde;
    *(uint8_t*)0x7fff001fed4a = 0x9c;
    *(uint8_t*)0x7fff001fed49 = 0xdd;
    *(uint64_t*)0x7fff001fed48 = v4050;

    // 0x181241fc4: mov qword ptr [rax + rdi], r10
    *(uint8_t*)0x180320d17 = 0x0;
    *(uint8_t*)0x180320d16 = 0x0;
    *(uint8_t*)0x180320d15 = 0x0;
    *(uint8_t*)0x180320d14 = 0x0;
    *(uint8_t*)0x180320d13 = 0xde;
    *(uint8_t*)0x180320d12 = 0x9c;
    *(uint8_t*)0x180320d11 = 0xdd;
    *(uint64_t*)0x180320d10 = v4091;

    // 0x18124201e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x25;
    *(uint8_t*)0x7fff001fed86 = 0x65;
    *(uint8_t*)0x7fff001fed85 = 0x89;
    *(uint8_t*)0x7fff001fed84 = 0x53;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x6b;
    *(uint8_t*)0x7fff001fed81 = 0xc6;
    *(uint64_t*)0x7fff001fed80 = v4196;

    // 0x1812420d2: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x8f;
    *(uint8_t*)0x7fff001fed8e = 0xa4;
    *(uint8_t*)0x7fff001fed8d = 0x27;
    *(uint8_t*)0x7fff001fed8c = 0xbd;
    *(uint8_t*)0x7fff001fed8b = 0x78;
    *(uint8_t*)0x7fff001fed8a = 0x15;
    *(uint8_t*)0x7fff001fed89 = 0xe9;
    *(uint64_t*)0x7fff001fed88 = v4412;

    // 0x181242157: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4671b67bbae17276;

    // 0x181242198: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfde234b660ac5bc1;

    // 0x1812421c7: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1812421e0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x35a389f4216cd2ff;

    // 0x1812421e8: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x18124225d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t212;
    *(uint8_t*)0x7fff001fed9e = t213;
    *(uint8_t*)0x7fff001fed9d = t214;
    *(uint8_t*)0x7fff001fed9c = t215;
    *(uint8_t*)0x7fff001fed9b = t216;
    *(uint8_t*)0x7fff001fed9a = t217;
    *(uint8_t*)0x7fff001fed99 = t218;
    *(uint64_t*)0x7fff001fed98 = v4881;

    // 0x1812422a0: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t219;
    *(uint8_t*)0x7fff001feda6 = t220;
    *(uint8_t*)0x7fff001feda5 = t221;
    *(uint8_t*)0x7fff001feda4 = t222;
    *(uint8_t*)0x7fff001feda3 = t223;
    *(uint8_t*)0x7fff001feda2 = t224;
    *(uint8_t*)0x7fff001feda1 = t225;
    *(uint64_t*)0x7fff001feda0 = v4961;

    // 0x1812422ab: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4981;

    // 0x1812422bb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5007;

    // 0x181242317: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t226;
    *(uint8_t*)0x7fff001fedae = t227;
    *(uint8_t*)0x7fff001fedad = t228;
    *(uint8_t*)0x7fff001fedac = t229;
    *(uint8_t*)0x7fff001fedab = t230;
    *(uint8_t*)0x7fff001fedaa = t231;
    *(uint8_t*)0x7fff001feda9 = t232;
    *(uint64_t*)0x7fff001feda8 = v5117;

    // 0x18124232e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5141;

    // 0x181242429: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0xb0;

    // 0x18124242f: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x24;
    *(uint8_t*)0x7fff001fedb6 = 0xae;
    *(uint8_t*)0x7fff001fedb5 = 0xa0;
    *(uint8_t*)0x7fff001fedb4 = 0x2b;
    *(uint8_t*)0x7fff001fedb3 = 0x3b;
    *(uint8_t*)0x7fff001fedb2 = 0xf6;
    *(uint8_t*)0x7fff001fedb1 = 0xc7;
    *(uint64_t*)0x7fff001fedb0 = v2822;

    // 0x181242446: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5487;

    // 0x181242490: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfc01fcf574356d5f;

    // 0x1812424a3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5594;

    // 0x1812424d6: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xad;
    *(uint8_t*)0x7fff001fed96 = 0x69;
    *(uint8_t*)0x7fff001fed95 = 0xf1;
    *(uint8_t*)0x7fff001fed94 = 0xca;
    *(uint8_t*)0x7fff001fed93 = 0xda;
    *(uint8_t*)0x7fff001fed92 = 0xe7;
    *(uint8_t*)0x7fff001fed91 = 0x34;
    *(uint64_t*)0x7fff001fed90 = v5665;

    // 0x1812425c1: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5933;

    // 0x18124260f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x26955e1f6802b842;

    // 0x181242680: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0xa3;
    *(uint8_t*)0x7fff001fee0e = 0xc4;
    *(uint8_t*)0x7fff001fee0d = 0x5d;
    *(uint8_t*)0x7fff001fee0c = 0x1e;
    *(uint8_t*)0x7fff001fee0b = 0x3c;
    *(uint8_t*)0x7fff001fee0a = 0xeb;
    *(uint8_t*)0x7fff001fee09 = 0x74;
    *(uint64_t*)0x7fff001fee08 = v6182;

    // 0x18124274a: mov qword ptr [rcx], r10
    *(uint8_t*)0x7fff001fee47 = 0xa3;
    *(uint8_t*)0x7fff001fee46 = 0xc4;
    *(uint8_t*)0x7fff001fee45 = 0x5d;
    *(uint8_t*)0x7fff001fee44 = 0x1e;
    *(uint8_t*)0x7fff001fee43 = 0x3c;
    *(uint8_t*)0x7fff001fee42 = 0xeb;
    *(uint8_t*)0x7fff001fee41 = 0x74;
    *(uint64_t*)0x7fff001fee40 = v6182;

    // 0x18124274d: mov qword ptr [rcx + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6376;

    // 0x18124275f: movzx eax, bl
    *(bytes<0>*)<sym> = t233;
    *(bytes<0>*)<sym> = t234;

    // 0x181242762: and eax, edi
    *(bytes<0>*)<sym> = t235;

    // 0x181242777: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6045;

    // 0x181242785: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t236;
    *(uint8_t*)0x7fff001feebe = t237;
    *(uint8_t*)0x7fff001feebd = t238;
    *(uint8_t*)0x7fff001feebc = t239;
    *(uint8_t*)0x7fff001feebb = t240;
    *(uint8_t*)0x7fff001feeba = t241;
    *(uint8_t*)0x7fff001feeb9 = t242;
    *(uint64_t*)0x7fff001feeb8 = v6551;

    // 0x18124281f: mov qword ptr [rbx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x9f;
    *(uint8_t*)0x7fff001feec2 = 0x33;
    *(uint8_t*)0x7fff001feec1 = 0x74;
    *(uint64_t*)0x7fff001feec0 = v6772;

    // 0x1812428bb: mov qword ptr [r14 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = 0x25;
    *(uint8_t*)0x7fff001fef0e = 0x65;
    *(uint8_t*)0x7fff001fef0d = 0x89;
    *(uint8_t*)0x7fff001fef0c = 0x53;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x6b;
    *(uint8_t*)0x7fff001fef09 = 0xc6;
    *(uint64_t*)0x7fff001fef08 = v6984;

    // 0x1812429c9: mov qword ptr [rcx + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xde;
    *(uint8_t*)0x7fff001fefb2 = 0x9c;
    *(uint8_t*)0x7fff001fefb1 = 0xdd;
    *(uint64_t*)0x7fff001fefb0 = v7269;

    // 0x1812429e4: mov qword ptr [rcx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xd0;
    *(uint8_t*)0x7fff001fefde = 0xee;
    *(uint8_t*)0x7fff001fefdd = 0x7;
    *(uint8_t*)0x7fff001fefdc = 0x55;
    *(uint8_t*)0x7fff001fefdb = 0xdf;
    *(uint8_t*)0x7fff001fefda = 0x54;
    *(uint8_t*)0x7fff001fefd9 = 0xae;
    *(uint64_t*)0x7fff001fefd8 = v7308;

    // 0x180399479: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x94;
    *(uint64_t*)0x7fff001fee38 = 0x18039947e;

    // 0x180399486: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x94;
    *(uint64_t*)0x7fff001feff8 = 0x18039948b;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t243;
    *(uint8_t*)0x7fff001feff6 = t244;
    *(uint8_t*)0x7fff001feff5 = t245;
    *(uint8_t*)0x7fff001feff4 = t246;
    *(uint8_t*)0x7fff001feff3 = t247;
    *(uint8_t*)0x7fff001feff2 = t248;
    *(uint8_t*)0x7fff001feff1 = t249;
    *(uint64_t*)0x7fff001feff0 = v7477;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t250;
    *(uint8_t*)0x7fff001fefee = t251;
    *(uint8_t*)0x7fff001fefed = t252;
    *(uint8_t*)0x7fff001fefec = t253;
    *(uint8_t*)0x7fff001fefeb = t254;
    *(uint8_t*)0x7fff001fefea = t255;
    *(uint8_t*)0x7fff001fefe9 = t256;
    *(uint64_t*)0x7fff001fefe8 = v7435;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t257;
    *(uint8_t*)0x7fff001fefe6 = t258;
    *(uint8_t*)0x7fff001fefe5 = t259;
    *(uint8_t*)0x7fff001fefe4 = t260;
    *(uint8_t*)0x7fff001fefe3 = t261;
    *(uint8_t*)0x7fff001fefe2 = t262;
    *(uint8_t*)0x7fff001fefe1 = t263;
    *(uint64_t*)0x7fff001fefe0 = v7469;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7463;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t264;
```
