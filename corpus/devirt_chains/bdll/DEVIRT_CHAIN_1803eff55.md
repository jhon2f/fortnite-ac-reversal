# Devirtualized pseudocode — chain bdll_1803eff55

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803eff55` |
| seed | `0x2faf2af371469891` |
| insns_emulated | `3140` |
| expected_insns | `430` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x53a4eff2cd5b227e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 472 |
| raw mem_writes | 6012 |
| stmts after lifting | 1360 |
| constant-only writes before fold | 848 |
| constant-only writes after fold  | 848 |
| byte-stores coalesced | 75 |
| stmts killed by DCE | 390 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x53a4eff2cd5b2280
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2828)
    t2 = (v2830 + v2821)
    t3 = (v2886 + v2838)
    t4 = (v3150 ^ v3102)
    t5 = (v4413 - v4411)
    t6 = (v4427 - v4429)
    t7 = -(v4411)
    t8 = (v4330 - v4429)
    t9 = (v4550 + v4542)
   t10 = (v4583 - v4411)
   t11 = (v4906 * v4904)
   t12 = (v4912 >> 0x20)
   t13 = (v4921 >> 0x3c)
   t14 = (v4914 >> (zext<64>(extract<7:0>(v4923)) & 0x3f))
   t15 = (v4930 ^ v4908)
   t16 = (v4939 * v4904)
   t17 = (v4946 ^ v4902)
   t18 = (v4957 * v4950)
   t19 = -(v4959)
   t20 = (v4975 * v4950)
   t21 = -(v4977)
   t22 = (v4993 * v4950)
   t23 = -(v4995)
   t24 = (v5011 * v4950)
   t25 = (v5017 ^ v4902)
   t26 = (v5019 ^ v5013)
   t27 = (v5033 * v4950)
   t28 = (v5039 - v5035)
   t29 = extract<63:56>(v2059)
   t30 = extract<55:48>(v2059)
   t31 = extract<47:40>(v2059)
   t32 = extract<39:32>(v2059)
   t33 = extract<31:24>(v2059)
   t34 = extract<23:16>(v2059)
   t35 = extract<15:8>(v2059)
   t36 = extract<63:56>(v2050)
   t37 = extract<55:48>(v2050)
   t38 = extract<47:40>(v2050)
   t39 = extract<39:32>(v2050)
   t40 = extract<31:24>(v2050)
   t41 = extract<23:16>(v2050)
   t42 = extract<15:8>(v2050)
   t43 = extract<63:56>(v2056)
   t44 = extract<55:48>(v2056)
   t45 = extract<47:40>(v2056)
   t46 = extract<39:32>(v2056)
   t47 = extract<31:24>(v2056)
   t48 = extract<23:16>(v2056)
   t49 = extract<15:8>(v2056)
   t50 = extract<63:56>(v2048)
   t51 = extract<55:48>(v2048)
   t52 = extract<47:40>(v2048)
   t53 = extract<39:32>(v2048)
   t54 = extract<31:24>(v2048)
   t55 = extract<23:16>(v2048)
   t56 = extract<15:8>(v2048)
   t57 = extract<63:56>(v2049)
   t58 = extract<55:48>(v2049)
   t59 = extract<47:40>(v2049)
   t60 = extract<39:32>(v2049)
   t61 = extract<31:24>(v2049)
   t62 = extract<23:16>(v2049)
   t63 = extract<15:8>(v2049)
   t64 = extract<63:56>(v2055)
   t65 = extract<55:48>(v2055)
   t66 = extract<47:40>(v2055)
   t67 = extract<39:32>(v2055)
   t68 = extract<31:24>(v2055)
   t69 = extract<23:16>(v2055)
   t70 = extract<15:8>(v2055)
   t71 = extract<63:56>(v2054)
   t72 = extract<55:48>(v2054)
   t73 = extract<47:40>(v2054)
   t74 = extract<39:32>(v2054)
   t75 = extract<31:24>(v2054)
   t76 = extract<23:16>(v2054)
   t77 = extract<15:8>(v2054)
   t78 = extract<63:56>(v2051)
   t79 = extract<55:48>(v2051)
   t80 = extract<47:40>(v2051)
   t81 = extract<39:32>(v2051)
   t82 = extract<31:24>(v2051)
   t83 = extract<23:16>(v2051)
   t84 = extract<15:8>(v2051)
   t85 = extract<63:56>(v2247)
   t86 = extract<55:48>(v2247)
   t87 = extract<47:40>(v2247)
   t88 = extract<39:32>(v2247)
   t89 = extract<31:24>(v2247)
   t90 = extract<23:16>(v2247)
   t91 = extract<15:8>(v2247)
   t92 = extract<63:56>(v2058)
   t93 = extract<55:48>(v2058)
   t94 = extract<47:40>(v2058)
   t95 = extract<39:32>(v2058)
   t96 = extract<31:24>(v2058)
   t97 = extract<23:16>(v2058)
   t98 = extract<15:8>(v2058)
   t99 = extract<63:56>(v2053)
  t100 = extract<55:48>(v2053)
  t101 = extract<47:40>(v2053)
  t102 = extract<39:32>(v2053)
  t103 = extract<31:24>(v2053)
  t104 = extract<23:16>(v2053)
  t105 = extract<15:8>(v2053)
  t106 = extract<63:56>(v2057)
  t107 = extract<55:48>(v2057)
  t108 = extract<47:40>(v2057)
  t109 = extract<39:32>(v2057)
  t110 = extract<31:24>(v2057)
  t111 = extract<23:16>(v2057)
  t112 = extract<15:8>(v2057)
  t113 = extract<63:56>(v3102)
  t114 = extract<55:48>(v3102)
  t115 = extract<47:40>(v3102)
  t116 = extract<39:32>(v3102)
  t117 = extract<31:24>(v3102)
  t118 = extract<23:16>(v3102)
  t119 = extract<15:8>(v3102)
  t120 = extract<63:56>(v3152)
  t121 = extract<55:48>(v3152)
  t122 = extract<47:40>(v3152)
  t123 = extract<39:32>(v3152)
  t124 = extract<31:24>(v3152)
  t125 = extract<23:16>(v3152)
  t126 = extract<15:8>(v3152)
  t127 = extract<63:56>(v3183)
  t128 = extract<55:48>(v3183)
  t129 = extract<47:40>(v3183)
  t130 = extract<39:32>(v3183)
  t131 = extract<31:24>(v3183)
  t132 = extract<23:16>(v3183)
  t133 = extract<15:8>(v3183)
  t134 = extract<63:56>(v3196)
  t135 = extract<55:48>(v3196)
  t136 = extract<47:40>(v3196)
  t137 = extract<39:32>(v3196)
  t138 = extract<31:24>(v3196)
  t139 = extract<23:16>(v3196)
  t140 = extract<15:8>(v3196)
  t141 = extract<63:56>(v3209)
  t142 = extract<55:48>(v3209)
  t143 = extract<47:40>(v3209)
  t144 = extract<39:32>(v3209)
  t145 = extract<31:24>(v3209)
  t146 = extract<23:16>(v3209)
  t147 = extract<15:8>(v3209)
  t148 = extract<63:56>(v4500)
  t149 = extract<55:48>(v4500)
  t150 = extract<47:40>(v4500)
  t151 = extract<39:32>(v4500)
  t152 = extract<31:24>(v4500)
  t153 = extract<23:16>(v4500)
  t154 = extract<15:8>(v4500)
  t155 = extract<63:56>(v4564)
  t156 = extract<55:48>(v4564)
  t157 = extract<47:40>(v4564)
  t158 = extract<39:32>(v4564)
  t159 = extract<31:24>(v4564)
  t160 = extract<23:16>(v4564)
  t161 = extract<15:8>(v4564)
  t162 = extract<63:56>(v4597)
  t163 = extract<55:48>(v4597)
  t164 = extract<47:40>(v4597)
  t165 = extract<39:32>(v4597)
  t166 = extract<31:24>(v4597)
  t167 = extract<23:16>(v4597)
  t168 = extract<15:8>(v4597)
  t169 = extract<63:56>(v4778)
  t170 = extract<55:48>(v4778)
  t171 = extract<47:40>(v4778)
  t172 = extract<39:32>(v4778)
  t173 = extract<31:24>(v4778)
  t174 = extract<23:16>(v4778)
  t175 = extract<15:8>(v4778)
  t176 = extract<63:56>(v4782)
  t177 = extract<55:48>(v4782)
  t178 = extract<47:40>(v4782)
  t179 = extract<39:32>(v4782)
  t180 = extract<31:24>(v4782)
  t181 = extract<23:16>(v4782)
  t182 = extract<15:8>(v4782)
  t183 = extract<63:56>(v4798)
  t184 = extract<55:48>(v4798)
  t185 = extract<47:40>(v4798)
  t186 = extract<39:32>(v4798)
  t187 = extract<31:24>(v4798)
  t188 = extract<23:16>(v4798)
  t189 = extract<15:8>(v4798)
  t190 = extract<63:56>(v4756)
  t191 = extract<55:48>(v4756)
  t192 = extract<47:40>(v4756)
  t193 = extract<39:32>(v4756)
  t194 = extract<31:24>(v4756)
  t195 = extract<23:16>(v4756)
  t196 = extract<15:8>(v4756)
  t197 = extract<63:56>(v4790)
  t198 = extract<55:48>(v4790)
  t199 = extract<47:40>(v4790)
  t200 = extract<39:32>(v4790)
  t201 = extract<31:24>(v4790)
  t202 = extract<23:16>(v4790)
  t203 = extract<15:8>(v4790)
  t204 = extract<7:0>(v5035)
  t205 = (0x2 * extract<7:0>(v5035))
  t206 = (0x3 * extract<7:0>(v5035))
  t207 = (0x4 * extract<7:0>(v5035))
  t208 = (0x5 * extract<7:0>(v5035))
  t209 = (0x6 * extract<7:0>(v5035))
  t210 = (0x7 * extract<7:0>(v5035))
  t211 = (0x8 * extract<7:0>(v5035))
  t212 = (0x9 * extract<7:0>(v5035))
  t213 = (0xa * extract<7:0>(v5035))
  t214 = (0xb * extract<7:0>(v5035))
  t215 = (0xc * extract<7:0>(v5035))
  t216 = (0xd * extract<7:0>(v5035))
  t217 = (0xe * extract<7:0>(v5035))
  t218 = (0xf * extract<7:0>(v5035))
  t219 = (0x10 * extract<7:0>(v5035))
  t220 = (0x11 * extract<7:0>(v5035))
  t221 = (0x12 * extract<7:0>(v5035))
  t222 = (0x13 * extract<7:0>(v5035))
  t223 = (0x14 * extract<7:0>(v5035))
  t224 = (0x15 * extract<7:0>(v5035))
  t225 = (0x16 * extract<7:0>(v5035))
  t226 = (0x17 * extract<7:0>(v5035))
  t227 = (0x18 * extract<7:0>(v5035))
  t228 = (0x19 * extract<7:0>(v5035))
  t229 = (0x1a * extract<7:0>(v5035))
  t230 = (0x1b * extract<7:0>(v5035))
  t231 = (0x1c * extract<7:0>(v5035))
  t232 = (0x1d * extract<7:0>(v5035))
  t233 = (0x1e * extract<7:0>(v5035))
  t234 = (0x1f * extract<7:0>(v5035))
  t235 = (0x20 * extract<7:0>(v5035))
  t236 = (0x21 * extract<7:0>(v5035))
  t237 = (0x22 * extract<7:0>(v5035))
  t238 = (0x23 * extract<7:0>(v5035))
  t239 = (0x24 * extract<7:0>(v5035))
  t240 = (0x25 * extract<7:0>(v5035))
  t241 = (0x26 * extract<7:0>(v5035))
  t242 = (0x27 * extract<7:0>(v5035))
  t243 = (0x28 * extract<7:0>(v5035))
  t244 = (0x29 * extract<7:0>(v5035))
  t245 = (0x2a * extract<7:0>(v5035))
  t246 = (0x2b * extract<7:0>(v5035))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18136d1cb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181232e30: mov rbp, rsp
    rbp = v2770;

    // 0x181232e3a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x181232e42: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x181232e4a: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x181232e64: mov r11, rdx
    r11 = v2815;

    // 0x181232e78: sub rax, r13
    rax = t1;

    // 0x181232e7b: add rax, rcx
    rax = t2;

    // 0x181232e88: mov r8, r9
    r8 = v2794;

    // 0x181232e8b: xor r8, rdx
    r8 = v2846;

    // 0x181232e92: mov rcx, r8
    rcx = v2857;

    // 0x181232e99: mov rdi, r8
    rdi = v2857;

    // 0x181232ead: add rsi, rax
    rsi = t3;

    // 0x181232ec1: mov r8, r9
    r8 = v2794;

    // 0x181232ec4: xor r8, rax
    r8 = v2907;

    // 0x181232ecb: mov rcx, r8
    rcx = v2918;

    // 0x181232ed2: mov rdx, r8
    rdx = v2918;

    // 0x181232efa: mov r14, r9
    r14 = v2794;

    // 0x181232efd: xor r9, r8
    r9 = v2967;

    // 0x181232f04: mov rcx, r9
    rcx = v2978;

    // 0x181232f0b: mov r10, r9
    r10 = v2978;

    // 0x181232f39: mov r9, r14
    r9 = v2969;

    // 0x181232f3c: xor r9, r8
    r9 = v3042;

    // 0x181232f43: mov rcx, r9
    rcx = v3053;

    // 0x181232f4a: mov r10, r9
    r10 = v3053;

    // 0x181232f51: mov r15, qword ptr [r12]
    r15 = v2710;

    // 0x181232f5f: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x181232f87: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x181232f8c: xor r8, r9
    r8 = t4;

    // 0x181232f93: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x181232f9c: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x181232fa5: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x181232fb1: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x181232fc5: mov rsi, r12
    rsi = v3233;

    // 0x181232fe6: mov r8, r14
    r8 = v2969;

    // 0x181232fe9: xor r8, rdi
    r8 = v3276;

    // 0x181232ff0: mov rcx, r8
    rcx = v3287;

    // 0x181232ff7: mov r10, r8
    r10 = v3287;

    // 0x181233030: mov r11, rbx
    r11 = v2796;

    // 0x181233056: mov r8, r14
    r8 = v2969;

    // 0x181233059: xor r8, rsi
    r8 = v3399;

    // 0x181233060: mov rcx, r8
    rcx = v3410;

    // 0x181233067: mov rdi, r8
    rdi = v3410;

    // 0x181233082: mov r10, r14
    r10 = v2969;

    // 0x181233085: xor r10, r8
    r10 = v3450;

    // 0x18123308c: mov rcx, r10
    rcx = v3461;

    // 0x181233093: mov rsi, r10
    rsi = v3461;

    // 0x1812330b1: mov r10, r14
    r10 = v2969;

    // 0x1812330b4: xor r10, r8
    r10 = v3508;

    // 0x1812330bb: mov rcx, r10
    rcx = v3519;

    // 0x1812330c2: mov rbx, r10
    rbx = v3519;

    // 0x18123310b: sub r9, rax
    r9 = v3617;

    // 0x18123312d: mov r10, r14
    r10 = v2969;

    // 0x181233130: xor r10, rdi
    r10 = v3648;

    // 0x181233137: mov rcx, r10
    rcx = v3670;

    // 0x18123313e: mov r13, r10
    r13 = v3670;

    // 0x18123317f: mov r10, r14
    r10 = v2969;

    // 0x181233182: xor r10, rdx
    r10 = v3758;

    // 0x181233189: mov rcx, r10
    rcx = v3769;

    // 0x181233190: mov rdi, r10
    rdi = v3769;

    // 0x181233197: shr rdi, cl
    rdi = v3784;

    // 0x1812331a4: add r9, rax
    r9 = v3360;

    // 0x1812331a7: sub rdi, r9
    rdi = v3809;

    // 0x1812331b4: mov rsi, r12
    rsi = v3233;

    // 0x1812331b7: xor rsi, rax
    rsi = v3832;

    // 0x1812331be: mov rcx, rsi
    rcx = v3843;

    // 0x1812331c5: mov rdx, rsi
    rdx = v3843;

    // 0x1812331ed: mov rdi, r12
    rdi = v3233;

    // 0x1812331f0: xor rdi, rsi
    rdi = v3893;

    // 0x1812331f7: mov rcx, rdi
    rcx = v3904;

    // 0x1812331fe: mov rax, rdi
    rax = v3904;

    // 0x18123321c: mov rdi, r12
    rdi = v3233;

    // 0x18123321f: xor rdi, rsi
    rdi = v3951;

    // 0x181233226: mov rcx, rdi
    rcx = v3962;

    // 0x18123322d: mov r13, rdi
    r13 = v3962;

    // 0x181233262: mov r11, qword ptr [rbp - 0x30]
    r11 = v2817;

    // 0x181233277: sub rdi, r8
    rdi = v4044;

    // 0x181233292: mov r14, r12
    r14 = v3233;

    // 0x181233295: xor r14, rsi
    r14 = v4069;

    // 0x18123329c: mov rcx, r14
    rcx = v4080;

    // 0x1812332a3: mov r10, r14
    r10 = v4080;

    // 0x1812332ce: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3245;

    // 0x1812332ee: mov r14, r12
    r14 = v3233;

    // 0x1812332f1: xor r14, rsi
    r14 = v4179;

    // 0x1812332f8: mov rcx, r14
    rcx = v4190;

    // 0x1812332ff: mov rax, r14
    rax = v4190;

    // 0x181233320: sub rax, r9
    rax = v4230;

    // 0x181233323: sub rax, rbx
    rax = v4247;

    // 0x181233326: sub rax, rdi
    rax = v4255;

    // 0x181233336: add r8, qword ptr [rbp - 0x18]
    r8 = v3075;

    // 0x18123333a: add r8, rdi
    r8 = v4281;

    // 0x18123334e: add r10, rdx
    r10 = v4299;

    // 0x181233351: or r15, qword ptr [rbp - 0x38]
    r15 = v3604;

    // 0x18123335f: mov rax, qword ptr [rbp - 0x20]
    rax = v3366;

    // 0x18123336d: mov rax, qword ptr [rbp - 0x28]
    rax = v3740;

    // 0x181233371: or r15, rax
    r15 = v4348;

    // 0x18123337a: or rdx, rax
    rdx = v4359;

    // 0x181233387: imul r9, rdx
    r9 = v4373;

    // 0x18123339c: sub r9, rdi
    r9 = v4375;

    // 0x1812333ac: mov r9, qword ptr [rbp - 0x60]
    r9 = v3152;

    // 0x1812333b0: mov rax, qword ptr [rbp - 0x48]
    rax = v3183;

    // 0x1812333b4: sub rax, r9
    rax = t5;

    // 0x1812333bb: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3196;

    // 0x1812333bf: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3209;

    // 0x1812333c3: sub rbx, rcx
    rbx = t6;

    // 0x1812333ca: or r15, r13
    r15 = v4054;

    // 0x1812333cd: or r15, r11
    r15 = v4172;

    // 0x1812333d8: or r11, r13
    r11 = v4054;

    // 0x1812333db: sub r12, r9
    r12 = t7;

    // 0x1812333de: sub r12, rax
    r12 = v4472;

    // 0x1812333e1: add rax, r9
    rax = v4411;

    // 0x1812333e8: add r12, rax
    r12 = v4488;

    // 0x1812333eb: mov r13, qword ptr [rbp - 0x68]
    r13 = v2673;

    // 0x1812333f7: sub rsi, rcx
    rsi = t8;

    // 0x1812333fa: lea r12, [rbx + rcx]
    r12 = v4429;

    // 0x1812333fe: sub rsi, rbx
    rsi = v4532;

    // 0x18123340b: add rbx, rsi
    rbx = t9;

    // 0x181233412: add rbx, r12
    rbx = v4540;

    // 0x18123341c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3102;

    // 0x181233420: sub rsi, r9
    rsi = t10;

    // 0x181233427: add r15, r9
    r15 = v4411;

    // 0x181233431: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2969;

    // 0x181233435: mov rax, qword ptr [rbp - 0x10]
    rax = v4155;

    // 0x181233439: sub rax, rsi
    rax = v4618;

    // 0x181233440: add rax, rsi
    rax = v4616;

    // 0x181233458: add rsi, r14
    rsi = v4653;

    // 0x181233462: mov r12, r13
    r12 = v4508;

    // 0x18123346f: imul rax, rdx
    rax = v4682;

    // 0x181233477: add rdi, rax
    rdi = v4688;

    // 0x18123347a: add rdi, r8
    rdi = v4696;

    // 0x181233494: pop rbp
    rbp = v2057;

    // 0x1803a3616: mov rsp, r12
    rsp = v4680;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4500;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v4564;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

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
    rsi = v4597;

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
    rax = v4632;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v4770;

    // 0x180198970: mov r8, rcx
    r8 = v4770;

    // 0x180198973: imul r8, rax
    r8 = t11;

    // 0x180198977: mov r14, r8
    r14 = v4908;

    // 0x18019897a: shr r14, 0x20
    r14 = t12;

    // 0x18019897e: mov rcx, r8
    rcx = v4908;

    // 0x180198981: shr rcx, 0x3c
    rcx = t13;

    // 0x180198985: shr r14, cl
    r14 = t14;

    // 0x180198988: mov rsi, rdx
    rsi = v4772;

    // 0x18019898b: xor r14, r8
    r14 = t15;

    // 0x18019898e: imul r14, rax
    r14 = t16;

    // 0x180198992: xor r14, rdi
    r14 = t17;

    // 0x18019899f: imul rax, r14
    rax = t18;

    // 0x1801989aa: neg rax
    rax = t19;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t20;

    // 0x1801989c6: neg rax
    rax = t21;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t22;

    // 0x1801989e2: neg rax
    rax = t23;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t24;

    // 0x180198a01: xor r8, rdi
    r8 = t25;

    // 0x180198a04: xor r8, rax
    r8 = t26;

    // 0x180198a11: imul rax, r14
    rax = t27;

    // 0x180198a1c: sub r9, rax
    r9 = t28;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t29;
    *(uint8_t*)0x7fff001fee4e = t30;
    *(uint8_t*)0x7fff001fee4d = t31;
    *(uint8_t*)0x7fff001fee4c = t32;
    *(uint8_t*)0x7fff001fee4b = t33;
    *(uint8_t*)0x7fff001fee4a = t34;
    *(uint8_t*)0x7fff001fee49 = t35;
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
    *(uint8_t*)0x7fff001fee7f = t36;
    *(uint8_t*)0x7fff001fee7e = t37;
    *(uint8_t*)0x7fff001fee7d = t38;
    *(uint8_t*)0x7fff001fee7c = t39;
    *(uint8_t*)0x7fff001fee7b = t40;
    *(uint8_t*)0x7fff001fee7a = t41;
    *(uint8_t*)0x7fff001fee79 = t42;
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
    *(uint8_t*)0x7fff001fee27 = t43;
    *(uint8_t*)0x7fff001fee26 = t44;
    *(uint8_t*)0x7fff001fee25 = t45;
    *(uint8_t*)0x7fff001fee24 = t46;
    *(uint8_t*)0x7fff001fee23 = t47;
    *(uint8_t*)0x7fff001fee22 = t48;
    *(uint8_t*)0x7fff001fee21 = t49;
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
    *(uint8_t*)0x7fff001feebf = t50;
    *(uint8_t*)0x7fff001feebe = t51;
    *(uint8_t*)0x7fff001feebd = t52;
    *(uint8_t*)0x7fff001feebc = t53;
    *(uint8_t*)0x7fff001feebb = t54;
    *(uint8_t*)0x7fff001feeba = t55;
    *(uint8_t*)0x7fff001feeb9 = t56;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t57;
    *(uint8_t*)0x7fff001feec6 = t58;
    *(uint8_t*)0x7fff001feec5 = t59;
    *(uint8_t*)0x7fff001feec4 = t60;
    *(uint8_t*)0x7fff001feec3 = t61;
    *(uint8_t*)0x7fff001feec2 = t62;
    *(uint8_t*)0x7fff001feec1 = t63;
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
    *(uint8_t*)0x7fff001feee7 = t64;
    *(uint8_t*)0x7fff001feee6 = t65;
    *(uint8_t*)0x7fff001feee5 = t66;
    *(uint8_t*)0x7fff001feee4 = t67;
    *(uint8_t*)0x7fff001feee3 = t68;
    *(uint8_t*)0x7fff001feee2 = t69;
    *(uint8_t*)0x7fff001feee1 = t70;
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
    *(uint8_t*)0x7fff001feeff = t71;
    *(uint8_t*)0x7fff001feefe = t72;
    *(uint8_t*)0x7fff001feefd = t73;
    *(uint8_t*)0x7fff001feefc = t74;
    *(uint8_t*)0x7fff001feefb = t75;
    *(uint8_t*)0x7fff001feefa = t76;
    *(uint8_t*)0x7fff001feef9 = t77;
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
    *(uint8_t*)0x7fff001fef0f = t78;
    *(uint8_t*)0x7fff001fef0e = t79;
    *(uint8_t*)0x7fff001fef0d = t80;
    *(uint8_t*)0x7fff001fef0c = t81;
    *(uint8_t*)0x7fff001fef0b = t82;
    *(uint8_t*)0x7fff001fef0a = t83;
    *(uint8_t*)0x7fff001fef09 = t84;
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
    *(uint8_t*)0x7fff001fef37 = t85;
    *(uint8_t*)0x7fff001fef36 = t86;
    *(uint8_t*)0x7fff001fef35 = t87;
    *(uint8_t*)0x7fff001fef34 = t88;
    *(uint8_t*)0x7fff001fef33 = t89;
    *(uint8_t*)0x7fff001fef32 = t90;
    *(uint8_t*)0x7fff001fef31 = t91;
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
    *(uint8_t*)0x7fff001fef67 = t92;
    *(uint8_t*)0x7fff001fef66 = t93;
    *(uint8_t*)0x7fff001fef65 = t94;
    *(uint8_t*)0x7fff001fef64 = t95;
    *(uint8_t*)0x7fff001fef63 = t96;
    *(uint8_t*)0x7fff001fef62 = t97;
    *(uint8_t*)0x7fff001fef61 = t98;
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
    *(uint8_t*)0x7fff001fef7f = t99;
    *(uint8_t*)0x7fff001fef7e = t100;
    *(uint8_t*)0x7fff001fef7d = t101;
    *(uint8_t*)0x7fff001fef7c = t102;
    *(uint8_t*)0x7fff001fef7b = t103;
    *(uint8_t*)0x7fff001fef7a = t104;
    *(uint8_t*)0x7fff001fef79 = t105;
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
    *(uint8_t*)0x7fff001fefbf = t106;
    *(uint8_t*)0x7fff001fefbe = t107;
    *(uint8_t*)0x7fff001fefbd = t108;
    *(uint8_t*)0x7fff001fefbc = t109;
    *(uint8_t*)0x7fff001fefbb = t110;
    *(uint8_t*)0x7fff001fefba = t111;
    *(uint8_t*)0x7fff001fefb9 = t112;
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

    // 0x1803eff6c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18136d1dc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18136d1ed: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181232e2f: push rbp
    *(uint8_t*)0x7fff001fee37 = t106;
    *(uint8_t*)0x7fff001fee36 = t107;
    *(uint8_t*)0x7fff001fee35 = t108;
    *(uint8_t*)0x7fff001fee34 = t109;
    *(uint8_t*)0x7fff001fee33 = t110;
    *(uint8_t*)0x7fff001fee32 = t111;
    *(uint8_t*)0x7fff001fee31 = t112;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181232e5e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x84e56f08eab98502;

    // 0x181232f55: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x37;
    *(uint8_t*)0x7fff001fee1e = 0xd0;
    *(uint8_t*)0x7fff001fee1d = 0x5f;
    *(uint8_t*)0x7fff001fee1c = 0x4a;
    *(uint8_t*)0x7fff001fee1b = 0x6a;
    *(uint8_t*)0x7fff001fee1a = 0xac;
    *(uint8_t*)0x7fff001fee19 = 0xc2;
    *(uint64_t*)0x7fff001fee18 = v3075;

    // 0x181232f67: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t113;
    *(uint8_t*)0x7fff001fedc6 = t114;
    *(uint8_t*)0x7fff001fedc5 = t115;
    *(uint8_t*)0x7fff001fedc4 = t116;
    *(uint8_t*)0x7fff001fedc3 = t117;
    *(uint8_t*)0x7fff001fedc2 = t118;
    *(uint8_t*)0x7fff001fedc1 = t119;
    *(uint64_t*)0x7fff001fedc0 = v3102;

    // 0x181232f6b: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2817;

    // 0x181232f8f: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t120;
    *(uint8_t*)0x7fff001fedd6 = t121;
    *(uint8_t*)0x7fff001fedd5 = t122;
    *(uint8_t*)0x7fff001fedd4 = t123;
    *(uint8_t*)0x7fff001fedd3 = t124;
    *(uint8_t*)0x7fff001fedd2 = t125;
    *(uint8_t*)0x7fff001fedd1 = t126;
    *(uint64_t*)0x7fff001fedd0 = v3152;

    // 0x181232f98: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v3170;

    // 0x181232fa1: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t127;
    *(uint8_t*)0x7fff001fedee = t128;
    *(uint8_t*)0x7fff001feded = t129;
    *(uint8_t*)0x7fff001fedec = t130;
    *(uint8_t*)0x7fff001fedeb = t131;
    *(uint8_t*)0x7fff001fedea = t132;
    *(uint8_t*)0x7fff001fede9 = t133;
    *(uint64_t*)0x7fff001fede8 = v3183;

    // 0x181232fad: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t134;
    *(uint8_t*)0x7fff001fedde = t135;
    *(uint8_t*)0x7fff001feddd = t136;
    *(uint8_t*)0x7fff001feddc = t137;
    *(uint8_t*)0x7fff001feddb = t138;
    *(uint8_t*)0x7fff001fedda = t139;
    *(uint8_t*)0x7fff001fedd9 = t140;
    *(uint64_t*)0x7fff001fedd8 = v3196;

    // 0x181232fb9: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t141;
    *(uint8_t*)0x7fff001fede6 = t142;
    *(uint8_t*)0x7fff001fede5 = t143;
    *(uint8_t*)0x7fff001fede4 = t144;
    *(uint8_t*)0x7fff001fede3 = t145;
    *(uint8_t*)0x7fff001fede2 = t146;
    *(uint8_t*)0x7fff001fede1 = t147;
    *(uint64_t*)0x7fff001fede0 = v3209;

    // 0x181232fbd: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x181232fcf: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3245;

    // 0x181233018: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x71a0a2480ac03313;

    // 0x181233033: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe2dd3f0e8eb797d9;

    // 0x181233036: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x181233046: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe2dd3f0e8eb797da;

    // 0x1812330f3: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x3d;
    *(uint8_t*)0x7fff001fee16 = 0xbb;
    *(uint8_t*)0x7fff001fee15 = 0xf5;
    *(uint8_t*)0x7fff001fee14 = 0xb9;
    *(uint8_t*)0x7fff001fee13 = 0xb5;
    *(uint8_t*)0x7fff001fee12 = 0xf2;
    *(uint8_t*)0x7fff001fee11 = 0xc;
    *(uint64_t*)0x7fff001fee10 = v3366;

    // 0x1812330fd: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3604;

    // 0x181233129: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2969;

    // 0x18123315e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc3cea63d2f6cb021;

    // 0x181233171: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3740;

    // 0x1812332c7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf8c66bfeff11aa17;

    // 0x1812332d6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4155;

    // 0x1812333ef: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = 0x78;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0xa;
    *(uint8_t*)0x7fff001fee44 = 0x9b;
    *(uint8_t*)0x7fff001fee43 = 0x13;
    *(uint8_t*)0x7fff001fee42 = 0x7;
    *(uint8_t*)0x7fff001fee41 = 0xf;
    *(uint64_t*)0x7fff001fee40 = v4311;

    // 0x1812333f3: mov qword ptr [r13 + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t148;
    *(uint8_t*)0x7fff001feebe = t149;
    *(uint8_t*)0x7fff001feebd = t150;
    *(uint8_t*)0x7fff001feebc = t151;
    *(uint8_t*)0x7fff001feebb = t152;
    *(uint8_t*)0x7fff001feeba = t153;
    *(uint8_t*)0x7fff001feeb9 = t154;
    *(uint64_t*)0x7fff001feeb8 = v4500;

    // 0x181233415: mov qword ptr [r13 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t155;
    *(uint8_t*)0x7fff001feec6 = t156;
    *(uint8_t*)0x7fff001feec5 = t157;
    *(uint8_t*)0x7fff001feec4 = t158;
    *(uint8_t*)0x7fff001feec3 = t159;
    *(uint8_t*)0x7fff001feec2 = t160;
    *(uint8_t*)0x7fff001feec1 = t161;
    *(uint64_t*)0x7fff001feec0 = v4564;

    // 0x18123342a: mov qword ptr [r13 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t162;
    *(uint8_t*)0x7fff001fef66 = t163;
    *(uint8_t*)0x7fff001fef65 = t164;
    *(uint8_t*)0x7fff001fef64 = t165;
    *(uint8_t*)0x7fff001fef63 = t166;
    *(uint8_t*)0x7fff001fef62 = t167;
    *(uint8_t*)0x7fff001fef61 = t168;
    *(uint64_t*)0x7fff001fef60 = v4597;

    // 0x181233443: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v4632;

    // 0x18123345b: mov qword ptr [r13 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v4661;

    // 0x1803a3619: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x36;
    *(uint64_t*)0x7fff001fee38 = 0x1803a361e;

    // 0x1803a3626: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x36;
    *(uint64_t*)0x7fff001feff8 = 0x1803a362b;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t169;
    *(uint8_t*)0x7fff001feff6 = t170;
    *(uint8_t*)0x7fff001feff5 = t171;
    *(uint8_t*)0x7fff001feff4 = t172;
    *(uint8_t*)0x7fff001feff3 = t173;
    *(uint8_t*)0x7fff001feff2 = t174;
    *(uint8_t*)0x7fff001feff1 = t175;
    *(uint64_t*)0x7fff001feff0 = v4778;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t176;
    *(uint8_t*)0x7fff001fefee = t177;
    *(uint8_t*)0x7fff001fefed = t178;
    *(uint8_t*)0x7fff001fefec = t179;
    *(uint8_t*)0x7fff001fefeb = t180;
    *(uint8_t*)0x7fff001fefea = t181;
    *(uint8_t*)0x7fff001fefe9 = t182;
    *(uint64_t*)0x7fff001fefe8 = v4782;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t183;
    *(uint8_t*)0x7fff001fefe6 = t184;
    *(uint8_t*)0x7fff001fefe5 = t185;
    *(uint8_t*)0x7fff001fefe4 = t186;
    *(uint8_t*)0x7fff001fefe3 = t187;
    *(uint8_t*)0x7fff001fefe2 = t188;
    *(uint8_t*)0x7fff001fefe1 = t189;
    *(uint64_t*)0x7fff001fefe0 = v4798;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t190;
    *(uint8_t*)0x7fff001fefde = t191;
    *(uint8_t*)0x7fff001fefdd = t192;
    *(uint8_t*)0x7fff001fefdc = t193;
    *(uint8_t*)0x7fff001fefdb = t194;
    *(uint8_t*)0x7fff001fefda = t195;
    *(uint8_t*)0x7fff001fefd9 = t196;
    *(uint64_t*)0x7fff001fefd8 = v4756;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t197;
    *(uint8_t*)0x7fff001fefd6 = t198;
    *(uint8_t*)0x7fff001fefd5 = t199;
    *(uint8_t*)0x7fff001fefd4 = t200;
    *(uint8_t*)0x7fff001fefd3 = t201;
    *(uint8_t*)0x7fff001fefd2 = t202;
    *(uint8_t*)0x7fff001fefd1 = t203;
    *(uint64_t*)0x7fff001fefd0 = v4790;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x53a4eff2cd5b0e26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t204;
    *(uint8_t*)0x0 = t204;

    // 0x53a4eff2cd5b0e28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t205;
    *(uint8_t*)0x0 = t205;

    // 0x53a4eff2cd5b0e2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t206;
    *(uint8_t*)0x0 = t206;

    // 0x53a4eff2cd5b0e2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t207;
    *(uint8_t*)0x0 = t207;

    // 0x53a4eff2cd5b0e2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t208;
    *(uint8_t*)0x0 = t208;

    // 0x53a4eff2cd5b0e30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t209;
    *(uint8_t*)0x0 = t209;

    // 0x53a4eff2cd5b0e32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t210;
    *(uint8_t*)0x0 = t210;

    // 0x53a4eff2cd5b0e34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t211;
    *(uint8_t*)0x0 = t211;

    // 0x53a4eff2cd5b0e36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t212;
    *(uint8_t*)0x0 = t212;

    // 0x53a4eff2cd5b0e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t213;
    *(uint8_t*)0x0 = t213;

    // 0x53a4eff2cd5b0e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t214;
    *(uint8_t*)0x0 = t214;

    // 0x53a4eff2cd5b0e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t215;
    *(uint8_t*)0x0 = t215;

    // 0x53a4eff2cd5b0e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t216;
    *(uint8_t*)0x0 = t216;

    // 0x53a4eff2cd5b0e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t217;
    *(uint8_t*)0x0 = t217;

    // 0x53a4eff2cd5b0e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t218;
    *(uint8_t*)0x0 = t218;

    // 0x53a4eff2cd5b0e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t219;
    *(uint8_t*)0x0 = t219;

    // 0x53a4eff2cd5b0e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t220;
    *(uint8_t*)0x0 = t220;

    // 0x53a4eff2cd5b0e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t221;
    *(uint8_t*)0x0 = t221;

    // 0x53a4eff2cd5b0e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t222;
    *(uint8_t*)0x0 = t222;

    // 0x53a4eff2cd5b0e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t223;
    *(uint8_t*)0x0 = t223;

    // 0x53a4eff2cd5b0e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t224;
    *(uint8_t*)0x0 = t224;

    // 0x53a4eff2cd5b0e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t225;
    *(uint8_t*)0x0 = t225;

    // 0x53a4eff2cd5b0e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t226;
    *(uint8_t*)0x0 = t226;

    // 0x53a4eff2cd5b0e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t227;
    *(uint8_t*)0x0 = t227;

    // 0x53a4eff2cd5b0e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t228;
    *(uint8_t*)0x0 = t228;

    // 0x53a4eff2cd5b0e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t229;
    *(uint8_t*)0x0 = t229;

    // 0x53a4eff2cd5b0e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t230;
    *(uint8_t*)0x0 = t230;

    // 0x53a4eff2cd5b0e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t231;
    *(uint8_t*)0x0 = t231;

    // 0x53a4eff2cd5b0e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t232;
    *(uint8_t*)0x0 = t232;

    // 0x53a4eff2cd5b0e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t233;
    *(uint8_t*)0x0 = t233;

    // 0x53a4eff2cd5b0e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t234;
    *(uint8_t*)0x0 = t234;

    // 0x53a4eff2cd5b0e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t235;
    *(uint8_t*)0x0 = t235;

    // 0x53a4eff2cd5b0e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t236;
    *(uint8_t*)0x0 = t236;

    // 0x53a4eff2cd5b0e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t237;
    *(uint8_t*)0x0 = t237;

    // 0x53a4eff2cd5b0e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t238;
    *(uint8_t*)0x0 = t238;

    // 0x53a4eff2cd5b0e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t239;
    *(uint8_t*)0x0 = t239;

    // 0x53a4eff2cd5b0e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t240;
    *(uint8_t*)0x0 = t240;

    // 0x53a4eff2cd5b0e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t241;
    *(uint8_t*)0x0 = t241;

    // 0x53a4eff2cd5b0e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t242;
    *(uint8_t*)0x0 = t242;

    // 0x53a4eff2cd5b0e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t243;
    *(uint8_t*)0x0 = t243;

    // 0x53a4eff2cd5b0e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t244;
    *(uint8_t*)0x0 = t244;

    // 0x53a4eff2cd5b0e78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t245;
    *(uint8_t*)0x0 = t245;

    // 0x53a4eff2cd5b0e7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t246;
    *(uint8_t*)0x0 = t246;
```
