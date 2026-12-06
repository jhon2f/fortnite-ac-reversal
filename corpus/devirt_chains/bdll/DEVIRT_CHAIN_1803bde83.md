# Devirtualized pseudocode — chain bdll_1803bde83

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bde83` |
| seed | `0x233c5e3af33307bb` |
| insns_emulated | `926` |
| expected_insns | `834` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 823 |
| raw mem_writes | 1111 |
| stmts after lifting | 1934 |
| constant-only writes before fold | 1273 |
| constant-only writes after fold  | 1273 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 633 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2859 - v2874)
    t2 = (v3290 - v2874)
    t3 = (v3000 - v3351)
    t4 = (v3654 + v3627)
    t5 = (v3669 + v3661)
    t6 = (v5519 - v5521)
    t7 = (v5877 - v5537)
    t8 = (v5893 - v5537)
    t9 = (v5355 - v5537)
   t10 = (v6089 - v6091)
   t11 = (v6093 + v6061)
   t12 = (v6113 - v6091)
   t13 = (v6131 - v6123)
   t14 = (v6273 - v6461)
   t15 = (v6314 - v6461)
   t16 = (v6494 + v6502)
   t17 = (v6526 - v6528)
   t18 = (v6550 - v6542)
   t19 = (v6081 - v6766)
   t20 = (v6768 + v6061)
   t21 = (v6051 - v6766)
   t22 = (v7149 * v7147)
   t23 = (v7155 >> 0x20)
   t24 = (v7164 >> 0x3c)
   t25 = (v7157 >> (zext<64>(extract<7:0>(v7166)) & 0x3f))
   t26 = (v7173 ^ v7151)
   t27 = (v7180 * v7147)
   t28 = (v7187 ^ v7145)
   t29 = (v7198 * v7191)
   t30 = (v7204 ^ v7200)
   t31 = (v7191 * v7221)
   t32 = (v7227 ^ v7223)
   t33 = extract<63:0>(bvudiv(0x0, zext<?>(v7035)))
   t34 = extract<63:0>(bvurem(0x0, zext<?>(v7035)))
   t35 = extract<63:56>(v2059)
   t36 = extract<55:48>(v2059)
   t37 = extract<47:40>(v2059)
   t38 = extract<39:32>(v2059)
   t39 = extract<31:24>(v2059)
   t40 = extract<23:16>(v2059)
   t41 = extract<15:8>(v2059)
   t42 = extract<63:56>(v2050)
   t43 = extract<55:48>(v2050)
   t44 = extract<47:40>(v2050)
   t45 = extract<39:32>(v2050)
   t46 = extract<31:24>(v2050)
   t47 = extract<23:16>(v2050)
   t48 = extract<15:8>(v2050)
   t49 = extract<63:56>(v2056)
   t50 = extract<55:48>(v2056)
   t51 = extract<47:40>(v2056)
   t52 = extract<39:32>(v2056)
   t53 = extract<31:24>(v2056)
   t54 = extract<23:16>(v2056)
   t55 = extract<15:8>(v2056)
   t56 = extract<63:56>(v2048)
   t57 = extract<55:48>(v2048)
   t58 = extract<47:40>(v2048)
   t59 = extract<39:32>(v2048)
   t60 = extract<31:24>(v2048)
   t61 = extract<23:16>(v2048)
   t62 = extract<15:8>(v2048)
   t63 = extract<63:56>(v2049)
   t64 = extract<55:48>(v2049)
   t65 = extract<47:40>(v2049)
   t66 = extract<39:32>(v2049)
   t67 = extract<31:24>(v2049)
   t68 = extract<23:16>(v2049)
   t69 = extract<15:8>(v2049)
   t70 = extract<63:56>(v2055)
   t71 = extract<55:48>(v2055)
   t72 = extract<47:40>(v2055)
   t73 = extract<39:32>(v2055)
   t74 = extract<31:24>(v2055)
   t75 = extract<23:16>(v2055)
   t76 = extract<15:8>(v2055)
   t77 = extract<63:56>(v2054)
   t78 = extract<55:48>(v2054)
   t79 = extract<47:40>(v2054)
   t80 = extract<39:32>(v2054)
   t81 = extract<31:24>(v2054)
   t82 = extract<23:16>(v2054)
   t83 = extract<15:8>(v2054)
   t84 = extract<63:56>(v2051)
   t85 = extract<55:48>(v2051)
   t86 = extract<47:40>(v2051)
   t87 = extract<39:32>(v2051)
   t88 = extract<31:24>(v2051)
   t89 = extract<23:16>(v2051)
   t90 = extract<15:8>(v2051)
   t91 = extract<63:56>(v2247)
   t92 = extract<55:48>(v2247)
   t93 = extract<47:40>(v2247)
   t94 = extract<39:32>(v2247)
   t95 = extract<31:24>(v2247)
   t96 = extract<23:16>(v2247)
   t97 = extract<15:8>(v2247)
   t98 = extract<63:56>(v2058)
   t99 = extract<55:48>(v2058)
  t100 = extract<47:40>(v2058)
  t101 = extract<39:32>(v2058)
  t102 = extract<31:24>(v2058)
  t103 = extract<23:16>(v2058)
  t104 = extract<15:8>(v2058)
  t105 = extract<63:56>(v2053)
  t106 = extract<55:48>(v2053)
  t107 = extract<47:40>(v2053)
  t108 = extract<39:32>(v2053)
  t109 = extract<31:24>(v2053)
  t110 = extract<23:16>(v2053)
  t111 = extract<15:8>(v2053)
  t112 = extract<63:56>(v2057)
  t113 = extract<55:48>(v2057)
  t114 = extract<47:40>(v2057)
  t115 = extract<39:32>(v2057)
  t116 = extract<31:24>(v2057)
  t117 = extract<23:16>(v2057)
  t118 = extract<15:8>(v2057)
  t119 = extract<63:56>(v2805)
  t120 = extract<55:48>(v2805)
  t121 = extract<47:40>(v2805)
  t122 = extract<39:32>(v2805)
  t123 = extract<31:24>(v2805)
  t124 = extract<23:16>(v2805)
  t125 = extract<15:8>(v2805)
  t126 = extract<63:56>(v2818)
  t127 = extract<55:48>(v2818)
  t128 = extract<47:40>(v2818)
  t129 = extract<39:32>(v2818)
  t130 = extract<31:24>(v2818)
  t131 = extract<23:16>(v2818)
  t132 = extract<15:8>(v2818)
  t133 = extract<63:56>(v2833)
  t134 = extract<55:48>(v2833)
  t135 = extract<47:40>(v2833)
  t136 = extract<39:32>(v2833)
  t137 = extract<31:24>(v2833)
  t138 = extract<23:16>(v2833)
  t139 = extract<15:8>(v2833)
  t140 = extract<63:56>(v2846)
  t141 = extract<55:48>(v2846)
  t142 = extract<47:40>(v2846)
  t143 = extract<39:32>(v2846)
  t144 = extract<31:24>(v2846)
  t145 = extract<23:16>(v2846)
  t146 = extract<15:8>(v2846)
  t147 = extract<63:56>(v2859)
  t148 = extract<55:48>(v2859)
  t149 = extract<47:40>(v2859)
  t150 = extract<39:32>(v2859)
  t151 = extract<31:24>(v2859)
  t152 = extract<23:16>(v2859)
  t153 = extract<15:8>(v2859)
  t154 = extract<63:56>(v2901)
  t155 = extract<55:48>(v2901)
  t156 = extract<47:40>(v2901)
  t157 = extract<39:32>(v2901)
  t158 = extract<31:24>(v2901)
  t159 = extract<23:16>(v2901)
  t160 = extract<15:8>(v2901)
  t161 = extract<63:56>(v2920)
  t162 = extract<55:48>(v2920)
  t163 = extract<47:40>(v2920)
  t164 = extract<39:32>(v2920)
  t165 = extract<31:24>(v2920)
  t166 = extract<23:16>(v2920)
  t167 = extract<15:8>(v2920)
  t168 = extract<63:56>(v2946)
  t169 = extract<55:48>(v2946)
  t170 = extract<47:40>(v2946)
  t171 = extract<39:32>(v2946)
  t172 = extract<31:24>(v2946)
  t173 = extract<23:16>(v2946)
  t174 = extract<15:8>(v2946)
  t175 = extract<63:56>(v2972)
  t176 = extract<55:48>(v2972)
  t177 = extract<47:40>(v2972)
  t178 = extract<39:32>(v2972)
  t179 = extract<31:24>(v2972)
  t180 = extract<23:16>(v2972)
  t181 = extract<15:8>(v2972)
  t182 = extract<63:56>(v2985)
  t183 = extract<55:48>(v2985)
  t184 = extract<47:40>(v2985)
  t185 = extract<39:32>(v2985)
  t186 = extract<31:24>(v2985)
  t187 = extract<23:16>(v2985)
  t188 = extract<15:8>(v2985)
  t189 = extract<63:56>(v5996)
  t190 = extract<55:48>(v5996)
  t191 = extract<47:40>(v5996)
  t192 = extract<39:32>(v5996)
  t193 = extract<31:24>(v5996)
  t194 = extract<23:16>(v5996)
  t195 = extract<15:8>(v5996)
  t196 = extract<63:56>(v6233)
  t197 = extract<55:48>(v6233)
  t198 = extract<47:40>(v6233)
  t199 = extract<39:32>(v6233)
  t200 = extract<31:24>(v6233)
  t201 = extract<23:16>(v6233)
  t202 = extract<15:8>(v6233)
  t203 = extract<63:56>(v6704)
  t204 = extract<55:48>(v6704)
  t205 = extract<47:40>(v6704)
  t206 = extract<39:32>(v6704)
  t207 = extract<31:24>(v6704)
  t208 = extract<23:16>(v6704)
  t209 = extract<15:8>(v6704)
  t210 = extract<63:56>(v6836)
  t211 = extract<55:48>(v6836)
  t212 = extract<47:40>(v6836)
  t213 = extract<39:32>(v6836)
  t214 = extract<31:24>(v6836)
  t215 = extract<23:16>(v6836)
  t216 = extract<15:8>(v6836)
  t217 = extract<63:56>(v7071)
  t218 = extract<55:48>(v7071)
  t219 = extract<47:40>(v7071)
  t220 = extract<39:32>(v7071)
  t221 = extract<31:24>(v7071)
  t222 = extract<23:16>(v7071)
  t223 = extract<15:8>(v7071)
  t224 = extract<63:56>(v7029)
  t225 = extract<55:48>(v7029)
  t226 = extract<47:40>(v7029)
  t227 = extract<39:32>(v7029)
  t228 = extract<31:24>(v7029)
  t229 = extract<23:16>(v7029)
  t230 = extract<15:8>(v7029)
  t231 = extract<63:56>(v7063)
  t232 = extract<55:48>(v7063)
  t233 = extract<47:40>(v7063)
  t234 = extract<39:32>(v7063)
  t235 = extract<31:24>(v7063)
  t236 = extract<23:16>(v7063)
  t237 = extract<15:8>(v7063)
  t238 = (v7057 & v7206)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a4144d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18147533a: mov rbp, rsp
    rbp = v2770;

    // 0x181475344: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18147534f: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18147535b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181475364: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x181475369: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181475375: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181475384: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x181475393: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1814753a2: sub rax, r14
    rax = t1;

    // 0x1814753b5: mov r10, qword ptr [r12 + 0xa0]
    r10 = v2055;

    // 0x1814753cc: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1814753d8: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1814753e7: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x181475405: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x181475411: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x181475420: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x181475428: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18147544b: mov rdi, r9
    rdi = v3013;

    // 0x181475465: or rax, rdi
    rax = v3028;

    // 0x181475468: mov rsi, r9
    rsi = v3013;

    // 0x18147548c: add rdx, rax
    rdx = v3144;

    // 0x1814754db: mov rsi, r8
    rsi = v2831;

    // 0x1814754de: mov rbx, r8
    rbx = v2831;

    // 0x181475515: mov r8, r10
    r8 = v2901;

    // 0x181475518: sub r8, r14
    r8 = t2;

    // 0x18147551b: mov r12, r15
    r12 = v2914;

    // 0x181475545: mov r10, rax
    r10 = v3336;

    // 0x18147554c: mov rax, r14
    rax = v2874;

    // 0x18147555c: mov r14, r11
    r14 = v2872;

    // 0x18147558a: add rdx, rdi
    rdx = v3312;

    // 0x1814755be: sub rdi, r8
    rdi = v3464;

    // 0x1814755d8: add rdx, r8
    rdx = v3501;

    // 0x1814755df: add rdx, r11
    rdx = v3509;

    // 0x1814755ef: sub rdi, r13
    rdi = v3531;

    // 0x181475613: mov r11, rax
    r11 = v3351;

    // 0x18147562a: add rbx, rdi
    rbx = v3576;

    // 0x181475631: sub rcx, rax
    rcx = t3;

    // 0x181475634: mov rax, r15
    rax = v2914;

    // 0x18147564c: add rdi, rcx
    rdi = t4;

    // 0x181475659: add rax, rdi
    rax = t5;

    // 0x181475666: mov rbx, r13
    rbx = v2998;

    // 0x181475669: xor rbx, rdi
    rbx = v3679;

    // 0x181475670: mov rcx, rbx
    rcx = v3690;

    // 0x181475677: mov r11, rbx
    r11 = v3690;

    // 0x18147568e: mov r14, r13
    r14 = v2998;

    // 0x181475691: xor r14, rbx
    r14 = v3726;

    // 0x181475698: mov rcx, r14
    rcx = v3737;

    // 0x18147569f: mov rsi, r14
    rsi = v3737;

    // 0x1814756be: mov rbx, r13
    rbx = v2998;

    // 0x1814756c1: xor rbx, rdi
    rbx = v3781;

    // 0x1814756c8: mov rcx, rbx
    rcx = v3792;

    // 0x1814756cf: mov r15, rbx
    r15 = v3792;

    // 0x1814756fa: mov rbx, r13
    rbx = v2998;

    // 0x1814756fd: xor rbx, rdi
    rbx = v3848;

    // 0x181475704: mov rcx, rbx
    rcx = v3859;

    // 0x18147570b: mov r15, rbx
    r15 = v3859;

    // 0x181475734: add r8, r13
    r8 = v2998;

    // 0x181475758: mov rax, qword ptr [rbp - 0x88]
    rax = v3271;

    // 0x181475777: mov r14, r13
    r14 = v2998;

    // 0x18147577a: xor r14, rax
    r14 = v4012;

    // 0x181475781: mov rcx, r14
    rcx = v4023;

    // 0x181475788: mov r15, r14
    r15 = v4023;

    // 0x1814757bc: mov r11, rcx
    r11 = v4100;

    // 0x1814757c9: mov r8, r13
    r8 = v2998;

    // 0x1814757cc: xor r8, rdx
    r8 = v4104;

    // 0x1814757d3: mov rcx, r8
    rcx = v4115;

    // 0x1814757da: mov rax, r8
    rax = v4115;

    // 0x1814757e7: mov r14, r11
    r14 = v4144;

    // 0x1814757ff: mov r8, r13
    r8 = v2998;

    // 0x181475802: xor r8, rdx
    r8 = v4175;

    // 0x181475809: mov rcx, r8
    rcx = v4186;

    // 0x181475810: mov r11, r8
    r11 = v4186;

    // 0x181475817: shr r11, cl
    r11 = v4201;

    // 0x18147583b: mov r11, r13
    r11 = v2998;

    // 0x18147583e: xor r11, rdx
    r11 = v4242;

    // 0x181475845: mov rcx, r11
    rcx = v4253;

    // 0x18147584c: mov rbx, r11
    rbx = v4253;

    // 0x181475853: shr rbx, cl
    rbx = v4268;

    // 0x181475874: mov r14, qword ptr [rbp - 0x10]
    r14 = v3362;

    // 0x181475885: sub rdx, rdi
    rdx = v4324;

    // 0x1814758a6: mov r8, r13
    r8 = v2998;

    // 0x1814758a9: xor r8, rsi
    r8 = v4367;

    // 0x1814758b0: mov rcx, r8
    rcx = v4378;

    // 0x1814758b7: mov r11, r8
    r11 = v4378;

    // 0x1814758e6: mov r9, rsi
    r9 = v4441;

    // 0x1814758fa: mov r8, r13
    r8 = v2998;

    // 0x1814758fd: xor r8, rsi
    r8 = v4461;

    // 0x181475904: mov rcx, r8
    rcx = v4472;

    // 0x18147590b: mov r12, r8
    r12 = v4472;

    // 0x18147591f: add rdx, rdi
    rdx = v4309;

    // 0x181475922: mov rax, r12
    rax = v4512;

    // 0x181475925: sub rax, rdx
    rax = v4527;

    // 0x18147593f: mov r8, r13
    r8 = v2998;

    // 0x181475942: xor r8, rsi
    r8 = v4547;

    // 0x181475949: mov rcx, r8
    rcx = v4558;

    // 0x181475950: mov rax, r8
    rax = v4558;

    // 0x18147595e: add rdi, rdx
    rdi = v4519;

    // 0x181475972: mov r8, r13
    r8 = v2998;

    // 0x181475975: xor r8, rdx
    r8 = v4610;

    // 0x18147597c: mov rcx, r8
    rcx = v4621;

    // 0x181475983: mov rsi, r8
    rsi = v4621;

    // 0x1814759a1: mov r8, r13
    r8 = v2998;

    // 0x1814759a4: xor r8, rdx
    r8 = v4668;

    // 0x1814759ab: mov rcx, r8
    rcx = v4679;

    // 0x1814759b2: mov r11, r8
    r11 = v4679;

    // 0x1814759e3: mov r9, qword ptr [rbp - 8]
    r9 = v3403;

    // 0x1814759f4: sub rdx, rdi
    rdx = v4755;

    // 0x181475a16: mov r10, r13
    r10 = v2998;

    // 0x181475a1d: xor r10, r8
    r10 = v4798;

    // 0x181475a24: mov rcx, r10
    rcx = v4820;

    // 0x181475a2b: mov r11, r10
    r11 = v4820;

    // 0x181475a6a: mov r8, r13
    r8 = v2998;

    // 0x181475a6d: xor r8, rax
    r8 = v4901;

    // 0x181475a74: mov rcx, r8
    rcx = v4912;

    // 0x181475a7b: mov rbx, r8
    rbx = v4912;

    // 0x181475a8f: mov rax, rbx
    rax = v4952;

    // 0x181475a92: sub rax, rdi
    rax = v4959;

    // 0x181475a95: sub rax, rdx
    rax = v4961;

    // 0x181475aaf: mov r13, qword ptr [rbp - 0x40]
    r13 = v3013;

    // 0x181475ab3: mov r8, r13
    r8 = v4989;

    // 0x181475ab6: xor r8, rsi
    r8 = v4987;

    // 0x181475abd: mov rcx, r8
    rcx = v5000;

    // 0x181475ac4: mov rax, r8
    rax = v5000;

    // 0x181475ad8: mov r15, r13
    r15 = v4989;

    // 0x181475adb: xor r15, r14
    r15 = v5029;

    // 0x181475ae2: mov rcx, r15
    rcx = v5040;

    // 0x181475ae9: mov r11, r15
    r11 = v5040;

    // 0x181475b1b: mov r8, r13
    r8 = v4989;

    // 0x181475b1e: xor r8, rax
    r8 = v5107;

    // 0x181475b25: mov rcx, r8
    rcx = v5118;

    // 0x181475b2c: mov r14, r8
    r14 = v5118;

    // 0x181475b51: mov rax, qword ptr [rbp - 0x10]
    rax = v3362;

    // 0x181475b58: mov r9, qword ptr [rbp - 0x28]
    r9 = v3300;

    // 0x181475b63: add r15, rdi
    r15 = v4591;

    // 0x181475b70: sub rax, r15
    rax = v5201;

    // 0x181475b93: mov r14, r13
    r14 = v4989;

    // 0x181475b96: xor r14, rsi
    r14 = v5244;

    // 0x181475b9d: mov rcx, r14
    rcx = v5255;

    // 0x181475ba4: mov r9, r14
    r9 = v5255;

    // 0x181475bd2: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3608;

    // 0x181475be4: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3637;

    // 0x181475be8: mov rsi, qword ptr [rsi + rcx]
    rsi = v3995;

    // 0x181475bf0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3938;

    // 0x181475bf4: mov rsi, qword ptr [rsi + rcx]
    rsi = v3995;

    // 0x181475c0d: xor r13, r9
    r13 = v5368;

    // 0x181475c14: mov rcx, r13
    rcx = v5377;

    // 0x181475c1b: mov r8, r13
    r8 = v5377;

    // 0x181475c2f: mov rcx, r8
    rcx = v5417;

    // 0x181475c32: sub rcx, rdi
    rcx = v5424;

    // 0x181475c35: sub rcx, rdx
    rcx = v5426;

    // 0x181475c38: sub rcx, r10
    rcx = v5434;

    // 0x181475c3b: sub rcx, rax
    rcx = v5442;

    // 0x181475c4b: add r15, qword ptr [rbp - 0x98]
    r15 = v2792;

    // 0x181475c52: add r15, rax
    r15 = v5468;

    // 0x181475c66: add rax, rdx
    rax = v5486;

    // 0x181475c69: mov r10, rax
    r10 = v5498;

    // 0x181475c73: mov r9, qword ptr [rbp - 0x50]
    r9 = v2972;

    // 0x181475c77: mov rax, qword ptr [rbp - 0x58]
    rax = v2920;

    // 0x181475c7b: sub r9, rax
    r9 = t6;

    // 0x181475c7e: mov r15, qword ptr [rbp - 0x68]
    r15 = v4334;

    // 0x181475c86: add r9, rax
    r9 = v5521;

    // 0x181475c89: mov rax, qword ptr [rbp - 0x48]
    rax = v3953;

    // 0x181475c9d: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4441;

    // 0x181475ca8: add rdx, rax
    rdx = v5545;

    // 0x181475cbf: mov rdi, qword ptr [rbp - 8]
    rdi = v4883;

    // 0x181475cce: sub r8, rax
    r8 = v5625;

    // 0x181475cde: mov r11, rax
    r11 = v5643;

    // 0x181475cfa: add rdx, rax
    rdx = v5659;

    // 0x181475d05: sub rax, rdx
    rax = v5655;

    // 0x181475d12: add rdx, rax
    rdx = v5692;

    // 0x181475d1d: sub rax, rdx
    rax = v5684;

    // 0x181475d2a: add r8, rax
    r8 = v5725;

    // 0x181475d2d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4765;

    // 0x181475d39: sub rax, r8
    rax = v5717;

    // 0x181475d46: add rbx, rax
    rbx = v5760;

    // 0x181475d49: mov r8, rdi
    r8 = v5608;

    // 0x181475d54: sub rax, rbx
    rax = v5752;

    // 0x181475d61: add rbx, rax
    rbx = v5795;

    // 0x181475d64: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5211;

    // 0x181475d73: sub rax, rbx
    rax = v5787;

    // 0x181475d80: add rbx, rax
    rbx = v5830;

    // 0x181475d99: or r14, rdi
    r14 = v5805;

    // 0x181475d9c: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2818;

    // 0x181475da0: sub rdi, r9
    rdi = t7;

    // 0x181475da3: mov rax, r13
    rax = v5565;

    // 0x181475daa: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2959;

    // 0x181475db1: sub rcx, r9
    rcx = t8;

    // 0x181475db4: sub rcx, rax
    rcx = v5895;

    // 0x181475dbb: mov rbx, rdx
    rbx = v5735;

    // 0x181475dc2: sub rdi, rdx
    rdi = v5879;

    // 0x181475dc5: add rdx, r9
    rdx = v5537;

    // 0x181475dc8: sub rsi, r9
    rsi = t9;

    // 0x181475dcb: sub rsi, rax
    rsi = v5935;

    // 0x181475dce: sub rsi, rcx
    rsi = v5943;

    // 0x181475dd5: add rdx, rdi
    rdx = v5927;

    // 0x181475dd8: sub rsi, rdi
    rsi = v5951;

    // 0x181475ddf: mov rdi, r14
    rdi = v5870;

    // 0x181475de6: add rsi, rdx
    rsi = v5963;

    // 0x181475de9: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x181475e03: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3362;

    // 0x181475e14: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2933;

    // 0x181475e3f: mov rax, r10
    rax = v6081;

    // 0x181475e42: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2985;

    // 0x181475e49: sub rax, rdx
    rax = t10;

    // 0x181475e4c: add rax, rsi
    rax = t11;

    // 0x181475e53: mov rcx, r9
    rcx = v6051;

    // 0x181475e56: sub rcx, rdx
    rcx = t12;

    // 0x181475e59: add rdx, rax
    rdx = v6091;

    // 0x181475e5c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2833;

    // 0x181475e63: sub rsi, rdx
    rsi = t13;

    // 0x181475e66: mov r8, r13
    r8 = v5565;

    // 0x181475e6d: sub rcx, rax
    rcx = v6115;

    // 0x181475e70: sub rcx, r8
    rcx = v6147;

    // 0x181475e77: add rcx, r8
    rcx = v6143;

    // 0x181475e7a: add rdx, rcx
    rdx = v6123;

    // 0x181475e7d: sub rsi, rcx
    rsi = v6133;

    // 0x181475e80: add rcx, rax
    rcx = v6109;

    // 0x181475e83: mov r14, qword ptr [rbp - 8]
    r14 = v4883;

    // 0x181475e8b: add rdx, rsi
    rdx = v6175;

    // 0x181475e8e: add rcx, rsi
    rcx = v6201;

    // 0x181475e98: add rcx, rdx
    rcx = v6205;

    // 0x181475eaa: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3362;

    // 0x181475ec1: mov rdx, rdi
    rdx = v6273;

    // 0x181475ec4: mov rax, qword ptr [rbp - 0x28]
    rax = v5323;

    // 0x181475ec8: sub rdx, rax
    rdx = v6281;

    // 0x181475ecf: add rdx, rax
    rdx = v6283;

    // 0x181475ee2: mov r11, qword ptr [rbp - 0x100]
    r11 = v2846;

    // 0x181475ee9: sub r11, rdx
    r11 = v6322;

    // 0x181475eec: mov r8, r13
    r8 = v5565;

    // 0x181475ef3: mov rax, rcx
    rax = v6314;

    // 0x181475ef6: sub rax, rdx
    rax = v6338;

    // 0x181475ef9: sub rax, r8
    rax = v6340;

    // 0x181475f0d: mov r15, rbx
    r15 = v5915;

    // 0x181475f14: sub r11, rsi
    r11 = v6324;

    // 0x181475f17: add rsi, rdx
    rsi = v6297;

    // 0x181475f1a: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3271;

    // 0x181475f21: sub rbx, rdx
    rbx = v6390;

    // 0x181475f24: sub rbx, r8
    rbx = v6392;

    // 0x181475f27: sub rbx, rax
    rbx = v6400;

    // 0x181475f2e: add rsi, r11
    rsi = v6416;

    // 0x181475f31: sub rbx, r11
    rbx = v6408;

    // 0x181475f34: mov r14, qword ptr [rbp - 0x18]
    r14 = v5870;

    // 0x181475f3c: add rbx, rsi
    rbx = v6420;

    // 0x181475f47: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2901;

    // 0x181475f4e: sub rdi, r11
    rdi = t14;

    // 0x181475f51: mov rbx, r13
    rbx = v5565;

    // 0x181475f54: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4334;

    // 0x181475f58: or rbx, rdx
    rbx = v6473;

    // 0x181475f5f: sub rcx, r11
    rcx = t15;

    // 0x181475f62: sub rcx, rdi
    rcx = v6486;

    // 0x181475f6f: add rcx, rsi
    rcx = t16;

    // 0x181475f76: add rcx, rdi
    rcx = v6482;

    // 0x181475f79: mov rax, r13
    rax = v5565;

    // 0x181475f7c: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2805;

    // 0x181475f83: mov r8, qword ptr [rbp - 0x90]
    r8 = v2959;

    // 0x181475f8a: sub rsi, r8
    rsi = t17;

    // 0x181475f91: add r8, rdx
    r8 = v6528;

    // 0x181475f94: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2946;

    // 0x181475f9b: sub rdi, r8
    rdi = t18;

    // 0x181475fa2: add rdx, rax
    rdx = v6560;

    // 0x181475fa5: sub rsi, rdx
    rsi = v6530;

    // 0x181475fac: mov r15, rsi
    r15 = v6580;

    // 0x181475faf: sub rdi, rax
    rdi = v6552;

    // 0x181475fb2: sub rdi, rsi
    rdi = v6586;

    // 0x181475fc3: sub rsi, qword ptr [rbp - 0x78]
    rsi = v6604;

    // 0x181475fd4: mov rsi, qword ptr [rbp - 8]
    rsi = v4883;

    // 0x181475fdc: mov r13, qword ptr [rbp - 0x38]
    r13 = v5340;

    // 0x181475fe3: sub r13, r15
    r13 = v6637;

    // 0x181475fe6: sub r13, rax
    r13 = v6645;

    // 0x181475fe9: sub r13, rdi
    r13 = v6653;

    // 0x181475ff4: or r14, rsi
    r14 = v6629;

    // 0x181475ff7: add r11, rcx
    r11 = v6461;

    // 0x181476001: add rcx, r11
    rcx = v6684;

    // 0x18147600c: add rax, r8
    rax = v6542;

    // 0x18147600f: add rax, r15
    rax = v6723;

    // 0x181476012: add rax, rdi
    rax = v6731;

    // 0x181476015: add rax, r13
    rax = v6739;

    // 0x181476020: mov rax, qword ptr [rbp - 0x118]
    rax = v2859;

    // 0x181476027: sub r10, rax
    r10 = t19;

    // 0x18147602a: add r10, qword ptr [rbp - 0x60]
    r10 = t20;

    // 0x181476032: sub r9, rax
    r9 = t21;

    // 0x181476035: sub r9, r10
    r9 = v6788;

    // 0x18147603d: add r9, r10
    r9 = v6784;

    // 0x181476040: add rax, r9
    rax = v6766;

    // 0x18147604a: add r9, rax
    r9 = v6816;

    // 0x181476055: add rdx, qword ptr [rbp - 0x78]
    rdx = v2998;

    // 0x181476061: mov rax, qword ptr [rbp - 0x58]
    rax = v5571;

    // 0x18147606c: add rax, qword ptr [rbp - 0x50]
    rax = v6876;

    // 0x181476070: mov rcx, rax
    rcx = v6884;

    // 0x181476080: add rax, qword ptr [rbp - 0xb0]
    rax = v6896;

    // 0x18147609e: add rax, qword ptr [rbp - 0xd0]
    rax = v3232;

    // 0x1814760a5: add rax, qword ptr [rbp - 0x48]
    rax = v6929;

    // 0x1814760a9: add rax, qword ptr [rbp - 0x40]
    rax = v6937;

    // 0x1814760ad: add rax, qword ptr [rbp - 0x30]
    rax = v6945;

    // 0x1814760b1: add rax, qword ptr [rbp - 0x20]
    rax = v6953;

    // 0x1814760b5: add rax, qword ptr [rbp - 0xc0]
    rax = v6961;

    // 0x1814760bc: add rax, qword ptr [rbp - 0xb8]
    rax = v6969;

    // 0x1814760de: pop rbp
    rbp = v2057;

    // 0x1803feca1: mov rsp, r12
    rsp = v6004;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5996;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6233;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6442;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6704;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6747;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6836;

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
    rax = v6855;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7045;

    // 0x18014a178: mov rax, rcx
    rax = v7043;

    // 0x18014a185: mov rsi, rcx
    rsi = v7043;

    // 0x18014a188: imul rsi, r11
    rsi = t22;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7151;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t23;

    // 0x18014a193: mov rcx, rsi
    rcx = v7151;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t24;

    // 0x18014a19a: shr rdx, cl
    rdx = t25;

    // 0x18014a19d: xor rdx, rsi
    rdx = t26;

    // 0x18014a1a0: imul rdx, r11
    rdx = t27;

    // 0x18014a1a4: xor rdx, rax
    rdx = t28;

    // 0x18014a1b1: imul rax, rdx
    rax = t29;

    // 0x18014a1bf: xor rcx, rax
    rcx = t30;

    // 0x18014a1d1: imul rdx, rax
    rdx = t31;

    // 0x18014a1df: xor rsi, rdx
    rsi = t32;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7206;

    // 0x18014a1ea: mov rax, r11
    rax = v7236;

    // 0x18014a1f0: div r8
    rax = t33;
    rdx = t34;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t35;
    *(uint8_t*)0x7fff001fee4e = t36;
    *(uint8_t*)0x7fff001fee4d = t37;
    *(uint8_t*)0x7fff001fee4c = t38;
    *(uint8_t*)0x7fff001fee4b = t39;
    *(uint8_t*)0x7fff001fee4a = t40;
    *(uint8_t*)0x7fff001fee49 = t41;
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
    *(uint8_t*)0x7fff001fee7f = t42;
    *(uint8_t*)0x7fff001fee7e = t43;
    *(uint8_t*)0x7fff001fee7d = t44;
    *(uint8_t*)0x7fff001fee7c = t45;
    *(uint8_t*)0x7fff001fee7b = t46;
    *(uint8_t*)0x7fff001fee7a = t47;
    *(uint8_t*)0x7fff001fee79 = t48;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t49;
    *(uint8_t*)0x7fff001fee26 = t50;
    *(uint8_t*)0x7fff001fee25 = t51;
    *(uint8_t*)0x7fff001fee24 = t52;
    *(uint8_t*)0x7fff001fee23 = t53;
    *(uint8_t*)0x7fff001fee22 = t54;
    *(uint8_t*)0x7fff001fee21 = t55;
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
    *(uint8_t*)0x7fff001feebf = t56;
    *(uint8_t*)0x7fff001feebe = t57;
    *(uint8_t*)0x7fff001feebd = t58;
    *(uint8_t*)0x7fff001feebc = t59;
    *(uint8_t*)0x7fff001feebb = t60;
    *(uint8_t*)0x7fff001feeba = t61;
    *(uint8_t*)0x7fff001feeb9 = t62;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t63;
    *(uint8_t*)0x7fff001feec6 = t64;
    *(uint8_t*)0x7fff001feec5 = t65;
    *(uint8_t*)0x7fff001feec4 = t66;
    *(uint8_t*)0x7fff001feec3 = t67;
    *(uint8_t*)0x7fff001feec2 = t68;
    *(uint8_t*)0x7fff001feec1 = t69;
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
    *(uint8_t*)0x7fff001feee7 = t70;
    *(uint8_t*)0x7fff001feee6 = t71;
    *(uint8_t*)0x7fff001feee5 = t72;
    *(uint8_t*)0x7fff001feee4 = t73;
    *(uint8_t*)0x7fff001feee3 = t74;
    *(uint8_t*)0x7fff001feee2 = t75;
    *(uint8_t*)0x7fff001feee1 = t76;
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
    *(uint8_t*)0x7fff001feeff = t77;
    *(uint8_t*)0x7fff001feefe = t78;
    *(uint8_t*)0x7fff001feefd = t79;
    *(uint8_t*)0x7fff001feefc = t80;
    *(uint8_t*)0x7fff001feefb = t81;
    *(uint8_t*)0x7fff001feefa = t82;
    *(uint8_t*)0x7fff001feef9 = t83;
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
    *(uint8_t*)0x7fff001fef0f = t84;
    *(uint8_t*)0x7fff001fef0e = t85;
    *(uint8_t*)0x7fff001fef0d = t86;
    *(uint8_t*)0x7fff001fef0c = t87;
    *(uint8_t*)0x7fff001fef0b = t88;
    *(uint8_t*)0x7fff001fef0a = t89;
    *(uint8_t*)0x7fff001fef09 = t90;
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
    *(uint8_t*)0x7fff001fef37 = t91;
    *(uint8_t*)0x7fff001fef36 = t92;
    *(uint8_t*)0x7fff001fef35 = t93;
    *(uint8_t*)0x7fff001fef34 = t94;
    *(uint8_t*)0x7fff001fef33 = t95;
    *(uint8_t*)0x7fff001fef32 = t96;
    *(uint8_t*)0x7fff001fef31 = t97;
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
    *(uint8_t*)0x7fff001fef67 = t98;
    *(uint8_t*)0x7fff001fef66 = t99;
    *(uint8_t*)0x7fff001fef65 = t100;
    *(uint8_t*)0x7fff001fef64 = t101;
    *(uint8_t*)0x7fff001fef63 = t102;
    *(uint8_t*)0x7fff001fef62 = t103;
    *(uint8_t*)0x7fff001fef61 = t104;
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
    *(uint8_t*)0x7fff001fef7f = t105;
    *(uint8_t*)0x7fff001fef7e = t106;
    *(uint8_t*)0x7fff001fef7d = t107;
    *(uint8_t*)0x7fff001fef7c = t108;
    *(uint8_t*)0x7fff001fef7b = t109;
    *(uint8_t*)0x7fff001fef7a = t110;
    *(uint8_t*)0x7fff001fef79 = t111;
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
    *(uint8_t*)0x7fff001fefbf = t112;
    *(uint8_t*)0x7fff001fefbe = t113;
    *(uint8_t*)0x7fff001fefbd = t114;
    *(uint8_t*)0x7fff001fefbc = t115;
    *(uint8_t*)0x7fff001fefbb = t116;
    *(uint8_t*)0x7fff001fefba = t117;
    *(uint8_t*)0x7fff001fefb9 = t118;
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

    // 0x1803bde9a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a4145e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a4146f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181475339: push rbp
    *(uint8_t*)0x7fff001fee37 = t112;
    *(uint8_t*)0x7fff001fee36 = t113;
    *(uint8_t*)0x7fff001fee35 = t114;
    *(uint8_t*)0x7fff001fee34 = t115;
    *(uint8_t*)0x7fff001fee33 = t116;
    *(uint8_t*)0x7fff001fee32 = t117;
    *(uint8_t*)0x7fff001fee31 = t118;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181475348: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x97;
    *(uint8_t*)0x7fff001fed9e = 0x4a;
    *(uint8_t*)0x7fff001fed9d = 0xfe;
    *(uint8_t*)0x7fff001fed9c = 0x5c;
    *(uint8_t*)0x7fff001fed9b = 0x13;
    *(uint8_t*)0x7fff001fed9a = 0xc7;
    *(uint8_t*)0x7fff001fed99 = 0xe;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x181475354: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t119;
    *(uint8_t*)0x7fff001fed26 = t120;
    *(uint8_t*)0x7fff001fed25 = t121;
    *(uint8_t*)0x7fff001fed24 = t122;
    *(uint8_t*)0x7fff001fed23 = t123;
    *(uint8_t*)0x7fff001fed22 = t124;
    *(uint8_t*)0x7fff001fed21 = t125;
    *(uint64_t*)0x7fff001fed20 = v2805;

    // 0x181475360: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t126;
    *(uint8_t*)0x7fff001fedd6 = t127;
    *(uint8_t*)0x7fff001fedd5 = t128;
    *(uint8_t*)0x7fff001fedd4 = t129;
    *(uint8_t*)0x7fff001fedd3 = t130;
    *(uint8_t*)0x7fff001fedd2 = t131;
    *(uint8_t*)0x7fff001fedd1 = t132;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x18147536e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t133;
    *(uint8_t*)0x7fff001fed3e = t134;
    *(uint8_t*)0x7fff001fed3d = t135;
    *(uint8_t*)0x7fff001fed3c = t136;
    *(uint8_t*)0x7fff001fed3b = t137;
    *(uint8_t*)0x7fff001fed3a = t138;
    *(uint8_t*)0x7fff001fed39 = t139;
    *(uint64_t*)0x7fff001fed38 = v2833;

    // 0x18147537d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t140;
    *(uint8_t*)0x7fff001fed36 = t141;
    *(uint8_t*)0x7fff001fed35 = t142;
    *(uint8_t*)0x7fff001fed34 = t143;
    *(uint8_t*)0x7fff001fed33 = t144;
    *(uint8_t*)0x7fff001fed32 = t145;
    *(uint8_t*)0x7fff001fed31 = t146;
    *(uint64_t*)0x7fff001fed30 = v2846;

    // 0x18147538c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t147;
    *(uint8_t*)0x7fff001fed1e = t148;
    *(uint8_t*)0x7fff001fed1d = t149;
    *(uint8_t*)0x7fff001fed1c = t150;
    *(uint8_t*)0x7fff001fed1b = t151;
    *(uint8_t*)0x7fff001fed1a = t152;
    *(uint8_t*)0x7fff001fed19 = t153;
    *(uint64_t*)0x7fff001fed18 = v2859;

    // 0x1814753b2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb4925e63004b3f3e;

    // 0x1814753bd: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t154;
    *(uint8_t*)0x7fff001fed5e = t155;
    *(uint8_t*)0x7fff001fed5d = t156;
    *(uint8_t*)0x7fff001fed5c = t157;
    *(uint8_t*)0x7fff001fed5b = t158;
    *(uint8_t*)0x7fff001fed5a = t159;
    *(uint8_t*)0x7fff001fed59 = t160;
    *(uint64_t*)0x7fff001fed58 = v2901;

    // 0x1814753d4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t161;
    *(uint8_t*)0x7fff001fedde = t162;
    *(uint8_t*)0x7fff001feddd = t163;
    *(uint8_t*)0x7fff001feddc = t164;
    *(uint8_t*)0x7fff001feddb = t165;
    *(uint8_t*)0x7fff001fedda = t166;
    *(uint8_t*)0x7fff001fedd9 = t167;
    *(uint64_t*)0x7fff001fedd8 = v2920;

    // 0x1814753e0: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2933;

    // 0x1814753ef: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t168;
    *(uint8_t*)0x7fff001fed2e = t169;
    *(uint8_t*)0x7fff001fed2d = t170;
    *(uint8_t*)0x7fff001fed2c = t171;
    *(uint8_t*)0x7fff001fed2b = t172;
    *(uint8_t*)0x7fff001fed2a = t173;
    *(uint8_t*)0x7fff001fed29 = t174;
    *(uint64_t*)0x7fff001fed28 = v2946;

    // 0x1814753fe: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v2959;

    // 0x18147540d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t175;
    *(uint8_t*)0x7fff001fede6 = t176;
    *(uint8_t*)0x7fff001fede5 = t177;
    *(uint8_t*)0x7fff001fede4 = t178;
    *(uint8_t*)0x7fff001fede3 = t179;
    *(uint8_t*)0x7fff001fede2 = t180;
    *(uint8_t*)0x7fff001fede1 = t181;
    *(uint64_t*)0x7fff001fede0 = v2972;

    // 0x181475419: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t182;
    *(uint8_t*)0x7fff001fed46 = t183;
    *(uint8_t*)0x7fff001fed45 = t184;
    *(uint8_t*)0x7fff001fed44 = t185;
    *(uint8_t*)0x7fff001fed43 = t186;
    *(uint8_t*)0x7fff001fed42 = t187;
    *(uint8_t*)0x7fff001fed41 = t188;
    *(uint64_t*)0x7fff001fed40 = v2985;

    // 0x181475430: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x18147544e: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3013;

    // 0x18147545a: cmp eax, esi
    *(bytes<0>*)<sym> = 0x18;

    // 0x18147546f: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814754b0: mov qword ptr [rdx + r14], rsi
    *(uint64_t*)0x7fff001fed90 = v3179;

    // 0x18147550e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x46;
    *(uint8_t*)0x7fff001fedae = 0x55;
    *(uint8_t*)0x7fff001fedad = 0x91;
    *(uint8_t*)0x7fff001fedac = 0xb5;
    *(uint8_t*)0x7fff001fedab = 0xd7;
    *(uint8_t*)0x7fff001fedaa = 0x6f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v3271;

    // 0x18147553f: cmp r11, r10
    *(bytes<0>*)<sym> = 0xfe88755e566abad2;

    // 0x181475548: mov qword ptr [r8 + r14], rdx
    *(uint64_t*)0x7fff001fed90 = v3213;

    // 0x18147557f: cmp r11, r8
    *(bytes<0>*)<sym> = 0xe5d7134ed8931b84;

    // 0x181475586: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3403;

    // 0x1814755ce: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v3232;

    // 0x18147560c: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x11;
    *(uint8_t*)0x7fff001fee26 = 0xc7;
    *(uint8_t*)0x7fff001fee25 = 0x5;
    *(uint8_t*)0x7fff001fee24 = 0x8b;
    *(uint8_t*)0x7fff001fee23 = 0x5b;
    *(uint8_t*)0x7fff001fee22 = 0x90;
    *(uint8_t*)0x7fff001fee21 = 0x54;
    *(uint64_t*)0x7fff001fee20 = v3362;

    // 0x18147562d: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3608;

    // 0x18147563b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3637;

    // 0x18147572c: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v3300;

    // 0x18147573b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3938;

    // 0x181475742: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3953;

    // 0x181475766: mov qword ptr [r9 + rcx], rax
    *(uint8_t*)0x7fff001fed97 = 0x46;
    *(uint8_t*)0x7fff001fed96 = 0x55;
    *(uint8_t*)0x7fff001fed95 = 0x91;
    *(uint8_t*)0x7fff001fed94 = 0xb5;
    *(uint8_t*)0x7fff001fed93 = 0xd7;
    *(uint8_t*)0x7fff001fed92 = 0x6f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v3995;

    // 0x18147579c: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x1803207ff = 0x0;
    *(uint8_t*)0x1803207fe = 0x0;
    *(uint8_t*)0x1803207fd = 0x0;
    *(uint8_t*)0x1803207fc = 0x0;
    *(uint8_t*)0x1803207fb = 0x0;
    *(uint8_t*)0x1803207fa = 0x0;
    *(uint8_t*)0x1803207f9 = 0x0;
    *(uint64_t*)0x1803207f8 = v3930;

    // 0x1814757b6: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb96a4a504cfb0ac2;

    // 0x1814757ea: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4144;

    // 0x18147588b: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4334;

    // 0x1814758d5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb168199a3f7fb65c;

    // 0x1814758e9: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4441;

    // 0x1814759fb: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4765;

    // 0x181475a19: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2998;

    // 0x181475a49: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x123d95bad112cbe3;

    // 0x181475a5c: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4883;

    // 0x181475b77: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5211;

    // 0x181475bc5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x463fa0957d2b6ef9;

    // 0x181475bd9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5323;

    // 0x181475bec: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x46;
    *(uint8_t*)0x7fff001fedfe = 0x55;
    *(uint8_t*)0x7fff001fedfd = 0x91;
    *(uint8_t*)0x7fff001fedfc = 0xb5;
    *(uint8_t*)0x7fff001fedfb = 0xd7;
    *(uint8_t*)0x7fff001fedfa = 0x6f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v5340;

    // 0x181475c6c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x79;
    *(uint8_t*)0x7fff001fed8e = 0xc4;
    *(uint8_t*)0x7fff001fed8d = 0xb3;
    *(uint8_t*)0x7fff001fed8c = 0x43;
    *(uint8_t*)0x7fff001fed8b = 0xc;
    *(uint8_t*)0x7fff001fed8a = 0x37;
    *(uint8_t*)0x7fff001fed89 = 0xf;
    *(uint64_t*)0x7fff001fed88 = v5498;

    // 0x181475cae: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x22;
    *(uint8_t*)0x7fff001fedde = 0x29;
    *(uint8_t*)0x7fff001feddd = 0xa8;
    *(uint8_t*)0x7fff001feddc = 0xc0;
    *(uint8_t*)0x7fff001feddb = 0x7e;
    *(uint8_t*)0x7fff001fedda = 0x9;
    *(uint8_t*)0x7fff001fedd9 = 0x57;
    *(uint64_t*)0x7fff001fedd8 = v5571;

    // 0x181475cc7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5610;

    // 0x181475d01: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5669;

    // 0x181475d19: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5702;

    // 0x181475d35: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5737;

    // 0x181475d50: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5772;

    // 0x181475d6c: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5807;

    // 0x181475d87: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5840;

    // 0x181475d92: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5855;

    // 0x181475de2: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5870;

    // 0x181475df0: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0x79;
    *(uint8_t*)0x7fff001fee46 = 0xc4;
    *(uint8_t*)0x7fff001fee45 = 0xb3;
    *(uint8_t*)0x7fff001fee44 = 0x43;
    *(uint8_t*)0x7fff001fee43 = 0xc;
    *(uint8_t*)0x7fff001fee42 = 0x37;
    *(uint8_t*)0x7fff001fee41 = 0xf;
    *(uint64_t*)0x7fff001fee40 = v5506;

    // 0x181475df4: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t189;
    *(uint8_t*)0x7fff001fee7e = t190;
    *(uint8_t*)0x7fff001fee7d = t191;
    *(uint8_t*)0x7fff001fee7c = t192;
    *(uint8_t*)0x7fff001fee7b = t193;
    *(uint8_t*)0x7fff001fee7a = t194;
    *(uint8_t*)0x7fff001fee79 = t195;
    *(uint64_t*)0x7fff001fee78 = v5996;

    // 0x181475e2e: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x26;
    *(uint8_t*)0x7fff001fedd6 = 0x1d;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x41;
    *(uint8_t*)0x7fff001fedd3 = 0x67;
    *(uint8_t*)0x7fff001fedd2 = 0xfd;
    *(uint8_t*)0x7fff001fedd1 = 0xdd;
    *(uint64_t*)0x7fff001fedd0 = v6061;

    // 0x181475e9b: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t196;
    *(uint8_t*)0x7fff001feebe = t197;
    *(uint8_t*)0x7fff001feebd = t198;
    *(uint8_t*)0x7fff001feebc = t199;
    *(uint8_t*)0x7fff001feebb = t200;
    *(uint8_t*)0x7fff001feeba = t201;
    *(uint8_t*)0x7fff001feeb9 = t202;
    *(uint64_t*)0x7fff001feeb8 = v6233;

    // 0x181475f3f: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6442;

    // 0x181476004: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t203;
    *(uint8_t*)0x7fff001feee6 = t204;
    *(uint8_t*)0x7fff001feee5 = t205;
    *(uint8_t*)0x7fff001feee4 = t206;
    *(uint8_t*)0x7fff001feee3 = t207;
    *(uint8_t*)0x7fff001feee2 = t208;
    *(uint8_t*)0x7fff001feee1 = t209;
    *(uint64_t*)0x7fff001feee0 = v6704;

    // 0x181476018: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x60;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x4;
    *(uint64_t*)0x7fff001fef08 = v6747;

    // 0x18147604d: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t210;
    *(uint8_t*)0x7fff001fef36 = t211;
    *(uint8_t*)0x7fff001fef35 = t212;
    *(uint8_t*)0x7fff001fef34 = t213;
    *(uint8_t*)0x7fff001fef33 = t214;
    *(uint8_t*)0x7fff001fef32 = t215;
    *(uint8_t*)0x7fff001fef31 = t216;
    *(uint64_t*)0x7fff001fef30 = v6836;

    // 0x181476059: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6855;

    // 0x181476087: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xe4;
    *(uint8_t*)0x7fff001fefde = 0xa7;
    *(uint8_t*)0x7fff001fefdd = 0x15;
    *(uint8_t*)0x7fff001fefdc = 0x1d;
    *(uint8_t*)0x7fff001fefdb = 0x68;
    *(uint8_t*)0x7fff001fefda = 0xbe;
    *(uint8_t*)0x7fff001fefd9 = 0x8c;
    *(uint64_t*)0x7fff001fefd8 = v6904;

    // 0x1803feca4: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xec;
    *(uint64_t*)0x7fff001fee38 = 0x1803feca9;

    // 0x1803fecb1: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xec;
    *(uint64_t*)0x7fff001feff8 = 0x1803fecb6;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t217;
    *(uint8_t*)0x7fff001feff6 = t218;
    *(uint8_t*)0x7fff001feff5 = t219;
    *(uint8_t*)0x7fff001feff4 = t220;
    *(uint8_t*)0x7fff001feff3 = t221;
    *(uint8_t*)0x7fff001feff2 = t222;
    *(uint8_t*)0x7fff001feff1 = t223;
    *(uint64_t*)0x7fff001feff0 = v7071;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t224;
    *(uint8_t*)0x7fff001fefee = t225;
    *(uint8_t*)0x7fff001fefed = t226;
    *(uint8_t*)0x7fff001fefec = t227;
    *(uint8_t*)0x7fff001fefeb = t228;
    *(uint8_t*)0x7fff001fefea = t229;
    *(uint8_t*)0x7fff001fefe9 = t230;
    *(uint64_t*)0x7fff001fefe8 = v7029;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t231;
    *(uint8_t*)0x7fff001fefe6 = t232;
    *(uint8_t*)0x7fff001fefe5 = t233;
    *(uint8_t*)0x7fff001fefe4 = t234;
    *(uint8_t*)0x7fff001fefe3 = t235;
    *(uint8_t*)0x7fff001fefe2 = t236;
    *(uint8_t*)0x7fff001fefe1 = t237;
    *(uint64_t*)0x7fff001fefe0 = v7063;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7057;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t238;
```
