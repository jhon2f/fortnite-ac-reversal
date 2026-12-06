# Devirtualized pseudocode — chain driver_1403af6f7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403af6f7` |
| seed | `0x9acb2cffe0263365` |
| insns_emulated | `4000` |
| expected_insns | `1122` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1b9bbc4207c4e5a6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1035 |
| raw mem_writes | 6952 |
| stmts after lifting | 7987 |
| constant-only writes before fold | 7327 |
| constant-only writes after fold  | 7327 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 6544 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x1b9bbc4207c4cfa6
   rcx = 0x0
   rdx = 0x7fff001ff060
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1b9bbc4207c4e5a8
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = zext<?>(v3119)
    t3 = concat(extract<63:8>(v3120), 0x0)
    t4 = (v3655 + v3647)
    t5 = (v3647 + v2059)
    t6 = (v6428 * v6430)
    t7 = (v6430 - v6421)
    t8 = (v6436 + v6444)
    t9 = (v6432 + v6472)
   t10 = (v6537 - v6421)
   t11 = (v6472 + v6436)
   t12 = (v6545 - v6490)
   t13 = (v6553 - v6490)
   t14 = (v6727 - v6718)
   t15 = (v6978 - v6970)
   t16 = (v6988 + v6980)
   t17 = (v7280 - v7287)
   t18 = (v7297 + v7289)
   t19 = (v7313 * v7287)
   t20 = (v7315 - v7309)
   t21 = (v7287 + v7331)
   t22 = -(v7331)
   t23 = (v7429 * v7431)
   t24 = (v7410 + v7431)
   t25 = (v7431 - v4512)
   t26 = (v7772 - v7765)
   t27 = (v7782 + v7774)
   t28 = (v7794 + v7804)
   t29 = (v7433 + v7410)
   t30 = (v7865 - v7861)
   t31 = (v7861 + v7390)
   t32 = (v7889 + v7881)
   t33 = (v7957 - v6718)
   t34 = (v7039 - v7990)
   t35 = (v7992 - v8000)
   t36 = (v8010 + v8000)
   t37 = (v7990 + v8014)
   t38 = -(v8014)
   t39 = extract<63:56>(v2048)
   t40 = extract<55:48>(v2048)
   t41 = extract<47:40>(v2048)
   t42 = extract<39:32>(v2048)
   t43 = extract<31:24>(v2048)
   t44 = extract<23:16>(v2048)
   t45 = extract<15:8>(v2048)
   t46 = extract<63:56>(v2050)
   t47 = extract<55:48>(v2050)
   t48 = extract<47:40>(v2050)
   t49 = extract<39:32>(v2050)
   t50 = extract<31:24>(v2050)
   t51 = extract<23:16>(v2050)
   t52 = extract<15:8>(v2050)
   t53 = extract<63:56>(v2054)
   t54 = extract<55:48>(v2054)
   t55 = extract<47:40>(v2054)
   t56 = extract<39:32>(v2054)
   t57 = extract<31:24>(v2054)
   t58 = extract<23:16>(v2054)
   t59 = extract<15:8>(v2054)
   t60 = extract<63:56>(v2058)
   t61 = extract<55:48>(v2058)
   t62 = extract<47:40>(v2058)
   t63 = extract<39:32>(v2058)
   t64 = extract<31:24>(v2058)
   t65 = extract<23:16>(v2058)
   t66 = extract<15:8>(v2058)
   t67 = extract<63:56>(v2056)
   t68 = extract<55:48>(v2056)
   t69 = extract<47:40>(v2056)
   t70 = extract<39:32>(v2056)
   t71 = extract<31:24>(v2056)
   t72 = extract<23:16>(v2056)
   t73 = extract<15:8>(v2056)
   t74 = extract<63:56>(v2051)
   t75 = extract<55:48>(v2051)
   t76 = extract<47:40>(v2051)
   t77 = extract<39:32>(v2051)
   t78 = extract<31:24>(v2051)
   t79 = extract<23:16>(v2051)
   t80 = extract<15:8>(v2051)
   t81 = extract<63:56>(v2053)
   t82 = extract<55:48>(v2053)
   t83 = extract<47:40>(v2053)
   t84 = extract<39:32>(v2053)
   t85 = extract<31:24>(v2053)
   t86 = extract<23:16>(v2053)
   t87 = extract<15:8>(v2053)
   t88 = extract<63:56>(v2055)
   t89 = extract<55:48>(v2055)
   t90 = extract<47:40>(v2055)
   t91 = extract<39:32>(v2055)
   t92 = extract<31:24>(v2055)
   t93 = extract<23:16>(v2055)
   t94 = extract<15:8>(v2055)
   t95 = extract<63:56>(v2057)
   t96 = extract<55:48>(v2057)
   t97 = extract<47:40>(v2057)
   t98 = extract<39:32>(v2057)
   t99 = extract<31:24>(v2057)
  t100 = extract<23:16>(v2057)
  t101 = extract<15:8>(v2057)
  t102 = extract<63:56>(v2403)
  t103 = extract<55:48>(v2403)
  t104 = extract<47:40>(v2403)
  t105 = extract<39:32>(v2403)
  t106 = extract<31:24>(v2403)
  t107 = extract<23:16>(v2403)
  t108 = extract<15:8>(v2403)
  t109 = extract<63:56>(v2059)
  t110 = extract<55:48>(v2059)
  t111 = extract<47:40>(v2059)
  t112 = extract<39:32>(v2059)
  t113 = extract<31:24>(v2059)
  t114 = extract<23:16>(v2059)
  t115 = extract<15:8>(v2059)
  t116 = extract<63:56>(v2049)
  t117 = extract<55:48>(v2049)
  t118 = extract<47:40>(v2049)
  t119 = extract<39:32>(v2049)
  t120 = extract<31:24>(v2049)
  t121 = extract<23:16>(v2049)
  t122 = extract<15:8>(v2049)
  t123 = extract<31:0>(v2881)
  t124 = extract<63:56>(v3657)
  t125 = extract<55:48>(v3657)
  t126 = extract<47:40>(v3657)
  t127 = extract<39:32>(v3657)
  t128 = extract<31:24>(v3657)
  t129 = extract<23:16>(v3657)
  t130 = extract<15:8>(v3657)
  t131 = extract<63:56>(v3676)
  t132 = extract<55:48>(v3676)
  t133 = extract<47:40>(v3676)
  t134 = extract<39:32>(v3676)
  t135 = extract<31:24>(v3676)
  t136 = extract<23:16>(v3676)
  t137 = extract<15:8>(v3676)
  t138 = extract<63:56>(v4408)
  t139 = extract<55:48>(v4408)
  t140 = extract<47:40>(v4408)
  t141 = extract<39:32>(v4408)
  t142 = extract<31:24>(v4408)
  t143 = extract<23:16>(v4408)
  t144 = extract<15:8>(v4408)
  t145 = extract<63:56>(v4421)
  t146 = extract<55:48>(v4421)
  t147 = extract<47:40>(v4421)
  t148 = extract<39:32>(v4421)
  t149 = extract<31:24>(v4421)
  t150 = extract<23:16>(v4421)
  t151 = extract<15:8>(v4421)
  t152 = extract<63:56>(v4460)
  t153 = extract<55:48>(v4460)
  t154 = extract<47:40>(v4460)
  t155 = extract<39:32>(v4460)
  t156 = extract<31:24>(v4460)
  t157 = extract<23:16>(v4460)
  t158 = extract<15:8>(v4460)
  t159 = extract<63:56>(v4473)
  t160 = extract<55:48>(v4473)
  t161 = extract<47:40>(v4473)
  t162 = extract<39:32>(v4473)
  t163 = extract<31:24>(v4473)
  t164 = extract<23:16>(v4473)
  t165 = extract<15:8>(v4473)
  t166 = extract<63:56>(v4486)
  t167 = extract<55:48>(v4486)
  t168 = extract<47:40>(v4486)
  t169 = extract<39:32>(v4486)
  t170 = extract<31:24>(v4486)
  t171 = extract<23:16>(v4486)
  t172 = extract<15:8>(v4486)
  t173 = extract<63:56>(v4499)
  t174 = extract<55:48>(v4499)
  t175 = extract<47:40>(v4499)
  t176 = extract<39:32>(v4499)
  t177 = extract<31:24>(v4499)
  t178 = extract<23:16>(v4499)
  t179 = extract<15:8>(v4499)
  t180 = extract<63:56>(v4512)
  t181 = extract<55:48>(v4512)
  t182 = extract<47:40>(v4512)
  t183 = extract<39:32>(v4512)
  t184 = extract<31:24>(v4512)
  t185 = extract<23:16>(v4512)
  t186 = extract<15:8>(v4512)
  t187 = extract<63:56>(v7359)
  t188 = extract<55:48>(v7359)
  t189 = extract<47:40>(v7359)
  t190 = extract<39:32>(v7359)
  t191 = extract<31:24>(v7359)
  t192 = extract<23:16>(v7359)
  t193 = extract<15:8>(v7359)
  t194 = extract<63:56>(v7437)
  t195 = extract<55:48>(v7437)
  t196 = extract<47:40>(v7437)
  t197 = extract<39:32>(v7437)
  t198 = extract<31:24>(v7437)
  t199 = extract<23:16>(v7437)
  t200 = extract<15:8>(v7437)
  t201 = extract<63:56>(v7460)
  t202 = extract<55:48>(v7460)
  t203 = extract<47:40>(v7460)
  t204 = extract<39:32>(v7460)
  t205 = extract<31:24>(v7460)
  t206 = extract<23:16>(v7460)
  t207 = extract<15:8>(v7460)
  t208 = extract<63:56>(v7808)
  t209 = extract<55:48>(v7808)
  t210 = extract<47:40>(v7808)
  t211 = extract<39:32>(v7808)
  t212 = extract<31:24>(v7808)
  t213 = extract<23:16>(v7808)
  t214 = extract<15:8>(v7808)
  t215 = extract<63:56>(v7903)
  t216 = extract<55:48>(v7903)
  t217 = extract<47:40>(v7903)
  t218 = extract<39:32>(v7903)
  t219 = extract<31:24>(v7903)
  t220 = extract<23:16>(v7903)
  t221 = extract<15:8>(v7903)
  t222 = extract<63:56>(v7938)
  t223 = extract<55:48>(v7938)
  t224 = extract<47:40>(v7938)
  t225 = extract<39:32>(v7938)
  t226 = extract<31:24>(v7938)
  t227 = extract<23:16>(v7938)
  t228 = extract<15:8>(v7938)
  t229 = extract<63:56>(v8051)
  t230 = extract<55:48>(v8051)
  t231 = extract<47:40>(v8051)
  t232 = extract<39:32>(v8051)
  t233 = extract<31:24>(v8051)
  t234 = extract<23:16>(v8051)
  t235 = extract<15:8>(v8051)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f6ba59: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ee3da5: mov rbp, rsp
    rbp = v2770;

    // 0x141ee3daf: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141ee3dbe: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141ee3dc6: mov r15, r12
    r15 = v2673;

    // 0x141ee3df4: mov r14, rcx
    r14 = v2856;

    // 0x141ee3e08: setb bl
    rbx = t1;

    // 0x141ee3e23: mov r9, rcx
    r9 = v2904;

    // 0x141ee3e57: mov r11, rdx
    r11 = v2937;

    // 0x141ee3e6b: mov rdx, rax
    rdx = v2970;

    // 0x141ee3e81: imul rsi, rcx
    rsi = v2992;

    // 0x141ee3ea5: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141ee3eb7: add r10, rdx
    r10 = v3053;

    // 0x141ee3ecb: mov rsi, rcx
    rsi = v3039;

    // 0x141ee3ed1: mov rcx, rax
    rcx = v3091;

    // 0x141ee3ee4: mov ecx, ebx
    rcx = t2;

    // 0x141ee3ee6: or cl, r9b
    rcx = t3;

    // 0x141ee3efa: add rdi, rdx
    rdi = v3146;

    // 0x141ee3f1b: mov rdi, rsi
    rdi = v3089;

    // 0x141ee3f32: mov rdx, rax
    rdx = v3091;

    // 0x141ee3f4c: add r10, rsi
    r10 = v3246;

    // 0x141ee3f7d: imul rsi, r14
    rsi = v3301;

    // 0x141ee3fa1: imul rdx, r11
    rdx = v3340;

    // 0x141ee3fbb: mov r14, rdi
    r14 = v3192;

    // 0x141ee3fcc: add rsi, rcx
    rsi = v3399;

    // 0x141ee4004: mov rax, r15
    rax = v2807;

    // 0x141ee4007: mov rcx, qword ptr [r15 + 0xf0]
    rcx = v2406;

    // 0x141ee4017: mov rdx, rcx
    rdx = v3479;

    // 0x141ee402b: mov r8, r15
    r8 = v3517;

    // 0x141ee4039: mov rsi, rbx
    rsi = v3530;

    // 0x141ee404b: add rsi, rdi
    rsi = v3543;

    // 0x141ee404e: mov rdi, rsi
    rdi = v3558;

    // 0x141ee4051: add rsi, r8
    rsi = v3523;

    // 0x141ee406e: add r9, r9
    r9 = v3594;

    // 0x141ee4077: add rsi, r8
    rsi = v3609;

    // 0x141ee407a: mov r8, rsi
    r8 = v3611;

    // 0x141ee407d: sub rsi, r9
    rsi = v3611;

    // 0x141ee409d: mov r14, qword ptr [rax + 0x30]
    r14 = v2050;

    // 0x141ee40a1: add r14, r9
    r14 = t4;

    // 0x141ee40ab: add r9, qword ptr [rax + 0x158]
    r9 = t5;

    // 0x141ee40b2: mov r14, rax
    r14 = v3477;

    // 0x141ee40d1: imul r12, qword ptr [rbp - 0x10]
    r12 = v3469;

    // 0x141ee40f5: mov rax, qword ptr [rbp - 0x40]
    rax = v3479;

    // 0x141ee410c: mov r15, r11
    r15 = v3585;

    // 0x141ee4142: mov rax, r15
    rax = v3811;

    // 0x141ee4184: mov r13, qword ptr [rbp - 0xe8]
    r13 = v2937;

    // 0x141ee418b: imul rcx, r13
    rcx = v3982;

    // 0x141ee41a4: mov rdx, rcx
    rdx = v4025;

    // 0x141ee41a7: mov r12, rcx
    r12 = v4025;

    // 0x141ee41b1: mov rcx, rdx
    rcx = v4040;

    // 0x141ee41b8: mov rsi, rdx
    rsi = v4040;

    // 0x141ee41cc: mov r8, r12
    r8 = v4031;

    // 0x141ee41d6: mov rcx, r8
    rcx = v4080;

    // 0x141ee41dd: mov r11, r8
    r11 = v4080;

    // 0x141ee41ff: mov rdi, r12
    rdi = v4031;

    // 0x141ee4209: mov rcx, rdi
    rcx = v4142;

    // 0x141ee4210: mov rax, rdi
    rax = v4142;

    // 0x141ee422e: mov rdi, r12
    rdi = v4031;

    // 0x141ee4238: mov rcx, rdi
    rcx = v4200;

    // 0x141ee423f: mov r8, rdi
    r8 = v4200;

    // 0x141ee4296: mov rdi, r12
    rdi = v4031;

    // 0x141ee42a0: mov rcx, rdi
    rcx = v4320;

    // 0x141ee42a7: mov r8, rdi
    r8 = v4320;

    // 0x141ee42d1: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x141ee42db: mov rcx, qword ptr [r14 + 8]
    rcx = v2048;

    // 0x141ee42e3: mov rcx, qword ptr [r14 + 0x88]
    rcx = v2058;

    // 0x141ee4307: mov rcx, qword ptr [r14 + 0xe8]
    rcx = v2051;

    // 0x141ee4315: mov rcx, qword ptr [r14 + 0xf8]
    rcx = v2053;

    // 0x141ee4323: mov rcx, qword ptr [r14 + 0x100]
    rcx = v2055;

    // 0x141ee432e: mov rcx, qword ptr [r14 + 0x120]
    rcx = v2057;

    // 0x141ee433c: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2049;

    // 0x141ee4354: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3061;

    // 0x141ee435f: mov rsi, rdx
    rsi = v4531;

    // 0x141ee436c: mov r8, r14
    r8 = v4529;

    // 0x141ee436f: xor r8, rdx
    r8 = v4535;

    // 0x141ee4376: mov rcx, r8
    rcx = v4546;

    // 0x141ee437d: mov rdi, r8
    rdi = v4546;

    // 0x141ee43a1: mov r8, r14
    r8 = v4529;

    // 0x141ee43a4: xor r8, rdx
    r8 = v4604;

    // 0x141ee43ab: mov rcx, r8
    rcx = v4615;

    // 0x141ee43b2: mov r10, r8
    r10 = v4615;

    // 0x141ee43dd: mov r8, r14
    r8 = v4529;

    // 0x141ee43e0: xor r8, rdi
    r8 = v4671;

    // 0x141ee43e7: mov rcx, r8
    rcx = v4682;

    // 0x141ee43ee: mov r9, r8
    r9 = v4682;

    // 0x141ee4413: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2856;

    // 0x141ee4419: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2805;

    // 0x141ee442d: sub r11, rax
    r11 = v4755;

    // 0x141ee443a: imul r11, rsi
    r11 = v4757;

    // 0x141ee4451: mov r8, r14
    r8 = v4529;

    // 0x141ee4454: xor r8, rdi
    r8 = v4798;

    // 0x141ee445b: mov rcx, r8
    rcx = v4809;

    // 0x141ee4462: mov r9, r8
    r9 = v4809;

    // 0x141ee44a2: mov rdi, r14
    rdi = v4529;

    // 0x141ee44a5: xor rdi, rdx
    rdi = v4890;

    // 0x141ee44ac: mov rcx, rdi
    rcx = v4901;

    // 0x141ee44b3: mov r8, rdi
    r8 = v4901;

    // 0x141ee44c7: add r11, rax
    r11 = v4778;

    // 0x141ee44e8: mov r8, r12
    r8 = v4031;

    // 0x141ee44f2: mov rcx, r8
    rcx = v4989;

    // 0x141ee44f9: mov rdx, r8
    rdx = v4989;

    // 0x141ee4503: add rax, r11
    rax = v4948;

    // 0x141ee4506: mov rsi, rax
    rsi = v5018;

    // 0x141ee451a: mov r9, r12
    r9 = v4031;

    // 0x141ee4524: mov rcx, r9
    rcx = v5050;

    // 0x141ee452b: mov rdi, r9
    rdi = v5050;

    // 0x141ee453f: mov rax, r13
    rax = v4000;

    // 0x141ee4551: mov r15, rsi
    r15 = v5026;

    // 0x141ee455e: imul r11, rcx
    r11 = v5103;

    // 0x141ee4587: mov r8, r12
    r8 = v4031;

    // 0x141ee4591: mov rcx, r8
    rcx = v5174;

    // 0x141ee4598: mov r9, r8
    r9 = v5174;

    // 0x141ee45d1: mov r8, r12
    r8 = v4031;

    // 0x141ee45db: mov rcx, r8
    rcx = v5260;

    // 0x141ee45e2: mov r9, r8
    r9 = v5260;

    // 0x141ee4618: mov r10, rcx
    r10 = v5337;

    // 0x141ee4625: mov r9, r12
    r9 = v4031;

    // 0x141ee462f: mov rcx, r9
    rcx = v5357;

    // 0x141ee4636: mov rax, r9
    rax = v5357;

    // 0x141ee4646: mov rsi, r10
    rsi = v5388;

    // 0x141ee465e: mov rdx, rax
    rdx = v5419;

    // 0x141ee4664: mov rbx, r15
    rbx = v5111;

    // 0x141ee4678: mov r9, r12
    r9 = v4031;

    // 0x141ee4682: mov rcx, r9
    rcx = v5479;

    // 0x141ee4689: mov rdi, r9
    rdi = v5479;

    // 0x141ee46b1: mov r8, r12
    r8 = v4031;

    // 0x141ee46bb: mov rcx, r8
    rcx = v5540;

    // 0x141ee46c2: mov r9, r8
    r9 = v5540;

    // 0x141ee4702: mov r8, r12
    r8 = v4031;

    // 0x141ee4710: mov rcx, r8
    rcx = v5645;

    // 0x141ee4717: mov r9, r8
    r9 = v5645;

    // 0x141ee474e: mov r8, r12
    r8 = v4031;

    // 0x141ee4758: mov rcx, r8
    rcx = v5723;

    // 0x141ee475f: mov r9, r8
    r9 = v5723;

    // 0x141ee4773: mov r12, qword ptr [rbp - 0x28]
    r12 = v3154;

    // 0x141ee4777: mov r13, qword ptr [rbp - 0x70]
    r13 = v3194;

    // 0x141ee47b5: mov rsi, r14
    rsi = v4529;

    // 0x141ee47b8: mov r9, r14
    r9 = v4529;

    // 0x141ee47bb: xor r9, r8
    r9 = v5830;

    // 0x141ee47c2: mov rcx, r9
    rcx = v5843;

    // 0x141ee47c9: mov rdi, r9
    rdi = v5843;

    // 0x141ee47dd: mov r12, qword ptr [rbp - 0x38]
    r12 = v3254;

    // 0x141ee47f9: mov r9, r14
    r9 = v4529;

    // 0x141ee47fc: xor r9, r8
    r9 = v5896;

    // 0x141ee4803: mov rcx, r9
    rcx = v5907;

    // 0x141ee480a: mov r13, r9
    r13 = v5907;

    // 0x141ee481e: mov rax, qword ptr [rbp - 0xc0]
    rax = v2906;

    // 0x141ee4828: lea r8, [r11 + r10]
    r8 = v5126;

    // 0x141ee4870: mov r15, rsi
    r15 = v5832;

    // 0x141ee4873: xor r15, r9
    r15 = v6035;

    // 0x141ee487a: mov rcx, r15
    rcx = v6046;

    // 0x141ee4881: mov r13, r15
    r13 = v6046;

    // 0x141ee48ba: mov rax, rsi
    rax = v5832;

    // 0x141ee48bd: xor rax, r15
    rax = v6128;

    // 0x141ee48c4: mov rcx, rax
    rcx = v6139;

    // 0x141ee48cb: mov r13, rax
    r13 = v6139;

    // 0x141ee48df: mov r12, qword ptr [rbp - 0x30]
    r12 = v3411;

    // 0x141ee48e3: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4006;

    // 0x141ee4914: mov rbx, rax
    rbx = v6233;

    // 0x141ee4921: mov rdx, rsi
    rdx = v5832;

    // 0x141ee492b: mov r9, rsi
    r9 = v5832;

    // 0x141ee492e: xor r9, rax
    r9 = v6242;

    // 0x141ee4935: mov rcx, r9
    rcx = v6266;

    // 0x141ee493c: mov rsi, r9
    rsi = v6266;

    // 0x141ee4954: mov rax, rsi
    rax = v6306;

    // 0x141ee495e: sub rax, r10
    rax = v6334;

    // 0x141ee4961: sub rax, r14
    rax = v6342;

    // 0x141ee4978: add r8, r14
    r8 = v6368;

    // 0x141ee498c: add r10, rcx
    r10 = v6386;

    // 0x141ee499d: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2805;

    // 0x141ee49b1: mov r11, qword ptr [rbp - 0x58]
    r11 = v4408;

    // 0x141ee49b5: imul rdi, r11
    rdi = t6;

    // 0x141ee49b9: sub r11, rax
    r11 = t7;

    // 0x141ee49c6: lea r8, [r11 + rcx]
    r8 = t8;

    // 0x141ee49d2: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4872;

    // 0x141ee49d9: or rsi, qword ptr [rbp - 0xf8]
    rsi = v4765;

    // 0x141ee49e4: sub rcx, r8
    rcx = v6444;

    // 0x141ee49e7: lea r9, [rcx + rdx]
    r9 = v6472;

    // 0x141ee49ee: imul r9, rsi
    r9 = v6482;

    // 0x141ee49ff: add r8, rax
    r8 = v6421;

    // 0x141ee4a15: add rdi, rcx
    rdi = t9;

    // 0x141ee4a18: sub rdi, rax
    rdi = t10;

    // 0x141ee4a1b: add rcx, r11
    rcx = t11;

    // 0x141ee4a1e: sub rdi, r9
    rdi = t12;

    // 0x141ee4a21: sub rcx, r9
    rcx = t13;

    // 0x141ee4a2f: sub rdi, r14
    rdi = v6561;

    // 0x141ee4a32: sub rcx, r14
    rcx = v6569;

    // 0x141ee4a35: add r8, r14
    r8 = v6577;

    // 0x141ee4a38: mov rax, qword ptr [rbp - 0x18]
    rax = v5388;

    // 0x141ee4a40: sub rcx, rdi
    rcx = v6597;

    // 0x141ee4a43: add r8, rdi
    r8 = v6605;

    // 0x141ee4a53: mov rdi, rbx
    rdi = v6240;

    // 0x141ee4a56: mov r13, qword ptr [rbp - 0x10]
    r13 = v5983;

    // 0x141ee4a5a: or rdi, r13
    rdi = v6647;

    // 0x141ee4a68: add rsi, rcx
    rsi = v6656;

    // 0x141ee4a6b: mov r12, qword ptr [rbp - 0x138]
    r12 = v3684;

    // 0x141ee4a7b: mov rsi, r15
    rsi = v6419;

    // 0x141ee4a95: mov r10, r15
    r10 = v6419;

    // 0x141ee4a98: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3657;

    // 0x141ee4a9f: sub rsi, rdx
    rsi = t14;

    // 0x141ee4aac: or rcx, rax
    rcx = v6613;

    // 0x141ee4aaf: or rdi, rcx
    rdi = v6757;

    // 0x141ee4ac7: mov r9, qword ptr [rbp - 0x98]
    r9 = v3192;

    // 0x141ee4adb: add rsi, rdi
    rsi = v6798;

    // 0x141ee4b22: mov r11, qword ptr [rbp - 0x120]
    r11 = v5811;

    // 0x141ee4b38: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2826;

    // 0x141ee4b3f: or rsi, r15
    rsi = v6900;

    // 0x141ee4b49: or rsi, rbx
    rsi = v6902;

    // 0x141ee4b50: imul rdi, rsi
    rdi = v6852;

    // 0x141ee4b6c: mov r8, qword ptr [rbp - 0x140]
    r8 = v4421;

    // 0x141ee4b73: sub r8, rdi
    r8 = t15;

    // 0x141ee4b80: add rsi, r8
    rsi = t16;

    // 0x141ee4b97: sub r8, rcx
    r8 = v7011;

    // 0x141ee4bb8: sub rsi, rcx
    rsi = v6990;

    // 0x141ee4bbb: sub rsi, r9
    rsi = v7051;

    // 0x141ee4bbe: add rcx, r14
    rcx = v7039;

    // 0x141ee4bc1: add rcx, r9
    rcx = v7067;

    // 0x141ee4bc8: add rcx, rsi
    rcx = v7075;

    // 0x141ee4be0: mov r9, qword ptr [rbp - 0x78]
    r9 = v4447;

    // 0x141ee4bf1: mov r8, qword ptr [rbp - 0x80]
    r8 = v4434;

    // 0x141ee4c10: or r11, r15
    r11 = v6900;

    // 0x141ee4c29: or r9, r11
    r9 = v7171;

    // 0x141ee4c30: imul r9, rdi
    r9 = v7139;

    // 0x141ee4c37: adc r8, rsi
    r8 = v7125;

    // 0x141ee4c71: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4460;

    // 0x141ee4c78: sub rcx, rsi
    rcx = t17;

    // 0x141ee4c85: add rdx, rcx
    rdx = t18;

    // 0x141ee4c88: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5113;

    // 0x141ee4c8f: imul rdx, r8
    rdx = v7299;

    // 0x141ee4c9d: imul rcx, rsi
    rcx = t19;

    // 0x141ee4ca1: sub rcx, rdx
    rcx = t20;

    // 0x141ee4ca9: add rcx, rdx
    rcx = v7309;

    // 0x141ee4cac: add rsi, rcx
    rsi = t21;

    // 0x141ee4caf: neg rcx
    rcx = t22;

    // 0x141ee4cba: add rcx, rsi
    rcx = v7339;

    // 0x141ee4cd3: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3479;

    // 0x141ee4d0d: mov r9, qword ptr [rbp - 0x20]
    r9 = v4486;

    // 0x141ee4d11: imul r13, r9
    r13 = t23;

    // 0x141ee4d15: lea rdx, [rsi + r9]
    rdx = t24;

    // 0x141ee4d20: sub r9, qword ptr [rbp - 0x100]
    r9 = t25;

    // 0x141ee4d27: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6454;

    // 0x141ee4d2b: imul r9, rdx
    r9 = v7450;

    // 0x141ee4d41: mov r10, rdx
    r10 = v7475;

    // 0x141ee4d48: add r10, rcx
    r10 = v7384;

    // 0x141ee4d57: mov rcx, rdi
    rcx = v7382;

    // 0x141ee4d5a: add rax, qword ptr [rbp - 0xa8]
    rax = v3938;

    // 0x141ee4d61: add rax, rdx
    rax = v7507;

    // 0x141ee4d64: imul rax, r8
    rax = v7515;

    // 0x141ee4d68: mov rdi, r8
    rdi = v7307;

    // 0x141ee4d6b: add r10, rax
    r10 = v7523;

    // 0x141ee4d71: mov rax, rcx
    rax = v7505;

    // 0x141ee4d86: add rsi, rdx
    rsi = v7537;

    // 0x141ee4d89: add rcx, rdx
    rcx = v7537;

    // 0x141ee4d96: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4575;

    // 0x141ee4dab: add rdx, rax
    rdx = v7581;

    // 0x141ee4dae: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4765;

    // 0x141ee4db5: imul rdx, rbx
    rdx = v7583;

    // 0x141ee4dcd: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4872;

    // 0x141ee4ddf: sub rax, rdx
    rax = v7608;

    // 0x141ee4def: imul rdx, r8
    rdx = v7653;

    // 0x141ee4e07: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5388;

    // 0x141ee4e13: or rdx, qword ptr [rbp - 0x10]
    rdx = v5983;

    // 0x141ee4e1b: add r10, rsi
    r10 = v7529;

    // 0x141ee4e1e: sub rcx, rsi
    rcx = v7565;

    // 0x141ee4e21: mov r8, qword ptr [rbp - 0x128]
    r8 = v6240;

    // 0x141ee4e2c: add rcx, r10
    rcx = v7722;

    // 0x141ee4e48: mov r10, qword ptr [rbp - 0x150]
    r10 = v4473;

    // 0x141ee4e4f: sub r10, rcx
    r10 = t26;

    // 0x141ee4e5c: add rsi, r10
    rsi = t27;

    // 0x141ee4e6c: mov r9, qword ptr [rbp - 0x50]
    r9 = v6920;

    // 0x141ee4e70: imul rsi, r9
    rsi = v7784;

    // 0x141ee4e74: add r10, rsi
    r10 = t28;

    // 0x141ee4e8d: or r15, rdi
    r15 = v7527;

    // 0x141ee4e93: or r15, rdx
    r15 = v7840;

    // 0x141ee4e96: or r15, r11
    r15 = v7847;

    // 0x141ee4e99: imul r15, qword ptr [rbp - 0x88]
    r15 = v7437;

    // 0x141ee4ea1: add r13, qword ptr [rbp - 0x98]
    r13 = t29;

    // 0x141ee4ea8: sub r13, r15
    r13 = t30;

    // 0x141ee4eab: add r15, qword ptr [rbp - 0xb0]
    r15 = t31;

    // 0x141ee4ebc: add r10, r15
    r10 = t32;

    // 0x141ee4ec3: add r10, r13
    r10 = v7891;

    // 0x141ee4ece: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4499;

    // 0x141ee4ed5: mov r10, qword ptr [rbp - 0x130]
    r10 = v5832;

    // 0x141ee4edc: sub rsi, r10
    rsi = v7922;

    // 0x141ee4edf: imul rsi, r9
    rsi = v7926;

    // 0x141ee4ee3: add rsi, r10
    rsi = v7934;

    // 0x141ee4eee: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3676;

    // 0x141ee4ef5: sub rsi, qword ptr [rbp - 0x58]
    rsi = t33;

    // 0x141ee4f01: add rsi, qword ptr [rbp - 0x90]
    rsi = v6798;

    // 0x141ee4f10: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4512;

    // 0x141ee4f17: sub r14, rsi
    r14 = t34;

    // 0x141ee4f1a: mov r9, qword ptr [rbp - 0x20]
    r9 = v7460;

    // 0x141ee4f1e: sub r14, r9
    r14 = t35;

    // 0x141ee4f21: imul r14, rdi
    r14 = v8002;

    // 0x141ee4f25: add r14, r9
    r14 = t36;

    // 0x141ee4f28: add rsi, r14
    rsi = t37;

    // 0x141ee4f2b: or rdx, r8
    rdx = v7738;

    // 0x141ee4f2e: mov r11, r8
    r11 = v7738;

    // 0x141ee4f31: neg r14
    r14 = t38;

    // 0x141ee4f38: add r14, rsi
    r14 = v8022;

    // 0x141ee4f4d: mov r9, qword ptr [rbp - 0x108]
    r9 = v4395;

    // 0x141ee4f9b: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2906;

    // 0x141ee5058: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7696;

    // 0x141ee505c: sub rax, rdi
    rax = v7676;

    // 0x141ee5071: sub rax, rdx
    rax = v8414;

    // 0x141ee5085: add rcx, qword ptr [rbp - 0x110]
    rcx = v2792;

    // 0x141ee5090: add rcx, qword ptr [rbp - 0xa8]
    rcx = v8466;

    // 0x141ee509b: add rcx, rdi
    rcx = v8482;

    // 0x141ee509e: add rcx, rdx
    rcx = v8490;

    // 0x141ee50a1: add rcx, rsi
    rcx = v8498;

    // 0x141ee50bc: pop rbp
    rbp = v2057;

    // 0x1403a9762: mov rsp, r12
    rsp = v6679;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6671;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6817;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6942;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7087;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7359;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7744;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7808;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7903;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7938;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7971;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8051;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a9772: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t39;
    *(uint8_t*)0x7fff001fee4e = t40;
    *(uint8_t*)0x7fff001fee4d = t41;
    *(uint8_t*)0x7fff001fee4c = t42;
    *(uint8_t*)0x7fff001fee4b = t43;
    *(uint8_t*)0x7fff001fee4a = t44;
    *(uint8_t*)0x7fff001fee49 = t45;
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
    *(uint8_t*)0x7fff001fee77 = t46;
    *(uint8_t*)0x7fff001fee76 = t47;
    *(uint8_t*)0x7fff001fee75 = t48;
    *(uint8_t*)0x7fff001fee74 = t49;
    *(uint8_t*)0x7fff001fee73 = t50;
    *(uint8_t*)0x7fff001fee72 = t51;
    *(uint8_t*)0x7fff001fee71 = t52;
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
    *(uint8_t*)0x7fff001fee97 = t53;
    *(uint8_t*)0x7fff001fee96 = t54;
    *(uint8_t*)0x7fff001fee95 = t55;
    *(uint8_t*)0x7fff001fee94 = t56;
    *(uint8_t*)0x7fff001fee93 = t57;
    *(uint8_t*)0x7fff001fee92 = t58;
    *(uint8_t*)0x7fff001fee91 = t59;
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
    *(uint8_t*)0x7fff001feecf = t60;
    *(uint8_t*)0x7fff001feece = t61;
    *(uint8_t*)0x7fff001feecd = t62;
    *(uint8_t*)0x7fff001feecc = t63;
    *(uint8_t*)0x7fff001feecb = t64;
    *(uint8_t*)0x7fff001feeca = t65;
    *(uint8_t*)0x7fff001feec9 = t66;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t67;
    *(uint8_t*)0x7fff001fee26 = t68;
    *(uint8_t*)0x7fff001fee25 = t69;
    *(uint8_t*)0x7fff001fee24 = t70;
    *(uint8_t*)0x7fff001fee23 = t71;
    *(uint8_t*)0x7fff001fee22 = t72;
    *(uint8_t*)0x7fff001fee21 = t73;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t74;
    *(uint8_t*)0x7fff001fef2e = t75;
    *(uint8_t*)0x7fff001fef2d = t76;
    *(uint8_t*)0x7fff001fef2c = t77;
    *(uint8_t*)0x7fff001fef2b = t78;
    *(uint8_t*)0x7fff001fef2a = t79;
    *(uint8_t*)0x7fff001fef29 = t80;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t81;
    *(uint8_t*)0x7fff001fef3e = t82;
    *(uint8_t*)0x7fff001fef3d = t83;
    *(uint8_t*)0x7fff001fef3c = t84;
    *(uint8_t*)0x7fff001fef3b = t85;
    *(uint8_t*)0x7fff001fef3a = t86;
    *(uint8_t*)0x7fff001fef39 = t87;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t88;
    *(uint8_t*)0x7fff001fef46 = t89;
    *(uint8_t*)0x7fff001fef45 = t90;
    *(uint8_t*)0x7fff001fef44 = t91;
    *(uint8_t*)0x7fff001fef43 = t92;
    *(uint8_t*)0x7fff001fef42 = t93;
    *(uint8_t*)0x7fff001fef41 = t94;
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
    *(uint8_t*)0x7fff001fef67 = t95;
    *(uint8_t*)0x7fff001fef66 = t96;
    *(uint8_t*)0x7fff001fef65 = t97;
    *(uint8_t*)0x7fff001fef64 = t98;
    *(uint8_t*)0x7fff001fef63 = t99;
    *(uint8_t*)0x7fff001fef62 = t100;
    *(uint8_t*)0x7fff001fef61 = t101;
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
    *(uint8_t*)0x7fff001fef97 = t102;
    *(uint8_t*)0x7fff001fef96 = t103;
    *(uint8_t*)0x7fff001fef95 = t104;
    *(uint8_t*)0x7fff001fef94 = t105;
    *(uint8_t*)0x7fff001fef93 = t106;
    *(uint8_t*)0x7fff001fef92 = t107;
    *(uint8_t*)0x7fff001fef91 = t108;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t109;
    *(uint8_t*)0x7fff001fef9e = t110;
    *(uint8_t*)0x7fff001fef9d = t111;
    *(uint8_t*)0x7fff001fef9c = t112;
    *(uint8_t*)0x7fff001fef9b = t113;
    *(uint8_t*)0x7fff001fef9a = t114;
    *(uint8_t*)0x7fff001fef99 = t115;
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
    *(uint8_t*)0x7fff001fefb7 = t116;
    *(uint8_t*)0x7fff001fefb6 = t117;
    *(uint8_t*)0x7fff001fefb5 = t118;
    *(uint8_t*)0x7fff001fefb4 = t119;
    *(uint8_t*)0x7fff001fefb3 = t120;
    *(uint8_t*)0x7fff001fefb2 = t121;
    *(uint8_t*)0x7fff001fefb1 = t122;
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

    // 0x1403af70e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f6ba6a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f6ba7b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ee3da4: push rbp
    *(uint8_t*)0x7fff001fee37 = t95;
    *(uint8_t*)0x7fff001fee36 = t96;
    *(uint8_t*)0x7fff001fee35 = t97;
    *(uint8_t*)0x7fff001fee34 = t98;
    *(uint8_t*)0x7fff001fee33 = t99;
    *(uint8_t*)0x7fff001fee32 = t100;
    *(uint8_t*)0x7fff001fee31 = t101;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ee3db7: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x141ee3dd5: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf07e85a17e5ade39;

    // 0x141ee3ddb: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2826;

    // 0x141ee3dee: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa20378c976def480;

    // 0x141ee3df7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2856;

    // 0x141ee3e05: cmp r13, rax
    *(bytes<0>*)<sym> = 0x449b0c38a80718bb;

    // 0x141ee3e1d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf07e85a17e5ade3a;

    // 0x141ee3e30: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa20378c976def47f;

    // 0x141ee3e42: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x449b0c38a80718bc;

    // 0x141ee3e5a: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2937;

    // 0x141ee3eba: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3061;

    // 0x141ee3ee4: mov ecx, ebx
    *(bytes<0>*)<sym> = t123;

    // 0x141ee3ee9: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2906;

    // 0x141ee3efd: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x46;
    *(uint8_t*)0x7fff001fee0e = 0x75;
    *(uint8_t*)0x7fff001fee0d = 0x8b;
    *(uint8_t*)0x7fff001fee0c = 0x48;
    *(uint64_t*)0x7fff001fee08 = v3154;

    // 0x141ee3f21: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v3194;

    // 0x141ee3f4f: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x36;
    *(uint8_t*)0x7fff001fedfe = 0x1e;
    *(uint8_t*)0x7fff001fedfd = 0xe6;
    *(uint8_t*)0x7fff001fedfc = 0x24;
    *(uint64_t*)0x7fff001fedf8 = v3254;

    // 0x141ee3fbe: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3192;

    // 0x141ee3fcf: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0xfa;
    *(uint8_t*)0x7fff001fee06 = 0x9c;
    *(uint8_t*)0x7fff001fee05 = 0x29;
    *(uint8_t*)0x7fff001fee04 = 0xf9;
    *(uint64_t*)0x7fff001fee00 = v3411;

    // 0x141ee3fed: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0xcb;
    *(uint8_t*)0x7fff001fed7e = 0xdc;
    *(uint8_t*)0x7fff001fed7d = 0xbb;
    *(uint8_t*)0x7fff001fed7c = 0xf0;
    *(uint8_t*)0x7fff001fed7b = 0x28;
    *(uint8_t*)0x7fff001fed7a = 0x5;
    *(uint8_t*)0x7fff001fed79 = 0x56;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x141ee400e: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3479;

    // 0x141ee4047: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3543;

    // 0x141ee40a4: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t124;
    *(uint8_t*)0x7fff001feda6 = t125;
    *(uint8_t*)0x7fff001feda5 = t126;
    *(uint8_t*)0x7fff001feda4 = t127;
    *(uint8_t*)0x7fff001feda3 = t128;
    *(uint8_t*)0x7fff001feda2 = t129;
    *(uint8_t*)0x7fff001feda1 = t130;
    *(uint64_t*)0x7fff001feda0 = v3657;

    // 0x141ee40b5: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t131;
    *(uint8_t*)0x7fff001fecce = t132;
    *(uint8_t*)0x7fff001feccd = t133;
    *(uint8_t*)0x7fff001feccc = t134;
    *(uint8_t*)0x7fff001feccb = t135;
    *(uint8_t*)0x7fff001fecca = t136;
    *(uint8_t*)0x7fff001fecc9 = t137;
    *(uint64_t*)0x7fff001fecc8 = v3676;

    // 0x141ee40cd: mov dword ptr [rbp - 0x68], r9d
    *(uint32_t*)0x7fff001fedc8 = 0x4;

    // 0x141ee40d9: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee4115: cmp qword ptr [rbp - 0x20], rdi
    *(bytes<0>*)<sym> = v3543;

    // 0x141ee411c: cmp r11, rdi
    *(bytes<0>*)<sym> = v3585;

    // 0x141ee413f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee4156: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3938;

    // 0x141ee4192: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4006;

    // 0x141ee4270: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x78;
    *(uint8_t*)0x7fff001fecd6 = 0x76;
    *(uint8_t*)0x7fff001fecd5 = 0xd0;
    *(uint8_t*)0x7fff001fecd4 = 0xd3;
    *(uint8_t*)0x7fff001fecd3 = 0x5b;
    *(uint8_t*)0x7fff001fecd2 = 0x67;
    *(uint8_t*)0x7fff001fecd1 = 0xaf;
    *(uint64_t*)0x7fff001fecd0 = v4265;

    // 0x141ee42c7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2a0ec0f8cb0ed8;

    // 0x141ee42ca: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v3684;

    // 0x141ee42d4: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x89;
    *(uint8_t*)0x7fff001fed2e = 0xa;
    *(uint8_t*)0x7fff001fed2d = 0xec;
    *(uint8_t*)0x7fff001fed2c = 0x7;
    *(uint8_t*)0x7fff001fed2b = 0x61;
    *(uint8_t*)0x7fff001fed2a = 0xd2;
    *(uint8_t*)0x7fff001fed29 = 0x71;
    *(uint64_t*)0x7fff001fed28 = v4395;

    // 0x141ee42df: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t138;
    *(uint8_t*)0x7fff001fedde = t139;
    *(uint8_t*)0x7fff001feddd = t140;
    *(uint8_t*)0x7fff001feddc = t141;
    *(uint8_t*)0x7fff001feddb = t142;
    *(uint8_t*)0x7fff001fedda = t143;
    *(uint8_t*)0x7fff001fedd9 = t144;
    *(uint64_t*)0x7fff001fedd8 = v4408;

    // 0x141ee42ea: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t145;
    *(uint8_t*)0x7fff001fecf6 = t146;
    *(uint8_t*)0x7fff001fecf5 = t147;
    *(uint8_t*)0x7fff001fecf4 = t148;
    *(uint8_t*)0x7fff001fecf3 = t149;
    *(uint8_t*)0x7fff001fecf2 = t150;
    *(uint8_t*)0x7fff001fecf1 = t151;
    *(uint64_t*)0x7fff001fecf0 = v4421;

    // 0x141ee42f8: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4434;

    // 0x141ee4303: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4447;

    // 0x141ee430e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t152;
    *(uint8_t*)0x7fff001fedae = t153;
    *(uint8_t*)0x7fff001fedad = t154;
    *(uint8_t*)0x7fff001fedac = t155;
    *(uint8_t*)0x7fff001fedab = t156;
    *(uint8_t*)0x7fff001fedaa = t157;
    *(uint8_t*)0x7fff001feda9 = t158;
    *(uint64_t*)0x7fff001feda8 = v4460;

    // 0x141ee431c: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t159;
    *(uint8_t*)0x7fff001fece6 = t160;
    *(uint8_t*)0x7fff001fece5 = t161;
    *(uint8_t*)0x7fff001fece4 = t162;
    *(uint8_t*)0x7fff001fece3 = t163;
    *(uint8_t*)0x7fff001fece2 = t164;
    *(uint8_t*)0x7fff001fece1 = t165;
    *(uint64_t*)0x7fff001fece0 = v4473;

    // 0x141ee432a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t166;
    *(uint8_t*)0x7fff001fee16 = t167;
    *(uint8_t*)0x7fff001fee15 = t168;
    *(uint8_t*)0x7fff001fee14 = t169;
    *(uint8_t*)0x7fff001fee13 = t170;
    *(uint8_t*)0x7fff001fee12 = t171;
    *(uint8_t*)0x7fff001fee11 = t172;
    *(uint64_t*)0x7fff001fee10 = v4486;

    // 0x141ee4335: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t173;
    *(uint8_t*)0x7fff001fecde = t174;
    *(uint8_t*)0x7fff001fecdd = t175;
    *(uint8_t*)0x7fff001fecdc = t176;
    *(uint8_t*)0x7fff001fecdb = t177;
    *(uint8_t*)0x7fff001fecda = t178;
    *(uint8_t*)0x7fff001fecd9 = t179;
    *(uint64_t*)0x7fff001fecd8 = v4499;

    // 0x141ee4343: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t180;
    *(uint8_t*)0x7fff001fed36 = t181;
    *(uint8_t*)0x7fff001fed35 = t182;
    *(uint8_t*)0x7fff001fed34 = t183;
    *(uint8_t*)0x7fff001fed33 = t184;
    *(uint8_t*)0x7fff001fed32 = t185;
    *(uint8_t*)0x7fff001fed31 = t186;
    *(uint64_t*)0x7fff001fed30 = v4512;

    // 0x141ee4389: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4575;

    // 0x141ee4433: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4765;

    // 0x141ee4480: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x56c2b1806617f861;

    // 0x141ee4491: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4872;

    // 0x141ee4557: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5113;

    // 0x141ee4571: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x2d9bc2775a1c56a5;

    // 0x141ee4577: mov dword ptr [rbp - 0xcc], ebx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x141ee45b8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xef250e795f854827;

    // 0x141ee45c1: mov dword ptr [rbp - 0xd0], edx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141ee4600: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc32efa47be27ccf2;

    // 0x141ee460b: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x141ee4649: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5388;

    // 0x141ee4657: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x68;
    *(uint8_t*)0x7fff001fecee = 0x66;
    *(uint8_t*)0x7fff001feced = 0x61;
    *(uint8_t*)0x7fff001fecec = 0xd0;
    *(uint8_t*)0x7fff001feceb = 0xec;
    *(uint8_t*)0x7fff001fecea = 0x3d;
    *(uint8_t*)0x7fff001fece9 = 0x48;
    *(uint64_t*)0x7fff001fece8 = v5419;

    // 0x141ee4667: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v5111;

    // 0x141ee46e6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6d643e7278e83dde;

    // 0x141ee46ec: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x141ee46f5: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141ee4705: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v4031;

    // 0x141ee4735: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x65f28542770ed411;

    // 0x141ee4738: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141ee4740: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141ee477b: mov qword ptr [rcx + r12], r13
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v5756;

    // 0x141ee4798: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc3e171173a8f0e89;

    // 0x141ee479e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5811;

    // 0x141ee47e4: mov dword ptr [rcx + r12], edx
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x4;
    *(uint32_t*)0x7fff001ff028 = 0x4;

    // 0x141ee4840: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5983;

    // 0x141ee4858: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee4862: mov dword ptr [rbp - 0x38], r9d
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x141ee48a7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee48ad: mov dword ptr [rbp - 0x28], edx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x141ee48e7: mov qword ptr [rcx + r12], rbx
    *(uint8_t*)0x7fff001ff00f = 0x1b;
    *(uint8_t*)0x7fff001ff00e = 0x9b;
    *(uint8_t*)0x7fff001ff00d = 0xbc;
    *(uint8_t*)0x7fff001ff00c = 0x42;
    *(uint8_t*)0x7fff001ff00b = 0x7;
    *(uint8_t*)0x7fff001ff00a = 0xc4;
    *(uint8_t*)0x7fff001ff009 = 0xcf;
    *(uint64_t*)0x7fff001ff008 = v6172;

    // 0x141ee48ff: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ee490a: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x141ee4924: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5832;

    // 0x141ee4950: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0xc;
    *(uint8_t*)0x7fff001fedce = 0x9c;
    *(uint8_t*)0x7fff001fedcd = 0xde;
    *(uint8_t*)0x7fff001fedcc = 0x3d;
    *(uint8_t*)0x7fff001fedcb = 0xf;
    *(uint8_t*)0x7fff001fedca = 0x29;
    *(uint8_t*)0x7fff001fedc9 = 0xd4;
    *(uint64_t*)0x7fff001fedc8 = v6306;

    // 0x141ee498f: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x48;
    *(uint8_t*)0x7fff001fedd6 = 0x5;
    *(uint8_t*)0x7fff001fedd5 = 0x2d;
    *(uint8_t*)0x7fff001fedd4 = 0xbf;
    *(uint8_t*)0x7fff001fedd3 = 0xb3;
    *(uint8_t*)0x7fff001fedd2 = 0x76;
    *(uint8_t*)0x7fff001fedd1 = 0xad;
    *(uint64_t*)0x7fff001fedd0 = v6398;

    // 0x141ee49e0: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6454;

    // 0x141ee4a61: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6649;

    // 0x141ee4a72: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0x48;
    *(uint8_t*)0x7fff001fee46 = 0x5;
    *(uint8_t*)0x7fff001fee45 = 0x2d;
    *(uint8_t*)0x7fff001fee44 = 0xbf;
    *(uint8_t*)0x7fff001fee43 = 0xb3;
    *(uint8_t*)0x7fff001fee42 = 0x76;
    *(uint8_t*)0x7fff001fee41 = 0xad;
    *(uint64_t*)0x7fff001fee40 = v6398;

    // 0x141ee4a76: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6671;

    // 0x141ee4aa2: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x3f;
    *(uint8_t*)0x7fff001fedde = 0xae;
    *(uint8_t*)0x7fff001feddd = 0xe9;
    *(uint8_t*)0x7fff001feddc = 0x4a;
    *(uint8_t*)0x7fff001feddb = 0x8e;
    *(uint8_t*)0x7fff001fedda = 0xf6;
    *(uint8_t*)0x7fff001fedd9 = 0x3b;
    *(uint64_t*)0x7fff001fedd8 = v6718;

    // 0x141ee4ab2: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6764;

    // 0x141ee4ad4: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf1;
    *(uint64_t*)0x7fff001feda0 = v6798;

    // 0x141ee4ade: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf1;
    *(uint64_t*)0x7fff001fee70 = v6817;

    // 0x141ee4b42: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6240;

    // 0x141ee4b4c: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6920;

    // 0x141ee4b57: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6942;

    // 0x141ee4bcb: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x7f;
    *(uint8_t*)0x7fff001feecc = 0xff;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x1f;
    *(uint8_t*)0x7fff001feec9 = 0xf0;
    *(uint64_t*)0x7fff001feec8 = v7087;

    // 0x141ee4c54: mov qword ptr [r12 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7238;

    // 0x141ee4c5c: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7248;

    // 0x141ee4cbd: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t187;
    *(uint8_t*)0x7fff001fef2e = t188;
    *(uint8_t*)0x7fff001fef2d = t189;
    *(uint8_t*)0x7fff001fef2c = t190;
    *(uint8_t*)0x7fff001fef2b = t191;
    *(uint8_t*)0x7fff001fef2a = t192;
    *(uint8_t*)0x7fff001fef29 = t193;
    *(uint64_t*)0x7fff001fef28 = v7359;

    // 0x141ee4ce8: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xc9;
    *(uint8_t*)0x7fff001fed86 = 0x53;
    *(uint8_t*)0x7fff001fed85 = 0x2a;
    *(uint8_t*)0x7fff001fed84 = 0x93;
    *(uint8_t*)0x7fff001fed83 = 0x35;
    *(uint8_t*)0x7fff001fed82 = 0x61;
    *(uint8_t*)0x7fff001fed81 = 0xc6;
    *(uint64_t*)0x7fff001fed80 = v7390;

    // 0x141ee4cfc: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xc9;
    *(uint8_t*)0x7fff001fed9e = 0xea;
    *(uint8_t*)0x7fff001fed9d = 0x6f;
    *(uint8_t*)0x7fff001fed9c = 0x70;
    *(uint8_t*)0x7fff001fed9b = 0x6a;
    *(uint8_t*)0x7fff001fed9a = 0x2d;
    *(uint8_t*)0x7fff001fed99 = 0xa4;
    *(uint64_t*)0x7fff001fed98 = v7410;

    // 0x141ee4d19: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t194;
    *(uint8_t*)0x7fff001fedae = t195;
    *(uint8_t*)0x7fff001fedad = t196;
    *(uint8_t*)0x7fff001fedac = t197;
    *(uint8_t*)0x7fff001fedab = t198;
    *(uint8_t*)0x7fff001fedaa = t199;
    *(uint8_t*)0x7fff001feda9 = t200;
    *(uint64_t*)0x7fff001feda8 = v7437;

    // 0x141ee4d2f: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t201;
    *(uint8_t*)0x7fff001fee16 = t202;
    *(uint8_t*)0x7fff001fee15 = t203;
    *(uint8_t*)0x7fff001fee14 = t204;
    *(uint8_t*)0x7fff001fee13 = t205;
    *(uint8_t*)0x7fff001fee12 = t206;
    *(uint8_t*)0x7fff001fee11 = t207;
    *(uint64_t*)0x7fff001fee10 = v7460;

    // 0x141ee4db9: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x97;
    *(uint8_t*)0x7fff001fedf6 = 0xe5;
    *(uint8_t*)0x7fff001fedf5 = 0x9c;
    *(uint8_t*)0x7fff001fedf4 = 0xc1;
    *(uint8_t*)0x7fff001fedf3 = 0x88;
    *(uint8_t*)0x7fff001fedf2 = 0xc1;
    *(uint8_t*)0x7fff001fedf1 = 0x66;
    *(uint64_t*)0x7fff001fedf0 = v7593;

    // 0x141ee4dd8: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7628;

    // 0x141ee4df3: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xbb;
    *(uint8_t*)0x7fff001fedb6 = 0xeb;
    *(uint8_t*)0x7fff001fedb5 = 0x94;
    *(uint8_t*)0x7fff001fedb4 = 0x13;
    *(uint8_t*)0x7fff001fedb3 = 0xb8;
    *(uint8_t*)0x7fff001fedb2 = 0x8d;
    *(uint8_t*)0x7fff001fedb1 = 0xe2;
    *(uint64_t*)0x7fff001fedb0 = v7661;

    // 0x141ee4e0f: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7696;

    // 0x141ee4e2f: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x1b;
    *(uint8_t*)0x7fff001fef36 = 0x9b;
    *(uint8_t*)0x7fff001fef35 = 0xbc;
    *(uint8_t*)0x7fff001fef34 = 0x42;
    *(uint8_t*)0x7fff001fef33 = 0x7;
    *(uint8_t*)0x7fff001fef32 = 0xc4;
    *(uint8_t*)0x7fff001fef31 = 0xcf;
    *(uint64_t*)0x7fff001fef30 = v7744;

    // 0x141ee4e77: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t208;
    *(uint8_t*)0x7fff001fef3e = t209;
    *(uint8_t*)0x7fff001fef3d = t210;
    *(uint8_t*)0x7fff001fef3c = t211;
    *(uint8_t*)0x7fff001fef3b = t212;
    *(uint8_t*)0x7fff001fef3a = t213;
    *(uint8_t*)0x7fff001fef39 = t214;
    *(uint64_t*)0x7fff001fef38 = v7808;

    // 0x141ee4ec6: mov qword ptr [r12 + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t215;
    *(uint8_t*)0x7fff001fef46 = t216;
    *(uint8_t*)0x7fff001fef45 = t217;
    *(uint8_t*)0x7fff001fef44 = t218;
    *(uint8_t*)0x7fff001fef43 = t219;
    *(uint8_t*)0x7fff001fef42 = t220;
    *(uint8_t*)0x7fff001fef41 = t221;
    *(uint64_t*)0x7fff001fef40 = v7903;

    // 0x141ee4ee6: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t222;
    *(uint8_t*)0x7fff001fef66 = t223;
    *(uint8_t*)0x7fff001fef65 = t224;
    *(uint8_t*)0x7fff001fef64 = t225;
    *(uint8_t*)0x7fff001fef63 = t226;
    *(uint8_t*)0x7fff001fef62 = t227;
    *(uint8_t*)0x7fff001fef61 = t228;
    *(uint64_t*)0x7fff001fef60 = v7938;

    // 0x141ee4f08: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x7f;
    *(uint8_t*)0x7fff001fef9c = 0xff;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x1f;
    *(uint8_t*)0x7fff001fef99 = 0xf1;
    *(uint64_t*)0x7fff001fef98 = v7971;

    // 0x141ee4f3b: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t229;
    *(uint8_t*)0x7fff001fefb6 = t230;
    *(uint8_t*)0x7fff001fefb5 = t231;
    *(uint8_t*)0x7fff001fefb4 = t232;
    *(uint8_t*)0x7fff001fefb3 = t233;
    *(uint8_t*)0x7fff001fefb2 = t234;
    *(uint8_t*)0x7fff001fefb1 = t235;
    *(uint64_t*)0x7fff001fefb0 = v8051;

    // 0x141ee4ffa: mov dword ptr [r12 + 0x198], r13d
    *(uint8_t*)0x7fff001fefdb = 0xeb;
    *(uint8_t*)0x7fff001fefda = 0xeb;
    *(uint8_t*)0x7fff001fefd9 = 0x51;
    *(uint32_t*)0x7fff001fefd8 = 0xebeb514f;

    // 0x141ee502f: mov dword ptr [r12 + 0x19c], r8d
    *(uint8_t*)0x7fff001fefdf = 0xc3;
    *(uint8_t*)0x7fff001fefde = 0x91;
    *(uint8_t*)0x7fff001fefdd = 0x37;
    *(uint8_t*)0x7fff001fefdc = 0x2b;
    *(uint32_t*)0x7fff001fefdc = 0xc391372b;

    // 0x141ee5044: mov dword ptr [r12 + 0x1a0], 0x98335a5c
    *(uint8_t*)0x7fff001fefe3 = 0x98;
    *(uint8_t*)0x7fff001fefe2 = 0x33;
    *(uint8_t*)0x7fff001fefe1 = 0x5a;
    *(uint8_t*)0x7fff001fefe0 = 0x5c;
    *(uint32_t*)0x7fff001fefe0 = 0x98335a5c;

    // 0x141ee5050: mov qword ptr [r12 + 0x1a4], rdx
    *(uint8_t*)0x7fff001fefeb = 0x43;
    *(uint8_t*)0x7fff001fefea = 0xcf;
    *(uint8_t*)0x7fff001fefe9 = 0xec;
    *(uint8_t*)0x7fff001fefe8 = 0x31;
    *(uint8_t*)0x7fff001fefe7 = 0x33;
    *(uint8_t*)0x7fff001fefe6 = 0xe4;
    *(uint8_t*)0x7fff001fefe5 = 0xc2;
    *(uint64_t*)0x7fff001fefe4 = v8386;

    // 0x1403a9765: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x97;
    *(uint64_t*)0x7fff001fee38 = 0x1403a976a;

    // 0x1403a9772: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x97;
    *(uint64_t*)0x7fff001feff8 = 0x1403a9776;

    // 0x1b9bbc4207c4e5a6: add byte ptr [rax], al
    *(uint8_t*)0x1b9bbc4207c4cfa6 = 0xa6;
```
