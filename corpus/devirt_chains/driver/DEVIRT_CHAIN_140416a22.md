# Devirtualized pseudocode — chain driver_140416a22

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140416a22` |
| seed | `0x60ab9b4ec64df549` |
| insns_emulated | `4000` |
| expected_insns | `857` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc0b8359e0e82c1e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 815 |
| raw mem_writes | 7189 |
| stmts after lifting | 8004 |
| constant-only writes before fold | 7373 |
| constant-only writes after fold  | 7373 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 6758 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0xc0b8359e0e82a9d2
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc0b8359e0e82c1e6
```

## CSE common sub-expressions

```
    t1 = (v2824 - v2818)
    t2 = (v3143 - v3136)
    t3 = (v3153 + v3145)
    t4 = (v3136 + v2818)
    t5 = (v3178 + v3163)
    t6 = (v2826 - v3205)
    t7 = (v3220 + v3212)
    t8 = (v3230 + v2818)
    t9 = (v3234 + v3205)
   t10 = (v5710 - v5712)
   t11 = (v5714 - v5703)
   t12 = (v5730 + v5722)
   t13 = (v5740 - v5742)
   t14 = (v5712 - v5789)
   t15 = (v5793 + v5782)
   t16 = (v5809 - v5857)
   t17 = (v5732 - v5857)
   t18 = (v5857 + v5772)
   t19 = (v5772 - v5791)
   t20 = (v6004 + v5996)
   t21 = (v6404 - v6397)
   t22 = (v6414 + v6406)
   t23 = (v6439 - v6426)
   t24 = (v6455 + v6447)
   t25 = (v6416 - v6426)
   t26 = (v6426 + v6397)
   t27 = (v6503 + v6501)
   t28 = (v6536 + v5861)
   t29 = (v6706 & 0xffffffffffff0000)
   t30 = (v6715 | v6708)
   t31 = (v6704 - v6717)
   t32 = (v6739 + v6717)
   t33 = (v6789 - v6787)
   t34 = (v6764 - v6803)
   t35 = (v6821 + v6811)
   t36 = (v6857 - v6819)
   t37 = extract<63:56>(v2048)
   t38 = extract<55:48>(v2048)
   t39 = extract<47:40>(v2048)
   t40 = extract<39:32>(v2048)
   t41 = extract<31:24>(v2048)
   t42 = extract<23:16>(v2048)
   t43 = extract<15:8>(v2048)
   t44 = extract<63:56>(v2050)
   t45 = extract<55:48>(v2050)
   t46 = extract<47:40>(v2050)
   t47 = extract<39:32>(v2050)
   t48 = extract<31:24>(v2050)
   t49 = extract<23:16>(v2050)
   t50 = extract<15:8>(v2050)
   t51 = extract<63:56>(v2054)
   t52 = extract<55:48>(v2054)
   t53 = extract<47:40>(v2054)
   t54 = extract<39:32>(v2054)
   t55 = extract<31:24>(v2054)
   t56 = extract<23:16>(v2054)
   t57 = extract<15:8>(v2054)
   t58 = extract<63:56>(v2058)
   t59 = extract<55:48>(v2058)
   t60 = extract<47:40>(v2058)
   t61 = extract<39:32>(v2058)
   t62 = extract<31:24>(v2058)
   t63 = extract<23:16>(v2058)
   t64 = extract<15:8>(v2058)
   t65 = extract<63:56>(v2056)
   t66 = extract<55:48>(v2056)
   t67 = extract<47:40>(v2056)
   t68 = extract<39:32>(v2056)
   t69 = extract<31:24>(v2056)
   t70 = extract<23:16>(v2056)
   t71 = extract<15:8>(v2056)
   t72 = extract<63:56>(v2051)
   t73 = extract<55:48>(v2051)
   t74 = extract<47:40>(v2051)
   t75 = extract<39:32>(v2051)
   t76 = extract<31:24>(v2051)
   t77 = extract<23:16>(v2051)
   t78 = extract<15:8>(v2051)
   t79 = extract<63:56>(v2053)
   t80 = extract<55:48>(v2053)
   t81 = extract<47:40>(v2053)
   t82 = extract<39:32>(v2053)
   t83 = extract<31:24>(v2053)
   t84 = extract<23:16>(v2053)
   t85 = extract<15:8>(v2053)
   t86 = extract<63:56>(v2055)
   t87 = extract<55:48>(v2055)
   t88 = extract<47:40>(v2055)
   t89 = extract<39:32>(v2055)
   t90 = extract<31:24>(v2055)
   t91 = extract<23:16>(v2055)
   t92 = extract<15:8>(v2055)
   t93 = extract<63:56>(v2057)
   t94 = extract<55:48>(v2057)
   t95 = extract<47:40>(v2057)
   t96 = extract<39:32>(v2057)
   t97 = extract<31:24>(v2057)
   t98 = extract<23:16>(v2057)
   t99 = extract<15:8>(v2057)
  t100 = extract<63:56>(v2403)
  t101 = extract<55:48>(v2403)
  t102 = extract<47:40>(v2403)
  t103 = extract<39:32>(v2403)
  t104 = extract<31:24>(v2403)
  t105 = extract<23:16>(v2403)
  t106 = extract<15:8>(v2403)
  t107 = extract<63:56>(v2059)
  t108 = extract<55:48>(v2059)
  t109 = extract<47:40>(v2059)
  t110 = extract<39:32>(v2059)
  t111 = extract<31:24>(v2059)
  t112 = extract<23:16>(v2059)
  t113 = extract<15:8>(v2059)
  t114 = extract<63:56>(v2049)
  t115 = extract<55:48>(v2049)
  t116 = extract<47:40>(v2049)
  t117 = extract<39:32>(v2049)
  t118 = extract<31:24>(v2049)
  t119 = extract<23:16>(v2049)
  t120 = extract<15:8>(v2049)
  t121 = extract<63:56>(v2805)
  t122 = extract<55:48>(v2805)
  t123 = extract<47:40>(v2805)
  t124 = extract<39:32>(v2805)
  t125 = extract<31:24>(v2805)
  t126 = extract<23:16>(v2805)
  t127 = extract<15:8>(v2805)
  t128 = extract<63:56>(v2962)
  t129 = extract<55:48>(v2962)
  t130 = extract<47:40>(v2962)
  t131 = extract<39:32>(v2962)
  t132 = extract<31:24>(v2962)
  t133 = extract<23:16>(v2962)
  t134 = extract<15:8>(v2962)
  t135 = extract<63:56>(v2992)
  t136 = extract<55:48>(v2992)
  t137 = extract<47:40>(v2992)
  t138 = extract<39:32>(v2992)
  t139 = extract<31:24>(v2992)
  t140 = extract<23:16>(v2992)
  t141 = extract<15:8>(v2992)
  t142 = extract<63:56>(v3005)
  t143 = extract<55:48>(v3005)
  t144 = extract<47:40>(v3005)
  t145 = extract<39:32>(v3005)
  t146 = extract<31:24>(v3005)
  t147 = extract<23:16>(v3005)
  t148 = extract<15:8>(v3005)
  t149 = extract<63:56>(v3018)
  t150 = extract<55:48>(v3018)
  t151 = extract<47:40>(v3018)
  t152 = extract<39:32>(v3018)
  t153 = extract<31:24>(v3018)
  t154 = extract<23:16>(v3018)
  t155 = extract<15:8>(v3018)
  t156 = extract<63:56>(v3031)
  t157 = extract<55:48>(v3031)
  t158 = extract<47:40>(v3031)
  t159 = extract<39:32>(v3031)
  t160 = extract<31:24>(v3031)
  t161 = extract<23:16>(v3031)
  t162 = extract<15:8>(v3031)
  t163 = extract<63:56>(v2818)
  t164 = extract<55:48>(v2818)
  t165 = extract<47:40>(v2818)
  t166 = extract<39:32>(v2818)
  t167 = extract<31:24>(v2818)
  t168 = extract<23:16>(v2818)
  t169 = extract<15:8>(v2818)
  t170 = extract<63:56>(v5861)
  t171 = extract<55:48>(v5861)
  t172 = extract<47:40>(v5861)
  t173 = extract<39:32>(v5861)
  t174 = extract<31:24>(v5861)
  t175 = extract<23:16>(v5861)
  t176 = extract<15:8>(v5861)
  t177 = extract<63:56>(v5880)
  t178 = extract<55:48>(v5880)
  t179 = extract<47:40>(v5880)
  t180 = extract<39:32>(v5880)
  t181 = extract<31:24>(v5880)
  t182 = extract<23:16>(v5880)
  t183 = extract<15:8>(v5880)
  t184 = extract<63:56>(v5937)
  t185 = extract<55:48>(v5937)
  t186 = extract<47:40>(v5937)
  t187 = extract<39:32>(v5937)
  t188 = extract<31:24>(v5937)
  t189 = extract<23:16>(v5937)
  t190 = extract<15:8>(v5937)
  t191 = extract<63:56>(v5956)
  t192 = extract<55:48>(v5956)
  t193 = extract<47:40>(v5956)
  t194 = extract<39:32>(v5956)
  t195 = extract<31:24>(v5956)
  t196 = extract<23:16>(v5956)
  t197 = extract<15:8>(v5956)
  t198 = extract<63:56>(v6359)
  t199 = extract<55:48>(v6359)
  t200 = extract<47:40>(v6359)
  t201 = extract<39:32>(v6359)
  t202 = extract<31:24>(v6359)
  t203 = extract<23:16>(v6359)
  t204 = extract<15:8>(v6359)
  t205 = extract<63:56>(v6517)
  t206 = extract<55:48>(v6517)
  t207 = extract<47:40>(v6517)
  t208 = extract<39:32>(v6517)
  t209 = extract<31:24>(v6517)
  t210 = extract<23:16>(v6517)
  t211 = extract<15:8>(v6517)
  t212 = extract<63:56>(v6572)
  t213 = extract<55:48>(v6572)
  t214 = extract<47:40>(v6572)
  t215 = extract<39:32>(v6572)
  t216 = extract<31:24>(v6572)
  t217 = extract<23:16>(v6572)
  t218 = extract<15:8>(v6572)
  t219 = extract<63:56>(v6743)
  t220 = extract<55:48>(v6743)
  t221 = extract<47:40>(v6743)
  t222 = extract<39:32>(v6743)
  t223 = extract<31:24>(v6743)
  t224 = extract<23:16>(v6743)
  t225 = extract<15:8>(v6743)
  t226 = extract<63:56>(v6931)
  t227 = extract<55:48>(v6931)
  t228 = extract<47:40>(v6931)
  t229 = extract<39:32>(v6931)
  t230 = extract<31:24>(v6931)
  t231 = extract<23:16>(v6931)
  t232 = extract<15:8>(v6931)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14173a8ed: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14291c9c8: mov rbp, rsp
    rbp = v2770;

    // 0x14291c9d2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14291c9da: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14291c9e3: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x14291c9e8: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14291c9f7: mov rax, rcx
    rax = v2822;

    // 0x14291c9fa: sub rax, r10
    rax = t1;

    // 0x14291ca10: mov r8, rdi
    r8 = v2851;

    // 0x14291ca26: mov r15, rdi
    r15 = v2872;

    // 0x14291ca47: mov rdx, rdi
    rdx = v2904;

    // 0x14291ca4a: or rdx, r8
    rdx = v2917;

    // 0x14291ca4d: mov r14, r8
    r14 = v2853;

    // 0x14291ca54: mov rdi, rdx
    rdi = v2919;

    // 0x14291ca57: imul rdi, rax
    rdi = v2826;

    // 0x14291ca69: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x14291ca75: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14291ca7d: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14291ca8c: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x14291ca94: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x14291caa3: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x14291caaf: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x14291cabe: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x14291cadf: mov rbx, r9
    rbx = v2975;

    // 0x14291cae5: mov r8, rcx
    r8 = v3060;

    // 0x14291caf8: imul r9, rdx
    r9 = v3080;

    // 0x14291cb25: mov r8, rax
    r8 = v2826;

    // 0x14291cb28: sub r8, rdi
    r8 = t2;

    // 0x14291cb35: add r9, r8
    r9 = t3;

    // 0x14291cb38: imul r9, rdx
    r9 = v3155;

    // 0x14291cb43: add rdi, r10
    rdi = t4;

    // 0x14291cb46: add rdi, r9
    rdi = t5;

    // 0x14291cb64: sub rax, rdi
    rax = t6;

    // 0x14291cb71: add r8, rax
    r8 = t7;

    // 0x14291cb74: imul r8, rdx
    r8 = v3222;

    // 0x14291cb78: add r8, r10
    r8 = t8;

    // 0x14291cb7b: add r8, rdi
    r8 = t9;

    // 0x14291cbf1: add rdx, r8
    rdx = v3283;

    // 0x14291cc0b: sub rcx, r8
    rcx = v3384;

    // 0x14291cc1e: add rdx, r8
    rdx = v3410;

    // 0x14291cc25: add rdx, rdi
    rdx = v3418;

    // 0x14291cc2d: mov rax, r11
    rax = v2990;

    // 0x14291cc30: mov r15, r11
    r15 = v2990;

    // 0x14291cc36: mov r14, r11
    r14 = v2990;

    // 0x14291cc47: mov rcx, rbx
    rcx = v3467;

    // 0x14291cc55: mov r11, rdi
    r11 = v3480;

    // 0x14291cc63: add r11, r9
    r11 = v3493;

    // 0x14291cc66: mov r10, r11
    r10 = v3497;

    // 0x14291cc69: add r11, rcx
    r11 = v3473;

    // 0x14291cc80: add r12, r12
    r12 = v3528;

    // 0x14291cc8d: add rcx, r11
    rcx = v3543;

    // 0x14291cc90: mov r8, rcx
    r8 = v3545;

    // 0x14291cc93: sub rcx, r12
    rcx = v3545;

    // 0x14291cc9d: mov r12, rax
    r12 = v3440;

    // 0x14291ccd5: mov r14, r11
    r14 = v3507;

    // 0x14291cce8: mov r12, rbx
    r12 = v3639;

    // 0x14291cd4d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2977;

    // 0x14291cd75: sub r9, r8
    r9 = v3861;

    // 0x14291cd8a: add rdi, r12
    rdi = v3797;

    // 0x14291cd8d: add rdi, r8
    rdi = v3895;

    // 0x14291cd9a: mov r10, rax
    r10 = v3440;

    // 0x14291cd9d: xor r10, r8
    r10 = v3911;

    // 0x14291cda4: mov rcx, r10
    rcx = v3922;

    // 0x14291cdab: mov r9, r10
    r9 = v3922;

    // 0x14291cdbf: mov rbx, rax
    rbx = v3440;

    // 0x14291cdc2: xor rbx, r11
    rbx = v3951;

    // 0x14291cdc9: mov rcx, rbx
    rcx = v3962;

    // 0x14291cdd0: mov r14, rbx
    r14 = v3962;

    // 0x14291cdf2: mov r11, rax
    r11 = v3440;

    // 0x14291cdf5: xor r11, r10
    r11 = v4013;

    // 0x14291cdfc: mov rcx, r11
    rcx = v4024;

    // 0x14291ce03: mov r8, r11
    r8 = v4024;

    // 0x14291ce21: mov r11, rax
    r11 = v3440;

    // 0x14291ce24: xor r11, r10
    r11 = v4071;

    // 0x14291ce2b: mov rcx, r11
    rcx = v4082;

    // 0x14291ce32: mov rbx, r11
    rbx = v4082;

    // 0x14291ce86: mov r11, rax
    r11 = v3440;

    // 0x14291ce89: xor r11, r10
    r11 = v4191;

    // 0x14291ce90: mov rcx, r11
    rcx = v4202;

    // 0x14291ce97: mov r14, r11
    r14 = v4202;

    // 0x14291cec2: mov r12, rcx
    r12 = v4263;

    // 0x14291ced3: mov rbx, rax
    rbx = v3440;

    // 0x14291ced6: xor rbx, r11
    rbx = v4283;

    // 0x14291cedd: mov rcx, rbx
    rcx = v4294;

    // 0x14291cee4: mov r10, rbx
    r10 = v4294;

    // 0x14291cef8: mov r15, rax
    r15 = v3440;

    // 0x14291cefb: xor r15, r14
    r15 = v4323;

    // 0x14291cf02: mov rcx, r15
    rcx = v4334;

    // 0x14291cf09: mov r9, r15
    r9 = v4334;

    // 0x14291cf3b: mov r15, rax
    r15 = v3440;

    // 0x14291cf3e: mov rbx, rax
    rbx = v3440;

    // 0x14291cf41: xor rbx, r10
    rbx = v4401;

    // 0x14291cf48: mov rcx, rbx
    rcx = v4414;

    // 0x14291cf4f: mov r14, rbx
    r14 = v4414;

    // 0x14291cf87: sub r10, r8
    r10 = v4494;

    // 0x14291cf9e: mov r14, r15
    r14 = v4403;

    // 0x14291cfa1: mov r12, r15
    r12 = v4403;

    // 0x14291cfa4: xor r14, r11
    r14 = v4517;

    // 0x14291cfab: mov rcx, r14
    rcx = v4530;

    // 0x14291cfb2: mov r15, r14
    r15 = v4530;

    // 0x14291cfb9: shr r15, cl
    r15 = v4545;

    // 0x14291cff2: mov r11, rcx
    r11 = v4613;

    // 0x14291d003: mov rdx, r12
    rdx = v4521;

    // 0x14291d006: mov r15, r12
    r15 = v4521;

    // 0x14291d009: xor rdx, rax
    rdx = v4633;

    // 0x14291d010: mov rcx, rdx
    rcx = v4646;

    // 0x14291d017: mov rdi, rdx
    rdi = v4646;

    // 0x14291d02b: add r10, r8
    r10 = v4470;

    // 0x14291d02e: sub rdi, r10
    rdi = v4686;

    // 0x14291d04c: mov r9, qword ptr [rbp - 0x80]
    r9 = v3121;

    // 0x14291d050: mov r8, r9
    r8 = v4725;

    // 0x14291d05a: mov rcx, r8
    rcx = v4736;

    // 0x14291d061: mov rdx, r8
    rdx = v4736;

    // 0x14291d06b: add r14, r10
    r14 = v4693;

    // 0x14291d07f: mov r8, r9
    r8 = v4725;

    // 0x14291d082: mov r11, r9
    r11 = v4725;

    // 0x14291d08c: mov rcx, r8
    rcx = v4797;

    // 0x14291d093: mov r9, r8
    r9 = v4797;

    // 0x14291d0be: mov r9, r11
    r9 = v4788;

    // 0x14291d0c8: mov rcx, r9
    rcx = v4864;

    // 0x14291d0cf: mov r10, r9
    r10 = v4864;

    // 0x14291d0f0: mov r12, rsi
    r12 = v2820;

    // 0x14291d0fe: mov r9, qword ptr [rbp - 8]
    r9 = v2872;

    // 0x14291d10f: sub rdi, r14
    rdi = v4946;

    // 0x14291d133: mov r8, r11
    r8 = v4788;

    // 0x14291d13d: mov rcx, r8
    rcx = v5000;

    // 0x14291d144: mov r9, r8
    r9 = v5000;

    // 0x14291d16b: mov r10, rsi
    r10 = v5064;

    // 0x14291d178: mov r8, r11
    r8 = v4788;

    // 0x14291d182: mov rcx, r8
    rcx = v5079;

    // 0x14291d189: mov r9, r8
    r9 = v5079;

    // 0x14291d199: mov r13, r10
    r13 = v5110;

    // 0x14291d1aa: sub r9, r14
    r9 = v5141;

    // 0x14291d1ad: sub r9, rdi
    r9 = v5148;

    // 0x14291d1c7: mov rax, r15
    rax = v4637;

    // 0x14291d1ca: mov r10, r15
    r10 = v4637;

    // 0x14291d1cd: xor r10, rdx
    r10 = v5174;

    // 0x14291d1d4: mov rcx, r10
    rcx = v5187;

    // 0x14291d1db: mov r9, r10
    r9 = v5187;

    // 0x14291d1ef: mov rbx, r15
    rbx = v4637;

    // 0x14291d1f2: xor rbx, r11
    rbx = v5216;

    // 0x14291d1f9: mov rcx, rbx
    rcx = v5227;

    // 0x14291d200: mov r8, rbx
    r8 = v5227;

    // 0x14291d232: mov r10, r15
    r10 = v4637;

    // 0x14291d235: xor r10, r9
    r10 = v5294;

    // 0x14291d23c: mov rcx, r10
    rcx = v5305;

    // 0x14291d243: mov r11, r10
    r11 = v5305;

    // 0x14291d268: mov r10, qword ptr [rbp - 0x18]
    r10 = v2853;

    // 0x14291d276: add r15, r14
    r15 = v4765;

    // 0x14291d283: sub r9, r15
    r9 = v5386;

    // 0x14291d2a8: mov r10, rax
    r10 = v5176;

    // 0x14291d2b2: xor r10, rdx
    r10 = v5429;

    // 0x14291d2b9: mov rcx, r10
    rcx = v5451;

    // 0x14291d2c0: mov r11, r10
    r11 = v5451;

    // 0x14291d2f0: xor rax, r10
    rax = v5517;

    // 0x14291d2f7: mov rcx, rax
    rcx = v5526;

    // 0x14291d2fe: mov r13, rax
    r13 = v5526;

    // 0x14291d30b: mov rbx, rdx
    rbx = v5515;

    // 0x14291d31e: mov rcx, r13
    rcx = v5588;

    // 0x14291d321: sub rcx, r14
    rcx = v5595;

    // 0x14291d324: sub rcx, rdi
    rcx = v5597;

    // 0x14291d327: sub rcx, rsi
    rcx = v5605;

    // 0x14291d32a: sub rcx, r9
    rcx = v5613;

    // 0x14291d33a: mov rcx, r15
    rcx = v5378;

    // 0x14291d33d: add rcx, qword ptr [rbp - 0x40]
    rcx = v2792;

    // 0x14291d341: add rcx, r9
    rcx = v5641;

    // 0x14291d355: add rcx, rax
    rcx = v5663;

    // 0x14291d36d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2818;

    // 0x14291d374: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3058;

    // 0x14291d378: sub rcx, rdi
    rcx = t10;

    // 0x14291d37b: sub rcx, rax
    rcx = t11;

    // 0x14291d388: add rdx, rcx
    rdx = t12;

    // 0x14291d38b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2805;

    // 0x14291d38f: mov r11, qword ptr [rbp - 0x38]
    r11 = v3005;

    // 0x14291d393: sub rcx, r11
    rcx = t13;

    // 0x14291d396: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4263;

    // 0x14291d39a: mov rsi, rbx
    rsi = v5752;

    // 0x14291d3a1: mov r15, rcx
    r15 = v5744;

    // 0x14291d3c1: lea r8, [rsi + r11]
    r8 = v5742;

    // 0x14291d3c5: mov rcx, r11
    rcx = v5742;

    // 0x14291d3c8: sub rdi, r8
    rdi = t14;

    // 0x14291d3cb: add rdi, r9
    rdi = t15;

    // 0x14291d3e3: mov r12, qword ptr [rbp - 0x68]
    r12 = v4613;

    // 0x14291d3e7: or r14, r12
    r14 = v5830;

    // 0x14291d3ee: imul r14, rdx
    r14 = v5732;

    // 0x14291d3f2: sub r9, r14
    r9 = t16;

    // 0x14291d3f9: sub rdx, r14
    rdx = t17;

    // 0x14291d400: add r14, r10
    r14 = t18;

    // 0x14291d403: sub r10, rcx
    r10 = t19;

    // 0x14291d406: sub r10, rsi
    r10 = v5907;

    // 0x14291d409: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4476;

    // 0x14291d411: add rsi, r10
    rsi = v5925;

    // 0x14291d414: sub r15, rsi
    r15 = v5760;

    // 0x14291d41b: lea rax, [r8 + r10]
    rax = v5789;

    // 0x14291d423: sub rdi, r10
    rdi = v5801;

    // 0x14291d426: mov rax, r15
    rax = v5937;

    // 0x14291d434: mov r9, r12
    r9 = v5837;

    // 0x14291d437: sub rdi, rax
    rdi = v5969;

    // 0x14291d444: add r12, rdi
    r12 = t20;

    // 0x14291d447: mov rax, qword ptr [rbp - 0x20]
    rax = v4147;

    // 0x14291d44e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2792;

    // 0x14291d466: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5396;

    // 0x14291d471: sub r13, r10
    r13 = v6016;

    // 0x14291d481: mov rdi, rax
    rdi = v6071;

    // 0x14291d49c: add rdx, rax
    rdx = v6087;

    // 0x14291d4aa: sub rax, rdx
    rax = v6083;

    // 0x14291d4b7: add rcx, rax
    rcx = v6120;

    // 0x14291d4c5: sub rax, rcx
    rax = v6112;

    // 0x14291d4d2: add rcx, rax
    rcx = v6153;

    // 0x14291d4d5: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4956;

    // 0x14291d4e7: sub rax, rcx
    rax = v6145;

    // 0x14291d4f4: add r15, rax
    r15 = v6188;

    // 0x14291d4f7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5110;

    // 0x14291d4ff: sub rax, r15
    rax = v6180;

    // 0x14291d50c: add rbx, rax
    rbx = v6212;

    // 0x14291d513: sub rax, rbx
    rax = v6204;

    // 0x14291d520: add rcx, rax
    rcx = v6234;

    // 0x14291d523: mov rax, qword ptr [rbp - 0x18]
    rax = v5559;

    // 0x14291d53d: or rax, rsi
    rax = v6055;

    // 0x14291d540: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5956;

    // 0x14291d544: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5979;

    // 0x14291d54b: add rsi, rdi
    rsi = v6283;

    // 0x14291d54e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5937;

    // 0x14291d552: sub rcx, rdi
    rcx = v6295;

    // 0x14291d559: add rsi, r12
    rsi = v6287;

    // 0x14291d55c: sub rcx, r12
    rcx = v6297;

    // 0x14291d563: or r11, qword ptr [rbp - 0xf0]
    r11 = v2904;

    // 0x14291d56a: or r11, rax
    r11 = v6332;

    // 0x14291d56d: mov r12, rax
    r12 = v6276;

    // 0x14291d570: or r12, rdx
    r12 = v6198;

    // 0x14291d577: add rcx, rsi
    rcx = v6309;

    // 0x14291d57a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2673;

    // 0x14291d581: mov rax, qword ptr [rbp - 8]
    rax = v5671;

    // 0x14291d596: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4920;

    // 0x14291d59d: mov rax, qword ptr [rbp - 0xf8]
    rax = v2962;

    // 0x14291d5a4: sub rax, rsi
    rax = t21;

    // 0x14291d5b1: add rdx, rax
    rdx = t22;

    // 0x14291d5b4: mov rax, qword ptr [rbp - 0x10]
    rax = v5839;

    // 0x14291d5b8: imul rax, rdx
    rax = v6416;

    // 0x14291d5cc: sub rcx, rax
    rcx = t23;

    // 0x14291d5d9: add rdi, rcx
    rdi = t24;

    // 0x14291d5dc: sub rdx, rax
    rdx = t25;

    // 0x14291d5df: add rax, rsi
    rax = t26;

    // 0x14291d5e6: sub rdx, rdi
    rdx = v6465;

    // 0x14291d5e9: add rax, rdi
    rax = v6473;

    // 0x14291d5ec: mov rcx, rax
    rcx = v6493;

    // 0x14291d5f9: add rax, rcx
    rax = t27;

    // 0x14291d600: add rax, rdx
    rax = v6505;

    // 0x14291d611: add rax, qword ptr [rbp - 0x28]
    rax = t28;

    // 0x14291d619: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5880;

    // 0x14291d61d: sub rcx, rax
    rcx = v6550;

    // 0x14291d620: add r14, rax
    r14 = v5899;

    // 0x14291d627: add r14, rcx
    r14 = v6560;

    // 0x14291d62e: mov r14, qword ptr [rbp - 0x70]
    r14 = v4263;

    // 0x14291d632: mov rax, r14
    rax = v6591;

    // 0x14291d635: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4476;

    // 0x14291d639: or rax, rdi
    rax = v6595;

    // 0x14291d63c: or rax, r9
    rax = v5994;

    // 0x14291d63f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5176;

    // 0x14291d646: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3797;

    // 0x14291d654: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3121;

    // 0x14291d65b: add rcx, rax
    rcx = v6613;

    // 0x14291d65e: sub rsi, rax
    rsi = v6629;

    // 0x14291d661: sub rdx, rax
    rdx = v6615;

    // 0x14291d668: add rcx, rsi
    rcx = v6637;

    // 0x14291d66b: sub rdx, rsi
    rdx = v6653;

    // 0x14291d672: add rdx, rcx
    rdx = v6665;

    // 0x14291d67c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2992;

    // 0x14291d683: mov rax, rdx
    rax = v6704;

    // 0x14291d686: and rax, 0xffffffffffff0000
    rax = t29;

    // 0x14291d690: or rcx, rax
    rcx = t30;

    // 0x14291d693: or r11, qword ptr [rbp - 0x60]
    r11 = v6339;

    // 0x14291d697: sub rdx, rcx
    rdx = t31;

    // 0x14291d69a: imul r11, rdx
    r11 = v6731;

    // 0x14291d69e: add r11, rcx
    r11 = t32;

    // 0x14291d6c7: mov rcx, r14
    rcx = v6591;

    // 0x14291d6ce: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2818;

    // 0x14291d6d5: mov r9, qword ptr [rbp - 0x108]
    r9 = v3031;

    // 0x14291d6dc: sub r9, rdx
    r9 = t33;

    // 0x14291d6e3: add rdx, rcx
    rdx = v6787;

    // 0x14291d6e6: sub rax, rdx
    rax = t34;

    // 0x14291d6e9: mov rsi, rdx
    rsi = v6803;

    // 0x14291d6f6: add rdx, rax
    rdx = t35;

    // 0x14291d6fd: add rcx, rdx
    rcx = v6831;

    // 0x14291d700: sub r9, rcx
    r9 = v6791;

    // 0x14291d703: mov rax, r9
    rax = v6843;

    // 0x14291d70b: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3018;

    // 0x14291d712: sub rcx, rsi
    rcx = t36;

    // 0x14291d715: sub rcx, rdx
    rcx = v6859;

    // 0x14291d718: sub rcx, rax
    rcx = v6867;

    // 0x14291d71f: sub r9, rax
    r9 = v6843;

    // 0x14291d722: sub r9, rcx
    r9 = v6887;

    // 0x14291d729: add rdx, rsi
    rdx = v6819;

    // 0x14291d72c: add rdx, rax
    rdx = v6907;

    // 0x14291d72f: add rdx, rcx
    rdx = v6915;

    // 0x14291d732: add rdx, r9
    rdx = v6923;

    // 0x14291d73c: add r10, qword ptr [rbp - 0x20]
    r10 = v6026;

    // 0x14291d74d: add rax, qword ptr [rbp - 0x98]
    rax = v6960;

    // 0x14291d770: mov rax, r11
    rax = v6783;

    // 0x14291d773: add rax, qword ptr [rbp - 0x88]
    rax = v2977;

    // 0x14291d77a: add rax, qword ptr [rbp - 0xc0]
    rax = v7010;

    // 0x14291d781: add rax, qword ptr [rbp - 0xb8]
    rax = v7018;

    // 0x14291d788: add rax, qword ptr [rbp - 0xb0]
    rax = v7026;

    // 0x14291d78f: add rax, r15
    rax = v7034;

    // 0x14291d792: add rax, rbx
    rax = v7042;

    // 0x14291d795: add rax, qword ptr [rbp - 0xa8]
    rax = v7050;

    // 0x14291d79c: mov rcx, rax
    rcx = v7058;

    // 0x14291d7b0: mov r12, r8
    r12 = v6367;

    // 0x14291d7ba: pop rbp
    rbp = v2057;

    // 0x1403f0e58: mov rsp, r12
    rsp = v7086;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6359;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6517;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6572;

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
    rax = v6685;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6743;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6931;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f0e68: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t37;
    *(uint8_t*)0x7fff001fee4e = t38;
    *(uint8_t*)0x7fff001fee4d = t39;
    *(uint8_t*)0x7fff001fee4c = t40;
    *(uint8_t*)0x7fff001fee4b = t41;
    *(uint8_t*)0x7fff001fee4a = t42;
    *(uint8_t*)0x7fff001fee49 = t43;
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
    *(uint8_t*)0x7fff001fee77 = t44;
    *(uint8_t*)0x7fff001fee76 = t45;
    *(uint8_t*)0x7fff001fee75 = t46;
    *(uint8_t*)0x7fff001fee74 = t47;
    *(uint8_t*)0x7fff001fee73 = t48;
    *(uint8_t*)0x7fff001fee72 = t49;
    *(uint8_t*)0x7fff001fee71 = t50;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t51;
    *(uint8_t*)0x7fff001fee96 = t52;
    *(uint8_t*)0x7fff001fee95 = t53;
    *(uint8_t*)0x7fff001fee94 = t54;
    *(uint8_t*)0x7fff001fee93 = t55;
    *(uint8_t*)0x7fff001fee92 = t56;
    *(uint8_t*)0x7fff001fee91 = t57;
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
    *(uint8_t*)0x7fff001feecf = t58;
    *(uint8_t*)0x7fff001feece = t59;
    *(uint8_t*)0x7fff001feecd = t60;
    *(uint8_t*)0x7fff001feecc = t61;
    *(uint8_t*)0x7fff001feecb = t62;
    *(uint8_t*)0x7fff001feeca = t63;
    *(uint8_t*)0x7fff001feec9 = t64;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t65;
    *(uint8_t*)0x7fff001fee26 = t66;
    *(uint8_t*)0x7fff001fee25 = t67;
    *(uint8_t*)0x7fff001fee24 = t68;
    *(uint8_t*)0x7fff001fee23 = t69;
    *(uint8_t*)0x7fff001fee22 = t70;
    *(uint8_t*)0x7fff001fee21 = t71;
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
    *(uint8_t*)0x7fff001fef2f = t72;
    *(uint8_t*)0x7fff001fef2e = t73;
    *(uint8_t*)0x7fff001fef2d = t74;
    *(uint8_t*)0x7fff001fef2c = t75;
    *(uint8_t*)0x7fff001fef2b = t76;
    *(uint8_t*)0x7fff001fef2a = t77;
    *(uint8_t*)0x7fff001fef29 = t78;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t79;
    *(uint8_t*)0x7fff001fef3e = t80;
    *(uint8_t*)0x7fff001fef3d = t81;
    *(uint8_t*)0x7fff001fef3c = t82;
    *(uint8_t*)0x7fff001fef3b = t83;
    *(uint8_t*)0x7fff001fef3a = t84;
    *(uint8_t*)0x7fff001fef39 = t85;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t86;
    *(uint8_t*)0x7fff001fef46 = t87;
    *(uint8_t*)0x7fff001fef45 = t88;
    *(uint8_t*)0x7fff001fef44 = t89;
    *(uint8_t*)0x7fff001fef43 = t90;
    *(uint8_t*)0x7fff001fef42 = t91;
    *(uint8_t*)0x7fff001fef41 = t92;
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
    *(uint8_t*)0x7fff001fef67 = t93;
    *(uint8_t*)0x7fff001fef66 = t94;
    *(uint8_t*)0x7fff001fef65 = t95;
    *(uint8_t*)0x7fff001fef64 = t96;
    *(uint8_t*)0x7fff001fef63 = t97;
    *(uint8_t*)0x7fff001fef62 = t98;
    *(uint8_t*)0x7fff001fef61 = t99;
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
    *(uint8_t*)0x7fff001fef97 = t100;
    *(uint8_t*)0x7fff001fef96 = t101;
    *(uint8_t*)0x7fff001fef95 = t102;
    *(uint8_t*)0x7fff001fef94 = t103;
    *(uint8_t*)0x7fff001fef93 = t104;
    *(uint8_t*)0x7fff001fef92 = t105;
    *(uint8_t*)0x7fff001fef91 = t106;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t107;
    *(uint8_t*)0x7fff001fef9e = t108;
    *(uint8_t*)0x7fff001fef9d = t109;
    *(uint8_t*)0x7fff001fef9c = t110;
    *(uint8_t*)0x7fff001fef9b = t111;
    *(uint8_t*)0x7fff001fef9a = t112;
    *(uint8_t*)0x7fff001fef99 = t113;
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
    *(uint8_t*)0x7fff001fefb7 = t114;
    *(uint8_t*)0x7fff001fefb6 = t115;
    *(uint8_t*)0x7fff001fefb5 = t116;
    *(uint8_t*)0x7fff001fefb4 = t117;
    *(uint8_t*)0x7fff001fefb3 = t118;
    *(uint8_t*)0x7fff001fefb2 = t119;
    *(uint8_t*)0x7fff001fefb1 = t120;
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

    // 0x140416a39: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14173a8fe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14173a90f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14291c9c7: push rbp
    *(uint8_t*)0x7fff001fee37 = t93;
    *(uint8_t*)0x7fff001fee36 = t94;
    *(uint8_t*)0x7fff001fee35 = t95;
    *(uint8_t*)0x7fff001fee34 = t96;
    *(uint8_t*)0x7fff001fee33 = t97;
    *(uint8_t*)0x7fff001fee32 = t98;
    *(uint8_t*)0x7fff001fee31 = t99;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14291c9d6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xa3;
    *(uint8_t*)0x7fff001fedf6 = 0xf4;
    *(uint8_t*)0x7fff001fedf5 = 0x34;
    *(uint8_t*)0x7fff001fedf4 = 0xf2;
    *(uint8_t*)0x7fff001fedf3 = 0x9c;
    *(uint8_t*)0x7fff001fedf2 = 0x68;
    *(uint8_t*)0x7fff001fedf1 = 0x2d;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x14291c9df: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t121;
    *(uint8_t*)0x7fff001fedee = t122;
    *(uint8_t*)0x7fff001feded = t123;
    *(uint8_t*)0x7fff001fedec = t124;
    *(uint8_t*)0x7fff001fedeb = t125;
    *(uint8_t*)0x7fff001fedea = t126;
    *(uint8_t*)0x7fff001fede9 = t127;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x14291ca09: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x9f6404a2739244c0;

    // 0x14291ca1f: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xc225d8620a7ed3c0;

    // 0x14291ca29: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2872;

    // 0x14291ca39: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xc225d8620a7ed3bf;

    // 0x14291ca40: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2904;

    // 0x14291ca50: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2853;

    // 0x14291ca6e: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t128;
    *(uint8_t*)0x7fff001fed3e = t129;
    *(uint8_t*)0x7fff001fed3d = t130;
    *(uint8_t*)0x7fff001fed3c = t131;
    *(uint8_t*)0x7fff001fed3b = t132;
    *(uint8_t*)0x7fff001fed3a = t133;
    *(uint8_t*)0x7fff001fed39 = t134;
    *(uint64_t*)0x7fff001fed38 = v2962;

    // 0x14291ca85: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2977;

    // 0x14291ca9c: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t135;
    *(uint8_t*)0x7fff001fed36 = t136;
    *(uint8_t*)0x7fff001fed35 = t137;
    *(uint8_t*)0x7fff001fed34 = t138;
    *(uint8_t*)0x7fff001fed33 = t139;
    *(uint8_t*)0x7fff001fed32 = t140;
    *(uint8_t*)0x7fff001fed31 = t141;
    *(uint64_t*)0x7fff001fed30 = v2992;

    // 0x14291caab: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t142;
    *(uint8_t*)0x7fff001fedfe = t143;
    *(uint8_t*)0x7fff001fedfd = t144;
    *(uint8_t*)0x7fff001fedfc = t145;
    *(uint8_t*)0x7fff001fedfb = t146;
    *(uint8_t*)0x7fff001fedfa = t147;
    *(uint8_t*)0x7fff001fedf9 = t148;
    *(uint64_t*)0x7fff001fedf8 = v3005;

    // 0x14291cab7: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t149;
    *(uint8_t*)0x7fff001fed26 = t150;
    *(uint8_t*)0x7fff001fed25 = t151;
    *(uint8_t*)0x7fff001fed24 = t152;
    *(uint8_t*)0x7fff001fed23 = t153;
    *(uint8_t*)0x7fff001fed22 = t154;
    *(uint8_t*)0x7fff001fed21 = t155;
    *(uint64_t*)0x7fff001fed20 = v3018;

    // 0x14291cac6: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t156;
    *(uint8_t*)0x7fff001fed2e = t157;
    *(uint8_t*)0x7fff001fed2d = t158;
    *(uint8_t*)0x7fff001fed2c = t159;
    *(uint8_t*)0x7fff001fed2b = t160;
    *(uint8_t*)0x7fff001fed2a = t161;
    *(uint8_t*)0x7fff001fed29 = t162;
    *(uint64_t*)0x7fff001fed28 = v3031;

    // 0x14291caff: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3058;

    // 0x14291cb14: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x68;
    *(uint64_t*)0x7fff001fedb0 = v3121;

    // 0x14291cb3c: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t163;
    *(uint8_t*)0x7fff001feda6 = t164;
    *(uint8_t*)0x7fff001feda5 = t165;
    *(uint8_t*)0x7fff001feda4 = t166;
    *(uint8_t*)0x7fff001feda3 = t167;
    *(uint8_t*)0x7fff001feda2 = t168;
    *(uint8_t*)0x7fff001feda1 = t169;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x14291cb53: mov dword ptr [r8 + rdi], r13d
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x6889;

    // 0x14291cb8c: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x1c;
    *(uint8_t*)0x7fff001fede6 = 0x8e;
    *(uint8_t*)0x7fff001fede5 = 0x81;
    *(uint8_t*)0x7fff001fede4 = 0x98;
    *(uint32_t*)0x7fff001fede4 = 0x1c8e8198;

    // 0x14291cb99: mov word ptr [rax + r8], dx
    *(uint8_t*)0x7fff001fed19 = 0x81;
    *(uint8_t*)0x7fff001fed18 = 0x98;
    *(uint16_t*)0x7fff001fed18 = 0x8198;

    // 0x14291cbb5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf4334595ffa9c731;

    // 0x14291cbc9: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xf4334595ffa9c732;

    // 0x14291cc6c: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x14291ccf2: cmp r9, r10
    *(bytes<0>*)<sym> = v3493;

    // 0x14291ccf9: cmp rbx, r10
    *(bytes<0>*)<sym> = v3639;

    // 0x14291cd16: cmp r8, r14
    *(bytes<0>*)<sym> = v3657;

    // 0x14291cd1f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14291cd57: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0xc0;
    *(uint8_t*)0x7fff001fed56 = 0xb8;
    *(uint8_t*)0x7fff001fed55 = 0x35;
    *(uint8_t*)0x7fff001fed54 = 0x9e;
    *(uint8_t*)0x7fff001fed53 = 0xe;
    *(uint8_t*)0x7fff001fed52 = 0x82;
    *(uint8_t*)0x7fff001fed51 = 0xa9;
    *(uint64_t*)0x7fff001fed50 = v3797;

    // 0x14291ce63: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v4147;

    // 0x14291ceb5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf8f0b07378c4d804;

    // 0x14291cec5: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4263;

    // 0x14291cf79: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4476;

    // 0x14291cfc6: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0xc0;
    *(uint8_t*)0x7fff001ff00e = 0xb8;
    *(uint8_t*)0x7fff001ff00d = 0x35;
    *(uint8_t*)0x7fff001ff00c = 0x9e;
    *(uint8_t*)0x7fff001ff00b = 0xe;
    *(uint8_t*)0x7fff001ff00a = 0x82;
    *(uint8_t*)0x7fff001ff009 = 0xa9;
    *(uint64_t*)0x7fff001ff008 = v3903;

    // 0x14291cfe1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8b403c71a8143674;

    // 0x14291cff5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4613;

    // 0x14291d115: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4956;

    // 0x14291d164: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xce91bf5b456d4342;

    // 0x14291d19c: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5110;

    // 0x14291d28a: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5396;

    // 0x14291d2ab: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5176;

    // 0x14291d2e0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6596c3aaab73f9f2;

    // 0x14291d310: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5559;

    // 0x14291d358: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0xf1;
    *(uint8_t*)0x7fff001fee2e = 0x4f;
    *(uint8_t*)0x7fff001fee2d = 0x66;
    *(uint8_t*)0x7fff001fee2c = 0x82;
    *(uint8_t*)0x7fff001fee2b = 0x1;
    *(uint8_t*)0x7fff001fee2a = 0x7f;
    *(uint8_t*)0x7fff001fee29 = 0x6c;
    *(uint64_t*)0x7fff001fee28 = v5671;

    // 0x14291d366: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x47;
    *(uint8_t*)0x7fff001fedde = 0xa4;
    *(uint8_t*)0x7fff001feddd = 0x39;
    *(uint8_t*)0x7fff001feddc = 0xc9;
    *(uint8_t*)0x7fff001feddb = 0xe3;
    *(uint8_t*)0x7fff001fedda = 0x71;
    *(uint8_t*)0x7fff001fedd9 = 0x11;
    *(uint64_t*)0x7fff001fedd8 = v4920;

    // 0x14291d3ea: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5839;

    // 0x14291d3f5: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t170;
    *(uint8_t*)0x7fff001fee0e = t171;
    *(uint8_t*)0x7fff001fee0d = t172;
    *(uint8_t*)0x7fff001fee0c = t173;
    *(uint8_t*)0x7fff001fee0b = t174;
    *(uint8_t*)0x7fff001fee0a = t175;
    *(uint8_t*)0x7fff001fee09 = t176;
    *(uint64_t*)0x7fff001fee08 = v5861;

    // 0x14291d3fc: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t177;
    *(uint8_t*)0x7fff001fee06 = t178;
    *(uint8_t*)0x7fff001fee05 = t179;
    *(uint8_t*)0x7fff001fee04 = t180;
    *(uint8_t*)0x7fff001fee03 = t181;
    *(uint8_t*)0x7fff001fee02 = t182;
    *(uint8_t*)0x7fff001fee01 = t183;
    *(uint64_t*)0x7fff001fee00 = v5880;

    // 0x14291d417: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t184;
    *(uint8_t*)0x7fff001fedee = t185;
    *(uint8_t*)0x7fff001feded = t186;
    *(uint8_t*)0x7fff001fedec = t187;
    *(uint8_t*)0x7fff001fedeb = t188;
    *(uint8_t*)0x7fff001fedea = t189;
    *(uint8_t*)0x7fff001fede9 = t190;
    *(uint64_t*)0x7fff001fede8 = v5937;

    // 0x14291d41f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t191;
    *(uint8_t*)0x7fff001fedfe = t192;
    *(uint8_t*)0x7fff001fedfd = t193;
    *(uint8_t*)0x7fff001fedfc = t194;
    *(uint8_t*)0x7fff001fedfb = t195;
    *(uint8_t*)0x7fff001fedfa = t196;
    *(uint8_t*)0x7fff001fedf9 = t197;
    *(uint64_t*)0x7fff001fedf8 = v5956;

    // 0x14291d42d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5979;

    // 0x14291d455: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xbc;
    *(uint8_t*)0x7fff001fee16 = 0x58;
    *(uint8_t*)0x7fff001fee15 = 0x98;
    *(uint8_t*)0x7fff001fee14 = 0xc3;
    *(uint8_t*)0x7fff001fee13 = 0x23;
    *(uint8_t*)0x7fff001fee12 = 0x28;
    *(uint8_t*)0x7fff001fee11 = 0x54;
    *(uint64_t*)0x7fff001fee10 = v6026;

    // 0x14291d4a3: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6097;

    // 0x14291d4be: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6130;

    // 0x14291d4e0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6165;

    // 0x14291d52b: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6246;

    // 0x14291d536: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6261;

    // 0x14291d585: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = 0xf1;
    *(uint8_t*)0x7fff001fee46 = 0x4f;
    *(uint8_t*)0x7fff001fee45 = 0x66;
    *(uint8_t*)0x7fff001fee44 = 0x82;
    *(uint8_t*)0x7fff001fee43 = 0x1;
    *(uint8_t*)0x7fff001fee42 = 0x7f;
    *(uint8_t*)0x7fff001fee41 = 0x6c;
    *(uint64_t*)0x7fff001fee40 = v6369;

    // 0x14291d588: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t198;
    *(uint8_t*)0x7fff001fee4e = t199;
    *(uint8_t*)0x7fff001fee4d = t200;
    *(uint8_t*)0x7fff001fee4c = t201;
    *(uint8_t*)0x7fff001fee4b = t202;
    *(uint8_t*)0x7fff001fee4a = t203;
    *(uint8_t*)0x7fff001fee49 = t204;
    *(uint64_t*)0x7fff001fee48 = v6359;

    // 0x14291d603: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t205;
    *(uint8_t*)0x7fff001fee76 = t206;
    *(uint8_t*)0x7fff001fee75 = t207;
    *(uint8_t*)0x7fff001fee74 = t208;
    *(uint8_t*)0x7fff001fee73 = t209;
    *(uint8_t*)0x7fff001fee72 = t210;
    *(uint8_t*)0x7fff001fee71 = t211;
    *(uint64_t*)0x7fff001fee70 = v6517;

    // 0x14291d62a: mov qword ptr [r8 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t212;
    *(uint8_t*)0x7fff001fee96 = t213;
    *(uint8_t*)0x7fff001fee95 = t214;
    *(uint8_t*)0x7fff001fee94 = t215;
    *(uint8_t*)0x7fff001fee93 = t216;
    *(uint8_t*)0x7fff001fee92 = t217;
    *(uint8_t*)0x7fff001fee91 = t218;
    *(uint64_t*)0x7fff001fee90 = v6572;

    // 0x14291d675: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0xc0;
    *(uint8_t*)0x7fff001fef36 = 0xb8;
    *(uint8_t*)0x7fff001fef35 = 0x35;
    *(uint8_t*)0x7fff001fef34 = 0x9e;
    *(uint8_t*)0x7fff001fef33 = 0xe;
    *(uint8_t*)0x7fff001fef32 = 0x82;
    *(uint8_t*)0x7fff001fef31 = 0xa9;
    *(uint64_t*)0x7fff001fef30 = v6685;

    // 0x14291d6a1: mov qword ptr [r8 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t219;
    *(uint8_t*)0x7fff001fef3e = t220;
    *(uint8_t*)0x7fff001fef3d = t221;
    *(uint8_t*)0x7fff001fef3c = t222;
    *(uint8_t*)0x7fff001fef3b = t223;
    *(uint8_t*)0x7fff001fef3a = t224;
    *(uint8_t*)0x7fff001fef39 = t225;
    *(uint64_t*)0x7fff001fef38 = v6743;

    // 0x14291d735: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t226;
    *(uint8_t*)0x7fff001fefb6 = t227;
    *(uint8_t*)0x7fff001fefb5 = t228;
    *(uint8_t*)0x7fff001fefb4 = t229;
    *(uint8_t*)0x7fff001fefb3 = t230;
    *(uint8_t*)0x7fff001fefb2 = t231;
    *(uint8_t*)0x7fff001fefb1 = t232;
    *(uint64_t*)0x7fff001fefb0 = v6931;

    // 0x14291d754: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xd;
    *(uint8_t*)0x7fff001fefde = 0xce;
    *(uint8_t*)0x7fff001fefdd = 0x21;
    *(uint8_t*)0x7fff001fefdc = 0x19;
    *(uint8_t*)0x7fff001fefdb = 0x4b;
    *(uint8_t*)0x7fff001fefda = 0xe0;
    *(uint8_t*)0x7fff001fefd9 = 0xd3;
    *(uint64_t*)0x7fff001fefd8 = v6968;

    // 0x14291d769: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x6e;
    *(uint8_t*)0x7fff001fefe6 = 0x6f;
    *(uint8_t*)0x7fff001fefe5 = 0xfb;
    *(uint8_t*)0x7fff001fefe4 = 0x3b;
    *(uint8_t*)0x7fff001fefe3 = 0x7a;
    *(uint8_t*)0x7fff001fefe2 = 0xa5;
    *(uint8_t*)0x7fff001fefe1 = 0x4c;
    *(uint64_t*)0x7fff001fefe0 = v6989;

    // 0x1403f0e5b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xe;
    *(uint64_t*)0x7fff001fee38 = 0x1403f0e60;

    // 0x1403f0e68: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xe;
    *(uint64_t*)0x7fff001feff8 = 0x1403f0e6c;

    // 0xc0b8359e0e82c1e4: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = 0x34;
```
