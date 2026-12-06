# Devirtualized pseudocode — chain bdll_1803ebab0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ebab0` |
| seed | `0x8343353503a4b7a5` |
| insns_emulated | `891` |
| expected_insns | `799` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 795 |
| raw mem_writes | 1014 |
| stmts after lifting | 1809 |
| constant-only writes before fold | 1222 |
| constant-only writes after fold  | 1222 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 598 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2839 - v2833)
    t2 = (v3330 - v2978)
    t3 = (v2837 - v3855)
    t4 = (v3857 - v3873)
    t5 = (v3888 + v3880)
    t6 = (v3873 + v3855)
    t7 = (v3906 + v3902)
    t8 = (v5807 - v5809)
    t9 = (v4366 - v5809)
   t10 = (v5809 + v5856)
   t11 = (v5811 - v5856)
   t12 = -(v5856)
   t13 = (v5864 + v5892)
   t14 = (v5872 - v5892)
   t15 = (v5880 - v5892)
   t16 = (v5965 - v5963)
   t17 = (v6045 + v5963)
   t18 = (v6061 - v6097)
   t19 = (v6113 - v6133)
   t20 = (v6195 - v6193)
   t21 = (v6219 - v6211)
   t22 = (v6233 - v6211)
   t23 = (v6211 + v6229)
   t24 = (v6235 - v6229)
   t25 = (v6197 - v6259)
   t26 = (v6243 + v6277)
   t27 = (v6267 - v6277)
   t28 = (v6251 - v6277)
   t29 = concat(extract<63:8>(v6259), 0x1)
   t30 = concat(extract<63:8>(v6259), 0x0)
   t31 = (v6851 * v6849)
   t32 = (v6857 >> 0x20)
   t33 = (v6866 >> 0x3c)
   t34 = (v6859 >> (zext<64>(extract<7:0>(v6868)) & 0x3f))
   t35 = (v6875 ^ v6853)
   t36 = (v6882 * v6849)
   t37 = (v6889 ^ v6847)
   t38 = (v6900 * v6893)
   t39 = (v6906 ^ v6902)
   t40 = (v6893 * v6923)
   t41 = (v6929 ^ v6925)
   t42 = extract<63:0>(bvudiv(0x0, zext<?>(v6737)))
   t43 = extract<63:0>(bvurem(0x0, zext<?>(v6737)))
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
  t128 = extract<63:56>(v2805)
  t129 = extract<55:48>(v2805)
  t130 = extract<47:40>(v2805)
  t131 = extract<39:32>(v2805)
  t132 = extract<31:24>(v2805)
  t133 = extract<23:16>(v2805)
  t134 = extract<15:8>(v2805)
  t135 = extract<63:56>(v2820)
  t136 = extract<55:48>(v2820)
  t137 = extract<47:40>(v2820)
  t138 = extract<39:32>(v2820)
  t139 = extract<31:24>(v2820)
  t140 = extract<23:16>(v2820)
  t141 = extract<15:8>(v2820)
  t142 = extract<63:56>(v2965)
  t143 = extract<55:48>(v2965)
  t144 = extract<47:40>(v2965)
  t145 = extract<39:32>(v2965)
  t146 = extract<31:24>(v2965)
  t147 = extract<23:16>(v2965)
  t148 = extract<15:8>(v2965)
  t149 = extract<63:56>(v2980)
  t150 = extract<55:48>(v2980)
  t151 = extract<47:40>(v2980)
  t152 = extract<39:32>(v2980)
  t153 = extract<31:24>(v2980)
  t154 = extract<23:16>(v2980)
  t155 = extract<15:8>(v2980)
  t156 = extract<63:56>(v2993)
  t157 = extract<55:48>(v2993)
  t158 = extract<47:40>(v2993)
  t159 = extract<39:32>(v2993)
  t160 = extract<31:24>(v2993)
  t161 = extract<23:16>(v2993)
  t162 = extract<15:8>(v2993)
  t163 = extract<63:56>(v3019)
  t164 = extract<55:48>(v3019)
  t165 = extract<47:40>(v3019)
  t166 = extract<39:32>(v3019)
  t167 = extract<31:24>(v3019)
  t168 = extract<23:16>(v3019)
  t169 = extract<15:8>(v3019)
  t170 = extract<63:56>(v3032)
  t171 = extract<55:48>(v3032)
  t172 = extract<47:40>(v3032)
  t173 = extract<39:32>(v3032)
  t174 = extract<31:24>(v3032)
  t175 = extract<23:16>(v3032)
  t176 = extract<15:8>(v3032)
  t177 = extract<63:56>(v3058)
  t178 = extract<55:48>(v3058)
  t179 = extract<47:40>(v3058)
  t180 = extract<39:32>(v3058)
  t181 = extract<31:24>(v3058)
  t182 = extract<23:16>(v3058)
  t183 = extract<15:8>(v3058)
  t184 = extract<63:56>(v5955)
  t185 = extract<55:48>(v5955)
  t186 = extract<47:40>(v5955)
  t187 = extract<39:32>(v5955)
  t188 = extract<31:24>(v5955)
  t189 = extract<23:16>(v5955)
  t190 = extract<15:8>(v5955)
  t191 = extract<63:56>(v6049)
  t192 = extract<55:48>(v6049)
  t193 = extract<47:40>(v6049)
  t194 = extract<39:32>(v6049)
  t195 = extract<31:24>(v6049)
  t196 = extract<23:16>(v6049)
  t197 = extract<15:8>(v6049)
  t198 = extract<63:56>(v6345)
  t199 = extract<55:48>(v6345)
  t200 = extract<47:40>(v6345)
  t201 = extract<39:32>(v6345)
  t202 = extract<31:24>(v6345)
  t203 = extract<23:16>(v6345)
  t204 = extract<15:8>(v6345)
  t205 = extract<63:56>(v6773)
  t206 = extract<55:48>(v6773)
  t207 = extract<47:40>(v6773)
  t208 = extract<39:32>(v6773)
  t209 = extract<31:24>(v6773)
  t210 = extract<23:16>(v6773)
  t211 = extract<15:8>(v6773)
  t212 = extract<63:56>(v6731)
  t213 = extract<55:48>(v6731)
  t214 = extract<47:40>(v6731)
  t215 = extract<39:32>(v6731)
  t216 = extract<31:24>(v6731)
  t217 = extract<23:16>(v6731)
  t218 = extract<15:8>(v6731)
  t219 = extract<63:56>(v6765)
  t220 = extract<55:48>(v6765)
  t221 = extract<47:40>(v6765)
  t222 = extract<39:32>(v6765)
  t223 = extract<31:24>(v6765)
  t224 = extract<23:16>(v6765)
  t225 = extract<15:8>(v6765)
  t226 = (v6759 & v6908)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a7bb40: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e077da: mov rbp, rsp
    rbp = v2770;

    // 0x180e077e4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180e077ef: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180e077fb: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180e07800: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180e0780c: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x180e07814: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x180e07823: mov r10, rcx
    r10 = v2837;

    // 0x180e07826: sub r10, r9
    r10 = t1;

    // 0x180e07876: mov r8, rsi
    r8 = v2835;

    // 0x180e07889: imul r10, rax
    r10 = v2841;

    // 0x180e0788d: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x180e0789c: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x180e078a4: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180e078b3: mov r11, qword ptr [r12 + 0xc8]
    r11 = v2051;

    // 0x180e078d1: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x180e078e0: mov r11, qword ptr [r12 + 0x138]
    r11 = v2053;

    // 0x180e078ef: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180e078fb: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180e0791e: mov r14, r9
    r14 = v3071;

    // 0x180e07939: or rbx, r14
    rbx = v3086;

    // 0x180e0793f: mov r14, r9
    r14 = v3071;

    // 0x180e07967: or r11, r14
    r11 = v3186;

    // 0x180e0797f: btr r11, 0x3f
    r11 = v3207;

    // 0x180e07984: or r11, r9
    r11 = v3248;

    // 0x180e079a4: mov r9, rcx
    r9 = v2837;

    // 0x180e079aa: mov r13, qword ptr [rbp - 0x28]
    r13 = v2948;

    // 0x180e079ae: imul r9, r13
    r9 = v3286;

    // 0x180e079d0: mov r9, rcx
    r9 = v2837;

    // 0x180e079d3: sub r9, rsi
    r9 = t2;

    // 0x180e079d6: imul r9, r13
    r9 = v3332;

    // 0x180e079eb: mov r9, rcx
    r9 = v2837;

    // 0x180e079f1: mov r10, r9
    r10 = v3366;

    // 0x180e07a04: imul r11, r13
    r11 = v3386;

    // 0x180e07a64: mov rax, qword ptr [rbp - 0x18]
    rax = v2910;

    // 0x180e07a68: imul rsi, rax
    rsi = v3485;

    // 0x180e07a8c: mov r14, qword ptr [rbp - 0x10]
    r14 = v2880;

    // 0x180e07a90: imul r11, r14
    r11 = v3526;

    // 0x180e07adf: add rsi, rbx
    rsi = v3613;

    // 0x180e07aec: mov rbx, r8
    rbx = v2933;

    // 0x180e07af2: mov r11, qword ptr [rbp - 0x20]
    r11 = v3045;

    // 0x180e07b06: mov r15, r8
    r15 = v3667;

    // 0x180e07b3e: imul r11, rax
    r11 = v3728;

    // 0x180e07b62: imul r10, r14
    r10 = v3767;

    // 0x180e07b73: mov r8, rbx
    r8 = v3646;

    // 0x180e07b97: add r11, rbx
    r11 = v3835;

    // 0x180e07b9a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3058;

    // 0x180e07b9e: sub rcx, rdi
    rcx = t3;

    // 0x180e07ba1: mov r10, r13
    r10 = v3294;

    // 0x180e07ba4: imul r10, rcx
    r10 = v3857;

    // 0x180e07bb5: sub rcx, r14
    rcx = t4;

    // 0x180e07bc2: add r9, rcx
    r9 = t5;

    // 0x180e07bc5: imul r15, r13
    r15 = v3675;

    // 0x180e07bc9: imul r9, r13
    r9 = v3890;

    // 0x180e07bcd: add r14, rdi
    r14 = t6;

    // 0x180e07bd0: mov r13, rdi
    r13 = v3855;

    // 0x180e07bdd: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3045;

    // 0x180e07be1: mov r8, rdi
    r8 = v3918;

    // 0x180e07be4: xor r8, rbx
    r8 = v3916;

    // 0x180e07beb: mov rcx, r8
    rcx = v3929;

    // 0x180e07bf2: mov rdx, r8
    rdx = v3929;

    // 0x180e07bfc: add r14, r9
    r14 = t7;

    // 0x180e07c10: mov r9, rdi
    r9 = v3918;

    // 0x180e07c13: xor r9, r8
    r9 = v3977;

    // 0x180e07c1a: mov rcx, r9
    rcx = v3988;

    // 0x180e07c21: mov rbx, r9
    rbx = v3988;

    // 0x180e07c53: mov r12, rdi
    r12 = v3918;

    // 0x180e07c56: xor r12, r8
    r12 = v4045;

    // 0x180e07c5d: mov rcx, r12
    rcx = v4067;

    // 0x180e07c64: mov rbx, r12
    rbx = v4067;

    // 0x180e07c9b: mov rax, rdi
    rax = v3918;

    // 0x180e07c9e: xor rax, rbx
    rax = v4147;

    // 0x180e07ca5: mov rcx, rax
    rcx = v4158;

    // 0x180e07cac: mov r12, rax
    r12 = v4158;

    // 0x180e07cf6: mov r8, rdi
    r8 = v3918;

    // 0x180e07cf9: mov r15, rdi
    r15 = v3918;

    // 0x180e07cfc: xor r8, rax
    r8 = v4259;

    // 0x180e07d03: mov rcx, r8
    rcx = v4272;

    // 0x180e07d0a: mov rbx, r8
    rbx = v4272;

    // 0x180e07d3f: mov rax, qword ptr [r10 + r13]
    rax = v3425;

    // 0x180e07d54: mov r8, qword ptr [rax + r14]
    r8 = v3425;

    // 0x180e07d68: mov r11, rax
    r11 = v4381;

    // 0x180e07d79: mov rax, r8
    rax = v4366;

    // 0x180e07d83: mov rcx, rax
    rcx = v4412;

    // 0x180e07d8a: mov rsi, rax
    rsi = v4412;

    // 0x180e07da1: mov rbx, r8
    rbx = v4366;

    // 0x180e07dab: mov rcx, rbx
    rcx = v4459;

    // 0x180e07db2: mov r10, rbx
    r10 = v4459;

    // 0x180e07dd4: mov rdx, r8
    rdx = v4366;

    // 0x180e07dde: mov rcx, rdx
    rcx = v4521;

    // 0x180e07de5: mov rbx, rdx
    rbx = v4521;

    // 0x180e07e25: mov r11, qword ptr [rbp - 0x38]
    r11 = v3646;

    // 0x180e07e2c: mov r12, qword ptr [rbp - 0x18]
    r12 = v2910;

    // 0x180e07e41: sub rdx, r9
    rdx = v4636;

    // 0x180e07e44: imul rdx, rax
    rdx = v4638;

    // 0x180e07e48: mov rax, rcx
    rax = v4552;

    // 0x180e07e5b: mov rbx, r8
    rbx = v4366;

    // 0x180e07e65: mov rcx, rbx
    rcx = v4672;

    // 0x180e07e6c: mov r14, rbx
    r14 = v4672;

    // 0x180e07e7d: mov rdi, r12
    rdi = v4616;

    // 0x180e07ea8: mov rbx, rcx
    rbx = v4754;

    // 0x180e07eb9: mov rdi, r8
    rdi = v4366;

    // 0x180e07ec3: mov rcx, rdi
    rcx = v4785;

    // 0x180e07eca: mov r10, rdi
    r10 = v4785;

    // 0x180e07ede: add rdx, r9
    rdx = v4646;

    // 0x180e07ef5: add r13, rdx
    r13 = v4832;

    // 0x180e07f02: mov r14, r15
    r14 = v4263;

    // 0x180e07f05: mov rdi, r15
    rdi = v4263;

    // 0x180e07f08: xor rdi, rdx
    rdi = v4870;

    // 0x180e07f0f: mov rcx, rdi
    rcx = v4883;

    // 0x180e07f16: mov rsi, rdi
    rsi = v4883;

    // 0x180e07f1d: shr rsi, cl
    rsi = v4898;

    // 0x180e07f2a: mov r10, r15
    r10 = v4263;

    // 0x180e07f2d: xor r10, rax
    r10 = v4912;

    // 0x180e07f34: mov rcx, r10
    rcx = v4923;

    // 0x180e07f3b: mov rbx, r10
    rbx = v4923;

    // 0x180e07f6d: mov rdi, r15
    rdi = v4263;

    // 0x180e07f70: xor rdi, rax
    rdi = v4990;

    // 0x180e07f77: mov rcx, rdi
    rcx = v5001;

    // 0x180e07f7e: mov r10, rdi
    r10 = v5001;

    // 0x180e07f85: shr r10, cl
    r10 = v5016;

    // 0x180e07fa2: mov r11, qword ptr [rbp - 0x10]
    r11 = v2880;

    // 0x180e07fbd: imul r10, rax
    r10 = v5070;

    // 0x180e07fd5: mov rdi, r15
    rdi = v4263;

    // 0x180e07fd8: xor rdi, rax
    rdi = v5115;

    // 0x180e07fdf: mov rcx, rdi
    rcx = v5126;

    // 0x180e07fe6: mov rbx, rdi
    rbx = v5126;

    // 0x180e0801f: mov rdi, r14
    rdi = v4872;

    // 0x180e08022: xor rdi, rax
    rdi = v5209;

    // 0x180e08029: mov rcx, rdi
    rcx = v5220;

    // 0x180e08030: mov rbx, rdi
    rbx = v5220;

    // 0x180e0806b: mov r11, qword ptr [rbp - 0x28]
    r11 = v4338;

    // 0x180e0806f: mov rsi, r11
    rsi = v5315;

    // 0x180e08072: xor rsi, rdx
    rsi = v5313;

    // 0x180e08079: mov rcx, rsi
    rcx = v5326;

    // 0x180e08080: mov rax, rsi
    rax = v5326;

    // 0x180e08094: mov r14, r11
    r14 = v5315;

    // 0x180e08097: xor r14, rbx
    r14 = v5355;

    // 0x180e0809e: mov rcx, r14
    rcx = v5366;

    // 0x180e080a5: mov r12, r14
    r12 = v5366;

    // 0x180e080d7: mov r12, r11
    r12 = v5315;

    // 0x180e080da: mov rsi, r11
    rsi = v5315;

    // 0x180e080dd: xor rsi, rdx
    rsi = v5433;

    // 0x180e080e4: mov rcx, rsi
    rcx = v5446;

    // 0x180e080eb: mov r14, rsi
    r14 = v5446;

    // 0x180e080f2: shr r14, cl
    r14 = v5461;

    // 0x180e08110: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3646;

    // 0x180e08117: mov r11, qword ptr [rbp - 0x90]
    r11 = v3557;

    // 0x180e08121: lea rdx, [r10 + r9]
    rdx = v5091;

    // 0x180e08154: mov r11, r12
    r11 = v5435;

    // 0x180e08157: mov r15, r12
    r15 = v5435;

    // 0x180e0815a: xor r11, r14
    r11 = v5572;

    // 0x180e08161: mov rcx, r11
    rcx = v5585;

    // 0x180e08168: mov r12, r11
    r12 = v5585;

    // 0x180e0819a: xor r15, r11
    r15 = v5651;

    // 0x180e081a1: mov rcx, r15
    rcx = v5660;

    // 0x180e081a8: mov r12, r15
    r12 = v5660;

    // 0x180e081c8: sub r12, r9
    r12 = v5724;

    // 0x180e081cb: sub r12, rsi
    r12 = v5732;

    // 0x180e081e2: add rdx, rsi
    rdx = v5758;

    // 0x180e081fa: add rcx, rax
    rcx = v5776;

    // 0x180e081fd: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2805;

    // 0x180e08204: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2980;

    // 0x180e0820b: sub rdx, rdi
    rdx = t8;

    // 0x180e0820e: mov r15, qword ptr [rbp - 0x80]
    r15 = v4381;

    // 0x180e08212: mov rax, r15
    rax = v5819;

    // 0x180e08219: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4754;

    // 0x180e0821d: or rsi, qword ptr [rbp - 0x30]
    rsi = v4618;

    // 0x180e08221: sub r8, rdi
    r8 = t9;

    // 0x180e08224: sub r8, rax
    r8 = v5836;

    // 0x180e08227: imul r8, rsi
    r8 = v5844;

    // 0x180e0822b: add r8, rax
    r8 = v5852;

    // 0x180e0822e: add rdi, r8
    rdi = t10;

    // 0x180e08231: sub rdx, r8
    rdx = t11;

    // 0x180e08234: neg r8
    r8 = t12;

    // 0x180e08237: mov rax, r8
    rax = v5880;

    // 0x180e0823a: mov r11, qword ptr [rbp - 0x70]
    r11 = v5078;

    // 0x180e0823e: imul rax, r11
    rax = v5888;

    // 0x180e08242: add rdi, rax
    rdi = t13;

    // 0x180e08245: sub rdx, rax
    rdx = t14;

    // 0x180e08248: sub r8, rax
    r8 = t15;

    // 0x180e0824b: mov rax, rdx
    rax = v5904;

    // 0x180e0824e: mov r12, qword ptr [rbp - 0x58]
    r12 = v5251;

    // 0x180e08256: add rdi, rax
    rdi = v5896;

    // 0x180e08259: sub r8, rax
    r8 = v5912;

    // 0x180e0825c: or r14, qword ptr [rbp - 0x10]
    r14 = v5539;

    // 0x180e08264: add r8, rdi
    r8 = v5928;

    // 0x180e08267: mov r9, qword ptr [rbp - 0xf0]
    r9 = v2820;

    // 0x180e0826e: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3032;

    // 0x180e08275: sub r10, r9
    r10 = t16;

    // 0x180e08278: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5189;

    // 0x180e08289: mov rax, r11
    rax = v5890;

    // 0x180e082a0: or rdi, r14
    rdi = v6031;

    // 0x180e082a3: imul rdi, r10
    rdi = v5967;

    // 0x180e082a7: add rdi, r9
    rdi = t17;

    // 0x180e082aa: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2965;

    // 0x180e082b1: mov r11, qword ptr [rbp - 0x28]
    r11 = v4338;

    // 0x180e082b5: sub r9, r11
    r9 = v6057;

    // 0x180e082b8: mov rdx, r15
    rdx = v5819;

    // 0x180e082bf: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3425;

    // 0x180e082c3: sub rbx, r11
    rbx = v6075;

    // 0x180e082c6: sub rbx, rdx
    rbx = v6077;

    // 0x180e082c9: imul rbx, rsi
    rbx = v6085;

    // 0x180e082cd: add rbx, rdx
    rbx = v6093;

    // 0x180e082d0: add r11, rbx
    r11 = v6097;

    // 0x180e082d3: sub r9, rbx
    r9 = t18;

    // 0x180e082d9: mov rdx, rbx
    rdx = v6121;

    // 0x180e082dc: mov r13, rbx
    r13 = v6121;

    // 0x180e082df: imul rdx, rax
    rdx = v6129;

    // 0x180e082e6: sub r9, rdx
    r9 = t19;

    // 0x180e082f0: add r11, r9
    r11 = v6161;

    // 0x180e082f3: sub r13, r9
    r13 = v6153;

    // 0x180e082fa: add r13, r11
    r13 = v6165;

    // 0x180e082fd: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3019;

    // 0x180e08304: mov r11, qword ptr [rbp - 0x100]
    r11 = v2993;

    // 0x180e0830b: sub r11, r9
    r11 = t20;

    // 0x180e0830e: mov rdx, r15
    rdx = v5819;

    // 0x180e08315: add r9, rdx
    r9 = v6193;

    // 0x180e08318: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4351;

    // 0x180e0831f: sub rbx, r9
    rbx = t21;

    // 0x180e08322: imul rbx, rsi
    rbx = v6221;

    // 0x180e08326: mov r10, qword ptr [rbp - 0x108]
    r10 = v3006;

    // 0x180e0832d: sub r10, r9
    r10 = t22;

    // 0x180e08330: add r9, rbx
    r9 = t23;

    // 0x180e08333: sub r10, rbx
    r10 = t24;

    // 0x180e08336: add rbx, rdx
    rbx = v6229;

    // 0x180e08339: sub r11, rbx
    r11 = t25;

    // 0x180e0833c: mov rdx, r10
    rdx = v6251;

    // 0x180e0833f: imul rdx, rax
    rdx = v6275;

    // 0x180e08343: add r9, rdx
    r9 = t26;

    // 0x180e08346: sub r11, rdx
    r11 = t27;

    // 0x180e08349: sub r10, rdx
    r10 = t28;

    // 0x180e0834c: mov rdx, r11
    rdx = v6289;

    // 0x180e08353: mov r11, r12
    r11 = v5922;

    // 0x180e08356: add r9, rdx
    r9 = v6281;

    // 0x180e08359: mov rsi, rdx
    rsi = v6307;

    // 0x180e0835c: mov rdx, r10
    rdx = v6297;

    // 0x180e0835f: sub rdx, rsi
    rdx = v6323;

    // 0x180e08366: add rdx, r9
    rdx = v6313;

    // 0x180e08369: mov r9, rdx
    r9 = v6337;

    // 0x180e0836c: mov r10, qword ptr [rbp - 0x88]
    r10 = v4730;

    // 0x180e0837a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3646;

    // 0x180e0838e: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x180e083b3: setne bl
    rbx = t29;

    // 0x180e083b6: or bl, sil
    rbx = t29;

    // 0x180e083b9: and bl, dl
    rbx = t30;

    // 0x180e083d3: add rdx, rsi
    rdx = v6455;

    // 0x180e083d6: imul rdx, qword ptr [rbp - 0x30]
    rdx = v6457;

    // 0x180e083f0: sub rsi, rdi
    rsi = v6469;

    // 0x180e08400: imul r8, rax
    r8 = v6501;

    // 0x180e08404: or rax, r11
    rax = v5995;

    // 0x180e0840b: or rax, r10
    rax = v6513;

    // 0x180e0840e: or rax, r14
    rax = v6522;

    // 0x180e08411: imul rax, qword ptr [rbp - 0xb8]
    rax = v3667;

    // 0x180e08447: sub rsi, r9
    rsi = v6565;

    // 0x180e0845c: sub rsi, r10
    rsi = v6587;

    // 0x180e08471: add rax, qword ptr [rbp - 0xc8]
    rax = v2818;

    // 0x180e0847b: add rax, rdi
    rax = v6639;

    // 0x180e08481: add rax, r9
    rax = v6655;

    // 0x180e08484: add rax, r10
    rax = v6663;

    // 0x180e08487: add rax, r11
    rax = v6671;

    // 0x180e084a1: pop rbp
    rbp = v2057;

    // 0x1803cc1d2: mov rsp, r12
    rsp = v6376;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5955;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6049;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6185;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6345;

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
    rax = v6540;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6747;

    // 0x18014a178: mov rax, rcx
    rax = v6745;

    // 0x18014a185: mov rsi, rcx
    rsi = v6745;

    // 0x18014a188: imul rsi, r11
    rsi = t31;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6853;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t32;

    // 0x18014a193: mov rcx, rsi
    rcx = v6853;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t33;

    // 0x18014a19a: shr rdx, cl
    rdx = t34;

    // 0x18014a19d: xor rdx, rsi
    rdx = t35;

    // 0x18014a1a0: imul rdx, r11
    rdx = t36;

    // 0x18014a1a4: xor rdx, rax
    rdx = t37;

    // 0x18014a1b1: imul rax, rdx
    rax = t38;

    // 0x18014a1bf: xor rcx, rax
    rcx = t39;

    // 0x18014a1d1: imul rdx, rax
    rdx = t40;

    // 0x18014a1df: xor rsi, rdx
    rsi = t41;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6908;

    // 0x18014a1ea: mov rax, r11
    rax = v6938;

    // 0x18014a1f0: div r8
    rax = t42;
    rdx = t43;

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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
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

    // 0x1803ebac7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a7bb51: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a7bb62: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xbe;
    *(uint8_t*)0x7fff001fefde = 0xf8;
    *(uint8_t*)0x7fff001fefdd = 0xe1;
    *(uint8_t*)0x7fff001fefdc = 0x53;
    *(uint8_t*)0x7fff001fefdb = 0x47;
    *(uint8_t*)0x7fff001fefda = 0x77;
    *(uint8_t*)0x7fff001fefd9 = 0x62;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e077d9: push rbp
    *(uint8_t*)0x7fff001fee37 = t121;
    *(uint8_t*)0x7fff001fee36 = t122;
    *(uint8_t*)0x7fff001fee35 = t123;
    *(uint8_t*)0x7fff001fee34 = t124;
    *(uint8_t*)0x7fff001fee33 = t125;
    *(uint8_t*)0x7fff001fee32 = t126;
    *(uint8_t*)0x7fff001fee31 = t127;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e077e8: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xba;
    *(uint8_t*)0x7fff001fed66 = 0xe7;
    *(uint8_t*)0x7fff001fed65 = 0x84;
    *(uint8_t*)0x7fff001fed64 = 0x7f;
    *(uint8_t*)0x7fff001fed63 = 0x48;
    *(uint8_t*)0x7fff001fed62 = 0x56;
    *(uint8_t*)0x7fff001fed61 = 0x81;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x180e077f4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t128;
    *(uint8_t*)0x7fff001fed56 = t129;
    *(uint8_t*)0x7fff001fed55 = t130;
    *(uint8_t*)0x7fff001fed54 = t131;
    *(uint8_t*)0x7fff001fed53 = t132;
    *(uint8_t*)0x7fff001fed52 = t133;
    *(uint8_t*)0x7fff001fed51 = t134;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x180e07805: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t135;
    *(uint8_t*)0x7fff001fed46 = t136;
    *(uint8_t*)0x7fff001fed45 = t137;
    *(uint8_t*)0x7fff001fed44 = t138;
    *(uint8_t*)0x7fff001fed43 = t139;
    *(uint8_t*)0x7fff001fed42 = t140;
    *(uint8_t*)0x7fff001fed41 = t141;
    *(uint64_t*)0x7fff001fed40 = v2820;

    // 0x180e07833: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x525a9b4c7f0403b1;

    // 0x180e07836: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180e07846: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x525a9b4c7f0403b2;

    // 0x180e0784d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2880;

    // 0x180e0785e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x84dd2758698f7354;

    // 0x180e07865: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2910;

    // 0x180e07873: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x84dd2758698f7353;

    // 0x180e0787c: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180e07885: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2948;

    // 0x180e07895: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t142;
    *(uint8_t*)0x7fff001fed4e = t143;
    *(uint8_t*)0x7fff001fed4d = t144;
    *(uint8_t*)0x7fff001fed4c = t145;
    *(uint8_t*)0x7fff001fed4b = t146;
    *(uint8_t*)0x7fff001fed4a = t147;
    *(uint8_t*)0x7fff001fed49 = t148;
    *(uint64_t*)0x7fff001fed48 = v2965;

    // 0x180e078ac: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t149;
    *(uint8_t*)0x7fff001fed76 = t150;
    *(uint8_t*)0x7fff001fed75 = t151;
    *(uint8_t*)0x7fff001fed74 = t152;
    *(uint8_t*)0x7fff001fed73 = t153;
    *(uint8_t*)0x7fff001fed72 = t154;
    *(uint8_t*)0x7fff001fed71 = t155;
    *(uint64_t*)0x7fff001fed70 = v2980;

    // 0x180e078bb: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t156;
    *(uint8_t*)0x7fff001fed36 = t157;
    *(uint8_t*)0x7fff001fed35 = t158;
    *(uint8_t*)0x7fff001fed34 = t159;
    *(uint8_t*)0x7fff001fed33 = t160;
    *(uint8_t*)0x7fff001fed32 = t161;
    *(uint8_t*)0x7fff001fed31 = t162;
    *(uint64_t*)0x7fff001fed30 = v2993;

    // 0x180e078ca: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v3006;

    // 0x180e078d9: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t163;
    *(uint8_t*)0x7fff001fed3e = t164;
    *(uint8_t*)0x7fff001fed3d = t165;
    *(uint8_t*)0x7fff001fed3c = t166;
    *(uint8_t*)0x7fff001fed3b = t167;
    *(uint8_t*)0x7fff001fed3a = t168;
    *(uint8_t*)0x7fff001fed39 = t169;
    *(uint64_t*)0x7fff001fed38 = v3019;

    // 0x180e078e8: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t170;
    *(uint8_t*)0x7fff001fed5e = t171;
    *(uint8_t*)0x7fff001fed5d = t172;
    *(uint8_t*)0x7fff001fed5c = t173;
    *(uint8_t*)0x7fff001fed5b = t174;
    *(uint8_t*)0x7fff001fed5a = t175;
    *(uint8_t*)0x7fff001fed59 = t176;
    *(uint64_t*)0x7fff001fed58 = v3032;

    // 0x180e078f7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3045;

    // 0x180e07903: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t177;
    *(uint8_t*)0x7fff001fee06 = t178;
    *(uint8_t*)0x7fff001fee05 = t179;
    *(uint8_t*)0x7fff001fee04 = t180;
    *(uint8_t*)0x7fff001fee03 = t181;
    *(uint8_t*)0x7fff001fee02 = t182;
    *(uint8_t*)0x7fff001fee01 = t183;
    *(uint64_t*)0x7fff001fee00 = v3058;

    // 0x180e0792b: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180e0794c: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e0796e: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e079b2: mov qword ptr [r9 + r11], r10
    *(uint64_t*)0x7fff001fed20 = v3276;

    // 0x180e079da: mov qword ptr [r9 + rsi], r10
    *(uint64_t*)0x7fff001fed20 = v3322;

    // 0x180e07a28: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x8b;
    *(uint8_t*)0x7fff001fedd6 = 0x68;
    *(uint8_t*)0x7fff001fedd5 = 0xb5;
    *(uint8_t*)0x7fff001fedd4 = 0xdf;
    *(uint8_t*)0x7fff001fedd3 = 0x67;
    *(uint8_t*)0x7fff001fedd2 = 0xc0;
    *(uint8_t*)0x7fff001fedd1 = 0x26;
    *(uint64_t*)0x7fff001fedd0 = v3425;

    // 0x180e07a36: mov qword ptr [r10 + rsi], rax
    *(uint8_t*)0x7fff001fed27 = 0x8b;
    *(uint8_t*)0x7fff001fed26 = 0x68;
    *(uint8_t*)0x7fff001fed25 = 0xb5;
    *(uint8_t*)0x7fff001fed24 = 0xdf;
    *(uint8_t*)0x7fff001fed23 = 0x67;
    *(uint8_t*)0x7fff001fed22 = 0xc0;
    *(uint8_t*)0x7fff001fed21 = 0x26;
    *(uint64_t*)0x7fff001fed20 = v3425;

    // 0x180e07aa0: cmp r8, r10
    *(bytes<0>*)<sym> = 0xffefd148b35d5cb4;

    // 0x180e07ac7: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v2818;

    // 0x180e07ad8: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3557;

    // 0x180e07b09: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xd2;
    *(uint8_t*)0x7fff001fed7e = 0x88;
    *(uint8_t*)0x7fff001fed7d = 0xc5;
    *(uint8_t*)0x7fff001fed7c = 0x9e;
    *(uint8_t*)0x7fff001fed7b = 0xbb;
    *(uint8_t*)0x7fff001fed7a = 0xc0;
    *(uint8_t*)0x7fff001fed79 = 0x28;
    *(uint64_t*)0x7fff001fed78 = v3667;

    // 0x180e07b1d: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x2d;
    *(uint8_t*)0x7fff001fede6 = 0x77;
    *(uint8_t*)0x7fff001fede5 = 0x3a;
    *(uint8_t*)0x7fff001fede4 = 0x61;
    *(uint8_t*)0x7fff001fede3 = 0x44;
    *(uint8_t*)0x7fff001fede2 = 0x3f;
    *(uint8_t*)0x7fff001fede1 = 0xd7;
    *(uint64_t*)0x7fff001fede0 = v3690;

    // 0x180e07b76: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0xbe;
    *(uint8_t*)0x7fff001fedfe = 0xf8;
    *(uint8_t*)0x7fff001fedfd = 0xe1;
    *(uint8_t*)0x7fff001fedfc = 0x53;
    *(uint8_t*)0x7fff001fedfb = 0x47;
    *(uint8_t*)0x7fff001fedfa = 0x77;
    *(uint8_t*)0x7fff001fedf9 = 0x62;
    *(uint64_t*)0x7fff001fedf8 = v3646;

    // 0x180e07c4c: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x180e07c8e: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x180e07cc0: mov qword ptr [rcx + rsi], r15
    *(uint8_t*)0x180331167 = 0x0;
    *(uint8_t*)0x180331166 = 0x0;
    *(uint8_t*)0x180331165 = 0x0;
    *(uint8_t*)0x180331164 = 0x0;
    *(uint8_t*)0x180331163 = 0x0;
    *(uint8_t*)0x180331162 = 0x0;
    *(uint8_t*)0x180331161 = 0x0;
    *(uint64_t*)0x180331160 = v4107;

    // 0x180e07ce0: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x1;
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x180e07d2a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf1fe1b7fed83eed4;

    // 0x180e07d3b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4338;

    // 0x180e07d43: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x8b;
    *(uint8_t*)0x7fff001fed8e = 0x68;
    *(uint8_t*)0x7fff001fed8d = 0xb5;
    *(uint8_t*)0x7fff001fed8c = 0xdf;
    *(uint8_t*)0x7fff001fed8b = 0x67;
    *(uint8_t*)0x7fff001fed8a = 0xc0;
    *(uint8_t*)0x7fff001fed89 = 0x26;
    *(uint64_t*)0x7fff001fed88 = v4351;

    // 0x180e07d5b: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint32_t*)0x7fff001fedf4 = 0x1;

    // 0x180e07d6b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4381;

    // 0x180e07dfc: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x55;
    *(uint8_t*)0x7fff001fed96 = 0xfa;
    *(uint8_t*)0x7fff001fed95 = 0xc3;
    *(uint8_t*)0x7fff001fed94 = 0x17;
    *(uint8_t*)0x7fff001fed93 = 0x26;
    *(uint8_t*)0x7fff001fed92 = 0xee;
    *(uint8_t*)0x7fff001fed91 = 0x32;
    *(uint64_t*)0x7fff001fed90 = v4552;

    // 0x180e07e1a: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x79;
    *(uint8_t*)0x7fff001fed9e = 0x1c;
    *(uint8_t*)0x7fff001fed9d = 0xb5;
    *(uint8_t*)0x7fff001fed9c = 0x57;
    *(uint8_t*)0x7fff001fed9b = 0x5;
    *(uint8_t*)0x7fff001fed9a = 0x83;
    *(uint8_t*)0x7fff001fed99 = 0xad;
    *(uint64_t*)0x7fff001fed98 = v4590;

    // 0x180e07e33: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4618;

    // 0x180e07e93: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xd8;
    *(uint8_t*)0x7fff001fedae = 0xa2;
    *(uint8_t*)0x7fff001fedad = 0xc4;
    *(uint8_t*)0x7fff001fedac = 0x6c;
    *(uint8_t*)0x7fff001fedab = 0x46;
    *(uint8_t*)0x7fff001fedaa = 0x2e;
    *(uint8_t*)0x7fff001feda9 = 0xd9;
    *(uint64_t*)0x7fff001feda8 = v4730;

    // 0x180e07eab: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4754;

    // 0x180e07fb9: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5078;

    // 0x180e07fc4: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xe7;
    *(uint8_t*)0x7fff001fedbe = 0x65;
    *(uint8_t*)0x7fff001fedbd = 0x6f;
    *(uint8_t*)0x7fff001fedbc = 0x8f;
    *(uint8_t*)0x7fff001fedbb = 0x65;
    *(uint8_t*)0x7fff001fedba = 0xa7;
    *(uint8_t*)0x7fff001fedb9 = 0x9f;
    *(uint64_t*)0x7fff001fedb8 = v5095;

    // 0x180e0800d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x98;
    *(uint8_t*)0x7fff001fedce = 0xa6;
    *(uint8_t*)0x7fff001fedcd = 0xbc;
    *(uint8_t*)0x7fff001fedcc = 0x19;
    *(uint8_t*)0x7fff001fedcb = 0x21;
    *(uint8_t*)0x7fff001fedca = 0x38;
    *(uint8_t*)0x7fff001fedc9 = 0x82;
    *(uint64_t*)0x7fff001fedc8 = v5189;

    // 0x180e08040: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5251;

    // 0x180e08139: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5539;

    // 0x180e08189: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd192fec481f2c930;

    // 0x180e081f6: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5691;

    // 0x180e08395: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xf;
    *(uint8_t*)0x7fff001fee46 = 0x7a;
    *(uint8_t*)0x7fff001fee45 = 0xe3;
    *(uint8_t*)0x7fff001fee44 = 0xf0;
    *(uint8_t*)0x7fff001fee43 = 0xc8;
    *(uint8_t*)0x7fff001fee42 = 0x3;
    *(uint8_t*)0x7fff001fee41 = 0xcd;
    *(uint64_t*)0x7fff001fee40 = v5799;

    // 0x180e08399: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t184;
    *(uint8_t*)0x7fff001fee7e = t185;
    *(uint8_t*)0x7fff001fee7d = t186;
    *(uint8_t*)0x7fff001fee7c = t187;
    *(uint8_t*)0x7fff001fee7b = t188;
    *(uint8_t*)0x7fff001fee7a = t189;
    *(uint8_t*)0x7fff001fee79 = t190;
    *(uint64_t*)0x7fff001fee78 = v5955;

    // 0x180e0839e: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t191;
    *(uint8_t*)0x7fff001feebe = t192;
    *(uint8_t*)0x7fff001feebd = t193;
    *(uint8_t*)0x7fff001feebc = t194;
    *(uint8_t*)0x7fff001feebb = t195;
    *(uint8_t*)0x7fff001feeba = t196;
    *(uint8_t*)0x7fff001feeb9 = t197;
    *(uint64_t*)0x7fff001feeb8 = v6049;

    // 0x180e083a3: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6185;

    // 0x180e083ab: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t198;
    *(uint8_t*)0x7fff001fef0e = t199;
    *(uint8_t*)0x7fff001fef0d = t200;
    *(uint8_t*)0x7fff001fef0c = t201;
    *(uint8_t*)0x7fff001fef0b = t202;
    *(uint8_t*)0x7fff001fef0a = t203;
    *(uint8_t*)0x7fff001fef09 = t204;
    *(uint64_t*)0x7fff001fef08 = v6345;

    // 0x180e0841d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6540;

    // 0x1803cc1d5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xc1;
    *(uint64_t*)0x7fff001fee38 = 0x1803cc1da;

    // 0x1803cc1e2: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xc1;
    *(uint64_t*)0x7fff001feff8 = 0x1803cc1e7;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t205;
    *(uint8_t*)0x7fff001feff6 = t206;
    *(uint8_t*)0x7fff001feff5 = t207;
    *(uint8_t*)0x7fff001feff4 = t208;
    *(uint8_t*)0x7fff001feff3 = t209;
    *(uint8_t*)0x7fff001feff2 = t210;
    *(uint8_t*)0x7fff001feff1 = t211;
    *(uint64_t*)0x7fff001feff0 = v6773;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t212;
    *(uint8_t*)0x7fff001fefee = t213;
    *(uint8_t*)0x7fff001fefed = t214;
    *(uint8_t*)0x7fff001fefec = t215;
    *(uint8_t*)0x7fff001fefeb = t216;
    *(uint8_t*)0x7fff001fefea = t217;
    *(uint8_t*)0x7fff001fefe9 = t218;
    *(uint64_t*)0x7fff001fefe8 = v6731;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t219;
    *(uint8_t*)0x7fff001fefe6 = t220;
    *(uint8_t*)0x7fff001fefe5 = t221;
    *(uint8_t*)0x7fff001fefe4 = t222;
    *(uint8_t*)0x7fff001fefe3 = t223;
    *(uint8_t*)0x7fff001fefe2 = t224;
    *(uint8_t*)0x7fff001fefe1 = t225;
    *(uint64_t*)0x7fff001fefe0 = v6765;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6759;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t226;
```
