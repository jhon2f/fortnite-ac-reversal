# Devirtualized pseudocode — chain driver_14047bd83

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047bd83` |
| seed | `0x98bfef9576aa2270` |
| insns_emulated | `4000` |
| expected_insns | `618` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x19f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 594 |
| raw mem_writes | 7558 |
| stmts after lifting | 8152 |
| constant-only writes before fold | 7641 |
| constant-only writes after fold  | 7641 |
| byte-stores coalesced | 82 |
| stmts killed by DCE | 7084 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x19f2
```

## CSE common sub-expressions

```
    t1 = (v2967 - v2881)
    t2 = zext<?>(v4674)
    t3 = zext<?>(v4677)
    t4 = zext<?>(v4687)
    t5 = zext<?>(v4690)
    t6 = zext<?>(v4698)
    t7 = zext<?>(v4707)
    t8 = zext<?>(v4716)
    t9 = zext<?>(v4724)
   t10 = zext<?>(v4733)
   t11 = zext<?>(v4736)
   t12 = zext<?>(v4745)
   t13 = (v4753 >> 0x1b)
   t14 = zext<?>(v4762)
   t15 = zext<?>(v4765)
   t16 = (v4773 >> 0x1a)
   t17 = zext<?>(v4782)
   t18 = concat(0x0, (((~(v4799) & ~(v4803)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v4832)
   t20 = zext<?>(v4843)
   t21 = zext<?>(v4852)
   t22 = (v4853 << 0x1b)
   t23 = (v4746 | v4863)
   t24 = zext<?>(v4877)
   t25 = zext<?>(v4885)
   t26 = (v4893 >> 0x36)
   t27 = (v4672 >> 0x35)
   t28 = zext<?>(v4909)
   t29 = zext<?>(v4917)
   t30 = zext<?>(v4925)
   t31 = concat(0x0, ((v4946 == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v4950)
   t33 = concat(0x0, (((~(v4967) & ~(v4971)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v4975)
   t35 = zext<?>(v4983)
   t36 = concat(extract<63:16>(v4895), (extract<15:0>(v4895) + zext<?>(v4994)))
   t37 = zext<?>(v5008)
   t38 = (v5017 & v4870)
   t39 = zext<?>(v5026)
   t40 = (v5027 << 0x36)
   t41 = (v5019 | v5035)
   t42 = (v5049 * v5051)
   t43 = (v5051 - v5042)
   t44 = (v5053 - v5073)
   t45 = (v5106 - v5073)
   t46 = (v5113 - v5098)
   t47 = (v5129 + v5121)
   t48 = (v5073 + v5098)
   t49 = (v5057 - v5147)
   t50 = (v5139 + v5165)
   t51 = (v5155 - v5165)
   t52 = (v5208 - v5201)
   t53 = (v5218 + v5210)
   t54 = concat(extract<63:8>(v4910), 0x30)
   t55 = zext<?>(v5295)
   t56 = concat(extract<63:8>(v5191), 0x1)
   t57 = concat(extract<63:8>(v5191), 0x0)
   t58 = (v5440 - v5392)
   t59 = (v5482 * v5484)
   t60 = (v5484 - v5475)
   t61 = (v5490 + v5498)
   t62 = (v5486 + v5506)
   t63 = (v5392 + v5506)
   t64 = (v5506 + v5490)
   t65 = (v5514 - v5475)
   t66 = (v5522 - v5475)
   t67 = (v5546 - v5562)
   t68 = (v5530 - v5562)
   t69 = (v5554 + v5562)
   t70 = (v5574 - v5592)
   t71 = (v5582 + v5592)
   t72 = (v5612 + v5604)
   t73 = extract<63:56>(v2048)
   t74 = extract<55:48>(v2048)
   t75 = extract<47:40>(v2048)
   t76 = extract<39:32>(v2048)
   t77 = extract<31:24>(v2048)
   t78 = extract<23:16>(v2048)
   t79 = extract<15:8>(v2048)
   t80 = extract<63:56>(v2050)
   t81 = extract<55:48>(v2050)
   t82 = extract<47:40>(v2050)
   t83 = extract<39:32>(v2050)
   t84 = extract<31:24>(v2050)
   t85 = extract<23:16>(v2050)
   t86 = extract<15:8>(v2050)
   t87 = extract<63:56>(v2054)
   t88 = extract<55:48>(v2054)
   t89 = extract<47:40>(v2054)
   t90 = extract<39:32>(v2054)
   t91 = extract<31:24>(v2054)
   t92 = extract<23:16>(v2054)
   t93 = extract<15:8>(v2054)
   t94 = extract<63:56>(v2058)
   t95 = extract<55:48>(v2058)
   t96 = extract<47:40>(v2058)
   t97 = extract<39:32>(v2058)
   t98 = extract<31:24>(v2058)
   t99 = extract<23:16>(v2058)
  t100 = extract<15:8>(v2058)
  t101 = extract<63:56>(v2056)
  t102 = extract<55:48>(v2056)
  t103 = extract<47:40>(v2056)
  t104 = extract<39:32>(v2056)
  t105 = extract<31:24>(v2056)
  t106 = extract<23:16>(v2056)
  t107 = extract<15:8>(v2056)
  t108 = extract<63:56>(v2051)
  t109 = extract<55:48>(v2051)
  t110 = extract<47:40>(v2051)
  t111 = extract<39:32>(v2051)
  t112 = extract<31:24>(v2051)
  t113 = extract<23:16>(v2051)
  t114 = extract<15:8>(v2051)
  t115 = extract<63:56>(v2053)
  t116 = extract<55:48>(v2053)
  t117 = extract<47:40>(v2053)
  t118 = extract<39:32>(v2053)
  t119 = extract<31:24>(v2053)
  t120 = extract<23:16>(v2053)
  t121 = extract<15:8>(v2053)
  t122 = extract<63:56>(v2055)
  t123 = extract<55:48>(v2055)
  t124 = extract<47:40>(v2055)
  t125 = extract<39:32>(v2055)
  t126 = extract<31:24>(v2055)
  t127 = extract<23:16>(v2055)
  t128 = extract<15:8>(v2055)
  t129 = extract<63:56>(v2057)
  t130 = extract<55:48>(v2057)
  t131 = extract<47:40>(v2057)
  t132 = extract<39:32>(v2057)
  t133 = extract<31:24>(v2057)
  t134 = extract<23:16>(v2057)
  t135 = extract<15:8>(v2057)
  t136 = extract<63:56>(v2403)
  t137 = extract<55:48>(v2403)
  t138 = extract<47:40>(v2403)
  t139 = extract<39:32>(v2403)
  t140 = extract<31:24>(v2403)
  t141 = extract<23:16>(v2403)
  t142 = extract<15:8>(v2403)
  t143 = extract<63:56>(v2059)
  t144 = extract<55:48>(v2059)
  t145 = extract<47:40>(v2059)
  t146 = extract<39:32>(v2059)
  t147 = extract<31:24>(v2059)
  t148 = extract<23:16>(v2059)
  t149 = extract<15:8>(v2059)
  t150 = extract<63:56>(v2049)
  t151 = extract<55:48>(v2049)
  t152 = extract<47:40>(v2049)
  t153 = extract<39:32>(v2049)
  t154 = extract<31:24>(v2049)
  t155 = extract<23:16>(v2049)
  t156 = extract<15:8>(v2049)
  t157 = extract<63:56>(v2805)
  t158 = extract<55:48>(v2805)
  t159 = extract<47:40>(v2805)
  t160 = extract<39:32>(v2805)
  t161 = extract<31:24>(v2805)
  t162 = extract<23:16>(v2805)
  t163 = extract<15:8>(v2805)
  t164 = extract<63:56>(v2818)
  t165 = extract<55:48>(v2818)
  t166 = extract<47:40>(v2818)
  t167 = extract<39:32>(v2818)
  t168 = extract<31:24>(v2818)
  t169 = extract<23:16>(v2818)
  t170 = extract<15:8>(v2818)
  t171 = extract<63:56>(v2911)
  t172 = extract<55:48>(v2911)
  t173 = extract<47:40>(v2911)
  t174 = extract<39:32>(v2911)
  t175 = extract<31:24>(v2911)
  t176 = extract<23:16>(v2911)
  t177 = extract<15:8>(v2911)
  t178 = extract<63:56>(v2928)
  t179 = extract<55:48>(v2928)
  t180 = extract<47:40>(v2928)
  t181 = extract<39:32>(v2928)
  t182 = extract<31:24>(v2928)
  t183 = extract<23:16>(v2928)
  t184 = extract<15:8>(v2928)
  t185 = extract<63:56>(v2954)
  t186 = extract<55:48>(v2954)
  t187 = extract<47:40>(v2954)
  t188 = extract<39:32>(v2954)
  t189 = extract<31:24>(v2954)
  t190 = extract<23:16>(v2954)
  t191 = extract<15:8>(v2954)
  t192 = extract<63:56>(v2971)
  t193 = extract<55:48>(v2971)
  t194 = extract<47:40>(v2971)
  t195 = extract<39:32>(v2971)
  t196 = extract<31:24>(v2971)
  t197 = extract<23:16>(v2971)
  t198 = extract<15:8>(v2971)
  t199 = extract<63:56>(v2969)
  t200 = extract<55:48>(v2969)
  t201 = extract<47:40>(v2969)
  t202 = extract<39:32>(v2969)
  t203 = extract<31:24>(v2969)
  t204 = extract<23:16>(v2969)
  t205 = extract<15:8>(v2969)
  t206 = extract<31:0>(v4672)
  t207 = (v4674 & 0x7ffffff)
  t208 = (v4687 & 0x146cb8f)
  t209 = (v4690 + v4690)
  t210 = (0x146cb8f + extract<31:0>(v4672))
  t211 = (v4707 & 0x7ffffff)
  t212 = -(v4698)
  t213 = extract<31:0>((v4672 + v4725))
  t214 = (v4733 + 0x146cb8f)
  t215 = (v4736 & 0x7ffffff)
  t216 = extract<31:0>(v4755)
  t217 = (v4762 & 0x7ffffff)
  t218 = (extract<31:0>(v4775) & 0x5ff9a80)
  t219 = (v4745 - v4716)
  t220 = (v4716 - v4677)
  t221 = ((extract<31:0>(v4755) + 0x6ffcd40) + zext<?>(v4826))
  t222 = (v4832 - v4782)
  t223 = (v4843 - extract<31:0>(v4805))
  t224 = (v4852 & 0x7ffffff)
  t225 = (v4832 & 0x7ffffff)
  t226 = (extract<31:0>(v4902) & 0xfb)
  t227 = (v4782 | extract<31:0>(v4805))
  t228 = -(v4917)
  t229 = (v4925 & 0x7ffffff)
  t230 = (extract<31:0>(v4948) & extract<31:0>(v4805))
  t231 = (v4877 - v4885)
  t232 = (extract<31:0>(v4973) | v4950)
  t233 = (v4975 + v4909)
  t234 = (v4885 - v4765)
  t235 = (extract<31:0>(v5000) - v4983)
  t236 = (v5008 + 0x27d)
  t237 = extract<31:0>(v5288)
  t238 = extract<63:56>(v5191)
  t239 = extract<55:48>(v5191)
  t240 = extract<47:40>(v5191)
  t241 = extract<39:32>(v5191)
  t242 = extract<31:24>(v5191)
  t243 = extract<23:16>(v5191)
  t244 = extract<15:8>(v5191)
  t245 = extract<63:56>(v5394)
  t246 = extract<55:48>(v5394)
  t247 = extract<47:40>(v5394)
  t248 = extract<39:32>(v5394)
  t249 = extract<31:24>(v5394)
  t250 = extract<23:16>(v5394)
  t251 = extract<15:8>(v5394)
  t252 = extract<63:56>(v5454)
  t253 = extract<55:48>(v5454)
  t254 = extract<47:40>(v5454)
  t255 = extract<39:32>(v5454)
  t256 = extract<31:24>(v5454)
  t257 = extract<23:16>(v5454)
  t258 = extract<15:8>(v5454)
  t259 = extract<63:56>(v5626)
  t260 = extract<55:48>(v5626)
  t261 = extract<47:40>(v5626)
  t262 = extract<39:32>(v5626)
  t263 = extract<31:24>(v5626)
  t264 = extract<23:16>(v5626)
  t265 = extract<15:8>(v5626)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141958cc1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419e9713: mov rbp, rsp
    rbp = v2770;

    // 0x1419e971d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1419e9725: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1419e9731: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1419e9742: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1419e974a: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1419e9775: mov r8, rcx
    r8 = v2868;

    // 0x1419e978c: mov rdx, rbx
    rdx = v2833;

    // 0x1419e97a2: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1419e97ae: imul rsi, r8
    rsi = v2903;

    // 0x1419e97b2: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1419e97be: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1419e97cd: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1419e97dc: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1419e97e4: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1419e97ec: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x1419e981c: imul rdx, r8
    rdx = v3014;

    // 0x1419e9832: sub rcx, rax
    rcx = t1;

    // 0x1419e9835: imul rcx, r8
    rcx = v3050;

    // 0x1419e988b: imul rcx, rdx
    rcx = v3146;

    // 0x1419e98b9: imul rsi, r8
    rsi = v3185;

    // 0x1419e98d4: mov rcx, r10
    rcx = v3102;

    // 0x1419e98f4: imul rsi, r8
    rsi = v3272;

    // 0x1419e9909: mov rsi, r13
    rsi = v2831;

    // 0x1419e9913: mov rcx, rsi
    rcx = v3324;

    // 0x1419e991a: mov rdi, rsi
    rdi = v3324;

    // 0x1419e992e: mov rbx, r13
    rbx = v2831;

    // 0x1419e9938: mov rcx, rbx
    rcx = v3364;

    // 0x1419e993f: mov r14, rbx
    r14 = v3364;

    // 0x1419e9961: mov r9, r13
    r9 = v2831;

    // 0x1419e996b: mov rcx, r9
    rcx = v3426;

    // 0x1419e9972: mov rax, r9
    rax = v3426;

    // 0x1419e9990: mov r9, r13
    r9 = v2831;

    // 0x1419e999a: mov rcx, r9
    rcx = v3484;

    // 0x1419e99a1: mov rbx, r9
    rbx = v3484;

    // 0x1419e99f9: mov rbx, r13
    rbx = v2831;

    // 0x1419e9a03: mov rcx, rbx
    rcx = v3604;

    // 0x1419e9a0a: mov r14, rbx
    r14 = v3604;

    // 0x1419e9a3c: mov rbx, r13
    rbx = v2831;

    // 0x1419e9a46: mov rcx, rbx
    rcx = v3681;

    // 0x1419e9a4d: mov r9, rbx
    r9 = v3681;

    // 0x1419e9a6f: mov rbx, r13
    rbx = v2831;

    // 0x1419e9a79: mov rcx, rbx
    rcx = v3750;

    // 0x1419e9a80: mov rdi, rbx
    rdi = v3750;

    // 0x1419e9aa1: mov r11, rcx
    r11 = v3799;

    // 0x1419e9ab2: mov rbx, r13
    rbx = v2831;

    // 0x1419e9abc: mov rcx, rbx
    rcx = v3830;

    // 0x1419e9ac3: mov rsi, rbx
    rsi = v3830;

    // 0x1419e9ae1: mov rbx, r13
    rbx = v2831;

    // 0x1419e9aeb: mov rcx, rbx
    rcx = v3888;

    // 0x1419e9af2: mov r14, rbx
    r14 = v3888;

    // 0x1419e9b24: mov rbx, rcx
    rbx = v3957;

    // 0x1419e9b3b: mov r8, r15
    r8 = v2835;

    // 0x1419e9b42: mov r14, qword ptr [rbp - 0x18]
    r14 = v3104;

    // 0x1419e9b57: sub rsi, rdx
    rsi = v4029;

    // 0x1419e9b61: imul rsi, rcx
    rsi = v4039;

    // 0x1419e9b83: mov rcx, r13
    rcx = v4083;

    // 0x1419e9b8e: mov r12, r13
    r12 = v4083;

    // 0x1419e9ba9: add rsi, rdx
    rsi = v4047;

    // 0x1419e9bac: mov rax, r12
    rax = v4152;

    // 0x1419e9bc3: add rdx, rsi
    rdx = v4159;

    // 0x1419e9bd0: mov rdi, r10
    rdi = v3102;

    // 0x1419e9bd3: xor rdi, rsi
    rdi = v4199;

    // 0x1419e9bda: mov rcx, rdi
    rcx = v4210;

    // 0x1419e9be1: mov rax, rdi
    rax = v4210;

    // 0x1419e9be8: shr rax, cl
    rax = v4225;

    // 0x1419e9bf5: mov r14, r10
    r14 = v3102;

    // 0x1419e9bf8: xor r14, rbx
    r14 = v4239;

    // 0x1419e9bff: mov rcx, r14
    rcx = v4250;

    // 0x1419e9c06: mov r15, r14
    r15 = v4250;

    // 0x1419e9c38: mov rbx, r10
    rbx = v3102;

    // 0x1419e9c3b: xor rbx, rsi
    rbx = v4317;

    // 0x1419e9c42: mov rcx, rbx
    rcx = v4328;

    // 0x1419e9c49: mov r14, rbx
    r14 = v4328;

    // 0x1419e9c6d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2870;

    // 0x1419e9c89: imul rsi, r9
    rsi = v4397;

    // 0x1419e9c9e: mov rbx, r10
    rbx = v3102;

    // 0x1419e9ca1: xor rbx, rdi
    rbx = v4431;

    // 0x1419e9ca8: mov rcx, rbx
    rcx = v4442;

    // 0x1419e9caf: mov r13, rbx
    r13 = v4442;

    // 0x1419e9cd9: mov r9, rdi
    r9 = v4513;

    // 0x1419e9ce6: xor r10, rdi
    r10 = v4517;

    // 0x1419e9ced: mov rcx, r10
    rcx = v4526;

    // 0x1419e9cf4: mov r8, r10
    r8 = v4526;

    // 0x1419e9d13: mov rax, r8
    rax = v4586;

    // 0x1419e9d41: add rax, rcx
    rax = v4639;

    // 0x1419e9d4e: mov r9, qword ptr [rbp - 0x80]
    r9 = v2928;

    // 0x1419e9d52: mov esi, r9d
    rsi = t2;

    // 0x1419e9d55: and esi, r10d
    rsi = t3;

    // 0x1419e9d5d: mov ecx, r9d
    rcx = t4;

    // 0x1419e9d60: and ecx, eax
    rcx = t5;

    // 0x1419e9d62: add ecx, ecx
    rcx = t6;

    // 0x1419e9d64: add eax, r9d
    rax = t7;

    // 0x1419e9d67: and eax, r10d
    rax = t8;

    // 0x1419e9d6a: neg ecx
    rcx = t9;

    // 0x1419e9d6c: lea edi, [r9 + rcx]
    rdi = t10;

    // 0x1419e9d70: add edi, 0x146cb8f
    rdi = t11;

    // 0x1419e9d76: and edi, r10d
    rdi = t12;

    // 0x1419e9d79: mov rdx, r9
    rdx = v4672;

    // 0x1419e9d7c: shr rdx, 0x1b
    rdx = t13;

    // 0x1419e9d80: mov ebx, edx
    rbx = t14;

    // 0x1419e9d82: and ebx, r10d
    rbx = t15;

    // 0x1419e9d85: mov r14, r9
    r14 = v4672;

    // 0x1419e9d88: shr r14, 0x1a
    r14 = t16;

    // 0x1419e9d8c: and r14d, 0x5ff9a80
    r14 = t17;

    // 0x1419e9d97: seta cl
    rcx = t18;

    // 0x1419e9da4: mov r11, qword ptr [rbp - 0x78]
    r11 = v3294;

    // 0x1419e9da8: mov r15, qword ptr [rbp - 0x70]
    r15 = v3224;

    // 0x1419e9db3: adc edx, 0x6ffcd40
    rdx = t19;

    // 0x1419e9db9: mov eax, edx
    rax = t19;

    // 0x1419e9dbb: sub eax, r14d
    rax = t20;

    // 0x1419e9dbe: sub eax, ecx
    rax = t21;

    // 0x1419e9dc0: mov r11d, eax
    r11 = t21;

    // 0x1419e9dc3: shl rax, 0x1b
    rax = t22;

    // 0x1419e9dc7: or rdi, rax
    rdi = t23;

    // 0x1419e9dca: and r11d, r10d
    r11 = t24;

    // 0x1419e9dcd: and edx, r10d
    rdx = t25;

    // 0x1419e9dd0: mov r10, r9
    r10 = v4672;

    // 0x1419e9dd3: shr r10, 0x36
    r10 = t26;

    // 0x1419e9dd7: shr r9, 0x35
    r9 = t27;

    // 0x1419e9ddb: and r9d, 0xfb
    r9 = t28;

    // 0x1419e9de2: or r14d, ecx
    r14 = t29;

    // 0x1419e9de5: neg r14d
    r14 = t30;

    // 0x1419e9df1: sete al
    rax = t31;

    // 0x1419e9df4: and eax, ecx
    rax = t32;

    // 0x1419e9dfb: seta cl
    rcx = t33;

    // 0x1419e9dfe: or ecx, eax
    rcx = t34;

    // 0x1419e9e00: add ecx, r9d
    rcx = t35;

    // 0x1419e9e05: adc r10w, 0
    r10 = t36;

    // 0x1419e9e0a: sub r10d, ecx
    r10 = t37;

    // 0x1419e9e17: and rdx, rdi
    rdx = t38;

    // 0x1419e9e1a: add r10d, 0x27d
    r10 = t39;

    // 0x1419e9e21: shl r10, 0x36
    r10 = t40;

    // 0x1419e9e25: or rdx, r10
    rdx = t41;

    // 0x1419e9e32: mov rax, qword ptr [rbp - 0x90]
    rax = v2805;

    // 0x1419e9e39: imul rcx, rax
    rcx = t42;

    // 0x1419e9e3d: sub rax, rdx
    rax = t43;

    // 0x1419e9e40: mov rdi, rax
    rdi = v5057;

    // 0x1419e9e43: mov r14, qword ptr [rbp - 0x48]
    r14 = v3710;

    // 0x1419e9e4b: add rdx, rdi
    rdx = v5042;

    // 0x1419e9e4e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4123;

    // 0x1419e9e52: or rsi, qword ptr [rbp - 0x20]
    rsi = v4011;

    // 0x1419e9e56: sub rcx, rdx
    rcx = t44;

    // 0x1419e9e59: imul rcx, rsi
    rcx = v5090;

    // 0x1419e9e67: mov r13, qword ptr [rbp - 0x38]
    r13 = v2835;

    // 0x1419e9e6e: sub r10, rdx
    r10 = t45;

    // 0x1419e9e71: sub r10, rcx
    r10 = t46;

    // 0x1419e9e7e: add r11, r10
    r11 = t47;

    // 0x1419e9e81: add rdx, rcx
    rdx = t48;

    // 0x1419e9e84: add rcx, rdi
    rcx = v5098;

    // 0x1419e9e87: sub rax, rcx
    rax = t49;

    // 0x1419e9e8a: mov r15, qword ptr [rbp - 0x40]
    r15 = v4405;

    // 0x1419e9e8e: imul r11, r15
    r11 = v5131;

    // 0x1419e9e92: add rdx, r11
    rdx = t50;

    // 0x1419e9e95: sub rax, r11
    rax = t51;

    // 0x1419e9e98: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4557;

    // 0x1419e9ea0: add rax, rdx
    rax = v5169;

    // 0x1419e9eb0: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2818;

    // 0x1419e9eb7: sub rdx, rcx
    rdx = t52;

    // 0x1419e9ec4: add rdi, rdx
    rdi = t53;

    // 0x1419e9ed7: mov r9b, byte ptr [rbp - 1]
    r9 = t54;

    // 0x1419e9ee4: or rdx, rbx
    rdx = v5185;

    // 0x1419e9eeb: add r10, rdi
    r10 = v5230;

    // 0x1419e9eee: mov r11, qword ptr [rbp - 0x58]
    r11 = v3957;

    // 0x1419e9ef9: or r9b, cl
    r9 = t54;

    // 0x1419e9efc: mov edi, r9d
    rdi = t55;

    // 0x1419e9f03: mov r9, qword ptr [rbp - 0x50]
    r9 = v2673;

    // 0x1419e9f07: mov r11, qword ptr [rbp - 0x10]
    r11 = v4651;

    // 0x1419e9f16: setne al
    rax = t56;

    // 0x1419e9f19: or al, cl
    rax = t56;

    // 0x1419e9f1b: and al, dil
    rax = t57;

    // 0x1419e9f26: or rax, rbx
    rax = v5367;

    // 0x1419e9f33: imul rcx, rax
    rcx = v5376;

    // 0x1419e9f44: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2911;

    // 0x1419e9f4b: imul rdi, r11
    rdi = v5392;

    // 0x1419e9f5d: imul rcx, rax
    rcx = v5409;

    // 0x1419e9f6e: imul rax, qword ptr [rbp - 0x98]
    rax = v2833;

    // 0x1419e9f7d: mov rax, qword ptr [rbp - 0xb0]
    rax = v2954;

    // 0x1419e9f84: sub rax, r11
    rax = t58;

    // 0x1419e9f8b: add rax, r11
    rax = v5392;

    // 0x1419e9fac: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2971;

    // 0x1419e9fb3: imul r10, rdi
    r10 = t59;

    // 0x1419e9fb7: sub rdi, rcx
    rdi = t60;

    // 0x1419e9fc4: lea rdx, [rdi + rax]
    rdx = t61;

    // 0x1419e9fcc: sub rax, rdx
    rax = v5498;

    // 0x1419e9fcf: add r10, rax
    r10 = t62;

    // 0x1419e9fd2: add r11, rax
    r11 = t63;

    // 0x1419e9fd5: add rax, rdi
    rax = t64;

    // 0x1419e9fd8: sub r10, rcx
    r10 = t65;

    // 0x1419e9fdb: sub r11, rcx
    r11 = t66;

    // 0x1419e9fde: add rdx, rcx
    rdx = v5475;

    // 0x1419e9fe1: imul r10, rsi
    r10 = v5538;

    // 0x1419e9fe5: sub r11, r10
    r11 = t67;

    // 0x1419e9fe8: sub rax, r10
    rax = t68;

    // 0x1419e9feb: add rdx, r10
    rdx = t69;

    // 0x1419e9fee: mov rcx, r11
    rcx = v5566;

    // 0x1419e9ff1: imul rcx, r15
    rcx = v5590;

    // 0x1419e9ff5: sub rax, rcx
    rax = t70;

    // 0x1419e9ff8: add rdx, rcx
    rdx = t71;

    // 0x1419ea005: add rcx, rdx
    rcx = t72;

    // 0x1419ea00c: add rcx, rax
    rcx = v5614;

    // 0x1419ea020: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3549;

    // 0x1419ea02a: imul rax, qword ptr [rbp - 0x20]
    rax = v5649;

    // 0x1419ea047: add rcx, rax
    rcx = v5661;

    // 0x1419ea06f: add rdx, rax
    rdx = v5727;

    // 0x1419ea079: or rsi, r14
    rsi = v5083;

    // 0x1419ea086: imul rax, rsi
    rax = v5765;

    // 0x1419ea094: imul rsi, rcx
    rsi = v5771;

    // 0x1419ea0a5: imul rcx, r15
    rcx = v5779;

    // 0x1419ea0c7: add rax, rdx
    rax = v5821;

    // 0x1419ea0db: mov r12, r9
    r12 = v5305;

    // 0x1419ea0e5: pop rbp
    rbp = v2057;

    // 0x1403fe022: mov rsp, r12
    rsp = v5855;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5191;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5269;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5394;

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
    r9 = v5454;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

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
    rdx = v5626;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fe032: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t73;
    *(uint8_t*)0x7fff001fee4e = t74;
    *(uint8_t*)0x7fff001fee4d = t75;
    *(uint8_t*)0x7fff001fee4c = t76;
    *(uint8_t*)0x7fff001fee4b = t77;
    *(uint8_t*)0x7fff001fee4a = t78;
    *(uint8_t*)0x7fff001fee49 = t79;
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
    *(uint8_t*)0x7fff001fee77 = t80;
    *(uint8_t*)0x7fff001fee76 = t81;
    *(uint8_t*)0x7fff001fee75 = t82;
    *(uint8_t*)0x7fff001fee74 = t83;
    *(uint8_t*)0x7fff001fee73 = t84;
    *(uint8_t*)0x7fff001fee72 = t85;
    *(uint8_t*)0x7fff001fee71 = t86;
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
    *(uint8_t*)0x7fff001fee97 = t87;
    *(uint8_t*)0x7fff001fee96 = t88;
    *(uint8_t*)0x7fff001fee95 = t89;
    *(uint8_t*)0x7fff001fee94 = t90;
    *(uint8_t*)0x7fff001fee93 = t91;
    *(uint8_t*)0x7fff001fee92 = t92;
    *(uint8_t*)0x7fff001fee91 = t93;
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
    *(uint8_t*)0x7fff001feecf = t94;
    *(uint8_t*)0x7fff001feece = t95;
    *(uint8_t*)0x7fff001feecd = t96;
    *(uint8_t*)0x7fff001feecc = t97;
    *(uint8_t*)0x7fff001feecb = t98;
    *(uint8_t*)0x7fff001feeca = t99;
    *(uint8_t*)0x7fff001feec9 = t100;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t101;
    *(uint8_t*)0x7fff001fee26 = t102;
    *(uint8_t*)0x7fff001fee25 = t103;
    *(uint8_t*)0x7fff001fee24 = t104;
    *(uint8_t*)0x7fff001fee23 = t105;
    *(uint8_t*)0x7fff001fee22 = t106;
    *(uint8_t*)0x7fff001fee21 = t107;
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
    *(uint8_t*)0x7fff001fef2f = t108;
    *(uint8_t*)0x7fff001fef2e = t109;
    *(uint8_t*)0x7fff001fef2d = t110;
    *(uint8_t*)0x7fff001fef2c = t111;
    *(uint8_t*)0x7fff001fef2b = t112;
    *(uint8_t*)0x7fff001fef2a = t113;
    *(uint8_t*)0x7fff001fef29 = t114;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t115;
    *(uint8_t*)0x7fff001fef3e = t116;
    *(uint8_t*)0x7fff001fef3d = t117;
    *(uint8_t*)0x7fff001fef3c = t118;
    *(uint8_t*)0x7fff001fef3b = t119;
    *(uint8_t*)0x7fff001fef3a = t120;
    *(uint8_t*)0x7fff001fef39 = t121;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t122;
    *(uint8_t*)0x7fff001fef46 = t123;
    *(uint8_t*)0x7fff001fef45 = t124;
    *(uint8_t*)0x7fff001fef44 = t125;
    *(uint8_t*)0x7fff001fef43 = t126;
    *(uint8_t*)0x7fff001fef42 = t127;
    *(uint8_t*)0x7fff001fef41 = t128;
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
    *(uint8_t*)0x7fff001fef67 = t129;
    *(uint8_t*)0x7fff001fef66 = t130;
    *(uint8_t*)0x7fff001fef65 = t131;
    *(uint8_t*)0x7fff001fef64 = t132;
    *(uint8_t*)0x7fff001fef63 = t133;
    *(uint8_t*)0x7fff001fef62 = t134;
    *(uint8_t*)0x7fff001fef61 = t135;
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
    *(uint8_t*)0x7fff001fef97 = t136;
    *(uint8_t*)0x7fff001fef96 = t137;
    *(uint8_t*)0x7fff001fef95 = t138;
    *(uint8_t*)0x7fff001fef94 = t139;
    *(uint8_t*)0x7fff001fef93 = t140;
    *(uint8_t*)0x7fff001fef92 = t141;
    *(uint8_t*)0x7fff001fef91 = t142;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t143;
    *(uint8_t*)0x7fff001fef9e = t144;
    *(uint8_t*)0x7fff001fef9d = t145;
    *(uint8_t*)0x7fff001fef9c = t146;
    *(uint8_t*)0x7fff001fef9b = t147;
    *(uint8_t*)0x7fff001fef9a = t148;
    *(uint8_t*)0x7fff001fef99 = t149;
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
    *(uint8_t*)0x7fff001fefb7 = t150;
    *(uint8_t*)0x7fff001fefb6 = t151;
    *(uint8_t*)0x7fff001fefb5 = t152;
    *(uint8_t*)0x7fff001fefb4 = t153;
    *(uint8_t*)0x7fff001fefb3 = t154;
    *(uint8_t*)0x7fff001fefb2 = t155;
    *(uint8_t*)0x7fff001fefb1 = t156;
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

    // 0x14047bd9a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141958cd2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141958ce3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419e9712: push rbp
    *(uint8_t*)0x7fff001fee37 = t129;
    *(uint8_t*)0x7fff001fee36 = t130;
    *(uint8_t*)0x7fff001fee35 = t131;
    *(uint8_t*)0x7fff001fee34 = t132;
    *(uint8_t*)0x7fff001fee33 = t133;
    *(uint8_t*)0x7fff001fee32 = t134;
    *(uint8_t*)0x7fff001fee31 = t135;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419e9721: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x2c;
    *(uint8_t*)0x7fff001fee0e = 0xbd;
    *(uint8_t*)0x7fff001fee0d = 0x7e;
    *(uint8_t*)0x7fff001fee0c = 0x5b;
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0x60;
    *(uint8_t*)0x7fff001fee09 = 0xf6;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x1419e972a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t157;
    *(uint8_t*)0x7fff001feda6 = t158;
    *(uint8_t*)0x7fff001feda5 = t159;
    *(uint8_t*)0x7fff001feda4 = t160;
    *(uint8_t*)0x7fff001feda3 = t161;
    *(uint8_t*)0x7fff001feda2 = t162;
    *(uint8_t*)0x7fff001feda1 = t163;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1419e9736: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t164;
    *(uint8_t*)0x7fff001fed96 = t165;
    *(uint8_t*)0x7fff001fed95 = t166;
    *(uint8_t*)0x7fff001fed94 = t167;
    *(uint8_t*)0x7fff001fed93 = t168;
    *(uint8_t*)0x7fff001fed92 = t169;
    *(uint8_t*)0x7fff001fed91 = t170;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x1419e975c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x178c5841016c15e5;

    // 0x1419e975f: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1419e976f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x178c5841016c15e6;

    // 0x1419e97a7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t171;
    *(uint8_t*)0x7fff001fed8e = t172;
    *(uint8_t*)0x7fff001fed8d = t173;
    *(uint8_t*)0x7fff001fed8c = t174;
    *(uint8_t*)0x7fff001fed8b = t175;
    *(uint8_t*)0x7fff001fed8a = t176;
    *(uint8_t*)0x7fff001fed89 = t177;
    *(uint64_t*)0x7fff001fed88 = v2911;

    // 0x1419e97ba: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t178;
    *(uint8_t*)0x7fff001fedb6 = t179;
    *(uint8_t*)0x7fff001fedb5 = t180;
    *(uint8_t*)0x7fff001fedb4 = t181;
    *(uint8_t*)0x7fff001fedb3 = t182;
    *(uint8_t*)0x7fff001fedb2 = t183;
    *(uint8_t*)0x7fff001fedb1 = t184;
    *(uint64_t*)0x7fff001fedb0 = v2928;

    // 0x1419e97c6: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v2941;

    // 0x1419e97d5: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t185;
    *(uint8_t*)0x7fff001fed86 = t186;
    *(uint8_t*)0x7fff001fed85 = t187;
    *(uint8_t*)0x7fff001fed84 = t188;
    *(uint8_t*)0x7fff001fed83 = t189;
    *(uint8_t*)0x7fff001fed82 = t190;
    *(uint8_t*)0x7fff001fed81 = t191;
    *(uint64_t*)0x7fff001fed80 = v2954;

    // 0x1419e97f4: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t192;
    *(uint8_t*)0x7fff001fed7e = t193;
    *(uint8_t*)0x7fff001fed7d = t194;
    *(uint8_t*)0x7fff001fed7c = t195;
    *(uint8_t*)0x7fff001fed7b = t196;
    *(uint8_t*)0x7fff001fed7a = t197;
    *(uint8_t*)0x7fff001fed79 = t198;
    *(uint64_t*)0x7fff001fed78 = v2971;

    // 0x1419e97fb: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001ff02f = t199;
    *(uint8_t*)0x7fff001ff02e = t200;
    *(uint8_t*)0x7fff001ff02d = t201;
    *(uint8_t*)0x7fff001ff02c = t202;
    *(uint8_t*)0x7fff001ff02b = t203;
    *(uint8_t*)0x7fff001ff02a = t204;
    *(uint8_t*)0x7fff001ff029 = t205;
    *(uint64_t*)0x7fff001ff028 = v2969;

    // 0x1419e982f: mov dword ptr [rdx + rax], esi
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x10;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x1000;

    // 0x1419e9850: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x5ccef447b5a6a22b;

    // 0x1419e9853: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1419e9863: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x5ccef447b5a6a22c;

    // 0x1419e986d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3104;

    // 0x1419e9871: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v2833;

    // 0x1419e98b5: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2870;

    // 0x1419e98c0: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x24;
    *(uint8_t*)0x7fff001fedc6 = 0x99;
    *(uint8_t*)0x7fff001fedc5 = 0x5d;
    *(uint8_t*)0x7fff001fedc4 = 0x88;
    *(uint8_t*)0x7fff001fedc3 = 0x70;
    *(uint8_t*)0x7fff001fedc2 = 0x9e;
    *(uint8_t*)0x7fff001fedc1 = 0xdd;
    *(uint64_t*)0x7fff001fedc0 = v3224;

    // 0x1419e98fb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3294;

    // 0x1419e99d2: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x55;
    *(uint8_t*)0x7fff001fedae = 0xbc;
    *(uint8_t*)0x7fff001fedad = 0x4b;
    *(uint8_t*)0x7fff001fedac = 0x5;
    *(uint8_t*)0x7fff001fedab = 0x4c;
    *(uint8_t*)0x7fff001fedaa = 0xfe;
    *(uint8_t*)0x7fff001feda9 = 0x7b;
    *(uint64_t*)0x7fff001feda8 = v3549;

    // 0x1419e9a2b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x99cf410f290d9b09;

    // 0x1419e9a5a: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3710;

    // 0x1419e9aa4: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x22;
    *(uint8_t*)0x7fff001fedce = 0x88;
    *(uint8_t*)0x7fff001fedcd = 0x82;
    *(uint8_t*)0x7fff001fedcc = 0xda;
    *(uint8_t*)0x7fff001fedcb = 0xfb;
    *(uint8_t*)0x7fff001fedca = 0x23;
    *(uint8_t*)0x7fff001fedc9 = 0xae;
    *(uint64_t*)0x7fff001fedc8 = v3799;

    // 0x1419e9b09: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x65;
    *(uint8_t*)0x7fff001fedd6 = 0x7e;
    *(uint8_t*)0x7fff001fedd5 = 0x23;
    *(uint8_t*)0x7fff001fedd4 = 0xd5;
    *(uint8_t*)0x7fff001fedd3 = 0xc0;
    *(uint8_t*)0x7fff001fedd2 = 0x86;
    *(uint8_t*)0x7fff001fedd1 = 0xfa;
    *(uint64_t*)0x7fff001fedd0 = v3919;

    // 0x1419e9b27: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x1a;
    *(uint8_t*)0x7fff001fedde = 0x3;
    *(uint8_t*)0x7fff001feddd = 0xa3;
    *(uint8_t*)0x7fff001feddc = 0xc6;
    *(uint8_t*)0x7fff001feddb = 0x17;
    *(uint8_t*)0x7fff001fedda = 0xa6;
    *(uint8_t*)0x7fff001fedd9 = 0x48;
    *(uint64_t*)0x7fff001fedd8 = v3957;

    // 0x1419e9b35: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x30;

    // 0x1419e9b3e: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0xeb;
    *(uint8_t*)0x7fff001fedfe = 0x42;
    *(uint8_t*)0x7fff001fedfd = 0xa6;
    *(uint8_t*)0x7fff001fedfc = 0x30;
    *(uint8_t*)0x7fff001fedfb = 0x52;
    *(uint8_t*)0x7fff001fedfa = 0x71;
    *(uint8_t*)0x7fff001fedf9 = 0xf7;
    *(uint64_t*)0x7fff001fedf8 = v2835;

    // 0x1419e9b49: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4011;

    // 0x1419e9b8a: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1419e9b9b: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4123;

    // 0x1419e9c85: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4405;

    // 0x1419e9cd2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7488c493774b1855;

    // 0x1419e9d05: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4557;

    // 0x1419e9d44: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x5b;
    *(uint8_t*)0x7fff001fee26 = 0xea;
    *(uint8_t*)0x7fff001fee25 = 0xf4;
    *(uint8_t*)0x7fff001fee24 = 0x10;
    *(uint8_t*)0x7fff001fee23 = 0xbd;
    *(uint8_t*)0x7fff001fee22 = 0x9d;
    *(uint8_t*)0x7fff001fee21 = 0xa;
    *(uint64_t*)0x7fff001fee20 = v4651;

    // 0x1419e9d52: mov esi, r9d
    *(bytes<0>*)<sym> = t206;

    // 0x1419e9d55: and esi, r10d
    *(bytes<0>*)<sym> = t207;

    // 0x1419e9d5d: mov ecx, r9d
    *(bytes<0>*)<sym> = t206;

    // 0x1419e9d60: and ecx, eax
    *(bytes<0>*)<sym> = t208;

    // 0x1419e9d62: add ecx, ecx
    *(bytes<0>*)<sym> = t209;

    // 0x1419e9d64: add eax, r9d
    *(bytes<0>*)<sym> = t210;

    // 0x1419e9d67: and eax, r10d
    *(bytes<0>*)<sym> = t211;

    // 0x1419e9d6a: neg ecx
    *(bytes<0>*)<sym> = t212;

    // 0x1419e9d6c: lea edi, [r9 + rcx]
    *(bytes<0>*)<sym> = t213;

    // 0x1419e9d70: add edi, 0x146cb8f
    *(bytes<0>*)<sym> = t214;

    // 0x1419e9d76: and edi, r10d
    *(bytes<0>*)<sym> = t215;

    // 0x1419e9d80: mov ebx, edx
    *(bytes<0>*)<sym> = t216;

    // 0x1419e9d82: and ebx, r10d
    *(bytes<0>*)<sym> = t217;

    // 0x1419e9d8c: and r14d, 0x5ff9a80
    *(bytes<0>*)<sym> = t218;

    // 0x1419e9d95: cmp edi, eax
    *(bytes<0>*)<sym> = t219;

    // 0x1419e9dac: mov qword ptr [r13 + r15], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4809;

    // 0x1419e9db1: cmp eax, esi
    *(bytes<0>*)<sym> = t220;

    // 0x1419e9db3: adc edx, 0x6ffcd40
    *(bytes<0>*)<sym> = t221;

    // 0x1419e9dbb: sub eax, r14d
    *(bytes<0>*)<sym> = t222;

    // 0x1419e9dbe: sub eax, ecx
    *(bytes<0>*)<sym> = t223;

    // 0x1419e9dca: and r11d, r10d
    *(bytes<0>*)<sym> = t224;

    // 0x1419e9dcd: and edx, r10d
    *(bytes<0>*)<sym> = t225;

    // 0x1419e9ddb: and r9d, 0xfb
    *(bytes<0>*)<sym> = t226;

    // 0x1419e9de2: or r14d, ecx
    *(bytes<0>*)<sym> = t227;

    // 0x1419e9de5: neg r14d
    *(bytes<0>*)<sym> = t228;

    // 0x1419e9dea: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = t229;

    // 0x1419e9df4: and eax, ecx
    *(bytes<0>*)<sym> = t230;

    // 0x1419e9df8: cmp r11d, edx
    *(bytes<0>*)<sym> = t231;

    // 0x1419e9dfe: or ecx, eax
    *(bytes<0>*)<sym> = t232;

    // 0x1419e9e00: add ecx, r9d
    *(bytes<0>*)<sym> = t233;

    // 0x1419e9e03: cmp edx, ebx
    *(bytes<0>*)<sym> = t234;

    // 0x1419e9e0a: sub r10d, ecx
    *(bytes<0>*)<sym> = t235;

    // 0x1419e9e1a: add r10d, 0x27d
    *(bytes<0>*)<sym> = t236;

    // 0x1419e9efc: mov edi, r9d
    *(bytes<0>*)<sym> = t237;

    // 0x1419e9f0b: mov qword ptr [r9], r11
    *(uint8_t*)0x7fff001fee47 = 0x5b;
    *(uint8_t*)0x7fff001fee46 = 0xea;
    *(uint8_t*)0x7fff001fee45 = 0xf4;
    *(uint8_t*)0x7fff001fee44 = 0x10;
    *(uint8_t*)0x7fff001fee43 = 0xbd;
    *(uint8_t*)0x7fff001fee42 = 0x9d;
    *(uint8_t*)0x7fff001fee41 = 0xa;
    *(uint64_t*)0x7fff001fee40 = v5307;

    // 0x1419e9f0e: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t238;
    *(uint8_t*)0x7fff001fee4e = t239;
    *(uint8_t*)0x7fff001fee4d = t240;
    *(uint8_t*)0x7fff001fee4c = t241;
    *(uint8_t*)0x7fff001fee4b = t242;
    *(uint8_t*)0x7fff001fee4a = t243;
    *(uint8_t*)0x7fff001fee49 = t244;
    *(uint64_t*)0x7fff001fee48 = v5191;

    // 0x1419e9f12: mov qword ptr [r9 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x10;
    *(uint64_t*)0x7fff001fee70 = v5269;

    // 0x1419e9f4f: mov qword ptr [r9 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t245;
    *(uint8_t*)0x7fff001fee96 = t246;
    *(uint8_t*)0x7fff001fee95 = t247;
    *(uint8_t*)0x7fff001fee94 = t248;
    *(uint8_t*)0x7fff001fee93 = t249;
    *(uint8_t*)0x7fff001fee92 = t250;
    *(uint8_t*)0x7fff001fee91 = t251;
    *(uint64_t*)0x7fff001fee90 = v5394;

    // 0x1419e9f76: mov qword ptr [r9 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5425;

    // 0x1419e9f8e: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t252;
    *(uint8_t*)0x7fff001fef2e = t253;
    *(uint8_t*)0x7fff001fef2d = t254;
    *(uint8_t*)0x7fff001fef2c = t255;
    *(uint8_t*)0x7fff001fef2b = t256;
    *(uint8_t*)0x7fff001fef2a = t257;
    *(uint8_t*)0x7fff001fef29 = t258;
    *(uint64_t*)0x7fff001fef28 = v5454;

    // 0x1419ea00f: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t259;
    *(uint8_t*)0x7fff001fefb6 = t260;
    *(uint8_t*)0x7fff001fefb5 = t261;
    *(uint8_t*)0x7fff001fefb4 = t262;
    *(uint8_t*)0x7fff001fefb3 = t263;
    *(uint8_t*)0x7fff001fefb2 = t264;
    *(uint8_t*)0x7fff001fefb1 = t265;
    *(uint64_t*)0x7fff001fefb0 = v5626;

    // 0x1419ea072: mov qword ptr [r9 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x7d;
    *(uint8_t*)0x7fff001fefde = 0x4;
    *(uint8_t*)0x7fff001fefdd = 0xe;
    *(uint8_t*)0x7fff001fefdc = 0x23;
    *(uint8_t*)0x7fff001fefdb = 0xbf;
    *(uint8_t*)0x7fff001fefda = 0xc3;
    *(uint8_t*)0x7fff001fefd9 = 0xa2;
    *(uint64_t*)0x7fff001fefd8 = v5739;

    // 0x1403fe025: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xe0;
    *(uint64_t*)0x7fff001fee38 = 0x1403fe02a;

    // 0x1403fe032: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xe0;
    *(uint64_t*)0x7fff001feff8 = 0x1403fe036;

    // 0x19f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
