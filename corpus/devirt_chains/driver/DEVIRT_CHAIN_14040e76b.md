# Devirtualized pseudocode — chain driver_14040e76b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040e76b` |
| seed | `0xef522a522972dac9` |
| insns_emulated | `4000` |
| expected_insns | `663` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1996` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 641 |
| raw mem_writes | 7477 |
| stmts after lifting | 8118 |
| constant-only writes before fold | 7576 |
| constant-only writes after fold  | 7576 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 7032 |
| CSE duplicate RHS avoided | 13 |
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
   rip = 0x1998
```

## CSE common sub-expressions

```
    t1 = (v3048 - v2922)
    t2 = (v3244 - v3206)
    t3 = (v3252 + v3268)
    t4 = zext<?>(v3305)
    t5 = -(v3268)
    t6 = (v5267 - v5269)
    t7 = (v5303 - v5269)
    t8 = (v5269 + v5299)
    t9 = (v5305 - v5299)
   t10 = (v5271 - v5299)
   t11 = (v5313 + v5339)
   t12 = (v5329 - v5339)
   t13 = (v5402 - v5395)
   t14 = (v5412 + v5404)
   t15 = (v5424 + v5469)
   t16 = (v5481 - v5483)
   t17 = (v5493 + v5483)
   t18 = (v5507 - v5509)
   t19 = concat(extract<63:8>(v5469), 0x0)
   t20 = (v5688 - v5686)
   t21 = (v5698 + v5686)
   t22 = extract<63:56>(v2048)
   t23 = extract<55:48>(v2048)
   t24 = extract<47:40>(v2048)
   t25 = extract<39:32>(v2048)
   t26 = extract<31:24>(v2048)
   t27 = extract<23:16>(v2048)
   t28 = extract<15:8>(v2048)
   t29 = extract<63:56>(v2050)
   t30 = extract<55:48>(v2050)
   t31 = extract<47:40>(v2050)
   t32 = extract<39:32>(v2050)
   t33 = extract<31:24>(v2050)
   t34 = extract<23:16>(v2050)
   t35 = extract<15:8>(v2050)
   t36 = extract<63:56>(v2054)
   t37 = extract<55:48>(v2054)
   t38 = extract<47:40>(v2054)
   t39 = extract<39:32>(v2054)
   t40 = extract<31:24>(v2054)
   t41 = extract<23:16>(v2054)
   t42 = extract<15:8>(v2054)
   t43 = extract<63:56>(v2058)
   t44 = extract<55:48>(v2058)
   t45 = extract<47:40>(v2058)
   t46 = extract<39:32>(v2058)
   t47 = extract<31:24>(v2058)
   t48 = extract<23:16>(v2058)
   t49 = extract<15:8>(v2058)
   t50 = extract<63:56>(v2056)
   t51 = extract<55:48>(v2056)
   t52 = extract<47:40>(v2056)
   t53 = extract<39:32>(v2056)
   t54 = extract<31:24>(v2056)
   t55 = extract<23:16>(v2056)
   t56 = extract<15:8>(v2056)
   t57 = extract<63:56>(v2051)
   t58 = extract<55:48>(v2051)
   t59 = extract<47:40>(v2051)
   t60 = extract<39:32>(v2051)
   t61 = extract<31:24>(v2051)
   t62 = extract<23:16>(v2051)
   t63 = extract<15:8>(v2051)
   t64 = extract<63:56>(v2053)
   t65 = extract<55:48>(v2053)
   t66 = extract<47:40>(v2053)
   t67 = extract<39:32>(v2053)
   t68 = extract<31:24>(v2053)
   t69 = extract<23:16>(v2053)
   t70 = extract<15:8>(v2053)
   t71 = extract<63:56>(v2055)
   t72 = extract<55:48>(v2055)
   t73 = extract<47:40>(v2055)
   t74 = extract<39:32>(v2055)
   t75 = extract<31:24>(v2055)
   t76 = extract<23:16>(v2055)
   t77 = extract<15:8>(v2055)
   t78 = extract<63:56>(v2057)
   t79 = extract<55:48>(v2057)
   t80 = extract<47:40>(v2057)
   t81 = extract<39:32>(v2057)
   t82 = extract<31:24>(v2057)
   t83 = extract<23:16>(v2057)
   t84 = extract<15:8>(v2057)
   t85 = extract<63:56>(v2403)
   t86 = extract<55:48>(v2403)
   t87 = extract<47:40>(v2403)
   t88 = extract<39:32>(v2403)
   t89 = extract<31:24>(v2403)
   t90 = extract<23:16>(v2403)
   t91 = extract<15:8>(v2403)
   t92 = extract<63:56>(v2059)
   t93 = extract<55:48>(v2059)
   t94 = extract<47:40>(v2059)
   t95 = extract<39:32>(v2059)
   t96 = extract<31:24>(v2059)
   t97 = extract<23:16>(v2059)
   t98 = extract<15:8>(v2059)
   t99 = extract<63:56>(v2049)
  t100 = extract<55:48>(v2049)
  t101 = extract<47:40>(v2049)
  t102 = extract<39:32>(v2049)
  t103 = extract<31:24>(v2049)
  t104 = extract<23:16>(v2049)
  t105 = extract<15:8>(v2049)
  t106 = extract<63:56>(v2818)
  t107 = extract<55:48>(v2818)
  t108 = extract<47:40>(v2818)
  t109 = extract<39:32>(v2818)
  t110 = extract<31:24>(v2818)
  t111 = extract<23:16>(v2818)
  t112 = extract<15:8>(v2818)
  t113 = extract<63:56>(v2831)
  t114 = extract<55:48>(v2831)
  t115 = extract<47:40>(v2831)
  t116 = extract<39:32>(v2831)
  t117 = extract<31:24>(v2831)
  t118 = extract<23:16>(v2831)
  t119 = extract<15:8>(v2831)
  t120 = extract<63:56>(v2944)
  t121 = extract<55:48>(v2944)
  t122 = extract<47:40>(v2944)
  t123 = extract<39:32>(v2944)
  t124 = extract<31:24>(v2944)
  t125 = extract<23:16>(v2944)
  t126 = extract<15:8>(v2944)
  t127 = extract<63:56>(v2970)
  t128 = extract<55:48>(v2970)
  t129 = extract<47:40>(v2970)
  t130 = extract<39:32>(v2970)
  t131 = extract<31:24>(v2970)
  t132 = extract<23:16>(v2970)
  t133 = extract<15:8>(v2970)
  t134 = extract<63:56>(v2996)
  t135 = extract<55:48>(v2996)
  t136 = extract<47:40>(v2996)
  t137 = extract<39:32>(v2996)
  t138 = extract<31:24>(v2996)
  t139 = extract<23:16>(v2996)
  t140 = extract<15:8>(v2996)
  t141 = extract<63:56>(v3009)
  t142 = extract<55:48>(v3009)
  t143 = extract<47:40>(v3009)
  t144 = extract<39:32>(v3009)
  t145 = extract<31:24>(v3009)
  t146 = extract<23:16>(v3009)
  t147 = extract<15:8>(v3009)
  t148 = extract<63:56>(v3022)
  t149 = extract<55:48>(v3022)
  t150 = extract<47:40>(v3022)
  t151 = extract<39:32>(v3022)
  t152 = extract<31:24>(v3022)
  t153 = extract<23:16>(v3022)
  t154 = extract<15:8>(v3022)
  t155 = extract<63:56>(v3035)
  t156 = extract<55:48>(v3035)
  t157 = extract<47:40>(v3035)
  t158 = extract<39:32>(v3035)
  t159 = extract<31:24>(v3035)
  t160 = extract<23:16>(v3035)
  t161 = extract<15:8>(v3035)
  t162 = extract<63:56>(v3050)
  t163 = extract<55:48>(v3050)
  t164 = extract<47:40>(v3050)
  t165 = extract<39:32>(v3050)
  t166 = extract<31:24>(v3050)
  t167 = extract<23:16>(v3050)
  t168 = extract<15:8>(v3050)
  t169 = extract<31:0>(v3035)
  t170 = extract<63:56>(v3231)
  t171 = extract<55:48>(v3231)
  t172 = extract<47:40>(v3231)
  t173 = extract<39:32>(v3231)
  t174 = extract<31:24>(v3231)
  t175 = extract<23:16>(v3231)
  t176 = extract<15:8>(v3231)
  t177 = extract<31:0>(v3231)
  t178 = extract<63:56>(v3306)
  t179 = extract<55:48>(v3306)
  t180 = extract<47:40>(v3306)
  t181 = extract<39:32>(v3306)
  t182 = extract<63:56>(v5383)
  t183 = extract<55:48>(v5383)
  t184 = extract<47:40>(v5383)
  t185 = extract<39:32>(v5383)
  t186 = extract<31:24>(v5383)
  t187 = extract<23:16>(v5383)
  t188 = extract<15:8>(v5383)
  t189 = extract<63:56>(v5473)
  t190 = extract<55:48>(v5473)
  t191 = extract<47:40>(v5473)
  t192 = extract<39:32>(v5473)
  t193 = extract<31:24>(v5473)
  t194 = extract<23:16>(v5473)
  t195 = extract<15:8>(v5473)
  t196 = extract<63:56>(v5505)
  t197 = extract<55:48>(v5505)
  t198 = extract<47:40>(v5505)
  t199 = extract<39:32>(v5505)
  t200 = extract<31:24>(v5505)
  t201 = extract<23:16>(v5505)
  t202 = extract<15:8>(v5505)
  t203 = extract<63:56>(v5523)
  t204 = extract<55:48>(v5523)
  t205 = extract<47:40>(v5523)
  t206 = extract<39:32>(v5523)
  t207 = extract<31:24>(v5523)
  t208 = extract<23:16>(v5523)
  t209 = extract<15:8>(v5523)
  t210 = extract<63:56>(v5671)
  t211 = extract<55:48>(v5671)
  t212 = extract<47:40>(v5671)
  t213 = extract<39:32>(v5671)
  t214 = extract<31:24>(v5671)
  t215 = extract<23:16>(v5671)
  t216 = extract<15:8>(v5671)
  t217 = extract<63:56>(v5702)
  t218 = extract<55:48>(v5702)
  t219 = extract<47:40>(v5702)
  t220 = extract<39:32>(v5702)
  t221 = extract<31:24>(v5702)
  t222 = extract<23:16>(v5702)
  t223 = extract<15:8>(v5702)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142410afc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142618b81: mov rbp, rsp
    rbp = v2783;

    // 0x142618b8b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142618b93: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142618b9f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142618bab: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x142618be3: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x142618bf2: mov rdi, rdx
    rdi = v2890;

    // 0x142618bf8: mov rsi, rdi
    rsi = v2894;

    // 0x142618c10: imul r8, rax
    r8 = v2914;

    // 0x142618c1a: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142618c23: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142618c32: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x142618c41: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142618c4d: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x142618c5c: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x142618c6b: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x142618c7a: mov rbx, qword ptr [r12 + 0x150]
    rbx = v2403;

    // 0x142618c89: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x142618c91: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x142618ca0: mov r11, qword ptr [r12 + 0x198]
    r11 = v2729;

    // 0x142618cc7: mov r10, rdi
    r10 = v2894;

    // 0x142618cda: mov rcx, rax
    rcx = v2886;

    // 0x142618cdd: imul rbx, rax
    rbx = v3106;

    // 0x142618cf4: mov rbx, rdi
    rbx = v2894;

    // 0x142618d07: imul r14, rax
    r14 = v3157;

    // 0x142618d14: mov rbx, rax
    rbx = v2886;

    // 0x142618d1b: imul rbx, rdx
    rbx = v3185;

    // 0x142618d3b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2944;

    // 0x142618d43: sub r8, r9
    r8 = t1;

    // 0x142618d49: sub r8, rbx
    r8 = t2;

    // 0x142618d4c: imul r8, rax
    r8 = v3260;

    // 0x142618d50: mov rsi, rax
    rsi = v3227;

    // 0x142618d53: add r9, r8
    r9 = t3;

    // 0x142618d68: mov r14, rax
    r14 = v3299;

    // 0x142618d75: mov eax, dword ptr [r11 + r10]
    rax = t4;

    // 0x142618d83: sub rdx, r8
    rdx = t5;

    // 0x142618d8a: mov rax, r14
    rax = v3301;

    // 0x142618d9f: mov r14, r15
    r14 = v2844;

    // 0x142618db5: mov rdi, r9
    rdi = v3375;

    // 0x142618db8: imul rdi, rcx
    rdi = v3383;

    // 0x142618de5: imul r11, rsi
    r11 = v3416;

    // 0x142618de9: mov r13, rsi
    r13 = v3272;

    // 0x142618df6: add r8, r9
    r8 = v3462;

    // 0x142618e11: mov r9, rdx
    r9 = v3352;

    // 0x142618e14: xor r9, rdi
    r9 = v3495;

    // 0x142618e1b: mov rcx, r9
    rcx = v3506;

    // 0x142618e22: mov rax, r9
    rax = v3506;

    // 0x142618e36: mov r11, rdx
    r11 = v3352;

    // 0x142618e39: xor r11, r10
    r11 = v3535;

    // 0x142618e40: mov rcx, r11
    rcx = v3546;

    // 0x142618e47: mov r8, r11
    r8 = v3546;

    // 0x142618e69: mov r10, rdx
    r10 = v3352;

    // 0x142618e6c: xor r10, r9
    r10 = v3597;

    // 0x142618e73: mov rcx, r10
    rcx = v3608;

    // 0x142618e7a: mov rdi, r10
    rdi = v3608;

    // 0x142618e98: mov r10, rdx
    r10 = v3352;

    // 0x142618e9b: xor r10, r9
    r10 = v3655;

    // 0x142618ea2: mov rcx, r10
    rcx = v3666;

    // 0x142618ea9: mov r11, r10
    r11 = v3666;

    // 0x142618f00: xor rdx, r9
    rdx = v3775;

    // 0x142618f07: mov rcx, rdx
    rcx = v3784;

    // 0x142618f0e: mov r10, rdx
    r10 = v3784;

    // 0x142618f39: mov r15, rax
    r15 = v3845;

    // 0x142618f4a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2983;

    // 0x142618f4e: mov r9, rsi
    r9 = v3867;

    // 0x142618f51: xor r9, r8
    r9 = v3865;

    // 0x142618f58: mov rcx, r9
    rcx = v3878;

    // 0x142618f5f: mov rdx, r9
    rdx = v3878;

    // 0x142618f76: mov r11, rsi
    r11 = v3867;

    // 0x142618f79: xor r11, r10
    r11 = v3914;

    // 0x142618f80: mov rcx, r11
    rcx = v3925;

    // 0x142618f87: mov r9, r11
    r9 = v3925;

    // 0x142618fa9: mov r10, rsi
    r10 = v3867;

    // 0x142618fac: xor r10, r8
    r10 = v3976;

    // 0x142618fb3: mov rcx, r10
    rcx = v3987;

    // 0x142618fba: mov r11, r10
    r11 = v3987;

    // 0x142618fd1: mov rbx, rax
    rbx = v4018;

    // 0x142618fef: mov r11, rax
    r11 = v4058;

    // 0x142619000: mov r9, rsi
    r9 = v3867;

    // 0x142619003: xor r9, r8
    r9 = v4078;

    // 0x14261900a: mov rcx, r9
    rcx = v4089;

    // 0x142619011: mov r10, r9
    r10 = v4089;

    // 0x142619032: mov r9, rax
    r9 = v4138;

    // 0x142619040: mov r10, qword ptr [rbp - 0x20]
    r10 = v2886;

    // 0x142619055: sub r8, rdi
    r8 = v4184;

    // 0x142619058: imul r8, rax
    r8 = v4186;

    // 0x14261905c: mov rcx, r11
    rcx = v4065;

    // 0x142619070: mov r10, rax
    r10 = v4218;

    // 0x142619081: mov r9, rsi
    r9 = v3867;

    // 0x142619084: xor r9, rax
    r9 = v4238;

    // 0x14261908b: mov rcx, r9
    rcx = v4249;

    // 0x142619092: mov r11, r9
    r11 = v4249;

    // 0x1426190aa: add r8, rdi
    r8 = v4194;

    // 0x1426190ad: mov rax, r11
    rax = v4289;

    // 0x1426190ce: mov rdi, rsi
    rdi = v3867;

    // 0x1426190d1: xor rdi, rax
    rdi = v4346;

    // 0x1426190d8: mov rcx, rdi
    rcx = v4357;

    // 0x1426190df: mov rdx, rdi
    rdx = v4357;

    // 0x1426190ed: add r12, r8
    r12 = v4307;

    // 0x142619101: mov r8, rsi
    r8 = v3867;

    // 0x142619104: xor r8, rdi
    r8 = v4409;

    // 0x14261910b: mov rcx, r8
    rcx = v4420;

    // 0x142619112: mov rax, r8
    rax = v4420;

    // 0x142619130: mov r8, rsi
    r8 = v3867;

    // 0x142619133: xor r8, rdi
    r8 = v4467;

    // 0x14261913a: mov rcx, r8
    rcx = v4478;

    // 0x142619141: mov r9, r8
    r9 = v4478;

    // 0x14261917c: mov r8, rsi
    r8 = v3867;

    // 0x14261917f: xor r8, rdi
    r8 = v4550;

    // 0x142619186: mov rcx, r8
    rcx = v4561;

    // 0x14261918d: mov r9, r8
    r9 = v4561;

    // 0x1426191ae: mov r8, r13
    r8 = v3452;

    // 0x1426191b4: mov r10, r14
    r10 = v3356;

    // 0x1426191d2: imul r14, rdi
    r14 = v4643;

    // 0x1426191df: mov r9, rdi
    r9 = v4682;

    // 0x1426191ec: xor rsi, rdi
    rsi = v4686;

    // 0x1426191f3: mov rcx, rsi
    rcx = v4695;

    // 0x1426191fa: mov rdx, rsi
    rdx = v4695;

    // 0x142619207: mov rbx, r9
    rbx = v4724;

    // 0x142619228: mov r8, qword ptr [rbp - 0x38]
    r8 = v3063;

    // 0x14261922c: mov rdi, r8
    rdi = v4780;

    // 0x142619236: mov rcx, rdi
    rcx = v4791;

    // 0x14261923d: mov rsi, rdi
    rsi = v4791;

    // 0x142619244: shr rsi, cl
    rsi = v4806;

    // 0x142619265: mov rdi, r8
    rdi = v4780;

    // 0x142619268: mov rdx, r8
    rdx = v4780;

    // 0x142619272: mov rcx, rdi
    rcx = v4854;

    // 0x142619279: mov r8, rdi
    r8 = v4854;

    // 0x1426192a4: mov rsi, rdx
    rsi = v4845;

    // 0x1426192ae: mov rcx, rsi
    rcx = v4921;

    // 0x1426192b5: mov r9, rsi
    r9 = v4921;

    // 0x1426192dd: mov r13, qword ptr [rbp - 0x18]
    r13 = v3301;

    // 0x1426192e4: lea rsi, [r14 + r11]
    rsi = v4664;

    // 0x142619310: mov rdi, rdx
    rdi = v4845;

    // 0x14261931a: mov rcx, rdx
    rcx = v5038;

    // 0x142619321: mov rax, rdx
    rax = v5038;

    // 0x14261935d: mov rcx, rdi
    rcx = v5120;

    // 0x142619364: mov rdx, rdi
    rdx = v5120;

    // 0x142619384: sub rdx, r11
    rdx = v5184;

    // 0x142619387: sub rdx, r9
    rdx = v5192;

    // 0x14261939b: add rsi, r9
    rsi = v5218;

    // 0x1426193af: add rcx, rax
    rcx = v5236;

    // 0x1426193b6: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2818;

    // 0x1426193bd: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2996;

    // 0x1426193c4: sub r14, rsi
    r14 = t6;

    // 0x1426193c7: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4218;

    // 0x1426193cb: or rbx, qword ptr [rbp - 0x30]
    rbx = v4166;

    // 0x1426193cf: mov rax, rbx
    rax = v5281;

    // 0x1426193d2: mov r13, qword ptr [rbp - 0x28]
    r13 = v3845;

    // 0x1426193d6: or rax, r13
    rax = v5288;

    // 0x1426193d9: imul rax, r14
    rax = v5271;

    // 0x1426193dd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2944;

    // 0x1426193e1: sub rcx, rsi
    rcx = t7;

    // 0x1426193e4: add rsi, rax
    rsi = t8;

    // 0x1426193e7: sub rcx, rax
    rcx = t9;

    // 0x1426193ea: sub r14, rax
    r14 = t10;

    // 0x1426193ed: mov r11, qword ptr [rbp - 0x60]
    r11 = v4651;

    // 0x1426193f1: imul rcx, r11
    rcx = v5321;

    // 0x1426193f5: add rsi, rcx
    rsi = t11;

    // 0x1426193f8: sub r14, rcx
    r14 = t12;

    // 0x1426193fb: mov r9, r10
    r9 = v5151;

    // 0x1426193fe: or r9, r15
    r9 = v5012;

    // 0x142619401: mov rax, r9
    rax = v5361;

    // 0x142619404: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4724;

    // 0x142619408: or rax, rcx
    rax = v5370;

    // 0x14261940f: add r14, rsi
    r14 = v5343;

    // 0x14261941c: mov r12, qword ptr [rbp - 0x50]
    r12 = v3356;

    // 0x142619423: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2831;

    // 0x14261942a: sub rsi, rax
    rsi = t13;

    // 0x142619437: add rdi, rsi
    rdi = t14;

    // 0x142619447: or r15, r11
    r15 = v5337;

    // 0x14261944a: or r15, rcx
    r15 = v5432;

    // 0x14261944d: mov rsi, rbx
    rsi = v5281;

    // 0x142619453: or rsi, r10
    rsi = v5448;

    // 0x142619456: or rsi, r13
    rsi = v5455;

    // 0x142619459: imul rdi, rsi
    rdi = v5414;

    // 0x14261945d: add r8, rdi
    r8 = t15;

    // 0x142619460: mov rax, qword ptr [rbp - 0xa8]
    rax = v2970;

    // 0x142619467: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3306;

    // 0x14261946e: sub rax, rcx
    rax = t16;

    // 0x142619471: imul rax, rsi
    rax = v5485;

    // 0x142619475: add rax, rcx
    rax = t17;

    // 0x142619478: mov r13, rax
    r13 = v5497;

    // 0x14261947b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3063;

    // 0x14261947f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3009;

    // 0x142619486: sub rdx, rcx
    rdx = t18;

    // 0x14261948d: add rdx, rcx
    rdx = v5509;

    // 0x142619490: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4138;

    // 0x142619498: mov rax, r12
    rax = v5393;

    // 0x14261949d: mov dil, byte ptr [rbp - 1]
    rdi = t19;

    // 0x1426194a4: mov r12, rax
    r12 = v5546;

    // 0x1426194ab: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x1426194af: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5248;

    // 0x1426194cc: mov r14, rax
    r14 = v5562;

    // 0x1426194db: or rax, r15
    rax = v5439;

    // 0x1426194de: or rax, r10
    rax = v5641;

    // 0x1426194eb: imul rdi, rax
    rdi = v5655;

    // 0x1426194fc: imul rax, qword ptr [rbp - 0xc0]
    rax = v3035;

    // 0x14261950b: mov rax, qword ptr [rbp - 0xd0]
    rax = v3022;

    // 0x142619512: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3050;

    // 0x142619519: sub rdi, rax
    rdi = t20;

    // 0x14261951c: imul rdi, rsi
    rdi = v5690;

    // 0x142619520: add rdi, rax
    rdi = t21;

    // 0x142619534: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3731;

    // 0x14261953e: imul rax, qword ptr [rbp - 0x30]
    rax = v5725;

    // 0x142619543: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4289;

    // 0x142619573: add rax, rsi
    rax = v5787;

    // 0x142619587: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3845;

    // 0x14261958f: add rsi, qword ptr [rbp - 0xd8]
    rsi = v2957;

    // 0x1426195ae: add rdi, rax
    rdi = v5836;

    // 0x1426195b1: imul rdi, rbx
    rdi = v5838;

    // 0x1426195b5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4724;

    // 0x1426195b9: or rcx, r11
    rcx = v5337;

    // 0x1426195cc: imul rdx, rcx
    rdx = v5869;

    // 0x1426195ea: add rdi, r8
    rdi = v5911;

    // 0x1426195fe: mov r12, r14
    r12 = v5621;

    // 0x142619608: pop rbp
    rbp = v2057;

    // 0x1403c6156: mov rsp, r12
    rsp = v5945;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5383;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5473;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v5505;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5523;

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
    rbx = v5671;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5702;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c6166: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t22;
    *(uint8_t*)0x7fff001fee4e = t23;
    *(uint8_t*)0x7fff001fee4d = t24;
    *(uint8_t*)0x7fff001fee4c = t25;
    *(uint8_t*)0x7fff001fee4b = t26;
    *(uint8_t*)0x7fff001fee4a = t27;
    *(uint8_t*)0x7fff001fee49 = t28;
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
    *(uint8_t*)0x7fff001fee77 = t29;
    *(uint8_t*)0x7fff001fee76 = t30;
    *(uint8_t*)0x7fff001fee75 = t31;
    *(uint8_t*)0x7fff001fee74 = t32;
    *(uint8_t*)0x7fff001fee73 = t33;
    *(uint8_t*)0x7fff001fee72 = t34;
    *(uint8_t*)0x7fff001fee71 = t35;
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
    *(uint8_t*)0x7fff001fee97 = t36;
    *(uint8_t*)0x7fff001fee96 = t37;
    *(uint8_t*)0x7fff001fee95 = t38;
    *(uint8_t*)0x7fff001fee94 = t39;
    *(uint8_t*)0x7fff001fee93 = t40;
    *(uint8_t*)0x7fff001fee92 = t41;
    *(uint8_t*)0x7fff001fee91 = t42;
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
    *(uint8_t*)0x7fff001feecf = t43;
    *(uint8_t*)0x7fff001feece = t44;
    *(uint8_t*)0x7fff001feecd = t45;
    *(uint8_t*)0x7fff001feecc = t46;
    *(uint8_t*)0x7fff001feecb = t47;
    *(uint8_t*)0x7fff001feeca = t48;
    *(uint8_t*)0x7fff001feec9 = t49;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t50;
    *(uint8_t*)0x7fff001fee26 = t51;
    *(uint8_t*)0x7fff001fee25 = t52;
    *(uint8_t*)0x7fff001fee24 = t53;
    *(uint8_t*)0x7fff001fee23 = t54;
    *(uint8_t*)0x7fff001fee22 = t55;
    *(uint8_t*)0x7fff001fee21 = t56;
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
    *(uint8_t*)0x7fff001fef2f = t57;
    *(uint8_t*)0x7fff001fef2e = t58;
    *(uint8_t*)0x7fff001fef2d = t59;
    *(uint8_t*)0x7fff001fef2c = t60;
    *(uint8_t*)0x7fff001fef2b = t61;
    *(uint8_t*)0x7fff001fef2a = t62;
    *(uint8_t*)0x7fff001fef29 = t63;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t64;
    *(uint8_t*)0x7fff001fef3e = t65;
    *(uint8_t*)0x7fff001fef3d = t66;
    *(uint8_t*)0x7fff001fef3c = t67;
    *(uint8_t*)0x7fff001fef3b = t68;
    *(uint8_t*)0x7fff001fef3a = t69;
    *(uint8_t*)0x7fff001fef39 = t70;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t71;
    *(uint8_t*)0x7fff001fef46 = t72;
    *(uint8_t*)0x7fff001fef45 = t73;
    *(uint8_t*)0x7fff001fef44 = t74;
    *(uint8_t*)0x7fff001fef43 = t75;
    *(uint8_t*)0x7fff001fef42 = t76;
    *(uint8_t*)0x7fff001fef41 = t77;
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
    *(uint8_t*)0x7fff001fef67 = t78;
    *(uint8_t*)0x7fff001fef66 = t79;
    *(uint8_t*)0x7fff001fef65 = t80;
    *(uint8_t*)0x7fff001fef64 = t81;
    *(uint8_t*)0x7fff001fef63 = t82;
    *(uint8_t*)0x7fff001fef62 = t83;
    *(uint8_t*)0x7fff001fef61 = t84;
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
    *(uint8_t*)0x7fff001fef97 = t85;
    *(uint8_t*)0x7fff001fef96 = t86;
    *(uint8_t*)0x7fff001fef95 = t87;
    *(uint8_t*)0x7fff001fef94 = t88;
    *(uint8_t*)0x7fff001fef93 = t89;
    *(uint8_t*)0x7fff001fef92 = t90;
    *(uint8_t*)0x7fff001fef91 = t91;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t92;
    *(uint8_t*)0x7fff001fef9e = t93;
    *(uint8_t*)0x7fff001fef9d = t94;
    *(uint8_t*)0x7fff001fef9c = t95;
    *(uint8_t*)0x7fff001fef9b = t96;
    *(uint8_t*)0x7fff001fef9a = t97;
    *(uint8_t*)0x7fff001fef99 = t98;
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
    *(uint8_t*)0x7fff001fefb7 = t99;
    *(uint8_t*)0x7fff001fefb6 = t100;
    *(uint8_t*)0x7fff001fefb5 = t101;
    *(uint8_t*)0x7fff001fefb4 = t102;
    *(uint8_t*)0x7fff001fefb3 = t103;
    *(uint8_t*)0x7fff001fefb2 = t104;
    *(uint8_t*)0x7fff001fefb1 = t105;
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

    // 0x14040e782: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142410b0d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142410b1b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142410b30: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xdf;
    *(uint8_t*)0x7fff001fefe6 = 0x7;
    *(uint8_t*)0x7fff001fefe5 = 0x38;
    *(uint8_t*)0x7fff001fefe4 = 0xdc;
    *(uint8_t*)0x7fff001fefe3 = 0xee;
    *(uint8_t*)0x7fff001fefe2 = 0xf7;
    *(uint8_t*)0x7fff001fefe1 = 0x67;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142618b80: push rbp
    *(uint8_t*)0x7fff001fee37 = t78;
    *(uint8_t*)0x7fff001fee36 = t79;
    *(uint8_t*)0x7fff001fee35 = t80;
    *(uint8_t*)0x7fff001fee34 = t81;
    *(uint8_t*)0x7fff001fee33 = t82;
    *(uint8_t*)0x7fff001fee32 = t83;
    *(uint8_t*)0x7fff001fee31 = t84;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142618b8f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x55;
    *(uint8_t*)0x7fff001fedee = 0x46;
    *(uint8_t*)0x7fff001feded = 0x33;
    *(uint8_t*)0x7fff001fedec = 0xf4;
    *(uint8_t*)0x7fff001fedeb = 0x64;
    *(uint8_t*)0x7fff001fedea = 0xd7;
    *(uint8_t*)0x7fff001fede9 = 0x24;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x142618b98: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t106;
    *(uint8_t*)0x7fff001fed96 = t107;
    *(uint8_t*)0x7fff001fed95 = t108;
    *(uint8_t*)0x7fff001fed94 = t109;
    *(uint8_t*)0x7fff001fed93 = t110;
    *(uint8_t*)0x7fff001fed92 = t111;
    *(uint8_t*)0x7fff001fed91 = t112;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x142618ba4: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t113;
    *(uint8_t*)0x7fff001fed7e = t114;
    *(uint8_t*)0x7fff001fed7d = t115;
    *(uint8_t*)0x7fff001fed7c = t116;
    *(uint8_t*)0x7fff001fed7b = t117;
    *(uint8_t*)0x7fff001fed7a = t118;
    *(uint8_t*)0x7fff001fed79 = t119;
    *(uint64_t*)0x7fff001fed78 = v2831;

    // 0x142618bca: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5598608bdbd0a347;

    // 0x142618bcd: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142618bdd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5598608bdbd0a348;

    // 0x142618c1f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t120;
    *(uint8_t*)0x7fff001fedf6 = t121;
    *(uint8_t*)0x7fff001fedf5 = t122;
    *(uint8_t*)0x7fff001fedf4 = t123;
    *(uint8_t*)0x7fff001fedf3 = t124;
    *(uint8_t*)0x7fff001fedf2 = t125;
    *(uint8_t*)0x7fff001fedf1 = t126;
    *(uint64_t*)0x7fff001fedf0 = v2944;

    // 0x142618c2b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2957;

    // 0x142618c3a: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t127;
    *(uint8_t*)0x7fff001fed8e = t128;
    *(uint8_t*)0x7fff001fed8d = t129;
    *(uint8_t*)0x7fff001fed8c = t130;
    *(uint8_t*)0x7fff001fed8b = t131;
    *(uint8_t*)0x7fff001fed8a = t132;
    *(uint8_t*)0x7fff001fed89 = t133;
    *(uint64_t*)0x7fff001fed88 = v2970;

    // 0x142618c49: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2983;

    // 0x142618c55: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t134;
    *(uint8_t*)0x7fff001fed9e = t135;
    *(uint8_t*)0x7fff001fed9d = t136;
    *(uint8_t*)0x7fff001fed9c = t137;
    *(uint8_t*)0x7fff001fed9b = t138;
    *(uint8_t*)0x7fff001fed9a = t139;
    *(uint8_t*)0x7fff001fed99 = t140;
    *(uint64_t*)0x7fff001fed98 = v2996;

    // 0x142618c64: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t141;
    *(uint8_t*)0x7fff001fed86 = t142;
    *(uint8_t*)0x7fff001fed85 = t143;
    *(uint8_t*)0x7fff001fed84 = t144;
    *(uint8_t*)0x7fff001fed83 = t145;
    *(uint8_t*)0x7fff001fed82 = t146;
    *(uint8_t*)0x7fff001fed81 = t147;
    *(uint64_t*)0x7fff001fed80 = v3009;

    // 0x142618c73: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t148;
    *(uint8_t*)0x7fff001fed66 = t149;
    *(uint8_t*)0x7fff001fed65 = t150;
    *(uint8_t*)0x7fff001fed64 = t151;
    *(uint8_t*)0x7fff001fed63 = t152;
    *(uint8_t*)0x7fff001fed62 = t153;
    *(uint8_t*)0x7fff001fed61 = t154;
    *(uint64_t*)0x7fff001fed60 = v3022;

    // 0x142618c82: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t155;
    *(uint8_t*)0x7fff001fed76 = t156;
    *(uint8_t*)0x7fff001fed75 = t157;
    *(uint8_t*)0x7fff001fed74 = t158;
    *(uint8_t*)0x7fff001fed73 = t159;
    *(uint8_t*)0x7fff001fed72 = t160;
    *(uint8_t*)0x7fff001fed71 = t161;
    *(uint64_t*)0x7fff001fed70 = v3035;

    // 0x142618c99: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t162;
    *(uint8_t*)0x7fff001fed6e = t163;
    *(uint8_t*)0x7fff001fed6d = t164;
    *(uint8_t*)0x7fff001fed6c = t165;
    *(uint8_t*)0x7fff001fed6b = t166;
    *(uint8_t*)0x7fff001fed6a = t167;
    *(uint8_t*)0x7fff001fed69 = t168;
    *(uint64_t*)0x7fff001fed68 = v3050;

    // 0x142618ca8: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x29;
    *(uint8_t*)0x7fff001fedfe = 0xb8;
    *(uint8_t*)0x7fff001fedfd = 0xe5;
    *(uint8_t*)0x7fff001fedfc = 0x92;
    *(uint8_t*)0x7fff001fedfb = 0x92;
    *(uint8_t*)0x7fff001fedfa = 0x19;
    *(uint8_t*)0x7fff001fedf9 = 0xb8;
    *(uint64_t*)0x7fff001fedf8 = v3063;

    // 0x142618cb6: mov dword ptr [r11 + r10], ebx
    *(uint8_t*)0x7fff001fed53 = t159;
    *(uint8_t*)0x7fff001fed52 = t160;
    *(uint8_t*)0x7fff001fed51 = t161;
    *(uint32_t*)0x7fff001fed50 = t169;

    // 0x142618d17: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2886;

    // 0x142618d2b: cmp r15, r14
    *(bytes<0>*)<sym> = 0x1b08cd564b7c2298;

    // 0x142618d3f: mov qword ptr [r14 + r11], rsi
    *(uint8_t*)0x7fff001fed57 = t170;
    *(uint8_t*)0x7fff001fed56 = t171;
    *(uint8_t*)0x7fff001fed55 = t172;
    *(uint8_t*)0x7fff001fed54 = t173;
    *(uint8_t*)0x7fff001fed53 = t174;
    *(uint8_t*)0x7fff001fed52 = t175;
    *(uint8_t*)0x7fff001fed51 = t176;
    *(uint64_t*)0x7fff001fed50 = v3231;

    // 0x142618d62: cmp r15, r11
    *(bytes<0>*)<sym> = 0xf37e7a5ddb1fa162;

    // 0x142618d75: mov eax, dword ptr [r11 + r10]
    *(bytes<0>*)<sym> = t177;

    // 0x142618d79: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t178;
    *(uint8_t*)0x7fff001feda6 = t179;
    *(uint8_t*)0x7fff001feda5 = t180;
    *(uint8_t*)0x7fff001feda4 = t181;
    *(uint8_t*)0x7fff001feda3 = t174;
    *(uint8_t*)0x7fff001feda2 = t175;
    *(uint8_t*)0x7fff001feda1 = t176;
    *(uint64_t*)0x7fff001feda0 = v3306;

    // 0x142618d8d: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3301;

    // 0x142618e03: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v3352;

    // 0x142618eda: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x94;
    *(uint8_t*)0x7fff001fedae = 0x46;
    *(uint8_t*)0x7fff001fedad = 0x18;
    *(uint8_t*)0x7fff001fedac = 0xdb;
    *(uint8_t*)0x7fff001fedab = 0x20;
    *(uint8_t*)0x7fff001fedaa = 0x26;
    *(uint8_t*)0x7fff001feda9 = 0xfa;
    *(uint64_t*)0x7fff001feda8 = v3731;

    // 0x142618f2c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbeca913e535d0120;

    // 0x142618f3c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3845;

    // 0x142618fd4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x7a;
    *(uint8_t*)0x7fff001fedb6 = 0xa9;
    *(uint8_t*)0x7fff001fedb5 = 0xf8;
    *(uint8_t*)0x7fff001fedb4 = 0xe6;
    *(uint8_t*)0x7fff001fedb3 = 0x24;
    *(uint8_t*)0x7fff001fedb2 = 0x3a;
    *(uint8_t*)0x7fff001fedb1 = 0x40;
    *(uint64_t*)0x7fff001fedb0 = v4018;

    // 0x142618ff2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x7e;
    *(uint8_t*)0x7fff001fedbe = 0xea;
    *(uint8_t*)0x7fff001fedbd = 0x2c;
    *(uint8_t*)0x7fff001fedbc = 0xb9;
    *(uint8_t*)0x7fff001fedbb = 0x92;
    *(uint8_t*)0x7fff001fedba = 0xd8;
    *(uint8_t*)0x7fff001fedb9 = 0x9e;
    *(uint64_t*)0x7fff001fedb8 = v4058;

    // 0x142619035: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x21;
    *(uint8_t*)0x7fff001fedc6 = 0x5a;
    *(uint8_t*)0x7fff001fedc5 = 0xe6;
    *(uint8_t*)0x7fff001fedc4 = 0xf5;
    *(uint8_t*)0x7fff001fedc3 = 0x38;
    *(uint8_t*)0x7fff001fedc2 = 0x9c;
    *(uint8_t*)0x7fff001fedc1 = 0x43;
    *(uint64_t*)0x7fff001fedc0 = v4138;

    // 0x142619047: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4166;

    // 0x142619073: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4218;

    // 0x1426190a6: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0xf6;
    *(uint8_t*)0x7fff001fedde = 0xcc;
    *(uint8_t*)0x7fff001feddd = 0x5b;
    *(uint8_t*)0x7fff001feddc = 0x48;
    *(uint8_t*)0x7fff001feddb = 0xee;
    *(uint8_t*)0x7fff001fedda = 0x5b;
    *(uint8_t*)0x7fff001fedd9 = 0x30;
    *(uint64_t*)0x7fff001fedd8 = v4289;

    // 0x1426190b3: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1426191b7: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0xdf;
    *(uint8_t*)0x7fff001fede6 = 0x7;
    *(uint8_t*)0x7fff001fede5 = 0x38;
    *(uint8_t*)0x7fff001fede4 = 0xdc;
    *(uint8_t*)0x7fff001fede3 = 0xee;
    *(uint8_t*)0x7fff001fede2 = 0xf7;
    *(uint8_t*)0x7fff001fede1 = 0x67;
    *(uint64_t*)0x7fff001fede0 = v3356;

    // 0x1426191ce: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4651;

    // 0x14261920a: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4724;

    // 0x142619345: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x162a07765ee5b9c;

    // 0x1426193b2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x12;
    *(uint8_t*)0x7fff001fee1e = 0x5;
    *(uint8_t*)0x7fff001fee1d = 0x16;
    *(uint8_t*)0x7fff001fee1c = 0x96;
    *(uint8_t*)0x7fff001fee1b = 0x87;
    *(uint8_t*)0x7fff001fee1a = 0xf6;
    *(uint8_t*)0x7fff001fee19 = 0xdd;
    *(uint64_t*)0x7fff001fee18 = v5248;

    // 0x1426194b3: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0x12;
    *(uint8_t*)0x7fff001fee46 = 0x5;
    *(uint8_t*)0x7fff001fee45 = 0x16;
    *(uint8_t*)0x7fff001fee44 = 0x96;
    *(uint8_t*)0x7fff001fee43 = 0x87;
    *(uint8_t*)0x7fff001fee42 = 0xf6;
    *(uint8_t*)0x7fff001fee41 = 0xdd;
    *(uint64_t*)0x7fff001fee40 = v5564;

    // 0x1426194b6: mov qword ptr [rax + 8], r14
    *(uint8_t*)0x7fff001fee4f = t182;
    *(uint8_t*)0x7fff001fee4e = t183;
    *(uint8_t*)0x7fff001fee4d = t184;
    *(uint8_t*)0x7fff001fee4c = t185;
    *(uint8_t*)0x7fff001fee4b = t186;
    *(uint8_t*)0x7fff001fee4a = t187;
    *(uint8_t*)0x7fff001fee49 = t188;
    *(uint64_t*)0x7fff001fee48 = v5383;

    // 0x1426194ba: mov qword ptr [rax + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t189;
    *(uint8_t*)0x7fff001fee76 = t190;
    *(uint8_t*)0x7fff001fee75 = t191;
    *(uint8_t*)0x7fff001fee74 = t192;
    *(uint8_t*)0x7fff001fee73 = t193;
    *(uint8_t*)0x7fff001fee72 = t194;
    *(uint8_t*)0x7fff001fee71 = t195;
    *(uint64_t*)0x7fff001fee70 = v5473;

    // 0x1426194be: mov qword ptr [rax + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t196;
    *(uint8_t*)0x7fff001fef2e = t197;
    *(uint8_t*)0x7fff001fef2d = t198;
    *(uint8_t*)0x7fff001fef2c = t199;
    *(uint8_t*)0x7fff001fef2b = t200;
    *(uint8_t*)0x7fff001fef2a = t201;
    *(uint8_t*)0x7fff001fef29 = t202;
    *(uint64_t*)0x7fff001fef28 = v5505;

    // 0x1426194c5: mov qword ptr [rax + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t203;
    *(uint8_t*)0x7fff001fef46 = t204;
    *(uint8_t*)0x7fff001fef45 = t205;
    *(uint8_t*)0x7fff001fef44 = t206;
    *(uint8_t*)0x7fff001fef43 = t207;
    *(uint8_t*)0x7fff001fef42 = t208;
    *(uint8_t*)0x7fff001fef41 = t209;
    *(uint64_t*)0x7fff001fef40 = v5523;

    // 0x142619504: mov qword ptr [r14 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t210;
    *(uint8_t*)0x7fff001fef96 = t211;
    *(uint8_t*)0x7fff001fef95 = t212;
    *(uint8_t*)0x7fff001fef94 = t213;
    *(uint8_t*)0x7fff001fef93 = t214;
    *(uint8_t*)0x7fff001fef92 = t215;
    *(uint8_t*)0x7fff001fef91 = t216;
    *(uint64_t*)0x7fff001fef90 = v5671;

    // 0x142619523: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t217;
    *(uint8_t*)0x7fff001fefb6 = t218;
    *(uint8_t*)0x7fff001fefb5 = t219;
    *(uint8_t*)0x7fff001fefb4 = t220;
    *(uint8_t*)0x7fff001fefb3 = t221;
    *(uint8_t*)0x7fff001fefb2 = t222;
    *(uint8_t*)0x7fff001fefb1 = t223;
    *(uint64_t*)0x7fff001fefb0 = v5702;

    // 0x142619576: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x99;
    *(uint8_t*)0x7fff001fefde = 0xe3;
    *(uint8_t*)0x7fff001fefdd = 0x22;
    *(uint8_t*)0x7fff001fefdc = 0xe3;
    *(uint8_t*)0x7fff001fefdb = 0xed;
    *(uint8_t*)0x7fff001fefda = 0xda;
    *(uint8_t*)0x7fff001fefd9 = 0xf1;
    *(uint64_t*)0x7fff001fefd8 = v5795;

    // 0x1403c6159: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x61;
    *(uint64_t*)0x7fff001fee38 = 0x1403c615e;

    // 0x1403c6166: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x61;
    *(uint64_t*)0x7fff001feff8 = 0x1403c616a;

    // 0x1996: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
