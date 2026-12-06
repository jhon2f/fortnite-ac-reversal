# Devirtualized pseudocode — chain bdll_180402a2f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180402a2f` |
| seed | `0xcd3f211ae4e0567` |
| insns_emulated | `897` |
| expected_insns | `805` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 795 |
| raw mem_writes | 1094 |
| stmts after lifting | 1889 |
| constant-only writes before fold | 1246 |
| constant-only writes after fold  | 1246 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 589 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xc73b056866d9195e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2837 - v2831)
    t2 = (v3217 - v3012)
    t3 = (v2835 - v3094)
    t4 = (v3726 - v3742)
    t5 = (v3759 + v3751)
    t6 = (v3742 + v3094)
    t7 = -(v5577)
    t8 = (v5577 + v5589)
    t9 = (v5601 - v5593)
   t10 = (v5619 - v5593)
   t11 = -(v5964)
   t12 = (v6049 - v6031)
   t13 = (v6051 - v6022)
   t14 = (v6067 + v6059)
   t15 = (v6090 - v6092)
   t16 = (v6151 + v6041)
   t17 = (v6041 - v6092)
   t18 = (v6316 - v6308)
   t19 = (v6437 - v6280)
   t20 = (v6439 - v6079)
   t21 = (v6457 + v6455)
   t22 = (v6467 + v6290)
   t23 = (v6530 - v6532)
   t24 = (v6546 - v6532)
   t25 = (v6590 - v6532)
   t26 = (v6963 * v6961)
   t27 = (v6969 >> 0x20)
   t28 = (v6978 >> 0x3c)
   t29 = (v6971 >> (zext<64>(extract<7:0>(v6980)) & 0x3f))
   t30 = (v6987 ^ v6965)
   t31 = (v6994 * v6961)
   t32 = (v7001 ^ v6959)
   t33 = (v7012 * v7005)
   t34 = (v7018 ^ v7014)
   t35 = (v7005 * v7035)
   t36 = (v7041 ^ v7037)
   t37 = (v7060 * v6957)
   t38 = extract<127:64>((zext<?>(v7060) * 0x1bae98de))
   t39 = extract<63:0>(bvudiv(concat(v7063, v7062), zext<?>(v6849)))
   t40 = extract<63:0>(bvurem(concat(v7063, v7062), zext<?>(v6849)))
   t41 = extract<63:56>(v2059)
   t42 = extract<55:48>(v2059)
   t43 = extract<47:40>(v2059)
   t44 = extract<39:32>(v2059)
   t45 = extract<31:24>(v2059)
   t46 = extract<23:16>(v2059)
   t47 = extract<15:8>(v2059)
   t48 = extract<63:56>(v2050)
   t49 = extract<55:48>(v2050)
   t50 = extract<47:40>(v2050)
   t51 = extract<39:32>(v2050)
   t52 = extract<31:24>(v2050)
   t53 = extract<23:16>(v2050)
   t54 = extract<15:8>(v2050)
   t55 = extract<63:56>(v2056)
   t56 = extract<55:48>(v2056)
   t57 = extract<47:40>(v2056)
   t58 = extract<39:32>(v2056)
   t59 = extract<31:24>(v2056)
   t60 = extract<23:16>(v2056)
   t61 = extract<15:8>(v2056)
   t62 = extract<63:56>(v2048)
   t63 = extract<55:48>(v2048)
   t64 = extract<47:40>(v2048)
   t65 = extract<39:32>(v2048)
   t66 = extract<31:24>(v2048)
   t67 = extract<23:16>(v2048)
   t68 = extract<15:8>(v2048)
   t69 = extract<63:56>(v2049)
   t70 = extract<55:48>(v2049)
   t71 = extract<47:40>(v2049)
   t72 = extract<39:32>(v2049)
   t73 = extract<31:24>(v2049)
   t74 = extract<23:16>(v2049)
   t75 = extract<15:8>(v2049)
   t76 = extract<63:56>(v2055)
   t77 = extract<55:48>(v2055)
   t78 = extract<47:40>(v2055)
   t79 = extract<39:32>(v2055)
   t80 = extract<31:24>(v2055)
   t81 = extract<23:16>(v2055)
   t82 = extract<15:8>(v2055)
   t83 = extract<63:56>(v2054)
   t84 = extract<55:48>(v2054)
   t85 = extract<47:40>(v2054)
   t86 = extract<39:32>(v2054)
   t87 = extract<31:24>(v2054)
   t88 = extract<23:16>(v2054)
   t89 = extract<15:8>(v2054)
   t90 = extract<63:56>(v2051)
   t91 = extract<55:48>(v2051)
   t92 = extract<47:40>(v2051)
   t93 = extract<39:32>(v2051)
   t94 = extract<31:24>(v2051)
   t95 = extract<23:16>(v2051)
   t96 = extract<15:8>(v2051)
   t97 = extract<63:56>(v2247)
   t98 = extract<55:48>(v2247)
   t99 = extract<47:40>(v2247)
  t100 = extract<39:32>(v2247)
  t101 = extract<31:24>(v2247)
  t102 = extract<23:16>(v2247)
  t103 = extract<15:8>(v2247)
  t104 = extract<63:56>(v2058)
  t105 = extract<55:48>(v2058)
  t106 = extract<47:40>(v2058)
  t107 = extract<39:32>(v2058)
  t108 = extract<31:24>(v2058)
  t109 = extract<23:16>(v2058)
  t110 = extract<15:8>(v2058)
  t111 = extract<63:56>(v2053)
  t112 = extract<55:48>(v2053)
  t113 = extract<47:40>(v2053)
  t114 = extract<39:32>(v2053)
  t115 = extract<31:24>(v2053)
  t116 = extract<23:16>(v2053)
  t117 = extract<15:8>(v2053)
  t118 = extract<63:56>(v2057)
  t119 = extract<55:48>(v2057)
  t120 = extract<47:40>(v2057)
  t121 = extract<39:32>(v2057)
  t122 = extract<31:24>(v2057)
  t123 = extract<23:16>(v2057)
  t124 = extract<15:8>(v2057)
  t125 = extract<63:56>(v2805)
  t126 = extract<55:48>(v2805)
  t127 = extract<47:40>(v2805)
  t128 = extract<39:32>(v2805)
  t129 = extract<31:24>(v2805)
  t130 = extract<23:16>(v2805)
  t131 = extract<15:8>(v2805)
  t132 = extract<63:56>(v2818)
  t133 = extract<55:48>(v2818)
  t134 = extract<47:40>(v2818)
  t135 = extract<39:32>(v2818)
  t136 = extract<31:24>(v2818)
  t137 = extract<23:16>(v2818)
  t138 = extract<15:8>(v2818)
  t139 = extract<63:56>(v2831)
  t140 = extract<55:48>(v2831)
  t141 = extract<47:40>(v2831)
  t142 = extract<39:32>(v2831)
  t143 = extract<31:24>(v2831)
  t144 = extract<23:16>(v2831)
  t145 = extract<15:8>(v2831)
  t146 = extract<63:56>(v2986)
  t147 = extract<55:48>(v2986)
  t148 = extract<47:40>(v2986)
  t149 = extract<39:32>(v2986)
  t150 = extract<31:24>(v2986)
  t151 = extract<23:16>(v2986)
  t152 = extract<15:8>(v2986)
  t153 = extract<63:56>(v2999)
  t154 = extract<55:48>(v2999)
  t155 = extract<47:40>(v2999)
  t156 = extract<39:32>(v2999)
  t157 = extract<31:24>(v2999)
  t158 = extract<23:16>(v2999)
  t159 = extract<15:8>(v2999)
  t160 = extract<63:56>(v3014)
  t161 = extract<55:48>(v3014)
  t162 = extract<47:40>(v3014)
  t163 = extract<39:32>(v3014)
  t164 = extract<31:24>(v3014)
  t165 = extract<23:16>(v3014)
  t166 = extract<15:8>(v3014)
  t167 = extract<63:56>(v3040)
  t168 = extract<55:48>(v3040)
  t169 = extract<47:40>(v3040)
  t170 = extract<39:32>(v3040)
  t171 = extract<31:24>(v3040)
  t172 = extract<23:16>(v3040)
  t173 = extract<15:8>(v3040)
  t174 = extract<63:56>(v3066)
  t175 = extract<55:48>(v3066)
  t176 = extract<47:40>(v3066)
  t177 = extract<39:32>(v3066)
  t178 = extract<31:24>(v3066)
  t179 = extract<23:16>(v3066)
  t180 = extract<15:8>(v3066)
  t181 = extract<63:56>(v3079)
  t182 = extract<55:48>(v3079)
  t183 = extract<47:40>(v3079)
  t184 = extract<39:32>(v3079)
  t185 = extract<31:24>(v3079)
  t186 = extract<23:16>(v3079)
  t187 = extract<15:8>(v3079)
  t188 = extract<63:56>(v3012)
  t189 = extract<55:48>(v3012)
  t190 = extract<47:40>(v3012)
  t191 = extract<39:32>(v3012)
  t192 = extract<31:24>(v3012)
  t193 = extract<23:16>(v3012)
  t194 = extract<15:8>(v3012)
  t195 = extract<63:56>(v3781)
  t196 = extract<55:48>(v3781)
  t197 = extract<47:40>(v3781)
  t198 = extract<39:32>(v3781)
  t199 = extract<31:24>(v3781)
  t200 = extract<23:16>(v3781)
  t201 = extract<15:8>(v3781)
  t202 = extract<63:56>(v5984)
  t203 = extract<55:48>(v5984)
  t204 = extract<47:40>(v5984)
  t205 = extract<39:32>(v5984)
  t206 = extract<31:24>(v5984)
  t207 = extract<23:16>(v5984)
  t208 = extract<15:8>(v5984)
  t209 = extract<63:56>(v6243)
  t210 = extract<55:48>(v6243)
  t211 = extract<47:40>(v6243)
  t212 = extract<39:32>(v6243)
  t213 = extract<31:24>(v6243)
  t214 = extract<23:16>(v6243)
  t215 = extract<15:8>(v6243)
  t216 = extract<63:56>(v6471)
  t217 = extract<55:48>(v6471)
  t218 = extract<47:40>(v6471)
  t219 = extract<39:32>(v6471)
  t220 = extract<31:24>(v6471)
  t221 = extract<23:16>(v6471)
  t222 = extract<15:8>(v6471)
  t223 = extract<63:56>(v6155)
  t224 = extract<55:48>(v6155)
  t225 = extract<47:40>(v6155)
  t226 = extract<39:32>(v6155)
  t227 = extract<31:24>(v6155)
  t228 = extract<23:16>(v6155)
  t229 = extract<15:8>(v6155)
  t230 = extract<63:56>(v6885)
  t231 = extract<55:48>(v6885)
  t232 = extract<47:40>(v6885)
  t233 = extract<39:32>(v6885)
  t234 = extract<31:24>(v6885)
  t235 = extract<23:16>(v6885)
  t236 = extract<15:8>(v6885)
  t237 = extract<63:56>(v6843)
  t238 = extract<55:48>(v6843)
  t239 = extract<47:40>(v6843)
  t240 = extract<39:32>(v6843)
  t241 = extract<31:24>(v6843)
  t242 = extract<23:16>(v6843)
  t243 = extract<15:8>(v6843)
  t244 = extract<63:56>(v6877)
  t245 = extract<55:48>(v6877)
  t246 = extract<47:40>(v6877)
  t247 = extract<39:32>(v6877)
  t248 = extract<31:24>(v6877)
  t249 = extract<23:16>(v6877)
  t250 = extract<15:8>(v6877)
  t251 = (v6871 & v7020)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18099e6dc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18097a325: mov rbp, rsp
    rbp = v2770;

    // 0x18097a32f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18097a337: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18097a343: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18097a34c: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x18097a354: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x18097a363: mov rdi, rax
    rdi = v2835;

    // 0x18097a366: sub rdi, r9
    rdi = t1;

    // 0x18097a398: mov r10, rdx
    r10 = v2905;

    // 0x18097a3c7: mov rcx, rsi
    rcx = v2945;

    // 0x18097a3ca: or rcx, r10
    rcx = v2907;

    // 0x18097a3cd: mov r13, r10
    r13 = v2907;

    // 0x18097a3d8: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x18097a3dd: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x18097a3e9: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x18097a3f8: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x18097a400: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x18097a40c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x18097a418: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x18097a433: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x18097a442: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x18097a451: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x18097a459: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x18097a485: or rdi, r9
    rdi = v3102;

    // 0x18097a4a5: mov r8, rax
    r8 = v2835;

    // 0x18097a4cd: mov rdi, rax
    rdi = v2835;

    // 0x18097a4d7: sub rdi, r11
    rdi = t2;

    // 0x18097a4ef: mov r8, rax
    r8 = v2835;

    // 0x18097a4f2: mov r11, r10
    r11 = v2984;

    // 0x18097a4f8: mov r9, r8
    r9 = v3266;

    // 0x18097a512: add rdi, r10
    rdi = v3298;

    // 0x18097a55e: mov r14, rbx
    r14 = v2833;

    // 0x18097a571: imul rdi, rdx
    rdi = v3387;

    // 0x18097a5ab: mov r13, rbx
    r13 = v3455;

    // 0x18097a5be: sub r9, r10
    r9 = v3468;

    // 0x18097a5d8: add rdi, r10
    rdi = v3494;

    // 0x18097a5e3: add rdi, rbx
    rdi = v3513;

    // 0x18097a5f3: mov r10, r15
    r10 = v3092;

    // 0x18097a621: mov r9, rbx
    r9 = v3565;

    // 0x18097a628: add r9, r10
    r9 = v3586;

    // 0x18097a656: imul r9, rdx
    r9 = v3651;

    // 0x18097a684: add rdi, r10
    rdi = v3706;

    // 0x18097a687: sub rax, rsi
    rax = t3;

    // 0x18097a68a: mov r9, rcx
    r9 = v2960;

    // 0x18097a69e: mov r13, r14
    r13 = v3375;

    // 0x18097a6a1: sub rax, r10
    rax = t4;

    // 0x18097a6ae: add r8, rax
    r8 = t5;

    // 0x18097a6b5: add r10, rsi
    r10 = t6;

    // 0x18097a6b8: add r10, r8
    r10 = v3773;

    // 0x18097a6c9: mov r8, r15
    r8 = v3092;

    // 0x18097a6cc: xor r8, rax
    r8 = v3800;

    // 0x18097a6d3: mov rcx, r8
    rcx = v3811;

    // 0x18097a6da: mov r10, r8
    r10 = v3811;

    // 0x18097a6ee: mov r14, r15
    r14 = v3092;

    // 0x18097a6f1: xor r14, rbx
    r14 = v3840;

    // 0x18097a6f8: mov rcx, r14
    rcx = v3851;

    // 0x18097a6ff: mov r11, r14
    r11 = v3851;

    // 0x18097a731: mov r11, r15
    r11 = v3092;

    // 0x18097a734: xor r11, r8
    r11 = v3919;

    // 0x18097a73b: mov rcx, r11
    rcx = v3930;

    // 0x18097a742: mov rbx, r11
    rbx = v3930;

    // 0x18097a76d: mov rbx, r15
    rbx = v3092;

    // 0x18097a770: xor rbx, r11
    rbx = v3986;

    // 0x18097a777: mov rcx, rbx
    rcx = v3997;

    // 0x18097a77e: mov r14, rbx
    r14 = v3997;

    // 0x18097a7b1: mov r11, r15
    r11 = v3092;

    // 0x18097a7b4: xor r11, r8
    r11 = v4069;

    // 0x18097a7bb: mov rcx, r11
    rcx = v4080;

    // 0x18097a7c2: mov r14, r11
    r14 = v4080;

    // 0x18097a7f4: mov rsi, qword ptr [r9 + rsi]
    rsi = v3209;

    // 0x18097a802: mov r11, rcx
    r11 = v4158;

    // 0x18097a813: mov rbx, rsi
    rbx = v4152;

    // 0x18097a816: mov r8, rsi
    r8 = v4152;

    // 0x18097a820: mov rcx, r8
    rcx = v4191;

    // 0x18097a827: mov rsi, r8
    rsi = v4191;

    // 0x18097a83e: mov r10, rbx
    r10 = v4180;

    // 0x18097a848: mov rcx, r10
    rcx = v4238;

    // 0x18097a84f: mov r8, r10
    r8 = v4238;

    // 0x18097a871: mov r9, rbx
    r9 = v4180;

    // 0x18097a87b: mov rcx, r9
    rcx = v4300;

    // 0x18097a882: mov r10, r9
    r10 = v4300;

    // 0x18097a8b4: mov r14, r13
    r14 = v3749;

    // 0x18097a8cb: sub rdi, rax
    rdi = v4391;

    // 0x18097a8ce: imul rdi, r9
    rdi = v4393;

    // 0x18097a8e3: mov r9, rbx
    r9 = v4180;

    // 0x18097a8f1: mov rcx, r9
    rcx = v4436;

    // 0x18097a8f8: mov r10, r9
    r10 = v4436;

    // 0x18097a923: mov r11, r8
    r11 = v4507;

    // 0x18097a93a: mov rcx, rbx
    rcx = v4522;

    // 0x18097a941: mov r10, rbx
    r10 = v4522;

    // 0x18097a95c: add rdi, rax
    rdi = v4401;

    // 0x18097a980: mov r8, r15
    r8 = v3092;

    // 0x18097a983: xor r8, rdx
    r8 = v4624;

    // 0x18097a98a: mov rcx, r8
    rcx = v4635;

    // 0x18097a991: mov rax, r8
    rax = v4635;

    // 0x18097a99f: add r12, rdi
    r12 = v4587;

    // 0x18097a9b3: mov r8, r15
    r8 = v3092;

    // 0x18097a9b6: xor r8, rdi
    r8 = v4687;

    // 0x18097a9bd: mov rcx, r8
    rcx = v4698;

    // 0x18097a9c4: mov rdx, r8
    rdx = v4698;

    // 0x18097a9e2: mov r8, r15
    r8 = v3092;

    // 0x18097a9e5: xor r8, rdi
    r8 = v4745;

    // 0x18097a9ec: mov rcx, r8
    rcx = v4756;

    // 0x18097a9f3: mov r9, r8
    r9 = v4756;

    // 0x18097aa2b: mov rdi, qword ptr [rbp - 8]
    rdi = v2907;

    // 0x18097aa5d: mov r8, r15
    r8 = v3092;

    // 0x18097aa60: xor r8, rdi
    r8 = v4886;

    // 0x18097aa67: mov rcx, r8
    rcx = v4897;

    // 0x18097aa6e: mov r9, r8
    r9 = v4897;

    // 0x18097aaaa: xor r15, rdx
    r15 = v4978;

    // 0x18097aab1: mov rcx, r15
    rcx = v4987;

    // 0x18097aab8: mov rsi, r15
    rsi = v4987;

    // 0x18097aad0: mov rax, rsi
    rax = v5027;

    // 0x18097aad6: sub rax, r13
    rax = v5047;

    // 0x18097aaf0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4139;

    // 0x18097aaf4: mov r8, rdx
    r8 = v5075;

    // 0x18097aaf7: xor r8, rax
    r8 = v5073;

    // 0x18097aafe: mov rcx, r8
    rcx = v5086;

    // 0x18097ab05: mov rdi, r8
    rdi = v5086;

    // 0x18097ab1c: mov r11, rdx
    r11 = v5075;

    // 0x18097ab1f: xor r11, r9
    r11 = v5122;

    // 0x18097ab26: mov rcx, r11
    rcx = v5133;

    // 0x18097ab2d: mov r8, r11
    r8 = v5133;

    // 0x18097ab4f: mov r9, rdx
    r9 = v5075;

    // 0x18097ab52: mov rsi, rdx
    rsi = v5075;

    // 0x18097ab55: xor r9, rax
    r9 = v5184;

    // 0x18097ab5c: mov rcx, r9
    rcx = v5197;

    // 0x18097ab63: mov r11, r9
    r11 = v5197;

    // 0x18097ab98: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3457;

    // 0x18097aba3: add r9, r12
    r9 = v4668;

    // 0x18097abd4: mov r15, rsi
    r15 = v5188;

    // 0x18097abd7: mov rbx, rsi
    rbx = v5188;

    // 0x18097abda: xor r15, r11
    r15 = v5330;

    // 0x18097abe1: mov rcx, r15
    rcx = v5343;

    // 0x18097abe8: mov r14, r15
    r14 = v5343;

    // 0x18097ac16: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3781;

    // 0x18097ac2c: mov r11, rbx
    r11 = v5334;

    // 0x18097ac2f: xor r11, rsi
    r11 = v5415;

    // 0x18097ac36: mov rcx, r11
    rcx = v5426;

    // 0x18097ac3d: mov rdx, r11
    rdx = v5426;

    // 0x18097ac57: mov rax, rdx
    rax = v5475;

    // 0x18097ac5d: sub rax, r13
    rax = v5484;

    // 0x18097ac60: sub rax, r10
    rax = v5492;

    // 0x18097ac63: sub rax, r8
    rax = v5500;

    // 0x18097ac77: add r9, r8
    r9 = v5526;

    // 0x18097ac8b: add rax, rcx
    rax = v5544;

    // 0x18097ac8e: mov rbx, rax
    rbx = v5556;

    // 0x18097ac98: mov r12, qword ptr [rbp - 0x20]
    r12 = v3014;

    // 0x18097ac9c: sub r14, r12
    r14 = t7;

    // 0x18097ac9f: mov r8, qword ptr [rbp - 0x60]
    r8 = v4373;

    // 0x18097aca3: imul r14, r8
    r14 = v5579;

    // 0x18097aca7: add r12, r14
    r12 = t8;

    // 0x18097acaa: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2818;

    // 0x18097acae: sub rsi, r12
    rsi = t9;

    // 0x18097acb1: mov r9, qword ptr [rbp - 0x48]
    r9 = v4551;

    // 0x18097acb5: mov rcx, r9
    rcx = v5611;

    // 0x18097acbc: mov rax, qword ptr [rbp - 0x30]
    rax = v3053;

    // 0x18097acc0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4180;

    // 0x18097acc7: imul rdi, r8
    rdi = v5623;

    // 0x18097acd2: sub rax, r12
    rax = t10;

    // 0x18097acd5: sub rax, rcx
    rax = v5654;

    // 0x18097acd8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4853;

    // 0x18097ace0: add rax, rcx
    rax = v5615;

    // 0x18097acf4: mov rdx, rcx
    rdx = v5694;

    // 0x18097ad10: add rcx, r10
    rcx = v5710;

    // 0x18097ad13: imul rcx, r8
    rcx = v5712;

    // 0x18097ad33: sub r10, rcx
    r10 = v5735;

    // 0x18097ad4b: sub r10, rcx
    r10 = v5768;

    // 0x18097ad5b: mov r11, qword ptr [rbp - 0x50]
    r11 = v4960;

    // 0x18097ad67: sub r10, rcx
    r10 = v5801;

    // 0x18097ad77: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5297;

    // 0x18097ad86: sub r10, rdi
    r10 = v5836;

    // 0x18097adac: or r15, rcx
    r15 = v5854;

    // 0x18097adaf: add r12, rax
    r12 = v5593;

    // 0x18097adb2: mov rcx, rsi
    rcx = v5603;

    // 0x18097adb5: sub rcx, rax
    rcx = v5934;

    // 0x18097adb8: add rax, r14
    rax = v5589;

    // 0x18097adbf: add r12, rcx
    r12 = v5926;

    // 0x18097adc2: add rax, rcx
    rax = v5944;

    // 0x18097adc5: neg rax
    rax = t11;

    // 0x18097adcc: add rax, r12
    rax = v5956;

    // 0x18097adcf: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2673;

    // 0x18097addd: mov rbx, r8
    rbx = v5992;

    // 0x18097adea: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3749;

    // 0x18097adfe: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3027;

    // 0x18097ae08: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2831;

    // 0x18097ae0f: sub rdx, rcx
    rdx = t12;

    // 0x18097ae12: sub rdx, rax
    rdx = t13;

    // 0x18097ae1f: add rdi, rdx
    rdi = t14;

    // 0x18097ae35: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2986;

    // 0x18097ae3c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3079;

    // 0x18097ae43: sub rcx, rsi
    rcx = t15;

    // 0x18097ae46: mov r13, r9
    r13 = v5611;

    // 0x18097ae55: mov rax, qword ptr [rbp - 0x40]
    rax = v2875;

    // 0x18097ae59: or rax, r12
    rax = v6117;

    // 0x18097ae5c: or rax, r11
    rax = v6119;

    // 0x18097ae5f: or rax, r15
    rax = v6126;

    // 0x18097ae66: imul rdi, rax
    rdi = v6069;

    // 0x18097ae6a: add rdi, r10
    rdi = t16;

    // 0x18097ae6d: sub r10, rsi
    r10 = t17;

    // 0x18097ae70: sub r10, r13
    r10 = v6163;

    // 0x18097ae73: mov r8, qword ptr [rbp - 0x68]
    r8 = v4853;

    // 0x18097ae7b: add r10, r13
    r10 = v6104;

    // 0x18097ae7e: add rsi, r10
    rsi = v6092;

    // 0x18097ae81: mov rax, rcx
    rax = v6094;

    // 0x18097ae84: sub rax, r10
    rax = v6201;

    // 0x18097ae8b: add rsi, rax
    rsi = v6193;

    // 0x18097ae8e: add rax, r10
    rax = v6185;

    // 0x18097ae98: add rax, rsi
    rax = v6215;

    // 0x18097ae9f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3325;

    // 0x18097aea6: mov rax, qword ptr [rbp - 0x58]
    rax = v4139;

    // 0x18097aeaa: sub rdx, rax
    rdx = v6262;

    // 0x18097aead: imul rdx, qword ptr [rbp - 0x60]
    rdx = v6266;

    // 0x18097aebc: mov r11, qword ptr [rbp - 0x78]
    r11 = v3027;

    // 0x18097aec6: mov r13, r10
    r13 = v6290;

    // 0x18097aec9: sub r13, rax
    r13 = v6298;

    // 0x18097aecc: add rax, rdx
    rax = v6274;

    // 0x18097aecf: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2999;

    // 0x18097aed6: sub rsi, rax
    rsi = t18;

    // 0x18097aee0: sub r13, r9
    r13 = v6330;

    // 0x18097aee7: add r13, r9
    r13 = v6326;

    // 0x18097aeea: add rax, r13
    rax = v6308;

    // 0x18097aeed: mov rcx, rsi
    rcx = v6318;

    // 0x18097aef0: sub rcx, r13
    rcx = v6366;

    // 0x18097aef3: add r13, rdx
    r13 = v6274;

    // 0x18097aef6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4960;

    // 0x18097aefe: add rax, rcx
    rax = v6358;

    // 0x18097af01: add r13, rcx
    r13 = v6376;

    // 0x18097af0b: add r13, rax
    r13 = v6390;

    // 0x18097af15: mov rax, qword ptr [rbp - 0xe0]
    rax = v3012;

    // 0x18097af1c: sub rax, r11
    rax = t19;

    // 0x18097af1f: sub rax, r14
    rax = t20;

    // 0x18097af22: mov rcx, rax
    rcx = v6447;

    // 0x18097af2f: add rax, rcx
    rax = t21;

    // 0x18097af32: imul rax, qword ptr [rbp - 0x40]
    rax = v6459;

    // 0x18097af37: add rax, r10
    rax = t22;

    // 0x18097af41: mov rax, qword ptr [rbp - 0x108]
    rax = v2945;

    // 0x18097af48: or rax, r12
    rax = v6110;

    // 0x18097af4b: mov rdx, r8
    rdx = v6179;

    // 0x18097af4e: or rax, r8
    rax = v6179;

    // 0x18097af51: or rax, rsi
    rax = v6384;

    // 0x18097af54: mov r8, rsi
    r8 = v6384;

    // 0x18097af57: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4551;

    // 0x18097af5b: or rax, rcx
    rax = v6517;

    // 0x18097af5e: mov r14, rax
    r14 = v6519;

    // 0x18097af61: mov rax, rcx
    rax = v6517;

    // 0x18097af64: mov r13, qword ptr [rbp - 0x100]
    r13 = v3040;

    // 0x18097af6b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5635;

    // 0x18097af6f: sub r13, rsi
    r13 = t23;

    // 0x18097af76: mov r10, qword ptr [rbp - 0x118]
    r10 = v2805;

    // 0x18097af7d: sub r10, rsi
    r10 = t24;

    // 0x18097af80: sub r10, rax
    r10 = v6548;

    // 0x18097af8b: sub r13, rcx
    r13 = v6534;

    // 0x18097af92: add rcx, rsi
    rcx = v6532;

    // 0x18097af95: mov r12, qword ptr [rbp - 0x110]
    r12 = v3066;

    // 0x18097af9c: sub r12, rsi
    r12 = t25;

    // 0x18097af9f: sub r12, rax
    r12 = v6592;

    // 0x18097afa2: sub r12, r10
    r12 = v6600;

    // 0x18097afa5: add rcx, r13
    rcx = v6582;

    // 0x18097afa8: sub r12, r13
    r12 = v6608;

    // 0x18097afaf: add r12, rcx
    r12 = v6616;

    // 0x18097afc0: or r14, r15
    r14 = v5919;

    // 0x18097afcb: add r14, qword ptr [rbp - 0xc0]
    r14 = v3586;

    // 0x18097afd9: mov rdx, qword ptr [rbp - 8]
    rdx = v5027;

    // 0x18097afee: add rax, qword ptr [rbp - 0x88]
    rax = v6708;

    // 0x18097b00b: add rax, qword ptr [rbp - 0xb8]
    rax = v3264;

    // 0x18097b016: add rax, qword ptr [rbp - 0x28]
    rax = v6749;

    // 0x18097b01a: add rax, qword ptr [rbp - 0x20]
    rax = v6757;

    // 0x18097b01e: add rax, qword ptr [rbp - 0x18]
    rax = v6765;

    // 0x18097b022: add rax, qword ptr [rbp - 0x10]
    rax = v6773;

    // 0x18097b026: add rax, qword ptr [rbp - 0x98]
    rax = v6781;

    // 0x18097b041: mov r12, rbx
    r12 = v6016;

    // 0x18097b04b: pop rbp
    rbp = v2057;

    // 0x1803c1f73: mov rsp, r12
    rsp = v6815;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5984;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6243;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6418;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6471;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6636;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6155;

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
    rax = v6677;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6859;

    // 0x18014a178: mov rax, rcx
    rax = v6857;

    // 0x18014a185: mov rsi, rcx
    rsi = v6857;

    // 0x18014a188: imul rsi, r11
    rsi = t26;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6965;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t27;

    // 0x18014a193: mov rcx, rsi
    rcx = v6965;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t28;

    // 0x18014a19a: shr rdx, cl
    rdx = t29;

    // 0x18014a19d: xor rdx, rsi
    rdx = t30;

    // 0x18014a1a0: imul rdx, r11
    rdx = t31;

    // 0x18014a1a4: xor rdx, rax
    rdx = t32;

    // 0x18014a1b1: imul rax, rdx
    rax = t33;

    // 0x18014a1bf: xor rcx, rax
    rcx = t34;

    // 0x18014a1d1: imul rdx, rax
    rdx = t35;

    // 0x18014a1df: xor rsi, rdx
    rsi = t36;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7020;

    // 0x18014a1ea: mov rax, r11
    rax = v7050;

    // 0x18014a1ed: mul r10
    rax = t37;
    rdx = t38;

    // 0x18014a1f0: div r8
    rax = t39;
    rdx = t40;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t41;
    *(uint8_t*)0x7fff001fee4e = t42;
    *(uint8_t*)0x7fff001fee4d = t43;
    *(uint8_t*)0x7fff001fee4c = t44;
    *(uint8_t*)0x7fff001fee4b = t45;
    *(uint8_t*)0x7fff001fee4a = t46;
    *(uint8_t*)0x7fff001fee49 = t47;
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
    *(uint8_t*)0x7fff001fee7f = t48;
    *(uint8_t*)0x7fff001fee7e = t49;
    *(uint8_t*)0x7fff001fee7d = t50;
    *(uint8_t*)0x7fff001fee7c = t51;
    *(uint8_t*)0x7fff001fee7b = t52;
    *(uint8_t*)0x7fff001fee7a = t53;
    *(uint8_t*)0x7fff001fee79 = t54;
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
    *(uint8_t*)0x7fff001fee27 = t55;
    *(uint8_t*)0x7fff001fee26 = t56;
    *(uint8_t*)0x7fff001fee25 = t57;
    *(uint8_t*)0x7fff001fee24 = t58;
    *(uint8_t*)0x7fff001fee23 = t59;
    *(uint8_t*)0x7fff001fee22 = t60;
    *(uint8_t*)0x7fff001fee21 = t61;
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
    *(uint8_t*)0x7fff001feebf = t62;
    *(uint8_t*)0x7fff001feebe = t63;
    *(uint8_t*)0x7fff001feebd = t64;
    *(uint8_t*)0x7fff001feebc = t65;
    *(uint8_t*)0x7fff001feebb = t66;
    *(uint8_t*)0x7fff001feeba = t67;
    *(uint8_t*)0x7fff001feeb9 = t68;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t69;
    *(uint8_t*)0x7fff001feec6 = t70;
    *(uint8_t*)0x7fff001feec5 = t71;
    *(uint8_t*)0x7fff001feec4 = t72;
    *(uint8_t*)0x7fff001feec3 = t73;
    *(uint8_t*)0x7fff001feec2 = t74;
    *(uint8_t*)0x7fff001feec1 = t75;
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
    *(uint8_t*)0x7fff001feee7 = t76;
    *(uint8_t*)0x7fff001feee6 = t77;
    *(uint8_t*)0x7fff001feee5 = t78;
    *(uint8_t*)0x7fff001feee4 = t79;
    *(uint8_t*)0x7fff001feee3 = t80;
    *(uint8_t*)0x7fff001feee2 = t81;
    *(uint8_t*)0x7fff001feee1 = t82;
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
    *(uint8_t*)0x7fff001feeff = t83;
    *(uint8_t*)0x7fff001feefe = t84;
    *(uint8_t*)0x7fff001feefd = t85;
    *(uint8_t*)0x7fff001feefc = t86;
    *(uint8_t*)0x7fff001feefb = t87;
    *(uint8_t*)0x7fff001feefa = t88;
    *(uint8_t*)0x7fff001feef9 = t89;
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
    *(uint8_t*)0x7fff001fef0f = t90;
    *(uint8_t*)0x7fff001fef0e = t91;
    *(uint8_t*)0x7fff001fef0d = t92;
    *(uint8_t*)0x7fff001fef0c = t93;
    *(uint8_t*)0x7fff001fef0b = t94;
    *(uint8_t*)0x7fff001fef0a = t95;
    *(uint8_t*)0x7fff001fef09 = t96;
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
    *(uint8_t*)0x7fff001fef37 = t97;
    *(uint8_t*)0x7fff001fef36 = t98;
    *(uint8_t*)0x7fff001fef35 = t99;
    *(uint8_t*)0x7fff001fef34 = t100;
    *(uint8_t*)0x7fff001fef33 = t101;
    *(uint8_t*)0x7fff001fef32 = t102;
    *(uint8_t*)0x7fff001fef31 = t103;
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
    *(uint8_t*)0x7fff001fef67 = t104;
    *(uint8_t*)0x7fff001fef66 = t105;
    *(uint8_t*)0x7fff001fef65 = t106;
    *(uint8_t*)0x7fff001fef64 = t107;
    *(uint8_t*)0x7fff001fef63 = t108;
    *(uint8_t*)0x7fff001fef62 = t109;
    *(uint8_t*)0x7fff001fef61 = t110;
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
    *(uint8_t*)0x7fff001fef7f = t111;
    *(uint8_t*)0x7fff001fef7e = t112;
    *(uint8_t*)0x7fff001fef7d = t113;
    *(uint8_t*)0x7fff001fef7c = t114;
    *(uint8_t*)0x7fff001fef7b = t115;
    *(uint8_t*)0x7fff001fef7a = t116;
    *(uint8_t*)0x7fff001fef79 = t117;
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
    *(uint8_t*)0x7fff001fefbf = t118;
    *(uint8_t*)0x7fff001fefbe = t119;
    *(uint8_t*)0x7fff001fefbd = t120;
    *(uint8_t*)0x7fff001fefbc = t121;
    *(uint8_t*)0x7fff001fefbb = t122;
    *(uint8_t*)0x7fff001fefba = t123;
    *(uint8_t*)0x7fff001fefb9 = t124;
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

    // 0x180402a46: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18099e6ed: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18099e6fe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18097a324: push rbp
    *(uint8_t*)0x7fff001fee37 = t118;
    *(uint8_t*)0x7fff001fee36 = t119;
    *(uint8_t*)0x7fff001fee35 = t120;
    *(uint8_t*)0x7fff001fee34 = t121;
    *(uint8_t*)0x7fff001fee33 = t122;
    *(uint8_t*)0x7fff001fee32 = t123;
    *(uint8_t*)0x7fff001fee31 = t124;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18097a333: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x9a;
    *(uint8_t*)0x7fff001fedb6 = 0x5a;
    *(uint8_t*)0x7fff001fedb5 = 0x3b;
    *(uint8_t*)0x7fff001fedb4 = 0x54;
    *(uint8_t*)0x7fff001fedb3 = 0x6e;
    *(uint8_t*)0x7fff001fedb2 = 0x87;
    *(uint8_t*)0x7fff001fedb1 = 0xc0;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x18097a33c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t125;
    *(uint8_t*)0x7fff001fed1e = t126;
    *(uint8_t*)0x7fff001fed1d = t127;
    *(uint8_t*)0x7fff001fed1c = t128;
    *(uint8_t*)0x7fff001fed1b = t129;
    *(uint8_t*)0x7fff001fed1a = t130;
    *(uint8_t*)0x7fff001fed19 = t131;
    *(uint64_t*)0x7fff001fed18 = v2805;

    // 0x18097a348: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t132;
    *(uint8_t*)0x7fff001fee0e = t133;
    *(uint8_t*)0x7fff001fee0d = t134;
    *(uint8_t*)0x7fff001fee0c = t135;
    *(uint8_t*)0x7fff001fee0b = t136;
    *(uint8_t*)0x7fff001fee0a = t137;
    *(uint8_t*)0x7fff001fee09 = t138;
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x18097a369: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t139;
    *(uint8_t*)0x7fff001fed5e = t140;
    *(uint8_t*)0x7fff001fed5d = t141;
    *(uint8_t*)0x7fff001fed5c = t142;
    *(uint8_t*)0x7fff001fed5b = t143;
    *(uint8_t*)0x7fff001fed5a = t144;
    *(uint8_t*)0x7fff001fed59 = t145;
    *(uint64_t*)0x7fff001fed58 = v2831;

    // 0x18097a37c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb2adc1617c831511;

    // 0x18097a382: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2875;

    // 0x18097a392: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb2adc1617c831512;

    // 0x18097a3a7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4c9e981aa4edbd6;

    // 0x18097a3b9: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4c9e981aa4edbd5;

    // 0x18097a3c0: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2945;

    // 0x18097a3d0: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2907;

    // 0x18097a3e2: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t146;
    *(uint8_t*)0x7fff001fed46 = t147;
    *(uint8_t*)0x7fff001fed45 = t148;
    *(uint8_t*)0x7fff001fed44 = t149;
    *(uint8_t*)0x7fff001fed43 = t150;
    *(uint8_t*)0x7fff001fed42 = t151;
    *(uint8_t*)0x7fff001fed41 = t152;
    *(uint64_t*)0x7fff001fed40 = v2986;

    // 0x18097a3f1: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t153;
    *(uint8_t*)0x7fff001fed3e = t154;
    *(uint8_t*)0x7fff001fed3d = t155;
    *(uint8_t*)0x7fff001fed3c = t156;
    *(uint8_t*)0x7fff001fed3b = t157;
    *(uint8_t*)0x7fff001fed3a = t158;
    *(uint8_t*)0x7fff001fed39 = t159;
    *(uint64_t*)0x7fff001fed38 = v2999;

    // 0x18097a408: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t160;
    *(uint8_t*)0x7fff001fee16 = t161;
    *(uint8_t*)0x7fff001fee15 = t162;
    *(uint8_t*)0x7fff001fee14 = t163;
    *(uint8_t*)0x7fff001fee13 = t164;
    *(uint8_t*)0x7fff001fee12 = t165;
    *(uint8_t*)0x7fff001fee11 = t166;
    *(uint64_t*)0x7fff001fee10 = v3014;

    // 0x18097a414: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v3027;

    // 0x18097a420: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t167;
    *(uint8_t*)0x7fff001fed36 = t168;
    *(uint8_t*)0x7fff001fed35 = t169;
    *(uint8_t*)0x7fff001fed34 = t170;
    *(uint8_t*)0x7fff001fed33 = t171;
    *(uint8_t*)0x7fff001fed32 = t172;
    *(uint8_t*)0x7fff001fed31 = t173;
    *(uint64_t*)0x7fff001fed30 = v3040;

    // 0x18097a42f: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3053;

    // 0x18097a43b: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t174;
    *(uint8_t*)0x7fff001fed26 = t175;
    *(uint8_t*)0x7fff001fed25 = t176;
    *(uint8_t*)0x7fff001fed24 = t177;
    *(uint8_t*)0x7fff001fed23 = t178;
    *(uint8_t*)0x7fff001fed22 = t179;
    *(uint8_t*)0x7fff001fed21 = t180;
    *(uint64_t*)0x7fff001fed20 = v3066;

    // 0x18097a44a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t181;
    *(uint8_t*)0x7fff001fed4e = t182;
    *(uint8_t*)0x7fff001fed4d = t183;
    *(uint8_t*)0x7fff001fed4c = t184;
    *(uint8_t*)0x7fff001fed4b = t185;
    *(uint8_t*)0x7fff001fed4a = t186;
    *(uint8_t*)0x7fff001fed49 = t187;
    *(uint64_t*)0x7fff001fed48 = v3079;

    // 0x18097a47a: cmp r9, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18097a4af: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x9;
    *(uint64_t*)0x18 = v3165;

    // 0x18097a4d0: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t188;
    *(uint8_t*)0x7fff001fed56 = t189;
    *(uint8_t*)0x7fff001fed55 = t190;
    *(uint8_t*)0x7fff001fed54 = t191;
    *(uint8_t*)0x7fff001fed53 = t192;
    *(uint8_t*)0x7fff001fed52 = t193;
    *(uint8_t*)0x7fff001fed51 = t194;
    *(uint64_t*)0x7fff001fed50 = v3012;

    // 0x18097a4de: mov qword ptr [rdi + r11], r8
    *(uint8_t*)0x7 = 0x3;
    *(uint8_t*)0x6 = 0xe7;
    *(uint8_t*)0x5 = 0xe6;
    *(uint8_t*)0x4 = 0x37;
    *(uint8_t*)0x3 = 0xb;
    *(uint8_t*)0x2 = 0xa5;
    *(uint8_t*)0x1 = 0x3d;
    *(uint64_t*)0x0 = v3209;

    // 0x18097a52f: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x1b;
    *(uint8_t*)0x7fff001fed62 = 0xae;
    *(uint8_t*)0x7fff001fed61 = 0x98;
    *(uint64_t*)0x7fff001fed60 = v3325;

    // 0x18097a540: mov qword ptr [r9 + rdi], r10
    *(uint8_t*)0x18031fc0f = 0x0;
    *(uint8_t*)0x18031fc0e = 0x0;
    *(uint8_t*)0x18031fc0d = 0x0;
    *(uint8_t*)0x18031fc0c = 0x0;
    *(uint8_t*)0x18031fc0b = 0x1b;
    *(uint8_t*)0x18031fc0a = 0xae;
    *(uint8_t*)0x18031fc09 = 0x98;
    *(uint64_t*)0x18031fc08 = v3325;

    // 0x18097a5a5: cmp r14, r9
    *(bytes<0>*)<sym> = 0x7b1a5abd1bf233de;

    // 0x18097a5d1: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v3264;

    // 0x18097a5df: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3457;

    // 0x18097a606: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x28;
    *(uint8_t*)0x7fff001fed6a = 0x83;
    *(uint8_t*)0x7fff001fed69 = 0x69;
    *(uint64_t*)0x7fff001fed68 = v3565;

    // 0x18097a61a: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0xd7;
    *(uint8_t*)0x7fff001fed72 = 0x7c;
    *(uint8_t*)0x7fff001fed71 = 0x96;
    *(uint64_t*)0x7fff001fed70 = v3586;

    // 0x18097a635: mov qword ptr [r10 + rdi], r9
    *(uint8_t*)0x18031fc17 = 0x0;
    *(uint8_t*)0x18031fc16 = 0x0;
    *(uint8_t*)0x18031fc15 = 0x0;
    *(uint8_t*)0x18031fc14 = 0x0;
    *(uint8_t*)0x18031fc13 = 0xd7;
    *(uint8_t*)0x18031fc12 = 0x7c;
    *(uint8_t*)0x18031fc11 = 0x96;
    *(uint64_t*)0x18031fc10 = v3611;

    // 0x18097a6bb: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t195;
    *(uint8_t*)0x7fff001fee1e = t196;
    *(uint8_t*)0x7fff001fee1d = t197;
    *(uint8_t*)0x7fff001fee1c = t198;
    *(uint8_t*)0x7fff001fee1b = t199;
    *(uint8_t*)0x7fff001fee1a = t200;
    *(uint8_t*)0x7fff001fee19 = t201;
    *(uint64_t*)0x7fff001fee18 = v3781;

    // 0x18097a7e0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa6676998e17c0b99;

    // 0x18097a7f0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4139;

    // 0x18097a805: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4158;

    // 0x18097a8bd: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4373;

    // 0x18097a8e6: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v4180;

    // 0x18097a91c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb499b33210ab57ca;

    // 0x18097a94e: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4551;

    // 0x18097a962: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x18097aa24: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x40;
    *(uint8_t*)0x7fff001fed8e = 0x58;
    *(uint8_t*)0x7fff001fed8d = 0x17;
    *(uint8_t*)0x7fff001fed8c = 0x61;
    *(uint8_t*)0x7fff001fed8b = 0x9b;
    *(uint8_t*)0x7fff001fed8a = 0x93;
    *(uint8_t*)0x7fff001fed89 = 0x22;
    *(uint64_t*)0x7fff001fed88 = v3749;

    // 0x18097aa42: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4853;

    // 0x18097aa8c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x31ad6978d61e1286;

    // 0x18097aa9c: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4960;

    // 0x18097aacc: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0xfb;
    *(uint8_t*)0x7fff001fee2e = 0x92;
    *(uint8_t*)0x7fff001fee2d = 0xf6;
    *(uint8_t*)0x7fff001fee2c = 0x8a;
    *(uint8_t*)0x7fff001fee2b = 0x2a;
    *(uint8_t*)0x7fff001fee2a = 0x81;
    *(uint8_t*)0x7fff001fee29 = 0x35;
    *(uint64_t*)0x7fff001fee28 = v5027;

    // 0x18097abb7: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5297;

    // 0x18097ac09: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa0ebcfb9fe7108f7;

    // 0x18097ac91: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x5d;
    *(uint8_t*)0x7fff001feda6 = 0x27;
    *(uint8_t*)0x7fff001feda5 = 0xbd;
    *(uint8_t*)0x7fff001feda4 = 0x46;
    *(uint8_t*)0x7fff001feda3 = 0x24;
    *(uint8_t*)0x7fff001feda2 = 0x9d;
    *(uint8_t*)0x7fff001feda1 = 0x12;
    *(uint64_t*)0x7fff001feda0 = v5556;

    // 0x18097acce: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x3;
    *(uint8_t*)0x7fff001fedfe = 0xe7;
    *(uint8_t*)0x7fff001fedfd = 0xe6;
    *(uint8_t*)0x7fff001fedfc = 0x37;
    *(uint8_t*)0x7fff001fedfb = 0xb;
    *(uint8_t*)0x7fff001fedfa = 0xa5;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v5635;

    // 0x18097ad17: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x9;
    *(uint8_t*)0x7fff001fee06 = 0xc7;
    *(uint8_t*)0x7fff001fee05 = 0xd0;
    *(uint8_t*)0x7fff001fee04 = 0x18;
    *(uint8_t*)0x7fff001fee03 = 0x4c;
    *(uint8_t*)0x7fff001fee02 = 0x2c;
    *(uint8_t*)0x7fff001fee01 = 0x35;
    *(uint64_t*)0x7fff001fee00 = v5720;

    // 0x18097ad2f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5753;

    // 0x18097ad47: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5786;

    // 0x18097ad63: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5821;

    // 0x18097ad82: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5856;

    // 0x18097ad9a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5889;

    // 0x18097ada5: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5904;

    // 0x18097add6: mov qword ptr [r8], rbx
    *(uint8_t*)0x7fff001fee47 = 0x5d;
    *(uint8_t*)0x7fff001fee46 = 0x27;
    *(uint8_t*)0x7fff001fee45 = 0xbd;
    *(uint8_t*)0x7fff001fee44 = 0x46;
    *(uint8_t*)0x7fff001fee43 = 0x24;
    *(uint8_t*)0x7fff001fee42 = 0x9d;
    *(uint8_t*)0x7fff001fee41 = 0x12;
    *(uint64_t*)0x7fff001fee40 = v5564;

    // 0x18097add9: mov qword ptr [r8 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t202;
    *(uint8_t*)0x7fff001fee7e = t203;
    *(uint8_t*)0x7fff001fee7d = t204;
    *(uint8_t*)0x7fff001fee7c = t205;
    *(uint8_t*)0x7fff001fee7b = t206;
    *(uint8_t*)0x7fff001fee7a = t207;
    *(uint8_t*)0x7fff001fee79 = t208;
    *(uint64_t*)0x7fff001fee78 = v5984;

    // 0x18097ae62: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6133;

    // 0x18097ae9b: mov qword ptr [rbx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t209;
    *(uint8_t*)0x7fff001feebe = t210;
    *(uint8_t*)0x7fff001feebd = t211;
    *(uint8_t*)0x7fff001feebc = t212;
    *(uint8_t*)0x7fff001feebb = t213;
    *(uint8_t*)0x7fff001feeba = t214;
    *(uint8_t*)0x7fff001feeb9 = t215;
    *(uint64_t*)0x7fff001feeb8 = v6243;

    // 0x18097af0e: mov qword ptr [rbx + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x1b;
    *(uint8_t*)0x7fff001feec2 = 0xae;
    *(uint8_t*)0x7fff001feec1 = 0x98;
    *(uint64_t*)0x7fff001feec0 = v6418;

    // 0x18097af3a: mov qword ptr [rbx + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t216;
    *(uint8_t*)0x7fff001feee6 = t217;
    *(uint8_t*)0x7fff001feee5 = t218;
    *(uint8_t*)0x7fff001feee4 = t219;
    *(uint8_t*)0x7fff001feee3 = t220;
    *(uint8_t*)0x7fff001feee2 = t221;
    *(uint8_t*)0x7fff001feee1 = t222;
    *(uint64_t*)0x7fff001feee0 = v6471;

    // 0x18097afb2: mov qword ptr [rbx + 0xc8], r12
    *(uint8_t*)0x7fff001fef0f = 0x3;
    *(uint8_t*)0x7fff001fef0e = 0xe7;
    *(uint8_t*)0x7fff001fef0d = 0xe6;
    *(uint8_t*)0x7fff001fef0c = 0x37;
    *(uint8_t*)0x7fff001fef0b = 0xb;
    *(uint8_t*)0x7fff001fef0a = 0xa5;
    *(uint8_t*)0x7fff001fef09 = 0x3d;
    *(uint64_t*)0x7fff001fef08 = v6636;

    // 0x18097afb9: mov qword ptr [rbx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t223;
    *(uint8_t*)0x7fff001fef36 = t224;
    *(uint8_t*)0x7fff001fef35 = t225;
    *(uint8_t*)0x7fff001fef34 = t226;
    *(uint8_t*)0x7fff001fef33 = t227;
    *(uint8_t*)0x7fff001fef32 = t228;
    *(uint8_t*)0x7fff001fef31 = t229;
    *(uint64_t*)0x7fff001fef30 = v6155;

    // 0x18097afd2: mov qword ptr [rbx + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xd7;
    *(uint8_t*)0x7fff001fefb2 = 0x7c;
    *(uint8_t*)0x7fff001fefb1 = 0x96;
    *(uint64_t*)0x7fff001fefb0 = v6677;

    // 0x18097aff5: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x58;
    *(uint8_t*)0x7fff001fefde = 0x42;
    *(uint8_t*)0x7fff001fefdd = 0x11;
    *(uint8_t*)0x7fff001fefdc = 0x5;
    *(uint8_t*)0x7fff001fefdb = 0xdb;
    *(uint8_t*)0x7fff001fefda = 0x2b;
    *(uint8_t*)0x7fff001fefd9 = 0x6e;
    *(uint64_t*)0x7fff001fefd8 = v6716;

    // 0x1803c1f76: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x1f;
    *(uint64_t*)0x7fff001fee38 = 0x1803c1f7b;

    // 0x1803c1f83: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x1f;
    *(uint64_t*)0x7fff001feff8 = 0x1803c1f88;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t230;
    *(uint8_t*)0x7fff001feff6 = t231;
    *(uint8_t*)0x7fff001feff5 = t232;
    *(uint8_t*)0x7fff001feff4 = t233;
    *(uint8_t*)0x7fff001feff3 = t234;
    *(uint8_t*)0x7fff001feff2 = t235;
    *(uint8_t*)0x7fff001feff1 = t236;
    *(uint64_t*)0x7fff001feff0 = v6885;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t237;
    *(uint8_t*)0x7fff001fefee = t238;
    *(uint8_t*)0x7fff001fefed = t239;
    *(uint8_t*)0x7fff001fefec = t240;
    *(uint8_t*)0x7fff001fefeb = t241;
    *(uint8_t*)0x7fff001fefea = t242;
    *(uint8_t*)0x7fff001fefe9 = t243;
    *(uint64_t*)0x7fff001fefe8 = v6843;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t244;
    *(uint8_t*)0x7fff001fefe6 = t245;
    *(uint8_t*)0x7fff001fefe5 = t246;
    *(uint8_t*)0x7fff001fefe4 = t247;
    *(uint8_t*)0x7fff001fefe3 = t248;
    *(uint8_t*)0x7fff001fefe2 = t249;
    *(uint8_t*)0x7fff001fefe1 = t250;
    *(uint64_t*)0x7fff001fefe0 = v6877;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6871;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t251;
```
