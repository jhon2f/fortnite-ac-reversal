# Devirtualized pseudocode — chain bdll_1803a8b4f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a8b4f` |
| seed | `0xd40836540ed0f3b9` |
| insns_emulated | `872` |
| expected_insns | `780` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 770 |
| raw mem_writes | 1090 |
| stmts after lifting | 1860 |
| constant-only writes before fold | 1168 |
| constant-only writes after fold  | 1168 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 530 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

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
    t1 = (v2828 - v2822)
    t2 = (v3007 + v3024)
    t3 = (v3151 - v2820)
    t4 = (v2826 - v3638)
    t5 = (v3640 - v3667)
    t6 = (v3682 + v3674)
    t7 = (v3667 + v3638)
    t8 = (v3696 + v3692)
    t9 = (v3727 ^ v3723)
   t10 = (v3729 * v3723)
   t11 = (v3740 >> 0x3c)
   t12 = (v3749 >> 0x20)
   t13 = (v3751 >> (zext<64>(extract<7:0>(v3742)) & 0x3f))
   t14 = (v3767 ^ v3765)
   t15 = (v3769 * v3765)
   t16 = (v3780 >> 0x3c)
   t17 = (v3789 >> 0x20)
   t18 = (v3791 >> (zext<64>(extract<7:0>(v3782)) & 0x3f))
   t19 = (v3758 ^ v3736)
   t20 = (v3805 * v3723)
   t21 = (v3798 ^ v3776)
   t22 = (v3816 * v3765)
   t23 = (v3823 ^ v3812)
   t24 = (v3834 + v3827)
   t25 = (v3846 ^ v3844)
   t26 = (v3848 * v3844)
   t27 = (v3859 >> 0x3c)
   t28 = (v3868 >> 0x20)
   t29 = (v3870 >> (zext<64>(extract<7:0>(v3861)) & 0x3f))
   t30 = (v3877 ^ v3855)
   t31 = (v3884 * v3844)
   t32 = (v3891 ^ v3812)
   t33 = (v3902 ^ v3895)
   t34 = (v3913 ^ v3911)
   t35 = (v3915 * v3911)
   t36 = (v3926 >> 0x3c)
   t37 = (v3935 >> 0x20)
   t38 = (v3937 >> (zext<64>(extract<7:0>(v3928)) & 0x3f))
   t39 = (v3944 ^ v3922)
   t40 = (v3951 * v3911)
   t41 = (v3958 ^ v3812)
   t42 = (v3969 ^ v3962)
   t43 = (v3971 | v3904)
   t44 = concat(0x0, ((v3990 == 1) ? 0x1 : 0x0))
   t45 = (v3996 ^ v3994)
   t46 = (v3998 * v3994)
   t47 = (v4009 >> 0x3c)
   t48 = (v4018 >> 0x20)
   t49 = (v4020 >> (zext<64>(extract<7:0>(v4011)) & 0x3f))
   t50 = (v4027 ^ v4005)
   t51 = (v4034 * v3994)
   t52 = (v4041 ^ v3812)
   t53 = concat(0x0, ((v4060 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4066)
   t55 = (v3836 * v4074)
   t56 = (v4337 - v4298)
   t57 = (v4531 - v4538)
   t58 = (v4554 + v4546)
   t59 = (v4809 - v4610)
   t60 = (v5032 - v4610)
   t61 = (v5090 + v5042)
   t62 = (v5270 - v5262)
   t63 = (v5512 - v4610)
   t64 = (v5551 + v5543)
   t65 = (v5262 + v2792)
   t66 = (v5577 + v5569)
   t67 = (v5623 - v5625)
   t68 = (v5448 - v5648)
   t69 = (v5677 - v5648)
   t70 = (v5742 - v5735)
   t71 = (v5843 - v5839)
   t72 = (v5839 + v5869)
   t73 = (v5988 - v5859)
   t74 = (v5990 - v5908)
   t75 = (v6060 + v6052)
   t76 = (v6070 - v6078)
   t77 = (v6090 + v6082)
   t78 = (v6078 + v5925)
   t79 = (v6120 - v6122)
   t80 = (v6202 + v2822)
   t81 = (v6204 - v5752)
   t82 = (v5806 - v6220)
   t83 = (v6220 + v5869)
   t84 = (v6463 * v6465)
   t85 = (v6471 * v6465)
   t86 = (v6477 + v6473)
   t87 = (v6499 + v6491)
   t88 = (v6521 + v6513)
   t89 = (v6543 + v6535)
   t90 = (v6565 + v6557)
   t91 = (v6587 + v6579)
   t92 = (v6467 + v2818)
   t93 = (v6657 + v6649)
   t94 = (v6659 + v6303)
   t95 = (v6821 * v6819)
   t96 = (v6827 >> 0x20)
   t97 = (v6836 >> 0x3c)
   t98 = (v6829 >> (zext<64>(extract<7:0>(v6838)) & 0x3f))
   t99 = (v6845 ^ v6823)
  t100 = (v6852 * v6819)
  t101 = (v6859 ^ v6817)
  t102 = (v6870 * v6863)
  t103 = (v6876 ^ v6872)
  t104 = (v6863 * v6893)
  t105 = (v6899 ^ v6895)
  t106 = extract<63:0>(bvudiv(0x0, zext<?>(v6707)))
  t107 = extract<63:0>(bvurem(0x0, zext<?>(v6707)))
  t108 = extract<63:56>(v2059)
  t109 = extract<55:48>(v2059)
  t110 = extract<47:40>(v2059)
  t111 = extract<39:32>(v2059)
  t112 = extract<31:24>(v2059)
  t113 = extract<23:16>(v2059)
  t114 = extract<15:8>(v2059)
  t115 = extract<63:56>(v2050)
  t116 = extract<55:48>(v2050)
  t117 = extract<47:40>(v2050)
  t118 = extract<39:32>(v2050)
  t119 = extract<31:24>(v2050)
  t120 = extract<23:16>(v2050)
  t121 = extract<15:8>(v2050)
  t122 = extract<63:56>(v2056)
  t123 = extract<55:48>(v2056)
  t124 = extract<47:40>(v2056)
  t125 = extract<39:32>(v2056)
  t126 = extract<31:24>(v2056)
  t127 = extract<23:16>(v2056)
  t128 = extract<15:8>(v2056)
  t129 = extract<63:56>(v2048)
  t130 = extract<55:48>(v2048)
  t131 = extract<47:40>(v2048)
  t132 = extract<39:32>(v2048)
  t133 = extract<31:24>(v2048)
  t134 = extract<23:16>(v2048)
  t135 = extract<15:8>(v2048)
  t136 = extract<63:56>(v2049)
  t137 = extract<55:48>(v2049)
  t138 = extract<47:40>(v2049)
  t139 = extract<39:32>(v2049)
  t140 = extract<31:24>(v2049)
  t141 = extract<23:16>(v2049)
  t142 = extract<15:8>(v2049)
  t143 = extract<63:56>(v2055)
  t144 = extract<55:48>(v2055)
  t145 = extract<47:40>(v2055)
  t146 = extract<39:32>(v2055)
  t147 = extract<31:24>(v2055)
  t148 = extract<23:16>(v2055)
  t149 = extract<15:8>(v2055)
  t150 = extract<63:56>(v2054)
  t151 = extract<55:48>(v2054)
  t152 = extract<47:40>(v2054)
  t153 = extract<39:32>(v2054)
  t154 = extract<31:24>(v2054)
  t155 = extract<23:16>(v2054)
  t156 = extract<15:8>(v2054)
  t157 = extract<63:56>(v2051)
  t158 = extract<55:48>(v2051)
  t159 = extract<47:40>(v2051)
  t160 = extract<39:32>(v2051)
  t161 = extract<31:24>(v2051)
  t162 = extract<23:16>(v2051)
  t163 = extract<15:8>(v2051)
  t164 = extract<63:56>(v2247)
  t165 = extract<55:48>(v2247)
  t166 = extract<47:40>(v2247)
  t167 = extract<39:32>(v2247)
  t168 = extract<31:24>(v2247)
  t169 = extract<23:16>(v2247)
  t170 = extract<15:8>(v2247)
  t171 = extract<63:56>(v2058)
  t172 = extract<55:48>(v2058)
  t173 = extract<47:40>(v2058)
  t174 = extract<39:32>(v2058)
  t175 = extract<31:24>(v2058)
  t176 = extract<23:16>(v2058)
  t177 = extract<15:8>(v2058)
  t178 = extract<63:56>(v2053)
  t179 = extract<55:48>(v2053)
  t180 = extract<47:40>(v2053)
  t181 = extract<39:32>(v2053)
  t182 = extract<31:24>(v2053)
  t183 = extract<23:16>(v2053)
  t184 = extract<15:8>(v2053)
  t185 = extract<63:56>(v2057)
  t186 = extract<55:48>(v2057)
  t187 = extract<47:40>(v2057)
  t188 = extract<39:32>(v2057)
  t189 = extract<31:24>(v2057)
  t190 = extract<23:16>(v2057)
  t191 = extract<15:8>(v2057)
  t192 = extract<63:56>(v2805)
  t193 = extract<55:48>(v2805)
  t194 = extract<47:40>(v2805)
  t195 = extract<39:32>(v2805)
  t196 = extract<31:24>(v2805)
  t197 = extract<23:16>(v2805)
  t198 = extract<15:8>(v2805)
  t199 = extract<63:56>(v2822)
  t200 = extract<55:48>(v2822)
  t201 = extract<47:40>(v2822)
  t202 = extract<39:32>(v2822)
  t203 = extract<31:24>(v2822)
  t204 = extract<23:16>(v2822)
  t205 = extract<15:8>(v2822)
  t206 = extract<63:56>(v2940)
  t207 = extract<55:48>(v2940)
  t208 = extract<47:40>(v2940)
  t209 = extract<39:32>(v2940)
  t210 = extract<31:24>(v2940)
  t211 = extract<23:16>(v2940)
  t212 = extract<15:8>(v2940)
  t213 = extract<63:56>(v2979)
  t214 = extract<55:48>(v2979)
  t215 = extract<47:40>(v2979)
  t216 = extract<39:32>(v2979)
  t217 = extract<31:24>(v2979)
  t218 = extract<23:16>(v2979)
  t219 = extract<15:8>(v2979)
  t220 = extract<63:56>(v2994)
  t221 = extract<55:48>(v2994)
  t222 = extract<47:40>(v2994)
  t223 = extract<39:32>(v2994)
  t224 = extract<31:24>(v2994)
  t225 = extract<23:16>(v2994)
  t226 = extract<15:8>(v2994)
  t227 = extract<63:56>(v3043)
  t228 = extract<55:48>(v3043)
  t229 = extract<47:40>(v3043)
  t230 = extract<39:32>(v3043)
  t231 = extract<31:24>(v3043)
  t232 = extract<23:16>(v3043)
  t233 = extract<15:8>(v3043)
  t234 = extract<63:56>(v2820)
  t235 = extract<55:48>(v2820)
  t236 = extract<47:40>(v2820)
  t237 = extract<39:32>(v2820)
  t238 = extract<31:24>(v2820)
  t239 = extract<23:16>(v2820)
  t240 = extract<15:8>(v2820)
  t241 = extract<63:56>(v3650)
  t242 = extract<55:48>(v3650)
  t243 = extract<47:40>(v3650)
  t244 = extract<39:32>(v3650)
  t245 = extract<31:24>(v3650)
  t246 = extract<23:16>(v3650)
  t247 = extract<15:8>(v3650)
  t248 = extract<63:56>(v3704)
  t249 = extract<55:48>(v3704)
  t250 = extract<47:40>(v3704)
  t251 = extract<39:32>(v3704)
  t252 = extract<31:24>(v3704)
  t253 = extract<23:16>(v3704)
  t254 = extract<15:8>(v3704)
  t255 = (v4045 - v4052)
  t256 = (extract<31:0>(v4064) & extract<31:0>(v3992))
  t257 = extract<63:56>(v4067)
  t258 = extract<55:48>(v4067)
  t259 = extract<47:40>(v4067)
  t260 = extract<39:32>(v4067)
  t261 = extract<31:24>(v4066)
  t262 = extract<23:16>(v4066)
  t263 = extract<15:8>(v4066)
  t264 = extract<63:56>(v5604)
  t265 = extract<55:48>(v5604)
  t266 = extract<47:40>(v5604)
  t267 = extract<39:32>(v5604)
  t268 = extract<31:24>(v5604)
  t269 = extract<23:16>(v5604)
  t270 = extract<15:8>(v5604)
  t271 = extract<63:56>(v5885)
  t272 = extract<55:48>(v5885)
  t273 = extract<47:40>(v5885)
  t274 = extract<39:32>(v5885)
  t275 = extract<31:24>(v5885)
  t276 = extract<23:16>(v5885)
  t277 = extract<15:8>(v5885)
  t278 = extract<63:56>(v6303)
  t279 = extract<55:48>(v6303)
  t280 = extract<47:40>(v6303)
  t281 = extract<39:32>(v6303)
  t282 = extract<31:24>(v6303)
  t283 = extract<23:16>(v6303)
  t284 = extract<15:8>(v6303)
  t285 = extract<63:56>(v5714)
  t286 = extract<55:48>(v5714)
  t287 = extract<47:40>(v5714)
  t288 = extract<39:32>(v5714)
  t289 = extract<31:24>(v5714)
  t290 = extract<23:16>(v5714)
  t291 = extract<15:8>(v5714)
  t292 = extract<63:56>(v6327)
  t293 = extract<55:48>(v6327)
  t294 = extract<47:40>(v6327)
  t295 = extract<39:32>(v6327)
  t296 = extract<31:24>(v6327)
  t297 = extract<23:16>(v6327)
  t298 = extract<15:8>(v6327)
  t299 = extract<63:56>(v6112)
  t300 = extract<55:48>(v6112)
  t301 = extract<47:40>(v6112)
  t302 = extract<39:32>(v6112)
  t303 = extract<31:24>(v6112)
  t304 = extract<23:16>(v6112)
  t305 = extract<15:8>(v6112)
  t306 = extract<63:56>(v6252)
  t307 = extract<55:48>(v6252)
  t308 = extract<47:40>(v6252)
  t309 = extract<39:32>(v6252)
  t310 = extract<31:24>(v6252)
  t311 = extract<23:16>(v6252)
  t312 = extract<15:8>(v6252)
  t313 = extract<63:56>(v6743)
  t314 = extract<55:48>(v6743)
  t315 = extract<47:40>(v6743)
  t316 = extract<39:32>(v6743)
  t317 = extract<31:24>(v6743)
  t318 = extract<23:16>(v6743)
  t319 = extract<15:8>(v6743)
  t320 = extract<63:56>(v6701)
  t321 = extract<55:48>(v6701)
  t322 = extract<47:40>(v6701)
  t323 = extract<39:32>(v6701)
  t324 = extract<31:24>(v6701)
  t325 = extract<23:16>(v6701)
  t326 = extract<15:8>(v6701)
  t327 = extract<63:56>(v6735)
  t328 = extract<55:48>(v6735)
  t329 = extract<47:40>(v6735)
  t330 = extract<39:32>(v6735)
  t331 = extract<31:24>(v6735)
  t332 = extract<23:16>(v6735)
  t333 = extract<15:8>(v6735)
  t334 = (v6729 & v6878)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180aa6873: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18123ca95: mov rbp, rsp
    rbp = v2770;

    // 0x18123ca9f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18123caa7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18123cab3: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x18123cab8: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x18123cac0: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x18123cac8: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18123cad7: mov rax, rcx
    rax = v2826;

    // 0x18123cada: sub rax, rsi
    rax = t1;

    // 0x18123cb23: mov r15, rdi
    r15 = v2866;

    // 0x18123cb2d: imul rax, rdx
    rax = v2830;

    // 0x18123cb31: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x18123cb3d: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x18123cb58: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x18123cb67: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x18123cb6f: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x18123cb7b: mov r11, qword ptr [r12 + 0x138]
    r11 = v2053;

    // 0x18123cbac: add r11, rsi
    r11 = t2;

    // 0x18123cbc2: or rax, rdi
    rax = v3015;

    // 0x18123cbe2: mov rsi, rcx
    rsi = v2826;

    // 0x18123cbe8: imul rsi, rdx
    rsi = v3128;

    // 0x18123cbf0: mov rax, rcx
    rax = v2826;

    // 0x18123cbfa: sub rax, r9
    rax = t3;

    // 0x18123cbfd: imul rax, rdx
    rax = v3164;

    // 0x18123cc3a: mov rsi, rcx
    rsi = v2826;

    // 0x18123cc40: mov rdi, rsi
    rdi = v3239;

    // 0x18123cc53: imul r9, rdx
    r9 = v3259;

    // 0x18123ccdd: add rdi, r9
    rdi = v3332;

    // 0x18123cd11: sub r9, r10
    r9 = v3451;

    // 0x18123cd2b: add rdi, r10
    rdi = v3488;

    // 0x18123cd32: add rdi, r11
    rdi = v3496;

    // 0x18123cd42: mov r10, r13
    r10 = v2992;

    // 0x18123cd62: imul r11, rdx
    r11 = v3537;

    // 0x18123cd9b: add r9, rdi
    r9 = v3611;

    // 0x18123cda2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2994;

    // 0x18123cda6: sub rcx, rdi
    rcx = t4;

    // 0x18123cda9: mov rsi, rdx
    rsi = v2934;

    // 0x18123cdac: imul rsi, rcx
    rsi = v3640;

    // 0x18123cdc4: sub rcx, r8
    rcx = t5;

    // 0x18123cdd1: add rsi, rcx
    rsi = t6;

    // 0x18123cdd4: imul rsi, rdx
    rsi = v3684;

    // 0x18123cdd8: add r8, rdi
    r8 = t7;

    // 0x18123cddb: add r8, rsi
    r8 = t8;

    // 0x18123cdef: mov r8, qword ptr [rbp - 0x18]
    r8 = v2940;

    // 0x18123cdf3: mov rdi, r8
    rdi = v3725;

    // 0x18123cdf6: xor rdi, rdx
    rdi = t9;

    // 0x18123cdf9: imul rdi, rdx
    rdi = t10;

    // 0x18123cdfd: mov rcx, rdi
    rcx = v3736;

    // 0x18123ce00: shr rcx, 0x3c
    rcx = t11;

    // 0x18123ce04: mov rsi, rdi
    rsi = v3736;

    // 0x18123ce07: shr rsi, 0x20
    rsi = t12;

    // 0x18123ce0b: shr rsi, cl
    rsi = t13;

    // 0x18123ce18: mov r10, r8
    r10 = v3725;

    // 0x18123ce1b: xor r10, r9
    r10 = t14;

    // 0x18123ce1e: imul r10, r9
    r10 = t15;

    // 0x18123ce22: mov rcx, r10
    rcx = v3776;

    // 0x18123ce25: shr rcx, 0x3c
    rcx = t16;

    // 0x18123ce29: mov r11, r10
    r11 = v3776;

    // 0x18123ce2c: shr r11, 0x20
    r11 = t17;

    // 0x18123ce30: shr r11, cl
    r11 = t18;

    // 0x18123ce33: xor rsi, rdi
    rsi = t19;

    // 0x18123ce36: imul rsi, rdx
    rsi = t20;

    // 0x18123ce3a: xor r11, r10
    r11 = t21;

    // 0x18123ce3d: imul r11, r9
    r11 = t22;

    // 0x18123ce41: xor r11, rsi
    r11 = t23;

    // 0x18123ce4e: add r15, r11
    r15 = t24;

    // 0x18123ce5b: mov r9, r8
    r9 = v3725;

    // 0x18123ce5e: xor r9, rdi
    r9 = t25;

    // 0x18123ce61: imul r9, rdi
    r9 = t26;

    // 0x18123ce65: mov rcx, r9
    rcx = v3855;

    // 0x18123ce68: shr rcx, 0x3c
    rcx = t27;

    // 0x18123ce6c: mov r10, r9
    r10 = v3855;

    // 0x18123ce6f: shr r10, 0x20
    r10 = t28;

    // 0x18123ce73: shr r10, cl
    r10 = t29;

    // 0x18123ce76: xor r10, r9
    r10 = t30;

    // 0x18123ce79: imul r10, rdi
    r10 = t31;

    // 0x18123ce7d: xor r10, rsi
    r10 = t32;

    // 0x18123ce8a: xor r9, r10
    r9 = t33;

    // 0x18123ce97: mov r10, r8
    r10 = v3725;

    // 0x18123ce9a: xor r10, rdi
    r10 = t34;

    // 0x18123ce9d: imul r10, rdi
    r10 = t35;

    // 0x18123cea1: mov rcx, r10
    rcx = v3922;

    // 0x18123cea4: shr rcx, 0x3c
    rcx = t36;

    // 0x18123cea8: mov r11, r10
    r11 = v3922;

    // 0x18123ceab: shr r11, 0x20
    r11 = t37;

    // 0x18123ceaf: shr r11, cl
    r11 = t38;

    // 0x18123ceb2: xor r11, r10
    r11 = t39;

    // 0x18123ceb5: imul r11, rdi
    r11 = t40;

    // 0x18123ceb9: xor r11, rsi
    r11 = t41;

    // 0x18123cec6: xor rcx, r11
    rcx = t42;

    // 0x18123cecb: or rcx, r9
    rcx = t43;

    // 0x18123cece: sete dil
    rdi = t44;

    // 0x18123cedc: mov r10, r8
    r10 = v3725;

    // 0x18123cedf: xor r10, r9
    r10 = t45;

    // 0x18123cee2: imul r10, r9
    r10 = t46;

    // 0x18123cee6: mov rcx, r10
    rcx = v4005;

    // 0x18123cee9: shr rcx, 0x3c
    rcx = t47;

    // 0x18123ceed: mov r11, r10
    r11 = v4005;

    // 0x18123cef0: shr r11, 0x20
    r11 = t48;

    // 0x18123cef4: shr r11, cl
    r11 = t49;

    // 0x18123cef7: xor r11, r10
    r11 = t50;

    // 0x18123cefa: imul r11, r9
    r11 = t51;

    // 0x18123cefe: xor r11, rsi
    r11 = t52;

    // 0x18123cf13: sete cl
    rcx = t53;

    // 0x18123cf16: and ecx, edi
    rcx = t54;

    // 0x18123cf18: mov r8, rcx
    r8 = v4067;

    // 0x18123cf2c: mov r10, r13
    r10 = v2992;

    // 0x18123cf2f: xor r10, r9
    r10 = v4087;

    // 0x18123cf36: mov rcx, r10
    rcx = v4098;

    // 0x18123cf3d: mov rdi, r10
    rdi = v4098;

    // 0x18123cf51: mov rbx, r13
    rbx = v2992;

    // 0x18123cf54: mov rdx, r13
    rdx = v2992;

    // 0x18123cf57: xor rbx, r11
    rbx = v4127;

    // 0x18123cf5e: mov rcx, rbx
    rcx = v4140;

    // 0x18123cf65: mov rsi, rbx
    rsi = v4140;

    // 0x18123cf8d: mov r11, rcx
    r11 = v4200;

    // 0x18123cfa1: mov r9, r13
    r9 = v2992;

    // 0x18123cfa4: xor r9, rdi
    r9 = v4220;

    // 0x18123cfab: mov rcx, r9
    rcx = v4231;

    // 0x18123cfb2: mov r10, r9
    r10 = v4231;

    // 0x18123cfda: imul r15, r8
    r15 = t55;

    // 0x18123cfde: mov r13, r14
    r13 = v2824;

    // 0x18123cffd: sub rdi, r15
    rdi = t56;

    // 0x18123d004: mov rcx, r11
    rcx = v4207;

    // 0x18123d017: mov r10, rdx
    r10 = v4131;

    // 0x18123d01a: xor r10, r9
    r10 = v4362;

    // 0x18123d021: mov rcx, r10
    rcx = v4373;

    // 0x18123d028: mov r11, r10
    r11 = v4373;

    // 0x18123d057: mov r8, rcx
    r8 = v4454;

    // 0x18123d067: mov r10, rdx
    r10 = v4131;

    // 0x18123d06a: xor r10, r9
    r10 = v4460;

    // 0x18123d071: mov rcx, r10
    rcx = v4471;

    // 0x18123d078: mov r11, r10
    r11 = v4471;

    // 0x18123d085: mov rbx, r8
    rbx = v4500;

    // 0x18123d096: add rdi, r15
    rdi = v4298;

    // 0x18123d099: sub r11, rdi
    r11 = t57;

    // 0x18123d0a6: add r14, r11
    r14 = t58;

    // 0x18123d0b3: mov r8, rdx
    r8 = v4131;

    // 0x18123d0b6: mov r9, rdx
    r9 = v4131;

    // 0x18123d0b9: xor r9, rsi
    r9 = v4564;

    // 0x18123d0c0: mov rcx, r9
    rcx = v4577;

    // 0x18123d0c7: mov rax, r9
    rax = v4577;

    // 0x18123d0d5: add r14, rdi
    r14 = v4538;

    // 0x18123d0e9: mov r9, rdx
    r9 = v4131;

    // 0x18123d0ec: xor r9, rdi
    r9 = v4629;

    // 0x18123d0f3: mov rcx, r9
    rcx = v4640;

    // 0x18123d0fa: mov rsi, r9
    rsi = v4640;

    // 0x18123d118: mov r9, rdx
    r9 = v4131;

    // 0x18123d11b: xor r9, rdi
    r9 = v4687;

    // 0x18123d122: mov rcx, r9
    rcx = v4698;

    // 0x18123d129: mov r10, r9
    r10 = v4698;

    // 0x18123d140: mov rdx, rcx
    rdx = v4729;

    // 0x18123d16f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2885;

    // 0x18123d17f: sub r15, r14
    r15 = t59;

    // 0x18123d18d: mov rax, rdx
    rax = v4736;

    // 0x18123d1a2: mov r10, r8
    r10 = v4566;

    // 0x18123d1a5: xor r10, r9
    r10 = v4854;

    // 0x18123d1ac: mov rcx, r10
    rcx = v4865;

    // 0x18123d1b3: mov r11, r10
    r11 = v4865;

    // 0x18123d1e0: mov rdx, rcx
    rdx = v4939;

    // 0x18123d1ed: mov r10, r8
    r10 = v4566;

    // 0x18123d1f0: xor r10, r9
    r10 = v4943;

    // 0x18123d1f7: mov rcx, r10
    rcx = v4954;

    // 0x18123d1fe: mov r11, r10
    r11 = v4954;

    // 0x18123d222: mov rax, r11
    rax = v5014;

    // 0x18123d225: sub rax, r14
    rax = t60;

    // 0x18123d228: sub rax, r15
    rax = v5034;

    // 0x18123d235: mov r9, r8
    r9 = v4566;

    // 0x18123d238: xor r9, rsi
    r9 = v5050;

    // 0x18123d23f: mov rcx, r9
    rcx = v5061;

    // 0x18123d246: mov rbx, r9
    rbx = v5061;

    // 0x18123d25a: add r10, rax
    r10 = t61;

    // 0x18123d26e: mov rsi, r8
    rsi = v4566;

    // 0x18123d271: xor rsi, rax
    rsi = v5111;

    // 0x18123d278: mov rcx, rsi
    rcx = v5122;

    // 0x18123d27f: mov r9, rsi
    r9 = v5122;

    // 0x18123d2aa: mov r9, r8
    r9 = v4566;

    // 0x18123d2ad: xor r9, rsi
    r9 = v5178;

    // 0x18123d2b4: mov rcx, r9
    rcx = v5189;

    // 0x18123d2bb: mov r11, r9
    r11 = v5189;

    // 0x18123d2e0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2866;

    // 0x18123d2ee: add rsi, r14
    rsi = v4610;

    // 0x18123d2fb: sub r9, rsi
    r9 = t62;

    // 0x18123d31b: mov rax, r8
    rax = v4566;

    // 0x18123d322: xor rax, rdi
    rax = v5306;

    // 0x18123d329: mov rcx, rax
    rcx = v5328;

    // 0x18123d337: mov r12, rax
    r12 = v5328;

    // 0x18123d367: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3619;

    // 0x18123d372: mov rax, qword ptr [rbp - 0xd0]
    rax = v3650;

    // 0x18123d379: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2994;

    // 0x18123d37d: mov rax, qword ptr [rax + rcx]
    rax = v3298;

    // 0x18123d38f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3704;

    // 0x18123d396: mov rax, qword ptr [rax + rcx]
    rax = v3298;

    // 0x18123d3a3: mov rdi, rdx
    rdi = v5454;

    // 0x18123d3b0: xor r8, rdx
    r8 = v5463;

    // 0x18123d3b7: mov rcx, r8
    rcx = v5472;

    // 0x18123d3be: mov r13, r8
    r13 = v5472;

    // 0x18123d3d2: sub r13, r14
    r13 = t63;

    // 0x18123d3d5: sub r13, r15
    r13 = v5519;

    // 0x18123d3d8: sub r13, r10
    r13 = v5527;

    // 0x18123d3db: sub r13, r9
    r13 = v5535;

    // 0x18123d3e8: add rcx, r13
    rcx = t64;

    // 0x18123d3eb: add rsi, qword ptr [rbp - 0x68]
    rsi = t65;

    // 0x18123d3ef: add rsi, r9
    rsi = v5561;

    // 0x18123d3fc: add rdx, rsi
    rdx = t66;

    // 0x18123d3ff: mov r15, rdi
    r15 = v5461;

    // 0x18123d40a: add rdx, rcx
    rdx = v5579;

    // 0x18123d411: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2979;

    // 0x18123d418: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2940;

    // 0x18123d41c: sub rcx, rdx
    rcx = t67;

    // 0x18123d41f: mov r13, qword ptr [rbp - 0x50]
    r13 = v4500;

    // 0x18123d423: or r13, qword ptr [rbp - 0x58]
    r13 = v4319;

    // 0x18123d42b: add rcx, rdx
    rcx = v5625;

    // 0x18123d42e: mov r11, qword ptr [rbp - 0x40]
    r11 = v4985;

    // 0x18123d432: or r11, qword ptr [rbp - 0x48]
    r11 = v4819;

    // 0x18123d436: sub rax, rcx
    rax = t68;

    // 0x18123d43d: mov r10, qword ptr [rbp - 0x60]
    r10 = v2966;

    // 0x18123d441: sub r10, rcx
    r10 = t69;

    // 0x18123d444: add rcx, rax
    rcx = v5648;

    // 0x18123d447: sub r10, rax
    r10 = v5679;

    // 0x18123d44a: or r15, qword ptr [rbp - 0x10]
    r15 = v5280;

    // 0x18123d452: add r10, rcx
    r10 = v5687;

    // 0x18123d455: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4436;

    // 0x18123d46d: mov r12, qword ptr [rbp - 0x78]
    r12 = v4302;

    // 0x18123d474: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3043;

    // 0x18123d478: sub rsi, rax
    rsi = t70;

    // 0x18123d47b: mov r9, rax
    r9 = v5735;

    // 0x18123d49d: mov rdi, r9
    rdi = v5752;

    // 0x18123d4bb: or rbx, r11
    rbx = v5828;

    // 0x18123d4be: mov rcx, rsi
    rcx = v5744;

    // 0x18123d4c1: imul rcx, rbx
    rcx = v5837;

    // 0x18123d4c5: mov rax, r14
    rax = v5806;

    // 0x18123d4c8: sub rax, rcx
    rax = t71;

    // 0x18123d4d9: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2953;

    // 0x18123d4e6: add rcx, r9
    rcx = t72;

    // 0x18123d4e9: add rcx, rax
    rcx = v5877;

    // 0x18123d4fa: mov rcx, r12
    rcx = v5733;

    // 0x18123d510: mov rax, rdi
    rax = v5925;

    // 0x18123d513: mov r12, qword ptr [rbp - 0x70]
    r12 = v5414;

    // 0x18123d517: sub rax, r12
    rax = v5933;

    // 0x18123d51e: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3298;

    // 0x18123d525: sub rsi, r12
    rsi = v5949;

    // 0x18123d528: add r12, rax
    r12 = v5945;

    // 0x18123d52b: sub rsi, rax
    rsi = v5951;

    // 0x18123d53f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2820;

    // 0x18123d546: sub rcx, r8
    rcx = t73;

    // 0x18123d549: sub r8, r12
    r8 = v5859;

    // 0x18123d54c: add r12, rsi
    r12 = v5984;

    // 0x18123d552: sub r8, rsi
    r8 = v6014;

    // 0x18123d566: add rsi, r12
    rsi = v6006;

    // 0x18123d569: sub rcx, rdx
    rcx = t74;

    // 0x18123d576: add r12, rcx
    r12 = t75;

    // 0x18123d57c: imul r12, rbx
    r12 = v6062;

    // 0x18123d580: sub rax, r12
    rax = t76;

    // 0x18123d58d: add rcx, rax
    rcx = t77;

    // 0x18123d590: add r12, rdi
    r12 = t78;

    // 0x18123d597: add r12, rcx
    r12 = v6100;

    // 0x18123d59a: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2805;

    // 0x18123d5a1: mov rax, qword ptr [rbp - 0x60]
    rax = v2966;

    // 0x18123d5a5: sub rcx, rax
    rcx = t79;

    // 0x18123d5ac: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5431;

    // 0x18123d5b3: sub rdx, r13
    rdx = v6138;

    // 0x18123d5ba: add rax, r13
    rax = v6122;

    // 0x18123d5bd: sub rcx, r13
    rcx = v6124;

    // 0x18123d5c0: add rax, rdx
    rax = v6158;

    // 0x18123d5c3: sub rcx, rdx
    rcx = v6166;

    // 0x18123d5ca: add rcx, rax
    rcx = v6174;

    // 0x18123d5cd: mov rax, qword ptr [rbp - 0x110]
    rax = v3024;

    // 0x18123d5d4: add rax, qword ptr [rbp - 0x120]
    rax = t80;

    // 0x18123d5db: sub rax, qword ptr [rbp - 0x18]
    rax = t81;

    // 0x18123d5df: imul rax, rbx
    rax = v6212;

    // 0x18123d5e3: sub r14, rax
    r14 = t82;

    // 0x18123d5e6: add rax, r9
    rax = t83;

    // 0x18123d5ed: add rax, r14
    rax = v6232;

    // 0x18123d5f0: mov rdi, rax
    rdi = v6244;

    // 0x18123d5f3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4566;

    // 0x18123d60b: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4921;

    // 0x18123d628: mov r8, qword ptr [rbp - 0x88]
    r8 = v2673;

    // 0x18123d62f: mov r14, qword ptr [rbp - 0x28]
    r14 = v5604;

    // 0x18123d63a: mov r9, qword ptr [rbp - 0x38]
    r9 = v5885;

    // 0x18123d65e: mov r12, r8
    r12 = v6301;

    // 0x18123d66b: or rcx, r15
    rcx = v6402;

    // 0x18123d66e: imul rcx, rax
    rcx = v6266;

    // 0x18123d6a6: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4067;

    // 0x18123d6ad: imul rax, rcx
    rax = t84;

    // 0x18123d6bb: imul rdx, rcx
    rdx = t85;

    // 0x18123d6c9: add rcx, rdx
    rcx = t86;

    // 0x18123d6d1: sub rdx, rcx
    rdx = v6473;

    // 0x18123d6de: add rsi, rdx
    rsi = t87;

    // 0x18123d6e6: sub rdx, rsi
    rdx = v6491;

    // 0x18123d6f3: add rdi, rdx
    rdi = t88;

    // 0x18123d6fb: sub rdx, rdi
    rdx = v6513;

    // 0x18123d708: add r8, rdx
    r8 = t89;

    // 0x18123d710: sub rdx, r8
    rdx = v6535;

    // 0x18123d71d: add r9, rdx
    r9 = t90;

    // 0x18123d725: sub rdx, r9
    rdx = v6557;

    // 0x18123d732: add r10, rdx
    r10 = t91;

    // 0x18123d73a: add rax, qword ptr [rbp - 0x100]
    rax = t92;

    // 0x18123d741: add rax, rcx
    rax = v6601;

    // 0x18123d744: add rax, rsi
    rax = v6609;

    // 0x18123d747: add rax, rdi
    rax = v6617;

    // 0x18123d74a: add rax, r8
    rax = v6625;

    // 0x18123d74d: add rax, r9
    rax = v6633;

    // 0x18123d750: add rax, r10
    rax = v6641;

    // 0x18123d75d: add rcx, rax
    rcx = t93;

    // 0x18123d760: add rcx, r14
    rcx = t94;

    // 0x18123d76a: pop rbp
    rbp = v2057;

    // 0x1803c0bf8: mov rsp, r12
    rsp = v6384;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5714;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6327;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6044;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6112;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6194;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6252;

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
    rax = v6415;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6717;

    // 0x18014a178: mov rax, rcx
    rax = v6715;

    // 0x18014a185: mov rsi, rcx
    rsi = v6715;

    // 0x18014a188: imul rsi, r11
    rsi = t95;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6823;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t96;

    // 0x18014a193: mov rcx, rsi
    rcx = v6823;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t97;

    // 0x18014a19a: shr rdx, cl
    rdx = t98;

    // 0x18014a19d: xor rdx, rsi
    rdx = t99;

    // 0x18014a1a0: imul rdx, r11
    rdx = t100;

    // 0x18014a1a4: xor rdx, rax
    rdx = t101;

    // 0x18014a1b1: imul rax, rdx
    rax = t102;

    // 0x18014a1bf: xor rcx, rax
    rcx = t103;

    // 0x18014a1d1: imul rdx, rax
    rdx = t104;

    // 0x18014a1df: xor rsi, rdx
    rsi = t105;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6878;

    // 0x18014a1ea: mov rax, r11
    rax = v6908;

    // 0x18014a1f0: div r8
    rax = t106;
    rdx = t107;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t108;
    *(uint8_t*)0x7fff001fee4e = t109;
    *(uint8_t*)0x7fff001fee4d = t110;
    *(uint8_t*)0x7fff001fee4c = t111;
    *(uint8_t*)0x7fff001fee4b = t112;
    *(uint8_t*)0x7fff001fee4a = t113;
    *(uint8_t*)0x7fff001fee49 = t114;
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
    *(uint8_t*)0x7fff001fee7f = t115;
    *(uint8_t*)0x7fff001fee7e = t116;
    *(uint8_t*)0x7fff001fee7d = t117;
    *(uint8_t*)0x7fff001fee7c = t118;
    *(uint8_t*)0x7fff001fee7b = t119;
    *(uint8_t*)0x7fff001fee7a = t120;
    *(uint8_t*)0x7fff001fee79 = t121;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t122;
    *(uint8_t*)0x7fff001fee26 = t123;
    *(uint8_t*)0x7fff001fee25 = t124;
    *(uint8_t*)0x7fff001fee24 = t125;
    *(uint8_t*)0x7fff001fee23 = t126;
    *(uint8_t*)0x7fff001fee22 = t127;
    *(uint8_t*)0x7fff001fee21 = t128;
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
    *(uint8_t*)0x7fff001feebf = t129;
    *(uint8_t*)0x7fff001feebe = t130;
    *(uint8_t*)0x7fff001feebd = t131;
    *(uint8_t*)0x7fff001feebc = t132;
    *(uint8_t*)0x7fff001feebb = t133;
    *(uint8_t*)0x7fff001feeba = t134;
    *(uint8_t*)0x7fff001feeb9 = t135;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t136;
    *(uint8_t*)0x7fff001feec6 = t137;
    *(uint8_t*)0x7fff001feec5 = t138;
    *(uint8_t*)0x7fff001feec4 = t139;
    *(uint8_t*)0x7fff001feec3 = t140;
    *(uint8_t*)0x7fff001feec2 = t141;
    *(uint8_t*)0x7fff001feec1 = t142;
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
    *(uint8_t*)0x7fff001feee7 = t143;
    *(uint8_t*)0x7fff001feee6 = t144;
    *(uint8_t*)0x7fff001feee5 = t145;
    *(uint8_t*)0x7fff001feee4 = t146;
    *(uint8_t*)0x7fff001feee3 = t147;
    *(uint8_t*)0x7fff001feee2 = t148;
    *(uint8_t*)0x7fff001feee1 = t149;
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
    *(uint8_t*)0x7fff001feeff = t150;
    *(uint8_t*)0x7fff001feefe = t151;
    *(uint8_t*)0x7fff001feefd = t152;
    *(uint8_t*)0x7fff001feefc = t153;
    *(uint8_t*)0x7fff001feefb = t154;
    *(uint8_t*)0x7fff001feefa = t155;
    *(uint8_t*)0x7fff001feef9 = t156;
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
    *(uint8_t*)0x7fff001fef0f = t157;
    *(uint8_t*)0x7fff001fef0e = t158;
    *(uint8_t*)0x7fff001fef0d = t159;
    *(uint8_t*)0x7fff001fef0c = t160;
    *(uint8_t*)0x7fff001fef0b = t161;
    *(uint8_t*)0x7fff001fef0a = t162;
    *(uint8_t*)0x7fff001fef09 = t163;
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
    *(uint8_t*)0x7fff001fef37 = t164;
    *(uint8_t*)0x7fff001fef36 = t165;
    *(uint8_t*)0x7fff001fef35 = t166;
    *(uint8_t*)0x7fff001fef34 = t167;
    *(uint8_t*)0x7fff001fef33 = t168;
    *(uint8_t*)0x7fff001fef32 = t169;
    *(uint8_t*)0x7fff001fef31 = t170;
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
    *(uint8_t*)0x7fff001fef67 = t171;
    *(uint8_t*)0x7fff001fef66 = t172;
    *(uint8_t*)0x7fff001fef65 = t173;
    *(uint8_t*)0x7fff001fef64 = t174;
    *(uint8_t*)0x7fff001fef63 = t175;
    *(uint8_t*)0x7fff001fef62 = t176;
    *(uint8_t*)0x7fff001fef61 = t177;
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
    *(uint8_t*)0x7fff001fef7f = t178;
    *(uint8_t*)0x7fff001fef7e = t179;
    *(uint8_t*)0x7fff001fef7d = t180;
    *(uint8_t*)0x7fff001fef7c = t181;
    *(uint8_t*)0x7fff001fef7b = t182;
    *(uint8_t*)0x7fff001fef7a = t183;
    *(uint8_t*)0x7fff001fef79 = t184;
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
    *(uint8_t*)0x7fff001fefbf = t185;
    *(uint8_t*)0x7fff001fefbe = t186;
    *(uint8_t*)0x7fff001fefbd = t187;
    *(uint8_t*)0x7fff001fefbc = t188;
    *(uint8_t*)0x7fff001fefbb = t189;
    *(uint8_t*)0x7fff001fefba = t190;
    *(uint8_t*)0x7fff001fefb9 = t191;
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

    // 0x1803a8b66: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180aa6884: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180aa6895: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18123ca94: push rbp
    *(uint8_t*)0x7fff001fee37 = t185;
    *(uint8_t*)0x7fff001fee36 = t186;
    *(uint8_t*)0x7fff001fee35 = t187;
    *(uint8_t*)0x7fff001fee34 = t188;
    *(uint8_t*)0x7fff001fee33 = t189;
    *(uint8_t*)0x7fff001fee32 = t190;
    *(uint8_t*)0x7fff001fee31 = t191;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18123caa3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xc2;
    *(uint8_t*)0x7fff001fedce = 0x5d;
    *(uint8_t*)0x7fff001fedcd = 0x48;
    *(uint8_t*)0x7fff001fedcc = 0x87;
    *(uint8_t*)0x7fff001fedcb = 0x1a;
    *(uint8_t*)0x7fff001fedca = 0xfd;
    *(uint8_t*)0x7fff001fedc9 = 0x17;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x18123caac: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t192;
    *(uint8_t*)0x7fff001fed0e = t193;
    *(uint8_t*)0x7fff001fed0d = t194;
    *(uint8_t*)0x7fff001fed0c = t195;
    *(uint8_t*)0x7fff001fed0b = t196;
    *(uint8_t*)0x7fff001fed0a = t197;
    *(uint8_t*)0x7fff001fed09 = t198;
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x18123cadd: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t199;
    *(uint8_t*)0x7fff001fed16 = t200;
    *(uint8_t*)0x7fff001fed15 = t201;
    *(uint8_t*)0x7fff001fed14 = t202;
    *(uint8_t*)0x7fff001fed13 = t203;
    *(uint8_t*)0x7fff001fed12 = t204;
    *(uint8_t*)0x7fff001fed11 = t205;
    *(uint64_t*)0x7fff001fed10 = v2822;

    // 0x18123caf0: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x48206fc962da22d2;

    // 0x18123cb03: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x9aa901bf30c53abc;

    // 0x18123cb09: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2885;

    // 0x18123cb17: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x9aa901bf30c53abb;

    // 0x18123cb1d: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18123cb26: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2866;

    // 0x18123cb39: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t206;
    *(uint8_t*)0x7fff001fee1e = t207;
    *(uint8_t*)0x7fff001fee1d = t208;
    *(uint8_t*)0x7fff001fee1c = t209;
    *(uint8_t*)0x7fff001fee1b = t210;
    *(uint8_t*)0x7fff001fee1a = t211;
    *(uint8_t*)0x7fff001fee19 = t212;
    *(uint64_t*)0x7fff001fee18 = v2940;

    // 0x18123cb45: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v2953;

    // 0x18123cb54: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v2966;

    // 0x18123cb60: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t213;
    *(uint8_t*)0x7fff001fed56 = t214;
    *(uint8_t*)0x7fff001fed55 = t215;
    *(uint8_t*)0x7fff001fed54 = t216;
    *(uint8_t*)0x7fff001fed53 = t217;
    *(uint8_t*)0x7fff001fed52 = t218;
    *(uint8_t*)0x7fff001fed51 = t219;
    *(uint64_t*)0x7fff001fed50 = v2979;

    // 0x18123cb77: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t220;
    *(uint8_t*)0x7fff001fee16 = t221;
    *(uint8_t*)0x7fff001fee15 = t222;
    *(uint8_t*)0x7fff001fee14 = t223;
    *(uint8_t*)0x7fff001fee13 = t224;
    *(uint8_t*)0x7fff001fee12 = t225;
    *(uint8_t*)0x7fff001fee11 = t226;
    *(uint64_t*)0x7fff001fee10 = v2994;

    // 0x18123cba5: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x89;
    *(uint8_t*)0x7fff001fed26 = 0x44;
    *(uint8_t*)0x7fff001fed25 = 0xbc;
    *(uint8_t*)0x7fff001fed24 = 0x6d;
    *(uint8_t*)0x7fff001fed23 = 0xb0;
    *(uint8_t*)0x7fff001fed22 = 0x48;
    *(uint8_t*)0x7fff001fed21 = 0x25;
    *(uint64_t*)0x7fff001fed20 = v3024;

    // 0x18123cbaf: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t227;
    *(uint8_t*)0x7fff001fedfe = t228;
    *(uint8_t*)0x7fff001fedfd = t229;
    *(uint8_t*)0x7fff001fedfc = t230;
    *(uint8_t*)0x7fff001fedfb = t231;
    *(uint8_t*)0x7fff001fedfa = t232;
    *(uint8_t*)0x7fff001fedf9 = t233;
    *(uint64_t*)0x7fff001fedf8 = v3043;

    // 0x18123cbb7: cmp rdi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18123cbec: mov qword ptr [rsi + rax], rdi
    *(uint64_t*)0x7fff001fed00 = v3118;

    // 0x18123cbf3: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t234;
    *(uint8_t*)0x7fff001fed46 = t235;
    *(uint8_t*)0x7fff001fed45 = t236;
    *(uint8_t*)0x7fff001fed44 = t237;
    *(uint8_t*)0x7fff001fed43 = t238;
    *(uint8_t*)0x7fff001fed42 = t239;
    *(uint8_t*)0x7fff001fed41 = t240;
    *(uint64_t*)0x7fff001fed40 = v2820;

    // 0x18123cc0e: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x6b;
    *(uint8_t*)0x7fff001fed2e = 0x4b;
    *(uint8_t*)0x7fff001fed2d = 0x5;
    *(uint8_t*)0x7fff001fed2c = 0xc6;
    *(uint8_t*)0x7fff001fed2b = 0xd2;
    *(uint8_t*)0x7fff001fed2a = 0xbf;
    *(uint8_t*)0x7fff001fed29 = 0xc6;
    *(uint64_t*)0x7fff001fed28 = v3178;

    // 0x18123cc22: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xf5;
    *(uint8_t*)0x7fff001fed1e = 0x3e;
    *(uint8_t*)0x7fff001fed1d = 0x7b;
    *(uint8_t*)0x7fff001fed1c = 0x73;
    *(uint8_t*)0x7fff001fed1b = 0x48;
    *(uint8_t*)0x7fff001fed1a = 0x8;
    *(uint8_t*)0x7fff001fed19 = 0x8f;
    *(uint64_t*)0x7fff001fed18 = v3198;

    // 0x18123cc29: mov qword ptr [rax + r9], rsi
    *(uint64_t*)0x7fff001fed00 = v3198;

    // 0x18123cc77: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x7f;
    *(uint8_t*)0x7fff001fed4e = 0x4b;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0xac;
    *(uint8_t*)0x7fff001fed4b = 0x89;
    *(uint8_t*)0x7fff001fed4a = 0x2b;
    *(uint8_t*)0x7fff001fed49 = 0xe0;
    *(uint64_t*)0x7fff001fed48 = v3298;

    // 0x18123cc88: mov qword ptr [rdi + rax], r9
    *(uint8_t*)0x7fff001fed07 = 0x7f;
    *(uint8_t*)0x7fff001fed06 = 0x4b;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0xac;
    *(uint8_t*)0x7fff001fed03 = 0x89;
    *(uint8_t*)0x7fff001fed02 = 0x2b;
    *(uint8_t*)0x7fff001fed01 = 0xe0;
    *(uint64_t*)0x7fff001fed00 = v3298;

    // 0x18123cca3: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf113a0252e7bc907;

    // 0x18123cca6: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18123ccb6: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xf113a0252e7bc908;

    // 0x18123cd21: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v2818;

    // 0x18123cd73: mov qword ptr [r9 + rdi], r10
    *(uint8_t*)0x180320bff = 0x0;
    *(uint8_t*)0x180320bfe = 0x0;
    *(uint8_t*)0x180320bfd = 0x0;
    *(uint8_t*)0x180320bfc = 0x0;
    *(uint8_t*)0x180320bfb = 0x0;
    *(uint8_t*)0x180320bfa = 0x0;
    *(uint8_t*)0x180320bf9 = 0x0;
    *(uint64_t*)0x180320bf8 = v3559;

    // 0x18123cd9e: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3619;

    // 0x18123cdb0: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t241;
    *(uint8_t*)0x7fff001fed66 = t242;
    *(uint8_t*)0x7fff001fed65 = t243;
    *(uint8_t*)0x7fff001fed64 = t244;
    *(uint8_t*)0x7fff001fed63 = t245;
    *(uint8_t*)0x7fff001fed62 = t246;
    *(uint8_t*)0x7fff001fed61 = t247;
    *(uint64_t*)0x7fff001fed60 = v3650;

    // 0x18123cdde: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t248;
    *(uint8_t*)0x7fff001feda6 = t249;
    *(uint8_t*)0x7fff001feda5 = t250;
    *(uint8_t*)0x7fff001feda4 = t251;
    *(uint8_t*)0x7fff001feda3 = t252;
    *(uint8_t*)0x7fff001feda2 = t253;
    *(uint8_t*)0x7fff001feda1 = t254;
    *(uint64_t*)0x7fff001feda0 = v3704;

    // 0x18123cf0b: cmp r11, rcx
    *(bytes<0>*)<sym> = t255;

    // 0x18123cf16: and ecx, edi
    *(bytes<0>*)<sym> = t256;

    // 0x18123cf1b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t257;
    *(uint8_t*)0x7fff001fed5e = t258;
    *(uint8_t*)0x7fff001fed5d = t259;
    *(uint8_t*)0x7fff001fed5c = t260;
    *(uint8_t*)0x7fff001fed5b = t261;
    *(uint8_t*)0x7fff001fed5a = t262;
    *(uint8_t*)0x7fff001fed59 = t263;
    *(uint64_t*)0x7fff001fed58 = v4067;

    // 0x18123cf90: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x83;
    *(uint8_t*)0x7fff001fed86 = 0xc3;
    *(uint8_t*)0x7fff001fed85 = 0x16;
    *(uint8_t*)0x7fff001fed84 = 0xa9;
    *(uint8_t*)0x7fff001fed83 = 0x8d;
    *(uint8_t*)0x7fff001fed82 = 0xfe;
    *(uint8_t*)0x7fff001fed81 = 0x2d;
    *(uint64_t*)0x7fff001fed80 = v4200;

    // 0x18123cfd3: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x15;
    *(uint8_t*)0x7fff001fed7e = 0xa0;
    *(uint8_t*)0x7fff001fed7d = 0x49;
    *(uint8_t*)0x7fff001fed7c = 0xcd;
    *(uint8_t*)0x7fff001fed7b = 0xae;
    *(uint8_t*)0x7fff001fed7a = 0x7b;
    *(uint8_t*)0x7fff001fed79 = 0x75;
    *(uint64_t*)0x7fff001fed78 = v4280;

    // 0x18123cfe7: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x12;

    // 0x18123cfef: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4319;

    // 0x18123d04d: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x4d;
    *(uint8_t*)0x7fff001fed9e = 0x3;
    *(uint8_t*)0x7fff001fed9d = 0x1b;
    *(uint8_t*)0x7fff001fed9c = 0x22;
    *(uint8_t*)0x7fff001fed9b = 0x70;
    *(uint8_t*)0x7fff001fed9a = 0x3d;
    *(uint8_t*)0x7fff001fed99 = 0x24;
    *(uint64_t*)0x7fff001fed98 = v4436;

    // 0x18123d088: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4500;

    // 0x18123d143: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xee;
    *(uint8_t*)0x7fff001fed6e = 0x17;
    *(uint8_t*)0x7fff001fed6d = 0x2b;
    *(uint8_t*)0x7fff001fed6c = 0x35;
    *(uint8_t*)0x7fff001fed6b = 0x2b;
    *(uint8_t*)0x7fff001fed6a = 0x8d;
    *(uint8_t*)0x7fff001fed69 = 0x60;
    *(uint64_t*)0x7fff001fed68 = v4729;

    // 0x18123d161: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x30;
    *(uint8_t*)0x7fff001fed76 = 0x9d;
    *(uint8_t*)0x7fff001fed75 = 0x9d;
    *(uint8_t*)0x7fff001fed74 = 0x15;
    *(uint8_t*)0x7fff001fed73 = 0x3f;
    *(uint8_t*)0x7fff001fed72 = 0x25;
    *(uint8_t*)0x7fff001fed71 = 0xb1;
    *(uint64_t*)0x7fff001fed70 = v4769;

    // 0x18123d16b: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x3a;
    *(uint8_t*)0x7fff001fedbe = 0x71;
    *(uint8_t*)0x7fff001fedbd = 0x4c;
    *(uint8_t*)0x7fff001fedbc = 0xbd;
    *(uint8_t*)0x7fff001fedbb = 0xb2;
    *(uint8_t*)0x7fff001fedba = 0x45;
    *(uint8_t*)0x7fff001fedb9 = 0x87;
    *(uint64_t*)0x7fff001fedb8 = v4302;

    // 0x18123d185: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4819;

    // 0x18123d1d6: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xa7;
    *(uint8_t*)0x7fff001fed96 = 0xbb;
    *(uint8_t*)0x7fff001fed95 = 0x78;
    *(uint8_t*)0x7fff001fed94 = 0xf1;
    *(uint8_t*)0x7fff001fed93 = 0xd6;
    *(uint8_t*)0x7fff001fed92 = 0x24;
    *(uint8_t*)0x7fff001fed91 = 0x9f;
    *(uint64_t*)0x7fff001fed90 = v4921;

    // 0x18123d20d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4985;

    // 0x18123d21b: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0xb4;
    *(uint8_t*)0x7fff001fed8e = 0xa2;
    *(uint8_t*)0x7fff001fed8d = 0x72;
    *(uint8_t*)0x7fff001fed8c = 0xa2;
    *(uint8_t*)0x7fff001fed8b = 0xf0;
    *(uint8_t*)0x7fff001fed8a = 0xc;
    *(uint8_t*)0x7fff001fed89 = 0x46;
    *(uint64_t*)0x7fff001fed88 = v5014;

    // 0x18123d302: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5280;

    // 0x18123d31e: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4566;

    // 0x18123d330: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x18123d35a: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6e3781e0274019fe;

    // 0x18123d36e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5414;

    // 0x18123d381: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x7f;
    *(uint8_t*)0x7fff001fee06 = 0x4b;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0xac;
    *(uint8_t*)0x7fff001fee03 = 0x89;
    *(uint8_t*)0x7fff001fee02 = 0x2b;
    *(uint8_t*)0x7fff001fee01 = 0xe0;
    *(uint64_t*)0x7fff001fee00 = v5431;

    // 0x18123d402: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5461;

    // 0x18123d40d: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t264;
    *(uint8_t*)0x7fff001fee0e = t265;
    *(uint8_t*)0x7fff001fee0d = t266;
    *(uint8_t*)0x7fff001fee0c = t267;
    *(uint8_t*)0x7fff001fee0b = t268;
    *(uint8_t*)0x7fff001fee0a = t269;
    *(uint8_t*)0x7fff001fee09 = t270;
    *(uint64_t*)0x7fff001fee08 = v5604;

    // 0x18123d4a0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0xf9;
    *(uint8_t*)0x7fff001fee1e = 0x41;
    *(uint8_t*)0x7fff001fee1d = 0xe2;
    *(uint8_t*)0x7fff001fee1c = 0x6a;
    *(uint8_t*)0x7fff001fee1b = 0xed;
    *(uint8_t*)0x7fff001fee1a = 0x64;
    *(uint8_t*)0x7fff001fee19 = 0x49;
    *(uint64_t*)0x7fff001fee18 = v5752;

    // 0x18123d4ec: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t271;
    *(uint8_t*)0x7fff001fedfe = t272;
    *(uint8_t*)0x7fff001fedfd = t273;
    *(uint8_t*)0x7fff001fedfc = t274;
    *(uint8_t*)0x7fff001fedfb = t275;
    *(uint8_t*)0x7fff001fedfa = t276;
    *(uint8_t*)0x7fff001fedf9 = t277;
    *(uint64_t*)0x7fff001fedf8 = v5885;

    // 0x18123d633: mov qword ptr [r8], r14
    *(uint8_t*)0x7fff001fee47 = t278;
    *(uint8_t*)0x7fff001fee46 = t279;
    *(uint8_t*)0x7fff001fee45 = t280;
    *(uint8_t*)0x7fff001fee44 = t281;
    *(uint8_t*)0x7fff001fee43 = t282;
    *(uint8_t*)0x7fff001fee42 = t283;
    *(uint8_t*)0x7fff001fee41 = t284;
    *(uint64_t*)0x7fff001fee40 = v6303;

    // 0x18123d636: mov qword ptr [r8 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t285;
    *(uint8_t*)0x7fff001fee7e = t286;
    *(uint8_t*)0x7fff001fee7d = t287;
    *(uint8_t*)0x7fff001fee7c = t288;
    *(uint8_t*)0x7fff001fee7b = t289;
    *(uint8_t*)0x7fff001fee7a = t290;
    *(uint8_t*)0x7fff001fee79 = t291;
    *(uint64_t*)0x7fff001fee78 = v5714;

    // 0x18123d63e: mov qword ptr [r8 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t292;
    *(uint8_t*)0x7fff001feebe = t293;
    *(uint8_t*)0x7fff001feebd = t294;
    *(uint8_t*)0x7fff001feebc = t295;
    *(uint8_t*)0x7fff001feebb = t296;
    *(uint8_t*)0x7fff001feeba = t297;
    *(uint8_t*)0x7fff001feeb9 = t298;
    *(uint64_t*)0x7fff001feeb8 = v6327;

    // 0x18123d642: mov qword ptr [r8 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6044;

    // 0x18123d649: mov qword ptr [r8 + 0xa0], r12
    *(uint8_t*)0x7fff001feee7 = t299;
    *(uint8_t*)0x7fff001feee6 = t300;
    *(uint8_t*)0x7fff001feee5 = t301;
    *(uint8_t*)0x7fff001feee4 = t302;
    *(uint8_t*)0x7fff001feee3 = t303;
    *(uint8_t*)0x7fff001feee2 = t304;
    *(uint8_t*)0x7fff001feee1 = t305;
    *(uint64_t*)0x7fff001feee0 = v6112;

    // 0x18123d650: mov qword ptr [r8 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x60;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x4;
    *(uint64_t*)0x7fff001fef08 = v6194;

    // 0x18123d657: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t306;
    *(uint8_t*)0x7fff001fef36 = t307;
    *(uint8_t*)0x7fff001fef35 = t308;
    *(uint8_t*)0x7fff001fef34 = t309;
    *(uint8_t*)0x7fff001fef33 = t310;
    *(uint8_t*)0x7fff001fef32 = t311;
    *(uint8_t*)0x7fff001fef31 = t312;
    *(uint64_t*)0x7fff001fef30 = v6252;

    // 0x18123d679: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6415;

    // 0x18123d695: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x3f;
    *(uint8_t*)0x7fff001fefde = 0xe8;
    *(uint8_t*)0x7fff001fefdd = 0x2f;
    *(uint8_t*)0x7fff001fefdc = 0xb2;
    *(uint8_t*)0x7fff001fefdb = 0xa3;
    *(uint8_t*)0x7fff001fefda = 0x93;
    *(uint8_t*)0x7fff001fefd9 = 0xef;
    *(uint64_t*)0x7fff001fefd8 = v6444;

    // 0x1803c0bfb: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xc;
    *(uint64_t*)0x7fff001fee38 = 0x1803c0c00;

    // 0x1803c0c08: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xc;
    *(uint64_t*)0x7fff001feff8 = 0x1803c0c0d;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t313;
    *(uint8_t*)0x7fff001feff6 = t314;
    *(uint8_t*)0x7fff001feff5 = t315;
    *(uint8_t*)0x7fff001feff4 = t316;
    *(uint8_t*)0x7fff001feff3 = t317;
    *(uint8_t*)0x7fff001feff2 = t318;
    *(uint8_t*)0x7fff001feff1 = t319;
    *(uint64_t*)0x7fff001feff0 = v6743;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t320;
    *(uint8_t*)0x7fff001fefee = t321;
    *(uint8_t*)0x7fff001fefed = t322;
    *(uint8_t*)0x7fff001fefec = t323;
    *(uint8_t*)0x7fff001fefeb = t324;
    *(uint8_t*)0x7fff001fefea = t325;
    *(uint8_t*)0x7fff001fefe9 = t326;
    *(uint64_t*)0x7fff001fefe8 = v6701;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t327;
    *(uint8_t*)0x7fff001fefe6 = t328;
    *(uint8_t*)0x7fff001fefe5 = t329;
    *(uint8_t*)0x7fff001fefe4 = t330;
    *(uint8_t*)0x7fff001fefe3 = t331;
    *(uint8_t*)0x7fff001fefe2 = t332;
    *(uint8_t*)0x7fff001fefe1 = t333;
    *(uint64_t*)0x7fff001fefe0 = v6735;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6729;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t334;
```
