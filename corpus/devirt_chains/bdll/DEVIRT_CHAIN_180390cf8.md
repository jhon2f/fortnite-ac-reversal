# Devirtualized pseudocode — chain bdll_180390cf8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180390cf8` |
| seed | `0x3057d35a96651e73` |
| insns_emulated | `1068` |
| expected_insns | `976` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 946 |
| raw mem_writes | 1261 |
| stmts after lifting | 2207 |
| constant-only writes before fold | 1433 |
| constant-only writes after fold  | 1433 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 689 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x3b23922a5e040e03
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2852 - v2846)
    t2 = (v2990 + v3016)
    t3 = (v3143 - v2906)
    t4 = concat(extract<63:8>(v2977), 0x1)
    t5 = (v3779 - v3744)
    t6 = (v3787 + v3761)
    t7 = (v2850 - v3874)
    t8 = (v3876 - v3892)
    t9 = (v3907 + v3899)
   t10 = (v3892 + v3874)
   t11 = (v6023 - v6025)
   t12 = (v6092 - v6025)
   t13 = (v6172 - v6025)
   t14 = (v6180 + v6190)
   t15 = (v6246 + v6238)
   t16 = (v6638 - v6359)
   t17 = (v6640 - v6331)
   t18 = (v6656 + v6648)
   t19 = (v6784 - v6786)
   t20 = (v6822 - v6814)
   t21 = (v7363 - v7398)
   t22 = (v7410 + v7402)
   t23 = (v7398 + v6361)
   t24 = (v7428 + v7420)
   t25 = (v7516 - v2912)
   t26 = (v7518 - v7526)
   t27 = (v7538 + v7536)
   t28 = (v7554 - v7548)
   t29 = (v7572 + v7570)
   t30 = (v7548 + v6073)
   t31 = (v7950 * v7948)
   t32 = (v7956 >> 0x20)
   t33 = (v7965 >> 0x3c)
   t34 = (v7958 >> (zext<64>(extract<7:0>(v7967)) & 0x3f))
   t35 = (v7974 ^ v7952)
   t36 = (v7981 * v7948)
   t37 = (v7988 ^ v7946)
   t38 = (v7999 * v7992)
   t39 = (v8005 ^ v8001)
   t40 = (v7992 * v8022)
   t41 = (v8028 ^ v8024)
   t42 = (v8047 * v7944)
   t43 = extract<127:64>((zext<?>(v8047) * 0x7c0b92c3))
   t44 = extract<63:0>(bvudiv(concat(v8050, v8049), 0x0))
   t45 = extract<63:0>(bvurem(concat(v8050, v8049), 0x0))
   t46 = extract<63:56>(v2059)
   t47 = extract<55:48>(v2059)
   t48 = extract<47:40>(v2059)
   t49 = extract<39:32>(v2059)
   t50 = extract<31:24>(v2059)
   t51 = extract<23:16>(v2059)
   t52 = extract<15:8>(v2059)
   t53 = extract<63:56>(v2050)
   t54 = extract<55:48>(v2050)
   t55 = extract<47:40>(v2050)
   t56 = extract<39:32>(v2050)
   t57 = extract<31:24>(v2050)
   t58 = extract<23:16>(v2050)
   t59 = extract<15:8>(v2050)
   t60 = extract<63:56>(v2056)
   t61 = extract<55:48>(v2056)
   t62 = extract<47:40>(v2056)
   t63 = extract<39:32>(v2056)
   t64 = extract<31:24>(v2056)
   t65 = extract<23:16>(v2056)
   t66 = extract<15:8>(v2056)
   t67 = extract<63:56>(v2048)
   t68 = extract<55:48>(v2048)
   t69 = extract<47:40>(v2048)
   t70 = extract<39:32>(v2048)
   t71 = extract<31:24>(v2048)
   t72 = extract<23:16>(v2048)
   t73 = extract<15:8>(v2048)
   t74 = extract<63:56>(v2049)
   t75 = extract<55:48>(v2049)
   t76 = extract<47:40>(v2049)
   t77 = extract<39:32>(v2049)
   t78 = extract<31:24>(v2049)
   t79 = extract<23:16>(v2049)
   t80 = extract<15:8>(v2049)
   t81 = extract<63:56>(v2055)
   t82 = extract<55:48>(v2055)
   t83 = extract<47:40>(v2055)
   t84 = extract<39:32>(v2055)
   t85 = extract<31:24>(v2055)
   t86 = extract<23:16>(v2055)
   t87 = extract<15:8>(v2055)
   t88 = extract<63:56>(v2054)
   t89 = extract<55:48>(v2054)
   t90 = extract<47:40>(v2054)
   t91 = extract<39:32>(v2054)
   t92 = extract<31:24>(v2054)
   t93 = extract<23:16>(v2054)
   t94 = extract<15:8>(v2054)
   t95 = extract<63:56>(v2051)
   t96 = extract<55:48>(v2051)
   t97 = extract<47:40>(v2051)
   t98 = extract<39:32>(v2051)
   t99 = extract<31:24>(v2051)
  t100 = extract<23:16>(v2051)
  t101 = extract<15:8>(v2051)
  t102 = extract<63:56>(v2247)
  t103 = extract<55:48>(v2247)
  t104 = extract<47:40>(v2247)
  t105 = extract<39:32>(v2247)
  t106 = extract<31:24>(v2247)
  t107 = extract<23:16>(v2247)
  t108 = extract<15:8>(v2247)
  t109 = extract<63:56>(v2058)
  t110 = extract<55:48>(v2058)
  t111 = extract<47:40>(v2058)
  t112 = extract<39:32>(v2058)
  t113 = extract<31:24>(v2058)
  t114 = extract<23:16>(v2058)
  t115 = extract<15:8>(v2058)
  t116 = extract<63:56>(v2053)
  t117 = extract<55:48>(v2053)
  t118 = extract<47:40>(v2053)
  t119 = extract<39:32>(v2053)
  t120 = extract<31:24>(v2053)
  t121 = extract<23:16>(v2053)
  t122 = extract<15:8>(v2053)
  t123 = extract<63:56>(v2057)
  t124 = extract<55:48>(v2057)
  t125 = extract<47:40>(v2057)
  t126 = extract<39:32>(v2057)
  t127 = extract<31:24>(v2057)
  t128 = extract<23:16>(v2057)
  t129 = extract<15:8>(v2057)
  t130 = extract<63:56>(v2805)
  t131 = extract<55:48>(v2805)
  t132 = extract<47:40>(v2805)
  t133 = extract<39:32>(v2805)
  t134 = extract<31:24>(v2805)
  t135 = extract<23:16>(v2805)
  t136 = extract<15:8>(v2805)
  t137 = extract<63:56>(v2818)
  t138 = extract<55:48>(v2818)
  t139 = extract<47:40>(v2818)
  t140 = extract<39:32>(v2818)
  t141 = extract<31:24>(v2818)
  t142 = extract<23:16>(v2818)
  t143 = extract<15:8>(v2818)
  t144 = extract<63:56>(v2833)
  t145 = extract<55:48>(v2833)
  t146 = extract<47:40>(v2833)
  t147 = extract<39:32>(v2833)
  t148 = extract<31:24>(v2833)
  t149 = extract<23:16>(v2833)
  t150 = extract<15:8>(v2833)
  t151 = extract<63:56>(v2846)
  t152 = extract<55:48>(v2846)
  t153 = extract<47:40>(v2846)
  t154 = extract<39:32>(v2846)
  t155 = extract<31:24>(v2846)
  t156 = extract<23:16>(v2846)
  t157 = extract<15:8>(v2846)
  t158 = extract<63:56>(v2925)
  t159 = extract<55:48>(v2925)
  t160 = extract<47:40>(v2925)
  t161 = extract<39:32>(v2925)
  t162 = extract<31:24>(v2925)
  t163 = extract<23:16>(v2925)
  t164 = extract<15:8>(v2925)
  t165 = extract<63:56>(v2938)
  t166 = extract<55:48>(v2938)
  t167 = extract<47:40>(v2938)
  t168 = extract<39:32>(v2938)
  t169 = extract<31:24>(v2938)
  t170 = extract<23:16>(v2938)
  t171 = extract<15:8>(v2938)
  t172 = extract<63:56>(v2951)
  t173 = extract<55:48>(v2951)
  t174 = extract<47:40>(v2951)
  t175 = extract<39:32>(v2951)
  t176 = extract<31:24>(v2951)
  t177 = extract<23:16>(v2951)
  t178 = extract<15:8>(v2951)
  t179 = extract<63:56>(v2977)
  t180 = extract<55:48>(v2977)
  t181 = extract<47:40>(v2977)
  t182 = extract<39:32>(v2977)
  t183 = extract<31:24>(v2977)
  t184 = extract<23:16>(v2977)
  t185 = extract<15:8>(v2977)
  t186 = extract<63:56>(v3035)
  t187 = extract<55:48>(v3035)
  t188 = extract<47:40>(v3035)
  t189 = extract<39:32>(v3035)
  t190 = extract<31:24>(v3035)
  t191 = extract<23:16>(v3035)
  t192 = extract<15:8>(v3035)
  t193 = extract<63:56>(v2906)
  t194 = extract<55:48>(v2906)
  t195 = extract<47:40>(v2906)
  t196 = extract<39:32>(v2906)
  t197 = extract<31:24>(v2906)
  t198 = extract<23:16>(v2906)
  t199 = extract<15:8>(v2906)
  t200 = extract<63:56>(v6302)
  t201 = extract<55:48>(v6302)
  t202 = extract<47:40>(v6302)
  t203 = extract<39:32>(v6302)
  t204 = extract<31:24>(v6302)
  t205 = extract<23:16>(v6302)
  t206 = extract<15:8>(v6302)
  t207 = extract<63:56>(v6658)
  t208 = extract<55:48>(v6658)
  t209 = extract<47:40>(v6658)
  t210 = extract<39:32>(v6658)
  t211 = extract<31:24>(v6658)
  t212 = extract<23:16>(v6658)
  t213 = extract<15:8>(v6658)
  t214 = extract<63:56>(v6756)
  t215 = extract<55:48>(v6756)
  t216 = extract<47:40>(v6756)
  t217 = extract<39:32>(v6756)
  t218 = extract<31:24>(v6756)
  t219 = extract<23:16>(v6756)
  t220 = extract<15:8>(v6756)
  t221 = extract<63:56>(v6861)
  t222 = extract<55:48>(v6861)
  t223 = extract<47:40>(v6861)
  t224 = extract<39:32>(v6861)
  t225 = extract<31:24>(v6861)
  t226 = extract<23:16>(v6861)
  t227 = extract<15:8>(v6861)
  t228 = extract<63:56>(v7442)
  t229 = extract<55:48>(v7442)
  t230 = extract<47:40>(v7442)
  t231 = extract<39:32>(v7442)
  t232 = extract<31:24>(v7442)
  t233 = extract<23:16>(v7442)
  t234 = extract<15:8>(v7442)
  t235 = extract<63:56>(v7594)
  t236 = extract<55:48>(v7594)
  t237 = extract<47:40>(v7594)
  t238 = extract<39:32>(v7594)
  t239 = extract<31:24>(v7594)
  t240 = extract<23:16>(v7594)
  t241 = extract<15:8>(v7594)
  t242 = extract<63:56>(v7872)
  t243 = extract<55:48>(v7872)
  t244 = extract<47:40>(v7872)
  t245 = extract<39:32>(v7872)
  t246 = extract<31:24>(v7872)
  t247 = extract<23:16>(v7872)
  t248 = extract<15:8>(v7872)
  t249 = extract<63:56>(v7830)
  t250 = extract<55:48>(v7830)
  t251 = extract<47:40>(v7830)
  t252 = extract<39:32>(v7830)
  t253 = extract<31:24>(v7830)
  t254 = extract<23:16>(v7830)
  t255 = extract<15:8>(v7830)
  t256 = extract<63:56>(v7864)
  t257 = extract<55:48>(v7864)
  t258 = extract<47:40>(v7864)
  t259 = extract<39:32>(v7864)
  t260 = extract<31:24>(v7864)
  t261 = extract<23:16>(v7864)
  t262 = extract<15:8>(v7864)
  t263 = (v7858 & v8007)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180058490: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ab1030: mov rbp, rsp
    rbp = v2770;

    // 0x180ab103a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ab1042: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180ab104e: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180ab1057: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x180ab105c: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180ab1065: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180ab106d: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180ab107c: mov rsi, r15
    rsi = v2850;

    // 0x180ab107f: sub rsi, rax
    rsi = t1;

    // 0x180ab10ac: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x180ab10b8: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180ab10c7: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x180ab10d3: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x180ab10df: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x180ab10eb: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180ab10fa: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x180ab1106: mov r10, qword ptr [r12 + 0x80]
    r10 = v2049;

    // 0x180ab1144: add r10, r8
    r10 = t2;

    // 0x180ab115d: or rsi, r9
    rsi = v2998;

    // 0x180ab117d: mov r9, r15
    r9 = v2850;

    // 0x180ab118b: mov rsi, r15
    rsi = v2850;

    // 0x180ab1195: sub rsi, r11
    rsi = t3;

    // 0x180ab11d9: mov r9, r15
    r9 = v2850;

    // 0x180ab11df: mov rsi, r9
    rsi = v3242;

    // 0x180ab11f9: mov r12, r11
    r12 = v3262;

    // 0x180ab120d: setb dl
    rdx = t4;

    // 0x180ab1232: sub r13, r12
    r13 = v3327;

    // 0x180ab1246: mov rsi, rax
    rsi = v3316;

    // 0x180ab125b: sub r11, r12
    r11 = v3262;

    // 0x180ab1261: add r10, r12
    r10 = v3386;

    // 0x180ab1264: sub r11, rcx
    r11 = v3378;

    // 0x180ab1267: add r10, rcx
    r10 = v3394;

    // 0x180ab126a: mov rcx, rax
    rcx = v3376;

    // 0x180ab1271: add r10, r11
    r10 = v3410;

    // 0x180ab1274: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2964;

    // 0x180ab127b: add r8, r12
    r8 = v3016;

    // 0x180ab1296: add r8, rax
    r8 = v3448;

    // 0x180ab12c4: or dl, cl
    rdx = t4;

    // 0x180ab12ca: imul r9, r8
    r9 = v3507;

    // 0x180ab12f7: mov r13, rbx
    r13 = v2848;

    // 0x180ab131a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2904;

    // 0x180ab1322: add r9, rax
    r9 = v3574;

    // 0x180ab1343: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2912;

    // 0x180ab1368: sub r10, r8
    r10 = v3670;

    // 0x180ab1378: add r8, rax
    r8 = v3641;

    // 0x180ab1383: add r8, r9
    r8 = v3711;

    // 0x180ab1393: mov r9, r12
    r9 = v3432;

    // 0x180ab13a6: mov r11, r9
    r11 = v3763;

    // 0x180ab13ad: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2951;

    // 0x180ab13b1: sub rbx, r11
    rbx = v3777;

    // 0x180ab13b4: sub rbx, rax
    rbx = t5;

    // 0x180ab13b7: add rbx, r10
    rbx = t6;

    // 0x180ab13ba: sub r9, r11
    r9 = v3763;

    // 0x180ab13bd: add r11, rax
    r11 = v3744;

    // 0x180ab13c4: sub r9, rbx
    r9 = v3803;

    // 0x180ab13c7: add r11, rbx
    r11 = v3811;

    // 0x180ab13db: add rax, r9
    rax = v3841;

    // 0x180ab13ec: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2977;

    // 0x180ab13f0: sub r15, rsi
    r15 = t7;

    // 0x180ab13f3: mov rax, rdi
    rax = v3608;

    // 0x180ab1407: sub r15, r11
    r15 = t8;

    // 0x180ab1414: add r8, r15
    r8 = t9;

    // 0x180ab1417: mov rax, qword ptr [rax + rsi]
    rax = v3201;

    // 0x180ab141b: add r11, rsi
    r11 = t10;

    // 0x180ab1422: mov r15, rdi
    r15 = v3608;

    // 0x180ab1425: add r11, r8
    r11 = v3919;

    // 0x180ab1432: mov r8, rax
    r8 = v3917;

    // 0x180ab1435: mov r9, rax
    r9 = v3917;

    // 0x180ab143f: mov rcx, r9
    rcx = v3954;

    // 0x180ab1446: mov rbx, r9
    rbx = v3954;

    // 0x180ab145a: mov r10, r8
    r10 = v3943;

    // 0x180ab145d: mov r14, r8
    r14 = v3943;

    // 0x180ab1467: mov rcx, r10
    rcx = v3996;

    // 0x180ab146e: mov r8, r10
    r8 = v3996;

    // 0x180ab1490: mov r9, r14
    r9 = v3987;

    // 0x180ab149a: mov rcx, r9
    rcx = v4058;

    // 0x180ab14a1: mov rdi, r9
    rdi = v4058;

    // 0x180ab14bf: mov r9, r14
    r9 = v3987;

    // 0x180ab14d0: mov rcx, r9
    rcx = v4127;

    // 0x180ab14d7: mov r10, r9
    r10 = v4127;

    // 0x180ab152e: mov r9, r14
    r9 = v3987;

    // 0x180ab1538: mov rcx, r9
    rcx = v4247;

    // 0x180ab153f: mov r10, r9
    r10 = v4247;

    // 0x180ab1565: mov r10, rcx
    r10 = v4311;

    // 0x180ab1572: mov r8, r12
    r8 = v3432;

    // 0x180ab1575: xor r8, rax
    r8 = v4315;

    // 0x180ab157c: mov rcx, r8
    rcx = v4326;

    // 0x180ab1583: mov r9, r8
    r9 = v4326;

    // 0x180ab1590: mov rsi, r10
    rsi = v4355;

    // 0x180ab15a8: mov r10, r12
    r10 = v3432;

    // 0x180ab15ab: mov r14, r12
    r14 = v3432;

    // 0x180ab15ae: xor r10, rax
    r10 = v4386;

    // 0x180ab15b5: mov rcx, r10
    rcx = v4399;

    // 0x180ab15bc: mov r8, r10
    r8 = v4399;

    // 0x180ab15da: mov r10, r12
    r10 = v3432;

    // 0x180ab15dd: xor r10, rax
    r10 = v4446;

    // 0x180ab15e4: mov rcx, r10
    rcx = v4457;

    // 0x180ab15eb: mov rbx, r10
    rbx = v4457;

    // 0x180ab1602: mov rdx, rcx
    rdx = v4488;

    // 0x180ab163f: sub r8, rdi
    r8 = v4570;

    // 0x180ab1646: mov rax, rdx
    rax = v4495;

    // 0x180ab1659: mov rbx, r12
    rbx = v3432;

    // 0x180ab165c: xor rbx, r10
    rbx = v4595;

    // 0x180ab1663: mov rcx, rbx
    rcx = v4606;

    // 0x180ab166a: mov r12, rbx
    r12 = v4606;

    // 0x180ab1671: shr r12, cl
    r12 = v4621;

    // 0x180ab169a: mov rbx, rax
    rbx = v4687;

    // 0x180ab16ab: mov r10, r14
    r10 = v4390;

    // 0x180ab16ae: xor r10, rdx
    r10 = v4693;

    // 0x180ab16b5: mov rcx, r10
    rcx = v4704;

    // 0x180ab16bc: mov r12, r10
    r12 = v4704;

    // 0x180ab16dd: add r8, rdi
    r8 = v4546;

    // 0x180ab16e0: mov rax, r12
    rax = v4762;

    // 0x180ab16e3: sub rax, r8
    rax = v4788;

    // 0x180ab16f7: add r15, r8
    r15 = v4780;

    // 0x180ab1704: mov rax, r14
    rax = v4390;

    // 0x180ab1707: xor rax, r9
    rax = v4820;

    // 0x180ab170e: mov rcx, rax
    rcx = v4831;

    // 0x180ab1715: mov r8, rax
    r8 = v4831;

    // 0x180ab172c: mov r10, r14
    r10 = v4390;

    // 0x180ab172f: xor r10, rax
    r10 = v4867;

    // 0x180ab1736: mov rcx, r10
    rcx = v4878;

    // 0x180ab173d: mov rdx, r10
    rdx = v4878;

    // 0x180ab1744: shr rdx, cl
    rdx = v4893;

    // 0x180ab175f: mov r9, r14
    r9 = v4390;

    // 0x180ab1762: xor r9, rax
    r9 = v4929;

    // 0x180ab1769: mov rcx, r9
    rcx = v4940;

    // 0x180ab1770: mov r10, r9
    r10 = v4940;

    // 0x180ab17a8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3357;

    // 0x180ab17b9: sub r9, r15
    r9 = v5027;

    // 0x180ab17da: mov rsi, r14
    rsi = v4390;

    // 0x180ab17dd: xor rsi, rax
    rsi = v5070;

    // 0x180ab17e4: mov rcx, rsi
    rcx = v5081;

    // 0x180ab17eb: mov r8, rsi
    r8 = v5081;

    // 0x180ab1811: mov rsi, rcx
    rsi = v5145;

    // 0x180ab181e: mov r8, r14
    r8 = v4390;

    // 0x180ab1821: xor r8, rax
    r8 = v5149;

    // 0x180ab1828: mov rcx, r8
    rcx = v5160;

    // 0x180ab182f: mov r10, r8
    r10 = v5160;

    // 0x180ab1853: mov rdx, r10
    rdx = v5220;

    // 0x180ab1856: sub rdx, r15
    rdx = v5238;

    // 0x180ab1859: sub rdx, r9
    rdx = v5240;

    // 0x180ab1866: mov r10, r14
    r10 = v4390;

    // 0x180ab1869: xor r10, rax
    r10 = v5256;

    // 0x180ab1870: mov rcx, r10
    rcx = v5267;

    // 0x180ab1877: mov r8, r10
    r8 = v5267;

    // 0x180ab187e: shr r8, cl
    r8 = v5282;

    // 0x180ab189f: mov rdx, r14
    rdx = v4390;

    // 0x180ab18a2: xor rdx, rax
    rdx = v5317;

    // 0x180ab18a9: mov rcx, rdx
    rcx = v5328;

    // 0x180ab18b0: mov r10, rdx
    r10 = v5328;

    // 0x180ab18db: mov r8, r14
    r8 = v4390;

    // 0x180ab18de: xor r8, rax
    r8 = v5384;

    // 0x180ab18e5: mov rcx, r8
    rcx = v5395;

    // 0x180ab18ec: mov r12, r8
    r12 = v5395;

    // 0x180ab1911: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3418;

    // 0x180ab191e: add r8, r15
    r8 = v4812;

    // 0x180ab192b: sub r12, r8
    r12 = v5476;

    // 0x180ab194a: mov rax, r14
    rax = v4390;

    // 0x180ab194d: xor rax, rdi
    rax = v5512;

    // 0x180ab1954: mov rcx, rax
    rcx = v5523;

    // 0x180ab195b: mov rdx, rax
    rdx = v5523;

    // 0x180ab1998: mov r11, rcx
    r11 = v5602;

    // 0x180ab19a5: mov rsi, r14
    rsi = v4390;

    // 0x180ab19a8: xor rsi, rax
    rsi = v5611;

    // 0x180ab19af: mov rcx, rsi
    rcx = v5622;

    // 0x180ab19b6: mov rdi, rsi
    rdi = v5622;

    // 0x180ab19d1: mov rax, rdi
    rax = v5662;

    // 0x180ab19d4: sub rax, r15
    rax = v5680;

    // 0x180ab19d7: sub rax, r9
    rax = v5682;

    // 0x180ab19da: sub rax, rbx
    rax = v5690;

    // 0x180ab19dd: sub rax, r12
    rax = v5698;

    // 0x180ab19ed: add r8, qword ptr [rbp - 0x68]
    r8 = v2792;

    // 0x180ab19f1: add r8, r12
    r8 = v5724;

    // 0x180ab1a05: mov r9, r11
    r9 = v5609;

    // 0x180ab1a0f: add rax, rcx
    rax = v5742;

    // 0x180ab1a16: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2818;

    // 0x180ab1a1a: sub rdi, rdx
    rdi = v5786;

    // 0x180ab1a1d: mov r12, qword ptr [rbp - 0x38]
    r12 = v4355;

    // 0x180ab1a21: mov rax, r12
    rax = v5796;

    // 0x180ab1a28: add rdx, rax
    rdx = v5800;

    // 0x180ab1a2b: mov r8, qword ptr [rbp - 0x78]
    r8 = v2938;

    // 0x180ab1a2f: sub r8, rdx
    r8 = v5812;

    // 0x180ab1a32: mov rbx, r8
    rbx = v5814;

    // 0x180ab1a35: mov r10, qword ptr [rbp - 0x58]
    r10 = v4552;

    // 0x180ab1a3d: add rax, rbx
    rax = v5826;

    // 0x180ab1a40: sub rdi, rax
    rdi = v5788;

    // 0x180ab1a43: mov rax, rdi
    rax = v5838;

    // 0x180ab1a46: mov r14, qword ptr [rbp - 0x20]
    r14 = v4733;

    // 0x180ab1a58: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3572;

    // 0x180ab1a62: sub rcx, rdx
    rcx = v5858;

    // 0x180ab1a65: sub rcx, rbx
    rcx = v5865;

    // 0x180ab1a68: sub rcx, rax
    rcx = v5873;

    // 0x180ab1a78: mov r13, qword ptr [rbp - 0x48]
    r13 = v5037;

    // 0x180ab1a84: add rax, rbx
    rax = v5826;

    // 0x180ab1a87: sub r8, rax
    r8 = v5814;

    // 0x180ab1a8a: sub r8, rsi
    r8 = v5915;

    // 0x180ab1a8d: add rbx, rdx
    rbx = v5804;

    // 0x180ab1a90: mov rdx, rdi
    rdx = v5838;

    // 0x180ab1a93: sub rdx, rcx
    rdx = v5939;

    // 0x180ab1a96: add rbx, rcx
    rbx = v5905;

    // 0x180ab1a99: mov rax, rdx
    rax = v5941;

    // 0x180ab1a9c: mov r11, qword ptr [rbp - 0x30]
    r11 = v5191;

    // 0x180ab1aa4: mov rcx, r8
    rcx = v5923;

    // 0x180ab1aa7: sub rcx, rax
    rcx = v5965;

    // 0x180ab1aaa: sub rdx, rax
    rdx = v5941;

    // 0x180ab1aad: add rbx, rax
    rbx = v5961;

    // 0x180ab1ab5: sub rdx, rcx
    rdx = v5975;

    // 0x180ab1ab8: add rbx, rcx
    rbx = v5991;

    // 0x180ab1abf: add rbx, rdx
    rbx = v6011;

    // 0x180ab1ac2: mov r9, qword ptr [rbp - 0x10]
    r9 = v2833;

    // 0x180ab1ac6: mov r8, qword ptr [rbp - 0x28]
    r8 = v2951;

    // 0x180ab1aca: sub r9, r8
    r9 = t11;

    // 0x180ab1acd: mov rax, r12
    rax = v5796;

    // 0x180ab1af2: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2912;

    // 0x180ab1b03: mov rcx, rdx
    rcx = v6073;

    // 0x180ab1b06: sub rcx, r8
    rcx = t12;

    // 0x180ab1b09: sub rcx, rax
    rcx = v6094;

    // 0x180ab1b10: add rcx, rax
    rcx = v6037;

    // 0x180ab1b13: sub r9, rcx
    r9 = v6027;

    // 0x180ab1b16: mov rdx, r9
    rdx = v6122;

    // 0x180ab1b28: lea rax, [rcx + r8]
    rax = v6025;

    // 0x180ab1b30: add rax, rsi
    rax = v6150;

    // 0x180ab1b33: sub r9, rsi
    r9 = v6122;

    // 0x180ab1b36: mov rsi, r12
    rsi = v6063;

    // 0x180ab1b39: sub rsi, rcx
    rsi = v6170;

    // 0x180ab1b3c: sub rsi, r8
    rsi = t13;

    // 0x180ab1b53: add rsi, rcx
    rsi = t14;

    // 0x180ab1b56: sub rsi, rdx
    rsi = v6208;

    // 0x180ab1b59: sub rsi, rdi
    rsi = v6216;

    // 0x180ab1b5c: mov rcx, r9
    rcx = v6162;

    // 0x180ab1b63: sub rsi, rcx
    rsi = v6224;

    // 0x180ab1b70: add rdx, rsi
    rdx = t15;

    // 0x180ab1b73: add rax, rcx
    rax = v6154;

    // 0x180ab1b76: mov rsi, r9
    rsi = v6162;

    // 0x180ab1b79: sub rsi, rcx
    rsi = v6264;

    // 0x180ab1b7c: mov r13, qword ptr [rbp - 0x18]
    r13 = v5486;

    // 0x180ab1b84: add rax, rdx
    rax = v6256;

    // 0x180ab1b87: sub rsi, rdx
    rsi = v6266;

    // 0x180ab1b8a: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5609;

    // 0x180ab1b95: add rsi, rax
    rsi = v6280;

    // 0x180ab1b9c: mov rax, qword ptr [rbp - 0x38]
    rax = v4355;

    // 0x180ab1ba0: mov r14, qword ptr [rbp - 0x98]
    r14 = v3035;

    // 0x180ab1bbc: mov r8, qword ptr [rbp - 0x88]
    r8 = v3007;

    // 0x180ab1bc3: add r8, rax
    r8 = v6349;

    // 0x180ab1bc6: mov r9, r12
    r9 = v6063;

    // 0x180ab1be8: sub r14, rax
    r14 = v6323;

    // 0x180ab1beb: sub r14, rcx
    r14 = v6396;

    // 0x180ab1bee: mov rdx, r14
    rdx = v6404;

    // 0x180ab1bf6: mov r12, qword ptr [rbp - 0x80]
    r12 = v3557;

    // 0x180ab1bfd: sub r12, rcx
    r12 = v6420;

    // 0x180ab1c00: sub r12, rdx
    r12 = v6428;

    // 0x180ab1c10: mov rsi, r9
    rsi = v6359;

    // 0x180ab1c16: mov r10, qword ptr [rbp - 0x48]
    r10 = v5037;

    // 0x180ab1c35: sub rsi, rcx
    rsi = v6490;

    // 0x180ab1c38: sub rsi, rdx
    rsi = v6498;

    // 0x180ab1c3b: add rdx, r12
    rdx = v6466;

    // 0x180ab1c3e: sub rsi, r12
    rsi = v6506;

    // 0x180ab1c41: sub r14, rdx
    r14 = v6404;

    // 0x180ab1c44: mov rdi, r14
    rdi = v6530;

    // 0x180ab1c47: mov r12, qword ptr [rbp - 0x30]
    r12 = v5191;

    // 0x180ab1c4f: sub rsi, rdi
    rsi = v6522;

    // 0x180ab1c5f: add rax, qword ptr [rbp - 0x90]
    rax = v3448;

    // 0x180ab1c66: add rax, rcx
    rax = v6564;

    // 0x180ab1c69: add rax, rdx
    rax = v6572;

    // 0x180ab1c6c: mov rcx, r14
    rcx = v6530;

    // 0x180ab1c6f: sub rcx, rdi
    rcx = v6588;

    // 0x180ab1c72: add rax, rdi
    rax = v6580;

    // 0x180ab1c79: sub rcx, r8
    rcx = v6590;

    // 0x180ab1c7c: add rax, r8
    rax = v6598;

    // 0x180ab1c83: add rax, rcx
    rax = v6618;

    // 0x180ab1c86: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2906;

    // 0x180ab1c8d: sub rcx, r9
    rcx = t16;

    // 0x180ab1c90: sub rcx, qword ptr [rbp - 0x50]
    rcx = t17;

    // 0x180ab1c9e: add rdx, rcx
    rdx = t18;

    // 0x180ab1ca8: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4669;

    // 0x180ab1cbc: mov rdx, r12
    rdx = v6540;

    // 0x180ab1cbf: or rdx, r10
    rdx = v6464;

    // 0x180ab1cc6: mov r14, r10
    r14 = v6464;

    // 0x180ab1cd8: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2673;

    // 0x180ab1cdf: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5767;

    // 0x180ab1cea: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6302;

    // 0x180ab1cfd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2925;

    // 0x180ab1d01: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3987;

    // 0x180ab1d08: sub rcx, rsi
    rcx = t19;

    // 0x180ab1d15: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4355;

    // 0x180ab1d2f: add rsi, rdx
    rsi = v6786;

    // 0x180ab1d32: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2805;

    // 0x180ab1d39: sub r9, rsi
    r9 = t20;

    // 0x180ab1d3c: mov r10, rsi
    r10 = v6814;

    // 0x180ab1d46: mov r8, r9
    r8 = v6824;

    // 0x180ab1d49: mov r11, qword ptr [rbp - 0x58]
    r11 = v4552;

    // 0x180ab1d51: add rdx, r8
    rdx = v6849;

    // 0x180ab1d54: sub rcx, rdx
    rcx = v6788;

    // 0x180ab1d68: mov rsi, rcx
    rsi = v6861;

    // 0x180ab1d6b: mov r12, qword ptr [rbp - 0x20]
    r12 = v4733;

    // 0x180ab1d76: sub rdx, r8
    rdx = v6897;

    // 0x180ab1d79: sub rdx, rsi
    rdx = v6905;

    // 0x180ab1d89: mov rcx, r14
    rcx = v6710;

    // 0x180ab1d98: add rsi, r8
    rsi = v6849;

    // 0x180ab1d9b: sub r9, rsi
    r9 = v6824;

    // 0x180ab1d9e: sub r9, rdi
    r9 = v6958;

    // 0x180ab1dab: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2792;

    // 0x180ab1ddf: sub rdx, r13
    rdx = v6976;

    // 0x180ab1dec: mov r10, qword ptr [rbp - 0x30]
    r10 = v5191;

    // 0x180ab1df4: sub rdx, r14
    rdx = v7045;

    // 0x180ab1e08: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5486;

    // 0x180ab1e0c: or rsi, r11
    rsi = v6847;

    // 0x180ab1e19: add rdi, rax
    rdi = v7097;

    // 0x180ab1e24: sub rax, rdi
    rax = v6806;

    // 0x180ab1e31: add rdx, rax
    rdx = v7130;

    // 0x180ab1e3c: sub rax, rdx
    rax = v7122;

    // 0x180ab1e49: add rdx, rax
    rdx = v7163;

    // 0x180ab1e54: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6861;

    // 0x180ab1e58: sub rdi, r15
    rdi = v7188;

    // 0x180ab1e5b: mov r11, rdi
    r11 = v7190;

    // 0x180ab1e62: sub rax, rdx
    rax = v7155;

    // 0x180ab1e6f: add r12, rax
    r12 = v7212;

    // 0x180ab1e76: sub rax, r12
    rax = v7204;

    // 0x180ab1e83: add r15, rax
    r15 = v7234;

    // 0x180ab1e86: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5486;

    // 0x180ab1e8e: sub rax, r15
    rax = v7226;

    // 0x180ab1e9b: add rdx, rax
    rdx = v7258;

    // 0x180ab1e9e: mov rax, r9
    rax = v6966;

    // 0x180ab1ea1: sub rax, r11
    rax = v7268;

    // 0x180ab1eaf: sub rdi, r11
    rdi = v7190;

    // 0x180ab1eb2: sub rdi, rax
    rdi = v7293;

    // 0x180ab1eb5: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5609;

    // 0x180ab1ec0: or rsi, r10
    rsi = v7309;

    // 0x180ab1ec3: mov rax, qword ptr [rbp - 0x10]
    rax = v7069;

    // 0x180ab1ed7: or r10, rcx
    r10 = v7244;

    // 0x180ab1eda: mov rax, qword ptr [rbp - 0x98]
    rax = v6472;

    // 0x180ab1ef5: or r9, qword ptr [rbp - 0x28]
    r9 = v7387;

    // 0x180ab1ef9: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6658;

    // 0x180ab1f00: imul rdx, r9
    rdx = v7396;

    // 0x180ab1f04: sub rax, rdx
    rax = t21;

    // 0x180ab1f11: add rcx, rax
    rcx = t22;

    // 0x180ab1f14: add rdx, qword ptr [rbp - 0x88]
    rdx = t23;

    // 0x180ab1f25: add rax, rdx
    rax = t24;

    // 0x180ab1f2c: add rax, rcx
    rax = v7430;

    // 0x180ab1f2f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2673;

    // 0x180ab1f3d: add r8, qword ptr [rbp - 0xa8]
    r8 = v6814;

    // 0x180ab1f44: add r8, qword ptr [rbp - 0x70]
    r8 = v7463;

    // 0x180ab1f48: add r8, r11
    r8 = v7471;

    // 0x180ab1f4b: add r8, qword ptr [rbp - 0xb8]
    r8 = v7479;

    // 0x180ab1f52: add r8, rdi
    r8 = v7487;

    // 0x180ab1f5c: mov r8, rcx
    r8 = v7450;

    // 0x180ab1f5f: mov rax, qword ptr [rbp - 0x138]
    rax = v2846;

    // 0x180ab1f66: sub rax, qword ptr [rbp - 0xb0]
    rax = t25;

    // 0x180ab1f6d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6043;

    // 0x180ab1f74: sub rax, rdx
    rax = t26;

    // 0x180ab1f77: mov rcx, rax
    rcx = v7528;

    // 0x180ab1f84: add rax, rcx
    rax = t27;

    // 0x180ab1f87: imul rax, r9
    rax = v7540;

    // 0x180ab1f8b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6190;

    // 0x180ab1f95: sub rcx, rax
    rcx = t28;

    // 0x180ab1f98: mov rdx, rcx
    rdx = v7562;

    // 0x180ab1fa5: add rcx, rdx
    rcx = t29;

    // 0x180ab1fac: add rax, qword ptr [rbp - 0x78]
    rax = t30;

    // 0x180ab1fb0: add rax, rcx
    rax = v7586;

    // 0x180ab1fba: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2964;

    // 0x180ab1fd5: or rsi, qword ptr [rbp - 0x28]
    rsi = v6692;

    // 0x180ab1fd9: or rsi, qword ptr [rbp - 0x20]
    rsi = v4733;

    // 0x180ab1fe1: add rsi, qword ptr [rbp - 0x130]
    rsi = v3201;

    // 0x180ab1fef: add r14, r13
    r14 = v7004;

    // 0x180ab1ffc: add rax, r14
    rax = v7678;

    // 0x180ab1fff: add rax, qword ptr [rbp - 0x10]
    rax = v7680;

    // 0x180ab200a: mov rax, qword ptr [rbp - 0x38]
    rax = v7010;

    // 0x180ab201c: add rbx, qword ptr [rbp - 0x120]
    rbx = v2831;

    // 0x180ab2023: add rbx, qword ptr [rbp - 0x68]
    rbx = v7728;

    // 0x180ab2027: add rbx, qword ptr [rbp - 0x58]
    rbx = v7736;

    // 0x180ab202b: add rbx, qword ptr [rbp - 0x48]
    rbx = v7744;

    // 0x180ab202f: add rbx, r12
    rbx = v7752;

    // 0x180ab2032: add rbx, r15
    rbx = v7760;

    // 0x180ab2035: add rbx, qword ptr [rbp - 0x40]
    rbx = v7768;

    // 0x180ab204a: mov r12, r8
    r12 = v7514;

    // 0x180ab2054: pop rbp
    rbp = v2057;

    // 0x1803e2207: mov rsp, r12
    rsp = v7802;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6015;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6756;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6630;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7442;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7495;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7594;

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
    rax = v7651;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7846;

    // 0x18014a178: mov rax, rcx
    rax = v7844;

    // 0x18014a185: mov rsi, rcx
    rsi = v7844;

    // 0x18014a188: imul rsi, r11
    rsi = t31;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7952;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t32;

    // 0x18014a193: mov rcx, rsi
    rcx = v7952;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t33;

    // 0x18014a19a: shr rdx, cl
    rdx = t34;

    // 0x18014a19d: xor rdx, rsi
    rdx = t35;

    // 0x18014a1a0: imul rdx, r11
    rdx = t36;

    // 0x18014a1a4: xor rdx, rax
    rdx = t37;

    // 0x18014a1b1: imul rax, rdx
    rax = t38;

    // 0x18014a1bf: xor rcx, rax
    rcx = t39;

    // 0x18014a1d1: imul rdx, rax
    rdx = t40;

    // 0x18014a1df: xor rsi, rdx
    rsi = t41;

    // 0x18014a1e2: mov r11, rcx
    r11 = v8007;

    // 0x18014a1ea: mov rax, r11
    rax = v8037;

    // 0x18014a1ed: mul r10
    rax = t42;
    rdx = t43;

    // 0x18014a1f0: div r8
    rax = t44;
    rdx = t45;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t46;
    *(uint8_t*)0x7fff001fee4e = t47;
    *(uint8_t*)0x7fff001fee4d = t48;
    *(uint8_t*)0x7fff001fee4c = t49;
    *(uint8_t*)0x7fff001fee4b = t50;
    *(uint8_t*)0x7fff001fee4a = t51;
    *(uint8_t*)0x7fff001fee49 = t52;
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
    *(uint8_t*)0x7fff001fee7f = t53;
    *(uint8_t*)0x7fff001fee7e = t54;
    *(uint8_t*)0x7fff001fee7d = t55;
    *(uint8_t*)0x7fff001fee7c = t56;
    *(uint8_t*)0x7fff001fee7b = t57;
    *(uint8_t*)0x7fff001fee7a = t58;
    *(uint8_t*)0x7fff001fee79 = t59;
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
    *(uint8_t*)0x7fff001fee27 = t60;
    *(uint8_t*)0x7fff001fee26 = t61;
    *(uint8_t*)0x7fff001fee25 = t62;
    *(uint8_t*)0x7fff001fee24 = t63;
    *(uint8_t*)0x7fff001fee23 = t64;
    *(uint8_t*)0x7fff001fee22 = t65;
    *(uint8_t*)0x7fff001fee21 = t66;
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
    *(uint8_t*)0x7fff001feebf = t67;
    *(uint8_t*)0x7fff001feebe = t68;
    *(uint8_t*)0x7fff001feebd = t69;
    *(uint8_t*)0x7fff001feebc = t70;
    *(uint8_t*)0x7fff001feebb = t71;
    *(uint8_t*)0x7fff001feeba = t72;
    *(uint8_t*)0x7fff001feeb9 = t73;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t74;
    *(uint8_t*)0x7fff001feec6 = t75;
    *(uint8_t*)0x7fff001feec5 = t76;
    *(uint8_t*)0x7fff001feec4 = t77;
    *(uint8_t*)0x7fff001feec3 = t78;
    *(uint8_t*)0x7fff001feec2 = t79;
    *(uint8_t*)0x7fff001feec1 = t80;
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
    *(uint8_t*)0x7fff001feee7 = t81;
    *(uint8_t*)0x7fff001feee6 = t82;
    *(uint8_t*)0x7fff001feee5 = t83;
    *(uint8_t*)0x7fff001feee4 = t84;
    *(uint8_t*)0x7fff001feee3 = t85;
    *(uint8_t*)0x7fff001feee2 = t86;
    *(uint8_t*)0x7fff001feee1 = t87;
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
    *(uint8_t*)0x7fff001feeff = t88;
    *(uint8_t*)0x7fff001feefe = t89;
    *(uint8_t*)0x7fff001feefd = t90;
    *(uint8_t*)0x7fff001feefc = t91;
    *(uint8_t*)0x7fff001feefb = t92;
    *(uint8_t*)0x7fff001feefa = t93;
    *(uint8_t*)0x7fff001feef9 = t94;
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
    *(uint8_t*)0x7fff001fef0f = t95;
    *(uint8_t*)0x7fff001fef0e = t96;
    *(uint8_t*)0x7fff001fef0d = t97;
    *(uint8_t*)0x7fff001fef0c = t98;
    *(uint8_t*)0x7fff001fef0b = t99;
    *(uint8_t*)0x7fff001fef0a = t100;
    *(uint8_t*)0x7fff001fef09 = t101;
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
    *(uint8_t*)0x7fff001fef37 = t102;
    *(uint8_t*)0x7fff001fef36 = t103;
    *(uint8_t*)0x7fff001fef35 = t104;
    *(uint8_t*)0x7fff001fef34 = t105;
    *(uint8_t*)0x7fff001fef33 = t106;
    *(uint8_t*)0x7fff001fef32 = t107;
    *(uint8_t*)0x7fff001fef31 = t108;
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
    *(uint8_t*)0x7fff001fef67 = t109;
    *(uint8_t*)0x7fff001fef66 = t110;
    *(uint8_t*)0x7fff001fef65 = t111;
    *(uint8_t*)0x7fff001fef64 = t112;
    *(uint8_t*)0x7fff001fef63 = t113;
    *(uint8_t*)0x7fff001fef62 = t114;
    *(uint8_t*)0x7fff001fef61 = t115;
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
    *(uint8_t*)0x7fff001fef7f = t116;
    *(uint8_t*)0x7fff001fef7e = t117;
    *(uint8_t*)0x7fff001fef7d = t118;
    *(uint8_t*)0x7fff001fef7c = t119;
    *(uint8_t*)0x7fff001fef7b = t120;
    *(uint8_t*)0x7fff001fef7a = t121;
    *(uint8_t*)0x7fff001fef79 = t122;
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
    *(uint8_t*)0x7fff001fefbf = t123;
    *(uint8_t*)0x7fff001fefbe = t124;
    *(uint8_t*)0x7fff001fefbd = t125;
    *(uint8_t*)0x7fff001fefbc = t126;
    *(uint8_t*)0x7fff001fefbb = t127;
    *(uint8_t*)0x7fff001fefba = t128;
    *(uint8_t*)0x7fff001fefb9 = t129;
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

    // 0x180390d0f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800584a1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800584b2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ab102f: push rbp
    *(uint8_t*)0x7fff001fee37 = t123;
    *(uint8_t*)0x7fff001fee36 = t124;
    *(uint8_t*)0x7fff001fee35 = t125;
    *(uint8_t*)0x7fff001fee34 = t126;
    *(uint8_t*)0x7fff001fee33 = t127;
    *(uint8_t*)0x7fff001fee32 = t128;
    *(uint8_t*)0x7fff001fee31 = t129;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ab103e: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x180ab1047: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t130;
    *(uint8_t*)0x7fff001fed7e = t131;
    *(uint8_t*)0x7fff001fed7d = t132;
    *(uint8_t*)0x7fff001fed7c = t133;
    *(uint8_t*)0x7fff001fed7b = t134;
    *(uint8_t*)0x7fff001fed7a = t135;
    *(uint8_t*)0x7fff001fed79 = t136;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x180ab1053: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t137;
    *(uint8_t*)0x7fff001fede6 = t138;
    *(uint8_t*)0x7fff001fede5 = t139;
    *(uint8_t*)0x7fff001fede4 = t140;
    *(uint8_t*)0x7fff001fede3 = t141;
    *(uint8_t*)0x7fff001fede2 = t142;
    *(uint8_t*)0x7fff001fede1 = t143;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x180ab1061: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t144;
    *(uint8_t*)0x7fff001fee26 = t145;
    *(uint8_t*)0x7fff001fee25 = t146;
    *(uint8_t*)0x7fff001fee24 = t147;
    *(uint8_t*)0x7fff001fee23 = t148;
    *(uint8_t*)0x7fff001fee22 = t149;
    *(uint8_t*)0x7fff001fee21 = t150;
    *(uint64_t*)0x7fff001fee20 = v2833;

    // 0x180ab1082: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t151;
    *(uint8_t*)0x7fff001fecfe = t152;
    *(uint8_t*)0x7fff001fecfd = t153;
    *(uint8_t*)0x7fff001fecfc = t154;
    *(uint8_t*)0x7fff001fecfb = t155;
    *(uint8_t*)0x7fff001fecfa = t156;
    *(uint8_t*)0x7fff001fecf9 = t157;
    *(uint64_t*)0x7fff001fecf8 = v2846;

    // 0x180ab1093: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xfe27f1eca39bcfd9;

    // 0x180ab1096: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180ab10a6: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xfe27f1eca39bcfda;

    // 0x180ab10c0: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2912;

    // 0x180ab10cf: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t158;
    *(uint8_t*)0x7fff001fedf6 = t159;
    *(uint8_t*)0x7fff001fedf5 = t160;
    *(uint8_t*)0x7fff001fedf4 = t161;
    *(uint8_t*)0x7fff001fedf3 = t162;
    *(uint8_t*)0x7fff001fedf2 = t163;
    *(uint8_t*)0x7fff001fedf1 = t164;
    *(uint64_t*)0x7fff001fedf0 = v2925;

    // 0x180ab10db: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t165;
    *(uint8_t*)0x7fff001fedbe = t166;
    *(uint8_t*)0x7fff001fedbd = t167;
    *(uint8_t*)0x7fff001fedbc = t168;
    *(uint8_t*)0x7fff001fedbb = t169;
    *(uint8_t*)0x7fff001fedba = t170;
    *(uint8_t*)0x7fff001fedb9 = t171;
    *(uint64_t*)0x7fff001fedb8 = v2938;

    // 0x180ab10e7: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t172;
    *(uint8_t*)0x7fff001fee0e = t173;
    *(uint8_t*)0x7fff001fee0d = t174;
    *(uint8_t*)0x7fff001fee0c = t175;
    *(uint8_t*)0x7fff001fee0b = t176;
    *(uint8_t*)0x7fff001fee0a = t177;
    *(uint8_t*)0x7fff001fee09 = t178;
    *(uint64_t*)0x7fff001fee08 = v2951;

    // 0x180ab10f3: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2964;

    // 0x180ab1102: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t179;
    *(uint8_t*)0x7fff001fee16 = t180;
    *(uint8_t*)0x7fff001fee15 = t181;
    *(uint8_t*)0x7fff001fee14 = t182;
    *(uint8_t*)0x7fff001fee13 = t183;
    *(uint8_t*)0x7fff001fee12 = t184;
    *(uint8_t*)0x7fff001fee11 = t185;
    *(uint64_t*)0x7fff001fee10 = v2977;

    // 0x180ab113d: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3007;

    // 0x180ab1147: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t186;
    *(uint8_t*)0x7fff001fed9e = t187;
    *(uint8_t*)0x7fff001fed9d = t188;
    *(uint8_t*)0x7fff001fed9c = t189;
    *(uint8_t*)0x7fff001fed9b = t190;
    *(uint8_t*)0x7fff001fed9a = t191;
    *(uint8_t*)0x7fff001fed99 = t192;
    *(uint64_t*)0x7fff001fed98 = v3035;

    // 0x180ab1152: cmp r9, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab1187: mov qword ptr [r9 + rsi], r10
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xa;
    *(uint64_t*)0x18 = v3110;

    // 0x180ab118e: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t193;
    *(uint8_t*)0x7fff001fed96 = t194;
    *(uint8_t*)0x7fff001fed95 = t195;
    *(uint8_t*)0x7fff001fed94 = t196;
    *(uint8_t*)0x7fff001fed93 = t197;
    *(uint8_t*)0x7fff001fed92 = t198;
    *(uint8_t*)0x7fff001fed91 = t199;
    *(uint64_t*)0x7fff001fed90 = v2906;

    // 0x180ab119c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2904;

    // 0x180ab11ad: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x3;
    *(uint8_t*)0x7fff001fed0e = 0x2b;
    *(uint8_t*)0x7fff001fed0d = 0x34;
    *(uint8_t*)0x7fff001fed0c = 0xcc;
    *(uint8_t*)0x7fff001fed0b = 0x1e;
    *(uint8_t*)0x7fff001fed0a = 0xf5;
    *(uint8_t*)0x7fff001fed09 = 0x67;
    *(uint64_t*)0x7fff001fed08 = v3181;

    // 0x180ab11c1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xe0;
    *(uint8_t*)0x7fff001fed06 = 0xe6;
    *(uint8_t*)0x7fff001fed05 = 0x4c;
    *(uint8_t*)0x7fff001fed04 = 0x9c;
    *(uint8_t*)0x7fff001fed03 = 0x72;
    *(uint8_t*)0x7fff001fed02 = 0x18;
    *(uint8_t*)0x7fff001fed01 = 0xc5;
    *(uint64_t*)0x7fff001fed00 = v3201;

    // 0x180ab11c8: mov qword ptr [rsi + r11], rax
    *(uint8_t*)0x7 = 0xe0;
    *(uint8_t*)0x6 = 0xe6;
    *(uint8_t*)0x5 = 0x4c;
    *(uint8_t*)0x4 = 0x9c;
    *(uint8_t*)0x3 = 0x72;
    *(uint8_t*)0x2 = 0x18;
    *(uint8_t*)0x1 = 0xc5;
    *(uint64_t*)0x0 = v3201;

    // 0x180ab11f2: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x180ab120a: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xa94823a403b1c667;

    // 0x180ab121c: cmp rbx, r13
    *(bytes<0>*)<sym> = 0xa94823a403b1c668;

    // 0x180ab1255: cmp rbx, r13
    *(bytes<0>*)<sym> = 0x875fde0204c5528a;

    // 0x180ab128f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x7c;
    *(uint8_t*)0x7fff001feda2 = 0xb;
    *(uint8_t*)0x7fff001feda1 = 0x92;
    *(uint64_t*)0x7fff001feda0 = v3448;

    // 0x180ab12a3: mov qword ptr [rax + r10], r8
    *(uint8_t*)0x180330ee7 = 0x0;
    *(uint8_t*)0x180330ee6 = 0x0;
    *(uint8_t*)0x180330ee5 = 0x0;
    *(uint8_t*)0x180330ee4 = 0x0;
    *(uint8_t*)0x180330ee3 = 0x7c;
    *(uint8_t*)0x180330ee2 = 0xb;
    *(uint8_t*)0x180330ee1 = 0x92;
    *(uint64_t*)0x180330ee0 = v3467;

    // 0x180ab12ce: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v2831;

    // 0x180ab12e9: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3557;

    // 0x180ab1360: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3357;

    // 0x180ab137b: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3418;

    // 0x180ab13e8: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x180330eef = 0x0;
    *(uint8_t*)0x180330eee = 0x0;
    *(uint8_t*)0x180330eed = 0x0;
    *(uint8_t*)0x180330eec = 0x0;
    *(uint8_t*)0x180330eeb = 0x61;
    *(uint8_t*)0x180330eea = 0x8c;
    *(uint8_t*)0x180330ee9 = 0x13;
    *(uint64_t*)0x180330ee8 = v3853;

    // 0x180ab14c2: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v3987;

    // 0x180ab1508: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x9d;
    *(uint8_t*)0x7fff001fed1e = 0x3;
    *(uint8_t*)0x7fff001fed1d = 0xa9;
    *(uint8_t*)0x7fff001fed1c = 0x25;
    *(uint8_t*)0x7fff001fed1b = 0xb3;
    *(uint8_t*)0x7fff001fed1a = 0xce;
    *(uint8_t*)0x7fff001fed19 = 0x76;
    *(uint64_t*)0x7fff001fed18 = v4192;

    // 0x180ab155f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe175d819c4f5a7ec;

    // 0x180ab1593: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4355;

    // 0x180ab1605: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x65;
    *(uint8_t*)0x7fff001fed36 = 0x1c;
    *(uint8_t*)0x7fff001fed35 = 0x20;
    *(uint8_t*)0x7fff001fed34 = 0xfb;
    *(uint8_t*)0x7fff001fed33 = 0x21;
    *(uint8_t*)0x7fff001fed32 = 0x6;
    *(uint8_t*)0x7fff001fed31 = 0xc9;
    *(uint64_t*)0x7fff001fed30 = v4488;

    // 0x180ab1623: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4528;

    // 0x180ab1631: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4552;

    // 0x180ab1690: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x4f;
    *(uint8_t*)0x7fff001fed3e = 0x6c;
    *(uint8_t*)0x7fff001fed3d = 0x5;
    *(uint8_t*)0x7fff001fed3c = 0xdf;
    *(uint8_t*)0x7fff001fed3b = 0xe;
    *(uint8_t*)0x7fff001fed3a = 0xb9;
    *(uint8_t*)0x7fff001fed39 = 0x15;
    *(uint64_t*)0x7fff001fed38 = v4669;

    // 0x180ab16c8: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4733;

    // 0x180ab16d6: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0xa6;
    *(uint8_t*)0x7fff001fed26 = 0x9;
    *(uint8_t*)0x7fff001fed25 = 0xc4;
    *(uint8_t*)0x7fff001fed24 = 0x1f;
    *(uint8_t*)0x7fff001fed23 = 0x4a;
    *(uint8_t*)0x7fff001fed22 = 0xf;
    *(uint8_t*)0x7fff001fed21 = 0xef;
    *(uint64_t*)0x7fff001fed20 = v4762;

    // 0x180ab17a1: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x7f;
    *(uint8_t*)0x7fff001fed5e = 0xdc;
    *(uint8_t*)0x7fff001fed5d = 0xab;
    *(uint8_t*)0x7fff001fed5c = 0x44;
    *(uint8_t*)0x7fff001fed5b = 0xff;
    *(uint8_t*)0x7fff001fed5a = 0xe4;
    *(uint8_t*)0x7fff001fed59 = 0x62;
    *(uint64_t*)0x7fff001fed58 = v3572;

    // 0x180ab17bf: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v5037;

    // 0x180ab180b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7c10954ce7e7c062;

    // 0x180ab183e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5191;

    // 0x180ab184c: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x62;
    *(uint8_t*)0x7fff001fed2e = 0x7;
    *(uint8_t*)0x7fff001fed2d = 0xb;
    *(uint8_t*)0x7fff001fed2c = 0x73;
    *(uint8_t*)0x7fff001fed2b = 0xb4;
    *(uint8_t*)0x7fff001fed2a = 0xcf;
    *(uint8_t*)0x7fff001fed29 = 0x3e;
    *(uint64_t*)0x7fff001fed28 = v5220;

    // 0x180ab1931: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5486;

    // 0x180ab197e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x654cead224551f62;

    // 0x180ab19ca: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x33;
    *(uint8_t*)0x7fff001fed46 = 0x24;
    *(uint8_t*)0x7fff001fed45 = 0x4a;
    *(uint8_t*)0x7fff001fed44 = 0x10;
    *(uint8_t*)0x7fff001fed43 = 0x54;
    *(uint8_t*)0x7fff001fed42 = 0x52;
    *(uint8_t*)0x7fff001fed41 = 0x4e;
    *(uint64_t*)0x7fff001fed40 = v5662;

    // 0x180ab1a08: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5609;

    // 0x180ab1a12: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x40;
    *(uint8_t*)0x7fff001fedd6 = 0xbf;
    *(uint8_t*)0x7fff001fedd5 = 0xfc;
    *(uint8_t*)0x7fff001fedd4 = 0xfc;
    *(uint8_t*)0x7fff001fedd3 = 0xbf;
    *(uint8_t*)0x7fff001fedd2 = 0x67;
    *(uint8_t*)0x7fff001fedd1 = 0xab;
    *(uint64_t*)0x7fff001fedd0 = v5767;

    // 0x180ab1ae1: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x6b;
    *(uint8_t*)0x7fff001fed4e = 0x9e;
    *(uint8_t*)0x7fff001fed4d = 0x6;
    *(uint8_t*)0x7fff001fed4c = 0xe0;
    *(uint8_t*)0x7fff001fed4b = 0xe5;
    *(uint8_t*)0x7fff001fed4a = 0x8e;
    *(uint8_t*)0x7fff001fed49 = 0xae;
    *(uint64_t*)0x7fff001fed48 = v6043;

    // 0x180ab1aff: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xdf;
    *(uint8_t*)0x7fff001fedbe = 0x9;
    *(uint8_t*)0x7fff001fedbd = 0x80;
    *(uint8_t*)0x7fff001fedbc = 0x39;
    *(uint8_t*)0x7fff001fedbb = 0x7a;
    *(uint8_t*)0x7fff001fedba = 0x5f;
    *(uint8_t*)0x7fff001fedb9 = 0xb0;
    *(uint64_t*)0x7fff001fedb8 = v6073;

    // 0x180ab1b4c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x22;
    *(uint8_t*)0x7fff001fed56 = 0x29;
    *(uint8_t*)0x7fff001fed55 = 0xc;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x9c;
    *(uint8_t*)0x7fff001fed52 = 0xb6;
    *(uint8_t*)0x7fff001fed51 = 0xf8;
    *(uint64_t*)0x7fff001fed50 = v6190;

    // 0x180ab1b98: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t200;
    *(uint8_t*)0x7fff001fee26 = t201;
    *(uint8_t*)0x7fff001fee25 = t202;
    *(uint8_t*)0x7fff001fee24 = t203;
    *(uint8_t*)0x7fff001fee23 = t204;
    *(uint8_t*)0x7fff001fee22 = t205;
    *(uint8_t*)0x7fff001fee21 = t206;
    *(uint64_t*)0x7fff001fee20 = v6302;

    // 0x180ab1bb8: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xdb;
    *(uint8_t*)0x7fff001fede6 = 0xa0;
    *(uint8_t*)0x7fff001fede5 = 0xf;
    *(uint8_t*)0x7fff001fede4 = 0xa;
    *(uint8_t*)0x7fff001fede3 = 0xcc;
    *(uint8_t*)0x7fff001fede2 = 0x7;
    *(uint8_t*)0x7fff001fede1 = 0x81;
    *(uint64_t*)0x7fff001fede0 = v6331;

    // 0x180ab1bcd: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xdb;
    *(uint8_t*)0x7fff001fedae = 0xa0;
    *(uint8_t*)0x7fff001fedad = 0x8f;
    *(uint8_t*)0x7fff001fedac = 0x9;
    *(uint8_t*)0x7fff001fedab = 0xcc;
    *(uint8_t*)0x7fff001fedaa = 0x27;
    *(uint8_t*)0x7fff001feda9 = 0x71;
    *(uint64_t*)0x7fff001feda8 = v6361;

    // 0x180ab1c2b: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0xa2;
    *(uint8_t*)0x7fff001fed9e = 0x31;
    *(uint8_t*)0x7fff001fed9d = 0x18;
    *(uint8_t*)0x7fff001fed9c = 0x12;
    *(uint8_t*)0x7fff001fed9b = 0xe3;
    *(uint8_t*)0x7fff001fed9a = 0x13;
    *(uint8_t*)0x7fff001fed99 = 0xa7;
    *(uint64_t*)0x7fff001fed98 = v6472;

    // 0x180ab1ca1: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t207;
    *(uint8_t*)0x7fff001fed96 = t208;
    *(uint8_t*)0x7fff001fed95 = t209;
    *(uint8_t*)0x7fff001fed94 = t210;
    *(uint8_t*)0x7fff001fed93 = t211;
    *(uint8_t*)0x7fff001fed92 = t212;
    *(uint8_t*)0x7fff001fed91 = t213;
    *(uint64_t*)0x7fff001fed90 = v6658;

    // 0x180ab1cc2: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6692;

    // 0x180ab1ce3: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = 0x40;
    *(uint8_t*)0x7fff001fee46 = 0xbf;
    *(uint8_t*)0x7fff001fee45 = 0xfc;
    *(uint8_t*)0x7fff001fee44 = 0xfc;
    *(uint8_t*)0x7fff001fee43 = 0xbf;
    *(uint8_t*)0x7fff001fee42 = 0x67;
    *(uint8_t*)0x7fff001fee41 = 0xab;
    *(uint64_t*)0x7fff001fee40 = v6732;

    // 0x180ab1ce6: mov qword ptr [rcx + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6015;

    // 0x180ab1cee: mov qword ptr [rcx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t214;
    *(uint8_t*)0x7fff001feebe = t215;
    *(uint8_t*)0x7fff001feebd = t216;
    *(uint8_t*)0x7fff001feebc = t217;
    *(uint8_t*)0x7fff001feebb = t218;
    *(uint8_t*)0x7fff001feeba = t219;
    *(uint8_t*)0x7fff001feeb9 = t220;
    *(uint64_t*)0x7fff001feeb8 = v6756;

    // 0x180ab1cf2: mov qword ptr [rcx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x7c;
    *(uint8_t*)0x7fff001feec2 = 0xb;
    *(uint8_t*)0x7fff001feec1 = 0x92;
    *(uint64_t*)0x7fff001feec0 = v6630;

    // 0x180ab1d3f: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xe0;
    *(uint8_t*)0x7fff001fed8e = 0xe6;
    *(uint8_t*)0x7fff001fed8d = 0x4c;
    *(uint8_t*)0x7fff001fed8c = 0x9c;
    *(uint8_t*)0x7fff001fed8b = 0x72;
    *(uint8_t*)0x7fff001fed8a = 0x18;
    *(uint8_t*)0x7fff001fed89 = 0xc5;
    *(uint64_t*)0x7fff001fed88 = v6814;

    // 0x180ab1d57: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t221;
    *(uint8_t*)0x7fff001fedf6 = t222;
    *(uint8_t*)0x7fff001fedf5 = t223;
    *(uint8_t*)0x7fff001fedf4 = t224;
    *(uint8_t*)0x7fff001fedf3 = t225;
    *(uint8_t*)0x7fff001fedf2 = t226;
    *(uint8_t*)0x7fff001fedf1 = t227;
    *(uint64_t*)0x7fff001fedf0 = v6861;

    // 0x180ab1d94: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6937;

    // 0x180ab1ddb: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xe4;
    *(uint8_t*)0x7fff001fedfe = 0x87;
    *(uint8_t*)0x7fff001fedfd = 0x30;
    *(uint8_t*)0x7fff001fedfc = 0x8b;
    *(uint8_t*)0x7fff001fedfb = 0xad;
    *(uint8_t*)0x7fff001fedfa = 0x30;
    *(uint8_t*)0x7fff001fedf9 = 0xab;
    *(uint64_t*)0x7fff001fedf8 = v7010;

    // 0x180ab1e04: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7069;

    // 0x180ab1e20: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7107;

    // 0x180ab1e38: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7140;

    // 0x180ab1e50: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7173;

    // 0x180ab1ea8: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7278;

    // 0x180ab1ecb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7324;

    // 0x180ab1ed3: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7339;

    // 0x180ab1f36: mov qword ptr [rcx + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t228;
    *(uint8_t*)0x7fff001feee6 = t229;
    *(uint8_t*)0x7fff001feee5 = t230;
    *(uint8_t*)0x7fff001feee4 = t231;
    *(uint8_t*)0x7fff001feee3 = t232;
    *(uint8_t*)0x7fff001feee2 = t233;
    *(uint8_t*)0x7fff001feee1 = t234;
    *(uint64_t*)0x7fff001feee0 = v7442;

    // 0x180ab1f55: mov qword ptr [rcx + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = 0xe0;
    *(uint8_t*)0x7fff001fef0e = 0xe6;
    *(uint8_t*)0x7fff001fef0d = 0x4c;
    *(uint8_t*)0x7fff001fef0c = 0x9c;
    *(uint8_t*)0x7fff001fef0b = 0x72;
    *(uint8_t*)0x7fff001fef0a = 0x18;
    *(uint8_t*)0x7fff001fef09 = 0xc5;
    *(uint64_t*)0x7fff001fef08 = v7495;

    // 0x180ab1fb3: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t235;
    *(uint8_t*)0x7fff001fef36 = t236;
    *(uint8_t*)0x7fff001fef35 = t237;
    *(uint8_t*)0x7fff001fef34 = t238;
    *(uint8_t*)0x7fff001fef33 = t239;
    *(uint8_t*)0x7fff001fef32 = t240;
    *(uint8_t*)0x7fff001fef31 = t241;
    *(uint64_t*)0x7fff001fef30 = v7594;

    // 0x180ab1fe8: mov qword ptr [r8 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0xe0;
    *(uint8_t*)0x7fff001fefb6 = 0xe6;
    *(uint8_t*)0x7fff001fefb5 = 0x4c;
    *(uint8_t*)0x7fff001fefb4 = 0x9c;
    *(uint8_t*)0x7fff001fefb3 = 0x72;
    *(uint8_t*)0x7fff001fefb2 = 0x18;
    *(uint8_t*)0x7fff001fefb1 = 0xc5;
    *(uint64_t*)0x7fff001fefb0 = v7651;

    // 0x180ab2003: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x5e;
    *(uint8_t*)0x7fff001fefde = 0x10;
    *(uint8_t*)0x7fff001fefdd = 0xc4;
    *(uint8_t*)0x7fff001fefdc = 0xeb;
    *(uint8_t*)0x7fff001fefdb = 0x1d;
    *(uint8_t*)0x7fff001fefda = 0xfa;
    *(uint8_t*)0x7fff001fefd9 = 0x3e;
    *(uint64_t*)0x7fff001fefd8 = v7688;

    // 0x180ab2015: mov qword ptr [r8 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7709;

    // 0x1803e220a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x22;
    *(uint64_t*)0x7fff001fee38 = 0x1803e220f;

    // 0x1803e2217: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x22;
    *(uint64_t*)0x7fff001feff8 = 0x1803e221c;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t242;
    *(uint8_t*)0x7fff001feff6 = t243;
    *(uint8_t*)0x7fff001feff5 = t244;
    *(uint8_t*)0x7fff001feff4 = t245;
    *(uint8_t*)0x7fff001feff3 = t246;
    *(uint8_t*)0x7fff001feff2 = t247;
    *(uint8_t*)0x7fff001feff1 = t248;
    *(uint64_t*)0x7fff001feff0 = v7872;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t249;
    *(uint8_t*)0x7fff001fefee = t250;
    *(uint8_t*)0x7fff001fefed = t251;
    *(uint8_t*)0x7fff001fefec = t252;
    *(uint8_t*)0x7fff001fefeb = t253;
    *(uint8_t*)0x7fff001fefea = t254;
    *(uint8_t*)0x7fff001fefe9 = t255;
    *(uint64_t*)0x7fff001fefe8 = v7830;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t256;
    *(uint8_t*)0x7fff001fefe6 = t257;
    *(uint8_t*)0x7fff001fefe5 = t258;
    *(uint8_t*)0x7fff001fefe4 = t259;
    *(uint8_t*)0x7fff001fefe3 = t260;
    *(uint8_t*)0x7fff001fefe2 = t261;
    *(uint8_t*)0x7fff001fefe1 = t262;
    *(uint64_t*)0x7fff001fefe0 = v7864;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7858;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t263;
```
