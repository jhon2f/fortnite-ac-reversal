# Devirtualized pseudocode — chain bdll_1803edf15

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803edf15` |
| seed | `0x5ea82cbc5c1e81d7` |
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
| constant-only writes before fold | 1232 |
| constant-only writes after fold  | 1232 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 591 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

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
    t1 = (v2837 - v2831)
    t2 = (v3217 - v3012)
    t3 = (v2835 - v3094)
    t4 = (v3726 - v3742)
    t5 = (v3759 + v3751)
    t6 = (v3742 + v3094)
    t7 = (v3773 + v3769)
    t8 = (v5411 - v5577)
    t9 = (v5601 - v5593)
   t10 = (v5619 - v5593)
   t11 = (v6049 - v6031)
   t12 = (v6051 - v6022)
   t13 = (v6067 + v6059)
   t14 = (v6090 - v6092)
   t15 = (v6151 + v6041)
   t16 = (v6041 - v6092)
   t17 = (v6437 - v6280)
   t18 = (v6439 - v6079)
   t19 = (v6457 + v6455)
   t20 = (v6467 + v6290)
   t21 = (v6530 - v6532)
   t22 = (v6546 - v6532)
   t23 = (v6590 - v6532)
   t24 = (v6963 * v6961)
   t25 = (v6969 >> 0x20)
   t26 = (v6978 >> 0x3c)
   t27 = (v6971 >> (zext<64>(extract<7:0>(v6980)) & 0x3f))
   t28 = (v6987 ^ v6965)
   t29 = (v6994 * v6961)
   t30 = (v7001 ^ v6959)
   t31 = (v7012 * v7005)
   t32 = (v7018 ^ v7014)
   t33 = (v7005 * v7035)
   t34 = (v7041 ^ v7037)
   t35 = extract<63:0>(bvudiv(0x0, zext<?>(v6849)))
   t36 = extract<63:0>(bvurem(0x0, zext<?>(v6849)))
   t37 = extract<63:56>(v2059)
   t38 = extract<55:48>(v2059)
   t39 = extract<47:40>(v2059)
   t40 = extract<39:32>(v2059)
   t41 = extract<31:24>(v2059)
   t42 = extract<23:16>(v2059)
   t43 = extract<15:8>(v2059)
   t44 = extract<63:56>(v2050)
   t45 = extract<55:48>(v2050)
   t46 = extract<47:40>(v2050)
   t47 = extract<39:32>(v2050)
   t48 = extract<31:24>(v2050)
   t49 = extract<23:16>(v2050)
   t50 = extract<15:8>(v2050)
   t51 = extract<63:56>(v2056)
   t52 = extract<55:48>(v2056)
   t53 = extract<47:40>(v2056)
   t54 = extract<39:32>(v2056)
   t55 = extract<31:24>(v2056)
   t56 = extract<23:16>(v2056)
   t57 = extract<15:8>(v2056)
   t58 = extract<63:56>(v2048)
   t59 = extract<55:48>(v2048)
   t60 = extract<47:40>(v2048)
   t61 = extract<39:32>(v2048)
   t62 = extract<31:24>(v2048)
   t63 = extract<23:16>(v2048)
   t64 = extract<15:8>(v2048)
   t65 = extract<63:56>(v2049)
   t66 = extract<55:48>(v2049)
   t67 = extract<47:40>(v2049)
   t68 = extract<39:32>(v2049)
   t69 = extract<31:24>(v2049)
   t70 = extract<23:16>(v2049)
   t71 = extract<15:8>(v2049)
   t72 = extract<63:56>(v2055)
   t73 = extract<55:48>(v2055)
   t74 = extract<47:40>(v2055)
   t75 = extract<39:32>(v2055)
   t76 = extract<31:24>(v2055)
   t77 = extract<23:16>(v2055)
   t78 = extract<15:8>(v2055)
   t79 = extract<63:56>(v2054)
   t80 = extract<55:48>(v2054)
   t81 = extract<47:40>(v2054)
   t82 = extract<39:32>(v2054)
   t83 = extract<31:24>(v2054)
   t84 = extract<23:16>(v2054)
   t85 = extract<15:8>(v2054)
   t86 = extract<63:56>(v2051)
   t87 = extract<55:48>(v2051)
   t88 = extract<47:40>(v2051)
   t89 = extract<39:32>(v2051)
   t90 = extract<31:24>(v2051)
   t91 = extract<23:16>(v2051)
   t92 = extract<15:8>(v2051)
   t93 = extract<63:56>(v2247)
   t94 = extract<55:48>(v2247)
   t95 = extract<47:40>(v2247)
   t96 = extract<39:32>(v2247)
   t97 = extract<31:24>(v2247)
   t98 = extract<23:16>(v2247)
   t99 = extract<15:8>(v2247)
  t100 = extract<63:56>(v2058)
  t101 = extract<55:48>(v2058)
  t102 = extract<47:40>(v2058)
  t103 = extract<39:32>(v2058)
  t104 = extract<31:24>(v2058)
  t105 = extract<23:16>(v2058)
  t106 = extract<15:8>(v2058)
  t107 = extract<63:56>(v2053)
  t108 = extract<55:48>(v2053)
  t109 = extract<47:40>(v2053)
  t110 = extract<39:32>(v2053)
  t111 = extract<31:24>(v2053)
  t112 = extract<23:16>(v2053)
  t113 = extract<15:8>(v2053)
  t114 = extract<63:56>(v2057)
  t115 = extract<55:48>(v2057)
  t116 = extract<47:40>(v2057)
  t117 = extract<39:32>(v2057)
  t118 = extract<31:24>(v2057)
  t119 = extract<23:16>(v2057)
  t120 = extract<15:8>(v2057)
  t121 = extract<63:56>(v2805)
  t122 = extract<55:48>(v2805)
  t123 = extract<47:40>(v2805)
  t124 = extract<39:32>(v2805)
  t125 = extract<31:24>(v2805)
  t126 = extract<23:16>(v2805)
  t127 = extract<15:8>(v2805)
  t128 = extract<63:56>(v2818)
  t129 = extract<55:48>(v2818)
  t130 = extract<47:40>(v2818)
  t131 = extract<39:32>(v2818)
  t132 = extract<31:24>(v2818)
  t133 = extract<23:16>(v2818)
  t134 = extract<15:8>(v2818)
  t135 = extract<63:56>(v2831)
  t136 = extract<55:48>(v2831)
  t137 = extract<47:40>(v2831)
  t138 = extract<39:32>(v2831)
  t139 = extract<31:24>(v2831)
  t140 = extract<23:16>(v2831)
  t141 = extract<15:8>(v2831)
  t142 = extract<63:56>(v2986)
  t143 = extract<55:48>(v2986)
  t144 = extract<47:40>(v2986)
  t145 = extract<39:32>(v2986)
  t146 = extract<31:24>(v2986)
  t147 = extract<23:16>(v2986)
  t148 = extract<15:8>(v2986)
  t149 = extract<63:56>(v2999)
  t150 = extract<55:48>(v2999)
  t151 = extract<47:40>(v2999)
  t152 = extract<39:32>(v2999)
  t153 = extract<31:24>(v2999)
  t154 = extract<23:16>(v2999)
  t155 = extract<15:8>(v2999)
  t156 = extract<63:56>(v3014)
  t157 = extract<55:48>(v3014)
  t158 = extract<47:40>(v3014)
  t159 = extract<39:32>(v3014)
  t160 = extract<31:24>(v3014)
  t161 = extract<23:16>(v3014)
  t162 = extract<15:8>(v3014)
  t163 = extract<63:56>(v3040)
  t164 = extract<55:48>(v3040)
  t165 = extract<47:40>(v3040)
  t166 = extract<39:32>(v3040)
  t167 = extract<31:24>(v3040)
  t168 = extract<23:16>(v3040)
  t169 = extract<15:8>(v3040)
  t170 = extract<63:56>(v3066)
  t171 = extract<55:48>(v3066)
  t172 = extract<47:40>(v3066)
  t173 = extract<39:32>(v3066)
  t174 = extract<31:24>(v3066)
  t175 = extract<23:16>(v3066)
  t176 = extract<15:8>(v3066)
  t177 = extract<63:56>(v3079)
  t178 = extract<55:48>(v3079)
  t179 = extract<47:40>(v3079)
  t180 = extract<39:32>(v3079)
  t181 = extract<31:24>(v3079)
  t182 = extract<23:16>(v3079)
  t183 = extract<15:8>(v3079)
  t184 = extract<63:56>(v3012)
  t185 = extract<55:48>(v3012)
  t186 = extract<47:40>(v3012)
  t187 = extract<39:32>(v3012)
  t188 = extract<31:24>(v3012)
  t189 = extract<23:16>(v3012)
  t190 = extract<15:8>(v3012)
  t191 = extract<63:56>(v3781)
  t192 = extract<55:48>(v3781)
  t193 = extract<47:40>(v3781)
  t194 = extract<39:32>(v3781)
  t195 = extract<31:24>(v3781)
  t196 = extract<23:16>(v3781)
  t197 = extract<15:8>(v3781)
  t198 = extract<63:56>(v5984)
  t199 = extract<55:48>(v5984)
  t200 = extract<47:40>(v5984)
  t201 = extract<39:32>(v5984)
  t202 = extract<31:24>(v5984)
  t203 = extract<23:16>(v5984)
  t204 = extract<15:8>(v5984)
  t205 = extract<63:56>(v6243)
  t206 = extract<55:48>(v6243)
  t207 = extract<47:40>(v6243)
  t208 = extract<39:32>(v6243)
  t209 = extract<31:24>(v6243)
  t210 = extract<23:16>(v6243)
  t211 = extract<15:8>(v6243)
  t212 = extract<63:56>(v6471)
  t213 = extract<55:48>(v6471)
  t214 = extract<47:40>(v6471)
  t215 = extract<39:32>(v6471)
  t216 = extract<31:24>(v6471)
  t217 = extract<23:16>(v6471)
  t218 = extract<15:8>(v6471)
  t219 = extract<63:56>(v6155)
  t220 = extract<55:48>(v6155)
  t221 = extract<47:40>(v6155)
  t222 = extract<39:32>(v6155)
  t223 = extract<31:24>(v6155)
  t224 = extract<23:16>(v6155)
  t225 = extract<15:8>(v6155)
  t226 = extract<63:56>(v6885)
  t227 = extract<55:48>(v6885)
  t228 = extract<47:40>(v6885)
  t229 = extract<39:32>(v6885)
  t230 = extract<31:24>(v6885)
  t231 = extract<23:16>(v6885)
  t232 = extract<15:8>(v6885)
  t233 = extract<63:56>(v6843)
  t234 = extract<55:48>(v6843)
  t235 = extract<47:40>(v6843)
  t236 = extract<39:32>(v6843)
  t237 = extract<31:24>(v6843)
  t238 = extract<23:16>(v6843)
  t239 = extract<15:8>(v6843)
  t240 = extract<63:56>(v6877)
  t241 = extract<55:48>(v6877)
  t242 = extract<47:40>(v6877)
  t243 = extract<39:32>(v6877)
  t244 = extract<31:24>(v6877)
  t245 = extract<23:16>(v6877)
  t246 = extract<15:8>(v6877)
  t247 = (v6871 & v7020)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816d7fe3: mov rax, qword ptr [r12]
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
    rcx = v2958;

    // 0x18097a3cd: mov r13, r10
    r13 = v2907;

    // 0x18097a3d4: imul rdi, rcx
    rdi = v2839;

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

    // 0x18097a4ab: imul r8, rcx
    r8 = v3175;

    // 0x18097a4cd: mov rdi, rax
    rdi = v2835;

    // 0x18097a4d7: sub rdi, r11
    rdi = t2;

    // 0x18097a4da: imul rdi, rcx
    rdi = v3230;

    // 0x18097a4ef: mov r8, rax
    r8 = v2835;

    // 0x18097a4f2: mov r11, r10
    r11 = v2984;

    // 0x18097a4f8: mov r9, r8
    r9 = v3266;

    // 0x18097a50b: imul r10, rcx
    r10 = v3286;

    // 0x18097a55e: mov r14, rbx
    r14 = v2833;

    // 0x18097a575: add rdi, r9
    rdi = v3359;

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

    // 0x18097a624: imul r9, rcx
    r9 = v3605;

    // 0x18097a66a: sub r8, r9
    r8 = v3672;

    // 0x18097a67d: add rdi, r9
    rdi = v3698;

    // 0x18097a684: add rdi, r10
    rdi = v3706;

    // 0x18097a687: sub rax, rsi
    rax = t3;

    // 0x18097a68a: mov r9, rcx
    r9 = v2960;

    // 0x18097a68d: imul r9, rax
    r9 = v3726;

    // 0x18097a69e: mov r13, r14
    r13 = v3375;

    // 0x18097a6a1: sub rax, r10
    rax = t4;

    // 0x18097a6ae: add r8, rax
    r8 = t5;

    // 0x18097a6b1: imul r8, rcx
    r8 = v3761;

    // 0x18097a6b5: add r10, rsi
    r10 = t6;

    // 0x18097a6b8: add r10, r8
    r10 = t7;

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
    rsi = v3325;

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
    rdi = v4365;

    // 0x18097a95f: sub r10, rdi
    r10 = v4580;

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

    // 0x18097aa3c: sub r13, r12
    r13 = v4843;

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

    // 0x18097aad3: sub rax, r12
    rax = v5045;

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

    // 0x18097abb0: sub r8, r9
    r8 = v5287;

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

    // 0x18097ac1a: mov r14, qword ptr [rcx + rdx]
    r14 = v3325;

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

    // 0x18097ac5a: sub rax, r12
    rax = v5482;

    // 0x18097ac5d: sub rax, r13
    rax = v5484;

    // 0x18097ac60: sub rax, r10
    rax = v5492;

    // 0x18097ac63: sub rax, r8
    rax = v5500;

    // 0x18097ac73: add r9, qword ptr [rbp - 0x80]
    r9 = v2792;

    // 0x18097ac77: add r9, r8
    r9 = v5526;

    // 0x18097ac8b: add rax, rcx
    rax = v5544;

    // 0x18097ac8e: mov rbx, rax
    rbx = v5556;

    // 0x18097ac98: mov r12, qword ptr [rbp - 0x20]
    r12 = v3014;

    // 0x18097ac9c: sub r14, r12
    r14 = t8;

    // 0x18097ac9f: mov r8, qword ptr [rbp - 0x60]
    r8 = v4373;

    // 0x18097aca7: add r12, r14
    r12 = v5577;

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

    // 0x18097accb: add rdi, rax
    rdi = v5619;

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

    // 0x18097ad1b: sub r10, rcx
    r10 = v5706;

    // 0x18097ad28: add rcx, r10
    rcx = v5743;

    // 0x18097ad33: sub r10, rcx
    r10 = v5735;

    // 0x18097ad40: add rcx, r10
    rcx = v5776;

    // 0x18097ad4b: sub r10, rcx
    r10 = v5768;

    // 0x18097ad58: add rcx, r10
    rcx = v5809;

    // 0x18097ad5b: mov r11, qword ptr [rbp - 0x50]
    r11 = v4960;

    // 0x18097ad67: sub r10, rcx
    r10 = v5801;

    // 0x18097ad74: add rdi, r10
    rdi = v5844;

    // 0x18097ad77: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5297;

    // 0x18097ad86: sub r10, rdi
    r10 = v5836;

    // 0x18097ad93: add rdi, r10
    rdi = v5879;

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
    rax = v5952;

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
    rdx = t11;

    // 0x18097ae12: sub rdx, rax
    rdx = t12;

    // 0x18097ae1f: add rdi, rdx
    rdi = t13;

    // 0x18097ae35: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2986;

    // 0x18097ae3c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3079;

    // 0x18097ae43: sub rcx, rsi
    rcx = t14;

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
    rdi = t15;

    // 0x18097ae6d: sub r10, rsi
    r10 = t16;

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
    rsi = v6316;

    // 0x18097aedd: sub r13, rdx
    r13 = v6300;

    // 0x18097aee0: sub r13, r9
    r13 = v6330;

    // 0x18097aee7: add r13, r9
    r13 = v6326;

    // 0x18097aeea: add rax, r13
    rax = v6350;

    // 0x18097aeed: mov rcx, rsi
    rcx = v6318;

    // 0x18097aef0: sub rcx, r13
    rcx = v6366;

    // 0x18097aef3: add r13, rdx
    r13 = v6274;

    // 0x18097aef6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4960;

    // 0x18097aefe: add rax, rcx
    rax = v6386;

    // 0x18097af01: add r13, rcx
    r13 = v6386;

    // 0x18097af0b: add r13, rax
    r13 = v6390;

    // 0x18097af15: mov rax, qword ptr [rbp - 0xe0]
    rax = v3012;

    // 0x18097af1c: sub rax, r11
    rax = t17;

    // 0x18097af1f: sub rax, r14
    rax = t18;

    // 0x18097af22: mov rcx, rax
    rcx = v6447;

    // 0x18097af2f: add rax, rcx
    rax = t19;

    // 0x18097af32: imul rax, qword ptr [rbp - 0x40]
    rax = v6459;

    // 0x18097af37: add rax, r10
    rax = t20;

    // 0x18097af41: mov rax, qword ptr [rbp - 0x108]
    rax = v2945;

    // 0x18097af48: or rax, r12
    rax = v6490;

    // 0x18097af4b: mov rdx, r8
    rdx = v6179;

    // 0x18097af4e: or rax, r8
    rax = v6492;

    // 0x18097af51: or rax, rsi
    rax = v6501;

    // 0x18097af54: mov r8, rsi
    r8 = v6384;

    // 0x18097af57: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4551;

    // 0x18097af5b: or rax, rcx
    rax = v6508;

    // 0x18097af5e: mov r14, rax
    r14 = v6519;

    // 0x18097af61: mov rax, rcx
    rax = v6517;

    // 0x18097af64: mov r13, qword ptr [rbp - 0x100]
    r13 = v3040;

    // 0x18097af6b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5635;

    // 0x18097af6f: sub r13, rsi
    r13 = t21;

    // 0x18097af76: mov r10, qword ptr [rbp - 0x118]
    r10 = v2805;

    // 0x18097af7d: sub r10, rsi
    r10 = t22;

    // 0x18097af80: sub r10, rax
    r10 = v6548;

    // 0x18097af8b: sub r13, rcx
    r13 = v6534;

    // 0x18097af92: add rcx, rsi
    rcx = v6532;

    // 0x18097af95: mov r12, qword ptr [rbp - 0x110]
    r12 = v3066;

    // 0x18097af9c: sub r12, rsi
    r12 = t23;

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
    r14 = v6526;

    // 0x18097afc3: imul r14, qword ptr [rbp - 0xc8]
    r14 = v3565;

    // 0x18097afd9: mov rdx, qword ptr [rbp - 8]
    rdx = v5027;

    // 0x18097afee: add rax, qword ptr [rbp - 0x88]
    rax = v6708;

    // 0x18097b00b: add rax, qword ptr [rbp - 0xb8]
    rax = v3264;

    // 0x18097b012: add rax, qword ptr [rbp - 0x30]
    rax = v6741;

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

    // 0x18040b785: mov rsp, r12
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
    rsi = t24;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6965;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t25;

    // 0x18014a193: mov rcx, rsi
    rcx = v6965;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t26;

    // 0x18014a19a: shr rdx, cl
    rdx = t27;

    // 0x18014a19d: xor rdx, rsi
    rdx = t28;

    // 0x18014a1a0: imul rdx, r11
    rdx = t29;

    // 0x18014a1a4: xor rdx, rax
    rdx = t30;

    // 0x18014a1b1: imul rax, rdx
    rax = t31;

    // 0x18014a1bf: xor rcx, rax
    rcx = t32;

    // 0x18014a1d1: imul rdx, rax
    rdx = t33;

    // 0x18014a1df: xor rsi, rdx
    rsi = t34;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7020;

    // 0x18014a1ea: mov rax, r11
    rax = v7050;

    // 0x18014a1f0: div r8
    rax = t35;
    rdx = t36;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t37;
    *(uint8_t*)0x7fff001fee4e = t38;
    *(uint8_t*)0x7fff001fee4d = t39;
    *(uint8_t*)0x7fff001fee4c = t40;
    *(uint8_t*)0x7fff001fee4b = t41;
    *(uint8_t*)0x7fff001fee4a = t42;
    *(uint8_t*)0x7fff001fee49 = t43;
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
    *(uint8_t*)0x7fff001fee7f = t44;
    *(uint8_t*)0x7fff001fee7e = t45;
    *(uint8_t*)0x7fff001fee7d = t46;
    *(uint8_t*)0x7fff001fee7c = t47;
    *(uint8_t*)0x7fff001fee7b = t48;
    *(uint8_t*)0x7fff001fee7a = t49;
    *(uint8_t*)0x7fff001fee79 = t50;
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
    *(uint8_t*)0x7fff001fee27 = t51;
    *(uint8_t*)0x7fff001fee26 = t52;
    *(uint8_t*)0x7fff001fee25 = t53;
    *(uint8_t*)0x7fff001fee24 = t54;
    *(uint8_t*)0x7fff001fee23 = t55;
    *(uint8_t*)0x7fff001fee22 = t56;
    *(uint8_t*)0x7fff001fee21 = t57;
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
    *(uint8_t*)0x7fff001feebf = t58;
    *(uint8_t*)0x7fff001feebe = t59;
    *(uint8_t*)0x7fff001feebd = t60;
    *(uint8_t*)0x7fff001feebc = t61;
    *(uint8_t*)0x7fff001feebb = t62;
    *(uint8_t*)0x7fff001feeba = t63;
    *(uint8_t*)0x7fff001feeb9 = t64;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t65;
    *(uint8_t*)0x7fff001feec6 = t66;
    *(uint8_t*)0x7fff001feec5 = t67;
    *(uint8_t*)0x7fff001feec4 = t68;
    *(uint8_t*)0x7fff001feec3 = t69;
    *(uint8_t*)0x7fff001feec2 = t70;
    *(uint8_t*)0x7fff001feec1 = t71;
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
    *(uint8_t*)0x7fff001feee7 = t72;
    *(uint8_t*)0x7fff001feee6 = t73;
    *(uint8_t*)0x7fff001feee5 = t74;
    *(uint8_t*)0x7fff001feee4 = t75;
    *(uint8_t*)0x7fff001feee3 = t76;
    *(uint8_t*)0x7fff001feee2 = t77;
    *(uint8_t*)0x7fff001feee1 = t78;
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
    *(uint8_t*)0x7fff001feeff = t79;
    *(uint8_t*)0x7fff001feefe = t80;
    *(uint8_t*)0x7fff001feefd = t81;
    *(uint8_t*)0x7fff001feefc = t82;
    *(uint8_t*)0x7fff001feefb = t83;
    *(uint8_t*)0x7fff001feefa = t84;
    *(uint8_t*)0x7fff001feef9 = t85;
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
    *(uint8_t*)0x7fff001fef0f = t86;
    *(uint8_t*)0x7fff001fef0e = t87;
    *(uint8_t*)0x7fff001fef0d = t88;
    *(uint8_t*)0x7fff001fef0c = t89;
    *(uint8_t*)0x7fff001fef0b = t90;
    *(uint8_t*)0x7fff001fef0a = t91;
    *(uint8_t*)0x7fff001fef09 = t92;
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
    *(uint8_t*)0x7fff001fef37 = t93;
    *(uint8_t*)0x7fff001fef36 = t94;
    *(uint8_t*)0x7fff001fef35 = t95;
    *(uint8_t*)0x7fff001fef34 = t96;
    *(uint8_t*)0x7fff001fef33 = t97;
    *(uint8_t*)0x7fff001fef32 = t98;
    *(uint8_t*)0x7fff001fef31 = t99;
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
    *(uint8_t*)0x7fff001fef67 = t100;
    *(uint8_t*)0x7fff001fef66 = t101;
    *(uint8_t*)0x7fff001fef65 = t102;
    *(uint8_t*)0x7fff001fef64 = t103;
    *(uint8_t*)0x7fff001fef63 = t104;
    *(uint8_t*)0x7fff001fef62 = t105;
    *(uint8_t*)0x7fff001fef61 = t106;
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
    *(uint8_t*)0x7fff001fef7f = t107;
    *(uint8_t*)0x7fff001fef7e = t108;
    *(uint8_t*)0x7fff001fef7d = t109;
    *(uint8_t*)0x7fff001fef7c = t110;
    *(uint8_t*)0x7fff001fef7b = t111;
    *(uint8_t*)0x7fff001fef7a = t112;
    *(uint8_t*)0x7fff001fef79 = t113;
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
    *(uint8_t*)0x7fff001fefbf = t114;
    *(uint8_t*)0x7fff001fefbe = t115;
    *(uint8_t*)0x7fff001fefbd = t116;
    *(uint8_t*)0x7fff001fefbc = t117;
    *(uint8_t*)0x7fff001fefbb = t118;
    *(uint8_t*)0x7fff001fefba = t119;
    *(uint8_t*)0x7fff001fefb9 = t120;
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

    // 0x1803edf2c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816d7ff4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816d8005: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18097a324: push rbp
    *(uint8_t*)0x7fff001fee37 = t114;
    *(uint8_t*)0x7fff001fee36 = t115;
    *(uint8_t*)0x7fff001fee35 = t116;
    *(uint8_t*)0x7fff001fee34 = t117;
    *(uint8_t*)0x7fff001fee33 = t118;
    *(uint8_t*)0x7fff001fee32 = t119;
    *(uint8_t*)0x7fff001fee31 = t120;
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
    *(uint8_t*)0x7fff001fed1f = t121;
    *(uint8_t*)0x7fff001fed1e = t122;
    *(uint8_t*)0x7fff001fed1d = t123;
    *(uint8_t*)0x7fff001fed1c = t124;
    *(uint8_t*)0x7fff001fed1b = t125;
    *(uint8_t*)0x7fff001fed1a = t126;
    *(uint8_t*)0x7fff001fed19 = t127;
    *(uint64_t*)0x7fff001fed18 = v2805;

    // 0x18097a348: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t128;
    *(uint8_t*)0x7fff001fee0e = t129;
    *(uint8_t*)0x7fff001fee0d = t130;
    *(uint8_t*)0x7fff001fee0c = t131;
    *(uint8_t*)0x7fff001fee0b = t132;
    *(uint8_t*)0x7fff001fee0a = t133;
    *(uint8_t*)0x7fff001fee09 = t134;
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x18097a369: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t135;
    *(uint8_t*)0x7fff001fed5e = t136;
    *(uint8_t*)0x7fff001fed5d = t137;
    *(uint8_t*)0x7fff001fed5c = t138;
    *(uint8_t*)0x7fff001fed5b = t139;
    *(uint8_t*)0x7fff001fed5a = t140;
    *(uint8_t*)0x7fff001fed59 = t141;
    *(uint64_t*)0x7fff001fed58 = v2831;

    // 0x18097a37c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa69fe223296063f5;

    // 0x18097a382: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2875;

    // 0x18097a392: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa69fe223296063f6;

    // 0x18097a3a7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf8bc0a43572c2aba;

    // 0x18097a3b9: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf8bc0a43572c2ab9;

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
    *(uint8_t*)0x7fff001fed47 = t142;
    *(uint8_t*)0x7fff001fed46 = t143;
    *(uint8_t*)0x7fff001fed45 = t144;
    *(uint8_t*)0x7fff001fed44 = t145;
    *(uint8_t*)0x7fff001fed43 = t146;
    *(uint8_t*)0x7fff001fed42 = t147;
    *(uint8_t*)0x7fff001fed41 = t148;
    *(uint64_t*)0x7fff001fed40 = v2986;

    // 0x18097a3f1: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t149;
    *(uint8_t*)0x7fff001fed3e = t150;
    *(uint8_t*)0x7fff001fed3d = t151;
    *(uint8_t*)0x7fff001fed3c = t152;
    *(uint8_t*)0x7fff001fed3b = t153;
    *(uint8_t*)0x7fff001fed3a = t154;
    *(uint8_t*)0x7fff001fed39 = t155;
    *(uint64_t*)0x7fff001fed38 = v2999;

    // 0x18097a408: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t156;
    *(uint8_t*)0x7fff001fee16 = t157;
    *(uint8_t*)0x7fff001fee15 = t158;
    *(uint8_t*)0x7fff001fee14 = t159;
    *(uint8_t*)0x7fff001fee13 = t160;
    *(uint8_t*)0x7fff001fee12 = t161;
    *(uint8_t*)0x7fff001fee11 = t162;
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
    *(uint8_t*)0x7fff001fed37 = t163;
    *(uint8_t*)0x7fff001fed36 = t164;
    *(uint8_t*)0x7fff001fed35 = t165;
    *(uint8_t*)0x7fff001fed34 = t166;
    *(uint8_t*)0x7fff001fed33 = t167;
    *(uint8_t*)0x7fff001fed32 = t168;
    *(uint8_t*)0x7fff001fed31 = t169;
    *(uint64_t*)0x7fff001fed30 = v3040;

    // 0x18097a42f: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3053;

    // 0x18097a43b: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t170;
    *(uint8_t*)0x7fff001fed26 = t171;
    *(uint8_t*)0x7fff001fed25 = t172;
    *(uint8_t*)0x7fff001fed24 = t173;
    *(uint8_t*)0x7fff001fed23 = t174;
    *(uint8_t*)0x7fff001fed22 = t175;
    *(uint8_t*)0x7fff001fed21 = t176;
    *(uint64_t*)0x7fff001fed20 = v3066;

    // 0x18097a44a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t177;
    *(uint8_t*)0x7fff001fed4e = t178;
    *(uint8_t*)0x7fff001fed4d = t179;
    *(uint8_t*)0x7fff001fed4c = t180;
    *(uint8_t*)0x7fff001fed4b = t181;
    *(uint8_t*)0x7fff001fed4a = t182;
    *(uint8_t*)0x7fff001fed49 = t183;
    *(uint64_t*)0x7fff001fed48 = v3079;

    // 0x18097a47a: cmp r9, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18097a4af: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001fed10 = v3165;

    // 0x18097a4d0: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t184;
    *(uint8_t*)0x7fff001fed56 = t185;
    *(uint8_t*)0x7fff001fed55 = t186;
    *(uint8_t*)0x7fff001fed54 = t187;
    *(uint8_t*)0x7fff001fed53 = t188;
    *(uint8_t*)0x7fff001fed52 = t189;
    *(uint8_t*)0x7fff001fed51 = t190;
    *(uint64_t*)0x7fff001fed50 = v3012;

    // 0x18097a4de: mov qword ptr [rdi + r11], r8
    *(uint64_t*)0x7fff001fed10 = v3209;

    // 0x18097a52f: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x54;
    *(uint8_t*)0x7fff001fed66 = 0x12;
    *(uint8_t*)0x7fff001fed65 = 0x24;
    *(uint8_t*)0x7fff001fed64 = 0xbd;
    *(uint8_t*)0x7fff001fed63 = 0xc8;
    *(uint8_t*)0x7fff001fed62 = 0x4b;
    *(uint8_t*)0x7fff001fed61 = 0xca;
    *(uint64_t*)0x7fff001fed60 = v3325;

    // 0x18097a540: mov qword ptr [r9 + rdi], r10
    *(uint8_t*)0x7fff001fed17 = 0x54;
    *(uint8_t*)0x7fff001fed16 = 0x12;
    *(uint8_t*)0x7fff001fed15 = 0x24;
    *(uint8_t*)0x7fff001fed14 = 0xbd;
    *(uint8_t*)0x7fff001fed13 = 0xc8;
    *(uint8_t*)0x7fff001fed12 = 0x4b;
    *(uint8_t*)0x7fff001fed11 = 0xca;
    *(uint64_t*)0x7fff001fed10 = v3325;

    // 0x18097a5a5: cmp r14, r9
    *(bytes<0>*)<sym> = 0x6f0c7b7ec8cf82c2;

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
    *(uint8_t*)0x7fff001fed6f = 0x73;
    *(uint8_t*)0x7fff001fed6e = 0xed;
    *(uint8_t*)0x7fff001fed6d = 0xeb;
    *(uint8_t*)0x7fff001fed6c = 0x40;
    *(uint8_t*)0x7fff001fed6b = 0x79;
    *(uint8_t*)0x7fff001fed6a = 0x22;
    *(uint8_t*)0x7fff001fed69 = 0x3a;
    *(uint64_t*)0x7fff001fed68 = v3565;

    // 0x18097a61a: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x8c;
    *(uint8_t*)0x7fff001fed76 = 0x12;
    *(uint8_t*)0x7fff001fed75 = 0x14;
    *(uint8_t*)0x7fff001fed74 = 0xbf;
    *(uint8_t*)0x7fff001fed73 = 0x86;
    *(uint8_t*)0x7fff001fed72 = 0xdd;
    *(uint8_t*)0x7fff001fed71 = 0xc5;
    *(uint64_t*)0x7fff001fed70 = v3586;

    // 0x18097a635: mov qword ptr [r10 + rdi], r9
    *(uint8_t*)0x180320a9f = 0x0;
    *(uint8_t*)0x180320a9e = 0x0;
    *(uint8_t*)0x180320a9d = 0x0;
    *(uint8_t*)0x180320a9c = 0x0;
    *(uint8_t*)0x180320a9b = 0x0;
    *(uint8_t*)0x180320a9a = 0x0;
    *(uint8_t*)0x180320a99 = 0x0;
    *(uint64_t*)0x180320a98 = v3611;

    // 0x18097a6bb: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t191;
    *(uint8_t*)0x7fff001fee1e = t192;
    *(uint8_t*)0x7fff001fee1d = t193;
    *(uint8_t*)0x7fff001fee1c = t194;
    *(uint8_t*)0x7fff001fee1b = t195;
    *(uint8_t*)0x7fff001fee1a = t196;
    *(uint8_t*)0x7fff001fee19 = t197;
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
    *(bytes<0>*)<sym> = 0xf0fd283dbb96d984;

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
    *(uint8_t*)0x7fff001fed8f = 0x34;
    *(uint8_t*)0x7fff001fed8e = 0x4a;
    *(uint8_t*)0x7fff001fed8d = 0x38;
    *(uint8_t*)0x7fff001fed8c = 0x23;
    *(uint8_t*)0x7fff001fed8b = 0x48;
    *(uint8_t*)0x7fff001fed8a = 0x70;
    *(uint8_t*)0x7fff001fed89 = 0x70;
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
    *(uint8_t*)0x7fff001feda7 = 0x66;
    *(uint8_t*)0x7fff001feda6 = 0xef;
    *(uint8_t*)0x7fff001feda5 = 0x8d;
    *(uint8_t*)0x7fff001feda4 = 0x5e;
    *(uint8_t*)0x7fff001feda3 = 0x70;
    *(uint8_t*)0x7fff001feda2 = 0xcd;
    *(uint8_t*)0x7fff001feda1 = 0xe0;
    *(uint64_t*)0x7fff001feda0 = v5556;

    // 0x18097acce: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v5635;

    // 0x18097ad17: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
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
    *(uint8_t*)0x7fff001fee47 = 0x66;
    *(uint8_t*)0x7fff001fee46 = 0xef;
    *(uint8_t*)0x7fff001fee45 = 0x8d;
    *(uint8_t*)0x7fff001fee44 = 0x5e;
    *(uint8_t*)0x7fff001fee43 = 0x70;
    *(uint8_t*)0x7fff001fee42 = 0xcd;
    *(uint8_t*)0x7fff001fee41 = 0xe0;
    *(uint64_t*)0x7fff001fee40 = v5564;

    // 0x18097add9: mov qword ptr [r8 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t198;
    *(uint8_t*)0x7fff001fee7e = t199;
    *(uint8_t*)0x7fff001fee7d = t200;
    *(uint8_t*)0x7fff001fee7c = t201;
    *(uint8_t*)0x7fff001fee7b = t202;
    *(uint8_t*)0x7fff001fee7a = t203;
    *(uint8_t*)0x7fff001fee79 = t204;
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
    *(uint8_t*)0x7fff001feebf = t205;
    *(uint8_t*)0x7fff001feebe = t206;
    *(uint8_t*)0x7fff001feebd = t207;
    *(uint8_t*)0x7fff001feebc = t208;
    *(uint8_t*)0x7fff001feebb = t209;
    *(uint8_t*)0x7fff001feeba = t210;
    *(uint8_t*)0x7fff001feeb9 = t211;
    *(uint64_t*)0x7fff001feeb8 = v6243;

    // 0x18097af0e: mov qword ptr [rbx + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6418;

    // 0x18097af3a: mov qword ptr [rbx + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t212;
    *(uint8_t*)0x7fff001feee6 = t213;
    *(uint8_t*)0x7fff001feee5 = t214;
    *(uint8_t*)0x7fff001feee4 = t215;
    *(uint8_t*)0x7fff001feee3 = t216;
    *(uint8_t*)0x7fff001feee2 = t217;
    *(uint8_t*)0x7fff001feee1 = t218;
    *(uint64_t*)0x7fff001feee0 = v6471;

    // 0x18097afb2: mov qword ptr [rbx + 0xc8], r12
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x60;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x4;
    *(uint64_t*)0x7fff001fef08 = v6636;

    // 0x18097afb9: mov qword ptr [rbx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t219;
    *(uint8_t*)0x7fff001fef36 = t220;
    *(uint8_t*)0x7fff001fef35 = t221;
    *(uint8_t*)0x7fff001fef34 = t222;
    *(uint8_t*)0x7fff001fef33 = t223;
    *(uint8_t*)0x7fff001fef32 = t224;
    *(uint8_t*)0x7fff001fef31 = t225;
    *(uint64_t*)0x7fff001fef30 = v6155;

    // 0x18097afd2: mov qword ptr [rbx + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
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

    // 0x18040b788: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xb7;
    *(uint64_t*)0x7fff001fee38 = 0x18040b78d;

    // 0x18040b795: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xb7;
    *(uint64_t*)0x7fff001feff8 = 0x18040b79a;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t226;
    *(uint8_t*)0x7fff001feff6 = t227;
    *(uint8_t*)0x7fff001feff5 = t228;
    *(uint8_t*)0x7fff001feff4 = t229;
    *(uint8_t*)0x7fff001feff3 = t230;
    *(uint8_t*)0x7fff001feff2 = t231;
    *(uint8_t*)0x7fff001feff1 = t232;
    *(uint64_t*)0x7fff001feff0 = v6885;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t233;
    *(uint8_t*)0x7fff001fefee = t234;
    *(uint8_t*)0x7fff001fefed = t235;
    *(uint8_t*)0x7fff001fefec = t236;
    *(uint8_t*)0x7fff001fefeb = t237;
    *(uint8_t*)0x7fff001fefea = t238;
    *(uint8_t*)0x7fff001fefe9 = t239;
    *(uint64_t*)0x7fff001fefe8 = v6843;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t240;
    *(uint8_t*)0x7fff001fefe6 = t241;
    *(uint8_t*)0x7fff001fefe5 = t242;
    *(uint8_t*)0x7fff001fefe4 = t243;
    *(uint8_t*)0x7fff001fefe3 = t244;
    *(uint8_t*)0x7fff001fefe2 = t245;
    *(uint8_t*)0x7fff001fefe1 = t246;
    *(uint64_t*)0x7fff001fefe0 = v6877;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6871;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t247;
```
