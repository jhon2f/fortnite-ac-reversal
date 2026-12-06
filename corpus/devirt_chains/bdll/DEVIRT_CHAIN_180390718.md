# Devirtualized pseudocode — chain bdll_180390718

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180390718` |
| seed | `0x482f125bbfe08919` |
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
| constant-only writes before fold | 1163 |
| constant-only writes after fold  | 1163 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 509 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x697a2c63fa9617c0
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
    t8 = (v3727 ^ v3723)
    t9 = (v3729 * v3723)
   t10 = (v3740 >> 0x3c)
   t11 = (v3749 >> 0x20)
   t12 = (v3751 >> (zext<64>(extract<7:0>(v3742)) & 0x3f))
   t13 = (v3767 ^ v3765)
   t14 = (v3769 * v3765)
   t15 = (v3780 >> 0x3c)
   t16 = (v3789 >> 0x20)
   t17 = (v3791 >> (zext<64>(extract<7:0>(v3782)) & 0x3f))
   t18 = (v3758 ^ v3736)
   t19 = (v3805 * v3723)
   t20 = (v3798 ^ v3776)
   t21 = (v3816 * v3765)
   t22 = (v3823 ^ v3812)
   t23 = (v3834 + v3827)
   t24 = (v3846 ^ v3844)
   t25 = (v3848 * v3844)
   t26 = (v3859 >> 0x3c)
   t27 = (v3868 >> 0x20)
   t28 = (v3870 >> (zext<64>(extract<7:0>(v3861)) & 0x3f))
   t29 = (v3877 ^ v3855)
   t30 = (v3884 * v3844)
   t31 = (v3891 ^ v3812)
   t32 = (v3902 ^ v3895)
   t33 = (v3913 ^ v3911)
   t34 = (v3915 * v3911)
   t35 = (v3926 >> 0x3c)
   t36 = (v3935 >> 0x20)
   t37 = (v3937 >> (zext<64>(extract<7:0>(v3928)) & 0x3f))
   t38 = (v3944 ^ v3922)
   t39 = (v3951 * v3911)
   t40 = (v3958 ^ v3812)
   t41 = (v3969 ^ v3962)
   t42 = (v3971 | v3904)
   t43 = concat(0x0, ((v3990 == 1) ? 0x1 : 0x0))
   t44 = (v3996 ^ v3994)
   t45 = (v3998 * v3994)
   t46 = (v4009 >> 0x3c)
   t47 = (v4018 >> 0x20)
   t48 = (v4020 >> (zext<64>(extract<7:0>(v4011)) & 0x3f))
   t49 = (v4027 ^ v4005)
   t50 = (v4034 * v3994)
   t51 = (v4041 ^ v3812)
   t52 = concat(0x0, ((v4060 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4066)
   t54 = (v3836 * v4074)
   t55 = (v4337 - v4298)
   t56 = (v4347 + v4298)
   t57 = (v4531 - v4538)
   t58 = (v4554 + v4546)
   t59 = (v4809 - v4610)
   t60 = (v5032 - v4610)
   t61 = (v5034 - v4832)
   t62 = (v5090 + v5042)
   t63 = (v5260 + v4610)
   t64 = (v5270 - v5262)
   t65 = (v5512 - v4610)
   t66 = (v5519 - v4832)
   t67 = (v5551 + v5543)
   t68 = (v5262 + v2792)
   t69 = (v5577 + v5569)
   t70 = (v5623 - v5625)
   t71 = (v5644 + v5625)
   t72 = -(v5648)
   t73 = (v5677 - v5648)
   t74 = (v5648 + v5673)
   t75 = (v5679 - v5673)
   t76 = (v5742 - v5735)
   t77 = (v5843 - v5839)
   t78 = (v5839 + v5869)
   t79 = (v5988 - v5859)
   t80 = (v5990 - v5908)
   t81 = (v6060 + v6052)
   t82 = (v6070 - v6078)
   t83 = (v6090 + v6082)
   t84 = (v6078 + v5925)
   t85 = (v6120 - v6122)
   t86 = (v6138 - v6132)
   t87 = (v6122 + v6132)
   t88 = (v6124 - v6132)
   t89 = (v6158 + v6154)
   t90 = (v6166 - v6154)
   t91 = (v6202 + v2822)
   t92 = (v6204 - v5752)
   t93 = (v5806 - v6220)
   t94 = (v6220 + v5869)
   t95 = concat(extract<63:8>(v6194), 0x1)
   t96 = concat(extract<63:8>(v6194), 0x0)
   t97 = (v6463 * v6465)
   t98 = (v6471 * v6465)
   t99 = (v6477 + v6473)
  t100 = (v6473 - v6487)
  t101 = (v6499 + v6491)
  t102 = (v6521 + v6513)
  t103 = (v6513 - v6531)
  t104 = (v6543 + v6535)
  t105 = (v6565 + v6557)
  t106 = (v6587 + v6579)
  t107 = (v6467 + v2818)
  t108 = (v6601 + v6487)
  t109 = (v6617 + v6531)
  t110 = (v6657 + v6649)
  t111 = (v6659 + v6303)
  t112 = (v6821 * v6819)
  t113 = (v6827 >> 0x20)
  t114 = (v6836 >> 0x3c)
  t115 = (v6829 >> (zext<64>(extract<7:0>(v6838)) & 0x3f))
  t116 = (v6845 ^ v6823)
  t117 = (v6852 * v6819)
  t118 = (v6859 ^ v6817)
  t119 = (v6870 * v6863)
  t120 = (v6876 ^ v6872)
  t121 = (v6863 * v6893)
  t122 = (v6899 ^ v6895)
  t123 = (v6918 * v6815)
  t124 = extract<127:64>((zext<?>(v6918) * 0x509107c0))
  t125 = extract<63:0>(bvudiv(concat(v6921, v6920), zext<?>(v6707)))
  t126 = extract<63:0>(bvurem(concat(v6921, v6920), zext<?>(v6707)))
  t127 = extract<63:56>(v2059)
  t128 = extract<55:48>(v2059)
  t129 = extract<47:40>(v2059)
  t130 = extract<39:32>(v2059)
  t131 = extract<31:24>(v2059)
  t132 = extract<23:16>(v2059)
  t133 = extract<15:8>(v2059)
  t134 = extract<63:56>(v2050)
  t135 = extract<55:48>(v2050)
  t136 = extract<47:40>(v2050)
  t137 = extract<39:32>(v2050)
  t138 = extract<31:24>(v2050)
  t139 = extract<23:16>(v2050)
  t140 = extract<15:8>(v2050)
  t141 = extract<63:56>(v2056)
  t142 = extract<55:48>(v2056)
  t143 = extract<47:40>(v2056)
  t144 = extract<39:32>(v2056)
  t145 = extract<31:24>(v2056)
  t146 = extract<23:16>(v2056)
  t147 = extract<15:8>(v2056)
  t148 = extract<63:56>(v2048)
  t149 = extract<55:48>(v2048)
  t150 = extract<47:40>(v2048)
  t151 = extract<39:32>(v2048)
  t152 = extract<31:24>(v2048)
  t153 = extract<23:16>(v2048)
  t154 = extract<15:8>(v2048)
  t155 = extract<63:56>(v2049)
  t156 = extract<55:48>(v2049)
  t157 = extract<47:40>(v2049)
  t158 = extract<39:32>(v2049)
  t159 = extract<31:24>(v2049)
  t160 = extract<23:16>(v2049)
  t161 = extract<15:8>(v2049)
  t162 = extract<63:56>(v2055)
  t163 = extract<55:48>(v2055)
  t164 = extract<47:40>(v2055)
  t165 = extract<39:32>(v2055)
  t166 = extract<31:24>(v2055)
  t167 = extract<23:16>(v2055)
  t168 = extract<15:8>(v2055)
  t169 = extract<63:56>(v2054)
  t170 = extract<55:48>(v2054)
  t171 = extract<47:40>(v2054)
  t172 = extract<39:32>(v2054)
  t173 = extract<31:24>(v2054)
  t174 = extract<23:16>(v2054)
  t175 = extract<15:8>(v2054)
  t176 = extract<63:56>(v2051)
  t177 = extract<55:48>(v2051)
  t178 = extract<47:40>(v2051)
  t179 = extract<39:32>(v2051)
  t180 = extract<31:24>(v2051)
  t181 = extract<23:16>(v2051)
  t182 = extract<15:8>(v2051)
  t183 = extract<63:56>(v2247)
  t184 = extract<55:48>(v2247)
  t185 = extract<47:40>(v2247)
  t186 = extract<39:32>(v2247)
  t187 = extract<31:24>(v2247)
  t188 = extract<23:16>(v2247)
  t189 = extract<15:8>(v2247)
  t190 = extract<63:56>(v2058)
  t191 = extract<55:48>(v2058)
  t192 = extract<47:40>(v2058)
  t193 = extract<39:32>(v2058)
  t194 = extract<31:24>(v2058)
  t195 = extract<23:16>(v2058)
  t196 = extract<15:8>(v2058)
  t197 = extract<63:56>(v2053)
  t198 = extract<55:48>(v2053)
  t199 = extract<47:40>(v2053)
  t200 = extract<39:32>(v2053)
  t201 = extract<31:24>(v2053)
  t202 = extract<23:16>(v2053)
  t203 = extract<15:8>(v2053)
  t204 = extract<63:56>(v2057)
  t205 = extract<55:48>(v2057)
  t206 = extract<47:40>(v2057)
  t207 = extract<39:32>(v2057)
  t208 = extract<31:24>(v2057)
  t209 = extract<23:16>(v2057)
  t210 = extract<15:8>(v2057)
  t211 = extract<63:56>(v2805)
  t212 = extract<55:48>(v2805)
  t213 = extract<47:40>(v2805)
  t214 = extract<39:32>(v2805)
  t215 = extract<31:24>(v2805)
  t216 = extract<23:16>(v2805)
  t217 = extract<15:8>(v2805)
  t218 = extract<63:56>(v2822)
  t219 = extract<55:48>(v2822)
  t220 = extract<47:40>(v2822)
  t221 = extract<39:32>(v2822)
  t222 = extract<31:24>(v2822)
  t223 = extract<23:16>(v2822)
  t224 = extract<15:8>(v2822)
  t225 = extract<63:56>(v2940)
  t226 = extract<55:48>(v2940)
  t227 = extract<47:40>(v2940)
  t228 = extract<39:32>(v2940)
  t229 = extract<31:24>(v2940)
  t230 = extract<23:16>(v2940)
  t231 = extract<15:8>(v2940)
  t232 = extract<63:56>(v2979)
  t233 = extract<55:48>(v2979)
  t234 = extract<47:40>(v2979)
  t235 = extract<39:32>(v2979)
  t236 = extract<31:24>(v2979)
  t237 = extract<23:16>(v2979)
  t238 = extract<15:8>(v2979)
  t239 = extract<63:56>(v2994)
  t240 = extract<55:48>(v2994)
  t241 = extract<47:40>(v2994)
  t242 = extract<39:32>(v2994)
  t243 = extract<31:24>(v2994)
  t244 = extract<23:16>(v2994)
  t245 = extract<15:8>(v2994)
  t246 = extract<63:56>(v3043)
  t247 = extract<55:48>(v3043)
  t248 = extract<47:40>(v3043)
  t249 = extract<39:32>(v3043)
  t250 = extract<31:24>(v3043)
  t251 = extract<23:16>(v3043)
  t252 = extract<15:8>(v3043)
  t253 = extract<63:56>(v2820)
  t254 = extract<55:48>(v2820)
  t255 = extract<47:40>(v2820)
  t256 = extract<39:32>(v2820)
  t257 = extract<31:24>(v2820)
  t258 = extract<23:16>(v2820)
  t259 = extract<15:8>(v2820)
  t260 = extract<63:56>(v3704)
  t261 = extract<55:48>(v3704)
  t262 = extract<47:40>(v3704)
  t263 = extract<39:32>(v3704)
  t264 = extract<31:24>(v3704)
  t265 = extract<23:16>(v3704)
  t266 = extract<15:8>(v3704)
  t267 = (v4045 - v4052)
  t268 = (extract<31:0>(v4064) & extract<31:0>(v3992))
  t269 = extract<63:56>(v4067)
  t270 = extract<55:48>(v4067)
  t271 = extract<47:40>(v4067)
  t272 = extract<39:32>(v4067)
  t273 = extract<31:24>(v4066)
  t274 = extract<23:16>(v4066)
  t275 = extract<15:8>(v4066)
  t276 = extract<63:56>(v5604)
  t277 = extract<55:48>(v5604)
  t278 = extract<47:40>(v5604)
  t279 = extract<39:32>(v5604)
  t280 = extract<31:24>(v5604)
  t281 = extract<23:16>(v5604)
  t282 = extract<15:8>(v5604)
  t283 = extract<63:56>(v5885)
  t284 = extract<55:48>(v5885)
  t285 = extract<47:40>(v5885)
  t286 = extract<39:32>(v5885)
  t287 = extract<31:24>(v5885)
  t288 = extract<23:16>(v5885)
  t289 = extract<15:8>(v5885)
  t290 = extract<63:56>(v6303)
  t291 = extract<55:48>(v6303)
  t292 = extract<47:40>(v6303)
  t293 = extract<39:32>(v6303)
  t294 = extract<31:24>(v6303)
  t295 = extract<23:16>(v6303)
  t296 = extract<15:8>(v6303)
  t297 = extract<63:56>(v5714)
  t298 = extract<55:48>(v5714)
  t299 = extract<47:40>(v5714)
  t300 = extract<39:32>(v5714)
  t301 = extract<31:24>(v5714)
  t302 = extract<23:16>(v5714)
  t303 = extract<15:8>(v5714)
  t304 = extract<63:56>(v6327)
  t305 = extract<55:48>(v6327)
  t306 = extract<47:40>(v6327)
  t307 = extract<39:32>(v6327)
  t308 = extract<31:24>(v6327)
  t309 = extract<23:16>(v6327)
  t310 = extract<15:8>(v6327)
  t311 = extract<63:56>(v6112)
  t312 = extract<55:48>(v6112)
  t313 = extract<47:40>(v6112)
  t314 = extract<39:32>(v6112)
  t315 = extract<31:24>(v6112)
  t316 = extract<23:16>(v6112)
  t317 = extract<15:8>(v6112)
  t318 = extract<63:56>(v6194)
  t319 = extract<55:48>(v6194)
  t320 = extract<47:40>(v6194)
  t321 = extract<39:32>(v6194)
  t322 = extract<31:24>(v6194)
  t323 = extract<23:16>(v6194)
  t324 = extract<15:8>(v6194)
  t325 = extract<63:56>(v6252)
  t326 = extract<55:48>(v6252)
  t327 = extract<47:40>(v6252)
  t328 = extract<39:32>(v6252)
  t329 = extract<31:24>(v6252)
  t330 = extract<23:16>(v6252)
  t331 = extract<15:8>(v6252)
  t332 = extract<63:56>(v6743)
  t333 = extract<55:48>(v6743)
  t334 = extract<47:40>(v6743)
  t335 = extract<39:32>(v6743)
  t336 = extract<31:24>(v6743)
  t337 = extract<23:16>(v6743)
  t338 = extract<15:8>(v6743)
  t339 = extract<63:56>(v6701)
  t340 = extract<55:48>(v6701)
  t341 = extract<47:40>(v6701)
  t342 = extract<39:32>(v6701)
  t343 = extract<31:24>(v6701)
  t344 = extract<23:16>(v6701)
  t345 = extract<15:8>(v6701)
  t346 = extract<63:56>(v6735)
  t347 = extract<55:48>(v6735)
  t348 = extract<47:40>(v6735)
  t349 = extract<39:32>(v6735)
  t350 = extract<31:24>(v6735)
  t351 = extract<23:16>(v6735)
  t352 = extract<15:8>(v6735)
  t353 = (v6729 & v6878)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801a502e: mov rax, qword ptr [r12]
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

    // 0x18123cbf0: mov rax, rcx
    rax = v2826;

    // 0x18123cbfa: sub rax, r9
    rax = t3;

    // 0x18123cc3a: mov rsi, rcx
    rsi = v2826;

    // 0x18123cc40: mov rdi, rsi
    rdi = v3239;

    // 0x18123cc5a: add rax, r9
    rax = v3271;

    // 0x18123ccd9: imul rdi, rax
    rdi = v3391;

    // 0x18123ccfd: imul r10, rbx
    r10 = v3430;

    // 0x18123cd32: add rdi, r11
    rdi = v3496;

    // 0x18123cd42: mov r10, r13
    r10 = v2992;

    // 0x18123cd66: add r10, r11
    r10 = v3547;

    // 0x18123cd94: imul rdi, rax
    rdi = v3599;

    // 0x18123cda2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2994;

    // 0x18123cda6: sub rcx, rdi
    rcx = t4;

    // 0x18123cda9: mov rsi, rdx
    rsi = v2934;

    // 0x18123cdc4: sub rcx, r8
    rcx = t5;

    // 0x18123cdd1: add rsi, rcx
    rsi = t6;

    // 0x18123cdd8: add r8, rdi
    r8 = t7;

    // 0x18123cddb: add r8, rsi
    r8 = v3696;

    // 0x18123cdef: mov r8, qword ptr [rbp - 0x18]
    r8 = v2940;

    // 0x18123cdf3: mov rdi, r8
    rdi = v3725;

    // 0x18123cdf6: xor rdi, rdx
    rdi = t8;

    // 0x18123cdf9: imul rdi, rdx
    rdi = t9;

    // 0x18123cdfd: mov rcx, rdi
    rcx = v3736;

    // 0x18123ce00: shr rcx, 0x3c
    rcx = t10;

    // 0x18123ce04: mov rsi, rdi
    rsi = v3736;

    // 0x18123ce07: shr rsi, 0x20
    rsi = t11;

    // 0x18123ce0b: shr rsi, cl
    rsi = t12;

    // 0x18123ce18: mov r10, r8
    r10 = v3725;

    // 0x18123ce1b: xor r10, r9
    r10 = t13;

    // 0x18123ce1e: imul r10, r9
    r10 = t14;

    // 0x18123ce22: mov rcx, r10
    rcx = v3776;

    // 0x18123ce25: shr rcx, 0x3c
    rcx = t15;

    // 0x18123ce29: mov r11, r10
    r11 = v3776;

    // 0x18123ce2c: shr r11, 0x20
    r11 = t16;

    // 0x18123ce30: shr r11, cl
    r11 = t17;

    // 0x18123ce33: xor rsi, rdi
    rsi = t18;

    // 0x18123ce36: imul rsi, rdx
    rsi = t19;

    // 0x18123ce3a: xor r11, r10
    r11 = t20;

    // 0x18123ce3d: imul r11, r9
    r11 = t21;

    // 0x18123ce41: xor r11, rsi
    r11 = t22;

    // 0x18123ce4e: add r15, r11
    r15 = t23;

    // 0x18123ce5b: mov r9, r8
    r9 = v3725;

    // 0x18123ce5e: xor r9, rdi
    r9 = t24;

    // 0x18123ce61: imul r9, rdi
    r9 = t25;

    // 0x18123ce65: mov rcx, r9
    rcx = v3855;

    // 0x18123ce68: shr rcx, 0x3c
    rcx = t26;

    // 0x18123ce6c: mov r10, r9
    r10 = v3855;

    // 0x18123ce6f: shr r10, 0x20
    r10 = t27;

    // 0x18123ce73: shr r10, cl
    r10 = t28;

    // 0x18123ce76: xor r10, r9
    r10 = t29;

    // 0x18123ce79: imul r10, rdi
    r10 = t30;

    // 0x18123ce7d: xor r10, rsi
    r10 = t31;

    // 0x18123ce8a: xor r9, r10
    r9 = t32;

    // 0x18123ce97: mov r10, r8
    r10 = v3725;

    // 0x18123ce9a: xor r10, rdi
    r10 = t33;

    // 0x18123ce9d: imul r10, rdi
    r10 = t34;

    // 0x18123cea1: mov rcx, r10
    rcx = v3922;

    // 0x18123cea4: shr rcx, 0x3c
    rcx = t35;

    // 0x18123cea8: mov r11, r10
    r11 = v3922;

    // 0x18123ceab: shr r11, 0x20
    r11 = t36;

    // 0x18123ceaf: shr r11, cl
    r11 = t37;

    // 0x18123ceb2: xor r11, r10
    r11 = t38;

    // 0x18123ceb5: imul r11, rdi
    r11 = t39;

    // 0x18123ceb9: xor r11, rsi
    r11 = t40;

    // 0x18123cec6: xor rcx, r11
    rcx = t41;

    // 0x18123cecb: or rcx, r9
    rcx = t42;

    // 0x18123cece: sete dil
    rdi = t43;

    // 0x18123cedc: mov r10, r8
    r10 = v3725;

    // 0x18123cedf: xor r10, r9
    r10 = t44;

    // 0x18123cee2: imul r10, r9
    r10 = t45;

    // 0x18123cee6: mov rcx, r10
    rcx = v4005;

    // 0x18123cee9: shr rcx, 0x3c
    rcx = t46;

    // 0x18123ceed: mov r11, r10
    r11 = v4005;

    // 0x18123cef0: shr r11, 0x20
    r11 = t47;

    // 0x18123cef4: shr r11, cl
    r11 = t48;

    // 0x18123cef7: xor r11, r10
    r11 = t49;

    // 0x18123cefa: imul r11, r9
    r11 = t50;

    // 0x18123cefe: xor r11, rsi
    r11 = t51;

    // 0x18123cf13: sete cl
    rcx = t52;

    // 0x18123cf16: and ecx, edi
    rcx = t53;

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
    r15 = t54;

    // 0x18123cfde: mov r13, r14
    r13 = v2824;

    // 0x18123cffd: sub rdi, r15
    rdi = t55;

    // 0x18123d000: imul rdi, rcx
    rdi = v4339;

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
    rdi = t56;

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

    // 0x18123d189: imul r15, rax
    r15 = v4811;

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
    rax = t61;

    // 0x18123d235: mov r9, r8
    r9 = v4566;

    // 0x18123d238: xor r9, rsi
    r9 = v5050;

    // 0x18123d23f: mov rcx, r9
    rcx = v5061;

    // 0x18123d246: mov rbx, r9
    rbx = v5061;

    // 0x18123d25a: add r10, rax
    r10 = t62;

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

    // 0x18123d2ea: lea rsi, [r15 + r10]
    rsi = v4832;

    // 0x18123d2ee: add rsi, r14
    rsi = t63;

    // 0x18123d2fb: sub r9, rsi
    r9 = t64;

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
    rax = v3198;

    // 0x18123d38f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3704;

    // 0x18123d3a3: mov rdi, rdx
    rdi = v5454;

    // 0x18123d3b0: xor r8, rdx
    r8 = v5463;

    // 0x18123d3b7: mov rcx, r8
    rcx = v5472;

    // 0x18123d3be: mov r13, r8
    r13 = v5472;

    // 0x18123d3d2: sub r13, r14
    r13 = t65;

    // 0x18123d3d5: sub r13, r15
    r13 = t66;

    // 0x18123d3d8: sub r13, r10
    r13 = v5527;

    // 0x18123d3db: sub r13, r9
    r13 = v5535;

    // 0x18123d3e8: add rcx, r13
    rcx = t67;

    // 0x18123d3eb: add rsi, qword ptr [rbp - 0x68]
    rsi = t68;

    // 0x18123d3ef: add rsi, r9
    rsi = v5561;

    // 0x18123d3fc: add rdx, rsi
    rdx = t69;

    // 0x18123d3ff: mov r15, rdi
    r15 = v5461;

    // 0x18123d40a: add rdx, rcx
    rdx = v5579;

    // 0x18123d411: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2979;

    // 0x18123d418: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2940;

    // 0x18123d41c: sub rcx, rdx
    rcx = t70;

    // 0x18123d41f: mov r13, qword ptr [rbp - 0x50]
    r13 = v4500;

    // 0x18123d423: or r13, qword ptr [rbp - 0x58]
    r13 = v4319;

    // 0x18123d427: imul rcx, r13
    rcx = v5627;

    // 0x18123d42b: add rcx, rdx
    rcx = t71;

    // 0x18123d42e: mov r11, qword ptr [rbp - 0x40]
    r11 = v4985;

    // 0x18123d432: or r11, qword ptr [rbp - 0x48]
    r11 = v4819;

    // 0x18123d436: sub rax, rcx
    rax = t72;

    // 0x18123d439: imul rax, r11
    rax = v5665;

    // 0x18123d43d: mov r10, qword ptr [rbp - 0x60]
    r10 = v2966;

    // 0x18123d441: sub r10, rcx
    r10 = t73;

    // 0x18123d444: add rcx, rax
    rcx = t74;

    // 0x18123d447: sub r10, rax
    r10 = t75;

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
    rsi = t76;

    // 0x18123d47b: mov r9, rax
    r9 = v5735;

    // 0x18123d49d: mov rdi, r9
    rdi = v5752;

    // 0x18123d4bb: or rbx, r11
    rbx = v5658;

    // 0x18123d4be: mov rcx, rsi
    rcx = v5744;

    // 0x18123d4c1: imul rcx, rbx
    rcx = v5837;

    // 0x18123d4c5: mov rax, r14
    rax = v5806;

    // 0x18123d4c8: sub rax, rcx
    rax = t77;

    // 0x18123d4d9: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2953;

    // 0x18123d4e6: add rcx, r9
    rcx = t78;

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

    // 0x18123d51a: imul rax, r13
    rax = v5937;

    // 0x18123d51e: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3298;

    // 0x18123d525: sub rsi, r12
    rsi = v5949;

    // 0x18123d528: add r12, rax
    r12 = v5945;

    // 0x18123d53b: imul rsi, r11
    rsi = v5967;

    // 0x18123d53f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2820;

    // 0x18123d546: sub rcx, r8
    rcx = t79;

    // 0x18123d566: add rsi, r12
    rsi = v6006;

    // 0x18123d569: sub rcx, rdx
    rcx = t80;

    // 0x18123d576: add r12, rcx
    r12 = t81;

    // 0x18123d57c: imul r12, rbx
    r12 = v6062;

    // 0x18123d580: sub rax, r12
    rax = t82;

    // 0x18123d58d: add rcx, rax
    rcx = t83;

    // 0x18123d590: add r12, rdi
    r12 = t84;

    // 0x18123d597: add r12, rcx
    r12 = v6100;

    // 0x18123d59a: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2805;

    // 0x18123d5a1: mov rax, qword ptr [rbp - 0x60]
    rax = v2966;

    // 0x18123d5a5: sub rcx, rax
    rcx = t85;

    // 0x18123d5a8: imul r13, rcx
    r13 = v6124;

    // 0x18123d5ac: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5431;

    // 0x18123d5b3: sub rdx, r13
    rdx = t86;

    // 0x18123d5b6: imul rdx, r11
    rdx = v6146;

    // 0x18123d5ba: add rax, r13
    rax = t87;

    // 0x18123d5bd: sub rcx, r13
    rcx = t88;

    // 0x18123d5c0: add rax, rdx
    rax = t89;

    // 0x18123d5c3: sub rcx, rdx
    rcx = t90;

    // 0x18123d5ca: add rcx, rax
    rcx = v6174;

    // 0x18123d5cd: mov rax, qword ptr [rbp - 0x110]
    rax = v3024;

    // 0x18123d5d4: add rax, qword ptr [rbp - 0x120]
    rax = t91;

    // 0x18123d5db: sub rax, qword ptr [rbp - 0x18]
    rax = t92;

    // 0x18123d5df: imul rax, rbx
    rax = v6212;

    // 0x18123d5e3: sub r14, rax
    r14 = t93;

    // 0x18123d5e6: add rax, r9
    rax = t94;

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

    // 0x18123d661: setne cl
    rcx = t95;

    // 0x18123d664: or cl, dl
    rcx = t95;

    // 0x18123d666: and cl, bl
    rcx = t96;

    // 0x18123d66b: or rcx, r15
    rcx = v5703;

    // 0x18123d672: add rcx, qword ptr [rbp - 0x118]
    rcx = v3198;

    // 0x18123d6a6: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4067;

    // 0x18123d6ad: imul rax, rcx
    rax = t97;

    // 0x18123d6bb: imul rdx, rcx
    rdx = t98;

    // 0x18123d6c9: add rcx, rdx
    rcx = t99;

    // 0x18123d6cc: imul rcx, qword ptr [rbp - 0x58]
    rcx = v6479;

    // 0x18123d6d1: sub rdx, rcx
    rdx = t100;

    // 0x18123d6de: add rsi, rdx
    rsi = t101;

    // 0x18123d6e6: sub rdx, rsi
    rdx = v6491;

    // 0x18123d6f3: add rdi, rdx
    rdi = t102;

    // 0x18123d6f6: imul rdi, qword ptr [rbp - 0x48]
    rdi = v6523;

    // 0x18123d6fb: sub rdx, rdi
    rdx = t103;

    // 0x18123d708: add r8, rdx
    r8 = t104;

    // 0x18123d710: sub rdx, r8
    rdx = v6535;

    // 0x18123d71d: add r9, rdx
    r9 = t105;

    // 0x18123d725: sub rdx, r9
    rdx = v6557;

    // 0x18123d732: add r10, rdx
    r10 = t106;

    // 0x18123d73a: add rax, qword ptr [rbp - 0x100]
    rax = t107;

    // 0x18123d741: add rax, rcx
    rax = t108;

    // 0x18123d744: add rax, rsi
    rax = v6609;

    // 0x18123d747: add rax, rdi
    rax = t109;

    // 0x18123d74a: add rax, r8
    rax = v6625;

    // 0x18123d74d: add rax, r9
    rax = v6633;

    // 0x18123d750: add rax, r10
    rax = v6641;

    // 0x18123d75d: add rcx, rax
    rcx = t110;

    // 0x18123d760: add rcx, r14
    rcx = t111;

    // 0x18123d76a: pop rbp
    rbp = v2057;

    // 0x1803917fe: mov rsp, r12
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
    rsi = t112;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6823;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t113;

    // 0x18014a193: mov rcx, rsi
    rcx = v6823;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t114;

    // 0x18014a19a: shr rdx, cl
    rdx = t115;

    // 0x18014a19d: xor rdx, rsi
    rdx = t116;

    // 0x18014a1a0: imul rdx, r11
    rdx = t117;

    // 0x18014a1a4: xor rdx, rax
    rdx = t118;

    // 0x18014a1b1: imul rax, rdx
    rax = t119;

    // 0x18014a1bf: xor rcx, rax
    rcx = t120;

    // 0x18014a1d1: imul rdx, rax
    rdx = t121;

    // 0x18014a1df: xor rsi, rdx
    rsi = t122;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6878;

    // 0x18014a1ea: mov rax, r11
    rax = v6908;

    // 0x18014a1ed: mul r10
    rax = t123;
    rdx = t124;

    // 0x18014a1f0: div r8
    rax = t125;
    rdx = t126;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t127;
    *(uint8_t*)0x7fff001fee4e = t128;
    *(uint8_t*)0x7fff001fee4d = t129;
    *(uint8_t*)0x7fff001fee4c = t130;
    *(uint8_t*)0x7fff001fee4b = t131;
    *(uint8_t*)0x7fff001fee4a = t132;
    *(uint8_t*)0x7fff001fee49 = t133;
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
    *(uint8_t*)0x7fff001fee7f = t134;
    *(uint8_t*)0x7fff001fee7e = t135;
    *(uint8_t*)0x7fff001fee7d = t136;
    *(uint8_t*)0x7fff001fee7c = t137;
    *(uint8_t*)0x7fff001fee7b = t138;
    *(uint8_t*)0x7fff001fee7a = t139;
    *(uint8_t*)0x7fff001fee79 = t140;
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
    *(uint8_t*)0x7fff001fee27 = t141;
    *(uint8_t*)0x7fff001fee26 = t142;
    *(uint8_t*)0x7fff001fee25 = t143;
    *(uint8_t*)0x7fff001fee24 = t144;
    *(uint8_t*)0x7fff001fee23 = t145;
    *(uint8_t*)0x7fff001fee22 = t146;
    *(uint8_t*)0x7fff001fee21 = t147;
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
    *(uint8_t*)0x7fff001feebf = t148;
    *(uint8_t*)0x7fff001feebe = t149;
    *(uint8_t*)0x7fff001feebd = t150;
    *(uint8_t*)0x7fff001feebc = t151;
    *(uint8_t*)0x7fff001feebb = t152;
    *(uint8_t*)0x7fff001feeba = t153;
    *(uint8_t*)0x7fff001feeb9 = t154;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t155;
    *(uint8_t*)0x7fff001feec6 = t156;
    *(uint8_t*)0x7fff001feec5 = t157;
    *(uint8_t*)0x7fff001feec4 = t158;
    *(uint8_t*)0x7fff001feec3 = t159;
    *(uint8_t*)0x7fff001feec2 = t160;
    *(uint8_t*)0x7fff001feec1 = t161;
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
    *(uint8_t*)0x7fff001feee7 = t162;
    *(uint8_t*)0x7fff001feee6 = t163;
    *(uint8_t*)0x7fff001feee5 = t164;
    *(uint8_t*)0x7fff001feee4 = t165;
    *(uint8_t*)0x7fff001feee3 = t166;
    *(uint8_t*)0x7fff001feee2 = t167;
    *(uint8_t*)0x7fff001feee1 = t168;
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
    *(uint8_t*)0x7fff001feeff = t169;
    *(uint8_t*)0x7fff001feefe = t170;
    *(uint8_t*)0x7fff001feefd = t171;
    *(uint8_t*)0x7fff001feefc = t172;
    *(uint8_t*)0x7fff001feefb = t173;
    *(uint8_t*)0x7fff001feefa = t174;
    *(uint8_t*)0x7fff001feef9 = t175;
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
    *(uint8_t*)0x7fff001fef0f = t176;
    *(uint8_t*)0x7fff001fef0e = t177;
    *(uint8_t*)0x7fff001fef0d = t178;
    *(uint8_t*)0x7fff001fef0c = t179;
    *(uint8_t*)0x7fff001fef0b = t180;
    *(uint8_t*)0x7fff001fef0a = t181;
    *(uint8_t*)0x7fff001fef09 = t182;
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
    *(uint8_t*)0x7fff001fef37 = t183;
    *(uint8_t*)0x7fff001fef36 = t184;
    *(uint8_t*)0x7fff001fef35 = t185;
    *(uint8_t*)0x7fff001fef34 = t186;
    *(uint8_t*)0x7fff001fef33 = t187;
    *(uint8_t*)0x7fff001fef32 = t188;
    *(uint8_t*)0x7fff001fef31 = t189;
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
    *(uint8_t*)0x7fff001fef67 = t190;
    *(uint8_t*)0x7fff001fef66 = t191;
    *(uint8_t*)0x7fff001fef65 = t192;
    *(uint8_t*)0x7fff001fef64 = t193;
    *(uint8_t*)0x7fff001fef63 = t194;
    *(uint8_t*)0x7fff001fef62 = t195;
    *(uint8_t*)0x7fff001fef61 = t196;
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
    *(uint8_t*)0x7fff001fef7f = t197;
    *(uint8_t*)0x7fff001fef7e = t198;
    *(uint8_t*)0x7fff001fef7d = t199;
    *(uint8_t*)0x7fff001fef7c = t200;
    *(uint8_t*)0x7fff001fef7b = t201;
    *(uint8_t*)0x7fff001fef7a = t202;
    *(uint8_t*)0x7fff001fef79 = t203;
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
    *(uint8_t*)0x7fff001fefbf = t204;
    *(uint8_t*)0x7fff001fefbe = t205;
    *(uint8_t*)0x7fff001fefbd = t206;
    *(uint8_t*)0x7fff001fefbc = t207;
    *(uint8_t*)0x7fff001fefbb = t208;
    *(uint8_t*)0x7fff001fefba = t209;
    *(uint8_t*)0x7fff001fefb9 = t210;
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

    // 0x18039072f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801a503f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801a5050: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18123ca94: push rbp
    *(uint8_t*)0x7fff001fee37 = t204;
    *(uint8_t*)0x7fff001fee36 = t205;
    *(uint8_t*)0x7fff001fee35 = t206;
    *(uint8_t*)0x7fff001fee34 = t207;
    *(uint8_t*)0x7fff001fee33 = t208;
    *(uint8_t*)0x7fff001fee32 = t209;
    *(uint8_t*)0x7fff001fee31 = t210;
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
    *(uint8_t*)0x7fff001fed0f = t211;
    *(uint8_t*)0x7fff001fed0e = t212;
    *(uint8_t*)0x7fff001fed0d = t213;
    *(uint8_t*)0x7fff001fed0c = t214;
    *(uint8_t*)0x7fff001fed0b = t215;
    *(uint8_t*)0x7fff001fed0a = t216;
    *(uint8_t*)0x7fff001fed09 = t217;
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x18123cadd: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t218;
    *(uint8_t*)0x7fff001fed16 = t219;
    *(uint8_t*)0x7fff001fed15 = t220;
    *(uint8_t*)0x7fff001fed14 = t221;
    *(uint8_t*)0x7fff001fed13 = t222;
    *(uint8_t*)0x7fff001fed12 = t223;
    *(uint8_t*)0x7fff001fed11 = t224;
    *(uint64_t*)0x7fff001fed10 = v2822;

    // 0x18123caf0: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xc9750f54fb738424;

    // 0x18123cb03: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x1bfda14ac95e9c0e;

    // 0x18123cb09: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2885;

    // 0x18123cb17: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x1bfda14ac95e9c0d;

    // 0x18123cb1d: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18123cb26: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2866;

    // 0x18123cb39: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t225;
    *(uint8_t*)0x7fff001fee1e = t226;
    *(uint8_t*)0x7fff001fee1d = t227;
    *(uint8_t*)0x7fff001fee1c = t228;
    *(uint8_t*)0x7fff001fee1b = t229;
    *(uint8_t*)0x7fff001fee1a = t230;
    *(uint8_t*)0x7fff001fee19 = t231;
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
    *(uint8_t*)0x7fff001fed57 = t232;
    *(uint8_t*)0x7fff001fed56 = t233;
    *(uint8_t*)0x7fff001fed55 = t234;
    *(uint8_t*)0x7fff001fed54 = t235;
    *(uint8_t*)0x7fff001fed53 = t236;
    *(uint8_t*)0x7fff001fed52 = t237;
    *(uint8_t*)0x7fff001fed51 = t238;
    *(uint64_t*)0x7fff001fed50 = v2979;

    // 0x18123cb77: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t239;
    *(uint8_t*)0x7fff001fee16 = t240;
    *(uint8_t*)0x7fff001fee15 = t241;
    *(uint8_t*)0x7fff001fee14 = t242;
    *(uint8_t*)0x7fff001fee13 = t243;
    *(uint8_t*)0x7fff001fee12 = t244;
    *(uint8_t*)0x7fff001fee11 = t245;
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
    *(uint8_t*)0x7fff001fedff = t246;
    *(uint8_t*)0x7fff001fedfe = t247;
    *(uint8_t*)0x7fff001fedfd = t248;
    *(uint8_t*)0x7fff001fedfc = t249;
    *(uint8_t*)0x7fff001fedfb = t250;
    *(uint8_t*)0x7fff001fedfa = t251;
    *(uint8_t*)0x7fff001fedf9 = t252;
    *(uint64_t*)0x7fff001fedf8 = v3043;

    // 0x18123cbb7: cmp rdi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18123cbec: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xc;
    *(uint64_t*)0x18 = v3118;

    // 0x18123cbf3: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t253;
    *(uint8_t*)0x7fff001fed46 = t254;
    *(uint8_t*)0x7fff001fed45 = t255;
    *(uint8_t*)0x7fff001fed44 = t256;
    *(uint8_t*)0x7fff001fed43 = t257;
    *(uint8_t*)0x7fff001fed42 = t258;
    *(uint8_t*)0x7fff001fed41 = t259;
    *(uint64_t*)0x7fff001fed40 = v2820;

    // 0x18123cc0e: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xea;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xa5;
    *(uint8_t*)0x7fff001fed2c = 0x32;
    *(uint8_t*)0x7fff001fed2b = 0x2a;
    *(uint8_t*)0x7fff001fed2a = 0x24;
    *(uint8_t*)0x7fff001fed29 = 0xa9;
    *(uint64_t*)0x7fff001fed28 = v3178;

    // 0x18123cc22: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x74;
    *(uint8_t*)0x7fff001fed1e = 0xf3;
    *(uint8_t*)0x7fff001fed1d = 0x1a;
    *(uint8_t*)0x7fff001fed1c = 0xde;
    *(uint8_t*)0x7fff001fed1b = 0x9f;
    *(uint8_t*)0x7fff001fed1a = 0x6d;
    *(uint8_t*)0x7fff001fed19 = 0x73;
    *(uint64_t*)0x7fff001fed18 = v3198;

    // 0x18123cc29: mov qword ptr [rax + r9], rsi
    *(uint8_t*)0x7 = 0x74;
    *(uint8_t*)0x6 = 0xf3;
    *(uint8_t*)0x5 = 0x1a;
    *(uint8_t*)0x4 = 0xde;
    *(uint8_t*)0x3 = 0x9f;
    *(uint8_t*)0x2 = 0x6d;
    *(uint8_t*)0x1 = 0x73;
    *(uint64_t*)0x0 = v3198;

    // 0x18123cc77: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x50;
    *(uint8_t*)0x7fff001fed4a = 0x91;
    *(uint8_t*)0x7fff001fed49 = 0x7;
    *(uint64_t*)0x7fff001fed48 = v3298;

    // 0x18123cc88: mov qword ptr [rdi + rax], r9
    *(uint8_t*)0x18033102f = 0x0;
    *(uint8_t*)0x18033102e = 0x0;
    *(uint8_t*)0x18033102d = 0x0;
    *(uint8_t*)0x18033102c = 0x0;
    *(uint8_t*)0x18033102b = 0x50;
    *(uint8_t*)0x18033102a = 0x91;
    *(uint8_t*)0x180331029 = 0x7;
    *(uint64_t*)0x180331028 = v3298;

    // 0x18123cca3: cmp r14, rax
    *(bytes<0>*)<sym> = 0x72683fb0c7152a59;

    // 0x18123cca6: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18123ccb6: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x72683fb0c7152a5a;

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
    *(uint8_t*)0x180331037 = 0x0;
    *(uint8_t*)0x180331036 = 0x0;
    *(uint8_t*)0x180331035 = 0x0;
    *(uint8_t*)0x180331034 = 0x0;
    *(uint8_t*)0x180331033 = 0x2d;
    *(uint8_t*)0x180331032 = 0xff;
    *(uint8_t*)0x180331031 = 0x63;
    *(uint64_t*)0x180331030 = v3559;

    // 0x18123cd9e: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3619;

    // 0x18123cdb0: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3650;

    // 0x18123cdde: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t260;
    *(uint8_t*)0x7fff001feda6 = t261;
    *(uint8_t*)0x7fff001feda5 = t262;
    *(uint8_t*)0x7fff001feda4 = t263;
    *(uint8_t*)0x7fff001feda3 = t264;
    *(uint8_t*)0x7fff001feda2 = t265;
    *(uint8_t*)0x7fff001feda1 = t266;
    *(uint64_t*)0x7fff001feda0 = v3704;

    // 0x18123cf0b: cmp r11, rcx
    *(bytes<0>*)<sym> = t267;

    // 0x18123cf16: and ecx, edi
    *(bytes<0>*)<sym> = t268;

    // 0x18123cf1b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t269;
    *(uint8_t*)0x7fff001fed5e = t270;
    *(uint8_t*)0x7fff001fed5d = t271;
    *(uint8_t*)0x7fff001fed5c = t272;
    *(uint8_t*)0x7fff001fed5b = t273;
    *(uint8_t*)0x7fff001fed5a = t274;
    *(uint8_t*)0x7fff001fed59 = t275;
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
    *(uint8_t*)0x7fff001fee2f = 0x64;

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
    *(uint8_t*)0x7fff001fedbf = 0xbb;
    *(uint8_t*)0x7fff001fedbe = 0xc5;
    *(uint8_t*)0x7fff001fedbd = 0xec;
    *(uint8_t*)0x7fff001fedbc = 0x49;
    *(uint8_t*)0x7fff001fedbb = 0x4a;
    *(uint8_t*)0x7fff001fedba = 0xde;
    *(uint8_t*)0x7fff001fedb9 = 0xe8;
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
    *(uint8_t*)0x7fff001fee07 = 0x74;
    *(uint8_t*)0x7fff001fee06 = 0xf3;
    *(uint8_t*)0x7fff001fee05 = 0x1a;
    *(uint8_t*)0x7fff001fee04 = 0xde;
    *(uint8_t*)0x7fff001fee03 = 0x9f;
    *(uint8_t*)0x7fff001fee02 = 0x6d;
    *(uint8_t*)0x7fff001fee01 = 0x73;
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
    *(uint8_t*)0x7fff001fee0f = t276;
    *(uint8_t*)0x7fff001fee0e = t277;
    *(uint8_t*)0x7fff001fee0d = t278;
    *(uint8_t*)0x7fff001fee0c = t279;
    *(uint8_t*)0x7fff001fee0b = t280;
    *(uint8_t*)0x7fff001fee0a = t281;
    *(uint8_t*)0x7fff001fee09 = t282;
    *(uint64_t*)0x7fff001fee08 = v5604;

    // 0x18123d4a0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x78;
    *(uint8_t*)0x7fff001fee1e = 0xf5;
    *(uint8_t*)0x7fff001fee1d = 0x42;
    *(uint8_t*)0x7fff001fee1c = 0x9e;
    *(uint8_t*)0x7fff001fee1b = 0x15;
    *(uint8_t*)0x7fff001fee1a = 0xff;
    *(uint8_t*)0x7fff001fee19 = 0x26;
    *(uint64_t*)0x7fff001fee18 = v5752;

    // 0x18123d4ec: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t283;
    *(uint8_t*)0x7fff001fedfe = t284;
    *(uint8_t*)0x7fff001fedfd = t285;
    *(uint8_t*)0x7fff001fedfc = t286;
    *(uint8_t*)0x7fff001fedfb = t287;
    *(uint8_t*)0x7fff001fedfa = t288;
    *(uint8_t*)0x7fff001fedf9 = t289;
    *(uint64_t*)0x7fff001fedf8 = v5885;

    // 0x18123d633: mov qword ptr [r8], r14
    *(uint8_t*)0x7fff001fee47 = t290;
    *(uint8_t*)0x7fff001fee46 = t291;
    *(uint8_t*)0x7fff001fee45 = t292;
    *(uint8_t*)0x7fff001fee44 = t293;
    *(uint8_t*)0x7fff001fee43 = t294;
    *(uint8_t*)0x7fff001fee42 = t295;
    *(uint8_t*)0x7fff001fee41 = t296;
    *(uint64_t*)0x7fff001fee40 = v6303;

    // 0x18123d636: mov qword ptr [r8 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t297;
    *(uint8_t*)0x7fff001fee7e = t298;
    *(uint8_t*)0x7fff001fee7d = t299;
    *(uint8_t*)0x7fff001fee7c = t300;
    *(uint8_t*)0x7fff001fee7b = t301;
    *(uint8_t*)0x7fff001fee7a = t302;
    *(uint8_t*)0x7fff001fee79 = t303;
    *(uint64_t*)0x7fff001fee78 = v5714;

    // 0x18123d63e: mov qword ptr [r8 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t304;
    *(uint8_t*)0x7fff001feebe = t305;
    *(uint8_t*)0x7fff001feebd = t306;
    *(uint8_t*)0x7fff001feebc = t307;
    *(uint8_t*)0x7fff001feebb = t308;
    *(uint8_t*)0x7fff001feeba = t309;
    *(uint8_t*)0x7fff001feeb9 = t310;
    *(uint64_t*)0x7fff001feeb8 = v6327;

    // 0x18123d642: mov qword ptr [r8 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x50;
    *(uint8_t*)0x7fff001feec2 = 0x91;
    *(uint8_t*)0x7fff001feec1 = 0x7;
    *(uint64_t*)0x7fff001feec0 = v6044;

    // 0x18123d649: mov qword ptr [r8 + 0xa0], r12
    *(uint8_t*)0x7fff001feee7 = t311;
    *(uint8_t*)0x7fff001feee6 = t312;
    *(uint8_t*)0x7fff001feee5 = t313;
    *(uint8_t*)0x7fff001feee4 = t314;
    *(uint8_t*)0x7fff001feee3 = t315;
    *(uint8_t*)0x7fff001feee2 = t316;
    *(uint8_t*)0x7fff001feee1 = t317;
    *(uint64_t*)0x7fff001feee0 = v6112;

    // 0x18123d650: mov qword ptr [r8 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t318;
    *(uint8_t*)0x7fff001fef0e = t319;
    *(uint8_t*)0x7fff001fef0d = t320;
    *(uint8_t*)0x7fff001fef0c = t321;
    *(uint8_t*)0x7fff001fef0b = t322;
    *(uint8_t*)0x7fff001fef0a = t323;
    *(uint8_t*)0x7fff001fef09 = t324;
    *(uint64_t*)0x7fff001fef08 = v6194;

    // 0x18123d657: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t325;
    *(uint8_t*)0x7fff001fef36 = t326;
    *(uint8_t*)0x7fff001fef35 = t327;
    *(uint8_t*)0x7fff001fef34 = t328;
    *(uint8_t*)0x7fff001fef33 = t329;
    *(uint8_t*)0x7fff001fef32 = t330;
    *(uint8_t*)0x7fff001fef31 = t331;
    *(uint64_t*)0x7fff001fef30 = v6252;

    // 0x18123d679: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x74;
    *(uint8_t*)0x7fff001fefb6 = 0xf3;
    *(uint8_t*)0x7fff001fefb5 = 0x1a;
    *(uint8_t*)0x7fff001fefb4 = 0xde;
    *(uint8_t*)0x7fff001fefb3 = 0x9f;
    *(uint8_t*)0x7fff001fefb2 = 0x6d;
    *(uint8_t*)0x7fff001fefb1 = 0x73;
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

    // 0x180391801: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x180391806;

    // 0x18039180e: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x180391813;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t332;
    *(uint8_t*)0x7fff001feff6 = t333;
    *(uint8_t*)0x7fff001feff5 = t334;
    *(uint8_t*)0x7fff001feff4 = t335;
    *(uint8_t*)0x7fff001feff3 = t336;
    *(uint8_t*)0x7fff001feff2 = t337;
    *(uint8_t*)0x7fff001feff1 = t338;
    *(uint64_t*)0x7fff001feff0 = v6743;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t339;
    *(uint8_t*)0x7fff001fefee = t340;
    *(uint8_t*)0x7fff001fefed = t341;
    *(uint8_t*)0x7fff001fefec = t342;
    *(uint8_t*)0x7fff001fefeb = t343;
    *(uint8_t*)0x7fff001fefea = t344;
    *(uint8_t*)0x7fff001fefe9 = t345;
    *(uint64_t*)0x7fff001fefe8 = v6701;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t346;
    *(uint8_t*)0x7fff001fefe6 = t347;
    *(uint8_t*)0x7fff001fefe5 = t348;
    *(uint8_t*)0x7fff001fefe4 = t349;
    *(uint8_t*)0x7fff001fefe3 = t350;
    *(uint8_t*)0x7fff001fefe2 = t351;
    *(uint8_t*)0x7fff001fefe1 = t352;
    *(uint64_t*)0x7fff001fefe0 = v6735;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6729;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t353;
```
