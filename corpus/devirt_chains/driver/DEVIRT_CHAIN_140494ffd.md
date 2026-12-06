# Devirtualized pseudocode — chain driver_140494ffd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140494ffd` |
| seed | `0x436b47f74858c15` |
| insns_emulated | `4000` |
| expected_insns | `1023` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x96b69f7e6db061da` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 993 |
| raw mem_writes | 7049 |
| stmts after lifting | 2358 |
| constant-only writes before fold | 1630 |
| constant-only writes after fold  | 1630 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 889 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.16 |

## Final register state (meta.final_regs)

```
   rax = 0x96b69f7e6db04b52
   rcx = 0x9597710986c3fdef
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x96b69f7e6db061dc
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3109)
    t2 = (v3212 + v4139)
    t3 = (v6397 & v6393)
    t4 = (v6399 + v6399)
    t5 = (v6393 + v6395)
    t6 = (v6414 - v6406)
    t7 = (v6434 & v6432)
    t8 = (v6422 & v6432)
    t9 = (v6450 >> 0x27)
   t10 = (v6395 >> 0x26)
   t11 = zext<?>(v6466)
   t12 = (v6424 & v6432)
   t13 = concat(0x0, (((~(v6492) & ~(v6496)) == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v6500)
   t15 = zext<?>(v6516)
   t16 = zext<?>(v6525)
   t17 = zext<?>(v6534)
   t18 = (v6535 << 0x27)
   t19 = (v6543 | v6476)
   t20 = (v6557 * v6559)
   t21 = (v6559 - v6550)
   t22 = (v6587 - v6579)
   t23 = (v6561 - v6579)
   t24 = (v6627 - v6579)
   t25 = (v7104 - v7070)
   t26 = (v7216 - v7218)
   t27 = (v7255 + v7218)
   t28 = (v7444 * v7446)
   t29 = (v7452 + v7446)
   t30 = (v7448 + v7452)
   t31 = (v7746 + v3110)
   t32 = (v8332 * v8330)
   t33 = (v8338 >> 0x20)
   t34 = (v8347 >> 0x3c)
   t35 = (v8340 >> (zext<64>(extract<7:0>(v8349)) & 0x3f))
   t36 = (v8356 ^ v8334)
   t37 = (v8363 * v8330)
   t38 = (v8370 ^ v8326)
   t39 = (v8394 * v8374)
   t40 = (v8400 ^ v8326)
   t41 = (v8402 ^ v8396)
   t42 = (v8374 * v8328)
   t43 = (v8420 - v8416)
   t44 = extract<63:56>(v2048)
   t45 = extract<55:48>(v2048)
   t46 = extract<47:40>(v2048)
   t47 = extract<39:32>(v2048)
   t48 = extract<31:24>(v2048)
   t49 = extract<23:16>(v2048)
   t50 = extract<15:8>(v2048)
   t51 = extract<63:56>(v2050)
   t52 = extract<55:48>(v2050)
   t53 = extract<47:40>(v2050)
   t54 = extract<39:32>(v2050)
   t55 = extract<31:24>(v2050)
   t56 = extract<23:16>(v2050)
   t57 = extract<15:8>(v2050)
   t58 = extract<63:56>(v2054)
   t59 = extract<55:48>(v2054)
   t60 = extract<47:40>(v2054)
   t61 = extract<39:32>(v2054)
   t62 = extract<31:24>(v2054)
   t63 = extract<23:16>(v2054)
   t64 = extract<15:8>(v2054)
   t65 = extract<63:56>(v2058)
   t66 = extract<55:48>(v2058)
   t67 = extract<47:40>(v2058)
   t68 = extract<39:32>(v2058)
   t69 = extract<31:24>(v2058)
   t70 = extract<23:16>(v2058)
   t71 = extract<15:8>(v2058)
   t72 = extract<63:56>(v2056)
   t73 = extract<55:48>(v2056)
   t74 = extract<47:40>(v2056)
   t75 = extract<39:32>(v2056)
   t76 = extract<31:24>(v2056)
   t77 = extract<23:16>(v2056)
   t78 = extract<15:8>(v2056)
   t79 = extract<63:56>(v2051)
   t80 = extract<55:48>(v2051)
   t81 = extract<47:40>(v2051)
   t82 = extract<39:32>(v2051)
   t83 = extract<31:24>(v2051)
   t84 = extract<23:16>(v2051)
   t85 = extract<15:8>(v2051)
   t86 = extract<63:56>(v2053)
   t87 = extract<55:48>(v2053)
   t88 = extract<47:40>(v2053)
   t89 = extract<39:32>(v2053)
   t90 = extract<31:24>(v2053)
   t91 = extract<23:16>(v2053)
   t92 = extract<15:8>(v2053)
   t93 = extract<63:56>(v2055)
   t94 = extract<55:48>(v2055)
   t95 = extract<47:40>(v2055)
   t96 = extract<39:32>(v2055)
   t97 = extract<31:24>(v2055)
   t98 = extract<23:16>(v2055)
   t99 = extract<15:8>(v2055)
  t100 = extract<63:56>(v2057)
  t101 = extract<55:48>(v2057)
  t102 = extract<47:40>(v2057)
  t103 = extract<39:32>(v2057)
  t104 = extract<31:24>(v2057)
  t105 = extract<23:16>(v2057)
  t106 = extract<15:8>(v2057)
  t107 = extract<63:56>(v2403)
  t108 = extract<55:48>(v2403)
  t109 = extract<47:40>(v2403)
  t110 = extract<39:32>(v2403)
  t111 = extract<31:24>(v2403)
  t112 = extract<23:16>(v2403)
  t113 = extract<15:8>(v2403)
  t114 = extract<63:56>(v2059)
  t115 = extract<55:48>(v2059)
  t116 = extract<47:40>(v2059)
  t117 = extract<39:32>(v2059)
  t118 = extract<31:24>(v2059)
  t119 = extract<23:16>(v2059)
  t120 = extract<15:8>(v2059)
  t121 = extract<63:56>(v2049)
  t122 = extract<55:48>(v2049)
  t123 = extract<47:40>(v2049)
  t124 = extract<39:32>(v2049)
  t125 = extract<31:24>(v2049)
  t126 = extract<23:16>(v2049)
  t127 = extract<15:8>(v2049)
  t128 = extract<63:56>(v3070)
  t129 = extract<55:48>(v3070)
  t130 = extract<47:40>(v3070)
  t131 = extract<39:32>(v3070)
  t132 = extract<31:24>(v3070)
  t133 = extract<23:16>(v3070)
  t134 = extract<15:8>(v3070)
  t135 = extract<63:56>(v3083)
  t136 = extract<55:48>(v3083)
  t137 = extract<47:40>(v3083)
  t138 = extract<39:32>(v3083)
  t139 = extract<31:24>(v3083)
  t140 = extract<23:16>(v3083)
  t141 = extract<15:8>(v3083)
  t142 = extract<31:0>(v2054)
  t143 = extract<63:56>(v3110)
  t144 = extract<55:48>(v3110)
  t145 = extract<47:40>(v3110)
  t146 = extract<39:32>(v3110)
  t147 = extract<63:56>(v3123)
  t148 = extract<55:48>(v3123)
  t149 = extract<47:40>(v3123)
  t150 = extract<39:32>(v3123)
  t151 = extract<31:24>(v3123)
  t152 = extract<23:16>(v3123)
  t153 = extract<15:8>(v3123)
  t154 = extract<63:56>(v3149)
  t155 = extract<55:48>(v3149)
  t156 = extract<47:40>(v3149)
  t157 = extract<39:32>(v3149)
  t158 = extract<31:24>(v3149)
  t159 = extract<23:16>(v3149)
  t160 = extract<15:8>(v3149)
  t161 = extract<63:56>(v3162)
  t162 = extract<55:48>(v3162)
  t163 = extract<47:40>(v3162)
  t164 = extract<39:32>(v3162)
  t165 = extract<31:24>(v3162)
  t166 = extract<23:16>(v3162)
  t167 = extract<15:8>(v3162)
  t168 = extract<63:56>(v4158)
  t169 = extract<55:48>(v4158)
  t170 = extract<47:40>(v4158)
  t171 = extract<39:32>(v4158)
  t172 = extract<31:24>(v4158)
  t173 = extract<23:16>(v4158)
  t174 = extract<15:8>(v4158)
  t175 = (extract<31:0>(v6459) & 0xe5548c)
  t176 = (v6476 - v6443)
  t177 = (extract<31:0>(v6498) | v6466)
  t178 = (v6443 - v6436)
  t179 = (extract<31:0>(v6452) + zext<?>(v6510))
  t180 = (v6516 - v6500)
  t181 = (v6525 + 0x72aa46)
  t182 = extract<63:56>(v6783)
  t183 = extract<55:48>(v6783)
  t184 = extract<47:40>(v6783)
  t185 = extract<39:32>(v6783)
  t186 = extract<31:24>(v6783)
  t187 = extract<23:16>(v6783)
  t188 = extract<15:8>(v6783)
  t189 = extract<63:56>(v7259)
  t190 = extract<55:48>(v7259)
  t191 = extract<47:40>(v7259)
  t192 = extract<39:32>(v7259)
  t193 = extract<31:24>(v7259)
  t194 = extract<23:16>(v7259)
  t195 = extract<15:8>(v7259)
  t196 = extract<63:56>(v8202)
  t197 = extract<55:48>(v8202)
  t198 = extract<47:40>(v8202)
  t199 = extract<39:32>(v8202)
  t200 = extract<31:24>(v8202)
  t201 = extract<23:16>(v8202)
  t202 = extract<15:8>(v8202)
  t203 = extract<63:56>(v8210)
  t204 = extract<55:48>(v8210)
  t205 = extract<47:40>(v8210)
  t206 = extract<39:32>(v8210)
  t207 = extract<31:24>(v8210)
  t208 = extract<23:16>(v8210)
  t209 = extract<15:8>(v8210)
  t210 = extract<63:56>(v8240)
  t211 = extract<55:48>(v8240)
  t212 = extract<47:40>(v8240)
  t213 = extract<39:32>(v8240)
  t214 = extract<31:24>(v8240)
  t215 = extract<23:16>(v8240)
  t216 = extract<15:8>(v8240)
  t217 = extract<7:0>(v8422)
  t218 = (0x2 * extract<7:0>(v8422))
  t219 = (0x3 * extract<7:0>(v8422))
  t220 = (0x4 * extract<7:0>(v8422))
  t221 = (0x5 * extract<7:0>(v8422))
  t222 = (0x6 * extract<7:0>(v8422))
  t223 = (0x7 * extract<7:0>(v8422))
  t224 = (0x8 * extract<7:0>(v8422))
  t225 = (0x9 * extract<7:0>(v8422))
  t226 = (0xa * extract<7:0>(v8422))
  t227 = (0xb * extract<7:0>(v8422))
  t228 = (0xc * extract<7:0>(v8422))
  t229 = (0xd * extract<7:0>(v8422))
  t230 = (0xe * extract<7:0>(v8422))
  t231 = (0xf * extract<7:0>(v8422))
  t232 = (0x10 * extract<7:0>(v8422))
  t233 = (0x11 * extract<7:0>(v8422))
  t234 = (0x12 * extract<7:0>(v8422))
  t235 = (0x13 * extract<7:0>(v8422))
  t236 = (0x14 * extract<7:0>(v8422))
  t237 = (0x15 * extract<7:0>(v8422))
  t238 = (0x16 * extract<7:0>(v8422))
  t239 = (0x17 * extract<7:0>(v8422))
  t240 = (0x18 * extract<7:0>(v8422))
  t241 = (0x19 * extract<7:0>(v8422))
  t242 = (0x1a * extract<7:0>(v8422))
  t243 = (0x1b * extract<7:0>(v8422))
  t244 = (0x1c * extract<7:0>(v8422))
  t245 = (0x1d * extract<7:0>(v8422))
  t246 = (0x1e * extract<7:0>(v8422))
  t247 = (0x1f * extract<7:0>(v8422))
  t248 = (0x20 * extract<7:0>(v8422))
  t249 = (0x21 * extract<7:0>(v8422))
  t250 = (0x22 * extract<7:0>(v8422))
  t251 = (0x23 * extract<7:0>(v8422))
  t252 = (0x24 * extract<7:0>(v8422))
  t253 = (0x25 * extract<7:0>(v8422))
  t254 = (0x26 * extract<7:0>(v8422))
  t255 = (0x27 * extract<7:0>(v8422))
  t256 = (0x28 * extract<7:0>(v8422))
  t257 = (0x29 * extract<7:0>(v8422))
  t258 = (0x2a * extract<7:0>(v8422))
  t259 = (0x2b * extract<7:0>(v8422))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141363690: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142c03440: mov rbp, rsp
    rbp = v2770;

    // 0x142c0344a: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142c03452: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142c0346c: mov r13, rsi
    r13 = v2792;

    // 0x142c03472: mov r9, r12
    r9 = v2673;

    // 0x142c03475: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x142c034b0: mov rdi, rdx
    rdi = v2880;

    // 0x142c034ea: mov rbx, rcx
    rbx = v2948;

    // 0x142c034f0: mov rdi, rbx
    rdi = v2952;

    // 0x142c034f3: sub rdi, rax
    rdi = v2960;

    // 0x142c034fa: imul rdi, r10
    rdi = v2962;

    // 0x142c03533: add rax, r8
    rax = v2816;

    // 0x142c03544: mov rdx, qword ptr [r9]
    rdx = v2710;

    // 0x142c0354e: mov rdx, qword ptr [r9 + 8]
    rdx = v2048;

    // 0x142c03556: mov rdx, qword ptr [r9 + 0x30]
    rdx = v2050;

    // 0x142c03569: mov edx, dword ptr [r9 + 0x50]
    rdx = t1;

    // 0x142c03574: mov rdx, qword ptr [r9 + 0x88]
    rdx = v2058;

    // 0x142c03582: mov rdx, qword ptr [r9 + 0xc0]
    rdx = v2390;

    // 0x142c03590: mov rdx, qword ptr [r9 + 0xe8]
    rdx = v2051;

    // 0x142c0359e: mov rdx, qword ptr [r9 + 0x158]
    rdx = v2059;

    // 0x142c035cf: mov r9, qword ptr [r9 + 0x170]
    r9 = v2049;

    // 0x142c03609: mov rdi, rcx
    rdi = v2948;

    // 0x142c0360f: mov rdx, rdi
    rdx = v3275;

    // 0x142c03615: sub rdx, r14
    rdx = v3285;

    // 0x142c03628: add rax, r14
    rax = v3311;

    // 0x142c0362b: imul r15, r10
    r15 = v3303;

    // 0x142c0366f: mov rdx, rdi
    rdx = v3275;

    // 0x142c03675: sub rdx, r14
    rdx = v3402;

    // 0x142c03688: add rax, r14
    rax = v3428;

    // 0x142c0368b: imul r15, r10
    r15 = v3420;

    // 0x142c036cf: mov rdx, rdi
    rdx = v3275;

    // 0x142c036d5: sub rdx, r14
    rdx = v3519;

    // 0x142c036e8: add rax, r14
    rax = v3545;

    // 0x142c036eb: imul r15, r10
    r15 = v3537;

    // 0x142c0371e: mov r15, r11
    r15 = v2809;

    // 0x142c03725: sub rbx, rdx
    rbx = v2952;

    // 0x142c03728: add rdx, r8
    rdx = v2816;

    // 0x142c0372b: imul rbx, r10
    rbx = v3627;

    // 0x142c03789: mov rdx, rdi
    rdx = v3275;

    // 0x142c0378f: sub rdx, r11
    rdx = v3741;

    // 0x142c037a2: add rax, r11
    rax = v3767;

    // 0x142c037a5: imul rbx, r10
    rbx = v3759;

    // 0x142c037e9: mov rdx, rdi
    rdx = v3275;

    // 0x142c037ef: sub rdx, r11
    rdx = v3858;

    // 0x142c03802: add rax, r11
    rax = v3884;

    // 0x142c03805: imul rbx, r10
    rbx = v3876;

    // 0x142c03849: mov rax, rdi
    rax = v3275;

    // 0x142c0384f: sub rax, rdx
    rax = v3975;

    // 0x142c0385f: add rdx, rsi
    rdx = v2792;

    // 0x142c03865: imul rbx, r10
    rbx = v3993;

    // 0x142c038a2: sub rax, r8
    rax = v4089;

    // 0x142c038a5: imul rax, r10
    rax = v4097;

    // 0x142c038d4: add r9, rdx
    r9 = t2;

    // 0x142c03913: sub rdx, r8
    rdx = v4219;

    // 0x142c03929: add rbx, r8
    rbx = v4253;

    // 0x142c03933: add rbx, r10
    rbx = v4269;

    // 0x142c03943: mov rax, rsi
    rax = v2792;

    // 0x142c03946: mov r13, qword ptr [rbp - 0x90]
    r13 = v3136;

    // 0x142c0398b: add r8, r10
    r8 = v4366;

    // 0x142c0399c: mov rdx, rsi
    rdx = v2792;

    // 0x142c03a4a: add rbx, r10
    rbx = v4552;

    // 0x142c03a4d: mov r10, qword ptr [rbp - 0x18]
    r10 = v2912;

    // 0x142c03a55: add rbx, r8
    rbx = v4535;

    // 0x142c03a7d: sub rdi, rdx
    rdi = v4628;

    // 0x142c03a97: add rbx, rdx
    rbx = v4665;

    // 0x142c03aa2: add rbx, r8
    rbx = v4673;

    // 0x142c03aac: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3649;

    // 0x142c03aea: add r8, rdi
    r8 = v4770;

    // 0x142c03af1: mov r15, r10
    r15 = v4583;

    // 0x142c03af7: add rdx, r8
    rdx = v4796;

    // 0x142c03b1b: add rcx, rax
    rcx = v4832;

    // 0x142c03b2f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3096;

    // 0x142c03b33: mov r10, rsi
    r10 = v4865;

    // 0x142c03b3d: mov rcx, r10
    rcx = v4876;

    // 0x142c03b44: mov r8, r10
    r8 = v4876;

    // 0x142c03b58: mov r11, rsi
    r11 = v4865;

    // 0x142c03b5b: mov r13, rsi
    r13 = v4865;

    // 0x142c03b65: mov rcx, r11
    rcx = v4918;

    // 0x142c03b6c: mov rdi, r11
    rdi = v4918;

    // 0x142c03b9e: mov r8, rsi
    r8 = v4865;

    // 0x142c03ba8: mov rcx, r8
    rcx = v4997;

    // 0x142c03baf: mov r10, r8
    r10 = v4997;

    // 0x142c03bda: mov r10, rsi
    r10 = v4865;

    // 0x142c03be4: mov rcx, r10
    rcx = v5064;

    // 0x142c03beb: mov r11, r10
    r11 = v5064;

    // 0x142c03c1e: mov r8, rsi
    r8 = v4865;

    // 0x142c03c28: mov rcx, r8
    rcx = v5147;

    // 0x142c03c2f: mov r10, r8
    r10 = v5147;

    // 0x142c03c72: sub r14, rax
    r14 = v5239;

    // 0x142c03c80: add r14, rax
    r14 = v5226;

    // 0x142c03c8d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2794;

    // 0x142c03c91: mov r10, rsi
    r10 = v5276;

    // 0x142c03c94: xor r10, r8
    r10 = v5274;

    // 0x142c03c9b: mov rcx, r10
    rcx = v5287;

    // 0x142c03ca2: mov rdi, r10
    rdi = v5287;

    // 0x142c03cb6: mov rbx, rsi
    rbx = v5276;

    // 0x142c03cb9: xor rbx, rdx
    rbx = v5316;

    // 0x142c03cc0: mov rcx, rbx
    rcx = v5327;

    // 0x142c03cc7: mov rax, rbx
    rax = v5327;

    // 0x142c03cf5: sub rbx, r14
    rbx = v5398;

    // 0x142c03d0c: mov r11, qword ptr [rbp - 0x40]
    r11 = v2880;

    // 0x142c03d25: sub r12, r10
    r12 = v5460;

    // 0x142c03d5b: mov rdi, rsi
    rdi = v5276;

    // 0x142c03d5e: xor rdi, rdx
    rdi = v5530;

    // 0x142c03d65: mov rcx, rdi
    rcx = v5541;

    // 0x142c03d6c: mov r8, rdi
    r8 = v5541;

    // 0x142c03d9d: mov rdi, rsi
    rdi = v5276;

    // 0x142c03da0: xor rdi, r9
    rdi = v5604;

    // 0x142c03da7: mov rcx, rdi
    rcx = v5615;

    // 0x142c03dae: mov r8, rdi
    r8 = v5615;

    // 0x142c03ded: mov r8, rsi
    r8 = v5276;

    // 0x142c03df0: xor r8, rdx
    r8 = v5706;

    // 0x142c03df7: mov rcx, r8
    rcx = v5717;

    // 0x142c03dfe: mov rsi, r8
    rsi = v5717;

    // 0x142c03e19: mov rax, rsi
    rax = v5757;

    // 0x142c03e1c: sub rax, r14
    rax = v5775;

    // 0x142c03e1f: sub rax, rbx
    rax = v5777;

    // 0x142c03e22: sub rax, r12
    rax = v5785;

    // 0x142c03e49: sub r10, rax
    r10 = v5470;

    // 0x142c03e56: add rdi, r10
    rdi = v5856;

    // 0x142c03e63: mov rax, r13
    rax = v4909;

    // 0x142c03e6d: mov rcx, rax
    rcx = v5877;

    // 0x142c03e74: mov r8, rax
    r8 = v5877;

    // 0x142c03e88: mov r11, r13
    r11 = v4909;

    // 0x142c03e92: mov rcx, r13
    rcx = v5917;

    // 0x142c03e99: mov rdx, r13
    rdx = v5917;

    // 0x142c03ea0: shr rdx, cl
    rdx = v5932;

    // 0x142c03eb1: mov rax, qword ptr [rbp - 0x30]
    rax = v2830;

    // 0x142c03eb5: mov r10, qword ptr [rbp - 0x58]
    r10 = v4208;

    // 0x142c03eec: mov rsi, r11
    rsi = v5908;

    // 0x142c03ef6: mov rcx, rsi
    rcx = v6030;

    // 0x142c03efd: mov r8, rsi
    r8 = v6030;

    // 0x142c03f30: mov rsi, r11
    rsi = v5908;

    // 0x142c03f3a: mov rcx, rsi
    rcx = v6104;

    // 0x142c03f41: mov r8, rsi
    r8 = v6104;

    // 0x142c03f72: mov rsi, r11
    rsi = v5908;

    // 0x142c03f7c: mov rcx, rsi
    rcx = v6178;

    // 0x142c03f83: mov r8, rsi
    r8 = v6178;

    // 0x142c03f9e: mov rax, r8
    rax = v6218;

    // 0x142c03fa1: sub rax, r14
    rax = v6236;

    // 0x142c03fa4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5408;

    // 0x142c03fa8: sub rax, rdx
    rax = v6238;

    // 0x142c03fab: sub rax, r12
    rax = v6248;

    // 0x142c03fae: sub rax, r15
    rax = v6256;

    // 0x142c03fb1: sub rax, rdi
    rax = v6264;

    // 0x142c03fc1: add r14, qword ptr [rbp - 0xa0]
    r14 = v3057;

    // 0x142c03fc8: add r14, rdx
    r14 = v6290;

    // 0x142c03fcb: add r14, qword ptr [rbp - 0x10]
    r14 = v6298;

    // 0x142c03fcf: add r14, rdi
    r14 = v6306;

    // 0x142c03fe5: mov r9, r11
    r9 = v6340;

    // 0x142c03ff9: add r14, rcx
    r14 = v6366;

    // 0x142c0400a: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3123;

    // 0x142c04011: mov rax, rdi
    rax = v6395;

    // 0x142c04014: and rax, rcx
    rax = t3;

    // 0x142c04017: add rax, rax
    rax = t4;

    // 0x142c0401a: add rcx, rdi
    rcx = t5;

    // 0x142c0401d: mov rdx, rcx
    rdx = v6414;

    // 0x142c04020: sub rcx, rax
    rcx = t6;

    // 0x142c0402d: mov rsi, rdi
    rsi = v6395;

    // 0x142c04030: and rsi, r13
    rsi = t7;

    // 0x142c04033: and rdx, r13
    rdx = t8;

    // 0x142c04036: mov rax, rdi
    rax = v6395;

    // 0x142c04039: shr rax, 0x27
    rax = t9;

    // 0x142c0403d: shr rdi, 0x26
    rdi = t10;

    // 0x142c04041: and edi, 0xe5548c
    rdi = t11;

    // 0x142c04047: mov r8, rdi
    r8 = v6467;

    // 0x142c0404a: and rcx, r13
    rcx = t12;

    // 0x142c04052: seta dil
    rdi = t13;

    // 0x142c04056: or edi, r8d
    rdi = t14;

    // 0x142c0405c: adc eax, 0
    rax = t15;

    // 0x142c0405f: sub eax, edi
    rax = t16;

    // 0x142c04061: add eax, 0x72aa46
    rax = t17;

    // 0x142c04066: shl rax, 0x27
    rax = t18;

    // 0x142c0406a: or rax, rcx
    rax = t19;

    // 0x142c04077: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3070;

    // 0x142c0407b: imul rdx, rcx
    rdx = t20;

    // 0x142c0407f: sub rcx, rax
    rcx = t21;

    // 0x142c04082: mov rsi, rcx
    rsi = v6565;

    // 0x142c0408a: add rax, rsi
    rax = v6550;

    // 0x142c04097: sub r8, rax
    r8 = t22;

    // 0x142c0409a: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5249;

    // 0x142c040a2: add rsi, r8
    rsi = v6599;

    // 0x142c040a5: sub rcx, rsi
    rcx = v6565;

    // 0x142c040a8: sub rdx, rax
    rdx = t23;

    // 0x142c040ab: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3162;

    // 0x142c040b2: sub rsi, rax
    rsi = t24;

    // 0x142c040b5: lea rdi, [rax + r8]
    rdi = v6579;

    // 0x142c040b9: sub rdx, r8
    rdx = v6619;

    // 0x142c040bc: sub rsi, r8
    rsi = v6629;

    // 0x142c040bf: mov rax, rcx
    rax = v6611;

    // 0x142c040c2: mov r11, qword ptr [rbp - 0x50]
    r11 = v5385;

    // 0x142c040ca: mov r8, qword ptr [rbp - 0x70]
    r8 = v5813;

    // 0x142c040ce: or r8, qword ptr [rbp - 0x18]
    r8 = v5478;

    // 0x142c040d6: sub rdx, rax
    rdx = v6639;

    // 0x142c040dd: sub rsi, rax
    rsi = v6647;

    // 0x142c040e0: add rax, rdx
    rax = v6691;

    // 0x142c040e3: sub rsi, rdx
    rsi = v6695;

    // 0x142c040e6: add rdi, rax
    rdi = v6637;

    // 0x142c040e9: sub rcx, rax
    rcx = v6611;

    // 0x142c040ec: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5979;

    // 0x142c040f7: add rdi, rsi
    rdi = v6719;

    // 0x142c040fa: sub rcx, rsi
    rcx = v6727;

    // 0x142c04101: mov r10, qword ptr [rbp - 0x78]
    r10 = v2794;

    // 0x142c04105: mov rsi, r10
    rsi = v6761;

    // 0x142c04116: mov rax, rsi
    rax = v6765;

    // 0x142c0411c: mov r8, rax
    r8 = v6776;

    // 0x142c0411f: add rcx, rdi
    rcx = v6741;

    // 0x142c0414c: add rax, r8
    rax = v6781;

    // 0x142c0415b: mov rdi, rax
    rdi = v6844;

    // 0x142c04161: add rdi, rdi
    rdi = v6864;

    // 0x142c04164: add rsi, rax
    rsi = v6860;

    // 0x142c04167: mov r8, rsi
    r8 = v6879;

    // 0x142c0416a: sub rsi, rdi
    rsi = v6879;

    // 0x142c04173: mov rdi, rax
    rdi = v6844;

    // 0x142c0417c: mov rdx, rax
    rdx = v6844;

    // 0x142c041a5: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4844;

    // 0x142c041ac: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4696;

    // 0x142c041be: mov r14, qword ptr [rbp - 0x108]
    r14 = v2828;

    // 0x142c041c5: mov rax, qword ptr [rbp - 0x10]
    rax = v6374;

    // 0x142c041e3: mov rax, rbx
    rax = v6597;

    // 0x142c041e6: or rax, r11
    rax = v6657;

    // 0x142c041e9: or rax, qword ptr [rbp - 0x38]
    rax = v5208;

    // 0x142c041ed: mov r13, qword ptr [rbp - 0x28]
    r13 = v6665;

    // 0x142c041f1: mov rsi, r13
    rsi = v7093;

    // 0x142c041f4: or rsi, rax
    rsi = v7086;

    // 0x142c041f7: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3083;

    // 0x142c041fe: sub rdx, rdi
    rdx = t25;

    // 0x142c04201: mov rcx, rdx
    rcx = v7106;

    // 0x142c04204: mov r9, rdx
    r9 = v7106;

    // 0x142c0421c: sub rdx, rcx
    rdx = v7131;

    // 0x142c0422c: lea rdx, [rcx + rdi]
    rdx = v7070;

    // 0x142c04230: mov rdi, r9
    rdi = v7116;

    // 0x142c04233: sub rdi, rcx
    rdi = v7159;

    // 0x142c04236: mov r15, r12
    r15 = v6735;

    // 0x142c0423d: add rdx, r8
    rdx = v7157;

    // 0x142c04240: sub rdi, r8
    rdi = v7161;

    // 0x142c04243: mov r11, qword ptr [rbp - 0x20]
    r11 = v6340;

    // 0x142c0424b: add rdi, rdx
    rdi = v7175;

    // 0x142c04252: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3149;

    // 0x142c04259: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3096;

    // 0x142c0425d: sub rdx, rdi
    rdx = t26;

    // 0x142c0426e: or rcx, r11
    rcx = v7241;

    // 0x142c04271: imul rcx, rdx
    rcx = v7220;

    // 0x142c04275: add rcx, rdi
    rcx = t27;

    // 0x142c0427f: mov r8, qword ptr [rbp - 0x88]
    r8 = v3649;

    // 0x142c04296: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3621;

    // 0x142c042a9: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4312;

    // 0x142c042bd: mov rdi, rdx
    rdi = v7348;

    // 0x142c042c0: or rdi, r13
    rdi = v7350;

    // 0x142c042c3: mov r12, r13
    r12 = v7093;

    // 0x142c042c6: imul rdi, rcx
    rdi = v7290;

    // 0x142c042e4: mov rbx, r15
    rbx = v7169;

    // 0x142c042eb: sub rcx, r8
    rcx = v7383;

    // 0x142c042ee: add rdi, r8
    rdi = v7401;

    // 0x142c042f5: add rdi, rcx
    rdi = v7421;

    // 0x142c04309: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3162;

    // 0x142c04310: imul rcx, rdi
    rcx = t28;

    // 0x142c04314: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4139;

    // 0x142c0431b: lea r8, [r10 + rdi]
    r8 = t29;

    // 0x142c04323: add rcx, r10
    rcx = t30;

    // 0x142c04326: sub rcx, rax
    rcx = v7460;

    // 0x142c0432d: mov rdi, r11
    rdi = v7191;

    // 0x142c04330: or rdi, r15
    rdi = v7169;

    // 0x142c04333: sub r8, rax
    r8 = v7454;

    // 0x142c04336: sub r8, rcx
    r8 = v7489;

    // 0x142c0434e: add rax, rdi
    rax = v7511;

    // 0x142c04351: add rax, rcx
    rax = v7519;

    // 0x142c04354: add rax, r8
    rax = v7527;

    // 0x142c0435e: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3188;

    // 0x142c04376: mov r13, qword ptr [rbp - 0x128]
    r13 = v3175;

    // 0x142c043a4: mov r9, qword ptr [rbp - 0x58]
    r9 = v4208;

    // 0x142c043ab: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2880;

    // 0x142c043b5: mov r9, rcx
    r9 = v7639;

    // 0x142c043d1: mov rax, rcx
    rax = v7682;

    // 0x142c043d4: mul r8
    rax = v7578;

    // 0x142c043d7: imul r13, rcx
    r13 = v7586;

    // 0x142c043db: add rdx, r13
    rdx = v7696;

    // 0x142c043fa: mov rcx, r10
    rcx = v7452;

    // 0x142c043fd: add rcx, qword ptr [rbp - 0x140]
    rcx = t31;

    // 0x142c04404: mov rax, qword ptr [rbp - 0xf8]
    rax = v4158;

    // 0x142c0440f: sub rcx, rsi
    rcx = v7748;

    // 0x142c04412: sub rax, rsi
    rax = v7756;

    // 0x142c04415: add rsi, rdi
    rsi = v7511;

    // 0x142c0441c: sub rax, rcx
    rax = v7770;

    // 0x142c0441f: add rsi, rcx
    rsi = v7778;

    // 0x142c04426: add rsi, rax
    rsi = v7798;

    // 0x142c0443a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5385;

    // 0x142c0444c: add rcx, rax
    rcx = v7837;

    // 0x142c04454: sub rax, rcx
    rax = v7833;

    // 0x142c04457: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5757;

    // 0x142c0445e: add rsi, rax
    rsi = v7859;

    // 0x142c04473: add rax, qword ptr [rbp - 0xb0]
    rax = v6218;

    // 0x142c0447a: sub rax, rdx
    rax = v7883;

    // 0x142c04498: add rax, qword ptr [rbp - 0xa0]
    rax = v3057;

    // 0x142c0449f: add rax, rcx
    rax = v7915;

    // 0x142c044a2: add rax, rdx
    rax = v7923;

    // 0x142c044b6: add rcx, rsi
    rcx = v7941;

    // 0x142c044ca: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5208;

    // 0x142c044ea: add rcx, rdx
    rcx = v7986;

    // 0x142c044f2: sub rdx, rcx
    rdx = v7982;

    // 0x142c044ff: add rsi, rdx
    rsi = v8008;

    // 0x142c04506: sub rdx, rsi
    rdx = v8000;

    // 0x142c04513: add rdi, rdx
    rdi = v8030;

    // 0x142c0451a: sub rdx, rdi
    rdx = v8022;

    // 0x142c04527: add r8, rdx
    r8 = v8052;

    // 0x142c0452e: sub rdx, r8
    rdx = v8044;

    // 0x142c0453b: add rdx, r9
    rdx = v8074;

    // 0x142c04549: add rax, qword ptr [rbp - 0x90]
    rax = v3136;

    // 0x142c04550: add rax, rcx
    rax = v8096;

    // 0x142c04553: add rax, rsi
    rax = v8104;

    // 0x142c04556: add rax, rdi
    rax = v8112;

    // 0x142c04559: add rax, r8
    rax = v8120;

    // 0x142c0455c: add rax, rdx
    rax = v8128;

    // 0x142c04570: mov r12, r14
    r12 = v7013;

    // 0x142c0457a: pop rbp
    rbp = v2057;

    // 0x14038d7f6: mov rsp, r12
    rsp = v8162;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6783;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7197;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7259;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7425;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7535;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7810;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v8246;

    // 0x14001603c: mov rax, rcx
    rax = v8190;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v8190;

    // 0x140016056: imul r10, r9
    r10 = t32;

    // 0x14001605a: mov rbx, r10
    rbx = v8334;

    // 0x14001605d: shr rbx, 0x20
    rbx = t33;

    // 0x140016061: mov rcx, r10
    rcx = v8334;

    // 0x140016064: shr rcx, 0x3c
    rcx = t34;

    // 0x140016068: shr rbx, cl
    rbx = t35;

    // 0x14001606b: xor rbx, r10
    rbx = t36;

    // 0x14001606e: imul rbx, r9
    rbx = t37;

    // 0x140016072: xor rbx, rax
    rbx = t38;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t39;

    // 0x140016099: xor rdi, rax
    rdi = t40;

    // 0x14001609c: xor rdi, rcx
    rdi = t41;

    // 0x14001609f: imul rbx, rdx
    rbx = t42;

    // 0x1400160aa: sub rax, rbx
    rax = t43;

    // 0x1400160ad: mov rcx, rdi
    rcx = v8409;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t44;
    *(uint8_t*)0x7fff001fee4e = t45;
    *(uint8_t*)0x7fff001fee4d = t46;
    *(uint8_t*)0x7fff001fee4c = t47;
    *(uint8_t*)0x7fff001fee4b = t48;
    *(uint8_t*)0x7fff001fee4a = t49;
    *(uint8_t*)0x7fff001fee49 = t50;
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
    *(uint8_t*)0x7fff001fee77 = t51;
    *(uint8_t*)0x7fff001fee76 = t52;
    *(uint8_t*)0x7fff001fee75 = t53;
    *(uint8_t*)0x7fff001fee74 = t54;
    *(uint8_t*)0x7fff001fee73 = t55;
    *(uint8_t*)0x7fff001fee72 = t56;
    *(uint8_t*)0x7fff001fee71 = t57;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t58;
    *(uint8_t*)0x7fff001fee96 = t59;
    *(uint8_t*)0x7fff001fee95 = t60;
    *(uint8_t*)0x7fff001fee94 = t61;
    *(uint8_t*)0x7fff001fee93 = t62;
    *(uint8_t*)0x7fff001fee92 = t63;
    *(uint8_t*)0x7fff001fee91 = t64;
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
    *(uint8_t*)0x7fff001feecf = t65;
    *(uint8_t*)0x7fff001feece = t66;
    *(uint8_t*)0x7fff001feecd = t67;
    *(uint8_t*)0x7fff001feecc = t68;
    *(uint8_t*)0x7fff001feecb = t69;
    *(uint8_t*)0x7fff001feeca = t70;
    *(uint8_t*)0x7fff001feec9 = t71;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t72;
    *(uint8_t*)0x7fff001fee26 = t73;
    *(uint8_t*)0x7fff001fee25 = t74;
    *(uint8_t*)0x7fff001fee24 = t75;
    *(uint8_t*)0x7fff001fee23 = t76;
    *(uint8_t*)0x7fff001fee22 = t77;
    *(uint8_t*)0x7fff001fee21 = t78;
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
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t79;
    *(uint8_t*)0x7fff001fef2e = t80;
    *(uint8_t*)0x7fff001fef2d = t81;
    *(uint8_t*)0x7fff001fef2c = t82;
    *(uint8_t*)0x7fff001fef2b = t83;
    *(uint8_t*)0x7fff001fef2a = t84;
    *(uint8_t*)0x7fff001fef29 = t85;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t86;
    *(uint8_t*)0x7fff001fef3e = t87;
    *(uint8_t*)0x7fff001fef3d = t88;
    *(uint8_t*)0x7fff001fef3c = t89;
    *(uint8_t*)0x7fff001fef3b = t90;
    *(uint8_t*)0x7fff001fef3a = t91;
    *(uint8_t*)0x7fff001fef39 = t92;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t93;
    *(uint8_t*)0x7fff001fef46 = t94;
    *(uint8_t*)0x7fff001fef45 = t95;
    *(uint8_t*)0x7fff001fef44 = t96;
    *(uint8_t*)0x7fff001fef43 = t97;
    *(uint8_t*)0x7fff001fef42 = t98;
    *(uint8_t*)0x7fff001fef41 = t99;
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
    *(uint8_t*)0x7fff001fef67 = t100;
    *(uint8_t*)0x7fff001fef66 = t101;
    *(uint8_t*)0x7fff001fef65 = t102;
    *(uint8_t*)0x7fff001fef64 = t103;
    *(uint8_t*)0x7fff001fef63 = t104;
    *(uint8_t*)0x7fff001fef62 = t105;
    *(uint8_t*)0x7fff001fef61 = t106;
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
    *(uint8_t*)0x7fff001fef97 = t107;
    *(uint8_t*)0x7fff001fef96 = t108;
    *(uint8_t*)0x7fff001fef95 = t109;
    *(uint8_t*)0x7fff001fef94 = t110;
    *(uint8_t*)0x7fff001fef93 = t111;
    *(uint8_t*)0x7fff001fef92 = t112;
    *(uint8_t*)0x7fff001fef91 = t113;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t114;
    *(uint8_t*)0x7fff001fef9e = t115;
    *(uint8_t*)0x7fff001fef9d = t116;
    *(uint8_t*)0x7fff001fef9c = t117;
    *(uint8_t*)0x7fff001fef9b = t118;
    *(uint8_t*)0x7fff001fef9a = t119;
    *(uint8_t*)0x7fff001fef99 = t120;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t121;
    *(uint8_t*)0x7fff001fefb6 = t122;
    *(uint8_t*)0x7fff001fefb5 = t123;
    *(uint8_t*)0x7fff001fefb4 = t124;
    *(uint8_t*)0x7fff001fefb3 = t125;
    *(uint8_t*)0x7fff001fefb2 = t126;
    *(uint8_t*)0x7fff001fefb1 = t127;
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

    // 0x140495014: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413636a1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413636b2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142c0343f: push rbp
    *(uint8_t*)0x7fff001fee37 = t100;
    *(uint8_t*)0x7fff001fee36 = t101;
    *(uint8_t*)0x7fff001fee35 = t102;
    *(uint8_t*)0x7fff001fee34 = t103;
    *(uint8_t*)0x7fff001fee33 = t104;
    *(uint8_t*)0x7fff001fee32 = t105;
    *(uint8_t*)0x7fff001fee31 = t106;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142c0345a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x142c034aa: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xba0abedf15806206;

    // 0x142c034b3: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2880;

    // 0x142c034c3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf55003ec0a37782a;

    // 0x142c034c9: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2912;

    // 0x142c034d7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf55003ec0a377829;

    // 0x142c034dd: mov byte ptr [rbp - 7], dl
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x142c0350b: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0xb9;
    *(uint8_t*)0x7fff001fed06 = 0xb8;
    *(uint8_t*)0x7fff001fed05 = 0xf0;
    *(uint8_t*)0x7fff001fed04 = 0x8b;
    *(uint8_t*)0x7fff001fed03 = 0x1;
    *(uint8_t*)0x7fff001fed02 = 0x6c;
    *(uint8_t*)0x7fff001fed01 = 0x94;
    *(uint64_t*)0x7fff001fed00 = v2978;

    // 0x142c03521: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x63;
    *(uint8_t*)0x7fff001fecfe = 0xc9;
    *(uint8_t*)0x7fff001fecfd = 0x73;
    *(uint8_t*)0x7fff001fecfc = 0xcf;
    *(uint8_t*)0x7fff001fecfb = 0xc5;
    *(uint8_t*)0x7fff001fecfa = 0x9a;
    *(uint8_t*)0x7fff001fecf9 = 0x65;
    *(uint64_t*)0x7fff001fecf8 = v3005;

    // 0x142c0352c: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3024;

    // 0x142c03547: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xe3;
    *(uint8_t*)0x7fff001fed96 = 0x32;
    *(uint8_t*)0x7fff001fed95 = 0x61;
    *(uint8_t*)0x7fff001fed94 = 0x89;
    *(uint8_t*)0x7fff001fed93 = 0x21;
    *(uint8_t*)0x7fff001fed92 = 0x2a;
    *(uint8_t*)0x7fff001fed91 = 0x2f;
    *(uint64_t*)0x7fff001fed90 = v3057;

    // 0x142c03552: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t128;
    *(uint8_t*)0x7fff001fee0e = t129;
    *(uint8_t*)0x7fff001fee0d = t130;
    *(uint8_t*)0x7fff001fee0c = t131;
    *(uint8_t*)0x7fff001fee0b = t132;
    *(uint8_t*)0x7fff001fee0a = t133;
    *(uint8_t*)0x7fff001fee09 = t134;
    *(uint64_t*)0x7fff001fee08 = v3070;

    // 0x142c0355a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t135;
    *(uint8_t*)0x7fff001fed26 = t136;
    *(uint8_t*)0x7fff001fed25 = t137;
    *(uint8_t*)0x7fff001fed24 = t138;
    *(uint8_t*)0x7fff001fed23 = t139;
    *(uint8_t*)0x7fff001fed22 = t140;
    *(uint8_t*)0x7fff001fed21 = t141;
    *(uint64_t*)0x7fff001fed20 = v3083;

    // 0x142c03565: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v3096;

    // 0x142c03569: mov edx, dword ptr [r9 + 0x50]
    *(bytes<0>*)<sym> = t142;

    // 0x142c0356d: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t143;
    *(uint8_t*)0x7fff001fecf6 = t144;
    *(uint8_t*)0x7fff001fecf5 = t145;
    *(uint8_t*)0x7fff001fecf4 = t146;
    *(uint8_t*)0x7fff001fecf3 = t62;
    *(uint8_t*)0x7fff001fecf2 = t63;
    *(uint8_t*)0x7fff001fecf1 = t64;
    *(uint64_t*)0x7fff001fecf0 = v3110;

    // 0x142c0357b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t147;
    *(uint8_t*)0x7fff001fed56 = t148;
    *(uint8_t*)0x7fff001fed55 = t149;
    *(uint8_t*)0x7fff001fed54 = t150;
    *(uint8_t*)0x7fff001fed53 = t151;
    *(uint8_t*)0x7fff001fed52 = t152;
    *(uint8_t*)0x7fff001fed51 = t153;
    *(uint64_t*)0x7fff001fed50 = v3123;

    // 0x142c03589: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3136;

    // 0x142c03597: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t154;
    *(uint8_t*)0x7fff001fed1e = t155;
    *(uint8_t*)0x7fff001fed1d = t156;
    *(uint8_t*)0x7fff001fed1c = t157;
    *(uint8_t*)0x7fff001fed1b = t158;
    *(uint8_t*)0x7fff001fed1a = t159;
    *(uint8_t*)0x7fff001fed19 = t160;
    *(uint64_t*)0x7fff001fed18 = v3149;

    // 0x142c035a5: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t161;
    *(uint8_t*)0x7fff001fed9e = t162;
    *(uint8_t*)0x7fff001fed9d = t163;
    *(uint8_t*)0x7fff001fed9c = t164;
    *(uint8_t*)0x7fff001fed9b = t165;
    *(uint8_t*)0x7fff001fed9a = t166;
    *(uint8_t*)0x7fff001fed99 = t167;
    *(uint64_t*)0x7fff001fed98 = v3162;

    // 0x142c035b3: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3175;

    // 0x142c035c1: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3188;

    // 0x142c035c8: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2828;

    // 0x142c0373c: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0xb0;
    *(uint8_t*)0x7fff001fedae = 0x39;
    *(uint8_t*)0x7fff001fedad = 0x68;
    *(uint8_t*)0x7fff001fedac = 0xd8;
    *(uint8_t*)0x7fff001fedab = 0x5e;
    *(uint8_t*)0x7fff001fedaa = 0x7b;
    *(uint8_t*)0x7fff001feda9 = 0x62;
    *(uint64_t*)0x7fff001feda8 = v3649;

    // 0x142c03750: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x53;
    *(uint8_t*)0x7fff001fed36 = 0xca;
    *(uint8_t*)0x7fff001fed35 = 0x83;
    *(uint8_t*)0x7fff001fed34 = 0xef;
    *(uint8_t*)0x7fff001fed33 = 0xf9;
    *(uint8_t*)0x7fff001fed32 = 0xb5;
    *(uint8_t*)0x7fff001fed31 = 0x89;
    *(uint64_t*)0x7fff001fed30 = v3669;

    // 0x142c03757: mov qword ptr [rbx + rdx], rax
    *(uint64_t*)0x7fff001fecc0 = v3669;

    // 0x142c03876: movdqu xmmword ptr [rax + rdx], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x63c973cfc59a656c;

    // 0x142c038b9: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xf5;
    *(uint8_t*)0x7fff001fed46 = 0xdd;
    *(uint8_t*)0x7fff001fed45 = 0xde;
    *(uint8_t*)0x7fff001fed44 = 0x57;
    *(uint8_t*)0x7fff001fed43 = 0xdc;
    *(uint8_t*)0x7fff001fed42 = 0x3;
    *(uint8_t*)0x7fff001fed41 = 0x1;
    *(uint64_t*)0x7fff001fed40 = v4118;

    // 0x142c038cd: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xff;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0x80;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0xe0;
    *(uint8_t*)0x7fff001fed49 = 0xf;
    *(uint64_t*)0x7fff001fed48 = v4139;

    // 0x142c038d7: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t168;
    *(uint8_t*)0x7fff001fed3e = t169;
    *(uint8_t*)0x7fff001fed3d = t170;
    *(uint8_t*)0x7fff001fed3c = t171;
    *(uint8_t*)0x7fff001fed3b = t172;
    *(uint8_t*)0x7fff001fed3a = t173;
    *(uint8_t*)0x7fff001fed39 = t174;
    *(uint64_t*)0x7fff001fed38 = v4158;

    // 0x142c038e8: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xabf34a26050e1c9f;

    // 0x142c038eb: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x142c038fc: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xabf34a26050e1ca0;

    // 0x142c0395d: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x73;
    *(uint8_t*)0x7fff001fed5e = 0x3f;
    *(uint8_t*)0x7fff001fed5d = 0x63;
    *(uint8_t*)0x7fff001fed5c = 0xa2;
    *(uint8_t*)0x7fff001fed5b = 0x28;
    *(uint8_t*)0x7fff001fed5a = 0x91;
    *(uint8_t*)0x7fff001fed59 = 0xf9;
    *(uint64_t*)0x7fff001fed58 = v4312;

    // 0x142c03998: mov qword ptr [rdx + rbx], r8
    *(uint8_t*)0x7fff001fecc7 = 0xdc;
    *(uint8_t*)0x7fff001fecc6 = 0x51;
    *(uint8_t*)0x7fff001fecc5 = 0x83;
    *(uint8_t*)0x7fff001fecc4 = 0xf1;
    *(uint64_t*)0x7fff001fecc0 = v4378;

    // 0x142c039d2: mov dword ptr [r10 + rcx], ebx
    *(uint8_t*)0x7fff001fecc3 = 0x22;
    *(uint8_t*)0x7fff001fecc2 = 0x9c;
    *(uint8_t*)0x7fff001fecc1 = 0x12;
    *(uint32_t*)0x7fff001fecc0 = 0x229c12e2;

    // 0x142c03a42: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3621;

    // 0x142c03a8d: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x142c03a9a: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4208;

    // 0x142c03aa5: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x9a;
    *(uint8_t*)0x7fff001fed7e = 0x3f;
    *(uint8_t*)0x7fff001fed7d = 0xb;
    *(uint8_t*)0x7fff001fed7c = 0xc8;
    *(uint8_t*)0x7fff001fed7b = 0xe7;
    *(uint8_t*)0x7fff001fed7a = 0x6d;
    *(uint8_t*)0x7fff001fed79 = 0x59;
    *(uint64_t*)0x7fff001fed78 = v4696;

    // 0x142c03b1e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x1;
    *(uint8_t*)0x7fff001fed69 = 0x60;
    *(uint64_t*)0x7fff001fed68 = v4844;

    // 0x142c03c4d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf5e6581db4ab66c6;

    // 0x142c03c5a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5208;

    // 0x142c03c78: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5249;

    // 0x142c03ce7: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5385;

    // 0x142c03cfc: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x6d;
    *(uint8_t*)0x7fff001fee06 = 0x24;
    *(uint8_t*)0x7fff001fee05 = 0x2d;
    *(uint8_t*)0x7fff001fee04 = 0x6a;
    *(uint8_t*)0x7fff001fee03 = 0xe5;
    *(uint8_t*)0x7fff001fee02 = 0x24;
    *(uint8_t*)0x7fff001fee01 = 0x84;
    *(uint64_t*)0x7fff001fee00 = v2830;

    // 0x142c03d06: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x30;

    // 0x142c03d17: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v5408;

    // 0x142c03d2e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5478;

    // 0x142c03d45: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb5da7c47e4a55867;

    // 0x142c03d4e: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142c03d8a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x651e905e08ad91ac;

    // 0x142c03d90: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x142c03dd7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1769311ca4bf6c71;

    // 0x142c03de0: mov dword ptr [rbp - 0x44], edx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x142c03e12: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x1;
    *(uint8_t*)0x7fff001fed76 = 0xc4;
    *(uint8_t*)0x7fff001fed75 = 0x80;
    *(uint8_t*)0x7fff001fed74 = 0xd;
    *(uint8_t*)0x7fff001fed73 = 0x1e;
    *(uint8_t*)0x7fff001fed72 = 0xa4;
    *(uint8_t*)0x7fff001fed71 = 0x2a;
    *(uint64_t*)0x7fff001fed70 = v5757;

    // 0x142c03e39: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5813;

    // 0x142c03e45: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5835;

    // 0x142c03ebf: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5979;

    // 0x142c03ed7: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7b160ec6162133a2;

    // 0x142c03ede: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142c03f1b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8ffcfb727328362b;

    // 0x142c03f22: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142c03f5f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x481277629bdf5fd;

    // 0x142c03f65: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142c03f97: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0xb8;
    *(uint8_t*)0x7fff001fed86 = 0x89;
    *(uint8_t*)0x7fff001fed85 = 0x8e;
    *(uint8_t*)0x7fff001fed84 = 0x7e;
    *(uint8_t*)0x7fff001fed83 = 0x29;
    *(uint8_t*)0x7fff001fed82 = 0x4b;
    *(uint8_t*)0x7fff001fed81 = 0x8f;
    *(uint64_t*)0x7fff001fed80 = v6218;

    // 0x142c03fe8: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6340;

    // 0x142c03ffc: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0xde;
    *(uint8_t*)0x7fff001fee26 = 0xe1;
    *(uint8_t*)0x7fff001fee25 = 0xdb;
    *(uint8_t*)0x7fff001fee24 = 0xbf;
    *(uint8_t*)0x7fff001fee23 = 0xbf;
    *(uint8_t*)0x7fff001fee22 = 0x14;
    *(uint8_t*)0x7fff001fee21 = 0xc3;
    *(uint64_t*)0x7fff001fee20 = v6374;

    // 0x142c04041: and edi, 0xe5548c
    *(bytes<0>*)<sym> = t175;

    // 0x142c0404f: cmp rcx, rdx
    *(bytes<0>*)<sym> = t176;

    // 0x142c04056: or edi, r8d
    *(bytes<0>*)<sym> = t177;

    // 0x142c04059: cmp rdx, rsi
    *(bytes<0>*)<sym> = t178;

    // 0x142c0405c: adc eax, 0
    *(bytes<0>*)<sym> = t179;

    // 0x142c0405f: sub eax, edi
    *(bytes<0>*)<sym> = t180;

    // 0x142c04061: add eax, 0x72aa46
    *(bytes<0>*)<sym> = t181;

    // 0x142c040d2: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6665;

    // 0x142c04194: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c041b3: mov qword ptr [r13 + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6983;

    // 0x142c041bb: cmp r8, rdx
    *(bytes<0>*)<sym> = v6936;

    // 0x142c041c9: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = 0xde;
    *(uint8_t*)0x7fff001fee46 = 0xe1;
    *(uint8_t*)0x7fff001fee45 = 0xdb;
    *(uint8_t*)0x7fff001fee44 = 0xbf;
    *(uint8_t*)0x7fff001fee43 = 0xbf;
    *(uint8_t*)0x7fff001fee42 = 0x14;
    *(uint8_t*)0x7fff001fee41 = 0xc3;
    *(uint64_t*)0x7fff001fee40 = v7015;

    // 0x142c041cc: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t182;
    *(uint8_t*)0x7fff001fee4e = t183;
    *(uint8_t*)0x7fff001fee4d = t184;
    *(uint8_t*)0x7fff001fee4c = t185;
    *(uint8_t*)0x7fff001fee4b = t186;
    *(uint8_t*)0x7fff001fee4a = t187;
    *(uint8_t*)0x7fff001fee49 = t188;
    *(uint64_t*)0x7fff001fee48 = v6783;

    // 0x142c0424e: mov qword ptr [r14 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = 0x71;
    *(uint8_t*)0x7fff001fee76 = 0x61;
    *(uint8_t*)0x7fff001fee75 = 0x44;
    *(uint8_t*)0x7fff001fee74 = 0xb5;
    *(uint8_t*)0x7fff001fee73 = 0xf2;
    *(uint8_t*)0x7fff001fee72 = 0xef;
    *(uint8_t*)0x7fff001fee71 = 0xe4;
    *(uint64_t*)0x7fff001fee70 = v7197;

    // 0x142c04278: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t189;
    *(uint8_t*)0x7fff001fef2e = t190;
    *(uint8_t*)0x7fff001fef2d = t191;
    *(uint8_t*)0x7fff001fef2c = t192;
    *(uint8_t*)0x7fff001fef2b = t193;
    *(uint8_t*)0x7fff001fef2a = t194;
    *(uint8_t*)0x7fff001fef29 = t195;
    *(uint64_t*)0x7fff001fef28 = v7259;

    // 0x142c042f8: mov qword ptr [r14 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7425;

    // 0x142c04357: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x7f;
    *(uint8_t*)0x7fff001fef9c = 0xff;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x1f;
    *(uint8_t*)0x7fff001fef99 = 0xf0;
    *(uint64_t*)0x7fff001fef98 = v7535;

    // 0x142c043ec: mov qword ptr [r14 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7716;

    // 0x142c043f3: mov qword ptr [r14 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7708;

    // 0x142c04429: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v7810;

    // 0x142c044b9: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7953;

    // 0x14038d7f9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xd7;
    *(uint64_t*)0x7fff001fee38 = 0x14038d7fe;

    // 0x14038d806: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xd8;
    *(uint64_t*)0x7fff001feff8 = 0x14038d80a;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t196;
    *(uint8_t*)0x7fff001feff6 = t197;
    *(uint8_t*)0x7fff001feff5 = t198;
    *(uint8_t*)0x7fff001feff4 = t199;
    *(uint8_t*)0x7fff001feff3 = t200;
    *(uint8_t*)0x7fff001feff2 = t201;
    *(uint8_t*)0x7fff001feff1 = t202;
    *(uint64_t*)0x7fff001feff0 = v8202;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t203;
    *(uint8_t*)0x7fff001fefee = t204;
    *(uint8_t*)0x7fff001fefed = t205;
    *(uint8_t*)0x7fff001fefec = t206;
    *(uint8_t*)0x7fff001fefeb = t207;
    *(uint8_t*)0x7fff001fefea = t208;
    *(uint8_t*)0x7fff001fefe9 = t209;
    *(uint64_t*)0x7fff001fefe8 = v8210;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x7f;
    *(uint8_t*)0x7fff001fefe4 = 0xff;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x1f;
    *(uint8_t*)0x7fff001fefe1 = 0xf0;
    *(uint64_t*)0x7fff001fefe0 = v8242;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t210;
    *(uint8_t*)0x7fff001fefde = t211;
    *(uint8_t*)0x7fff001fefdd = t212;
    *(uint8_t*)0x7fff001fefdc = t213;
    *(uint8_t*)0x7fff001fefdb = t214;
    *(uint8_t*)0x7fff001fefda = t215;
    *(uint8_t*)0x7fff001fefd9 = t216;
    *(uint64_t*)0x7fff001fefd8 = v8240;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff0b7 = 0x71;
    *(uint8_t*)0x7fff001ff0b6 = 0x61;
    *(uint8_t*)0x7fff001ff0b5 = 0x44;
    *(uint8_t*)0x7fff001ff0b4 = 0xb5;
    *(uint8_t*)0x7fff001ff0b3 = 0xf2;
    *(uint8_t*)0x7fff001ff0b2 = 0xef;
    *(uint8_t*)0x7fff001ff0b1 = 0xe4;
    *(uint64_t*)0x7fff001ff0b0 = v8196;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x96b69f7e6db04b52: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t217;
    *(uint8_t*)0x96b69f7e6db04b52 = t217;

    // 0x96b69f7e6db04b54: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t218;
    *(uint8_t*)0x96b69f7e6db04b52 = t218;

    // 0x96b69f7e6db04b56: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t219;
    *(uint8_t*)0x96b69f7e6db04b52 = t219;

    // 0x96b69f7e6db04b58: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t220;
    *(uint8_t*)0x96b69f7e6db04b52 = t220;

    // 0x96b69f7e6db04b5a: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t221;
    *(uint8_t*)0x96b69f7e6db04b52 = t221;

    // 0x96b69f7e6db04b5c: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t222;
    *(uint8_t*)0x96b69f7e6db04b52 = t222;

    // 0x96b69f7e6db04b5e: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t223;
    *(uint8_t*)0x96b69f7e6db04b52 = t223;

    // 0x96b69f7e6db04b60: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t224;
    *(uint8_t*)0x96b69f7e6db04b52 = t224;

    // 0x96b69f7e6db04b62: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t225;
    *(uint8_t*)0x96b69f7e6db04b52 = t225;

    // 0x96b69f7e6db04b64: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t226;
    *(uint8_t*)0x96b69f7e6db04b52 = t226;

    // 0x96b69f7e6db04b66: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t227;
    *(uint8_t*)0x96b69f7e6db04b52 = t227;

    // 0x96b69f7e6db04b68: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t228;
    *(uint8_t*)0x96b69f7e6db04b52 = t228;

    // 0x96b69f7e6db04b6a: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t229;
    *(uint8_t*)0x96b69f7e6db04b52 = t229;

    // 0x96b69f7e6db04b6c: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t230;
    *(uint8_t*)0x96b69f7e6db04b52 = t230;

    // 0x96b69f7e6db04b6e: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t231;
    *(uint8_t*)0x96b69f7e6db04b52 = t231;

    // 0x96b69f7e6db04b70: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t232;
    *(uint8_t*)0x96b69f7e6db04b52 = t232;

    // 0x96b69f7e6db04b72: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t233;
    *(uint8_t*)0x96b69f7e6db04b52 = t233;

    // 0x96b69f7e6db04b74: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t234;
    *(uint8_t*)0x96b69f7e6db04b52 = t234;

    // 0x96b69f7e6db04b76: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t235;
    *(uint8_t*)0x96b69f7e6db04b52 = t235;

    // 0x96b69f7e6db04b78: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t236;
    *(uint8_t*)0x96b69f7e6db04b52 = t236;

    // 0x96b69f7e6db04b7a: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t237;
    *(uint8_t*)0x96b69f7e6db04b52 = t237;

    // 0x96b69f7e6db04b7c: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t238;
    *(uint8_t*)0x96b69f7e6db04b52 = t238;

    // 0x96b69f7e6db04b7e: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t239;
    *(uint8_t*)0x96b69f7e6db04b52 = t239;

    // 0x96b69f7e6db04b80: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t240;
    *(uint8_t*)0x96b69f7e6db04b52 = t240;

    // 0x96b69f7e6db04b82: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t241;
    *(uint8_t*)0x96b69f7e6db04b52 = t241;

    // 0x96b69f7e6db04b84: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t242;
    *(uint8_t*)0x96b69f7e6db04b52 = t242;

    // 0x96b69f7e6db04b86: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t243;
    *(uint8_t*)0x96b69f7e6db04b52 = t243;

    // 0x96b69f7e6db04b88: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t244;
    *(uint8_t*)0x96b69f7e6db04b52 = t244;

    // 0x96b69f7e6db04b8a: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t245;
    *(uint8_t*)0x96b69f7e6db04b52 = t245;

    // 0x96b69f7e6db04b8c: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t246;
    *(uint8_t*)0x96b69f7e6db04b52 = t246;

    // 0x96b69f7e6db04b8e: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t247;
    *(uint8_t*)0x96b69f7e6db04b52 = t247;

    // 0x96b69f7e6db04b90: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t248;
    *(uint8_t*)0x96b69f7e6db04b52 = t248;

    // 0x96b69f7e6db04b92: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t249;
    *(uint8_t*)0x96b69f7e6db04b52 = t249;

    // 0x96b69f7e6db04b94: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t250;
    *(uint8_t*)0x96b69f7e6db04b52 = t250;

    // 0x96b69f7e6db04b96: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t251;
    *(uint8_t*)0x96b69f7e6db04b52 = t251;

    // 0x96b69f7e6db04b98: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t252;
    *(uint8_t*)0x96b69f7e6db04b52 = t252;

    // 0x96b69f7e6db04b9a: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t253;
    *(uint8_t*)0x96b69f7e6db04b52 = t253;

    // 0x96b69f7e6db04b9c: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t254;
    *(uint8_t*)0x96b69f7e6db04b52 = t254;

    // 0x96b69f7e6db04b9e: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t255;
    *(uint8_t*)0x96b69f7e6db04b52 = t255;

    // 0x96b69f7e6db04ba0: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t256;
    *(uint8_t*)0x96b69f7e6db04b52 = t256;

    // 0x96b69f7e6db04ba2: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t257;
    *(uint8_t*)0x96b69f7e6db04b52 = t257;

    // 0x96b69f7e6db04ba4: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t258;
    *(uint8_t*)0x96b69f7e6db04b52 = t258;

    // 0x96b69f7e6db04ba6: add byte ptr [rax], al
    *(uint8_t*)0x96b69f7e6db04b52 = t259;
    *(uint8_t*)0x96b69f7e6db04b52 = t259;
```
