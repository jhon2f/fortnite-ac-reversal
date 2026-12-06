# Devirtualized pseudocode — chain driver_14039a157

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039a157` |
| seed | `0xc6ffeaec2594c48c` |
| insns_emulated | `10000` |
| expected_insns | `935` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x801dd040c471f787` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 896 |
| raw mem_writes | 19050 |
| stmts after lifting | 19946 |
| constant-only writes before fold | 19315 |
| constant-only writes after fold  | 19315 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 18711 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.50 |

## Final register state (meta.final_regs)

```
   rax = 0x801dd040c471b131
   rcx = 0x0
   rdx = 0x200
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x801dd040c471f789
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3004 + v2403)
    t3 = (v3309 - v3011)
    t4 = (v3319 + v3311)
    t5 = zext<?>(v3373)
    t6 = concat(extract<63:8>(v3374), 0x1)
    t7 = (v3385 + v3011)
    t8 = (v6186 - v6188)
    t9 = (v6188 + v6207)
   t10 = (v6230 - v6213)
   t11 = (v6244 - v6213)
   t12 = -(v6292)
   t13 = (v6339 - v6322)
   t14 = (v6349 + v6341)
   t15 = concat(extract<63:8>(v6341), 0x8)
   t16 = concat(extract<63:8>(v6284), 0x0)
   t17 = -(v6427)
   t18 = (v6427 + v6437)
   t19 = -(v6441)
   t20 = (v6474 - v6441)
   t21 = -(v6520)
   t22 = (v6550 - v6557)
   t23 = (v6567 + v6559)
   t24 = (v6557 + v6577)
   t25 = (v6600 - v6592)
   t26 = -(v6592)
   t27 = -(v6658)
   t28 = concat(extract<63:8>(v6918), 0x1)
   t29 = (v6990 * v6992)
   t30 = (v7063 - v7070)
   t31 = (v7080 + v7072)
   t32 = (v7070 + v7090)
   t33 = -(v7094)
   t34 = zext<?>(v7116)
   t35 = (v7117 - v7094)
   t36 = -(v7165)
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
  t121 = extract<63:56>(v3019)
  t122 = extract<55:48>(v3019)
  t123 = extract<47:40>(v3019)
  t124 = extract<39:32>(v3019)
  t125 = extract<31:24>(v3019)
  t126 = extract<23:16>(v3019)
  t127 = extract<15:8>(v3019)
  t128 = extract<63:56>(v3032)
  t129 = extract<55:48>(v3032)
  t130 = extract<47:40>(v3032)
  t131 = extract<39:32>(v3032)
  t132 = extract<31:24>(v3032)
  t133 = extract<23:16>(v3032)
  t134 = extract<15:8>(v3032)
  t135 = extract<63:56>(v3058)
  t136 = extract<55:48>(v3058)
  t137 = extract<47:40>(v3058)
  t138 = extract<39:32>(v3058)
  t139 = extract<31:24>(v3058)
  t140 = extract<23:16>(v3058)
  t141 = extract<15:8>(v3058)
  t142 = extract<63:56>(v3071)
  t143 = extract<55:48>(v3071)
  t144 = extract<47:40>(v3071)
  t145 = extract<39:32>(v3071)
  t146 = extract<31:24>(v3071)
  t147 = extract<23:16>(v3071)
  t148 = extract<15:8>(v3071)
  t149 = extract<63:56>(v3097)
  t150 = extract<55:48>(v3097)
  t151 = extract<47:40>(v3097)
  t152 = extract<39:32>(v3097)
  t153 = extract<31:24>(v3097)
  t154 = extract<23:16>(v3097)
  t155 = extract<15:8>(v3097)
  t156 = extract<63:56>(v3123)
  t157 = extract<55:48>(v3123)
  t158 = extract<47:40>(v3123)
  t159 = extract<39:32>(v3123)
  t160 = extract<31:24>(v3123)
  t161 = extract<23:16>(v3123)
  t162 = extract<15:8>(v3123)
  t163 = extract<63:56>(v3136)
  t164 = extract<55:48>(v3136)
  t165 = extract<47:40>(v3136)
  t166 = extract<39:32>(v3136)
  t167 = extract<31:24>(v3136)
  t168 = extract<23:16>(v3136)
  t169 = extract<15:8>(v3136)
  t170 = extract<63:56>(v3149)
  t171 = extract<55:48>(v3149)
  t172 = extract<47:40>(v3149)
  t173 = extract<39:32>(v3149)
  t174 = extract<31:24>(v3149)
  t175 = extract<23:16>(v3149)
  t176 = extract<15:8>(v3149)
  t177 = extract<31:0>(v2826)
  t178 = extract<63:56>(v6678)
  t179 = extract<55:48>(v6678)
  t180 = extract<47:40>(v6678)
  t181 = extract<39:32>(v6678)
  t182 = extract<31:24>(v6678)
  t183 = extract<23:16>(v6678)
  t184 = extract<15:8>(v6678)
  t185 = extract<63:56>(v6312)
  t186 = extract<55:48>(v6312)
  t187 = extract<47:40>(v6312)
  t188 = extract<39:32>(v6312)
  t189 = extract<31:24>(v6312)
  t190 = extract<23:16>(v6312)
  t191 = extract<15:8>(v6312)
  t192 = extract<63:56>(v6540)
  t193 = extract<55:48>(v6540)
  t194 = extract<47:40>(v6540)
  t195 = extract<39:32>(v6540)
  t196 = extract<31:24>(v6540)
  t197 = extract<23:16>(v6540)
  t198 = extract<15:8>(v6540)
  t199 = extract<63:56>(v6918)
  t200 = extract<55:48>(v6918)
  t201 = extract<47:40>(v6918)
  t202 = extract<39:32>(v6918)
  t203 = extract<31:24>(v6918)
  t204 = extract<23:16>(v6918)
  t205 = extract<15:8>(v6918)
  t206 = extract<63:56>(v7002)
  t207 = extract<55:48>(v7002)
  t208 = extract<47:40>(v7002)
  t209 = extract<39:32>(v7002)
  t210 = extract<31:24>(v7002)
  t211 = extract<23:16>(v7002)
  t212 = extract<15:8>(v7002)
  t213 = extract<63:56>(v7042)
  t214 = extract<55:48>(v7042)
  t215 = extract<47:40>(v7042)
  t216 = extract<39:32>(v7042)
  t217 = extract<31:24>(v7042)
  t218 = extract<23:16>(v7042)
  t219 = extract<15:8>(v7042)
  t220 = extract<31:0>(v6992)
  t221 = extract<63:56>(v7185)
  t222 = extract<55:48>(v7185)
  t223 = extract<47:40>(v7185)
  t224 = extract<39:32>(v7185)
  t225 = extract<31:24>(v7185)
  t226 = extract<23:16>(v7185)
  t227 = extract<15:8>(v7185)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429f6c88: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426e7a99: mov rbp, rsp
    rbp = v2770;

    // 0x1426e7aa3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1426e7aae: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1426e7ad0: setb bl
    rbx = t1;

    // 0x1426e7ae8: mov rdi, rcx
    rdi = v2849;

    // 0x1426e7b05: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1426e7b2d: mov rdi, rcx
    rdi = v2921;

    // 0x1426e7b30: mov r14, rcx
    r14 = v2921;

    // 0x1426e7b36: mov rcx, rdi
    rcx = v2927;

    // 0x1426e7b50: add rsi, r8
    rsi = v2959;

    // 0x1426e7b7d: add rcx, qword ptr [r12 + 0x150]
    rcx = t2;

    // 0x1426e7b85: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x1426e7b8e: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x1426e7ba3: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x1426e7baf: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x1426e7bbb: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1426e7bc7: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x1426e7bd6: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1426e7be2: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x1426e7bf1: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1426e7c00: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1426e7c2a: mov r8, rdi
    r8 = v2927;

    // 0x1426e7c44: add rsi, r9
    rsi = v3208;

    // 0x1426e7c79: add rsi, r8
    rsi = v3268;

    // 0x1426e7c92: mov r8, r14
    r8 = v2925;

    // 0x1426e7c95: mov rdx, r14
    rdx = v2925;

    // 0x1426e7c98: sub rdx, rcx
    rdx = t3;

    // 0x1426e7ca5: add rsi, rdx
    rsi = t4;

    // 0x1426e7cd0: mov edx, ebx
    rdx = t5;

    // 0x1426e7cd2: or dl, dil
    rdx = t6;

    // 0x1426e7cd8: imul rdi, rsi
    rdi = v3321;

    // 0x1426e7cdc: add rdi, rcx
    rdi = t7;

    // 0x1426e7cfa: mov r14, rax
    r14 = v2894;

    // 0x1426e7d21: mov rcx, rdx
    rcx = v3408;

    // 0x1426e7d3e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3110;

    // 0x1426e7d42: mov r10, rsi
    r10 = v3497;

    // 0x1426e7d45: xor r10, r9
    r10 = v3495;

    // 0x1426e7d4c: mov rcx, r10
    rcx = v3508;

    // 0x1426e7d53: mov r8, r10
    r8 = v3508;

    // 0x1426e7d6a: mov rax, rsi
    rax = v3497;

    // 0x1426e7d6d: xor rax, r10
    rax = v3544;

    // 0x1426e7d74: mov rcx, rax
    rcx = v3555;

    // 0x1426e7d7b: mov r11, rax
    r11 = v3555;

    // 0x1426e7d93: mov rax, r11
    rax = v3595;

    // 0x1426e7da0: mov r10, rsi
    r10 = v3497;

    // 0x1426e7da3: xor r10, r9
    r10 = v3608;

    // 0x1426e7daa: mov rcx, r10
    rcx = v3619;

    // 0x1426e7db1: mov r11, r10
    r11 = v3619;

    // 0x1426e7de3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3447;

    // 0x1426e7def: or r9, rcx
    r9 = v3650;

    // 0x1426e7e00: mov r10, rsi
    r10 = v3497;

    // 0x1426e7e03: xor r10, r9
    r10 = v3717;

    // 0x1426e7e0a: mov rcx, r10
    rcx = v3728;

    // 0x1426e7e11: mov r11, r10
    r11 = v3728;

    // 0x1426e7e52: sub rbx, rdx
    rbx = v3811;

    // 0x1426e7e55: mov r10, rdx
    r10 = v3697;

    // 0x1426e7e65: imul r15, rax
    r15 = v3487;

    // 0x1426e7e8d: imul rcx, qword ptr [rbp - 0x28]
    rcx = v3881;

    // 0x1426e7ebf: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3408;

    // 0x1426e7ee4: lea r12, [r10 + rdx]
    r12 = v3976;

    // 0x1426e7eee: imul r9, rax
    r9 = v3949;

    // 0x1426e7ef5: mov r10, qword ptr [rbp - 0x18]
    r10 = v2849;

    // 0x1426e7efd: add rdx, rdi
    rdx = v3980;

    // 0x1426e7f04: sub r8, rdi
    r8 = v4000;

    // 0x1426e7f07: mov r14, rsi
    r14 = v3497;

    // 0x1426e7f0a: mov rcx, rsi
    rcx = v3497;

    // 0x1426e7f1b: mov rax, rcx
    rax = v4045;

    // 0x1426e7f21: mov rsi, rax
    rsi = v4056;

    // 0x1426e7f39: mov r9, qword ptr [rbp - 0x20]
    r9 = v3360;

    // 0x1426e7f5f: add rax, rsi
    rax = v4061;

    // 0x1426e7f6e: add r8, r8
    r8 = v4129;

    // 0x1426e7f7b: lea rcx, [rax + rsi]
    rcx = v4144;

    // 0x1426e7f7f: mov rdi, rcx
    rdi = v4146;

    // 0x1426e7f82: sub rcx, r8
    rcx = v4146;

    // 0x1426e7f85: mov r8, rax
    r8 = v4111;

    // 0x1426e7fe1: mov rax, qword ptr [rbp - 0x80]
    rax = v3084;

    // 0x1426e7fe8: mov rsi, rdx
    rsi = v4258;

    // 0x1426e8009: sub rdx, rcx
    rdx = v4335;

    // 0x1426e801d: add r15, rsi
    r15 = v4305;

    // 0x1426e8020: add r15, rcx
    r15 = v4369;

    // 0x1426e802d: mov rdx, r14
    rdx = v4041;

    // 0x1426e8030: xor rdx, rax
    rdx = v4385;

    // 0x1426e8037: mov rcx, rdx
    rcx = v4396;

    // 0x1426e803e: mov rdi, rdx
    rdi = v4396;

    // 0x1426e8052: mov r9, r14
    r9 = v4041;

    // 0x1426e8055: xor r9, r8
    r9 = v4425;

    // 0x1426e805c: mov rcx, r9
    rcx = v4436;

    // 0x1426e8063: mov rsi, r9
    rsi = v4436;

    // 0x1426e8095: mov rdi, r14
    rdi = v4041;

    // 0x1426e8098: xor rdi, rdx
    rdi = v4504;

    // 0x1426e809f: mov rcx, rdi
    rcx = v4515;

    // 0x1426e80a6: mov r8, rdi
    r8 = v4515;

    // 0x1426e80d1: mov r8, r14
    r8 = v4041;

    // 0x1426e80d4: xor r8, rdi
    r8 = v4571;

    // 0x1426e80db: mov rcx, r8
    rcx = v4582;

    // 0x1426e80e2: mov r9, r8
    r9 = v4582;

    // 0x1426e811e: xor r14, rdx
    r14 = v4665;

    // 0x1426e8125: mov rcx, r14
    rcx = v4674;

    // 0x1426e812c: mov r9, r14
    r9 = v4674;

    // 0x1426e815d: mov rdi, rcx
    rdi = v4750;

    // 0x1426e816a: mov r9, qword ptr [rbp - 0x58]
    r9 = v3045;

    // 0x1426e816e: mov rsi, r9
    rsi = v4756;

    // 0x1426e8178: mov rcx, rsi
    rcx = v4767;

    // 0x1426e817f: mov r11, rsi
    r11 = v4767;

    // 0x1426e8189: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4014;

    // 0x1426e8194: mov rbx, rdi
    rbx = v4809;

    // 0x1426e81ac: mov rdi, r9
    rdi = v4756;

    // 0x1426e81b6: mov rcx, rdi
    rcx = v4851;

    // 0x1426e81bd: mov rdx, rdi
    rdx = v4851;

    // 0x1426e81db: mov rdi, r9
    rdi = v4756;

    // 0x1426e81e5: mov rcx, rdi
    rcx = v4909;

    // 0x1426e81ec: mov r8, rdi
    r8 = v4909;

    // 0x1426e8227: mov rsi, r9
    rsi = v4756;

    // 0x1426e822a: mov r15, r9
    r15 = v4756;

    // 0x1426e8234: mov rcx, rsi
    rcx = v4994;

    // 0x1426e823b: mov r8, rsi
    r8 = v4994;

    // 0x1426e8260: mov r14, qword ptr [rbp - 0x68]
    r14 = v2805;

    // 0x1426e8270: mov r9, qword ptr [rbp - 0x28]
    r9 = v2881;

    // 0x1426e8285: sub rsi, rax
    rsi = v5091;

    // 0x1426e8288: imul rsi, rdx
    rsi = v5093;

    // 0x1426e8294: mov rbx, rdx
    rbx = v5119;

    // 0x1426e82a5: mov rdi, r15
    rdi = v4985;

    // 0x1426e82af: mov rcx, rdi
    rcx = v5138;

    // 0x1426e82b6: mov r8, rdi
    r8 = v5138;

    // 0x1426e82bd: shr r8, cl
    r8 = v5153;

    // 0x1426e82d1: add rsi, rax
    rsi = v5101;

    // 0x1426e82ee: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3787;

    // 0x1426e82f2: mov rdx, rdi
    rdx = v5231;

    // 0x1426e82f5: xor rdx, rax
    rdx = v5229;

    // 0x1426e82fc: mov rcx, rdx
    rcx = v5242;

    // 0x1426e8303: mov r8, rdx
    r8 = v5242;

    // 0x1426e8311: add r12, rsi
    r12 = v5203;

    // 0x1426e8325: mov rsi, rdi
    rsi = v5231;

    // 0x1426e8328: xor rsi, rdx
    rsi = v5294;

    // 0x1426e832f: mov rcx, rsi
    rcx = v5305;

    // 0x1426e8336: mov rax, rsi
    rax = v5305;

    // 0x1426e8354: mov rsi, rdi
    rsi = v5231;

    // 0x1426e8357: mov r9, rdi
    r9 = v5231;

    // 0x1426e835a: xor rsi, rdx
    rsi = v5352;

    // 0x1426e8361: mov rcx, rsi
    rcx = v5365;

    // 0x1426e8368: mov rdi, rsi
    rdi = v5365;

    // 0x1426e83ce: mov rdi, r9
    rdi = v5356;

    // 0x1426e83d1: mov r10, r9
    r10 = v5356;

    // 0x1426e83d4: xor rdi, rsi
    rdi = v5493;

    // 0x1426e83db: mov rcx, rdi
    rcx = v5506;

    // 0x1426e83e2: mov r8, rdi
    r8 = v5506;

    // 0x1426e8418: mov r9, rsi
    r9 = v5579;

    // 0x1426e8425: mov rsi, r10
    rsi = v5497;

    // 0x1426e8428: xor rsi, rdx
    rsi = v5588;

    // 0x1426e842f: mov rcx, rsi
    rcx = v5599;

    // 0x1426e8436: mov rdi, rsi
    rdi = v5599;

    // 0x1426e844d: sub rdi, r11
    rdi = v5646;

    // 0x1426e8467: mov rdx, r13
    rdx = v4703;

    // 0x1426e846a: xor rdx, rsi
    rdx = v5672;

    // 0x1426e8471: mov rcx, rdx
    rcx = v5683;

    // 0x1426e8478: mov rax, rdx
    rax = v5683;

    // 0x1426e848f: mov r8, r13
    r8 = v4703;

    // 0x1426e8492: xor r8, rdi
    r8 = v5719;

    // 0x1426e8499: mov rcx, r8
    rcx = v5730;

    // 0x1426e84a0: mov rdx, r8
    rdx = v5730;

    // 0x1426e84c2: mov rdi, r13
    rdi = v4703;

    // 0x1426e84c5: xor rdi, rsi
    rdi = v5781;

    // 0x1426e84cc: mov rcx, rdi
    rcx = v5792;

    // 0x1426e84d3: mov r8, rdi
    r8 = v5792;

    // 0x1426e850e: mov rsi, r13
    rsi = v4703;

    // 0x1426e8511: xor rsi, rdx
    rsi = v5864;

    // 0x1426e8518: mov rcx, rsi
    rcx = v5875;

    // 0x1426e851f: mov rdi, rsi
    rdi = v5875;

    // 0x1426e8540: mov rdi, r9
    rdi = v5586;

    // 0x1426e8551: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3360;

    // 0x1426e855b: add rsi, r12
    rsi = v5275;

    // 0x1426e8591: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3110;

    // 0x1426e8595: xor rdx, rax
    rdx = v6026;

    // 0x1426e859c: mov rcx, rdx
    rcx = v6037;

    // 0x1426e85a3: mov r9, rdx
    r9 = v6037;

    // 0x1426e85cc: sub rax, r11
    rax = v6105;

    // 0x1426e85cf: sub rax, r15
    rax = v6113;

    // 0x1426e85d2: sub rax, r8
    rax = v6121;

    // 0x1426e85dc: add rsi, r8
    rsi = v6137;

    // 0x1426e85f0: add rcx, rax
    rcx = v6155;

    // 0x1426e85f7: mov rax, qword ptr [rbp - 0x88]
    rax = v3136;

    // 0x1426e85fe: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3019;

    // 0x1426e8602: sub rax, rdx
    rax = t8;

    // 0x1426e8605: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5167;

    // 0x1426e8609: or rcx, qword ptr [rbp - 0x30]
    rcx = v5073;

    // 0x1426e860d: imul rax, rcx
    rax = v6190;

    // 0x1426e8611: mov r12, rcx
    r12 = v6200;

    // 0x1426e8614: add rdx, rax
    rdx = t9;

    // 0x1426e8617: mov r8, rdi
    r8 = v5931;

    // 0x1426e861a: or r8, qword ptr [rbp - 0x78]
    r8 = v5449;

    // 0x1426e861e: mov r15, qword ptr [rbp - 0x58]
    r15 = v3045;

    // 0x1426e8622: sub r15, rdx
    r15 = t10;

    // 0x1426e8629: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3071;

    // 0x1426e862d: sub rcx, rdx
    rcx = t11;

    // 0x1426e8630: add rdx, r15
    rdx = v6213;

    // 0x1426e8633: sub rcx, r15
    rcx = v6246;

    // 0x1426e8636: add r15, rax
    r15 = v6207;

    // 0x1426e8639: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5979;

    // 0x1426e8641: add rdx, rcx
    rdx = v6254;

    // 0x1426e8644: add r15, rcx
    r15 = v6270;

    // 0x1426e8647: neg r15
    r15 = t12;

    // 0x1426e864e: add r15, rdx
    r15 = v6284;

    // 0x1426e866b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3058;

    // 0x1426e8672: sub rcx, rax
    rcx = t13;

    // 0x1426e867f: add rax, rcx
    rax = t14;

    // 0x1426e8682: mov cl, byte ptr [rbp - 1]
    rcx = t15;

    // 0x1426e8685: mov dl, byte ptr [rbp - 3]
    rdx = t16;

    // 0x1426e8688: or cl, dl
    rcx = t15;

    // 0x1426e8691: mov r11, r8
    r11 = v6223;

    // 0x1426e8694: or r11, rdi
    r11 = v6278;

    // 0x1426e869a: mov r9, rbx
    r9 = v6395;

    // 0x1426e869d: or r9, r11
    r9 = v6388;

    // 0x1426e86a0: or r9, r10
    r9 = v6019;

    // 0x1426e86a7: add r9, rsi
    r9 = v6331;

    // 0x1426e86aa: mov rax, rsi
    rax = v6331;

    // 0x1426e86ad: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3032;

    // 0x1426e86b4: sub rax, rcx
    rax = t17;

    // 0x1426e86b7: imul rax, r12
    rax = v6429;

    // 0x1426e86bb: add rcx, rax
    rcx = t18;

    // 0x1426e86be: mov rsi, r13
    rsi = v4703;

    // 0x1426e86c1: sub rsi, rcx
    rsi = t19;

    // 0x1426e86cc: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3045;

    // 0x1426e86d0: sub rdx, rcx
    rdx = t20;

    // 0x1426e86d3: add rcx, rsi
    rcx = v6441;

    // 0x1426e86d6: sub rdx, rsi
    rdx = v6476;

    // 0x1426e86d9: add rsi, rax
    rsi = v6437;

    // 0x1426e86e0: add rcx, rdx
    rcx = v6484;

    // 0x1426e86e3: add rsi, rdx
    rsi = v6500;

    // 0x1426e86e6: neg rsi
    rsi = t21;

    // 0x1426e86ed: add rsi, rcx
    rsi = v6512;

    // 0x1426e86fd: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3097;

    // 0x1426e8704: sub rax, rdx
    rax = t22;

    // 0x1426e8711: add rcx, rax
    rcx = t23;

    // 0x1426e8714: imul rcx, r12
    rcx = v6569;

    // 0x1426e871c: add rdx, rcx
    rdx = t24;

    // 0x1426e871f: mov rax, qword ptr [rbp - 0x38]
    rax = v3071;

    // 0x1426e8723: sub rax, rdx
    rax = t25;

    // 0x1426e872a: sub r13, rdx
    r13 = t26;

    // 0x1426e872d: add rdx, rax
    rdx = v6592;

    // 0x1426e8730: sub r13, rax
    r13 = v6614;

    // 0x1426e8733: add rax, rcx
    rax = v6577;

    // 0x1426e873a: add rdx, r13
    rdx = v6622;

    // 0x1426e873d: add rax, r13
    rax = v6638;

    // 0x1426e8740: neg rax
    rax = t27;

    // 0x1426e8747: add rax, rdx
    rax = v6650;

    // 0x1426e875c: mov r8, qword ptr [rbp - 0x60]
    r8 = v3110;

    // 0x1426e8764: mov rax, qword ptr [rbp - 0x10]
    rax = v4809;

    // 0x1426e8776: mov rdi, rax
    rdi = v6709;

    // 0x1426e877d: add rdi, rdx
    rdi = v6703;

    // 0x1426e878c: add r13, qword ptr [rbp - 0xc0]
    r13 = v4258;

    // 0x1426e8793: add r13, rax
    r13 = v6739;

    // 0x1426e8796: imul r13, r12
    r13 = v6747;

    // 0x1426e87a1: add rcx, rax
    rcx = v6763;

    // 0x1426e87a8: add r13, rdi
    r13 = v6755;

    // 0x1426e87ab: sub rax, rcx
    rax = v6763;

    // 0x1426e87ae: add r13, rcx
    r13 = v6783;

    // 0x1426e87b5: add r13, rax
    r13 = v6799;

    // 0x1426e87cf: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4732;

    // 0x1426e87e1: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5555;

    // 0x1426e87ef: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2673;

    // 0x1426e87f6: mov r12, qword ptr [rbp - 0x20]
    r12 = v6167;

    // 0x1426e8809: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6678;

    // 0x1426e881b: setne sil
    rsi = t28;

    // 0x1426e8826: or sil, r11b
    rsi = t28;

    // 0x1426e883f: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3123;

    // 0x1426e8846: imul rax, rsi
    rax = t29;

    // 0x1426e884e: add rax, rsi
    rax = v6992;

    // 0x1426e8858: mov rax, qword ptr [rbp - 0x88]
    rax = v3136;

    // 0x1426e885f: sub rax, r8
    rax = v7021;

    // 0x1426e8862: or rdx, r10
    rdx = v6843;

    // 0x1426e8865: imul rdx, rax
    rdx = v7023;

    // 0x1426e8869: add rdx, r8
    rdx = v7038;

    // 0x1426e8881: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3149;

    // 0x1426e8888: sub rax, rdx
    rax = t30;

    // 0x1426e8895: add rcx, rax
    rcx = t31;

    // 0x1426e8898: imul rcx, qword ptr [rbp - 0x40]
    rcx = v7082;

    // 0x1426e889d: add rdx, rcx
    rdx = t32;

    // 0x1426e88a0: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3787;

    // 0x1426e88a4: sub rdi, rdx
    rdi = t33;

    // 0x1426e88ac: mov eax, esi
    rax = t34;

    // 0x1426e88ae: sub rax, rdx
    rax = t35;

    // 0x1426e88b1: add rdx, rdi
    rdx = v7094;

    // 0x1426e88b4: sub rax, rdi
    rax = v7119;

    // 0x1426e88b7: add rdi, rcx
    rdi = v7090;

    // 0x1426e88ba: mov r11, qword ptr [rbp - 0x18]
    r11 = v5979;

    // 0x1426e88c2: add rdx, rax
    rdx = v7127;

    // 0x1426e88c5: add rdi, rax
    rdi = v7143;

    // 0x1426e88c8: neg rdi
    rdi = t36;

    // 0x1426e88cf: add rdi, rdx
    rdi = v7157;

    // 0x1426e88ea: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6086;

    // 0x1426e88f2: add rax, rcx
    rax = v7206;

    // 0x1426e8906: mov rax, qword ptr [rbp - 0x10]
    rax = v4809;

    // 0x1426e8926: add rsi, rdx
    rsi = v7253;

    // 0x1426e8929: imul rsi, qword ptr [rbp - 0x30]
    rsi = v7255;

    // 0x1426e8943: sub rdx, rax
    rdx = v7267;

    // 0x1426e8958: sub rdx, r8
    rdx = v7289;

    // 0x1426e8970: sub rdx, rdi
    rdx = v7311;

    // 0x1426e8984: sub rdx, r9
    rdx = v7333;

    // 0x1426e898b: add rcx, qword ptr [rbp - 0x80]
    rcx = v3084;

    // 0x1426e8992: add rcx, rax
    rcx = v7375;

    // 0x1426e8995: add rcx, r8
    rcx = v7383;

    // 0x1426e8998: add rcx, rdi
    rcx = v7391;

    // 0x1426e899b: add rcx, r9
    rcx = v7399;

    // 0x1426e899e: add rcx, rdx
    rcx = v7407;

    // 0x1426e89b2: mov r12, r14
    r12 = v6870;

    // 0x1426e89bc: pop rbp
    rbp = v2057;

    // 0x1403a634f: mov rsp, r12
    rsp = v7441;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6312;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6540;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6417;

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
    r9 = v6918;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6811;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7002;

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
    rdi = v7042;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7185;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a635f: call qword ptr [rsp + 8]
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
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

    // 0x14039a16e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429f6c99: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429f6caa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426e7a98: push rbp
    *(uint8_t*)0x7fff001fee37 = t93;
    *(uint8_t*)0x7fff001fee36 = t94;
    *(uint8_t*)0x7fff001fee35 = t95;
    *(uint8_t*)0x7fff001fee34 = t96;
    *(uint8_t*)0x7fff001fee33 = t97;
    *(uint8_t*)0x7fff001fee32 = t98;
    *(uint8_t*)0x7fff001fee31 = t99;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426e7aa7: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xb6;
    *(uint8_t*)0x7fff001feda6 = 0xe6;
    *(uint8_t*)0x7fff001feda5 = 0x2b;
    *(uint8_t*)0x7fff001feda4 = 0x69;
    *(uint8_t*)0x7fff001feda3 = 0xe2;
    *(uint8_t*)0x7fff001feda2 = 0xd;
    *(uint8_t*)0x7fff001feda1 = 0x84;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x1426e7acd: cmp r13, rax
    *(bytes<0>*)<sym> = 0xea4d97cc469d80a5;

    // 0x1426e7ad3: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1426e7ae2: cmp r13, rax
    *(bytes<0>*)<sym> = 0xea4d97cc469d80a6;

    // 0x1426e7aeb: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2849;

    // 0x1426e7afb: cmp r13, rax
    *(bytes<0>*)<sym> = 0x13cf1ec2dfba38f0;

    // 0x1426e7b01: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2881;

    // 0x1426e7b17: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x13cf1ec2dfba38ef;

    // 0x1426e7b1d: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1426e7b8a: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t121;
    *(uint8_t*)0x7fff001fede6 = t122;
    *(uint8_t*)0x7fff001fede5 = t123;
    *(uint8_t*)0x7fff001fede4 = t124;
    *(uint8_t*)0x7fff001fede3 = t125;
    *(uint8_t*)0x7fff001fede2 = t126;
    *(uint8_t*)0x7fff001fede1 = t127;
    *(uint64_t*)0x7fff001fede0 = v3019;

    // 0x1426e7b93: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t128;
    *(uint8_t*)0x7fff001fed5e = t129;
    *(uint8_t*)0x7fff001fed5d = t130;
    *(uint8_t*)0x7fff001fed5c = t131;
    *(uint8_t*)0x7fff001fed5b = t132;
    *(uint8_t*)0x7fff001fed5a = t133;
    *(uint8_t*)0x7fff001fed59 = t134;
    *(uint64_t*)0x7fff001fed58 = v3032;

    // 0x1426e7b9f: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v3045;

    // 0x1426e7ba8: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t135;
    *(uint8_t*)0x7fff001fed66 = t136;
    *(uint8_t*)0x7fff001fed65 = t137;
    *(uint8_t*)0x7fff001fed64 = t138;
    *(uint8_t*)0x7fff001fed63 = t139;
    *(uint8_t*)0x7fff001fed62 = t140;
    *(uint8_t*)0x7fff001fed61 = t141;
    *(uint64_t*)0x7fff001fed60 = v3058;

    // 0x1426e7bb7: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t142;
    *(uint8_t*)0x7fff001fedfe = t143;
    *(uint8_t*)0x7fff001fedfd = t144;
    *(uint8_t*)0x7fff001fedfc = t145;
    *(uint8_t*)0x7fff001fedfb = t146;
    *(uint8_t*)0x7fff001fedfa = t147;
    *(uint8_t*)0x7fff001fedf9 = t148;
    *(uint64_t*)0x7fff001fedf8 = v3071;

    // 0x1426e7bc3: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3084;

    // 0x1426e7bcf: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t149;
    *(uint8_t*)0x7fff001fed56 = t150;
    *(uint8_t*)0x7fff001fed55 = t151;
    *(uint8_t*)0x7fff001fed54 = t152;
    *(uint8_t*)0x7fff001fed53 = t153;
    *(uint8_t*)0x7fff001fed52 = t154;
    *(uint8_t*)0x7fff001fed51 = t155;
    *(uint64_t*)0x7fff001fed50 = v3097;

    // 0x1426e7bde: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3110;

    // 0x1426e7bea: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t156;
    *(uint8_t*)0x7fff001fed4e = t157;
    *(uint8_t*)0x7fff001fed4d = t158;
    *(uint8_t*)0x7fff001fed4c = t159;
    *(uint8_t*)0x7fff001fed4b = t160;
    *(uint8_t*)0x7fff001fed4a = t161;
    *(uint8_t*)0x7fff001fed49 = t162;
    *(uint64_t*)0x7fff001fed48 = v3123;

    // 0x1426e7bf9: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t163;
    *(uint8_t*)0x7fff001fedae = t164;
    *(uint8_t*)0x7fff001fedad = t165;
    *(uint8_t*)0x7fff001fedac = t166;
    *(uint8_t*)0x7fff001fedab = t167;
    *(uint8_t*)0x7fff001fedaa = t168;
    *(uint8_t*)0x7fff001feda9 = t169;
    *(uint64_t*)0x7fff001feda8 = v3136;

    // 0x1426e7c08: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t170;
    *(uint8_t*)0x7fff001fed46 = t171;
    *(uint8_t*)0x7fff001fed45 = t172;
    *(uint8_t*)0x7fff001fed44 = t173;
    *(uint8_t*)0x7fff001fed43 = t174;
    *(uint8_t*)0x7fff001fed42 = t175;
    *(uint8_t*)0x7fff001fed41 = t176;
    *(uint64_t*)0x7fff001fed40 = v3149;

    // 0x1426e7c19: mov qword ptr [r9 + rsi], r8
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v2994;

    // 0x1426e7c51: mov qword ptr [r8 + rsi], r10
    *(uint8_t*)0x7fff001ff027 = t135;
    *(uint8_t*)0x7fff001ff026 = t136;
    *(uint8_t*)0x7fff001ff025 = t137;
    *(uint8_t*)0x7fff001ff024 = t138;
    *(uint8_t*)0x7fff001ff023 = t139;
    *(uint8_t*)0x7fff001ff022 = t140;
    *(uint8_t*)0x7fff001ff021 = t141;
    *(uint64_t*)0x7fff001ff020 = v3058;

    // 0x1426e7c8f: mov byte ptr [rdi + rsi], dl
    *(uint8_t*)0x7fff001ff028 = 0x0;

    // 0x1426e7cb2: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x8f73a3ffc3c3c1e5;

    // 0x1426e7cb5: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x1426e7cc5: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x8f73a3ffc3c3c1e6;

    // 0x1426e7ccc: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3360;

    // 0x1426e7cd0: mov edx, ebx
    *(bytes<0>*)<sym> = t177;

    // 0x1426e7cf6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3408;

    // 0x1426e7d10: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3447;

    // 0x1426e7dd2: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3606;

    // 0x1426e7e2f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e7e40: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3787;

    // 0x1426e7e69: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3804;

    // 0x1426e7ed6: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1426e7f00: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4014;

    // 0x1426e7fa8: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e7fb1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426e7fcd: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x46;
    *(uint8_t*)0x7fff001fedce = 0x20;
    *(uint8_t*)0x7fff001fedcd = 0x9b;
    *(uint8_t*)0x7fff001fedcc = 0x36;
    *(uint8_t*)0x7fff001fedcb = 0xad;
    *(uint8_t*)0x7fff001fedca = 0xc4;
    *(uint8_t*)0x7fff001fedc9 = 0x11;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x1426e7feb: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x80;
    *(uint8_t*)0x7fff001fed76 = 0x1d;
    *(uint8_t*)0x7fff001fed75 = 0xd0;
    *(uint8_t*)0x7fff001fed74 = 0x40;
    *(uint8_t*)0x7fff001fed73 = 0xc4;
    *(uint8_t*)0x7fff001fed72 = 0x71;
    *(uint8_t*)0x7fff001fed71 = 0xb1;
    *(uint64_t*)0x7fff001fed70 = v4258;

    // 0x1426e8109: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x5d;
    *(uint8_t*)0x7fff001fed7e = 0xba;
    *(uint8_t*)0x7fff001fed7d = 0xbb;
    *(uint8_t*)0x7fff001fed7c = 0xfb;
    *(uint8_t*)0x7fff001fed7b = 0xbe;
    *(uint8_t*)0x7fff001fed7a = 0xef;
    *(uint8_t*)0x7fff001fed79 = 0xf7;
    *(uint64_t*)0x7fff001fed78 = v4645;

    // 0x1426e8153: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x1e;
    *(uint8_t*)0x7fff001fed86 = 0x33;
    *(uint8_t*)0x7fff001fed85 = 0x42;
    *(uint8_t*)0x7fff001fed84 = 0xa5;
    *(uint8_t*)0x7fff001fed83 = 0xda;
    *(uint8_t*)0x7fff001fed82 = 0x31;
    *(uint8_t*)0x7fff001fed81 = 0xa7;
    *(uint64_t*)0x7fff001fed80 = v4732;

    // 0x1426e818d: mov qword ptr [rbx + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x80;
    *(uint8_t*)0x7fff001ff00e = 0x1d;
    *(uint8_t*)0x7fff001ff00d = 0xd0;
    *(uint8_t*)0x7fff001ff00c = 0x40;
    *(uint8_t*)0x7fff001ff00b = 0xc4;
    *(uint8_t*)0x7fff001ff00a = 0x71;
    *(uint8_t*)0x7fff001ff009 = 0xb1;
    *(uint64_t*)0x7fff001ff008 = v4377;

    // 0x1426e8197: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4809;

    // 0x1426e826a: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x8;

    // 0x1426e8277: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5073;

    // 0x1426e8297: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1426e82c3: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5167;

    // 0x1426e83ac: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5449;

    // 0x1426e83b7: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xdf;
    *(uint8_t*)0x7fff001fed8e = 0xb3;
    *(uint8_t*)0x7fff001fed8d = 0x36;
    *(uint8_t*)0x7fff001fed8c = 0xf9;
    *(uint8_t*)0x7fff001fed8b = 0xf0;
    *(uint8_t*)0x7fff001fed8a = 0x6f;
    *(uint8_t*)0x7fff001fed89 = 0xbf;
    *(uint64_t*)0x7fff001fed88 = v5466;

    // 0x1426e8403: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xe3;
    *(uint8_t*)0x7fff001fed96 = 0xce;
    *(uint8_t*)0x7fff001fed95 = 0xa8;
    *(uint8_t*)0x7fff001fed94 = 0x5d;
    *(uint8_t*)0x7fff001fed93 = 0x24;
    *(uint8_t*)0x7fff001fed92 = 0xa6;
    *(uint8_t*)0x7fff001fed91 = 0x97;
    *(uint64_t*)0x7fff001fed90 = v5555;

    // 0x1426e8543: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5586;

    // 0x1426e856e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5979;

    // 0x1426e85c5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6086;

    // 0x1426e85f3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x55;
    *(uint8_t*)0x7fff001fee16 = 0x64;
    *(uint8_t*)0x7fff001fee15 = 0x50;
    *(uint8_t*)0x7fff001fee14 = 0xf1;
    *(uint8_t*)0x7fff001fee13 = 0xe9;
    *(uint8_t*)0x7fff001fee12 = 0xa;
    *(uint8_t*)0x7fff001fee11 = 0x2f;
    *(uint64_t*)0x7fff001fee10 = v6167;

    // 0x1426e86c8: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6223;

    // 0x1426e8718: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6211;

    // 0x1426e874a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t178;
    *(uint8_t*)0x7fff001fedfe = t179;
    *(uint8_t*)0x7fff001fedfd = t180;
    *(uint8_t*)0x7fff001fedfc = t181;
    *(uint8_t*)0x7fff001fedfb = t182;
    *(uint8_t*)0x7fff001fedfa = t183;
    *(uint8_t*)0x7fff001fedf9 = t184;
    *(uint64_t*)0x7fff001fedf8 = v6678;

    // 0x1426e87fa: mov qword ptr [r14], r12
    *(uint8_t*)0x7fff001fee47 = 0x55;
    *(uint8_t*)0x7fff001fee46 = 0x64;
    *(uint8_t*)0x7fff001fee45 = 0x50;
    *(uint8_t*)0x7fff001fee44 = 0xf1;
    *(uint8_t*)0x7fff001fee43 = 0xe9;
    *(uint8_t*)0x7fff001fee42 = 0xa;
    *(uint8_t*)0x7fff001fee41 = 0x2f;
    *(uint64_t*)0x7fff001fee40 = v6872;

    // 0x1426e87fd: mov qword ptr [r14 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t185;
    *(uint8_t*)0x7fff001fee4e = t186;
    *(uint8_t*)0x7fff001fee4d = t187;
    *(uint8_t*)0x7fff001fee4c = t188;
    *(uint8_t*)0x7fff001fee4b = t189;
    *(uint8_t*)0x7fff001fee4a = t190;
    *(uint8_t*)0x7fff001fee49 = t191;
    *(uint64_t*)0x7fff001fee48 = v6312;

    // 0x1426e8801: mov qword ptr [r14 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t192;
    *(uint8_t*)0x7fff001fee76 = t193;
    *(uint8_t*)0x7fff001fee75 = t194;
    *(uint8_t*)0x7fff001fee74 = t195;
    *(uint8_t*)0x7fff001fee73 = t196;
    *(uint8_t*)0x7fff001fee72 = t197;
    *(uint8_t*)0x7fff001fee71 = t198;
    *(uint64_t*)0x7fff001fee70 = v6540;

    // 0x1426e8805: mov qword ptr [r14 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v6417;

    // 0x1426e880d: mov qword ptr [r14 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t199;
    *(uint8_t*)0x7fff001fef2e = t200;
    *(uint8_t*)0x7fff001fef2d = t201;
    *(uint8_t*)0x7fff001fef2c = t202;
    *(uint8_t*)0x7fff001fef2b = t203;
    *(uint8_t*)0x7fff001fef2a = t204;
    *(uint8_t*)0x7fff001fef29 = t205;
    *(uint64_t*)0x7fff001fef28 = v6918;

    // 0x1426e8814: mov qword ptr [r14 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x80;
    *(uint8_t*)0x7fff001fef36 = 0x1d;
    *(uint8_t*)0x7fff001fef35 = 0xd0;
    *(uint8_t*)0x7fff001fef34 = 0x40;
    *(uint8_t*)0x7fff001fef33 = 0xc4;
    *(uint8_t*)0x7fff001fef32 = 0x71;
    *(uint8_t*)0x7fff001fef31 = 0xb1;
    *(uint64_t*)0x7fff001fef30 = v6811;

    // 0x1426e8851: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t206;
    *(uint8_t*)0x7fff001fef3e = t207;
    *(uint8_t*)0x7fff001fef3d = t208;
    *(uint8_t*)0x7fff001fef3c = t209;
    *(uint8_t*)0x7fff001fef3b = t210;
    *(uint8_t*)0x7fff001fef3a = t211;
    *(uint8_t*)0x7fff001fef39 = t212;
    *(uint64_t*)0x7fff001fef38 = v7002;

    // 0x1426e886c: mov qword ptr [r14 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t213;
    *(uint8_t*)0x7fff001fef9e = t214;
    *(uint8_t*)0x7fff001fef9d = t215;
    *(uint8_t*)0x7fff001fef9c = t216;
    *(uint8_t*)0x7fff001fef9b = t217;
    *(uint8_t*)0x7fff001fef9a = t218;
    *(uint8_t*)0x7fff001fef99 = t219;
    *(uint64_t*)0x7fff001fef98 = v7042;

    // 0x1426e88ac: mov eax, esi
    *(bytes<0>*)<sym> = t220;

    // 0x1426e88d2: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t221;
    *(uint8_t*)0x7fff001fefb6 = t222;
    *(uint8_t*)0x7fff001fefb5 = t223;
    *(uint8_t*)0x7fff001fefb4 = t224;
    *(uint8_t*)0x7fff001fefb3 = t225;
    *(uint8_t*)0x7fff001fefb2 = t226;
    *(uint8_t*)0x7fff001fefb1 = t227;
    *(uint64_t*)0x7fff001fefb0 = v7185;

    // 0x1426e88f5: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xd0;
    *(uint8_t*)0x7fff001fefde = 0x46;
    *(uint8_t*)0x7fff001fefdd = 0x20;
    *(uint8_t*)0x7fff001fefdc = 0xd4;
    *(uint8_t*)0x7fff001fefdb = 0xa0;
    *(uint8_t*)0x7fff001fefda = 0xcc;
    *(uint8_t*)0x7fff001fefd9 = 0x29;
    *(uint64_t*)0x7fff001fefd8 = v7220;

    // 0x1403a6352: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x63;
    *(uint64_t*)0x7fff001fee38 = 0x1403a6357;

    // 0x1403a635f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x63;
    *(uint64_t*)0x7fff001feff8 = 0x1403a6363;

    // 0x801dd040c471f787: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = 0x6c;
```
