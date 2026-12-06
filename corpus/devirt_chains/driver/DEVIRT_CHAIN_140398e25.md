# Devirtualized pseudocode — chain driver_140398e25

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140398e25` |
| seed | `0x3f4971a56074d8af` |
| insns_emulated | `10000` |
| expected_insns | `1135` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb9bf6a8884fa3619` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1276 |
| raw mem_writes | 18815 |
| stmts after lifting | 20091 |
| constant-only writes before fold | 19369 |
| constant-only writes after fold  | 19369 |
| byte-stores coalesced | 199 |
| stmts killed by DCE | 18581 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.48 |

## Final register state (meta.final_regs)

```
   rax = 0xb9bf6a8884f9f387
   rcx = 0x3eb65077c2a0192d
   rdx = 0x98a8cb4f30931a69
   r12 = 0xfe0f21360bf8f848
   r13 = 0xca01190a6ed5c5fe
   rsp = 0x7fff001fed18
   rip = 0xb9bf6a8884fa361b
```

## CSE common sub-expressions

```
    t1 = (v2853 - v2829)
    t2 = (v2874 - v2846)
    t3 = (v2884 + v2876)
    t4 = (v2846 + v2829)
    t5 = zext<?>(v3901)
    t6 = (v4030 + v4032)
    t7 = (v4034 + v4023)
    t8 = (v2855 - v4065)
    t9 = (v4080 + v4072)
   t10 = (v4065 + v4032)
   t11 = zext<?>(v4306)
   t12 = (v6875 - v6877)
   t13 = (v7086 >> 0xe)
   t14 = (v7095 - v7088)
   t15 = (v7451 * v7453)
   t16 = (v7453 - v7042)
   t17 = (v7459 + v7467)
   t18 = (v7481 - v7042)
   t19 = (v7489 + v7467)
   t20 = (v7592 + v2829)
   t21 = (v7594 + v7051)
   t22 = zext<?>(v7677)
   t23 = (v7602 >> 0x20)
   t24 = zext<?>(v7810)
   t25 = (v8770 << 0xe)
   t26 = (v10051 | v4307)
   t27 = extract<63:56>(v2048)
   t28 = extract<55:48>(v2048)
   t29 = extract<47:40>(v2048)
   t30 = extract<39:32>(v2048)
   t31 = extract<31:24>(v2048)
   t32 = extract<23:16>(v2048)
   t33 = extract<15:8>(v2048)
   t34 = extract<63:56>(v2050)
   t35 = extract<55:48>(v2050)
   t36 = extract<47:40>(v2050)
   t37 = extract<39:32>(v2050)
   t38 = extract<31:24>(v2050)
   t39 = extract<23:16>(v2050)
   t40 = extract<15:8>(v2050)
   t41 = extract<63:56>(v2054)
   t42 = extract<55:48>(v2054)
   t43 = extract<47:40>(v2054)
   t44 = extract<39:32>(v2054)
   t45 = extract<31:24>(v2054)
   t46 = extract<23:16>(v2054)
   t47 = extract<15:8>(v2054)
   t48 = extract<63:56>(v2058)
   t49 = extract<55:48>(v2058)
   t50 = extract<47:40>(v2058)
   t51 = extract<39:32>(v2058)
   t52 = extract<31:24>(v2058)
   t53 = extract<23:16>(v2058)
   t54 = extract<15:8>(v2058)
   t55 = extract<63:56>(v2056)
   t56 = extract<55:48>(v2056)
   t57 = extract<47:40>(v2056)
   t58 = extract<39:32>(v2056)
   t59 = extract<31:24>(v2056)
   t60 = extract<23:16>(v2056)
   t61 = extract<15:8>(v2056)
   t62 = extract<63:56>(v2051)
   t63 = extract<55:48>(v2051)
   t64 = extract<47:40>(v2051)
   t65 = extract<39:32>(v2051)
   t66 = extract<31:24>(v2051)
   t67 = extract<23:16>(v2051)
   t68 = extract<15:8>(v2051)
   t69 = extract<63:56>(v2053)
   t70 = extract<55:48>(v2053)
   t71 = extract<47:40>(v2053)
   t72 = extract<39:32>(v2053)
   t73 = extract<31:24>(v2053)
   t74 = extract<23:16>(v2053)
   t75 = extract<15:8>(v2053)
   t76 = extract<63:56>(v2055)
   t77 = extract<55:48>(v2055)
   t78 = extract<47:40>(v2055)
   t79 = extract<39:32>(v2055)
   t80 = extract<31:24>(v2055)
   t81 = extract<23:16>(v2055)
   t82 = extract<15:8>(v2055)
   t83 = extract<63:56>(v2057)
   t84 = extract<55:48>(v2057)
   t85 = extract<47:40>(v2057)
   t86 = extract<39:32>(v2057)
   t87 = extract<31:24>(v2057)
   t88 = extract<23:16>(v2057)
   t89 = extract<15:8>(v2057)
   t90 = extract<63:56>(v2403)
   t91 = extract<55:48>(v2403)
   t92 = extract<47:40>(v2403)
   t93 = extract<39:32>(v2403)
   t94 = extract<31:24>(v2403)
   t95 = extract<23:16>(v2403)
   t96 = extract<15:8>(v2403)
   t97 = extract<63:56>(v2059)
   t98 = extract<55:48>(v2059)
   t99 = extract<47:40>(v2059)
  t100 = extract<39:32>(v2059)
  t101 = extract<31:24>(v2059)
  t102 = extract<23:16>(v2059)
  t103 = extract<15:8>(v2059)
  t104 = extract<63:56>(v2049)
  t105 = extract<55:48>(v2049)
  t106 = extract<47:40>(v2049)
  t107 = extract<39:32>(v2049)
  t108 = extract<31:24>(v2049)
  t109 = extract<23:16>(v2049)
  t110 = extract<15:8>(v2049)
  t111 = extract<63:56>(v2829)
  t112 = extract<55:48>(v2829)
  t113 = extract<47:40>(v2829)
  t114 = extract<39:32>(v2829)
  t115 = extract<31:24>(v2829)
  t116 = extract<23:16>(v2829)
  t117 = extract<15:8>(v2829)
  t118 = extract<63:56>(v3767)
  t119 = extract<55:48>(v3767)
  t120 = extract<47:40>(v3767)
  t121 = extract<39:32>(v3767)
  t122 = extract<31:24>(v3767)
  t123 = extract<23:16>(v3767)
  t124 = extract<15:8>(v3767)
  t125 = extract<63:56>(v3795)
  t126 = extract<55:48>(v3795)
  t127 = extract<47:40>(v3795)
  t128 = extract<39:32>(v3795)
  t129 = extract<31:24>(v3795)
  t130 = extract<23:16>(v3795)
  t131 = extract<15:8>(v3795)
  t132 = extract<63:56>(v3808)
  t133 = extract<55:48>(v3808)
  t134 = extract<47:40>(v3808)
  t135 = extract<39:32>(v3808)
  t136 = extract<31:24>(v3808)
  t137 = extract<23:16>(v3808)
  t138 = extract<15:8>(v3808)
  t139 = extract<63:56>(v3836)
  t140 = extract<55:48>(v3836)
  t141 = extract<47:40>(v3836)
  t142 = extract<39:32>(v3836)
  t143 = extract<31:24>(v3836)
  t144 = extract<23:16>(v3836)
  t145 = extract<15:8>(v3836)
  t146 = extract<63:56>(v3888)
  t147 = extract<55:48>(v3888)
  t148 = extract<47:40>(v3888)
  t149 = extract<39:32>(v3888)
  t150 = extract<31:24>(v3888)
  t151 = extract<23:16>(v3888)
  t152 = extract<15:8>(v3888)
  t153 = extract<31:0>(v2059)
  t154 = extract<63:56>(v3902)
  t155 = extract<55:48>(v3902)
  t156 = extract<47:40>(v3902)
  t157 = extract<39:32>(v3902)
  t158 = extract<63:56>(v3915)
  t159 = extract<55:48>(v3915)
  t160 = extract<47:40>(v3915)
  t161 = extract<39:32>(v3915)
  t162 = extract<31:24>(v3915)
  t163 = extract<23:16>(v3915)
  t164 = extract<15:8>(v3915)
  t165 = extract<63:56>(v4042)
  t166 = extract<55:48>(v4042)
  t167 = extract<47:40>(v4042)
  t168 = extract<39:32>(v4042)
  t169 = extract<31:24>(v4042)
  t170 = extract<23:16>(v4042)
  t171 = extract<15:8>(v4042)
  t172 = (0x3fff & extract<31:0>(v3888))
  t173 = extract<63:56>(v4307)
  t174 = extract<55:48>(v4307)
  t175 = extract<47:40>(v4307)
  t176 = extract<39:32>(v4307)
  t177 = extract<31:24>(v4306)
  t178 = extract<23:16>(v4306)
  t179 = extract<15:8>(v4306)
  t180 = extract<63:56>(v6956)
  t181 = extract<55:48>(v6956)
  t182 = extract<47:40>(v6956)
  t183 = extract<39:32>(v6956)
  t184 = extract<63:56>(v7025)
  t185 = extract<55:48>(v7025)
  t186 = extract<47:40>(v7025)
  t187 = extract<39:32>(v7025)
  t188 = extract<31:24>(v7025)
  t189 = extract<23:16>(v7025)
  t190 = extract<15:8>(v7025)
  t191 = extract<63:56>(v7109)
  t192 = extract<55:48>(v7109)
  t193 = extract<47:40>(v7109)
  t194 = extract<39:32>(v7109)
  t195 = extract<31:24>(v7109)
  t196 = extract<23:16>(v7109)
  t197 = extract<15:8>(v7109)
  t198 = extract<31:0>((v7669 + v7602))
  t199 = (extract<31:0>(v7795) + 0xd574d24)
  t200 = extract<63:56>(v8628)
  t201 = extract<55:48>(v8628)
  t202 = extract<47:40>(v8628)
  t203 = extract<39:32>(v8628)
  t204 = extract<31:24>(v8628)
  t205 = extract<23:16>(v8628)
  t206 = extract<15:8>(v8628)
  t207 = extract<63:56>(v8622)
  t208 = extract<55:48>(v8622)
  t209 = extract<47:40>(v8622)
  t210 = extract<31:24>(v8622)
  t211 = extract<23:16>(v8622)
  t212 = extract<15:8>(v8622)
  t213 = extract<63:56>(v8598)
  t214 = extract<55:48>(v8598)
  t215 = extract<47:40>(v8598)
  t216 = extract<31:24>(v8598)
  t217 = extract<23:16>(v8598)
  t218 = extract<15:8>(v8598)
  t219 = extract<63:56>(v8620)
  t220 = extract<55:48>(v8620)
  t221 = extract<47:40>(v8620)
  t222 = extract<31:24>(v8620)
  t223 = extract<23:16>(v8620)
  t224 = extract<15:8>(v8620)
  t225 = extract<63:56>(v8606)
  t226 = extract<55:48>(v8606)
  t227 = extract<47:40>(v8606)
  t228 = extract<39:32>(v8606)
  t229 = extract<31:24>(v8606)
  t230 = extract<23:16>(v8606)
  t231 = extract<15:8>(v8606)
  t232 = extract<63:56>(v8638)
  t233 = extract<55:48>(v8638)
  t234 = extract<47:40>(v8638)
  t235 = extract<39:32>(v8638)
  t236 = extract<31:24>(v8638)
  t237 = extract<23:16>(v8638)
  t238 = extract<15:8>(v8638)
  t239 = extract<63:56>(v8636)
  t240 = extract<55:48>(v8636)
  t241 = extract<47:40>(v8636)
  t242 = extract<39:32>(v8636)
  t243 = extract<31:24>(v8636)
  t244 = extract<23:16>(v8636)
  t245 = extract<15:8>(v8636)
  t246 = extract<7:0>(v2059)
  t247 = extract<63:56>(v10058)
  t248 = extract<55:48>(v10058)
  t249 = extract<47:40>(v10058)
  t250 = extract<39:32>(v10058)
  t251 = extract<31:24>(v10058)
  t252 = extract<23:16>(v10058)
  t253 = extract<15:8>(v10058)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141819ba1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141fb3771: mov rbp, rsp
    rbp = v2803;

    // 0x141fb377b: mov r11, r12
    r11 = v2673;

    // 0x141fb377e: mov r8, qword ptr [r12 + 0x90]
    r8 = v2267;

    // 0x141fb3786: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x141fb378e: mov rdx, qword ptr [r12 + 0x1ac]
    rdx = v2764;

    // 0x141fb37ae: sub r13, rdi
    r13 = t1;

    // 0x141fb37b8: mov rax, r13
    rax = v2855;

    // 0x141fb37bb: sub rax, r12
    rax = t2;

    // 0x141fb37c8: add rcx, rax
    rcx = t3;

    // 0x141fb3827: add r12, rdi
    r12 = t4;

    // 0x141fb382a: add r12, rcx
    r12 = v3000;

    // 0x141fb3837: mov rdx, r8
    rdx = v2827;

    // 0x141fb383a: mov rsi, r8
    rsi = v2827;

    // 0x141fb3844: mov rcx, rsi
    rcx = v3029;

    // 0x141fb384b: mov r14, rsi
    r14 = v3029;

    // 0x141fb385f: mov r9, rdx
    r9 = v3018;

    // 0x141fb3862: mov r10, rdx
    r10 = v3018;

    // 0x141fb386c: mov rcx, r9
    rcx = v3071;

    // 0x141fb3873: mov rdx, r9
    rdx = v3071;

    // 0x141fb3895: mov r8, r10
    r8 = v3062;

    // 0x141fb3898: mov r9, r10
    r9 = v3062;

    // 0x141fb38a6: mov rcx, r8
    rcx = v3146;

    // 0x141fb38ad: mov r10, r8
    r10 = v3146;

    // 0x141fb38c8: mov rcx, r9
    rcx = v3184;

    // 0x141fb38cf: mov r15, r9
    r15 = v3184;

    // 0x141fb3933: mov rcx, qword ptr [r11 + 0x1a4]
    rcx = v2749;

    // 0x141fb3944: mov rsi, rcx
    rsi = v3342;

    // 0x141fb3947: mov r14, rcx
    r14 = v3342;

    // 0x141fb3951: mov rcx, rsi
    rcx = v3357;

    // 0x141fb3958: mov rdi, rsi
    rdi = v3357;

    // 0x141fb3969: mov rax, r14
    rax = v3348;

    // 0x141fb396c: mov r15, r14
    r15 = v3348;

    // 0x141fb3980: mov rcx, rax
    rcx = v3410;

    // 0x141fb3987: mov r14, rax
    r14 = v3410;

    // 0x141fb398e: shr r14, cl
    r14 = v3425;

    // 0x141fb39b4: mov rax, r15
    rax = v3399;

    // 0x141fb39b7: mov rdx, r15
    rdx = v3399;

    // 0x141fb39cf: mov rcx, rax
    rcx = v3507;

    // 0x141fb39d6: mov r15, rax
    r15 = v3507;

    // 0x141fb3a0d: mov rax, rdx
    rax = v3485;

    // 0x141fb3a21: mov rcx, rax
    rcx = v3611;

    // 0x141fb3a28: mov r15, rax
    r15 = v3611;

    // 0x141fb3a5b: mov rcx, rax
    rcx = v3688;

    // 0x141fb3a71: or rax, rcx
    rax = v3731;

    // 0x141fb3a7e: imul rcx, rax
    rcx = v3740;

    // 0x141fb3a96: imul rdx, qword ptr [r11 + 0x88]
    rdx = v2058;

    // 0x141fb3aa2: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x141fb3aac: mov rcx, qword ptr [r11 + 8]
    rcx = v2048;

    // 0x141fb3ab7: mov rcx, qword ptr [r11 + 0x30]
    rcx = v2050;

    // 0x141fb3ac2: mov rsi, qword ptr [r11 + 0xa8]
    rsi = v2315;

    // 0x141fb3ac9: mov rcx, qword ptr [r11 + 0xc0]
    rcx = v2390;

    // 0x141fb3ad4: mov rcx, qword ptr [r11 + 0xe8]
    rcx = v2051;

    // 0x141fb3ae2: mov rcx, qword ptr [r11 + 0xf0]
    rcx = v2406;

    // 0x141fb3b0c: mov r9, qword ptr [r11 + 0x150]
    r9 = v2403;

    // 0x141fb3b1a: mov ecx, dword ptr [r11 + 0x158]
    rcx = t5;

    // 0x141fb3b28: mov rcx, qword ptr [r11 + 0x170]
    rcx = v2049;

    // 0x141fb3b44: mov rax, qword ptr [r11 + 0x19c]
    rax = v2736;

    // 0x141fb3b6a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2831;

    // 0x141fb3b7b: mov rcx, rdi
    rcx = v3971;

    // 0x141fb3b8e: mov r11, qword ptr [rbp - 0x30]
    r11 = v2983;

    // 0x141fb3b99: add rax, r8
    rax = v4005;

    // 0x141fb3bb3: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2829;

    // 0x141fb3bba: add r8, rbx
    r8 = t6;

    // 0x141fb3bbd: add r8, rcx
    r8 = t7;

    // 0x141fb3bdb: sub r13, rax
    r13 = t8;

    // 0x141fb3be8: add rcx, r13
    rcx = t9;

    // 0x141fb3bef: add rax, rbx
    rax = t10;

    // 0x141fb3bf2: add rax, rcx
    rax = v4094;

    // 0x141fb3c0d: mov rbx, rdx
    rbx = v3960;

    // 0x141fb3c13: mov rdx, rdi
    rdx = v3971;

    // 0x141fb3c2d: add rcx, r8
    rcx = v4149;

    // 0x141fb3c4b: mov rax, rdi
    rax = v3971;

    // 0x141fb3c65: mov rdx, rsi
    rdx = v3821;

    // 0x141fb3c6c: add r8, rcx
    r8 = v4211;

    // 0x141fb3c79: mov r12, rbx
    r12 = v4116;

    // 0x141fb3c7f: mov rax, rdi
    rax = v3971;

    // 0x141fb3c99: add rsi, rcx
    rsi = v4275;

    // 0x141fb3caa: and r12d, r9d
    r12 = t11;

    // 0x141fb3cb2: mov r9, r10
    r9 = v3956;

    // 0x141fb3cd6: mov r13, r10
    r13 = v3956;

    // 0x141fb3ce5: mov r15, r13
    r15 = v4385;

    // 0x141fb3d2c: mov rax, r13
    rax = v4385;

    // 0x141fb3d33: mov rbx, r13
    rbx = v4385;

    // 0x141fb3d98: mov r12, qword ptr [rbp - 0x20]
    r12 = v2831;

    // 0x141fb3d9f: mov rcx, rdi
    rcx = v3971;

    // 0x141fb3db6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3821;

    // 0x141fb3dbd: add rax, rdx
    rax = v4719;

    // 0x141fb3df5: mov rcx, rdi
    rcx = v3971;

    // 0x141fb3e0f: add rax, rdx
    rax = v4800;

    // 0x141fb3e47: mov rax, rdi
    rax = v3971;

    // 0x141fb3e61: add r8, rcx
    r8 = v4881;

    // 0x141fb3e88: add rdx, rax
    rdx = v4928;

    // 0x141fb3ea9: mov r9, qword ptr [rbp - 0x78]
    r9 = v3399;

    // 0x141fb3ead: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3941;

    // 0x141fb3ec3: mov rdi, r9
    rdi = v4975;

    // 0x141fb3ecd: mov rcx, rdi
    rcx = v4993;

    // 0x141fb3ed4: mov r10, rdi
    r10 = v4993;

    // 0x141fb3eeb: mov r11, r9
    r11 = v4975;

    // 0x141fb3ef5: mov rcx, r11
    rcx = v5040;

    // 0x141fb3efc: mov r14, r11
    r14 = v5040;

    // 0x141fb3f11: mov r13, r14
    r13 = v5080;

    // 0x141fb3f1e: mov rdi, r9
    rdi = v4975;

    // 0x141fb3f28: mov rcx, rdi
    rcx = v5097;

    // 0x141fb3f2f: mov r11, rdi
    r11 = v5097;

    // 0x141fb3f5a: mov rdi, r9
    rdi = v4975;

    // 0x141fb3f64: mov rcx, rdi
    rcx = v5164;

    // 0x141fb3f6b: mov r11, rdi
    r11 = v5164;

    // 0x141fb3f72: shr r11, cl
    r11 = v5179;

    // 0x141fb3f9b: mov rax, rsi
    rax = v4973;

    // 0x141fb3fd9: mov rcx, r9
    rcx = v5310;

    // 0x141fb3fe0: mov r14, r9
    r14 = v5310;

    // 0x141fb4015: mov r11, rdi
    r11 = v5383;

    // 0x141fb4018: mov r8, rsi
    r8 = v4973;

    // 0x141fb4030: mov r10, r8
    r10 = v5396;

    // 0x141fb403a: mov rcx, r10
    rcx = v5415;

    // 0x141fb4041: mov r9, r10
    r9 = v5415;

    // 0x141fb4071: mov rsi, r8
    rsi = v5396;

    // 0x141fb407b: mov rcx, rsi
    rcx = v5497;

    // 0x141fb4082: mov rdi, rsi
    rdi = v5497;

    // 0x141fb40b6: mov rdi, r8
    rdi = v5396;

    // 0x141fb40c0: mov rcx, rdi
    rcx = v5578;

    // 0x141fb40c7: mov r10, rdi
    r10 = v5578;

    // 0x141fb40fa: mov rdi, r8
    rdi = v5396;

    // 0x141fb4104: mov rcx, rdi
    rcx = v5662;

    // 0x141fb410b: mov r10, rdi
    r10 = v5662;

    // 0x141fb4136: mov rdi, rcx
    rdi = v5723;

    // 0x141fb414e: mov rcx, r8
    rcx = v5752;

    // 0x141fb4155: mov rsi, r8
    rsi = v5752;

    // 0x141fb4170: mov rcx, rsi
    rcx = v5792;

    // 0x141fb4173: sub rcx, rax
    rcx = v5810;

    // 0x141fb4187: add rdx, rax
    rdx = v5537;

    // 0x141fb418a: mov r9, rdx
    r9 = v5834;

    // 0x141fb4197: mov r11, qword ptr [rbp - 0x40]
    r11 = v4385;

    // 0x141fb419b: mov r8, r11
    r8 = v5846;

    // 0x141fb419e: xor r8, rsi
    r8 = v5844;

    // 0x141fb41a5: mov rcx, r8
    rcx = v5857;

    // 0x141fb41ac: mov rdx, r8
    rdx = v5857;

    // 0x141fb41c0: mov r10, r11
    r10 = v5846;

    // 0x141fb41c3: xor r10, rdi
    r10 = v5886;

    // 0x141fb41ca: mov rcx, r10
    rcx = v5897;

    // 0x141fb41d1: mov rax, r10
    rax = v5897;

    // 0x141fb4202: sub rsi, r9
    rsi = v5970;

    // 0x141fb4205: imul rsi, rcx
    rsi = v5972;

    // 0x141fb4209: mov r15, rsi
    r15 = v5980;

    // 0x141fb423c: mov rsi, r11
    rsi = v5846;

    // 0x141fb423f: xor rsi, rdx
    rsi = v6034;

    // 0x141fb4246: mov rcx, rsi
    rcx = v6045;

    // 0x141fb424d: mov rdi, rsi
    rdi = v6045;

    // 0x141fb4293: mov rdi, r11
    rdi = v5846;

    // 0x141fb4296: xor rdi, rsi
    rdi = v6142;

    // 0x141fb429d: mov rcx, rdi
    rcx = v6153;

    // 0x141fb42a4: mov r10, rdi
    r10 = v6153;

    // 0x141fb42ef: mov r8, rcx
    r8 = v6269;

    // 0x141fb42fc: mov rsi, r11
    rsi = v5846;

    // 0x141fb42ff: xor rsi, rdx
    rsi = v6278;

    // 0x141fb4306: mov rcx, rsi
    rcx = v6289;

    // 0x141fb430d: mov r14, rsi
    r14 = v6289;

    // 0x141fb4314: shr r14, cl
    r14 = v6304;

    // 0x141fb432b: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3782;

    // 0x141fb433c: sub r14, r9
    r14 = v6329;

    // 0x141fb433f: mov rax, r15
    rax = v5984;

    // 0x141fb4352: mov r15, r8
    r15 = v6276;

    // 0x141fb4359: lea rcx, [rax + rdi]
    rcx = v6375;

    // 0x141fb4364: mov r8, rax
    r8 = v6375;

    // 0x141fb4367: add rcx, r9
    rcx = v6401;

    // 0x141fb436a: mov rax, r9
    rax = v5842;

    // 0x141fb43a8: mov r11, qword ptr [rbp - 0x68]
    r11 = v3062;

    // 0x141fb43b3: mov rcx, r11
    rcx = v6505;

    // 0x141fb43ba: mov r10, r11
    r10 = v6505;

    // 0x141fb43dc: mov r14, r12
    r14 = v4684;

    // 0x141fb43f8: mov rsi, r13
    rsi = v6338;

    // 0x141fb4401: mov rcx, r10
    rcx = v6545;

    // 0x141fb4404: sub rcx, rax
    rcx = v6626;

    // 0x141fb440a: sub rcx, rdi
    rcx = v6636;

    // 0x141fb440d: sub rcx, rdx
    rcx = v6644;

    // 0x141fb441d: mov r13, qword ptr [rbp - 0x78]
    r13 = v3399;

    // 0x141fb4432: mov rcx, r13
    rcx = v6681;

    // 0x141fb4439: mov r11, r13
    r11 = v6681;

    // 0x141fb445e: sub r11, rax
    r11 = v6721;

    // 0x141fb4464: sub r11, rdi
    r11 = v6754;

    // 0x141fb4467: mov r8, qword ptr [rbp - 0x10]
    r8 = v6476;

    // 0x141fb446f: sub r11, rdx
    r11 = v6762;

    // 0x141fb4472: sub r11, r10
    r11 = v6776;

    // 0x141fb4482: add rax, rsi
    rax = v6608;

    // 0x141fb448c: add rax, rdx
    rax = v6810;

    // 0x141fb448f: add rax, r10
    rax = v6818;

    // 0x141fb449f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3688;

    // 0x141fb44a7: add rsi, rcx
    rsi = v6836;

    // 0x141fb44aa: mov r11, rsi
    r11 = v6850;

    // 0x141fb44b6: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3795;

    // 0x141fb44bd: mov r10, qword ptr [rbp - 0x100]
    r10 = v3902;

    // 0x141fb44c4: sub rsi, r10
    rsi = t12;

    // 0x141fb44da: or rdi, rax
    rdi = v6905;

    // 0x141fb44dd: mov r9, rdx
    r9 = v6844;

    // 0x141fb44e0: or r9, r8
    r9 = v6770;

    // 0x141fb44e3: mov r8, r9
    r8 = v6927;

    // 0x141fb44e6: or r8, rdi
    r8 = v6918;

    // 0x141fb44e9: or r8, r15
    r8 = v6395;

    // 0x141fb44ec: mov rax, rsi
    rax = v6879;

    // 0x141fb44f3: add rax, r10
    rax = v6877;

    // 0x141fb44f6: mov r12, qword ptr [rbp - 0x110]
    r12 = v2825;

    // 0x141fb4506: mov r10, qword ptr [rbp - 0x118]
    r10 = v3849;

    // 0x141fb4510: mov rax, qword ptr [rbp - 0x120]
    rax = v3808;

    // 0x141fb4517: sub rax, rcx
    rax = v6992;

    // 0x141fb451e: add rax, rcx
    rax = v6990;

    // 0x141fb4526: mov rax, qword ptr [rbp - 0x58]
    rax = v3767;

    // 0x141fb453c: mov rax, r14
    rax = v6580;

    // 0x141fb455b: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3888;

    // 0x141fb4562: shr rdx, cl
    rdx = t13;

    // 0x141fb4565: mov rax, qword ptr [rbp - 0x128]
    rax = v3836;

    // 0x141fb456c: sub rax, rdx
    rax = t14;

    // 0x141fb4573: add rax, rdx
    rax = v7088;

    // 0x141fb4597: add rax, r8
    rax = v7134;

    // 0x141fb45a3: sub r8, rax
    r8 = v7130;

    // 0x141fb45b0: add rax, r8
    rax = v7167;

    // 0x141fb45b3: imul rax, qword ptr [rbp - 0xd0]
    rax = v7169;

    // 0x141fb45bf: or rdi, r15
    rdi = v6395;

    // 0x141fb45fa: add rsi, r10
    rsi = v6988;

    // 0x141fb45fd: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3928;

    // 0x141fb4604: mov rdx, r14
    rdx = v7256;

    // 0x141fb4607: sub rdx, r10
    rdx = v7258;

    // 0x141fb4618: add rdx, rax
    rdx = v7260;

    // 0x141fb461b: mov r15, qword ptr [rbp - 0x48]
    r15 = v6589;

    // 0x141fb4623: add rsi, rdx
    rsi = v7284;

    // 0x141fb4626: sub rax, rdx
    rax = v7244;

    // 0x141fb4629: add rcx, rax
    rcx = v7296;

    // 0x141fb462c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6476;

    // 0x141fb4634: add rsi, rcx
    rsi = v7314;

    // 0x141fb4637: sub rax, rcx
    rax = v7296;

    // 0x141fb463a: mov r10, qword ptr [rbp - 0x80]
    r10 = v3688;

    // 0x141fb4642: add rax, rsi
    rax = v7318;

    // 0x141fb464d: mov rax, qword ptr [rbp - 0xc8]
    rax = v6127;

    // 0x141fb465b: or r9, qword ptr [rbp - 0x50]
    r9 = v6905;

    // 0x141fb465f: or r9, qword ptr [rbp - 0xc0]
    r9 = v6224;

    // 0x141fb4673: imul rax, r9
    rax = v7389;

    // 0x141fb469e: imul rax, r9
    rax = v7420;

    // 0x141fb46c9: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3915;

    // 0x141fb46d0: imul rax, rcx
    rax = t15;

    // 0x141fb46d4: sub rcx, r11
    rcx = t16;

    // 0x141fb46e1: add rcx, rsi
    rcx = t17;

    // 0x141fb46e8: sub rax, rdi
    rax = v7455;

    // 0x141fb46eb: sub rax, r11
    rax = t18;

    // 0x141fb46ee: add rax, rsi
    rax = t19;

    // 0x141fb46f5: sub rcx, rax
    rcx = v7469;

    // 0x141fb46f8: sub rcx, rdi
    rcx = v7509;

    // 0x141fb46fb: add rdi, r11
    rdi = v7042;

    // 0x141fb46fe: add rdi, rax
    rdi = v7525;

    // 0x141fb4712: add rax, rcx
    rax = v7543;

    // 0x141fb4738: add rax, qword ptr [rbp - 0xb0]
    rax = t20;

    // 0x141fb473f: add rax, qword ptr [rbp - 0x58]
    rax = t21;

    // 0x141fb474c: mov r11, qword ptr [rbp - 0x28]
    r11 = v5723;

    // 0x141fb477d: lea edx, [rcx + rax]
    rdx = t22;

    // 0x141fb47ac: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3941;

    // 0x141fb47c6: shr rax, 0x20
    rax = t23;

    // 0x141fb47cc: add eax, ecx
    rax = t24;

    // 0x141fb47d8: mov r10, r15
    r10 = v7282;

    // 0x141fb4800: mov rax, qword ptr [rbp - 0xe8]
    rax = v5239;

    // 0x141fb481a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3823;

    // 0x141fb481e: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3782;

    // 0x141fb485f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3399;

    // 0x141fb4924: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6348;

    // 0x141fb494b: mov rax, rdx
    rax = v8330;

    // 0x141fb495a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7217;

    // 0x141fb495e: sub r8, rdi
    r8 = v7199;

    // 0x141fb4972: sub r8, rax
    r8 = v8414;

    // 0x141fb4991: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5457;

    // 0x141fb4999: sub r8, rcx
    r8 = v8436;

    // 0x141fb49a4: add rsi, rbx
    rsi = v7943;

    // 0x141fb49a7: add rsi, qword ptr [rbp - 0x20]
    rsi = v8486;

    // 0x141fb49af: add rsi, rdi
    rsi = v8502;

    // 0x141fb49b2: add rsi, rax
    rsi = v8510;

    // 0x141fb49b5: add rsi, rcx
    rsi = v8518;

    // 0x141fb49b8: add rsi, r8
    rsi = v8526;

    // 0x141fb49d3: pop rbp
    rbp = v2057;

    // 0x140442854: mov rsp, r12
    rsp = v6964;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6956;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7006;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7025;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7109;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7340;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7405;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7436;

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
    rdx = v7555;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400f59ba: lea rbp, [rsp + 0x80]
    rbp = 0x7fff001feda0;

    // 0x1400f59c2: mov r15, r9
    r15 = v8616;

    // 0x1400f59da: mov r9, qword ptr [rbp + 0x280]
    r9 = v4662;

    // 0x1400f59eb: mov r8, r9
    r8 = v8798;

    // 0x1400f59f2: mov rax, r8
    rax = v8804;

    // 0x1400f59f9: mov rcx, r8
    rcx = v8804;

    // 0x1400f5e58: imul r13, rax
    r13 = 0xca01190a6ed5c5fe;

    // 0x1400f5e94: imul rbx, rax
    rbx = 0x4056a3d97f601018;

    // 0x1400f5ea9: imul r14, rax
    r14 = 0x1ca2ed859bf84070;

    // 0x1400f5ec6: imul r12, rax
    r12 = 0xfe0f21360bf8f848;

    // 0x1400f5f1a: xor rsi, r11
    rsi = 0xbb5be6e2eb240465;

    // 0x1400f5f27: imul r10, rax
    r10 = 0x2b036ea249ae13d4;

    // 0x1400f5f42: xor r11, r8
    r11 = 0x24bcf7d2f39935c9;

    // 0x1400f5f4c: xor r9d, 0x4773486e
    r9 = 0x36682940;

    // 0x1400f5f98: xor r8, r14
    r8 = 0xdfad48933a050a90;

    // 0x1400f5fbb: mov rdi, qword ptr [rbp + 0x298]
    rdi = v4827;

    // 0x1400f5fc2: shl r15, 0xe
    r15 = t25;

    // 0x1400f5fc6: or r15, qword ptr [rbp + 0x290]
    r15 = t26;

    // 0x1400f5fd0: or rdi, qword ptr [rbp + 0x2a0]
    rdi = v10065;

    // 0x1400f6028: mov rax, qword ptr [rbp + 0x1d0]
    rax = v8642;

    // 0x1400f603d: mov rcx, qword ptr [rbp + 0x1b0]
    rcx = v9263;

    // 0x1400f6044: xor rcx, qword ptr [rbp + 0x280]
    rcx = 0x3eb65077c2a0192d;

    // 0x1400f604b: mov rdx, qword ptr [rbp + 0x120]
    rdx = v9289;

    // 0x1400f6052: mov rax, qword ptr [rbp + 0x190]
    rax = v9210;

    // 0x1400f6059: call rax
    rsp = 0x7fff001fed18;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t27;
    *(uint8_t*)0x7fff001fee4e = t28;
    *(uint8_t*)0x7fff001fee4d = t29;
    *(uint8_t*)0x7fff001fee4c = t30;
    *(uint8_t*)0x7fff001fee4b = t31;
    *(uint8_t*)0x7fff001fee4a = t32;
    *(uint8_t*)0x7fff001fee49 = t33;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t34;
    *(uint8_t*)0x7fff001fee76 = t35;
    *(uint8_t*)0x7fff001fee75 = t36;
    *(uint8_t*)0x7fff001fee74 = t37;
    *(uint8_t*)0x7fff001fee73 = t38;
    *(uint8_t*)0x7fff001fee72 = t39;
    *(uint8_t*)0x7fff001fee71 = t40;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t41;
    *(uint8_t*)0x7fff001fee96 = t42;
    *(uint8_t*)0x7fff001fee95 = t43;
    *(uint8_t*)0x7fff001fee94 = t44;
    *(uint8_t*)0x7fff001fee93 = t45;
    *(uint8_t*)0x7fff001fee92 = t46;
    *(uint8_t*)0x7fff001fee91 = t47;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t48;
    *(uint8_t*)0x7fff001feece = t49;
    *(uint8_t*)0x7fff001feecd = t50;
    *(uint8_t*)0x7fff001feecc = t51;
    *(uint8_t*)0x7fff001feecb = t52;
    *(uint8_t*)0x7fff001feeca = t53;
    *(uint8_t*)0x7fff001feec9 = t54;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t55;
    *(uint8_t*)0x7fff001fee26 = t56;
    *(uint8_t*)0x7fff001fee25 = t57;
    *(uint8_t*)0x7fff001fee24 = t58;
    *(uint8_t*)0x7fff001fee23 = t59;
    *(uint8_t*)0x7fff001fee22 = t60;
    *(uint8_t*)0x7fff001fee21 = t61;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t62;
    *(uint8_t*)0x7fff001fef2e = t63;
    *(uint8_t*)0x7fff001fef2d = t64;
    *(uint8_t*)0x7fff001fef2c = t65;
    *(uint8_t*)0x7fff001fef2b = t66;
    *(uint8_t*)0x7fff001fef2a = t67;
    *(uint8_t*)0x7fff001fef29 = t68;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t69;
    *(uint8_t*)0x7fff001fef3e = t70;
    *(uint8_t*)0x7fff001fef3d = t71;
    *(uint8_t*)0x7fff001fef3c = t72;
    *(uint8_t*)0x7fff001fef3b = t73;
    *(uint8_t*)0x7fff001fef3a = t74;
    *(uint8_t*)0x7fff001fef39 = t75;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t76;
    *(uint8_t*)0x7fff001fef46 = t77;
    *(uint8_t*)0x7fff001fef45 = t78;
    *(uint8_t*)0x7fff001fef44 = t79;
    *(uint8_t*)0x7fff001fef43 = t80;
    *(uint8_t*)0x7fff001fef42 = t81;
    *(uint8_t*)0x7fff001fef41 = t82;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t83;
    *(uint8_t*)0x7fff001fef66 = t84;
    *(uint8_t*)0x7fff001fef65 = t85;
    *(uint8_t*)0x7fff001fef64 = t86;
    *(uint8_t*)0x7fff001fef63 = t87;
    *(uint8_t*)0x7fff001fef62 = t88;
    *(uint8_t*)0x7fff001fef61 = t89;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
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
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t90;
    *(uint8_t*)0x7fff001fef96 = t91;
    *(uint8_t*)0x7fff001fef95 = t92;
    *(uint8_t*)0x7fff001fef94 = t93;
    *(uint8_t*)0x7fff001fef93 = t94;
    *(uint8_t*)0x7fff001fef92 = t95;
    *(uint8_t*)0x7fff001fef91 = t96;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t97;
    *(uint8_t*)0x7fff001fef9e = t98;
    *(uint8_t*)0x7fff001fef9d = t99;
    *(uint8_t*)0x7fff001fef9c = t100;
    *(uint8_t*)0x7fff001fef9b = t101;
    *(uint8_t*)0x7fff001fef9a = t102;
    *(uint8_t*)0x7fff001fef99 = t103;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t104;
    *(uint8_t*)0x7fff001fefb6 = t105;
    *(uint8_t*)0x7fff001fefb5 = t106;
    *(uint8_t*)0x7fff001fefb4 = t107;
    *(uint8_t*)0x7fff001fefb3 = t108;
    *(uint8_t*)0x7fff001fefb2 = t109;
    *(uint8_t*)0x7fff001fefb1 = t110;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140398e3c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141819bb2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141819bcc: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2736;

    // 0x141819bde: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v2749;

    // 0x141819bf3: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v2764;

    // 0x141fb3770: push rbp
    *(uint8_t*)0x7fff001fee37 = t83;
    *(uint8_t*)0x7fff001fee36 = t84;
    *(uint8_t*)0x7fff001fee35 = t85;
    *(uint8_t*)0x7fff001fee34 = t86;
    *(uint8_t*)0x7fff001fee33 = t87;
    *(uint8_t*)0x7fff001fee32 = t88;
    *(uint8_t*)0x7fff001fee31 = t89;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141fb3796: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2831;

    // 0x141fb37b1: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t111;
    *(uint8_t*)0x7fff001fed86 = t112;
    *(uint8_t*)0x7fff001fed85 = t113;
    *(uint8_t*)0x7fff001fed84 = t114;
    *(uint8_t*)0x7fff001fed83 = t115;
    *(uint8_t*)0x7fff001fed82 = t116;
    *(uint8_t*)0x7fff001fed81 = t117;
    *(uint64_t*)0x7fff001fed80 = v2829;

    // 0x141fb37d5: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfde4b6201d402725;

    // 0x141fb37e8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfde4b6201d402726;

    // 0x141fb37fa: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2253ae1c03ba5326;

    // 0x141fb3801: mov dword ptr [rbp - 0x14], esi
    *(uint32_t*)0x7fff001fee1c = 0x1;

    // 0x141fb380e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2253ae1c03ba5325;

    // 0x141fb3819: mov dword ptr [rbp - 0x48], ebx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x141fb381f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2983;

    // 0x141fb389b: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3062;

    // 0x141fb38e7: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3118;

    // 0x141fb3906: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141fb39a7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4fcdd31fdffe4380;

    // 0x141fb39ae: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x141fb39ba: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0xc4;
    *(uint8_t*)0x7fff001fedbe = 0xa;
    *(uint8_t*)0x7fff001fedbd = 0xd6;
    *(uint8_t*)0x7fff001fedbc = 0x35;
    *(uint8_t*)0x7fff001fedbb = 0xdd;
    *(uint8_t*)0x7fff001fedba = 0x8e;
    *(uint8_t*)0x7fff001fedb9 = 0xd9;
    *(uint64_t*)0x7fff001fedb8 = v3399;

    // 0x141fb39f0: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3393;

    // 0x141fb3a00: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5b8483c0f5ec3c05;

    // 0x141fb3a07: mov dword ptr [rbp - 0x8c], esi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x141fb3a46: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd20678c2c2c12e6a;

    // 0x141fb3a5e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3688;

    // 0x141fb3a8f: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2825;

    // 0x141fb3a9e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t118;
    *(uint8_t*)0x7fff001fedde = t119;
    *(uint8_t*)0x7fff001feddd = t120;
    *(uint8_t*)0x7fff001feddc = t121;
    *(uint8_t*)0x7fff001feddb = t122;
    *(uint8_t*)0x7fff001fedda = t123;
    *(uint8_t*)0x7fff001fedd9 = t124;
    *(uint64_t*)0x7fff001fedd8 = v3767;

    // 0x141fb3aa5: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xbf;
    *(uint8_t*)0x7fff001fed96 = 0x15;
    *(uint8_t*)0x7fff001fed95 = 0x82;
    *(uint8_t*)0x7fff001fed94 = 0x74;
    *(uint8_t*)0x7fff001fed93 = 0xeb;
    *(uint8_t*)0x7fff001fed92 = 0x47;
    *(uint8_t*)0x7fff001fed91 = 0xc3;
    *(uint64_t*)0x7fff001fed90 = v3782;

    // 0x141fb3ab0: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t125;
    *(uint8_t*)0x7fff001fed2e = t126;
    *(uint8_t*)0x7fff001fed2d = t127;
    *(uint8_t*)0x7fff001fed2c = t128;
    *(uint8_t*)0x7fff001fed2b = t129;
    *(uint8_t*)0x7fff001fed2a = t130;
    *(uint8_t*)0x7fff001fed29 = t131;
    *(uint64_t*)0x7fff001fed28 = v3795;

    // 0x141fb3abb: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t132;
    *(uint8_t*)0x7fff001fed16 = t133;
    *(uint8_t*)0x7fff001fed15 = t134;
    *(uint8_t*)0x7fff001fed14 = t135;
    *(uint8_t*)0x7fff001fed13 = t136;
    *(uint8_t*)0x7fff001fed12 = t137;
    *(uint8_t*)0x7fff001fed11 = t138;
    *(uint64_t*)0x7fff001fed10 = v3808;

    // 0x141fb3ad0: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3823;

    // 0x141fb3adb: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t139;
    *(uint8_t*)0x7fff001fed0e = t140;
    *(uint8_t*)0x7fff001fed0d = t141;
    *(uint8_t*)0x7fff001fed0c = t142;
    *(uint8_t*)0x7fff001fed0b = t143;
    *(uint8_t*)0x7fff001fed0a = t144;
    *(uint8_t*)0x7fff001fed09 = t145;
    *(uint64_t*)0x7fff001fed08 = v3836;

    // 0x141fb3ae9: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3849;

    // 0x141fb3af7: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3862;

    // 0x141fb3b05: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3875;

    // 0x141fb3b13: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t146;
    *(uint8_t*)0x7fff001fed3e = t147;
    *(uint8_t*)0x7fff001fed3d = t148;
    *(uint8_t*)0x7fff001fed3c = t149;
    *(uint8_t*)0x7fff001fed3b = t150;
    *(uint8_t*)0x7fff001fed3a = t151;
    *(uint8_t*)0x7fff001fed39 = t152;
    *(uint64_t*)0x7fff001fed38 = v3888;

    // 0x141fb3b1a: mov ecx, dword ptr [r11 + 0x158]
    *(bytes<0>*)<sym> = t153;

    // 0x141fb3b21: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t154;
    *(uint8_t*)0x7fff001fed36 = t155;
    *(uint8_t*)0x7fff001fed35 = t156;
    *(uint8_t*)0x7fff001fed34 = t157;
    *(uint8_t*)0x7fff001fed33 = t101;
    *(uint8_t*)0x7fff001fed32 = t102;
    *(uint8_t*)0x7fff001fed31 = t103;
    *(uint64_t*)0x7fff001fed30 = v3902;

    // 0x141fb3b2f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t158;
    *(uint8_t*)0x7fff001fecfe = t159;
    *(uint8_t*)0x7fff001fecfd = t160;
    *(uint8_t*)0x7fff001fecfc = t161;
    *(uint8_t*)0x7fff001fecfb = t162;
    *(uint8_t*)0x7fff001fecfa = t163;
    *(uint8_t*)0x7fff001fecf9 = t164;
    *(uint64_t*)0x7fff001fecf8 = v3915;

    // 0x141fb3b3d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x7a;
    *(uint8_t*)0x7fff001fed8a = 0x6d;
    *(uint8_t*)0x7fff001fed89 = 0x1c;
    *(uint64_t*)0x7fff001fed88 = v3928;

    // 0x141fb3b4b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x3d;
    *(uint8_t*)0x7fff001fed9e = 0x43;
    *(uint8_t*)0x7fff001fed9d = 0xb1;
    *(uint8_t*)0x7fff001fed9c = 0x67;
    *(uint8_t*)0x7fff001fed9b = 0x73;
    *(uint8_t*)0x7fff001fed9a = 0xb6;
    *(uint8_t*)0x7fff001fed99 = 0xc6;
    *(uint64_t*)0x7fff001fed98 = v3941;

    // 0x141fb3bca: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001ff057 = t165;
    *(uint8_t*)0x7fff001ff056 = t166;
    *(uint8_t*)0x7fff001ff055 = t167;
    *(uint8_t*)0x7fff001ff054 = t168;
    *(uint8_t*)0x7fff001ff053 = t169;
    *(uint8_t*)0x7fff001ff052 = t170;
    *(uint8_t*)0x7fff001ff051 = t171;
    *(uint64_t*)0x7fff001ff050 = v4042;

    // 0x141fb3c3a: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v4112;

    // 0x141fb3c68: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3821;

    // 0x141fb3caa: and r12d, r9d
    *(bytes<0>*)<sym> = t172;

    // 0x141fb3cf6: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb3cfc: cmp eax, edx
    *(bytes<0>*)<sym> = 0x8727e66;

    // 0x141fb3d0f: mov qword ptr [rax + r8], r12
    *(uint8_t*)0x7fff001ff037 = t173;
    *(uint8_t*)0x7fff001ff036 = t174;
    *(uint8_t*)0x7fff001ff035 = t175;
    *(uint8_t*)0x7fff001ff034 = t176;
    *(uint8_t*)0x7fff001ff033 = t177;
    *(uint8_t*)0x7fff001ff032 = t178;
    *(uint8_t*)0x7fff001ff031 = t179;
    *(uint64_t*)0x7fff001ff030 = v4307;

    // 0x141fb3d2f: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v4385;

    // 0x141fb3d46: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb3d53: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb3d5e: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x1ee3dc2a;

    // 0x141fb3d8a: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001ff027 = 0x93;
    *(uint8_t*)0x7fff001ff026 = 0xdc;
    *(uint8_t*)0x7fff001ff025 = 0x7b;
    *(uint8_t*)0x7fff001ff024 = 0x85;
    *(uint8_t*)0x7fff001ff023 = 0x48;
    *(uint8_t*)0x7fff001ff022 = 0x72;
    *(uint8_t*)0x7fff001ff021 = 0x7e;
    *(uint64_t*)0x7fff001ff020 = v4662;

    // 0x141fb3de4: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v4746;

    // 0x141fb3e36: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x8;
    *(uint64_t*)0x7fff001ff038 = v4827;

    // 0x141fb3fa2: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x3d;
    *(uint8_t*)0x7fff001fed4a = 0x43;
    *(uint8_t*)0x7fff001fed49 = 0xb1;
    *(uint64_t*)0x7fff001fed48 = v5239;

    // 0x141fb3fac: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x34;
    *(uint8_t*)0x7fff001fed46 = 0x20;
    *(uint8_t*)0x7fff001fed45 = 0x16;
    *(uint8_t*)0x7fff001fed44 = 0x76;
    *(uint8_t*)0x7fff001fed43 = 0x27;
    *(uint8_t*)0x7fff001fed42 = 0xf3;
    *(uint8_t*)0x7fff001fed41 = 0x44;
    *(uint64_t*)0x7fff001fed40 = v5257;

    // 0x141fb3ff4: mov dword ptr [rcx + r8], edi
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x0;

    // 0x141fb400e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x75ed22e4c94f1a86;

    // 0x141fb4055: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xf;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v4963;

    // 0x141fb405c: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5457;

    // 0x141fb40a6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x381c27a38629e908;

    // 0x141fb40e7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1d3e38c0213a4220;

    // 0x141fb4129: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x268e283dfca8c5ed;

    // 0x141fb4139: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5723;

    // 0x141fb4169: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xf4;
    *(uint8_t*)0x7fff001fed56 = 0x8e;
    *(uint8_t*)0x7fff001fed55 = 0x74;
    *(uint8_t*)0x7fff001fed54 = 0x42;
    *(uint8_t*)0x7fff001fed53 = 0xa3;
    *(uint8_t*)0x7fff001fed52 = 0x77;
    *(uint8_t*)0x7fff001fed51 = 0x4b;
    *(uint64_t*)0x7fff001fed50 = v5792;

    // 0x141fb41f1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5952;

    // 0x141fb421d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x32867fbb4128c9a5;

    // 0x141fb4224: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6017;

    // 0x141fb4278: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa4db0986920b2e47;

    // 0x141fb427f: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6127;

    // 0x141fb42c6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x330067f74b273bd0;

    // 0x141fb42cd: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6224;

    // 0x141fb42d8: mov dword ptr [rbp - 0x84], esi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x141fb42e1: mov dword ptr [rbp - 0x88], r13d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x141fb4338: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xd5;
    *(uint8_t*)0x7fff001fedf6 = 0xe4;
    *(uint8_t*)0x7fff001fedf5 = 0x48;
    *(uint8_t*)0x7fff001fedf4 = 0xdd;
    *(uint8_t*)0x7fff001fedf3 = 0xf4;
    *(uint8_t*)0x7fff001fedf2 = 0x8;
    *(uint8_t*)0x7fff001fedf1 = 0xb6;
    *(uint64_t*)0x7fff001fedf0 = v6348;

    // 0x141fb435d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xdc;
    *(uint8_t*)0x7fff001fed7e = 0x53;
    *(uint8_t*)0x7fff001fed7d = 0x29;
    *(uint8_t*)0x7fff001fed7c = 0x18;
    *(uint8_t*)0x7fff001fed7b = 0x75;
    *(uint8_t*)0x7fff001fed7a = 0x6;
    *(uint8_t*)0x7fff001fed79 = 0x5a;
    *(uint64_t*)0x7fff001fed78 = v6401;

    // 0x141fb438b: mov dword ptr [rbp - 4], esi
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x141fb439a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6476;

    // 0x141fb43d5: mov dword ptr [rbp - 8], ebx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x141fb43d8: and dword ptr [rbp - 0x18], r14d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x141fb43ea: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6589;

    // 0x141fb44ad: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0xac;
    *(uint8_t*)0x7fff001fedce = 0xe7;
    *(uint8_t*)0x7fff001fedcd = 0x98;
    *(uint8_t*)0x7fff001fedcc = 0x4b;
    *(uint8_t*)0x7fff001fedcb = 0xee;
    *(uint8_t*)0x7fff001fedca = 0x68;
    *(uint8_t*)0x7fff001fedc9 = 0x45;
    *(uint64_t*)0x7fff001fedc8 = v6850;

    // 0x141fb44d6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6905;

    // 0x141fb44fd: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fee40 = v6858;

    // 0x141fb4501: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t180;
    *(uint8_t*)0x7fff001fee4e = t181;
    *(uint8_t*)0x7fff001fee4d = t182;
    *(uint8_t*)0x7fff001fee4c = t183;
    *(uint8_t*)0x7fff001fee4b = t101;
    *(uint8_t*)0x7fff001fee4a = t102;
    *(uint8_t*)0x7fff001fee49 = t103;
    *(uint64_t*)0x7fff001fee48 = v6956;

    // 0x141fb4521: mov qword ptr [r12 + 0x30], rax
    *(uint64_t*)0x7fff001fee70 = v7006;

    // 0x141fb452a: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t184;
    *(uint8_t*)0x7fff001feece = t185;
    *(uint8_t*)0x7fff001feecd = t186;
    *(uint8_t*)0x7fff001feecc = t187;
    *(uint8_t*)0x7fff001feecb = t188;
    *(uint8_t*)0x7fff001feeca = t189;
    *(uint8_t*)0x7fff001feec9 = t190;
    *(uint64_t*)0x7fff001feec8 = v7025;

    // 0x141fb454f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x4a;
    *(uint8_t*)0x7fff001fedde = 0x3a;
    *(uint8_t*)0x7fff001feddd = 0xb0;
    *(uint8_t*)0x7fff001feddc = 0x14;
    *(uint8_t*)0x7fff001feddb = 0x63;
    *(uint8_t*)0x7fff001fedda = 0xd2;
    *(uint8_t*)0x7fff001fedd9 = 0x3f;
    *(uint64_t*)0x7fff001fedd8 = v7051;

    // 0x141fb4576: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t191;
    *(uint8_t*)0x7fff001fef2e = t192;
    *(uint8_t*)0x7fff001fef2d = t193;
    *(uint8_t*)0x7fff001fef2c = t194;
    *(uint8_t*)0x7fff001fef2b = t195;
    *(uint8_t*)0x7fff001fef2a = t196;
    *(uint8_t*)0x7fff001fef29 = t197;
    *(uint64_t*)0x7fff001fef28 = v7109;

    // 0x141fb459f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7144;

    // 0x141fb45bb: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x23;
    *(uint8_t*)0x7fff001fedc6 = 0xac;
    *(uint8_t*)0x7fff001fedc5 = 0xd6;
    *(uint8_t*)0x7fff001fedc4 = 0xe7;
    *(uint8_t*)0x7fff001fedc3 = 0x8a;
    *(uint8_t*)0x7fff001fedc2 = 0xf5;
    *(uint8_t*)0x7fff001fedc1 = 0xd9;
    *(uint64_t*)0x7fff001fedc0 = v7177;

    // 0x141fb45d6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7217;

    // 0x141fb4645: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7340;

    // 0x141fb468c: mov qword ptr [r12 + 0x108], rcx
    *(uint64_t*)0x7fff001fef48 = v7405;

    // 0x141fb46b7: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7436;

    // 0x141fb4715: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x80;
    *(uint64_t*)0x7fff001fefb0 = v7555;

    // 0x141fb477d: lea edx, [rcx + rax]
    *(bytes<0>*)<sym> = t198;

    // 0x141fb479f: mov dword ptr [r12 + 0x198], ecx
    *(uint32_t*)0x7fff001fefd8 = 0xd29aafee;

    // 0x141fb47cc: add eax, ecx
    *(bytes<0>*)<sym> = t199;

    // 0x141fb47f3: mov dword ptr [r12 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0xf2a8b2dc;

    // 0x141fb4852: mov dword ptr [r12 + 0x1a0], ecx
    *(uint32_t*)0x7fff001fefe0 = 0x5a58c5d4;

    // 0x141fb4894: mov dword ptr [r12 + 0x1a4], ecx
    *(uint32_t*)0x7fff001fefe4 = 0xa1be580a;

    // 0x141fb48d6: mov dword ptr [r12 + 0x1a8], eax
    *(uint32_t*)0x7fff001fefe8 = 0xa6184a6d;

    // 0x141fb4918: mov dword ptr [r12 + 0x1ac], esi
    *(uint32_t*)0x7fff001fefec = 0xf370d59b;

    // 0x141fb4943: mov dword ptr [r12 + 0x1b0], r13d
    *(uint32_t*)0x7fff001feff0 = 0x41e9c476;

    // 0x141fb4952: mov dword ptr [r12 + 0x1b4], eax
    *(uint32_t*)0x7fff001feff4 = 0xd5e448dd;

    // 0x140442864: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x140442868;

    // 0x1400f59a7: push rbp
    *(uint8_t*)0x7fff001feff7 = t200;
    *(uint8_t*)0x7fff001feff6 = t201;
    *(uint8_t*)0x7fff001feff5 = t202;
    *(uint8_t*)0x7fff001feff4 = t203;
    *(uint8_t*)0x7fff001feff3 = t204;
    *(uint8_t*)0x7fff001feff2 = t205;
    *(uint8_t*)0x7fff001feff1 = t206;
    *(uint64_t*)0x7fff001feff0 = v8628;

    // 0x1400f59a8: push r15
    *(uint8_t*)0x7fff001fefef = t207;
    *(uint8_t*)0x7fff001fefee = t208;
    *(uint8_t*)0x7fff001fefed = t209;
    *(uint8_t*)0x7fff001fefeb = t210;
    *(uint8_t*)0x7fff001fefea = t211;
    *(uint8_t*)0x7fff001fefe9 = t212;
    *(uint64_t*)0x7fff001fefe8 = v8622;

    // 0x1400f59aa: push r14
    *(uint8_t*)0x7fff001fefe7 = t213;
    *(uint8_t*)0x7fff001fefe6 = t214;
    *(uint8_t*)0x7fff001fefe5 = t215;
    *(uint8_t*)0x7fff001fefe3 = t216;
    *(uint8_t*)0x7fff001fefe2 = t217;
    *(uint8_t*)0x7fff001fefe1 = t218;
    *(uint64_t*)0x7fff001fefe0 = v8598;

    // 0x1400f59ac: push r13
    *(uint8_t*)0x7fff001fefdf = t219;
    *(uint8_t*)0x7fff001fefde = t220;
    *(uint8_t*)0x7fff001fefdd = t221;
    *(uint8_t*)0x7fff001fefdb = t222;
    *(uint8_t*)0x7fff001fefda = t223;
    *(uint8_t*)0x7fff001fefd9 = t224;
    *(uint64_t*)0x7fff001fefd8 = v8620;

    // 0x1400f59ae: push r12
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x60;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x4;
    *(uint64_t*)0x7fff001fefd0 = v8596;

    // 0x1400f59b0: push rsi
    *(uint8_t*)0x7fff001fefcf = t225;
    *(uint8_t*)0x7fff001fefce = t226;
    *(uint8_t*)0x7fff001fefcd = t227;
    *(uint8_t*)0x7fff001fefcc = t228;
    *(uint8_t*)0x7fff001fefcb = t229;
    *(uint8_t*)0x7fff001fefca = t230;
    *(uint8_t*)0x7fff001fefc9 = t231;
    *(uint64_t*)0x7fff001fefc8 = v8606;

    // 0x1400f59b1: push rdi
    *(uint8_t*)0x7fff001fefc7 = t232;
    *(uint8_t*)0x7fff001fefc6 = t233;
    *(uint8_t*)0x7fff001fefc5 = t234;
    *(uint8_t*)0x7fff001fefc4 = t235;
    *(uint8_t*)0x7fff001fefc3 = t236;
    *(uint8_t*)0x7fff001fefc2 = t237;
    *(uint8_t*)0x7fff001fefc1 = t238;
    *(uint64_t*)0x7fff001fefc0 = v8638;

    // 0x1400f59b2: push rbx
    *(uint8_t*)0x7fff001fefbf = t239;
    *(uint8_t*)0x7fff001fefbe = t240;
    *(uint8_t*)0x7fff001fefbd = t241;
    *(uint8_t*)0x7fff001fefbc = t242;
    *(uint8_t*)0x7fff001fefbb = t243;
    *(uint8_t*)0x7fff001fefba = t244;
    *(uint8_t*)0x7fff001fefb9 = t245;
    *(uint64_t*)0x7fff001fefb8 = v8636;

    // 0x1400f59c5: mov dword ptr [rbp + 0x174], r8d
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint32_t*)0x7fff001fef14 = 0x0;

    // 0x1400f59cc: mov qword ptr [rbp + 0x1d0], rdx
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x80;
    *(uint64_t*)0x7fff001fef70 = v8642;

    // 0x1400f59d3: mov dword ptr [rbp + 0x170], ecx
    *(uint8_t*)0x7fff001fef13 = t101;
    *(uint8_t*)0x7fff001fef12 = t102;
    *(uint8_t*)0x7fff001fef11 = t103;
    *(uint8_t*)0x7fff001fef10 = t246;
    *(uint32_t*)0x7fff001fef10 = v3901;

    // 0x1400f5a25: mov qword ptr [rbp + 0x178], rdx
    *(uint8_t*)0x7fff001fef1f = 0xd8;
    *(uint8_t*)0x7fff001fef1e = 0x7a;
    *(uint8_t*)0x7fff001fef1d = 0x55;
    *(uint8_t*)0x7fff001fef1c = 0x19;
    *(uint8_t*)0x7fff001fef1b = 0xc9;
    *(uint8_t*)0x7fff001fef1a = 0x45;
    *(uint8_t*)0x7fff001fef19 = 0xdc;
    *(uint64_t*)0x7fff001fef18 = v8859;

    // 0x1400f5a44: mov qword ptr [rbp + 0x180], rdx
    *(uint8_t*)0x7fff001fef27 = 0xc;
    *(uint8_t*)0x7fff001fef26 = 0x5d;
    *(uint8_t*)0x7fff001fef25 = 0xa6;
    *(uint8_t*)0x7fff001fef24 = 0xd6;
    *(uint8_t*)0x7fff001fef23 = 0x93;
    *(uint8_t*)0x7fff001fef22 = 0x8a;
    *(uint8_t*)0x7fff001fef21 = 0xb0;
    *(uint64_t*)0x7fff001fef20 = v8886;

    // 0x1400f5a63: mov qword ptr [rbp + 0x58], rdx
    *(uint8_t*)0x7fff001fedff = 0xdf;
    *(uint8_t*)0x7fff001fedfe = 0x24;
    *(uint8_t*)0x7fff001fedfd = 0xf4;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x52;
    *(uint8_t*)0x7fff001fedfa = 0x8c;
    *(uint8_t*)0x7fff001fedf9 = 0xb3;
    *(uint64_t*)0x7fff001fedf8 = v8913;

    // 0x1400f5a7f: mov qword ptr [rbp + 0x60], rdx
    *(uint8_t*)0x7fff001fee07 = 0x3a;
    *(uint8_t*)0x7fff001fee06 = 0x3d;
    *(uint8_t*)0x7fff001fee05 = 0x6e;
    *(uint8_t*)0x7fff001fee04 = 0xe1;
    *(uint8_t*)0x7fff001fee03 = 0x26;
    *(uint8_t*)0x7fff001fee02 = 0x97;
    *(uint8_t*)0x7fff001fee01 = 0x54;
    *(uint64_t*)0x7fff001fee00 = v8940;

    // 0x1400f5a9b: mov qword ptr [rbp + 0x68], rdx
    *(uint8_t*)0x7fff001fee0f = 0xb8;
    *(uint8_t*)0x7fff001fee0e = 0x8;
    *(uint8_t*)0x7fff001fee0d = 0xe2;
    *(uint8_t*)0x7fff001fee0c = 0xcb;
    *(uint8_t*)0x7fff001fee0b = 0xae;
    *(uint8_t*)0x7fff001fee0a = 0xf2;
    *(uint8_t*)0x7fff001fee09 = 0xf7;
    *(uint64_t*)0x7fff001fee08 = v8967;

    // 0x1400f5ab7: mov qword ptr [rbp + 0x70], rdx
    *(uint8_t*)0x7fff001fee17 = 0xd1;
    *(uint8_t*)0x7fff001fee16 = 0x75;
    *(uint8_t*)0x7fff001fee15 = 0x66;
    *(uint8_t*)0x7fff001fee14 = 0x8e;
    *(uint8_t*)0x7fff001fee13 = 0x9a;
    *(uint8_t*)0x7fff001fee12 = 0xe5;
    *(uint8_t*)0x7fff001fee11 = 0xd2;
    *(uint64_t*)0x7fff001fee10 = v8994;

    // 0x1400f5ad3: mov qword ptr [rbp + 0x140], rdx
    *(uint8_t*)0x7fff001feee7 = 0xcd;
    *(uint8_t*)0x7fff001feee6 = 0xa5;
    *(uint8_t*)0x7fff001feee5 = 0x10;
    *(uint8_t*)0x7fff001feee4 = 0x35;
    *(uint8_t*)0x7fff001feee3 = 0x46;
    *(uint8_t*)0x7fff001feee2 = 0x97;
    *(uint8_t*)0x7fff001feee1 = 0xf4;
    *(uint64_t*)0x7fff001feee0 = v9021;

    // 0x1400f5af2: mov qword ptr [rbp + 0x78], rdx
    *(uint8_t*)0x7fff001fee1f = 0x8e;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0x2c;
    *(uint8_t*)0x7fff001fee1c = 0x82;
    *(uint8_t*)0x7fff001fee1b = 0xab;
    *(uint8_t*)0x7fff001fee1a = 0x36;
    *(uint8_t*)0x7fff001fee19 = 0xdf;
    *(uint64_t*)0x7fff001fee18 = v9048;

    // 0x1400f5b0e: mov qword ptr [rbp + 0x148], rdx
    *(uint8_t*)0x7fff001feeef = 0xff;
    *(uint8_t*)0x7fff001feeee = 0x6;
    *(uint8_t*)0x7fff001feeed = 0x7c;
    *(uint8_t*)0x7fff001feeec = 0x67;
    *(uint8_t*)0x7fff001feeeb = 0xc7;
    *(uint8_t*)0x7fff001feeea = 0x91;
    *(uint8_t*)0x7fff001feee9 = 0xe;
    *(uint64_t*)0x7fff001feee8 = v9075;

    // 0x1400f5b2d: mov qword ptr [rbp + 0x80], rdx
    *(uint8_t*)0x7fff001fee27 = 0x6c;
    *(uint8_t*)0x7fff001fee26 = 0xf2;
    *(uint8_t*)0x7fff001fee25 = 0xb8;
    *(uint8_t*)0x7fff001fee24 = 0xb2;
    *(uint8_t*)0x7fff001fee23 = 0xbc;
    *(uint8_t*)0x7fff001fee22 = 0xfc;
    *(uint8_t*)0x7fff001fee21 = 0x4f;
    *(uint64_t*)0x7fff001fee20 = v9102;

    // 0x1400f5b4c: mov qword ptr [rbp + 0x88], rdx
    *(uint8_t*)0x7fff001fee2f = 0x70;
    *(uint8_t*)0x7fff001fee2e = 0x13;
    *(uint8_t*)0x7fff001fee2d = 0x5e;
    *(uint8_t*)0x7fff001fee2c = 0x8a;
    *(uint8_t*)0x7fff001fee2b = 0x4;
    *(uint8_t*)0x7fff001fee2a = 0xa8;
    *(uint8_t*)0x7fff001fee29 = 0xc;
    *(uint64_t*)0x7fff001fee28 = v9129;

    // 0x1400f5b6b: mov qword ptr [rbp + 0x188], rdx
    *(uint8_t*)0x7fff001fef2f = 0x91;
    *(uint8_t*)0x7fff001fef2e = 0xd7;
    *(uint8_t*)0x7fff001fef2d = 0x89;
    *(uint8_t*)0x7fff001fef2c = 0x43;
    *(uint8_t*)0x7fff001fef2b = 0xf3;
    *(uint8_t*)0x7fff001fef2a = 0xb;
    *(uint8_t*)0x7fff001fef29 = 0x51;
    *(uint64_t*)0x7fff001fef28 = v9156;

    // 0x1400f5b8a: mov qword ptr [rbp + 0x90], rdx
    *(uint8_t*)0x7fff001fee37 = 0xaa;
    *(uint8_t*)0x7fff001fee36 = 0x16;
    *(uint8_t*)0x7fff001fee35 = 0xcc;
    *(uint8_t*)0x7fff001fee34 = 0x1e;
    *(uint8_t*)0x7fff001fee33 = 0x97;
    *(uint8_t*)0x7fff001fee32 = 0xfa;
    *(uint8_t*)0x7fff001fee31 = 0x4c;
    *(uint64_t*)0x7fff001fee30 = v9183;

    // 0x1400f5ba9: mov qword ptr [rbp + 0x190], rdx
    *(uint8_t*)0x7fff001fef37 = 0xb9;
    *(uint8_t*)0x7fff001fef36 = 0xbf;
    *(uint8_t*)0x7fff001fef35 = 0x6a;
    *(uint8_t*)0x7fff001fef34 = 0x88;
    *(uint8_t*)0x7fff001fef33 = 0x84;
    *(uint8_t*)0x7fff001fef32 = 0xf9;
    *(uint8_t*)0x7fff001fef31 = 0xf3;
    *(uint64_t*)0x7fff001fef30 = v9210;

    // 0x1400f5bcb: mov qword ptr [rbp + 0x128], rdx
    *(uint8_t*)0x7fff001feecf = 0x41;
    *(uint8_t*)0x7fff001feece = 0xa7;
    *(uint8_t*)0x7fff001feecd = 0x29;
    *(uint8_t*)0x7fff001feecc = 0x36;
    *(uint8_t*)0x7fff001feecb = 0x31;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0xe2;
    *(uint64_t*)0x7fff001feec8 = v9237;

    // 0x1400f5bed: mov qword ptr [rbp + 0x1b0], rdx
    *(uint8_t*)0x7fff001fef57 = 0xad;
    *(uint8_t*)0x7fff001fef56 = 0x6a;
    *(uint8_t*)0x7fff001fef55 = 0x2b;
    *(uint8_t*)0x7fff001fef54 = 0xf2;
    *(uint8_t*)0x7fff001fef53 = 0x8a;
    *(uint8_t*)0x7fff001fef52 = 0xd2;
    *(uint8_t*)0x7fff001fef51 = 0x67;
    *(uint64_t*)0x7fff001fef50 = v9263;

    // 0x1400f5c0f: mov qword ptr [rbp + 0x120], rdx
    *(uint8_t*)0x7fff001feec7 = 0x98;
    *(uint8_t*)0x7fff001feec6 = 0xa8;
    *(uint8_t*)0x7fff001feec5 = 0xcb;
    *(uint8_t*)0x7fff001feec4 = 0x4f;
    *(uint8_t*)0x7fff001feec3 = 0x30;
    *(uint8_t*)0x7fff001feec2 = 0x93;
    *(uint8_t*)0x7fff001feec1 = 0x1a;
    *(uint64_t*)0x7fff001feec0 = v9289;

    // 0x1400f5c31: mov qword ptr [rbp + 0x118], rdx
    *(uint8_t*)0x7fff001feebf = 0x31;
    *(uint8_t*)0x7fff001feebe = 0x4c;
    *(uint8_t*)0x7fff001feebd = 0x9a;
    *(uint8_t*)0x7fff001feebc = 0x3;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0xc;
    *(uint8_t*)0x7fff001feeb9 = 0x2b;
    *(uint64_t*)0x7fff001feeb8 = v9315;

    // 0x1400f5c44: mov dword ptr [rbp + 0x16c], ecx
    *(uint8_t*)0x7fff001fef0f = 0x50;
    *(uint8_t*)0x7fff001fef0e = 0x63;
    *(uint8_t*)0x7fff001fef0d = 0xae;
    *(uint8_t*)0x7fff001fef0c = 0x63;
    *(uint32_t*)0x7fff001fef0c = 0x5063ae63;

    // 0x1400f5c56: mov dword ptr [rbp + 0x168], ecx
    *(uint8_t*)0x7fff001fef0b = 0xbd;
    *(uint8_t*)0x7fff001fef0a = 0x82;
    *(uint8_t*)0x7fff001fef09 = 0x5f;
    *(uint32_t*)0x7fff001fef08 = 0xbd825fd9;

    // 0x1400f5c68: mov word ptr [rbp + 0x202], cx
    *(uint8_t*)0x7fff001fefa3 = 0xee;
    *(uint8_t*)0x7fff001fefa2 = 0x60;
    *(uint16_t*)0x7fff001fefa2 = 0xee60;

    // 0x1400f5c79: mov byte ptr [rbp + 0x216], cl
    *(uint8_t*)0x7fff001fefb6 = 0xe3;

    // 0x1400f5d0e: mov byte ptr [rbp + 0x217], r13b
    *(uint8_t*)0x7fff001fefb7 = 0x21;

    // 0x1400f5d29: mov word ptr [rbp + 0x212], di
    *(uint8_t*)0x7fff001fefb3 = 0xe2;
    *(uint8_t*)0x7fff001fefb2 = 0x8a;
    *(uint16_t*)0x7fff001fefb2 = 0xe28a;

    // 0x1400f5d4b: mov qword ptr [rbp + 0x110], rsi
    *(uint8_t*)0x7fff001feeb7 = 0x3;
    *(uint8_t*)0x7fff001feeb6 = 0x44;
    *(uint8_t*)0x7fff001feeb5 = 0xf5;
    *(uint8_t*)0x7fff001feeb4 = 0x43;
    *(uint8_t*)0x7fff001feeb3 = 0xd2;
    *(uint8_t*)0x7fff001feeb2 = 0xac;
    *(uint8_t*)0x7fff001feeb1 = 0x6c;
    *(uint64_t*)0x7fff001feeb0 = v9511;

    // 0x1400f5d6d: mov qword ptr [rbp + 0x160], rsi
    *(uint8_t*)0x7fff001fef07 = 0x4d;
    *(uint8_t*)0x7fff001fef06 = 0x67;
    *(uint8_t*)0x7fff001fef05 = 0xc8;
    *(uint8_t*)0x7fff001fef04 = 0x5f;
    *(uint8_t*)0x7fff001fef03 = 0x78;
    *(uint8_t*)0x7fff001fef02 = 0xb8;
    *(uint8_t*)0x7fff001fef01 = 0xe2;
    *(uint64_t*)0x7fff001fef00 = v9537;

    // 0x1400f5d88: mov qword ptr [rbp + 0x108], rsi
    *(uint8_t*)0x7fff001feeaf = 0xb8;
    *(uint8_t*)0x7fff001feeae = 0x6f;
    *(uint8_t*)0x7fff001feead = 0x8d;
    *(uint8_t*)0x7fff001feeac = 0x9c;
    *(uint8_t*)0x7fff001feeab = 0x89;
    *(uint8_t*)0x7fff001feeaa = 0x76;
    *(uint8_t*)0x7fff001feea9 = 0xee;
    *(uint64_t*)0x7fff001feea8 = v9563;

    // 0x1400f5da2: mov qword ptr [rbp + 0x100], rsi
    *(uint8_t*)0x7fff001feea7 = 0x56;
    *(uint8_t*)0x7fff001feea6 = 0xb0;
    *(uint8_t*)0x7fff001feea5 = 0xe4;
    *(uint8_t*)0x7fff001feea4 = 0x3b;
    *(uint8_t*)0x7fff001feea3 = 0xf5;
    *(uint8_t*)0x7fff001feea2 = 0xa4;
    *(uint8_t*)0x7fff001feea1 = 0xb0;
    *(uint64_t*)0x7fff001feea0 = v9587;

    // 0x1400f5db9: mov qword ptr [rbp + 0xf8], rsi
    *(uint8_t*)0x7fff001fee9f = 0x7c;
    *(uint8_t*)0x7fff001fee9e = 0xf1;
    *(uint8_t*)0x7fff001fee9d = 0xfd;
    *(uint8_t*)0x7fff001fee9c = 0x7e;
    *(uint8_t*)0x7fff001fee9b = 0xce;
    *(uint8_t*)0x7fff001fee9a = 0x9f;
    *(uint8_t*)0x7fff001fee99 = 0xd6;
    *(uint64_t*)0x7fff001fee98 = v9611;

    // 0x1400f5ddb: mov qword ptr [rbp + 0xf0], rsi
    *(uint8_t*)0x7fff001fee97 = 0xf1;
    *(uint8_t*)0x7fff001fee96 = 0x21;
    *(uint8_t*)0x7fff001fee95 = 0xa8;
    *(uint8_t*)0x7fff001fee94 = 0xaa;
    *(uint8_t*)0x7fff001fee93 = 0x27;
    *(uint8_t*)0x7fff001fee92 = 0x2a;
    *(uint8_t*)0x7fff001fee91 = 0xd8;
    *(uint64_t*)0x7fff001fee90 = v9635;

    // 0x1400f5dfd: mov qword ptr [rbp + 0x1a8], rsi
    *(uint8_t*)0x7fff001fef4f = 0xa;
    *(uint8_t*)0x7fff001fef4e = 0xc0;
    *(uint8_t*)0x7fff001fef4d = 0xa6;
    *(uint8_t*)0x7fff001fef4c = 0x2b;
    *(uint8_t*)0x7fff001fef4b = 0xb9;
    *(uint8_t*)0x7fff001fef4a = 0x13;
    *(uint8_t*)0x7fff001fef49 = 0x71;
    *(uint64_t*)0x7fff001fef48 = v9661;

    // 0x1400f5e1f: mov qword ptr [rbp + 0x1a0], rsi
    *(uint8_t*)0x7fff001fef47 = 0x62;
    *(uint8_t*)0x7fff001fef46 = 0x62;
    *(uint8_t*)0x7fff001fef45 = 0x73;
    *(uint8_t*)0x7fff001fef44 = 0x2;
    *(uint8_t*)0x7fff001fef43 = 0x3e;
    *(uint8_t*)0x7fff001fef42 = 0x13;
    *(uint8_t*)0x7fff001fef41 = 0x99;
    *(uint64_t*)0x7fff001fef40 = v9687;

    // 0x1400f5e3a: mov qword ptr [rbp + 0x198], rsi
    *(uint8_t*)0x7fff001fef3f = 0x70;
    *(uint8_t*)0x7fff001fef3e = 0x18;
    *(uint8_t*)0x7fff001fef3d = 0x4b;
    *(uint8_t*)0x7fff001fef3c = 0xfb;
    *(uint8_t*)0x7fff001fef3b = 0xf7;
    *(uint8_t*)0x7fff001fef3a = 0x31;
    *(uint8_t*)0x7fff001fef39 = 0x44;
    *(uint64_t*)0x7fff001fef38 = v9713;

    // 0x1400f5e5c: mov qword ptr [rbp + 0xe8], rsi
    *(uint8_t*)0x7fff001fee8f = 0x3d;
    *(uint8_t*)0x7fff001fee8e = 0x33;
    *(uint8_t*)0x7fff001fee8d = 0x14;
    *(uint8_t*)0x7fff001fee8c = 0x7e;
    *(uint8_t*)0x7fff001fee8b = 0xa2;
    *(uint8_t*)0x7fff001fee8a = 0xe6;
    *(uint8_t*)0x7fff001fee89 = 0x5c;
    *(uint64_t*)0x7fff001fee88 = v9737;

    // 0x1400f5e76: mov qword ptr [rbp + 0xe0], rsi
    *(uint8_t*)0x7fff001fee87 = 0x28;
    *(uint8_t*)0x7fff001fee86 = 0x2e;
    *(uint8_t*)0x7fff001fee85 = 0x29;
    *(uint8_t*)0x7fff001fee84 = 0x63;
    *(uint8_t*)0x7fff001fee83 = 0x59;
    *(uint8_t*)0x7fff001fee82 = 0xe6;
    *(uint8_t*)0x7fff001fee81 = 0x5c;
    *(uint64_t*)0x7fff001fee80 = v9763;

    // 0x1400f5e98: mov qword ptr [rbp + 0xd8], rsi
    *(uint8_t*)0x7fff001fee7f = 0xee;
    *(uint8_t*)0x7fff001fee7e = 0xfc;
    *(uint8_t*)0x7fff001fee7d = 0x11;
    *(uint8_t*)0x7fff001fee7c = 0x28;
    *(uint8_t*)0x7fff001fee7b = 0xb6;
    *(uint8_t*)0x7fff001fee7a = 0x57;
    *(uint8_t*)0x7fff001fee79 = 0x8;
    *(uint64_t*)0x7fff001fee78 = v9787;

    // 0x1400f5eb4: mov word ptr [rbp + 0x200], r12w
    *(uint8_t*)0x7fff001fefa1 = 0x66;
    *(uint16_t*)0x7fff001fefa0 = 0x66bc;

    // 0x1400f5ed0: mov word ptr [rbp + 0x1fe], dx
    *(uint8_t*)0x7fff001fef9f = 0xaa;
    *(uint8_t*)0x7fff001fef9e = 0x1b;
    *(uint16_t*)0x7fff001fef9e = 0xaa1b;

    // 0x1400f5ee8: mov byte ptr [rbp + 0x215], cl
    *(uint8_t*)0x7fff001fefb5 = 0x26;

    // 0x1400f5f09: mov qword ptr [rbp + 0x158], rsi
    *(uint8_t*)0x7fff001feeff = 0x50;
    *(uint8_t*)0x7fff001feefe = 0xaa;
    *(uint8_t*)0x7fff001feefd = 0x85;
    *(uint8_t*)0x7fff001feefc = 0xc4;
    *(uint8_t*)0x7fff001feefb = 0x96;
    *(uint8_t*)0x7fff001feefa = 0x73;
    *(uint8_t*)0x7fff001feef9 = 0x55;
    *(uint64_t*)0x7fff001feef8 = v9866;

    // 0x1400f5f31: mov qword ptr [rbp + 0xd0], rsi
    *(uint8_t*)0x7fff001fee77 = 0xbb;
    *(uint8_t*)0x7fff001fee76 = 0x5b;
    *(uint8_t*)0x7fff001fee75 = 0xe6;
    *(uint8_t*)0x7fff001fee74 = 0xe2;
    *(uint8_t*)0x7fff001fee73 = 0xeb;
    *(uint8_t*)0x7fff001fee72 = 0x24;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v9892;

    // 0x1400f5f45: mov qword ptr [rbp + 0x150], r11
    *(uint8_t*)0x7fff001feef7 = 0x24;
    *(uint8_t*)0x7fff001feef6 = 0xbc;
    *(uint8_t*)0x7fff001feef5 = 0xf7;
    *(uint8_t*)0x7fff001feef4 = 0xd2;
    *(uint8_t*)0x7fff001feef3 = 0xf3;
    *(uint8_t*)0x7fff001feef2 = 0x99;
    *(uint8_t*)0x7fff001feef1 = 0x35;
    *(uint64_t*)0x7fff001feef0 = v9922;

    // 0x1400f5f53: mov dword ptr [rbp + 0x1e4], r9d
    *(uint8_t*)0x7fff001fef87 = 0x36;
    *(uint8_t*)0x7fff001fef86 = 0x68;
    *(uint8_t*)0x7fff001fef85 = 0x29;
    *(uint8_t*)0x7fff001fef84 = 0x40;
    *(uint32_t*)0x7fff001fef84 = 0x36682940;

    // 0x1400f5f67: mov qword ptr [rbp + 0xc8], r8
    *(uint8_t*)0x7fff001fee6f = 0x39;
    *(uint8_t*)0x7fff001fee6e = 0x82;
    *(uint8_t*)0x7fff001fee6d = 0x5e;
    *(uint8_t*)0x7fff001fee6c = 0x3e;
    *(uint8_t*)0x7fff001fee6b = 0xd0;
    *(uint8_t*)0x7fff001fee6a = 0xc1;
    *(uint8_t*)0x7fff001fee69 = 0x5c;
    *(uint64_t*)0x7fff001fee68 = v9956;

    // 0x1400f5f74: mov dword ptr [rbp + 0x204], edi
    *(uint8_t*)0x7fff001fefa7 = 0x5;
    *(uint8_t*)0x7fff001fefa6 = 0x6a;
    *(uint8_t*)0x7fff001fefa5 = 0x89;
    *(uint8_t*)0x7fff001fefa4 = 0x1;
    *(uint32_t*)0x7fff001fefa4 = 0x56a8901;

    // 0x1400f5f87: mov qword ptr [rbp + 0xc0], r8
    *(uint8_t*)0x7fff001fee67 = 0x8f;
    *(uint8_t*)0x7fff001fee66 = 0x48;
    *(uint8_t*)0x7fff001fee65 = 0x12;
    *(uint8_t*)0x7fff001fee64 = 0xb;
    *(uint8_t*)0x7fff001fee63 = 0x8c;
    *(uint8_t*)0x7fff001fee62 = 0xb7;
    *(uint8_t*)0x7fff001fee61 = 0x7e;
    *(uint64_t*)0x7fff001fee60 = v9990;

    // 0x1400f5f9b: mov qword ptr [rbp + 0xb8], r8
    *(uint8_t*)0x7fff001fee5f = 0xdf;
    *(uint8_t*)0x7fff001fee5e = 0xad;
    *(uint8_t*)0x7fff001fee5d = 0x48;
    *(uint8_t*)0x7fff001fee5c = 0x93;
    *(uint8_t*)0x7fff001fee5b = 0x3a;
    *(uint8_t*)0x7fff001fee5a = 0x5;
    *(uint8_t*)0x7fff001fee59 = 0xa;
    *(uint64_t*)0x7fff001fee58 = v10010;

    // 0x1400f5fa7: mov word ptr [rbp + 0x1fc], ax
    *(uint8_t*)0x7fff001fef9d = 0x9e;
    *(uint8_t*)0x7fff001fef9c = 0x53;
    *(uint16_t*)0x7fff001fef9c = 0x9e53;

    // 0x1400f5fd7: mov qword ptr [rbp + 0xb0], rax
    *(uint8_t*)0x7fff001fee57 = 0x68;
    *(uint8_t*)0x7fff001fee56 = 0x13;
    *(uint8_t*)0x7fff001fee55 = 0xa4;
    *(uint8_t*)0x7fff001fee54 = 0xe5;
    *(uint8_t*)0x7fff001fee53 = 0x18;
    *(uint8_t*)0x7fff001fee52 = 0x91;
    *(uint8_t*)0x7fff001fee51 = 0xb8;
    *(uint64_t*)0x7fff001fee50 = v10042;

    // 0x1400f5feb: mov qword ptr [rbp + 0xa8], rax
    *(uint8_t*)0x7fff001fee4f = 0x98;
    *(uint8_t*)0x7fff001fee4e = 0x10;
    *(uint8_t*)0x7fff001fee4d = 0x25;
    *(uint8_t*)0x7fff001fee4c = 0xc2;
    *(uint8_t*)0x7fff001fee4b = 0x83;
    *(uint8_t*)0x7fff001fee4a = 0xc4;
    *(uint8_t*)0x7fff001fee49 = 0x17;
    *(uint64_t*)0x7fff001fee48 = v10093;

    // 0x1400f5fff: mov qword ptr [rbp + 0xa0], rax
    *(uint8_t*)0x7fff001fee47 = 0x5e;
    *(uint8_t*)0x7fff001fee46 = 0xa5;
    *(uint8_t*)0x7fff001fee45 = 0xfe;
    *(uint8_t*)0x7fff001fee44 = 0xa7;
    *(uint8_t*)0x7fff001fee43 = 0x6b;
    *(uint8_t*)0x7fff001fee42 = 0xf2;
    *(uint8_t*)0x7fff001fee41 = 0xed;
    *(uint64_t*)0x7fff001fee40 = v10113;

    // 0x1400f6013: mov qword ptr [rbp + 0x98], rax
    *(uint8_t*)0x7fff001fee3f = 0x2a;
    *(uint8_t*)0x7fff001fee3e = 0x67;
    *(uint8_t*)0x7fff001fee3d = 0x57;
    *(uint8_t*)0x7fff001fee3c = 0x9f;
    *(uint8_t*)0x7fff001fee3b = 0x20;
    *(uint8_t*)0x7fff001fee3a = 0xb1;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = v10133;

    // 0x1400f601a: mov qword ptr [rbp + 0x1b8], rdi
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x10;
    *(uint64_t*)0x7fff001fef58 = v10073;

    // 0x1400f6021: mov qword ptr [rbp + 0x1f0], r15
    *(uint8_t*)0x7fff001fef97 = t247;
    *(uint8_t*)0x7fff001fef96 = t248;
    *(uint8_t*)0x7fff001fef95 = t249;
    *(uint8_t*)0x7fff001fef94 = t250;
    *(uint8_t*)0x7fff001fef93 = t251;
    *(uint8_t*)0x7fff001fef92 = t252;
    *(uint8_t*)0x7fff001fef91 = t253;
    *(uint64_t*)0x7fff001fef90 = v10058;

    // 0x1400f602f: cmp rax, qword ptr [rbp + 0x128]
    *(bytes<0>*)<sym> = 0xbe58d6c9ceff9d8a;

    // 0x1400f6059: call rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0xf;
    *(uint8_t*)0x7fff001fed19 = 0x60;
    *(uint64_t*)0x7fff001fed18 = 0x1400f605b;

    // 0xb9bf6a8884fa3619: add byte ptr [rax], al
    *(uint8_t*)0xb9bf6a8884f9f387 = 0x6;
```
