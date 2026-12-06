# Devirtualized pseudocode — chain bdll_1803e235b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e235b` |
| seed | `0x15e6e2ad21aaa872` |
| insns_emulated | `861` |
| expected_insns | `769` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 759 |
| raw mem_writes | 1026 |
| stmts after lifting | 1785 |
| constant-only writes before fold | 1177 |
| constant-only writes after fold  | 1177 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 545 |
| CSE duplicate RHS avoided | 8 |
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
    t1 = (v2826 - v2820)
    t2 = (v3136 - v2954)
    t3 = (v2824 - v3706)
    t4 = (v3708 - v3724)
    t5 = (v3739 + v3731)
    t6 = (v3724 + v3706)
    t7 = (v3753 + v3749)
    t8 = (v5180 ^ v5176)
    t9 = (v5182 * v5176)
   t10 = (v5193 >> 0x3c)
   t11 = (v5202 >> 0x20)
   t12 = (v5204 >> (zext<64>(extract<7:0>(v5195)) & 0x3f))
   t13 = (v5220 ^ v5218)
   t14 = (v5222 * v5218)
   t15 = (v5233 >> 0x3c)
   t16 = (v5242 >> 0x20)
   t17 = (v5244 >> (zext<64>(extract<7:0>(v5235)) & 0x3f))
   t18 = (v5211 ^ v5189)
   t19 = (v5258 * v5176)
   t20 = (v5251 ^ v5229)
   t21 = (v5269 * v5218)
   t22 = (v5276 ^ v5265)
   t23 = (v5287 ^ v5280)
   t24 = (v5298 ^ v5296)
   t25 = (v5300 * v5296)
   t26 = (v5311 >> 0x3c)
   t27 = (v5320 >> 0x20)
   t28 = (v5322 >> (zext<64>(extract<7:0>(v5313)) & 0x3f))
   t29 = (v5329 ^ v5307)
   t30 = (v5336 * v5296)
   t31 = (v5343 ^ v5265)
   t32 = (v5354 ^ v5347)
   t33 = (v5356 | v5289)
   t34 = concat(0x0, ((v5420 == 1) ? 0x1 : 0x0))
   t35 = (v5433 ^ v5431)
   t36 = (v5435 * v5431)
   t37 = (v5446 >> 0x3c)
   t38 = (v5455 >> 0x20)
   t39 = (v5457 >> (zext<64>(extract<7:0>(v5448)) & 0x3f))
   t40 = (v5464 ^ v5442)
   t41 = (v5471 * v5431)
   t42 = (v5478 ^ v5265)
   t43 = concat(0x0, ((v5504 == 1) ? 0x1 : 0x0))
   t44 = (v5510 ^ v5508)
   t45 = (v5512 * v5508)
   t46 = (v5523 >> 0x3c)
   t47 = (v5532 >> 0x20)
   t48 = (v5534 >> (zext<64>(extract<7:0>(v5525)) & 0x3f))
   t49 = (v5541 ^ v5519)
   t50 = (v5557 * v5508)
   t51 = (v5564 ^ v5265)
   t52 = (v5607 + v5599)
   t53 = (v5178 - v5691)
   t54 = (v4517 - v5691)
   t55 = (v5725 - v5712)
   t56 = (v5753 + v5745)
   t57 = (v5693 - v5745)
   t58 = -(v5783)
   t59 = (v5813 - v5815)
   t60 = concat(extract<63:8>(v5599), 0x1)
   t61 = zext<?>(v5838)
   t62 = concat(extract<63:8>(v5839), 0x2d)
   t63 = concat(extract<63:8>(v5691), 0x1)
   t64 = -(v6015)
   t65 = (v6027 - v6029)
   t66 = (v6047 - v6015)
   t67 = (v6049 - v6043)
   t68 = (v6015 + v6069)
   t69 = (v6019 - v6069)
   t70 = -(v6107)
   t71 = (v6029 + v6039)
   t72 = (v6154 - v6146)
   t73 = (v6170 - v6146)
   t74 = (v6193 + v6185)
   t75 = -(v6231)
   t76 = (v6721 * v6719)
   t77 = (v6727 >> 0x20)
   t78 = (v6736 >> 0x3c)
   t79 = (v6729 >> (zext<64>(extract<7:0>(v6738)) & 0x3f))
   t80 = (v6745 ^ v6723)
   t81 = (v6752 * v6719)
   t82 = (v6759 ^ v6717)
   t83 = (v6770 * v6763)
   t84 = (v6776 ^ v6772)
   t85 = (v6763 * v6793)
   t86 = (v6799 ^ v6795)
   t87 = (v6818 * v6715)
   t88 = extract<127:64>((zext<?>(v6818) * zext<?>(v6715)))
   t89 = extract<63:0>(bvudiv(concat(v6821, v6820), zext<?>(v6607)))
   t90 = extract<63:0>(bvurem(concat(v6821, v6820), zext<?>(v6607)))
   t91 = extract<63:56>(v2059)
   t92 = extract<55:48>(v2059)
   t93 = extract<47:40>(v2059)
   t94 = extract<39:32>(v2059)
   t95 = extract<31:24>(v2059)
   t96 = extract<23:16>(v2059)
   t97 = extract<15:8>(v2059)
   t98 = extract<63:56>(v2050)
   t99 = extract<55:48>(v2050)
  t100 = extract<47:40>(v2050)
  t101 = extract<39:32>(v2050)
  t102 = extract<31:24>(v2050)
  t103 = extract<23:16>(v2050)
  t104 = extract<15:8>(v2050)
  t105 = extract<63:56>(v2056)
  t106 = extract<55:48>(v2056)
  t107 = extract<47:40>(v2056)
  t108 = extract<39:32>(v2056)
  t109 = extract<31:24>(v2056)
  t110 = extract<23:16>(v2056)
  t111 = extract<15:8>(v2056)
  t112 = extract<63:56>(v2048)
  t113 = extract<55:48>(v2048)
  t114 = extract<47:40>(v2048)
  t115 = extract<39:32>(v2048)
  t116 = extract<31:24>(v2048)
  t117 = extract<23:16>(v2048)
  t118 = extract<15:8>(v2048)
  t119 = extract<63:56>(v2049)
  t120 = extract<55:48>(v2049)
  t121 = extract<47:40>(v2049)
  t122 = extract<39:32>(v2049)
  t123 = extract<31:24>(v2049)
  t124 = extract<23:16>(v2049)
  t125 = extract<15:8>(v2049)
  t126 = extract<63:56>(v2055)
  t127 = extract<55:48>(v2055)
  t128 = extract<47:40>(v2055)
  t129 = extract<39:32>(v2055)
  t130 = extract<31:24>(v2055)
  t131 = extract<23:16>(v2055)
  t132 = extract<15:8>(v2055)
  t133 = extract<63:56>(v2054)
  t134 = extract<55:48>(v2054)
  t135 = extract<47:40>(v2054)
  t136 = extract<39:32>(v2054)
  t137 = extract<31:24>(v2054)
  t138 = extract<23:16>(v2054)
  t139 = extract<15:8>(v2054)
  t140 = extract<63:56>(v2051)
  t141 = extract<55:48>(v2051)
  t142 = extract<47:40>(v2051)
  t143 = extract<39:32>(v2051)
  t144 = extract<31:24>(v2051)
  t145 = extract<23:16>(v2051)
  t146 = extract<15:8>(v2051)
  t147 = extract<63:56>(v2247)
  t148 = extract<55:48>(v2247)
  t149 = extract<47:40>(v2247)
  t150 = extract<39:32>(v2247)
  t151 = extract<31:24>(v2247)
  t152 = extract<23:16>(v2247)
  t153 = extract<15:8>(v2247)
  t154 = extract<63:56>(v2058)
  t155 = extract<55:48>(v2058)
  t156 = extract<47:40>(v2058)
  t157 = extract<39:32>(v2058)
  t158 = extract<31:24>(v2058)
  t159 = extract<23:16>(v2058)
  t160 = extract<15:8>(v2058)
  t161 = extract<63:56>(v2053)
  t162 = extract<55:48>(v2053)
  t163 = extract<47:40>(v2053)
  t164 = extract<39:32>(v2053)
  t165 = extract<31:24>(v2053)
  t166 = extract<23:16>(v2053)
  t167 = extract<15:8>(v2053)
  t168 = extract<63:56>(v2057)
  t169 = extract<55:48>(v2057)
  t170 = extract<47:40>(v2057)
  t171 = extract<39:32>(v2057)
  t172 = extract<31:24>(v2057)
  t173 = extract<23:16>(v2057)
  t174 = extract<15:8>(v2057)
  t175 = extract<63:56>(v2805)
  t176 = extract<55:48>(v2805)
  t177 = extract<47:40>(v2805)
  t178 = extract<39:32>(v2805)
  t179 = extract<31:24>(v2805)
  t180 = extract<23:16>(v2805)
  t181 = extract<15:8>(v2805)
  t182 = extract<63:56>(v2899)
  t183 = extract<55:48>(v2899)
  t184 = extract<47:40>(v2899)
  t185 = extract<39:32>(v2899)
  t186 = extract<31:24>(v2899)
  t187 = extract<23:16>(v2899)
  t188 = extract<15:8>(v2899)
  t189 = extract<63:56>(v2941)
  t190 = extract<55:48>(v2941)
  t191 = extract<47:40>(v2941)
  t192 = extract<39:32>(v2941)
  t193 = extract<31:24>(v2941)
  t194 = extract<23:16>(v2941)
  t195 = extract<15:8>(v2941)
  t196 = extract<63:56>(v2956)
  t197 = extract<55:48>(v2956)
  t198 = extract<47:40>(v2956)
  t199 = extract<39:32>(v2956)
  t200 = extract<31:24>(v2956)
  t201 = extract<23:16>(v2956)
  t202 = extract<15:8>(v2956)
  t203 = extract<63:56>(v2969)
  t204 = extract<55:48>(v2969)
  t205 = extract<47:40>(v2969)
  t206 = extract<39:32>(v2969)
  t207 = extract<31:24>(v2969)
  t208 = extract<23:16>(v2969)
  t209 = extract<15:8>(v2969)
  t210 = extract<63:56>(v2995)
  t211 = extract<55:48>(v2995)
  t212 = extract<47:40>(v2995)
  t213 = extract<39:32>(v2995)
  t214 = extract<31:24>(v2995)
  t215 = extract<23:16>(v2995)
  t216 = extract<15:8>(v2995)
  t217 = extract<63:56>(v3021)
  t218 = extract<55:48>(v3021)
  t219 = extract<47:40>(v3021)
  t220 = extract<39:32>(v3021)
  t221 = extract<31:24>(v3021)
  t222 = extract<23:16>(v3021)
  t223 = extract<15:8>(v3021)
  t224 = (v5482 - v5489)
  t225 = extract<31:0>(v5836)
  t226 = extract<63:56>(v5811)
  t227 = extract<55:48>(v5811)
  t228 = extract<47:40>(v5811)
  t229 = extract<39:32>(v5811)
  t230 = extract<31:24>(v5811)
  t231 = extract<23:16>(v5811)
  t232 = extract<15:8>(v5811)
  t233 = extract<63:56>(v5996)
  t234 = extract<55:48>(v5996)
  t235 = extract<47:40>(v5996)
  t236 = extract<39:32>(v5996)
  t237 = extract<31:24>(v5996)
  t238 = extract<23:16>(v5996)
  t239 = extract<15:8>(v5996)
  t240 = extract<63:56>(v6127)
  t241 = extract<55:48>(v6127)
  t242 = extract<47:40>(v6127)
  t243 = extract<39:32>(v6127)
  t244 = extract<31:24>(v6127)
  t245 = extract<23:16>(v6127)
  t246 = extract<15:8>(v6127)
  t247 = extract<63:56>(v6251)
  t248 = extract<55:48>(v6251)
  t249 = extract<47:40>(v6251)
  t250 = extract<39:32>(v6251)
  t251 = extract<31:24>(v6251)
  t252 = extract<23:16>(v6251)
  t253 = extract<15:8>(v6251)
  t254 = extract<63:56>(v6643)
  t255 = extract<55:48>(v6643)
  t256 = extract<47:40>(v6643)
  t257 = extract<39:32>(v6643)
  t258 = extract<31:24>(v6643)
  t259 = extract<23:16>(v6643)
  t260 = extract<15:8>(v6643)
  t261 = extract<63:56>(v6601)
  t262 = extract<55:48>(v6601)
  t263 = extract<47:40>(v6601)
  t264 = extract<39:32>(v6601)
  t265 = extract<31:24>(v6601)
  t266 = extract<23:16>(v6601)
  t267 = extract<15:8>(v6601)
  t268 = extract<63:56>(v6635)
  t269 = extract<55:48>(v6635)
  t270 = extract<47:40>(v6635)
  t271 = extract<39:32>(v6635)
  t272 = extract<31:24>(v6635)
  t273 = extract<23:16>(v6635)
  t274 = extract<15:8>(v6635)
  t275 = (v6629 & v6778)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c67ee4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180603733: mov rbp, rsp
    rbp = v2770;

    // 0x18060373d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180603745: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180603751: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x180603756: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x18060375e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18060376d: mov rdi, rcx
    rdi = v2824;

    // 0x180603770: sub rdi, rsi
    rdi = t1;

    // 0x1806037ae: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1806037d3: imul rdi, r8
    rdi = v2828;

    // 0x1806037d7: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1806037e6: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1806037ee: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1806037fd: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18060381b: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x18060382a: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x180603839: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180603869: or rsi, r10
    rsi = v3040;

    // 0x180603889: mov rdi, rcx
    rdi = v2824;

    // 0x18060388f: imul rdi, r8
    rdi = v3113;

    // 0x180603897: mov rsi, rcx
    rsi = v2824;

    // 0x18060389a: sub rsi, rdx
    rsi = t2;

    // 0x18060389d: imul rsi, r8
    rsi = v3138;

    // 0x1806038da: mov rdx, rcx
    rdx = v2824;

    // 0x1806038e0: mov rdi, rdx
    rdi = v3213;

    // 0x1806038f3: imul r10, r8
    r10 = v3233;

    // 0x18060397f: add rsi, rdi
    rsi = v3306;

    // 0x18060399f: mov rax, r15
    rax = v2897;

    // 0x1806039ba: sub rdi, r10
    rdi = v3438;

    // 0x1806039d4: add rsi, r10
    rsi = v3464;

    // 0x1806039d7: mov r15, qword ptr [rbp - 0x18]
    r15 = v2867;

    // 0x1806039df: add rsi, rbx
    rsi = v3483;

    // 0x1806039ef: mov r10, r14
    r10 = v3008;

    // 0x180603a0f: imul rbx, r8
    rbx = v3526;

    // 0x180603a52: add rsi, rdi
    rsi = v3571;

    // 0x180603a79: sub rdx, rdi
    rdx = v3648;

    // 0x180603a8c: add rsi, rdi
    rsi = v3674;

    // 0x180603a93: add rsi, r10
    rsi = v3682;

    // 0x180603aa4: mov rax, qword ptr [rbp - 0x20]
    rax = v3021;

    // 0x180603aa8: sub rcx, rax
    rcx = t3;

    // 0x180603aab: mov rdx, r8
    rdx = v2935;

    // 0x180603aae: imul rdx, rcx
    rdx = v3708;

    // 0x180603abf: sub rcx, rsi
    rcx = t4;

    // 0x180603acc: add rdi, rcx
    rdi = t5;

    // 0x180603acf: imul rdi, r8
    rdi = v3741;

    // 0x180603ad3: add rsi, rax
    rsi = t6;

    // 0x180603ae0: mov r14, r10
    r14 = v3704;

    // 0x180603ae3: xor r14, rbx
    r14 = v3761;

    // 0x180603aea: mov rcx, r14
    rcx = v3772;

    // 0x180603af1: mov r8, r14
    r8 = v3772;

    // 0x180603afb: add rsi, rdi
    rsi = t7;

    // 0x180603b0f: mov r14, r10
    r14 = v3704;

    // 0x180603b12: xor r14, rbx
    r14 = v3820;

    // 0x180603b19: mov rcx, r14
    rcx = v3831;

    // 0x180603b20: mov rdi, r14
    rdi = v3831;

    // 0x180603b4b: mov r14, r10
    r14 = v3704;

    // 0x180603b4e: xor r14, r8
    r14 = v3888;

    // 0x180603b55: mov rcx, r14
    rcx = v3899;

    // 0x180603b5c: mov r15, r14
    r15 = v3899;

    // 0x180603b92: mov r15, r10
    r15 = v3704;

    // 0x180603b95: xor r15, r14
    r15 = v3969;

    // 0x180603b9c: mov rcx, r15
    rcx = v3980;

    // 0x180603baa: mov r12, r15
    r12 = v3980;

    // 0x180603bde: mov r15, r10
    r15 = v3704;

    // 0x180603be1: xor r15, r14
    r15 = v4061;

    // 0x180603be8: mov rcx, r15
    rcx = v4072;

    // 0x180603bef: mov r12, r15
    r12 = v4072;

    // 0x180603c1b: mov rax, qword ptr [rbp - 0x20]
    rax = v3021;

    // 0x180603c1f: mov rax, qword ptr [rdx + rax]
    rax = v3272;

    // 0x180603c42: mov rdx, r10
    rdx = v3704;

    // 0x180603c45: xor rdx, rax
    rdx = v4182;

    // 0x180603c4c: mov rcx, rdx
    rcx = v4193;

    // 0x180603c53: mov r8, rdx
    r8 = v4193;

    // 0x180603c6a: mov r14, r10
    r14 = v3704;

    // 0x180603c6d: xor r14, rdi
    r14 = v4229;

    // 0x180603c74: mov rcx, r14
    rcx = v4240;

    // 0x180603c7b: mov rdx, r14
    rdx = v4240;

    // 0x180603c9d: mov rdi, r10
    rdi = v3704;

    // 0x180603ca0: xor rdi, rax
    rdi = v4291;

    // 0x180603ca7: mov rcx, rdi
    rcx = v4302;

    // 0x180603cae: mov r14, rdi
    r14 = v4302;

    // 0x180603cc5: mov rdx, rcx
    rdx = v4333;

    // 0x180603ce6: mov rdi, rax
    rdi = v4373;

    // 0x180603d11: sub rax, rbx
    rax = v4426;

    // 0x180603d1f: mov rcx, rdx
    rcx = v4340;

    // 0x180603d32: mov rdi, r10
    rdi = v3704;

    // 0x180603d3c: xor r10, r14
    r10 = v4464;

    // 0x180603d43: mov rcx, r10
    rcx = v4486;

    // 0x180603d4a: mov r15, r10
    r15 = v4486;

    // 0x180603d5e: mov r11, qword ptr [rcx + rsi]
    r11 = v3272;

    // 0x180603d8e: mov r10, rsi
    r10 = v4570;

    // 0x180603d9f: mov rsi, rdi
    rsi = v4466;

    // 0x180603da2: xor rsi, rdx
    rsi = v4590;

    // 0x180603da9: mov rcx, rsi
    rcx = v4601;

    // 0x180603db0: mov r9, rsi
    r9 = v4601;

    // 0x180603dc4: add rax, rbx
    rax = v4413;

    // 0x180603dc7: sub r9, rax
    r9 = v4641;

    // 0x180603ddb: add r14, rax
    r14 = v4648;

    // 0x180603de8: mov r8, r11
    r8 = v4517;

    // 0x180603df2: mov rcx, r8
    rcx = v4697;

    // 0x180603df9: mov rsi, r8
    rsi = v4697;

    // 0x180603e0d: mov rbx, r11
    rbx = v4517;

    // 0x180603e17: mov rcx, rbx
    rcx = v4737;

    // 0x180603e1e: mov rax, rbx
    rax = v4737;

    // 0x180603e50: mov r8, r11
    r8 = v4517;

    // 0x180603e5a: mov rcx, r8
    rcx = v4815;

    // 0x180603e61: mov r9, r8
    r9 = v4815;

    // 0x180603e92: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2897;

    // 0x180603ea3: sub r8, r14
    r8 = v4906;

    // 0x180603eb1: mov r10, r8
    r10 = v4929;

    // 0x180603ecb: mov r8, r11
    r8 = v4517;

    // 0x180603ed5: mov rcx, r8
    rcx = v4973;

    // 0x180603edc: mov r9, r8
    r9 = v4973;

    // 0x180603f0f: mov r8, rsi
    r8 = v5046;

    // 0x180603f20: mov rsi, r11
    rsi = v4517;

    // 0x180603f2a: mov rcx, rsi
    rcx = v5077;

    // 0x180603f31: mov rdi, rsi
    rdi = v5077;

    // 0x180603f49: mov rax, rdi
    rax = v5117;

    // 0x180603f4c: sub rax, r14
    rax = v5135;

    // 0x180603f4f: sub rax, r10
    rax = v5137;

    // 0x180603f52: mov rdi, r10
    rdi = v4933;

    // 0x180603f70: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2956;

    // 0x180603f77: mov rsi, r12
    rsi = v5178;

    // 0x180603f7a: xor rsi, rax
    rsi = t8;

    // 0x180603f7d: imul rsi, rax
    rsi = t9;

    // 0x180603f81: mov rcx, rsi
    rcx = v5189;

    // 0x180603f84: shr rcx, 0x3c
    rcx = t10;

    // 0x180603f88: mov rdx, rsi
    rdx = v5189;

    // 0x180603f8b: shr rdx, 0x20
    rdx = t11;

    // 0x180603f8f: shr rdx, cl
    rdx = t12;

    // 0x180603f9c: mov r13, r12
    r13 = v5178;

    // 0x180603f9f: xor r13, r9
    r13 = t13;

    // 0x180603fa2: imul r13, r9
    r13 = t14;

    // 0x180603fa6: mov rcx, r13
    rcx = v5229;

    // 0x180603fa9: shr rcx, 0x3c
    rcx = t15;

    // 0x180603fad: mov rbx, r13
    rbx = v5229;

    // 0x180603fb0: shr rbx, 0x20
    rbx = t16;

    // 0x180603fb4: shr rbx, cl
    rbx = t17;

    // 0x180603fb7: xor rdx, rsi
    rdx = t18;

    // 0x180603fba: imul rdx, rax
    rdx = t19;

    // 0x180603fbe: xor rbx, r13
    rbx = t20;

    // 0x180603fc1: imul rbx, r9
    rbx = t21;

    // 0x180603fc5: xor rbx, rdx
    rbx = t22;

    // 0x180603fd2: xor r9, rbx
    r9 = t23;

    // 0x180603fdf: mov rsi, r12
    rsi = v5178;

    // 0x180603fe2: xor rsi, rax
    rsi = t24;

    // 0x180603fe5: imul rsi, rax
    rsi = t25;

    // 0x180603fe9: mov rcx, rsi
    rcx = v5307;

    // 0x180603fec: shr rcx, 0x3c
    rcx = t26;

    // 0x180603ff0: mov rbx, rsi
    rbx = v5307;

    // 0x180603ff3: shr rbx, 0x20
    rbx = t27;

    // 0x180603ff7: shr rbx, cl
    rbx = t28;

    // 0x180603ffa: xor rbx, rsi
    rbx = t29;

    // 0x180603ffd: imul rbx, rax
    rbx = t30;

    // 0x180604001: xor rbx, rdx
    rbx = t31;

    // 0x18060400e: xor rcx, rbx
    rcx = t32;

    // 0x180604015: mov rax, qword ptr [rbp - 0x18]
    rax = v2867;

    // 0x180604022: add rsi, r14
    rsi = v4678;

    // 0x18060402f: sub rdi, rsi
    rdi = v5388;

    // 0x18060403e: or rcx, r9
    rcx = t33;

    // 0x180604041: sete bl
    rbx = t34;

    // 0x180604050: mov rax, r12
    rax = v5178;

    // 0x180604053: xor rax, r9
    rax = t35;

    // 0x180604056: imul rax, r9
    rax = t36;

    // 0x18060405a: mov rcx, rax
    rcx = v5442;

    // 0x18060405d: shr rcx, 0x3c
    rcx = t37;

    // 0x180604061: mov r13, rax
    r13 = v5442;

    // 0x180604064: shr r13, 0x20
    r13 = t38;

    // 0x180604068: shr r13, cl
    r13 = t39;

    // 0x18060406b: xor r13, rax
    r13 = t40;

    // 0x18060406e: imul r13, r9
    r13 = t41;

    // 0x180604072: xor r13, rdx
    r13 = t42;

    // 0x180604085: sete r15b
    r15 = t43;

    // 0x180604093: mov rax, r12
    rax = v5178;

    // 0x180604096: xor rax, r8
    rax = t44;

    // 0x180604099: imul rax, r8
    rax = t45;

    // 0x18060409d: mov rcx, rax
    rcx = v5519;

    // 0x1806040a0: shr rcx, 0x3c
    rcx = t46;

    // 0x1806040a4: mov r13, rax
    r13 = v5519;

    // 0x1806040a7: shr r13, 0x20
    r13 = t47;

    // 0x1806040ab: shr r13, cl
    r13 = t48;

    // 0x1806040b4: xor r13, rax
    r13 = t49;

    // 0x1806040b7: imul r13, r8
    r13 = t50;

    // 0x1806040bb: xor r13, rdx
    r13 = t51;

    // 0x1806040be: sub r13, r14
    r13 = v5568;

    // 0x1806040c1: sub r13, qword ptr [rbp - 0x60]
    r13 = v5575;

    // 0x1806040c5: sub r13, r10
    r13 = v5583;

    // 0x1806040c8: sub r13, rdi
    r13 = v5591;

    // 0x1806040d5: add rax, r13
    rax = t52;

    // 0x1806040d8: add rsi, qword ptr [rbp - 0x58]
    rsi = v2792;

    // 0x1806040dc: add rsi, rdi
    rsi = v5617;

    // 0x1806040f0: add rcx, rax
    rcx = v5635;

    // 0x1806040f7: mov rax, qword ptr [rbp - 0x20]
    rax = v4436;

    // 0x180604106: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2805;

    // 0x18060410d: sub r12, rdx
    r12 = t53;

    // 0x180604114: or r8, qword ptr [rbp - 0x50]
    r8 = v5701;

    // 0x180604118: mov rax, r8
    rax = v5703;

    // 0x18060411b: imul rax, r12
    rax = v5693;

    // 0x18060411f: mov r9, qword ptr [rbp - 0x28]
    r9 = v5046;

    // 0x180604123: or r9, qword ptr [rbp - 0x48]
    r9 = v4916;

    // 0x180604127: sub r11, rdx
    r11 = t54;

    // 0x18060412a: sub r11, rax
    r11 = t55;

    // 0x180604131: add r11, rax
    r11 = v5712;

    // 0x180604134: mov rax, rdx
    rax = v5691;

    // 0x180604137: add rax, r11
    rax = t56;

    // 0x18060413a: sub r12, r11
    r12 = t57;

    // 0x180604142: add rax, r12
    rax = v5755;

    // 0x180604145: add r12, r11
    r12 = v5745;

    // 0x180604148: neg r12
    r12 = t58;

    // 0x18060414f: add r12, rax
    r12 = v5775;

    // 0x180604152: mov r10, r12
    r10 = v5803;

    // 0x180604155: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2899;

    // 0x18060415c: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2995;

    // 0x180604163: sub r11, r14
    r11 = t59;

    // 0x180604171: mov r13b, byte ptr [rbp - 5]
    r13 = t60;

    // 0x180604175: mov eax, r13d
    rax = t61;

    // 0x180604178: or al, sil
    rax = t62;

    // 0x180604181: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5022;

    // 0x180604189: setne dl
    rdx = t63;

    // 0x18060418c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4546;

    // 0x180604197: or dl, bl
    rdx = t63;

    // 0x1806041a0: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x1806041a7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5647;

    // 0x1806041ea: add r10, r14
    r10 = v5815;

    // 0x1806041f2: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2941;

    // 0x1806041f9: mov r14, qword ptr [rbp - 0x88]
    r14 = v3704;

    // 0x180604200: sub r14, rsi
    r14 = t64;

    // 0x180604203: mov r11, qword ptr [rbp - 0xf8]
    r11 = v2982;

    // 0x18060420a: mov r10, qword ptr [rbp - 0x100]
    r10 = v2969;

    // 0x180604211: sub r11, r10
    r11 = t65;

    // 0x180604214: imul r11, r8
    r11 = v6031;

    // 0x180604218: imul r8, r14
    r8 = v6019;

    // 0x18060421c: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3272;

    // 0x180604223: sub rbx, rsi
    rbx = t66;

    // 0x180604226: sub rbx, r8
    rbx = t67;

    // 0x18060422d: add rbx, r8
    rbx = v6043;

    // 0x180604230: add rsi, rbx
    rsi = t68;

    // 0x180604233: sub r14, rbx
    r14 = t69;

    // 0x180604236: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5398;

    // 0x18060423e: add rsi, r14
    rsi = v6077;

    // 0x180604241: add r14, rbx
    r14 = v6069;

    // 0x180604244: neg r14
    r14 = t70;

    // 0x18060424b: add r14, rsi
    r14 = v6099;

    // 0x180604256: add r10, r11
    r10 = t71;

    // 0x180604259: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4154;

    // 0x180604260: sub rbx, r10
    rbx = t72;

    // 0x180604275: sub rsi, r10
    rsi = t73;

    // 0x180604278: sub rsi, rbx
    rsi = v6177;

    // 0x180604285: add rdi, rsi
    rdi = t74;

    // 0x180604288: add r10, rbx
    r10 = v6146;

    // 0x18060428b: add rbx, r11
    rbx = v6039;

    // 0x180604292: add r10, rdi
    r10 = v6203;

    // 0x180604295: add rbx, rdi
    rbx = v6211;

    // 0x180604298: neg rbx
    rbx = t75;

    // 0x18060429f: add rbx, r10
    rbx = v6223;

    // 0x1806042aa: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3008;

    // 0x1806042cf: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4395;

    // 0x1806042e4: add rdi, rbx
    rdi = v6298;

    // 0x1806042ec: sub rbx, rdi
    rbx = v6294;

    // 0x1806042f9: add r8, rbx
    r8 = v6320;

    // 0x180604301: sub rbx, r8
    rbx = v6312;

    // 0x18060430e: add r10, rbx
    r10 = v6342;

    // 0x180604316: sub rbx, r10
    rbx = v6334;

    // 0x180604323: add r11, rbx
    r11 = v6364;

    // 0x18060432b: sub rbx, r11
    rbx = v6356;

    // 0x180604338: add r14, rbx
    r14 = v6386;

    // 0x18060433f: sub rbx, r14
    rbx = v6378;

    // 0x18060434c: add r13, rbx
    r13 = v6408;

    // 0x180604353: or r15, rdx
    r15 = v6093;

    // 0x180604359: or rax, r15
    rax = v6429;

    // 0x18060435c: imul rax, rsi
    rax = v6282;

    // 0x180604397: add rax, qword ptr [rbp - 0xe8]
    rax = v2818;

    // 0x18060439e: add rax, rdi
    rax = v6501;

    // 0x1806043a1: add rax, r8
    rax = v6509;

    // 0x1806043a4: add rax, r10
    rax = v6517;

    // 0x1806043a7: add rax, r11
    rax = v6525;

    // 0x1806043aa: add rax, r14
    rax = v6533;

    // 0x1806043ad: add rax, r13
    rax = v6541;

    // 0x1806043c8: pop rbp
    rbp = v2057;

    // 0x1803f6bd1: mov rsp, r12
    rsp = v5891;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5811;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5996;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6127;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6251;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v6447;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6617;

    // 0x18014a178: mov rax, rcx
    rax = v6615;

    // 0x18014a185: mov rsi, rcx
    rsi = v6615;

    // 0x18014a188: imul rsi, r11
    rsi = t76;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6723;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t77;

    // 0x18014a193: mov rcx, rsi
    rcx = v6723;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t78;

    // 0x18014a19a: shr rdx, cl
    rdx = t79;

    // 0x18014a19d: xor rdx, rsi
    rdx = t80;

    // 0x18014a1a0: imul rdx, r11
    rdx = t81;

    // 0x18014a1a4: xor rdx, rax
    rdx = t82;

    // 0x18014a1b1: imul rax, rdx
    rax = t83;

    // 0x18014a1bf: xor rcx, rax
    rcx = t84;

    // 0x18014a1d1: imul rdx, rax
    rdx = t85;

    // 0x18014a1df: xor rsi, rdx
    rsi = t86;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6778;

    // 0x18014a1ea: mov rax, r11
    rax = v6808;

    // 0x18014a1ed: mul r10
    rax = t87;
    rdx = t88;

    // 0x18014a1f0: div r8
    rax = t89;
    rdx = t90;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t91;
    *(uint8_t*)0x7fff001fee4e = t92;
    *(uint8_t*)0x7fff001fee4d = t93;
    *(uint8_t*)0x7fff001fee4c = t94;
    *(uint8_t*)0x7fff001fee4b = t95;
    *(uint8_t*)0x7fff001fee4a = t96;
    *(uint8_t*)0x7fff001fee49 = t97;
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
    *(uint8_t*)0x7fff001fee7f = t98;
    *(uint8_t*)0x7fff001fee7e = t99;
    *(uint8_t*)0x7fff001fee7d = t100;
    *(uint8_t*)0x7fff001fee7c = t101;
    *(uint8_t*)0x7fff001fee7b = t102;
    *(uint8_t*)0x7fff001fee7a = t103;
    *(uint8_t*)0x7fff001fee79 = t104;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t105;
    *(uint8_t*)0x7fff001fee26 = t106;
    *(uint8_t*)0x7fff001fee25 = t107;
    *(uint8_t*)0x7fff001fee24 = t108;
    *(uint8_t*)0x7fff001fee23 = t109;
    *(uint8_t*)0x7fff001fee22 = t110;
    *(uint8_t*)0x7fff001fee21 = t111;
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
    *(uint8_t*)0x7fff001feebf = t112;
    *(uint8_t*)0x7fff001feebe = t113;
    *(uint8_t*)0x7fff001feebd = t114;
    *(uint8_t*)0x7fff001feebc = t115;
    *(uint8_t*)0x7fff001feebb = t116;
    *(uint8_t*)0x7fff001feeba = t117;
    *(uint8_t*)0x7fff001feeb9 = t118;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t119;
    *(uint8_t*)0x7fff001feec6 = t120;
    *(uint8_t*)0x7fff001feec5 = t121;
    *(uint8_t*)0x7fff001feec4 = t122;
    *(uint8_t*)0x7fff001feec3 = t123;
    *(uint8_t*)0x7fff001feec2 = t124;
    *(uint8_t*)0x7fff001feec1 = t125;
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
    *(uint8_t*)0x7fff001feee7 = t126;
    *(uint8_t*)0x7fff001feee6 = t127;
    *(uint8_t*)0x7fff001feee5 = t128;
    *(uint8_t*)0x7fff001feee4 = t129;
    *(uint8_t*)0x7fff001feee3 = t130;
    *(uint8_t*)0x7fff001feee2 = t131;
    *(uint8_t*)0x7fff001feee1 = t132;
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
    *(uint8_t*)0x7fff001feeff = t133;
    *(uint8_t*)0x7fff001feefe = t134;
    *(uint8_t*)0x7fff001feefd = t135;
    *(uint8_t*)0x7fff001feefc = t136;
    *(uint8_t*)0x7fff001feefb = t137;
    *(uint8_t*)0x7fff001feefa = t138;
    *(uint8_t*)0x7fff001feef9 = t139;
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
    *(uint8_t*)0x7fff001fef0f = t140;
    *(uint8_t*)0x7fff001fef0e = t141;
    *(uint8_t*)0x7fff001fef0d = t142;
    *(uint8_t*)0x7fff001fef0c = t143;
    *(uint8_t*)0x7fff001fef0b = t144;
    *(uint8_t*)0x7fff001fef0a = t145;
    *(uint8_t*)0x7fff001fef09 = t146;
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
    *(uint8_t*)0x7fff001fef37 = t147;
    *(uint8_t*)0x7fff001fef36 = t148;
    *(uint8_t*)0x7fff001fef35 = t149;
    *(uint8_t*)0x7fff001fef34 = t150;
    *(uint8_t*)0x7fff001fef33 = t151;
    *(uint8_t*)0x7fff001fef32 = t152;
    *(uint8_t*)0x7fff001fef31 = t153;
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
    *(uint8_t*)0x7fff001fef67 = t154;
    *(uint8_t*)0x7fff001fef66 = t155;
    *(uint8_t*)0x7fff001fef65 = t156;
    *(uint8_t*)0x7fff001fef64 = t157;
    *(uint8_t*)0x7fff001fef63 = t158;
    *(uint8_t*)0x7fff001fef62 = t159;
    *(uint8_t*)0x7fff001fef61 = t160;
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
    *(uint8_t*)0x7fff001fef7f = t161;
    *(uint8_t*)0x7fff001fef7e = t162;
    *(uint8_t*)0x7fff001fef7d = t163;
    *(uint8_t*)0x7fff001fef7c = t164;
    *(uint8_t*)0x7fff001fef7b = t165;
    *(uint8_t*)0x7fff001fef7a = t166;
    *(uint8_t*)0x7fff001fef79 = t167;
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
    *(uint8_t*)0x7fff001fefbf = t168;
    *(uint8_t*)0x7fff001fefbe = t169;
    *(uint8_t*)0x7fff001fefbd = t170;
    *(uint8_t*)0x7fff001fefbc = t171;
    *(uint8_t*)0x7fff001fefbb = t172;
    *(uint8_t*)0x7fff001fefba = t173;
    *(uint8_t*)0x7fff001fefb9 = t174;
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

    // 0x1803e2372: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c67ef5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c67f06: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180603732: push rbp
    *(uint8_t*)0x7fff001fee37 = t168;
    *(uint8_t*)0x7fff001fee36 = t169;
    *(uint8_t*)0x7fff001fee35 = t170;
    *(uint8_t*)0x7fff001fee34 = t171;
    *(uint8_t*)0x7fff001fee33 = t172;
    *(uint8_t*)0x7fff001fee32 = t173;
    *(uint8_t*)0x7fff001fee31 = t174;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180603741: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x91;
    *(uint8_t*)0x7fff001fedde = 0xd6;
    *(uint8_t*)0x7fff001feddd = 0xa4;
    *(uint8_t*)0x7fff001feddc = 0xf6;
    *(uint8_t*)0x7fff001feddb = 0xbb;
    *(uint8_t*)0x7fff001fedda = 0xb8;
    *(uint8_t*)0x7fff001fedd9 = 0xd8;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x18060374a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t175;
    *(uint8_t*)0x7fff001fed66 = t176;
    *(uint8_t*)0x7fff001fed65 = t177;
    *(uint8_t*)0x7fff001fed64 = t178;
    *(uint8_t*)0x7fff001fed63 = t179;
    *(uint8_t*)0x7fff001fed62 = t180;
    *(uint8_t*)0x7fff001fed61 = t181;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x18060377d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x509318ebb2cbaf6b;

    // 0x180603790: cmp r13, rax
    *(bytes<0>*)<sym> = 0x509318ebb2cbaf6c;

    // 0x180603796: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2867;

    // 0x1806037a7: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7644e3513e183078;

    // 0x1806037b3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t182;
    *(uint8_t*)0x7fff001fed56 = t183;
    *(uint8_t*)0x7fff001fed55 = t184;
    *(uint8_t*)0x7fff001fed54 = t185;
    *(uint8_t*)0x7fff001fed53 = t186;
    *(uint8_t*)0x7fff001fed52 = t187;
    *(uint8_t*)0x7fff001fed51 = t188;
    *(uint64_t*)0x7fff001fed50 = v2899;

    // 0x1806037c4: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7644e3513e183077;

    // 0x1806037ca: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1806037df: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t189;
    *(uint8_t*)0x7fff001fed46 = t190;
    *(uint8_t*)0x7fff001fed45 = t191;
    *(uint8_t*)0x7fff001fed44 = t192;
    *(uint8_t*)0x7fff001fed43 = t193;
    *(uint8_t*)0x7fff001fed42 = t194;
    *(uint8_t*)0x7fff001fed41 = t195;
    *(uint64_t*)0x7fff001fed40 = v2941;

    // 0x1806037f6: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t196;
    *(uint8_t*)0x7fff001fed7e = t197;
    *(uint8_t*)0x7fff001fed7d = t198;
    *(uint8_t*)0x7fff001fed7c = t199;
    *(uint8_t*)0x7fff001fed7b = t200;
    *(uint8_t*)0x7fff001fed7a = t201;
    *(uint8_t*)0x7fff001fed79 = t202;
    *(uint64_t*)0x7fff001fed78 = v2956;

    // 0x180603805: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t203;
    *(uint8_t*)0x7fff001fed36 = t204;
    *(uint8_t*)0x7fff001fed35 = t205;
    *(uint8_t*)0x7fff001fed34 = t206;
    *(uint8_t*)0x7fff001fed33 = t207;
    *(uint8_t*)0x7fff001fed32 = t208;
    *(uint8_t*)0x7fff001fed31 = t209;
    *(uint64_t*)0x7fff001fed30 = v2969;

    // 0x180603814: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v2982;

    // 0x180603823: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t210;
    *(uint8_t*)0x7fff001fed76 = t211;
    *(uint8_t*)0x7fff001fed75 = t212;
    *(uint8_t*)0x7fff001fed74 = t213;
    *(uint8_t*)0x7fff001fed73 = t214;
    *(uint8_t*)0x7fff001fed72 = t215;
    *(uint8_t*)0x7fff001fed71 = t216;
    *(uint64_t*)0x7fff001fed70 = v2995;

    // 0x180603832: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3008;

    // 0x180603841: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t217;
    *(uint8_t*)0x7fff001fee16 = t218;
    *(uint8_t*)0x7fff001fee15 = t219;
    *(uint8_t*)0x7fff001fee14 = t220;
    *(uint8_t*)0x7fff001fee13 = t221;
    *(uint8_t*)0x7fff001fee12 = t222;
    *(uint8_t*)0x7fff001fee11 = t223;
    *(uint64_t*)0x7fff001fee10 = v3021;

    // 0x18060385e: cmp r10, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180603893: mov qword ptr [rdi + rsi], r10
    *(uint64_t*)0x7fff001fed18 = v3103;

    // 0x1806038ae: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x4f;
    *(uint8_t*)0x7fff001fed2e = 0xd1;
    *(uint8_t*)0x7fff001fed2d = 0x68;
    *(uint8_t*)0x7fff001fed2c = 0x9d;
    *(uint8_t*)0x7fff001fed2b = 0xa9;
    *(uint8_t*)0x7fff001fed2a = 0x25;
    *(uint8_t*)0x7fff001fed29 = 0xbb;
    *(uint64_t*)0x7fff001fed28 = v3152;

    // 0x1806038c2: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xfa;
    *(uint8_t*)0x7fff001fed26 = 0x23;
    *(uint8_t*)0x7fff001fed25 = 0x8b;
    *(uint8_t*)0x7fff001fed24 = 0xcf;
    *(uint8_t*)0x7fff001fed23 = 0x1c;
    *(uint8_t*)0x7fff001fed22 = 0x6f;
    *(uint8_t*)0x7fff001fed21 = 0x1;
    *(uint64_t*)0x7fff001fed20 = v3172;

    // 0x1806038c9: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fed18 = v3172;

    // 0x180603917: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0xac;
    *(uint8_t*)0x7fff001fed5e = 0x70;
    *(uint8_t*)0x7fff001fed5d = 0x7c;
    *(uint8_t*)0x7fff001fed5c = 0x3d;
    *(uint8_t*)0x7fff001fed5b = 0x2a;
    *(uint8_t*)0x7fff001fed5a = 0xec;
    *(uint8_t*)0x7fff001fed59 = 0xfe;
    *(uint64_t*)0x7fff001fed58 = v3272;

    // 0x180603928: mov qword ptr [rdi + rsi], r9
    *(uint8_t*)0x7fff001fed1f = 0xac;
    *(uint8_t*)0x7fff001fed1e = 0x70;
    *(uint8_t*)0x7fff001fed1d = 0x7c;
    *(uint8_t*)0x7fff001fed1c = 0x3d;
    *(uint8_t*)0x7fff001fed1b = 0x2a;
    *(uint8_t*)0x7fff001fed1a = 0xec;
    *(uint8_t*)0x7fff001fed19 = 0xfe;
    *(uint64_t*)0x7fff001fed18 = v3272;

    // 0x180603943: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xd10b60f0aaaa8109;

    // 0x180603946: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x180603957: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xd10b60f0aaaa810a;

    // 0x1806039a2: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2897;

    // 0x1806039cd: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x180603a20: mov qword ptr [rdi + rsi], r10
    *(uint8_t*)0x180320adf = 0x0;
    *(uint8_t*)0x180320ade = 0x0;
    *(uint8_t*)0x180320add = 0x0;
    *(uint8_t*)0x180320adc = 0x0;
    *(uint8_t*)0x180320adb = 0x0;
    *(uint8_t*)0x180320ada = 0x0;
    *(uint8_t*)0x180320ad9 = 0x0;
    *(uint64_t*)0x180320ad8 = v3548;

    // 0x180603b7d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x88b3a241913299e;

    // 0x180603b84: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180603ba3: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x180603bca: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdbc33af13d521095;

    // 0x180603bd0: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180603bff: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x180603c18: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2f8ca561aef6d4c6;

    // 0x180603c23: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xac;
    *(uint8_t*)0x7fff001fed86 = 0x70;
    *(uint8_t*)0x7fff001fed85 = 0x7c;
    *(uint8_t*)0x7fff001fed84 = 0x3d;
    *(uint8_t*)0x7fff001fed83 = 0x2a;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0xfe;
    *(uint64_t*)0x7fff001fed80 = v4154;

    // 0x180603c31: mov dword ptr [rbp - 0x2c], edi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x180603c34: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180603cc8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x55;
    *(uint8_t*)0x7fff001fed9e = 0x64;
    *(uint8_t*)0x7fff001fed9d = 0x78;
    *(uint8_t*)0x7fff001fed9c = 0x1f;
    *(uint8_t*)0x7fff001fed9b = 0x41;
    *(uint8_t*)0x7fff001fed9a = 0x3c;
    *(uint8_t*)0x7fff001fed99 = 0x11;
    *(uint64_t*)0x7fff001fed98 = v4333;

    // 0x180603ce9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xdc;
    *(uint8_t*)0x7fff001feda6 = 0xdc;
    *(uint8_t*)0x7fff001feda5 = 0x46;
    *(uint8_t*)0x7fff001feda4 = 0xd4;
    *(uint8_t*)0x7fff001feda3 = 0x3f;
    *(uint8_t*)0x7fff001feda2 = 0xf9;
    *(uint8_t*)0x7fff001feda1 = 0x6f;
    *(uint64_t*)0x7fff001feda0 = v4373;

    // 0x180603cf6: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4395;

    // 0x180603d17: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4436;

    // 0x180603d35: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3704;

    // 0x180603d7c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x25;
    *(uint8_t*)0x7fff001fedbe = 0xf6;
    *(uint8_t*)0x7fff001fedbd = 0x2d;
    *(uint8_t*)0x7fff001fedbc = 0xfb;
    *(uint8_t*)0x7fff001fedbb = 0x62;
    *(uint8_t*)0x7fff001fedba = 0xe5;
    *(uint8_t*)0x7fff001fedb9 = 0x3b;
    *(uint64_t*)0x7fff001fedb8 = v4546;

    // 0x180603d91: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4570;

    // 0x180603e82: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x1e;
    *(uint8_t*)0x7fff001fedf6 = 0x40;
    *(uint8_t*)0x7fff001fedf5 = 0xdb;
    *(uint8_t*)0x7fff001fedf4 = 0x98;
    *(uint8_t*)0x7fff001fedf3 = 0xf4;
    *(uint8_t*)0x7fff001fedf2 = 0x29;
    *(uint8_t*)0x7fff001fedf1 = 0x44;
    *(uint64_t*)0x7fff001fedf0 = v2822;

    // 0x180603e8c: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x2c;

    // 0x180603ea9: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4916;

    // 0x180603eb7: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x47;
    *(uint8_t*)0x7fff001fedc6 = 0x9f;
    *(uint8_t*)0x7fff001fedc5 = 0xff;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x9c;
    *(uint8_t*)0x7fff001fedc2 = 0xf7;
    *(uint8_t*)0x7fff001fedc1 = 0x3f;
    *(uint64_t*)0x7fff001fedc0 = v4935;

    // 0x180603efd: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x51;
    *(uint8_t*)0x7fff001fedce = 0x30;
    *(uint8_t*)0x7fff001fedcd = 0xd6;
    *(uint8_t*)0x7fff001fedcc = 0xb8;
    *(uint8_t*)0x7fff001fedcb = 0xd6;
    *(uint8_t*)0x7fff001fedca = 0x81;
    *(uint8_t*)0x7fff001fedc9 = 0x94;
    *(uint64_t*)0x7fff001fedc8 = v5022;

    // 0x180603f12: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5046;

    // 0x180603f45: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x5d;
    *(uint8_t*)0x7fff001fedb6 = 0x60;
    *(uint8_t*)0x7fff001fedb5 = 0x4f;
    *(uint8_t*)0x7fff001fedb4 = 0xdc;
    *(uint8_t*)0x7fff001fedb3 = 0x51;
    *(uint8_t*)0x7fff001fedb2 = 0x2f;
    *(uint8_t*)0x7fff001fedb1 = 0x76;
    *(uint64_t*)0x7fff001fedb0 = v5117;

    // 0x180603f55: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4933;

    // 0x180604036: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5398;

    // 0x180604082: cmp r13, rax
    *(bytes<0>*)<sym> = t224;

    // 0x1806040f3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x8c;
    *(uint8_t*)0x7fff001fee1e = 0x1;
    *(uint8_t*)0x7fff001fee1d = 0xc7;
    *(uint8_t*)0x7fff001fee1c = 0xc5;
    *(uint8_t*)0x7fff001fee1b = 0x81;
    *(uint8_t*)0x7fff001fee1a = 0x46;
    *(uint8_t*)0x7fff001fee19 = 0x51;
    *(uint64_t*)0x7fff001fee18 = v5647;

    // 0x180604175: mov eax, r13d
    *(bytes<0>*)<sym> = t225;

    // 0x1806041ab: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x8c;
    *(uint8_t*)0x7fff001fee46 = 0x1;
    *(uint8_t*)0x7fff001fee45 = 0xc7;
    *(uint8_t*)0x7fff001fee44 = 0xc5;
    *(uint8_t*)0x7fff001fee43 = 0x81;
    *(uint8_t*)0x7fff001fee42 = 0x46;
    *(uint8_t*)0x7fff001fee41 = 0x51;
    *(uint64_t*)0x7fff001fee40 = v5893;

    // 0x1806041af: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t226;
    *(uint8_t*)0x7fff001fee7e = t227;
    *(uint8_t*)0x7fff001fee7d = t228;
    *(uint8_t*)0x7fff001fee7c = t229;
    *(uint8_t*)0x7fff001fee7b = t230;
    *(uint8_t*)0x7fff001fee7a = t231;
    *(uint8_t*)0x7fff001fee79 = t232;
    *(uint64_t*)0x7fff001fee78 = v5811;

    // 0x1806041d7: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint32_t*)0x7fff001fee24 = 0x1;

    // 0x1806041ed: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t233;
    *(uint8_t*)0x7fff001feebe = t234;
    *(uint8_t*)0x7fff001feebd = t235;
    *(uint8_t*)0x7fff001feebc = t236;
    *(uint8_t*)0x7fff001feebb = t237;
    *(uint8_t*)0x7fff001feeba = t238;
    *(uint8_t*)0x7fff001feeb9 = t239;
    *(uint64_t*)0x7fff001feeb8 = v5996;

    // 0x18060424e: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t240;
    *(uint8_t*)0x7fff001feec6 = t241;
    *(uint8_t*)0x7fff001feec5 = t242;
    *(uint8_t*)0x7fff001feec4 = t243;
    *(uint8_t*)0x7fff001feec3 = t244;
    *(uint8_t*)0x7fff001feec2 = t245;
    *(uint8_t*)0x7fff001feec1 = t246;
    *(uint64_t*)0x7fff001feec0 = v6127;

    // 0x1806042a2: mov qword ptr [r12 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = t247;
    *(uint8_t*)0x7fff001fef0e = t248;
    *(uint8_t*)0x7fff001fef0d = t249;
    *(uint8_t*)0x7fff001fef0c = t250;
    *(uint8_t*)0x7fff001fef0b = t251;
    *(uint8_t*)0x7fff001fef0a = t252;
    *(uint8_t*)0x7fff001fef09 = t253;
    *(uint64_t*)0x7fff001fef08 = v6251;

    // 0x180604367: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6447;

    // 0x180604381: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x1f;
    *(uint8_t*)0x7fff001fefde = 0x25;
    *(uint8_t*)0x7fff001fefdd = 0x2e;
    *(uint8_t*)0x7fff001fefdc = 0xbe;
    *(uint8_t*)0x7fff001fefdb = 0x8b;
    *(uint8_t*)0x7fff001fefda = 0x4e;
    *(uint8_t*)0x7fff001fefd9 = 0xa8;
    *(uint64_t*)0x7fff001fefd8 = v6476;

    // 0x1803f6bd4: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x6b;
    *(uint64_t*)0x7fff001fee38 = 0x1803f6bd9;

    // 0x1803f6be1: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x6b;
    *(uint64_t*)0x7fff001feff8 = 0x1803f6be6;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t254;
    *(uint8_t*)0x7fff001feff6 = t255;
    *(uint8_t*)0x7fff001feff5 = t256;
    *(uint8_t*)0x7fff001feff4 = t257;
    *(uint8_t*)0x7fff001feff3 = t258;
    *(uint8_t*)0x7fff001feff2 = t259;
    *(uint8_t*)0x7fff001feff1 = t260;
    *(uint64_t*)0x7fff001feff0 = v6643;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t261;
    *(uint8_t*)0x7fff001fefee = t262;
    *(uint8_t*)0x7fff001fefed = t263;
    *(uint8_t*)0x7fff001fefec = t264;
    *(uint8_t*)0x7fff001fefeb = t265;
    *(uint8_t*)0x7fff001fefea = t266;
    *(uint8_t*)0x7fff001fefe9 = t267;
    *(uint64_t*)0x7fff001fefe8 = v6601;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t268;
    *(uint8_t*)0x7fff001fefe6 = t269;
    *(uint8_t*)0x7fff001fefe5 = t270;
    *(uint8_t*)0x7fff001fefe4 = t271;
    *(uint8_t*)0x7fff001fefe3 = t272;
    *(uint8_t*)0x7fff001fefe2 = t273;
    *(uint8_t*)0x7fff001fefe1 = t274;
    *(uint64_t*)0x7fff001fefe0 = v6635;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6629;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t275;
```
