# Devirtualized pseudocode — chain adll_182221a61

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182221a61` |
| seed | `0x2ad98bbad3bac258` |
| insns_emulated | `988` |
| expected_insns | `897` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 888 |
| raw mem_writes | 1077 |
| stmts after lifting | 1965 |
| constant-only writes before fold | 1262 |
| constant-only writes after fold  | 1262 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 608 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xa9d7f0cefc9ea526
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2908 - v2906)
    t2 = (v3326 - v2906)
    t3 = (v2857 - v2906)
    t4 = (v3914 + v3904)
    t5 = (v3940 + v3932)
    t6 = (v3958 + v3904)
    t7 = (v2906 + v3986)
    t8 = (v3965 - v3986)
    t9 = (v4006 + v3998)
   t10 = (v5847 - v5845)
   t11 = (v5849 - v5838)
   t12 = (v5867 + v5865)
   t13 = (v6013 + v5950)
   t14 = (v6115 - v6113)
   t15 = (v6131 - v6113)
   t16 = (v6113 + v6153)
   t17 = (v6117 - v6153)
   t18 = -(v6153)
   t19 = (v6161 + v6187)
   t20 = (v6169 - v6187)
   t21 = (v6177 - v6187)
   t22 = (v6223 + v6247)
   t23 = (v6239 - v6247)
   t24 = (v6303 - v6305)
   t25 = (v6307 - v6296)
   t26 = (v6325 + v6323)
   t27 = (v6335 + v6349)
   t28 = (v6376 - v6378)
   t29 = (v6349 - v6378)
   t30 = -(v6404)
   t31 = (v6404 + v6420)
   t32 = (v6424 - v6420)
   t33 = (v6380 - v6448)
   t34 = (v6432 + v6466)
   t35 = (v6456 - v6466)
   t36 = (v6440 - v6466)
   t37 = (v6500 + v6524)
   t38 = (v6516 - v6524)
   t39 = (v6575 - v6613)
   t40 = (v6621 - v6667)
   t41 = (v6727 - v6735)
   t42 = (v6788 - v6786)
   t43 = (v6810 - v6802)
   t44 = (v6824 - v6802)
   t45 = (v6802 + v6820)
   t46 = (v6826 - v6820)
   t47 = (v6790 - v6850)
   t48 = (v6834 + v6870)
   t49 = (v6858 - v6870)
   t50 = (v6842 - v6870)
   t51 = (v6972 + v6996)
   t52 = (v7008 - v6996)
   t53 = (v7485 * v7483)
   t54 = (v7491 >> 0x20)
   t55 = (v7500 >> 0x3c)
   t56 = (v7493 >> (zext<64>(extract<7:0>(v7502)) & 0x3f))
   t57 = (v7509 ^ v7487)
   t58 = (v7516 * v7483)
   t59 = (v7523 ^ v7375)
   t60 = (v7534 * v7527)
   t61 = (v7540 ^ v7536)
   t62 = (v7527 * v7557)
   t63 = (v7563 ^ v7559)
   t64 = (v7582 * v7481)
   t65 = extract<127:64>((zext<?>(v7582) * 0x142a5d4e))
   t66 = extract<63:0>(bvudiv(concat(v7585, v7584), zext<?>(v7385)))
   t67 = extract<63:0>(bvurem(concat(v7585, v7584), zext<?>(v7385)))
   t68 = extract<63:56>(v2056)
   t69 = extract<55:48>(v2056)
   t70 = extract<47:40>(v2056)
   t71 = extract<39:32>(v2056)
   t72 = extract<31:24>(v2056)
   t73 = extract<23:16>(v2056)
   t74 = extract<15:8>(v2056)
   t75 = extract<63:56>(v2055)
   t76 = extract<55:48>(v2055)
   t77 = extract<47:40>(v2055)
   t78 = extract<39:32>(v2055)
   t79 = extract<31:24>(v2055)
   t80 = extract<23:16>(v2055)
   t81 = extract<15:8>(v2055)
   t82 = extract<63:56>(v2049)
   t83 = extract<55:48>(v2049)
   t84 = extract<47:40>(v2049)
   t85 = extract<39:32>(v2049)
   t86 = extract<31:24>(v2049)
   t87 = extract<23:16>(v2049)
   t88 = extract<15:8>(v2049)
   t89 = extract<63:56>(v2053)
   t90 = extract<55:48>(v2053)
   t91 = extract<47:40>(v2053)
   t92 = extract<39:32>(v2053)
   t93 = extract<31:24>(v2053)
   t94 = extract<23:16>(v2053)
   t95 = extract<15:8>(v2053)
   t96 = extract<63:56>(v2054)
   t97 = extract<55:48>(v2054)
   t98 = extract<47:40>(v2054)
   t99 = extract<39:32>(v2054)
  t100 = extract<31:24>(v2054)
  t101 = extract<23:16>(v2054)
  t102 = extract<15:8>(v2054)
  t103 = extract<63:56>(v2050)
  t104 = extract<55:48>(v2050)
  t105 = extract<47:40>(v2050)
  t106 = extract<39:32>(v2050)
  t107 = extract<31:24>(v2050)
  t108 = extract<23:16>(v2050)
  t109 = extract<15:8>(v2050)
  t110 = extract<63:56>(v2059)
  t111 = extract<55:48>(v2059)
  t112 = extract<47:40>(v2059)
  t113 = extract<39:32>(v2059)
  t114 = extract<31:24>(v2059)
  t115 = extract<23:16>(v2059)
  t116 = extract<15:8>(v2059)
  t117 = extract<63:56>(v2058)
  t118 = extract<55:48>(v2058)
  t119 = extract<47:40>(v2058)
  t120 = extract<39:32>(v2058)
  t121 = extract<31:24>(v2058)
  t122 = extract<23:16>(v2058)
  t123 = extract<15:8>(v2058)
  t124 = extract<63:56>(v2057)
  t125 = extract<55:48>(v2057)
  t126 = extract<47:40>(v2057)
  t127 = extract<39:32>(v2057)
  t128 = extract<31:24>(v2057)
  t129 = extract<23:16>(v2057)
  t130 = extract<15:8>(v2057)
  t131 = extract<63:56>(v2048)
  t132 = extract<55:48>(v2048)
  t133 = extract<47:40>(v2048)
  t134 = extract<39:32>(v2048)
  t135 = extract<31:24>(v2048)
  t136 = extract<23:16>(v2048)
  t137 = extract<15:8>(v2048)
  t138 = extract<63:56>(v2051)
  t139 = extract<55:48>(v2051)
  t140 = extract<47:40>(v2051)
  t141 = extract<39:32>(v2051)
  t142 = extract<31:24>(v2051)
  t143 = extract<23:16>(v2051)
  t144 = extract<15:8>(v2051)
  t145 = extract<63:56>(v2805)
  t146 = extract<55:48>(v2805)
  t147 = extract<47:40>(v2805)
  t148 = extract<39:32>(v2805)
  t149 = extract<31:24>(v2805)
  t150 = extract<23:16>(v2805)
  t151 = extract<15:8>(v2805)
  t152 = extract<63:56>(v2831)
  t153 = extract<55:48>(v2831)
  t154 = extract<47:40>(v2831)
  t155 = extract<39:32>(v2831)
  t156 = extract<31:24>(v2831)
  t157 = extract<23:16>(v2831)
  t158 = extract<15:8>(v2831)
  t159 = extract<63:56>(v2844)
  t160 = extract<55:48>(v2844)
  t161 = extract<47:40>(v2844)
  t162 = extract<39:32>(v2844)
  t163 = extract<31:24>(v2844)
  t164 = extract<23:16>(v2844)
  t165 = extract<15:8>(v2844)
  t166 = extract<63:56>(v2859)
  t167 = extract<55:48>(v2859)
  t168 = extract<47:40>(v2859)
  t169 = extract<39:32>(v2859)
  t170 = extract<31:24>(v2859)
  t171 = extract<23:16>(v2859)
  t172 = extract<15:8>(v2859)
  t173 = extract<63:56>(v2872)
  t174 = extract<55:48>(v2872)
  t175 = extract<47:40>(v2872)
  t176 = extract<39:32>(v2872)
  t177 = extract<31:24>(v2872)
  t178 = extract<23:16>(v2872)
  t179 = extract<15:8>(v2872)
  t180 = extract<63:56>(v2922)
  t181 = extract<55:48>(v2922)
  t182 = extract<47:40>(v2922)
  t183 = extract<39:32>(v2922)
  t184 = extract<31:24>(v2922)
  t185 = extract<23:16>(v2922)
  t186 = extract<15:8>(v2922)
  t187 = extract<63:56>(v2935)
  t188 = extract<55:48>(v2935)
  t189 = extract<47:40>(v2935)
  t190 = extract<39:32>(v2935)
  t191 = extract<31:24>(v2935)
  t192 = extract<23:16>(v2935)
  t193 = extract<15:8>(v2935)
  t194 = extract<63:56>(v2948)
  t195 = extract<55:48>(v2948)
  t196 = extract<47:40>(v2948)
  t197 = extract<39:32>(v2948)
  t198 = extract<31:24>(v2948)
  t199 = extract<23:16>(v2948)
  t200 = extract<15:8>(v2948)
  t201 = extract<63:56>(v2974)
  t202 = extract<55:48>(v2974)
  t203 = extract<47:40>(v2974)
  t204 = extract<39:32>(v2974)
  t205 = extract<31:24>(v2974)
  t206 = extract<23:16>(v2974)
  t207 = extract<15:8>(v2974)
  t208 = extract<63:56>(v2987)
  t209 = extract<55:48>(v2987)
  t210 = extract<47:40>(v2987)
  t211 = extract<39:32>(v2987)
  t212 = extract<31:24>(v2987)
  t213 = extract<23:16>(v2987)
  t214 = extract<15:8>(v2987)
  t215 = extract<63:56>(v6017)
  t216 = extract<55:48>(v6017)
  t217 = extract<47:40>(v6017)
  t218 = extract<39:32>(v6017)
  t219 = extract<31:24>(v6017)
  t220 = extract<23:16>(v6017)
  t221 = extract<15:8>(v6017)
  t222 = extract<63:56>(v6273)
  t223 = extract<55:48>(v6273)
  t224 = extract<47:40>(v6273)
  t225 = extract<39:32>(v6273)
  t226 = extract<31:24>(v6273)
  t227 = extract<23:16>(v6273)
  t228 = extract<15:8>(v6273)
  t229 = extract<63:56>(v6357)
  t230 = extract<55:48>(v6357)
  t231 = extract<47:40>(v6357)
  t232 = extract<39:32>(v6357)
  t233 = extract<31:24>(v6357)
  t234 = extract<23:16>(v6357)
  t235 = extract<15:8>(v6357)
  t236 = extract<63:56>(v6552)
  t237 = extract<55:48>(v6552)
  t238 = extract<47:40>(v6552)
  t239 = extract<39:32>(v6552)
  t240 = extract<31:24>(v6552)
  t241 = extract<23:16>(v6552)
  t242 = extract<15:8>(v6552)
  t243 = extract<63:56>(v7024)
  t244 = extract<55:48>(v7024)
  t245 = extract<47:40>(v7024)
  t246 = extract<39:32>(v7024)
  t247 = extract<31:24>(v7024)
  t248 = extract<23:16>(v7024)
  t249 = extract<15:8>(v7024)
  t250 = extract<63:56>(v7411)
  t251 = extract<55:48>(v7411)
  t252 = extract<47:40>(v7411)
  t253 = extract<39:32>(v7411)
  t254 = extract<31:24>(v7411)
  t255 = extract<23:16>(v7411)
  t256 = extract<15:8>(v7411)
  t257 = extract<63:56>(v7401)
  t258 = extract<55:48>(v7401)
  t259 = extract<47:40>(v7401)
  t260 = extract<39:32>(v7401)
  t261 = extract<31:24>(v7401)
  t262 = extract<23:16>(v7401)
  t263 = extract<15:8>(v7401)
  t264 = extract<63:56>(v7367)
  t265 = extract<55:48>(v7367)
  t266 = extract<47:40>(v7367)
  t267 = extract<39:32>(v7367)
  t268 = extract<31:24>(v7367)
  t269 = extract<23:16>(v7367)
  t270 = extract<15:8>(v7367)
  t271 = (v7423 & v7542)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x182287ba8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x182250cf0: mov rbp, rsp
    rbp = v2770;

    // 0x182250cfa: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x182250d02: mov r11, qword ptr [r12 + 8]
    r11 = v2056;

    // 0x182250d17: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x182250d23: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x182250d2f: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2053;

    // 0x182250d34: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x182250d40: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x182250d4c: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x182250d6e: mov rax, rsi
    rax = v2859;

    // 0x182250d71: sub rax, rdx
    rax = t1;

    // 0x182250d74: imul rax, rdi
    rax = v2910;

    // 0x182250d78: mov rsi, qword ptr [r12 + 0xd8]
    rsi = v2059;

    // 0x182250d87: mov rsi, qword ptr [r12 + 0x118]
    rsi = v2058;

    // 0x182250d96: mov rsi, qword ptr [r12 + 0x130]
    rsi = v2057;

    // 0x182250da5: mov rsi, qword ptr [r12 + 0x148]
    rsi = v2484;

    // 0x182250db1: mov rsi, qword ptr [r12 + 0x160]
    rsi = v2048;

    // 0x182250dc0: mov rsi, qword ptr [r12 + 0x168]
    rsi = v2051;

    // 0x182250dcf: mov r14, qword ptr [r12 + 0x188]
    r14 = v2598;

    // 0x182250dd7: mov rbx, qword ptr [r12 + 0x190]
    rbx = v2652;

    // 0x182250ded: mov r9, r8
    r9 = v3004;

    // 0x182250dfa: mov r10, r8
    r10 = v3004;

    // 0x182250e0f: add rax, r10
    rax = v3058;

    // 0x182250e12: imul rax, rdi
    rax = v3066;

    // 0x182250e34: mov r10, r8
    r10 = v3004;

    // 0x182250e4f: add rsi, r8
    rsi = v3145;

    // 0x182250e8c: imul r10, r13
    r10 = v3189;

    // 0x182250ee6: mov rax, r11
    rax = v2805;

    // 0x182250ee9: sub rax, rdx
    rax = t2;

    // 0x182250eec: imul rax, rdi
    rax = v3328;

    // 0x182250ef0: imul r8, r13
    r8 = v3297;

    // 0x182250f08: mov r8, rbx
    r8 = v3002;

    // 0x182250f2e: imul rax, rdi
    rax = v3392;

    // 0x182250f8a: imul r8, r13
    r8 = v3431;

    // 0x182250f8e: imul r10, r13
    r10 = v3478;

    // 0x182250fe7: imul rax, rsi
    rax = v3603;

    // 0x18225100b: imul r9, rdi
    r9 = v3642;

    // 0x18225103c: imul r10, r13
    r10 = v3681;

    // 0x182251050: mov r11, r14
    r11 = v3000;

    // 0x182251053: sub r8, r14
    r8 = v3730;

    // 0x182251063: imul r9, rdi
    r9 = v3749;

    // 0x182251074: sub r8, r14
    r8 = v3763;

    // 0x182251087: add r9, r14
    r9 = v3757;

    // 0x18225108a: imul r10, r13
    r10 = v3788;

    // 0x1822510b3: mov r8, rdx
    r8 = v2906;

    // 0x1822510c6: imul r9, rsi
    r9 = v3869;

    // 0x1822510e2: sub rcx, rdx
    rcx = t3;

    // 0x1822510f6: add rax, rcx
    rax = t4;

    // 0x182251103: add r8, rax
    r8 = t5;

    // 0x182251106: mov rax, rdi
    rax = v2904;

    // 0x182251109: imul rax, rcx
    rax = v3904;

    // 0x18225111a: add r9, rcx
    r9 = t6;

    // 0x18225111d: mov rax, qword ptr [rax + rdx]
    rax = v3344;

    // 0x182251128: imul r8, rdi
    r8 = v3942;

    // 0x18225112c: add rdx, r8
    rdx = t7;

    // 0x18225112f: sub r9, r8
    r9 = t8;

    // 0x18225113c: add r8, r9
    r8 = t9;

    // 0x182251149: mov r10, r14
    r10 = v3000;

    // 0x18225114c: xor r10, rax
    r10 = v4016;

    // 0x182251153: mov rcx, r10
    rcx = v4027;

    // 0x18225115a: mov r9, r10
    r9 = v4027;

    // 0x182251171: mov rbx, r14
    rbx = v3000;

    // 0x182251174: xor rbx, r10
    rbx = v4063;

    // 0x18225117b: mov rcx, rbx
    rcx = v4074;

    // 0x182251182: mov r14, rbx
    r14 = v4074;

    // 0x182251197: mov r15, r14
    r15 = v4114;

    // 0x1822511a4: mov r10, r11
    r10 = v3737;

    // 0x1822511a7: xor r10, rax
    r10 = v4120;

    // 0x1822511ae: mov rcx, r10
    rcx = v4131;

    // 0x1822511b5: mov rbx, r10
    rbx = v4131;

    // 0x1822511e0: mov rbx, r11
    rbx = v3737;

    // 0x1822511e3: xor rbx, rax
    rbx = v4187;

    // 0x1822511ea: mov rcx, rbx
    rcx = v4198;

    // 0x1822511f1: mov r14, rbx
    r14 = v4198;

    // 0x182251212: imul r8, r13
    r8 = v4008;

    // 0x18225123f: mov r14, r11
    r14 = v3737;

    // 0x182251242: xor r14, r10
    r14 = v4302;

    // 0x182251249: mov rcx, r14
    rcx = v4313;

    // 0x182251250: mov r15, r14
    r15 = v4313;

    // 0x182251278: mov r15, r9
    r15 = v4377;

    // 0x182251285: mov r10, r11
    r10 = v3737;

    // 0x182251288: xor r10, r9
    r10 = v4381;

    // 0x18225128f: mov rcx, r10
    rcx = v4392;

    // 0x182251296: mov r14, r10
    r14 = v4392;

    // 0x1822512c3: mov r9, r11
    r9 = v3737;

    // 0x1822512c6: xor r9, r8
    r9 = v4463;

    // 0x1822512cd: mov rcx, r9
    rcx = v4474;

    // 0x1822512d4: mov rdx, r9
    rdx = v4474;

    // 0x1822512f2: mov r9, r11
    r9 = v3737;

    // 0x1822512f5: xor r9, r8
    r9 = v4521;

    // 0x1822512fc: mov rcx, r9
    rcx = v4532;

    // 0x182251303: mov r10, r9
    r10 = v4532;

    // 0x18225131a: mov rbx, rcx
    rbx = v4563;

    // 0x182251340: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2885;

    // 0x182251357: sub rdx, rax
    rdx = v4645;

    // 0x18225135a: imul rdx, rcx
    rdx = v4647;

    // 0x18225135e: mov rcx, rbx
    rcx = v4570;

    // 0x182251371: mov r9, r11
    r9 = v3737;

    // 0x182251374: xor r9, r8
    r9 = v4670;

    // 0x18225137b: mov rcx, r9
    rcx = v4681;

    // 0x182251382: mov r13, r9
    r13 = v4681;

    // 0x1822513af: mov r10, rcx
    r10 = v4762;

    // 0x1822513c0: mov r9, r11
    r9 = v3737;

    // 0x1822513c3: xor r9, r8
    r9 = v4768;

    // 0x1822513ca: mov rcx, r9
    rcx = v4779;

    // 0x1822513d1: mov rbx, r9
    rbx = v4779;

    // 0x1822513de: mov r15, r10
    r15 = v4808;

    // 0x1822513f2: add rdx, rax
    rdx = v4655;

    // 0x18225140f: mov r9, r12
    r9 = v4432;

    // 0x182251412: xor r9, rax
    r9 = v4872;

    // 0x182251419: mov rcx, r9
    rcx = v4883;

    // 0x182251420: mov rsi, r9
    rsi = v4883;

    // 0x18225142e: add r10, rdx
    r10 = v4846;

    // 0x182251442: mov r9, r12
    r9 = v4432;

    // 0x182251445: xor r9, rdx
    r9 = v4935;

    // 0x18225144c: mov rcx, r9
    rcx = v4946;

    // 0x182251453: mov rax, r9
    rax = v4946;

    // 0x182251471: mov r9, r12
    r9 = v4432;

    // 0x182251474: xor r9, rdx
    r9 = v4993;

    // 0x18225147b: mov rcx, r9
    rcx = v5004;

    // 0x182251482: mov rbx, r9
    rbx = v5004;

    // 0x1822514b0: mov r15, qword ptr [rbp - 0x10]
    r15 = v2885;

    // 0x1822514ce: imul r14, rdx
    r14 = v5082;

    // 0x1822514e5: mov rdi, r12
    rdi = v4432;

    // 0x1822514e8: xor rdi, rdx
    rdi = v5123;

    // 0x1822514ef: mov rcx, rdi
    rcx = v5134;

    // 0x1822514f6: mov rbx, rdi
    rbx = v5134;

    // 0x182251532: mov rdx, r12
    rdx = v4432;

    // 0x182251535: xor rdx, rax
    rdx = v5215;

    // 0x18225153c: mov rcx, rdx
    rcx = v5226;

    // 0x182251543: mov rdi, rdx
    rdi = v5226;

    // 0x18225155b: mov rax, rdi
    rax = v5266;

    // 0x18225157b: mov rsi, r11
    rsi = v3737;

    // 0x18225157e: mov rbx, r11
    rbx = v3737;

    // 0x182251581: xor rbx, r8
    rbx = v5312;

    // 0x182251588: mov rcx, rbx
    rcx = v5325;

    // 0x18225158f: mov rax, rbx
    rax = v5325;

    // 0x1822515a3: mov rdi, r11
    rdi = v3737;

    // 0x1822515a6: xor rdi, r13
    rdi = v5354;

    // 0x1822515ad: mov rcx, rdi
    rcx = v5365;

    // 0x1822515b4: mov rdx, rdi
    rdx = v5365;

    // 0x1822515e6: mov r8, r11
    r8 = v3737;

    // 0x1822515e9: xor r8, rax
    r8 = v5432;

    // 0x1822515f0: mov rcx, r8
    rcx = v5443;

    // 0x1822515f7: mov rbx, r8
    rbx = v5443;

    // 0x182251620: mov r8, qword ptr [rbp - 0x28]
    r8 = v3095;

    // 0x182251627: lea rax, [r14 + r9]
    rax = v5103;

    // 0x18225163f: imul r13, r11
    r13 = v5526;

    // 0x182251643: mov r15, r11
    r15 = v5534;

    // 0x18225165a: mov rbx, rsi
    rbx = v5314;

    // 0x182251661: xor rbx, r8
    rbx = v5558;

    // 0x182251668: mov rcx, rbx
    rcx = v5580;

    // 0x18225166f: mov r11, rbx
    r11 = v5580;

    // 0x182251697: mov rbx, r8
    rbx = v5644;

    // 0x1822516a4: mov r11, rsi
    r11 = v5314;

    // 0x1822516a7: xor r11, r8
    r11 = v5648;

    // 0x1822516ae: mov rcx, r11
    rcx = v5659;

    // 0x1822516b5: mov rsi, r11
    rsi = v5659;

    // 0x1822516d3: mov rcx, rsi
    rcx = v5708;

    // 0x1822516dc: sub rcx, r9
    rcx = v5736;

    // 0x182251707: mov r9, rbx
    r9 = v5690;

    // 0x18225170e: add rcx, rdx
    rcx = v5788;

    // 0x182251711: mov r8, rcx
    r8 = v5813;

    // 0x182251722: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2885;

    // 0x182251729: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2961;

    // 0x18225172d: mov rax, qword ptr [rbp - 8]
    rax = v2805;

    // 0x182251731: sub rax, rdi
    rax = t10;

    // 0x182251734: sub rax, rcx
    rax = t11;

    // 0x182251737: mov rdx, rax
    rdx = v5857;

    // 0x182251744: add rax, rdx
    rax = t12;

    // 0x182251747: mov r10, qword ptr [rbp - 0x68]
    r10 = v4744;

    // 0x182251766: mov r10, r15
    r10 = v5540;

    // 0x182251769: or r10, r9
    r10 = v5922;

    // 0x182251770: or r10, rdx
    r10 = v5924;

    // 0x182251787: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2673;

    // 0x18225178e: mov r14, qword ptr [rbp - 0x38]
    r14 = v5197;

    // 0x182251792: mov rsi, r14
    rsi = v5982;

    // 0x182251795: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5090;

    // 0x182251799: or rsi, rdi
    rsi = v5986;

    // 0x1822517a3: imul rax, r10
    rax = v5869;

    // 0x1822517a7: add rax, rdx
    rax = t13;

    // 0x1822517b8: mov r11, qword ptr [rbp - 0x98]
    r11 = v4434;

    // 0x1822517cd: add rcx, rsi
    rcx = v6044;

    // 0x1822517d0: mov rax, qword ptr [rbp - 0x90]
    rax = v4627;

    // 0x1822517d7: imul rcx, rax
    rcx = v6046;

    // 0x1822517ef: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4808;

    // 0x1822517fe: or rcx, rax
    rcx = v6054;

    // 0x182251801: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2818;

    // 0x182251808: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2844;

    // 0x18225180f: sub r13, r9
    r13 = t14;

    // 0x182251812: mov r8, r11
    r8 = v6038;

    // 0x182251819: mov rax, qword ptr [rbp - 0xd0]
    rax = v2922;

    // 0x182251820: sub rax, r9
    rax = t15;

    // 0x182251823: sub rax, r8
    rax = v6133;

    // 0x182251826: imul rax, rcx
    rax = v6141;

    // 0x18225182a: add rax, r8
    rax = v6149;

    // 0x18225182d: add r9, rax
    r9 = t16;

    // 0x182251830: sub r13, rax
    r13 = t17;

    // 0x182251833: neg rax
    rax = t18;

    // 0x182251836: mov r8, rax
    r8 = v6177;

    // 0x182251839: imul r8, rdi
    r8 = v6185;

    // 0x18225183d: add r9, r8
    r9 = t19;

    // 0x182251840: sub r13, r8
    r13 = t20;

    // 0x182251843: sub rax, r8
    rax = t21;

    // 0x182251846: mov rbx, r14
    rbx = v5982;

    // 0x182251849: mov r8, r14
    r8 = v5982;

    // 0x182251850: add r9, r8
    r9 = v6191;

    // 0x182251853: sub rax, r8
    rax = v6207;

    // 0x182251856: sub r13, r8
    r13 = v6199;

    // 0x182251859: imul rax, r15
    rax = v6231;

    // 0x18225185d: add r9, rax
    r9 = t22;

    // 0x182251860: sub r13, rax
    r13 = t23;

    // 0x182251863: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5690;

    // 0x18225186b: add r13, r9
    r13 = v6251;

    // 0x18225186e: mov r14, qword ptr [rbp - 0x40]
    r14 = v2673;

    // 0x182251884: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2859;

    // 0x18225188b: mov rax, qword ptr [rbp - 0x48]
    rax = v2961;

    // 0x18225188f: sub r9, rax
    r9 = t24;

    // 0x182251892: sub r9, r8
    r9 = t25;

    // 0x182251895: mov r13, r9
    r13 = v6315;

    // 0x1822518a2: add r9, r13
    r9 = t26;

    // 0x1822518a5: imul r9, r10
    r9 = v6327;

    // 0x1822518b9: add r9, r10
    r9 = t27;

    // 0x1822518c0: mov r13, qword ptr [rbp - 0x108]
    r13 = v2872;

    // 0x1822518c7: mov r9, qword ptr [rbp - 0xf8]
    r9 = v2935;

    // 0x1822518ce: sub r13, r9
    r13 = t28;

    // 0x1822518d1: mov rax, r11
    rax = v6038;

    // 0x1822518d4: mov r8, r11
    r8 = v6038;

    // 0x1822518db: sub r10, r9
    r10 = t29;

    // 0x1822518de: add r9, r8
    r9 = v6378;

    // 0x1822518e1: sub r10, r8
    r10 = v6396;

    // 0x1822518e4: imul r10, rcx
    r10 = v6412;

    // 0x1822518e8: sub r12, r9
    r12 = t30;

    // 0x1822518eb: add r9, r10
    r9 = t31;

    // 0x1822518ee: sub r12, r10
    r12 = t32;

    // 0x1822518f1: add r10, r8
    r10 = v6420;

    // 0x1822518f4: sub r13, r10
    r13 = t33;

    // 0x1822518f7: mov r8, r12
    r8 = v6440;

    // 0x1822518fa: imul r8, rdi
    r8 = v6464;

    // 0x1822518fe: add r9, r8
    r9 = t34;

    // 0x182251901: sub r13, r8
    r13 = t35;

    // 0x182251904: sub r12, r8
    r12 = t36;

    // 0x182251907: mov r8, rbx
    r8 = v6215;

    // 0x18225190e: add r9, r8
    r9 = v6470;

    // 0x182251911: sub r12, r8
    r12 = v6486;

    // 0x182251914: sub r13, r8
    r13 = v6478;

    // 0x182251917: imul r12, r15
    r12 = v6508;

    // 0x18225191b: mov r11, r15
    r11 = v5540;

    // 0x18225191e: add r9, r12
    r9 = t37;

    // 0x182251921: sub r13, r12
    r13 = t38;

    // 0x182251924: mov r15, rdx
    r15 = v6267;

    // 0x18225192b: add r13, r9
    r13 = v6530;

    // 0x182251932: mov r10, qword ptr [rbp - 0x110]
    r10 = v2974;

    // 0x182251939: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3891;

    // 0x182251940: sub r10, r12
    r10 = v6571;

    // 0x182251943: mov r8, rax
    r8 = v6388;

    // 0x182251946: mov r13, rax
    r13 = v6388;

    // 0x18225194d: add r12, r8
    r12 = v6587;

    // 0x182251950: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5950;

    // 0x182251954: sub rdx, r12
    rdx = v6599;

    // 0x182251957: imul rdx, rcx
    rdx = v6601;

    // 0x18225195b: add r8, rdx
    r8 = v6609;

    // 0x18225195e: sub r10, r8
    r10 = t39;

    // 0x182251961: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3488;

    // 0x182251968: sub r9, r12
    r9 = v6629;

    // 0x18225196b: mov rax, qword ptr [rbp - 0xc0]
    rax = v3450;

    // 0x182251972: sub rax, r12
    rax = v6639;

    // 0x182251975: lea r8, [r12 + rdx]
    r8 = v6609;

    // 0x18225197f: imul r9, rdi
    r9 = v6651;

    // 0x182251986: sub r10, r9
    r10 = t40;

    // 0x18225198c: mov rdx, rbx
    rdx = v6215;

    // 0x182251993: sub rax, rdx
    rax = v6687;

    // 0x1822519a3: add r8, rdx
    r8 = v6671;

    // 0x1822519a6: sub r10, rdx
    r10 = v6679;

    // 0x1822519a9: imul r9, r11
    r9 = v6711;

    // 0x1822519b0: sub r10, r9
    r10 = t41;

    // 0x1822519b7: add r10, r8
    r10 = v6739;

    // 0x1822519cb: mov r8, r13
    r8 = v6585;

    // 0x1822519d2: mov r12, qword ptr [rbp - 0x128]
    r12 = v2831;

    // 0x1822519d9: mov r13, qword ptr [rbp - 0x118]
    r13 = v2987;

    // 0x1822519e0: sub r13, r12
    r13 = t42;

    // 0x1822519e7: add r12, r8
    r12 = v6786;

    // 0x1822519ea: mov r9, qword ptr [rbp - 0x120]
    r9 = v2948;

    // 0x1822519f1: sub r9, r12
    r9 = t43;

    // 0x1822519f4: imul r9, rcx
    r9 = v6812;

    // 0x1822519f8: mov rax, qword ptr [rbp - 0xb0]
    rax = v3973;

    // 0x1822519ff: sub rax, r12
    rax = t44;

    // 0x182251a02: add r12, r9
    r12 = t45;

    // 0x182251a05: sub rax, r9
    rax = t46;

    // 0x182251a08: add r9, r8
    r9 = v6820;

    // 0x182251a0b: sub r13, r9
    r13 = t47;

    // 0x182251a0e: mov rcx, rax
    rcx = v6842;

    // 0x182251a11: mov r8, rdi
    r8 = v5986;

    // 0x182251a14: imul rcx, rdi
    rcx = v6866;

    // 0x182251a18: add r12, rcx
    r12 = t48;

    // 0x182251a1b: sub r13, rcx
    r13 = t49;

    // 0x182251a1e: sub rax, rcx
    rax = t50;

    // 0x182251a21: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4258;

    // 0x182251a28: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5266;

    // 0x182251a3c: sub rsi, qword ptr [rbp - 8]
    rsi = v6071;

    // 0x182251a4d: imul rcx, r8
    rcx = v6930;

    // 0x182251a6d: add r12, rbx
    r12 = v6874;

    // 0x182251a70: sub rax, rbx
    rax = v6890;

    // 0x182251a73: sub r13, rbx
    r13 = v6882;

    // 0x182251a76: imul rax, r11
    rax = v6980;

    // 0x182251a7a: add r12, rax
    r12 = t51;

    // 0x182251a7d: mov r9, r13
    r9 = v6988;

    // 0x182251a80: sub r9, rax
    r9 = t52;

    // 0x182251a83: mov rbx, r15
    rbx = v6546;

    // 0x182251a8a: add r9, r12
    r9 = v7000;

    // 0x182251a94: mov r15, qword ptr [rbp - 0x78]
    r15 = v5314;

    // 0x182251a98: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3307;

    // 0x182251a9f: sub r12, r15
    r12 = v7045;

    // 0x182251aa2: imul r12, qword ptr [rbp - 0x30]
    r12 = v7047;

    // 0x182251aa7: mov r9, qword ptr [rbp - 0x100]
    r9 = v3269;

    // 0x182251aae: sub r9, r15
    r9 = v7059;

    // 0x182251ab4: mov r13, r12
    r13 = v7055;

    // 0x182251ab7: mov r12, r9
    r12 = v7069;

    // 0x182251ac7: imul r9, r11
    r9 = v7083;

    // 0x182251ace: add r15, r9
    r15 = v7095;

    // 0x182251ad8: add r9, r15
    r9 = v7103;

    // 0x182251ae2: mov rax, rdi
    rax = v6898;

    // 0x182251ae5: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5708;

    // 0x182251aec: sub rdi, r10
    rdi = v7146;

    // 0x182251b00: add rax, r10
    rax = v7172;

    // 0x182251b14: add r10, r9
    r10 = v7190;

    // 0x182251b1e: sub rsi, r8
    rsi = v6946;

    // 0x182251b2e: imul r9, r11
    r9 = v7231;

    // 0x182251b46: add rdx, qword ptr [rbp - 0xc8]
    rdx = v3002;

    // 0x182251b51: add rdx, qword ptr [rbp - 8]
    rdx = v7273;

    // 0x182251b58: add rdx, r8
    rdx = v7289;

    // 0x182251b5e: add rdx, r10
    rdx = v7305;

    // 0x182251b72: mov r12, r14
    r12 = v6281;

    // 0x182251b7c: pop rbp
    rbp = v2057;

    // 0x18221d40b: mov rsp, r12
    rsp = v7339;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6017;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6273;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6357;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6552;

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
    rcx = v6759;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7024;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7123;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7421;

    // 0x18005c632: mov rsi, rdx
    rsi = v7375;

    // 0x18005c635: imul rsi, r11
    rsi = t53;

    // 0x18005c639: mov rax, rsi
    rax = v7487;

    // 0x18005c63c: shr rax, 0x20
    rax = t54;

    // 0x18005c640: mov rcx, rsi
    rcx = v7487;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t55;

    // 0x18005c647: shr rax, cl
    rax = t56;

    // 0x18005c64a: xor rax, rsi
    rax = t57;

    // 0x18005c64d: imul rax, r11
    rax = t58;

    // 0x18005c651: xor rax, rdx
    rax = t59;

    // 0x18005c65e: imul rdx, rax
    rdx = t60;

    // 0x18005c66c: xor rcx, rdx
    rcx = t61;

    // 0x18005c67e: imul rax, rdx
    rax = t62;

    // 0x18005c68c: xor rsi, rax
    rsi = t63;

    // 0x18005c68f: mov r11, rcx
    r11 = v7542;

    // 0x18005c697: mov rax, r11
    rax = v7572;

    // 0x18005c69a: mul r10
    rax = t64;
    rdx = t65;

    // 0x18005c69d: div r8
    rax = t66;
    rdx = t67;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t68;
    *(uint8_t*)0x7fff001fee4e = t69;
    *(uint8_t*)0x7fff001fee4d = t70;
    *(uint8_t*)0x7fff001fee4c = t71;
    *(uint8_t*)0x7fff001fee4b = t72;
    *(uint8_t*)0x7fff001fee4a = t73;
    *(uint8_t*)0x7fff001fee49 = t74;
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
    *(uint8_t*)0x7fff001fee6f = t75;
    *(uint8_t*)0x7fff001fee6e = t76;
    *(uint8_t*)0x7fff001fee6d = t77;
    *(uint8_t*)0x7fff001fee6c = t78;
    *(uint8_t*)0x7fff001fee6b = t79;
    *(uint8_t*)0x7fff001fee6a = t80;
    *(uint8_t*)0x7fff001fee69 = t81;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t82;
    *(uint8_t*)0x7fff001fee76 = t83;
    *(uint8_t*)0x7fff001fee75 = t84;
    *(uint8_t*)0x7fff001fee74 = t85;
    *(uint8_t*)0x7fff001fee73 = t86;
    *(uint8_t*)0x7fff001fee72 = t87;
    *(uint8_t*)0x7fff001fee71 = t88;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t89;
    *(uint8_t*)0x7fff001fee7e = t90;
    *(uint8_t*)0x7fff001fee7d = t91;
    *(uint8_t*)0x7fff001fee7c = t92;
    *(uint8_t*)0x7fff001fee7b = t93;
    *(uint8_t*)0x7fff001fee7a = t94;
    *(uint8_t*)0x7fff001fee79 = t95;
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
    *(uint8_t*)0x7fff001fee97 = t96;
    *(uint8_t*)0x7fff001fee96 = t97;
    *(uint8_t*)0x7fff001fee95 = t98;
    *(uint8_t*)0x7fff001fee94 = t99;
    *(uint8_t*)0x7fff001fee93 = t100;
    *(uint8_t*)0x7fff001fee92 = t101;
    *(uint8_t*)0x7fff001fee91 = t102;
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
    *(uint8_t*)0x7fff001feeaf = t103;
    *(uint8_t*)0x7fff001feeae = t104;
    *(uint8_t*)0x7fff001feead = t105;
    *(uint8_t*)0x7fff001feeac = t106;
    *(uint8_t*)0x7fff001feeab = t107;
    *(uint8_t*)0x7fff001feeaa = t108;
    *(uint8_t*)0x7fff001feea9 = t109;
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
    *(uint8_t*)0x7fff001fef1f = t110;
    *(uint8_t*)0x7fff001fef1e = t111;
    *(uint8_t*)0x7fff001fef1d = t112;
    *(uint8_t*)0x7fff001fef1c = t113;
    *(uint8_t*)0x7fff001fef1b = t114;
    *(uint8_t*)0x7fff001fef1a = t115;
    *(uint8_t*)0x7fff001fef19 = t116;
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
    *(uint8_t*)0x7fff001fef5f = t117;
    *(uint8_t*)0x7fff001fef5e = t118;
    *(uint8_t*)0x7fff001fef5d = t119;
    *(uint8_t*)0x7fff001fef5c = t120;
    *(uint8_t*)0x7fff001fef5b = t121;
    *(uint8_t*)0x7fff001fef5a = t122;
    *(uint8_t*)0x7fff001fef59 = t123;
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
    *(uint8_t*)0x7fff001fef77 = t124;
    *(uint8_t*)0x7fff001fef76 = t125;
    *(uint8_t*)0x7fff001fef75 = t126;
    *(uint8_t*)0x7fff001fef74 = t127;
    *(uint8_t*)0x7fff001fef73 = t128;
    *(uint8_t*)0x7fff001fef72 = t129;
    *(uint8_t*)0x7fff001fef71 = t130;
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
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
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
    *(uint8_t*)0x7fff001fefa7 = t131;
    *(uint8_t*)0x7fff001fefa6 = t132;
    *(uint8_t*)0x7fff001fefa5 = t133;
    *(uint8_t*)0x7fff001fefa4 = t134;
    *(uint8_t*)0x7fff001fefa3 = t135;
    *(uint8_t*)0x7fff001fefa2 = t136;
    *(uint8_t*)0x7fff001fefa1 = t137;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t138;
    *(uint8_t*)0x7fff001fefae = t139;
    *(uint8_t*)0x7fff001fefad = t140;
    *(uint8_t*)0x7fff001fefac = t141;
    *(uint8_t*)0x7fff001fefab = t142;
    *(uint8_t*)0x7fff001fefaa = t143;
    *(uint8_t*)0x7fff001fefa9 = t144;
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
    *(uint8_t*)0x7fff001fee27 = t68;
    *(uint8_t*)0x7fff001fee26 = t69;
    *(uint8_t*)0x7fff001fee25 = t70;
    *(uint8_t*)0x7fff001fee24 = t71;
    *(uint8_t*)0x7fff001fee23 = t72;
    *(uint8_t*)0x7fff001fee22 = t73;
    *(uint8_t*)0x7fff001fee21 = t74;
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

    // 0x182221a78: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x182287bb9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x182287bca: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x182250cef: push rbp
    *(uint8_t*)0x7fff001fee37 = t124;
    *(uint8_t*)0x7fff001fee36 = t125;
    *(uint8_t*)0x7fff001fee35 = t126;
    *(uint8_t*)0x7fff001fee34 = t127;
    *(uint8_t*)0x7fff001fee33 = t128;
    *(uint8_t*)0x7fff001fee32 = t129;
    *(uint8_t*)0x7fff001fee31 = t130;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182250cfe: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x96;
    *(uint8_t*)0x7fff001fede6 = 0xec;
    *(uint8_t*)0x7fff001fede5 = 0x69;
    *(uint8_t*)0x7fff001fede4 = 0x67;
    *(uint8_t*)0x7fff001fede3 = 0x8f;
    *(uint8_t*)0x7fff001fede2 = 0x5f;
    *(uint8_t*)0x7fff001fede1 = 0xd2;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x182250d07: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t145;
    *(uint8_t*)0x7fff001fee2e = t146;
    *(uint8_t*)0x7fff001fee2d = t147;
    *(uint8_t*)0x7fff001fee2c = t148;
    *(uint8_t*)0x7fff001fee2b = t149;
    *(uint8_t*)0x7fff001fee2a = t150;
    *(uint8_t*)0x7fff001fee29 = t151;
    *(uint64_t*)0x7fff001fee28 = v2805;

    // 0x182250d10: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x182250d1c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t152;
    *(uint8_t*)0x7fff001fed0e = t153;
    *(uint8_t*)0x7fff001fed0d = t154;
    *(uint8_t*)0x7fff001fed0c = t155;
    *(uint8_t*)0x7fff001fed0b = t156;
    *(uint8_t*)0x7fff001fed0a = t157;
    *(uint8_t*)0x7fff001fed09 = t158;
    *(uint64_t*)0x7fff001fed08 = v2831;

    // 0x182250d28: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t159;
    *(uint8_t*)0x7fff001fed5e = t160;
    *(uint8_t*)0x7fff001fed5d = t161;
    *(uint8_t*)0x7fff001fed5c = t162;
    *(uint8_t*)0x7fff001fed5b = t163;
    *(uint8_t*)0x7fff001fed5a = t164;
    *(uint8_t*)0x7fff001fed59 = t165;
    *(uint64_t*)0x7fff001fed58 = v2844;

    // 0x182250d39: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t166;
    *(uint8_t*)0x7fff001fed4e = t167;
    *(uint8_t*)0x7fff001fed4d = t168;
    *(uint8_t*)0x7fff001fed4c = t169;
    *(uint8_t*)0x7fff001fed4b = t170;
    *(uint8_t*)0x7fff001fed4a = t171;
    *(uint8_t*)0x7fff001fed49 = t172;
    *(uint64_t*)0x7fff001fed48 = v2859;

    // 0x182250d45: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t173;
    *(uint8_t*)0x7fff001fed2e = t174;
    *(uint8_t*)0x7fff001fed2d = t175;
    *(uint8_t*)0x7fff001fed2c = t176;
    *(uint8_t*)0x7fff001fed2b = t177;
    *(uint8_t*)0x7fff001fed2a = t178;
    *(uint8_t*)0x7fff001fed29 = t179;
    *(uint64_t*)0x7fff001fed28 = v2872;

    // 0x182250d60: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1c9868d3022d3340;

    // 0x182250d80: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t180;
    *(uint8_t*)0x7fff001fed66 = t181;
    *(uint8_t*)0x7fff001fed65 = t182;
    *(uint8_t*)0x7fff001fed64 = t183;
    *(uint8_t*)0x7fff001fed63 = t184;
    *(uint8_t*)0x7fff001fed62 = t185;
    *(uint8_t*)0x7fff001fed61 = t186;
    *(uint64_t*)0x7fff001fed60 = v2922;

    // 0x182250d8f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t187;
    *(uint8_t*)0x7fff001fed3e = t188;
    *(uint8_t*)0x7fff001fed3d = t189;
    *(uint8_t*)0x7fff001fed3c = t190;
    *(uint8_t*)0x7fff001fed3b = t191;
    *(uint8_t*)0x7fff001fed3a = t192;
    *(uint8_t*)0x7fff001fed39 = t193;
    *(uint64_t*)0x7fff001fed38 = v2935;

    // 0x182250d9e: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t194;
    *(uint8_t*)0x7fff001fed16 = t195;
    *(uint8_t*)0x7fff001fed15 = t196;
    *(uint8_t*)0x7fff001fed14 = t197;
    *(uint8_t*)0x7fff001fed13 = t198;
    *(uint8_t*)0x7fff001fed12 = t199;
    *(uint8_t*)0x7fff001fed11 = t200;
    *(uint64_t*)0x7fff001fed10 = v2948;

    // 0x182250dad: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v2961;

    // 0x182250db9: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t201;
    *(uint8_t*)0x7fff001fed26 = t202;
    *(uint8_t*)0x7fff001fed25 = t203;
    *(uint8_t*)0x7fff001fed24 = t204;
    *(uint8_t*)0x7fff001fed23 = t205;
    *(uint8_t*)0x7fff001fed22 = t206;
    *(uint8_t*)0x7fff001fed21 = t207;
    *(uint64_t*)0x7fff001fed20 = v2974;

    // 0x182250dc8: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t208;
    *(uint8_t*)0x7fff001fed1e = t209;
    *(uint8_t*)0x7fff001fed1d = t210;
    *(uint8_t*)0x7fff001fed1c = t211;
    *(uint8_t*)0x7fff001fed1b = t212;
    *(uint8_t*)0x7fff001fed1a = t213;
    *(uint8_t*)0x7fff001fed19 = t214;
    *(uint64_t*)0x7fff001fed18 = v2987;

    // 0x182250e01: cmp rax, r9
    *(bytes<0>*)<sym> = v3019;

    // 0x182250e23: cmp r15, r9
    *(bytes<0>*)<sym> = 0x87d91a500f1422a;

    // 0x182250e41: cmp rsi, r10
    *(bytes<0>*)<sym> = v3108;

    // 0x182250e9d: mov qword ptr [rsi + rax], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x37;
    *(uint64_t*)0x18 = v3219;

    // 0x182250ebb: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xc7;
    *(uint8_t*)0x7fff001fed36 = 0xe5;
    *(uint8_t*)0x7fff001fed35 = 0xbf;
    *(uint8_t*)0x7fff001fed34 = 0x4d;
    *(uint8_t*)0x7fff001fed33 = 0xd2;
    *(uint8_t*)0x7fff001fed32 = 0xe8;
    *(uint8_t*)0x7fff001fed31 = 0xe2;
    *(uint64_t*)0x7fff001fed30 = v3269;

    // 0x182250edf: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xce;
    *(uint8_t*)0x7fff001fed46 = 0xda;
    *(uint8_t*)0x7fff001fed45 = 0x5f;
    *(uint8_t*)0x7fff001fed44 = 0xaa;
    *(uint8_t*)0x7fff001fed43 = 0x45;
    *(uint8_t*)0x7fff001fed42 = 0xc6;
    *(uint8_t*)0x7fff001fed41 = 0xad;
    *(uint64_t*)0x7fff001fed40 = v3307;

    // 0x182250ef7: mov qword ptr [rax + rdx], r8
    *(uint8_t*)0x7 = 0x4b;
    *(uint8_t*)0x6 = 0xb4;
    *(uint8_t*)0x5 = 0xc2;
    *(uint8_t*)0x4 = 0xd3;
    *(uint8_t*)0x3 = 0xd7;
    *(uint8_t*)0x2 = 0xa3;
    *(uint8_t*)0x1 = 0xac;
    *(uint64_t*)0x0 = v3344;

    // 0x182250f5c: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0xfb;
    *(uint8_t*)0x7fff001fed76 = 0xfb;
    *(uint8_t*)0x7fff001fed75 = 0xcb;
    *(uint8_t*)0x7fff001fed74 = 0xbb;
    *(uint8_t*)0x7fff001fed73 = 0xea;
    *(uint8_t*)0x7fff001fed72 = 0x7c;
    *(uint8_t*)0x7fff001fed71 = 0x28;
    *(uint64_t*)0x7fff001fed70 = v3450;

    // 0x182250f80: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x7;
    *(uint8_t*)0x7fff001fed7e = 0x77;
    *(uint8_t*)0x7fff001fed7d = 0x4f;
    *(uint8_t*)0x7fff001fed7c = 0xba;
    *(uint8_t*)0x7fff001fed7b = 0xb4;
    *(uint8_t*)0x7fff001fed7a = 0x56;
    *(uint8_t*)0x7fff001fed79 = 0x7b;
    *(uint64_t*)0x7fff001fed78 = v3488;

    // 0x182250f95: mov qword ptr [r8 + rax], r10
    *(uint8_t*)0x1821d37e7 = 0x0;
    *(uint8_t*)0x1821d37e6 = 0x0;
    *(uint8_t*)0x1821d37e5 = 0x0;
    *(uint8_t*)0x1821d37e4 = 0x0;
    *(uint8_t*)0x1821d37e3 = 0x14;
    *(uint8_t*)0x1821d37e2 = 0x2a;
    *(uint8_t*)0x1821d37e1 = 0x5d;
    *(uint64_t*)0x1821d37e0 = v3523;

    // 0x182250fb0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4382a0c463b5fe6b;

    // 0x182250fc3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4382a0c463b5fe6c;

    // 0x18225102f: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xbd;
    *(uint64_t*)0x7fff001fed68 = v3002;

    // 0x18225108e: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3095;

    // 0x18225109f: mov qword ptr [r8 + rax], r10
    *(uint8_t*)0x1821d37ef = 0x0;
    *(uint8_t*)0x1821d37ee = 0x0;
    *(uint8_t*)0x1821d37ed = 0x0;
    *(uint8_t*)0x1821d37ec = 0x0;
    *(uint8_t*)0x1821d37eb = 0x41;
    *(uint8_t*)0x1821d37ea = 0xa0;
    *(uint8_t*)0x1821d37e9 = 0x93;
    *(uint64_t*)0x1821d37e8 = v3819;

    // 0x1822510db: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3891;

    // 0x1822510f2: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0xce;
    *(uint8_t*)0x7fff001fee26 = 0x7d;
    *(uint8_t*)0x7fff001fee25 = 0x9a;
    *(uint8_t*)0x7fff001fee24 = 0x85;
    *(uint8_t*)0x7fff001fee23 = 0xb4;
    *(uint8_t*)0x7fff001fee22 = 0xd3;
    *(uint8_t*)0x7fff001fee21 = 0x5c;
    *(uint64_t*)0x7fff001fee20 = v2885;

    // 0x182251121: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x4b;
    *(uint8_t*)0x7fff001fed86 = 0xb4;
    *(uint8_t*)0x7fff001fed85 = 0xc2;
    *(uint8_t*)0x7fff001fed84 = 0xd3;
    *(uint8_t*)0x7fff001fed83 = 0xd7;
    *(uint8_t*)0x7fff001fed82 = 0xa3;
    *(uint8_t*)0x7fff001fed81 = 0xac;
    *(uint64_t*)0x7fff001fed80 = v3973;

    // 0x182251219: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0xd8;
    *(uint8_t*)0x7fff001fed96 = 0x31;
    *(uint8_t*)0x7fff001fed95 = 0xf3;
    *(uint8_t*)0x7fff001fed94 = 0xc1;
    *(uint8_t*)0x7fff001fed93 = 0xf4;
    *(uint8_t*)0x7fff001fed92 = 0x3e;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v4258;

    // 0x182251271: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9ef00684037d60b;

    // 0x1822512a0: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x1822512ab: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4434;

    // 0x18225131d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4563;

    // 0x182251338: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4603;

    // 0x182251346: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4627;

    // 0x1822513a8: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xb8;
    *(uint8_t*)0x7fff001fedce = 0x2e;
    *(uint8_t*)0x7fff001fedcd = 0x2c;
    *(uint8_t*)0x7fff001fedcc = 0x93;
    *(uint8_t*)0x7fff001fedcb = 0xb9;
    *(uint8_t*)0x7fff001fedca = 0x33;
    *(uint8_t*)0x7fff001fedc9 = 0x56;
    *(uint64_t*)0x7fff001fedc8 = v4744;

    // 0x1822513e1: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4808;

    // 0x1822514ca: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5090;

    // 0x182251514: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdf737b638ae7848b;

    // 0x182251524: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5197;

    // 0x182251557: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xbe;
    *(uint8_t*)0x7fff001fedb6 = 0x91;
    *(uint8_t*)0x7fff001fedb5 = 0x4;
    *(uint8_t*)0x7fff001fedb4 = 0x4a;
    *(uint8_t*)0x7fff001fedb3 = 0xdd;
    *(uint8_t*)0x7fff001fedb2 = 0x4a;
    *(uint8_t*)0x7fff001fedb1 = 0x10;
    *(uint64_t*)0x7fff001fedb0 = v5266;

    // 0x18225165d: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5314;

    // 0x182251690: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5b35fb5643e5e2fc;

    // 0x1822516cf: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x8e;
    *(uint8_t*)0x7fff001fee0e = 0x5;
    *(uint8_t*)0x7fff001fee0d = 0xd3;
    *(uint8_t*)0x7fff001fee0c = 0x1b;
    *(uint8_t*)0x7fff001fee0b = 0xef;
    *(uint8_t*)0x7fff001fee0a = 0x71;
    *(uint8_t*)0x7fff001fee09 = 0x8f;
    *(uint64_t*)0x7fff001fee08 = v5708;

    // 0x18225170a: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5690;

    // 0x182251714: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x62;
    *(uint8_t*)0x7fff001fedc6 = 0x4c;
    *(uint8_t*)0x7fff001fedc5 = 0x67;
    *(uint8_t*)0x7fff001fedc4 = 0xb3;
    *(uint8_t*)0x7fff001fedc3 = 0x32;
    *(uint8_t*)0x7fff001fedc2 = 0xe3;
    *(uint8_t*)0x7fff001fedc1 = 0x14;
    *(uint64_t*)0x7fff001fedc0 = v5813;

    // 0x182251783: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x19;
    *(uint8_t*)0x7fff001fee16 = 0x7a;
    *(uint8_t*)0x7fff001fee15 = 0x32;
    *(uint8_t*)0x7fff001fee14 = 0xec;
    *(uint8_t*)0x7fff001fee13 = 0x96;
    *(uint8_t*)0x7fff001fee12 = 0x11;
    *(uint8_t*)0x7fff001fee11 = 0x71;
    *(uint64_t*)0x7fff001fee10 = v5950;

    // 0x18225178b: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = 0x62;
    *(uint8_t*)0x7fff001fee46 = 0x4c;
    *(uint8_t*)0x7fff001fee45 = 0x67;
    *(uint8_t*)0x7fff001fee44 = 0xb3;
    *(uint8_t*)0x7fff001fee43 = 0x32;
    *(uint8_t*)0x7fff001fee42 = 0xe3;
    *(uint8_t*)0x7fff001fee41 = 0x14;
    *(uint64_t*)0x7fff001fee40 = v5821;

    // 0x18225179c: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5988;

    // 0x1822517aa: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
    *(uint64_t*)0x7fff001fee48 = v6017;

    // 0x1822517db: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x10;
    *(uint8_t*)0x7fff001fee1e = 0x91;
    *(uint8_t*)0x7fff001fee1d = 0xb7;
    *(uint8_t*)0x7fff001fee1c = 0xb6;
    *(uint8_t*)0x7fff001fee1b = 0xed;
    *(uint8_t*)0x7fff001fee1a = 0x11;
    *(uint8_t*)0x7fff001fee19 = 0x77;
    *(uint64_t*)0x7fff001fee18 = v6056;

    // 0x1822517fa: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6091;

    // 0x182251872: mov qword ptr [r14 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t222;
    *(uint8_t*)0x7fff001fee76 = t223;
    *(uint8_t*)0x7fff001fee75 = t224;
    *(uint8_t*)0x7fff001fee74 = t225;
    *(uint8_t*)0x7fff001fee73 = t226;
    *(uint8_t*)0x7fff001fee72 = t227;
    *(uint8_t*)0x7fff001fee71 = t228;
    *(uint64_t*)0x7fff001fee70 = v6273;

    // 0x1822518bc: mov qword ptr [r14 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t229;
    *(uint8_t*)0x7fff001fee96 = t230;
    *(uint8_t*)0x7fff001fee95 = t231;
    *(uint8_t*)0x7fff001fee94 = t232;
    *(uint8_t*)0x7fff001fee93 = t233;
    *(uint8_t*)0x7fff001fee92 = t234;
    *(uint8_t*)0x7fff001fee91 = t235;
    *(uint64_t*)0x7fff001fee90 = v6357;

    // 0x18225192e: mov qword ptr [r14 + 0x68], r13
    *(uint8_t*)0x7fff001feeaf = t236;
    *(uint8_t*)0x7fff001feeae = t237;
    *(uint8_t*)0x7fff001feead = t238;
    *(uint8_t*)0x7fff001feeac = t239;
    *(uint8_t*)0x7fff001feeab = t240;
    *(uint8_t*)0x7fff001feeaa = t241;
    *(uint8_t*)0x7fff001feea9 = t242;
    *(uint64_t*)0x7fff001feea8 = v6552;

    // 0x1822519ba: mov qword ptr [r14 + 0x160], r10
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x14;
    *(uint8_t*)0x7fff001fefa2 = 0x2a;
    *(uint8_t*)0x7fff001fefa1 = 0x5d;
    *(uint64_t*)0x7fff001fefa0 = v6759;

    // 0x182251a8d: mov qword ptr [r14 + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = t243;
    *(uint8_t*)0x7fff001fefae = t244;
    *(uint8_t*)0x7fff001fefad = t245;
    *(uint8_t*)0x7fff001fefac = t246;
    *(uint8_t*)0x7fff001fefab = t247;
    *(uint8_t*)0x7fff001fefaa = t248;
    *(uint8_t*)0x7fff001fefa9 = t249;
    *(uint64_t*)0x7fff001fefa8 = v7024;

    // 0x182251adb: mov qword ptr [r14 + 0x188], r9
    *(uint8_t*)0x7fff001fefcf = 0x4b;
    *(uint8_t*)0x7fff001fefce = 0xb4;
    *(uint8_t*)0x7fff001fefcd = 0xc2;
    *(uint8_t*)0x7fff001fefcc = 0xd3;
    *(uint8_t*)0x7fff001fefcb = 0xd7;
    *(uint8_t*)0x7fff001fefca = 0xa3;
    *(uint8_t*)0x7fff001fefc9 = 0xac;
    *(uint64_t*)0x7fff001fefc8 = v7123;

    // 0x182251b17: mov qword ptr [r14 + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = 0xa1;
    *(uint8_t*)0x7fff001fefde = 0xc4;
    *(uint8_t*)0x7fff001fefdd = 0xbd;
    *(uint8_t*)0x7fff001fefdc = 0xfc;
    *(uint8_t*)0x7fff001fefdb = 0xaf;
    *(uint8_t*)0x7fff001fefda = 0xe4;
    *(uint8_t*)0x7fff001fefd9 = 0x42;
    *(uint64_t*)0x7fff001fefd8 = v7202;

    // 0x18221d40e: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xd4;
    *(uint64_t*)0x7fff001fee38 = 0x18221d413;

    // 0x18221d41b: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xd4;
    *(uint64_t*)0x7fff001feff8 = 0x18221d420;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t250;
    *(uint8_t*)0x7fff001feff6 = t251;
    *(uint8_t*)0x7fff001feff5 = t252;
    *(uint8_t*)0x7fff001feff4 = t253;
    *(uint8_t*)0x7fff001feff3 = t254;
    *(uint8_t*)0x7fff001feff2 = t255;
    *(uint8_t*)0x7fff001feff1 = t256;
    *(uint64_t*)0x7fff001feff0 = v7411;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t257;
    *(uint8_t*)0x7fff001fefee = t258;
    *(uint8_t*)0x7fff001fefed = t259;
    *(uint8_t*)0x7fff001fefec = t260;
    *(uint8_t*)0x7fff001fefeb = t261;
    *(uint8_t*)0x7fff001fefea = t262;
    *(uint8_t*)0x7fff001fefe9 = t263;
    *(uint64_t*)0x7fff001fefe8 = v7401;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t264;
    *(uint8_t*)0x7fff001fefe6 = t265;
    *(uint8_t*)0x7fff001fefe5 = t266;
    *(uint8_t*)0x7fff001fefe4 = t267;
    *(uint8_t*)0x7fff001fefe3 = t268;
    *(uint8_t*)0x7fff001fefe2 = t269;
    *(uint8_t*)0x7fff001fefe1 = t270;
    *(uint64_t*)0x7fff001fefe0 = v7367;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7423;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t271;
```
