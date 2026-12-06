# Devirtualized pseudocode — chain bdll_1803acccb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803acccb` |
| seed | `0x8071cecd14f92298` |
| insns_emulated | `960` |
| expected_insns | `868` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 846 |
| raw mem_writes | 1197 |
| stmts after lifting | 2043 |
| constant-only writes before fold | 1191 |
| constant-only writes after fold  | 1191 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 543 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x84b95ebc3a9fa423
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2840 - v2853)
    t2 = (v2918 + v2899)
    t3 = (v2939 + v2899)
    t4 = (v2999 + v2980)
    t5 = (v3319 - v2853)
    t6 = (v3115 - v3365)
    t7 = (v3748 + v3721)
    t8 = (v3763 + v3755)
    t9 = (v4753 ^ v4749)
   t10 = (v4755 * v4749)
   t11 = (v4766 >> 0x3c)
   t12 = (v4775 >> 0x20)
   t13 = (v4777 >> (zext<64>(extract<7:0>(v4768)) & 0x3f))
   t14 = (v4784 ^ v4762)
   t15 = (v4799 * v4749)
   t16 = (v4812 ^ v4810)
   t17 = (v4814 * v4810)
   t18 = (v4825 >> 0x3c)
   t19 = (v4834 >> 0x20)
   t20 = (v4836 >> (zext<64>(extract<7:0>(v4827)) & 0x3f))
   t21 = (v4843 ^ v4821)
   t22 = (v4850 * v4810)
   t23 = (v4806 ^ v4857)
   t24 = (v4868 ^ v4861)
   t25 = (v4879 ^ v4877)
   t26 = (v4881 * v4877)
   t27 = (v4892 >> 0x3c)
   t28 = (v4901 >> 0x20)
   t29 = (v4903 >> (zext<64>(extract<7:0>(v4894)) & 0x3f))
   t30 = (v4910 ^ v4888)
   t31 = (v4917 * v4877)
   t32 = (v4924 ^ v4857)
   t33 = (v4937 ^ v4935)
   t34 = (v4941 * v4935)
   t35 = (v4952 >> 0x3c)
   t36 = (v4961 >> 0x20)
   t37 = (v4963 >> (zext<64>(extract<7:0>(v4954)) & 0x3f))
   t38 = (v4977 ^ v4928)
   t39 = (v4979 | v4870)
   t40 = (v4970 ^ v4948)
   t41 = (v4993 * v4935)
   t42 = (v5000 ^ v4857)
   t43 = (v5011 ^ v5004)
   t44 = (v5013 | v4986)
   t45 = concat(0x0, ((v5070 == 1) ? 0x1 : 0x0))
   t46 = (v5076 ^ v5074)
   t47 = (v5078 * v5074)
   t48 = (v5089 >> 0x3c)
   t49 = (v5098 >> 0x20)
   t50 = (v5100 >> (zext<64>(extract<7:0>(v5091)) & 0x3f))
   t51 = zext<?>(v5114)
   t52 = (v5107 ^ v5085)
   t53 = (v5133 * v5074)
   t54 = (v5140 ^ v4857)
   t55 = (v5144 - v4791)
   t56 = (v5151 - v5054)
   t57 = (v5167 + v5159)
   t58 = (v5169 * v5115)
   t59 = (v5054 + v5364)
   t60 = (v5394 + v4791)
   t61 = (v5404 - v5396)
   t62 = (v5621 - v5364)
   t63 = (v5629 - v5414)
   t64 = (v5645 + v5637)
   t65 = (v5396 + v3020)
   t66 = (v5655 + v5414)
   t67 = (v5671 + v5663)
   t68 = (v5719 - v5717)
   t69 = (v5739 - v5737)
   t70 = (v5757 - v5753)
   t71 = (v5895 * v5903)
   t72 = (v5920 | v5857)
   t73 = (v5741 - v5753)
   t74 = (v5737 + v5753)
   t75 = -(v5964)
   t76 = (v5956 * v5922)
   t77 = (v5984 - v5980)
   t78 = (v5753 + v5717)
   t79 = (v5972 - v5980)
   t80 = (v6032 + v5980)
   t81 = (v5992 - v6048)
   t82 = (v6040 + v6048)
   t83 = (v6139 + v6137)
   t84 = (v6151 + v6137)
   t85 = (v6175 - v6169)
   t86 = (v6159 - v6169)
   t87 = (v6199 + v6169)
   t88 = (v6183 + v6137)
   t89 = (v6270 + v6268)
   t90 = (v6341 - v6343)
   t91 = (v5717 - v6368)
   t92 = (v6399 - v6395)
   t93 = (v6387 - v6434)
   t94 = (v6288 - v6450)
   t95 = (v6442 * v6491)
   t96 = (v6491 | v5381)
   t97 = (v6508 * v6501)
   t98 = (v6258 - v6510)
   t99 = (v6260 + v6510)
  t100 = (v6653 - v6671)
  t101 = (v6718 + v6720)
  t102 = (v6722 + v2980)
  t103 = (v6740 | v6501)
  t104 = (v6730 * v6754)
  t105 = (v6761 + v6619)
  t106 = (v6786 + v6395)
  t107 = (v6796 - v6788)
  t108 = (v6808 - v6497)
  t109 = (v6395 + v3033)
  t110 = (v6798 - v6497)
  t111 = (v6856 + v6497)
  t112 = (v6816 - v6872)
  t113 = (v6864 + v6872)
  t114 = (v6915 + v6917)
  t115 = (v6919 + v2899)
  t116 = (v6927 * v6754)
  t117 = (v6935 + v6116)
  t118 = (v7095 - v7093)
  t119 = (v7105 + v7097)
  t120 = (v7097 - v7115)
  t121 = (v7129 + v7127)
  t122 = (v7167 + v7093)
  t123 = (v7175 + v7115)
  t124 = (v7199 + v7191)
  t125 = (v7201 + v5698)
  t126 = (v7363 * v7361)
  t127 = (v7369 >> 0x20)
  t128 = (v7378 >> 0x3c)
  t129 = (v7371 >> (zext<64>(extract<7:0>(v7380)) & 0x3f))
  t130 = (v7387 ^ v7365)
  t131 = (v7394 * v7361)
  t132 = (v7401 ^ v7359)
  t133 = (v7412 * v7405)
  t134 = (v7418 ^ v7414)
  t135 = (v7405 * v7435)
  t136 = (v7441 ^ v7437)
  t137 = (v7460 * v7357)
  t138 = extract<127:64>((zext<?>(v7460) * 0x182a30e3))
  t139 = extract<63:0>(bvudiv(concat(v7463, v7462), zext<?>(v7249)))
  t140 = extract<63:0>(bvurem(concat(v7463, v7462), zext<?>(v7249)))
  t141 = extract<63:56>(v2059)
  t142 = extract<55:48>(v2059)
  t143 = extract<47:40>(v2059)
  t144 = extract<39:32>(v2059)
  t145 = extract<31:24>(v2059)
  t146 = extract<23:16>(v2059)
  t147 = extract<15:8>(v2059)
  t148 = extract<63:56>(v2050)
  t149 = extract<55:48>(v2050)
  t150 = extract<47:40>(v2050)
  t151 = extract<39:32>(v2050)
  t152 = extract<31:24>(v2050)
  t153 = extract<23:16>(v2050)
  t154 = extract<15:8>(v2050)
  t155 = extract<63:56>(v2056)
  t156 = extract<55:48>(v2056)
  t157 = extract<47:40>(v2056)
  t158 = extract<39:32>(v2056)
  t159 = extract<31:24>(v2056)
  t160 = extract<23:16>(v2056)
  t161 = extract<15:8>(v2056)
  t162 = extract<63:56>(v2048)
  t163 = extract<55:48>(v2048)
  t164 = extract<47:40>(v2048)
  t165 = extract<39:32>(v2048)
  t166 = extract<31:24>(v2048)
  t167 = extract<23:16>(v2048)
  t168 = extract<15:8>(v2048)
  t169 = extract<63:56>(v2049)
  t170 = extract<55:48>(v2049)
  t171 = extract<47:40>(v2049)
  t172 = extract<39:32>(v2049)
  t173 = extract<31:24>(v2049)
  t174 = extract<23:16>(v2049)
  t175 = extract<15:8>(v2049)
  t176 = extract<63:56>(v2055)
  t177 = extract<55:48>(v2055)
  t178 = extract<47:40>(v2055)
  t179 = extract<39:32>(v2055)
  t180 = extract<31:24>(v2055)
  t181 = extract<23:16>(v2055)
  t182 = extract<15:8>(v2055)
  t183 = extract<63:56>(v2054)
  t184 = extract<55:48>(v2054)
  t185 = extract<47:40>(v2054)
  t186 = extract<39:32>(v2054)
  t187 = extract<31:24>(v2054)
  t188 = extract<23:16>(v2054)
  t189 = extract<15:8>(v2054)
  t190 = extract<63:56>(v2051)
  t191 = extract<55:48>(v2051)
  t192 = extract<47:40>(v2051)
  t193 = extract<39:32>(v2051)
  t194 = extract<31:24>(v2051)
  t195 = extract<23:16>(v2051)
  t196 = extract<15:8>(v2051)
  t197 = extract<63:56>(v2247)
  t198 = extract<55:48>(v2247)
  t199 = extract<47:40>(v2247)
  t200 = extract<39:32>(v2247)
  t201 = extract<31:24>(v2247)
  t202 = extract<23:16>(v2247)
  t203 = extract<15:8>(v2247)
  t204 = extract<63:56>(v2058)
  t205 = extract<55:48>(v2058)
  t206 = extract<47:40>(v2058)
  t207 = extract<39:32>(v2058)
  t208 = extract<31:24>(v2058)
  t209 = extract<23:16>(v2058)
  t210 = extract<15:8>(v2058)
  t211 = extract<63:56>(v2053)
  t212 = extract<55:48>(v2053)
  t213 = extract<47:40>(v2053)
  t214 = extract<39:32>(v2053)
  t215 = extract<31:24>(v2053)
  t216 = extract<23:16>(v2053)
  t217 = extract<15:8>(v2053)
  t218 = extract<63:56>(v2057)
  t219 = extract<55:48>(v2057)
  t220 = extract<47:40>(v2057)
  t221 = extract<39:32>(v2057)
  t222 = extract<31:24>(v2057)
  t223 = extract<23:16>(v2057)
  t224 = extract<15:8>(v2057)
  t225 = extract<63:56>(v2840)
  t226 = extract<55:48>(v2840)
  t227 = extract<47:40>(v2840)
  t228 = extract<39:32>(v2840)
  t229 = extract<31:24>(v2840)
  t230 = extract<23:16>(v2840)
  t231 = extract<15:8>(v2840)
  t232 = extract<63:56>(v2920)
  t233 = extract<55:48>(v2920)
  t234 = extract<47:40>(v2920)
  t235 = extract<39:32>(v2920)
  t236 = extract<31:24>(v2920)
  t237 = extract<23:16>(v2920)
  t238 = extract<15:8>(v2920)
  t239 = extract<63:56>(v2941)
  t240 = extract<55:48>(v2941)
  t241 = extract<47:40>(v2941)
  t242 = extract<39:32>(v2941)
  t243 = extract<31:24>(v2941)
  t244 = extract<23:16>(v2941)
  t245 = extract<15:8>(v2941)
  t246 = extract<63:56>(v3001)
  t247 = extract<55:48>(v3001)
  t248 = extract<47:40>(v3001)
  t249 = extract<39:32>(v3001)
  t250 = extract<31:24>(v3001)
  t251 = extract<23:16>(v3001)
  t252 = extract<15:8>(v3001)
  t253 = extract<63:56>(v3033)
  t254 = extract<55:48>(v3033)
  t255 = extract<47:40>(v3033)
  t256 = extract<39:32>(v3033)
  t257 = extract<31:24>(v3033)
  t258 = extract<23:16>(v3033)
  t259 = extract<15:8>(v3033)
  t260 = extract<63:56>(v3046)
  t261 = extract<55:48>(v3046)
  t262 = extract<47:40>(v3046)
  t263 = extract<39:32>(v3046)
  t264 = extract<31:24>(v3046)
  t265 = extract<23:16>(v3046)
  t266 = extract<15:8>(v3046)
  t267 = extract<63:56>(v3061)
  t268 = extract<55:48>(v3061)
  t269 = extract<47:40>(v3061)
  t270 = extract<39:32>(v3061)
  t271 = extract<31:24>(v3061)
  t272 = extract<23:16>(v3061)
  t273 = extract<15:8>(v3061)
  t274 = extract<63:56>(v3074)
  t275 = extract<55:48>(v3074)
  t276 = extract<47:40>(v3074)
  t277 = extract<39:32>(v3074)
  t278 = extract<31:24>(v3074)
  t279 = extract<23:16>(v3074)
  t280 = extract<15:8>(v3074)
  t281 = extract<63:56>(v3087)
  t282 = extract<55:48>(v3087)
  t283 = extract<47:40>(v3087)
  t284 = extract<39:32>(v3087)
  t285 = extract<31:24>(v3087)
  t286 = extract<23:16>(v3087)
  t287 = extract<15:8>(v3087)
  t288 = extract<63:56>(v3100)
  t289 = extract<55:48>(v3100)
  t290 = extract<47:40>(v3100)
  t291 = extract<39:32>(v3100)
  t292 = extract<31:24>(v3100)
  t293 = extract<23:16>(v3100)
  t294 = extract<15:8>(v3100)
  t295 = extract<63:56>(v3731)
  t296 = extract<55:48>(v3731)
  t297 = extract<47:40>(v3731)
  t298 = extract<39:32>(v3731)
  t299 = extract<31:24>(v3731)
  t300 = extract<23:16>(v3731)
  t301 = extract<15:8>(v3731)
  t302 = extract<63:56>(v4125)
  t303 = extract<55:48>(v4125)
  t304 = extract<47:40>(v4125)
  t305 = extract<39:32>(v4125)
  t306 = extract<31:24>(v4125)
  t307 = extract<23:16>(v4125)
  t308 = extract<15:8>(v4125)
  t309 = (extract<31:0>(v5072) & 0x1)
  t310 = extract<63:56>(v5115)
  t311 = extract<55:48>(v5115)
  t312 = extract<47:40>(v5115)
  t313 = extract<39:32>(v5115)
  t314 = extract<31:24>(v5114)
  t315 = extract<23:16>(v5114)
  t316 = extract<15:8>(v5114)
  t317 = extract<63:56>(v5698)
  t318 = extract<55:48>(v5698)
  t319 = extract<47:40>(v5698)
  t320 = extract<39:32>(v5698)
  t321 = extract<31:24>(v5698)
  t322 = extract<23:16>(v5698)
  t323 = extract<15:8>(v5698)
  t324 = extract<63:56>(v5905)
  t325 = extract<55:48>(v5905)
  t326 = extract<47:40>(v5905)
  t327 = extract<39:32>(v5905)
  t328 = extract<31:24>(v5905)
  t329 = extract<23:16>(v5905)
  t330 = extract<15:8>(v5905)
  t331 = extract<63:56>(v5922)
  t332 = extract<55:48>(v5922)
  t333 = extract<47:40>(v5922)
  t334 = extract<39:32>(v5922)
  t335 = extract<31:24>(v5922)
  t336 = extract<23:16>(v5922)
  t337 = extract<15:8>(v5922)
  t338 = extract<63:56>(v6082)
  t339 = extract<55:48>(v6082)
  t340 = extract<47:40>(v6082)
  t341 = extract<39:32>(v6082)
  t342 = extract<31:24>(v6082)
  t343 = extract<23:16>(v6082)
  t344 = extract<15:8>(v6082)
  t345 = extract<63:56>(v6072)
  t346 = extract<55:48>(v6072)
  t347 = extract<47:40>(v6072)
  t348 = extract<39:32>(v6072)
  t349 = extract<31:24>(v6072)
  t350 = extract<23:16>(v6072)
  t351 = extract<15:8>(v6072)
  t352 = extract<63:56>(v6231)
  t353 = extract<55:48>(v6231)
  t354 = extract<47:40>(v6231)
  t355 = extract<39:32>(v6231)
  t356 = extract<31:24>(v6231)
  t357 = extract<23:16>(v6231)
  t358 = extract<15:8>(v6231)
  t359 = extract<63:56>(v6368)
  t360 = extract<55:48>(v6368)
  t361 = extract<47:40>(v6368)
  t362 = extract<39:32>(v6368)
  t363 = extract<31:24>(v6368)
  t364 = extract<23:16>(v6368)
  t365 = extract<15:8>(v6368)
  t366 = extract<63:56>(v6452)
  t367 = extract<55:48>(v6452)
  t368 = extract<47:40>(v6452)
  t369 = extract<39:32>(v6452)
  t370 = extract<31:24>(v6452)
  t371 = extract<23:16>(v6452)
  t372 = extract<15:8>(v6452)
  t373 = extract<63:56>(v6534)
  t374 = extract<55:48>(v6534)
  t375 = extract<47:40>(v6534)
  t376 = extract<39:32>(v6534)
  t377 = extract<31:24>(v6534)
  t378 = extract<23:16>(v6534)
  t379 = extract<15:8>(v6534)
  t380 = extract<63:56>(v6765)
  t381 = extract<55:48>(v6765)
  t382 = extract<47:40>(v6765)
  t383 = extract<39:32>(v6765)
  t384 = extract<31:24>(v6765)
  t385 = extract<23:16>(v6765)
  t386 = extract<15:8>(v6765)
  t387 = extract<63:56>(v6896)
  t388 = extract<55:48>(v6896)
  t389 = extract<47:40>(v6896)
  t390 = extract<39:32>(v6896)
  t391 = extract<31:24>(v6896)
  t392 = extract<23:16>(v6896)
  t393 = extract<15:8>(v6896)
  t394 = extract<63:56>(v6939)
  t395 = extract<55:48>(v6939)
  t396 = extract<47:40>(v6939)
  t397 = extract<39:32>(v6939)
  t398 = extract<31:24>(v6939)
  t399 = extract<23:16>(v6939)
  t400 = extract<15:8>(v6939)
  t401 = extract<63:56>(v7285)
  t402 = extract<55:48>(v7285)
  t403 = extract<47:40>(v7285)
  t404 = extract<39:32>(v7285)
  t405 = extract<31:24>(v7285)
  t406 = extract<23:16>(v7285)
  t407 = extract<15:8>(v7285)
  t408 = extract<63:56>(v7243)
  t409 = extract<55:48>(v7243)
  t410 = extract<47:40>(v7243)
  t411 = extract<39:32>(v7243)
  t412 = extract<31:24>(v7243)
  t413 = extract<23:16>(v7243)
  t414 = extract<15:8>(v7243)
  t415 = extract<63:56>(v7277)
  t416 = extract<55:48>(v7277)
  t417 = extract<47:40>(v7277)
  t418 = extract<39:32>(v7277)
  t419 = extract<31:24>(v7277)
  t420 = extract<23:16>(v7277)
  t421 = extract<15:8>(v7277)
  t422 = (v7271 & v7420)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816f0ac8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180adb747: mov rbp, rsp
    rbp = v2770;

    // 0x180adb751: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180adb760: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180adb78d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180adb7a3: sub rdx, r11
    rdx = t1;

    // 0x180adb7a6: imul rdx, r14
    rdx = v2855;

    // 0x180adb7bb: mov rcx, rax
    rcx = v2792;

    // 0x180adb7c1: mov rax, rcx
    rax = v2889;

    // 0x180adb7ce: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x180adb7d3: add rsi, rax
    rsi = t2;

    // 0x180adb7da: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x180adb7e2: add rsi, rax
    rsi = t3;

    // 0x180adb80a: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180adb812: add rax, rcx
    rax = t4;

    // 0x180adb81c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180adb827: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180adb833: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180adb83c: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180adb841: mov r10, qword ptr [r12 + 0xa0]
    r10 = v2055;

    // 0x180adb850: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180adb85c: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180adb868: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180adb874: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x180adb87c: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180adb891: mov r8, rsi
    r8 = v3117;

    // 0x180adb894: mov rbx, rsi
    rbx = v3117;

    // 0x180adb8ab: mov r9, r8
    r9 = v3167;

    // 0x180adb8b2: or rdx, r9
    rdx = v3121;

    // 0x180adb8b5: mov r9, rbx
    r9 = v3130;

    // 0x180adb8e4: add r8, rdx
    r8 = v3242;

    // 0x180adb904: imul r8, r14
    r8 = v3250;

    // 0x180adb926: mov rdx, r10
    rdx = v3061;

    // 0x180adb929: sub rdx, r11
    rdx = t5;

    // 0x180adb92c: imul rdx, r14
    rdx = v3321;

    // 0x180adb934: mov rdx, rax
    rdx = v3059;

    // 0x180adb941: mov rbx, r11
    rbx = v2853;

    // 0x180adb961: imul r9, r14
    r9 = v3386;

    // 0x180adb9c7: imul r9, rsi
    r9 = v3486;

    // 0x180adb9cb: mov r15, rsi
    r15 = v3454;

    // 0x180adba05: imul r10, rsi
    r10 = v3557;

    // 0x180adba33: imul r11, r14
    r11 = v3607;

    // 0x180adba67: imul r10, r15
    r10 = v3662;

    // 0x180adba7b: imul rdx, rsi
    rdx = v3701;

    // 0x180adba82: sub rcx, rbx
    rcx = t6;

    // 0x180adba85: mov rax, r14
    rax = v2838;

    // 0x180adba88: imul rax, rcx
    rax = v3721;

    // 0x180adba9d: add r8, rcx
    r8 = t7;

    // 0x180adbaaa: add rsi, r8
    rsi = t8;

    // 0x180adbab7: mov r10, r13
    r10 = v3113;

    // 0x180adbaba: xor r10, r8
    r10 = v3773;

    // 0x180adbac1: mov rcx, r10
    rcx = v3784;

    // 0x180adbac8: mov rbx, r10
    rbx = v3784;

    // 0x180adbacf: shr rbx, cl
    rbx = v3799;

    // 0x180adbadf: mov r11, r13
    r11 = v3113;

    // 0x180adbae2: xor r11, r10
    r11 = v3820;

    // 0x180adbae9: mov rcx, r11
    rcx = v3831;

    // 0x180adbaf0: mov rax, r11
    rax = v3831;

    // 0x180adbb0f: mov r10, r13
    r10 = v3113;

    // 0x180adbb12: xor r10, r8
    r10 = v3875;

    // 0x180adbb19: mov rcx, r10
    rcx = v3886;

    // 0x180adbb20: mov r11, r10
    r11 = v3886;

    // 0x180adbb4b: mov r11, r13
    r11 = v3113;

    // 0x180adbb4e: xor r11, r10
    r11 = v3942;

    // 0x180adbb55: mov rcx, r11
    rcx = v3953;

    // 0x180adbb5c: mov r15, r11
    r15 = v3953;

    // 0x180adbba5: sub r11, r13
    r11 = v4031;

    // 0x180adbbac: imul r11, r14
    r11 = v4050;

    // 0x180adbbb0: add r11, r13
    r11 = v4069;

    // 0x180adbbc5: imul rdx, r14
    rdx = v4102;

    // 0x180adbbcd: imul rsi, r14
    rsi = v3765;

    // 0x180adbc07: mov r12, r13
    r12 = v3113;

    // 0x180adbc0a: mov rdx, r13
    rdx = v3113;

    // 0x180adbc0d: xor r12, r8
    r12 = v4184;

    // 0x180adbc14: mov rcx, r12
    rcx = v4208;

    // 0x180adbc1b: mov r13, r12
    r13 = v4208;

    // 0x180adbc47: mov rsi, rcx
    rsi = v4269;

    // 0x180adbc5b: mov r15, rdx
    r15 = v4199;

    // 0x180adbc5e: xor r15, r8
    r15 = v4289;

    // 0x180adbc65: mov rcx, r15
    rcx = v4300;

    // 0x180adbc6c: mov rbx, r15
    rbx = v4300;

    // 0x180adbc83: mov r13, rdx
    r13 = v4199;

    // 0x180adbc86: xor r13, r12
    r13 = v4336;

    // 0x180adbc8d: mov rcx, r13
    rcx = v4347;

    // 0x180adbc94: mov r15, r13
    r15 = v4347;

    // 0x180adbcb6: mov r12, rdx
    r12 = v4199;

    // 0x180adbcb9: xor r12, r8
    r12 = v4398;

    // 0x180adbcc0: mov rcx, r12
    rcx = v4409;

    // 0x180adbcc7: mov r13, r12
    r13 = v4409;

    // 0x180adbcfb: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3454;

    // 0x180adbd12: sub r8, r10
    r8 = v4500;

    // 0x180adbd15: imul r8, rax
    r8 = v4502;

    // 0x180adbd2a: mov rax, rdx
    rax = v4199;

    // 0x180adbd34: xor rax, r12
    rax = v4523;

    // 0x180adbd3b: mov rcx, rax
    rcx = v4545;

    // 0x180adbd42: mov r13, rax
    r13 = v4545;

    // 0x180adbd82: mov r9, rcx
    r9 = v4628;

    // 0x180adbd93: mov rsi, rdx
    rsi = v4199;

    // 0x180adbd96: xor rsi, rax
    rsi = v4648;

    // 0x180adbd9d: mov rcx, rsi
    rcx = v4659;

    // 0x180adbda4: mov rdx, rsi
    rdx = v4659;

    // 0x180adbdab: shr rdx, cl
    rdx = v4674;

    // 0x180adbdbf: add r8, r10
    r8 = v4510;

    // 0x180adbdc2: mov rax, rdx
    rax = v4699;

    // 0x180adbde3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3074;

    // 0x180adbde7: mov rsi, rdx
    rsi = v4751;

    // 0x180adbdea: xor rsi, rax
    rsi = t9;

    // 0x180adbded: imul rsi, rax
    rsi = t10;

    // 0x180adbdf1: mov rcx, rsi
    rcx = v4762;

    // 0x180adbdf4: shr rcx, 0x3c
    rcx = t11;

    // 0x180adbdf8: mov r9, rsi
    r9 = v4762;

    // 0x180adbdfb: shr r9, 0x20
    r9 = t12;

    // 0x180adbdff: shr r9, cl
    r9 = t13;

    // 0x180adbe02: add r10, r8
    r10 = v4717;

    // 0x180adbe05: xor r9, rsi
    r9 = t14;

    // 0x180adbe08: imul r9, rax
    r9 = t15;

    // 0x180adbe16: mov rsi, rdx
    rsi = v4751;

    // 0x180adbe19: xor rsi, rax
    rsi = t16;

    // 0x180adbe1c: imul rsi, rax
    rsi = t17;

    // 0x180adbe20: mov rcx, rsi
    rcx = v4821;

    // 0x180adbe23: shr rcx, 0x3c
    rcx = t18;

    // 0x180adbe27: mov r8, rsi
    r8 = v4821;

    // 0x180adbe2a: shr r8, 0x20
    r8 = t19;

    // 0x180adbe2e: shr r8, cl
    r8 = t20;

    // 0x180adbe31: xor r8, rsi
    r8 = t21;

    // 0x180adbe34: imul r8, rax
    r8 = t22;

    // 0x180adbe38: xor r9, r8
    r9 = t23;

    // 0x180adbe45: xor rsi, r9
    rsi = t24;

    // 0x180adbe52: mov r11, rdx
    r11 = v4751;

    // 0x180adbe55: xor r11, rax
    r11 = t25;

    // 0x180adbe58: imul r11, rax
    r11 = t26;

    // 0x180adbe5c: mov rcx, r11
    rcx = v4888;

    // 0x180adbe5f: shr rcx, 0x3c
    rcx = t27;

    // 0x180adbe63: mov r9, r11
    r9 = v4888;

    // 0x180adbe66: shr r9, 0x20
    r9 = t28;

    // 0x180adbe6a: shr r9, cl
    r9 = t29;

    // 0x180adbe6d: xor r9, r11
    r9 = t30;

    // 0x180adbe70: imul r9, rax
    r9 = t31;

    // 0x180adbe74: xor r9, r8
    r9 = t32;

    // 0x180adbe81: mov r11, rdx
    r11 = v4751;

    // 0x180adbe84: mov r15, rdx
    r15 = v4751;

    // 0x180adbe87: xor r11, rax
    r11 = t33;

    // 0x180adbe8a: imul r11, rax
    r11 = t34;

    // 0x180adbe8e: mov rcx, r11
    rcx = v4948;

    // 0x180adbe91: shr rcx, 0x3c
    rcx = t35;

    // 0x180adbe95: mov rbx, r11
    rbx = v4948;

    // 0x180adbe98: shr rbx, 0x20
    rbx = t36;

    // 0x180adbe9c: shr rbx, cl
    rbx = t37;

    // 0x180adbea9: xor rcx, r9
    rcx = t38;

    // 0x180adbeac: or rcx, rsi
    rcx = t39;

    // 0x180adbeaf: xor rbx, r11
    rbx = t40;

    // 0x180adbeb2: imul rbx, rax
    rbx = t41;

    // 0x180adbeb6: xor rbx, r8
    rbx = t42;

    // 0x180adbec3: xor rax, rbx
    rax = t43;

    // 0x180adbec6: mov r14, qword ptr [rbp - 0x10]
    r14 = v3528;

    // 0x180adbee4: imul rsi, rdx
    rsi = v5033;

    // 0x180adbeea: or rax, rcx
    rax = t44;

    // 0x180adbeed: sete dl
    rdx = t45;

    // 0x180adbefa: mov r9, r15
    r9 = v4939;

    // 0x180adbefd: xor r9, rax
    r9 = t46;

    // 0x180adbf00: imul r9, rax
    r9 = t47;

    // 0x180adbf04: mov rcx, r9
    rcx = v5085;

    // 0x180adbf07: shr rcx, 0x3c
    rcx = t48;

    // 0x180adbf0b: mov r11, r9
    r11 = v5085;

    // 0x180adbf0e: shr r11, 0x20
    r11 = t49;

    // 0x180adbf12: shr r11, cl
    r11 = t50;

    // 0x180adbf15: and edx, r14d
    rdx = t51;

    // 0x180adbf1f: xor r11, r9
    r11 = t52;

    // 0x180adbf22: imul r11, rax
    r11 = t53;

    // 0x180adbf26: xor r11, r8
    r11 = t54;

    // 0x180adbf29: sub r11, r10
    r11 = t55;

    // 0x180adbf2c: sub r11, rsi
    r11 = t56;

    // 0x180adbf39: add r9, r11
    r9 = t57;

    // 0x180adbf46: mov r14, qword ptr [rbp - 0x20]
    r14 = v3117;

    // 0x180adbf4a: mov r15, r14
    r15 = v5179;

    // 0x180adbf4d: xor r15, r11
    r15 = v5177;

    // 0x180adbf54: mov rcx, r15
    rcx = v5190;

    // 0x180adbf5b: mov rbx, r15
    rbx = v5190;

    // 0x180adbf6f: mov r12, r14
    r12 = v5179;

    // 0x180adbf72: xor r12, rax
    r12 = v5219;

    // 0x180adbf79: mov rcx, r12
    rcx = v5230;

    // 0x180adbf80: mov r8, r12
    r8 = v5230;

    // 0x180adbfb2: mov rbx, r14
    rbx = v5179;

    // 0x180adbfb5: xor rbx, rax
    rbx = v5297;

    // 0x180adbfbc: mov rcx, rbx
    rcx = v5308;

    // 0x180adbfc3: mov r15, rbx
    r15 = v5308;

    // 0x180adbfe4: imul r9, rdx
    r9 = t58;

    // 0x180adbfec: mov r15, qword ptr [rbp - 0x38]
    r15 = v2838;

    // 0x180adbffb: lea rax, [rsi + r9]
    rax = t59;

    // 0x180adbfff: add rax, r10
    rax = t60;

    // 0x180adc00c: sub r13, rax
    r13 = t61;

    // 0x180adc00f: imul r13, rdx
    r13 = v5406;

    // 0x180adc026: mov r11, r14
    r11 = v5179;

    // 0x180adc029: xor r11, rdi
    r11 = v5434;

    // 0x180adc030: mov rcx, r11
    rcx = v5445;

    // 0x180adc037: mov r15, r11
    r15 = v5445;

    // 0x180adc058: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4083;

    // 0x180adc05c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4110;

    // 0x180adc06e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3731;

    // 0x180adc072: mov rdx, qword ptr [rdx + rcx]
    rdx = v3311;

    // 0x180adc07a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4125;

    // 0x180adc090: mov r15, rdi
    r15 = v5546;

    // 0x180adc09d: mov rbx, r14
    rbx = v5179;

    // 0x180adc0a0: xor rbx, rdi
    rbx = v5555;

    // 0x180adc0a7: mov rcx, rbx
    rcx = v5566;

    // 0x180adc0ae: mov r11, rbx
    r11 = v5566;

    // 0x180adc0b5: shr r11, cl
    r11 = v5581;

    // 0x180adc0c8: sub r11, r9
    r11 = t62;

    // 0x180adc0cb: sub r11, r13
    r11 = t63;

    // 0x180adc0d8: add rcx, r11
    rcx = t64;

    // 0x180adc0db: add rax, qword ptr [rbp - 0xb8]
    rax = t65;

    // 0x180adc0e2: add rax, r13
    rax = t66;

    // 0x180adc0ef: add rsi, rax
    rsi = t67;

    // 0x180adc0f6: mov r13, r15
    r13 = v5553;

    // 0x180adc0fd: add rsi, rcx
    rsi = v5673;

    // 0x180adc104: mov r10, qword ptr [rbp - 0x60]
    r10 = v3100;

    // 0x180adc108: mov r8, qword ptr [rbp - 0x68]
    r8 = v3046;

    // 0x180adc10c: sub r8, r10
    r8 = t68;

    // 0x180adc10f: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4269;

    // 0x180adc116: mov r12, r11
    r12 = v5729;

    // 0x180adc11d: lea r15, [r10 + r12]
    r15 = v5717;

    // 0x180adc121: mov r9, qword ptr [rbp - 0x28]
    r9 = v3074;

    // 0x180adc125: sub r9, r15
    r9 = t69;

    // 0x180adc128: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4482;

    // 0x180adc12f: mov rdi, rbx
    rdi = v5749;

    // 0x180adc132: imul rdi, r9
    rdi = v5741;

    // 0x180adc136: sub r8, r12
    r8 = v5721;

    // 0x180adc139: sub r8, rdi
    r8 = t70;

    // 0x180adc154: add rcx, r14
    rcx = v5779;

    // 0x180adc157: imul rcx, rbx
    rcx = v5781;

    // 0x180adc16f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4628;

    // 0x180adc17b: sub r14, rax
    r14 = v5804;

    // 0x180adc18b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5041;

    // 0x180adc18f: imul rax, rcx
    rax = v5849;

    // 0x180adc1ab: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5115;

    // 0x180adc1b2: imul rax, r14
    rax = t71;

    // 0x180adc1bd: mov rax, r14
    rax = v5903;

    // 0x180adc1c0: or rax, rcx
    rax = t72;

    // 0x180adc1c7: mov rcx, r8
    rcx = v5765;

    // 0x180adc1ce: mov r14, rsi
    r14 = v5822;

    // 0x180adc1d1: sub r9, rdi
    r9 = t73;

    // 0x180adc1d4: sub r9, rcx
    r9 = v5948;

    // 0x180adc1d7: add r15, rdi
    r15 = t74;

    // 0x180adc1da: sub rdx, r15
    rdx = t75;

    // 0x180adc1dd: imul r9, rax
    r9 = t76;

    // 0x180adc1e1: sub r8, rcx
    r8 = v5765;

    // 0x180adc1e4: sub r8, r9
    r8 = t77;

    // 0x180adc1e7: add rdi, r10
    rdi = t78;

    // 0x180adc1ea: add rdi, r12
    rdi = v6000;

    // 0x180adc1ed: sub rdx, r9
    rdx = t79;

    // 0x180adc1f0: sub rdx, rcx
    rdx = v6016;

    // 0x180adc1f3: add rdi, rcx
    rdi = v6008;

    // 0x180adc1f6: add rdi, r9
    rdi = t80;

    // 0x180adc1f9: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6024;

    // 0x180adc1fe: sub r8, rdx
    r8 = t81;

    // 0x180adc201: add rdi, rdx
    rdi = t82;

    // 0x180adc208: add rdi, r8
    rdi = v6060;

    // 0x180adc20b: mov rax, qword ptr [rbp - 0x88]
    rax = v2673;

    // 0x180adc212: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5698;

    // 0x180adc232: mov r9, rax
    r9 = v6116;

    // 0x180adc243: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2920;

    // 0x180adc247: lea rdx, [rcx + r15]
    rdx = t83;

    // 0x180adc24b: mov rdi, r11
    rdi = v5729;

    // 0x180adc252: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2941;

    // 0x180adc259: sub rsi, rdx
    rsi = v6149;

    // 0x180adc25c: add rsi, r15
    rsi = t84;

    // 0x180adc25f: mov rax, rsi
    rax = v6159;

    // 0x180adc262: imul rax, rbx
    rax = v6167;

    // 0x180adc266: mov r11, rbx
    r11 = v5749;

    // 0x180adc269: sub rcx, rdx
    rcx = v6139;

    // 0x180adc26c: sub rcx, rax
    rcx = t85;

    // 0x180adc26f: sub rsi, rax
    rsi = t86;

    // 0x180adc272: add rdx, r9
    rdx = v6124;

    // 0x180adc275: add rdx, rax
    rdx = t87;

    // 0x180adc278: add rcx, r15
    rcx = t88;

    // 0x180adc27b: mov rax, rcx
    rax = v6215;

    // 0x180adc282: mov r12, r14
    r12 = v5946;

    // 0x180adc285: sub rsi, rax
    rsi = v6191;

    // 0x180adc28f: sub rcx, rax
    rcx = v6215;

    // 0x180adc292: mov rbx, rcx
    rbx = v6250;

    // 0x180adc295: add rdx, rax
    rdx = v6207;

    // 0x180adc2a2: mov r13, qword ptr [rbp - 0x98]
    r13 = v3001;

    // 0x180adc2a9: add r13, rsi
    r13 = t89;

    // 0x180adc2ac: mov rax, rdi
    rax = v6143;

    // 0x180adc2af: mov r9, rdi
    r9 = v6143;

    // 0x180adc2b6: mov rdi, r13
    rdi = v6272;

    // 0x180adc2b9: mov r8, qword ptr [rbp - 0x40]
    r8 = v5506;

    // 0x180adc2bd: add r8, qword ptr [rbp - 0xa0]
    r8 = v2980;

    // 0x180adc2c4: sub r8, r9
    r8 = v6292;

    // 0x180adc2ca: mov r15, r8
    r15 = v6308;

    // 0x180adc2cd: mov rcx, r11
    rcx = v6173;

    // 0x180adc2d0: imul r15, r11
    r15 = v6316;

    // 0x180adc2d4: mov r13, r11
    r13 = v6173;

    // 0x180adc2d7: or r13, rax
    r13 = v6324;

    // 0x180adc2e8: mov r14, rax
    r14 = v6280;

    // 0x180adc2eb: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3087;

    // 0x180adc2ef: mov rax, qword ptr [rbp - 0xa8]
    rax = v3033;

    // 0x180adc2f6: sub rsi, rax
    rsi = t90;

    // 0x180adc301: add rax, r14
    rax = v6343;

    // 0x180adc308: sub r10, rax
    r10 = t91;

    // 0x180adc30b: imul rcx, r10
    rcx = v6387;

    // 0x180adc30f: sub rsi, r14
    rsi = v6345;

    // 0x180adc312: sub rsi, rcx
    rsi = t92;

    // 0x180adc315: mov rax, rsi
    rax = v6407;

    // 0x180adc318: mov r14, rsi
    r14 = v6407;

    // 0x180adc323: add rax, rcx
    rax = v6395;

    // 0x180adc326: sub r10, rax
    r10 = t93;

    // 0x180adc329: lea rax, [r9 + r15]
    rax = v6320;

    // 0x180adc32d: sub rdi, rax
    rdi = t94;

    // 0x180adc33e: sub r8, rdi
    r8 = v6475;

    // 0x180adc341: mov r12, qword ptr [rbp - 0x58]
    r12 = v5922;

    // 0x180adc349: imul r10, r12
    r10 = t95;

    // 0x180adc34d: or r12, qword ptr [rbp - 0x10]
    r12 = t96;

    // 0x180adc351: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6231;

    // 0x180adc358: imul rsi, r12
    rsi = t97;

    // 0x180adc35c: sub rbx, rsi
    rbx = t98;

    // 0x180adc35f: add rdx, rsi
    rdx = t99;

    // 0x180adc367: add rdx, rbx
    rdx = v6522;

    // 0x180adc36a: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2673;

    // 0x180adc375: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3400;

    // 0x180adc383: sub rdx, r9
    rdx = v6557;

    // 0x180adc389: sub rdx, rdi
    rdx = v6573;

    // 0x180adc38c: sub rdx, r8
    rdx = v6581;

    // 0x180adc38f: mov r9, rdx
    r9 = v6589;

    // 0x180adc3b7: mov r15, qword ptr [rbp - 0x98]
    r15 = v6452;

    // 0x180adc3be: sub r15, rdi
    r15 = v6627;

    // 0x180adc3c4: add rax, rdi
    rax = v6471;

    // 0x180adc3c7: sub r15, r8
    r15 = v6629;

    // 0x180adc3ca: add rax, r8
    rax = v6493;

    // 0x180adc3cd: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5381;

    // 0x180adc3d1: imul rdx, rsi
    rdx = v6601;

    // 0x180adc3d5: sub r15, rdx
    r15 = t100;

    // 0x180adc3d8: add rax, rdx
    rax = v6671;

    // 0x180adc3db: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5553;

    // 0x180adc3e3: add rax, r15
    rax = v6683;

    // 0x180adc3e6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2673;

    // 0x180adc3f4: mov rax, qword ptr [rbp - 0x120]
    rax = v3061;

    // 0x180adc405: add rax, rdi
    rax = t101;

    // 0x180adc408: add rax, qword ptr [rbp - 0xa0]
    rax = t102;

    // 0x180adc40f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4628;

    // 0x180adc413: or r13, rdi
    r13 = v6326;

    // 0x180adc416: or r13, r12
    r13 = t103;

    // 0x180adc419: or r13, rbx
    r13 = v6747;

    // 0x180adc41c: imul rax, r13
    rax = t104;

    // 0x180adc420: add rax, r9
    rax = t105;

    // 0x180adc42a: mov r12, rdx
    r12 = v6705;

    // 0x180adc42d: mov rax, qword ptr [rbp - 0x70]
    rax = v6368;

    // 0x180adc431: add rax, rcx
    rax = t106;

    // 0x180adc434: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5523;

    // 0x180adc438: sub rdx, rax
    rdx = t107;

    // 0x180adc43b: mov r8, qword ptr [rbp - 0x60]
    r8 = v6419;

    // 0x180adc43f: sub r14, r8
    r14 = v6417;

    // 0x180adc442: sub r14, r10
    r14 = t108;

    // 0x180adc445: add rcx, qword ptr [rbp - 0xa8]
    rcx = t109;

    // 0x180adc44c: add rcx, qword ptr [rbp - 0x80]
    rcx = v6824;

    // 0x180adc450: sub rdx, r10
    rdx = t110;

    // 0x180adc453: sub rdx, r8
    rdx = v6840;

    // 0x180adc456: add rcx, r8
    rcx = v6832;

    // 0x180adc459: add rcx, r10
    rcx = t111;

    // 0x180adc45c: imul rdx, rsi
    rdx = v6848;

    // 0x180adc460: sub r14, rdx
    r14 = t112;

    // 0x180adc463: add rcx, rdx
    rcx = t113;

    // 0x180adc46a: add rcx, r14
    rcx = v6884;

    // 0x180adc475: mov rax, qword ptr [rbp - 0x138]
    rax = v2840;

    // 0x180adc486: add rax, rcx
    rax = t114;

    // 0x180adc489: add rax, qword ptr [rbp - 0x130]
    rax = t115;

    // 0x180adc490: imul rax, r13
    rax = t116;

    // 0x180adc494: add rax, qword ptr [rbp - 0x78]
    rax = t117;

    // 0x180adc4a0: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4199;

    // 0x180adc4c9: or rcx, rbx
    rcx = v6691;

    // 0x180adc4d0: add rcx, qword ptr [rbp - 0x108]
    rcx = v4031;

    // 0x180adc4df: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4140;

    // 0x180adc4e6: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4699;

    // 0x180adc508: mov rdx, rcx
    rdx = v7054;

    // 0x180adc518: add rcx, rax
    rcx = v7066;

    // 0x180adc523: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5905;

    // 0x180adc52a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5874;

    // 0x180adc52e: sub rcx, rdx
    rcx = t118;

    // 0x180adc53b: add rax, rcx
    rax = t119;

    // 0x180adc53e: imul rax, rsi
    rax = v7107;

    // 0x180adc542: sub rcx, rax
    rcx = t120;

    // 0x180adc545: mov rsi, rcx
    rsi = v7119;

    // 0x180adc552: add rcx, rsi
    rcx = t121;

    // 0x180adc559: add r11, qword ptr [rbp - 0x118]
    r11 = v3059;

    // 0x180adc564: add r11, qword ptr [rbp - 0x68]
    r11 = v7151;

    // 0x180adc56c: add r11, rdx
    r11 = t122;

    // 0x180adc56f: add r11, rax
    r11 = t123;

    // 0x180adc572: add r11, rcx
    r11 = v7183;

    // 0x180adc57f: add rax, r11
    rax = t124;

    // 0x180adc582: add rax, qword ptr [rbp - 0x20]
    rax = t125;

    // 0x180adc58d: pop rbp
    rbp = v2057;

    // 0x1803c7b17: mov rsp, r12
    rsp = v6784;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6072;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6534;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6697;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6765;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6896;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6939;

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
    rax = v7009;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7259;

    // 0x18014a178: mov rax, rcx
    rax = v7257;

    // 0x18014a185: mov rsi, rcx
    rsi = v7257;

    // 0x18014a188: imul rsi, r11
    rsi = t126;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7365;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t127;

    // 0x18014a193: mov rcx, rsi
    rcx = v7365;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t128;

    // 0x18014a19a: shr rdx, cl
    rdx = t129;

    // 0x18014a19d: xor rdx, rsi
    rdx = t130;

    // 0x18014a1a0: imul rdx, r11
    rdx = t131;

    // 0x18014a1a4: xor rdx, rax
    rdx = t132;

    // 0x18014a1b1: imul rax, rdx
    rax = t133;

    // 0x18014a1bf: xor rcx, rax
    rcx = t134;

    // 0x18014a1d1: imul rdx, rax
    rdx = t135;

    // 0x18014a1df: xor rsi, rdx
    rsi = t136;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7420;

    // 0x18014a1ea: mov rax, r11
    rax = v7450;

    // 0x18014a1ed: mul r10
    rax = t137;
    rdx = t138;

    // 0x18014a1f0: div r8
    rax = t139;
    rdx = t140;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t141;
    *(uint8_t*)0x7fff001fee4e = t142;
    *(uint8_t*)0x7fff001fee4d = t143;
    *(uint8_t*)0x7fff001fee4c = t144;
    *(uint8_t*)0x7fff001fee4b = t145;
    *(uint8_t*)0x7fff001fee4a = t146;
    *(uint8_t*)0x7fff001fee49 = t147;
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
    *(uint8_t*)0x7fff001fee7f = t148;
    *(uint8_t*)0x7fff001fee7e = t149;
    *(uint8_t*)0x7fff001fee7d = t150;
    *(uint8_t*)0x7fff001fee7c = t151;
    *(uint8_t*)0x7fff001fee7b = t152;
    *(uint8_t*)0x7fff001fee7a = t153;
    *(uint8_t*)0x7fff001fee79 = t154;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t155;
    *(uint8_t*)0x7fff001fee26 = t156;
    *(uint8_t*)0x7fff001fee25 = t157;
    *(uint8_t*)0x7fff001fee24 = t158;
    *(uint8_t*)0x7fff001fee23 = t159;
    *(uint8_t*)0x7fff001fee22 = t160;
    *(uint8_t*)0x7fff001fee21 = t161;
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
    *(uint8_t*)0x7fff001feebf = t162;
    *(uint8_t*)0x7fff001feebe = t163;
    *(uint8_t*)0x7fff001feebd = t164;
    *(uint8_t*)0x7fff001feebc = t165;
    *(uint8_t*)0x7fff001feebb = t166;
    *(uint8_t*)0x7fff001feeba = t167;
    *(uint8_t*)0x7fff001feeb9 = t168;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t169;
    *(uint8_t*)0x7fff001feec6 = t170;
    *(uint8_t*)0x7fff001feec5 = t171;
    *(uint8_t*)0x7fff001feec4 = t172;
    *(uint8_t*)0x7fff001feec3 = t173;
    *(uint8_t*)0x7fff001feec2 = t174;
    *(uint8_t*)0x7fff001feec1 = t175;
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
    *(uint8_t*)0x7fff001feee7 = t176;
    *(uint8_t*)0x7fff001feee6 = t177;
    *(uint8_t*)0x7fff001feee5 = t178;
    *(uint8_t*)0x7fff001feee4 = t179;
    *(uint8_t*)0x7fff001feee3 = t180;
    *(uint8_t*)0x7fff001feee2 = t181;
    *(uint8_t*)0x7fff001feee1 = t182;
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
    *(uint8_t*)0x7fff001feeff = t183;
    *(uint8_t*)0x7fff001feefe = t184;
    *(uint8_t*)0x7fff001feefd = t185;
    *(uint8_t*)0x7fff001feefc = t186;
    *(uint8_t*)0x7fff001feefb = t187;
    *(uint8_t*)0x7fff001feefa = t188;
    *(uint8_t*)0x7fff001feef9 = t189;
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
    *(uint8_t*)0x7fff001fef0f = t190;
    *(uint8_t*)0x7fff001fef0e = t191;
    *(uint8_t*)0x7fff001fef0d = t192;
    *(uint8_t*)0x7fff001fef0c = t193;
    *(uint8_t*)0x7fff001fef0b = t194;
    *(uint8_t*)0x7fff001fef0a = t195;
    *(uint8_t*)0x7fff001fef09 = t196;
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
    *(uint8_t*)0x7fff001fef37 = t197;
    *(uint8_t*)0x7fff001fef36 = t198;
    *(uint8_t*)0x7fff001fef35 = t199;
    *(uint8_t*)0x7fff001fef34 = t200;
    *(uint8_t*)0x7fff001fef33 = t201;
    *(uint8_t*)0x7fff001fef32 = t202;
    *(uint8_t*)0x7fff001fef31 = t203;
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
    *(uint8_t*)0x7fff001fef67 = t204;
    *(uint8_t*)0x7fff001fef66 = t205;
    *(uint8_t*)0x7fff001fef65 = t206;
    *(uint8_t*)0x7fff001fef64 = t207;
    *(uint8_t*)0x7fff001fef63 = t208;
    *(uint8_t*)0x7fff001fef62 = t209;
    *(uint8_t*)0x7fff001fef61 = t210;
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
    *(uint8_t*)0x7fff001fef7f = t211;
    *(uint8_t*)0x7fff001fef7e = t212;
    *(uint8_t*)0x7fff001fef7d = t213;
    *(uint8_t*)0x7fff001fef7c = t214;
    *(uint8_t*)0x7fff001fef7b = t215;
    *(uint8_t*)0x7fff001fef7a = t216;
    *(uint8_t*)0x7fff001fef79 = t217;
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
    *(uint8_t*)0x7fff001fefbf = t218;
    *(uint8_t*)0x7fff001fefbe = t219;
    *(uint8_t*)0x7fff001fefbd = t220;
    *(uint8_t*)0x7fff001fefbc = t221;
    *(uint8_t*)0x7fff001fefbb = t222;
    *(uint8_t*)0x7fff001fefba = t223;
    *(uint8_t*)0x7fff001fefb9 = t224;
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

    // 0x1803acce2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816f0ad9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816f0aea: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180adb746: push rbp
    *(uint8_t*)0x7fff001fee37 = t218;
    *(uint8_t*)0x7fff001fee36 = t219;
    *(uint8_t*)0x7fff001fee35 = t220;
    *(uint8_t*)0x7fff001fee34 = t221;
    *(uint8_t*)0x7fff001fee33 = t222;
    *(uint8_t*)0x7fff001fee32 = t223;
    *(uint8_t*)0x7fff001fee31 = t224;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180adb759: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x180adb772: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x17cf75a473b7a2e5;

    // 0x180adb775: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180adb786: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x17cf75a473b7a2e6;

    // 0x180adb795: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t225;
    *(uint8_t*)0x7fff001fecfe = t226;
    *(uint8_t*)0x7fff001fecfd = t227;
    *(uint8_t*)0x7fff001fecfc = t228;
    *(uint8_t*)0x7fff001fecfb = t229;
    *(uint8_t*)0x7fff001fecfa = t230;
    *(uint8_t*)0x7fff001fecf9 = t231;
    *(uint64_t*)0x7fff001fecf8 = v2840;

    // 0x180adb7b7: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v2869;

    // 0x180adb7c7: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xf0;
    *(uint8_t*)0x7fff001fed06 = 0xae;
    *(uint8_t*)0x7fff001fed05 = 0x7d;
    *(uint8_t*)0x7fff001fed04 = 0x82;
    *(uint8_t*)0x7fff001fed03 = 0xe2;
    *(uint8_t*)0x7fff001fed02 = 0x62;
    *(uint8_t*)0x7fff001fed01 = 0xac;
    *(uint64_t*)0x7fff001fed00 = v2899;

    // 0x180adb7d6: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t232;
    *(uint8_t*)0x7fff001fedc6 = t233;
    *(uint8_t*)0x7fff001fedc5 = t234;
    *(uint8_t*)0x7fff001fedc4 = t235;
    *(uint8_t*)0x7fff001fedc3 = t236;
    *(uint8_t*)0x7fff001fedc2 = t237;
    *(uint8_t*)0x7fff001fedc1 = t238;
    *(uint64_t*)0x7fff001fedc0 = v2920;

    // 0x180adb7e5: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t239;
    *(uint8_t*)0x7fff001feda6 = t240;
    *(uint8_t*)0x7fff001feda5 = t241;
    *(uint8_t*)0x7fff001feda4 = t242;
    *(uint8_t*)0x7fff001feda3 = t243;
    *(uint8_t*)0x7fff001feda2 = t244;
    *(uint8_t*)0x7fff001feda1 = t245;
    *(uint64_t*)0x7fff001feda0 = v2941;

    // 0x180adb7f9: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x78;
    *(uint8_t*)0x7fff001fed0e = 0xa6;
    *(uint8_t*)0x7fff001fed0d = 0x48;
    *(uint8_t*)0x7fff001fed0c = 0x62;
    *(uint8_t*)0x7fff001fed0b = 0xd;
    *(uint8_t*)0x7fff001fed0a = 0xf;
    *(uint8_t*)0x7fff001fed09 = 0xc;
    *(uint64_t*)0x7fff001fed08 = v2962;

    // 0x180adb803: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x87;
    *(uint8_t*)0x7fff001fed96 = 0x59;
    *(uint8_t*)0x7fff001fed95 = 0x37;
    *(uint8_t*)0x7fff001fed94 = 0x9e;
    *(uint8_t*)0x7fff001fed93 = 0xf2;
    *(uint8_t*)0x7fff001fed92 = 0xd1;
    *(uint8_t*)0x7fff001fed91 = 0x3;
    *(uint64_t*)0x7fff001fed90 = v2980;

    // 0x180adb815: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t246;
    *(uint8_t*)0x7fff001fed9e = t247;
    *(uint8_t*)0x7fff001fed9d = t248;
    *(uint8_t*)0x7fff001fed9c = t249;
    *(uint8_t*)0x7fff001fed9b = t250;
    *(uint8_t*)0x7fff001fed9a = t251;
    *(uint8_t*)0x7fff001fed99 = t252;
    *(uint64_t*)0x7fff001fed98 = v3001;

    // 0x180adb820: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xc5;
    *(uint8_t*)0x7fff001fed7e = 0x3e;
    *(uint8_t*)0x7fff001fed7d = 0xfd;
    *(uint8_t*)0x7fff001fed7c = 0x1e;
    *(uint8_t*)0x7fff001fed7b = 0x89;
    *(uint8_t*)0x7fff001fed7a = 0x8a;
    *(uint8_t*)0x7fff001fed79 = 0x2e;
    *(uint64_t*)0x7fff001fed78 = v3020;

    // 0x180adb82c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t253;
    *(uint8_t*)0x7fff001fed8e = t254;
    *(uint8_t*)0x7fff001fed8d = t255;
    *(uint8_t*)0x7fff001fed8c = t256;
    *(uint8_t*)0x7fff001fed8b = t257;
    *(uint8_t*)0x7fff001fed8a = t258;
    *(uint8_t*)0x7fff001fed89 = t259;
    *(uint64_t*)0x7fff001fed88 = v3033;

    // 0x180adb838: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t260;
    *(uint8_t*)0x7fff001fedce = t261;
    *(uint8_t*)0x7fff001fedcd = t262;
    *(uint8_t*)0x7fff001fedcc = t263;
    *(uint8_t*)0x7fff001fedcb = t264;
    *(uint8_t*)0x7fff001fedca = t265;
    *(uint8_t*)0x7fff001fedc9 = t266;
    *(uint64_t*)0x7fff001fedc8 = v3046;

    // 0x180adb849: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t267;
    *(uint8_t*)0x7fff001fed16 = t268;
    *(uint8_t*)0x7fff001fed15 = t269;
    *(uint8_t*)0x7fff001fed14 = t270;
    *(uint8_t*)0x7fff001fed13 = t271;
    *(uint8_t*)0x7fff001fed12 = t272;
    *(uint8_t*)0x7fff001fed11 = t273;
    *(uint64_t*)0x7fff001fed10 = v3061;

    // 0x180adb858: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t274;
    *(uint8_t*)0x7fff001fee0e = t275;
    *(uint8_t*)0x7fff001fee0d = t276;
    *(uint8_t*)0x7fff001fee0c = t277;
    *(uint8_t*)0x7fff001fee0b = t278;
    *(uint8_t*)0x7fff001fee0a = t279;
    *(uint8_t*)0x7fff001fee09 = t280;
    *(uint64_t*)0x7fff001fee08 = v3074;

    // 0x180adb864: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t281;
    *(uint8_t*)0x7fff001fedb6 = t282;
    *(uint8_t*)0x7fff001fedb5 = t283;
    *(uint8_t*)0x7fff001fedb4 = t284;
    *(uint8_t*)0x7fff001fedb3 = t285;
    *(uint8_t*)0x7fff001fedb2 = t286;
    *(uint8_t*)0x7fff001fedb1 = t287;
    *(uint64_t*)0x7fff001fedb0 = v3087;

    // 0x180adb870: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t288;
    *(uint8_t*)0x7fff001fedd6 = t289;
    *(uint8_t*)0x7fff001fedd5 = t290;
    *(uint8_t*)0x7fff001fedd4 = t291;
    *(uint8_t*)0x7fff001fedd3 = t292;
    *(uint8_t*)0x7fff001fedd2 = t293;
    *(uint8_t*)0x7fff001fedd1 = t294;
    *(uint64_t*)0x7fff001fedd0 = v3100;

    // 0x180adb897: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3117;

    // 0x180adb8a1: cmp edx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180adb8bc: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180adb908: mov qword ptr [r8 + r11], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x8;
    *(uint64_t*)0x18 = v3277;

    // 0x180adb930: mov qword ptr [rdx + r11], rsi
    *(uint8_t*)0x7 = 0xc4;
    *(uint8_t*)0x6 = 0x22;
    *(uint8_t*)0x5 = 0x36;
    *(uint8_t*)0x4 = 0xe;
    *(uint8_t*)0x3 = 0xc6;
    *(uint8_t*)0x2 = 0xf5;
    *(uint8_t*)0x1 = 0x2;
    *(uint64_t*)0x0 = v3311;

    // 0x180adb937: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v3059;

    // 0x180adb972: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x27;
    *(uint8_t*)0x7fff001fed26 = 0xbd;
    *(uint8_t*)0x7fff001fed25 = 0x9c;
    *(uint8_t*)0x7fff001fed24 = 0x77;
    *(uint8_t*)0x7fff001fed23 = 0x48;
    *(uint8_t*)0x7fff001fed22 = 0xba;
    *(uint8_t*)0x7fff001fed21 = 0xb3;
    *(uint64_t*)0x7fff001fed20 = v3400;

    // 0x180adb99f: cmp rdi, r11
    *(bytes<0>*)<sym> = 0xba0e1093bc70346e;

    // 0x180adb9a6: mov qword ptr [r9 + rbx], r10
    *(uint8_t*)0x18032086f = 0x0;
    *(uint8_t*)0x18032086e = 0x0;
    *(uint8_t*)0x18032086d = 0x0;
    *(uint8_t*)0x18032086c = 0x0;
    *(uint8_t*)0x18032086b = 0x18;
    *(uint8_t*)0x18032086a = 0x2a;
    *(uint8_t*)0x180320869 = 0x30;
    *(uint64_t*)0x180320868 = v3420;

    // 0x180adb9ce: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3454;

    // 0x180adb9de: cmp rdi, r10
    *(bytes<0>*)<sym> = 0x508aadf08e9d18ee;

    // 0x180adba09: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3528;

    // 0x180adba8c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t295;
    *(uint8_t*)0x7fff001fee1e = t296;
    *(uint8_t*)0x7fff001fee1d = t297;
    *(uint8_t*)0x7fff001fee1c = t298;
    *(uint8_t*)0x7fff001fee1b = t299;
    *(uint8_t*)0x7fff001fee1a = t300;
    *(uint8_t*)0x7fff001fee19 = t301;
    *(uint64_t*)0x7fff001fee18 = v3731;

    // 0x180adbb8a: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0xd7;
    *(uint8_t*)0x7fff001fed36 = 0xc5;
    *(uint8_t*)0x7fff001fed35 = 0x71;
    *(uint8_t*)0x7fff001fed34 = 0xe4;
    *(uint8_t*)0x7fff001fed33 = 0x7b;
    *(uint8_t*)0x7fff001fed32 = 0x2e;
    *(uint8_t*)0x7fff001fed31 = 0xc;
    *(uint64_t*)0x7fff001fed30 = v4011;

    // 0x180adbb9e: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0xe3;
    *(uint8_t*)0x7fff001fed2a = 0x5;
    *(uint8_t*)0x7fff001fed29 = 0xa1;
    *(uint64_t*)0x7fff001fed28 = v4031;

    // 0x180adbba8: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2838;

    // 0x180adbbbe: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4083;

    // 0x180adbbc9: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4110;

    // 0x180adbbd1: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t302;
    *(uint8_t*)0x7fff001fedee = t303;
    *(uint8_t*)0x7fff001feded = t304;
    *(uint8_t*)0x7fff001fedec = t305;
    *(uint8_t*)0x7fff001fedeb = t306;
    *(uint8_t*)0x7fff001fedea = t307;
    *(uint8_t*)0x7fff001fede9 = t308;
    *(uint64_t*)0x7fff001fede8 = v4125;

    // 0x180adbbd8: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xae;
    *(uint8_t*)0x7fff001fed3e = 0xb2;
    *(uint8_t*)0x7fff001fed3d = 0x58;
    *(uint8_t*)0x7fff001fed3c = 0xcd;
    *(uint8_t*)0x7fff001fed3b = 0xd0;
    *(uint8_t*)0x7fff001fed3a = 0x55;
    *(uint8_t*)0x7fff001fed39 = 0x14;
    *(uint64_t*)0x7fff001fed38 = v4140;

    // 0x180adbc00: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x180adbc39: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xca7fef7689374bdd;

    // 0x180adbc4a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4269;

    // 0x180adbd01: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4482;

    // 0x180adbd2d: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4199;

    // 0x180adbd56: mov qword ptr [rcx + r9], r11
    *(uint8_t*)0x180320877 = 0x0;
    *(uint8_t*)0x180320876 = 0x0;
    *(uint8_t*)0x180320875 = 0x0;
    *(uint8_t*)0x180320874 = 0x0;
    *(uint8_t*)0x180320873 = 0xe3;
    *(uint8_t*)0x180320872 = 0x5;
    *(uint8_t*)0x180320871 = 0xa1;
    *(uint64_t*)0x180320870 = v4073;

    // 0x180adbd71: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5aed4b9ebeabd031;

    // 0x180adbd85: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4628;

    // 0x180adbdb8: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x4f;
    *(uint8_t*)0x7fff001fed4e = 0x97;
    *(uint8_t*)0x7fff001fed4d = 0xf8;
    *(uint8_t*)0x7fff001fed4c = 0x23;
    *(uint8_t*)0x7fff001fed4b = 0x13;
    *(uint8_t*)0x7fff001fed4a = 0x4e;
    *(uint8_t*)0x7fff001fed49 = 0x3f;
    *(uint64_t*)0x7fff001fed48 = v4699;

    // 0x180adbee0: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5041;

    // 0x180adbf15: and edx, r14d
    *(bytes<0>*)<sym> = t309;

    // 0x180adbf18: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t310;
    *(uint8_t*)0x7fff001fed56 = t311;
    *(uint8_t*)0x7fff001fed55 = t312;
    *(uint8_t*)0x7fff001fed54 = t313;
    *(uint8_t*)0x7fff001fed53 = t314;
    *(uint8_t*)0x7fff001fed52 = t315;
    *(uint8_t*)0x7fff001fed51 = t316;
    *(uint64_t*)0x7fff001fed50 = v5115;

    // 0x180adbfe8: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0xc5;

    // 0x180adbff7: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5381;

    // 0x180adc055: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x248030d75571ea42;

    // 0x180adc063: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5506;

    // 0x180adc076: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xc4;
    *(uint8_t*)0x7fff001fede6 = 0x22;
    *(uint8_t*)0x7fff001fede5 = 0x36;
    *(uint8_t*)0x7fff001fede4 = 0xe;
    *(uint8_t*)0x7fff001fede3 = 0xc6;
    *(uint8_t*)0x7fff001fede2 = 0xf5;
    *(uint8_t*)0x7fff001fede1 = 0x2;
    *(uint64_t*)0x7fff001fede0 = v5523;

    // 0x180adc0f9: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5553;

    // 0x180adc100: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t317;
    *(uint8_t*)0x7fff001fee16 = t318;
    *(uint8_t*)0x7fff001fee15 = t319;
    *(uint8_t*)0x7fff001fee14 = t320;
    *(uint8_t*)0x7fff001fee13 = t321;
    *(uint8_t*)0x7fff001fee12 = t322;
    *(uint8_t*)0x7fff001fee11 = t323;
    *(uint64_t*)0x7fff001fee10 = v5698;

    // 0x180adc15b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xec;
    *(uint8_t*)0x7fff001fee0e = 0xa3;
    *(uint8_t*)0x7fff001fee0d = 0x94;
    *(uint8_t*)0x7fff001fee0c = 0xc6;
    *(uint8_t*)0x7fff001fee0b = 0x21;
    *(uint8_t*)0x7fff001fee0a = 0xde;
    *(uint8_t*)0x7fff001fee09 = 0x3a;
    *(uint64_t*)0x7fff001fee08 = v5789;

    // 0x180adc177: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5824;

    // 0x180adc193: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xe4;
    *(uint8_t*)0x7fff001fedee = 0x79;
    *(uint8_t*)0x7fff001feded = 0xee;
    *(uint8_t*)0x7fff001fedec = 0xe1;
    *(uint8_t*)0x7fff001fedeb = 0xb5;
    *(uint8_t*)0x7fff001fedea = 0x55;
    *(uint8_t*)0x7fff001fede9 = 0x97;
    *(uint64_t*)0x7fff001fede8 = v5859;

    // 0x180adc19a: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x2e;
    *(uint8_t*)0x7fff001fedfe = 0xe2;
    *(uint8_t*)0x7fff001fedfd = 0x7c;
    *(uint8_t*)0x7fff001fedfc = 0x58;
    *(uint8_t*)0x7fff001fedfb = 0x28;
    *(uint8_t*)0x7fff001fedfa = 0xcc;
    *(uint8_t*)0x7fff001fedf9 = 0x2d;
    *(uint64_t*)0x7fff001fedf8 = v5874;

    // 0x180adc1b6: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t324;
    *(uint8_t*)0x7fff001fed6e = t325;
    *(uint8_t*)0x7fff001fed6d = t326;
    *(uint8_t*)0x7fff001fed6c = t327;
    *(uint8_t*)0x7fff001fed6b = t328;
    *(uint8_t*)0x7fff001fed6a = t329;
    *(uint8_t*)0x7fff001fed69 = t330;
    *(uint64_t*)0x7fff001fed68 = v5905;

    // 0x180adc1c3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t331;
    *(uint8_t*)0x7fff001fedde = t332;
    *(uint8_t*)0x7fff001feddd = t333;
    *(uint8_t*)0x7fff001feddc = t334;
    *(uint8_t*)0x7fff001feddb = t335;
    *(uint8_t*)0x7fff001fedda = t336;
    *(uint8_t*)0x7fff001fedd9 = t337;
    *(uint64_t*)0x7fff001fedd8 = v5922;

    // 0x180adc216: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t338;
    *(uint8_t*)0x7fff001fee46 = t339;
    *(uint8_t*)0x7fff001fee45 = t340;
    *(uint8_t*)0x7fff001fee44 = t341;
    *(uint8_t*)0x7fff001fee43 = t342;
    *(uint8_t*)0x7fff001fee42 = t343;
    *(uint8_t*)0x7fff001fee41 = t344;
    *(uint64_t*)0x7fff001fee40 = v6082;

    // 0x180adc219: mov qword ptr [rax + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t345;
    *(uint8_t*)0x7fff001fee7e = t346;
    *(uint8_t*)0x7fff001fee7d = t347;
    *(uint8_t*)0x7fff001fee7c = t348;
    *(uint8_t*)0x7fff001fee7b = t349;
    *(uint8_t*)0x7fff001fee7a = t350;
    *(uint8_t*)0x7fff001fee79 = t351;
    *(uint64_t*)0x7fff001fee78 = v6072;

    // 0x180adc235: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x43;
    *(uint8_t*)0x7fff001fedbe = 0x9e;
    *(uint8_t*)0x7fff001fedbd = 0x24;
    *(uint8_t*)0x7fff001fedbc = 0xcc;
    *(uint8_t*)0x7fff001fedbb = 0x59;
    *(uint8_t*)0x7fff001fedba = 0x48;
    *(uint8_t*)0x7fff001fedb9 = 0xe8;
    *(uint64_t*)0x7fff001fedb8 = v6116;

    // 0x180adc288: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t352;
    *(uint8_t*)0x7fff001feda6 = t353;
    *(uint8_t*)0x7fff001feda5 = t354;
    *(uint8_t*)0x7fff001feda4 = t355;
    *(uint8_t*)0x7fff001feda3 = t356;
    *(uint8_t*)0x7fff001feda2 = t357;
    *(uint8_t*)0x7fff001feda1 = t358;
    *(uint64_t*)0x7fff001feda0 = v6231;

    // 0x180adc2fd: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6353;

    // 0x180adc304: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t359;
    *(uint8_t*)0x7fff001fedc6 = t360;
    *(uint8_t*)0x7fff001fedc5 = t361;
    *(uint8_t*)0x7fff001fedc4 = t362;
    *(uint8_t*)0x7fff001fedc3 = t363;
    *(uint8_t*)0x7fff001fedc2 = t364;
    *(uint8_t*)0x7fff001fedc1 = t365;
    *(uint64_t*)0x7fff001fedc0 = v6368;

    // 0x180adc31f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6419;

    // 0x180adc330: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t366;
    *(uint8_t*)0x7fff001fed9e = t367;
    *(uint8_t*)0x7fff001fed9d = t368;
    *(uint8_t*)0x7fff001fed9c = t369;
    *(uint8_t*)0x7fff001fed9b = t370;
    *(uint8_t*)0x7fff001fed9a = t371;
    *(uint8_t*)0x7fff001fed99 = t372;
    *(uint64_t*)0x7fff001fed98 = v6452;

    // 0x180adc371: mov qword ptr [rbx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t373;
    *(uint8_t*)0x7fff001feebe = t374;
    *(uint8_t*)0x7fff001feebd = t375;
    *(uint8_t*)0x7fff001feebc = t376;
    *(uint8_t*)0x7fff001feebb = t377;
    *(uint8_t*)0x7fff001feeba = t378;
    *(uint8_t*)0x7fff001feeb9 = t379;
    *(uint64_t*)0x7fff001feeb8 = v6534;

    // 0x180adc3ed: mov qword ptr [rdx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x18;
    *(uint8_t*)0x7fff001feec2 = 0x2a;
    *(uint8_t*)0x7fff001feec1 = 0x30;
    *(uint64_t*)0x7fff001feec0 = v6697;

    // 0x180adc423: mov qword ptr [rdx + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t380;
    *(uint8_t*)0x7fff001feee6 = t381;
    *(uint8_t*)0x7fff001feee5 = t382;
    *(uint8_t*)0x7fff001feee4 = t383;
    *(uint8_t*)0x7fff001feee3 = t384;
    *(uint8_t*)0x7fff001feee2 = t385;
    *(uint8_t*)0x7fff001feee1 = t386;
    *(uint64_t*)0x7fff001feee0 = v6765;

    // 0x180adc46d: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t387;
    *(uint8_t*)0x7fff001fef0e = t388;
    *(uint8_t*)0x7fff001fef0d = t389;
    *(uint8_t*)0x7fff001fef0c = t390;
    *(uint8_t*)0x7fff001fef0b = t391;
    *(uint8_t*)0x7fff001fef0a = t392;
    *(uint8_t*)0x7fff001fef09 = t393;
    *(uint64_t*)0x7fff001fef08 = v6896;

    // 0x180adc498: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t394;
    *(uint8_t*)0x7fff001fef36 = t395;
    *(uint8_t*)0x7fff001fef35 = t396;
    *(uint8_t*)0x7fff001fef34 = t397;
    *(uint8_t*)0x7fff001fef33 = t398;
    *(uint8_t*)0x7fff001fef32 = t399;
    *(uint8_t*)0x7fff001fef31 = t400;
    *(uint64_t*)0x7fff001fef30 = v6939;

    // 0x180adc4d7: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xe3;
    *(uint8_t*)0x7fff001fefb2 = 0x5;
    *(uint8_t*)0x7fff001fefb1 = 0xa1;
    *(uint64_t*)0x7fff001fefb0 = v7009;

    // 0x180adc51b: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x6a;
    *(uint8_t*)0x7fff001fefde = 0x4;
    *(uint8_t*)0x7fff001fefdd = 0x64;
    *(uint8_t*)0x7fff001fefdc = 0x80;
    *(uint8_t*)0x7fff001fefdb = 0x5;
    *(uint8_t*)0x7fff001fefda = 0xd7;
    *(uint8_t*)0x7fff001fefd9 = 0x3d;
    *(uint64_t*)0x7fff001fefd8 = v7074;

    // 0x1803c7b1a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x7b;
    *(uint64_t*)0x7fff001fee38 = 0x1803c7b1f;

    // 0x1803c7b27: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x7b;
    *(uint64_t*)0x7fff001feff8 = 0x1803c7b2c;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t401;
    *(uint8_t*)0x7fff001feff6 = t402;
    *(uint8_t*)0x7fff001feff5 = t403;
    *(uint8_t*)0x7fff001feff4 = t404;
    *(uint8_t*)0x7fff001feff3 = t405;
    *(uint8_t*)0x7fff001feff2 = t406;
    *(uint8_t*)0x7fff001feff1 = t407;
    *(uint64_t*)0x7fff001feff0 = v7285;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t408;
    *(uint8_t*)0x7fff001fefee = t409;
    *(uint8_t*)0x7fff001fefed = t410;
    *(uint8_t*)0x7fff001fefec = t411;
    *(uint8_t*)0x7fff001fefeb = t412;
    *(uint8_t*)0x7fff001fefea = t413;
    *(uint8_t*)0x7fff001fefe9 = t414;
    *(uint64_t*)0x7fff001fefe8 = v7243;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t415;
    *(uint8_t*)0x7fff001fefe6 = t416;
    *(uint8_t*)0x7fff001fefe5 = t417;
    *(uint8_t*)0x7fff001fefe4 = t418;
    *(uint8_t*)0x7fff001fefe3 = t419;
    *(uint8_t*)0x7fff001fefe2 = t420;
    *(uint8_t*)0x7fff001fefe1 = t421;
    *(uint64_t*)0x7fff001fefe0 = v7277;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7271;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t422;
```
