# Devirtualized pseudocode — chain bdll_180395386

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180395386` |
| seed | `0x473399582c6bde24` |
| insns_emulated | `961` |
| expected_insns | `869` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 859 |
| raw mem_writes | 1102 |
| stmts after lifting | 1961 |
| constant-only writes before fold | 1243 |
| constant-only writes after fold  | 1243 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 563 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x4a08c345157f8ee3
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2914 - v2910)
    t2 = (v3234 - v2943)
    t3 = (v3654 - v3036)
    t4 = (v3656 - v3672)
    t5 = (v3687 + v3679)
    t6 = (v3672 + v3036)
    t7 = (v4678 ^ v4674)
    t8 = (v4680 * v4674)
    t9 = (v4691 >> 0x3c)
   t10 = (v4700 >> 0x20)
   t11 = (v4702 >> (zext<64>(extract<7:0>(v4693)) & 0x3f))
   t12 = (v4709 ^ v4687)
   t13 = (v4725 ^ v4723)
   t14 = (v4727 * v4723)
   t15 = (v4738 >> 0x3c)
   t16 = (v4747 >> 0x20)
   t17 = (v4749 >> (zext<64>(extract<7:0>(v4740)) & 0x3f))
   t18 = (v4716 * v4674)
   t19 = (v4756 ^ v4734)
   t20 = (v4767 * v4723)
   t21 = (v4774 ^ v4763)
   t22 = (v4787 ^ v4785)
   t23 = (v4789 * v4785)
   t24 = (v4800 >> 0x3c)
   t25 = (v4809 >> 0x20)
   t26 = (v4811 >> (zext<64>(extract<7:0>(v4802)) & 0x3f))
   t27 = (v4825 ^ v4778)
   t28 = (v4818 ^ v4796)
   t29 = (v4834 * v4785)
   t30 = (v4841 ^ v4763)
   t31 = (v4852 ^ v4845)
   t32 = (v4854 | v4827)
   t33 = (v4870 ^ v4868)
   t34 = (v4872 * v4868)
   t35 = (v4883 >> 0x3c)
   t36 = (v4892 >> 0x20)
   t37 = (v4894 >> (zext<64>(extract<7:0>(v4885)) & 0x3f))
   t38 = (v4901 ^ v4879)
   t39 = (v4908 * v4868)
   t40 = (v4915 ^ v4763)
   t41 = (v4926 ^ v4919)
   t42 = (v4928 | v4861)
   t43 = concat(0x0, ((v4987 == 1) ? 0x1 : 0x0))
   t44 = (v5010 ^ v5008)
   t45 = (v5012 * v5008)
   t46 = (v5023 >> 0x3c)
   t47 = (v5032 >> 0x20)
   t48 = (v5034 >> (zext<64>(extract<7:0>(v5025)) & 0x3f))
   t49 = (v5041 ^ v5019)
   t50 = (v5072 * v5008)
   t51 = (v5079 ^ v4763)
   t52 = (v5146 + v5098)
   t53 = (v6192 - v6174)
   t54 = (v6194 - v6107)
   t55 = (v6210 + v6202)
   t56 = (v6220 - v6222)
   t57 = (v6268 + v6184)
   t58 = (v6184 - v6222)
   t59 = (v6439 - v6441)
   t60 = (v6443 + v6451)
   t61 = (v6682 - v6475)
   t62 = (v6684 - v6477)
   t63 = (v6702 + v6700)
   t64 = (v6483 + v6712)
   t65 = (v6779 - v6781)
   t66 = (v6803 - v6795)
   t67 = (v6887 - v6849)
   t68 = (v7318 * v7316)
   t69 = (v7324 >> 0x20)
   t70 = (v7333 >> 0x3c)
   t71 = (v7326 >> (zext<64>(extract<7:0>(v7335)) & 0x3f))
   t72 = (v7342 ^ v7320)
   t73 = (v7349 * v7316)
   t74 = (v7356 ^ v7314)
   t75 = (v7367 * v7360)
   t76 = (v7373 ^ v7369)
   t77 = (v7360 * v7390)
   t78 = (v7396 ^ v7392)
   t79 = (v7415 * v7312)
   t80 = extract<127:64>((zext<?>(v7415) * 0xef3dcba3))
   t81 = extract<63:0>(bvudiv(concat(v7418, v7417), 0x0))
   t82 = extract<63:0>(bvurem(concat(v7418, v7417), 0x0))
   t83 = extract<63:56>(v2059)
   t84 = extract<55:48>(v2059)
   t85 = extract<47:40>(v2059)
   t86 = extract<39:32>(v2059)
   t87 = extract<31:24>(v2059)
   t88 = extract<23:16>(v2059)
   t89 = extract<15:8>(v2059)
   t90 = extract<63:56>(v2050)
   t91 = extract<55:48>(v2050)
   t92 = extract<47:40>(v2050)
   t93 = extract<39:32>(v2050)
   t94 = extract<31:24>(v2050)
   t95 = extract<23:16>(v2050)
   t96 = extract<15:8>(v2050)
   t97 = extract<63:56>(v2056)
   t98 = extract<55:48>(v2056)
   t99 = extract<47:40>(v2056)
  t100 = extract<39:32>(v2056)
  t101 = extract<31:24>(v2056)
  t102 = extract<23:16>(v2056)
  t103 = extract<15:8>(v2056)
  t104 = extract<63:56>(v2048)
  t105 = extract<55:48>(v2048)
  t106 = extract<47:40>(v2048)
  t107 = extract<39:32>(v2048)
  t108 = extract<31:24>(v2048)
  t109 = extract<23:16>(v2048)
  t110 = extract<15:8>(v2048)
  t111 = extract<63:56>(v2049)
  t112 = extract<55:48>(v2049)
  t113 = extract<47:40>(v2049)
  t114 = extract<39:32>(v2049)
  t115 = extract<31:24>(v2049)
  t116 = extract<23:16>(v2049)
  t117 = extract<15:8>(v2049)
  t118 = extract<63:56>(v2055)
  t119 = extract<55:48>(v2055)
  t120 = extract<47:40>(v2055)
  t121 = extract<39:32>(v2055)
  t122 = extract<31:24>(v2055)
  t123 = extract<23:16>(v2055)
  t124 = extract<15:8>(v2055)
  t125 = extract<63:56>(v2054)
  t126 = extract<55:48>(v2054)
  t127 = extract<47:40>(v2054)
  t128 = extract<39:32>(v2054)
  t129 = extract<31:24>(v2054)
  t130 = extract<23:16>(v2054)
  t131 = extract<15:8>(v2054)
  t132 = extract<63:56>(v2051)
  t133 = extract<55:48>(v2051)
  t134 = extract<47:40>(v2051)
  t135 = extract<39:32>(v2051)
  t136 = extract<31:24>(v2051)
  t137 = extract<23:16>(v2051)
  t138 = extract<15:8>(v2051)
  t139 = extract<63:56>(v2247)
  t140 = extract<55:48>(v2247)
  t141 = extract<47:40>(v2247)
  t142 = extract<39:32>(v2247)
  t143 = extract<31:24>(v2247)
  t144 = extract<23:16>(v2247)
  t145 = extract<15:8>(v2247)
  t146 = extract<63:56>(v2058)
  t147 = extract<55:48>(v2058)
  t148 = extract<47:40>(v2058)
  t149 = extract<39:32>(v2058)
  t150 = extract<31:24>(v2058)
  t151 = extract<23:16>(v2058)
  t152 = extract<15:8>(v2058)
  t153 = extract<63:56>(v2053)
  t154 = extract<55:48>(v2053)
  t155 = extract<47:40>(v2053)
  t156 = extract<39:32>(v2053)
  t157 = extract<31:24>(v2053)
  t158 = extract<23:16>(v2053)
  t159 = extract<15:8>(v2053)
  t160 = extract<63:56>(v2057)
  t161 = extract<55:48>(v2057)
  t162 = extract<47:40>(v2057)
  t163 = extract<39:32>(v2057)
  t164 = extract<31:24>(v2057)
  t165 = extract<23:16>(v2057)
  t166 = extract<15:8>(v2057)
  t167 = extract<63:56>(v2805)
  t168 = extract<55:48>(v2805)
  t169 = extract<47:40>(v2805)
  t170 = extract<39:32>(v2805)
  t171 = extract<31:24>(v2805)
  t172 = extract<23:16>(v2805)
  t173 = extract<15:8>(v2805)
  t174 = extract<63:56>(v2818)
  t175 = extract<55:48>(v2818)
  t176 = extract<47:40>(v2818)
  t177 = extract<39:32>(v2818)
  t178 = extract<31:24>(v2818)
  t179 = extract<23:16>(v2818)
  t180 = extract<15:8>(v2818)
  t181 = extract<63:56>(v2833)
  t182 = extract<55:48>(v2833)
  t183 = extract<47:40>(v2833)
  t184 = extract<39:32>(v2833)
  t185 = extract<31:24>(v2833)
  t186 = extract<23:16>(v2833)
  t187 = extract<15:8>(v2833)
  t188 = extract<63:56>(v2846)
  t189 = extract<55:48>(v2846)
  t190 = extract<47:40>(v2846)
  t191 = extract<39:32>(v2846)
  t192 = extract<31:24>(v2846)
  t193 = extract<23:16>(v2846)
  t194 = extract<15:8>(v2846)
  t195 = extract<63:56>(v2910)
  t196 = extract<55:48>(v2910)
  t197 = extract<47:40>(v2910)
  t198 = extract<39:32>(v2910)
  t199 = extract<31:24>(v2910)
  t200 = extract<23:16>(v2910)
  t201 = extract<15:8>(v2910)
  t202 = extract<63:56>(v2945)
  t203 = extract<55:48>(v2945)
  t204 = extract<47:40>(v2945)
  t205 = extract<39:32>(v2945)
  t206 = extract<31:24>(v2945)
  t207 = extract<23:16>(v2945)
  t208 = extract<15:8>(v2945)
  t209 = extract<63:56>(v2971)
  t210 = extract<55:48>(v2971)
  t211 = extract<47:40>(v2971)
  t212 = extract<39:32>(v2971)
  t213 = extract<31:24>(v2971)
  t214 = extract<23:16>(v2971)
  t215 = extract<15:8>(v2971)
  t216 = extract<63:56>(v2997)
  t217 = extract<55:48>(v2997)
  t218 = extract<47:40>(v2997)
  t219 = extract<39:32>(v2997)
  t220 = extract<31:24>(v2997)
  t221 = extract<23:16>(v2997)
  t222 = extract<15:8>(v2997)
  t223 = extract<63:56>(v3010)
  t224 = extract<55:48>(v3010)
  t225 = extract<47:40>(v3010)
  t226 = extract<39:32>(v3010)
  t227 = extract<31:24>(v3010)
  t228 = extract<23:16>(v3010)
  t229 = extract<15:8>(v3010)
  t230 = extract<63:56>(v2943)
  t231 = extract<55:48>(v2943)
  t232 = extract<47:40>(v2943)
  t233 = extract<39:32>(v2943)
  t234 = extract<31:24>(v2943)
  t235 = extract<23:16>(v2943)
  t236 = extract<15:8>(v2943)
  t237 = extract<63:56>(v6418)
  t238 = extract<55:48>(v6418)
  t239 = extract<47:40>(v6418)
  t240 = extract<39:32>(v6418)
  t241 = extract<31:24>(v6418)
  t242 = extract<23:16>(v6418)
  t243 = extract<15:8>(v6418)
  t244 = extract<63:56>(v6716)
  t245 = extract<55:48>(v6716)
  t246 = extract<47:40>(v6716)
  t247 = extract<39:32>(v6716)
  t248 = extract<31:24>(v6716)
  t249 = extract<23:16>(v6716)
  t250 = extract<15:8>(v6716)
  t251 = extract<63:56>(v6272)
  t252 = extract<55:48>(v6272)
  t253 = extract<47:40>(v6272)
  t254 = extract<39:32>(v6272)
  t255 = extract<31:24>(v6272)
  t256 = extract<23:16>(v6272)
  t257 = extract<15:8>(v6272)
  t258 = extract<63:56>(v7240)
  t259 = extract<55:48>(v7240)
  t260 = extract<47:40>(v7240)
  t261 = extract<39:32>(v7240)
  t262 = extract<31:24>(v7240)
  t263 = extract<23:16>(v7240)
  t264 = extract<15:8>(v7240)
  t265 = extract<63:56>(v7198)
  t266 = extract<55:48>(v7198)
  t267 = extract<47:40>(v7198)
  t268 = extract<39:32>(v7198)
  t269 = extract<31:24>(v7198)
  t270 = extract<23:16>(v7198)
  t271 = extract<15:8>(v7198)
  t272 = extract<63:56>(v7232)
  t273 = extract<55:48>(v7232)
  t274 = extract<47:40>(v7232)
  t275 = extract<39:32>(v7232)
  t276 = extract<31:24>(v7232)
  t277 = extract<23:16>(v7232)
  t278 = extract<15:8>(v7232)
  t279 = (v7226 & v7375)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814c3e38: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180eb2ead: mov rbp, rsp
    rbp = v2770;

    // 0x180eb2eb7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180eb2ec2: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180eb2ece: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180eb2ed7: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x180eb2edc: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180eb2ee8: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180eb2ef7: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180eb2f2a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180eb2f39: mov rax, rsi
    rax = v2912;

    // 0x180eb2f3c: mov rbx, rsi
    rbx = v2912;

    // 0x180eb2f3f: sub rax, rcx
    rax = t1;

    // 0x180eb2f42: mov rsi, rcx
    rsi = v2910;

    // 0x180eb2f50: mov r14, qword ptr [r12 + 0xa0]
    r14 = v2055;

    // 0x180eb2f58: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180eb2f64: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180eb2f70: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180eb2f8e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180eb2f9a: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180eb2fa9: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x180eb2fb5: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180eb2fd1: mov r9, rax
    r9 = v3038;

    // 0x180eb2fec: or rsi, r9
    rsi = v3053;

    // 0x180eb300e: or rdi, rax
    rdi = v3140;

    // 0x180eb302e: mov rax, rbx
    rax = v2916;

    // 0x180eb3056: mov rax, rbx
    rax = v2916;

    // 0x180eb3060: sub rax, r14
    rax = t2;

    // 0x180eb307b: mov rsi, rbx
    rsi = v2916;

    // 0x180eb3092: add rdi, rax
    rdi = v3279;

    // 0x180eb30e5: mov r9, r15
    r9 = v2859;

    // 0x180eb3110: add rax, rsi
    rax = v3375;

    // 0x180eb3134: mov r15, r8
    r15 = v3432;

    // 0x180eb315f: sub rsi, rdi
    rsi = v3514;

    // 0x180eb3179: add rax, rdi
    rax = v3540;

    // 0x180eb3184: add rax, r8
    rax = v3559;

    // 0x180eb31b5: add rdi, r8
    rdi = v3619;

    // 0x180eb31c6: mov r13, rbx
    r13 = v2916;

    // 0x180eb31c9: mov rsi, rbx
    rsi = v2916;

    // 0x180eb31cc: sub rsi, rcx
    rsi = t3;

    // 0x180eb31cf: mov rdi, rdx
    rdi = v2908;

    // 0x180eb31e3: sub rsi, rbx
    rsi = t4;

    // 0x180eb31f0: add r8, rsi
    r8 = t5;

    // 0x180eb31f3: mov rax, qword ptr [rdi + rcx]
    rax = v3226;

    // 0x180eb31f7: add rbx, rcx
    rbx = t6;

    // 0x180eb31fe: add rbx, r8
    rbx = v3699;

    // 0x180eb3201: mov rcx, r11
    rcx = v2831;

    // 0x180eb323c: add r13, rdi
    r13 = v3652;

    // 0x180eb3243: sub rsi, rdi
    rsi = v3776;

    // 0x180eb3250: mov r8, rax
    r8 = v3697;

    // 0x180eb325a: mov rcx, r8
    rcx = v3826;

    // 0x180eb3261: mov r9, r8
    r9 = v3826;

    // 0x180eb327f: mov r11, r9
    r11 = v3872;

    // 0x180eb328c: mov r8, rax
    r8 = v3697;

    // 0x180eb3296: mov rcx, r8
    rcx = v3889;

    // 0x180eb329d: mov rsi, r8
    rsi = v3889;

    // 0x180eb32b1: mov r10, rax
    r10 = v3697;

    // 0x180eb32bb: mov rcx, r10
    rcx = v3929;

    // 0x180eb32c9: mov r12, r10
    r12 = v3929;

    // 0x180eb3302: mov r8, rax
    r8 = v3697;

    // 0x180eb330c: mov rcx, r8
    rcx = v4029;

    // 0x180eb3313: mov r10, r8
    r10 = v4029;

    // 0x180eb3367: mov rcx, rax
    rcx = v4142;

    // 0x180eb336e: mov r12, rax
    r12 = v4142;

    // 0x180eb33a8: mov r13, qword ptr [rbp - 0x70]
    r13 = v3023;

    // 0x180eb33ac: mov r9, r13
    r9 = v4223;

    // 0x180eb33af: xor r9, rsi
    r9 = v4221;

    // 0x180eb33b6: mov rcx, r9
    rcx = v4234;

    // 0x180eb33bd: mov r8, r9
    r8 = v4234;

    // 0x180eb33d4: mov r12, r13
    r12 = v4223;

    // 0x180eb33d7: xor r12, r10
    r12 = v4270;

    // 0x180eb33de: mov rcx, r12
    rcx = v4281;

    // 0x180eb33e5: mov r9, r12
    r9 = v4281;

    // 0x180eb3407: mov r10, r13
    r10 = v4223;

    // 0x180eb340a: xor r10, rsi
    r10 = v4332;

    // 0x180eb3411: mov rcx, r10
    rcx = v4343;

    // 0x180eb3418: mov r12, r10
    r12 = v4343;

    // 0x180eb344a: mov r14, qword ptr [rbp - 0x50]
    r14 = v3391;

    // 0x180eb3461: sub r9, rdi
    r9 = v4434;

    // 0x180eb3479: mov r12, r13
    r12 = v4223;

    // 0x180eb347c: mov rax, r13
    rax = v4223;

    // 0x180eb347f: xor r12, r10
    r12 = v4457;

    // 0x180eb3486: mov rcx, r12
    rcx = v4470;

    // 0x180eb348d: mov r13, r12
    r13 = v4470;

    // 0x180eb34b7: mov r13, rsi
    r13 = v4541;

    // 0x180eb34c7: mov r12, rax
    r12 = v4461;

    // 0x180eb34ca: xor r12, r10
    r12 = v4547;

    // 0x180eb34d1: mov rcx, r12
    rcx = v4558;

    // 0x180eb34d8: mov rax, r12
    rax = v4558;

    // 0x180eb34f7: add r9, rdi
    r9 = v4408;

    // 0x180eb34fa: mov rcx, rax
    rcx = v4616;

    // 0x180eb34fd: sub rcx, r9
    rcx = v4642;

    // 0x180eb3511: add r11, r9
    r11 = v4634;

    // 0x180eb351e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2945;

    // 0x180eb3522: mov r9, rdx
    r9 = v4676;

    // 0x180eb3525: xor r9, rdi
    r9 = t7;

    // 0x180eb3528: imul r9, rdi
    r9 = t8;

    // 0x180eb352c: mov rcx, r9
    rcx = v4687;

    // 0x180eb352f: shr rcx, 0x3c
    rcx = t9;

    // 0x180eb3533: mov r8, r9
    r8 = v4687;

    // 0x180eb3536: shr r8, 0x20
    r8 = t10;

    // 0x180eb353a: shr r8, cl
    r8 = t11;

    // 0x180eb353d: xor r8, r9
    r8 = t12;

    // 0x180eb354a: mov r12, rdx
    r12 = v4676;

    // 0x180eb354d: xor r12, r10
    r12 = t13;

    // 0x180eb3550: imul r12, r10
    r12 = t14;

    // 0x180eb3554: mov rcx, r12
    rcx = v4734;

    // 0x180eb3557: shr rcx, 0x3c
    rcx = t15;

    // 0x180eb355b: mov r9, r12
    r9 = v4734;

    // 0x180eb355e: shr r9, 0x20
    r9 = t16;

    // 0x180eb3562: shr r9, cl
    r9 = t17;

    // 0x180eb3565: imul r8, rdi
    r8 = t18;

    // 0x180eb3569: xor r9, r12
    r9 = t19;

    // 0x180eb356c: imul r9, r10
    r9 = t20;

    // 0x180eb3570: xor r9, r8
    r9 = t21;

    // 0x180eb357d: mov r10, rdx
    r10 = v4676;

    // 0x180eb3580: xor r10, rdi
    r10 = t22;

    // 0x180eb3583: imul r10, rdi
    r10 = t23;

    // 0x180eb3587: mov rcx, r10
    rcx = v4796;

    // 0x180eb358a: shr rcx, 0x3c
    rcx = t24;

    // 0x180eb358e: mov r12, r10
    r12 = v4796;

    // 0x180eb3591: shr r12, 0x20
    r12 = t25;

    // 0x180eb3595: shr r12, cl
    r12 = t26;

    // 0x180eb35a2: xor rcx, r9
    rcx = t27;

    // 0x180eb35a5: xor r12, r10
    r12 = t28;

    // 0x180eb35a8: imul r12, rdi
    r12 = t29;

    // 0x180eb35ac: xor r12, r8
    r12 = t30;

    // 0x180eb35b9: xor r9, r12
    r9 = t31;

    // 0x180eb35bc: or r9, rcx
    r9 = t32;

    // 0x180eb35c9: mov r10, rdx
    r10 = v4676;

    // 0x180eb35cc: xor r10, rdi
    r10 = t33;

    // 0x180eb35cf: imul r10, rdi
    r10 = t34;

    // 0x180eb35d3: mov rcx, r10
    rcx = v4879;

    // 0x180eb35d6: shr rcx, 0x3c
    rcx = t35;

    // 0x180eb35da: mov r12, r10
    r12 = v4879;

    // 0x180eb35dd: shr r12, 0x20
    r12 = t36;

    // 0x180eb35e1: shr r12, cl
    r12 = t37;

    // 0x180eb35e4: xor r12, r10
    r12 = t38;

    // 0x180eb35e7: imul r12, rdi
    r12 = t39;

    // 0x180eb35eb: xor r12, r8
    r12 = t40;

    // 0x180eb35f8: xor rcx, r12
    rcx = t41;

    // 0x180eb35fb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3432;

    // 0x180eb3602: mov r12, r14
    r12 = v4412;

    // 0x180eb3612: sub rdi, r11
    rdi = v4948;

    // 0x180eb3623: or rcx, r9
    rcx = t42;

    // 0x180eb3638: sete al
    rax = t43;

    // 0x180eb363b: mov rbx, rax
    rbx = v5004;

    // 0x180eb3648: mov r10, rdx
    r10 = v4676;

    // 0x180eb364b: xor r10, r9
    r10 = t44;

    // 0x180eb364e: imul r10, r9
    r10 = t45;

    // 0x180eb3652: mov rcx, r10
    rcx = v5019;

    // 0x180eb3655: shr rcx, 0x3c
    rcx = t46;

    // 0x180eb3659: mov rax, r10
    rax = v5019;

    // 0x180eb365c: shr rax, 0x20
    rax = t47;

    // 0x180eb3660: shr rax, cl
    rax = t48;

    // 0x180eb3663: mov rcx, qword ptr [rbp - 8]
    rcx = v3788;

    // 0x180eb366d: mov rdx, rbx
    rdx = v5052;

    // 0x180eb3674: xor rax, r10
    rax = t49;

    // 0x180eb3677: imul rax, r9
    rax = t50;

    // 0x180eb367b: xor rax, r8
    rax = t51;

    // 0x180eb367e: sub rax, r11
    rax = v5083;

    // 0x180eb3681: sub rax, rdi
    rax = v5090;

    // 0x180eb368e: mov rbx, r14
    rbx = v5050;

    // 0x180eb3691: xor rbx, r10
    rbx = v5106;

    // 0x180eb3698: mov rcx, rbx
    rcx = v5117;

    // 0x180eb369f: mov r9, rbx
    r9 = v5117;

    // 0x180eb36b3: add r8, rax
    r8 = t52;

    // 0x180eb36c7: mov r10, r14
    r10 = v5050;

    // 0x180eb36ca: mov rsi, r14
    rsi = v5050;

    // 0x180eb36cd: xor r10, rax
    r10 = v5167;

    // 0x180eb36d4: mov rcx, r10
    rcx = v5180;

    // 0x180eb36db: mov rbx, r10
    rbx = v5180;

    // 0x180eb3706: mov rbx, r14
    rbx = v5050;

    // 0x180eb3709: xor rbx, r10
    rbx = v5236;

    // 0x180eb3710: mov rcx, rbx
    rcx = v5247;

    // 0x180eb3717: mov r15, rbx
    r15 = v5247;

    // 0x180eb373c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3503;

    // 0x180eb374a: add r10, r11
    r10 = v4666;

    // 0x180eb3757: sub rbx, r10
    rbx = v5328;

    // 0x180eb3773: mov r15, rsi
    r15 = v5171;

    // 0x180eb377d: xor r15, rax
    r15 = v5353;

    // 0x180eb3784: mov rcx, r15
    rcx = v5375;

    // 0x180eb378b: mov r13, r15
    r13 = v5375;

    // 0x180eb37c0: xor rsi, r13
    rsi = v5448;

    // 0x180eb37c7: mov rcx, rsi
    rcx = v5457;

    // 0x180eb37ce: mov rdx, rsi
    rdx = v5457;

    // 0x180eb37e9: mov rax, rdx
    rax = v5506;

    // 0x180eb37ec: sub rax, r11
    rax = v5513;

    // 0x180eb37ef: sub rax, rdi
    rax = v5515;

    // 0x180eb37f2: sub rax, r8
    rax = v5523;

    // 0x180eb37f5: sub rax, rbx
    rax = v5531;

    // 0x180eb3805: add r10, qword ptr [rbp - 0x88]
    r10 = v2792;

    // 0x180eb380c: add r10, rbx
    r10 = v5557;

    // 0x180eb3820: add rax, rcx
    rax = v5575;

    // 0x180eb3823: mov r13, rax
    r13 = v5587;

    // 0x180eb382d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2818;

    // 0x180eb3831: mov r9, qword ptr [rbp - 0x18]
    r9 = v4991;

    // 0x180eb3835: sub rcx, r9
    rcx = v5608;

    // 0x180eb3838: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4203;

    // 0x180eb383c: mov rax, rsi
    rax = v5620;

    // 0x180eb3843: add r9, rax
    r9 = v5624;

    // 0x180eb3846: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2997;

    // 0x180eb384a: sub rbx, r9
    rbx = v5636;

    // 0x180eb384d: mov r10, qword ptr [rbp - 0x48]
    r10 = v4416;

    // 0x180eb3855: add rax, rbx
    rax = v5648;

    // 0x180eb3858: sub rcx, rax
    rcx = v5612;

    // 0x180eb385b: mov rax, qword ptr [rbp - 0x68]
    rax = v4089;

    // 0x180eb385f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4616;

    // 0x180eb3873: mov r8, qword ptr [rbp - 0x60]
    r8 = v4587;

    // 0x180eb3882: sub rdx, r11
    rdx = v5707;

    // 0x180eb3892: mov rdx, rax
    rdx = v5725;

    // 0x180eb38a3: mov rdi, rsi
    rdi = v5620;

    // 0x180eb38b0: add rsi, rax
    rsi = v5743;

    // 0x180eb38bb: sub rax, rsi
    rax = v5737;

    // 0x180eb38c8: add rsi, rax
    rsi = v5776;

    // 0x180eb38d3: mov r10, r8
    r10 = v5690;

    // 0x180eb38d6: sub rax, rsi
    rax = v5768;

    // 0x180eb38e3: add rsi, rax
    rsi = v5811;

    // 0x180eb38e6: mov r8, qword ptr [rbp - 0x58]
    r8 = v4958;

    // 0x180eb38f2: sub rax, rsi
    rax = v5803;

    // 0x180eb38ff: add rsi, rax
    rsi = v5846;

    // 0x180eb3902: mov r12, qword ptr [rbp - 8]
    r12 = v5052;

    // 0x180eb390e: sub rax, rsi
    rax = v5838;

    // 0x180eb391b: add rsi, rax
    rsi = v5881;

    // 0x180eb3929: sub rax, rsi
    rax = v5873;

    // 0x180eb3936: add rsi, rax
    rsi = v5914;

    // 0x180eb394f: or r15, r14
    r15 = v5338;

    // 0x180eb3952: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2945;

    // 0x180eb3956: sub rdx, r9
    rdx = v5961;

    // 0x180eb3959: sub rdx, rbx
    rdx = v5963;

    // 0x180eb395c: add rbx, r9
    rbx = v5628;

    // 0x180eb395f: mov rax, rcx
    rax = v5660;

    // 0x180eb3966: sub rdx, rax
    rdx = v5971;

    // 0x180eb3969: sub rcx, rax
    rcx = v5660;

    // 0x180eb396c: add rbx, rax
    rbx = v5989;

    // 0x180eb396f: mov rax, rdx
    rax = v5993;

    // 0x180eb3976: sub rcx, rax
    rcx = v6001;

    // 0x180eb3979: sub rdx, rax
    rdx = v5993;

    // 0x180eb397c: add rbx, rax
    rbx = v6019;

    // 0x180eb3983: sub rdx, rcx
    rdx = v6031;

    // 0x180eb3986: add rbx, rcx
    rbx = v6047;

    // 0x180eb398d: add rbx, rdx
    rbx = v6067;

    // 0x180eb3990: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2673;

    // 0x180eb39a8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3391;

    // 0x180eb39de: or r13, qword ptr [rbp - 0x100]
    r13 = v2878;

    // 0x180eb39ef: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2958;

    // 0x180eb39f9: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2910;

    // 0x180eb3a00: sub rdx, rsi
    rdx = t53;

    // 0x180eb3a03: sub rdx, rax
    rdx = t54;

    // 0x180eb3a10: add r11, rdx
    r11 = t55;

    // 0x180eb3a13: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2833;

    // 0x180eb3a1a: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3010;

    // 0x180eb3a21: sub rdx, rsi
    rdx = t56;

    // 0x180eb3a24: mov rax, rdi
    rax = v5741;

    // 0x180eb3a2b: or r13, r8
    r13 = v6165;

    // 0x180eb3a2e: or r13, r12
    r13 = v6238;

    // 0x180eb3a31: mov rbx, r10
    rbx = v5801;

    // 0x180eb3a34: or r13, r10
    r13 = v6245;

    // 0x180eb3a37: or r13, r15
    r13 = v6254;

    // 0x180eb3a3a: imul r11, r13
    r11 = v6212;

    // 0x180eb3a3e: add r11, rcx
    r11 = t57;

    // 0x180eb3a41: sub rcx, rsi
    rcx = t58;

    // 0x180eb3a44: sub rcx, rax
    rcx = v6280;

    // 0x180eb3a47: mov r10, qword ptr [rbp - 0x48]
    r10 = v4416;

    // 0x180eb3a4f: add rcx, rax
    rcx = v6234;

    // 0x180eb3a52: add rsi, rcx
    rsi = v6222;

    // 0x180eb3a55: sub rdx, rcx
    rdx = v6224;

    // 0x180eb3a58: mov rax, rdx
    rax = v6318;

    // 0x180eb3a5f: add rsi, rax
    rsi = v6310;

    // 0x180eb3a62: add rcx, rax
    rcx = v6328;

    // 0x180eb3a65: sub rdx, rax
    rdx = v6318;

    // 0x180eb3a6b: mov rax, rcx
    rax = v6356;

    // 0x180eb3a72: add rsi, rax
    rsi = v6332;

    // 0x180eb3a75: sub rdx, rax
    rdx = v6348;

    // 0x180eb3a78: sub rcx, rax
    rcx = v6356;

    // 0x180eb3a7f: add rsi, rdx
    rsi = v6370;

    // 0x180eb3a82: sub rcx, rdx
    rcx = v6386;

    // 0x180eb3a89: add rcx, rsi
    rcx = v6398;

    // 0x180eb3a8c: mov r12, r9
    r12 = v6079;

    // 0x180eb3a93: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2846;

    // 0x180eb3a9a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3321;

    // 0x180eb3aa1: sub rcx, rsi
    rcx = t59;

    // 0x180eb3aae: add rcx, rax
    rcx = t60;

    // 0x180eb3ab1: mov rax, rdi
    rax = v5741;

    // 0x180eb3ab8: add rsi, rax
    rsi = v6441;

    // 0x180eb3abb: mov r9, qword ptr [rbp - 0x78]
    r9 = v2958;

    // 0x180eb3abf: mov r14, qword ptr [rbp - 0x90]
    r14 = v6116;

    // 0x180eb3ada: mov rdi, rsi
    rdi = v6467;

    // 0x180eb3aee: sub rcx, rax
    rcx = v6453;

    // 0x180eb3af1: sub rcx, rsi
    rcx = v6515;

    // 0x180eb3af4: add rdi, rsi
    rdi = v6499;

    // 0x180eb3af7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5171;

    // 0x180eb3b01: mov rdi, rcx
    rdi = v6523;

    // 0x180eb3b08: sub rdx, rdi
    rdx = v6541;

    // 0x180eb3b18: add rax, qword ptr [rbp - 0xe0]
    rax = v3341;

    // 0x180eb3b1f: add rax, rsi
    rax = v6573;

    // 0x180eb3b22: sub rcx, rdi
    rcx = v6523;

    // 0x180eb3b25: add rax, rdi
    rax = v6581;

    // 0x180eb3b28: mov rdi, rdx
    rdi = v6565;

    // 0x180eb3b2b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4958;

    // 0x180eb3b33: sub rcx, rdi
    rcx = v6589;

    // 0x180eb3b36: sub rdx, rdi
    rdx = v6565;

    // 0x180eb3b39: add rax, rdi
    rax = v6597;

    // 0x180eb3b3c: mov rbx, qword ptr [rbp - 8]
    rbx = v5052;

    // 0x180eb3b44: sub rdx, rcx
    rdx = v6621;

    // 0x180eb3b47: add rax, rcx
    rax = v6629;

    // 0x180eb3b4e: add rax, rdx
    rax = v6651;

    // 0x180eb3b59: mov rax, qword ptr [rbp - 0xf0]
    rax = v2943;

    // 0x180eb3b60: sub rax, r9
    rax = t61;

    // 0x180eb3b63: sub rax, r14
    rax = t62;

    // 0x180eb3b66: mov rcx, rax
    rcx = v6692;

    // 0x180eb3b73: add rax, rcx
    rax = t63;

    // 0x180eb3b76: imul rax, r13
    rax = v6704;

    // 0x180eb3b7a: add r8, rax
    r8 = t64;

    // 0x180eb3b85: mov r8, r10
    r8 = v6296;

    // 0x180eb3b88: mov r14, r10
    r14 = v6296;

    // 0x180eb3b8b: or r14, rsi
    r14 = v6607;

    // 0x180eb3b8e: mov r10, rsi
    r10 = v6607;

    // 0x180eb3b91: or r14, rbx
    r14 = v6637;

    // 0x180eb3b94: mov r9, qword ptr [rbp - 0x60]
    r9 = v4587;

    // 0x180eb3b98: or r14, r9
    r14 = v6755;

    // 0x180eb3b9b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4203;

    // 0x180eb3b9f: or r14, rcx
    r14 = v6764;

    // 0x180eb3bb0: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2971;

    // 0x180eb3bb7: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3697;

    // 0x180eb3bbe: sub rdi, rdx
    rdi = t65;

    // 0x180eb3bc5: add rdx, rcx
    rdx = v6781;

    // 0x180eb3bc8: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2805;

    // 0x180eb3bcf: sub rsi, rdx
    rsi = t66;

    // 0x180eb3bd6: add rcx, rsi
    rcx = v6813;

    // 0x180eb3bd9: sub rdi, rcx
    rdi = v6783;

    // 0x180eb3bdc: mov rcx, rdi
    rcx = v6825;

    // 0x180eb3be3: mov r8, qword ptr [rbp - 0x120]
    r8 = v2984;

    // 0x180eb3bed: mov r9, rdx
    r9 = v6795;

    // 0x180eb3bf0: sub r8, rsi
    r8 = v6841;

    // 0x180eb3bf3: sub r8, rcx
    r8 = v6851;

    // 0x180eb3bfe: mov r13, r8
    r13 = v6867;

    // 0x180eb3c01: sub rdi, rdx
    rdi = v6825;

    // 0x180eb3c08: mov r8, qword ptr [rbp - 0x80]
    r8 = v2997;

    // 0x180eb3c0c: sub r8, r9
    r8 = t67;

    // 0x180eb3c0f: sub r8, rsi
    r8 = v6889;

    // 0x180eb3c12: sub r8, rcx
    r8 = v6897;

    // 0x180eb3c15: sub r8, r13
    r8 = v6905;

    // 0x180eb3c18: add rsi, r9
    rsi = v6849;

    // 0x180eb3c1b: add rsi, rdx
    rsi = v6921;

    // 0x180eb3c1e: sub r8, rdi
    r8 = v6913;

    // 0x180eb3c21: add rsi, rdi
    rsi = v6929;

    // 0x180eb3c28: add rsi, r8
    rsi = v6945;

    // 0x180eb3c3b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3023;

    // 0x180eb3c3f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6136;

    // 0x180eb3c53: or r14, r15
    r14 = v5954;

    // 0x180eb3c67: add rcx, r14
    rcx = v7022;

    // 0x180eb3c72: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4089;

    // 0x180eb3c7d: add rcx, qword ptr [rbp - 0x38]
    rcx = v7051;

    // 0x180eb3c81: mov rdx, rcx
    rdx = v7059;

    // 0x180eb3c91: add rcx, qword ptr [rbp - 0xa0]
    rcx = v7071;

    // 0x180eb3ca0: add rax, qword ptr [rbp - 0xd0]
    rax = v2831;

    // 0x180eb3ca7: add rax, qword ptr [rbp - 0x30]
    rax = v7098;

    // 0x180eb3cab: add rax, qword ptr [rbp - 0x28]
    rax = v7106;

    // 0x180eb3caf: add rax, qword ptr [rbp - 0x20]
    rax = v7114;

    // 0x180eb3cb3: add rax, qword ptr [rbp - 0x18]
    rax = v7122;

    // 0x180eb3cb7: add rax, qword ptr [rbp - 0xb0]
    rax = v7130;

    // 0x180eb3cbe: add rax, qword ptr [rbp - 0xa8]
    rax = v7138;

    // 0x180eb3ce0: pop rbp
    rbp = v2057;

    // 0x1803ba032: mov rsp, r12
    rsp = v6426;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6071;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6418;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6663;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6716;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6957;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6272;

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
    rax = v7030;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7214;

    // 0x18014a178: mov rax, rcx
    rax = v7212;

    // 0x18014a185: mov rsi, rcx
    rsi = v7212;

    // 0x18014a188: imul rsi, r11
    rsi = t68;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7320;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t69;

    // 0x18014a193: mov rcx, rsi
    rcx = v7320;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t70;

    // 0x18014a19a: shr rdx, cl
    rdx = t71;

    // 0x18014a19d: xor rdx, rsi
    rdx = t72;

    // 0x18014a1a0: imul rdx, r11
    rdx = t73;

    // 0x18014a1a4: xor rdx, rax
    rdx = t74;

    // 0x18014a1b1: imul rax, rdx
    rax = t75;

    // 0x18014a1bf: xor rcx, rax
    rcx = t76;

    // 0x18014a1d1: imul rdx, rax
    rdx = t77;

    // 0x18014a1df: xor rsi, rdx
    rsi = t78;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7375;

    // 0x18014a1ea: mov rax, r11
    rax = v7405;

    // 0x18014a1ed: mul r10
    rax = t79;
    rdx = t80;

    // 0x18014a1f0: div r8
    rax = t81;
    rdx = t82;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t83;
    *(uint8_t*)0x7fff001fee4e = t84;
    *(uint8_t*)0x7fff001fee4d = t85;
    *(uint8_t*)0x7fff001fee4c = t86;
    *(uint8_t*)0x7fff001fee4b = t87;
    *(uint8_t*)0x7fff001fee4a = t88;
    *(uint8_t*)0x7fff001fee49 = t89;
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
    *(uint8_t*)0x7fff001fee7f = t90;
    *(uint8_t*)0x7fff001fee7e = t91;
    *(uint8_t*)0x7fff001fee7d = t92;
    *(uint8_t*)0x7fff001fee7c = t93;
    *(uint8_t*)0x7fff001fee7b = t94;
    *(uint8_t*)0x7fff001fee7a = t95;
    *(uint8_t*)0x7fff001fee79 = t96;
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
    *(uint8_t*)0x7fff001fee27 = t97;
    *(uint8_t*)0x7fff001fee26 = t98;
    *(uint8_t*)0x7fff001fee25 = t99;
    *(uint8_t*)0x7fff001fee24 = t100;
    *(uint8_t*)0x7fff001fee23 = t101;
    *(uint8_t*)0x7fff001fee22 = t102;
    *(uint8_t*)0x7fff001fee21 = t103;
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
    *(uint8_t*)0x7fff001feebf = t104;
    *(uint8_t*)0x7fff001feebe = t105;
    *(uint8_t*)0x7fff001feebd = t106;
    *(uint8_t*)0x7fff001feebc = t107;
    *(uint8_t*)0x7fff001feebb = t108;
    *(uint8_t*)0x7fff001feeba = t109;
    *(uint8_t*)0x7fff001feeb9 = t110;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t111;
    *(uint8_t*)0x7fff001feec6 = t112;
    *(uint8_t*)0x7fff001feec5 = t113;
    *(uint8_t*)0x7fff001feec4 = t114;
    *(uint8_t*)0x7fff001feec3 = t115;
    *(uint8_t*)0x7fff001feec2 = t116;
    *(uint8_t*)0x7fff001feec1 = t117;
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
    *(uint8_t*)0x7fff001feee7 = t118;
    *(uint8_t*)0x7fff001feee6 = t119;
    *(uint8_t*)0x7fff001feee5 = t120;
    *(uint8_t*)0x7fff001feee4 = t121;
    *(uint8_t*)0x7fff001feee3 = t122;
    *(uint8_t*)0x7fff001feee2 = t123;
    *(uint8_t*)0x7fff001feee1 = t124;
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
    *(uint8_t*)0x7fff001feeff = t125;
    *(uint8_t*)0x7fff001feefe = t126;
    *(uint8_t*)0x7fff001feefd = t127;
    *(uint8_t*)0x7fff001feefc = t128;
    *(uint8_t*)0x7fff001feefb = t129;
    *(uint8_t*)0x7fff001feefa = t130;
    *(uint8_t*)0x7fff001feef9 = t131;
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
    *(uint8_t*)0x7fff001fef0f = t132;
    *(uint8_t*)0x7fff001fef0e = t133;
    *(uint8_t*)0x7fff001fef0d = t134;
    *(uint8_t*)0x7fff001fef0c = t135;
    *(uint8_t*)0x7fff001fef0b = t136;
    *(uint8_t*)0x7fff001fef0a = t137;
    *(uint8_t*)0x7fff001fef09 = t138;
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
    *(uint8_t*)0x7fff001fef37 = t139;
    *(uint8_t*)0x7fff001fef36 = t140;
    *(uint8_t*)0x7fff001fef35 = t141;
    *(uint8_t*)0x7fff001fef34 = t142;
    *(uint8_t*)0x7fff001fef33 = t143;
    *(uint8_t*)0x7fff001fef32 = t144;
    *(uint8_t*)0x7fff001fef31 = t145;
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
    *(uint8_t*)0x7fff001fef67 = t146;
    *(uint8_t*)0x7fff001fef66 = t147;
    *(uint8_t*)0x7fff001fef65 = t148;
    *(uint8_t*)0x7fff001fef64 = t149;
    *(uint8_t*)0x7fff001fef63 = t150;
    *(uint8_t*)0x7fff001fef62 = t151;
    *(uint8_t*)0x7fff001fef61 = t152;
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
    *(uint8_t*)0x7fff001fef7f = t153;
    *(uint8_t*)0x7fff001fef7e = t154;
    *(uint8_t*)0x7fff001fef7d = t155;
    *(uint8_t*)0x7fff001fef7c = t156;
    *(uint8_t*)0x7fff001fef7b = t157;
    *(uint8_t*)0x7fff001fef7a = t158;
    *(uint8_t*)0x7fff001fef79 = t159;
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
    *(uint8_t*)0x7fff001fefbf = t160;
    *(uint8_t*)0x7fff001fefbe = t161;
    *(uint8_t*)0x7fff001fefbd = t162;
    *(uint8_t*)0x7fff001fefbc = t163;
    *(uint8_t*)0x7fff001fefbb = t164;
    *(uint8_t*)0x7fff001fefba = t165;
    *(uint8_t*)0x7fff001fefb9 = t166;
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

    // 0x18039539d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814c3e49: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814c3e5a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180eb2eac: push rbp
    *(uint8_t*)0x7fff001fee37 = t160;
    *(uint8_t*)0x7fff001fee36 = t161;
    *(uint8_t*)0x7fff001fee35 = t162;
    *(uint8_t*)0x7fff001fee34 = t163;
    *(uint8_t*)0x7fff001fee33 = t164;
    *(uint8_t*)0x7fff001fee32 = t165;
    *(uint8_t*)0x7fff001fee31 = t166;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180eb2ebb: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xb;
    *(uint8_t*)0x7fff001fedae = 0xda;
    *(uint8_t*)0x7fff001fedad = 0xbf;
    *(uint8_t*)0x7fff001fedac = 0x56;
    *(uint8_t*)0x7fff001fedab = 0xfb;
    *(uint8_t*)0x7fff001fedaa = 0xc7;
    *(uint8_t*)0x7fff001feda9 = 0xd7;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x180eb2ec7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t167;
    *(uint8_t*)0x7fff001fed0e = t168;
    *(uint8_t*)0x7fff001fed0d = t169;
    *(uint8_t*)0x7fff001fed0c = t170;
    *(uint8_t*)0x7fff001fed0b = t171;
    *(uint8_t*)0x7fff001fed0a = t172;
    *(uint8_t*)0x7fff001fed09 = t173;
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x180eb2ed3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t174;
    *(uint8_t*)0x7fff001fedfe = t175;
    *(uint8_t*)0x7fff001fedfd = t176;
    *(uint8_t*)0x7fff001fedfc = t177;
    *(uint8_t*)0x7fff001fedfb = t178;
    *(uint8_t*)0x7fff001fedfa = t179;
    *(uint8_t*)0x7fff001fedf9 = t180;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x180eb2ee1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t181;
    *(uint8_t*)0x7fff001fed2e = t182;
    *(uint8_t*)0x7fff001fed2d = t183;
    *(uint8_t*)0x7fff001fed2c = t184;
    *(uint8_t*)0x7fff001fed2b = t185;
    *(uint8_t*)0x7fff001fed2a = t186;
    *(uint8_t*)0x7fff001fed29 = t187;
    *(uint64_t*)0x7fff001fed28 = v2833;

    // 0x180eb2ef0: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t188;
    *(uint8_t*)0x7fff001fed26 = t189;
    *(uint8_t*)0x7fff001fed25 = t190;
    *(uint8_t*)0x7fff001fed24 = t191;
    *(uint8_t*)0x7fff001fed23 = t192;
    *(uint8_t*)0x7fff001fed22 = t193;
    *(uint8_t*)0x7fff001fed21 = t194;
    *(uint64_t*)0x7fff001fed20 = v2846;

    // 0x180eb2f0b: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfccc6fce7bfa9e65;

    // 0x180eb2f11: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2878;

    // 0x180eb2f24: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfccc6fce7bfa9e66;

    // 0x180eb2f45: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t195;
    *(uint8_t*)0x7fff001fed4e = t196;
    *(uint8_t*)0x7fff001fed4d = t197;
    *(uint8_t*)0x7fff001fed4c = t198;
    *(uint8_t*)0x7fff001fed4b = t199;
    *(uint8_t*)0x7fff001fed4a = t200;
    *(uint8_t*)0x7fff001fed49 = t201;
    *(uint64_t*)0x7fff001fed48 = v2910;

    // 0x180eb2f60: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t202;
    *(uint8_t*)0x7fff001fee26 = t203;
    *(uint8_t*)0x7fff001fee25 = t204;
    *(uint8_t*)0x7fff001fee24 = t205;
    *(uint8_t*)0x7fff001fee23 = t206;
    *(uint8_t*)0x7fff001fee22 = t207;
    *(uint8_t*)0x7fff001fee21 = t208;
    *(uint64_t*)0x7fff001fee20 = v2945;

    // 0x180eb2f6c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2958;

    // 0x180eb2f78: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t209;
    *(uint8_t*)0x7fff001fed1e = t210;
    *(uint8_t*)0x7fff001fed1d = t211;
    *(uint8_t*)0x7fff001fed1c = t212;
    *(uint8_t*)0x7fff001fed1b = t213;
    *(uint8_t*)0x7fff001fed1a = t214;
    *(uint8_t*)0x7fff001fed19 = t215;
    *(uint64_t*)0x7fff001fed18 = v2971;

    // 0x180eb2f87: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v2984;

    // 0x180eb2f96: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t216;
    *(uint8_t*)0x7fff001fedb6 = t217;
    *(uint8_t*)0x7fff001fedb5 = t218;
    *(uint8_t*)0x7fff001fedb4 = t219;
    *(uint8_t*)0x7fff001fedb3 = t220;
    *(uint8_t*)0x7fff001fedb2 = t221;
    *(uint8_t*)0x7fff001fedb1 = t222;
    *(uint64_t*)0x7fff001fedb0 = v2997;

    // 0x180eb2fa2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t223;
    *(uint8_t*)0x7fff001fed3e = t224;
    *(uint8_t*)0x7fff001fed3d = t225;
    *(uint8_t*)0x7fff001fed3c = t226;
    *(uint8_t*)0x7fff001fed3b = t227;
    *(uint8_t*)0x7fff001fed3a = t228;
    *(uint8_t*)0x7fff001fed39 = t229;
    *(uint64_t*)0x7fff001fed38 = v3010;

    // 0x180eb2fb1: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3023;

    // 0x180eb2fde: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180eb2ff3: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180eb3038: mov qword ptr [rax + rdi], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xc;
    *(uint64_t*)0x18 = v3182;

    // 0x180eb3059: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t230;
    *(uint8_t*)0x7fff001fed46 = t231;
    *(uint8_t*)0x7fff001fed45 = t232;
    *(uint8_t*)0x7fff001fed44 = t233;
    *(uint8_t*)0x7fff001fed43 = t234;
    *(uint8_t*)0x7fff001fed42 = t235;
    *(uint8_t*)0x7fff001fed41 = t236;
    *(uint64_t*)0x7fff001fed40 = v2943;

    // 0x180eb3067: mov qword ptr [rax + r14], rsi
    *(uint8_t*)0x7 = 0xdf;
    *(uint8_t*)0x6 = 0x66;
    *(uint8_t*)0x5 = 0xfc;
    *(uint8_t*)0x4 = 0x89;
    *(uint8_t*)0x3 = 0x29;
    *(uint8_t*)0x2 = 0xee;
    *(uint8_t*)0x1 = 0x23;
    *(uint64_t*)0x0 = v3226;

    // 0x180eb30a2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x88;
    *(uint8_t*)0x7fff001fed5e = 0xda;
    *(uint8_t*)0x7fff001fed5d = 0xfb;
    *(uint8_t*)0x7fff001fed5c = 0x16;
    *(uint8_t*)0x7fff001fed5b = 0xe8;
    *(uint8_t*)0x7fff001fed5a = 0x58;
    *(uint8_t*)0x7fff001fed59 = 0x5a;
    *(uint64_t*)0x7fff001fed58 = v3321;

    // 0x180eb30b6: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0xef;
    *(uint8_t*)0x7fff001fed52 = 0x3d;
    *(uint8_t*)0x7fff001fed51 = 0xcb;
    *(uint64_t*)0x7fff001fed50 = v3341;

    // 0x180eb30c7: mov qword ptr [rax + rdi], rsi
    *(uint8_t*)0x180320b6f = 0x0;
    *(uint8_t*)0x180320b6e = 0x0;
    *(uint8_t*)0x180320b6d = 0x0;
    *(uint8_t*)0x180320b6c = 0x0;
    *(uint8_t*)0x180320b6b = 0xef;
    *(uint8_t*)0x180320b6a = 0x3d;
    *(uint8_t*)0x180320b69 = 0xcb;
    *(uint64_t*)0x180320b68 = v3341;

    // 0x180eb3109: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xdac8b0e63fe6d414;

    // 0x180eb3137: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3432;

    // 0x180eb3148: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xb041d4f92e5d7500;

    // 0x180eb3172: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v2831;

    // 0x180eb3180: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3503;

    // 0x180eb31c2: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x180320b77 = 0x0;
    *(uint8_t*)0x180320b76 = 0x0;
    *(uint8_t*)0x180320b75 = 0x0;
    *(uint8_t*)0x180320b74 = 0x0;
    *(uint8_t*)0x180320b73 = 0x29;
    *(uint8_t*)0x180320b72 = 0x3a;
    *(uint8_t*)0x180320b71 = 0x50;
    *(uint64_t*)0x180320b70 = v3631;

    // 0x180eb3211: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x2;
    *(uint8_t*)0x7fff001fede6 = 0xcc;
    *(uint8_t*)0x7fff001fede5 = 0xf2;
    *(uint8_t*)0x7fff001fede4 = 0x85;
    *(uint8_t*)0x7fff001fede3 = 0x46;
    *(uint8_t*)0x7fff001fede2 = 0x14;
    *(uint8_t*)0x7fff001fede1 = 0xa1;
    *(uint64_t*)0x7fff001fede0 = v3391;

    // 0x180eb323f: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v3788;

    // 0x180eb32c2: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x180eb32fb: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xdf;
    *(uint8_t*)0x7fff001fed6e = 0x66;
    *(uint8_t*)0x7fff001fed6d = 0xfc;
    *(uint8_t*)0x7fff001fed6c = 0x89;
    *(uint8_t*)0x7fff001fed6b = 0x29;
    *(uint8_t*)0x7fff001fed6a = 0xee;
    *(uint8_t*)0x7fff001fed69 = 0x23;
    *(uint64_t*)0x7fff001fed68 = v3697;

    // 0x180eb333b: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xed;
    *(uint8_t*)0x7fff001fedce = 0x74;
    *(uint8_t*)0x7fff001fedcd = 0xc0;
    *(uint8_t*)0x7fff001fedcc = 0x2b;
    *(uint8_t*)0x7fff001fedcb = 0x28;
    *(uint8_t*)0x7fff001fedca = 0x80;
    *(uint8_t*)0x7fff001fedc9 = 0xae;
    *(uint64_t*)0x7fff001fedc8 = v4089;

    // 0x180eb338c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x486ca3d17698a6c2;

    // 0x180eb339a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4203;

    // 0x180eb3453: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4416;

    // 0x180eb34b0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2bc80a1f91a3bd06;

    // 0x180eb34e5: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4587;

    // 0x180eb34f3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4616;

    // 0x180eb3619: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4958;

    // 0x180eb3634: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4991;

    // 0x180eb3670: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5052;

    // 0x180eb3776: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5171;

    // 0x180eb37af: cmp r13, rax
    *(bytes<0>*)<sym> = 0x146fbe2712927d09;

    // 0x180eb3826: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x9d;
    *(uint8_t*)0x7fff001fed9e = 0xf;
    *(uint8_t*)0x7fff001fed9d = 0xbb;
    *(uint8_t*)0x7fff001fed9c = 0x1a;
    *(uint8_t*)0x7fff001fed9b = 0xca;
    *(uint8_t*)0x7fff001fed9a = 0x8a;
    *(uint8_t*)0x7fff001fed99 = 0xf2;
    *(uint64_t*)0x7fff001fed98 = v5587;

    // 0x180eb387b: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5692;

    // 0x180eb38b7: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5753;

    // 0x180eb38cf: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5786;

    // 0x180eb38ee: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5823;

    // 0x180eb390a: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5858;

    // 0x180eb3922: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5891;

    // 0x180eb393d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5924;

    // 0x180eb3948: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5939;

    // 0x180eb3997: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = 0x9d;
    *(uint8_t*)0x7fff001fee46 = 0xf;
    *(uint8_t*)0x7fff001fee45 = 0xbb;
    *(uint8_t*)0x7fff001fee44 = 0x1a;
    *(uint8_t*)0x7fff001fee43 = 0xca;
    *(uint8_t*)0x7fff001fee42 = 0x8a;
    *(uint8_t*)0x7fff001fee41 = 0xf2;
    *(uint64_t*)0x7fff001fee40 = v5595;

    // 0x180eb399a: mov qword ptr [r9 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6071;

    // 0x180eb39bc: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x62;
    *(uint8_t*)0x7fff001feda6 = 0x4c;
    *(uint8_t*)0x7fff001feda5 = 0xa5;
    *(uint8_t*)0x7fff001feda4 = 0xfc;
    *(uint8_t*)0x7fff001feda3 = 0x28;
    *(uint8_t*)0x7fff001feda2 = 0x6c;
    *(uint8_t*)0x7fff001feda1 = 0xc8;
    *(uint64_t*)0x7fff001feda0 = v6116;

    // 0x180eb39d0: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x4e;
    *(uint8_t*)0x7fff001fee26 = 0xf6;
    *(uint8_t*)0x7fff001fee25 = 0xac;
    *(uint8_t*)0x7fff001fee24 = 0x28;
    *(uint8_t*)0x7fff001fee23 = 0x31;
    *(uint8_t*)0x7fff001fee22 = 0x5b;
    *(uint8_t*)0x7fff001fee21 = 0x11;
    *(uint64_t*)0x7fff001fee20 = v6136;

    // 0x180eb3a8f: mov qword ptr [r9 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t237;
    *(uint8_t*)0x7fff001feebe = t238;
    *(uint8_t*)0x7fff001feebd = t239;
    *(uint8_t*)0x7fff001feebc = t240;
    *(uint8_t*)0x7fff001feebb = t241;
    *(uint8_t*)0x7fff001feeba = t242;
    *(uint8_t*)0x7fff001feeb9 = t243;
    *(uint64_t*)0x7fff001feeb8 = v6418;

    // 0x180eb3b51: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0xef;
    *(uint8_t*)0x7fff001feec2 = 0x3d;
    *(uint8_t*)0x7fff001feec1 = 0xcb;
    *(uint64_t*)0x7fff001feec0 = v6663;

    // 0x180eb3b7d: mov qword ptr [r12 + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t244;
    *(uint8_t*)0x7fff001feee6 = t245;
    *(uint8_t*)0x7fff001feee5 = t246;
    *(uint8_t*)0x7fff001feee4 = t247;
    *(uint8_t*)0x7fff001feee3 = t248;
    *(uint8_t*)0x7fff001feee2 = t249;
    *(uint8_t*)0x7fff001feee1 = t250;
    *(uint64_t*)0x7fff001feee0 = v6716;

    // 0x180eb3c2b: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = 0xdf;
    *(uint8_t*)0x7fff001fef0e = 0x66;
    *(uint8_t*)0x7fff001fef0d = 0xfc;
    *(uint8_t*)0x7fff001fef0c = 0x89;
    *(uint8_t*)0x7fff001fef0b = 0x29;
    *(uint8_t*)0x7fff001fef0a = 0xee;
    *(uint8_t*)0x7fff001fef09 = 0x23;
    *(uint64_t*)0x7fff001fef08 = v6957;

    // 0x180eb3c33: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t251;
    *(uint8_t*)0x7fff001fef36 = t252;
    *(uint8_t*)0x7fff001fef35 = t253;
    *(uint8_t*)0x7fff001fef34 = t254;
    *(uint8_t*)0x7fff001fef33 = t255;
    *(uint8_t*)0x7fff001fef32 = t256;
    *(uint8_t*)0x7fff001fef31 = t257;
    *(uint64_t*)0x7fff001fef30 = v6272;

    // 0x180eb3c6a: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0xb6;
    *(uint8_t*)0x7fff001fefb1 = 0x46;
    *(uint64_t*)0x7fff001fefb0 = v7030;

    // 0x180eb3c98: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xcd;
    *(uint8_t*)0x7fff001fefde = 0x96;
    *(uint8_t*)0x7fff001fefdd = 0xe9;
    *(uint8_t*)0x7fff001fefdc = 0x14;
    *(uint8_t*)0x7fff001fefdb = 0xc9;
    *(uint8_t*)0x7fff001fefda = 0x70;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v7079;

    // 0x1803ba035: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x1803ba03a;

    // 0x1803ba042: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xa0;
    *(uint64_t*)0x7fff001feff8 = 0x1803ba047;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t258;
    *(uint8_t*)0x7fff001feff6 = t259;
    *(uint8_t*)0x7fff001feff5 = t260;
    *(uint8_t*)0x7fff001feff4 = t261;
    *(uint8_t*)0x7fff001feff3 = t262;
    *(uint8_t*)0x7fff001feff2 = t263;
    *(uint8_t*)0x7fff001feff1 = t264;
    *(uint64_t*)0x7fff001feff0 = v7240;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t265;
    *(uint8_t*)0x7fff001fefee = t266;
    *(uint8_t*)0x7fff001fefed = t267;
    *(uint8_t*)0x7fff001fefec = t268;
    *(uint8_t*)0x7fff001fefeb = t269;
    *(uint8_t*)0x7fff001fefea = t270;
    *(uint8_t*)0x7fff001fefe9 = t271;
    *(uint64_t*)0x7fff001fefe8 = v7198;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t272;
    *(uint8_t*)0x7fff001fefe6 = t273;
    *(uint8_t*)0x7fff001fefe5 = t274;
    *(uint8_t*)0x7fff001fefe4 = t275;
    *(uint8_t*)0x7fff001fefe3 = t276;
    *(uint8_t*)0x7fff001fefe2 = t277;
    *(uint8_t*)0x7fff001fefe1 = t278;
    *(uint64_t*)0x7fff001fefe0 = v7232;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7226;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t279;
```
