# Devirtualized pseudocode — chain driver_1403c7414

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c7414` |
| seed | `0x95aefd54b950a505` |
| insns_emulated | `3458` |
| expected_insns | `1044` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe5d3f63a8fb51e66` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 990 |
| raw mem_writes | 5865 |
| stmts after lifting | 2235 |
| constant-only writes before fold | 1325 |
| constant-only writes after fold  | 1325 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 716 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0xe5d3f63a8fb50c06
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe5d3f63a8fb51e68
```

## CSE common sub-expressions

```
    t1 = (v2843 * v2792)
    t2 = zext<?>(v2862)
    t3 = zext<?>(v2865)
    t4 = zext<?>(v2873)
    t5 = (v2881 & v2845)
    t6 = (v2874 + (v2883 * 0x8))
    t7 = (v2892 >> 0x23)
    t8 = zext<?>(v2901)
    t9 = zext<?>(v2904)
   t10 = (v2845 >> 0x26)
   t11 = zext<?>(v2919)
   t12 = zext<?>(v2927)
   t13 = zext<?>(v2930)
   t14 = zext<?>(v2938)
   t15 = concat(0x0, (((~(v2955) & ~(v2959)) == 1) ? 0x1 : 0x0))
   t16 = zext<?>(v2963)
   t17 = (v2972 << 0x26)
   t18 = (v2974 | v2890)
   t19 = (v2988 & v2981)
   t20 = (v2997 & v2999)
   t21 = zext<?>(v3028)
   t22 = (0x8 + v2981)
   t23 = concat(0x0, (((~(v3053) & ~(v3057)) == 1) ? 0x1 : 0x0))
   t24 = (v3085 & v2999)
   t25 = zext<?>(v3104)
   t26 = (v3105 << 0x27)
   t27 = (v3089 - v3120)
   t28 = (v3122 + v3113)
   t29 = -(v4674)
   t30 = (v4712 + v4467)
   t31 = (v4967 & v4954)
   t32 = (v4992 >> 0x1c)
   t33 = (v4994 & v4954)
   t34 = (v5008 >> 0x38)
   t35 = (v5010 * v4958)
   t36 = (v5023 * v4969)
   t37 = (v5021 * v5001)
   t38 = (v5001 * v4985)
   t39 = (v4985 * v4969)
   t40 = (v5041 << 0x1c)
   t41 = (v5050 << 0x1c)
   t42 = (v5052 + v5025)
   t43 = (v5059 + v5043)
   t44 = (v5090 * v4969)
   t45 = (v5067 & v5101)
   t46 = (v5101 & v5069)
   t47 = (v5069 + v5117)
   t48 = (v5127 >> 0x28)
   t49 = (v5029 >> 0x1c)
   t50 = (v5037 >> 0x1c)
   t51 = concat(0x0, (((~(v5170) & ~(v5174)) == 1) ? 0x1 : 0x0))
   t52 = (v5017 + v5033)
   t53 = (v5178 + v5147)
   t54 = (v5097 + v5154)
   t55 = (v5194 + v5186)
   t56 = ((v5202 + v5176) + zext<?>(v5212))
   t57 = (v5237 & v5119)
   t58 = zext<?>(v5246)
   t59 = zext<?>(v5249)
   t60 = zext<?>(v5265)
   t61 = zext<?>(v5274)
   t62 = (v5275 << 0x28)
   t63 = (v5283 | v5239)
   t64 = (v4815 - v5290)
   t65 = -(v6425)
   t66 = (v6745 * v6747)
   t67 = (v6749 - v6738)
   t68 = (v6753 + v6761)
   t69 = (v6783 * v6747)
   t70 = (v6789 * v6747)
   t71 = (v6785 - v6775)
   t72 = (v6795 + v6761)
   t73 = (v6791 - v6775)
   t74 = (v6827 + v6761)
   t75 = (v7135 * v7145)
   t76 = (v7228 * v7208)
   t77 = -(v7302)
   t78 = (v7285 - v7302)
   t79 = (v7388 << 0x38)
   t80 = (v7390 + v5110)
   t81 = (v7416 - v7397)
   t82 = extract<63:56>(v2048)
   t83 = extract<55:48>(v2048)
   t84 = extract<47:40>(v2048)
   t85 = extract<39:32>(v2048)
   t86 = extract<31:24>(v2048)
   t87 = extract<23:16>(v2048)
   t88 = extract<15:8>(v2048)
   t89 = extract<63:56>(v2050)
   t90 = extract<55:48>(v2050)
   t91 = extract<47:40>(v2050)
   t92 = extract<39:32>(v2050)
   t93 = extract<31:24>(v2050)
   t94 = extract<23:16>(v2050)
   t95 = extract<15:8>(v2050)
   t96 = extract<63:56>(v2054)
   t97 = extract<55:48>(v2054)
   t98 = extract<47:40>(v2054)
   t99 = extract<39:32>(v2054)
  t100 = extract<31:24>(v2054)
  t101 = extract<23:16>(v2054)
  t102 = extract<15:8>(v2054)
  t103 = extract<63:56>(v2058)
  t104 = extract<55:48>(v2058)
  t105 = extract<47:40>(v2058)
  t106 = extract<39:32>(v2058)
  t107 = extract<31:24>(v2058)
  t108 = extract<23:16>(v2058)
  t109 = extract<15:8>(v2058)
  t110 = extract<63:56>(v2056)
  t111 = extract<55:48>(v2056)
  t112 = extract<47:40>(v2056)
  t113 = extract<39:32>(v2056)
  t114 = extract<31:24>(v2056)
  t115 = extract<23:16>(v2056)
  t116 = extract<15:8>(v2056)
  t117 = extract<63:56>(v2051)
  t118 = extract<55:48>(v2051)
  t119 = extract<47:40>(v2051)
  t120 = extract<39:32>(v2051)
  t121 = extract<31:24>(v2051)
  t122 = extract<23:16>(v2051)
  t123 = extract<15:8>(v2051)
  t124 = extract<63:56>(v2053)
  t125 = extract<55:48>(v2053)
  t126 = extract<47:40>(v2053)
  t127 = extract<39:32>(v2053)
  t128 = extract<31:24>(v2053)
  t129 = extract<23:16>(v2053)
  t130 = extract<15:8>(v2053)
  t131 = extract<63:56>(v2055)
  t132 = extract<55:48>(v2055)
  t133 = extract<47:40>(v2055)
  t134 = extract<39:32>(v2055)
  t135 = extract<31:24>(v2055)
  t136 = extract<23:16>(v2055)
  t137 = extract<15:8>(v2055)
  t138 = extract<63:56>(v2057)
  t139 = extract<55:48>(v2057)
  t140 = extract<47:40>(v2057)
  t141 = extract<39:32>(v2057)
  t142 = extract<31:24>(v2057)
  t143 = extract<23:16>(v2057)
  t144 = extract<15:8>(v2057)
  t145 = extract<63:56>(v2403)
  t146 = extract<55:48>(v2403)
  t147 = extract<47:40>(v2403)
  t148 = extract<39:32>(v2403)
  t149 = extract<31:24>(v2403)
  t150 = extract<23:16>(v2403)
  t151 = extract<15:8>(v2403)
  t152 = extract<63:56>(v2059)
  t153 = extract<55:48>(v2059)
  t154 = extract<47:40>(v2059)
  t155 = extract<39:32>(v2059)
  t156 = extract<31:24>(v2059)
  t157 = extract<23:16>(v2059)
  t158 = extract<15:8>(v2059)
  t159 = extract<63:56>(v2049)
  t160 = extract<55:48>(v2049)
  t161 = extract<47:40>(v2049)
  t162 = extract<39:32>(v2049)
  t163 = extract<31:24>(v2049)
  t164 = extract<23:16>(v2049)
  t165 = extract<15:8>(v2049)
  t166 = extract<63:56>(v2792)
  t167 = extract<55:48>(v2792)
  t168 = extract<47:40>(v2792)
  t169 = extract<39:32>(v2792)
  t170 = extract<31:24>(v2792)
  t171 = extract<23:16>(v2792)
  t172 = extract<15:8>(v2792)
  t173 = extract<63:56>(v2845)
  t174 = extract<55:48>(v2845)
  t175 = extract<47:40>(v2845)
  t176 = extract<39:32>(v2845)
  t177 = extract<31:24>(v2845)
  t178 = extract<23:16>(v2845)
  t179 = extract<15:8>(v2845)
  t180 = extract<31:0>(v2845)
  t181 = (v2862 & 0x7ffff)
  t182 = (v2865 << 0x3)
  t183 = extract<31:0>(v2894)
  t184 = (v2901 & 0x7)
  t185 = (extract<31:0>(v2912) & 0x7ffff)
  t186 = extract<31:0>((v2905 + (v2920 * 0x8)))
  t187 = (extract<31:0>(v2894) & 0x1fc00000)
  t188 = (v2930 | v2927)
  t189 = (v2874 - v2890)
  t190 = (extract<31:0>(v2961) + v2938)
  t191 = (v2963 >> 0x1)
  t192 = (v2990 - v3001)
  t193 = extract<63:56>(v3072)
  t194 = extract<55:48>(v3072)
  t195 = extract<47:40>(v3072)
  t196 = extract<39:32>(v3072)
  t197 = extract<31:24>(v3072)
  t198 = extract<23:16>(v3072)
  t199 = extract<15:8>(v3072)
  t200 = (v3089 - 0x8)
  t201 = ((extract<31:0>(v3087) + v3028) + zext<?>(v3098))
  t202 = extract<63:56>(v3138)
  t203 = extract<55:48>(v3138)
  t204 = extract<47:40>(v3138)
  t205 = extract<39:32>(v3138)
  t206 = extract<31:24>(v3138)
  t207 = extract<23:16>(v3138)
  t208 = extract<15:8>(v3138)
  t209 = extract<63:56>(v3168)
  t210 = extract<55:48>(v3168)
  t211 = extract<47:40>(v3168)
  t212 = extract<39:32>(v3168)
  t213 = extract<31:24>(v3168)
  t214 = extract<23:16>(v3168)
  t215 = extract<15:8>(v3168)
  t216 = extract<63:56>(v3207)
  t217 = extract<55:48>(v3207)
  t218 = extract<47:40>(v3207)
  t219 = extract<39:32>(v3207)
  t220 = extract<31:24>(v3207)
  t221 = extract<23:16>(v3207)
  t222 = extract<15:8>(v3207)
  t223 = extract<63:56>(v4467)
  t224 = extract<55:48>(v4467)
  t225 = extract<47:40>(v4467)
  t226 = extract<39:32>(v4467)
  t227 = extract<31:24>(v4467)
  t228 = extract<23:16>(v4467)
  t229 = extract<15:8>(v4467)
  t230 = extract<63:56>(v4722)
  t231 = extract<55:48>(v4722)
  t232 = extract<47:40>(v4722)
  t233 = extract<39:32>(v4722)
  t234 = extract<31:24>(v4722)
  t235 = extract<23:16>(v4722)
  t236 = extract<15:8>(v4722)
  t237 = extract<63:56>(v5110)
  t238 = extract<55:48>(v5110)
  t239 = extract<47:40>(v5110)
  t240 = extract<39:32>(v5110)
  t241 = extract<31:24>(v5110)
  t242 = extract<23:16>(v5110)
  t243 = extract<15:8>(v5110)
  t244 = (v5025 - v5103)
  t245 = (v5110 - v5103)
  t246 = extract<63:56>(v5218)
  t247 = extract<55:48>(v5218)
  t248 = extract<47:40>(v5218)
  t249 = extract<39:32>(v5218)
  t250 = extract<31:24>(v5218)
  t251 = extract<23:16>(v5218)
  t252 = extract<15:8>(v5218)
  t253 = extract<31:0>(v5218)
  t254 = (v5246 << 0x10)
  t255 = (v5239 - v5117)
  t256 = ((extract<31:0>(v5140) + v5249) + zext<?>(v5259))
  t257 = (v5265 + 0xffe5d3f6)
  t258 = extract<63:56>(v5290)
  t259 = extract<55:48>(v5290)
  t260 = extract<47:40>(v5290)
  t261 = extract<39:32>(v5290)
  t262 = extract<31:24>(v5290)
  t263 = extract<23:16>(v5290)
  t264 = extract<15:8>(v5290)
  t265 = extract<63:56>(v5560)
  t266 = extract<55:48>(v5560)
  t267 = extract<47:40>(v5560)
  t268 = extract<39:32>(v5560)
  t269 = extract<31:24>(v5560)
  t270 = extract<23:16>(v5560)
  t271 = extract<15:8>(v5560)
  t272 = extract<63:56>(v6461)
  t273 = extract<55:48>(v6461)
  t274 = extract<47:40>(v6461)
  t275 = extract<39:32>(v6461)
  t276 = extract<31:24>(v6461)
  t277 = extract<23:16>(v6461)
  t278 = extract<15:8>(v6461)
  t279 = extract<63:56>(v6486)
  t280 = extract<55:48>(v6486)
  t281 = extract<47:40>(v6486)
  t282 = extract<39:32>(v6486)
  t283 = extract<31:24>(v6486)
  t284 = extract<23:16>(v6486)
  t285 = extract<15:8>(v6486)
  t286 = extract<63:56>(v6507)
  t287 = extract<55:48>(v6507)
  t288 = extract<47:40>(v6507)
  t289 = extract<39:32>(v6507)
  t290 = extract<31:24>(v6507)
  t291 = extract<23:16>(v6507)
  t292 = extract<15:8>(v6507)
  t293 = extract<63:56>(v7187)
  t294 = extract<55:48>(v7187)
  t295 = extract<47:40>(v7187)
  t296 = extract<39:32>(v7187)
  t297 = extract<31:24>(v7187)
  t298 = extract<23:16>(v7187)
  t299 = extract<15:8>(v7187)
  t300 = extract<63:56>(v7369)
  t301 = extract<55:48>(v7369)
  t302 = extract<47:40>(v7369)
  t303 = extract<39:32>(v7369)
  t304 = extract<31:24>(v7369)
  t305 = extract<23:16>(v7369)
  t306 = extract<15:8>(v7369)
  t307 = extract<63:56>(v7430)
  t308 = extract<55:48>(v7430)
  t309 = extract<47:40>(v7430)
  t310 = extract<39:32>(v7430)
  t311 = extract<31:24>(v7430)
  t312 = extract<23:16>(v7430)
  t313 = extract<15:8>(v7430)
  t314 = extract<63:56>(v7543)
  t315 = extract<55:48>(v7543)
  t316 = extract<47:40>(v7543)
  t317 = extract<39:32>(v7543)
  t318 = extract<31:24>(v7543)
  t319 = extract<23:16>(v7543)
  t320 = extract<15:8>(v7543)
  t321 = extract<63:56>(v7758)
  t322 = extract<55:48>(v7758)
  t323 = extract<47:40>(v7758)
  t324 = extract<39:32>(v7758)
  t325 = extract<31:24>(v7758)
  t326 = extract<23:16>(v7758)
  t327 = extract<15:8>(v7758)
  t328 = extract<7:0>(v8121)
  t329 = (0x2 * extract<7:0>(v8121))
  t330 = (0x3 * extract<7:0>(v8121))
  t331 = (0x4 * extract<7:0>(v8121))
  t332 = (0x5 * extract<7:0>(v8121))
  t333 = (0x6 * extract<7:0>(v8121))
  t334 = (0x7 * extract<7:0>(v8121))
  t335 = (0x8 * extract<7:0>(v8121))
  t336 = (0x9 * extract<7:0>(v8121))
  t337 = (0xa * extract<7:0>(v8121))
  t338 = (0xb * extract<7:0>(v8121))
  t339 = (0xc * extract<7:0>(v8121))
  t340 = (0xd * extract<7:0>(v8121))
  t341 = (0xe * extract<7:0>(v8121))
  t342 = (0xf * extract<7:0>(v8121))
  t343 = (0x10 * extract<7:0>(v8121))
  t344 = (0x11 * extract<7:0>(v8121))
  t345 = (0x12 * extract<7:0>(v8121))
  t346 = (0x13 * extract<7:0>(v8121))
  t347 = (0x14 * extract<7:0>(v8121))
  t348 = (0x15 * extract<7:0>(v8121))
  t349 = (0x16 * extract<7:0>(v8121))
  t350 = (0x17 * extract<7:0>(v8121))
  t351 = (0x18 * extract<7:0>(v8121))
  t352 = (0x19 * extract<7:0>(v8121))
  t353 = (0x1a * extract<7:0>(v8121))
  t354 = (0x1b * extract<7:0>(v8121))
  t355 = (0x1c * extract<7:0>(v8121))
  t356 = (0x1d * extract<7:0>(v8121))
  t357 = (0x1e * extract<7:0>(v8121))
  t358 = (0x1f * extract<7:0>(v8121))
  t359 = (0x20 * extract<7:0>(v8121))
  t360 = (0x21 * extract<7:0>(v8121))
  t361 = (0x22 * extract<7:0>(v8121))
  t362 = (0x23 * extract<7:0>(v8121))
  t363 = (0x24 * extract<7:0>(v8121))
  t364 = (0x25 * extract<7:0>(v8121))
  t365 = (0x26 * extract<7:0>(v8121))
  t366 = (0x27 * extract<7:0>(v8121))
  t367 = (0x28 * extract<7:0>(v8121))
  t368 = (0x29 * extract<7:0>(v8121))
  t369 = (0x2a * extract<7:0>(v8121))
  t370 = (0x2b * extract<7:0>(v8121))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428f7c37: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140aecd86: mov rbp, rsp
    rbp = v2770;

    // 0x140aecd90: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x140aecd9c: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140aecda4: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140aecdc2: mov r10, rcx
    r10 = v2837;

    // 0x140aecdd3: imul r9, rdi
    r9 = t1;

    // 0x140aecde0: mov esi, r9d
    rsi = t2;

    // 0x140aecde3: and esi, eax
    rsi = t3;

    // 0x140aecde5: shl esi, 3
    rsi = t4;

    // 0x140aecdf2: and rcx, r9
    rcx = t5;

    // 0x140aecdf5: lea rcx, [rsi + rcx*8]
    rcx = t6;

    // 0x140aecdf9: mov rdi, r9
    rdi = v2845;

    // 0x140aecdfc: shr rdi, 0x23
    rdi = t7;

    // 0x140aece00: mov r8d, edi
    r8 = t8;

    // 0x140aece03: and r8d, 7
    r8 = t9;

    // 0x140aece07: shr r9, 0x26
    r9 = t10;

    // 0x140aece0b: and r9d, eax
    r9 = t11;

    // 0x140aece0e: lea eax, [r8 + r9*8]
    rax = t12;

    // 0x140aece12: and edi, 0x1fc00000
    rdi = t13;

    // 0x140aece18: or edi, eax
    rdi = t14;

    // 0x140aece1f: seta al
    rax = t15;

    // 0x140aece22: add eax, edi
    rax = t16;

    // 0x140aece24: mov rsi, rax
    rsi = v2964;

    // 0x140aece27: shl rsi, 0x26
    rsi = t17;

    // 0x140aece2b: or rsi, rcx
    rsi = t18;

    // 0x140aece38: and rcx, rsi
    rcx = t19;

    // 0x140aece3b: lea r8, [rsi + rdx]
    r8 = v2981;

    // 0x140aece49: and r8, r15
    r8 = t20;

    // 0x140aece4c: mov r9, rdx
    r9 = v2805;

    // 0x140aece57: shr eax, 1
    rax = t21;

    // 0x140aece59: add eax, r9d
    rax = t21;

    // 0x140aece62: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140aece6d: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140aece76: lea rcx, [rdx + rsi + 8]
    rcx = t22;

    // 0x140aece7b: seta r9b
    r9 = t23;

    // 0x140aece7f: and rcx, r15
    rcx = t24;

    // 0x140aece86: adc r9d, eax
    r9 = t25;

    // 0x140aece89: shl r9, 0x27
    r9 = t26;

    // 0x140aece94: sub rcx, r14
    rcx = t27;

    // 0x140aece97: add rcx, r9
    rcx = t28;

    // 0x140aece9a: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140aeceaa: mov rdi, r10
    rdi = v2839;

    // 0x140aeceb1: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140aecec0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140aececc: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140aecedb: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140aeceee: mov rcx, rax
    rcx = v3220;

    // 0x140aecefe: mov rsi, rax
    rsi = v3220;

    // 0x140aecf19: mov r10, rax
    r10 = v3220;

    // 0x140aecf1c: mov rdx, rax
    rdx = v3220;

    // 0x140aecf1f: xor r10, r9
    r10 = v3272;

    // 0x140aecf26: mov rcx, r10
    rcx = v3285;

    // 0x140aecf2d: mov rax, r10
    rax = v3285;

    // 0x140aecf37: or rsi, r8
    rsi = v3233;

    // 0x140aecf4b: mov r9, rdx
    r9 = v3276;

    // 0x140aecf4e: xor r9, r8
    r9 = v3332;

    // 0x140aecf55: mov rcx, r9
    rcx = v3343;

    // 0x140aecf5c: mov r11, r9
    r11 = v3343;

    // 0x140aecf70: mov rbx, rax
    rbx = v3328;

    // 0x140aecf8a: mov rax, rdx
    rax = v3276;

    // 0x140aecf91: mov r9, rdx
    r9 = v3276;

    // 0x140aecf94: xor r9, r8
    r9 = v3401;

    // 0x140aecf9b: mov rcx, r9
    rcx = v3425;

    // 0x140aecfa2: mov r11, r9
    r11 = v3425;

    // 0x140aecfb6: mov rdx, rbx
    rdx = v3390;

    // 0x140aecfd1: mov r9, r8
    r9 = v3494;

    // 0x140aecfd4: mov r13, r8
    r13 = v3494;

    // 0x140aecfda: mov r8, r14
    r8 = v3120;

    // 0x140aecfe2: or rcx, r10
    rcx = v3394;

    // 0x140aecff2: mov r11, rax
    r11 = v3403;

    // 0x140aecff5: xor r11, r10
    r11 = v3534;

    // 0x140aecffc: mov rcx, r11
    rcx = v3545;

    // 0x140aed003: mov r14, r11
    r14 = v3545;

    // 0x140aed02e: imul r9, rax
    r9 = v3500;

    // 0x140aed032: mov rdx, rax
    rdx = v3606;

    // 0x140aed044: mov r10, rax
    r10 = v3642;

    // 0x140aed064: mov rbx, rax
    rbx = v3642;

    // 0x140aed067: xor rbx, r11
    rbx = v3678;

    // 0x140aed06e: mov rcx, rbx
    rcx = v3689;

    // 0x140aed075: mov r9, rbx
    r9 = v3689;

    // 0x140aed083: or r10, rsi
    r10 = v3655;

    // 0x140aed097: mov rbx, rax
    rbx = v3642;

    // 0x140aed09a: mov rsi, rax
    rsi = v3642;

    // 0x140aed09d: xor rbx, r11
    rbx = v3743;

    // 0x140aed0a4: mov rcx, rbx
    rcx = v3756;

    // 0x140aed0ab: mov rax, rbx
    rax = v3756;

    // 0x140aed0c9: mov rbx, rsi
    rbx = v3747;

    // 0x140aed0d0: xor rbx, r11
    rbx = v3803;

    // 0x140aed0d7: mov rcx, rbx
    rcx = v3825;

    // 0x140aed0de: mov r14, rbx
    r14 = v3825;

    // 0x140aed0e5: shr r14, cl
    r14 = v3840;

    // 0x140aed110: mov rdi, r13
    rdi = v3498;

    // 0x140aed113: mov r11, r13
    r11 = v3498;

    // 0x140aed11c: mov r13, r8
    r13 = v3508;

    // 0x140aed121: or r9, rcx
    r9 = v3856;

    // 0x140aed131: mov r14, rsi
    r14 = v3747;

    // 0x140aed134: xor r14, r9
    r14 = v3939;

    // 0x140aed13b: mov rcx, r14
    rcx = v3950;

    // 0x140aed142: mov r15, r14
    r15 = v3950;

    // 0x140aed177: imul r11, r9
    r11 = v3905;

    // 0x140aed188: mov r8, qword ptr [rbp - 0x10]
    r8 = v2807;

    // 0x140aed18f: mov r10, rdi
    r10 = v3901;

    // 0x140aed196: mov rcx, r10
    rcx = v4061;

    // 0x140aed1b2: mov rdi, r13
    rdi = v3921;

    // 0x140aed1c6: mov r12, rsi
    r12 = v4093;

    // 0x140aed1c9: xor r12, r15
    r12 = v4097;

    // 0x140aed1d0: mov rcx, r12
    rcx = v4119;

    // 0x140aed1d7: mov r11, r12
    r11 = v4119;

    // 0x140aed1eb: mov rdx, rsi
    rdx = v4093;

    // 0x140aed1ee: xor rdx, r13
    rdx = v4148;

    // 0x140aed1f5: mov rcx, rdx
    rcx = v4159;

    // 0x140aed1fc: mov rax, rdx
    rax = v4159;

    // 0x140aed22e: mov r15, rsi
    r15 = v4093;

    // 0x140aed231: xor r15, rax
    r15 = v4226;

    // 0x140aed238: mov rcx, r15
    rcx = v4237;

    // 0x140aed23f: mov r12, r15
    r12 = v4237;

    // 0x140aed267: or rax, rdx
    rax = v4219;

    // 0x140aed278: mov rdx, rsi
    rdx = v4093;

    // 0x140aed27b: xor rdx, rax
    rdx = v4320;

    // 0x140aed282: mov rcx, rdx
    rcx = v4331;

    // 0x140aed289: mov r12, rdx
    r12 = v4331;

    // 0x140aed2b5: mov rdx, rax
    rdx = v4392;

    // 0x140aed2bc: mov rax, qword ptr [rbp - 0x30]
    rax = v3181;

    // 0x140aed2c0: mov r15, rdi
    r15 = v4095;

    // 0x140aed2d9: imul r14, r9
    r14 = v4081;

    // 0x140aed2e0: mov r11, qword ptr [rbp - 8]
    r11 = v2839;

    // 0x140aed2e8: mov rax, qword ptr [rbp - 0x18]
    rax = v2845;

    // 0x140aed2f0: mov rax, rsi
    rax = v4093;

    // 0x140aed30a: mov rcx, rsi
    rcx = v4093;

    // 0x140aed321: or rax, rdx
    rax = v4493;

    // 0x140aed32b: mov rdx, r13
    rdx = v4552;

    // 0x140aed334: imul rdx, r9
    rdx = v4556;

    // 0x140aed340: lea rbx, [rsi + rax]
    rbx = v4584;

    // 0x140aed358: mov r12, r8
    r12 = v4050;

    // 0x140aed35b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2805;

    // 0x140aed388: mov r13, r8
    r13 = v4614;

    // 0x140aed392: mov rax, qword ptr [rbp - 0xa0]
    rax = v2792;

    // 0x140aed39d: mov rsi, r13
    rsi = v4676;

    // 0x140aed3bc: mov rsi, r13
    rsi = v4695;

    // 0x140aed3bf: sub rsi, rax
    rsi = t29;

    // 0x140aed3c9: add rsi, qword ptr [rdx + rax]
    rsi = t30;

    // 0x140aed3d8: or rcx, rbx
    rcx = v4588;

    // 0x140aed3e5: sub r14, r15
    r14 = v4631;

    // 0x140aed3eb: imul rax, r9
    rax = v4757;

    // 0x140aed3f2: add r15, rdi
    r15 = v4621;

    // 0x140aed3f9: add r15, r14
    r15 = v4793;

    // 0x140aed417: mov rdx, r10
    rdx = v4061;

    // 0x140aed447: imul rdi, r9
    rdi = v4865;

    // 0x140aed452: sub rdx, rcx
    rdx = v4881;

    // 0x140aed469: add rsi, rcx
    rsi = v4915;

    // 0x140aed470: add rsi, r8
    rsi = v4923;

    // 0x140aed47c: mov r8, r13
    r8 = v4815;

    // 0x140aed482: mov r10, qword ptr [rbp - 0x98]
    r10 = v3168;

    // 0x140aed489: mov rdx, r10
    rdx = v4965;

    // 0x140aed48c: and rdx, rdi
    rdx = t31;

    // 0x140aed48f: mov r9, r13
    r9 = v4815;

    // 0x140aed499: mov rcx, r10
    rcx = v4965;

    // 0x140aed49c: shr rcx, 0x1c
    rcx = t32;

    // 0x140aed4a0: and rcx, rdi
    rcx = t33;

    // 0x140aed4a3: mov rdi, r10
    rdi = v4965;

    // 0x140aed4a6: shr rdi, 0x38
    rdi = t34;

    // 0x140aed4aa: imul rdi, r8
    rdi = t35;

    // 0x140aed4ae: mov r10, r8
    r10 = v4958;

    // 0x140aed4b1: mov r14, r8
    r14 = v4958;

    // 0x140aed4b4: imul r14, rdx
    r14 = t36;

    // 0x140aed4b8: imul r10, rcx
    r10 = t37;

    // 0x140aed4bc: imul rcx, r9
    rcx = t38;

    // 0x140aed4c0: imul r9, rdx
    r9 = t39;

    // 0x140aed4c4: mov r15, r9
    r15 = v5037;

    // 0x140aed4c7: shl r15, 0x1c
    r15 = t40;

    // 0x140aed4cb: mov r8, r10
    r8 = v5029;

    // 0x140aed4ce: shl r8, 0x1c
    r8 = t41;

    // 0x140aed4d2: add r8, r14
    r8 = t42;

    // 0x140aed4d5: mov rbx, r8
    rbx = v5059;

    // 0x140aed4d8: add r8, r15
    r8 = t43;

    // 0x140aed4db: mov r12, r13
    r12 = v4815;

    // 0x140aed4e9: imul r12, rdx
    r12 = t44;

    // 0x140aed4f7: and rbx, rax
    rbx = t45;

    // 0x140aed4fa: and rax, r8
    rax = t46;

    // 0x140aed507: add r8, rdx
    r8 = t47;

    // 0x140aed50a: mov rsi, rax
    rsi = v5110;

    // 0x140aed514: shr rsi, 0x28
    rsi = t48;

    // 0x140aed518: shr r10, 0x1c
    r10 = t49;

    // 0x140aed51c: shr r9, 0x1c
    r9 = t50;

    // 0x140aed526: seta r15b
    r15 = t51;

    // 0x140aed52a: add rdi, rcx
    rdi = t52;

    // 0x140aed52d: add rdi, r10
    rdi = t53;

    // 0x140aed530: add r12, r9
    r12 = t54;

    // 0x140aed533: add r12, rdi
    r12 = t55;

    // 0x140aed539: adc r12, r15
    r12 = t56;

    // 0x140aed54d: and rcx, r8
    rcx = t57;

    // 0x140aed550: mov edi, r12d
    rdi = t58;

    // 0x140aed553: shl edi, 0x10
    rdi = t59;

    // 0x140aed559: adc esi, edi
    rsi = t60;

    // 0x140aed55b: add esi, 0xffe5d3f6
    rsi = t61;

    // 0x140aed561: shl rsi, 0x28
    rsi = t62;

    // 0x140aed565: or rsi, rcx
    rsi = t63;

    // 0x140aed572: mov r10, qword ptr [rbp - 0x70]
    r10 = v2805;

    // 0x140aed576: mov r8, r10
    r8 = v5299;

    // 0x140aed579: xor r8, rdx
    r8 = v5297;

    // 0x140aed580: mov rcx, r8
    rcx = v5310;

    // 0x140aed587: mov rdi, r8
    rdi = v5310;

    // 0x140aed59e: mov r9, r10
    r9 = v5299;

    // 0x140aed5a1: xor r9, r8
    r9 = v5346;

    // 0x140aed5a8: mov rcx, r9
    rcx = v5357;

    // 0x140aed5af: mov rax, r9
    rax = v5357;

    // 0x140aed5ce: mov r8, r10
    r8 = v5299;

    // 0x140aed5d1: xor r8, rdx
    r8 = v5401;

    // 0x140aed5d8: mov rcx, r8
    rcx = v5412;

    // 0x140aed5df: mov r9, r8
    r9 = v5412;

    // 0x140aed5e6: shr r9, cl
    r9 = v5427;

    // 0x140aed60a: mov r9, r10
    r9 = v5299;

    // 0x140aed60d: mov r14, r10
    r14 = v5299;

    // 0x140aed610: xor r9, rdx
    r9 = v5468;

    // 0x140aed617: mov rcx, r9
    rcx = v5481;

    // 0x140aed61e: mov r10, r9
    r10 = v5481;

    // 0x140aed646: sub r13, rsi
    r13 = t64;

    // 0x140aed64d: add r13, rsi
    r13 = v5290;

    // 0x140aed679: mov r10, r14
    r10 = v5472;

    // 0x140aed67c: xor r10, r8
    r10 = v5612;

    // 0x140aed683: mov rcx, r10
    rcx = v5623;

    // 0x140aed68a: mov r15, r10
    r15 = v5623;

    // 0x140aed6c7: sub r8, r9
    r8 = v5706;

    // 0x140aed6d2: add r8, r9
    r8 = v5702;

    // 0x140aed6df: mov r9, qword ptr [rbp - 0x78]
    r9 = v4093;

    // 0x140aed6e3: xor r9, rdi
    r9 = v5728;

    // 0x140aed6ea: mov rcx, r9
    rcx = v5739;

    // 0x140aed6f1: mov rax, r9
    rax = v5739;

    // 0x140aed70a: mov r15, r11
    r15 = v4461;

    // 0x140aed71d: sub r12, r8
    r12 = v5808;

    // 0x140aed735: mov rcx, rax
    rcx = v5779;

    // 0x140aed738: sub rcx, r8
    rcx = v5843;

    // 0x140aed73b: sub rcx, r12
    rcx = v5845;

    // 0x140aed755: mov r10, qword ptr [rbp - 0x68]
    r10 = v3747;

    // 0x140aed759: mov r9, r10
    r9 = v5873;

    // 0x140aed75c: xor r9, rdi
    r9 = v5871;

    // 0x140aed763: mov rcx, r9
    rcx = v5884;

    // 0x140aed76a: mov rax, r9
    rax = v5884;

    // 0x140aed783: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4392;

    // 0x140aed792: mov rcx, rax
    rcx = v5924;

    // 0x140aed795: sub rcx, r8
    rcx = v5966;

    // 0x140aed798: sub rcx, r12
    rcx = v5968;

    // 0x140aed79b: sub rcx, r14
    rcx = v5976;

    // 0x140aed7b5: mov r9, r10
    r9 = v5873;

    // 0x140aed7b8: mov rax, r10
    rax = v5873;

    // 0x140aed7bb: xor r9, rdi
    r9 = v6002;

    // 0x140aed7c2: mov rcx, r9
    rcx = v6015;

    // 0x140aed7c9: mov rsi, r9
    rsi = v6015;

    // 0x140aed7e0: mov rbx, rax
    rbx = v6006;

    // 0x140aed7e3: xor rbx, r10
    rbx = v6051;

    // 0x140aed7ea: mov rcx, rbx
    rcx = v6062;

    // 0x140aed7f1: mov r9, rbx
    r9 = v6062;

    // 0x140aed813: mov r10, rax
    r10 = v6006;

    // 0x140aed816: xor r10, rdi
    r10 = v6113;

    // 0x140aed81d: mov rcx, r10
    rcx = v6124;

    // 0x140aed824: mov rbx, r10
    rbx = v6124;

    // 0x140aed852: mov r9, qword ptr [rbp - 0x28]
    r9 = v4011;

    // 0x140aed871: mov r9, rax
    r9 = v6006;

    // 0x140aed874: mov rdx, rax
    rdx = v6006;

    // 0x140aed877: xor r9, rdi
    r9 = v6222;

    // 0x140aed87e: mov rcx, r9
    rcx = v6235;

    // 0x140aed885: mov r10, r9
    r10 = v6235;

    // 0x140aed899: mov rax, qword ptr [rbp - 0x38]
    rax = v4935;

    // 0x140aed8d5: mov rdi, rdx
    rdi = v6226;

    // 0x140aed8d8: mov r15, rdx
    r15 = v6226;

    // 0x140aed8db: xor rdi, r10
    rdi = v6327;

    // 0x140aed8e2: mov rcx, rdi
    rcx = v6340;

    // 0x140aed8e9: mov rax, rdi
    rax = v6340;

    // 0x140aed8fd: sub rax, r8
    rax = v6380;

    // 0x140aed900: sub rax, r12
    rax = v6387;

    // 0x140aed903: sub rax, r14
    rax = v6395;

    // 0x140aed906: sub rax, r11
    rax = v6403;

    // 0x140aed909: mov rbx, r11
    rbx = v6209;

    // 0x140aed90c: mov r10, qword ptr [rbp - 0x90]
    r10 = v4614;

    // 0x140aed913: mov rsi, r10
    rsi = v6421;

    // 0x140aed916: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3207;

    // 0x140aed93a: mov rsi, rdx
    rsi = v6444;

    // 0x140aed93d: sub rsi, rcx
    rsi = t65;

    // 0x140aed944: add r15, rsi
    r15 = v6461;

    // 0x140aed94b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3276;

    // 0x140aed94f: add rsi, rdx
    rsi = v6461;

    // 0x140aed963: xor rdx, rsi
    rdx = v6526;

    // 0x140aed96a: mov rcx, rdx
    rcx = v6535;

    // 0x140aed971: mov r13, rdx
    r13 = v6535;

    // 0x140aed988: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3606;

    // 0x140aed99a: mov r11, r9
    r11 = v6320;

    // 0x140aed9a1: mov rax, r13
    rax = v6594;

    // 0x140aed9a4: sub rax, r8
    rax = v6607;

    // 0x140aed9a7: sub rax, r12
    rax = v6609;

    // 0x140aed9aa: sub rax, r14
    rax = v6617;

    // 0x140aed9ad: sub rax, rbx
    rax = v6625;

    // 0x140aed9b0: sub rax, rcx
    rax = v6633;

    // 0x140aed9c0: add r8, qword ptr [rbp - 0x88]
    r8 = v3059;

    // 0x140aed9c7: add r8, r12
    r8 = v6659;

    // 0x140aed9ca: add r8, r14
    r8 = v6667;

    // 0x140aed9cd: add r8, rbx
    r8 = v6675;

    // 0x140aed9d0: add r8, rcx
    r8 = v6683;

    // 0x140aed9e4: mov r12, rdi
    r12 = v6576;

    // 0x140aed9e7: add rax, rdx
    rax = v6701;

    // 0x140aed9f8: mov r9, qword ptr [rbp - 0x10]
    r9 = v2807;

    // 0x140aeda09: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3072;

    // 0x140aeda0d: imul rdx, rcx
    rdx = t66;

    // 0x140aeda11: sub rdx, rax
    rdx = t67;

    // 0x140aeda1e: add rdx, r8
    rdx = t68;

    // 0x140aeda25: add rdx, rax
    rdx = v6738;

    // 0x140aeda32: imul rdi, rcx
    rdi = t69;

    // 0x140aeda40: imul rsi, rcx
    rsi = t70;

    // 0x140aeda44: sub rdi, rdx
    rdi = t71;

    // 0x140aeda47: add rdi, r8
    rdi = t72;

    // 0x140aeda4a: mov r9, rdi
    r9 = v6803;

    // 0x140aeda4d: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v5826;

    // 0x140aeda58: sub rsi, rdx
    rsi = t73;

    // 0x140aeda5b: sub rsi, r9
    rsi = v6819;

    // 0x140aeda5e: add rsi, r8
    rsi = t74;

    // 0x140aeda61: sub rdi, r9
    rdi = v6803;

    // 0x140aeda64: add r9, rdx
    r9 = v6775;

    // 0x140aeda67: mov r14, qword ptr [rbp - 0x18]
    r14 = v5684;

    // 0x140aeda6f: mov r15, r14
    r15 = v6859;

    // 0x140aeda80: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5944;

    // 0x140aeda84: or rcx, qword ptr [rbp - 0x28]
    rcx = v6191;

    // 0x140aeda8c: mov rdx, r12
    rdx = v6713;

    // 0x140aeda96: or rdx, r11
    rdx = v6601;

    // 0x140aeda99: or rdx, rcx
    rdx = v6882;

    // 0x140aedab4: add rax, r14
    rax = v6933;

    // 0x140aedabf: sub r14, rax
    r14 = v6876;

    // 0x140aedac2: add r8, r14
    r8 = v6927;

    // 0x140aedacd: sub r14, r8
    r14 = v6958;

    // 0x140aedade: add rax, r14
    rax = v7008;

    // 0x140aedaf0: sub rdi, rcx
    rdi = v6843;

    // 0x140aedaf3: sub rsi, rcx
    rsi = v6835;

    // 0x140aedaf6: add r9, rcx
    r9 = v6851;

    // 0x140aedafd: sub rsi, rdi
    rsi = v7045;

    // 0x140aedb00: add r9, rdi
    r9 = v7053;

    // 0x140aedb14: add rax, rsi
    rax = v7091;

    // 0x140aedb17: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x140aedb1e: mov rcx, qword ptr [rbp - 8]
    rcx = v6715;

    // 0x140aedb3d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2792;

    // 0x140aedb44: add rax, rcx
    rax = v7135;

    // 0x140aedb51: imul rcx, rsi
    rcx = t75;

    // 0x140aedb55: add rcx, qword ptr [rbp - 0x120]
    rcx = v7147;

    // 0x140aedb5c: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4722;

    // 0x140aedb63: mov r14, rbx
    r14 = v6813;

    // 0x140aedb6a: add rax, rsi
    rax = v7137;

    // 0x140aedb6d: sub rcx, rsi
    rcx = v7151;

    // 0x140aedb74: add rcx, rax
    rcx = v7167;

    // 0x140aedb7c: mov rax, r10
    rax = v6421;

    // 0x140aedb7f: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3138;

    // 0x140aedb98: add rcx, rdi
    rcx = v7208;

    // 0x140aedba5: imul rsi, rdi
    rsi = t76;

    // 0x140aedbb7: add rdi, rsi
    rdi = v7230;

    // 0x140aedbba: mov rax, qword ptr [rbp - 0x10]
    rax = v2807;

    // 0x140aedbc2: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4815;

    // 0x140aedbe4: mov r11, qword ptr [rbp - 0x58]
    r11 = v6859;

    // 0x140aedbe8: or r11, r10
    r11 = v6421;

    // 0x140aedbeb: mov r8, r10
    r8 = v6421;

    // 0x140aedbee: mov r9, qword ptr [rbp - 0x70]
    r9 = v2805;

    // 0x140aedbf2: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v5290;

    // 0x140aedbf9: sub r9, rbx
    r9 = t77;

    // 0x140aedc00: sub rsi, rbx
    rsi = t78;

    // 0x140aedc03: sub rsi, r11
    rsi = v7316;

    // 0x140aedc06: mov r10, r14
    r10 = v7161;

    // 0x140aedc0d: sub r9, r11
    r9 = v7304;

    // 0x140aedc10: sub r9, rsi
    r9 = v7338;

    // 0x140aedc17: or rdx, r14
    rdx = v7161;

    // 0x140aedc1e: add rdi, rcx
    rdi = v7220;

    // 0x140aedc26: mov r14, qword ptr [rbp - 0x100]
    r14 = v5218;

    // 0x140aedc2d: shl r14, 0x38
    r14 = t79;

    // 0x140aedc31: add r14, qword ptr [rbp - 0x108]
    r14 = t80;

    // 0x140aedc38: mov rax, rdx
    rax = v7358;

    // 0x140aedc3b: mov rdi, r8
    rdi = v7298;

    // 0x140aedc3e: or rax, r8
    rax = v7298;

    // 0x140aedc41: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3168;

    // 0x140aedc48: sub rcx, r14
    rcx = t81;

    // 0x140aedc4f: add rcx, r14
    rcx = v7397;

    // 0x140aedc5a: mov rax, qword ptr [rbp - 0x88]
    rax = v3059;

    // 0x140aedc61: mov r14, qword ptr [rbp - 0xf8]
    r14 = v5568;

    // 0x140aedc88: or rdi, rdx
    rdi = v7493;

    // 0x140aedc95: imul rdx, rdi
    rdx = v7502;

    // 0x140aedca6: imul rdi, qword ptr [rbp - 0x30]
    rdi = v3181;

    // 0x140aedcb3: lea rdx, [r11 + rbx]
    rdx = v7302;

    // 0x140aedcb7: add rdx, rsi
    rdx = v7533;

    // 0x140aedcba: add r9, rdx
    r9 = v7535;

    // 0x140aedcd7: add rbx, qword ptr [rbp - 0xa8]
    rbx = v3207;

    // 0x140aedcde: mov r11, qword ptr [rbp - 0x78]
    r11 = v6461;

    // 0x140aedce6: add r14, r8
    r14 = v7451;

    // 0x140aedcfa: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5779;

    // 0x140aedd01: sub rsi, rdx
    rsi = v7606;

    // 0x140aedd04: mov rdi, rsi
    rdi = v7614;

    // 0x140aedd14: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5944;

    // 0x140aedd1c: add rbx, r11
    rbx = v7568;

    // 0x140aedd1f: mov r9, qword ptr [rbp - 0x68]
    r9 = v6486;

    // 0x140aedd23: sub r9, r11
    r9 = v7648;

    // 0x140aedd2a: mov rax, qword ptr [rbp - 0xd0]
    rax = v6507;

    // 0x140aedd31: sub rax, r11
    rax = v7662;

    // 0x140aedd34: sub rax, rdi
    rax = v7664;

    // 0x140aedd37: mov r10, qword ptr [rbp - 0x28]
    r10 = v6191;

    // 0x140aedd43: add rbx, rcx
    rbx = v7640;

    // 0x140aedd46: sub r9, rcx
    r9 = v7650;

    // 0x140aedd49: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6444;

    // 0x140aedd4d: sub rcx, r11
    rcx = v7704;

    // 0x140aedd50: sub rcx, rdi
    rcx = v7706;

    // 0x140aedd53: sub rcx, rax
    rcx = v7714;

    // 0x140aedd56: mov r11, qword ptr [rbp - 0xc0]
    r11 = v6601;

    // 0x140aedd61: add rbx, r9
    rbx = v7688;

    // 0x140aedd64: sub rcx, r9
    rcx = v7722;

    // 0x140aedd67: mov rax, qword ptr [rbp - 0x80]
    rax = v6713;

    // 0x140aedd6f: add rcx, rbx
    rcx = v7736;

    // 0x140aedd7a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5924;

    // 0x140aedd81: sub rcx, rdx
    rcx = v7779;

    // 0x140aedd84: sub rcx, rsi
    rcx = v7787;

    // 0x140aedd87: mov rdi, rcx
    rdi = v7795;

    // 0x140aedd9e: sub r13, rdx
    r13 = v7819;

    // 0x140aedda1: sub r13, rsi
    r13 = v7827;

    // 0x140aedda4: sub r13, rcx
    r13 = v7835;

    // 0x140aeddb4: add r8, qword ptr [rbp - 0x10]
    r8 = v7453;

    // 0x140aeddb8: add r8, rdx
    r8 = v7861;

    // 0x140aeddbb: add r8, rsi
    r8 = v7869;

    // 0x140aeddbe: add r8, rcx
    r8 = v7877;

    // 0x140aeddd2: mov rdx, rax
    rdx = v7752;

    // 0x140aeddd5: add rcx, rdi
    rcx = v7895;

    // 0x140aeddf9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6989;

    // 0x140aeddfd: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7018;

    // 0x140aede04: sub rcx, rsi
    rcx = v7949;

    // 0x140aede11: add rax, rcx
    rax = v7961;

    // 0x140aede18: sub rcx, rax
    rcx = v7953;

    // 0x140aede25: add rcx, rdi
    rcx = v7983;

    // 0x140aede2c: add r15, qword ptr [rbp - 0xb0]
    r15 = v3194;

    // 0x140aede33: add r15, qword ptr [rbp - 0x60]
    r15 = v7997;

    // 0x140aede37: add r15, qword ptr [rbp - 0x50]
    r15 = v8005;

    // 0x140aede3b: add r15, rsi
    r15 = v8013;

    // 0x140aede3e: add r15, rax
    r15 = v8021;

    // 0x140aede41: add r15, rcx
    r15 = v8029;

    // 0x140aede5c: pop rbp
    rbp = v2057;

    // 0x140433796: mov rsp, r12
    rsp = v7103;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7095;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7187;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7369;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7430;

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
    rax = v7543;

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
    rdx = v7758;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404337a6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t82;
    *(uint8_t*)0x7fff001fee4e = t83;
    *(uint8_t*)0x7fff001fee4d = t84;
    *(uint8_t*)0x7fff001fee4c = t85;
    *(uint8_t*)0x7fff001fee4b = t86;
    *(uint8_t*)0x7fff001fee4a = t87;
    *(uint8_t*)0x7fff001fee49 = t88;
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
    *(uint8_t*)0x7fff001fee77 = t89;
    *(uint8_t*)0x7fff001fee76 = t90;
    *(uint8_t*)0x7fff001fee75 = t91;
    *(uint8_t*)0x7fff001fee74 = t92;
    *(uint8_t*)0x7fff001fee73 = t93;
    *(uint8_t*)0x7fff001fee72 = t94;
    *(uint8_t*)0x7fff001fee71 = t95;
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
    *(uint8_t*)0x7fff001fee97 = t96;
    *(uint8_t*)0x7fff001fee96 = t97;
    *(uint8_t*)0x7fff001fee95 = t98;
    *(uint8_t*)0x7fff001fee94 = t99;
    *(uint8_t*)0x7fff001fee93 = t100;
    *(uint8_t*)0x7fff001fee92 = t101;
    *(uint8_t*)0x7fff001fee91 = t102;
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
    *(uint8_t*)0x7fff001feecf = t103;
    *(uint8_t*)0x7fff001feece = t104;
    *(uint8_t*)0x7fff001feecd = t105;
    *(uint8_t*)0x7fff001feecc = t106;
    *(uint8_t*)0x7fff001feecb = t107;
    *(uint8_t*)0x7fff001feeca = t108;
    *(uint8_t*)0x7fff001feec9 = t109;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t110;
    *(uint8_t*)0x7fff001fee26 = t111;
    *(uint8_t*)0x7fff001fee25 = t112;
    *(uint8_t*)0x7fff001fee24 = t113;
    *(uint8_t*)0x7fff001fee23 = t114;
    *(uint8_t*)0x7fff001fee22 = t115;
    *(uint8_t*)0x7fff001fee21 = t116;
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
    *(uint8_t*)0x7fff001fef2f = t117;
    *(uint8_t*)0x7fff001fef2e = t118;
    *(uint8_t*)0x7fff001fef2d = t119;
    *(uint8_t*)0x7fff001fef2c = t120;
    *(uint8_t*)0x7fff001fef2b = t121;
    *(uint8_t*)0x7fff001fef2a = t122;
    *(uint8_t*)0x7fff001fef29 = t123;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t124;
    *(uint8_t*)0x7fff001fef3e = t125;
    *(uint8_t*)0x7fff001fef3d = t126;
    *(uint8_t*)0x7fff001fef3c = t127;
    *(uint8_t*)0x7fff001fef3b = t128;
    *(uint8_t*)0x7fff001fef3a = t129;
    *(uint8_t*)0x7fff001fef39 = t130;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t131;
    *(uint8_t*)0x7fff001fef46 = t132;
    *(uint8_t*)0x7fff001fef45 = t133;
    *(uint8_t*)0x7fff001fef44 = t134;
    *(uint8_t*)0x7fff001fef43 = t135;
    *(uint8_t*)0x7fff001fef42 = t136;
    *(uint8_t*)0x7fff001fef41 = t137;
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
    *(uint8_t*)0x7fff001fef67 = t138;
    *(uint8_t*)0x7fff001fef66 = t139;
    *(uint8_t*)0x7fff001fef65 = t140;
    *(uint8_t*)0x7fff001fef64 = t141;
    *(uint8_t*)0x7fff001fef63 = t142;
    *(uint8_t*)0x7fff001fef62 = t143;
    *(uint8_t*)0x7fff001fef61 = t144;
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
    *(uint8_t*)0x7fff001fef97 = t145;
    *(uint8_t*)0x7fff001fef96 = t146;
    *(uint8_t*)0x7fff001fef95 = t147;
    *(uint8_t*)0x7fff001fef94 = t148;
    *(uint8_t*)0x7fff001fef93 = t149;
    *(uint8_t*)0x7fff001fef92 = t150;
    *(uint8_t*)0x7fff001fef91 = t151;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t152;
    *(uint8_t*)0x7fff001fef9e = t153;
    *(uint8_t*)0x7fff001fef9d = t154;
    *(uint8_t*)0x7fff001fef9c = t155;
    *(uint8_t*)0x7fff001fef9b = t156;
    *(uint8_t*)0x7fff001fef9a = t157;
    *(uint8_t*)0x7fff001fef99 = t158;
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
    *(uint8_t*)0x7fff001fefb7 = t159;
    *(uint8_t*)0x7fff001fefb6 = t160;
    *(uint8_t*)0x7fff001fefb5 = t161;
    *(uint8_t*)0x7fff001fefb4 = t162;
    *(uint8_t*)0x7fff001fefb3 = t163;
    *(uint8_t*)0x7fff001fefb2 = t164;
    *(uint8_t*)0x7fff001fefb1 = t165;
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

    // 0x1403c742b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428f7c48: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428f7c59: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140aecd85: push rbp
    *(uint8_t*)0x7fff001fee37 = t138;
    *(uint8_t*)0x7fff001fee36 = t139;
    *(uint8_t*)0x7fff001fee35 = t140;
    *(uint8_t*)0x7fff001fee34 = t141;
    *(uint8_t*)0x7fff001fee33 = t142;
    *(uint8_t*)0x7fff001fee32 = t143;
    *(uint8_t*)0x7fff001fee31 = t144;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140aecd95: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t166;
    *(uint8_t*)0x7fff001fed96 = t167;
    *(uint8_t*)0x7fff001fed95 = t168;
    *(uint8_t*)0x7fff001fed94 = t169;
    *(uint8_t*)0x7fff001fed93 = t170;
    *(uint8_t*)0x7fff001fed92 = t171;
    *(uint8_t*)0x7fff001fed91 = t172;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x140aecdac: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x140aecdbc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x64d6b8da6f0dbbf0;

    // 0x140aecdd7: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t173;
    *(uint8_t*)0x7fff001fee1e = t174;
    *(uint8_t*)0x7fff001fee1d = t175;
    *(uint8_t*)0x7fff001fee1c = t176;
    *(uint8_t*)0x7fff001fee1b = t177;
    *(uint8_t*)0x7fff001fee1a = t178;
    *(uint8_t*)0x7fff001fee19 = t179;
    *(uint64_t*)0x7fff001fee18 = v2845;

    // 0x140aecde0: mov esi, r9d
    *(bytes<0>*)<sym> = t180;

    // 0x140aecde3: and esi, eax
    *(bytes<0>*)<sym> = t181;

    // 0x140aecde5: shl esi, 3
    *(bytes<0>*)<sym> = t182;

    // 0x140aece00: mov r8d, edi
    *(bytes<0>*)<sym> = t183;

    // 0x140aece03: and r8d, 7
    *(bytes<0>*)<sym> = t184;

    // 0x140aece0b: and r9d, eax
    *(bytes<0>*)<sym> = t185;

    // 0x140aece0e: lea eax, [r8 + r9*8]
    *(bytes<0>*)<sym> = t186;

    // 0x140aece12: and edi, 0x1fc00000
    *(bytes<0>*)<sym> = t187;

    // 0x140aece18: or edi, eax
    *(bytes<0>*)<sym> = t188;

    // 0x140aece1c: cmp rsi, rcx
    *(bytes<0>*)<sym> = t189;

    // 0x140aece22: add eax, edi
    *(bytes<0>*)<sym> = t190;

    // 0x140aece4f: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x140aece57: shr eax, 1
    *(bytes<0>*)<sym> = t191;

    // 0x140aece5f: cmp rcx, r8
    *(bytes<0>*)<sym> = t192;

    // 0x140aece66: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x68;
    *(uint8_t*)0x7fff001fedae = 0x66;
    *(uint8_t*)0x7fff001fedad = 0xf0;
    *(uint8_t*)0x7fff001fedac = 0x6;
    *(uint8_t*)0x7fff001fedab = 0x32;
    *(uint8_t*)0x7fff001fedaa = 0xfd;
    *(uint8_t*)0x7fff001feda9 = 0x6b;
    *(uint64_t*)0x7fff001feda8 = v3059;

    // 0x140aece72: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t193;
    *(uint8_t*)0x7fff001fedd6 = t194;
    *(uint8_t*)0x7fff001fedd5 = t195;
    *(uint8_t*)0x7fff001fedd4 = t196;
    *(uint8_t*)0x7fff001fedd3 = t197;
    *(uint8_t*)0x7fff001fedd2 = t198;
    *(uint8_t*)0x7fff001fedd1 = t199;
    *(uint64_t*)0x7fff001fedd0 = v3072;

    // 0x140aece82: cmp rcx, 8
    *(bytes<0>*)<sym> = t200;

    // 0x140aece86: adc r9d, eax
    *(bytes<0>*)<sym> = t201;

    // 0x140aece9f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t202;
    *(uint8_t*)0x7fff001fed06 = t203;
    *(uint8_t*)0x7fff001fed05 = t204;
    *(uint8_t*)0x7fff001fed04 = t205;
    *(uint8_t*)0x7fff001fed03 = t206;
    *(uint8_t*)0x7fff001fed02 = t207;
    *(uint8_t*)0x7fff001fed01 = t208;
    *(uint64_t*)0x7fff001fed00 = v3138;

    // 0x140aecead: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2839;

    // 0x140aeceb9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t209;
    *(uint8_t*)0x7fff001fed9e = t210;
    *(uint8_t*)0x7fff001fed9d = t211;
    *(uint8_t*)0x7fff001fed9c = t212;
    *(uint8_t*)0x7fff001fed9b = t213;
    *(uint8_t*)0x7fff001fed9a = t214;
    *(uint8_t*)0x7fff001fed99 = t215;
    *(uint64_t*)0x7fff001fed98 = v3168;

    // 0x140aecec8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v3181;

    // 0x140aeced4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3194;

    // 0x140aecee3: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t216;
    *(uint8_t*)0x7fff001fed8e = t217;
    *(uint8_t*)0x7fff001fed8d = t218;
    *(uint8_t*)0x7fff001fed8c = t219;
    *(uint8_t*)0x7fff001fed8b = t220;
    *(uint8_t*)0x7fff001fed8a = t221;
    *(uint8_t*)0x7fff001fed89 = t222;
    *(uint64_t*)0x7fff001fed88 = v3207;

    // 0x140aecf05: cmp r8, rcx
    *(bytes<0>*)<sym> = v3233;

    // 0x140aecf8d: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3276;

    // 0x140aecfb9: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3390;

    // 0x140aed021: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aed035: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3606;

    // 0x140aed052: cmp rsi, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aed0cc: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3747;

    // 0x140aed0ff: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3792;

    // 0x140aed160: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aed170: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4011;

    // 0x140aed1bf: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x140aed253: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4195;

    // 0x140aed2a7: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aed2b8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4392;

    // 0x140aed2ec: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001fecff = t223;
    *(uint8_t*)0x7fff001fecfe = t224;
    *(uint8_t*)0x7fff001fecfd = t225;
    *(uint8_t*)0x7fff001fecfc = t226;
    *(uint8_t*)0x7fff001fecfb = t227;
    *(uint8_t*)0x7fff001fecfa = t228;
    *(uint8_t*)0x7fff001fecf9 = t229;
    *(uint64_t*)0x7fff001fecf8 = v4467;

    // 0x140aed30d: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4093;

    // 0x140aed315: cmp rdx, rax
    *(bytes<0>*)<sym> = v4493;

    // 0x140aed382: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aed38b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4614;

    // 0x140aed3a0: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4676;

    // 0x140aed3b5: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4695;

    // 0x140aed3cd: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t230;
    *(uint8_t*)0x7fff001fed26 = t231;
    *(uint8_t*)0x7fff001fed25 = t232;
    *(uint8_t*)0x7fff001fed24 = t233;
    *(uint8_t*)0x7fff001fed23 = t234;
    *(uint8_t*)0x7fff001fed22 = t235;
    *(uint8_t*)0x7fff001fed21 = t236;
    *(uint64_t*)0x7fff001fed20 = v4722;

    // 0x140aed473: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4935;

    // 0x140aed4de: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0xd5;
    *(uint8_t*)0x7fff001fed4e = 0x79;
    *(uint8_t*)0x7fff001fed4d = 0x94;
    *(uint8_t*)0x7fff001fed4c = 0xbc;
    *(uint8_t*)0x7fff001fed4b = 0x48;
    *(uint8_t*)0x7fff001fed4a = 0xfc;
    *(uint8_t*)0x7fff001fed49 = 0x34;
    *(uint64_t*)0x7fff001fed48 = v4815;

    // 0x140aed50d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t237;
    *(uint8_t*)0x7fff001fed2e = t238;
    *(uint8_t*)0x7fff001fed2d = t239;
    *(uint8_t*)0x7fff001fed2c = t240;
    *(uint8_t*)0x7fff001fed2b = t241;
    *(uint8_t*)0x7fff001fed2a = t242;
    *(uint8_t*)0x7fff001fed29 = t243;
    *(uint64_t*)0x7fff001fed28 = v5110;

    // 0x140aed523: cmp r14, rbx
    *(bytes<0>*)<sym> = t244;

    // 0x140aed536: cmp rax, rbx
    *(bytes<0>*)<sym> = t245;

    // 0x140aed53c: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t246;
    *(uint8_t*)0x7fff001fed36 = t247;
    *(uint8_t*)0x7fff001fed35 = t248;
    *(uint8_t*)0x7fff001fed34 = t249;
    *(uint8_t*)0x7fff001fed33 = t250;
    *(uint8_t*)0x7fff001fed32 = t251;
    *(uint8_t*)0x7fff001fed31 = t252;
    *(uint64_t*)0x7fff001fed30 = v5218;

    // 0x140aed550: mov edi, r12d
    *(bytes<0>*)<sym> = t253;

    // 0x140aed553: shl edi, 0x10
    *(bytes<0>*)<sym> = t254;

    // 0x140aed556: cmp rcx, rdx
    *(bytes<0>*)<sym> = t255;

    // 0x140aed559: adc esi, edi
    *(bytes<0>*)<sym> = t256;

    // 0x140aed55b: add esi, 0xffe5d3f6
    *(bytes<0>*)<sym> = t257;

    // 0x140aed63f: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t258;
    *(uint8_t*)0x7fff001fed46 = t259;
    *(uint8_t*)0x7fff001fed45 = t260;
    *(uint8_t*)0x7fff001fed44 = t261;
    *(uint8_t*)0x7fff001fed43 = t262;
    *(uint8_t*)0x7fff001fed42 = t263;
    *(uint8_t*)0x7fff001fed41 = t264;
    *(uint64_t*)0x7fff001fed40 = v5290;

    // 0x140aed653: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x72;
    *(uint8_t*)0x7fff001fed3e = 0x2e;
    *(uint8_t*)0x7fff001fed3d = 0x2c;
    *(uint8_t*)0x7fff001fed3c = 0x80;
    *(uint8_t*)0x7fff001fed3b = 0x36;
    *(uint8_t*)0x7fff001fed3a = 0x20;
    *(uint8_t*)0x7fff001fed39 = 0x21;
    *(uint64_t*)0x7fff001fed38 = v5568;

    // 0x140aed6a8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8a484827308d55e2;

    // 0x140aed6b5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5684;

    // 0x140aed706: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x27;
    *(uint8_t*)0x7fff001fedee = 0x1e;
    *(uint8_t*)0x7fff001feded = 0x97;
    *(uint8_t*)0x7fff001fedec = 0x3e;
    *(uint8_t*)0x7fff001fedeb = 0x91;
    *(uint8_t*)0x7fff001fedea = 0x4a;
    *(uint8_t*)0x7fff001fede9 = 0xc;
    *(uint64_t*)0x7fff001fede8 = v5779;

    // 0x140aed72a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5826;

    // 0x140aed77f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x71;
    *(uint8_t*)0x7fff001fedf6 = 0x35;
    *(uint8_t*)0x7fff001fedf5 = 0xc5;
    *(uint8_t*)0x7fff001fedf4 = 0xc2;
    *(uint8_t*)0x7fff001fedf3 = 0x75;
    *(uint8_t*)0x7fff001fedf2 = 0x66;
    *(uint8_t*)0x7fff001fedf1 = 0xad;
    *(uint64_t*)0x7fff001fedf0 = v5924;

    // 0x140aed78a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5944;

    // 0x140aed859: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6191;

    // 0x140aed89d: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001ff00f = t265;
    *(uint8_t*)0x7fff001ff00e = t266;
    *(uint8_t*)0x7fff001ff00d = t267;
    *(uint8_t*)0x7fff001ff00c = t268;
    *(uint8_t*)0x7fff001ff00b = t269;
    *(uint8_t*)0x7fff001ff00a = t270;
    *(uint8_t*)0x7fff001ff009 = t271;
    *(uint64_t*)0x7fff001ff008 = v5560;

    // 0x140aed8b8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7e587ffe826cd4eb;

    // 0x140aed921: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6427;

    // 0x140aed936: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6444;

    // 0x140aed940: add qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t272;
    *(uint8_t*)0x7fff001fedbe = t273;
    *(uint8_t*)0x7fff001fedbd = t274;
    *(uint8_t*)0x7fff001fedbc = t275;
    *(uint8_t*)0x7fff001fedbb = t276;
    *(uint8_t*)0x7fff001fedba = t277;
    *(uint8_t*)0x7fff001fedb9 = t278;
    *(uint64_t*)0x7fff001fedb8 = v6461;

    // 0x140aed947: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t279;
    *(uint8_t*)0x7fff001fedce = t280;
    *(uint8_t*)0x7fff001fedcd = t281;
    *(uint8_t*)0x7fff001fedcc = t282;
    *(uint8_t*)0x7fff001fedcb = t283;
    *(uint8_t*)0x7fff001fedca = t284;
    *(uint8_t*)0x7fff001fedc9 = t285;
    *(uint64_t*)0x7fff001fedc8 = v6486;

    // 0x140aed952: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t286;
    *(uint8_t*)0x7fff001fed66 = t287;
    *(uint8_t*)0x7fff001fed65 = t288;
    *(uint8_t*)0x7fff001fed64 = t289;
    *(uint8_t*)0x7fff001fed63 = t290;
    *(uint8_t*)0x7fff001fed62 = t291;
    *(uint8_t*)0x7fff001fed61 = t292;
    *(uint64_t*)0x7fff001fed60 = v6507;

    // 0x140aed9ea: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0xf2;
    *(uint8_t*)0x7fff001fee2e = 0xaa;
    *(uint8_t*)0x7fff001fee2d = 0x9e;
    *(uint8_t*)0x7fff001fee2c = 0x37;
    *(uint8_t*)0x7fff001fee2b = 0xf4;
    *(uint8_t*)0x7fff001fee2a = 0x7f;
    *(uint8_t*)0x7fff001fee29 = 0xab;
    *(uint64_t*)0x7fff001fee28 = v6715;

    // 0x140aeda6b: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6859;

    // 0x140aeda88: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6713;

    // 0x140aeda8f: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6601;

    // 0x140aedabb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6943;

    // 0x140aedac9: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6974;

    // 0x140aedad0: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6989;

    // 0x140aedae5: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7018;

    // 0x140aedb22: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xf2;
    *(uint8_t*)0x7fff001fee46 = 0xaa;
    *(uint8_t*)0x7fff001fee45 = 0x9e;
    *(uint8_t*)0x7fff001fee44 = 0x37;
    *(uint8_t*)0x7fff001fee43 = 0xf4;
    *(uint8_t*)0x7fff001fee42 = 0x7f;
    *(uint8_t*)0x7fff001fee41 = 0xab;
    *(uint64_t*)0x7fff001fee40 = v7105;

    // 0x140aedb26: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7095;

    // 0x140aedb77: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t293;
    *(uint8_t*)0x7fff001fee76 = t294;
    *(uint8_t*)0x7fff001fee75 = t295;
    *(uint8_t*)0x7fff001fee74 = t296;
    *(uint8_t*)0x7fff001fee73 = t297;
    *(uint8_t*)0x7fff001fee72 = t298;
    *(uint8_t*)0x7fff001fee71 = t299;
    *(uint64_t*)0x7fff001fee70 = v7187;

    // 0x140aedc21: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t300;
    *(uint8_t*)0x7fff001fee96 = t301;
    *(uint8_t*)0x7fff001fee95 = t302;
    *(uint8_t*)0x7fff001fee94 = t303;
    *(uint8_t*)0x7fff001fee93 = t304;
    *(uint8_t*)0x7fff001fee92 = t305;
    *(uint8_t*)0x7fff001fee91 = t306;
    *(uint64_t*)0x7fff001fee90 = v7369;

    // 0x140aedc52: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t307;
    *(uint8_t*)0x7fff001feece = t308;
    *(uint8_t*)0x7fff001feecd = t309;
    *(uint8_t*)0x7fff001feecc = t310;
    *(uint8_t*)0x7fff001feecb = t311;
    *(uint8_t*)0x7fff001feeca = t312;
    *(uint8_t*)0x7fff001feec9 = t313;
    *(uint64_t*)0x7fff001feec8 = v7430;

    // 0x140aedc6b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xda;
    *(uint8_t*)0x7fff001fee26 = 0x95;
    *(uint8_t*)0x7fff001fee25 = 0x1c;
    *(uint8_t*)0x7fff001fee24 = 0x86;
    *(uint8_t*)0x7fff001fee23 = 0x69;
    *(uint8_t*)0x7fff001fee22 = 0x1d;
    *(uint8_t*)0x7fff001fee21 = 0x8c;
    *(uint64_t*)0x7fff001fee20 = v7453;

    // 0x140aedcab: mov qword ptr [r12 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7518;

    // 0x140aedcbd: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t314;
    *(uint8_t*)0x7fff001fef36 = t315;
    *(uint8_t*)0x7fff001fef35 = t316;
    *(uint8_t*)0x7fff001fef34 = t317;
    *(uint8_t*)0x7fff001fef33 = t318;
    *(uint8_t*)0x7fff001fef32 = t319;
    *(uint8_t*)0x7fff001fef31 = t320;
    *(uint64_t*)0x7fff001fef30 = v7543;

    // 0x140aedd72: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t321;
    *(uint8_t*)0x7fff001fefb6 = t322;
    *(uint8_t*)0x7fff001fefb5 = t323;
    *(uint8_t*)0x7fff001fefb4 = t324;
    *(uint8_t*)0x7fff001fefb3 = t325;
    *(uint8_t*)0x7fff001fefb2 = t326;
    *(uint8_t*)0x7fff001fefb1 = t327;
    *(uint64_t*)0x7fff001fefb0 = v7758;

    // 0x140aeddd8: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xca;
    *(uint8_t*)0x7fff001fefde = 0x1e;
    *(uint8_t*)0x7fff001fefdd = 0x49;
    *(uint8_t*)0x7fff001fefdc = 0xbe;
    *(uint8_t*)0x7fff001fefdb = 0x69;
    *(uint8_t*)0x7fff001fefda = 0xa7;
    *(uint8_t*)0x7fff001fefd9 = 0x70;
    *(uint64_t*)0x7fff001fefd8 = v7909;

    // 0x140aeddf1: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xe2;
    *(uint8_t*)0x7fff001fefe6 = 0xbe;
    *(uint8_t*)0x7fff001fefe5 = 0xdc;
    *(uint8_t*)0x7fff001fefe4 = 0xc3;
    *(uint8_t*)0x7fff001fefe3 = 0xd9;
    *(uint8_t*)0x7fff001fefe2 = 0x94;
    *(uint8_t*)0x7fff001fefe1 = 0xf7;
    *(uint64_t*)0x7fff001fefe0 = v7930;

    // 0x140433799: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x14043379e;

    // 0x1404337a6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x1404337aa;

    // 0xe5d3f63a8fb50c06: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t328;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t328;

    // 0xe5d3f63a8fb50c08: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t329;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t329;

    // 0xe5d3f63a8fb50c0a: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t330;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t330;

    // 0xe5d3f63a8fb50c0c: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t331;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t331;

    // 0xe5d3f63a8fb50c0e: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t332;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t332;

    // 0xe5d3f63a8fb50c10: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t333;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t333;

    // 0xe5d3f63a8fb50c12: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t334;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t334;

    // 0xe5d3f63a8fb50c14: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t335;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t335;

    // 0xe5d3f63a8fb50c16: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t336;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t336;

    // 0xe5d3f63a8fb50c18: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t337;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t337;

    // 0xe5d3f63a8fb50c1a: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t338;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t338;

    // 0xe5d3f63a8fb50c1c: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t339;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t339;

    // 0xe5d3f63a8fb50c1e: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t340;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t340;

    // 0xe5d3f63a8fb50c20: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t341;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t341;

    // 0xe5d3f63a8fb50c22: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t342;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t342;

    // 0xe5d3f63a8fb50c24: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t343;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t343;

    // 0xe5d3f63a8fb50c26: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t344;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t344;

    // 0xe5d3f63a8fb50c28: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t345;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t345;

    // 0xe5d3f63a8fb50c2a: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t346;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t346;

    // 0xe5d3f63a8fb50c2c: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t347;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t347;

    // 0xe5d3f63a8fb50c2e: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t348;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t348;

    // 0xe5d3f63a8fb50c30: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t349;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t349;

    // 0xe5d3f63a8fb50c32: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t350;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t350;

    // 0xe5d3f63a8fb50c34: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t351;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t351;

    // 0xe5d3f63a8fb50c36: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t352;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t352;

    // 0xe5d3f63a8fb50c38: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t353;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t353;

    // 0xe5d3f63a8fb50c3a: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t354;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t354;

    // 0xe5d3f63a8fb50c3c: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t355;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t355;

    // 0xe5d3f63a8fb50c3e: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t356;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t356;

    // 0xe5d3f63a8fb50c40: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t357;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t357;

    // 0xe5d3f63a8fb50c42: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t358;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t358;

    // 0xe5d3f63a8fb50c44: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t359;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t359;

    // 0xe5d3f63a8fb50c46: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t360;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t360;

    // 0xe5d3f63a8fb50c48: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t361;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t361;

    // 0xe5d3f63a8fb50c4a: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t362;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t362;

    // 0xe5d3f63a8fb50c4c: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t363;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t363;

    // 0xe5d3f63a8fb50c4e: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t364;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t364;

    // 0xe5d3f63a8fb50c50: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t365;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t365;

    // 0xe5d3f63a8fb50c52: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t366;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t366;

    // 0xe5d3f63a8fb50c54: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t367;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t367;

    // 0xe5d3f63a8fb50c56: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t368;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t368;

    // 0xe5d3f63a8fb50c58: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t369;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t369;

    // 0xe5d3f63a8fb50c5a: add byte ptr [rax], al
    *(uint8_t*)0xe5d3f63a8fb50c06 = t370;
    *(uint8_t*)0xe5d3f63a8fb50c06 = t370;
```
