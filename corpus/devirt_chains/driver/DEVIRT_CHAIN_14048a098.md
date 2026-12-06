# Devirtualized pseudocode — chain driver_14048a098

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048a098` |
| seed | `0xe4e4ada88cf7a720` |
| insns_emulated | `4000` |
| expected_insns | `1005` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3bf1e0a51d6d3ead` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 957 |
| raw mem_writes | 6962 |
| stmts after lifting | 7919 |
| constant-only writes before fold | 7258 |
| constant-only writes after fold  | 7258 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 6588 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x3bf1e0a51d6d27c3
   rcx = 0x140016c5f
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3bf1e0a51d6d3eaf
```

## CSE common sub-expressions

```
    t1 = (v3201 - v3178)
    t2 = (v3203 - v2912)
    t3 = (v3211 - v3141)
    t4 = (v3219 + v3166)
    t5 = (v5953 ^ v5949)
    t6 = (v5955 * v5949)
    t7 = (v5966 >> 0x3c)
    t8 = (v5975 >> 0x20)
    t9 = (v5977 >> (zext<64>(extract<7:0>(v5968)) & 0x3f))
   t10 = (v5984 ^ v5962)
   t11 = (v6000 ^ v5998)
   t12 = (v6002 * v5998)
   t13 = (v6013 >> 0x3c)
   t14 = (v6022 >> 0x20)
   t15 = (v6024 >> (zext<64>(extract<7:0>(v6015)) & 0x3f))
   t16 = (v5991 * v5949)
   t17 = (v6031 ^ v6009)
   t18 = (v6042 * v5998)
   t19 = (v6038 ^ v6049)
   t20 = (v6062 ^ v6060)
   t21 = (v6064 * v6060)
   t22 = (v6075 >> 0x3c)
   t23 = (v6084 >> 0x20)
   t24 = (v6086 >> (zext<64>(extract<7:0>(v6077)) & 0x3f))
   t25 = (v6100 ^ v6053)
   t26 = (v6093 ^ v6071)
   t27 = (v6109 * v6060)
   t28 = (v6116 ^ v6049)
   t29 = (v6127 ^ v6120)
   t30 = (v6129 | v6102)
   t31 = (v6145 ^ v6143)
   t32 = (v6147 * v6143)
   t33 = (v6158 >> 0x3c)
   t34 = (v6167 >> 0x20)
   t35 = (v6169 >> (zext<64>(extract<7:0>(v6160)) & 0x3f))
   t36 = (v6176 ^ v6154)
   t37 = (v6183 * v6143)
   t38 = (v6190 ^ v6049)
   t39 = (v6201 ^ v6194)
   t40 = (v6203 | v6136)
   t41 = concat(0x0, ((v6252 == 1) ? 0x1 : 0x0))
   t42 = (v5951 ^ v6258)
   t43 = (v6260 * v6258)
   t44 = (v6271 >> 0x3c)
   t45 = (v6280 >> 0x20)
   t46 = (v6282 >> (zext<64>(extract<7:0>(v6273)) & 0x3f))
   t47 = (v6289 ^ v6267)
   t48 = (v6303 * v6258)
   t49 = (v6310 ^ v6049)
   t50 = (v6314 - v4988)
   t51 = (v6380 + v6372)
   t52 = (v6497 - v6488)
   t53 = (v6576 - v6592)
   t54 = (v6684 & v6680)
   t55 = (v6686 + v6686)
   t56 = (v6680 + v6495)
   t57 = (v6701 - v6693)
   t58 = (v6721 & v6719)
   t59 = (v6709 & v6719)
   t60 = (v6737 >> 0x22)
   t61 = (v6682 >> 0x21)
   t62 = zext<?>(v6753)
   t63 = (v6711 & v6719)
   t64 = concat(0x0, (((~(v6777) & ~(v6781)) == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v6802)
   t66 = zext<?>(v6846)
   t67 = zext<?>(v6866)
   t68 = zext<?>(v6875)
   t69 = (v6876 << 0x22)
   t70 = (v6884 | v6761)
   t71 = (v6898 - v6891)
   t72 = (v6935 + v6891)
   t73 = (v6958 - v6960)
   t74 = (v6962 + v6980)
   t75 = (v6972 - v7001)
   t76 = (v7005 + v6980)
   t77 = (v6982 - v7001)
   t78 = (v7001 + v3096)
   t79 = (v7192 - v7185)
   t80 = (v7202 + v7185)
   t81 = (v7324 - v7326)
   t82 = (v7377 - v7393)
   t83 = (v7568 + v6314)
   t84 = (v7624 + v7616)
   t85 = extract<63:56>(v2048)
   t86 = extract<55:48>(v2048)
   t87 = extract<47:40>(v2048)
   t88 = extract<39:32>(v2048)
   t89 = extract<31:24>(v2048)
   t90 = extract<23:16>(v2048)
   t91 = extract<15:8>(v2048)
   t92 = extract<63:56>(v2050)
   t93 = extract<55:48>(v2050)
   t94 = extract<47:40>(v2050)
   t95 = extract<39:32>(v2050)
   t96 = extract<31:24>(v2050)
   t97 = extract<23:16>(v2050)
   t98 = extract<15:8>(v2050)
   t99 = extract<63:56>(v2054)
  t100 = extract<55:48>(v2054)
  t101 = extract<47:40>(v2054)
  t102 = extract<39:32>(v2054)
  t103 = extract<31:24>(v2054)
  t104 = extract<23:16>(v2054)
  t105 = extract<15:8>(v2054)
  t106 = extract<63:56>(v2058)
  t107 = extract<55:48>(v2058)
  t108 = extract<47:40>(v2058)
  t109 = extract<39:32>(v2058)
  t110 = extract<31:24>(v2058)
  t111 = extract<23:16>(v2058)
  t112 = extract<15:8>(v2058)
  t113 = extract<63:56>(v2056)
  t114 = extract<55:48>(v2056)
  t115 = extract<47:40>(v2056)
  t116 = extract<39:32>(v2056)
  t117 = extract<31:24>(v2056)
  t118 = extract<23:16>(v2056)
  t119 = extract<15:8>(v2056)
  t120 = extract<63:56>(v2051)
  t121 = extract<55:48>(v2051)
  t122 = extract<47:40>(v2051)
  t123 = extract<39:32>(v2051)
  t124 = extract<31:24>(v2051)
  t125 = extract<23:16>(v2051)
  t126 = extract<15:8>(v2051)
  t127 = extract<63:56>(v2053)
  t128 = extract<55:48>(v2053)
  t129 = extract<47:40>(v2053)
  t130 = extract<39:32>(v2053)
  t131 = extract<31:24>(v2053)
  t132 = extract<23:16>(v2053)
  t133 = extract<15:8>(v2053)
  t134 = extract<63:56>(v2055)
  t135 = extract<55:48>(v2055)
  t136 = extract<47:40>(v2055)
  t137 = extract<39:32>(v2055)
  t138 = extract<31:24>(v2055)
  t139 = extract<23:16>(v2055)
  t140 = extract<15:8>(v2055)
  t141 = extract<63:56>(v2057)
  t142 = extract<55:48>(v2057)
  t143 = extract<47:40>(v2057)
  t144 = extract<39:32>(v2057)
  t145 = extract<31:24>(v2057)
  t146 = extract<23:16>(v2057)
  t147 = extract<15:8>(v2057)
  t148 = extract<63:56>(v2403)
  t149 = extract<55:48>(v2403)
  t150 = extract<47:40>(v2403)
  t151 = extract<39:32>(v2403)
  t152 = extract<31:24>(v2403)
  t153 = extract<23:16>(v2403)
  t154 = extract<15:8>(v2403)
  t155 = extract<63:56>(v2059)
  t156 = extract<55:48>(v2059)
  t157 = extract<47:40>(v2059)
  t158 = extract<39:32>(v2059)
  t159 = extract<31:24>(v2059)
  t160 = extract<23:16>(v2059)
  t161 = extract<15:8>(v2059)
  t162 = extract<63:56>(v2049)
  t163 = extract<55:48>(v2049)
  t164 = extract<47:40>(v2049)
  t165 = extract<39:32>(v2049)
  t166 = extract<31:24>(v2049)
  t167 = extract<23:16>(v2049)
  t168 = extract<15:8>(v2049)
  t169 = extract<63:56>(v2818)
  t170 = extract<55:48>(v2818)
  t171 = extract<47:40>(v2818)
  t172 = extract<39:32>(v2818)
  t173 = extract<31:24>(v2818)
  t174 = extract<23:16>(v2818)
  t175 = extract<15:8>(v2818)
  t176 = extract<63:56>(v2831)
  t177 = extract<55:48>(v2831)
  t178 = extract<47:40>(v2831)
  t179 = extract<39:32>(v2831)
  t180 = extract<31:24>(v2831)
  t181 = extract<23:16>(v2831)
  t182 = extract<15:8>(v2831)
  t183 = extract<63:56>(v2945)
  t184 = extract<55:48>(v2945)
  t185 = extract<47:40>(v2945)
  t186 = extract<39:32>(v2945)
  t187 = extract<31:24>(v2945)
  t188 = extract<23:16>(v2945)
  t189 = extract<15:8>(v2945)
  t190 = extract<63:56>(v2971)
  t191 = extract<55:48>(v2971)
  t192 = extract<47:40>(v2971)
  t193 = extract<39:32>(v2971)
  t194 = extract<31:24>(v2971)
  t195 = extract<23:16>(v2971)
  t196 = extract<15:8>(v2971)
  t197 = extract<63:56>(v2844)
  t198 = extract<55:48>(v2844)
  t199 = extract<47:40>(v2844)
  t200 = extract<39:32>(v2844)
  t201 = extract<31:24>(v2844)
  t202 = extract<23:16>(v2844)
  t203 = extract<15:8>(v2844)
  t204 = extract<63:56>(v6314)
  t205 = extract<55:48>(v6314)
  t206 = extract<47:40>(v6314)
  t207 = extract<39:32>(v6314)
  t208 = extract<31:24>(v6314)
  t209 = extract<23:16>(v6314)
  t210 = extract<15:8>(v6314)
  t211 = (extract<31:0>(v6746) & 0x22e6da74)
  t212 = (v6761 - v6730)
  t213 = (extract<31:0>(v6783) | v6753)
  t214 = (v6730 - v6723)
  t215 = (extract<31:0>(v6739) + zext<?>(v6812))
  t216 = (v6846 - v6802)
  t217 = (v6866 + 0x31736d3a)
  t218 = extract<63:56>(v6939)
  t219 = extract<55:48>(v6939)
  t220 = extract<47:40>(v6939)
  t221 = extract<39:32>(v6939)
  t222 = extract<31:24>(v6939)
  t223 = extract<23:16>(v6939)
  t224 = extract<15:8>(v6939)
  t225 = extract<63:56>(v7068)
  t226 = extract<55:48>(v7068)
  t227 = extract<47:40>(v7068)
  t228 = extract<39:32>(v7068)
  t229 = extract<31:24>(v7068)
  t230 = extract<23:16>(v7068)
  t231 = extract<15:8>(v7068)
  t232 = extract<63:56>(v7206)
  t233 = extract<55:48>(v7206)
  t234 = extract<47:40>(v7206)
  t235 = extract<39:32>(v7206)
  t236 = extract<31:24>(v7206)
  t237 = extract<23:16>(v7206)
  t238 = extract<15:8>(v7206)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a5ce57: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cb7f44: mov rbp, rsp
    rbp = v2783;

    // 0x141cb7f4e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141cb7f56: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141cb7f5f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141cb7f68: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x141cb7f70: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x141cb7f97: mov r11, rcx
    r11 = v2874;

    // 0x141cb7f9a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141cb7fa9: mov rcx, rsi
    rcx = v2880;

    // 0x141cb7faf: mov r8, rcx
    r8 = v2884;

    // 0x141cb7fc2: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x141cb7fca: imul r9, r11
    r9 = v2904;

    // 0x141cb7fd8: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x141cb7fe7: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141cb7ff3: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141cb8002: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x141cb804d: mov rdx, rcx
    rdx = v2884;

    // 0x141cb8063: mov rax, r11
    rax = v2876;

    // 0x141cb806a: imul rdx, r11
    rdx = v3069;

    // 0x141cb807b: mov rdi, r10
    rdi = v3059;

    // 0x141cb80a0: mov r8, rsi
    r8 = v3148;

    // 0x141cb80b3: mov r9, r8
    r9 = v3168;

    // 0x141cb80b6: imul r9, rax
    r9 = v3176;

    // 0x141cb80cc: mov r10, r13
    r10 = v2844;

    // 0x141cb80cf: sub r10, r9
    r10 = t1;

    // 0x141cb80d2: sub r10, rbx
    r10 = t2;

    // 0x141cb80d5: sub r10, rdx
    r10 = t3;

    // 0x141cb80d8: add r10, r11
    r10 = t4;

    // 0x141cb80fc: sub r8, r10
    r8 = v3258;

    // 0x141cb80ff: add rdx, r10
    rdx = v3274;

    // 0x141cb810a: add rdx, r8
    rdx = v3290;

    // 0x141cb8132: add r9, r15
    r9 = v3096;

    // 0x141cb8150: mov r8, rsi
    r8 = v3148;

    // 0x141cb8163: mov r10, qword ptr [rbp - 8]
    r10 = v2876;

    // 0x141cb8167: imul r9, r10
    r9 = v3405;

    // 0x141cb817b: mov rdx, qword ptr [r8 + rdx]
    rdx = v3363;

    // 0x141cb81b4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2878;

    // 0x141cb81b8: mov r9, rdi
    r9 = v3497;

    // 0x141cb81c5: mov rsi, r8
    rsi = v3480;

    // 0x141cb81c8: imul rsi, r10
    rsi = v3528;

    // 0x141cb81cc: mov rdx, r10
    rdx = v3413;

    // 0x141cb81ef: sub r8, r10
    r8 = v3562;

    // 0x141cb81f2: add r12, r10
    r12 = v3578;

    // 0x141cb81f9: add r12, r8
    r12 = v3598;

    // 0x141cb8206: mov r8, r14
    r8 = v2846;

    // 0x141cb8229: imul r9, rdx
    r9 = v3648;

    // 0x141cb8264: add rax, rsi
    rax = v3735;

    // 0x141cb8273: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2958;

    // 0x141cb8277: mov rbx, rdi
    rbx = v3768;

    // 0x141cb827d: mov r13, rdi
    r13 = v3768;

    // 0x141cb828e: mov rcx, r14
    rcx = v3795;

    // 0x141cb829c: mov r11, r15
    r11 = v3808;

    // 0x141cb82aa: add r11, r10
    r11 = v3821;

    // 0x141cb82ad: mov rdx, r11
    rdx = v3825;

    // 0x141cb82b0: add r11, rcx
    r11 = v3801;

    // 0x141cb82cb: add rax, rax
    rax = v3861;

    // 0x141cb82d8: add r11, r9
    r11 = v3876;

    // 0x141cb82db: mov rsi, r11
    rsi = v3878;

    // 0x141cb82de: sub r11, rax
    r11 = v3878;

    // 0x141cb8320: mov r14, rcx
    r14 = v3852;

    // 0x141cb8376: mov rax, r14
    rax = v4102;

    // 0x141cb8396: mov r13, qword ptr [rbp - 8]
    r13 = v2876;

    // 0x141cb839a: imul rcx, r13
    rcx = v4140;

    // 0x141cb83b2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3437;

    // 0x141cb83b6: mov r9, rsi
    r9 = v4185;

    // 0x141cb83c0: mov rcx, r9
    rcx = v4196;

    // 0x141cb83c7: mov rdi, r9
    rdi = v4196;

    // 0x141cb83db: mov r10, rsi
    r10 = v4185;

    // 0x141cb83de: mov r11, rsi
    r11 = v4185;

    // 0x141cb83e8: mov rcx, r10
    rcx = v4238;

    // 0x141cb83ef: mov rsi, r10
    rsi = v4238;

    // 0x141cb8411: mov r9, r11
    r9 = v4229;

    // 0x141cb841b: mov rcx, r9
    rcx = v4300;

    // 0x141cb8422: mov rax, r9
    rax = v4300;

    // 0x141cb8440: mov r9, r11
    r9 = v4229;

    // 0x141cb844a: mov rcx, r9
    rcx = v4358;

    // 0x141cb8451: mov r10, r9
    r10 = v4358;

    // 0x141cb84a8: mov r9, r11
    r9 = v4229;

    // 0x141cb84b2: mov rcx, r9
    rcx = v4478;

    // 0x141cb84b9: mov r10, r9
    r10 = v4478;

    // 0x141cb84e4: mov r14, rcx
    r14 = v4539;

    // 0x141cb84f5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2958;

    // 0x141cb84f9: mov r10, rdi
    r10 = v4561;

    // 0x141cb84fc: xor r10, r9
    r10 = v4559;

    // 0x141cb8503: mov rcx, r10
    rcx = v4572;

    // 0x141cb850a: mov rsi, r10
    rsi = v4572;

    // 0x141cb851e: mov r11, rdi
    r11 = v4561;

    // 0x141cb8521: mov r15, rdi
    r15 = v4561;

    // 0x141cb8524: xor r11, rdx
    r11 = v4601;

    // 0x141cb852b: mov rcx, r11
    rcx = v4614;

    // 0x141cb8532: mov rbx, r11
    rbx = v4614;

    // 0x141cb8564: mov r9, rdi
    r9 = v4561;

    // 0x141cb8567: xor r9, rdx
    r9 = v4681;

    // 0x141cb856e: mov rcx, r9
    rcx = v4692;

    // 0x141cb8575: mov r11, r9
    r11 = v4692;

    // 0x141cb859a: mov r8, qword ptr [rbp - 0x28]
    r8 = v2846;

    // 0x141cb85a1: mov rdi, r13
    rdi = v4158;

    // 0x141cb85b4: sub r9, rax
    r9 = v4776;

    // 0x141cb85b7: imul r9, rdx
    r9 = v4778;

    // 0x141cb85cb: mov r11, r15
    r11 = v4605;

    // 0x141cb85ce: xor r11, r10
    r11 = v4799;

    // 0x141cb85d5: mov rcx, r11
    rcx = v4810;

    // 0x141cb85dc: mov rbx, r11
    rbx = v4810;

    // 0x141cb860e: mov rbx, rdx
    rbx = v4880;

    // 0x141cb861f: mov rdi, r15
    rdi = v4605;

    // 0x141cb8622: xor rdi, rdx
    rdi = v4900;

    // 0x141cb8629: mov rcx, rdi
    rcx = v4911;

    // 0x141cb8630: mov r10, rdi
    r10 = v4911;

    // 0x141cb8644: add r9, rax
    r9 = v4786;

    // 0x141cb865b: add r13, r9
    r13 = v4958;

    // 0x141cb8668: mov rdi, r15
    rdi = v4605;

    // 0x141cb866b: xor rdi, rsi
    rdi = v4996;

    // 0x141cb8672: mov rcx, rdi
    rcx = v5007;

    // 0x141cb8679: mov rax, rdi
    rax = v5007;

    // 0x141cb868d: mov r9, r15
    r9 = v4605;

    // 0x141cb8690: xor r9, rdx
    r9 = v5036;

    // 0x141cb8697: mov rcx, r9
    rcx = v5047;

    // 0x141cb869e: mov r10, r9
    r10 = v5047;

    // 0x141cb86d0: mov rdi, r15
    rdi = v4605;

    // 0x141cb86d3: xor rdi, rdx
    rdi = v5114;

    // 0x141cb86da: mov rcx, rdi
    rcx = v5125;

    // 0x141cb86e1: mov r9, rdi
    r9 = v5125;

    // 0x141cb8705: mov r8, qword ptr [rbp - 0x20]
    r8 = v3688;

    // 0x141cb8724: mov r14, rdi
    r14 = v5215;

    // 0x141cb8737: mov rsi, r15
    rsi = v4605;

    // 0x141cb873a: xor rsi, rdx
    rsi = v5230;

    // 0x141cb8741: mov rcx, rsi
    rcx = v5241;

    // 0x141cb8748: mov rdi, rsi
    rdi = v5241;

    // 0x141cb8776: mov r9, qword ptr [rcx + r12]
    r9 = v3363;

    // 0x141cb8787: mov rbx, rdx
    rbx = v5315;

    // 0x141cb8798: mov rsi, r15
    rsi = v4605;

    // 0x141cb879b: xor rsi, rdx
    rsi = v5335;

    // 0x141cb87a2: mov rcx, rsi
    rcx = v5346;

    // 0x141cb87a9: mov rdi, rsi
    rdi = v5346;

    // 0x141cb87c0: sub rdi, r14
    rdi = v5393;

    // 0x141cb87da: mov rax, r9
    rax = v5307;

    // 0x141cb87e4: mov rcx, rax
    rcx = v5430;

    // 0x141cb87eb: mov rdx, rax
    rdx = v5430;

    // 0x141cb8802: mov r8, r9
    r8 = v5307;

    // 0x141cb8805: mov r15, r9
    r15 = v5307;

    // 0x141cb880f: mov rcx, r8
    rcx = v5479;

    // 0x141cb8816: mov rax, r8
    rax = v5479;

    // 0x141cb8838: mov rdi, r9
    rdi = v5307;

    // 0x141cb8842: mov rcx, rdi
    rcx = v5541;

    // 0x141cb8849: mov r8, rdi
    r8 = v5541;

    // 0x141cb887b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2846;

    // 0x141cb8881: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3199;

    // 0x141cb8888: mov r8, r14
    r8 = v5219;

    // 0x141cb8896: mov r11, r10
    r11 = v5606;

    // 0x141cb88a7: lea r10, [rdi + r13]
    r10 = v4988;

    // 0x141cb88dd: mov rdi, r9
    rdi = v5307;

    // 0x141cb88e7: mov rcx, rdi
    rcx = v5729;

    // 0x141cb88ee: mov rbx, rdi
    rbx = v5729;

    // 0x141cb891d: mov r9, rsi
    r9 = v5792;

    // 0x141cb892e: mov rsi, r15
    rsi = v5470;

    // 0x141cb8938: mov rcx, rsi
    rcx = v5823;

    // 0x141cb893f: mov rdi, rsi
    rdi = v5823;

    // 0x141cb895a: mov rax, rdi
    rax = v5863;

    // 0x141cb8960: sub rax, r8
    rax = v5883;

    // 0x141cb8963: sub rax, r11
    rax = v5891;

    // 0x141cb8966: sub rax, r14
    rax = v5899;

    // 0x141cb897e: add r10, r15
    r10 = v5662;

    // 0x141cb8998: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2831;

    // 0x141cb899c: mov rax, rsi
    rax = v5951;

    // 0x141cb899f: xor rax, rdi
    rax = t5;

    // 0x141cb89a2: imul rax, rdi
    rax = t6;

    // 0x141cb89a6: mov rcx, rax
    rcx = v5962;

    // 0x141cb89a9: shr rcx, 0x3c
    rcx = t7;

    // 0x141cb89ad: mov r10, rax
    r10 = v5962;

    // 0x141cb89b0: shr r10, 0x20
    r10 = t8;

    // 0x141cb89b4: shr r10, cl
    r10 = t9;

    // 0x141cb89b7: xor r10, rax
    r10 = t10;

    // 0x141cb89c4: mov rax, rsi
    rax = v5951;

    // 0x141cb89c7: xor rax, r12
    rax = t11;

    // 0x141cb89ca: imul rax, r12
    rax = t12;

    // 0x141cb89ce: mov rcx, rax
    rcx = v6009;

    // 0x141cb89d1: shr rcx, 0x3c
    rcx = t13;

    // 0x141cb89d5: mov rdx, rax
    rdx = v6009;

    // 0x141cb89d8: shr rdx, 0x20
    rdx = t14;

    // 0x141cb89dc: shr rdx, cl
    rdx = t15;

    // 0x141cb89df: imul r10, rdi
    r10 = t16;

    // 0x141cb89e3: xor rdx, rax
    rdx = t17;

    // 0x141cb89e6: imul rdx, r12
    rdx = t18;

    // 0x141cb89ea: xor r10, rdx
    r10 = t19;

    // 0x141cb89f7: mov rdi, rsi
    rdi = v5951;

    // 0x141cb89fa: xor rdi, rax
    rdi = t20;

    // 0x141cb89fd: imul rdi, rax
    rdi = t21;

    // 0x141cb8a01: mov rcx, rdi
    rcx = v6071;

    // 0x141cb8a04: shr rcx, 0x3c
    rcx = t22;

    // 0x141cb8a08: mov r12, rdi
    r12 = v6071;

    // 0x141cb8a0b: shr r12, 0x20
    r12 = t23;

    // 0x141cb8a0f: shr r12, cl
    r12 = t24;

    // 0x141cb8a1c: xor rcx, r10
    rcx = t25;

    // 0x141cb8a1f: xor r12, rdi
    r12 = t26;

    // 0x141cb8a22: imul r12, rax
    r12 = t27;

    // 0x141cb8a26: xor r12, rdx
    r12 = t28;

    // 0x141cb8a33: xor rdi, r12
    rdi = t29;

    // 0x141cb8a36: or rdi, rcx
    rdi = t30;

    // 0x141cb8a43: mov r10, rsi
    r10 = v5951;

    // 0x141cb8a46: xor r10, rax
    r10 = t31;

    // 0x141cb8a49: imul r10, rax
    r10 = t32;

    // 0x141cb8a4d: mov rcx, r10
    rcx = v6154;

    // 0x141cb8a50: shr rcx, 0x3c
    rcx = t33;

    // 0x141cb8a54: mov r12, r10
    r12 = v6154;

    // 0x141cb8a57: shr r12, 0x20
    r12 = t34;

    // 0x141cb8a5b: shr r12, cl
    r12 = t35;

    // 0x141cb8a5e: xor r12, r10
    r12 = t36;

    // 0x141cb8a61: imul r12, rax
    r12 = t37;

    // 0x141cb8a65: xor r12, rdx
    r12 = t38;

    // 0x141cb8a72: xor rax, r12
    rax = t39;

    // 0x141cb8a75: mov r10, qword ptr [rbp - 0x40]
    r10 = v3256;

    // 0x141cb8a7c: mov r12, qword ptr [rbp - 0x28]
    r12 = v2846;

    // 0x141cb8a90: or rax, rdi
    rax = t40;

    // 0x141cb8a93: sete cl
    rcx = t41;

    // 0x141cb8a96: mov rbx, rcx
    rbx = v6254;

    // 0x141cb8aa3: xor rsi, r8
    rsi = t42;

    // 0x141cb8aa6: imul rsi, r8
    rsi = t43;

    // 0x141cb8aaa: mov rcx, rsi
    rcx = v6267;

    // 0x141cb8aad: shr rcx, 0x3c
    rcx = t44;

    // 0x141cb8ab1: mov rdi, rsi
    rdi = v6267;

    // 0x141cb8ab4: shr rdi, 0x20
    rdi = t45;

    // 0x141cb8ab8: shr rdi, cl
    rdi = t46;

    // 0x141cb8abe: xor rdi, rsi
    rdi = t47;

    // 0x141cb8ac1: imul rdi, r8
    rdi = t48;

    // 0x141cb8ac5: xor rdi, rdx
    rdi = t49;

    // 0x141cb8acc: sub rdi, r13
    rdi = t50;

    // 0x141cb8acf: sub rdi, qword ptr [rbp - 0x90]
    rdi = v6332;

    // 0x141cb8ad6: sub rdi, qword ptr [rbp - 0x88]
    rdi = v6340;

    // 0x141cb8add: sub rdi, r14
    rdi = v6348;

    // 0x141cb8ae0: sub rdi, r11
    rdi = v6356;

    // 0x141cb8ae3: sub rdi, r9
    rdi = v6364;

    // 0x141cb8af0: add rcx, rdi
    rcx = t51;

    // 0x141cb8af7: add r13, qword ptr [rbp - 0x98]
    r13 = v6390;

    // 0x141cb8afe: add r13, r15
    r13 = v6398;

    // 0x141cb8b01: add r13, r9
    r13 = v6406;

    // 0x141cb8b0f: add r13, rcx
    r13 = v6414;

    // 0x141cb8b12: mov r11, r13
    r11 = v6437;

    // 0x141cb8b15: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4880;

    // 0x141cb8b19: or rdx, qword ptr [rbp - 0x38]
    rdx = v4758;

    // 0x141cb8b21: mov rsi, r12
    rsi = v6214;

    // 0x141cb8b2c: mov r10, qword ptr [rbp - 0x58]
    r10 = v3437;

    // 0x141cb8b33: mov r15, qword ptr [rbp - 0x48]
    r15 = v2818;

    // 0x141cb8b37: mov r8, r15
    r8 = v6495;

    // 0x141cb8b3a: sub r8, r10
    r8 = t52;

    // 0x141cb8b3d: mov rax, qword ptr [rbp - 0x70]
    rax = v4539;

    // 0x141cb8b59: sub rcx, rax
    rcx = v6530;

    // 0x141cb8b69: mov rcx, qword ptr [rbp - 8]
    rcx = v5202;

    // 0x141cb8b6d: or rcx, qword ptr [rbp - 0x30]
    rcx = v5315;

    // 0x141cb8b75: sub r8, rax
    r8 = v6499;

    // 0x141cb8b78: add rax, r10
    rax = v6488;

    // 0x141cb8b7b: imul rsi, rdx
    rsi = v6548;

    // 0x141cb8b82: sub r8, rsi
    r8 = t53;

    // 0x141cb8b85: mov rsi, rbx
    rsi = v6296;

    // 0x141cb8b88: or rsi, qword ptr [rbp - 0x18]
    rsi = v6223;

    // 0x141cb8b90: or rsi, qword ptr [rbp - 0x20]
    rsi = v5674;

    // 0x141cb8b94: mov r9, rsi
    r9 = v6632;

    // 0x141cb8b97: or r9, rcx
    r9 = v6558;

    // 0x141cb8b9a: mov rcx, r9
    rcx = v6641;

    // 0x141cb8b9d: or rcx, qword ptr [rbp - 0x68]
    rcx = v5792;

    // 0x141cb8ba9: add r8, rax
    r8 = v6596;

    // 0x141cb8bb6: mov rdx, r15
    rdx = v6495;

    // 0x141cb8bb9: mov rax, r15
    rax = v6495;

    // 0x141cb8bbc: and rax, rcx
    rax = t54;

    // 0x141cb8bbf: add rax, rax
    rax = t55;

    // 0x141cb8bc2: add rcx, r15
    rcx = t56;

    // 0x141cb8bc5: mov rdi, rcx
    rdi = v6701;

    // 0x141cb8bc8: sub rcx, rax
    rcx = t57;

    // 0x141cb8bd5: mov r14, r15
    r14 = v6495;

    // 0x141cb8bd8: and r14, rbx
    r14 = t58;

    // 0x141cb8bdb: and rdi, rbx
    rdi = t59;

    // 0x141cb8bde: mov rax, r15
    rax = v6495;

    // 0x141cb8be1: shr rax, 0x22
    rax = t60;

    // 0x141cb8be5: shr rdx, 0x21
    rdx = t61;

    // 0x141cb8be9: and edx, 0x22e6da74
    rdx = t62;

    // 0x141cb8bef: and rcx, rbx
    rcx = t63;

    // 0x141cb8bf8: seta r12b
    r12 = t64;

    // 0x141cb8c06: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3747;

    // 0x141cb8c0d: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4164;

    // 0x141cb8c18: or r12d, edx
    r12 = t65;

    // 0x141cb8c34: mov r15, qword ptr [rbp - 0xd8]
    r15 = v2673;

    // 0x141cb8c3e: adc eax, 0
    rax = t66;

    // 0x141cb8c45: sub eax, r12d
    rax = t67;

    // 0x141cb8c48: add eax, 0x31736d3a
    rax = t68;

    // 0x141cb8c4d: shl rax, 0x22
    rax = t69;

    // 0x141cb8c51: or rax, rcx
    rax = t70;

    // 0x141cb8c54: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2831;

    // 0x141cb8c58: sub rcx, rax
    rcx = t71;

    // 0x141cb8c5b: mov r14, qword ptr [rbp - 0x10]
    r14 = v6449;

    // 0x141cb8c5f: or r9, r14
    r9 = v6908;

    // 0x141cb8c62: mov r12, qword ptr [rbp - 0x70]
    r12 = v4539;

    // 0x141cb8c66: or r9, r12
    r9 = v6910;

    // 0x141cb8c69: mov r11, qword ptr [rbp - 0x68]
    r11 = v5792;

    // 0x141cb8c6d: or r9, r11
    r9 = v6919;

    // 0x141cb8c70: imul rcx, r9
    rcx = v6900;

    // 0x141cb8c74: add rcx, rax
    rcx = t72;

    // 0x141cb8c7b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2844;

    // 0x141cb8c82: mov rax, qword ptr [rbp - 0xe0]
    rax = v3059;

    // 0x141cb8c89: sub rcx, rax
    rcx = t73;

    // 0x141cb8c8c: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2984;

    // 0x141cb8ca0: add rcx, rdx
    rcx = t74;

    // 0x141cb8ca3: mov rax, r14
    rax = v6908;

    // 0x141cb8ca6: mov r13, r14
    r13 = v6908;

    // 0x141cb8ca9: or rax, r12
    rax = v6990;

    // 0x141cb8cac: imul rax, rcx
    rax = v6982;

    // 0x141cb8cb0: sub r8, rax
    r8 = t75;

    // 0x141cb8cb3: add r8, rdx
    r8 = t76;

    // 0x141cb8cbb: or rsi, r11
    rsi = v6926;

    // 0x141cb8cbe: sub rcx, rax
    rcx = t77;

    // 0x141cb8cc1: sub rcx, r8
    rcx = v7032;

    // 0x141cb8cc8: add rax, qword ptr [rbp - 0xe8]
    rax = t78;

    // 0x141cb8ccf: add rax, r8
    rax = v7052;

    // 0x141cb8cd2: add rax, rcx
    rax = v7060;

    // 0x141cb8cdc: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3437;

    // 0x141cb8ce0: mov rax, rdx
    rax = v7087;

    // 0x141cb8d0e: mov rax, rdx
    rax = v7087;

    // 0x141cb8d24: mov rax, qword ptr [rbp - 0x100]
    rax = v2945;

    // 0x141cb8d2b: sub rax, r14
    rax = t79;

    // 0x141cb8d2e: imul rax, r9
    rax = v7194;

    // 0x141cb8d32: add rax, r14
    rax = t80;

    // 0x141cb8d3c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2958;

    // 0x141cb8d43: mov rax, r12
    rax = v6917;

    // 0x141cb8d4a: add r10, rax
    r10 = v6488;

    // 0x141cb8d4d: sub rcx, rax
    rcx = v7227;

    // 0x141cb8d50: mov rax, qword ptr [rbp - 0xc8]
    rax = v4102;

    // 0x141cb8d5a: imul rax, r13
    rax = v7259;

    // 0x141cb8d64: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6650;

    // 0x141cb8d6c: add rcx, r10
    rcx = v7271;

    // 0x141cb8d76: mov rax, r12
    rax = v6917;

    // 0x141cb8d8b: mov r8, qword ptr [rbp - 0x108]
    r8 = v2971;

    // 0x141cb8d92: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5307;

    // 0x141cb8d99: sub r8, r9
    r8 = t81;

    // 0x141cb8daa: mov r10, qword ptr [rbp - 0x28]
    r10 = v2846;

    // 0x141cb8db4: sub rdx, rax
    rdx = v7351;

    // 0x141cb8dc4: sub r8, rax
    r8 = v7328;

    // 0x141cb8dc7: add rax, r9
    rax = v7326;

    // 0x141cb8dca: imul rsi, r13
    rsi = v7369;

    // 0x141cb8dd1: sub r8, rsi
    r8 = t82;

    // 0x141cb8dd8: add r8, rax
    r8 = v7397;

    // 0x141cb8def: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5674;

    // 0x141cb8df3: or rbx, r11
    rbx = v6926;

    // 0x141cb8e07: sub rdx, rax
    rdx = v7461;

    // 0x141cb8e21: add rdx, rax
    rdx = v7486;

    // 0x141cb8e24: mov r12, qword ptr [rbp - 0x38]
    r12 = v6614;

    // 0x141cb8e2c: add rdx, rsi
    rdx = v7488;

    // 0x141cb8e43: mov r9, qword ptr [rbp - 0x80]
    r9 = v2805;

    // 0x141cb8e4a: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4423;

    // 0x141cb8e65: mov r14, qword ptr [rbp - 0x60]
    r14 = v2912;

    // 0x141cb8e69: mov rax, r14
    rax = v7564;

    // 0x141cb8e6f: mov rsi, rax
    rsi = v7568;

    // 0x141cb8e72: sub rsi, rdx
    rsi = v7576;

    // 0x141cb8e87: add rax, qword ptr [rbp - 0x40]
    rax = t83;

    // 0x141cb8e8b: sub rax, rdx
    rax = v7600;

    // 0x141cb8e8e: sub rax, r8
    rax = v7608;

    // 0x141cb8e9b: add rsi, rax
    rsi = t84;

    // 0x141cb8ea6: mov rax, r10
    rax = v7540;

    // 0x141cb8eac: add rax, rdx
    rax = v7640;

    // 0x141cb8eaf: add rax, r8
    rax = v7648;

    // 0x141cb8eb2: mov rdx, rax
    rdx = v7656;

    // 0x141cb8ec2: add rax, rsi
    rax = v7668;

    // 0x141cb8ee1: mov rsi, r9
    rsi = v7530;

    // 0x141cb8ef4: add rdx, rax
    rdx = v7721;

    // 0x141cb8f08: add rax, rcx
    rax = v7748;

    // 0x141cb8f0b: imul rax, r13
    rax = v7750;

    // 0x141cb8f24: sub rcx, rdx
    rcx = v7762;

    // 0x141cb8f38: sub rcx, rsi
    rcx = v7784;

    // 0x141cb8f4c: add rdi, r14
    rdi = v7564;

    // 0x141cb8f52: add rdi, rdx
    rdi = v7836;

    // 0x141cb8f55: add rdi, rsi
    rdi = v7844;

    // 0x141cb8f58: add rdi, r8
    rdi = v7852;

    // 0x141cb8f6c: mov r12, r15
    r12 = v6833;

    // 0x141cb8f76: pop rbp
    rbp = v2057;

    // 0x1403bd226: mov rsp, r12
    rsp = v7886;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6672;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6939;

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
    rsi = v7068;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7206;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7293;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7417;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bd236: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t85;
    *(uint8_t*)0x7fff001fee4e = t86;
    *(uint8_t*)0x7fff001fee4d = t87;
    *(uint8_t*)0x7fff001fee4c = t88;
    *(uint8_t*)0x7fff001fee4b = t89;
    *(uint8_t*)0x7fff001fee4a = t90;
    *(uint8_t*)0x7fff001fee49 = t91;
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
    *(uint8_t*)0x7fff001fee77 = t92;
    *(uint8_t*)0x7fff001fee76 = t93;
    *(uint8_t*)0x7fff001fee75 = t94;
    *(uint8_t*)0x7fff001fee74 = t95;
    *(uint8_t*)0x7fff001fee73 = t96;
    *(uint8_t*)0x7fff001fee72 = t97;
    *(uint8_t*)0x7fff001fee71 = t98;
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
    *(uint8_t*)0x7fff001fee97 = t99;
    *(uint8_t*)0x7fff001fee96 = t100;
    *(uint8_t*)0x7fff001fee95 = t101;
    *(uint8_t*)0x7fff001fee94 = t102;
    *(uint8_t*)0x7fff001fee93 = t103;
    *(uint8_t*)0x7fff001fee92 = t104;
    *(uint8_t*)0x7fff001fee91 = t105;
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
    *(uint8_t*)0x7fff001feecf = t106;
    *(uint8_t*)0x7fff001feece = t107;
    *(uint8_t*)0x7fff001feecd = t108;
    *(uint8_t*)0x7fff001feecc = t109;
    *(uint8_t*)0x7fff001feecb = t110;
    *(uint8_t*)0x7fff001feeca = t111;
    *(uint8_t*)0x7fff001feec9 = t112;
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
    *(uint8_t*)0x7fff001fee27 = t113;
    *(uint8_t*)0x7fff001fee26 = t114;
    *(uint8_t*)0x7fff001fee25 = t115;
    *(uint8_t*)0x7fff001fee24 = t116;
    *(uint8_t*)0x7fff001fee23 = t117;
    *(uint8_t*)0x7fff001fee22 = t118;
    *(uint8_t*)0x7fff001fee21 = t119;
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
    *(uint8_t*)0x7fff001fef2f = t120;
    *(uint8_t*)0x7fff001fef2e = t121;
    *(uint8_t*)0x7fff001fef2d = t122;
    *(uint8_t*)0x7fff001fef2c = t123;
    *(uint8_t*)0x7fff001fef2b = t124;
    *(uint8_t*)0x7fff001fef2a = t125;
    *(uint8_t*)0x7fff001fef29 = t126;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t127;
    *(uint8_t*)0x7fff001fef3e = t128;
    *(uint8_t*)0x7fff001fef3d = t129;
    *(uint8_t*)0x7fff001fef3c = t130;
    *(uint8_t*)0x7fff001fef3b = t131;
    *(uint8_t*)0x7fff001fef3a = t132;
    *(uint8_t*)0x7fff001fef39 = t133;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t134;
    *(uint8_t*)0x7fff001fef46 = t135;
    *(uint8_t*)0x7fff001fef45 = t136;
    *(uint8_t*)0x7fff001fef44 = t137;
    *(uint8_t*)0x7fff001fef43 = t138;
    *(uint8_t*)0x7fff001fef42 = t139;
    *(uint8_t*)0x7fff001fef41 = t140;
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
    *(uint8_t*)0x7fff001fef67 = t141;
    *(uint8_t*)0x7fff001fef66 = t142;
    *(uint8_t*)0x7fff001fef65 = t143;
    *(uint8_t*)0x7fff001fef64 = t144;
    *(uint8_t*)0x7fff001fef63 = t145;
    *(uint8_t*)0x7fff001fef62 = t146;
    *(uint8_t*)0x7fff001fef61 = t147;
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
    *(uint8_t*)0x7fff001fef97 = t148;
    *(uint8_t*)0x7fff001fef96 = t149;
    *(uint8_t*)0x7fff001fef95 = t150;
    *(uint8_t*)0x7fff001fef94 = t151;
    *(uint8_t*)0x7fff001fef93 = t152;
    *(uint8_t*)0x7fff001fef92 = t153;
    *(uint8_t*)0x7fff001fef91 = t154;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t155;
    *(uint8_t*)0x7fff001fef9e = t156;
    *(uint8_t*)0x7fff001fef9d = t157;
    *(uint8_t*)0x7fff001fef9c = t158;
    *(uint8_t*)0x7fff001fef9b = t159;
    *(uint8_t*)0x7fff001fef9a = t160;
    *(uint8_t*)0x7fff001fef99 = t161;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t162;
    *(uint8_t*)0x7fff001fefb6 = t163;
    *(uint8_t*)0x7fff001fefb5 = t164;
    *(uint8_t*)0x7fff001fefb4 = t165;
    *(uint8_t*)0x7fff001fefb3 = t166;
    *(uint8_t*)0x7fff001fefb2 = t167;
    *(uint8_t*)0x7fff001fefb1 = t168;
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

    // 0x14048a0af: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a5ce68: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a5ce76: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142a5ce8b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141cb7f43: push rbp
    *(uint8_t*)0x7fff001fee37 = t141;
    *(uint8_t*)0x7fff001fee36 = t142;
    *(uint8_t*)0x7fff001fee35 = t143;
    *(uint8_t*)0x7fff001fee34 = t144;
    *(uint8_t*)0x7fff001fee33 = t145;
    *(uint8_t*)0x7fff001fee32 = t146;
    *(uint8_t*)0x7fff001fee31 = t147;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cb7f52: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x1a;
    *(uint8_t*)0x7fff001fedb6 = 0x6b;
    *(uint8_t*)0x7fff001fedb5 = 0x97;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0xf;
    *(uint8_t*)0x7fff001fedb2 = 0x80;
    *(uint8_t*)0x7fff001fedb1 = 0x81;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x141cb7f5b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t169;
    *(uint8_t*)0x7fff001fedee = t170;
    *(uint8_t*)0x7fff001feded = t171;
    *(uint8_t*)0x7fff001fedec = t172;
    *(uint8_t*)0x7fff001fedeb = t173;
    *(uint8_t*)0x7fff001fedea = t174;
    *(uint8_t*)0x7fff001fede9 = t175;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x141cb7f64: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t176;
    *(uint8_t*)0x7fff001fedbe = t177;
    *(uint8_t*)0x7fff001fedbd = t178;
    *(uint8_t*)0x7fff001fedbc = t179;
    *(uint8_t*)0x7fff001fedbb = t180;
    *(uint8_t*)0x7fff001fedba = t181;
    *(uint8_t*)0x7fff001fedb9 = t182;
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x141cb7f91: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcc432088549a426;

    // 0x141cb7fd1: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2878;

    // 0x141cb7fe0: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t183;
    *(uint8_t*)0x7fff001fed36 = t184;
    *(uint8_t*)0x7fff001fed35 = t185;
    *(uint8_t*)0x7fff001fed34 = t186;
    *(uint8_t*)0x7fff001fed33 = t187;
    *(uint8_t*)0x7fff001fed32 = t188;
    *(uint8_t*)0x7fff001fed31 = t189;
    *(uint64_t*)0x7fff001fed30 = v2945;

    // 0x141cb7fef: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2958;

    // 0x141cb7ffb: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t190;
    *(uint8_t*)0x7fff001fed2e = t191;
    *(uint8_t*)0x7fff001fed2d = t192;
    *(uint8_t*)0x7fff001fed2c = t193;
    *(uint8_t*)0x7fff001fed2b = t194;
    *(uint8_t*)0x7fff001fed2a = t195;
    *(uint8_t*)0x7fff001fed29 = t196;
    *(uint64_t*)0x7fff001fed28 = v2971;

    // 0x141cb800a: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x23;
    *(uint8_t*)0x7fff001fed3e = 0x5e;
    *(uint8_t*)0x7fff001fed3d = 0x65;
    *(uint8_t*)0x7fff001fed3c = 0x4b;
    *(uint8_t*)0x7fff001fed3b = 0xc2;
    *(uint8_t*)0x7fff001fed3a = 0x5f;
    *(uint8_t*)0x7fff001fed39 = 0x15;
    *(uint64_t*)0x7fff001fed38 = v2984;

    // 0x141cb801b: mov qword ptr [r8 + rdx], r13
    *(uint8_t*)0x7fff001fed27 = t197;
    *(uint8_t*)0x7fff001fed26 = t198;
    *(uint8_t*)0x7fff001fed25 = t199;
    *(uint8_t*)0x7fff001fed24 = t200;
    *(uint8_t*)0x7fff001fed23 = t201;
    *(uint8_t*)0x7fff001fed22 = t202;
    *(uint8_t*)0x7fff001fed21 = t203;
    *(uint64_t*)0x7fff001fed20 = v2844;

    // 0x141cb801f: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t197;
    *(uint8_t*)0x7fff001fed46 = t198;
    *(uint8_t*)0x7fff001fed45 = t199;
    *(uint8_t*)0x7fff001fed44 = t200;
    *(uint8_t*)0x7fff001fed43 = t201;
    *(uint8_t*)0x7fff001fed42 = t202;
    *(uint8_t*)0x7fff001fed41 = t203;
    *(uint64_t*)0x7fff001fed40 = v2844;

    // 0x141cb8066: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2876;

    // 0x141cb807e: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0xb1;
    *(uint8_t*)0x7fff001fed56 = 0xcc;
    *(uint8_t*)0x7fff001fed55 = 0x85;
    *(uint8_t*)0x7fff001fed54 = 0xf9;
    *(uint8_t*)0x7fff001fed53 = 0x9d;
    *(uint8_t*)0x7fff001fed52 = 0x43;
    *(uint8_t*)0x7fff001fed51 = 0x56;
    *(uint64_t*)0x7fff001fed50 = v3059;

    // 0x141cb8085: mov qword ptr [rdx + r15], r8
    *(uint64_t*)0x7fff001fed20 = v3032;

    // 0x141cb8089: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0xca;
    *(uint8_t*)0x7fff001fed4e = 0x98;
    *(uint8_t*)0x7fff001fed4d = 0x4f;
    *(uint8_t*)0x7fff001fed4c = 0x8f;
    *(uint8_t*)0x7fff001fed4b = 0x86;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x6b;
    *(uint64_t*)0x7fff001fed48 = v3096;

    // 0x141cb80c6: cmp r14, r10
    *(bytes<0>*)<sym> = 0xe5f20bc2c9d7ccda;

    // 0x141cb80ec: cmp r14, r11
    *(bytes<0>*)<sym> = 0xa12084b0cac8f1f0;

    // 0x141cb8106: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3256;

    // 0x141cb812e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3199;

    // 0x141cb813f: mov qword ptr [r8 + rdx], r9
    *(uint8_t*)0x7fff001fed27 = 0xca;
    *(uint8_t*)0x7fff001fed26 = 0x98;
    *(uint8_t*)0x7fff001fed25 = 0x4f;
    *(uint8_t*)0x7fff001fed24 = 0x8f;
    *(uint8_t*)0x7fff001fed23 = 0x86;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x6b;
    *(uint64_t*)0x7fff001fed20 = v3363;

    // 0x141cb817f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xca;
    *(uint8_t*)0x7fff001fedde = 0x98;
    *(uint8_t*)0x7fff001feddd = 0x4f;
    *(uint8_t*)0x7fff001feddc = 0x8f;
    *(uint8_t*)0x7fff001feddb = 0x86;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x6b;
    *(uint64_t*)0x7fff001fedd8 = v3437;

    // 0x141cb8183: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141cb81be: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2912;

    // 0x141cb8239: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xf2c0e04c203909b4;

    // 0x141cb823c: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x66;
    *(uint8_t*)0x7fff001fee0e = 0xbc;
    *(uint8_t*)0x7fff001fee0d = 0xc;
    *(uint8_t*)0x7fff001fee0c = 0x15;
    *(uint8_t*)0x7fff001fee0b = 0xb9;
    *(uint8_t*)0x7fff001fee0a = 0x77;
    *(uint8_t*)0x7fff001fee09 = 0xde;
    *(uint64_t*)0x7fff001fee08 = v2846;

    // 0x141cb8243: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3688;

    // 0x141cb8267: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x19;
    *(uint8_t*)0x7fff001fed76 = 0xe6;
    *(uint8_t*)0x7fff001fed75 = 0x90;
    *(uint8_t*)0x7fff001fed74 = 0x23;
    *(uint8_t*)0x7fff001fed73 = 0xca;
    *(uint8_t*)0x7fff001fed72 = 0x3d;
    *(uint8_t*)0x7fff001fed71 = 0x72;
    *(uint64_t*)0x7fff001fed70 = v3747;

    // 0x141cb832a: cmp r10, rdx
    *(bytes<0>*)<sym> = v3821;

    // 0x141cb8331: cmp rcx, rdx
    *(bytes<0>*)<sym> = v3852;

    // 0x141cb834e: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cb8357: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cb836b: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x3b;
    *(uint8_t*)0x7fff001fed6e = 0xf1;
    *(uint8_t*)0x7fff001fed6d = 0xe0;
    *(uint8_t*)0x7fff001fed6c = 0xa5;
    *(uint8_t*)0x7fff001fed6b = 0x1d;
    *(uint8_t*)0x7fff001fed6a = 0x6d;
    *(uint8_t*)0x7fff001fed69 = 0x27;
    *(uint64_t*)0x7fff001fed68 = v4102;

    // 0x141cb83a1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x3b;
    *(uint8_t*)0x7fff001fed7e = 0xf1;
    *(uint8_t*)0x7fff001fed7d = 0xe0;
    *(uint8_t*)0x7fff001fed7c = 0xa5;
    *(uint8_t*)0x7fff001fed7b = 0x1d;
    *(uint8_t*)0x7fff001fed7a = 0x6d;
    *(uint8_t*)0x7fff001fed79 = 0x27;
    *(uint64_t*)0x7fff001fed78 = v4164;

    // 0x141cb8482: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x74;
    *(uint8_t*)0x7fff001fed66 = 0x2e;
    *(uint8_t*)0x7fff001fed65 = 0xee;
    *(uint8_t*)0x7fff001fed64 = 0x24;
    *(uint8_t*)0x7fff001fed63 = 0x61;
    *(uint8_t*)0x7fff001fed62 = 0xd0;
    *(uint8_t*)0x7fff001fed61 = 0xf5;
    *(uint64_t*)0x7fff001fed60 = v4423;

    // 0x141cb84d7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8c27951f60f340ef;

    // 0x141cb84e7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4539;

    // 0x141cb85a6: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4758;

    // 0x141cb85fd: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x92d97632e8903c8c;

    // 0x141cb8611: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4880;

    // 0x141cb871c: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5202;

    // 0x141cb8769: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x115edeb88bf06ffb;

    // 0x141cb878a: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5315;

    // 0x141cb888b: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5219;

    // 0x141cb8899: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5606;

    // 0x141cb88a0: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5636;

    // 0x141cb88bb: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5674;

    // 0x141cb88d6: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xca;
    *(uint8_t*)0x7fff001fed8e = 0x98;
    *(uint8_t*)0x7fff001fed8d = 0x4f;
    *(uint8_t*)0x7fff001fed8c = 0x8f;
    *(uint8_t*)0x7fff001fed8b = 0x86;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x6b;
    *(uint64_t*)0x7fff001fed88 = v5307;

    // 0x141cb890c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x472a900e04b71502;

    // 0x141cb8920: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5792;

    // 0x141cb8953: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xe1;
    *(uint8_t*)0x7fff001fed86 = 0x39;
    *(uint8_t*)0x7fff001fed85 = 0xea;
    *(uint8_t*)0x7fff001fed84 = 0xf8;
    *(uint8_t*)0x7fff001fed83 = 0xc6;
    *(uint8_t*)0x7fff001fed82 = 0x1c;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v5863;

    // 0x141cb8a86: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6223;

    // 0x141cb8ac8: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t204;
    *(uint8_t*)0x7fff001fedf6 = t205;
    *(uint8_t*)0x7fff001fedf5 = t206;
    *(uint8_t*)0x7fff001fedf4 = t207;
    *(uint8_t*)0x7fff001fedf3 = t208;
    *(uint8_t*)0x7fff001fedf2 = t209;
    *(uint8_t*)0x7fff001fedf1 = t210;
    *(uint64_t*)0x7fff001fedf0 = v6314;

    // 0x141cb8b08: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6296;

    // 0x141cb8b1d: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6449;

    // 0x141cb8b71: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6558;

    // 0x141cb8b8c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6614;

    // 0x141cb8ba1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6650;

    // 0x141cb8be9: and edx, 0x22e6da74
    *(bytes<0>*)<sym> = t211;

    // 0x141cb8bf5: cmp rcx, rdi
    *(bytes<0>*)<sym> = t212;

    // 0x141cb8c14: mov qword ptr [r15 + r13], rbx
    *(uint8_t*)0x7fff001ff00f = 0x3b;
    *(uint8_t*)0x7fff001ff00e = 0xf1;
    *(uint8_t*)0x7fff001ff00d = 0xe0;
    *(uint8_t*)0x7fff001ff00c = 0xa5;
    *(uint8_t*)0x7fff001ff00b = 0x1d;
    *(uint8_t*)0x7fff001ff00a = 0x6d;
    *(uint8_t*)0x7fff001ff009 = 0x27;
    *(uint64_t*)0x7fff001ff008 = v6789;

    // 0x141cb8c18: or r12d, edx
    *(bytes<0>*)<sym> = t213;

    // 0x141cb8c1b: cmp rdi, r14
    *(bytes<0>*)<sym> = t214;

    // 0x141cb8c30: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x1e;
    *(uint8_t*)0x7fff001fedee = 0x97;
    *(uint8_t*)0x7fff001feded = 0x34;
    *(uint8_t*)0x7fff001fedec = 0x48;
    *(uint8_t*)0x7fff001fedeb = 0x98;
    *(uint8_t*)0x7fff001fedea = 0x6a;
    *(uint8_t*)0x7fff001fede9 = 0x18;
    *(uint64_t*)0x7fff001fede8 = v6820;

    // 0x141cb8c3b: mov qword ptr [r15], rdx
    *(uint8_t*)0x7fff001fee47 = 0x1e;
    *(uint8_t*)0x7fff001fee46 = 0x97;
    *(uint8_t*)0x7fff001fee45 = 0x34;
    *(uint8_t*)0x7fff001fee44 = 0x48;
    *(uint8_t*)0x7fff001fee43 = 0x98;
    *(uint8_t*)0x7fff001fee42 = 0x6a;
    *(uint8_t*)0x7fff001fee41 = 0x18;
    *(uint64_t*)0x7fff001fee40 = v6820;

    // 0x141cb8c3e: adc eax, 0
    *(bytes<0>*)<sym> = t215;

    // 0x141cb8c41: mov qword ptr [r15 + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x1;
    *(uint8_t*)0x7fff001fee49 = 0x6c;
    *(uint64_t*)0x7fff001fee48 = v6672;

    // 0x141cb8c45: sub eax, r12d
    *(bytes<0>*)<sym> = t216;

    // 0x141cb8c48: add eax, 0x31736d3a
    *(bytes<0>*)<sym> = t217;

    // 0x141cb8c77: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t218;
    *(uint8_t*)0x7fff001fee76 = t219;
    *(uint8_t*)0x7fff001fee75 = t220;
    *(uint8_t*)0x7fff001fee74 = t221;
    *(uint8_t*)0x7fff001fee73 = t222;
    *(uint8_t*)0x7fff001fee72 = t223;
    *(uint8_t*)0x7fff001fee71 = t224;
    *(uint64_t*)0x7fff001fee70 = v6939;

    // 0x141cb8cd5: mov qword ptr [r15 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t225;
    *(uint8_t*)0x7fff001feece = t226;
    *(uint8_t*)0x7fff001feecd = t227;
    *(uint8_t*)0x7fff001feecc = t228;
    *(uint8_t*)0x7fff001feecb = t229;
    *(uint8_t*)0x7fff001feeca = t230;
    *(uint8_t*)0x7fff001feec9 = t231;
    *(uint64_t*)0x7fff001feec8 = v7068;

    // 0x141cb8d04: cmp r8, rbx
    *(bytes<0>*)<sym> = 0xffffffff86006bb0;

    // 0x141cb8d14: cmp r8, rax
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141cb8d35: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t232;
    *(uint8_t*)0x7fff001fef2e = t233;
    *(uint8_t*)0x7fff001fef2d = t234;
    *(uint8_t*)0x7fff001fef2c = t235;
    *(uint8_t*)0x7fff001fef2b = t236;
    *(uint8_t*)0x7fff001fef2a = t237;
    *(uint8_t*)0x7fff001fef29 = t238;
    *(uint64_t*)0x7fff001fef28 = v7206;

    // 0x141cb8d6f: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x3b;
    *(uint8_t*)0x7fff001fef36 = 0xf1;
    *(uint8_t*)0x7fff001fef35 = 0xe0;
    *(uint8_t*)0x7fff001fef34 = 0xa5;
    *(uint8_t*)0x7fff001fef33 = 0x1d;
    *(uint8_t*)0x7fff001fef32 = 0x6d;
    *(uint8_t*)0x7fff001fef31 = 0x27;
    *(uint64_t*)0x7fff001fef30 = v7293;

    // 0x141cb8ddb: mov qword ptr [r15 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7417;

    // 0x141cb8e2f: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x28;
    *(uint8_t*)0x7fff001fefde = 0x51;
    *(uint8_t*)0x7fff001fefdd = 0x72;
    *(uint8_t*)0x7fff001fefdc = 0x76;
    *(uint8_t*)0x7fff001fefdb = 0xae;
    *(uint8_t*)0x7fff001fefda = 0x46;
    *(uint8_t*)0x7fff001fefd9 = 0xb7;
    *(uint64_t*)0x7fff001fefd8 = v7502;

    // 0x141cb8ec5: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x25;
    *(uint8_t*)0x7fff001fefe6 = 0x62;
    *(uint8_t*)0x7fff001fefe5 = 0x6e;
    *(uint8_t*)0x7fff001fefe4 = 0x30;
    *(uint8_t*)0x7fff001fefe3 = 0xea;
    *(uint8_t*)0x7fff001fefe2 = 0x95;
    *(uint8_t*)0x7fff001fefe1 = 0xc8;
    *(uint64_t*)0x7fff001fefe0 = v7676;

    // 0x141cb8ef7: mov qword ptr [r15 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3f;
    *(uint8_t*)0x7fff001fefe9 = 0x96;
    *(uint64_t*)0x7fff001fefe8 = v7729;

    // 0x1403bd229: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xd2;
    *(uint64_t*)0x7fff001fee38 = 0x1403bd22e;

    // 0x1403bd236: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xd2;
    *(uint64_t*)0x7fff001feff8 = 0x1403bd23a;

    // 0x3bf1e0a51d6d3ead: add byte ptr [rax], al
    *(uint8_t*)0x3bf1e0a51d6d27c3 = 0xe2;
```
