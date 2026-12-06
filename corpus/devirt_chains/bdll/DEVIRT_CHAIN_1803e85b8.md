# Devirtualized pseudocode — chain bdll_1803e85b8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e85b8` |
| seed | `0x9598675a443c78aa` |
| insns_emulated | `1295` |
| expected_insns | `7306` |
| halt_reason | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x1803c1029)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803c1029` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1117 |
| raw mem_writes | 1355 |
| stmts after lifting | 2472 |
| constant-only writes before fold | 1732 |
| constant-only writes after fold  | 1732 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 908 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x0
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x882acb51dba1f32b
   rsp = 0x7fff001fee38
   rip = 0x1803c1029
```

## CSE common sub-expressions

```
    t1 = (v2910 - v2835)
    t2 = (v2931 - v2852)
    t3 = (v2941 + v2933)
    t4 = (v2852 + v2835)
    t5 = (v2923 - v3711)
    t6 = (v3726 + v3718)
    t7 = (v3711 + v2835)
    t8 = (v5838 ^ v5834)
    t9 = (v5840 * v5834)
   t10 = (v5851 >> 0x3c)
   t11 = (v5860 >> 0x20)
   t12 = (v5862 >> (zext<64>(extract<7:0>(v5853)) & 0x3f))
   t13 = (v5869 ^ v5847)
   t14 = (v5885 ^ v5883)
   t15 = (v5887 * v5883)
   t16 = (v5898 >> 0x3c)
   t17 = (v5907 >> 0x20)
   t18 = (v5909 >> (zext<64>(extract<7:0>(v5900)) & 0x3f))
   t19 = (v5876 * v5834)
   t20 = (v5916 ^ v5894)
   t21 = (v5927 * v5883)
   t22 = (v5934 ^ v5923)
   t23 = concat(0xa9b4a53b4448e9, ((v5998 == 1) ? 0x1 : 0x0))
   t24 = (v6008 ^ v6006)
   t25 = (v6010 * v6006)
   t26 = (v6021 >> 0x3c)
   t27 = (v6030 >> 0x20)
   t28 = (v6032 >> (zext<64>(extract<7:0>(v6023)) & 0x3f))
   t29 = (v6039 ^ v6017)
   t30 = (v6046 * v6006)
   t31 = (v6053 ^ v5923)
   t32 = concat(0x49666b305f255e, ((v6072 == 1) ? 0x1 : 0x0))
   t33 = (v6082 ^ v6080)
   t34 = (v6084 * v6080)
   t35 = (v6095 >> 0x3c)
   t36 = (v6104 >> 0x20)
   t37 = (v6106 >> (zext<64>(extract<7:0>(v6097)) & 0x3f))
   t38 = (v6113 ^ v6091)
   t39 = (v6120 * v6080)
   t40 = (v6127 ^ v5923)
   t41 = concat(extract<63:8>(v6131), ((v6146 == 1) ? 0x1 : 0x0))
   t42 = (v5836 ^ v6154)
   t43 = (v6156 * v6154)
   t44 = (v6167 >> 0x3c)
   t45 = (v6176 >> 0x20)
   t46 = (v6178 >> (zext<64>(extract<7:0>(v6169)) & 0x3f))
   t47 = (v6185 ^ v6163)
   t48 = (v6192 * v6154)
   t49 = (v6199 ^ v5923)
   t50 = (v6253 + v6245)
   t51 = concat(0x49666b305f255e, (((v6072 == 1) ? 0x1 : 0x0) & ((v5998 == 1) ? 0x1 : 0x0)))
   t52 = concat(0x49666b305f255e, ((((v6072 == 1) ? 0x1 : 0x0) & ((v5998 == 1) ? 0x1 : 0x0)) & ((v6146 == 1) ? 0x1 : 0x0)))
   t53 = zext<?>(v6330)
   t54 = (v6374 - v6376)
   t55 = (v6465 + v6376)
   t56 = (v6499 - v6497)
   t57 = (v6520 + v6497)
   t58 = concat(extract<63:8>(v7120), 0x0)
   t59 = (v7251 - v7062)
   t60 = (v7261 + 0x1)
   t61 = (v7295 - v7261)
   t62 = (v7253 - v7261)
   t63 = (v7743 + v7745)
   t64 = (v7747 + v7736)
   t65 = zext<?>(v7802)
   t66 = concat(extract<63:8>(v7803), (extract<7:0>(v7755) - 0xc8))
   t67 = concat(extract<63:16>(v7803), 0x0)
   t68 = zext<?>(v7817)
   t69 = (v7820 + v7745)
   t70 = (v7822 + v7765)
   t71 = concat(extract<63:8>(v7818), 0xc8)
   t72 = zext<?>(v7933)
   t73 = concat(extract<63:8>(v7934), (extract<7:0>(v7830) - 0xc8))
   t74 = concat(extract<63:16>(v7934), 0x0)
   t75 = zext<?>(v7994)
   t76 = concat(0x297a8796e5fad4, (0xfa - extract<7:0>(v7994)))
   t77 = concat(extract<63:8>(v7818), (0xc8 + extract<7:0>(v7994)))
   t78 = (v7755 >> 0x8)
   t79 = (v8091 - v8063)
   t80 = concat(0x0, ((v6146 == 1) ? 0x1 : 0x0))
   t81 = concat(0x0, (((v6146 == 1) ? 0x1 : 0x0) & ((v5998 == 1) ? 0x1 : 0x0)))
   t82 = concat(0x0, ((((v6146 == 1) ? 0x1 : 0x0) & ((v5998 == 1) ? 0x1 : 0x0)) & ((v6072 == 1) ? 0x1 : 0x0)))
   t83 = zext<?>(v8202)
   t84 = concat(extract<63:8>(v8216), 0x0)
   t85 = zext<?>(v8226)
   t86 = (v7830 >> 0x8)
   t87 = (v8252 - v8160)
   t88 = zext<?>(v8429)
   t89 = concat(extract<63:16>(v8430), 0x0)
   t90 = zext<?>(v8438)
   t91 = zext<?>(v8493)
   t92 = (v8604 + v6203)
   t93 = zext<?>(v8642)
   t94 = concat(extract<63:8>(v8643), (extract<7:0>(v8612) - 0x55))
   t95 = zext<?>(v8693)
   t96 = concat(extract<63:16>(v8694), 0x0)
   t97 = (v8612 >> 0x8)
   t98 = (v8816 - v8770)
   t99 = concat(v8520, v8538, v8539, v8524, v8525, v8526, v8527, v8507)
  t100 = extract<63:56>(v2059)
  t101 = extract<55:48>(v2059)
  t102 = extract<47:40>(v2059)
  t103 = extract<39:32>(v2059)
  t104 = extract<31:24>(v2059)
  t105 = extract<23:16>(v2059)
  t106 = extract<15:8>(v2059)
  t107 = extract<63:56>(v2050)
  t108 = extract<55:48>(v2050)
  t109 = extract<47:40>(v2050)
  t110 = extract<39:32>(v2050)
  t111 = extract<31:24>(v2050)
  t112 = extract<23:16>(v2050)
  t113 = extract<15:8>(v2050)
  t114 = extract<63:56>(v2056)
  t115 = extract<55:48>(v2056)
  t116 = extract<47:40>(v2056)
  t117 = extract<39:32>(v2056)
  t118 = extract<31:24>(v2056)
  t119 = extract<23:16>(v2056)
  t120 = extract<15:8>(v2056)
  t121 = extract<63:56>(v2048)
  t122 = extract<55:48>(v2048)
  t123 = extract<47:40>(v2048)
  t124 = extract<39:32>(v2048)
  t125 = extract<31:24>(v2048)
  t126 = extract<23:16>(v2048)
  t127 = extract<15:8>(v2048)
  t128 = extract<63:56>(v2049)
  t129 = extract<55:48>(v2049)
  t130 = extract<47:40>(v2049)
  t131 = extract<39:32>(v2049)
  t132 = extract<31:24>(v2049)
  t133 = extract<23:16>(v2049)
  t134 = extract<15:8>(v2049)
  t135 = extract<63:56>(v2055)
  t136 = extract<55:48>(v2055)
  t137 = extract<47:40>(v2055)
  t138 = extract<39:32>(v2055)
  t139 = extract<31:24>(v2055)
  t140 = extract<23:16>(v2055)
  t141 = extract<15:8>(v2055)
  t142 = extract<63:56>(v2054)
  t143 = extract<55:48>(v2054)
  t144 = extract<47:40>(v2054)
  t145 = extract<39:32>(v2054)
  t146 = extract<31:24>(v2054)
  t147 = extract<23:16>(v2054)
  t148 = extract<15:8>(v2054)
  t149 = extract<63:56>(v2051)
  t150 = extract<55:48>(v2051)
  t151 = extract<47:40>(v2051)
  t152 = extract<39:32>(v2051)
  t153 = extract<31:24>(v2051)
  t154 = extract<23:16>(v2051)
  t155 = extract<15:8>(v2051)
  t156 = extract<63:56>(v2247)
  t157 = extract<55:48>(v2247)
  t158 = extract<47:40>(v2247)
  t159 = extract<39:32>(v2247)
  t160 = extract<31:24>(v2247)
  t161 = extract<23:16>(v2247)
  t162 = extract<15:8>(v2247)
  t163 = extract<63:56>(v2058)
  t164 = extract<55:48>(v2058)
  t165 = extract<47:40>(v2058)
  t166 = extract<39:32>(v2058)
  t167 = extract<31:24>(v2058)
  t168 = extract<23:16>(v2058)
  t169 = extract<15:8>(v2058)
  t170 = extract<63:56>(v2053)
  t171 = extract<55:48>(v2053)
  t172 = extract<47:40>(v2053)
  t173 = extract<39:32>(v2053)
  t174 = extract<31:24>(v2053)
  t175 = extract<23:16>(v2053)
  t176 = extract<15:8>(v2053)
  t177 = extract<63:56>(v2057)
  t178 = extract<55:48>(v2057)
  t179 = extract<47:40>(v2057)
  t180 = extract<39:32>(v2057)
  t181 = extract<31:24>(v2057)
  t182 = extract<23:16>(v2057)
  t183 = extract<15:8>(v2057)
  t184 = extract<63:56>(v2835)
  t185 = extract<55:48>(v2835)
  t186 = extract<47:40>(v2835)
  t187 = extract<39:32>(v2835)
  t188 = extract<31:24>(v2835)
  t189 = extract<23:16>(v2835)
  t190 = extract<15:8>(v2835)
  t191 = extract<63:56>(v3040)
  t192 = extract<55:48>(v3040)
  t193 = extract<47:40>(v3040)
  t194 = extract<39:32>(v3040)
  t195 = extract<31:24>(v3040)
  t196 = extract<23:16>(v3040)
  t197 = extract<15:8>(v3040)
  t198 = extract<63:56>(v3053)
  t199 = extract<55:48>(v3053)
  t200 = extract<47:40>(v3053)
  t201 = extract<39:32>(v3053)
  t202 = extract<31:24>(v3053)
  t203 = extract<23:16>(v3053)
  t204 = extract<15:8>(v3053)
  t205 = extract<63:56>(v3079)
  t206 = extract<55:48>(v3079)
  t207 = extract<47:40>(v3079)
  t208 = extract<39:32>(v3079)
  t209 = extract<31:24>(v3079)
  t210 = extract<23:16>(v3079)
  t211 = extract<15:8>(v3079)
  t212 = extract<63:56>(v3092)
  t213 = extract<55:48>(v3092)
  t214 = extract<47:40>(v3092)
  t215 = extract<39:32>(v3092)
  t216 = extract<31:24>(v3092)
  t217 = extract<23:16>(v3092)
  t218 = extract<15:8>(v3092)
  t219 = extract<63:56>(v3105)
  t220 = extract<55:48>(v3105)
  t221 = extract<47:40>(v3105)
  t222 = extract<39:32>(v3105)
  t223 = extract<31:24>(v3105)
  t224 = extract<23:16>(v3105)
  t225 = extract<15:8>(v3105)
  t226 = (v5983 - v5990)
  t227 = ((v5998 == 1) ? 0x1 : 0x0)
  t228 = (v6057 - v6064)
  t229 = ((v6072 == 1) ? 0x1 : 0x0)
  t230 = (v6131 - v6138)
  t231 = ((v6146 == 1) ? 0x1 : 0x0)
  t232 = extract<63:56>(v6203)
  t233 = extract<55:48>(v6203)
  t234 = extract<47:40>(v6203)
  t235 = extract<39:32>(v6203)
  t236 = extract<31:24>(v6203)
  t237 = extract<23:16>(v6203)
  t238 = extract<15:8>(v6203)
  t239 = ((((v6072 == 1) ? 0x1 : 0x0) & ((v5998 == 1) ? 0x1 : 0x0)) & ((v6146 == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v6329)
  t241 = extract<31:24>(v6330)
  t242 = extract<23:16>(v6330)
  t243 = extract<15:8>(v6330)
  t244 = extract<63:56>(v6469)
  t245 = extract<55:48>(v6469)
  t246 = extract<47:40>(v6469)
  t247 = extract<39:32>(v6469)
  t248 = extract<31:24>(v6469)
  t249 = extract<23:16>(v6469)
  t250 = extract<15:8>(v6469)
  t251 = extract<63:56>(v6607)
  t252 = extract<55:48>(v6607)
  t253 = extract<47:40>(v6607)
  t254 = extract<39:32>(v6607)
  t255 = extract<31:24>(v6607)
  t256 = extract<23:16>(v6607)
  t257 = extract<15:8>(v6607)
  t258 = extract<63:56>(v7107)
  t259 = extract<55:48>(v7107)
  t260 = extract<47:40>(v7107)
  t261 = extract<39:32>(v7107)
  t262 = extract<31:24>(v7107)
  t263 = extract<23:16>(v7107)
  t264 = extract<15:8>(v7107)
  t265 = extract<63:56>(v7120)
  t266 = extract<55:48>(v7120)
  t267 = extract<47:40>(v7120)
  t268 = extract<39:32>(v7120)
  t269 = extract<31:24>(v7120)
  t270 = extract<23:16>(v7120)
  t271 = extract<15:8>(v7120)
  t272 = extract<63:56>(v7345)
  t273 = extract<55:48>(v7345)
  t274 = extract<47:40>(v7345)
  t275 = extract<39:32>(v7345)
  t276 = extract<31:24>(v7345)
  t277 = extract<23:16>(v7345)
  t278 = extract<15:8>(v7345)
  t279 = extract<31:0>(v7755)
  t280 = extract<31:0>(v7813)
  t281 = extract<31:0>(v7830)
  t282 = (0xe5fa0000 + extract<31:0>(v7952))
  t283 = extract<31:0>(v8195)
  t284 = ((((v6146 == 1) ? 0x1 : 0x0) & ((v5998 == 1) ? 0x1 : 0x0)) & ((v6072 == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v8225)
  t286 = extract<31:0>(v8019)
  t287 = extract<31:0>(v8434)
  t288 = extract<31:0>(v8218)
  t289 = extract<31:0>(v8612)
  t290 = extract<31:0>(v8685)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808dc8fd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806c5bc7: mov rbp, rsp
    rbp = v2809;

    // 0x1806c5bd1: movups xmm0, xmmword ptr [r12 + 0x150]
    zmm0 = 0x0;

    // 0x1806c5bda: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x1806c5be2: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1806c5bea: mov rdi, qword ptr [r12 + 0x1b0]
    rdi = v2770;

    // 0x1806c5c32: mov r14, r13
    r14 = v2908;

    // 0x1806c5c3c: sub r14, r8
    r14 = t1;

    // 0x1806c5c3f: mov rsi, r14
    rsi = v2923;

    // 0x1806c5c42: sub rsi, rdx
    rsi = t2;

    // 0x1806c5c4f: add rdi, rsi
    rdi = t3;

    // 0x1806c5c56: add rdx, r8
    rdx = t4;

    // 0x1806c5c59: add rdx, rdi
    rdx = v2955;

    // 0x1806c5c61: mov rax, r9
    rax = v2833;

    // 0x1806c5c6e: mov rsi, rax
    rsi = v2973;

    // 0x1806c5c83: mov r11, qword ptr [r12]
    r11 = v2710;

    // 0x1806c5c8e: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x1806c5c97: mov r11, qword ptr [r12 + 0x38]
    r11 = v2050;

    // 0x1806c5ca3: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x1806c5caf: mov r11, qword ptr [r12 + 0x78]
    r11 = v2048;

    // 0x1806c5cbb: mov r11, qword ptr [r12 + 0x80]
    r11 = v2049;

    // 0x1806c5cca: mov r11, qword ptr [r12 + 0x138]
    r11 = v2053;

    // 0x1806c5ce8: mov r11, qword ptr [r12 + 0x198]
    r11 = v2729;

    // 0x1806c5d00: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v2755;

    // 0x1806c5d2d: or r8, r10
    r8 = v2984;

    // 0x1806c5d33: mov r10, rax
    r10 = v2973;

    // 0x1806c5d59: or r8, r11
    r8 = v3248;

    // 0x1806c5d5c: mov r11, r13
    r11 = v2908;

    // 0x1806c5d87: mov r12, r15
    r12 = v3313;

    // 0x1806c5d8e: or r8, r12
    r8 = v3289;

    // 0x1806c5db7: or r8, r11
    r8 = v3377;

    // 0x1806c5dba: mov r11, r13
    r11 = v2908;

    // 0x1806c5dc4: mov rbx, rcx
    rbx = v2906;

    // 0x1806c5df0: or r8, r11
    r8 = v3441;

    // 0x1806c5e0b: or r8, r11
    r8 = v3516;

    // 0x1806c5e18: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2837;

    // 0x1806c5e2c: mov r11, r13
    r11 = v2908;

    // 0x1806c5e53: or r8, rsi
    r8 = v3580;

    // 0x1806c5e6b: or r8, rsi
    r8 = v3651;

    // 0x1806c5e88: mov rsi, r13
    rsi = v2908;

    // 0x1806c5ea3: sub r14, rsi
    r14 = t5;

    // 0x1806c5eb0: add rdi, r14
    rdi = t6;

    // 0x1806c5eb7: add rsi, qword ptr [rbp - 0xe8]
    rsi = t7;

    // 0x1806c5ebe: add rsi, rdi
    rsi = v3740;

    // 0x1806c5ed8: mov r8, rcx
    r8 = v3758;

    // 0x1806c5ef8: or rsi, r8
    rsi = v3771;

    // 0x1806c5f12: or rsi, rcx
    rsi = v3869;

    // 0x1806c5f1f: mov r9, rdx
    r9 = v3185;

    // 0x1806c5f22: xor r9, r8
    r9 = v3883;

    // 0x1806c5f29: mov rcx, r9
    rcx = v3894;

    // 0x1806c5f30: mov rdi, r9
    rdi = v3894;

    // 0x1806c5f44: mov r11, rdx
    r11 = v3185;

    // 0x1806c5f47: xor r11, r10
    r11 = v3923;

    // 0x1806c5f4e: mov rcx, r11
    rcx = v3934;

    // 0x1806c5f55: mov r15, r11
    r15 = v3934;

    // 0x1806c5f74: mov r11, rbx
    r11 = v3405;

    // 0x1806c5f93: mov rbx, rcx
    rbx = v4033;

    // 0x1806c5fa7: mov r9, rdx
    r9 = v3185;

    // 0x1806c5faa: xor r9, r8
    r9 = v4048;

    // 0x1806c5fb1: mov rcx, r9
    rcx = v4059;

    // 0x1806c5fb8: mov r10, r9
    r10 = v4059;

    // 0x1806c5ff0: xor rdx, r8
    rdx = v4132;

    // 0x1806c5ff7: mov rcx, rdx
    rcx = v4141;

    // 0x1806c5ffe: mov r9, rdx
    r9 = v4141;

    // 0x1806c6049: mov rax, rsi
    rax = v4170;

    // 0x1806c6050: mov rcx, rsi
    rcx = v4170;

    // 0x1806c608e: mov r13, qword ptr [rbp - 0x28]
    r13 = v3144;

    // 0x1806c6092: mov rdi, r13
    rdi = v4353;

    // 0x1806c609c: mov rcx, rdi
    rcx = v4364;

    // 0x1806c60a3: mov rdx, rdi
    rdx = v4364;

    // 0x1806c60c3: mov rdi, r13
    rdi = v4353;

    // 0x1806c60cd: mov rcx, rdi
    rcx = v4427;

    // 0x1806c60d4: mov rax, rdi
    rax = v4427;

    // 0x1806c60f6: or r8, rcx
    r8 = v4483;

    // 0x1806c611b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2837;

    // 0x1806c611f: mov r10, r11
    r10 = v3997;

    // 0x1806c613d: mov r11, r8
    r11 = v4496;

    // 0x1806c614e: add rcx, r11
    rcx = v4576;

    // 0x1806c617d: mov rsi, r13
    rsi = v4353;

    // 0x1806c6187: mov rcx, rsi
    rcx = v4649;

    // 0x1806c618e: mov r8, rsi
    r8 = v4649;

    // 0x1806c61c1: mov rsi, r13
    rsi = v4353;

    // 0x1806c61cb: mov rcx, rsi
    rcx = v4723;

    // 0x1806c61d2: mov r8, rsi
    r8 = v4723;

    // 0x1806c620c: mov r8, rcx
    r8 = v4796;

    // 0x1806c620f: mov rbx, rcx
    rbx = v4796;

    // 0x1806c6219: mov rcx, r8
    rcx = v4811;

    // 0x1806c6220: mov rdx, r8
    rdx = v4811;

    // 0x1806c6227: shr rdx, cl
    rdx = v4826;

    // 0x1806c6234: mov r9, rbx
    r9 = v4802;

    // 0x1806c623e: mov rcx, r9
    rcx = v4851;

    // 0x1806c6245: mov r12, r9
    r12 = v4851;

    // 0x1806c627f: mov r8, rbx
    r8 = v4802;

    // 0x1806c6290: mov rcx, r8
    rcx = v4947;

    // 0x1806c6297: mov r9, r8
    r9 = v4947;

    // 0x1806c62ca: mov r8, rbx
    r8 = v4802;

    // 0x1806c62d4: mov rcx, r8
    rcx = v5021;

    // 0x1806c62db: mov r9, r8
    r9 = v5021;

    // 0x1806c6314: mov rbx, r13
    rbx = v4353;

    // 0x1806c631e: mov rcx, rbx
    rcx = v5104;

    // 0x1806c6325: mov r8, rbx
    r8 = v5104;

    // 0x1806c635a: sub r11, qword ptr [rbp - 0x38]
    r11 = v4572;

    // 0x1806c636b: add rcx, r11
    rcx = v5226;

    // 0x1806c6372: mov r15, rcx
    r15 = v5242;

    // 0x1806c6388: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2837;

    // 0x1806c6392: mov rsi, rcx
    rsi = v5278;

    // 0x1806c639f: mov r10, qword ptr [rbp - 0x30]
    r10 = v3157;

    // 0x1806c63a3: mov rax, r10
    rax = v5284;

    // 0x1806c63ad: mov rcx, rax
    rcx = v5295;

    // 0x1806c63b4: mov rdx, rax
    rdx = v5295;

    // 0x1806c63cb: mov r14, r10
    r14 = v5284;

    // 0x1806c63d5: mov rcx, r14
    rcx = v5342;

    // 0x1806c63dc: mov rax, r14
    rax = v5342;

    // 0x1806c63fe: mov r9, r10
    r9 = v5284;

    // 0x1806c6408: mov rcx, r9
    rcx = v5404;

    // 0x1806c640f: mov r14, r9
    r14 = v5404;

    // 0x1806c6440: mov rdi, rsi
    rdi = v5280;

    // 0x1806c644d: sub r11, r15
    r11 = v5216;

    // 0x1806c645a: add r15, r11
    r15 = v5499;

    // 0x1806c647c: mov r9, r10
    r9 = v5284;

    // 0x1806c6486: mov rcx, r9
    rcx = v5546;

    // 0x1806c648d: mov r14, r9
    r14 = v5546;

    // 0x1806c64c6: mov r9, r10
    r9 = v5284;

    // 0x1806c64d0: mov rcx, r9
    rcx = v5639;

    // 0x1806c64d7: mov rsi, r9
    rsi = v5639;

    // 0x1806c64f2: lea rax, [r11 + rsi]
    rax = v5679;

    // 0x1806c64f6: sub rax, r15
    rax = v5697;

    // 0x1806c6525: mov rcx, rbx
    rcx = v5268;

    // 0x1806c6541: mov rdi, rcx
    rdi = v5757;

    // 0x1806c6552: mov rax, r11
    rax = v5491;

    // 0x1806c6555: sub rax, rcx
    rax = v5814;

    // 0x1806c6562: add r8, rax
    r8 = v5824;

    // 0x1806c656f: mov r10, qword ptr [rbp - 0x70]
    r10 = v3040;

    // 0x1806c6573: mov r9, r10
    r9 = v5836;

    // 0x1806c6576: xor r9, r12
    r9 = t8;

    // 0x1806c6579: imul r9, r12
    r9 = t9;

    // 0x1806c657d: mov rcx, r9
    rcx = v5847;

    // 0x1806c6580: shr rcx, 0x3c
    rcx = t10;

    // 0x1806c6584: mov rsi, r9
    rsi = v5847;

    // 0x1806c6587: shr rsi, 0x20
    rsi = t11;

    // 0x1806c658b: shr rsi, cl
    rsi = t12;

    // 0x1806c658e: xor rsi, r9
    rsi = t13;

    // 0x1806c659b: mov rdx, r10
    rdx = v5836;

    // 0x1806c659e: xor rdx, r9
    rdx = t14;

    // 0x1806c65a1: imul rdx, r9
    rdx = t15;

    // 0x1806c65a5: mov rcx, rdx
    rcx = v5894;

    // 0x1806c65a8: shr rcx, 0x3c
    rcx = t16;

    // 0x1806c65ac: mov rax, rdx
    rax = v5894;

    // 0x1806c65af: shr rax, 0x20
    rax = t17;

    // 0x1806c65b3: shr rax, cl
    rax = t18;

    // 0x1806c65b6: imul rsi, r12
    rsi = t19;

    // 0x1806c65ba: xor rax, rdx
    rax = t20;

    // 0x1806c65bd: imul rax, r9
    rax = t21;

    // 0x1806c65dc: xor rax, rsi
    rax = t22;

    // 0x1806c65ec: sete r12b
    r12 = t23;

    // 0x1806c65fe: mov rdx, r10
    rdx = v5836;

    // 0x1806c6601: xor rdx, rax
    rdx = t24;

    // 0x1806c6604: imul rdx, rax
    rdx = t25;

    // 0x1806c6608: mov rcx, rdx
    rcx = v6017;

    // 0x1806c660b: shr rcx, 0x3c
    rcx = t26;

    // 0x1806c660f: mov r9, rdx
    r9 = v6017;

    // 0x1806c6612: shr r9, 0x20
    r9 = t27;

    // 0x1806c6616: shr r9, cl
    r9 = t28;

    // 0x1806c6619: xor r9, rdx
    r9 = t29;

    // 0x1806c661c: imul r9, rax
    r9 = t30;

    // 0x1806c6620: xor r9, rsi
    r9 = t31;

    // 0x1806c6630: sete r14b
    r14 = t32;

    // 0x1806c6642: mov rdx, r10
    rdx = v5836;

    // 0x1806c6645: xor rdx, rax
    rdx = t33;

    // 0x1806c6648: imul rdx, rax
    rdx = t34;

    // 0x1806c664c: mov rcx, rdx
    rcx = v6091;

    // 0x1806c664f: shr rcx, 0x3c
    rcx = t35;

    // 0x1806c6653: mov r9, rdx
    r9 = v6091;

    // 0x1806c6656: shr r9, 0x20
    r9 = t36;

    // 0x1806c665a: shr r9, cl
    r9 = t37;

    // 0x1806c665d: xor r9, rdx
    r9 = t38;

    // 0x1806c6660: imul r9, rax
    r9 = t39;

    // 0x1806c6664: xor r9, rsi
    r9 = t40;

    // 0x1806c6674: sete r9b
    r9 = t41;

    // 0x1806c6686: xor r10, rdi
    r10 = t42;

    // 0x1806c6689: imul r10, rdi
    r10 = t43;

    // 0x1806c668d: mov rcx, r10
    rcx = v6163;

    // 0x1806c6690: shr rcx, 0x3c
    rcx = t44;

    // 0x1806c6694: mov rdx, r10
    rdx = v6163;

    // 0x1806c6697: shr rdx, 0x20
    rdx = t45;

    // 0x1806c669b: shr rdx, cl
    rdx = t46;

    // 0x1806c669e: xor rdx, r10
    rdx = t47;

    // 0x1806c66a1: imul rdx, rdi
    rdx = t48;

    // 0x1806c66a5: xor rdx, rsi
    rdx = t49;

    // 0x1806c66af: add r11, rdx
    r11 = v6203;

    // 0x1806c66b2: sub r11, r15
    r11 = v6221;

    // 0x1806c66b5: sub r11, r13
    r11 = v6229;

    // 0x1806c66b8: sub r11, r8
    r11 = v6237;

    // 0x1806c66c5: add rax, r11
    rax = t50;

    // 0x1806c66c8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4520;

    // 0x1806c66cc: add rcx, qword ptr [rbp - 0xb8]
    rcx = v3027;

    // 0x1806c66d3: add rcx, qword ptr [rbp - 0x38]
    rcx = v6265;

    // 0x1806c66d7: add rcx, qword ptr [rbp - 0x108]
    rcx = v6273;

    // 0x1806c66de: add rcx, qword ptr [rbp - 0x100]
    rcx = v6281;

    // 0x1806c66e5: add rcx, r8
    rcx = v6289;

    // 0x1806c66f5: and r14b, r12b
    r14 = t51;

    // 0x1806c66f8: and r14b, r9b
    r14 = t52;

    // 0x1806c66fb: movzx ecx, r14b
    rcx = t53;

    // 0x1806c6708: add rdx, rax
    rdx = v6307;

    // 0x1806c670f: mov rax, qword ptr [rbp - 0x18]
    rax = v2837;

    // 0x1806c6715: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3053;

    // 0x1806c671c: mov r8, qword ptr [rbp - 0x110]
    r8 = v4802;

    // 0x1806c6723: sub rdx, r8
    rdx = t54;

    // 0x1806c672c: mov rdi, rcx
    rdi = v6340;

    // 0x1806c672f: mov rsi, rcx
    rsi = v6340;

    // 0x1806c6736: or rdi, qword ptr [rbp - 0x30]
    rdi = v5961;

    // 0x1806c6741: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2876;

    // 0x1806c6745: or rcx, rax
    rcx = v6428;

    // 0x1806c6748: or rcx, qword ptr [rbp - 0x98]
    rcx = v6430;

    // 0x1806c674f: or rcx, qword ptr [rbp - 0x28]
    rcx = v6437;

    // 0x1806c6753: or rcx, rdi
    rcx = v6444;

    // 0x1806c6756: or rcx, qword ptr [rbp - 0x68]
    rcx = v6451;

    // 0x1806c675a: imul rcx, rdx
    rcx = v6378;

    // 0x1806c675e: add rcx, r8
    rcx = t55;

    // 0x1806c6765: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5767;

    // 0x1806c6769: or rcx, rax
    rcx = v6488;

    // 0x1806c676c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3131;

    // 0x1806c6770: mov rax, qword ptr [rbp - 0x90]
    rax = v3079;

    // 0x1806c6777: sub rax, rdx
    rax = t56;

    // 0x1806c677a: or rcx, rsi
    rcx = v6490;

    // 0x1806c677d: imul rcx, rax
    rcx = v6501;

    // 0x1806c6781: mov r10, rcx
    r10 = v6516;

    // 0x1806c6784: mov r9, qword ptr [rbp - 0x58]
    r9 = v4279;

    // 0x1806c678d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4305;

    // 0x1806c6798: mov rax, qword ptr [rbp - 0x118]
    rax = v4266;

    // 0x1806c67a4: mov r8, qword ptr [rbp - 0x120]
    r8 = v4170;

    // 0x1806c67bd: add r10, rdx
    r10 = t57;

    // 0x1806c684a: or rdi, rbx
    rdi = v6651;

    // 0x1806c6883: mov r9, qword ptr [rbp - 0x128]
    r9 = v4483;

    // 0x1806c68c3: or rdi, rax
    rdi = v7055;

    // 0x1806c68c6: mov rax, qword ptr [rbp - 0x130]
    rax = v4199;

    // 0x1806c68dd: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2673;

    // 0x1806c68e4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6351;

    // 0x1806c68ec: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6469;

    // 0x1806c68f4: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6607;

    // 0x1806c6909: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4033;

    // 0x1806c6913: mov dl, byte ptr [rbp - 8]
    rdx = t58;

    // 0x1806c6918: and dl, r8b
    rdx = t58;

    // 0x1806c6920: mov rdx, r9
    rdx = v6968;

    // 0x1806c6925: or rsi, r9
    rsi = v6968;

    // 0x1806c6936: mov r11, qword ptr [rbp - 0x98]
    r11 = v5509;

    // 0x1806c693d: mov rdx, r11
    rdx = v7211;

    // 0x1806c6940: mov r10, qword ptr [rbp - 0x148]
    r10 = v4550;

    // 0x1806c6947: or rdx, r10
    rdx = v7215;

    // 0x1806c694a: mov r12, qword ptr [rbp - 0x28]
    r12 = v5726;

    // 0x1806c694e: or rdx, r12
    rdx = v7224;

    // 0x1806c6951: mov rsi, rdx
    rsi = v7226;

    // 0x1806c6954: mov r14, qword ptr [rbp - 0x68]
    r14 = v5198;

    // 0x1806c6958: or rsi, r14
    rsi = v7235;

    // 0x1806c695b: or rsi, rcx
    rsi = v7204;

    // 0x1806c695e: mov r9, qword ptr [rbp - 0x170]
    r9 = v3092;

    // 0x1806c6965: sub r9, rdi
    r9 = t59;

    // 0x1806c6968: imul rsi, r9
    rsi = v7253;

    // 0x1806c696c: mov r15, qword ptr [rbp - 0x18]
    r15 = v2837;

    // 0x1806c6979: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3131;

    // 0x1806c697d: mov r8, rbx
    r8 = v7284;

    // 0x1806c6986: lea rcx, [rsi + rdi]
    rcx = t60;

    // 0x1806c698a: sub r8, rsi
    r8 = t61;

    // 0x1806c698d: sub r9, rsi
    r9 = t62;

    // 0x1806c6995: add rcx, r8
    rcx = v7303;

    // 0x1806c6998: sub r9, r8
    r9 = v7313;

    // 0x1806c69a0: add r9, rcx
    r9 = v7325;

    // 0x1806c69aa: mov rdi, qword ptr [rbp - 0x160]
    rdi = v2973;

    // 0x1806c69b1: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3105;

    // 0x1806c69b8: sub rcx, rdi
    rcx = v7366;

    // 0x1806c69bb: mov r9, qword ptr [rbp - 0x88]
    r9 = v6410;

    // 0x1806c69c2: or rdx, r9
    rdx = v7376;

    // 0x1806c69c5: or rdx, r14
    rdx = v7235;

    // 0x1806c69c8: mov r8, r14
    r8 = v7235;

    // 0x1806c69cf: add rdx, rdi
    rdx = v7364;

    // 0x1806c69d9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4305;

    // 0x1806c69e1: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4279;

    // 0x1806c69e5: or rsi, rcx
    rsi = v7426;

    // 0x1806c69f5: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6748;

    // 0x1806c6a00: or rsi, rcx
    rsi = v7437;

    // 0x1806c6a15: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4496;

    // 0x1806c6a3c: add r14, rcx
    r14 = v7495;

    // 0x1806c6a3f: mov rdx, r10
    rdx = v7215;

    // 0x1806c6a4a: sub rcx, r14
    rcx = v7491;

    // 0x1806c6a5e: add r10, rcx
    r10 = v7541;

    // 0x1806c6a61: mov rcx, r8
    rcx = v7392;

    // 0x1806c6a6c: or rcx, rdx
    rcx = v7505;

    // 0x1806c6a79: add rsi, rcx
    rsi = v7453;

    // 0x1806c6a7c: sub rbx, rcx
    rbx = v7587;

    // 0x1806c6a7f: sub rdi, rcx
    rdi = v7575;

    // 0x1806c6a86: add rsi, rbx
    rsi = v7595;

    // 0x1806c6a89: sub rdi, rbx
    rdi = v7611;

    // 0x1806c6a8c: mov rcx, r9
    rcx = v7376;

    // 0x1806c6a8f: or rcx, r12
    rcx = v7224;

    // 0x1806c6a96: add rdi, rsi
    rdi = v7623;

    // 0x1806c6aa0: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3066;

    // 0x1806c6aa7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3027;

    // 0x1806c6aea: mov rcx, r15
    rcx = v7265;

    // 0x1806c6afa: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2835;

    // 0x1806c6b01: add rdx, r10
    rdx = t63;

    // 0x1806c6b04: add rdx, rax
    rdx = t64;

    // 0x1806c6b2b: mov eax, edx
    rax = t65;

    // 0x1806c6b2d: sub al, r9b
    rax = t66;

    // 0x1806c6b30: mul cl
    rax = t67;

    // 0x1806c6b32: mov ebx, eax
    rbx = t68;

    // 0x1806c6b3e: add rsi, r10
    rsi = t69;

    // 0x1806c6b41: add rsi, r8
    rsi = t70;

    // 0x1806c6b6f: add bl, r9b
    rbx = t71;

    // 0x1806c6b80: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5280;

    // 0x1806c6b8e: mov eax, esi
    rax = t72;

    // 0x1806c6b90: sub al, bl
    rax = t73;

    // 0x1806c6b92: sub al, r10b
    rax = t73;

    // 0x1806c6b95: mul r14b
    rax = t74;

    // 0x1806c6b98: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3118;

    // 0x1806c6ba8: mov r8, qword ptr [rbp - 0x50]
    r8 = v3131;

    // 0x1806c6bb2: add r10d, eax
    r10 = t75;

    // 0x1806c6bbb: sub r15b, r10b
    r15 = t76;

    // 0x1806c6bbe: add bl, r10b
    rbx = t77;

    // 0x1806c6bcc: mov r10, qword ptr [rbp - 0xa0]
    r10 = v7182;

    // 0x1806c6bd7: add r10, rdi
    r10 = v8035;

    // 0x1806c6bda: mov rax, qword ptr [rbp - 0xe0]
    rax = v3997;

    // 0x1806c6bf2: shr rdx, 8
    rdx = t78;

    // 0x1806c6bf6: sub rdx, r10
    rdx = t79;

    // 0x1806c6c0f: mov r11, qword ptr [rbp - 0x78]
    r11 = v4625;

    // 0x1806c6c1a: add rdx, r10
    rdx = v8063;

    // 0x1806c6c27: mov al, byte ptr [rbp - 5]
    rax = t80;

    // 0x1806c6c2a: and al, byte ptr [rbp - 6]
    rax = t81;

    // 0x1806c6c2d: and al, byte ptr [rbp - 7]
    rax = t82;

    // 0x1806c6c30: mov edi, eax
    rdi = t83;

    // 0x1806c6c3c: and r10b, al
    r10 = 0x1804000;

    // 0x1806c6c3f: mov r13d, dword ptr [rbp - 0x80]
    r13 = t53;

    // 0x1806c6c43: and r13b, al
    r13 = t84;

    // 0x1806c6c46: movzx r12d, dil
    r12 = t85;

    // 0x1806c6c5a: mov rdi, rax
    rdi = v8238;

    // 0x1806c6c61: shr rsi, 8
    rsi = t86;

    // 0x1806c6c65: sub rsi, rdx
    rsi = t87;

    // 0x1806c6c68: sub rsi, rdi
    rsi = v8259;

    // 0x1806c6c6f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3118;

    // 0x1806c6c7c: sub rcx, rdi
    rcx = v8288;

    // 0x1806c6c7f: mov r11, qword ptr [rbp - 0x50]
    r11 = v3131;

    // 0x1806c6c8a: sub r11, rdi
    r11 = v8313;

    // 0x1806c6c8d: add rdi, rsi
    rdi = v8275;

    // 0x1806c6c90: sub rcx, rsi
    rcx = v8296;

    // 0x1806c6c93: sub r11, rsi
    r11 = v8321;

    // 0x1806c6c96: sub rax, rdi
    rax = v8238;

    // 0x1806c6c99: add rdx, rdi
    rdx = v8160;

    // 0x1806c6ca1: sub rcx, rax
    rcx = v8337;

    // 0x1806c6ca4: sub r11, rax
    r11 = v8345;

    // 0x1806c6ca7: add rdx, rax
    rdx = v8361;

    // 0x1806c6caf: sub r11, rcx
    r11 = v8381;

    // 0x1806c6cb2: add rdx, rcx
    rdx = v8389;

    // 0x1806c6cb9: add rdx, r11
    rdx = v8409;

    // 0x1806c6cbc: mov eax, r15d
    rax = t88;

    // 0x1806c6cc3: mul r11b
    rax = t89;

    // 0x1806c6cc6: mov edi, eax
    rdi = t90;

    // 0x1806c6cd4: add bl, dil
    rbx = t77;

    // 0x1806c6cda: add bl, al
    rbx = t77;

    // 0x1806c6ce2: mov r15d, r13d
    r15 = t91;

    // 0x1806c6ce5: add bl, al
    rbx = t77;

    // 0x1806c6ce7: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2673;

    // 0x1806c6cf5: mov rax, rdx
    rax = v8421;

    // 0x1806c6d18: movabs r13, 0x882acb51dba1f32b
    r13 = 0x882acb51dba1f32b;

    // 0x1806c6d22: mov r14, qword ptr [rbp - 0x68]
    r14 = v7675;

    // 0x1806c6d5a: add rdi, qword ptr [rbp - 0x150]
    rdi = t92;

    // 0x1806c6d6c: mov edx, edi
    rdx = t93;

    // 0x1806c6d6e: sub dl, sil
    rdx = t94;

    // 0x1806c6d73: sub dl, al
    rdx = t94;

    // 0x1806c6d7e: sub dl, al
    rdx = t94;

    // 0x1806c6d80: mov eax, edx
    rax = t95;

    // 0x1806c6d82: mul r15b
    rax = t96;

    // 0x1806c6da0: mov rdx, rax
    rdx = v8727;

    // 0x1806c6dab: add rdx, r8
    rdx = v8720;

    // 0x1806c6dbd: add rcx, rdx
    rcx = v8743;

    // 0x1806c6dc0: mov rdx, rcx
    rdx = v8770;

    // 0x1806c6dc9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5726;

    // 0x1806c6dd1: sub rdx, rax
    rdx = v8780;

    // 0x1806c6dd4: mov r11, qword ptr [rbp - 0x30]
    r11 = v5961;

    // 0x1806c6ddc: shr rdi, 8
    rdi = t97;

    // 0x1806c6de0: sub rdi, rcx
    rdi = t98;

    // 0x1806c6de3: sub rdi, rax
    rdi = v8823;

    // 0x1806c6de6: sub rdi, rdx
    rdi = v8831;

    // 0x1806c6ded: add rax, rcx
    rax = v8770;

    // 0x1806c6df0: add rax, rdx
    rax = v8851;

    // 0x1806c6df3: add rax, rdi
    rax = v8859;

    // 0x1806c6df6: mov rcx, rax
    rcx = v8867;

    // 0x1806c6e17: mov r8, qword ptr [rbp - 0x168]
    r8 = v5144;

    // 0x1806c6e1e: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5679;

    // 0x1806c6e39: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3170;

    // 0x1806c6e49: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3027;

    // 0x1806c6e50: sub rdi, rax
    rdi = v8944;

    // 0x1806c6e53: sub rdi, rsi
    rdi = 0xe3cd90bc4a40e5b;

    // 0x1806c6e66: add r8, rax
    r8 = v8980;

    // 0x1806c6e7a: add rsi, rdx
    rsi = v8998;

    // 0x1806c6ec0: mov r12, r9
    r12 = v8504;

    // 0x1806c6ec3: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7522;

    // 0x1806c6eca: mov r9, qword ptr [rbp - 0x60]
    r9 = v7553;

    // 0x1806c6ece: sub rdx, r9
    rdx = v9086;

    // 0x1806c6edb: add rax, rdx
    rax = v9098;

    // 0x1806c6ee6: sub rdx, rax
    rdx = v9090;

    // 0x1806c6ef3: add rcx, rdx
    rcx = v9120;

    // 0x1806c6efa: sub rdx, rcx
    rdx = v9112;

    // 0x1806c6efd: mov r8, rcx
    r8 = v9130;

    // 0x1806c6f0a: add rcx, rdx
    rcx = v9144;

    // 0x1806c6f0d: imul rcx, r11
    rcx = 0x0;

    // 0x1806c6f11: sub rdx, rcx
    rdx = v9134;

    // 0x1806c6f14: mov rsi, rdx
    rsi = v9158;

    // 0x1806c6f21: add rdx, rsi
    rdx = v9168;

    // 0x1806c6f24: imul rdx, qword ptr [rbp - 0x70]
    rdx = 0x0;

    // 0x1806c6f29: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7474;

    // 0x1806c6f2d: add rsi, qword ptr [rbp - 0xf8]
    rsi = v3066;

    // 0x1806c6f34: add rsi, qword ptr [rbp - 0x40]
    rsi = v9184;

    // 0x1806c6f38: add rsi, r9
    rsi = v9192;

    // 0x1806c6f3b: add rsi, rax
    rsi = v9200;

    // 0x1806c6f3e: add rsi, r8
    rsi = v9208;

    // 0x1806c6f41: add rsi, rcx
    rsi = v9216;

    // 0x1806c6f44: add rsi, rdx
    rsi = v9224;

    // 0x1806c6f5f: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803c1019: mov rbp, qword ptr [r12 + 0x198]
    rbp = t99;

    // 0x1803c1021: mov rax, qword ptr [r12 + 0x170]
    rax = v7652;

    // 0x1803e85c0: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x85;
    *(uint64_t*)0x7fff001fee38 = 0x1803e85c5;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t100;
    *(uint8_t*)0x7fff001fee4e = t101;
    *(uint8_t*)0x7fff001fee4d = t102;
    *(uint8_t*)0x7fff001fee4c = t103;
    *(uint8_t*)0x7fff001fee4b = t104;
    *(uint8_t*)0x7fff001fee4a = t105;
    *(uint8_t*)0x7fff001fee49 = t106;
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
    *(uint8_t*)0x7fff001fee7f = t107;
    *(uint8_t*)0x7fff001fee7e = t108;
    *(uint8_t*)0x7fff001fee7d = t109;
    *(uint8_t*)0x7fff001fee7c = t110;
    *(uint8_t*)0x7fff001fee7b = t111;
    *(uint8_t*)0x7fff001fee7a = t112;
    *(uint8_t*)0x7fff001fee79 = t113;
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
    *(uint8_t*)0x7fff001fee27 = t114;
    *(uint8_t*)0x7fff001fee26 = t115;
    *(uint8_t*)0x7fff001fee25 = t116;
    *(uint8_t*)0x7fff001fee24 = t117;
    *(uint8_t*)0x7fff001fee23 = t118;
    *(uint8_t*)0x7fff001fee22 = t119;
    *(uint8_t*)0x7fff001fee21 = t120;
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
    *(uint8_t*)0x7fff001feebf = t121;
    *(uint8_t*)0x7fff001feebe = t122;
    *(uint8_t*)0x7fff001feebd = t123;
    *(uint8_t*)0x7fff001feebc = t124;
    *(uint8_t*)0x7fff001feebb = t125;
    *(uint8_t*)0x7fff001feeba = t126;
    *(uint8_t*)0x7fff001feeb9 = t127;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t128;
    *(uint8_t*)0x7fff001feec6 = t129;
    *(uint8_t*)0x7fff001feec5 = t130;
    *(uint8_t*)0x7fff001feec4 = t131;
    *(uint8_t*)0x7fff001feec3 = t132;
    *(uint8_t*)0x7fff001feec2 = t133;
    *(uint8_t*)0x7fff001feec1 = t134;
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
    *(uint8_t*)0x7fff001feee7 = t135;
    *(uint8_t*)0x7fff001feee6 = t136;
    *(uint8_t*)0x7fff001feee5 = t137;
    *(uint8_t*)0x7fff001feee4 = t138;
    *(uint8_t*)0x7fff001feee3 = t139;
    *(uint8_t*)0x7fff001feee2 = t140;
    *(uint8_t*)0x7fff001feee1 = t141;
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
    *(uint8_t*)0x7fff001feeff = t142;
    *(uint8_t*)0x7fff001feefe = t143;
    *(uint8_t*)0x7fff001feefd = t144;
    *(uint8_t*)0x7fff001feefc = t145;
    *(uint8_t*)0x7fff001feefb = t146;
    *(uint8_t*)0x7fff001feefa = t147;
    *(uint8_t*)0x7fff001feef9 = t148;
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
    *(uint8_t*)0x7fff001fef0f = t149;
    *(uint8_t*)0x7fff001fef0e = t150;
    *(uint8_t*)0x7fff001fef0d = t151;
    *(uint8_t*)0x7fff001fef0c = t152;
    *(uint8_t*)0x7fff001fef0b = t153;
    *(uint8_t*)0x7fff001fef0a = t154;
    *(uint8_t*)0x7fff001fef09 = t155;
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
    *(uint8_t*)0x7fff001fef37 = t156;
    *(uint8_t*)0x7fff001fef36 = t157;
    *(uint8_t*)0x7fff001fef35 = t158;
    *(uint8_t*)0x7fff001fef34 = t159;
    *(uint8_t*)0x7fff001fef33 = t160;
    *(uint8_t*)0x7fff001fef32 = t161;
    *(uint8_t*)0x7fff001fef31 = t162;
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
    *(uint8_t*)0x7fff001fef67 = t163;
    *(uint8_t*)0x7fff001fef66 = t164;
    *(uint8_t*)0x7fff001fef65 = t165;
    *(uint8_t*)0x7fff001fef64 = t166;
    *(uint8_t*)0x7fff001fef63 = t167;
    *(uint8_t*)0x7fff001fef62 = t168;
    *(uint8_t*)0x7fff001fef61 = t169;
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
    *(uint8_t*)0x7fff001fef7f = t170;
    *(uint8_t*)0x7fff001fef7e = t171;
    *(uint8_t*)0x7fff001fef7d = t172;
    *(uint8_t*)0x7fff001fef7c = t173;
    *(uint8_t*)0x7fff001fef7b = t174;
    *(uint8_t*)0x7fff001fef7a = t175;
    *(uint8_t*)0x7fff001fef79 = t176;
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
    *(uint8_t*)0x7fff001fefbf = t177;
    *(uint8_t*)0x7fff001fefbe = t178;
    *(uint8_t*)0x7fff001fefbd = t179;
    *(uint8_t*)0x7fff001fefbc = t180;
    *(uint8_t*)0x7fff001fefbb = t181;
    *(uint8_t*)0x7fff001fefba = t182;
    *(uint8_t*)0x7fff001fefb9 = t183;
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

    // 0x1803e85cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808dc90e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808dc91c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1808dc92e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1808dc940: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1808dc955: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1806c5bc6: push rbp
    *(uint8_t*)0x7fff001fee37 = t177;
    *(uint8_t*)0x7fff001fee36 = t178;
    *(uint8_t*)0x7fff001fee35 = t179;
    *(uint8_t*)0x7fff001fee34 = t180;
    *(uint8_t*)0x7fff001fee33 = t181;
    *(uint8_t*)0x7fff001fee32 = t182;
    *(uint8_t*)0x7fff001fee31 = t183;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806c5bf2: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x29;
    *(uint8_t*)0x7fff001fee1e = 0x7a;
    *(uint8_t*)0x7fff001fee1d = 0x87;
    *(uint8_t*)0x7fff001fee1c = 0x96;
    *(uint8_t*)0x7fff001fee1b = 0xe5;
    *(uint8_t*)0x7fff001fee1a = 0xfa;
    *(uint8_t*)0x7fff001fee19 = 0xd4;
    *(uint64_t*)0x7fff001fee18 = v2837;

    // 0x1806c5c0f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf2c5ae515cb0c351;

    // 0x1806c5c15: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2876;

    // 0x1806c5c25: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf2c5ae515cb0c352;

    // 0x1806c5c35: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t184;
    *(uint8_t*)0x7fff001fed4e = t185;
    *(uint8_t*)0x7fff001fed4d = t186;
    *(uint8_t*)0x7fff001fed4c = t187;
    *(uint8_t*)0x7fff001fed4b = t188;
    *(uint8_t*)0x7fff001fed4a = t189;
    *(uint8_t*)0x7fff001fed49 = t190;
    *(uint64_t*)0x7fff001fed48 = v2835;

    // 0x1806c5c79: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1806c5c87: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x77;
    *(uint8_t*)0x7fff001fed7e = 0xd5;
    *(uint8_t*)0x7fff001fed7d = 0x34;
    *(uint8_t*)0x7fff001fed7c = 0xae;
    *(uint8_t*)0x7fff001fed7b = 0x24;
    *(uint8_t*)0x7fff001fed7a = 0x97;
    *(uint8_t*)0x7fff001fed79 = 0xcc;
    *(uint64_t*)0x7fff001fed78 = v3027;

    // 0x1806c5c93: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t191;
    *(uint8_t*)0x7fff001fedc6 = t192;
    *(uint8_t*)0x7fff001fedc5 = t193;
    *(uint8_t*)0x7fff001fedc4 = t194;
    *(uint8_t*)0x7fff001fedc3 = t195;
    *(uint8_t*)0x7fff001fedc2 = t196;
    *(uint8_t*)0x7fff001fedc1 = t197;
    *(uint64_t*)0x7fff001fedc0 = v3040;

    // 0x1806c5c9c: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t198;
    *(uint8_t*)0x7fff001fedae = t199;
    *(uint8_t*)0x7fff001fedad = t200;
    *(uint8_t*)0x7fff001fedac = t201;
    *(uint8_t*)0x7fff001fedab = t202;
    *(uint8_t*)0x7fff001fedaa = t203;
    *(uint8_t*)0x7fff001feda9 = t204;
    *(uint64_t*)0x7fff001feda8 = v3053;

    // 0x1806c5ca8: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v3066;

    // 0x1806c5cb4: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t205;
    *(uint8_t*)0x7fff001feda6 = t206;
    *(uint8_t*)0x7fff001feda5 = t207;
    *(uint8_t*)0x7fff001feda4 = t208;
    *(uint8_t*)0x7fff001feda3 = t209;
    *(uint8_t*)0x7fff001feda2 = t210;
    *(uint8_t*)0x7fff001feda1 = t211;
    *(uint64_t*)0x7fff001feda0 = v3079;

    // 0x1806c5cc3: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = t212;
    *(uint8_t*)0x7fff001fecc6 = t213;
    *(uint8_t*)0x7fff001fecc5 = t214;
    *(uint8_t*)0x7fff001fecc4 = t215;
    *(uint8_t*)0x7fff001fecc3 = t216;
    *(uint8_t*)0x7fff001fecc2 = t217;
    *(uint8_t*)0x7fff001fecc1 = t218;
    *(uint64_t*)0x7fff001fecc0 = v3092;

    // 0x1806c5cd2: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t219;
    *(uint8_t*)0x7fff001fecbe = t220;
    *(uint8_t*)0x7fff001fecbd = t221;
    *(uint8_t*)0x7fff001fecbc = t222;
    *(uint8_t*)0x7fff001fecbb = t223;
    *(uint8_t*)0x7fff001fecba = t224;
    *(uint8_t*)0x7fff001fecb9 = t225;
    *(uint64_t*)0x7fff001fecb8 = v3105;

    // 0x1806c5ce1: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3118;

    // 0x1806c5cf0: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x1f;
    *(uint8_t*)0x7fff001fede6 = 0x27;
    *(uint8_t*)0x7fff001fede5 = 0x76;
    *(uint8_t*)0x7fff001fede4 = 0xd0;
    *(uint8_t*)0x7fff001fede3 = 0xe;
    *(uint8_t*)0x7fff001fede2 = 0xd8;
    *(uint8_t*)0x7fff001fede1 = 0xcf;
    *(uint64_t*)0x7fff001fede0 = v3131;

    // 0x1806c5cfc: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3144;

    // 0x1806c5d08: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3157;

    // 0x1806c5d11: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3170;

    // 0x1806c5d3a: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c5d66: mov qword ptr [r11 + r8], rdx
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v3185;

    // 0x1806c5d74: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c5d80: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1806c5d91: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c5dc7: movups xmmword ptr [r11 + r8], xmm0
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint8_t*)0x20 = 0x0;
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint128_t*)0x18 = 0x0;

    // 0x1806c5dcc: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2973;

    // 0x1806c5ddf: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x28;

    // 0x1806c5df6: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c5e36: mov qword ptr [r11 + r8], r15
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint64_t*)0x28 = v3543;

    // 0x1806c5e46: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x30;

    // 0x1806c5e59: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c5e92: mov qword ptr [rsi + r8], rdi
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint64_t*)0x30 = v3676;

    // 0x1806c5eeb: cmp esi, edi
    *(bytes<0>*)<sym> = 0x20;

    // 0x1806c5f02: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c5f89: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x56;
    *(uint8_t*)0x7fff001fecf6 = 0xff;
    *(uint8_t*)0x7fff001fecf5 = 0x4c;
    *(uint8_t*)0x7fff001fecf4 = 0x18;
    *(uint8_t*)0x7fff001fecf3 = 0x8c;
    *(uint8_t*)0x7fff001fecf2 = 0x4c;
    *(uint8_t*)0x7fff001fecf1 = 0xdf;
    *(uint64_t*)0x7fff001fecf0 = v4015;

    // 0x1806c5f96: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4033;

    // 0x1806c5fd9: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xd7;
    *(uint8_t*)0x7fff001fecfe = 0x8c;
    *(uint8_t*)0x7fff001fecfd = 0xe8;
    *(uint8_t*)0x7fff001fecfc = 0x42;
    *(uint8_t*)0x7fff001fecfb = 0xc2;
    *(uint8_t*)0x7fff001fecfa = 0x6e;
    *(uint8_t*)0x7fff001fecf9 = 0xb5;
    *(uint64_t*)0x7fff001fecf8 = v4108;

    // 0x1806c6026: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x64;
    *(uint8_t*)0x7fff001fed06 = 0xbe;
    *(uint8_t*)0x7fff001fed05 = 0x88;
    *(uint8_t*)0x7fff001fed04 = 0xba;
    *(uint8_t*)0x7fff001fed03 = 0x39;
    *(uint8_t*)0x7fff001fed02 = 0x24;
    *(uint8_t*)0x7fff001fed01 = 0xd0;
    *(uint64_t*)0x7fff001fed00 = v4199;

    // 0x1806c6035: mov dword ptr [rbp - 0xc4], ecx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1806c6042: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4170;

    // 0x1806c605a: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4266;

    // 0x1806c6064: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4279;

    // 0x1806c6068: cmp edx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c606e: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4305;

    // 0x1806c6077: mov dword ptr [rbp - 0xbc], esi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x1806c60af: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1806c60ef: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4483;

    // 0x1806c60f9: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v4496;

    // 0x1806c6117: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4520;

    // 0x1806c6122: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3997;

    // 0x1806c612c: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4550;

    // 0x1806c6155: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4586;

    // 0x1806c6168: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x13d408a6336a19b2;

    // 0x1806c616f: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4625;

    // 0x1806c61ac: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x41b41aab53674695;

    // 0x1806c61b3: mov byte ptr [rbp - 9], r14b
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x1806c61f2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x85e83681d8d78370;

    // 0x1806c61f9: mov dword ptr [rbp - 0xd0], edi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1806c626a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe5a7230138b7de13;

    // 0x1806c6271: mov byte ptr [rbp - 0xa], r15b
    *(uint8_t*)0x7fff001fee26 = 0x1;

    // 0x1806c6282: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0xe;
    *(uint8_t*)0x7fff001fed22 = 0xd8;
    *(uint8_t*)0x7fff001fed21 = 0xcf;
    *(uint64_t*)0x7fff001fed20 = v4802;

    // 0x1806c62b5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6f9f6d691e2c410d;

    // 0x1806c62bc: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1806c62ff: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb9f6008a8f884688;

    // 0x1806c6306: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1806c6339: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x79;
    *(uint8_t*)0x7fff001fecce = 0xed;
    *(uint8_t*)0x7fff001feccd = 0xf2;
    *(uint8_t*)0x7fff001feccc = 0x46;
    *(uint8_t*)0x7fff001feccb = 0x16;
    *(uint8_t*)0x7fff001fecca = 0xc4;
    *(uint8_t*)0x7fff001fecc9 = 0x25;
    *(uint64_t*)0x7fff001fecc8 = v5144;

    // 0x1806c6356: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5198;

    // 0x1806c6375: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5242;

    // 0x1806c638c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xdcd8da59686002b0;

    // 0x1806c6443: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v5280;

    // 0x1806c6461: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5509;

    // 0x1806c64b0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x992ead8ac5db484e;

    // 0x1806c64eb: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0xe9;
    *(uint8_t*)0x7fff001fecde = 0xf7;
    *(uint8_t*)0x7fff001fecdd = 0xe2;
    *(uint8_t*)0x7fff001fecdc = 0x85;
    *(uint8_t*)0x7fff001fecdb = 0x57;
    *(uint8_t*)0x7fff001fecda = 0xdb;
    *(uint8_t*)0x7fff001fecd9 = 0x64;
    *(uint64_t*)0x7fff001fecd8 = v5679;

    // 0x1806c6509: mov dword ptr [rbp - 0xcc], eax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1806c6511: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5726;

    // 0x1806c6528: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x99e06f36b75fedfb;

    // 0x1806c652e: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5767;

    // 0x1806c653e: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x99e06f36b75fedfc;

    // 0x1806c654b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5801;

    // 0x1806c65c6: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x1;
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x1806c65cc: mov dword ptr [rbp - 0xc0], ebx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1806c65d4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5961;

    // 0x1806c65e9: cmp rax, rcx
    *(bytes<0>*)<sym> = t226;

    // 0x1806c65f0: mov byte ptr [rbp - 6], r12b
    *(uint8_t*)0x7fff001fee2a = t227;
    *(uint8_t*)0x7fff001fee2a = t227;

    // 0x1806c662d: cmp r9, rax
    *(bytes<0>*)<sym> = t228;

    // 0x1806c6634: mov byte ptr [rbp - 7], r14b
    *(uint8_t*)0x7fff001fee29 = t229;
    *(uint8_t*)0x7fff001fee29 = t229;

    // 0x1806c6671: cmp r9, rax
    *(bytes<0>*)<sym> = t230;

    // 0x1806c6678: mov byte ptr [rbp - 5], r9b
    *(uint8_t*)0x7fff001fee2b = t231;
    *(uint8_t*)0x7fff001fee2b = t231;

    // 0x1806c66a8: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t232;
    *(uint8_t*)0x7fff001fece6 = t233;
    *(uint8_t*)0x7fff001fece5 = t234;
    *(uint8_t*)0x7fff001fece4 = t235;
    *(uint8_t*)0x7fff001fece3 = t236;
    *(uint8_t*)0x7fff001fece2 = t237;
    *(uint8_t*)0x7fff001fece1 = t238;
    *(uint64_t*)0x7fff001fece0 = v6203;

    // 0x1806c66fb: movzx ecx, r14b
    *(bytes<0>*)<sym> = t239;
    *(bytes<0>*)<sym> = t240;

    // 0x1806c66ff: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = t241;
    *(uint8_t*)0x7fff001fedb2 = t242;
    *(uint8_t*)0x7fff001fedb1 = t243;
    *(uint32_t*)0x7fff001fedb0 = v6330;

    // 0x1806c670b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0xff;
    *(uint8_t*)0x7fff001fedfe = 0xd3;
    *(uint8_t*)0x7fff001fedfd = 0xa;
    *(uint8_t*)0x7fff001fedfc = 0x76;
    *(uint8_t*)0x7fff001fedfb = 0x4;
    *(uint8_t*)0x7fff001fedfa = 0xb3;
    *(uint8_t*)0x7fff001fedf9 = 0x4c;
    *(uint64_t*)0x7fff001fedf8 = v6351;

    // 0x1806c6732: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6340;

    // 0x1806c673a: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6410;

    // 0x1806c6761: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t244;
    *(uint8_t*)0x7fff001fedee = t245;
    *(uint8_t*)0x7fff001feded = t246;
    *(uint8_t*)0x7fff001fedec = t247;
    *(uint8_t*)0x7fff001fedeb = t248;
    *(uint8_t*)0x7fff001fedea = t249;
    *(uint8_t*)0x7fff001fede9 = t250;
    *(uint64_t*)0x7fff001fede8 = v6469;

    // 0x1806c67c0: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t251;
    *(uint8_t*)0x7fff001fedf6 = t252;
    *(uint8_t*)0x7fff001fedf5 = t253;
    *(uint8_t*)0x7fff001fedf4 = t254;
    *(uint8_t*)0x7fff001fedf3 = t255;
    *(uint8_t*)0x7fff001fedf2 = t256;
    *(uint8_t*)0x7fff001fedf1 = t257;
    *(uint64_t*)0x7fff001fedf0 = v6607;

    // 0x1806c67e4: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1806c67ed: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1806c67ff: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c6813: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6748;

    // 0x1806c6836: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c6850: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c6861: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c686a: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c687a: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c688d: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c689a: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806c68e8: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = 0xff;
    *(uint8_t*)0x7fff001fee46 = 0xd3;
    *(uint8_t*)0x7fff001fee45 = 0xa;
    *(uint8_t*)0x7fff001fee44 = 0x76;
    *(uint8_t*)0x7fff001fee43 = 0x4;
    *(uint8_t*)0x7fff001fee42 = 0xb3;
    *(uint8_t*)0x7fff001fee41 = 0x4c;
    *(uint64_t*)0x7fff001fee40 = v7094;

    // 0x1806c68f0: mov qword ptr [r13 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t258;
    *(uint8_t*)0x7fff001fee7e = t259;
    *(uint8_t*)0x7fff001fee7d = t260;
    *(uint8_t*)0x7fff001fee7c = t261;
    *(uint8_t*)0x7fff001fee7b = t262;
    *(uint8_t*)0x7fff001fee7a = t263;
    *(uint8_t*)0x7fff001fee79 = t264;
    *(uint64_t*)0x7fff001fee78 = v7107;

    // 0x1806c68f8: mov qword ptr [r13 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t265;
    *(uint8_t*)0x7fff001feebe = t266;
    *(uint8_t*)0x7fff001feebd = t267;
    *(uint8_t*)0x7fff001feebc = t268;
    *(uint8_t*)0x7fff001feebb = t269;
    *(uint8_t*)0x7fff001feeba = t270;
    *(uint8_t*)0x7fff001feeb9 = t271;
    *(uint64_t*)0x7fff001feeb8 = v7120;

    // 0x1806c6928: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7182;

    // 0x1806c69a3: mov qword ptr [r13 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t272;
    *(uint8_t*)0x7fff001feec6 = t273;
    *(uint8_t*)0x7fff001feec5 = t274;
    *(uint8_t*)0x7fff001feec4 = t275;
    *(uint8_t*)0x7fff001feec3 = t276;
    *(uint8_t*)0x7fff001feec2 = t277;
    *(uint8_t*)0x7fff001feec1 = t278;
    *(uint64_t*)0x7fff001feec0 = v7345;

    // 0x1806c69d2: mov qword ptr [r13 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v7398;

    // 0x1806c6a20: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7474;

    // 0x1806c6a46: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7507;

    // 0x1806c6a4d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7522;

    // 0x1806c6a68: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7553;

    // 0x1806c6a99: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7652;

    // 0x1806c6ab1: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x77;
    *(uint8_t*)0x7fff001fedce = 0xd5;
    *(uint8_t*)0x7fff001fedcd = 0x34;
    *(uint8_t*)0x7fff001fedcc = 0xaf;
    *(uint8_t*)0x7fff001fedcb = 0xa4;
    *(uint8_t*)0x7fff001fedca = 0x97;
    *(uint8_t*)0x7fff001fedc9 = 0x82;
    *(uint64_t*)0x7fff001fedc8 = v7675;

    // 0x1806c6b2b: mov eax, edx
    *(bytes<0>*)<sym> = t279;

    // 0x1806c6b32: mov ebx, eax
    *(bytes<0>*)<sym> = t280;

    // 0x1806c6b4d: mov dword ptr [rbp - 0x1c], eax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x1806c6b6c: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1806c6b8e: mov eax, esi
    *(bytes<0>*)<sym> = t281;

    // 0x1806c6bb2: add r10d, eax
    *(bytes<0>*)<sym> = t282;

    // 0x1806c6c16: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8142;

    // 0x1806c6c20: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8168;

    // 0x1806c6c30: mov edi, eax
    *(bytes<0>*)<sym> = t283;

    // 0x1806c6c46: movzx r12d, dil
    *(bytes<0>*)<sym> = t284;
    *(bytes<0>*)<sym> = t285;

    // 0x1806c6cbc: mov eax, r15d
    *(bytes<0>*)<sym> = t286;

    // 0x1806c6cc6: mov edi, eax
    *(bytes<0>*)<sym> = t287;

    // 0x1806c6ce2: mov r15d, r13d
    *(bytes<0>*)<sym> = t288;

    // 0x1806c6cfc: mov byte ptr [r9 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = 0x0;

    // 0x1806c6d03: mov dword ptr [r9 + 0x199], edx
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x80;
    *(uint8_t*)0x7fff001fefda = 0x40;
    *(uint8_t*)0x7fff001fefd9 = 0xb3;
    *(uint32_t*)0x7fff001fefd9 = 0x18040b3;

    // 0x1806c6d0e: mov word ptr [r9 + 0x19d], dx
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint16_t*)0x7fff001fefdd = 0x0;

    // 0x1806c6d6c: mov edx, edi
    *(bytes<0>*)<sym> = t289;

    // 0x1806c6d80: mov eax, edx
    *(bytes<0>*)<sym> = t290;

    // 0x1806c6dfd: mov byte ptr [r9 + 0x1a7], cl
    *(uint8_t*)0x7fff001fefe7 = 0x0;

    // 0x1806c6e04: mov dword ptr [r9 + 0x1a1], eax
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x3a;
    *(uint8_t*)0x7fff001fefe1 = 0x89;
    *(uint32_t*)0x7fff001fefe1 = 0x1803a89;

    // 0x1806c6e0f: mov word ptr [r9 + 0x1a5], ax
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint16_t*)0x7fff001fefe5 = 0x0;

    // 0x1806c6e8b: mov qword ptr [r9 + 0x1a9], rsi
    *(uint8_t*)0x7fff001fefef = 0x24;
    *(uint8_t*)0x7fff001fefee = 0x74;
    *(uint8_t*)0x7fff001fefed = 0xe9;
    *(uint8_t*)0x7fff001fefec = 0x93;
    *(uint8_t*)0x7fff001fefeb = 0x3;
    *(uint8_t*)0x7fff001fefea = 0x3a;
    *(uint64_t*)0x7fff001fefe9 = v9010;

    // 0x1806c6e9c: mov byte ptr [r9 + 0x1b7], 0
    *(uint8_t*)0x7fff001feff7 = 0x0;

    // 0x1806c6ea4: mov word ptr [r9 + 0x1b5], 0
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint16_t*)0x7fff001feff5 = 0x0;

    // 0x1806c6eae: mov dword ptr [r9 + 0x1b1], 0
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint32_t*)0x7fff001feff1 = 0x0;

    // 0x1806c6eb9: mov qword ptr [r9 + 0x1b8], rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xc3;
    *(uint64_t*)0x7fff001feff8 = v9049;
```
