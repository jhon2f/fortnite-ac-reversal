# Devirtualized pseudocode — chain driver_14049ae02

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049ae02` |
| seed | `0x358d176b153a8cbe` |
| insns_emulated | `4000` |
| expected_insns | `1500` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x95376691a760ecec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1400 |
| raw mem_writes | 6311 |
| stmts after lifting | 7711 |
| constant-only writes before fold | 6874 |
| constant-only writes after fold  | 6874 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 6082 |
| CSE duplicate RHS avoided | 35 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x95376691a760d9e0
   rcx = 0x14032d534
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x95376691a760ecee
```

## CSE common sub-expressions

```
    t1 = (v7759 * v7769)
    t2 = (v7771 + v7777)
    t3 = (v7781 + v7789)
    t4 = (v7803 + v7769)
    t5 = (v7961 - v7923)
    t6 = (v7977 + v7789)
    t7 = (v8102 - v8120)
    t8 = (v8351 - v8353)
    t9 = (v8381 + v8353)
   t10 = (v9113 - v9115)
   t11 = (v9125 + v9115)
   t12 = (v9229 - v9518)
   t13 = (v9514 - v9518)
   t14 = (v9528 - v9546)
   t15 = (v9518 + v9562)
   t16 = -(v9562)
   t17 = (v9597 + v9570)
   t18 = (v9618 - v9611)
   t19 = (v9628 + v9620)
   t20 = (v9644 + v9638)
   t21 = (v9875 & 0xffffffffffffff00)
   t22 = (v9877 - v9696)
   t23 = (v9886 - v9696)
   t24 = (v9696 + v9902)
   t25 = (v9906 - v9902)
   t26 = (v9894 - v9902)
   t27 = (v9914 + v9938)
   t28 = (v9930 - v9938)
   t29 = extract<63:56>(v2048)
   t30 = extract<55:48>(v2048)
   t31 = extract<47:40>(v2048)
   t32 = extract<39:32>(v2048)
   t33 = extract<31:24>(v2048)
   t34 = extract<23:16>(v2048)
   t35 = extract<15:8>(v2048)
   t36 = extract<63:56>(v2050)
   t37 = extract<55:48>(v2050)
   t38 = extract<47:40>(v2050)
   t39 = extract<39:32>(v2050)
   t40 = extract<31:24>(v2050)
   t41 = extract<23:16>(v2050)
   t42 = extract<15:8>(v2050)
   t43 = extract<63:56>(v2054)
   t44 = extract<55:48>(v2054)
   t45 = extract<47:40>(v2054)
   t46 = extract<39:32>(v2054)
   t47 = extract<31:24>(v2054)
   t48 = extract<23:16>(v2054)
   t49 = extract<15:8>(v2054)
   t50 = extract<63:56>(v2058)
   t51 = extract<55:48>(v2058)
   t52 = extract<47:40>(v2058)
   t53 = extract<39:32>(v2058)
   t54 = extract<31:24>(v2058)
   t55 = extract<23:16>(v2058)
   t56 = extract<15:8>(v2058)
   t57 = extract<63:56>(v2056)
   t58 = extract<55:48>(v2056)
   t59 = extract<47:40>(v2056)
   t60 = extract<39:32>(v2056)
   t61 = extract<31:24>(v2056)
   t62 = extract<23:16>(v2056)
   t63 = extract<15:8>(v2056)
   t64 = extract<63:56>(v2051)
   t65 = extract<55:48>(v2051)
   t66 = extract<47:40>(v2051)
   t67 = extract<39:32>(v2051)
   t68 = extract<31:24>(v2051)
   t69 = extract<23:16>(v2051)
   t70 = extract<15:8>(v2051)
   t71 = extract<63:56>(v2053)
   t72 = extract<55:48>(v2053)
   t73 = extract<47:40>(v2053)
   t74 = extract<39:32>(v2053)
   t75 = extract<31:24>(v2053)
   t76 = extract<23:16>(v2053)
   t77 = extract<15:8>(v2053)
   t78 = extract<63:56>(v2055)
   t79 = extract<55:48>(v2055)
   t80 = extract<47:40>(v2055)
   t81 = extract<39:32>(v2055)
   t82 = extract<31:24>(v2055)
   t83 = extract<23:16>(v2055)
   t84 = extract<15:8>(v2055)
   t85 = extract<63:56>(v2057)
   t86 = extract<55:48>(v2057)
   t87 = extract<47:40>(v2057)
   t88 = extract<39:32>(v2057)
   t89 = extract<31:24>(v2057)
   t90 = extract<23:16>(v2057)
   t91 = extract<15:8>(v2057)
   t92 = extract<63:56>(v2403)
   t93 = extract<55:48>(v2403)
   t94 = extract<47:40>(v2403)
   t95 = extract<39:32>(v2403)
   t96 = extract<31:24>(v2403)
   t97 = extract<23:16>(v2403)
   t98 = extract<15:8>(v2403)
   t99 = extract<63:56>(v2059)
  t100 = extract<55:48>(v2059)
  t101 = extract<47:40>(v2059)
  t102 = extract<39:32>(v2059)
  t103 = extract<31:24>(v2059)
  t104 = extract<23:16>(v2059)
  t105 = extract<15:8>(v2059)
  t106 = extract<63:56>(v2049)
  t107 = extract<55:48>(v2049)
  t108 = extract<47:40>(v2049)
  t109 = extract<39:32>(v2049)
  t110 = extract<31:24>(v2049)
  t111 = extract<23:16>(v2049)
  t112 = extract<15:8>(v2049)
  t113 = extract<63:56>(v2831)
  t114 = extract<55:48>(v2831)
  t115 = extract<47:40>(v2831)
  t116 = extract<39:32>(v2831)
  t117 = extract<31:24>(v2831)
  t118 = extract<23:16>(v2831)
  t119 = extract<15:8>(v2831)
  t120 = extract<63:56>(v2949)
  t121 = extract<55:48>(v2949)
  t122 = extract<47:40>(v2949)
  t123 = extract<39:32>(v2949)
  t124 = extract<31:24>(v2949)
  t125 = extract<23:16>(v2949)
  t126 = extract<15:8>(v2949)
  t127 = extract<63:56>(v3010)
  t128 = extract<55:48>(v3010)
  t129 = extract<47:40>(v3010)
  t130 = extract<39:32>(v3010)
  t131 = extract<31:24>(v3010)
  t132 = extract<23:16>(v3010)
  t133 = extract<15:8>(v3010)
  t134 = extract<63:56>(v3023)
  t135 = extract<55:48>(v3023)
  t136 = extract<47:40>(v3023)
  t137 = extract<39:32>(v3023)
  t138 = extract<31:24>(v3023)
  t139 = extract<23:16>(v3023)
  t140 = extract<15:8>(v3023)
  t141 = extract<63:56>(v3038)
  t142 = extract<55:48>(v3038)
  t143 = extract<47:40>(v3038)
  t144 = extract<39:32>(v3038)
  t145 = extract<31:24>(v3038)
  t146 = extract<23:16>(v3038)
  t147 = extract<15:8>(v3038)
  t148 = extract<63:56>(v3051)
  t149 = extract<55:48>(v3051)
  t150 = extract<47:40>(v3051)
  t151 = extract<39:32>(v3051)
  t152 = extract<31:24>(v3051)
  t153 = extract<23:16>(v3051)
  t154 = extract<15:8>(v3051)
  t155 = extract<63:56>(v3064)
  t156 = extract<55:48>(v3064)
  t157 = extract<47:40>(v3064)
  t158 = extract<39:32>(v3064)
  t159 = extract<31:24>(v3064)
  t160 = extract<23:16>(v3064)
  t161 = extract<15:8>(v3064)
  t162 = extract<63:56>(v2982)
  t163 = extract<55:48>(v2982)
  t164 = extract<47:40>(v2982)
  t165 = extract<39:32>(v2982)
  t166 = extract<31:24>(v2982)
  t167 = extract<23:16>(v2982)
  t168 = extract<15:8>(v2982)
  t169 = extract<63:56>(v3036)
  t170 = extract<55:48>(v3036)
  t171 = extract<47:40>(v3036)
  t172 = extract<39:32>(v3036)
  t173 = extract<31:24>(v3036)
  t174 = extract<23:16>(v3036)
  t175 = extract<15:8>(v3036)
  t176 = extract<63:56>(v3539)
  t177 = extract<55:48>(v3539)
  t178 = extract<47:40>(v3539)
  t179 = extract<39:32>(v3539)
  t180 = extract<31:24>(v3539)
  t181 = extract<23:16>(v3539)
  t182 = extract<15:8>(v3539)
  t183 = extract<63:56>(v8315)
  t184 = extract<55:48>(v8315)
  t185 = extract<47:40>(v8315)
  t186 = extract<39:32>(v8315)
  t187 = extract<31:24>(v8315)
  t188 = extract<23:16>(v8315)
  t189 = extract<15:8>(v8315)
  t190 = extract<63:56>(v8385)
  t191 = extract<55:48>(v8385)
  t192 = extract<47:40>(v8385)
  t193 = extract<39:32>(v8385)
  t194 = extract<31:24>(v8385)
  t195 = extract<23:16>(v8385)
  t196 = extract<15:8>(v8385)
  t197 = extract<63:56>(v9772)
  t198 = extract<55:48>(v9772)
  t199 = extract<47:40>(v9772)
  t200 = extract<39:32>(v9772)
  t201 = extract<31:24>(v9772)
  t202 = extract<23:16>(v9772)
  t203 = extract<15:8>(v9772)
  t204 = extract<63:56>(v9785)
  t205 = extract<55:48>(v9785)
  t206 = extract<47:40>(v9785)
  t207 = extract<39:32>(v9785)
  t208 = extract<31:24>(v9785)
  t209 = extract<23:16>(v9785)
  t210 = extract<15:8>(v9785)
  t211 = extract<63:56>(v9129)
  t212 = extract<55:48>(v9129)
  t213 = extract<47:40>(v9129)
  t214 = extract<39:32>(v9129)
  t215 = extract<31:24>(v9129)
  t216 = extract<23:16>(v9129)
  t217 = extract<15:8>(v9129)
  t218 = extract<63:56>(v9601)
  t219 = extract<55:48>(v9601)
  t220 = extract<47:40>(v9601)
  t221 = extract<39:32>(v9601)
  t222 = extract<31:24>(v9601)
  t223 = extract<23:16>(v9601)
  t224 = extract<15:8>(v9601)
  t225 = extract<63:56>(v9652)
  t226 = extract<55:48>(v9652)
  t227 = extract<47:40>(v9652)
  t228 = extract<39:32>(v9652)
  t229 = extract<31:24>(v9652)
  t230 = extract<23:16>(v9652)
  t231 = extract<15:8>(v9652)
  t232 = extract<63:56>(v9964)
  t233 = extract<55:48>(v9964)
  t234 = extract<47:40>(v9964)
  t235 = extract<39:32>(v9964)
  t236 = extract<31:24>(v9964)
  t237 = extract<23:16>(v9964)
  t238 = extract<15:8>(v9964)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14125c757: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426be6ac: mov rbp, rsp
    rbp = v2796;

    // 0x1426be6b6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1426be6c1: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1426be6d6: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1426be6de: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v2757;

    // 0x1426be72a: mov rax, rcx
    rax = v2921;

    // 0x1426be73d: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x1426be749: imul rdx, r11
    rdx = v2941;

    // 0x1426be753: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1426be75b: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1426be76a: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1426be776: mov r15, qword ptr [r12 + 0xf8]
    r15 = v2053;

    // 0x1426be785: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1426be794: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1426be79c: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1426be7a8: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x1426be7b7: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1426be7c6: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x1426be7d2: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2742;

    // 0x1426be7fc: mov r8, rcx
    r8 = v2921;

    // 0x1426be80f: imul r9, r11
    r9 = v3137;

    // 0x1426be834: mov r8, rcx
    r8 = v2921;

    // 0x1426be847: imul r9, r11
    r9 = v3199;

    // 0x1426be86c: mov r8, rcx
    r8 = v2921;

    // 0x1426be87f: imul r9, r11
    r9 = v3261;

    // 0x1426be8a4: mov r8, rcx
    r8 = v2921;

    // 0x1426be8b7: imul r9, r11
    r9 = v3323;

    // 0x1426be8dc: mov rdi, rcx
    rdi = v2921;

    // 0x1426be8ef: imul r8, r11
    r8 = v3385;

    // 0x1426be914: mov rdi, rcx
    rdi = v2921;

    // 0x1426be927: imul r8, r11
    r8 = v3447;

    // 0x1426be94c: mov rsi, rcx
    rsi = v2921;

    // 0x1426be95f: imul rdi, r11
    rdi = v3509;

    // 0x1426be973: mov rax, qword ptr [rbp - 8]
    rax = v3038;

    // 0x1426be9cd: mov rsi, r11
    rsi = v2917;

    // 0x1426be9d0: imul rdx, r11
    rdx = v3571;

    // 0x1426be9ec: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2984;

    // 0x1426be9f6: mov rax, rcx
    rax = v3668;

    // 0x1426bea09: imul rdx, rsi
    rdx = v3688;

    // 0x1426bea3c: imul rax, rsi
    rax = v3768;

    // 0x1426bea82: imul rcx, rdx
    rcx = v3853;

    // 0x1426bea8d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3077;

    // 0x1426beace: mov r10, rcx
    r10 = v3900;

    // 0x1426beb32: mov r12, rax
    r12 = v4091;

    // 0x1426beb47: mov r11, rbx
    r11 = v3947;

    // 0x1426beb58: mov r13, qword ptr [rbp - 0x60]
    r13 = v2997;

    // 0x1426beb80: mov rax, r11
    rax = v4188;

    // 0x1426bebf6: mov r10, rsi
    r10 = v4456;

    // 0x1426bec23: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3600;

    // 0x1426bec27: mov r15, qword ptr [rbp - 0x38]
    r15 = v3719;

    // 0x1426bec49: mov r9, rax
    r9 = v4582;

    // 0x1426bec59: mov r11, qword ptr [rbp - 0x28]
    r11 = v4330;

    // 0x1426bec79: mov r10, qword ptr [rbp - 0x60]
    r10 = v2997;

    // 0x1426bec7d: mov rsi, r10
    rsi = v4673;

    // 0x1426becca: mov rdx, qword ptr [rbp - 8]
    rdx = v3881;

    // 0x1426becf6: or r8, rcx
    r8 = v4851;

    // 0x1426becfd: mov rax, qword ptr [rbp - 0xb0]
    rax = v2887;

    // 0x1426bed04: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3797;

    // 0x1426bed08: or rax, rdx
    rax = v4893;

    // 0x1426bed12: mov rcx, rdi
    rcx = v4902;

    // 0x1426bed18: imul rcx, rax
    rcx = v4906;

    // 0x1426bed2e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2857;

    // 0x1426bed48: mov r13, rax
    r13 = v4958;

    // 0x1426bed50: mov rsi, r10
    rsi = v4673;

    // 0x1426bed53: mov rbx, r10
    rbx = v4673;

    // 0x1426bed59: mov r11, r10
    r11 = v4673;

    // 0x1426bed6a: mov rcx, rdi
    rcx = v4997;

    // 0x1426bed78: mov rax, r10
    rax = v5010;

    // 0x1426bed86: add rax, r8
    rax = v5023;

    // 0x1426bed89: mov r9, rax
    r9 = v5027;

    // 0x1426bed8c: add rax, rcx
    rax = v5003;

    // 0x1426beda9: mov r15, rax
    r15 = v5037;

    // 0x1426bedaf: add rax, r14
    rax = v5061;

    // 0x1426bedb2: add r15, r15
    r15 = v5065;

    // 0x1426bedb5: mov r12, rax
    r12 = v5072;

    // 0x1426bedb8: sub rax, r15
    rax = v5072;

    // 0x1426bedcb: imul r13, rdx
    r13 = v4966;

    // 0x1426bedd6: mov r14, r12
    r14 = v5100;

    // 0x1426bee13: mov r10, rcx
    r10 = v5054;

    // 0x1426bee6a: mov rax, qword ptr [rbp - 0x30]
    rax = v4812;

    // 0x1426bee6e: mov r9, rax
    r9 = v5365;

    // 0x1426bee71: xor r9, r8
    r9 = v5363;

    // 0x1426bee78: mov rcx, r9
    rcx = v5376;

    // 0x1426bee7f: mov rdi, r9
    rdi = v5376;

    // 0x1426bee93: mov r11, rax
    r11 = v5365;

    // 0x1426bee96: mov rbx, rax
    rbx = v5365;

    // 0x1426bee99: xor r11, r10
    r11 = v5405;

    // 0x1426beea0: mov rcx, r11
    rcx = v5418;

    // 0x1426beea7: mov rax, r11
    rax = v5418;

    // 0x1426beeae: shr rax, cl
    rax = v5433;

    // 0x1426beecf: mov rsi, rcx
    rsi = v5478;

    // 0x1426beedc: mov r8, rbx
    r8 = v5409;

    // 0x1426beedf: xor r8, rdi
    r8 = v5488;

    // 0x1426beee6: mov rcx, r8
    rcx = v5499;

    // 0x1426beeed: mov r9, r8
    r9 = v5499;

    // 0x1426bef18: mov r9, rbx
    r9 = v5409;

    // 0x1426bef1b: xor r9, rdi
    r9 = v5555;

    // 0x1426bef22: mov rcx, r9
    rcx = v5566;

    // 0x1426bef29: mov r10, r9
    r10 = v5566;

    // 0x1426bef5d: mov r9, rbx
    r9 = v5409;

    // 0x1426bef60: xor r9, r8
    r9 = v5638;

    // 0x1426bef67: mov rcx, r9
    rcx = v5649;

    // 0x1426bef6e: mov r10, r9
    r10 = v5649;

    // 0x1426bef94: mov rdx, rcx
    rdx = v5713;

    // 0x1426befa1: mov r9, rbx
    r9 = v5409;

    // 0x1426befa4: xor r9, rax
    r9 = v5717;

    // 0x1426befab: mov rcx, r9
    rcx = v5728;

    // 0x1426befb2: mov r8, r9
    r8 = v5728;

    // 0x1426befd3: mov r9, rbx
    r9 = v5409;

    // 0x1426befd6: xor r9, rdi
    r9 = v5786;

    // 0x1426befdd: mov rcx, r9
    rcx = v5797;

    // 0x1426befe4: mov rax, r9
    rax = v5797;

    // 0x1426bf01c: mov r8, rbx
    r8 = v5409;

    // 0x1426bf01f: xor r8, rdi
    r8 = v5877;

    // 0x1426bf026: mov rcx, r8
    rcx = v5888;

    // 0x1426bf02d: mov r10, r8
    r10 = v5888;

    // 0x1426bf06a: mov r9, rbx
    r9 = v5409;

    // 0x1426bf06d: xor r9, r8
    r9 = v5980;

    // 0x1426bf074: mov rcx, r9
    rcx = v5991;

    // 0x1426bf07b: mov r10, r9
    r10 = v5991;

    // 0x1426bf0ac: mov r10, r8
    r10 = v6075;

    // 0x1426bf0b9: mov r9, rbx
    r9 = v5409;

    // 0x1426bf0bc: xor r9, r8
    r9 = v6079;

    // 0x1426bf0c3: mov rcx, r9
    rcx = v6090;

    // 0x1426bf0ca: mov r11, r9
    r11 = v6090;

    // 0x1426bf0d4: mov rcx, qword ptr [rbp - 8]
    rcx = v4873;

    // 0x1426bf0d8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4914;

    // 0x1426bf0e2: mov rbx, r10
    rbx = v6125;

    // 0x1426bf0fa: mov rdx, r11
    rdx = v6156;

    // 0x1426bf0fd: mov r9, rsi
    r9 = v5837;

    // 0x1426bf104: sub rdx, rsi
    rdx = v6174;

    // 0x1426bf111: mov r8, rcx
    r8 = v6123;

    // 0x1426bf114: mov rdi, rcx
    rdi = v6123;

    // 0x1426bf11e: mov rcx, rdi
    rcx = v6210;

    // 0x1426bf125: mov rax, rdi
    rax = v6210;

    // 0x1426bf14d: mov rsi, r8
    rsi = v6199;

    // 0x1426bf157: mov rcx, rsi
    rcx = v6271;

    // 0x1426bf15e: mov rdi, rsi
    rdi = v6271;

    // 0x1426bf17f: mov r10, rcx
    r10 = v6320;

    // 0x1426bf193: mov rdi, r8
    rdi = v6199;

    // 0x1426bf19d: mov rcx, rdi
    rcx = v6351;

    // 0x1426bf1a4: mov rdx, rdi
    rdx = v6351;

    // 0x1426bf1c2: mov rdi, r8
    rdi = v6199;

    // 0x1426bf1c5: mov r11, r8
    r11 = v6199;

    // 0x1426bf1d6: mov rcx, rdi
    rcx = v6422;

    // 0x1426bf1dd: mov r8, rdi
    r8 = v6422;

    // 0x1426bf212: mov rdx, rax
    rdx = v6491;

    // 0x1426bf21c: mov rsi, r9
    rsi = v6176;

    // 0x1426bf231: mov rax, qword ptr [rbp - 0x48]
    rax = v2859;

    // 0x1426bf235: mov r15, qword ptr [rbp - 0x18]
    r15 = v3638;

    // 0x1426bf240: sub rsi, r14
    rsi = v6513;

    // 0x1426bf24d: add rdi, rsi
    rdi = v6577;

    // 0x1426bf250: imul rdi, rax
    rdi = v6579;

    // 0x1426bf263: mov rax, rcx
    rax = v6453;

    // 0x1426bf27b: mov r13, qword ptr [rbp - 0x68]
    r13 = v2844;

    // 0x1426bf27f: mov rax, r13
    rax = v6636;

    // 0x1426bf289: mov rcx, rax
    rcx = v6647;

    // 0x1426bf290: mov rdx, rax
    rdx = v6647;

    // 0x1426bf2a7: mov r11, r13
    r11 = v6636;

    // 0x1426bf2b1: mov rcx, r11
    rcx = v6694;

    // 0x1426bf2b8: mov rax, r11
    rax = v6694;

    // 0x1426bf2da: mov r10, r13
    r10 = v6636;

    // 0x1426bf2e4: mov rcx, r10
    rcx = v6756;

    // 0x1426bf2eb: mov r11, r10
    r11 = v6756;

    // 0x1426bf326: mov r10, r13
    r10 = v6636;

    // 0x1426bf330: mov rcx, r10
    rcx = v6839;

    // 0x1426bf337: mov r11, r10
    r11 = v6839;

    // 0x1426bf35b: mov r10, r15
    r10 = v6549;

    // 0x1426bf365: mov r11, rsi
    r11 = v6569;

    // 0x1426bf38a: mov r8, rcx
    r8 = v6957;

    // 0x1426bf39b: mov r10, r13
    r10 = v6636;

    // 0x1426bf3a5: mov rcx, r10
    rcx = v6988;

    // 0x1426bf3ac: mov rbx, r10
    rbx = v6988;

    // 0x1426bf3c7: add rsi, rbx
    rsi = v7028;

    // 0x1426bf3cd: sub rsi, r9
    rsi = v7054;

    // 0x1426bf3e5: sub r11, r10
    r11 = v6924;

    // 0x1426bf3f2: mov rax, qword ptr [rbp - 0x60]
    rax = v2997;

    // 0x1426bf3f6: mov r14, rax
    r14 = v7096;

    // 0x1426bf3f9: xor r14, rsi
    r14 = v7094;

    // 0x1426bf400: mov rcx, r14
    rcx = v7107;

    // 0x1426bf407: mov rbx, r14
    rbx = v7107;

    // 0x1426bf42f: mov r14, rax
    r14 = v7096;

    // 0x1426bf432: xor r14, rsi
    r14 = v7157;

    // 0x1426bf439: mov rcx, r14
    rcx = v7168;

    // 0x1426bf440: mov r11, r14
    r11 = v7168;

    // 0x1426bf46b: mov r15, rax
    r15 = v7096;

    // 0x1426bf46e: xor r15, r14
    r15 = v7224;

    // 0x1426bf475: mov rcx, r15
    rcx = v7235;

    // 0x1426bf47c: mov rbx, r15
    rbx = v7235;

    // 0x1426bf49a: mov r15, rax
    r15 = v7096;

    // 0x1426bf49d: xor r15, r14
    r15 = v7282;

    // 0x1426bf4a4: mov rcx, r15
    rcx = v7293;

    // 0x1426bf4ab: mov r12, r15
    r12 = v7293;

    // 0x1426bf4dc: mov r14, qword ptr [rbp - 0x20]
    r14 = v3797;

    // 0x1426bf4e3: mov r12, qword ptr [rbp - 0x48]
    r12 = v2859;

    // 0x1426bf4f4: imul r8, rbx
    r8 = v7138;

    // 0x1426bf512: xor rax, rsi
    rax = v7413;

    // 0x1426bf519: mov rcx, rax
    rcx = v7422;

    // 0x1426bf520: mov r14, rax
    r14 = v7422;

    // 0x1426bf534: add rdi, qword ptr [rbp - 0x50]
    rdi = v6587;

    // 0x1426bf538: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5837;

    // 0x1426bf53c: sub r14, rsi
    r14 = v7462;

    // 0x1426bf546: mov rcx, r14
    rcx = v7479;

    // 0x1426bf54c: sub rcx, r9
    rcx = v7500;

    // 0x1426bf54f: sub rcx, rdx
    rcx = v7508;

    // 0x1426bf562: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2818;

    // 0x1426bf569: add rcx, rsi
    rcx = v7542;

    // 0x1426bf576: add rdi, r10
    rdi = v7563;

    // 0x1426bf58d: add rax, rdx
    rax = v7589;

    // 0x1426bf59e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4812;

    // 0x1426bf5a2: mov rsi, rdi
    rsi = v7622;

    // 0x1426bf5a5: xor rsi, rax
    rsi = v7620;

    // 0x1426bf5ac: mov rcx, rsi
    rcx = v7633;

    // 0x1426bf5b3: mov rdx, rsi
    rdx = v7633;

    // 0x1426bf5ca: xor rdi, rsi
    rdi = v7669;

    // 0x1426bf5d1: mov rcx, rdi
    rcx = v7678;

    // 0x1426bf5d8: mov r8, rdi
    r8 = v7678;

    // 0x1426bf618: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2857;

    // 0x1426bf61f: mov rdx, rsi
    rdx = v7761;

    // 0x1426bf626: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2831;

    // 0x1426bf62d: imul rax, rdi
    rax = t1;

    // 0x1426bf63f: add rax, r10
    rax = t2;

    // 0x1426bf64c: add rax, r14
    rax = t3;

    // 0x1426bf654: sub r10, rax
    r10 = v7777;

    // 0x1426bf669: mov r8, r12
    r8 = v7369;

    // 0x1426bf672: sub rsi, rcx
    rsi = v7834;

    // 0x1426bf682: mov r11, qword ptr [rbp - 0x90]
    r11 = v4091;

    // 0x1426bf68d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3077;

    // 0x1426bf6a7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4547;

    // 0x1426bf6b2: or r11, rsi
    r11 = v7887;

    // 0x1426bf6bc: mov r15, qword ptr [rbp - 0x28]
    r15 = v6551;

    // 0x1426bf6c0: imul r9, r15
    r9 = v7852;

    // 0x1426bf6c8: sub rbx, rcx
    rbx = v7927;

    // 0x1426bf6d1: mov r12, qword ptr [rbp - 8]
    r12 = v6904;

    // 0x1426bf6d9: lea r11, [r10 + rdi]
    r11 = t4;

    // 0x1426bf6dd: sub r11, rcx
    r11 = v7959;

    // 0x1426bf6e0: sub r11, r9
    r11 = t5;

    // 0x1426bf6e3: sub r11, rbx
    r11 = v7969;

    // 0x1426bf6e6: add r11, r14
    r11 = t6;

    // 0x1426bf6f6: mov r14, r8
    r14 = v7825;

    // 0x1426bf703: mov rsi, r11
    rsi = v7985;

    // 0x1426bf706: mov r10, qword ptr [rbp - 0x18]
    r10 = v6957;

    // 0x1426bf70e: sub rdi, rcx
    rdi = v8012;

    // 0x1426bf714: sub rdi, rbx
    rdi = v8036;

    // 0x1426bf717: sub rdi, rsi
    rdi = v8044;

    // 0x1426bf727: add rax, rdx
    rax = v7765;

    // 0x1426bf72a: add rax, rcx
    rax = v8070;

    // 0x1426bf730: add rax, rbx
    rax = v8086;

    // 0x1426bf733: sub r11, rsi
    r11 = v7985;

    // 0x1426bf736: add rax, rsi
    rax = v8094;

    // 0x1426bf739: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7378;

    // 0x1426bf740: imul r8, rcx
    r8 = v8062;

    // 0x1426bf744: sub r11, r8
    r11 = t7;

    // 0x1426bf762: add rdx, r11
    rdx = v8142;

    // 0x1426bf76c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6062;

    // 0x1426bf774: mov r8, r15
    r8 = v7921;

    // 0x1426bf77a: or r13, r10
    r13 = v8022;

    // 0x1426bf77d: or r8, r13
    r8 = v8195;

    // 0x1426bf784: mov rax, qword ptr [rbp - 0x38]
    rax = v5951;

    // 0x1426bf788: or rax, r8
    rax = v8227;

    // 0x1426bf78e: mov rdi, rax
    rdi = v8236;

    // 0x1426bf79c: or rdx, qword ptr [rbp - 0xb0]
    rdx = v2887;

    // 0x1426bf7a3: or rdx, rcx
    rdx = v8118;

    // 0x1426bf7a6: or rdx, r13
    rdx = v8265;

    // 0x1426bf7a9: mov rsi, r12
    rsi = v7953;

    // 0x1426bf7ac: or rdx, r12
    rdx = v8272;

    // 0x1426bf7bd: imul rax, rdx
    rax = v8299;

    // 0x1426bf7ce: imul rcx, qword ptr [rbp - 0x98]
    rcx = v2949;

    // 0x1426bf7e7: mov r12, qword ptr [rbp - 0x50]
    r12 = v7722;

    // 0x1426bf7fb: mov rax, qword ptr [rbp - 0x68]
    rax = v2844;

    // 0x1426bf7ff: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3064;

    // 0x1426bf806: sub rax, rdx
    rax = t8;

    // 0x1426bf809: or rdi, rsi
    rdi = v8243;

    // 0x1426bf810: imul rax, rdi
    rax = v8355;

    // 0x1426bf814: add rax, rdx
    rax = t9;

    // 0x1426bf825: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2857;

    // 0x1426bf83a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5757;

    // 0x1426bf83e: mov r11, rsi
    r11 = v8414;

    // 0x1426bf84f: mov rdi, r10
    rdi = v8406;

    // 0x1426bf86e: mov r15, r10
    r15 = v8406;

    // 0x1426bf874: mov rdx, rcx
    rdx = v8343;

    // 0x1426bf881: mov r14, r10
    r14 = v8406;

    // 0x1426bf892: add rsi, r13
    rsi = v8412;

    // 0x1426bf8ac: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6125;

    // 0x1426bf8b4: mov r13, qword ptr [rbp - 8]
    r13 = v6904;

    // 0x1426bf8b8: or r8, r13
    r8 = v8209;

    // 0x1426bf8bb: sub r9, rax
    r9 = v8547;

    // 0x1426bf8be: imul r9, r8
    r9 = v8570;

    // 0x1426bf8c2: add r11, rbx
    r11 = v8408;

    // 0x1426bf8c5: add r11, rax
    r11 = v8582;

    // 0x1426bf8f7: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2997;

    // 0x1426bf948: add r9, rax
    r9 = v8629;

    // 0x1426bf952: mov r10, r8
    r10 = v8652;

    // 0x1426bf955: mov r15, r8
    r15 = v8652;

    // 0x1426bf962: mov rax, qword ptr [rbp - 0xf8]
    rax = v6199;

    // 0x1426bf97d: mov r11, rax
    r11 = v8772;

    // 0x1426bf9d6: sub rax, rcx
    rax = v8938;

    // 0x1426bf9d9: imul rax, qword ptr [rbp - 0x28]
    rax = v8946;

    // 0x1426bf9e1: sub rbx, rcx
    rbx = v8958;

    // 0x1426bf9ea: mov r11, qword ptr [rbp - 0x138]
    r11 = v5345;

    // 0x1426bf9f4: sub r10, rcx
    r10 = v8992;

    // 0x1426bf9f7: add rcx, r9
    rcx = v8725;

    // 0x1426bfa00: mov rax, r13
    rax = v8561;

    // 0x1426bfa03: or rax, qword ptr [rbp - 0x18]
    rax = v6957;

    // 0x1426bfa0b: sub r10, rax
    r10 = v9016;

    // 0x1426bfa0e: sub rbx, rax
    rbx = v8982;

    // 0x1426bfa11: add rcx, rax
    rcx = v9024;

    // 0x1426bfa14: mov r12, qword ptr [rbp - 0xc8]
    r12 = v7378;

    // 0x1426bfa1b: imul r10, r12
    r10 = v9045;

    // 0x1426bfa3a: add r9, rbx
    r9 = v9093;

    // 0x1426bfa3d: mov r8, qword ptr [rbp - 0x178]
    r8 = v3010;

    // 0x1426bfa44: mov rax, qword ptr [rbp - 0xd8]
    rax = v2831;

    // 0x1426bfa4b: sub r8, rax
    r8 = t10;

    // 0x1426bfa4e: imul r8, qword ptr [rbp - 0x38]
    r8 = v9117;

    // 0x1426bfa53: add r8, rax
    r8 = t11;

    // 0x1426bfa56: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4748;

    // 0x1426bfa61: mov rax, qword ptr [rbp - 0x158]
    rax = v4290;

    // 0x1426bfa9c: mov rsi, rbx
    rsi = v9175;

    // 0x1426bfaa6: mov rcx, rsi
    rcx = v9193;

    // 0x1426bfaad: mov r15, rsi
    r15 = v9193;

    // 0x1426bfabb: or r10, rax
    r10 = v9164;

    // 0x1426bfacf: mov rdx, rbx
    rdx = v9175;

    // 0x1426bfad9: mov rcx, rdx
    rcx = v9258;

    // 0x1426bfae0: mov r14, rdx
    r14 = v9258;

    // 0x1426bfafe: mov rdx, rbx
    rdx = v9175;

    // 0x1426bfb08: mov rcx, rdx
    rcx = v9316;

    // 0x1426bfb0f: mov rsi, rdx
    rsi = v9316;

    // 0x1426bfb56: mov rcx, rbx
    rcx = v9406;

    // 0x1426bfb5d: mov rsi, rbx
    rsi = v9406;

    // 0x1426bfb6e: mov rdi, qword ptr [rbp - 0x150]
    rdi = v5114;

    // 0x1426bfb97: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7903;

    // 0x1426bfba5: lea rax, [rcx + r10]
    rax = v9229;

    // 0x1426bfba9: mov rdx, rcx
    rdx = v9504;

    // 0x1426bfbba: mov rax, qword ptr [rbp - 0x190]
    rax = v3023;

    // 0x1426bfbc1: sub r10, rax
    r10 = t12;

    // 0x1426bfbc4: add r10, rdx
    r10 = v9520;

    // 0x1426bfbc7: sub rcx, rax
    rcx = t13;

    // 0x1426bfbca: mov r13, qword ptr [rbp - 0x28]
    r13 = v6551;

    // 0x1426bfbce: imul rcx, r13
    rcx = v9536;

    // 0x1426bfbd2: sub r10, rcx
    r10 = t14;

    // 0x1426bfbda: add r10, rcx
    r10 = v9546;

    // 0x1426bfbdd: add rax, r10
    rax = t15;

    // 0x1426bfbe0: mov r15, r12
    r15 = v9069;

    // 0x1426bfbe3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8202;

    // 0x1426bfbe7: or rcx, r12
    rcx = v9069;

    // 0x1426bfbea: neg r10
    r10 = t16;

    // 0x1426bfbed: imul r10, rcx
    r10 = v9589;

    // 0x1426bfbf1: add r10, rax
    r10 = t17;

    // 0x1426bfc02: mov rax, qword ptr [rbp - 0x188]
    rax = v3051;

    // 0x1426bfc09: sub rax, rcx
    rax = t18;

    // 0x1426bfc16: add rdx, rax
    rdx = t19;

    // 0x1426bfc19: imul rdx, qword ptr [rbp - 0x80]
    rdx = v9630;

    // 0x1426bfc2b: add rax, rdx
    rax = t20;

    // 0x1426bfc2e: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4198;

    // 0x1426bfc39: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4188;

    // 0x1426bfc50: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4582;

    // 0x1426bfc5b: or rcx, rdx
    rcx = v9680;

    // 0x1426bfc5e: mov rsi, qword ptr [rbp - 0x110]
    rsi = v6491;

    // 0x1426bfc6c: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2887;

    // 0x1426bfc73: or rdi, qword ptr [rbp - 0x18]
    rdi = v6957;

    // 0x1426bfc89: mov rsi, qword ptr [rbp - 0x180]
    rsi = v2673;

    // 0x1426bfc90: mov r11, qword ptr [rbp - 0x20]
    r11 = v7601;

    // 0x1426bfc97: mov r12, qword ptr [rbp - 0x90]
    r12 = v8165;

    // 0x1426bfca2: mov r11, qword ptr [rbp - 0x68]
    r11 = v8385;

    // 0x1426bfcaa: mov r11, qword ptr [rbp - 0x98]
    r11 = v8315;

    // 0x1426bfcb5: mov r11, qword ptr [rbp - 0xf0]
    r11 = v8608;

    // 0x1426bfcdf: mov r12, rsi
    r12 = v9744;

    // 0x1426bfcea: or rsi, rdi
    rsi = v9861;

    // 0x1426bfced: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3064;

    // 0x1426bfcf4: mov rax, rdx
    rax = v9875;

    // 0x1426bfcf7: and rdx, 0xffffffffffffff00
    rdx = t21;

    // 0x1426bfcfe: add rdx, qword ptr [rbp - 0x30]
    rdx = v9879;

    // 0x1426bfd02: sub rax, rcx
    rax = t22;

    // 0x1426bfd05: imul rsi, rax
    rsi = v9894;

    // 0x1426bfd09: sub rdx, rcx
    rdx = t23;

    // 0x1426bfd0c: add rcx, rsi
    rcx = t24;

    // 0x1426bfd0f: sub rdx, rsi
    rdx = t25;

    // 0x1426bfd12: sub rax, rsi
    rax = t26;

    // 0x1426bfd15: imul rdx, r15
    rdx = v9922;

    // 0x1426bfd19: add rcx, rdx
    rcx = t27;

    // 0x1426bfd1c: sub rax, rdx
    rax = t28;

    // 0x1426bfd1f: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v7406;

    // 0x1426bfd2a: add rax, rcx
    rax = v9942;

    // 0x1426bfd48: mov rsi, rdx
    rsi = v9983;

    // 0x1426bfd58: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2984;

    // 0x1426bfd66: mov rdi, r14
    rdi = v10002;

    // 0x1426bfd88: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2818;

    // 0x1426bfd95: sub rcx, qword ptr [rbp - 0x58]
    rcx = v10068;

    // 0x1426bfda0: mov r11, qword ptr [rbp - 0x10]
    r11 = v6125;

    // 0x1426bfda8: mov rsi, qword ptr [rbp - 0x130]
    rsi = v6513;

    // 0x1426bfdaf: sub rsi, rcx
    rsi = v10105;

    // 0x1426bfdbc: add rdx, rsi
    rdx = v10115;

    // 0x1426bfdbf: imul rdx, r13
    rdx = v10117;

    // 0x1426bfdc3: lea rdi, [rsi + r14]
    rdi = v10002;

    // 0x1426bfdc7: mov r9, rsi
    r9 = v10107;

    // 0x1426bfdde: add rax, r9
    rax = v10151;

    // 0x1426bfde4: add rdx, rcx
    rdx = v10125;

    // 0x1426bfde7: mov r10, qword ptr [rbp - 8]
    r10 = v6904;

    // 0x1426bfdef: sub rax, rsi
    rax = v10167;

    // 0x1426bfdf2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6957;

    // 0x1426bfdfa: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7479;

    // 0x1426bfe04: sub rcx, rsi
    rcx = v10205;

    // 0x1426bfe07: sub rcx, rax
    rcx = v10213;

    // 0x1426bfe0a: mov r9, rcx
    r9 = v10221;

    // 0x1426bfe21: add rdx, rsi
    rdx = v10241;

    // 0x1426bfe24: add rdx, rax
    rdx = v10249;

    // 0x1426bfe38: add rax, rcx
    rax = v10267;

    // 0x1426bfe43: mov rax, r8
    rax = v10058;

    // 0x1426bfe49: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3090;

    // 0x1426bfe53: mov rdx, rax
    rdx = v10300;

    // 0x1426bfe56: mov rsi, qword ptr [rbp - 0x140]
    rsi = v6156;

    // 0x1426bfe81: mov r8, rdi
    r8 = v10197;

    // 0x1426bfe84: add rcx, rax
    rcx = v10350;

    // 0x1426bfed1: add rcx, rdx
    rcx = v10424;

    // 0x1426bfed4: imul rcx, r13
    rcx = v10426;

    // 0x1426bfeec: sub rdx, rsi
    rdx = v10438;

    // 0x1426bff00: sub rdx, rdi
    rdx = v10460;

    // 0x1426bff10: imul r8, r15
    r8 = v10492;

    // 0x1426bff28: add rax, r14
    rax = v10002;

    // 0x1426bff2e: add rax, rsi
    rax = v10534;

    // 0x1426bff31: add rax, rdi
    rax = v10542;

    // 0x1426bff37: add rax, r9
    rax = v10558;

    // 0x1426bff52: pop rbp
    rbp = v2057;

    // 0x14049385b: mov rsp, r12
    rsp = v9855;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9759;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9772;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9785;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9105;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9129;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9601;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9652;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9964;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049386b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t29;
    *(uint8_t*)0x7fff001fee4e = t30;
    *(uint8_t*)0x7fff001fee4d = t31;
    *(uint8_t*)0x7fff001fee4c = t32;
    *(uint8_t*)0x7fff001fee4b = t33;
    *(uint8_t*)0x7fff001fee4a = t34;
    *(uint8_t*)0x7fff001fee49 = t35;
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
    *(uint8_t*)0x7fff001fee77 = t36;
    *(uint8_t*)0x7fff001fee76 = t37;
    *(uint8_t*)0x7fff001fee75 = t38;
    *(uint8_t*)0x7fff001fee74 = t39;
    *(uint8_t*)0x7fff001fee73 = t40;
    *(uint8_t*)0x7fff001fee72 = t41;
    *(uint8_t*)0x7fff001fee71 = t42;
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
    *(uint8_t*)0x7fff001fee97 = t43;
    *(uint8_t*)0x7fff001fee96 = t44;
    *(uint8_t*)0x7fff001fee95 = t45;
    *(uint8_t*)0x7fff001fee94 = t46;
    *(uint8_t*)0x7fff001fee93 = t47;
    *(uint8_t*)0x7fff001fee92 = t48;
    *(uint8_t*)0x7fff001fee91 = t49;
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
    *(uint8_t*)0x7fff001feecf = t50;
    *(uint8_t*)0x7fff001feece = t51;
    *(uint8_t*)0x7fff001feecd = t52;
    *(uint8_t*)0x7fff001feecc = t53;
    *(uint8_t*)0x7fff001feecb = t54;
    *(uint8_t*)0x7fff001feeca = t55;
    *(uint8_t*)0x7fff001feec9 = t56;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t57;
    *(uint8_t*)0x7fff001fee26 = t58;
    *(uint8_t*)0x7fff001fee25 = t59;
    *(uint8_t*)0x7fff001fee24 = t60;
    *(uint8_t*)0x7fff001fee23 = t61;
    *(uint8_t*)0x7fff001fee22 = t62;
    *(uint8_t*)0x7fff001fee21 = t63;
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
    *(uint8_t*)0x7fff001fef2f = t64;
    *(uint8_t*)0x7fff001fef2e = t65;
    *(uint8_t*)0x7fff001fef2d = t66;
    *(uint8_t*)0x7fff001fef2c = t67;
    *(uint8_t*)0x7fff001fef2b = t68;
    *(uint8_t*)0x7fff001fef2a = t69;
    *(uint8_t*)0x7fff001fef29 = t70;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t71;
    *(uint8_t*)0x7fff001fef3e = t72;
    *(uint8_t*)0x7fff001fef3d = t73;
    *(uint8_t*)0x7fff001fef3c = t74;
    *(uint8_t*)0x7fff001fef3b = t75;
    *(uint8_t*)0x7fff001fef3a = t76;
    *(uint8_t*)0x7fff001fef39 = t77;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t78;
    *(uint8_t*)0x7fff001fef46 = t79;
    *(uint8_t*)0x7fff001fef45 = t80;
    *(uint8_t*)0x7fff001fef44 = t81;
    *(uint8_t*)0x7fff001fef43 = t82;
    *(uint8_t*)0x7fff001fef42 = t83;
    *(uint8_t*)0x7fff001fef41 = t84;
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
    *(uint8_t*)0x7fff001fef67 = t85;
    *(uint8_t*)0x7fff001fef66 = t86;
    *(uint8_t*)0x7fff001fef65 = t87;
    *(uint8_t*)0x7fff001fef64 = t88;
    *(uint8_t*)0x7fff001fef63 = t89;
    *(uint8_t*)0x7fff001fef62 = t90;
    *(uint8_t*)0x7fff001fef61 = t91;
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
    *(uint8_t*)0x7fff001fef97 = t92;
    *(uint8_t*)0x7fff001fef96 = t93;
    *(uint8_t*)0x7fff001fef95 = t94;
    *(uint8_t*)0x7fff001fef94 = t95;
    *(uint8_t*)0x7fff001fef93 = t96;
    *(uint8_t*)0x7fff001fef92 = t97;
    *(uint8_t*)0x7fff001fef91 = t98;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t99;
    *(uint8_t*)0x7fff001fef9e = t100;
    *(uint8_t*)0x7fff001fef9d = t101;
    *(uint8_t*)0x7fff001fef9c = t102;
    *(uint8_t*)0x7fff001fef9b = t103;
    *(uint8_t*)0x7fff001fef9a = t104;
    *(uint8_t*)0x7fff001fef99 = t105;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t106;
    *(uint8_t*)0x7fff001fefb6 = t107;
    *(uint8_t*)0x7fff001fefb5 = t108;
    *(uint8_t*)0x7fff001fefb4 = t109;
    *(uint8_t*)0x7fff001fefb3 = t110;
    *(uint8_t*)0x7fff001fefb2 = t111;
    *(uint8_t*)0x7fff001fefb1 = t112;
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

    // 0x14049ae19: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14125c768: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14125c776: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14125c788: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14125c79d: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x1426be6ab: push rbp
    *(uint8_t*)0x7fff001fee37 = t85;
    *(uint8_t*)0x7fff001fee36 = t86;
    *(uint8_t*)0x7fff001fee35 = t87;
    *(uint8_t*)0x7fff001fee34 = t88;
    *(uint8_t*)0x7fff001fee33 = t89;
    *(uint8_t*)0x7fff001fee32 = t90;
    *(uint8_t*)0x7fff001fee31 = t91;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426be6ba: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x79;
    *(uint8_t*)0x7fff001fed4e = 0x59;
    *(uint8_t*)0x7fff001fed4d = 0x92;
    *(uint8_t*)0x7fff001fed4c = 0xf4;
    *(uint8_t*)0x7fff001fed4b = 0x9a;
    *(uint8_t*)0x7fff001fed4a = 0x12;
    *(uint8_t*)0x7fff001fed49 = 0x76;
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x1426be6c6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t113;
    *(uint8_t*)0x7fff001fed5e = t114;
    *(uint8_t*)0x7fff001fed5d = t115;
    *(uint8_t*)0x7fff001fed5c = t116;
    *(uint8_t*)0x7fff001fed5b = t117;
    *(uint8_t*)0x7fff001fed5a = t118;
    *(uint8_t*)0x7fff001fed59 = t119;
    *(uint64_t*)0x7fff001fed58 = v2831;

    // 0x1426be6d2: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2844;

    // 0x1426be6ff: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7cd28b0a0d6d1667;

    // 0x1426be705: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2887;

    // 0x1426be719: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7cd28b0a0d6d1668;

    // 0x1426be742: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t120;
    *(uint8_t*)0x7fff001fed9e = t121;
    *(uint8_t*)0x7fff001fed9d = t122;
    *(uint8_t*)0x7fff001fed9c = t123;
    *(uint8_t*)0x7fff001fed9b = t124;
    *(uint8_t*)0x7fff001fed9a = t125;
    *(uint8_t*)0x7fff001fed99 = t126;
    *(uint64_t*)0x7fff001fed98 = v2949;

    // 0x1426be763: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2984;

    // 0x1426be772: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2997;

    // 0x1426be77e: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = t127;
    *(uint8_t*)0x7fff001fecbe = t128;
    *(uint8_t*)0x7fff001fecbd = t129;
    *(uint8_t*)0x7fff001fecbc = t130;
    *(uint8_t*)0x7fff001fecbb = t131;
    *(uint8_t*)0x7fff001fecba = t132;
    *(uint8_t*)0x7fff001fecb9 = t133;
    *(uint64_t*)0x7fff001fecb8 = v3010;

    // 0x1426be78d: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = t134;
    *(uint8_t*)0x7fff001feca6 = t135;
    *(uint8_t*)0x7fff001feca5 = t136;
    *(uint8_t*)0x7fff001feca4 = t137;
    *(uint8_t*)0x7fff001feca3 = t138;
    *(uint8_t*)0x7fff001feca2 = t139;
    *(uint8_t*)0x7fff001feca1 = t140;
    *(uint64_t*)0x7fff001feca0 = v3023;

    // 0x1426be7a4: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t141;
    *(uint8_t*)0x7fff001fee2e = t142;
    *(uint8_t*)0x7fff001fee2d = t143;
    *(uint8_t*)0x7fff001fee2c = t144;
    *(uint8_t*)0x7fff001fee2b = t145;
    *(uint8_t*)0x7fff001fee2a = t146;
    *(uint8_t*)0x7fff001fee29 = t147;
    *(uint64_t*)0x7fff001fee28 = v3038;

    // 0x1426be7b0: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = t148;
    *(uint8_t*)0x7fff001fecae = t149;
    *(uint8_t*)0x7fff001fecad = t150;
    *(uint8_t*)0x7fff001fecac = t151;
    *(uint8_t*)0x7fff001fecab = t152;
    *(uint8_t*)0x7fff001fecaa = t153;
    *(uint8_t*)0x7fff001feca9 = t154;
    *(uint64_t*)0x7fff001feca8 = v3051;

    // 0x1426be7bf: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t155;
    *(uint8_t*)0x7fff001fed56 = t156;
    *(uint8_t*)0x7fff001fed55 = t157;
    *(uint8_t*)0x7fff001fed54 = t158;
    *(uint8_t*)0x7fff001fed53 = t159;
    *(uint8_t*)0x7fff001fed52 = t160;
    *(uint8_t*)0x7fff001fed51 = t161;
    *(uint64_t*)0x7fff001fed50 = v3064;

    // 0x1426be7ce: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x6a;
    *(uint8_t*)0x7fff001fedc6 = 0xe7;
    *(uint8_t*)0x7fff001fedc5 = 0x23;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0xd8;
    *(uint8_t*)0x7fff001fedc2 = 0x62;
    *(uint8_t*)0x7fff001fedc1 = 0x48;
    *(uint64_t*)0x7fff001fedc0 = v3077;

    // 0x1426be7da: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x9;
    *(uint8_t*)0x7fff001fec9d = 0x93;
    *(uint8_t*)0x7fff001fec9c = 0xe4;
    *(uint8_t*)0x7fff001fec9b = 0xdb;
    *(uint8_t*)0x7fff001fec9a = 0xb9;
    *(uint8_t*)0x7fff001fec99 = 0xbb;
    *(uint64_t*)0x7fff001fec98 = v3090;

    // 0x1426be7eb: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001fed7f = t134;
    *(uint8_t*)0x7fff001fed7e = t135;
    *(uint8_t*)0x7fff001fed7d = t136;
    *(uint8_t*)0x7fff001fed7c = t137;
    *(uint8_t*)0x7fff001fed7b = t138;
    *(uint8_t*)0x7fff001fed7a = t139;
    *(uint8_t*)0x7fff001fed79 = t140;
    *(uint64_t*)0x7fff001fed78 = v3023;

    // 0x1426be823: mov qword ptr [r8 + rdi], r13
    *(uint8_t*)0x7fff001fed7f = t120;
    *(uint8_t*)0x7fff001fed7e = t121;
    *(uint8_t*)0x7fff001fed7d = t122;
    *(uint8_t*)0x7fff001fed7c = t123;
    *(uint8_t*)0x7fff001fed7b = t124;
    *(uint8_t*)0x7fff001fed7a = t125;
    *(uint8_t*)0x7fff001fed79 = t126;
    *(uint64_t*)0x7fff001fed78 = v2949;

    // 0x1426be85b: mov qword ptr [r8 + rdi], r15
    *(uint8_t*)0x7fff001fed7f = t127;
    *(uint8_t*)0x7fff001fed7e = t128;
    *(uint8_t*)0x7fff001fed7d = t129;
    *(uint8_t*)0x7fff001fed7c = t130;
    *(uint8_t*)0x7fff001fed7b = t131;
    *(uint8_t*)0x7fff001fed7a = t132;
    *(uint8_t*)0x7fff001fed79 = t133;
    *(uint64_t*)0x7fff001fed78 = v3010;

    // 0x1426be893: mov qword ptr [r8 + rdi], rsi
    *(uint64_t*)0x7fff001fed78 = v2844;

    // 0x1426be8cb: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fed7f = t162;
    *(uint8_t*)0x7fff001fed7e = t163;
    *(uint8_t*)0x7fff001fed7d = t164;
    *(uint8_t*)0x7fff001fed7c = t165;
    *(uint8_t*)0x7fff001fed7b = t166;
    *(uint8_t*)0x7fff001fed7a = t167;
    *(uint8_t*)0x7fff001fed79 = t168;
    *(uint64_t*)0x7fff001fed78 = v2982;

    // 0x1426be903: mov qword ptr [rdi + rsi], r14
    *(uint8_t*)0x7fff001fed7f = t148;
    *(uint8_t*)0x7fff001fed7e = t149;
    *(uint8_t*)0x7fff001fed7d = t150;
    *(uint8_t*)0x7fff001fed7c = t151;
    *(uint8_t*)0x7fff001fed7b = t152;
    *(uint8_t*)0x7fff001fed7a = t153;
    *(uint8_t*)0x7fff001fed79 = t154;
    *(uint64_t*)0x7fff001fed78 = v3051;

    // 0x1426be93b: mov qword ptr [rdi + rsi], rdx
    *(uint8_t*)0x7fff001fed7f = t169;
    *(uint8_t*)0x7fff001fed7e = t170;
    *(uint8_t*)0x7fff001fed7d = t171;
    *(uint8_t*)0x7fff001fed7c = t172;
    *(uint8_t*)0x7fff001fed7b = t173;
    *(uint8_t*)0x7fff001fed7a = t174;
    *(uint8_t*)0x7fff001fed79 = t175;
    *(uint64_t*)0x7fff001fed78 = v3036;

    // 0x1426be977: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001fed7f = t176;
    *(uint8_t*)0x7fff001fed7e = t177;
    *(uint8_t*)0x7fff001fed7d = t178;
    *(uint8_t*)0x7fff001fed7c = t179;
    *(uint8_t*)0x7fff001fed7b = t180;
    *(uint8_t*)0x7fff001fed7a = t181;
    *(uint8_t*)0x7fff001fed79 = t182;
    *(uint64_t*)0x7fff001fed78 = v3539;

    // 0x1426be9a5: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2857;

    // 0x1426be9af: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3600;

    // 0x1426be9d4: mov qword ptr [rdx + rdi], rcx
    *(uint64_t*)0x7fff001fed78 = v3630;

    // 0x1426bea0d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3638;

    // 0x1426bea17: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3719;

    // 0x1426bea25: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0xc0;
    *(uint8_t*)0x7fff001fedee = 0xaa;
    *(uint8_t*)0x7fff001feded = 0xa9;
    *(uint8_t*)0x7fff001fedec = 0xd9;
    *(uint8_t*)0x7fff001fedeb = 0xc9;
    *(uint8_t*)0x7fff001fedea = 0xb7;
    *(uint8_t*)0x7fff001fede9 = 0x9d;
    *(uint64_t*)0x7fff001fede8 = v2859;

    // 0x1426bea4c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x13b26bd20e189eb8;

    // 0x1426bea52: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3797;

    // 0x1426bea89: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3881;

    // 0x1426beac0: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x1426beaf6: cmp edx, edi
    *(bytes<0>*)<sym> = 0xf862485e;

    // 0x1426beafc: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1426beb01: cmp eax, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1426beb06: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x1426beb21: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x4e481fb;

    // 0x1426beb35: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4091;

    // 0x1426beb4a: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426beb51: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x3f;
    *(uint8_t*)0x7fff001fecc1 = 0x61;
    *(uint64_t*)0x7fff001fecc0 = v4198;

    // 0x1426beb83: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x85;
    *(uint8_t*)0x7fff001fecc9 = 0xe0;
    *(uint64_t*)0x7fff001fecc8 = v4188;

    // 0x1426beb94: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x24;
    *(uint8_t*)0x7fff001fecda = 0x85;
    *(uint8_t*)0x7fff001fecd9 = 0xe0;
    *(uint64_t*)0x7fff001fecd8 = v4290;

    // 0x1426beba4: cmp r14d, 4
    *(bytes<0>*)<sym> = 0x485e000;

    // 0x1426bebab: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4330;

    // 0x1426bebc6: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426bebcb: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x189;

    // 0x1426bebdf: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x4e47ffc;

    // 0x1426bebe6: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x4e47ffc;

    // 0x1426bec04: test r9d, 0x7fffe01
    *(bytes<0>*)<sym> = 0x31b8000;

    // 0x1426bec12: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0xfb1b8000;

    // 0x1426bec2b: mov qword ptr [r9 + r15], rbx
    *(uint8_t*)0x7fff001fed7f = 0x4e;
    *(uint8_t*)0x7fff001fed7e = 0xd6;
    *(uint8_t*)0x7fff001fed7d = 0x54;
    *(uint8_t*)0x7fff001fed7c = 0xb8;
    *(uint8_t*)0x7fff001fed7b = 0x70;
    *(uint8_t*)0x7fff001fed7a = 0xe6;
    *(uint8_t*)0x7fff001fed79 = 0x63;
    *(uint64_t*)0x7fff001fed78 = v4525;

    // 0x1426bec34: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4547;

    // 0x1426bec4c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4582;

    // 0x1426bec8a: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426bec99: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x7e00000;

    // 0x1426beca3: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xb0;
    *(uint64_t*)0x7fff001fece8 = v4748;

    // 0x1426becb3: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426becba: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1426becd2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4812;

    // 0x1426becd8: cmp eax, 0x200000
    *(bytes<0>*)<sym> = 0x1fb0c4;

    // 0x1426becf9: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4873;

    // 0x1426bed1c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4914;

    // 0x1426bedcf: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x2;
    *(uint64_t*)0x7fff001fece0 = v5114;

    // 0x1426bede0: cmp rax, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426bee1c: cmp r8, r9
    *(bytes<0>*)<sym> = v5023;

    // 0x1426bee22: cmp rcx, r9
    *(bytes<0>*)<sym> = v5054;

    // 0x1426bee3e: cmp r14d, 0xd3b06cf
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426bee59: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x95;
    *(uint8_t*)0x7fff001fecfe = 0x37;
    *(uint8_t*)0x7fff001fecfd = 0x66;
    *(uint8_t*)0x7fff001fecfc = 0x91;
    *(uint8_t*)0x7fff001fecfb = 0xa7;
    *(uint8_t*)0x7fff001fecfa = 0x60;
    *(uint8_t*)0x7fff001fecf9 = 0xd9;
    *(uint64_t*)0x7fff001fecf8 = v5345;

    // 0x1426bef8e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x752578927f37ea01;

    // 0x1426befbe: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5757;

    // 0x1426bf00e: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5864;

    // 0x1426bf053: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5951;

    // 0x1426bf09e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x81b956ae4e151636;

    // 0x1426bf0a4: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v6062;

    // 0x1426bf0e5: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6125;

    // 0x1426bf0f3: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0xf4;
    *(uint8_t*)0x7fff001fecf6 = 0xab;
    *(uint8_t*)0x7fff001fecf5 = 0x68;
    *(uint8_t*)0x7fff001fecf4 = 0x4a;
    *(uint8_t*)0x7fff001fecf3 = 0x42;
    *(uint8_t*)0x7fff001fecf2 = 0x74;
    *(uint8_t*)0x7fff001fecf1 = 0x14;
    *(uint64_t*)0x7fff001fecf0 = v6156;

    // 0x1426bf100: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5837;

    // 0x1426bf182: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xc9;
    *(uint8_t*)0x7fff001fed1e = 0x8e;
    *(uint8_t*)0x7fff001fed1d = 0x22;
    *(uint8_t*)0x7fff001fed1c = 0x2a;
    *(uint8_t*)0x7fff001fed1b = 0xac;
    *(uint8_t*)0x7fff001fed1a = 0xc3;
    *(uint8_t*)0x7fff001fed19 = 0xc2;
    *(uint64_t*)0x7fff001fed18 = v6320;

    // 0x1426bf1c8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x70;
    *(uint8_t*)0x7fff001fed3a = 0xe6;
    *(uint8_t*)0x7fff001fed39 = 0x63;
    *(uint64_t*)0x7fff001fed38 = v6199;

    // 0x1426bf1f4: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xb2;
    *(uint8_t*)0x7fff001fed16 = 0x63;
    *(uint8_t*)0x7fff001fed15 = 0x6e;
    *(uint8_t*)0x7fff001fed14 = 0xd4;
    *(uint8_t*)0x7fff001fed13 = 0xdb;
    *(uint8_t*)0x7fff001fed12 = 0x8;
    *(uint8_t*)0x7fff001fed11 = 0x5e;
    *(uint64_t*)0x7fff001fed10 = v6453;

    // 0x1426bf215: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x8b;
    *(uint8_t*)0x7fff001fed26 = 0xad;
    *(uint8_t*)0x7fff001fed25 = 0x92;
    *(uint8_t*)0x7fff001fed24 = 0x16;
    *(uint8_t*)0x7fff001fed23 = 0x22;
    *(uint8_t*)0x7fff001fed22 = 0x5e;
    *(uint8_t*)0x7fff001fed21 = 0x86;
    *(uint64_t*)0x7fff001fed20 = v6491;

    // 0x1426bf222: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6513;

    // 0x1426bf22d: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v6532;

    // 0x1426bf23c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6551;

    // 0x1426bf25d: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x1426bf361: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6904;

    // 0x1426bf38d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6957;

    // 0x1426bf3c0: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x16;
    *(uint8_t*)0x7fff001fed0e = 0xb1;
    *(uint8_t*)0x7fff001fed0d = 0x5d;
    *(uint8_t*)0x7fff001fed0c = 0x75;
    *(uint8_t*)0x7fff001fed0b = 0xda;
    *(uint8_t*)0x7fff001fed0a = 0xd;
    *(uint8_t*)0x7fff001fed09 = 0xed;
    *(uint64_t*)0x7fff001fed08 = v7028;

    // 0x1426bf4ed: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7378;

    // 0x1426bf53f: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x92;
    *(uint8_t*)0x7fff001fed2e = 0x72;
    *(uint8_t*)0x7fff001fed2d = 0xba;
    *(uint8_t*)0x7fff001fed2c = 0x65;
    *(uint8_t*)0x7fff001fed2b = 0xd8;
    *(uint8_t*)0x7fff001fed2a = 0xdb;
    *(uint8_t*)0x7fff001fed29 = 0x6f;
    *(uint64_t*)0x7fff001fed28 = v7479;

    // 0x1426bf56c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x79;
    *(uint8_t*)0x7fff001fed36 = 0x59;
    *(uint8_t*)0x7fff001fed35 = 0x92;
    *(uint8_t*)0x7fff001fed34 = 0xf4;
    *(uint8_t*)0x7fff001fed33 = 0x9a;
    *(uint8_t*)0x7fff001fed32 = 0x12;
    *(uint8_t*)0x7fff001fed31 = 0x76;
    *(uint64_t*)0x7fff001fed30 = v7544;

    // 0x1426bf590: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x84;
    *(uint8_t*)0x7fff001fee16 = 0xba;
    *(uint8_t*)0x7fff001fee15 = 0x3b;
    *(uint8_t*)0x7fff001fee14 = 0x92;
    *(uint8_t*)0x7fff001fee13 = 0x9f;
    *(uint8_t*)0x7fff001fee12 = 0xc7;
    *(uint8_t*)0x7fff001fee11 = 0xa2;
    *(uint64_t*)0x7fff001fee10 = v7601;

    // 0x1426bf5f0: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x6c;
    *(uint8_t*)0x7fff001fede6 = 0x28;
    *(uint8_t*)0x7fff001fede5 = 0x29;
    *(uint8_t*)0x7fff001fede4 = 0x94;
    *(uint8_t*)0x7fff001fede3 = 0xc7;
    *(uint8_t*)0x7fff001fede2 = 0xe0;
    *(uint8_t*)0x7fff001fede1 = 0x99;
    *(uint64_t*)0x7fff001fede0 = v7722;

    // 0x1426bf6b5: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0xf;
    *(uint8_t*)0x7fff001fedab = 0xd8;
    *(uint8_t*)0x7fff001fedaa = 0x62;
    *(uint8_t*)0x7fff001feda9 = 0x48;
    *(uint64_t*)0x7fff001feda8 = v7903;

    // 0x1426bf757: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7406;

    // 0x1426bf765: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x32;
    *(uint8_t*)0x7fff001feda1 = 0xd5;
    *(uint64_t*)0x7fff001feda0 = v8165;

    // 0x1426bf780: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8202;

    // 0x1426bf7af: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8281;

    // 0x1426bf7d6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t183;
    *(uint8_t*)0x7fff001fed9e = t184;
    *(uint8_t*)0x7fff001fed9d = t185;
    *(uint8_t*)0x7fff001fed9c = t186;
    *(uint8_t*)0x7fff001fed9b = t187;
    *(uint8_t*)0x7fff001fed9a = t188;
    *(uint8_t*)0x7fff001fed99 = t189;
    *(uint64_t*)0x7fff001fed98 = v8315;

    // 0x1426bf80c: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8363;

    // 0x1426bf817: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t190;
    *(uint8_t*)0x7fff001fedce = t191;
    *(uint8_t*)0x7fff001fedcd = t192;
    *(uint8_t*)0x7fff001fedcc = t193;
    *(uint8_t*)0x7fff001fedcb = t194;
    *(uint8_t*)0x7fff001fedca = t195;
    *(uint8_t*)0x7fff001fedc9 = t196;
    *(uint64_t*)0x7fff001fedc8 = v8385;

    // 0x1426bf88c: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x1426bf8d8: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v8608;

    // 0x1426bf942: cmp r10, r15
    *(bytes<0>*)<sym> = 0xffffff88d48c6c6c;

    // 0x1426bf98c: cmp dx, si
    *(bytes<0>*)<sym> = 0x1;

    // 0x1426bf9a6: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426bfb75: mov qword ptr [rdi + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0x95;
    *(uint8_t*)0x7fff001ff00e = 0x37;
    *(uint8_t*)0x7fff001ff00d = 0x66;
    *(uint8_t*)0x7fff001ff00c = 0x91;
    *(uint8_t*)0x7fff001ff00b = 0xa7;
    *(uint8_t*)0x7fff001ff00a = 0x60;
    *(uint8_t*)0x7fff001ff009 = 0xd9;
    *(uint64_t*)0x7fff001ff008 = v8990;

    // 0x1426bfb8f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xda998da3e69e3d0a;

    // 0x1426bfc94: mov qword ptr [rsi], r11
    *(uint8_t*)0x7fff001fee47 = 0x84;
    *(uint8_t*)0x7fff001fee46 = 0xba;
    *(uint8_t*)0x7fff001fee45 = 0x3b;
    *(uint8_t*)0x7fff001fee44 = 0x92;
    *(uint8_t*)0x7fff001fee43 = 0x9f;
    *(uint8_t*)0x7fff001fee42 = 0xc7;
    *(uint8_t*)0x7fff001fee41 = 0xa2;
    *(uint64_t*)0x7fff001fee40 = v9746;

    // 0x1426bfc9e: mov qword ptr [rsi + 8], r12
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x32;
    *(uint8_t*)0x7fff001fee49 = 0xd5;
    *(uint64_t*)0x7fff001fee48 = v9759;

    // 0x1426bfca6: mov qword ptr [rsi + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = t197;
    *(uint8_t*)0x7fff001fee8e = t198;
    *(uint8_t*)0x7fff001fee8d = t199;
    *(uint8_t*)0x7fff001fee8c = t200;
    *(uint8_t*)0x7fff001fee8b = t201;
    *(uint8_t*)0x7fff001fee8a = t202;
    *(uint8_t*)0x7fff001fee89 = t203;
    *(uint64_t*)0x7fff001fee88 = v9772;

    // 0x1426bfcb1: mov qword ptr [rsi + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t204;
    *(uint8_t*)0x7fff001fee96 = t205;
    *(uint8_t*)0x7fff001fee95 = t206;
    *(uint8_t*)0x7fff001fee94 = t207;
    *(uint8_t*)0x7fff001fee93 = t208;
    *(uint8_t*)0x7fff001fee92 = t209;
    *(uint8_t*)0x7fff001fee91 = t210;
    *(uint64_t*)0x7fff001fee90 = v9785;

    // 0x1426bfcbc: mov qword ptr [rsi + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9798;

    // 0x1426bfcc3: mov qword ptr [rsi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x95;
    *(uint8_t*)0x7fff001fef36 = 0x37;
    *(uint8_t*)0x7fff001fef35 = 0x66;
    *(uint8_t*)0x7fff001fef34 = 0x91;
    *(uint8_t*)0x7fff001fef33 = 0xa7;
    *(uint8_t*)0x7fff001fef32 = 0x60;
    *(uint8_t*)0x7fff001fef31 = 0xd9;
    *(uint64_t*)0x7fff001fef30 = v9105;

    // 0x1426bfcca: mov qword ptr [rsi + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t211;
    *(uint8_t*)0x7fff001fef3e = t212;
    *(uint8_t*)0x7fff001fef3d = t213;
    *(uint8_t*)0x7fff001fef3c = t214;
    *(uint8_t*)0x7fff001fef3b = t215;
    *(uint8_t*)0x7fff001fef3a = t216;
    *(uint8_t*)0x7fff001fef39 = t217;
    *(uint64_t*)0x7fff001fef38 = v9129;

    // 0x1426bfcd1: mov qword ptr [rsi + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t218;
    *(uint8_t*)0x7fff001fef46 = t219;
    *(uint8_t*)0x7fff001fef45 = t220;
    *(uint8_t*)0x7fff001fef44 = t221;
    *(uint8_t*)0x7fff001fef43 = t222;
    *(uint8_t*)0x7fff001fef42 = t223;
    *(uint8_t*)0x7fff001fef41 = t224;
    *(uint64_t*)0x7fff001fef40 = v9601;

    // 0x1426bfcd8: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t225;
    *(uint8_t*)0x7fff001fef9e = t226;
    *(uint8_t*)0x7fff001fef9d = t227;
    *(uint8_t*)0x7fff001fef9c = t228;
    *(uint8_t*)0x7fff001fef9b = t229;
    *(uint8_t*)0x7fff001fef9a = t230;
    *(uint8_t*)0x7fff001fef99 = t231;
    *(uint64_t*)0x7fff001fef98 = v9652;

    // 0x1426bfd71: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x140003dc3;

    // 0x1426bfd76: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t232;
    *(uint8_t*)0x7fff001fefb6 = t233;
    *(uint8_t*)0x7fff001fefb5 = t234;
    *(uint8_t*)0x7fff001fefb4 = t235;
    *(uint8_t*)0x7fff001fefb3 = t236;
    *(uint8_t*)0x7fff001fefb2 = t237;
    *(uint8_t*)0x7fff001fefb1 = t238;
    *(uint64_t*)0x7fff001fefb0 = v9964;

    // 0x1426bfe3b: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xc9;
    *(uint8_t*)0x7fff001fefde = 0xb;
    *(uint8_t*)0x7fff001fefdd = 0x74;
    *(uint8_t*)0x7fff001fefdc = 0xe6;
    *(uint8_t*)0x7fff001fefdb = 0x76;
    *(uint8_t*)0x7fff001fefda = 0x2;
    *(uint8_t*)0x7fff001fefd9 = 0x5b;
    *(uint64_t*)0x7fff001fefd8 = v10279;

    // 0x1426bfe87: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x3;
    *(uint8_t*)0x7fff001fefe6 = 0x8e;
    *(uint8_t*)0x7fff001fefe5 = 0x8f;
    *(uint8_t*)0x7fff001fefe4 = 0xaa;
    *(uint8_t*)0x7fff001fefe3 = 0xce;
    *(uint8_t*)0x7fff001fefe2 = 0xde;
    *(uint8_t*)0x7fff001fefe1 = 0x38;
    *(uint64_t*)0x7fff001fefe0 = v10364;

    // 0x1426bfea3: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xb8;
    *(uint8_t*)0x7fff001fefee = 0xc9;
    *(uint8_t*)0x7fff001fefed = 0xbe;
    *(uint8_t*)0x7fff001fefec = 0xcc;
    *(uint8_t*)0x7fff001fefeb = 0x36;
    *(uint8_t*)0x7fff001fefea = 0xa3;
    *(uint8_t*)0x7fff001fefe9 = 0x7b;
    *(uint64_t*)0x7fff001fefe8 = v10393;

    // 0x14049385e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x38;
    *(uint64_t*)0x7fff001fee38 = 0x140493863;

    // 0x14049386b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x38;
    *(uint64_t*)0x7fff001feff8 = 0x14049386f;

    // 0x95376691a760ecec: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = 0x20;
```
