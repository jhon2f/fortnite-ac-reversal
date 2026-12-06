# Devirtualized pseudocode — chain driver_1403e484a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e484a` |
| seed | `0xdc93d6c463a34431` |
| insns_emulated | `4000` |
| expected_insns | `833` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7d428c1480a23516` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 797 |
| raw mem_writes | 7235 |
| stmts after lifting | 8032 |
| constant-only writes before fold | 7410 |
| constant-only writes after fold  | 7410 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 6849 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.24 |

## Final register state (meta.final_regs)

```
   rax = 0x7d428c1480a21cd4
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x7d428c1480a23518
```

## CSE common sub-expressions

```
    t1 = (v3315 & v3313)
    t2 = (v3335 >> 0x1e)
    t3 = (v3337 & v3313)
    t4 = (v3270 >> 0x3c)
    t5 = (v3570 & v3550)
    t6 = (v3579 >> 0x28)
    t7 = (v3466 >> 0x27)
    t8 = zext<?>(v3739)
    t9 = (v3498 & v3756)
   t10 = (v3773 << 0x28)
   t11 = (v3781 | v3758)
   t12 = (v3806 + v3788)
   t13 = (v4704 ^ v4702)
   t14 = (v4708 * v4702)
   t15 = (v4719 >> 0x3c)
   t16 = (v4728 >> 0x20)
   t17 = (v4730 >> (zext<64>(extract<7:0>(v4721)) & 0x3f))
   t18 = (v4737 ^ v4715)
   t19 = (v4752 * v4702)
   t20 = (v4765 ^ v4763)
   t21 = (v4767 * v4763)
   t22 = (v4778 >> 0x3c)
   t23 = (v4787 >> 0x20)
   t24 = (v4789 >> (zext<64>(extract<7:0>(v4780)) & 0x3f))
   t25 = (v4796 ^ v4774)
   t26 = (v4803 * v4763)
   t27 = (v4759 ^ v4810)
   t28 = (v4821 ^ v4814)
   t29 = (v4832 ^ v4830)
   t30 = (v4834 * v4830)
   t31 = (v4845 >> 0x3c)
   t32 = (v4854 >> 0x20)
   t33 = (v4856 >> (zext<64>(extract<7:0>(v4847)) & 0x3f))
   t34 = (v4863 ^ v4841)
   t35 = (v4870 * v4830)
   t36 = (v4877 ^ v4810)
   t37 = (v4890 ^ v4888)
   t38 = (v4905 * v4888)
   t39 = (v4916 >> 0x3c)
   t40 = (v4925 >> 0x20)
   t41 = (v4927 >> (zext<64>(extract<7:0>(v4918)) & 0x3f))
   t42 = (v4941 ^ v4881)
   t43 = (v4943 | v4823)
   t44 = (v4934 ^ v4912)
   t45 = (v4957 * v4888)
   t46 = (v4964 ^ v4810)
   t47 = (v4975 ^ v4968)
   t48 = (v4977 | v4950)
   t49 = concat(0x0, ((v5036 == 1) ? 0x1 : 0x0))
   t50 = (v5044 ^ v5042)
   t51 = (v5046 * v5042)
   t52 = (v5057 >> 0x3c)
   t53 = (v5066 >> 0x20)
   t54 = (v5068 >> (zext<64>(extract<7:0>(v5059)) & 0x3f))
   t55 = (v5075 ^ v5053)
   t56 = (v5100 * v5042)
   t57 = (v5107 ^ v4810)
   t58 = (v5111 - v4744)
   t59 = (v5147 + v5126)
   t60 = zext<?>(v6025)
   t61 = zext<?>(v6028)
   t62 = zext<?>(v6036)
   t63 = (v6023 + v6045)
   t64 = (v6047 - v6037)
   t65 = (v6049 & v6059)
   t66 = (v6068 >> 0x22)
   t67 = (v6023 >> 0x21)
   t68 = zext<?>(v6084)
   t69 = zext<?>(v6100)
   t70 = (v6051 & v6059)
   t71 = zext<?>(v6124)
   t72 = zext<?>(v6133)
   t73 = (v6134 << 0x22)
   t74 = (v6142 | v6109)
   t75 = (v6359 + v3788)
   t76 = (v6485 * v5757)
   t77 = (v6513 * v5770)
   t78 = (v6540 - v6149)
   t79 = (v6554 - v6149)
   t80 = (v6149 + v6550)
   t81 = (v6556 - v6550)
   t82 = (v6767 - v6760)
   t83 = (v6777 + v6769)
   t84 = (v6793 + v6787)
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
  t169 = extract<63:56>(v3470)
  t170 = extract<55:48>(v3470)
  t171 = extract<47:40>(v3470)
  t172 = extract<39:32>(v3470)
  t173 = extract<31:24>(v3470)
  t174 = extract<23:16>(v3470)
  t175 = extract<15:8>(v3470)
  t176 = extract<63:56>(v3581)
  t177 = extract<55:48>(v3581)
  t178 = extract<47:40>(v3581)
  t179 = extract<39:32>(v3581)
  t180 = extract<31:24>(v3581)
  t181 = extract<23:16>(v3581)
  t182 = extract<15:8>(v3581)
  t183 = (extract<31:0>(v3581) + zext<?>(v3733))
  t184 = extract<63:56>(v3788)
  t185 = extract<55:48>(v3788)
  t186 = extract<47:40>(v3788)
  t187 = extract<39:32>(v3788)
  t188 = extract<31:24>(v3788)
  t189 = extract<23:16>(v3788)
  t190 = extract<15:8>(v3788)
  t191 = extract<63:56>(v4706)
  t192 = extract<55:48>(v4706)
  t193 = extract<47:40>(v4706)
  t194 = extract<39:32>(v4706)
  t195 = extract<31:24>(v4706)
  t196 = extract<23:16>(v4706)
  t197 = extract<15:8>(v4706)
  t198 = extract<63:56>(v5744)
  t199 = extract<55:48>(v5744)
  t200 = extract<47:40>(v5744)
  t201 = extract<39:32>(v5744)
  t202 = extract<31:24>(v5744)
  t203 = extract<23:16>(v5744)
  t204 = extract<15:8>(v5744)
  t205 = extract<63:56>(v5757)
  t206 = extract<55:48>(v5757)
  t207 = extract<47:40>(v5757)
  t208 = extract<39:32>(v5757)
  t209 = extract<31:24>(v5757)
  t210 = extract<23:16>(v5757)
  t211 = extract<15:8>(v5757)
  t212 = extract<63:56>(v5770)
  t213 = extract<55:48>(v5770)
  t214 = extract<47:40>(v5770)
  t215 = extract<39:32>(v5770)
  t216 = extract<31:24>(v5770)
  t217 = extract<23:16>(v5770)
  t218 = extract<15:8>(v5770)
  t219 = extract<63:56>(v5783)
  t220 = extract<55:48>(v5783)
  t221 = extract<47:40>(v5783)
  t222 = extract<39:32>(v5783)
  t223 = extract<31:24>(v5783)
  t224 = extract<23:16>(v5783)
  t225 = extract<15:8>(v5783)
  t226 = extract<31:0>(v6023)
  t227 = (v6025 & 0x4e388f17)
  t228 = (v6028 + v6028)
  t229 = (extract<31:0>(v6077) & 0x1317c3d9)
  t230 = (v6061 - v6045)
  t231 = (extract<31:0>(v6070) + zext<?>(v6094))
  t232 = (v6061 - v6109)
  t233 = (v6100 - (v6084 + zext<?>(v6118)))
  t234 = (v6124 + 0x98be1ec)
  t235 = extract<63:56>(v6584)
  t236 = extract<55:48>(v6584)
  t237 = extract<47:40>(v6584)
  t238 = extract<39:32>(v6584)
  t239 = extract<31:24>(v6584)
  t240 = extract<23:16>(v6584)
  t241 = extract<15:8>(v6584)
  t242 = extract<63:56>(v6670)
  t243 = extract<55:48>(v6670)
  t244 = extract<47:40>(v6670)
  t245 = extract<39:32>(v6670)
  t246 = extract<31:24>(v6670)
  t247 = extract<23:16>(v6670)
  t248 = extract<15:8>(v6670)
  t249 = extract<63:56>(v6685)
  t250 = extract<55:48>(v6685)
  t251 = extract<47:40>(v6685)
  t252 = extract<39:32>(v6685)
  t253 = extract<31:24>(v6685)
  t254 = extract<23:16>(v6685)
  t255 = extract<15:8>(v6685)
  t256 = extract<63:56>(v6739)
  t257 = extract<55:48>(v6739)
  t258 = extract<47:40>(v6739)
  t259 = extract<39:32>(v6739)
  t260 = extract<31:24>(v6739)
  t261 = extract<23:16>(v6739)
  t262 = extract<15:8>(v6739)
  t263 = extract<63:56>(v6801)
  t264 = extract<55:48>(v6801)
  t265 = extract<47:40>(v6801)
  t266 = extract<39:32>(v6801)
  t267 = extract<31:24>(v6801)
  t268 = extract<23:16>(v6801)
  t269 = extract<15:8>(v6801)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14223f89e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cd030b: mov rbp, rsp
    rbp = v2770;

    // 0x141cd0315: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141cd031d: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141cd032c: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141cd0334: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141cd037e: imul r10, r8
    r10 = v2869;

    // 0x141cd03ce: mov r8, rsi
    r8 = v2809;

    // 0x141cd03e7: sub rsi, rcx
    rsi = v2995;

    // 0x141cd0401: add r10, rcx
    r10 = v3033;

    // 0x141cd0404: add r10, rdx
    r10 = v3041;

    // 0x141cd042c: mov rsi, r9
    rsi = v2807;

    // 0x141cd043d: mov rax, rsi
    rax = v3107;

    // 0x141cd0443: mov rdi, rax
    rdi = v3118;

    // 0x141cd0458: mov rax, rcx
    rax = v3098;

    // 0x141cd045e: add rax, rdi
    rax = v3123;

    // 0x141cd0477: add r8, r8
    r8 = v3164;

    // 0x141cd047a: lea rcx, [rax + rsi]
    rcx = v3171;

    // 0x141cd047e: mov rdi, rcx
    rdi = v3181;

    // 0x141cd0481: sub rcx, r8
    rcx = v3181;

    // 0x141cd0484: mov r8, rax
    r8 = v3146;

    // 0x141cd04b3: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x141cd04d6: mov r10, r14
    r10 = v3270;

    // 0x141cd04d9: and r10, rax
    r10 = t1;

    // 0x141cd04dc: mov rsi, r9
    rsi = v2807;

    // 0x141cd04df: mov rdx, r9
    rdx = v2807;

    // 0x141cd04e5: mov r13, r14
    r13 = v3270;

    // 0x141cd04e8: shr r13, 0x1e
    r13 = t2;

    // 0x141cd04ec: and r13, rax
    r13 = t3;

    // 0x141cd04ef: mov r15, r9
    r15 = v2807;

    // 0x141cd0505: mov rcx, r10
    rcx = v3317;

    // 0x141cd050c: mov rbx, r13
    rbx = v3344;

    // 0x141cd0513: mov r9, rbx
    r9 = v3397;

    // 0x141cd051a: add r9, r10
    r9 = v3391;

    // 0x141cd0521: mov rax, rcx
    rax = v3418;

    // 0x141cd0528: add rax, r9
    rax = v3410;

    // 0x141cd053f: mov r12, qword ptr [r12 + 0x100]
    r12 = v2055;

    // 0x141cd0547: mov r8, rax
    r8 = v3431;

    // 0x141cd054a: lea r11, [rax + r12]
    r11 = v3466;

    // 0x141cd0551: add rax, rax
    rax = v3472;

    // 0x141cd0558: sub r11, rax
    r11 = v3470;

    // 0x141cd055f: shr r14, 0x3c
    r14 = t4;

    // 0x141cd0579: mov rax, qword ptr [rbp - 0x88]
    rax = v3295;

    // 0x141cd0584: imul r15, qword ptr [rbp - 8]
    r15 = v3544;

    // 0x141cd059a: mov r8, qword ptr [rbp - 0x10]
    r8 = v3470;

    // 0x141cd059e: and r8, rax
    r8 = t5;

    // 0x141cd05a1: mov rax, r12
    rax = v3466;

    // 0x141cd05a4: shr rax, 0x28
    rax = t6;

    // 0x141cd05ac: mov r14, rdi
    r14 = v3448;

    // 0x141cd05dd: shr r12, 0x27
    r12 = t7;

    // 0x141cd05eb: adc r14d, dword ptr [rbp - 0x10]
    r14 = t8;

    // 0x141cd05ef: add r14d, ecx
    r14 = t8;

    // 0x141cd05fc: and r11, rcx
    r11 = t9;

    // 0x141cd0602: sbb r14d, edi
    r14 = t8;

    // 0x141cd0605: shl r14, 0x28
    r14 = t10;

    // 0x141cd0609: or r14, r11
    r14 = t11;

    // 0x141cd0624: mov r15, qword ptr [rbp - 0x70]
    r15 = v2673;

    // 0x141cd0630: add rdx, r14
    rdx = t12;

    // 0x141cd0633: mov r14, qword ptr [rbp - 0x30]
    r14 = v2898;

    // 0x141cd063b: add rcx, rdx
    rcx = v3824;

    // 0x141cd065a: mov rsi, rcx
    rsi = v3882;

    // 0x141cd065d: mov r10, rcx
    r10 = v3882;

    // 0x141cd0667: mov rcx, rsi
    rcx = v3899;

    // 0x141cd066e: mov rdx, rsi
    rdx = v3899;

    // 0x141cd0682: mov r8, r10
    r8 = v3890;

    // 0x141cd068c: mov rcx, r8
    rcx = v3939;

    // 0x141cd0693: mov r9, r8
    r9 = v3939;

    // 0x141cd06b5: mov rdi, r10
    rdi = v3890;

    // 0x141cd06bf: mov rcx, rdi
    rcx = v4001;

    // 0x141cd06c6: mov rax, rdi
    rax = v4001;

    // 0x141cd06e4: mov rdi, r10
    rdi = v3890;

    // 0x141cd06f5: mov rcx, rdi
    rcx = v4070;

    // 0x141cd06fc: mov r8, rdi
    r8 = v4070;

    // 0x141cd0751: mov r8, r10
    r8 = v3890;

    // 0x141cd075b: mov rcx, r8
    rcx = v4190;

    // 0x141cd0762: mov r9, r8
    r9 = v4190;

    // 0x141cd078d: mov r11, rcx
    r11 = v4251;

    // 0x141cd079e: mov r13, qword ptr [rbp - 0x78]
    r13 = v2807;

    // 0x141cd07a2: mov r8, r13
    r8 = v4273;

    // 0x141cd07a5: xor r8, rdi
    r8 = v4271;

    // 0x141cd07ac: mov rcx, r8
    rcx = v4284;

    // 0x141cd07b3: mov rsi, r8
    rsi = v4284;

    // 0x141cd07c7: mov r10, r13
    r10 = v4273;

    // 0x141cd07ca: xor r10, r9
    r10 = v4313;

    // 0x141cd07d1: mov rcx, r10
    rcx = v4324;

    // 0x141cd07d8: mov rdx, r10
    rdx = v4324;

    // 0x141cd07df: shr rdx, cl
    rdx = v4339;

    // 0x141cd080a: mov r8, r13
    r8 = v4273;

    // 0x141cd080d: xor r8, rsi
    r8 = v4391;

    // 0x141cd0814: mov rcx, r8
    rcx = v4402;

    // 0x141cd081b: mov r9, r8
    r9 = v4402;

    // 0x141cd0840: mov r10, qword ptr [rbp - 0x80]
    r10 = v2809;

    // 0x141cd0847: mov r11, qword ptr [rbp - 8]
    r11 = v2837;

    // 0x141cd085c: sub r8, rax
    r8 = v4486;

    // 0x141cd085f: imul r8, rsi
    r8 = v4488;

    // 0x141cd0873: mov rdi, r13
    rdi = v4273;

    // 0x141cd0876: xor rdi, rsi
    rdi = v4509;

    // 0x141cd087d: mov rcx, rdi
    rcx = v4520;

    // 0x141cd0884: mov r9, rdi
    r9 = v4520;

    // 0x141cd0895: mov rdi, r11
    rdi = v4466;

    // 0x141cd08ba: mov r11, rsi
    r11 = v4592;

    // 0x141cd08cb: mov rdi, r13
    rdi = v4273;

    // 0x141cd08ce: xor rdi, rsi
    rdi = v4612;

    // 0x141cd08d5: mov rcx, rdi
    rcx = v4623;

    // 0x141cd08dc: mov r9, rdi
    r9 = v4623;

    // 0x141cd08f0: add r8, rax
    r8 = v4496;

    // 0x141cd0907: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2054;

    // 0x141cd0915: mov rdx, rcx
    rdx = v4700;

    // 0x141cd0918: mov r9, rcx
    r9 = v4700;

    // 0x141cd091b: xor rdx, rax
    rdx = t13;

    // 0x141cd091e: imul rdx, rax
    rdx = t14;

    // 0x141cd0922: mov rcx, rdx
    rcx = v4715;

    // 0x141cd0925: shr rcx, 0x3c
    rcx = t15;

    // 0x141cd0929: mov rsi, rdx
    rsi = v4715;

    // 0x141cd092c: shr rsi, 0x20
    rsi = t16;

    // 0x141cd0930: shr rsi, cl
    rsi = t17;

    // 0x141cd0933: add r12, r8
    r12 = v4670;

    // 0x141cd0936: xor rsi, rdx
    rsi = t18;

    // 0x141cd0939: imul rsi, rax
    rsi = t19;

    // 0x141cd0947: mov rdi, r9
    rdi = v4706;

    // 0x141cd094a: xor rdi, rdx
    rdi = t20;

    // 0x141cd094d: imul rdi, rdx
    rdi = t21;

    // 0x141cd0951: mov rcx, rdi
    rcx = v4774;

    // 0x141cd0954: shr rcx, 0x3c
    rcx = t22;

    // 0x141cd0958: mov rax, rdi
    rax = v4774;

    // 0x141cd095b: shr rax, 0x20
    rax = t23;

    // 0x141cd095f: shr rax, cl
    rax = t24;

    // 0x141cd0962: xor rax, rdi
    rax = t25;

    // 0x141cd0965: imul rax, rdx
    rax = t26;

    // 0x141cd0969: xor rsi, rax
    rsi = t27;

    // 0x141cd0976: xor rdx, rsi
    rdx = t28;

    // 0x141cd0983: mov r8, r9
    r8 = v4706;

    // 0x141cd0986: xor r8, rdi
    r8 = t29;

    // 0x141cd0989: imul r8, rdi
    r8 = t30;

    // 0x141cd098d: mov rcx, r8
    rcx = v4841;

    // 0x141cd0990: shr rcx, 0x3c
    rcx = t31;

    // 0x141cd0994: mov rsi, r8
    rsi = v4841;

    // 0x141cd0997: shr rsi, 0x20
    rsi = t32;

    // 0x141cd099b: shr rsi, cl
    rsi = t33;

    // 0x141cd099e: xor rsi, r8
    rsi = t34;

    // 0x141cd09a1: imul rsi, rdi
    rsi = t35;

    // 0x141cd09a5: xor rsi, rax
    rsi = t36;

    // 0x141cd09b2: mov r8, r9
    r8 = v4706;

    // 0x141cd09b5: mov r11, r9
    r11 = v4706;

    // 0x141cd09bf: xor r8, rdi
    r8 = t37;

    // 0x141cd09c2: imul r8, rdi
    r8 = t38;

    // 0x141cd09c6: mov rcx, r8
    rcx = v4912;

    // 0x141cd09c9: shr rcx, 0x3c
    rcx = t39;

    // 0x141cd09cd: mov r9, r8
    r9 = v4912;

    // 0x141cd09d0: shr r9, 0x20
    r9 = t40;

    // 0x141cd09d4: shr r9, cl
    r9 = t41;

    // 0x141cd09e1: xor rcx, rsi
    rcx = t42;

    // 0x141cd09e4: or rcx, rdx
    rcx = t43;

    // 0x141cd09e7: xor r9, r8
    r9 = t44;

    // 0x141cd09ea: imul r9, rdi
    r9 = t45;

    // 0x141cd09ee: xor r9, rax
    r9 = t46;

    // 0x141cd09fb: xor rdx, r9
    rdx = t47;

    // 0x141cd09fe: mov r8, r14
    r8 = v3855;

    // 0x141cd0a22: mov r10, rdi
    r10 = v5018;

    // 0x141cd0a27: or rdx, rcx
    rdx = t48;

    // 0x141cd0a2a: sete sil
    rsi = t49;

    // 0x141cd0a2e: mov r9, rsi
    r9 = v5038;

    // 0x141cd0a3b: mov rsi, r11
    rsi = v4892;

    // 0x141cd0a3e: xor rsi, rdx
    rsi = t50;

    // 0x141cd0a41: imul rsi, rdx
    rsi = t51;

    // 0x141cd0a45: mov rcx, rsi
    rcx = v5053;

    // 0x141cd0a48: shr rcx, 0x3c
    rcx = t52;

    // 0x141cd0a4c: mov rdi, rsi
    rdi = v5053;

    // 0x141cd0a4f: shr rdi, 0x20
    rdi = t53;

    // 0x141cd0a53: shr rdi, cl
    rdi = t54;

    // 0x141cd0a60: xor rdi, rsi
    rdi = t55;

    // 0x141cd0a63: imul rdi, rdx
    rdi = t56;

    // 0x141cd0a67: xor rdi, rax
    rdi = t57;

    // 0x141cd0a6a: sub rdi, r12
    rdi = t58;

    // 0x141cd0a6d: sub rdi, r10
    rdi = v5118;

    // 0x141cd0a70: mov r11, r10
    r11 = v5022;

    // 0x141cd0a81: add rax, rdi
    rax = t59;

    // 0x141cd0a84: mov rbx, rax
    rbx = v5149;

    // 0x141cd0a91: mov rsi, r13
    rsi = v4273;

    // 0x141cd0a94: xor rsi, rdx
    rsi = v5159;

    // 0x141cd0a9b: mov rcx, rsi
    rcx = v5170;

    // 0x141cd0aa2: mov rax, rsi
    rax = v5170;

    // 0x141cd0ab6: mov r8, r13
    r8 = v4273;

    // 0x141cd0ab9: xor r8, rdi
    r8 = v5199;

    // 0x141cd0ac0: mov rcx, r8
    rcx = v5210;

    // 0x141cd0ac7: mov r10, r8
    r10 = v5210;

    // 0x141cd0af9: mov rdi, r13
    rdi = v4273;

    // 0x141cd0afc: xor rdi, rsi
    rdi = v5277;

    // 0x141cd0b03: mov rcx, rdi
    rcx = v5288;

    // 0x141cd0b0a: mov r8, rdi
    r8 = v5288;

    // 0x141cd0b35: mov r8, r13
    r8 = v4273;

    // 0x141cd0b38: xor r8, rdi
    r8 = v5344;

    // 0x141cd0b3f: mov rcx, r8
    rcx = v5355;

    // 0x141cd0b46: mov r10, r8
    r10 = v5355;

    // 0x141cd0b8a: mov rdx, r14
    rdx = v5449;

    // 0x141cd0b8d: xor rdx, rax
    rdx = v5451;

    // 0x141cd0b94: mov rcx, rdx
    rcx = v5462;

    // 0x141cd0b9b: mov r10, rdx
    r10 = v5462;

    // 0x141cd0bb2: mov r8, r14
    r8 = v5449;

    // 0x141cd0bb5: xor r8, rsi
    r8 = v5498;

    // 0x141cd0bbc: mov rcx, r8
    rcx = v5509;

    // 0x141cd0bc3: mov rdx, r8
    rdx = v5509;

    // 0x141cd0be5: mov rsi, r14
    rsi = v5449;

    // 0x141cd0be8: xor rsi, rax
    rsi = v5560;

    // 0x141cd0bef: mov rcx, rsi
    rcx = v5571;

    // 0x141cd0bf6: mov r8, rsi
    r8 = v5571;

    // 0x141cd0c24: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2980;

    // 0x141cd0c36: add rax, r12
    rax = v4744;

    // 0x141cd0c4a: or rsi, rcx
    rsi = v5602;

    // 0x141cd0c5a: mov r8, r14
    r8 = v5449;

    // 0x141cd0c5d: xor r8, rsi
    r8 = v5689;

    // 0x141cd0c64: mov rcx, r8
    rcx = v5700;

    // 0x141cd0c6b: mov r11, r8
    r11 = v5700;

    // 0x141cd0c75: mov rcx, r15
    rcx = v3832;

    // 0x141cd0c78: mov r15, qword ptr [r15]
    r15 = v2710;

    // 0x141cd0c82: mov r9, qword ptr [rcx + 8]
    r9 = v2048;

    // 0x141cd0c8d: mov r9, qword ptr [rcx + 0x88]
    r9 = v2058;

    // 0x141cd0c98: mov r9, qword ptr [rcx + 0x120]
    r9 = v2057;

    // 0x141cd0ca3: mov r9, qword ptr [rcx + 0x170]
    r9 = v2049;

    // 0x141cd0cbb: mov r13, qword ptr [rbp - 0x28]
    r13 = v3049;

    // 0x141cd0cbf: mov r9, qword ptr [rbp - 0x60]
    r9 = v3861;

    // 0x141cd0cce: mov rsi, rdi
    rsi = v5636;

    // 0x141cd0d01: xor r14, r8
    r14 = v5874;

    // 0x141cd0d08: mov rcx, r14
    rcx = v5883;

    // 0x141cd0d0f: mov rsi, r14
    rsi = v5883;

    // 0x141cd0d23: mov rcx, rsi
    rcx = v5923;

    // 0x141cd0d29: sub rcx, qword ptr [rbp - 0x40]
    rcx = v5932;

    // 0x141cd0d2d: sub rcx, qword ptr [rbp - 0x48]
    rcx = v5940;

    // 0x141cd0d31: sub rcx, rdx
    rcx = v5948;

    // 0x141cd0d44: add rax, rdx
    rax = v5974;

    // 0x141cd0d58: add rcx, r8
    rcx = v5992;

    // 0x141cd0d5f: mov r9, qword ptr [rbp - 8]
    r9 = v5757;

    // 0x141cd0d63: mov ecx, r9d
    rcx = t60;

    // 0x141cd0d66: and ecx, 0x4e388f17
    rcx = t61;

    // 0x141cd0d6c: add ecx, ecx
    rcx = t62;

    // 0x141cd0d78: lea rax, [r9 + rdx]
    rax = t63;

    // 0x141cd0d7c: mov r8, rax
    r8 = v6047;

    // 0x141cd0d7f: sub rax, rcx
    rax = t64;

    // 0x141cd0d8c: and r8, rcx
    r8 = t65;

    // 0x141cd0d8f: mov rbx, r9
    rbx = v6023;

    // 0x141cd0d92: shr rbx, 0x22
    rbx = t66;

    // 0x141cd0d96: shr r9, 0x21
    r9 = t67;

    // 0x141cd0d9a: and r9d, 0x1317c3d9
    r9 = t68;

    // 0x141cd0da4: adc ebx, 0
    rbx = t69;

    // 0x141cd0da7: and rax, rcx
    rax = t70;

    // 0x141cd0dad: sbb ebx, r9d
    rbx = t71;

    // 0x141cd0db0: add ebx, 0x98be1ec
    rbx = t72;

    // 0x141cd0db6: shl rbx, 0x22
    rbx = t73;

    // 0x141cd0dba: or rbx, rax
    rbx = t74;

    // 0x141cd0dbd: mov r11, qword ptr [rbp - 0x50]
    r11 = v4592;

    // 0x141cd0dc1: or r11, qword ptr [rbp - 0x58]
    r11 = v4468;

    // 0x141cd0dcf: mov r13, qword ptr [rbp - 0x38]
    r13 = v4135;

    // 0x141cd0dd6: mov r9, qword ptr [rbp - 0x90]
    r9 = v5638;

    // 0x141cd0dfe: add rax, rdx
    rax = v6200;

    // 0x141cd0e01: imul rax, r11
    rax = v6202;

    // 0x141cd0e19: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5005;

    // 0x141cd0e28: sub rdx, rax
    rdx = v6225;

    // 0x141cd0e38: mov rax, qword ptr [rbp - 0xb0]
    rax = v5082;

    // 0x141cd0e47: sub rdx, rcx
    rdx = v6260;

    // 0x141cd0e5f: or r9, rax
    r9 = v6278;

    // 0x141cd0e6c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2807;

    // 0x141cd0e70: mov rdi, rcx
    rdi = v6337;

    // 0x141cd0e77: mov r14, qword ptr [rbp - 0x88]
    r14 = v3295;

    // 0x141cd0e7e: add r14, rdi
    r14 = v6345;

    // 0x141cd0e81: imul r14, r11
    r14 = v6347;

    // 0x141cd0e88: add rdi, qword ptr [rbp - 0x68]
    rdi = t75;

    // 0x141cd0e8c: or r11, r10
    r11 = v6158;

    // 0x141cd0eb6: add r15, r14
    r15 = v6355;

    // 0x141cd0eb9: add r14, rdi
    r14 = v6355;

    // 0x141cd0ec5: sub rsi, qword ptr [rbp - 0x20]
    rsi = v6441;

    // 0x141cd0ed6: sub rdx, r12
    rdx = v6295;

    // 0x141cd0ef0: imul rcx, qword ptr [rbp - 8]
    rcx = t76;

    // 0x141cd0ef5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5856;

    // 0x141cd0f01: sub r10, r8
    r10 = v6433;

    // 0x141cd0f12: imul rsi, qword ptr [rbp - 0x30]
    rsi = t77;

    // 0x141cd0f23: or rdx, r9
    rdx = v6328;

    // 0x141cd0f26: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4706;

    // 0x141cd0f2d: mov r9, r14
    r9 = v6538;

    // 0x141cd0f30: sub r9, rbx
    r9 = t78;

    // 0x141cd0f33: imul r9, r11
    r9 = v6542;

    // 0x141cd0f37: mov rax, qword ptr [rbp - 0xa0]
    rax = v5744;

    // 0x141cd0f3e: sub rax, rbx
    rax = t79;

    // 0x141cd0f41: add rbx, r9
    rbx = t80;

    // 0x141cd0f44: sub rax, r9
    rax = t81;

    // 0x141cd0f4b: add rax, rbx
    rax = v6564;

    // 0x141cd0f4e: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2673;

    // 0x141cd0f52: mov r9, qword ptr [rbp - 0x28]
    r9 = v6004;

    // 0x141cd0f5d: or rdx, r11
    rdx = v6375;

    // 0x141cd0f6f: imul r9, rdx
    r9 = v6627;

    // 0x141cd0f88: imul r9, rdx
    r9 = v6654;

    // 0x141cd0f99: imul r11, r14
    r11 = v6538;

    // 0x141cd0fa1: add rcx, qword ptr [rbp - 8]
    rcx = v5757;

    // 0x141cd0fac: add rdi, r15
    rdi = v6409;

    // 0x141cd0faf: add rdi, r8
    rdi = v6704;

    // 0x141cd0fb2: add rdi, r10
    rdi = v6712;

    // 0x141cd0fbc: add rsi, qword ptr [rbp - 0x30]
    rsi = v5770;

    // 0x141cd0fd5: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5783;

    // 0x141cd0fdc: sub rdi, rax
    rdi = t82;

    // 0x141cd0fe9: add rcx, rdi
    rcx = t83;

    // 0x141cd0fec: imul rcx, rdx
    rcx = v6779;

    // 0x141cd0ffd: add rdx, rcx
    rdx = t84;

    // 0x141cd1007: mov rax, qword ptr [rbp - 0x38]
    rax = v4135;

    // 0x141cd1012: add rax, qword ptr [rbp - 0x20]
    rax = v6822;

    // 0x141cd1016: mov rcx, rax
    rcx = v6830;

    // 0x141cd1026: add rax, r13
    rax = v6842;

    // 0x141cd103f: add rax, qword ptr [rbp - 0xd0]
    rax = v2794;

    // 0x141cd104a: add rax, qword ptr [rbp - 0x50]
    rax = v6883;

    // 0x141cd104e: add rax, qword ptr [rbp - 0x48]
    rax = v6891;

    // 0x141cd1052: add rax, qword ptr [rbp - 0x40]
    rax = v6899;

    // 0x141cd1056: add rax, r12
    rax = v6907;

    // 0x141cd106a: mov r12, rbx
    r12 = v6592;

    // 0x141cd1074: pop rbp
    rbp = v2057;

    // 0x14046fa68: mov rsp, r12
    rsp = v6941;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6584;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6635;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6670;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6685;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6720;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6739;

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
    rdx = v6801;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046fa78: call qword ptr [rsp + 8]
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

    // 0x1403e4861: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14223f8af: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14223f8c0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141cd030a: push rbp
    *(uint8_t*)0x7fff001fee37 = t141;
    *(uint8_t*)0x7fff001fee36 = t142;
    *(uint8_t*)0x7fff001fee35 = t143;
    *(uint8_t*)0x7fff001fee34 = t144;
    *(uint8_t*)0x7fff001fee33 = t145;
    *(uint8_t*)0x7fff001fee32 = t146;
    *(uint8_t*)0x7fff001fee31 = t147;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cd0325: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2794;

    // 0x141cd0356: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x33782019a2d2c5d2;

    // 0x141cd035d: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2837;

    // 0x141cd038f: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xe5ef1d97e8cb4eb0;

    // 0x141cd0396: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2898;

    // 0x141cd03cb: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x92718dc5863f9d40;

    // 0x141cd03d1: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x6b;
    *(uint8_t*)0x7fff001fedb6 = 0xd1;
    *(uint8_t*)0x7fff001fedb5 = 0xa8;
    *(uint8_t*)0x7fff001fedb4 = 0xd5;
    *(uint8_t*)0x7fff001fedb3 = 0xf4;
    *(uint8_t*)0x7fff001fedb2 = 0x43;
    *(uint8_t*)0x7fff001fedb1 = 0xe9;
    *(uint64_t*)0x7fff001fedb0 = v2809;

    // 0x141cd03d9: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2980;

    // 0x141cd0407: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3049;

    // 0x141cd041b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3077;

    // 0x141cd04a7: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd04b0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd04ca: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x7d;
    *(uint8_t*)0x7fff001fedae = 0x42;
    *(uint8_t*)0x7fff001fedad = 0x8c;
    *(uint8_t*)0x7fff001fedac = 0x14;
    *(uint8_t*)0x7fff001fedab = 0x80;
    *(uint8_t*)0x7fff001fedaa = 0xa2;
    *(uint8_t*)0x7fff001feda9 = 0x1c;
    *(uint64_t*)0x7fff001feda8 = v3295;

    // 0x141cd04f2: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2807;

    // 0x141cd053b: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x141cd0554: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t169;
    *(uint8_t*)0x7fff001fee26 = t170;
    *(uint8_t*)0x7fff001fee25 = t171;
    *(uint8_t*)0x7fff001fee24 = t172;
    *(uint8_t*)0x7fff001fee23 = t173;
    *(uint8_t*)0x7fff001fee22 = t174;
    *(uint8_t*)0x7fff001fee21 = t175;
    *(uint64_t*)0x7fff001fee20 = v3470;

    // 0x141cd0567: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v3517;

    // 0x141cd0596: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3552;

    // 0x141cd05a8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t176;
    *(uint8_t*)0x7fff001fee26 = t177;
    *(uint8_t*)0x7fff001fee25 = t178;
    *(uint8_t*)0x7fff001fee24 = t179;
    *(uint8_t*)0x7fff001fee23 = t180;
    *(uint8_t*)0x7fff001fee22 = t181;
    *(uint8_t*)0x7fff001fee21 = t182;
    *(uint64_t*)0x7fff001fee20 = v3581;

    // 0x141cd05bd: cmp r10, r9
    *(bytes<0>*)<sym> = v3391;

    // 0x141cd05cd: cmp rdi, r9
    *(bytes<0>*)<sym> = v3448;

    // 0x141cd05e7: cmp r8, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = v3572;

    // 0x141cd05eb: adc r14d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t183;

    // 0x141cd05ff: cmp r8, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd060c: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t184;
    *(uint8_t*)0x7fff001fedce = t185;
    *(uint8_t*)0x7fff001fedcd = t186;
    *(uint8_t*)0x7fff001fedcc = t187;
    *(uint8_t*)0x7fff001fedcb = t188;
    *(uint8_t*)0x7fff001fedca = t189;
    *(uint8_t*)0x7fff001fedc9 = t190;
    *(uint64_t*)0x7fff001fedc8 = v3788;

    // 0x141cd062c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v3834;

    // 0x141cd063e: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3861;

    // 0x141cd06e7: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x3c;
    *(uint8_t*)0x7fff001fed6e = 0x37;
    *(uint8_t*)0x7fff001fed6d = 0x81;
    *(uint8_t*)0x7fff001fed6c = 0x77;
    *(uint8_t*)0x7fff001fed6b = 0xf7;
    *(uint8_t*)0x7fff001fed6a = 0xa0;
    *(uint8_t*)0x7fff001fed69 = 0x7c;
    *(uint64_t*)0x7fff001fed68 = v3890;

    // 0x141cd072d: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x43;
    *(uint8_t*)0x7fff001fedfe = 0x1d;
    *(uint8_t*)0x7fff001fedfd = 0x95;
    *(uint8_t*)0x7fff001fedfc = 0x24;
    *(uint8_t*)0x7fff001fedfb = 0xb2;
    *(uint8_t*)0x7fff001fedfa = 0xbd;
    *(uint8_t*)0x7fff001fedf9 = 0x35;
    *(uint64_t*)0x7fff001fedf8 = v4135;

    // 0x141cd0780: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfa9a4984f0f0c64e;

    // 0x141cd0790: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4251;

    // 0x141cd084e: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4468;

    // 0x141cd08a8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xea7e45b132b3ec34;

    // 0x141cd08bd: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4592;

    // 0x141cd09b8: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t191;
    *(uint8_t*)0x7fff001fed76 = t192;
    *(uint8_t*)0x7fff001fed75 = t193;
    *(uint8_t*)0x7fff001fed74 = t194;
    *(uint8_t*)0x7fff001fed73 = t195;
    *(uint8_t*)0x7fff001fed72 = t196;
    *(uint8_t*)0x7fff001fed71 = t197;
    *(uint64_t*)0x7fff001fed70 = v4706;

    // 0x141cd0a17: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5005;

    // 0x141cd0a59: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5082;

    // 0x141cd0a73: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v5022;

    // 0x141cd0b6e: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v5418;

    // 0x141cd0c2b: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5638;

    // 0x141cd0c7b: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x24;
    *(uint8_t*)0x7fff001fed9e = 0x36;
    *(uint8_t*)0x7fff001fed9d = 0xbb;
    *(uint8_t*)0x7fff001fed9c = 0xd3;
    *(uint8_t*)0x7fff001fed9b = 0x2;
    *(uint8_t*)0x7fff001fed9a = 0xe9;
    *(uint8_t*)0x7fff001fed99 = 0xf6;
    *(uint64_t*)0x7fff001fed98 = v5731;

    // 0x141cd0c86: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t198;
    *(uint8_t*)0x7fff001fed96 = t199;
    *(uint8_t*)0x7fff001fed95 = t200;
    *(uint8_t*)0x7fff001fed94 = t201;
    *(uint8_t*)0x7fff001fed93 = t202;
    *(uint8_t*)0x7fff001fed92 = t203;
    *(uint8_t*)0x7fff001fed91 = t204;
    *(uint64_t*)0x7fff001fed90 = v5744;

    // 0x141cd0c94: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t205;
    *(uint8_t*)0x7fff001fee2e = t206;
    *(uint8_t*)0x7fff001fee2d = t207;
    *(uint8_t*)0x7fff001fee2c = t208;
    *(uint8_t*)0x7fff001fee2b = t209;
    *(uint8_t*)0x7fff001fee2a = t210;
    *(uint8_t*)0x7fff001fee29 = t211;
    *(uint64_t*)0x7fff001fee28 = v5757;

    // 0x141cd0c9f: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t212;
    *(uint8_t*)0x7fff001fee06 = t213;
    *(uint8_t*)0x7fff001fee05 = t214;
    *(uint8_t*)0x7fff001fee04 = t215;
    *(uint8_t*)0x7fff001fee03 = t216;
    *(uint8_t*)0x7fff001fee02 = t217;
    *(uint8_t*)0x7fff001fee01 = t218;
    *(uint64_t*)0x7fff001fee00 = v5770;

    // 0x141cd0caa: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t219;
    *(uint8_t*)0x7fff001fed8e = t220;
    *(uint8_t*)0x7fff001fed8d = t221;
    *(uint8_t*)0x7fff001fed8c = t222;
    *(uint8_t*)0x7fff001fed8b = t223;
    *(uint8_t*)0x7fff001fed8a = t224;
    *(uint8_t*)0x7fff001fed89 = t225;
    *(uint64_t*)0x7fff001fed88 = v5783;

    // 0x141cd0cc3: mov qword ptr [rcx + r13], r9
    *(uint8_t*)0x7fff001ff00f = 0x7d;
    *(uint8_t*)0x7fff001ff00e = 0x42;
    *(uint8_t*)0x7fff001ff00d = 0x8c;
    *(uint8_t*)0x7fff001ff00c = 0x14;
    *(uint8_t*)0x7fff001ff00b = 0x80;
    *(uint8_t*)0x7fff001ff00a = 0xa2;
    *(uint8_t*)0x7fff001ff009 = 0x1c;
    *(uint64_t*)0x7fff001ff008 = v5800;

    // 0x141cd0ce1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd0cf3: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5856;

    // 0x141cd0d5b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x12;
    *(uint8_t*)0x7fff001fee0e = 0xfb;
    *(uint8_t*)0x7fff001fee0d = 0x10;
    *(uint8_t*)0x7fff001fee0c = 0x1c;
    *(uint8_t*)0x7fff001fee0b = 0xf3;
    *(uint8_t*)0x7fff001fee0a = 0x5a;
    *(uint8_t*)0x7fff001fee09 = 0x5;
    *(uint64_t*)0x7fff001fee08 = v6004;

    // 0x141cd0d63: mov ecx, r9d
    *(bytes<0>*)<sym> = t226;

    // 0x141cd0d66: and ecx, 0x4e388f17
    *(bytes<0>*)<sym> = t227;

    // 0x141cd0d6c: add ecx, ecx
    *(bytes<0>*)<sym> = t228;

    // 0x141cd0d9a: and r9d, 0x1317c3d9
    *(bytes<0>*)<sym> = t229;

    // 0x141cd0da1: cmp r8, rdx
    *(bytes<0>*)<sym> = t230;

    // 0x141cd0da4: adc ebx, 0
    *(bytes<0>*)<sym> = t231;

    // 0x141cd0daa: cmp r8, rax
    *(bytes<0>*)<sym> = t232;

    // 0x141cd0dad: sbb ebx, r9d
    *(bytes<0>*)<sym> = t233;

    // 0x141cd0db0: add ebx, 0x98be1ec
    *(bytes<0>*)<sym> = t234;

    // 0x141cd0de1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6179;

    // 0x141cd0e05: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xaf;
    *(uint8_t*)0x7fff001fedde = 0x71;
    *(uint8_t*)0x7fff001feddd = 0x11;
    *(uint8_t*)0x7fff001feddc = 0xa;
    *(uint8_t*)0x7fff001feddb = 0xd4;
    *(uint8_t*)0x7fff001fedda = 0x8f;
    *(uint8_t*)0x7fff001fedd9 = 0xaa;
    *(uint64_t*)0x7fff001fedd8 = v6210;

    // 0x141cd0e24: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6245;

    // 0x141cd0e43: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6280;

    // 0x141cd0e5b: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6313;

    // 0x141cd0f56: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fee47 = 0x12;
    *(uint8_t*)0x7fff001fee46 = 0xfb;
    *(uint8_t*)0x7fff001fee45 = 0x10;
    *(uint8_t*)0x7fff001fee44 = 0x1c;
    *(uint8_t*)0x7fff001fee43 = 0xf3;
    *(uint8_t*)0x7fff001fee42 = 0x5a;
    *(uint8_t*)0x7fff001fee41 = 0x5;
    *(uint64_t*)0x7fff001fee40 = v6594;

    // 0x141cd0f59: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t235;
    *(uint8_t*)0x7fff001fee4e = t236;
    *(uint8_t*)0x7fff001fee4d = t237;
    *(uint8_t*)0x7fff001fee4c = t238;
    *(uint8_t*)0x7fff001fee4b = t239;
    *(uint8_t*)0x7fff001fee4a = t240;
    *(uint8_t*)0x7fff001fee49 = t241;
    *(uint64_t*)0x7fff001fee48 = v6584;

    // 0x141cd0f7a: mov qword ptr [rbx + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6635;

    // 0x141cd0f9d: mov qword ptr [rbx + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t242;
    *(uint8_t*)0x7fff001fee96 = t243;
    *(uint8_t*)0x7fff001fee95 = t244;
    *(uint8_t*)0x7fff001fee94 = t245;
    *(uint8_t*)0x7fff001fee93 = t246;
    *(uint8_t*)0x7fff001fee92 = t247;
    *(uint8_t*)0x7fff001fee91 = t248;
    *(uint64_t*)0x7fff001fee90 = v6670;

    // 0x141cd0fa5: mov qword ptr [rbx + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t249;
    *(uint8_t*)0x7fff001feece = t250;
    *(uint8_t*)0x7fff001feecd = t251;
    *(uint8_t*)0x7fff001feecc = t252;
    *(uint8_t*)0x7fff001feecb = t253;
    *(uint8_t*)0x7fff001feeca = t254;
    *(uint8_t*)0x7fff001feec9 = t255;
    *(uint64_t*)0x7fff001feec8 = v6685;

    // 0x141cd0fb5: mov qword ptr [rbx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x7d;
    *(uint8_t*)0x7fff001fef36 = 0x42;
    *(uint8_t*)0x7fff001fef35 = 0x8c;
    *(uint8_t*)0x7fff001fef34 = 0x14;
    *(uint8_t*)0x7fff001fef33 = 0x80;
    *(uint8_t*)0x7fff001fef32 = 0xa2;
    *(uint8_t*)0x7fff001fef31 = 0x1c;
    *(uint64_t*)0x7fff001fef30 = v6720;

    // 0x141cd0fc0: mov qword ptr [rbx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t256;
    *(uint8_t*)0x7fff001fef66 = t257;
    *(uint8_t*)0x7fff001fef65 = t258;
    *(uint8_t*)0x7fff001fef64 = t259;
    *(uint8_t*)0x7fff001fef63 = t260;
    *(uint8_t*)0x7fff001fef62 = t261;
    *(uint8_t*)0x7fff001fef61 = t262;
    *(uint64_t*)0x7fff001fef60 = v6739;

    // 0x141cd1000: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t263;
    *(uint8_t*)0x7fff001fefb6 = t264;
    *(uint8_t*)0x7fff001fefb5 = t265;
    *(uint8_t*)0x7fff001fefb4 = t266;
    *(uint8_t*)0x7fff001fefb3 = t267;
    *(uint8_t*)0x7fff001fefb2 = t268;
    *(uint8_t*)0x7fff001fefb1 = t269;
    *(uint64_t*)0x7fff001fefb0 = v6801;

    // 0x141cd1029: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x99;
    *(uint8_t*)0x7fff001fefde = 0xc4;
    *(uint8_t*)0x7fff001fefdd = 0xd0;
    *(uint8_t*)0x7fff001fefdc = 0xd4;
    *(uint8_t*)0x7fff001fefdb = 0x69;
    *(uint8_t*)0x7fff001fefda = 0x7c;
    *(uint8_t*)0x7fff001fefd9 = 0x20;
    *(uint64_t*)0x7fff001fefd8 = v6850;

    // 0x14046fa6b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xfa;
    *(uint64_t*)0x7fff001fee38 = 0x14046fa70;

    // 0x14046fa78: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xfa;
    *(uint64_t*)0x7fff001feff8 = 0x14046fa7c;

    // 0x7d428c1480a23516: add byte ptr [rax], al
    *(uint8_t*)0x7d428c1480a21cd4 = 0x28;
```
