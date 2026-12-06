# Devirtualized pseudocode — chain bdll_1803925b0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803925b0` |
| seed | `0xb45f16a2c20d4648` |
| insns_emulated | `1027` |
| expected_insns | `935` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 907 |
| raw mem_writes | 1188 |
| stmts after lifting | 2095 |
| constant-only writes before fold | 1338 |
| constant-only writes after fold  | 1338 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 668 |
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
    t1 = (v2839 - v2833)
    t2 = (v3295 - v2993)
    t3 = (v2837 - v3731)
    t4 = (v3733 - v3760)
    t5 = (v3775 + v3767)
    t6 = (v3760 + v3731)
    t7 = (v3917 + v3785)
    t8 = (v5830 - v5832)
    t9 = (v5666 - v5850)
   t10 = -(v5832)
   t11 = (v5892 + v3034)
   t12 = (v6160 - v6142)
   t13 = (v6170 + v6162)
   t14 = (v6207 - v6209)
   t15 = (v6203 + v6152)
   t16 = (v6152 - v6209)
   t17 = (v6445 * v2993)
   t18 = (v6447 + v6435)
   t19 = (v6610 - v6608)
   t20 = (v6852 * v6854)
   t21 = (v6903 * v6905)
   t22 = (v6907 + v6856)
   t23 = (v6897 * v6919)
   t24 = (v6451 + v6925)
   t25 = (v6901 * v6905)
   t26 = (v6927 + v6921)
   t27 = (v6935 + v6921)
   t28 = (v7000 - v7002)
   t29 = (v7034 - v7002)
   t30 = (v7663 * v7661)
   t31 = (v7669 >> 0x20)
   t32 = (v7678 >> 0x3c)
   t33 = (v7671 >> (zext<64>(extract<7:0>(v7680)) & 0x3f))
   t34 = (v7687 ^ v7665)
   t35 = (v7694 * v7661)
   t36 = (v7701 ^ v7659)
   t37 = (v7712 * v7705)
   t38 = (v7718 ^ v7714)
   t39 = (v7705 * v7735)
   t40 = (v7741 ^ v7737)
   t41 = extract<63:0>(bvudiv(0x0, zext<?>(v7549)))
   t42 = extract<63:0>(bvurem(0x0, zext<?>(v7549)))
   t43 = extract<63:56>(v2059)
   t44 = extract<55:48>(v2059)
   t45 = extract<47:40>(v2059)
   t46 = extract<39:32>(v2059)
   t47 = extract<31:24>(v2059)
   t48 = extract<23:16>(v2059)
   t49 = extract<15:8>(v2059)
   t50 = extract<63:56>(v2050)
   t51 = extract<55:48>(v2050)
   t52 = extract<47:40>(v2050)
   t53 = extract<39:32>(v2050)
   t54 = extract<31:24>(v2050)
   t55 = extract<23:16>(v2050)
   t56 = extract<15:8>(v2050)
   t57 = extract<63:56>(v2056)
   t58 = extract<55:48>(v2056)
   t59 = extract<47:40>(v2056)
   t60 = extract<39:32>(v2056)
   t61 = extract<31:24>(v2056)
   t62 = extract<23:16>(v2056)
   t63 = extract<15:8>(v2056)
   t64 = extract<63:56>(v2048)
   t65 = extract<55:48>(v2048)
   t66 = extract<47:40>(v2048)
   t67 = extract<39:32>(v2048)
   t68 = extract<31:24>(v2048)
   t69 = extract<23:16>(v2048)
   t70 = extract<15:8>(v2048)
   t71 = extract<63:56>(v2049)
   t72 = extract<55:48>(v2049)
   t73 = extract<47:40>(v2049)
   t74 = extract<39:32>(v2049)
   t75 = extract<31:24>(v2049)
   t76 = extract<23:16>(v2049)
   t77 = extract<15:8>(v2049)
   t78 = extract<63:56>(v2055)
   t79 = extract<55:48>(v2055)
   t80 = extract<47:40>(v2055)
   t81 = extract<39:32>(v2055)
   t82 = extract<31:24>(v2055)
   t83 = extract<23:16>(v2055)
   t84 = extract<15:8>(v2055)
   t85 = extract<63:56>(v2054)
   t86 = extract<55:48>(v2054)
   t87 = extract<47:40>(v2054)
   t88 = extract<39:32>(v2054)
   t89 = extract<31:24>(v2054)
   t90 = extract<23:16>(v2054)
   t91 = extract<15:8>(v2054)
   t92 = extract<63:56>(v2051)
   t93 = extract<55:48>(v2051)
   t94 = extract<47:40>(v2051)
   t95 = extract<39:32>(v2051)
   t96 = extract<31:24>(v2051)
   t97 = extract<23:16>(v2051)
   t98 = extract<15:8>(v2051)
   t99 = extract<63:56>(v2247)
  t100 = extract<55:48>(v2247)
  t101 = extract<47:40>(v2247)
  t102 = extract<39:32>(v2247)
  t103 = extract<31:24>(v2247)
  t104 = extract<23:16>(v2247)
  t105 = extract<15:8>(v2247)
  t106 = extract<63:56>(v2058)
  t107 = extract<55:48>(v2058)
  t108 = extract<47:40>(v2058)
  t109 = extract<39:32>(v2058)
  t110 = extract<31:24>(v2058)
  t111 = extract<23:16>(v2058)
  t112 = extract<15:8>(v2058)
  t113 = extract<63:56>(v2053)
  t114 = extract<55:48>(v2053)
  t115 = extract<47:40>(v2053)
  t116 = extract<39:32>(v2053)
  t117 = extract<31:24>(v2053)
  t118 = extract<23:16>(v2053)
  t119 = extract<15:8>(v2053)
  t120 = extract<63:56>(v2057)
  t121 = extract<55:48>(v2057)
  t122 = extract<47:40>(v2057)
  t123 = extract<39:32>(v2057)
  t124 = extract<31:24>(v2057)
  t125 = extract<23:16>(v2057)
  t126 = extract<15:8>(v2057)
  t127 = extract<63:56>(v2805)
  t128 = extract<55:48>(v2805)
  t129 = extract<47:40>(v2805)
  t130 = extract<39:32>(v2805)
  t131 = extract<31:24>(v2805)
  t132 = extract<23:16>(v2805)
  t133 = extract<15:8>(v2805)
  t134 = extract<63:56>(v2818)
  t135 = extract<55:48>(v2818)
  t136 = extract<47:40>(v2818)
  t137 = extract<39:32>(v2818)
  t138 = extract<31:24>(v2818)
  t139 = extract<23:16>(v2818)
  t140 = extract<15:8>(v2818)
  t141 = extract<63:56>(v2833)
  t142 = extract<55:48>(v2833)
  t143 = extract<47:40>(v2833)
  t144 = extract<39:32>(v2833)
  t145 = extract<31:24>(v2833)
  t146 = extract<23:16>(v2833)
  t147 = extract<15:8>(v2833)
  t148 = extract<63:56>(v2967)
  t149 = extract<55:48>(v2967)
  t150 = extract<47:40>(v2967)
  t151 = extract<39:32>(v2967)
  t152 = extract<31:24>(v2967)
  t153 = extract<23:16>(v2967)
  t154 = extract<15:8>(v2967)
  t155 = extract<63:56>(v2980)
  t156 = extract<55:48>(v2980)
  t157 = extract<47:40>(v2980)
  t158 = extract<39:32>(v2980)
  t159 = extract<31:24>(v2980)
  t160 = extract<23:16>(v2980)
  t161 = extract<15:8>(v2980)
  t162 = extract<63:56>(v2995)
  t163 = extract<55:48>(v2995)
  t164 = extract<47:40>(v2995)
  t165 = extract<39:32>(v2995)
  t166 = extract<31:24>(v2995)
  t167 = extract<23:16>(v2995)
  t168 = extract<15:8>(v2995)
  t169 = extract<63:56>(v3021)
  t170 = extract<55:48>(v3021)
  t171 = extract<47:40>(v3021)
  t172 = extract<39:32>(v3021)
  t173 = extract<31:24>(v3021)
  t174 = extract<23:16>(v3021)
  t175 = extract<15:8>(v3021)
  t176 = extract<63:56>(v3047)
  t177 = extract<55:48>(v3047)
  t178 = extract<47:40>(v3047)
  t179 = extract<39:32>(v3047)
  t180 = extract<31:24>(v3047)
  t181 = extract<23:16>(v3047)
  t182 = extract<15:8>(v3047)
  t183 = extract<63:56>(v3060)
  t184 = extract<55:48>(v3060)
  t185 = extract<47:40>(v3060)
  t186 = extract<39:32>(v3060)
  t187 = extract<31:24>(v3060)
  t188 = extract<23:16>(v3060)
  t189 = extract<15:8>(v3060)
  t190 = extract<63:56>(v3086)
  t191 = extract<55:48>(v3086)
  t192 = extract<47:40>(v3086)
  t193 = extract<39:32>(v3086)
  t194 = extract<31:24>(v3086)
  t195 = extract<23:16>(v3086)
  t196 = extract<15:8>(v3086)
  t197 = extract<63:56>(v2993)
  t198 = extract<55:48>(v2993)
  t199 = extract<47:40>(v2993)
  t200 = extract<39:32>(v2993)
  t201 = extract<31:24>(v2993)
  t202 = extract<23:16>(v2993)
  t203 = extract<15:8>(v2993)
  t204 = extract<63:56>(v3743)
  t205 = extract<55:48>(v3743)
  t206 = extract<47:40>(v3743)
  t207 = extract<39:32>(v3743)
  t208 = extract<31:24>(v3743)
  t209 = extract<23:16>(v3743)
  t210 = extract<15:8>(v3743)
  t211 = extract<63:56>(v3925)
  t212 = extract<55:48>(v3925)
  t213 = extract<47:40>(v3925)
  t214 = extract<39:32>(v3925)
  t215 = extract<31:24>(v3925)
  t216 = extract<23:16>(v3925)
  t217 = extract<15:8>(v3925)
  t218 = extract<63:56>(v6036)
  t219 = extract<55:48>(v6036)
  t220 = extract<47:40>(v6036)
  t221 = extract<39:32>(v6036)
  t222 = extract<31:24>(v6036)
  t223 = extract<23:16>(v6036)
  t224 = extract<15:8>(v6036)
  t225 = extract<63:56>(v6230)
  t226 = extract<55:48>(v6230)
  t227 = extract<47:40>(v6230)
  t228 = extract<39:32>(v6230)
  t229 = extract<31:24>(v6230)
  t230 = extract<23:16>(v6230)
  t231 = extract<15:8>(v6230)
  t232 = extract<63:56>(v6307)
  t233 = extract<55:48>(v6307)
  t234 = extract<47:40>(v6307)
  t235 = extract<39:32>(v6307)
  t236 = extract<31:24>(v6307)
  t237 = extract<23:16>(v6307)
  t238 = extract<15:8>(v6307)
  t239 = extract<63:56>(v6667)
  t240 = extract<55:48>(v6667)
  t241 = extract<47:40>(v6667)
  t242 = extract<39:32>(v6667)
  t243 = extract<31:24>(v6667)
  t244 = extract<23:16>(v6667)
  t245 = extract<15:8>(v6667)
  t246 = extract<63:56>(v6981)
  t247 = extract<55:48>(v6981)
  t248 = extract<47:40>(v6981)
  t249 = extract<39:32>(v6981)
  t250 = extract<31:24>(v6981)
  t251 = extract<23:16>(v6981)
  t252 = extract<15:8>(v6981)
  t253 = extract<63:56>(v7171)
  t254 = extract<55:48>(v7171)
  t255 = extract<47:40>(v7171)
  t256 = extract<39:32>(v7171)
  t257 = extract<31:24>(v7171)
  t258 = extract<23:16>(v7171)
  t259 = extract<15:8>(v7171)
  t260 = extract<63:56>(v7585)
  t261 = extract<55:48>(v7585)
  t262 = extract<47:40>(v7585)
  t263 = extract<39:32>(v7585)
  t264 = extract<31:24>(v7585)
  t265 = extract<23:16>(v7585)
  t266 = extract<15:8>(v7585)
  t267 = extract<63:56>(v7543)
  t268 = extract<55:48>(v7543)
  t269 = extract<47:40>(v7543)
  t270 = extract<39:32>(v7543)
  t271 = extract<31:24>(v7543)
  t272 = extract<23:16>(v7543)
  t273 = extract<15:8>(v7543)
  t274 = extract<63:56>(v7577)
  t275 = extract<55:48>(v7577)
  t276 = extract<47:40>(v7577)
  t277 = extract<39:32>(v7577)
  t278 = extract<31:24>(v7577)
  t279 = extract<23:16>(v7577)
  t280 = extract<15:8>(v7577)
  t281 = (v7571 & v7720)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810382e6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18162e3dc: mov rbp, rsp
    rbp = v2770;

    // 0x18162e3e6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18162e3f1: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18162e3fd: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18162e409: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x18162e40e: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x18162e416: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18162e425: mov rsi, rax
    rsi = v2837;

    // 0x18162e428: sub rsi, r8
    rsi = t1;

    // 0x18162e455: mov rdi, rdx
    rdi = v2891;

    // 0x18162e46e: mov rbx, rdx
    rbx = v2923;

    // 0x18162e48a: imul rsi, rcx
    rsi = v2841;

    // 0x18162e495: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x18162e49e: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x18162e4aa: mov r15, qword ptr [r12 + 0xa0]
    r15 = v2055;

    // 0x18162e4b2: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x18162e4c1: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18162e4cd: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x18162e4e5: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x18162e4f4: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x18162e503: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x18162e512: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x18162e534: mov r10, rsi
    r10 = v3099;

    // 0x18162e54f: or rdi, r10
    rdi = v3114;

    // 0x18162e552: mov r9, rsi
    r9 = v3099;

    // 0x18162e571: or r8, r9
    r8 = v3203;

    // 0x18162e591: mov rdi, rax
    rdi = v2837;

    // 0x18162e597: imul rdi, rcx
    rdi = v3253;

    // 0x18162e5b9: mov rdi, rax
    rdi = v2837;

    // 0x18162e5c3: sub rdi, r15
    rdi = t2;

    // 0x18162e5c6: imul rdi, rcx
    rdi = v3308;

    // 0x18162e5db: mov r8, rax
    r8 = v2837;

    // 0x18162e5e1: mov r9, r8
    r9 = v3342;

    // 0x18162e5f4: imul r10, rcx
    r10 = v3362;

    // 0x18162e65f: add rdi, r9
    rdi = v3435;

    // 0x18162e67f: mov r12, qword ptr [rbp - 0x20]
    r12 = v2891;

    // 0x18162e6ac: mov r15, r14
    r15 = v3556;

    // 0x18162e6bf: sub r10, r9
    r10 = v3569;

    // 0x18162e6d9: add rdi, r9
    rdi = v3595;

    // 0x18162e6e4: add rdi, r14
    rdi = v3614;

    // 0x18162e71f: mov r9, rcx
    r9 = v2950;

    // 0x18162e722: imul r9, r14
    r9 = v3664;

    // 0x18162e737: mov r14, qword ptr [rbp - 0x10]
    r14 = v3086;

    // 0x18162e73b: sub rax, r14
    rax = t3;

    // 0x18162e73e: mov rdx, rcx
    rdx = v2950;

    // 0x18162e741: imul rdx, rax
    rdx = v3733;

    // 0x18162e756: sub rax, rdx
    rax = t4;

    // 0x18162e763: add rdi, rax
    rdi = t5;

    // 0x18162e766: imul rdi, rcx
    rdi = v3777;

    // 0x18162e787: mov r8, rcx
    r8 = v3808;

    // 0x18162e79e: sub r9, r8
    r9 = v3831;

    // 0x18162e7ae: sub rcx, r8
    rcx = v3808;

    // 0x18162e7b4: add rax, r8
    rax = v3865;

    // 0x18162e7bb: sub rcx, r10
    rcx = v3857;

    // 0x18162e7be: add rax, r10
    rax = v3873;

    // 0x18162e7c5: add rax, rcx
    rax = v3893;

    // 0x18162e7d5: add rdx, r14
    rdx = t6;

    // 0x18162e7d8: add rdx, rdi
    rdx = t7;

    // 0x18162e7e9: mov r8, rbx
    r8 = v3915;

    // 0x18162e7ec: xor r8, rax
    r8 = v3944;

    // 0x18162e7f3: mov rcx, r8
    rcx = v3955;

    // 0x18162e7fa: mov r11, r8
    r11 = v3955;

    // 0x18162e80e: mov r10, rbx
    r10 = v3915;

    // 0x18162e811: xor r10, r9
    r10 = v3984;

    // 0x18162e818: mov rcx, r10
    rcx = v3995;

    // 0x18162e81f: mov rdi, r10
    rdi = v3995;

    // 0x18162e841: mov r8, rbx
    r8 = v3915;

    // 0x18162e844: xor r8, rax
    r8 = v4046;

    // 0x18162e84b: mov rcx, r8
    rcx = v4057;

    // 0x18162e852: mov r9, r8
    r9 = v4057;

    // 0x18162e8a6: mov r10, rbx
    r10 = v3915;

    // 0x18162e8a9: xor r10, r9
    r10 = v4171;

    // 0x18162e8b0: mov rcx, r10
    rcx = v4182;

    // 0x18162e8b7: mov r14, r10
    r14 = v4182;

    // 0x18162e900: mov r9, rbx
    r9 = v3915;

    // 0x18162e903: xor r9, r8
    r9 = v4279;

    // 0x18162e90a: mov rcx, r9
    rcx = v4290;

    // 0x18162e911: mov r10, r9
    r10 = v4290;

    // 0x18162e918: shr r10, cl
    r10 = v4305;

    // 0x18162e957: mov r10, rsi
    r10 = v3099;

    // 0x18162e95a: xor r10, r9
    r10 = v4385;

    // 0x18162e961: mov rcx, r10
    rcx = v4396;

    // 0x18162e968: mov r8, r10
    r8 = v4396;

    // 0x18162e97c: mov r15, rsi
    r15 = v3099;

    // 0x18162e97f: xor r15, r14
    r15 = v4425;

    // 0x18162e986: mov rcx, r15
    rcx = v4436;

    // 0x18162e98d: mov rdi, r15
    rdi = v4436;

    // 0x18162e9bf: mov r10, rsi
    r10 = v3099;

    // 0x18162e9c2: xor r10, r8
    r10 = v4503;

    // 0x18162e9c9: mov rcx, r10
    rcx = v4514;

    // 0x18162e9d0: mov r14, r10
    r14 = v4514;

    // 0x18162ea0b: mov r10, r8
    r10 = v4605;

    // 0x18162ea0e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2925;

    // 0x18162ea26: sub r8, rax
    r8 = v4629;

    // 0x18162ea3e: mov r14, rsi
    r14 = v3099;

    // 0x18162ea41: xor r14, r10
    r14 = v4652;

    // 0x18162ea48: mov rcx, r14
    rcx = v4663;

    // 0x18162ea4f: mov r15, r14
    r15 = v4663;

    // 0x18162ea7a: mov r10, r9
    r10 = v4734;

    // 0x18162ea87: xor rsi, r9
    rsi = v4738;

    // 0x18162ea8e: mov rcx, rsi
    rcx = v4747;

    // 0x18162ea95: mov r11, rsi
    r11 = v4747;

    // 0x18162eaba: add r8, rax
    r8 = v4588;

    // 0x18162eabd: mov rax, r11
    rax = v4807;

    // 0x18162eac0: sub rax, r8
    rax = v4833;

    // 0x18162ead4: add r11, r8
    r11 = v4825;

    // 0x18162eae1: mov rsi, rbx
    rsi = v3915;

    // 0x18162eae4: xor rsi, rdx
    rsi = v4865;

    // 0x18162eaeb: mov rcx, rsi
    rcx = v4876;

    // 0x18162eaf2: mov rax, rsi
    rax = v4876;

    // 0x18162eb06: mov r8, rbx
    r8 = v3915;

    // 0x18162eb09: xor r8, rdi
    r8 = v4905;

    // 0x18162eb10: mov rcx, r8
    rcx = v4916;

    // 0x18162eb17: mov r10, r8
    r10 = v4916;

    // 0x18162eb49: mov rdi, rbx
    rdi = v3915;

    // 0x18162eb4c: xor rdi, rsi
    rdi = v4983;

    // 0x18162eb53: mov rcx, rdi
    rcx = v4994;

    // 0x18162eb5a: mov r8, rdi
    r8 = v4994;

    // 0x18162eb82: mov r9, r12
    r9 = v3519;

    // 0x18162eb92: sub r12, r11
    r12 = v5072;

    // 0x18162ebb1: mov rdi, rbx
    rdi = v3915;

    // 0x18162ebbb: xor rdi, rsi
    rdi = v5108;

    // 0x18162ebc2: mov rcx, rdi
    rcx = v5130;

    // 0x18162ebc9: mov r8, rdi
    r8 = v5130;

    // 0x18162ebfb: mov r9, rsi
    r9 = v5200;

    // 0x18162ec0c: xor rbx, rdx
    rbx = v5220;

    // 0x18162ec13: mov rcx, rbx
    rcx = v5229;

    // 0x18162ec1a: mov rdi, rbx
    rdi = v5229;

    // 0x18162ec35: mov rax, rdi
    rax = v5269;

    // 0x18162ec38: sub rax, r11
    rax = v5287;

    // 0x18162ec3b: sub rax, r12
    rax = v5289;

    // 0x18162ec55: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3073;

    // 0x18162ec5c: mov rdx, r14
    rdx = v5317;

    // 0x18162ec5f: xor rdx, r8
    rdx = v5315;

    // 0x18162ec66: mov rcx, rdx
    rcx = v5328;

    // 0x18162ec6d: mov rax, rdx
    rax = v5328;

    // 0x18162ec84: mov rbx, r14
    rbx = v5317;

    // 0x18162ec87: xor rbx, rdi
    rbx = v5364;

    // 0x18162ec8e: mov rcx, rbx
    rcx = v5375;

    // 0x18162ec95: mov rsi, rbx
    rsi = v5375;

    // 0x18162ecb7: mov rdi, r14
    rdi = v5317;

    // 0x18162ecba: xor rdi, rdx
    rdi = v5426;

    // 0x18162ecc1: mov rcx, rdi
    rcx = v5437;

    // 0x18162ecc8: mov rbx, rdi
    rbx = v5437;

    // 0x18162ecfd: mov r9, qword ptr [rbp - 0x38]
    r9 = v3558;

    // 0x18162ed08: add rdi, r11
    rdi = v4857;

    // 0x18162ed15: sub r8, rdi
    r8 = v5527;

    // 0x18162ed3a: mov r15, r14
    r15 = v5317;

    // 0x18162ed3d: xor r15, rax
    r15 = v5570;

    // 0x18162ed44: mov rcx, r15
    rcx = v5581;

    // 0x18162ed4b: mov rbx, r15
    rbx = v5581;

    // 0x18162ed6e: mov rax, qword ptr [rbp - 0x48]
    rax = v3743;

    // 0x18162ed72: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3086;

    // 0x18162ed76: mov rax, qword ptr [rax + rdx]
    rax = v3401;

    // 0x18162ed88: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3925;

    // 0x18162ed8c: mov rdx, qword ptr [rax + rdx]
    rdx = v3401;

    // 0x18162ed93: mov r15, rcx
    r15 = v5668;

    // 0x18162eda0: xor r14, r9
    r14 = v5672;

    // 0x18162eda7: mov rcx, r14
    rcx = v5681;

    // 0x18162edae: mov rax, r14
    rax = v5681;

    // 0x18162edc9: sub rax, r11
    rax = v5730;

    // 0x18162edcc: sub rax, r12
    rax = v5737;

    // 0x18162edcf: sub rax, r10
    rax = v5745;

    // 0x18162edd2: sub rax, r8
    rax = v5753;

    // 0x18162ede2: add rdi, qword ptr [rbp - 0xb8]
    rdi = v2792;

    // 0x18162ede9: add rdi, r8
    rdi = v5779;

    // 0x18162edfd: add rax, rcx
    rax = v5797;

    // 0x18162ee00: mov r10, rax
    r10 = v5809;

    // 0x18162ee07: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2818;

    // 0x18162ee0e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2995;

    // 0x18162ee15: sub r8, rdi
    r8 = t8;

    // 0x18162ee18: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4570;

    // 0x18162ee1f: mov rcx, r14
    rcx = v5842;

    // 0x18162ee26: lea rax, [rdi + rcx]
    rax = v5832;

    // 0x18162ee2a: sub rdx, rax
    rdx = t9;

    // 0x18162ee2d: mov r11, qword ptr [rbp - 0x90]
    r11 = v4611;

    // 0x18162ee38: add rcx, rdx
    rcx = v5862;

    // 0x18162ee3b: sub r8, rcx
    r8 = v5834;

    // 0x18162ee41: mov rsi, rcx
    rsi = v5882;

    // 0x18162ee44: sub rcx, rdi
    rcx = t10;

    // 0x18162ee47: mov rdi, r8
    rdi = v5874;

    // 0x18162ee4a: mov r9, qword ptr [rbp - 0x60]
    r9 = v4778;

    // 0x18162ee52: sub rsi, rdi
    rsi = v5890;

    // 0x18162ee5a: add rcx, qword ptr [rbp - 0x68]
    rcx = t11;

    // 0x18162ee5e: sub rcx, rdi
    rcx = v5920;

    // 0x18162ee61: add rdi, rsi
    rdi = v5916;

    // 0x18162ee64: sub rcx, rsi
    rcx = v5928;

    // 0x18162ee67: add rdx, rax
    rdx = v5850;

    // 0x18162ee6a: mov rsi, r8
    rsi = v5874;

    // 0x18162ee6d: sub rsi, rdi
    rsi = v5960;

    // 0x18162ee70: add rdx, rdi
    rdx = v5952;

    // 0x18162ee73: mov rax, rsi
    rax = v5962;

    // 0x18162ee76: mov r13, qword ptr [rbp - 0x20]
    r13 = v5200;

    // 0x18162ee7e: sub rcx, rax
    rcx = v5944;

    // 0x18162ee81: sub rsi, rax
    rsi = v5962;

    // 0x18162ee84: add rdx, rax
    rdx = v5970;

    // 0x18162ee87: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5537;

    // 0x18162ee92: sub rsi, rcx
    rsi = v5994;

    // 0x18162ee95: add rdx, rcx
    rdx = v6002;

    // 0x18162ee9c: add rdx, rsi
    rdx = v6024;

    // 0x18162ee9f: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x18162eef2: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2833;

    // 0x18162eef9: sub rsi, rax
    rsi = t12;

    // 0x18162ef06: add rax, rsi
    rax = t13;

    // 0x18162ef14: or r8, r15
    r8 = v6189;

    // 0x18162ef17: imul r8, rax
    r8 = v6172;

    // 0x18162ef1b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2967;

    // 0x18162ef1f: mov rax, qword ptr [rbp - 0x110]
    rax = v3060;

    // 0x18162ef26: sub rsi, rax
    rsi = t14;

    // 0x18162ef30: add r8, rdx
    r8 = t15;

    // 0x18162ef37: sub rdx, rax
    rdx = t16;

    // 0x18162ef3a: add rax, rcx
    rax = v6209;

    // 0x18162ef3d: sub rdx, rcx
    rdx = v6249;

    // 0x18162ef40: sub rsi, rcx
    rsi = v6211;

    // 0x18162ef43: mov r10, rdi
    r10 = v6010;

    // 0x18162ef4a: add rax, rdx
    rax = v6257;

    // 0x18162ef4d: sub rsi, rdx
    rsi = v6273;

    // 0x18162ef54: add rsi, rax
    rsi = v6287;

    // 0x18162ef5c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2980;

    // 0x18162ef60: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3915;

    // 0x18162ef67: sub rcx, r9
    rcx = v6326;

    // 0x18162ef6a: mov rax, r14
    rax = v5842;

    // 0x18162ef71: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3401;

    // 0x18162ef78: sub rdx, r9
    rdx = v6344;

    // 0x18162ef7b: sub rdx, rax
    rdx = v6346;

    // 0x18162ef82: add rdx, rax
    rdx = v6340;

    // 0x18162ef85: sub rcx, rdx
    rcx = v6330;

    // 0x18162ef88: mov rax, rcx
    rax = v6374;

    // 0x18162ef8b: mov r8, rcx
    r8 = v6374;

    // 0x18162efa3: mov r11, rdx
    r11 = v6366;

    // 0x18162efaa: add rsi, rdx
    rsi = v6408;

    // 0x18162efad: sub r8, rdx
    r8 = v6384;

    // 0x18162efd0: imul rbx, qword ptr [rbp - 0xb0]
    rbx = t17;

    // 0x18162efd8: add rbx, rdi
    rbx = t18;

    // 0x18162efdb: sub rdi, r11
    rdi = v6435;

    // 0x18162efde: sub rdi, r9
    rdi = v6459;

    // 0x18162efe1: sub rdi, rax
    rdi = v6467;

    // 0x18162efe4: sub rdi, rcx
    rdi = v6475;

    // 0x18162efe7: mov rcx, r8
    rcx = v6418;

    // 0x18162efea: mov rax, r8
    rax = v6418;

    // 0x18162eff1: add rsi, rax
    rsi = v6495;

    // 0x18162eff4: sub rdi, rax
    rdi = v6483;

    // 0x18162eff7: sub rcx, rax
    rcx = v6491;

    // 0x18162f00b: add rsi, rdi
    rsi = v6533;

    // 0x18162f00e: sub rcx, rdi
    rcx = v6515;

    // 0x18162f015: mov r9, r15
    r9 = v5712;

    // 0x18162f018: add rcx, rsi
    rcx = v6537;

    // 0x18162f023: mov rax, qword ptr [rbp - 0xe8]
    rax = v4361;

    // 0x18162f04a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3034;

    // 0x18162f04e: mov r13, qword ptr [rbp - 0x78]
    r13 = v3021;

    // 0x18162f052: sub r13, rcx
    r13 = t19;

    // 0x18162f059: add rcx, r14
    rcx = v6608;

    // 0x18162f060: mov r8, qword ptr [rbp - 0x38]
    r8 = v5649;

    // 0x18162f067: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4611;

    // 0x18162f072: add r14, r8
    r14 = v6655;

    // 0x18162f075: sub r13, r14
    r13 = v6612;

    // 0x18162f07c: mov rax, qword ptr [rbp - 0xe0]
    rax = v4807;

    // 0x18162f097: mov r12, qword ptr [rbp - 0x10]
    r12 = v6081;

    // 0x18162f09f: mov rax, qword ptr [rbp - 0x60]
    rax = v4778;

    // 0x18162f0b5: add rdx, r11
    rdx = v6725;

    // 0x18162f0c0: sub r11, rdx
    r11 = v6604;

    // 0x18162f0cd: add rcx, r11
    rcx = v6758;

    // 0x18162f0d8: or rax, qword ptr [rbp - 0x18]
    rax = v5082;

    // 0x18162f0dc: mov r15, qword ptr [rbp - 0x88]
    r15 = v5537;

    // 0x18162f0e3: mov rcx, r12
    rcx = v6708;

    // 0x18162f0e6: or rcx, r15
    rcx = v6792;

    // 0x18162f0e9: mov rdx, r9
    rdx = v6557;

    // 0x18162f0f0: or rcx, r9
    rcx = v6794;

    // 0x18162f0f3: or rcx, rax
    rcx = v6814;

    // 0x18162f0fa: mov rcx, rax
    rcx = v6783;

    // 0x18162f0fd: or rcx, rdi
    rcx = v6653;

    // 0x18162f100: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x18162f115: mov rax, qword ptr [rbp - 0xb0]
    rax = v2993;

    // 0x18162f11c: imul r9, rax
    r9 = t20;

    // 0x18162f120: mov rdi, r15
    rdi = v6790;

    // 0x18162f123: or rdi, rdx
    rdi = v6801;

    // 0x18162f126: or rdi, rcx
    rdi = v6841;

    // 0x18162f129: or rcx, qword ptr [rbp - 0xa0]
    rcx = v4246;

    // 0x18162f134: or rcx, qword ptr [rbp - 0x20]
    rcx = v6883;

    // 0x18162f138: imul rcx, rax
    rcx = v6854;

    // 0x18162f13c: mov rdx, rax
    rdx = v6854;

    // 0x18162f13f: mov rax, rcx
    rax = v6897;

    // 0x18162f14c: imul rax, rsi
    rax = t21;

    // 0x18162f150: add rax, r9
    rax = t22;

    // 0x18162f15d: imul rcx, r9
    rcx = t23;

    // 0x18162f16b: add rbx, r9
    rbx = t24;

    // 0x18162f16e: imul rdx, rsi
    rdx = t25;

    // 0x18162f172: add rbx, rcx
    rbx = t26;

    // 0x18162f175: add rdx, rcx
    rdx = t27;

    // 0x18162f17c: add rax, rbx
    rax = v6911;

    // 0x18162f17f: sub rdx, rbx
    rdx = v6947;

    // 0x18162f182: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6557;

    // 0x18162f18a: add rdx, rax
    rdx = v6959;

    // 0x18162f195: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3047;

    // 0x18162f19c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6624;

    // 0x18162f1a0: sub rsi, rdx
    rsi = t28;

    // 0x18162f1a3: sub rsi, r8
    rsi = v7004;

    // 0x18162f1a6: sub rsi, r13
    rsi = v7012;

    // 0x18162f1a9: mov r9, qword ptr [rbp - 0x18]
    r9 = v5082;

    // 0x18162f1b1: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2805;

    // 0x18162f1b8: sub rcx, rdx
    rcx = t29;

    // 0x18162f1bb: sub rcx, r8
    rcx = v7036;

    // 0x18162f1be: sub rcx, r13
    rcx = v7044;

    // 0x18162f1c5: sub rcx, rsi
    rcx = v7052;

    // 0x18162f1c8: add r8, rdx
    r8 = v7002;

    // 0x18162f1cb: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6667;

    // 0x18162f1cf: sub rsi, rax
    rsi = v7078;

    // 0x18162f1d2: add r8, rax
    r8 = v7070;

    // 0x18162f1d5: mov rax, rsi
    rax = v7080;

    // 0x18162f1d8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5200;

    // 0x18162f1e0: sub rcx, rax
    rcx = v7062;

    // 0x18162f1e3: sub rsi, rax
    rsi = v7080;

    // 0x18162f1e6: add r8, rax
    r8 = v7088;

    // 0x18162f1ed: sub rsi, rcx
    rsi = v7112;

    // 0x18162f1f0: add r8, rcx
    r8 = v7120;

    // 0x18162f1f7: add r8, rsi
    r8 = v7140;

    // 0x18162f202: mov rax, qword ptr [rbp - 0x50]
    rax = v6230;

    // 0x18162f20e: or rdi, qword ptr [rbp - 0xa0]
    rdi = v4246;

    // 0x18162f219: or rdi, rdx
    rdi = v7191;

    // 0x18162f226: imul rax, rdi
    rax = v7205;

    // 0x18162f237: imul rcx, qword ptr [rbp - 0x68]
    rcx = v3034;

    // 0x18162f244: mov rax, qword ptr [rbp - 0x10]
    rax = v6821;

    // 0x18162f248: or rax, rdx
    rax = v7236;

    // 0x18162f24b: mov rsi, rdx
    rsi = v7098;

    // 0x18162f24e: imul rax, qword ptr [rbp - 0x128]
    rax = v3664;

    // 0x18162f265: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4097;

    // 0x18162f26c: mov rax, qword ptr [rbp - 0xd8]
    rax = v5269;

    // 0x18162f276: sub rax, r14
    rax = v7274;

    // 0x18162f279: mov rdx, rax
    rdx = v7282;

    // 0x18162f290: add rcx, r14
    rcx = v7302;

    // 0x18162f293: mov rdx, rcx
    rdx = v7310;

    // 0x18162f2a7: add rcx, rax
    rcx = v7322;

    // 0x18162f2b2: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6768;

    // 0x18162f2b6: sub r11, rdi
    r11 = v6750;

    // 0x18162f2c3: add rax, r11
    rax = v7363;

    // 0x18162f2ca: sub r11, rax
    r11 = v7355;

    // 0x18162f2d7: add rcx, r11
    rcx = v7385;

    // 0x18162f2de: sub r11, rcx
    r11 = v7377;

    // 0x18162f2eb: add rdx, r11
    rdx = v7407;

    // 0x18162f2f2: sub r11, rdx
    r11 = v7399;

    // 0x18162f2ff: add rsi, r11
    rsi = v7429;

    // 0x18162f306: add r10, qword ptr [rbp - 0x118]
    r10 = v2831;

    // 0x18162f30d: add r10, qword ptr [rbp - 0x30]
    r10 = v7443;

    // 0x18162f311: add r10, rdi
    r10 = v7451;

    // 0x18162f314: add r10, rax
    r10 = v7459;

    // 0x18162f317: add r10, rcx
    r10 = v7467;

    // 0x18162f31a: add r10, rdx
    r10 = v7475;

    // 0x18162f31d: add r10, rsi
    r10 = v7483;

    // 0x18162f338: pop rbp
    rbp = v2057;

    // 0x1803c7d4e: mov rsp, r12
    rsp = v6848;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6036;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6307;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6559;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6981;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7152;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7171;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7221;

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
    rax = v7251;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7559;

    // 0x18014a178: mov rax, rcx
    rax = v7557;

    // 0x18014a185: mov rsi, rcx
    rsi = v7557;

    // 0x18014a188: imul rsi, r11
    rsi = t30;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7665;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t31;

    // 0x18014a193: mov rcx, rsi
    rcx = v7665;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t32;

    // 0x18014a19a: shr rdx, cl
    rdx = t33;

    // 0x18014a19d: xor rdx, rsi
    rdx = t34;

    // 0x18014a1a0: imul rdx, r11
    rdx = t35;

    // 0x18014a1a4: xor rdx, rax
    rdx = t36;

    // 0x18014a1b1: imul rax, rdx
    rax = t37;

    // 0x18014a1bf: xor rcx, rax
    rcx = t38;

    // 0x18014a1d1: imul rdx, rax
    rdx = t39;

    // 0x18014a1df: xor rsi, rdx
    rsi = t40;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7720;

    // 0x18014a1ea: mov rax, r11
    rax = v7750;

    // 0x18014a1f0: div r8
    rax = t41;
    rdx = t42;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t43;
    *(uint8_t*)0x7fff001fee4e = t44;
    *(uint8_t*)0x7fff001fee4d = t45;
    *(uint8_t*)0x7fff001fee4c = t46;
    *(uint8_t*)0x7fff001fee4b = t47;
    *(uint8_t*)0x7fff001fee4a = t48;
    *(uint8_t*)0x7fff001fee49 = t49;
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
    *(uint8_t*)0x7fff001fee7f = t50;
    *(uint8_t*)0x7fff001fee7e = t51;
    *(uint8_t*)0x7fff001fee7d = t52;
    *(uint8_t*)0x7fff001fee7c = t53;
    *(uint8_t*)0x7fff001fee7b = t54;
    *(uint8_t*)0x7fff001fee7a = t55;
    *(uint8_t*)0x7fff001fee79 = t56;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t57;
    *(uint8_t*)0x7fff001fee26 = t58;
    *(uint8_t*)0x7fff001fee25 = t59;
    *(uint8_t*)0x7fff001fee24 = t60;
    *(uint8_t*)0x7fff001fee23 = t61;
    *(uint8_t*)0x7fff001fee22 = t62;
    *(uint8_t*)0x7fff001fee21 = t63;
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
    *(uint8_t*)0x7fff001feebf = t64;
    *(uint8_t*)0x7fff001feebe = t65;
    *(uint8_t*)0x7fff001feebd = t66;
    *(uint8_t*)0x7fff001feebc = t67;
    *(uint8_t*)0x7fff001feebb = t68;
    *(uint8_t*)0x7fff001feeba = t69;
    *(uint8_t*)0x7fff001feeb9 = t70;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t71;
    *(uint8_t*)0x7fff001feec6 = t72;
    *(uint8_t*)0x7fff001feec5 = t73;
    *(uint8_t*)0x7fff001feec4 = t74;
    *(uint8_t*)0x7fff001feec3 = t75;
    *(uint8_t*)0x7fff001feec2 = t76;
    *(uint8_t*)0x7fff001feec1 = t77;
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
    *(uint8_t*)0x7fff001feee7 = t78;
    *(uint8_t*)0x7fff001feee6 = t79;
    *(uint8_t*)0x7fff001feee5 = t80;
    *(uint8_t*)0x7fff001feee4 = t81;
    *(uint8_t*)0x7fff001feee3 = t82;
    *(uint8_t*)0x7fff001feee2 = t83;
    *(uint8_t*)0x7fff001feee1 = t84;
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
    *(uint8_t*)0x7fff001feeff = t85;
    *(uint8_t*)0x7fff001feefe = t86;
    *(uint8_t*)0x7fff001feefd = t87;
    *(uint8_t*)0x7fff001feefc = t88;
    *(uint8_t*)0x7fff001feefb = t89;
    *(uint8_t*)0x7fff001feefa = t90;
    *(uint8_t*)0x7fff001feef9 = t91;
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
    *(uint8_t*)0x7fff001fef0f = t92;
    *(uint8_t*)0x7fff001fef0e = t93;
    *(uint8_t*)0x7fff001fef0d = t94;
    *(uint8_t*)0x7fff001fef0c = t95;
    *(uint8_t*)0x7fff001fef0b = t96;
    *(uint8_t*)0x7fff001fef0a = t97;
    *(uint8_t*)0x7fff001fef09 = t98;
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
    *(uint8_t*)0x7fff001fef37 = t99;
    *(uint8_t*)0x7fff001fef36 = t100;
    *(uint8_t*)0x7fff001fef35 = t101;
    *(uint8_t*)0x7fff001fef34 = t102;
    *(uint8_t*)0x7fff001fef33 = t103;
    *(uint8_t*)0x7fff001fef32 = t104;
    *(uint8_t*)0x7fff001fef31 = t105;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t106;
    *(uint8_t*)0x7fff001fef66 = t107;
    *(uint8_t*)0x7fff001fef65 = t108;
    *(uint8_t*)0x7fff001fef64 = t109;
    *(uint8_t*)0x7fff001fef63 = t110;
    *(uint8_t*)0x7fff001fef62 = t111;
    *(uint8_t*)0x7fff001fef61 = t112;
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
    *(uint8_t*)0x7fff001fef7f = t113;
    *(uint8_t*)0x7fff001fef7e = t114;
    *(uint8_t*)0x7fff001fef7d = t115;
    *(uint8_t*)0x7fff001fef7c = t116;
    *(uint8_t*)0x7fff001fef7b = t117;
    *(uint8_t*)0x7fff001fef7a = t118;
    *(uint8_t*)0x7fff001fef79 = t119;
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
    *(uint8_t*)0x7fff001fefbf = t120;
    *(uint8_t*)0x7fff001fefbe = t121;
    *(uint8_t*)0x7fff001fefbd = t122;
    *(uint8_t*)0x7fff001fefbc = t123;
    *(uint8_t*)0x7fff001fefbb = t124;
    *(uint8_t*)0x7fff001fefba = t125;
    *(uint8_t*)0x7fff001fefb9 = t126;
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

    // 0x1803925c7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810382f7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181038308: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18162e3db: push rbp
    *(uint8_t*)0x7fff001fee37 = t120;
    *(uint8_t*)0x7fff001fee36 = t121;
    *(uint8_t*)0x7fff001fee35 = t122;
    *(uint8_t*)0x7fff001fee34 = t123;
    *(uint8_t*)0x7fff001fee33 = t124;
    *(uint8_t*)0x7fff001fee32 = t125;
    *(uint8_t*)0x7fff001fee31 = t126;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18162e3ea: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xdb;
    *(uint8_t*)0x7fff001fed7e = 0xf6;
    *(uint8_t*)0x7fff001fed7d = 0x9c;
    *(uint8_t*)0x7fff001fed7c = 0xed;
    *(uint8_t*)0x7fff001fed7b = 0xe2;
    *(uint8_t*)0x7fff001fed7a = 0x9e;
    *(uint8_t*)0x7fff001fed79 = 0xaf;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x18162e3f6: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t127;
    *(uint8_t*)0x7fff001fecfe = t128;
    *(uint8_t*)0x7fff001fecfd = t129;
    *(uint8_t*)0x7fff001fecfc = t130;
    *(uint8_t*)0x7fff001fecfb = t131;
    *(uint8_t*)0x7fff001fecfa = t132;
    *(uint8_t*)0x7fff001fecf9 = t133;
    *(uint64_t*)0x7fff001fecf8 = v2805;

    // 0x18162e402: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t134;
    *(uint8_t*)0x7fff001fed3e = t135;
    *(uint8_t*)0x7fff001fed3d = t136;
    *(uint8_t*)0x7fff001fed3c = t137;
    *(uint8_t*)0x7fff001fed3b = t138;
    *(uint8_t*)0x7fff001fed3a = t139;
    *(uint8_t*)0x7fff001fed39 = t140;
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x18162e42b: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t141;
    *(uint8_t*)0x7fff001fed2e = t142;
    *(uint8_t*)0x7fff001fed2d = t143;
    *(uint8_t*)0x7fff001fed2c = t144;
    *(uint8_t*)0x7fff001fed2b = t145;
    *(uint8_t*)0x7fff001fed2a = t146;
    *(uint8_t*)0x7fff001fed29 = t147;
    *(uint64_t*)0x7fff001fed28 = v2833;

    // 0x18162e43c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa0562848ced79665;

    // 0x18162e43f: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18162e44f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa0562848ced79666;

    // 0x18162e458: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2891;

    // 0x18162e468: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc6a5549c178b94ce;

    // 0x18162e47b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc6a5549c178b94cd;

    // 0x18162e481: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18162e48e: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x18162e49a: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t148;
    *(uint8_t*)0x7fff001fede6 = t149;
    *(uint8_t*)0x7fff001fede5 = t150;
    *(uint8_t*)0x7fff001fede4 = t151;
    *(uint8_t*)0x7fff001fede3 = t152;
    *(uint8_t*)0x7fff001fede2 = t153;
    *(uint8_t*)0x7fff001fede1 = t154;
    *(uint64_t*)0x7fff001fede0 = v2967;

    // 0x18162e4a6: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t155;
    *(uint8_t*)0x7fff001fedde = t156;
    *(uint8_t*)0x7fff001feddd = t157;
    *(uint8_t*)0x7fff001feddc = t158;
    *(uint8_t*)0x7fff001feddb = t159;
    *(uint8_t*)0x7fff001fedda = t160;
    *(uint8_t*)0x7fff001fedd9 = t161;
    *(uint64_t*)0x7fff001fedd8 = v2980;

    // 0x18162e4ba: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t162;
    *(uint8_t*)0x7fff001fed46 = t163;
    *(uint8_t*)0x7fff001fed45 = t164;
    *(uint8_t*)0x7fff001fed44 = t165;
    *(uint8_t*)0x7fff001fed43 = t166;
    *(uint8_t*)0x7fff001fed42 = t167;
    *(uint8_t*)0x7fff001fed41 = t168;
    *(uint64_t*)0x7fff001fed40 = v2995;

    // 0x18162e4c9: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3008;

    // 0x18162e4d5: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t169;
    *(uint8_t*)0x7fff001fedbe = t170;
    *(uint8_t*)0x7fff001fedbd = t171;
    *(uint8_t*)0x7fff001fedbc = t172;
    *(uint8_t*)0x7fff001fedbb = t173;
    *(uint8_t*)0x7fff001fedba = t174;
    *(uint8_t*)0x7fff001fedb9 = t175;
    *(uint64_t*)0x7fff001fedb8 = v3021;

    // 0x18162e4e1: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v3034;

    // 0x18162e4ed: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t176;
    *(uint8_t*)0x7fff001fed06 = t177;
    *(uint8_t*)0x7fff001fed05 = t178;
    *(uint8_t*)0x7fff001fed04 = t179;
    *(uint8_t*)0x7fff001fed03 = t180;
    *(uint8_t*)0x7fff001fed02 = t181;
    *(uint8_t*)0x7fff001fed01 = t182;
    *(uint64_t*)0x7fff001fed00 = v3047;

    // 0x18162e4fc: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t183;
    *(uint8_t*)0x7fff001fed26 = t184;
    *(uint8_t*)0x7fff001fed25 = t185;
    *(uint8_t*)0x7fff001fed24 = t186;
    *(uint8_t*)0x7fff001fed23 = t187;
    *(uint8_t*)0x7fff001fed22 = t188;
    *(uint8_t*)0x7fff001fed21 = t189;
    *(uint64_t*)0x7fff001fed20 = v3060;

    // 0x18162e50b: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3073;

    // 0x18162e51a: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t190;
    *(uint8_t*)0x7fff001fee26 = t191;
    *(uint8_t*)0x7fff001fee25 = t192;
    *(uint8_t*)0x7fff001fee24 = t193;
    *(uint8_t*)0x7fff001fee23 = t194;
    *(uint8_t*)0x7fff001fee22 = t195;
    *(uint8_t*)0x7fff001fee21 = t196;
    *(uint64_t*)0x7fff001fee20 = v3086;

    // 0x18162e541: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x18;

    // 0x18162e559: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18162e59b: mov qword ptr [rdi + r8], r9
    *(uint64_t*)0x7fff001fecf0 = v3243;

    // 0x18162e5bc: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t197;
    *(uint8_t*)0x7fff001fed86 = t198;
    *(uint8_t*)0x7fff001fed85 = t199;
    *(uint8_t*)0x7fff001fed84 = t200;
    *(uint8_t*)0x7fff001fed83 = t201;
    *(uint8_t*)0x7fff001fed82 = t202;
    *(uint8_t*)0x7fff001fed81 = t203;
    *(uint64_t*)0x7fff001fed80 = v2993;

    // 0x18162e5ca: mov qword ptr [rdi + r15], r8
    *(uint64_t*)0x7fff001fecf0 = v3287;

    // 0x18162e618: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x2a;
    *(uint8_t*)0x7fff001fed36 = 0xfc;
    *(uint8_t*)0x7fff001fed35 = 0xfc;
    *(uint8_t*)0x7fff001fed34 = 0x8b;
    *(uint8_t*)0x7fff001fed33 = 0xbb;
    *(uint8_t*)0x7fff001fed32 = 0xf7;
    *(uint8_t*)0x7fff001fed31 = 0x8d;
    *(uint64_t*)0x7fff001fed30 = v3401;

    // 0x18162e629: mov qword ptr [r9 + rdi], r10
    *(uint8_t*)0x7fff001fecf7 = 0x2a;
    *(uint8_t*)0x7fff001fecf6 = 0xfc;
    *(uint8_t*)0x7fff001fecf5 = 0xfc;
    *(uint8_t*)0x7fff001fecf4 = 0x8b;
    *(uint8_t*)0x7fff001fecf3 = 0xbb;
    *(uint8_t*)0x7fff001fecf2 = 0xf7;
    *(uint8_t*)0x7fff001fecf1 = 0x8d;
    *(uint64_t*)0x7fff001fecf0 = v3401;

    // 0x18162e65b: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2925;

    // 0x18162e691: cmp r13, r10
    *(bytes<0>*)<sym> = 0x8c561d7c611c95c7;

    // 0x18162e694: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x18162e6a5: cmp r13, r10
    *(bytes<0>*)<sym> = 0x8c561d7c611c95c8;

    // 0x18162e6d2: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v2831;

    // 0x18162e6e0: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3558;

    // 0x18162e704: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x5;
    *(uint8_t*)0x7fff001fed0e = 0x23;
    *(uint8_t*)0x7fff001fed0d = 0x14;
    *(uint8_t*)0x7fff001fed0c = 0x83;
    *(uint8_t*)0x7fff001fed0b = 0xea;
    *(uint8_t*)0x7fff001fed0a = 0x5f;
    *(uint8_t*)0x7fff001fed09 = 0xa9;
    *(uint64_t*)0x7fff001fed08 = v3664;

    // 0x18162e718: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xfa;
    *(uint8_t*)0x7fff001fed16 = 0xdc;
    *(uint8_t*)0x7fff001fed15 = 0xeb;
    *(uint8_t*)0x7fff001fed14 = 0x7c;
    *(uint8_t*)0x7fff001fed13 = 0x15;
    *(uint8_t*)0x7fff001fed12 = 0xa0;
    *(uint8_t*)0x7fff001fed11 = 0x56;
    *(uint64_t*)0x7fff001fed10 = v3685;

    // 0x18162e733: mov qword ptr [r10 + rdi], r9
    *(uint8_t*)0x180320b0f = 0x0;
    *(uint8_t*)0x180320b0e = 0x0;
    *(uint8_t*)0x180320b0d = 0x0;
    *(uint8_t*)0x180320b0c = 0x0;
    *(uint8_t*)0x180320b0b = 0x0;
    *(uint8_t*)0x180320b0a = 0x0;
    *(uint8_t*)0x180320b09 = 0x0;
    *(uint64_t*)0x180320b08 = v3710;

    // 0x18162e745: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t204;
    *(uint8_t*)0x7fff001fedee = t205;
    *(uint8_t*)0x7fff001feded = t206;
    *(uint8_t*)0x7fff001fedec = t207;
    *(uint8_t*)0x7fff001fedeb = t208;
    *(uint8_t*)0x7fff001fedea = t209;
    *(uint8_t*)0x7fff001fede9 = t210;
    *(uint64_t*)0x7fff001fede8 = v3743;

    // 0x18162e7db: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t211;
    *(uint8_t*)0x7fff001fedf6 = t212;
    *(uint8_t*)0x7fff001fedf5 = t213;
    *(uint8_t*)0x7fff001fedf4 = t214;
    *(uint8_t*)0x7fff001fedf3 = t215;
    *(uint8_t*)0x7fff001fedf2 = t216;
    *(uint8_t*)0x7fff001fedf1 = t217;
    *(uint64_t*)0x7fff001fedf0 = v3925;

    // 0x18162e866: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x21;
    *(uint8_t*)0x7fff001fed8e = 0x59;
    *(uint8_t*)0x7fff001fed8d = 0xe5;
    *(uint8_t*)0x7fff001fed8c = 0xf3;
    *(uint8_t*)0x7fff001fed8b = 0xfd;
    *(uint8_t*)0x7fff001fed8a = 0x86;
    *(uint8_t*)0x7fff001fed89 = 0x55;
    *(uint64_t*)0x7fff001fed88 = v4097;

    // 0x18162e88d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc5e11353564e9016;

    // 0x18162e894: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4156;

    // 0x18162e8d8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x724f420d4058f41;

    // 0x18162e8df: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4246;

    // 0x18162e8f3: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x18162e934: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8c3a8a94fa3e62bb;

    // 0x18162e93b: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4361;

    // 0x18162e949: mov dword ptr [rbp - 0x7c], r8d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x18162e9f4: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4570;

    // 0x18162ea05: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x2c;

    // 0x18162ea15: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4611;

    // 0x18162ea73: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9b14ce6035f41ddf;

    // 0x18162eaa5: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4778;

    // 0x18162eab3: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x58;
    *(uint8_t*)0x7fff001fed56 = 0x2c;
    *(uint8_t*)0x7fff001fed55 = 0x4d;
    *(uint8_t*)0x7fff001fed54 = 0xec;
    *(uint8_t*)0x7fff001fed53 = 0x5a;
    *(uint8_t*)0x7fff001fed52 = 0x22;
    *(uint8_t*)0x7fff001fed51 = 0x8;
    *(uint64_t*)0x7fff001fed50 = v4807;

    // 0x18162eb7b: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2835;

    // 0x18162eb99: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5082;

    // 0x18162ebb4: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3915;

    // 0x18162ebea: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x688c2da4f42c5f8a;

    // 0x18162ebfe: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5200;

    // 0x18162ec2e: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x14;
    *(uint8_t*)0x7fff001fed5e = 0xca;
    *(uint8_t*)0x7fff001fed5d = 0xe6;
    *(uint8_t*)0x7fff001fed5c = 0xfb;
    *(uint8_t*)0x7fff001fed5b = 0x5d;
    *(uint8_t*)0x7fff001fed5a = 0x6e;
    *(uint8_t*)0x7fff001fed59 = 0x72;
    *(uint64_t*)0x7fff001fed58 = v5269;

    // 0x18162ed1b: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5537;

    // 0x18162ed6b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd8df99f05d3d1836;

    // 0x18162ed7a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x2a;
    *(uint8_t*)0x7fff001fedfe = 0xfc;
    *(uint8_t*)0x7fff001fedfd = 0xfc;
    *(uint8_t*)0x7fff001fedfc = 0x8b;
    *(uint8_t*)0x7fff001fedfb = 0xbb;
    *(uint8_t*)0x7fff001fedfa = 0xf7;
    *(uint8_t*)0x7fff001fedf9 = 0x8d;
    *(uint64_t*)0x7fff001fedf8 = v5649;

    // 0x18162ee03: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xbe;
    *(uint8_t*)0x7fff001fedee = 0x30;
    *(uint8_t*)0x7fff001feded = 0x7d;
    *(uint8_t*)0x7fff001fedec = 0x30;
    *(uint8_t*)0x7fff001fedeb = 0x72;
    *(uint8_t*)0x7fff001fedea = 0x8f;
    *(uint8_t*)0x7fff001fede9 = 0xfb;
    *(uint64_t*)0x7fff001fede8 = v5809;

    // 0x18162eea6: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0xbe;
    *(uint8_t*)0x7fff001fee46 = 0x30;
    *(uint8_t*)0x7fff001fee45 = 0x7d;
    *(uint8_t*)0x7fff001fee44 = 0x30;
    *(uint8_t*)0x7fff001fee43 = 0x72;
    *(uint8_t*)0x7fff001fee42 = 0x8f;
    *(uint8_t*)0x7fff001fee41 = 0xfb;
    *(uint64_t*)0x7fff001fee40 = v5817;

    // 0x18162eeaa: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t218;
    *(uint8_t*)0x7fff001fee7e = t219;
    *(uint8_t*)0x7fff001fee7d = t220;
    *(uint8_t*)0x7fff001fee7c = t221;
    *(uint8_t*)0x7fff001fee7b = t222;
    *(uint8_t*)0x7fff001fee7a = t223;
    *(uint8_t*)0x7fff001fee79 = t224;
    *(uint64_t*)0x7fff001fee78 = v6036;

    // 0x18162eebc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6081;

    // 0x18162ef33: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t225;
    *(uint8_t*)0x7fff001fede6 = t226;
    *(uint8_t*)0x7fff001fede5 = t227;
    *(uint8_t*)0x7fff001fede4 = t228;
    *(uint8_t*)0x7fff001fede3 = t229;
    *(uint8_t*)0x7fff001fede2 = t230;
    *(uint8_t*)0x7fff001fede1 = t231;
    *(uint64_t*)0x7fff001fede0 = v6230;

    // 0x18162ef57: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t232;
    *(uint8_t*)0x7fff001feebe = t233;
    *(uint8_t*)0x7fff001feebd = t234;
    *(uint8_t*)0x7fff001feebc = t235;
    *(uint8_t*)0x7fff001feebb = t236;
    *(uint8_t*)0x7fff001feeba = t237;
    *(uint8_t*)0x7fff001feeb9 = t238;
    *(uint64_t*)0x7fff001feeb8 = v6307;

    // 0x18162f01b: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6559;

    // 0x18162f02a: or qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = 0x1;

    // 0x18162f05c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v6624;

    // 0x18162f078: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t239;
    *(uint8_t*)0x7fff001fedbe = t240;
    *(uint8_t*)0x7fff001fedbd = t241;
    *(uint8_t*)0x7fff001fedbc = t242;
    *(uint8_t*)0x7fff001fedbb = t243;
    *(uint8_t*)0x7fff001fedba = t244;
    *(uint8_t*)0x7fff001fedb9 = t245;
    *(uint64_t*)0x7fff001fedb8 = v6667;

    // 0x18162f0bc: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6735;

    // 0x18162f0d4: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6768;

    // 0x18162f0ec: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6557;

    // 0x18162f0f6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6821;

    // 0x18162f18d: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t246;
    *(uint8_t*)0x7fff001feee6 = t247;
    *(uint8_t*)0x7fff001feee5 = t248;
    *(uint8_t*)0x7fff001feee4 = t249;
    *(uint8_t*)0x7fff001feee3 = t250;
    *(uint8_t*)0x7fff001feee2 = t251;
    *(uint8_t*)0x7fff001feee1 = t252;
    *(uint64_t*)0x7fff001feee0 = v6981;

    // 0x18162f1fa: mov qword ptr [r12 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x60;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x4;
    *(uint64_t*)0x7fff001fef08 = v7152;

    // 0x18162f206: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t253;
    *(uint8_t*)0x7fff001fef36 = t254;
    *(uint8_t*)0x7fff001fef35 = t255;
    *(uint8_t*)0x7fff001fef34 = t256;
    *(uint8_t*)0x7fff001fef33 = t257;
    *(uint8_t*)0x7fff001fef32 = t258;
    *(uint8_t*)0x7fff001fef31 = t259;
    *(uint64_t*)0x7fff001fef30 = v7171;

    // 0x18162f23c: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7221;

    // 0x18162f25d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7251;

    // 0x18162f2aa: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xe8;
    *(uint8_t*)0x7fff001fefde = 0xbd;
    *(uint8_t*)0x7fff001fefdd = 0x2c;
    *(uint8_t*)0x7fff001fefdc = 0xc0;
    *(uint8_t*)0x7fff001fefdb = 0xfe;
    *(uint8_t*)0x7fff001fefda = 0x9b;
    *(uint8_t*)0x7fff001fefd9 = 0xbc;
    *(uint64_t*)0x7fff001fefd8 = v7334;

    // 0x1803c7d51: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x7d;
    *(uint64_t*)0x7fff001fee38 = 0x1803c7d56;

    // 0x1803c7d5e: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x7d;
    *(uint64_t*)0x7fff001feff8 = 0x1803c7d63;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t260;
    *(uint8_t*)0x7fff001feff6 = t261;
    *(uint8_t*)0x7fff001feff5 = t262;
    *(uint8_t*)0x7fff001feff4 = t263;
    *(uint8_t*)0x7fff001feff3 = t264;
    *(uint8_t*)0x7fff001feff2 = t265;
    *(uint8_t*)0x7fff001feff1 = t266;
    *(uint64_t*)0x7fff001feff0 = v7585;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t267;
    *(uint8_t*)0x7fff001fefee = t268;
    *(uint8_t*)0x7fff001fefed = t269;
    *(uint8_t*)0x7fff001fefec = t270;
    *(uint8_t*)0x7fff001fefeb = t271;
    *(uint8_t*)0x7fff001fefea = t272;
    *(uint8_t*)0x7fff001fefe9 = t273;
    *(uint64_t*)0x7fff001fefe8 = v7543;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t274;
    *(uint8_t*)0x7fff001fefe6 = t275;
    *(uint8_t*)0x7fff001fefe5 = t276;
    *(uint8_t*)0x7fff001fefe4 = t277;
    *(uint8_t*)0x7fff001fefe3 = t278;
    *(uint8_t*)0x7fff001fefe2 = t279;
    *(uint8_t*)0x7fff001fefe1 = t280;
    *(uint64_t*)0x7fff001fefe0 = v7577;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7571;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t281;
```
