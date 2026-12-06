# Devirtualized pseudocode — chain adll_1822226ca

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1822226ca` |
| seed | `0xcbbfde4793e1ea13` |
| insns_emulated | `1128` |
| expected_insns | `1037` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 987 |
| raw mem_writes | 1438 |
| stmts after lifting | 2425 |
| constant-only writes before fold | 1664 |
| constant-only writes after fold  | 1664 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 826 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x11e6690f52376fde
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2844 - v2859)
    t2 = (v3420 - v2859)
    t3 = (v4003 - v2859)
    t4 = (v2859 - v4001)
    t5 = (v4039 - v4032)
    t6 = (v4055 + v4047)
    t7 = (v4032 + v4001)
    t8 = (v5743 - v5395)
    t9 = (v5772 - v5757)
   t10 = (v6052 - v6050)
   t11 = (v6054 - v6043)
   t12 = (v6070 + v6062)
   t13 = (v6043 + v6156)
   t14 = (v6089 - v6173)
   t15 = (v6189 + v6181)
   t16 = (v6201 - v6173)
   t17 = (v6238 + v6230)
   t18 = (v6345 - v6259)
   t19 = (v6347 - v6113)
   t20 = (v6365 + v6357)
   t21 = (v6113 + v6375)
   t22 = (v6392 - v6379)
   t23 = (v6402 + v6394)
   t24 = (v6375 + v6422)
   t25 = (v6156 + v6625)
   t26 = (v6678 - v6670)
   t27 = (v6688 + v6680)
   t28 = (v6971 * v6973)
   t29 = (v6973 - v6990)
   t30 = (v7008 - v7006)
   t31 = (v7628 + v7620)
   t32 = (v7729 - v6379)
   t33 = (v7751 + v7749)
   t34 = (v8009 - v4017)
   t35 = extract<63:56>(v2056)
   t36 = extract<55:48>(v2056)
   t37 = extract<47:40>(v2056)
   t38 = extract<39:32>(v2056)
   t39 = extract<31:24>(v2056)
   t40 = extract<23:16>(v2056)
   t41 = extract<15:8>(v2056)
   t42 = extract<63:56>(v2055)
   t43 = extract<55:48>(v2055)
   t44 = extract<47:40>(v2055)
   t45 = extract<39:32>(v2055)
   t46 = extract<31:24>(v2055)
   t47 = extract<23:16>(v2055)
   t48 = extract<15:8>(v2055)
   t49 = extract<63:56>(v2049)
   t50 = extract<55:48>(v2049)
   t51 = extract<47:40>(v2049)
   t52 = extract<39:32>(v2049)
   t53 = extract<31:24>(v2049)
   t54 = extract<23:16>(v2049)
   t55 = extract<15:8>(v2049)
   t56 = extract<63:56>(v2053)
   t57 = extract<55:48>(v2053)
   t58 = extract<47:40>(v2053)
   t59 = extract<39:32>(v2053)
   t60 = extract<31:24>(v2053)
   t61 = extract<23:16>(v2053)
   t62 = extract<15:8>(v2053)
   t63 = extract<63:56>(v2054)
   t64 = extract<55:48>(v2054)
   t65 = extract<47:40>(v2054)
   t66 = extract<39:32>(v2054)
   t67 = extract<31:24>(v2054)
   t68 = extract<23:16>(v2054)
   t69 = extract<15:8>(v2054)
   t70 = extract<63:56>(v2050)
   t71 = extract<55:48>(v2050)
   t72 = extract<47:40>(v2050)
   t73 = extract<39:32>(v2050)
   t74 = extract<31:24>(v2050)
   t75 = extract<23:16>(v2050)
   t76 = extract<15:8>(v2050)
   t77 = extract<63:56>(v2059)
   t78 = extract<55:48>(v2059)
   t79 = extract<47:40>(v2059)
   t80 = extract<39:32>(v2059)
   t81 = extract<31:24>(v2059)
   t82 = extract<23:16>(v2059)
   t83 = extract<15:8>(v2059)
   t84 = extract<63:56>(v2058)
   t85 = extract<55:48>(v2058)
   t86 = extract<47:40>(v2058)
   t87 = extract<39:32>(v2058)
   t88 = extract<31:24>(v2058)
   t89 = extract<23:16>(v2058)
   t90 = extract<15:8>(v2058)
   t91 = extract<63:56>(v2057)
   t92 = extract<55:48>(v2057)
   t93 = extract<47:40>(v2057)
   t94 = extract<39:32>(v2057)
   t95 = extract<31:24>(v2057)
   t96 = extract<23:16>(v2057)
   t97 = extract<15:8>(v2057)
   t98 = extract<63:56>(v2048)
   t99 = extract<55:48>(v2048)
  t100 = extract<47:40>(v2048)
  t101 = extract<39:32>(v2048)
  t102 = extract<31:24>(v2048)
  t103 = extract<23:16>(v2048)
  t104 = extract<15:8>(v2048)
  t105 = extract<63:56>(v2051)
  t106 = extract<55:48>(v2051)
  t107 = extract<47:40>(v2051)
  t108 = extract<39:32>(v2051)
  t109 = extract<31:24>(v2051)
  t110 = extract<23:16>(v2051)
  t111 = extract<15:8>(v2051)
  t112 = extract<63:56>(v2805)
  t113 = extract<55:48>(v2805)
  t114 = extract<47:40>(v2805)
  t115 = extract<39:32>(v2805)
  t116 = extract<31:24>(v2805)
  t117 = extract<23:16>(v2805)
  t118 = extract<15:8>(v2805)
  t119 = extract<63:56>(v2831)
  t120 = extract<55:48>(v2831)
  t121 = extract<47:40>(v2831)
  t122 = extract<39:32>(v2831)
  t123 = extract<31:24>(v2831)
  t124 = extract<23:16>(v2831)
  t125 = extract<15:8>(v2831)
  t126 = extract<63:56>(v2844)
  t127 = extract<55:48>(v2844)
  t128 = extract<47:40>(v2844)
  t129 = extract<39:32>(v2844)
  t130 = extract<31:24>(v2844)
  t131 = extract<23:16>(v2844)
  t132 = extract<15:8>(v2844)
  t133 = extract<63:56>(v2947)
  t134 = extract<55:48>(v2947)
  t135 = extract<47:40>(v2947)
  t136 = extract<39:32>(v2947)
  t137 = extract<31:24>(v2947)
  t138 = extract<23:16>(v2947)
  t139 = extract<15:8>(v2947)
  t140 = extract<63:56>(v2960)
  t141 = extract<55:48>(v2960)
  t142 = extract<47:40>(v2960)
  t143 = extract<39:32>(v2960)
  t144 = extract<31:24>(v2960)
  t145 = extract<23:16>(v2960)
  t146 = extract<15:8>(v2960)
  t147 = extract<63:56>(v2973)
  t148 = extract<55:48>(v2973)
  t149 = extract<47:40>(v2973)
  t150 = extract<39:32>(v2973)
  t151 = extract<31:24>(v2973)
  t152 = extract<23:16>(v2973)
  t153 = extract<15:8>(v2973)
  t154 = extract<63:56>(v2986)
  t155 = extract<55:48>(v2986)
  t156 = extract<47:40>(v2986)
  t157 = extract<39:32>(v2986)
  t158 = extract<31:24>(v2986)
  t159 = extract<23:16>(v2986)
  t160 = extract<15:8>(v2986)
  t161 = extract<63:56>(v3012)
  t162 = extract<55:48>(v3012)
  t163 = extract<47:40>(v3012)
  t164 = extract<39:32>(v3012)
  t165 = extract<31:24>(v3012)
  t166 = extract<23:16>(v3012)
  t167 = extract<15:8>(v3012)
  t168 = extract<63:56>(v3025)
  t169 = extract<55:48>(v3025)
  t170 = extract<47:40>(v3025)
  t171 = extract<39:32>(v3025)
  t172 = extract<31:24>(v3025)
  t173 = extract<23:16>(v3025)
  t174 = extract<15:8>(v3025)
  t175 = extract<63:56>(v6240)
  t176 = extract<55:48>(v6240)
  t177 = extract<47:40>(v6240)
  t178 = extract<39:32>(v6240)
  t179 = extract<31:24>(v6240)
  t180 = extract<23:16>(v6240)
  t181 = extract<15:8>(v6240)
  t182 = extract<63:56>(v6379)
  t183 = extract<55:48>(v6379)
  t184 = extract<47:40>(v6379)
  t185 = extract<39:32>(v6379)
  t186 = extract<31:24>(v6379)
  t187 = extract<23:16>(v6379)
  t188 = extract<15:8>(v6379)
  t189 = extract<63:56>(v6472)
  t190 = extract<55:48>(v6472)
  t191 = extract<47:40>(v6472)
  t192 = extract<39:32>(v6472)
  t193 = extract<31:24>(v6472)
  t194 = extract<23:16>(v6472)
  t195 = extract<15:8>(v6472)
  t196 = extract<63:56>(v6627)
  t197 = extract<55:48>(v6627)
  t198 = extract<47:40>(v6627)
  t199 = extract<39:32>(v6627)
  t200 = extract<31:24>(v6627)
  t201 = extract<23:16>(v6627)
  t202 = extract<15:8>(v6627)
  t203 = extract<63:56>(v6975)
  t204 = extract<55:48>(v6975)
  t205 = extract<47:40>(v6975)
  t206 = extract<39:32>(v6975)
  t207 = extract<31:24>(v6975)
  t208 = extract<23:16>(v6975)
  t209 = extract<15:8>(v6975)
  t210 = extract<63:56>(v7642)
  t211 = extract<55:48>(v7642)
  t212 = extract<47:40>(v7642)
  t213 = extract<39:32>(v7642)
  t214 = extract<31:24>(v7642)
  t215 = extract<23:16>(v7642)
  t216 = extract<15:8>(v7642)
  t217 = extract<63:56>(v7797)
  t218 = extract<55:48>(v7797)
  t219 = extract<47:40>(v7797)
  t220 = extract<39:32>(v7797)
  t221 = extract<31:24>(v7797)
  t222 = extract<23:16>(v7797)
  t223 = extract<15:8>(v7797)
  t224 = extract<63:56>(v8334)
  t225 = extract<55:48>(v8334)
  t226 = extract<47:40>(v8334)
  t227 = extract<39:32>(v8334)
  t228 = extract<31:24>(v8334)
  t229 = extract<23:16>(v8334)
  t230 = extract<15:8>(v8334)
  t231 = extract<63:56>(v8324)
  t232 = extract<55:48>(v8324)
  t233 = extract<47:40>(v8324)
  t234 = extract<39:32>(v8324)
  t235 = extract<31:24>(v8324)
  t236 = extract<23:16>(v8324)
  t237 = extract<15:8>(v8324)
  t238 = extract<63:56>(v8290)
  t239 = extract<55:48>(v8290)
  t240 = extract<47:40>(v8290)
  t241 = extract<39:32>(v8290)
  t242 = extract<31:24>(v8290)
  t243 = extract<23:16>(v8290)
  t244 = extract<15:8>(v8290)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x18227e56b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18226477c: mov rbp, rsp
    rbp = v2770;

    // 0x182264786: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x182264791: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x1822647a3: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x1822647af: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1822647b8: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x1822647c7: sub rdi, rcx
    rdi = t1;

    // 0x18226480c: imul rdi, r9
    rdi = v2861;

    // 0x182264814: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2053;

    // 0x18226481d: mov rsi, qword ptr [r12 + 0x68]
    rsi = v2050;

    // 0x182264829: mov rsi, qword ptr [r12 + 0xd8]
    rsi = v2059;

    // 0x182264835: mov rsi, qword ptr [r12 + 0x130]
    rsi = v2057;

    // 0x182264844: mov rsi, qword ptr [r12 + 0x148]
    rsi = v2484;

    // 0x182264850: mov rsi, qword ptr [r12 + 0x160]
    rsi = v2048;

    // 0x18226485f: mov rsi, qword ptr [r12 + 0x168]
    rsi = v2051;

    // 0x18226486e: mov rsi, qword ptr [r12 + 0x188]
    rsi = v2598;

    // 0x182264876: mov r13, qword ptr [r12 + 0x190]
    r13 = v2652;

    // 0x182264894: mov r15, rdi
    r15 = v3042;

    // 0x1822648b6: or r11, r15
    r11 = v3057;

    // 0x1822648b9: mov r15, rdi
    r15 = v3042;

    // 0x1822648dd: or r10, r11
    r10 = v3157;

    // 0x1822648f1: mov r11, rcx
    r11 = v2859;

    // 0x18226490a: or rdi, rbx
    rdi = v3184;

    // 0x182264910: add r10, r11
    r10 = v3173;

    // 0x182264913: sub rdi, r11
    rdi = v3242;

    // 0x182264950: mov rdx, r8
    rdx = v2886;

    // 0x182264957: add rbx, r15
    rbx = v3312;

    // 0x18226497c: mov r8, rax
    r8 = v2857;

    // 0x1822649a7: add r10, r11
    r10 = v3400;

    // 0x1822649aa: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2805;

    // 0x1822649ae: sub rdi, rcx
    rdi = t2;

    // 0x1822649b1: imul rdi, r9
    rdi = v3422;

    // 0x1822649c6: mov rdi, rcx
    rdi = v2859;

    // 0x1822649f0: sub rdi, r10
    rdi = v3495;

    // 0x182264a0a: add r11, r10
    r11 = v3521;

    // 0x182264a11: add r11, rbx
    r11 = v3540;

    // 0x182264a2e: mov r9, r8
    r9 = v3367;

    // 0x182264a34: mov r8, rax
    r8 = v3562;

    // 0x182264a48: mov r15, rax
    r15 = v3603;

    // 0x182264a94: add r15, rdi
    r15 = v3666;

    // 0x182264abf: add r10, rbx
    r10 = v3626;

    // 0x182264af3: sub r11, rbx
    r11 = v3788;

    // 0x182264b06: add r10, rbx
    r10 = v3814;

    // 0x182264b0d: add r10, r15
    r10 = v3822;

    // 0x182264b1d: mov r11, rsi
    r11 = v3038;

    // 0x182264b23: mov r12, rbx
    r12 = v3844;

    // 0x182264b3b: mov r11, rbx
    r11 = v3876;

    // 0x182264b52: sub rbx, r11
    rbx = v3910;

    // 0x182264b7e: add r11, rbx
    r11 = v3953;

    // 0x182264b81: add r11, r15
    r11 = v3972;

    // 0x182264b92: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2947;

    // 0x182264b96: mov r10, rdi
    r10 = v4001;

    // 0x182264b99: sub r10, rcx
    r10 = t3;

    // 0x182264b9c: imul r10, qword ptr [rbp - 0x48]
    r10 = v4005;

    // 0x182264ba1: mov rax, qword ptr [r10 + rcx]
    rax = v3412;

    // 0x182264bb9: sub rcx, rdi
    rcx = t4;

    // 0x182264bbc: sub rcx, r13
    rcx = t5;

    // 0x182264bc9: add r10, rcx
    r10 = t6;

    // 0x182264bdd: mov r8, r9
    r8 = v3578;

    // 0x182264be3: sub rcx, r10
    rcx = v4080;

    // 0x182264bf3: add r13, rdi
    r13 = t7;

    // 0x182264bf6: add r13, r10
    r13 = v4106;

    // 0x182264bfd: add r13, r11
    r13 = v4114;

    // 0x182264c0a: mov rax, qword ptr [rbp - 0x28]
    rax = v2818;

    // 0x182264c0e: mov r11, rax
    r11 = v4136;

    // 0x182264c18: mov rcx, r11
    rcx = v4147;

    // 0x182264c1f: mov r10, r11
    r10 = v4147;

    // 0x182264c33: mov r15, rax
    r15 = v4136;

    // 0x182264c36: mov rdx, rax
    rdx = v4136;

    // 0x182264c40: mov rcx, r15
    rcx = v4189;

    // 0x182264c47: mov rax, r15
    rax = v4189;

    // 0x182264c69: mov rbx, rdx
    rbx = v4180;

    // 0x182264c73: mov rcx, rbx
    rcx = v4251;

    // 0x182264c7a: mov r9, rbx
    r9 = v4251;

    // 0x182264c98: mov rbx, rdx
    rbx = v4180;

    // 0x182264ca2: mov rcx, rbx
    rcx = v4309;

    // 0x182264ca9: mov r15, rbx
    r15 = v4309;

    // 0x182264d00: mov r15, rdx
    r15 = v4180;

    // 0x182264d0a: mov rcx, r15
    rcx = v4429;

    // 0x182264d11: mov r12, r15
    r12 = v4429;

    // 0x182264d4a: mov rbx, rsi
    rbx = v3038;

    // 0x182264d4d: xor rbx, r11
    rbx = v4508;

    // 0x182264d54: mov rcx, rbx
    rcx = v4519;

    // 0x182264d5b: mov r10, rbx
    r10 = v4519;

    // 0x182264d6f: mov rdx, rsi
    rdx = v3038;

    // 0x182264d72: xor rdx, r15
    rdx = v4548;

    // 0x182264d79: mov rcx, rdx
    rcx = v4559;

    // 0x182264d80: mov r12, rdx
    r12 = v4559;

    // 0x182264db2: mov r11, rsi
    r11 = v3038;

    // 0x182264db5: xor r11, rdx
    r11 = v4626;

    // 0x182264dbc: mov rcx, r11
    rcx = v4637;

    // 0x182264dc3: mov r15, r11
    r15 = v4637;

    // 0x182264deb: mov rdi, r8
    rdi = v4078;

    // 0x182264e03: sub r11, r9
    r11 = v4730;

    // 0x182264e1a: mov r15, rsi
    r15 = v3038;

    // 0x182264e1d: xor r15, rbx
    r15 = v4753;

    // 0x182264e24: mov rcx, r15
    rcx = v4764;

    // 0x182264e2b: mov r12, r15
    r12 = v4764;

    // 0x182264e54: mov r15, rax
    r15 = v4835;

    // 0x182264e61: mov rbx, rsi
    rbx = v3038;

    // 0x182264e64: xor rbx, rdx
    rbx = v4839;

    // 0x182264e6b: mov rcx, rbx
    rcx = v4850;

    // 0x182264e72: mov rax, rbx
    rax = v4850;

    // 0x182264e9b: add r11, r9
    r11 = v4693;

    // 0x182264e9e: mov rcx, rax
    rcx = v4910;

    // 0x182264ea1: sub rcx, r11
    rcx = v4936;

    // 0x182264eb5: add r8, r11
    r8 = v4928;

    // 0x182264ec2: mov rbx, rsi
    rbx = v3038;

    // 0x182264ec5: xor rbx, r11
    rbx = v4968;

    // 0x182264ecc: mov rcx, rbx
    rcx = v4979;

    // 0x182264ed3: mov r10, rbx
    r10 = v4979;

    // 0x182264ee7: mov r15, rsi
    r15 = v3038;

    // 0x182264eea: xor r15, rdx
    r15 = v5008;

    // 0x182264ef1: mov rcx, r15
    rcx = v5019;

    // 0x182264ef8: mov r9, r15
    r9 = v5019;

    // 0x182264f2a: mov r10, rsi
    r10 = v3038;

    // 0x182264f2d: xor r10, rdx
    r10 = v5086;

    // 0x182264f34: mov rcx, r10
    rcx = v5097;

    // 0x182264f3b: mov rbx, r10
    rbx = v5097;

    // 0x182264f5e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3714;

    // 0x182264f6f: sub r14, r8
    r14 = v5164;

    // 0x182264f90: mov r10, rsi
    r10 = v3038;

    // 0x182264f93: xor r10, rdx
    r10 = v5200;

    // 0x182264f9a: mov rcx, r10
    rcx = v5211;

    // 0x182264fa1: mov r11, r10
    r11 = v5211;

    // 0x182264fca: mov rdi, rax
    rdi = v5282;

    // 0x182264fd7: xor rsi, rdx
    rsi = v5286;

    // 0x182264fde: mov rcx, rsi
    rcx = v5295;

    // 0x182264fe5: mov rax, rsi
    rax = v5295;

    // 0x182264ff4: mov r15, rdi
    r15 = v5326;

    // 0x18226500f: mov rdi, rax
    rdi = v5357;

    // 0x182265012: sub rdi, r8
    rdi = v5375;

    // 0x182265015: sub rdi, r14
    rdi = v5377;

    // 0x182265022: mov r12, qword ptr [rbp - 0x28]
    r12 = v2818;

    // 0x182265026: mov r10, r12
    r10 = v5395;

    // 0x182265030: mov rcx, r10
    rcx = v5406;

    // 0x182265037: mov r9, r10
    r9 = v5406;

    // 0x18226505f: mov r10, r12
    r10 = v5395;

    // 0x182265069: mov rcx, r10
    rcx = v5467;

    // 0x182265070: mov rdi, r10
    rdi = v5467;

    // 0x18226508e: mov r10, r12
    r10 = v5395;

    // 0x182265098: mov rcx, r10
    rcx = v5525;

    // 0x18226509f: mov rbx, r10
    rbx = v5525;

    // 0x1822650a6: shr rbx, cl
    rbx = v5540;

    // 0x1822650da: mov r9, r12
    r9 = v5395;

    // 0x1822650e4: mov rcx, r9
    rcx = v5608;

    // 0x1822650eb: mov r10, r9
    r10 = v5608;

    // 0x182265110: mov rax, qword ptr [rbp - 0x20]
    rax = v4078;

    // 0x18226511d: add r9, r8
    r9 = v4960;

    // 0x18226512a: sub r10, r9
    r10 = v5689;

    // 0x182265147: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2973;

    // 0x18226514b: sub rsi, r12
    rsi = t8;

    // 0x182265153: lea r11, [rsi + r12]
    r11 = v5395;

    // 0x18226515e: mov rax, r12
    rax = v5395;

    // 0x182265161: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2831;

    // 0x182265168: sub rcx, r11
    rcx = t9;

    // 0x18226516b: mov r12, qword ptr [rbp - 0x120]
    r12 = v4881;

    // 0x18226517d: add rsi, rcx
    rsi = v5784;

    // 0x182265187: mov r15, rsi
    r15 = v5807;

    // 0x18226519f: mov rsi, rax
    rsi = v5770;

    // 0x1822651b3: mov rcx, rsi
    rcx = v5864;

    // 0x1822651ba: mov r11, rsi
    r11 = v5864;

    // 0x1822651d2: mov rax, qword ptr [rbp - 0x18]
    rax = v5730;

    // 0x1822651ee: mov rcx, r11
    rcx = v5928;

    // 0x1822651f1: sub rcx, r8
    rcx = v5946;

    // 0x1822651f4: sub rcx, r14
    rcx = v5948;

    // 0x1822651f7: sub rcx, rdx
    rcx = v5956;

    // 0x1822651fa: sub rcx, r10
    rcx = v5964;

    // 0x18226520a: add r9, qword ptr [rbp - 0xc8]
    r9 = v2792;

    // 0x182265211: add r9, r10
    r9 = v5990;

    // 0x182265225: add rcx, rdx
    rcx = v6008;

    // 0x182265236: mov rax, qword ptr [rbp - 0x20]
    rax = v4078;

    // 0x18226523d: mov r10, qword ptr [rbp - 0x60]
    r10 = v2999;

    // 0x182265241: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2805;

    // 0x182265245: sub rcx, r10
    rcx = t10;

    // 0x182265248: sub rcx, rbx
    rcx = t11;

    // 0x182265255: add r14, rcx
    r14 = t12;

    // 0x182265265: mov r9, rcx
    r9 = v6082;

    // 0x18226529e: or rax, r12
    rax = v6140;

    // 0x1822652a1: mov rcx, rax
    rcx = v6147;

    // 0x1822652a4: imul rcx, r14
    rcx = v6072;

    // 0x1822652b0: add rbx, rcx
    rbx = t13;

    // 0x1822652b3: sub r9, rbx
    r9 = t14;

    // 0x1822652c0: add rdi, r9
    rdi = t15;

    // 0x1822652d1: sub r9, rbx
    r9 = t16;

    // 0x1822652d4: mov rbx, qword ptr [rbp - 0x150]
    rbx = v5174;

    // 0x1822652e3: sub r9, rdi
    r9 = v6205;

    // 0x1822652f0: add rdi, r9
    rdi = t17;

    // 0x1822652f7: mov r9, r10
    r9 = v6050;

    // 0x182265329: sub rdi, r10
    rdi = v6293;

    // 0x18226533d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2844;

    // 0x182265341: sub rdi, r9
    rdi = t18;

    // 0x182265344: mov r8, r9
    r8 = v6259;

    // 0x182265347: sub rdi, rsi
    rdi = t19;

    // 0x182265354: add r9, rdi
    r9 = t20;

    // 0x182265357: imul rax, r9
    rax = v6367;

    // 0x18226535b: lea r10, [rsi + rax]
    r10 = t21;

    // 0x182265363: mov rdi, rdx
    rdi = v6122;

    // 0x182265366: sub rdi, r10
    rdi = t22;

    // 0x182265373: add r10, rdi
    r10 = t23;

    // 0x182265391: sub r9, r10
    r9 = v6367;

    // 0x18226539e: add rax, rdi
    rax = t24;

    // 0x1822653a8: sub rdi, r13
    rdi = v6422;

    // 0x1822653ab: mov r10, qword ptr [rbp - 0x40]
    r10 = v4712;

    // 0x1822653ba: add r13, rdi
    r13 = v6501;

    // 0x1822653c4: mov rsi, r8
    rsi = v6355;

    // 0x1822653c7: sub rsi, r13
    rsi = v6535;

    // 0x1822653cd: mov rax, qword ptr [rbp - 0xb0]
    rax = v2960;

    // 0x1822653d4: sub rax, r13
    rax = v6553;

    // 0x1822653e2: sub rsi, rax
    rsi = v6545;

    // 0x1822653f2: mov r11, rax
    r11 = v6588;

    // 0x1822653f5: sub r14, qword ptr [rbp - 0x20]
    r14 = v6072;

    // 0x182265403: mov rax, qword ptr [rbp - 0x50]
    rax = v6160;

    // 0x182265407: add rcx, rax
    rcx = t25;

    // 0x182265411: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3562;

    // 0x182265429: add rdi, rdx
    rdi = v6646;

    // 0x18226542c: mov rax, qword ptr [rbp - 0x88]
    rax = v3012;

    // 0x182265433: sub rax, rdi
    rax = t26;

    // 0x182265440: add r15, rax
    r15 = t27;

    // 0x18226544d: mov rsi, r8
    rsi = v6355;

    // 0x18226547d: add rax, r8
    rax = v6355;

    // 0x1822654a0: sub rsi, r15
    rsi = v6777;

    // 0x1822654b4: mov rcx, rdi
    rcx = v6670;

    // 0x1822654b7: add rcx, r15
    rcx = v6811;

    // 0x1822654ba: add rcx, r8
    rcx = v6813;

    // 0x1822654d1: add r15, rdx
    r15 = v6666;

    // 0x1822654d4: mov rdx, qword ptr [rbp - 0x158]
    rdx = v5326;

    // 0x1822654e6: mov rax, qword ptr [rbp - 0xa8]
    rax = v3603;

    // 0x1822654ed: sub rax, r15
    rax = v6883;

    // 0x1822654f0: sub rax, r8
    rax = v6885;

    // 0x1822654f3: sub rax, rsi
    rax = v6893;

    // 0x1822654f6: mov rdi, qword ptr [rbp - 0x160]
    rdi = v5699;

    // 0x18226550b: sub rcx, rsi
    rcx = v6926;

    // 0x18226550e: sub rcx, rax
    rcx = v6934;

    // 0x18226552c: mov r9, qword ptr [rbp - 0x90]
    r9 = v2986;

    // 0x182265533: imul rax, r9
    rax = t28;

    // 0x18226553e: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4017;

    // 0x182265545: sub r9, rcx
    r9 = t29;

    // 0x182265548: mov rax, r9
    rax = v6992;

    // 0x18226554f: lea rsi, [rax + rcx]
    rsi = v6990;

    // 0x182265553: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3025;

    // 0x18226555a: sub rcx, rsi
    rcx = t30;

    // 0x182265561: add rsi, rcx
    rsi = v7006;

    // 0x18226556b: add rcx, rax
    rcx = v7002;

    // 0x182265575: mov rsi, rbx
    rsi = v6213;

    // 0x182265583: sub r9, rcx
    r9 = v6992;

    // 0x1822655a3: add r8, rax
    r8 = v7095;

    // 0x1822655b1: sub rax, r8
    rax = v7091;

    // 0x1822655be: add r8, rax
    r8 = v7128;

    // 0x1822655cc: sub rax, r8
    rax = v7120;

    // 0x1822655d9: add r8, rax
    r8 = v7161;

    // 0x1822655e0: mov r13, r8
    r13 = v7171;

    // 0x1822655ea: or rsi, r10
    rsi = v6499;

    // 0x1822655ed: or rsi, r12
    rsi = v5782;

    // 0x1822655f0: mov r8, r12
    r8 = v5782;

    // 0x1822655f3: mov rbx, rdx
    rbx = v6866;

    // 0x1822655f6: or rsi, rdx
    rsi = v6866;

    // 0x1822655fe: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3844;

    // 0x182265602: add rdx, rsi
    rdx = v7217;

    // 0x182265605: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3360;

    // 0x182265624: mov r11, rdi
    r11 = v6909;

    // 0x182265627: add rdx, r12
    rdx = v7219;

    // 0x182265637: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4374;

    // 0x18226563e: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4910;

    // 0x182265659: add rdi, rcx
    rdi = v7282;

    // 0x18226565c: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5357;

    // 0x182265673: mov r12, rbx
    r12 = v7204;

    // 0x18226567e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5928;

    // 0x182265688: sub rcx, rdx
    rcx = v7355;

    // 0x182265698: sub rax, r13
    rax = v7153;

    // 0x1822656a5: add rcx, rax
    rcx = v7389;

    // 0x1822656b3: sub rax, rcx
    rax = v7381;

    // 0x1822656c0: add r13, rax
    r13 = v7422;

    // 0x1822656c3: mov rcx, r11
    rcx = v7262;

    // 0x1822656ca: sub rax, r13
    rax = v7414;

    // 0x1822656d7: add rdx, rax
    rdx = v7446;

    // 0x1822656da: mov rbx, rdx
    rbx = v7448;

    // 0x1822656dd: mov rax, qword ptr [rbp - 0x10]
    rax = v6326;

    // 0x1822656e9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5807;

    // 0x1822656ed: mov r11, qword ptr [rbp - 0x148]
    r11 = v6301;

    // 0x1822656f4: sub rdx, r11
    rdx = v7475;

    // 0x1822656f7: sub rdx, rax
    rdx = v7479;

    // 0x1822656fa: mov rax, qword ptr [rbp - 0x30]
    rax = v5838;

    // 0x1822656fe: add rax, rdx
    rax = v7495;

    // 0x182265705: sub rax, rdx
    rax = v7497;

    // 0x182265708: mov r8, qword ptr [rbp - 0x18]
    r8 = v5899;

    // 0x182265714: mov rax, qword ptr [rbp - 8]
    rax = v6952;

    // 0x18226572c: mov r14, r10
    r14 = v7566;

    // 0x182265737: or r8, rcx
    r8 = v7432;

    // 0x18226573a: mov r10, qword ptr [rbp - 0x108]
    r10 = v6627;

    // 0x182265741: add r10, qword ptr [rbp - 0x20]
    r10 = v7594;

    // 0x182265745: mov rax, qword ptr [rbp - 0x68]
    rax = v6240;

    // 0x18226574d: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6606;

    // 0x182265754: sub rcx, rax
    rcx = v7610;

    // 0x182265757: add r10, rax
    r10 = v7596;

    // 0x182265764: add rax, r10
    rax = t31;

    // 0x18226576b: add rax, rcx
    rax = v7630;

    // 0x18226576e: mov rbx, qword ptr [rbp - 0x1a0]
    rbx = v2673;

    // 0x182265775: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6020;

    // 0x182265780: mov rax, qword ptr [rbp - 0xa0]
    rax = v5784;

    // 0x182265787: add rax, qword ptr [rbp - 0x168]
    rax = v5757;

    // 0x18226578e: add rax, r11
    rax = v7678;

    // 0x182265791: add rax, qword ptr [rbp - 0x10]
    rax = v7686;

    // 0x182265795: add rax, rdx
    rax = v7694;

    // 0x182265798: add rax, qword ptr [rbp - 0x30]
    rax = v7702;

    // 0x1822657a0: mov rax, qword ptr [rbp - 0x50]
    rax = v6702;

    // 0x1822657a4: sub rax, qword ptr [rbp - 0x70]
    rax = t32;

    // 0x1822657a8: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6430;

    // 0x1822657af: sub rax, rdx
    rax = v7731;

    // 0x1822657b2: mov rcx, rax
    rcx = v7741;

    // 0x1822657bf: add rax, rcx
    rax = t33;

    // 0x1822657c2: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6472;

    // 0x1822657c9: add rcx, rdx
    rcx = v7761;

    // 0x1822657d0: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6453;

    // 0x1822657d7: sub rdx, rax
    rdx = v7775;

    // 0x1822657da: add rcx, rax
    rcx = v7763;

    // 0x1822657e1: add rcx, rdx
    rcx = v7785;

    // 0x1822657e8: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6516;

    // 0x1822657ef: mov r10, qword ptr [rbp - 0x58]
    r10 = v6719;

    // 0x1822657f3: sub r10, rdx
    r10 = v7818;

    // 0x1822657f6: mov rax, qword ptr [rbp - 0xb0]
    rax = v6563;

    // 0x1822657fd: sub r10, rax
    r10 = v7820;

    // 0x182265800: mov r11, qword ptr [rbp - 0xf0]
    r11 = v7062;

    // 0x182265807: sub r10, r11
    r10 = v7830;

    // 0x182265817: add rdx, rax
    rdx = v7828;

    // 0x18226581a: add rax, qword ptr [rbp - 0x138]
    rax = v6501;

    // 0x182265821: add rdx, r11
    rdx = v7838;

    // 0x182265824: add rax, r11
    rax = v7838;

    // 0x18226582b: add rdx, rcx
    rdx = v7890;

    // 0x18226582e: add rax, rcx
    rax = v7890;

    // 0x182265838: add rax, rdx
    rax = v7894;

    // 0x18226583f: mov rax, qword ptr [rbp - 0x88]
    rax = v6744;

    // 0x18226584d: add r15, qword ptr [rbp - 0x198]
    r15 = v3666;

    // 0x182265854: add r15, qword ptr [rbp - 0x60]
    r15 = v7954;

    // 0x182265858: add r15, qword ptr [rbp - 0x100]
    r15 = v7962;

    // 0x18226585f: add r15, qword ptr [rbp - 0xa8]
    r15 = v7970;

    // 0x182265866: add r15, qword ptr [rbp - 8]
    r15 = v7978;

    // 0x182265871: mov rax, qword ptr [rbp - 0xf8]
    rax = v6975;

    // 0x182265878: mov r10, qword ptr [rbp - 0xb8]
    r10 = v7041;

    // 0x18226587f: sub rax, r10
    rax = v8005;

    // 0x182265882: sub rax, qword ptr [rbp - 0xc0]
    rax = t34;

    // 0x182265889: sub rax, r9
    rax = v8017;

    // 0x182265890: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7022;

    // 0x182265897: add rcx, r9
    rcx = v8037;

    // 0x18226589a: add r9, r10
    r9 = v8007;

    // 0x18226589d: add rcx, rax
    rcx = v8039;

    // 0x1822658a0: add r9, rax
    r9 = v8033;

    // 0x1822658aa: add r9, rcx
    r9 = v8055;

    // 0x1822658b4: add rsi, qword ptr [rbp - 0x188]
    rsi = v3953;

    // 0x1822658bb: add rsi, qword ptr [rbp - 0x40]
    rsi = v8102;

    // 0x1822658bf: add rsi, qword ptr [rbp - 0x78]
    rsi = v8110;

    // 0x1822658d1: add rdi, qword ptr [rbp - 0x80]
    rdi = v8137;

    // 0x1822658e2: add rax, r14
    rax = v8155;

    // 0x1822658fb: add rax, qword ptr [rbp - 0x190]
    rax = v3040;

    // 0x182265902: add rax, qword ptr [rbp - 0xe8]
    rax = v8188;

    // 0x182265909: add rax, qword ptr [rbp - 0xe0]
    rax = v8196;

    // 0x182265910: add rax, qword ptr [rbp - 0xd8]
    rax = v8204;

    // 0x182265917: add rax, qword ptr [rbp - 0x98]
    rax = v8212;

    // 0x18226591e: add rax, r13
    rax = v8220;

    // 0x182265921: add rax, qword ptr [rbp - 0x38]
    rax = v8228;

    // 0x182265936: mov r12, rbx
    r12 = v7650;

    // 0x182265940: pop rbp
    rbp = v2057;

    // 0x182225011: mov rsp, r12
    rsp = v8262;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v7642;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v7710;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v7797;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7922;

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
    rcx = v7986;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v8083;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v8118;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v8344;

    // 0x18005c632: mov rsi, rdx
    rsi = v8298;

    // 0x18005c639: mov rax, rsi
    rax = v8410;

    // 0x18005c640: mov rcx, rsi
    rcx = v8410;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v8465;

    // 0x18005c697: mov rax, r11
    rax = v8495;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x11e6690f52376fde;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t35;
    *(uint8_t*)0x7fff001fee4e = t36;
    *(uint8_t*)0x7fff001fee4d = t37;
    *(uint8_t*)0x7fff001fee4c = t38;
    *(uint8_t*)0x7fff001fee4b = t39;
    *(uint8_t*)0x7fff001fee4a = t40;
    *(uint8_t*)0x7fff001fee49 = t41;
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
    *(uint8_t*)0x7fff001fee6f = t42;
    *(uint8_t*)0x7fff001fee6e = t43;
    *(uint8_t*)0x7fff001fee6d = t44;
    *(uint8_t*)0x7fff001fee6c = t45;
    *(uint8_t*)0x7fff001fee6b = t46;
    *(uint8_t*)0x7fff001fee6a = t47;
    *(uint8_t*)0x7fff001fee69 = t48;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t49;
    *(uint8_t*)0x7fff001fee76 = t50;
    *(uint8_t*)0x7fff001fee75 = t51;
    *(uint8_t*)0x7fff001fee74 = t52;
    *(uint8_t*)0x7fff001fee73 = t53;
    *(uint8_t*)0x7fff001fee72 = t54;
    *(uint8_t*)0x7fff001fee71 = t55;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t56;
    *(uint8_t*)0x7fff001fee7e = t57;
    *(uint8_t*)0x7fff001fee7d = t58;
    *(uint8_t*)0x7fff001fee7c = t59;
    *(uint8_t*)0x7fff001fee7b = t60;
    *(uint8_t*)0x7fff001fee7a = t61;
    *(uint8_t*)0x7fff001fee79 = t62;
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
    *(uint8_t*)0x7fff001fee97 = t63;
    *(uint8_t*)0x7fff001fee96 = t64;
    *(uint8_t*)0x7fff001fee95 = t65;
    *(uint8_t*)0x7fff001fee94 = t66;
    *(uint8_t*)0x7fff001fee93 = t67;
    *(uint8_t*)0x7fff001fee92 = t68;
    *(uint8_t*)0x7fff001fee91 = t69;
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
    *(uint8_t*)0x7fff001feeaf = t70;
    *(uint8_t*)0x7fff001feeae = t71;
    *(uint8_t*)0x7fff001feead = t72;
    *(uint8_t*)0x7fff001feeac = t73;
    *(uint8_t*)0x7fff001feeab = t74;
    *(uint8_t*)0x7fff001feeaa = t75;
    *(uint8_t*)0x7fff001feea9 = t76;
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
    *(uint8_t*)0x7fff001fef1f = t77;
    *(uint8_t*)0x7fff001fef1e = t78;
    *(uint8_t*)0x7fff001fef1d = t79;
    *(uint8_t*)0x7fff001fef1c = t80;
    *(uint8_t*)0x7fff001fef1b = t81;
    *(uint8_t*)0x7fff001fef1a = t82;
    *(uint8_t*)0x7fff001fef19 = t83;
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
    *(uint8_t*)0x7fff001fef5f = t84;
    *(uint8_t*)0x7fff001fef5e = t85;
    *(uint8_t*)0x7fff001fef5d = t86;
    *(uint8_t*)0x7fff001fef5c = t87;
    *(uint8_t*)0x7fff001fef5b = t88;
    *(uint8_t*)0x7fff001fef5a = t89;
    *(uint8_t*)0x7fff001fef59 = t90;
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
    *(uint8_t*)0x7fff001fef77 = t91;
    *(uint8_t*)0x7fff001fef76 = t92;
    *(uint8_t*)0x7fff001fef75 = t93;
    *(uint8_t*)0x7fff001fef74 = t94;
    *(uint8_t*)0x7fff001fef73 = t95;
    *(uint8_t*)0x7fff001fef72 = t96;
    *(uint8_t*)0x7fff001fef71 = t97;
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
    *(uint8_t*)0x7fff001fefa7 = t98;
    *(uint8_t*)0x7fff001fefa6 = t99;
    *(uint8_t*)0x7fff001fefa5 = t100;
    *(uint8_t*)0x7fff001fefa4 = t101;
    *(uint8_t*)0x7fff001fefa3 = t102;
    *(uint8_t*)0x7fff001fefa2 = t103;
    *(uint8_t*)0x7fff001fefa1 = t104;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t105;
    *(uint8_t*)0x7fff001fefae = t106;
    *(uint8_t*)0x7fff001fefad = t107;
    *(uint8_t*)0x7fff001fefac = t108;
    *(uint8_t*)0x7fff001fefab = t109;
    *(uint8_t*)0x7fff001fefaa = t110;
    *(uint8_t*)0x7fff001fefa9 = t111;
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
    *(uint8_t*)0x7fff001fee27 = t35;
    *(uint8_t*)0x7fff001fee26 = t36;
    *(uint8_t*)0x7fff001fee25 = t37;
    *(uint8_t*)0x7fff001fee24 = t38;
    *(uint8_t*)0x7fff001fee23 = t39;
    *(uint8_t*)0x7fff001fee22 = t40;
    *(uint8_t*)0x7fff001fee21 = t41;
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

    // 0x1822226e1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18227e57c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18227e58d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18226477b: push rbp
    *(uint8_t*)0x7fff001fee37 = t91;
    *(uint8_t*)0x7fff001fee36 = t92;
    *(uint8_t*)0x7fff001fee35 = t93;
    *(uint8_t*)0x7fff001fee34 = t94;
    *(uint8_t*)0x7fff001fee33 = t95;
    *(uint8_t*)0x7fff001fee32 = t96;
    *(uint8_t*)0x7fff001fee31 = t97;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18226478a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xca;
    *(uint8_t*)0x7fff001fed6e = 0xd9;
    *(uint8_t*)0x7fff001fed6d = 0x70;
    *(uint8_t*)0x7fff001fed6c = 0xf8;
    *(uint8_t*)0x7fff001fed6b = 0xd0;
    *(uint8_t*)0x7fff001fed6a = 0xa;
    *(uint8_t*)0x7fff001fed69 = 0x60;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x182264796: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t112;
    *(uint8_t*)0x7fff001fee26 = t113;
    *(uint8_t*)0x7fff001fee25 = t114;
    *(uint8_t*)0x7fff001fee24 = t115;
    *(uint8_t*)0x7fff001fee23 = t116;
    *(uint8_t*)0x7fff001fee22 = t117;
    *(uint8_t*)0x7fff001fee21 = t118;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x18226479f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x1822647a8: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t119;
    *(uint8_t*)0x7fff001fed96 = t120;
    *(uint8_t*)0x7fff001fed95 = t121;
    *(uint8_t*)0x7fff001fed94 = t122;
    *(uint8_t*)0x7fff001fed93 = t123;
    *(uint8_t*)0x7fff001fed92 = t124;
    *(uint8_t*)0x7fff001fed91 = t125;
    *(uint64_t*)0x7fff001fed90 = v2831;

    // 0x1822647b4: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t126;
    *(uint8_t*)0x7fff001fedc6 = t127;
    *(uint8_t*)0x7fff001fedc5 = t128;
    *(uint8_t*)0x7fff001fedc4 = t129;
    *(uint8_t*)0x7fff001fedc3 = t130;
    *(uint8_t*)0x7fff001fedc2 = t131;
    *(uint8_t*)0x7fff001fedc1 = t132;
    *(uint64_t*)0x7fff001fedc0 = v2844;

    // 0x1822647d7: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x8c7ef781afed365c;

    // 0x1822647eb: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xfb6bf6a9c01750ce;

    // 0x1822647fc: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xfb6bf6a9c01750cd;

    // 0x182264810: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2930;

    // 0x182264819: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t133;
    *(uint8_t*)0x7fff001fee06 = t134;
    *(uint8_t*)0x7fff001fee05 = t135;
    *(uint8_t*)0x7fff001fee04 = t136;
    *(uint8_t*)0x7fff001fee03 = t137;
    *(uint8_t*)0x7fff001fee02 = t138;
    *(uint8_t*)0x7fff001fee01 = t139;
    *(uint64_t*)0x7fff001fee00 = v2947;

    // 0x182264822: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t140;
    *(uint8_t*)0x7fff001fed86 = t141;
    *(uint8_t*)0x7fff001fed85 = t142;
    *(uint8_t*)0x7fff001fed84 = t143;
    *(uint8_t*)0x7fff001fed83 = t144;
    *(uint8_t*)0x7fff001fed82 = t145;
    *(uint8_t*)0x7fff001fed81 = t146;
    *(uint64_t*)0x7fff001fed80 = v2960;

    // 0x182264831: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t147;
    *(uint8_t*)0x7fff001fedfe = t148;
    *(uint8_t*)0x7fff001fedfd = t149;
    *(uint8_t*)0x7fff001fedfc = t150;
    *(uint8_t*)0x7fff001fedfb = t151;
    *(uint8_t*)0x7fff001fedfa = t152;
    *(uint8_t*)0x7fff001fedf9 = t153;
    *(uint64_t*)0x7fff001fedf8 = v2973;

    // 0x18226483d: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t154;
    *(uint8_t*)0x7fff001feda6 = t155;
    *(uint8_t*)0x7fff001feda5 = t156;
    *(uint8_t*)0x7fff001feda4 = t157;
    *(uint8_t*)0x7fff001feda3 = t158;
    *(uint8_t*)0x7fff001feda2 = t159;
    *(uint8_t*)0x7fff001feda1 = t160;
    *(uint64_t*)0x7fff001feda0 = v2986;

    // 0x18226484c: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2999;

    // 0x182264858: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t161;
    *(uint8_t*)0x7fff001fedae = t162;
    *(uint8_t*)0x7fff001fedad = t163;
    *(uint8_t*)0x7fff001fedac = t164;
    *(uint8_t*)0x7fff001fedab = t165;
    *(uint8_t*)0x7fff001fedaa = t166;
    *(uint8_t*)0x7fff001feda9 = t167;
    *(uint64_t*)0x7fff001feda8 = v3012;

    // 0x182264867: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t168;
    *(uint8_t*)0x7fff001fed7e = t169;
    *(uint8_t*)0x7fff001fed7d = t170;
    *(uint8_t*)0x7fff001fed7c = t171;
    *(uint8_t*)0x7fff001fed7b = t172;
    *(uint8_t*)0x7fff001fed7a = t173;
    *(uint8_t*)0x7fff001fed79 = t174;
    *(uint64_t*)0x7fff001fed78 = v3025;

    // 0x18226489b: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xee;
    *(uint64_t*)0x7fff001fec90 = v2673;

    // 0x1822648a8: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1822648c0: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822648ff: cmp rbx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18226495e: mov qword ptr [rdi + r10], rbx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x37;
    *(uint64_t*)0x18 = v3326;

    // 0x18226497f: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v3360;

    // 0x1822649b5: mov qword ptr [rdi + rcx], r10
    *(uint8_t*)0x7 = 0x25;
    *(uint8_t*)0x6 = 0x65;
    *(uint8_t*)0x5 = 0x89;
    *(uint8_t*)0x4 = 0x53;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x6b;
    *(uint8_t*)0x1 = 0xc6;
    *(uint64_t*)0x0 = v3412;

    // 0x182264a03: mov qword ptr [rbp - 0x190], r13
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x7f;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xbd;
    *(uint64_t*)0x7fff001feca0 = v3040;

    // 0x182264a37: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3562;

    // 0x182264a4b: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3603;

    // 0x182264a8d: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x9f;
    *(uint8_t*)0x7fff001fec9a = 0x33;
    *(uint8_t*)0x7fff001fec99 = 0x74;
    *(uint64_t*)0x7fff001fec98 = v3666;

    // 0x182264aa7: cmp r9, r12
    *(bytes<0>*)<sym> = 0xea905aafe8a81c12;

    // 0x182264aad: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3714;

    // 0x182264abb: mov qword ptr [r12 + r11], r15
    *(uint8_t*)0x1821d3787 = 0x0;
    *(uint8_t*)0x1821d3786 = 0x0;
    *(uint8_t*)0x1821d3785 = 0x0;
    *(uint8_t*)0x1821d3784 = 0x0;
    *(uint8_t*)0x1821d3783 = 0x9f;
    *(uint8_t*)0x1821d3782 = 0x33;
    *(uint8_t*)0x1821d3781 = 0x74;
    *(uint64_t*)0x1821d3780 = v3685;

    // 0x182264b26: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v3844;

    // 0x182264b37: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v3876;

    // 0x182264b66: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3320;

    // 0x182264b77: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0xde;
    *(uint8_t*)0x7fff001fecaa = 0x9c;
    *(uint8_t*)0x7fff001feca9 = 0xdd;
    *(uint64_t*)0x7fff001feca8 = v3953;

    // 0x182264b8e: mov qword ptr [rbx + r10], r11
    *(uint8_t*)0x1821d378f = 0x0;
    *(uint8_t*)0x1821d378e = 0x0;
    *(uint8_t*)0x1821d378d = 0x0;
    *(uint8_t*)0x1821d378c = 0x0;
    *(uint8_t*)0x1821d378b = 0xde;
    *(uint8_t*)0x1821d378a = 0x9c;
    *(uint8_t*)0x1821d3789 = 0xdd;
    *(uint64_t*)0x1821d3788 = v3980;

    // 0x182264ba5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x25;
    *(uint8_t*)0x7fff001fed76 = 0x65;
    *(uint8_t*)0x7fff001fed75 = 0x89;
    *(uint8_t*)0x7fff001fed74 = 0x53;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x6b;
    *(uint8_t*)0x7fff001fed71 = 0xc6;
    *(uint64_t*)0x7fff001fed70 = v4017;

    // 0x182264cda: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x32;
    *(uint8_t*)0x7fff001fecb6 = 0x3a;
    *(uint8_t*)0x7fff001fecb5 = 0x46;
    *(uint8_t*)0x7fff001fecb4 = 0x81;
    *(uint8_t*)0x7fff001fecb3 = 0xb1;
    *(uint8_t*)0x7fff001fecb2 = 0x66;
    *(uint8_t*)0x7fff001fecb1 = 0xf5;
    *(uint64_t*)0x7fff001fecb0 = v4374;

    // 0x182264d2f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1b047b995f1abe2f;

    // 0x182264d3c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4490;

    // 0x182264dee: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4078;

    // 0x182264df5: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4712;

    // 0x182264e4e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7d32832968025671;

    // 0x182264e83: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4881;

    // 0x182264e94: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xc3;
    *(uint8_t*)0x7fff001fecbe = 0x33;
    *(uint8_t*)0x7fff001fecbd = 0xf8;
    *(uint8_t*)0x7fff001fecbc = 0xea;
    *(uint8_t*)0x7fff001fecbb = 0x75;
    *(uint8_t*)0x7fff001fecba = 0x8f;
    *(uint8_t*)0x7fff001fecb9 = 0x33;
    *(uint64_t*)0x7fff001fecb8 = v4910;

    // 0x182264f75: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5174;

    // 0x182264fc4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe3090a7f774e2ee3;

    // 0x182264ff7: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5326;

    // 0x182265008: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x6a;
    *(uint8_t*)0x7fff001fecc6 = 0xf;
    *(uint8_t*)0x7fff001fecc5 = 0x2d;
    *(uint8_t*)0x7fff001fecc4 = 0x99;
    *(uint8_t*)0x7fff001fecc3 = 0xdb;
    *(uint8_t*)0x7fff001fecc2 = 0x3;
    *(uint8_t*)0x7fff001fecc1 = 0x3e;
    *(uint64_t*)0x7fff001fecc0 = v5357;

    // 0x182265130: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5699;

    // 0x182265143: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5730;

    // 0x182265157: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v5757;

    // 0x182265176: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5784;

    // 0x182265183: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5807;

    // 0x18226519b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5838;

    // 0x1822651d9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5899;

    // 0x1822651e7: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0xa4;
    *(uint8_t*)0x7fff001fed66 = 0x2a;
    *(uint8_t*)0x7fff001fed65 = 0x57;
    *(uint8_t*)0x7fff001fed64 = 0xc3;
    *(uint8_t*)0x7fff001fed63 = 0xe5;
    *(uint8_t*)0x7fff001fed62 = 0x8d;
    *(uint8_t*)0x7fff001fed61 = 0xe1;
    *(uint64_t*)0x7fff001fed60 = v5928;

    // 0x182265228: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xb8;
    *(uint8_t*)0x7fff001fee0e = 0x82;
    *(uint8_t*)0x7fff001fee0d = 0x81;
    *(uint8_t*)0x7fff001fee0c = 0xd6;
    *(uint8_t*)0x7fff001fee0b = 0xd4;
    *(uint8_t*)0x7fff001fee0a = 0x47;
    *(uint8_t*)0x7fff001fee09 = 0xb9;
    *(uint64_t*)0x7fff001fee08 = v6020;

    // 0x182265268: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6082;

    // 0x1822652ac: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v6160;

    // 0x1822652df: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6215;

    // 0x1822652f3: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t175;
    *(uint8_t*)0x7fff001fedce = t176;
    *(uint8_t*)0x7fff001fedcd = t177;
    *(uint8_t*)0x7fff001fedcc = t178;
    *(uint8_t*)0x7fff001fedcb = t179;
    *(uint8_t*)0x7fff001fedca = t180;
    *(uint8_t*)0x7fff001fedc9 = t181;
    *(uint64_t*)0x7fff001fedc8 = v6240;

    // 0x182265322: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6301;

    // 0x182265339: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6326;

    // 0x18226535f: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t182;
    *(uint8_t*)0x7fff001fedc6 = t183;
    *(uint8_t*)0x7fff001fedc5 = t184;
    *(uint8_t*)0x7fff001fedc4 = t185;
    *(uint8_t*)0x7fff001fedc3 = t186;
    *(uint8_t*)0x7fff001fedc2 = t187;
    *(uint8_t*)0x7fff001fedc1 = t188;
    *(uint64_t*)0x7fff001fedc0 = v6379;

    // 0x18226538a: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6430;

    // 0x182265397: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6453;

    // 0x1822653a1: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t189;
    *(uint8_t*)0x7fff001fed0e = t190;
    *(uint8_t*)0x7fff001fed0d = t191;
    *(uint8_t*)0x7fff001fed0c = t192;
    *(uint8_t*)0x7fff001fed0b = t193;
    *(uint8_t*)0x7fff001fed0a = t194;
    *(uint8_t*)0x7fff001fed09 = t195;
    *(uint64_t*)0x7fff001fed08 = v6472;

    // 0x1822653b3: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6501;

    // 0x1822653bd: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6516;

    // 0x1822653db: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6563;

    // 0x1822653fc: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6606;

    // 0x18226540a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t196;
    *(uint8_t*)0x7fff001fed2e = t197;
    *(uint8_t*)0x7fff001fed2d = t198;
    *(uint8_t*)0x7fff001fed2c = t199;
    *(uint8_t*)0x7fff001fed2b = t200;
    *(uint8_t*)0x7fff001fed2a = t201;
    *(uint8_t*)0x7fff001fed29 = t202;
    *(uint64_t*)0x7fff001fed28 = v6627;

    // 0x182265454: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x82;
    *(uint8_t*)0x7fff001fede6 = 0x4b;
    *(uint8_t*)0x7fff001fede5 = 0xeb;
    *(uint8_t*)0x7fff001fede4 = 0xa1;
    *(uint8_t*)0x7fff001fede3 = 0xa5;
    *(uint8_t*)0x7fff001fede2 = 0x37;
    *(uint8_t*)0x7fff001fede1 = 0xa0;
    *(uint64_t*)0x7fff001fede0 = v6702;

    // 0x182265466: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x4a;
    *(uint8_t*)0x7fff001fedde = 0xaa;
    *(uint8_t*)0x7fff001feddd = 0x26;
    *(uint8_t*)0x7fff001feddc = 0xe6;
    *(uint8_t*)0x7fff001feddb = 0xa1;
    *(uint8_t*)0x7fff001fedda = 0x96;
    *(uint8_t*)0x7fff001fedd9 = 0x50;
    *(uint64_t*)0x7fff001fedd8 = v6719;

    // 0x182265480: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v6744;

    // 0x1822654bd: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6807;

    // 0x1822654df: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6868;

    // 0x182265501: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6911;

    // 0x18226551e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6952;

    // 0x182265537: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t203;
    *(uint8_t*)0x7fff001fed3e = t204;
    *(uint8_t*)0x7fff001fed3d = t205;
    *(uint8_t*)0x7fff001fed3c = t206;
    *(uint8_t*)0x7fff001fed3b = t207;
    *(uint8_t*)0x7fff001fed3a = t208;
    *(uint8_t*)0x7fff001fed39 = t209;
    *(uint64_t*)0x7fff001fed38 = v6975;

    // 0x182265564: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x25;
    *(uint8_t*)0x7fff001feda6 = 0x65;
    *(uint8_t*)0x7fff001feda5 = 0x89;
    *(uint8_t*)0x7fff001feda4 = 0x53;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x6b;
    *(uint8_t*)0x7fff001feda1 = 0xc6;
    *(uint64_t*)0x7fff001feda0 = v7022;

    // 0x18226556e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7041;

    // 0x18226557c: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7062;

    // 0x1822655aa: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7105;

    // 0x1822655c5: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7138;

    // 0x1822655e3: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7171;

    // 0x182265620: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7247;

    // 0x18226567a: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7338;

    // 0x1822656ac: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7399;

    // 0x1822656e5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7460;

    // 0x182265710: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7519;

    // 0x18226571c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7536;

    // 0x182265724: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7551;

    // 0x182265733: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7572;

    // 0x182265779: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = 0xb8;
    *(uint8_t*)0x7fff001fee46 = 0x82;
    *(uint8_t*)0x7fff001fee45 = 0x81;
    *(uint8_t*)0x7fff001fee44 = 0xd6;
    *(uint8_t*)0x7fff001fee43 = 0xd4;
    *(uint8_t*)0x7fff001fee42 = 0x47;
    *(uint8_t*)0x7fff001fee41 = 0xb9;
    *(uint64_t*)0x7fff001fee40 = v7652;

    // 0x18226577c: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t210;
    *(uint8_t*)0x7fff001fee4e = t211;
    *(uint8_t*)0x7fff001fee4d = t212;
    *(uint8_t*)0x7fff001fee4c = t213;
    *(uint8_t*)0x7fff001fee4b = t214;
    *(uint8_t*)0x7fff001fee4a = t215;
    *(uint8_t*)0x7fff001fee49 = t216;
    *(uint64_t*)0x7fff001fee48 = v7642;

    // 0x18226579c: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v7710;

    // 0x1822657e4: mov qword ptr [rbx + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t217;
    *(uint8_t*)0x7fff001fee96 = t218;
    *(uint8_t*)0x7fff001fee95 = t219;
    *(uint8_t*)0x7fff001fee94 = t220;
    *(uint8_t*)0x7fff001fee93 = t221;
    *(uint8_t*)0x7fff001fee92 = t222;
    *(uint8_t*)0x7fff001fee91 = t223;
    *(uint64_t*)0x7fff001fee90 = v7797;

    // 0x18226583b: mov qword ptr [rbx + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v7922;

    // 0x182265846: mov qword ptr [rbx + 0x148], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v7941;

    // 0x18226586a: mov qword ptr [rbx + 0x160], r15
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x9f;
    *(uint8_t*)0x7fff001fefa2 = 0x33;
    *(uint8_t*)0x7fff001fefa1 = 0x74;
    *(uint64_t*)0x7fff001fefa0 = v7986;

    // 0x1822658ad: mov qword ptr [rbx + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = 0x25;
    *(uint8_t*)0x7fff001fefae = 0x65;
    *(uint8_t*)0x7fff001fefad = 0x89;
    *(uint8_t*)0x7fff001fefac = 0x53;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x6b;
    *(uint8_t*)0x7fff001fefa9 = 0xc6;
    *(uint64_t*)0x7fff001fefa8 = v8083;

    // 0x1822658c3: mov qword ptr [rbx + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xde;
    *(uint8_t*)0x7fff001fefca = 0x9c;
    *(uint8_t*)0x7fff001fefc9 = 0xdd;
    *(uint64_t*)0x7fff001fefc8 = v8118;

    // 0x1822658e5: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x88;
    *(uint8_t*)0x7fff001fefde = 0xdf;
    *(uint8_t*)0x7fff001fefdd = 0x34;
    *(uint8_t*)0x7fff001fefdc = 0x97;
    *(uint8_t*)0x7fff001fefdb = 0x24;
    *(uint8_t*)0x7fff001fefda = 0xb5;
    *(uint8_t*)0x7fff001fefd9 = 0x76;
    *(uint64_t*)0x7fff001fefd8 = v8163;

    // 0x182225014: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x50;
    *(uint64_t*)0x7fff001fee38 = 0x182225019;

    // 0x182225021: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x50;
    *(uint64_t*)0x7fff001feff8 = 0x182225026;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t224;
    *(uint8_t*)0x7fff001feff6 = t225;
    *(uint8_t*)0x7fff001feff5 = t226;
    *(uint8_t*)0x7fff001feff4 = t227;
    *(uint8_t*)0x7fff001feff3 = t228;
    *(uint8_t*)0x7fff001feff2 = t229;
    *(uint8_t*)0x7fff001feff1 = t230;
    *(uint64_t*)0x7fff001feff0 = v8334;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t231;
    *(uint8_t*)0x7fff001fefee = t232;
    *(uint8_t*)0x7fff001fefed = t233;
    *(uint8_t*)0x7fff001fefec = t234;
    *(uint8_t*)0x7fff001fefeb = t235;
    *(uint8_t*)0x7fff001fefea = t236;
    *(uint8_t*)0x7fff001fefe9 = t237;
    *(uint64_t*)0x7fff001fefe8 = v8324;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t238;
    *(uint8_t*)0x7fff001fefe6 = t239;
    *(uint8_t*)0x7fff001fefe5 = t240;
    *(uint8_t*)0x7fff001fefe4 = t241;
    *(uint8_t*)0x7fff001fefe3 = t242;
    *(uint8_t*)0x7fff001fefe2 = t243;
    *(uint8_t*)0x7fff001fefe1 = t244;
    *(uint64_t*)0x7fff001fefe0 = v8290;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v8346;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = 0x141801000494615;
```
