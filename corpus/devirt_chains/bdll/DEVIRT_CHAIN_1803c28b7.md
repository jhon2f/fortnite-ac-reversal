# Devirtualized pseudocode — chain bdll_1803c28b7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c28b7` |
| seed | `0xa6dd8612ae169ac7` |
| insns_emulated | `4000` |
| expected_insns | `920` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1794` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 879 |
| raw mem_writes | 7034 |
| stmts after lifting | 7913 |
| constant-only writes before fold | 7271 |
| constant-only writes after fold  | 7271 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 6703 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xea2ae7d75f2df867
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1796
```

## CSE common sub-expressions

```
    t1 = (v5197 + v3394)
    t2 = (v5227 - v5223)
    t3 = (v5243 + v5253)
    t4 = -(v6150)
    t5 = (v6150 + v6168)
    t6 = -(v6172)
    t7 = (v6288 - v6180)
    t8 = (v6180 + v6284)
    t9 = (v6168 + v6284)
   t10 = (v6290 - v6284)
   t11 = -(v6300)
   t12 = (v6298 + v6328)
   t13 = (v6308 - v6328)
   t14 = (v6316 - v6328)
   t15 = (v6332 + v6360)
   t16 = (v6348 - v6360)
   t17 = (v6340 - v6360)
   t18 = (v6412 + v6394)
   t19 = (v6459 - v6451)
   t20 = -(v6451)
   t21 = (v6488 - v6471)
   t22 = (v6471 + v6506)
   t23 = (v6461 - v6510)
   t24 = (v6510 + v6496)
   t25 = (v6530 - v6496)
   t26 = (v6532 - v6471)
   t27 = (v6540 - v6506)
   t28 = (v6576 + v6560)
   t29 = (v6678 - v6661)
   t30 = (v6696 - v6661)
   t31 = (v6688 - v6706)
   t32 = (v6722 - v6661)
   t33 = (v6724 - v6706)
   t34 = (v6734 - v6718)
   t35 = (v6766 - v6732)
   t36 = (v6773 - v6706)
   t37 = (v6781 - v6750)
   t38 = (v6789 - v6758)
   t39 = (v6805 + v6797)
   t40 = (v6706 + v6732)
   t41 = (v6815 + v6750)
   t42 = (v6754 - v6758)
   t43 = (v6823 + v6758)
   t44 = (v6831 - v6851)
   t45 = (v6807 - v6851)
   t46 = (v6839 + v6851)
   t47 = (v6893 + v6903)
   t48 = -(v7025)
   t49 = (v7050 - v7044)
   t50 = (v7068 + v7044)
   t51 = (v7025 + v7072)
   t52 = -(v7072)
   t53 = (v7105 + v7080)
   t54 = extract<63:56>(v2059)
   t55 = extract<55:48>(v2059)
   t56 = extract<47:40>(v2059)
   t57 = extract<39:32>(v2059)
   t58 = extract<31:24>(v2059)
   t59 = extract<23:16>(v2059)
   t60 = extract<15:8>(v2059)
   t61 = extract<63:56>(v2050)
   t62 = extract<55:48>(v2050)
   t63 = extract<47:40>(v2050)
   t64 = extract<39:32>(v2050)
   t65 = extract<31:24>(v2050)
   t66 = extract<23:16>(v2050)
   t67 = extract<15:8>(v2050)
   t68 = extract<63:56>(v2056)
   t69 = extract<55:48>(v2056)
   t70 = extract<47:40>(v2056)
   t71 = extract<39:32>(v2056)
   t72 = extract<31:24>(v2056)
   t73 = extract<23:16>(v2056)
   t74 = extract<15:8>(v2056)
   t75 = extract<63:56>(v2048)
   t76 = extract<55:48>(v2048)
   t77 = extract<47:40>(v2048)
   t78 = extract<39:32>(v2048)
   t79 = extract<31:24>(v2048)
   t80 = extract<23:16>(v2048)
   t81 = extract<15:8>(v2048)
   t82 = extract<63:56>(v2049)
   t83 = extract<55:48>(v2049)
   t84 = extract<47:40>(v2049)
   t85 = extract<39:32>(v2049)
   t86 = extract<31:24>(v2049)
   t87 = extract<23:16>(v2049)
   t88 = extract<15:8>(v2049)
   t89 = extract<63:56>(v2055)
   t90 = extract<55:48>(v2055)
   t91 = extract<47:40>(v2055)
   t92 = extract<39:32>(v2055)
   t93 = extract<31:24>(v2055)
   t94 = extract<23:16>(v2055)
   t95 = extract<15:8>(v2055)
   t96 = extract<63:56>(v2054)
   t97 = extract<55:48>(v2054)
   t98 = extract<47:40>(v2054)
   t99 = extract<39:32>(v2054)
  t100 = extract<31:24>(v2054)
  t101 = extract<23:16>(v2054)
  t102 = extract<15:8>(v2054)
  t103 = extract<63:56>(v2051)
  t104 = extract<55:48>(v2051)
  t105 = extract<47:40>(v2051)
  t106 = extract<39:32>(v2051)
  t107 = extract<31:24>(v2051)
  t108 = extract<23:16>(v2051)
  t109 = extract<15:8>(v2051)
  t110 = extract<63:56>(v2247)
  t111 = extract<55:48>(v2247)
  t112 = extract<47:40>(v2247)
  t113 = extract<39:32>(v2247)
  t114 = extract<31:24>(v2247)
  t115 = extract<23:16>(v2247)
  t116 = extract<15:8>(v2247)
  t117 = extract<63:56>(v2058)
  t118 = extract<55:48>(v2058)
  t119 = extract<47:40>(v2058)
  t120 = extract<39:32>(v2058)
  t121 = extract<31:24>(v2058)
  t122 = extract<23:16>(v2058)
  t123 = extract<15:8>(v2058)
  t124 = extract<63:56>(v2053)
  t125 = extract<55:48>(v2053)
  t126 = extract<47:40>(v2053)
  t127 = extract<39:32>(v2053)
  t128 = extract<31:24>(v2053)
  t129 = extract<23:16>(v2053)
  t130 = extract<15:8>(v2053)
  t131 = extract<63:56>(v2057)
  t132 = extract<55:48>(v2057)
  t133 = extract<47:40>(v2057)
  t134 = extract<39:32>(v2057)
  t135 = extract<31:24>(v2057)
  t136 = extract<23:16>(v2057)
  t137 = extract<15:8>(v2057)
  t138 = extract<63:56>(v3291)
  t139 = extract<55:48>(v3291)
  t140 = extract<47:40>(v3291)
  t141 = extract<39:32>(v3291)
  t142 = extract<31:24>(v3291)
  t143 = extract<23:16>(v3291)
  t144 = extract<15:8>(v3291)
  t145 = extract<63:56>(v3316)
  t146 = extract<55:48>(v3316)
  t147 = extract<47:40>(v3316)
  t148 = extract<39:32>(v3316)
  t149 = extract<31:24>(v3316)
  t150 = extract<23:16>(v3316)
  t151 = extract<15:8>(v3316)
  t152 = extract<63:56>(v3342)
  t153 = extract<55:48>(v3342)
  t154 = extract<47:40>(v3342)
  t155 = extract<39:32>(v3342)
  t156 = extract<31:24>(v3342)
  t157 = extract<23:16>(v3342)
  t158 = extract<15:8>(v3342)
  t159 = extract<63:56>(v3355)
  t160 = extract<55:48>(v3355)
  t161 = extract<47:40>(v3355)
  t162 = extract<39:32>(v3355)
  t163 = extract<31:24>(v3355)
  t164 = extract<23:16>(v3355)
  t165 = extract<15:8>(v3355)
  t166 = extract<63:56>(v3368)
  t167 = extract<55:48>(v3368)
  t168 = extract<47:40>(v3368)
  t169 = extract<39:32>(v3368)
  t170 = extract<31:24>(v3368)
  t171 = extract<23:16>(v3368)
  t172 = extract<15:8>(v3368)
  t173 = extract<63:56>(v3381)
  t174 = extract<55:48>(v3381)
  t175 = extract<47:40>(v3381)
  t176 = extract<39:32>(v3381)
  t177 = extract<31:24>(v3381)
  t178 = extract<23:16>(v3381)
  t179 = extract<15:8>(v3381)
  t180 = extract<63:56>(v3394)
  t181 = extract<55:48>(v3394)
  t182 = extract<47:40>(v3394)
  t183 = extract<39:32>(v3394)
  t184 = extract<31:24>(v3394)
  t185 = extract<23:16>(v3394)
  t186 = extract<15:8>(v3394)
  t187 = extract<63:56>(v3407)
  t188 = extract<55:48>(v3407)
  t189 = extract<47:40>(v3407)
  t190 = extract<39:32>(v3407)
  t191 = extract<31:24>(v3407)
  t192 = extract<23:16>(v3407)
  t193 = extract<15:8>(v3407)
  t194 = extract<63:56>(v5960)
  t195 = extract<55:48>(v5960)
  t196 = extract<47:40>(v5960)
  t197 = extract<39:32>(v5960)
  t198 = extract<31:24>(v5960)
  t199 = extract<23:16>(v5960)
  t200 = extract<15:8>(v5960)
  t201 = extract<63:56>(v6030)
  t202 = extract<55:48>(v6030)
  t203 = extract<47:40>(v6030)
  t204 = extract<39:32>(v6030)
  t205 = extract<31:24>(v6030)
  t206 = extract<23:16>(v6030)
  t207 = extract<15:8>(v6030)
  t208 = extract<63:56>(v6416)
  t209 = extract<55:48>(v6416)
  t210 = extract<47:40>(v6416)
  t211 = extract<39:32>(v6416)
  t212 = extract<31:24>(v6416)
  t213 = extract<23:16>(v6416)
  t214 = extract<15:8>(v6416)
  t215 = extract<63:56>(v6580)
  t216 = extract<55:48>(v6580)
  t217 = extract<47:40>(v6580)
  t218 = extract<39:32>(v6580)
  t219 = extract<31:24>(v6580)
  t220 = extract<23:16>(v6580)
  t221 = extract<15:8>(v6580)
  t222 = extract<63:56>(v6907)
  t223 = extract<55:48>(v6907)
  t224 = extract<47:40>(v6907)
  t225 = extract<39:32>(v6907)
  t226 = extract<31:24>(v6907)
  t227 = extract<23:16>(v6907)
  t228 = extract<15:8>(v6907)
  t229 = extract<63:56>(v6978)
  t230 = extract<55:48>(v6978)
  t231 = extract<47:40>(v6978)
  t232 = extract<39:32>(v6978)
  t233 = extract<31:24>(v6978)
  t234 = extract<23:16>(v6978)
  t235 = extract<15:8>(v6978)
  t236 = extract<63:56>(v7109)
  t237 = extract<55:48>(v7109)
  t238 = extract<47:40>(v7109)
  t239 = extract<39:32>(v7109)
  t240 = extract<31:24>(v7109)
  t241 = extract<23:16>(v7109)
  t242 = extract<15:8>(v7109)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812fa08f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815f72e9: mov rbp, rsp
    rbp = v2770;

    // 0x1815f72f3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1815f7302: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1815f733e: mov r8, rcx
    r8 = v2835;

    // 0x1815f7341: mov r11, rcx
    r11 = v2835;

    // 0x1815f7344: xor r8, rdi
    r8 = v2837;

    // 0x1815f734b: mov rcx, r8
    rcx = v2850;

    // 0x1815f7352: mov r9, r8
    r9 = v2850;

    // 0x1815f7370: mov rdi, r11
    rdi = v2841;

    // 0x1815f7373: xor rdi, rsi
    rdi = v2898;

    // 0x1815f737a: mov rcx, rdi
    rcx = v2909;

    // 0x1815f7381: mov r8, rdi
    r8 = v2909;

    // 0x1815f7395: mov rbx, r9
    rbx = v2894;

    // 0x1815f73af: mov r8, r11
    r8 = v2841;

    // 0x1815f73b6: xor r8, rsi
    r8 = v2967;

    // 0x1815f73bd: mov rcx, r8
    rcx = v2989;

    // 0x1815f73c4: mov r9, r8
    r9 = v2989;

    // 0x1815f73eb: or rcx, rdi
    rcx = v2960;

    // 0x1815f73fc: mov r8, r11
    r8 = v2841;

    // 0x1815f73ff: xor r8, rdi
    r8 = v3072;

    // 0x1815f7406: mov rcx, r8
    rcx = v3083;

    // 0x1815f740d: mov r9, r8
    r9 = v3083;

    // 0x1815f7417: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1815f7447: imul rdx, rcx
    rdx = v2879;

    // 0x1815f7455: mov r8, r10
    r8 = v2805;

    // 0x1815f7472: mov rdi, rsi
    rdi = v3212;

    // 0x1815f7499: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1815f74ab: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1815f74b4: imul rsi, rdi
    rsi = v3254;

    // 0x1815f74bb: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1815f74c7: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1815f74d3: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1815f74df: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1815f74ee: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1815f74fd: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1815f750c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1815f7518: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1815f7557: mov rcx, r13
    rcx = v3457;

    // 0x1815f756a: mov rax, r9
    rax = v3422;

    // 0x1815f7575: mov rcx, r9
    rcx = v3422;

    // 0x1815f758c: mov rsi, rcx
    rsi = v3517;

    // 0x1815f759d: sub rcx, r9
    rcx = v3555;

    // 0x1815f75b3: mov r14, r9
    r14 = v3422;

    // 0x1815f75c4: mov r15, r9
    r15 = v3422;

    // 0x1815f75c7: xor r15, r11
    r15 = v3621;

    // 0x1815f75ce: mov rcx, r15
    rcx = v3632;

    // 0x1815f75d5: mov rax, r15
    rax = v3632;

    // 0x1815f75f9: mov r15, r9
    r15 = v3422;

    // 0x1815f75fc: xor r15, r11
    r15 = v3688;

    // 0x1815f7603: mov rcx, r15
    rcx = v3699;

    // 0x1815f760a: mov rdx, r15
    rdx = v3699;

    // 0x1815f7628: mov r10, r9
    r10 = v3422;

    // 0x1815f762b: xor r10, r11
    r10 = v3746;

    // 0x1815f7632: mov rcx, r10
    rcx = v3757;

    // 0x1815f7639: mov r15, r10
    r15 = v3757;

    // 0x1815f7674: mov r11, r9
    r11 = v3422;

    // 0x1815f7677: xor r11, r10
    r11 = v3829;

    // 0x1815f767e: mov rcx, r11
    rcx = v3840;

    // 0x1815f7685: mov r15, r11
    r15 = v3840;

    // 0x1815f76c1: mov rdx, r13
    rdx = v3457;

    // 0x1815f76e5: imul rdi, rax
    rdi = v3477;

    // 0x1815f76ec: imul r10, rax
    r10 = v3944;

    // 0x1815f771d: mov r11, r9
    r11 = v3422;

    // 0x1815f7720: xor r11, r10
    r11 = v4047;

    // 0x1815f7727: mov rcx, r11
    rcx = v4058;

    // 0x1815f772e: mov rax, r11
    rax = v4058;

    // 0x1815f7735: shr rax, cl
    rax = v4073;

    // 0x1815f7756: mov r11, r9
    r11 = v3422;

    // 0x1815f7759: xor r11, r10
    r11 = v4108;

    // 0x1815f7760: mov rcx, r11
    rcx = v4119;

    // 0x1815f7767: mov r13, r11
    r13 = v4119;

    // 0x1815f7785: mov r11, r9
    r11 = v3422;

    // 0x1815f7788: xor r11, r10
    r11 = v4166;

    // 0x1815f778f: mov rcx, r11
    rcx = v4177;

    // 0x1815f7796: mov r12, r11
    r12 = v4177;

    // 0x1815f77d1: mov r11, r9
    r11 = v3422;

    // 0x1815f77d4: xor r11, r10
    r11 = v4249;

    // 0x1815f77db: mov rcx, r11
    rcx = v4260;

    // 0x1815f77e2: mov r12, r11
    r12 = v4260;

    // 0x1815f780f: mov rcx, r9
    rcx = v3422;

    // 0x1815f7812: mov r13, r9
    r13 = v3422;

    // 0x1815f7819: mov rax, r9
    rax = v3422;

    // 0x1815f7823: mov r8, r9
    r8 = v3422;

    // 0x1815f78ab: imul rsi, rax
    rsi = v4089;

    // 0x1815f78bf: sub rdx, r15
    rdx = v4604;

    // 0x1815f78c9: add rdi, r15
    rdi = v4628;

    // 0x1815f78d1: add rdi, rax
    rdi = v4636;

    // 0x1815f78f0: mov r14, r10
    r14 = v4658;

    // 0x1815f7901: lea rdx, [r10 + rcx]
    rdx = v4678;

    // 0x1815f7929: mov rdi, r9
    rdi = v3422;

    // 0x1815f792c: sub rcx, r9
    rcx = v4738;

    // 0x1815f7950: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3487;

    // 0x1815f7979: mov r12, r9
    r12 = v3422;

    // 0x1815f797c: xor r12, rdx
    r12 = v4869;

    // 0x1815f7983: mov rcx, r12
    rcx = v4880;

    // 0x1815f798a: mov r11, r12
    r11 = v4880;

    // 0x1815f79a8: mov r12, r9
    r12 = v3422;

    // 0x1815f79ab: xor r12, rdx
    r12 = v4927;

    // 0x1815f79b2: mov rcx, r12
    rcx = v4938;

    // 0x1815f79b9: mov rbx, r12
    rbx = v4938;

    // 0x1815f79e4: mov r13, r9
    r13 = v3422;

    // 0x1815f79e7: xor r13, r12
    r13 = v4994;

    // 0x1815f79ee: mov rcx, r13
    rcx = v5005;

    // 0x1815f79f5: mov r11, r13
    r11 = v5005;

    // 0x1815f7a13: xor r9, r12
    r9 = v5052;

    // 0x1815f7a1a: mov rcx, r9
    rcx = v5061;

    // 0x1815f7a21: mov r13, r9
    r13 = v5061;

    // 0x1815f7a65: mov r9, qword ptr [rbp - 0x68]
    r9 = v3975;

    // 0x1815f7a8e: mov r8, qword ptr [rbp - 0x28]
    r8 = v3157;

    // 0x1815f7a92: imul r14, r8
    r14 = v5213;

    // 0x1815f7a96: add rdx, qword ptr [rbp - 0x80]
    rdx = t1;

    // 0x1815f7a9a: sub rdx, r14
    rdx = t2;

    // 0x1815f7aa0: mov r11, qword ptr [rbp - 0x20]
    r11 = v3212;

    // 0x1815f7aa4: imul rdx, r11
    rdx = v5235;

    // 0x1815f7aa8: add r14, rdx
    r14 = t3;

    // 0x1815f7ab5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2841;

    // 0x1815f7ab9: xor rdx, rax
    rdx = v5265;

    // 0x1815f7ac0: mov rcx, rdx
    rcx = v5276;

    // 0x1815f7ac7: mov rsi, rdx
    rsi = v5276;

    // 0x1815f7ae9: mov rcx, rsi
    rcx = v5316;

    // 0x1815f7af0: imul rax, r8
    rax = v5325;

    // 0x1815f7b0e: imul rsi, rcx
    rsi = v5360;

    // 0x1815f7b1c: mov rbx, rdi
    rbx = v4740;

    // 0x1815f7b1f: mov r9, rdi
    r9 = v4740;

    // 0x1815f7b22: xor r9, rdx
    r9 = v5392;

    // 0x1815f7b29: mov rcx, r9
    rcx = v5405;

    // 0x1815f7b30: mov r12, r9
    r12 = v5405;

    // 0x1815f7b4e: mov rdx, rdi
    rdx = v4740;

    // 0x1815f7b51: xor rdx, rax
    rdx = v5453;

    // 0x1815f7b58: mov rcx, rdx
    rcx = v5464;

    // 0x1815f7b5f: mov r9, rdx
    r9 = v5464;

    // 0x1815f7b8a: mov r9, rdi
    r9 = v4740;

    // 0x1815f7b8d: xor r9, rax
    r9 = v5520;

    // 0x1815f7b94: mov rcx, r9
    rcx = v5531;

    // 0x1815f7b9b: mov r13, r9
    r13 = v5531;

    // 0x1815f7be1: mov rdi, r13
    rdi = v5618;

    // 0x1815f7be4: imul rdi, rax
    rdi = v5639;

    // 0x1815f7bf8: mov r8, rbx
    r8 = v5394;

    // 0x1815f7bff: xor r8, r9
    r8 = v5654;

    // 0x1815f7c06: mov rcx, r8
    rcx = v5676;

    // 0x1815f7c0d: mov r15, r8
    r15 = v5676;

    // 0x1815f7c1e: mov r9, r11
    r9 = v5251;

    // 0x1815f7c47: mov r11, rax
    r11 = v5753;

    // 0x1815f7c54: xor rbx, r8
    rbx = v5757;

    // 0x1815f7c5b: mov rcx, rbx
    rcx = v5766;

    // 0x1815f7c62: mov r15, rbx
    r15 = v5766;

    // 0x1815f7c8f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4577;

    // 0x1815f7cab: sub r13, rax
    r13 = v5857;

    // 0x1815f7cae: add rsi, rax
    rsi = v5873;

    // 0x1815f7cc9: add rax, r13
    rax = v5914;

    // 0x1815f7cd0: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3291;

    // 0x1815f7cd4: sub rsi, r10
    rsi = v5958;

    // 0x1815f7cdb: mov rdi, r11
    rdi = v5797;

    // 0x1815f7cde: mov r11, qword ptr [rbp - 0x30]
    r11 = v5626;

    // 0x1815f7ce2: or rdi, r11
    rdi = v5981;

    // 0x1815f7cef: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3157;

    // 0x1815f7cf3: mov r13, rbx
    r13 = v6008;

    // 0x1815f7cfa: or r13, rdi
    r13 = v6012;

    // 0x1815f7cfd: imul r13, rsi
    r13 = v5960;

    // 0x1815f7d01: add r13, r10
    r13 = v6026;

    // 0x1815f7d0c: mov rcx, rdi
    rcx = v6038;

    // 0x1815f7d0f: or rcx, rdx
    rcx = v6040;

    // 0x1815f7d15: add rcx, rdi
    rcx = v6051;

    // 0x1815f7d1f: lea r8, [rdi + rdx]
    r8 = v6040;

    // 0x1815f7d30: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x1815f7d55: mov rax, qword ptr [rbp - 0xb0]
    rax = v3316;

    // 0x1815f7d5c: sub rcx, rax
    rcx = t4;

    // 0x1815f7d5f: add rcx, r15
    rcx = v6152;

    // 0x1815f7d62: imul rcx, rbx
    rcx = v6160;

    // 0x1815f7d66: add rax, rcx
    rax = t5;

    // 0x1815f7d69: mov r15, rax
    r15 = v6172;

    // 0x1815f7d6f: mov r8, rdi
    r8 = v6182;

    // 0x1815f7d72: or r8, rdx
    r8 = v6040;

    // 0x1815f7d78: lea r13, [rdi + r8]
    r13 = v6193;

    // 0x1815f7d83: add rdi, rdx
    rdi = v6040;

    // 0x1815f7d9e: sub r13, rax
    r13 = t6;

    // 0x1815f7da1: add r13, r8
    r13 = v6266;

    // 0x1815f7da4: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5589;

    // 0x1815f7da8: imul r13, rbx
    r13 = v6274;

    // 0x1815f7dac: mov rax, qword ptr [rbp - 0x80]
    rax = v3394;

    // 0x1815f7db0: sub rax, r15
    rax = t7;

    // 0x1815f7db3: lea rdx, [r15 + r13]
    rdx = t8;

    // 0x1815f7db7: add rcx, r13
    rcx = t9;

    // 0x1815f7dba: sub rax, r13
    rax = t10;

    // 0x1815f7dbd: neg rcx
    rcx = t11;

    // 0x1815f7dc0: mov rdi, rcx
    rdi = v6316;

    // 0x1815f7dc3: mov r15, qword ptr [rbp - 0x18]
    r15 = v5370;

    // 0x1815f7dc7: imul rdi, r15
    rdi = v6324;

    // 0x1815f7dcb: add rdx, rdi
    rdx = t12;

    // 0x1815f7dce: sub rax, rdi
    rax = t13;

    // 0x1815f7dd1: sub rcx, rdi
    rcx = t14;

    // 0x1815f7dd4: mov rdi, rax
    rdi = v6340;

    // 0x1815f7dd7: mov r8, r11
    r8 = v5981;

    // 0x1815f7dda: imul rdi, r11
    rdi = v6356;

    // 0x1815f7dde: add rdx, rdi
    rdx = t15;

    // 0x1815f7de1: sub rcx, rdi
    rcx = t16;

    // 0x1815f7de4: sub rax, rdi
    rax = t17;

    // 0x1815f7de7: mov r9, qword ptr [rbp - 0x38]
    r9 = v5797;

    // 0x1815f7def: add rdx, rcx
    rdx = v6364;

    // 0x1815f7df2: sub rax, rcx
    rax = v6380;

    // 0x1815f7df5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5922;

    // 0x1815f7df9: imul rax, rsi
    rax = v6402;

    // 0x1815f7dfd: add rax, rdx
    rax = t18;

    // 0x1815f7e05: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3407;

    // 0x1815f7e0c: sub rdi, r14
    rdi = v6435;

    // 0x1815f7e0f: mov r11, qword ptr [rbp - 0x28]
    r11 = v3157;

    // 0x1815f7e13: imul rdi, r11
    rdi = v6437;

    // 0x1815f7e17: add rdi, r14
    rdi = v6447;

    // 0x1815f7e1a: mov rax, qword ptr [rbp - 0xc0]
    rax = v3342;

    // 0x1815f7e21: sub rax, rdi
    rax = t19;

    // 0x1815f7e24: mov rcx, r15
    rcx = v6326;

    // 0x1815f7e27: imul rcx, rax
    rcx = v6461;

    // 0x1815f7e32: mov rdx, r10
    rdx = v4658;

    // 0x1815f7e35: sub rdx, rdi
    rdx = t20;

    // 0x1815f7e38: mov r13, rdi
    r13 = v6451;

    // 0x1815f7e3b: sub rdx, rcx
    rdx = t21;

    // 0x1815f7e3e: imul rdx, r8
    rdx = v6498;

    // 0x1815f7e42: lea rdi, [rcx + rdx]
    rdi = t22;

    // 0x1815f7e46: sub rax, rdi
    rax = t23;

    // 0x1815f7e49: add rdi, r13
    rdi = t24;

    // 0x1815f7e4c: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3368;

    // 0x1815f7e53: mov r8, r15
    r8 = v6528;

    // 0x1815f7e56: sub r8, r13
    r8 = t25;

    // 0x1815f7e59: sub r8, rcx
    r8 = t26;

    // 0x1815f7e5c: sub r8, rdx
    r8 = t27;

    // 0x1815f7e63: add rdi, rax
    rdi = v6520;

    // 0x1815f7e66: sub r8, rax
    r8 = v6548;

    // 0x1815f7e69: imul r8, rsi
    r8 = v6568;

    // 0x1815f7e6d: add r8, rdi
    r8 = t28;

    // 0x1815f7e75: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5960;

    // 0x1815f7e79: imul rsi, qword ptr [rbp - 0x68]
    rsi = v6599;

    // 0x1815f7e7e: mov rax, qword ptr [rbp - 0x78]
    rax = v5394;

    // 0x1815f7e97: mov r8, qword ptr [rbp - 0x40]
    r8 = v3487;

    // 0x1815f7ea3: or r8, rcx
    r8 = v6611;

    // 0x1815f7eaa: add rsi, r10
    rsi = v6601;

    // 0x1815f7ead: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4825;

    // 0x1815f7eb8: mov rax, qword ptr [rbp - 0x50]
    rax = v4797;

    // 0x1815f7ebc: sub rax, rsi
    rax = t29;

    // 0x1815f7ebf: add rax, rcx
    rax = v6680;

    // 0x1815f7ec2: mov rcx, r8
    rcx = v6643;

    // 0x1815f7ec5: sub rcx, rsi
    rcx = t30;

    // 0x1815f7ec8: imul rcx, r11
    rcx = v6698;

    // 0x1815f7ecc: sub rax, rcx
    rax = t31;

    // 0x1815f7ecf: imul rax, rbx
    rax = v6710;

    // 0x1815f7ed3: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3355;

    // 0x1815f7eda: sub rdi, rsi
    rdi = t32;

    // 0x1815f7edd: mov r8, rsi
    r8 = v6661;

    // 0x1815f7ee0: sub rdi, rcx
    rdi = t33;

    // 0x1815f7ee3: sub rdi, rax
    rdi = t34;

    // 0x1815f7ee6: mov rsi, rax
    rsi = v6718;

    // 0x1815f7ee9: mov rdx, rdi
    rdx = v6742;

    // 0x1815f7eec: mov rax, rdi
    rax = v6742;

    // 0x1815f7eef: mov r11, qword ptr [rbp - 0x18]
    r11 = v5370;

    // 0x1815f7ef3: imul rdx, r11
    rdx = v6752;

    // 0x1815f7f01: mov r9, qword ptr [rbp - 0x60]
    r9 = v3181;

    // 0x1815f7f08: sub rdi, r8
    rdi = t35;

    // 0x1815f7f0b: sub rdi, rcx
    rdi = t36;

    // 0x1815f7f0e: sub rdi, rsi
    rdi = t37;

    // 0x1815f7f11: sub rdi, rdx
    rdi = t38;

    // 0x1815f7f1e: add r13, rdi
    r13 = t39;

    // 0x1815f7f21: add rcx, r8
    rcx = t40;

    // 0x1815f7f24: add rcx, rsi
    rcx = t41;

    // 0x1815f7f27: sub rax, rdx
    rax = t42;

    // 0x1815f7f2a: add rcx, rdx
    rcx = t43;

    // 0x1815f7f2d: mov rdx, r13
    rdx = v6807;

    // 0x1815f7f30: mov r10, qword ptr [rbp - 0x30]
    r10 = v5626;

    // 0x1815f7f34: imul rdx, r10
    rdx = v6847;

    // 0x1815f7f38: sub rax, rdx
    rax = t44;

    // 0x1815f7f3b: sub r13, rdx
    r13 = t45;

    // 0x1815f7f3e: add rcx, rdx
    rcx = t46;

    // 0x1815f7f41: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5797;

    // 0x1815f7f49: sub r13, rax
    r13 = v6863;

    // 0x1815f7f4c: add rcx, rax
    rcx = v6871;

    // 0x1815f7f4f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5922;

    // 0x1815f7f53: imul r13, rsi
    r13 = v6885;

    // 0x1815f7f57: add rcx, r13
    rcx = t47;

    // 0x1815f7f6a: mov rdx, r15
    rdx = v6528;

    // 0x1815f7f6d: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4658;

    // 0x1815f7f74: sub rdx, rdi
    rdx = v6937;

    // 0x1815f7f7d: or rcx, rbx
    rcx = v6879;

    // 0x1815f7f80: or rcx, rsi
    rcx = v6901;

    // 0x1815f7f83: mov r15, rsi
    r15 = v6901;

    // 0x1815f7f86: imul rcx, rdx
    rcx = v6941;

    // 0x1815f7f8a: add rcx, rdi
    rcx = v6974;

    // 0x1815f7f8d: mov rsi, rdi
    rsi = v6939;

    // 0x1815f7fa0: mov rdx, r14
    rdx = v5751;

    // 0x1815f7fa9: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3381;

    // 0x1815f7fb0: sub rdx, rdi
    rdx = t48;

    // 0x1815f7fb6: mov rax, qword ptr [rbp - 0x28]
    rax = v3157;

    // 0x1815f7fba: imul rdx, rax
    rdx = v7027;

    // 0x1815f7fbe: mov rcx, rsi
    rcx = v7035;

    // 0x1815f7fc1: sub rcx, rdi
    rcx = t48;

    // 0x1815f7fc4: sub rcx, rdx
    rcx = t49;

    // 0x1815f7fc7: mov r9, qword ptr [rbp - 0x10]
    r9 = v5589;

    // 0x1815f7fcb: imul rcx, r9
    rcx = v7058;

    // 0x1815f7fcf: add rcx, rdx
    rcx = t50;

    // 0x1815f7fd2: add rdi, rcx
    rdi = t51;

    // 0x1815f7fd5: neg rcx
    rcx = t52;

    // 0x1815f7fd8: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5990;

    // 0x1815f7fdf: or rdx, r11
    rdx = v7096;

    // 0x1815f7fe2: imul rdx, rcx
    rdx = v7088;

    // 0x1815f7fe6: add rdx, rdi
    rdx = t53;

    // 0x1815f7ff1: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2792;

    // 0x1815f7ff8: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6643;

    // 0x1815f7ffc: sub rsi, rcx
    rsi = v7130;

    // 0x1815f7fff: imul rsi, rax
    rsi = v7132;

    // 0x1815f8003: mov rdi, rax
    rdi = v7042;

    // 0x1815f8006: add rcx, rsi
    rcx = v7140;

    // 0x1815f8009: mov rax, qword ptr [rbp - 0x78]
    rax = v5394;

    // 0x1815f8010: imul rax, r9
    rax = v7156;

    // 0x1815f8023: mov rdx, rsi
    rdx = v7200;

    // 0x1815f802a: add rcx, rdx
    rcx = v7210;

    // 0x1815f802d: sub r14, rdx
    r14 = v7192;

    // 0x1815f8030: sub rsi, rdx
    rsi = v7200;

    // 0x1815f8033: mov rdx, r14
    rdx = v7222;

    // 0x1815f803a: add rcx, rdx
    rcx = v7240;

    // 0x1815f803d: sub rsi, rdx
    rsi = v7230;

    // 0x1815f8040: sub r14, rdx
    r14 = v7222;

    // 0x1815f8047: add rcx, rsi
    rcx = v7268;

    // 0x1815f804a: sub r14, rsi
    r14 = v7260;

    // 0x1815f8051: add r14, rcx
    r14 = v7272;

    // 0x1815f8083: imul rsi, rdi
    rsi = v7340;

    // 0x1815f8098: imul rcx, rdi
    rcx = v7354;

    // 0x1815f80a9: imul rdx, r11
    rdx = v7362;

    // 0x1815f80be: imul r8, r10
    r8 = v7384;

    // 0x1815f80d6: sub rcx, r10
    rcx = v7390;

    // 0x1815f80e6: add rdx, r10
    rdx = v7440;

    // 0x1815f80f7: add rax, rcx
    rax = v7464;

    // 0x1815f8104: pop rbp
    rbp = v2057;

    // 0x1803f5e47: mov rsp, r12
    rsp = v6102;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6030;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6416;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6580;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6907;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6978;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7109;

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
    rax = v7292;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803f5e57: call qword ptr [rax + 0xb0]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t54;
    *(uint8_t*)0x7fff001fee4e = t55;
    *(uint8_t*)0x7fff001fee4d = t56;
    *(uint8_t*)0x7fff001fee4c = t57;
    *(uint8_t*)0x7fff001fee4b = t58;
    *(uint8_t*)0x7fff001fee4a = t59;
    *(uint8_t*)0x7fff001fee49 = t60;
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
    *(uint8_t*)0x7fff001fee7f = t61;
    *(uint8_t*)0x7fff001fee7e = t62;
    *(uint8_t*)0x7fff001fee7d = t63;
    *(uint8_t*)0x7fff001fee7c = t64;
    *(uint8_t*)0x7fff001fee7b = t65;
    *(uint8_t*)0x7fff001fee7a = t66;
    *(uint8_t*)0x7fff001fee79 = t67;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t68;
    *(uint8_t*)0x7fff001fee26 = t69;
    *(uint8_t*)0x7fff001fee25 = t70;
    *(uint8_t*)0x7fff001fee24 = t71;
    *(uint8_t*)0x7fff001fee23 = t72;
    *(uint8_t*)0x7fff001fee22 = t73;
    *(uint8_t*)0x7fff001fee21 = t74;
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
    *(uint8_t*)0x7fff001feebf = t75;
    *(uint8_t*)0x7fff001feebe = t76;
    *(uint8_t*)0x7fff001feebd = t77;
    *(uint8_t*)0x7fff001feebc = t78;
    *(uint8_t*)0x7fff001feebb = t79;
    *(uint8_t*)0x7fff001feeba = t80;
    *(uint8_t*)0x7fff001feeb9 = t81;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t82;
    *(uint8_t*)0x7fff001feec6 = t83;
    *(uint8_t*)0x7fff001feec5 = t84;
    *(uint8_t*)0x7fff001feec4 = t85;
    *(uint8_t*)0x7fff001feec3 = t86;
    *(uint8_t*)0x7fff001feec2 = t87;
    *(uint8_t*)0x7fff001feec1 = t88;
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
    *(uint8_t*)0x7fff001feee7 = t89;
    *(uint8_t*)0x7fff001feee6 = t90;
    *(uint8_t*)0x7fff001feee5 = t91;
    *(uint8_t*)0x7fff001feee4 = t92;
    *(uint8_t*)0x7fff001feee3 = t93;
    *(uint8_t*)0x7fff001feee2 = t94;
    *(uint8_t*)0x7fff001feee1 = t95;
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
    *(uint8_t*)0x7fff001feeff = t96;
    *(uint8_t*)0x7fff001feefe = t97;
    *(uint8_t*)0x7fff001feefd = t98;
    *(uint8_t*)0x7fff001feefc = t99;
    *(uint8_t*)0x7fff001feefb = t100;
    *(uint8_t*)0x7fff001feefa = t101;
    *(uint8_t*)0x7fff001feef9 = t102;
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
    *(uint8_t*)0x7fff001fef0f = t103;
    *(uint8_t*)0x7fff001fef0e = t104;
    *(uint8_t*)0x7fff001fef0d = t105;
    *(uint8_t*)0x7fff001fef0c = t106;
    *(uint8_t*)0x7fff001fef0b = t107;
    *(uint8_t*)0x7fff001fef0a = t108;
    *(uint8_t*)0x7fff001fef09 = t109;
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
    *(uint8_t*)0x7fff001fef37 = t110;
    *(uint8_t*)0x7fff001fef36 = t111;
    *(uint8_t*)0x7fff001fef35 = t112;
    *(uint8_t*)0x7fff001fef34 = t113;
    *(uint8_t*)0x7fff001fef33 = t114;
    *(uint8_t*)0x7fff001fef32 = t115;
    *(uint8_t*)0x7fff001fef31 = t116;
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
    *(uint8_t*)0x7fff001fef67 = t117;
    *(uint8_t*)0x7fff001fef66 = t118;
    *(uint8_t*)0x7fff001fef65 = t119;
    *(uint8_t*)0x7fff001fef64 = t120;
    *(uint8_t*)0x7fff001fef63 = t121;
    *(uint8_t*)0x7fff001fef62 = t122;
    *(uint8_t*)0x7fff001fef61 = t123;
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
    *(uint8_t*)0x7fff001fef7f = t124;
    *(uint8_t*)0x7fff001fef7e = t125;
    *(uint8_t*)0x7fff001fef7d = t126;
    *(uint8_t*)0x7fff001fef7c = t127;
    *(uint8_t*)0x7fff001fef7b = t128;
    *(uint8_t*)0x7fff001fef7a = t129;
    *(uint8_t*)0x7fff001fef79 = t130;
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
    *(uint8_t*)0x7fff001fefbf = t131;
    *(uint8_t*)0x7fff001fefbe = t132;
    *(uint8_t*)0x7fff001fefbd = t133;
    *(uint8_t*)0x7fff001fefbc = t134;
    *(uint8_t*)0x7fff001fefbb = t135;
    *(uint8_t*)0x7fff001fefba = t136;
    *(uint8_t*)0x7fff001fefb9 = t137;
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

    // 0x1803c28ce: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812fa0a0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812fa0b1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1815f72e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t131;
    *(uint8_t*)0x7fff001fee36 = t132;
    *(uint8_t*)0x7fff001fee35 = t133;
    *(uint8_t*)0x7fff001fee34 = t134;
    *(uint8_t*)0x7fff001fee33 = t135;
    *(uint8_t*)0x7fff001fee32 = t136;
    *(uint8_t*)0x7fff001fee31 = t137;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815f72fb: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x1815f73b2: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2841;

    // 0x1815f73d5: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2956;

    // 0x1815f741b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xfc;
    *(uint8_t*)0x7fff001fedae = 0x5f;
    *(uint8_t*)0x7fff001fedad = 0x85;
    *(uint8_t*)0x7fff001fedac = 0x4e;
    *(uint8_t*)0x7fff001fedab = 0xa0;
    *(uint8_t*)0x7fff001fedaa = 0xde;
    *(uint8_t*)0x7fff001feda9 = 0x4f;
    *(uint64_t*)0x7fff001feda8 = v3112;

    // 0x1815f7436: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f7443: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3157;

    // 0x1815f7458: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4d58ea4bfe470141;

    // 0x1815f745b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1815f746b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4d58ea4bfe470142;

    // 0x1815f7475: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3212;

    // 0x1815f74a4: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3262;

    // 0x1815f74b0: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t138;
    *(uint8_t*)0x7fff001fedc6 = t139;
    *(uint8_t*)0x7fff001fedc5 = t140;
    *(uint8_t*)0x7fff001fedc4 = t141;
    *(uint8_t*)0x7fff001fedc3 = t142;
    *(uint8_t*)0x7fff001fedc2 = t143;
    *(uint8_t*)0x7fff001fedc1 = t144;
    *(uint64_t*)0x7fff001fedc0 = v3291;

    // 0x1815f74c0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t145;
    *(uint8_t*)0x7fff001fed86 = t146;
    *(uint8_t*)0x7fff001fed85 = t147;
    *(uint8_t*)0x7fff001fed84 = t148;
    *(uint8_t*)0x7fff001fed83 = t149;
    *(uint8_t*)0x7fff001fed82 = t150;
    *(uint8_t*)0x7fff001fed81 = t151;
    *(uint64_t*)0x7fff001fed80 = v3316;

    // 0x1815f74cc: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v3329;

    // 0x1815f74d8: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t152;
    *(uint8_t*)0x7fff001fed76 = t153;
    *(uint8_t*)0x7fff001fed75 = t154;
    *(uint8_t*)0x7fff001fed74 = t155;
    *(uint8_t*)0x7fff001fed73 = t156;
    *(uint8_t*)0x7fff001fed72 = t157;
    *(uint8_t*)0x7fff001fed71 = t158;
    *(uint64_t*)0x7fff001fed70 = v3342;

    // 0x1815f74e7: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t159;
    *(uint8_t*)0x7fff001fed66 = t160;
    *(uint8_t*)0x7fff001fed65 = t161;
    *(uint8_t*)0x7fff001fed64 = t162;
    *(uint8_t*)0x7fff001fed63 = t163;
    *(uint8_t*)0x7fff001fed62 = t164;
    *(uint8_t*)0x7fff001fed61 = t165;
    *(uint64_t*)0x7fff001fed60 = v3355;

    // 0x1815f74f6: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t166;
    *(uint8_t*)0x7fff001fed6e = t167;
    *(uint8_t*)0x7fff001fed6d = t168;
    *(uint8_t*)0x7fff001fed6c = t169;
    *(uint8_t*)0x7fff001fed6b = t170;
    *(uint8_t*)0x7fff001fed6a = t171;
    *(uint8_t*)0x7fff001fed69 = t172;
    *(uint64_t*)0x7fff001fed68 = v3368;

    // 0x1815f7505: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t173;
    *(uint8_t*)0x7fff001fed5e = t174;
    *(uint8_t*)0x7fff001fed5d = t175;
    *(uint8_t*)0x7fff001fed5c = t176;
    *(uint8_t*)0x7fff001fed5b = t177;
    *(uint8_t*)0x7fff001fed5a = t178;
    *(uint8_t*)0x7fff001fed59 = t179;
    *(uint64_t*)0x7fff001fed58 = v3381;

    // 0x1815f7514: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t180;
    *(uint8_t*)0x7fff001fedb6 = t181;
    *(uint8_t*)0x7fff001fedb5 = t182;
    *(uint8_t*)0x7fff001fedb4 = t183;
    *(uint8_t*)0x7fff001fedb3 = t184;
    *(uint8_t*)0x7fff001fedb2 = t185;
    *(uint8_t*)0x7fff001fedb1 = t186;
    *(uint64_t*)0x7fff001fedb0 = v3394;

    // 0x1815f7520: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t187;
    *(uint8_t*)0x7fff001fed7e = t188;
    *(uint8_t*)0x7fff001fed7d = t189;
    *(uint8_t*)0x7fff001fed7c = t190;
    *(uint8_t*)0x7fff001fed7b = t191;
    *(uint8_t*)0x7fff001fed7a = t192;
    *(uint8_t*)0x7fff001fed79 = t193;
    *(uint64_t*)0x7fff001fed78 = v3407;

    // 0x1815f7535: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1815f7550: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3444;

    // 0x1815f7571: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3487;

    // 0x1815f7588: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1815f758f: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3517;

    // 0x1815f75a3: cmp rcx, rsi
    *(bytes<0>*)<sym> = v3565;

    // 0x1815f76ba: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xa9;
    *(uint8_t*)0x7fff001fedd6 = 0xc5;
    *(uint8_t*)0x7fff001fedd5 = 0xe3;
    *(uint8_t*)0x7fff001fedd4 = 0xb8;
    *(uint8_t*)0x7fff001fedd3 = 0xde;
    *(uint8_t*)0x7fff001fedd2 = 0x86;
    *(uint8_t*)0x7fff001fedd1 = 0xc6;
    *(uint64_t*)0x7fff001fedd0 = v3181;

    // 0x1815f76e1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3975;

    // 0x1815f782c: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f7845: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f786a: cmp ecx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f7878: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f78a7: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4577;

    // 0x1815f7912: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f7932: cmp rcx, qword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = v4750;

    // 0x1815f7948: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4797;

    // 0x1815f794c: cmp rcx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f7957: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4825;

    // 0x1815f7aec: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x3e;
    *(uint8_t*)0x7fff001fedde = 0xab;
    *(uint8_t*)0x7fff001feddd = 0xf8;
    *(uint8_t*)0x7fff001feddc = 0xfe;
    *(uint8_t*)0x7fff001feddb = 0xd3;
    *(uint8_t*)0x7fff001fedda = 0xdb;
    *(uint8_t*)0x7fff001fedd9 = 0xed;
    *(uint64_t*)0x7fff001fedd8 = v5316;

    // 0x1815f7b0a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5370;

    // 0x1815f7bc3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5589;

    // 0x1815f7bdd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5626;

    // 0x1815f7bfb: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5394;

    // 0x1815f7c33: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbad26741863859f7;

    // 0x1815f7ca3: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5797;

    // 0x1815f7cc1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5922;

    // 0x1815f7ccc: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xca;
    *(uint8_t*)0x7fff001fedee = 0x59;
    *(uint8_t*)0x7fff001feded = 0xc0;
    *(uint8_t*)0x7fff001fedec = 0x70;
    *(uint8_t*)0x7fff001fedeb = 0x56;
    *(uint8_t*)0x7fff001fedea = 0x24;
    *(uint8_t*)0x7fff001fede9 = 0x4f;
    *(uint64_t*)0x7fff001fede8 = v5939;

    // 0x1815f7cd7: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t194;
    *(uint8_t*)0x7fff001fedc6 = t195;
    *(uint8_t*)0x7fff001fedc5 = t196;
    *(uint8_t*)0x7fff001fedc4 = t197;
    *(uint8_t*)0x7fff001fedc3 = t198;
    *(uint8_t*)0x7fff001fedc2 = t199;
    *(uint8_t*)0x7fff001fedc1 = t200;
    *(uint64_t*)0x7fff001fedc0 = v5960;

    // 0x1815f7ce8: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5990;

    // 0x1815f7d26: cmp rdi, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1815f7d2d: cmp r8, rcx
    *(bytes<0>*)<sym> = v6075;

    // 0x1815f7d37: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xca;
    *(uint8_t*)0x7fff001fee46 = 0x59;
    *(uint8_t*)0x7fff001fee45 = 0xc0;
    *(uint8_t*)0x7fff001fee44 = 0x70;
    *(uint8_t*)0x7fff001fee43 = 0x56;
    *(uint8_t*)0x7fff001fee42 = 0x24;
    *(uint8_t*)0x7fff001fee41 = 0x4f;
    *(uint64_t*)0x7fff001fee40 = v5939;

    // 0x1815f7d3f: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t201;
    *(uint8_t*)0x7fff001fee4e = t202;
    *(uint8_t*)0x7fff001fee4d = t203;
    *(uint8_t*)0x7fff001fee4c = t204;
    *(uint8_t*)0x7fff001fee4b = t205;
    *(uint8_t*)0x7fff001fee4a = t206;
    *(uint8_t*)0x7fff001fee49 = t207;
    *(uint64_t*)0x7fff001fee48 = v6030;

    // 0x1815f7d89: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f7d90: cmp rdi, r13
    *(bytes<0>*)<sym> = v6211;

    // 0x1815f7e00: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t208;
    *(uint8_t*)0x7fff001fee7e = t209;
    *(uint8_t*)0x7fff001fee7d = t210;
    *(uint8_t*)0x7fff001fee7c = t211;
    *(uint8_t*)0x7fff001fee7b = t212;
    *(uint8_t*)0x7fff001fee7a = t213;
    *(uint8_t*)0x7fff001fee79 = t214;
    *(uint64_t*)0x7fff001fee78 = v6416;

    // 0x1815f7e2b: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4658;

    // 0x1815f7e70: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t215;
    *(uint8_t*)0x7fff001feebe = t216;
    *(uint8_t*)0x7fff001feebd = t217;
    *(uint8_t*)0x7fff001feebc = t218;
    *(uint8_t*)0x7fff001feebb = t219;
    *(uint8_t*)0x7fff001feeba = t220;
    *(uint8_t*)0x7fff001feeb9 = t221;
    *(uint64_t*)0x7fff001feeb8 = v6580;

    // 0x1815f7e93: cmp rcx, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f7ea6: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6643;

    // 0x1815f7f5a: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t222;
    *(uint8_t*)0x7fff001feec6 = t223;
    *(uint8_t*)0x7fff001feec5 = t224;
    *(uint8_t*)0x7fff001feec4 = t225;
    *(uint8_t*)0x7fff001feec3 = t226;
    *(uint8_t*)0x7fff001feec2 = t227;
    *(uint8_t*)0x7fff001feec1 = t228;
    *(uint64_t*)0x7fff001feec0 = v6907;

    // 0x1815f7f90: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t229;
    *(uint8_t*)0x7fff001feefe = t230;
    *(uint8_t*)0x7fff001feefd = t231;
    *(uint8_t*)0x7fff001feefc = t232;
    *(uint8_t*)0x7fff001feefb = t233;
    *(uint8_t*)0x7fff001feefa = t234;
    *(uint8_t*)0x7fff001feef9 = t235;
    *(uint64_t*)0x7fff001feef8 = v6978;

    // 0x1815f7fe9: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t236;
    *(uint8_t*)0x7fff001fef0e = t237;
    *(uint8_t*)0x7fff001fef0d = t238;
    *(uint8_t*)0x7fff001fef0c = t239;
    *(uint8_t*)0x7fff001fef0b = t240;
    *(uint8_t*)0x7fff001fef0a = t241;
    *(uint8_t*)0x7fff001fef09 = t242;
    *(uint64_t*)0x7fff001fef08 = v7109;

    // 0x1815f8054: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7292;

    // 0x1815f8071: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xdd;
    *(uint8_t*)0x7fff001fefde = 0x15;
    *(uint8_t*)0x7fff001fefdd = 0xa0;
    *(uint8_t*)0x7fff001fefdc = 0x25;
    *(uint8_t*)0x7fff001fefdb = 0x52;
    *(uint8_t*)0x7fff001fefda = 0x13;
    *(uint8_t*)0x7fff001fefd9 = 0xdc;
    *(uint64_t*)0x7fff001fefd8 = v7321;

    // 0x1803f5e4a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x5e;
    *(uint64_t*)0x7fff001fee38 = 0x1803f5e4f;

    // 0x1803f5e57: call qword ptr [rax + 0xb0]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x5e;
    *(uint64_t*)0x7fff001feff8 = 0x1803f5e5d;

    // 0x1794: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
