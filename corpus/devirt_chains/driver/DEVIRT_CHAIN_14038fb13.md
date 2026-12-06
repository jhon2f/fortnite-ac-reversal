# Devirtualized pseudocode — chain driver_14038fb13

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038fb13` |
| seed | `0x8b04c870b95831c9` |
| insns_emulated | `3473` |
| expected_insns | `989` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9c571344764d8770` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 967 |
| raw mem_writes | 5982 |
| stmts after lifting | 2253 |
| constant-only writes before fold | 1338 |
| constant-only writes after fold  | 1338 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 734 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0xf31931142fbf666e
   rcx = 0x582ea9aa77e8898c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x9c571344764d8772
```

## CSE common sub-expressions

```
    t1 = (v5760 ^ v5756)
    t2 = (v5762 * v5756)
    t3 = (v5773 >> 0x3c)
    t4 = (v5782 >> 0x20)
    t5 = (v5784 >> (zext<64>(extract<7:0>(v5775)) & 0x3f))
    t6 = (v5791 ^ v5769)
    t7 = (v5807 ^ v5805)
    t8 = (v5809 * v5805)
    t9 = (v5820 >> 0x3c)
   t10 = (v5829 >> 0x20)
   t11 = (v5831 >> (zext<64>(extract<7:0>(v5822)) & 0x3f))
   t12 = (v5798 * v5756)
   t13 = (v5838 ^ v5816)
   t14 = (v5849 * v5805)
   t15 = (v5845 ^ v5856)
   t16 = (v5869 ^ v5867)
   t17 = (v5871 * v5867)
   t18 = (v5882 >> 0x3c)
   t19 = (v5891 >> 0x20)
   t20 = (v5893 >> (zext<64>(extract<7:0>(v5884)) & 0x3f))
   t21 = (v5907 ^ v5860)
   t22 = (v5900 ^ v5878)
   t23 = (v5916 * v5867)
   t24 = (v5923 ^ v5856)
   t25 = (v5934 ^ v5927)
   t26 = (v5936 | v5909)
   t27 = (v5952 ^ v5950)
   t28 = (v5954 * v5950)
   t29 = (v5965 >> 0x3c)
   t30 = (v5974 >> 0x20)
   t31 = (v5976 >> (zext<64>(extract<7:0>(v5967)) & 0x3f))
   t32 = (v5983 ^ v5961)
   t33 = (v5990 * v5950)
   t34 = (v5997 ^ v5856)
   t35 = (v6008 ^ v6001)
   t36 = (v6010 | v5943)
   t37 = concat(0x0, ((v6110 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v6116)
   t39 = (v6139 ^ v6137)
   t40 = (v6141 * v6137)
   t41 = (v6152 >> 0x3c)
   t42 = (v6161 >> 0x20)
   t43 = (v6163 >> (zext<64>(extract<7:0>(v6154)) & 0x3f))
   t44 = (v6170 ^ v6148)
   t45 = (v6177 * v6137)
   t46 = (v6184 ^ v5856)
   t47 = (v6188 - v5269)
   t48 = (v6203 - v6017)
   t49 = (v6211 - v6059)
   t50 = (v6235 + v6227)
   t51 = (v6237 * v6124)
   t52 = (v6279 + v6287)
   t53 = (v6310 & v5758)
   t54 = (v6314 + v6314)
   t55 = (v5758 + v6329)
   t56 = (v6331 - v6321)
   t57 = (v6333 & v6419)
   t58 = (v6428 >> 0x26)
   t59 = (v6437 >> 0x25)
   t60 = zext<?>(v6446)
   t61 = zext<?>(v6462)
   t62 = (v6335 & v6419)
   t63 = zext<?>(v6486)
   t64 = zext<?>(v6495)
   t65 = (v6496 << 0x26)
   t66 = (v6504 | v6471)
   t67 = (v6518 - v6415)
   t68 = (v6536 - v6415)
   t69 = (v6526 + v6548)
   t70 = (v6538 - v6548)
   t71 = (v6560 * v6570)
   t72 = (v6577 + v6552)
   t73 = -(v6615)
   t74 = (v6615 + v6627)
   t75 = -(v6631)
   t76 = (v6671 + v6695)
   t77 = (v6687 + v6695)
   t78 = (v6570 | v6546)
   t79 = -(v6707)
   t80 = (v6722 * v6715)
   t81 = (v6730 + v6699)
   t82 = (v6751 - v6744)
   t83 = (v6761 + v6753)
   t84 = (v6842 | v6393)
   t85 = (v6849 | v6827)
   t86 = (v6763 * v6863)
   t87 = (v6810 + v6870)
   t88 = (v6882 * v6863)
   t89 = (v6888 + v6884)
   t90 = (v6890 * v2987)
   t91 = (v7024 - v6312)
   t92 = (v7026 * v6863)
   t93 = (v7034 + v6312)
   t94 = (v7066 * v7048)
   t95 = (v7090 - v7098)
   t96 = (v7110 * v6715)
   t97 = (v7118 + v7102)
   t98 = (v7139 - v7048)
   t99 = (v7295 * v7141)
  t100 = (v7302 + v7048)
  t101 = (v7325 * v6863)
  t102 = (v7331 + v7327)
  t103 = (v7333 * v3054)
  t104 = (v7383 - v7379)
  t105 = (v7399 + v7391)
  t106 = (v7369 - v7379)
  t107 = (v7409 + v7421)
  t108 = (v7411 - v7421)
  t109 = (v7433 * v6570)
  t110 = (v7441 + v7425)
  t111 = (v7715 * v6117)
  t112 = (v7767 + v7723)
  t113 = (v7783 + v7775)
  t114 = (v7785 + v6291)
  t115 = (v7955 * v7953)
  t116 = (v7961 >> 0x20)
  t117 = (v7970 >> 0x3c)
  t118 = (v7963 >> (zext<64>(extract<7:0>(v7972)) & 0x3f))
  t119 = (v7979 ^ v7957)
  t120 = (v7986 * v7953)
  t121 = (v7993 ^ v7951)
  t122 = (v8004 * v7997)
  t123 = (v8010 ^ v7951)
  t124 = (v8012 ^ v8006)
  t125 = (v8026 * v7997)
  t126 = (v8032 ^ v8028)
  t127 = (v8041 * v7997)
  t128 = (v8047 - v8043)
  t129 = extract<63:56>(v2048)
  t130 = extract<55:48>(v2048)
  t131 = extract<47:40>(v2048)
  t132 = extract<39:32>(v2048)
  t133 = extract<31:24>(v2048)
  t134 = extract<23:16>(v2048)
  t135 = extract<15:8>(v2048)
  t136 = extract<63:56>(v2050)
  t137 = extract<55:48>(v2050)
  t138 = extract<47:40>(v2050)
  t139 = extract<39:32>(v2050)
  t140 = extract<31:24>(v2050)
  t141 = extract<23:16>(v2050)
  t142 = extract<15:8>(v2050)
  t143 = extract<63:56>(v2054)
  t144 = extract<55:48>(v2054)
  t145 = extract<47:40>(v2054)
  t146 = extract<39:32>(v2054)
  t147 = extract<31:24>(v2054)
  t148 = extract<23:16>(v2054)
  t149 = extract<15:8>(v2054)
  t150 = extract<63:56>(v2058)
  t151 = extract<55:48>(v2058)
  t152 = extract<47:40>(v2058)
  t153 = extract<39:32>(v2058)
  t154 = extract<31:24>(v2058)
  t155 = extract<23:16>(v2058)
  t156 = extract<15:8>(v2058)
  t157 = extract<63:56>(v2056)
  t158 = extract<55:48>(v2056)
  t159 = extract<47:40>(v2056)
  t160 = extract<39:32>(v2056)
  t161 = extract<31:24>(v2056)
  t162 = extract<23:16>(v2056)
  t163 = extract<15:8>(v2056)
  t164 = extract<63:56>(v2051)
  t165 = extract<55:48>(v2051)
  t166 = extract<47:40>(v2051)
  t167 = extract<39:32>(v2051)
  t168 = extract<31:24>(v2051)
  t169 = extract<23:16>(v2051)
  t170 = extract<15:8>(v2051)
  t171 = extract<63:56>(v2053)
  t172 = extract<55:48>(v2053)
  t173 = extract<47:40>(v2053)
  t174 = extract<39:32>(v2053)
  t175 = extract<31:24>(v2053)
  t176 = extract<23:16>(v2053)
  t177 = extract<15:8>(v2053)
  t178 = extract<63:56>(v2055)
  t179 = extract<55:48>(v2055)
  t180 = extract<47:40>(v2055)
  t181 = extract<39:32>(v2055)
  t182 = extract<31:24>(v2055)
  t183 = extract<23:16>(v2055)
  t184 = extract<15:8>(v2055)
  t185 = extract<63:56>(v2057)
  t186 = extract<55:48>(v2057)
  t187 = extract<47:40>(v2057)
  t188 = extract<39:32>(v2057)
  t189 = extract<31:24>(v2057)
  t190 = extract<23:16>(v2057)
  t191 = extract<15:8>(v2057)
  t192 = extract<63:56>(v2403)
  t193 = extract<55:48>(v2403)
  t194 = extract<47:40>(v2403)
  t195 = extract<39:32>(v2403)
  t196 = extract<31:24>(v2403)
  t197 = extract<23:16>(v2403)
  t198 = extract<15:8>(v2403)
  t199 = extract<63:56>(v2059)
  t200 = extract<55:48>(v2059)
  t201 = extract<47:40>(v2059)
  t202 = extract<39:32>(v2059)
  t203 = extract<31:24>(v2059)
  t204 = extract<23:16>(v2059)
  t205 = extract<15:8>(v2059)
  t206 = extract<63:56>(v2049)
  t207 = extract<55:48>(v2049)
  t208 = extract<47:40>(v2049)
  t209 = extract<39:32>(v2049)
  t210 = extract<31:24>(v2049)
  t211 = extract<23:16>(v2049)
  t212 = extract<15:8>(v2049)
  t213 = extract<63:56>(v2805)
  t214 = extract<55:48>(v2805)
  t215 = extract<47:40>(v2805)
  t216 = extract<39:32>(v2805)
  t217 = extract<31:24>(v2805)
  t218 = extract<23:16>(v2805)
  t219 = extract<15:8>(v2805)
  t220 = extract<63:56>(v2888)
  t221 = extract<55:48>(v2888)
  t222 = extract<47:40>(v2888)
  t223 = extract<39:32>(v2888)
  t224 = extract<31:24>(v2888)
  t225 = extract<23:16>(v2888)
  t226 = extract<15:8>(v2888)
  t227 = extract<63:56>(v2974)
  t228 = extract<55:48>(v2974)
  t229 = extract<47:40>(v2974)
  t230 = extract<39:32>(v2974)
  t231 = extract<31:24>(v2974)
  t232 = extract<23:16>(v2974)
  t233 = extract<15:8>(v2974)
  t234 = extract<63:56>(v3015)
  t235 = extract<55:48>(v3015)
  t236 = extract<47:40>(v3015)
  t237 = extract<39:32>(v3015)
  t238 = extract<31:24>(v3015)
  t239 = extract<23:16>(v3015)
  t240 = extract<15:8>(v3015)
  t241 = extract<63:56>(v3028)
  t242 = extract<55:48>(v3028)
  t243 = extract<47:40>(v3028)
  t244 = extract<39:32>(v3028)
  t245 = extract<31:24>(v3028)
  t246 = extract<23:16>(v3028)
  t247 = extract<15:8>(v3028)
  t248 = extract<63:56>(v3041)
  t249 = extract<55:48>(v3041)
  t250 = extract<47:40>(v3041)
  t251 = extract<39:32>(v3041)
  t252 = extract<31:24>(v3041)
  t253 = extract<23:16>(v3041)
  t254 = extract<15:8>(v3041)
  t255 = extract<63:56>(v3054)
  t256 = extract<55:48>(v3054)
  t257 = extract<47:40>(v3054)
  t258 = extract<39:32>(v3054)
  t259 = extract<31:24>(v3054)
  t260 = extract<23:16>(v3054)
  t261 = extract<15:8>(v3054)
  t262 = extract<63:56>(v3067)
  t263 = extract<55:48>(v3067)
  t264 = extract<47:40>(v3067)
  t265 = extract<39:32>(v3067)
  t266 = extract<31:24>(v3067)
  t267 = extract<23:16>(v3067)
  t268 = extract<15:8>(v3067)
  t269 = (extract<31:0>(v6114) & 0x1)
  t270 = extract<63:56>(v6117)
  t271 = extract<55:48>(v6117)
  t272 = extract<47:40>(v6117)
  t273 = extract<39:32>(v6117)
  t274 = extract<31:24>(v6116)
  t275 = extract<23:16>(v6116)
  t276 = extract<15:8>(v6116)
  t277 = extract<63:56>(v6291)
  t278 = extract<55:48>(v6291)
  t279 = extract<47:40>(v6291)
  t280 = extract<39:32>(v6291)
  t281 = extract<31:24>(v6291)
  t282 = extract<23:16>(v6291)
  t283 = extract<15:8>(v6291)
  t284 = (extract<31:0>(v6439) & 0xeb2a61)
  t285 = (v6421 - v6329)
  t286 = (extract<31:0>(v6430) + zext<?>(v6456))
  t287 = (v6421 - v6471)
  t288 = (v6462 - (v6446 + zext<?>(v6480)))
  t289 = (v6486 + 0x759530)
  t290 = extract<63:56>(v6570)
  t291 = extract<55:48>(v6570)
  t292 = extract<47:40>(v6570)
  t293 = extract<39:32>(v6570)
  t294 = extract<63:56>(v6592)
  t295 = extract<55:48>(v6592)
  t296 = extract<47:40>(v6592)
  t297 = extract<39:32>(v6592)
  t298 = extract<31:24>(v6592)
  t299 = extract<23:16>(v6592)
  t300 = extract<15:8>(v6592)
  t301 = extract<63:56>(v7158)
  t302 = extract<55:48>(v7158)
  t303 = extract<47:40>(v7158)
  t304 = extract<39:32>(v7158)
  t305 = extract<31:24>(v7158)
  t306 = extract<23:16>(v7158)
  t307 = extract<15:8>(v7158)
  t308 = extract<63:56>(v7171)
  t309 = extract<55:48>(v7171)
  t310 = extract<47:40>(v7171)
  t311 = extract<39:32>(v7171)
  t312 = extract<31:24>(v7171)
  t313 = extract<23:16>(v7171)
  t314 = extract<15:8>(v7171)
  t315 = extract<63:56>(v6734)
  t316 = extract<55:48>(v6734)
  t317 = extract<47:40>(v6734)
  t318 = extract<39:32>(v6734)
  t319 = extract<31:24>(v6734)
  t320 = extract<23:16>(v6734)
  t321 = extract<15:8>(v6734)
  t322 = extract<63:56>(v6874)
  t323 = extract<55:48>(v6874)
  t324 = extract<47:40>(v6874)
  t325 = extract<39:32>(v6874)
  t326 = extract<31:24>(v6874)
  t327 = extract<23:16>(v6874)
  t328 = extract<15:8>(v6874)
  t329 = extract<63:56>(v6898)
  t330 = extract<55:48>(v6898)
  t331 = extract<47:40>(v6898)
  t332 = extract<39:32>(v6898)
  t333 = extract<31:24>(v6898)
  t334 = extract<23:16>(v6898)
  t335 = extract<15:8>(v6898)
  t336 = extract<63:56>(v7046)
  t337 = extract<55:48>(v7046)
  t338 = extract<47:40>(v7046)
  t339 = extract<39:32>(v7046)
  t340 = extract<31:24>(v7046)
  t341 = extract<23:16>(v7046)
  t342 = extract<15:8>(v7046)
  t343 = extract<63:56>(v7122)
  t344 = extract<55:48>(v7122)
  t345 = extract<47:40>(v7122)
  t346 = extract<39:32>(v7122)
  t347 = extract<31:24>(v7122)
  t348 = extract<23:16>(v7122)
  t349 = extract<15:8>(v7122)
  t350 = extract<63:56>(v7306)
  t351 = extract<55:48>(v7306)
  t352 = extract<47:40>(v7306)
  t353 = extract<39:32>(v7306)
  t354 = extract<31:24>(v7306)
  t355 = extract<23:16>(v7306)
  t356 = extract<15:8>(v7306)
  t357 = extract<63:56>(v7341)
  t358 = extract<55:48>(v7341)
  t359 = extract<47:40>(v7341)
  t360 = extract<39:32>(v7341)
  t361 = extract<31:24>(v7341)
  t362 = extract<23:16>(v7341)
  t363 = extract<15:8>(v7341)
  t364 = extract<63:56>(v7445)
  t365 = extract<55:48>(v7445)
  t366 = extract<47:40>(v7445)
  t367 = extract<39:32>(v7445)
  t368 = extract<31:24>(v7445)
  t369 = extract<23:16>(v7445)
  t370 = extract<15:8>(v7445)
  t371 = extract<63:56>(v7847)
  t372 = extract<55:48>(v7847)
  t373 = extract<47:40>(v7847)
  t374 = extract<39:32>(v7847)
  t375 = extract<31:24>(v7847)
  t376 = extract<23:16>(v7847)
  t377 = extract<15:8>(v7847)
  t378 = extract<63:56>(v7879)
  t379 = extract<55:48>(v7879)
  t380 = extract<47:40>(v7879)
  t381 = extract<39:32>(v7879)
  t382 = extract<31:24>(v7879)
  t383 = extract<23:16>(v7879)
  t384 = extract<15:8>(v7879)
  t385 = extract<63:56>(v7877)
  t386 = extract<55:48>(v7877)
  t387 = extract<47:40>(v7877)
  t388 = extract<39:32>(v7877)
  t389 = extract<31:24>(v7877)
  t390 = extract<23:16>(v7877)
  t391 = extract<15:8>(v7877)
  t392 = extract<7:0>(v8043)
  t393 = (0x2 * extract<7:0>(v8043))
  t394 = (0x3 * extract<7:0>(v8043))
  t395 = (0x4 * extract<7:0>(v8043))
  t396 = (0x5 * extract<7:0>(v8043))
  t397 = (0x6 * extract<7:0>(v8043))
  t398 = (0x7 * extract<7:0>(v8043))
  t399 = (0x8 * extract<7:0>(v8043))
  t400 = (0x9 * extract<7:0>(v8043))
  t401 = (0xa * extract<7:0>(v8043))
  t402 = (0xb * extract<7:0>(v8043))
  t403 = (0xc * extract<7:0>(v8043))
  t404 = (0xd * extract<7:0>(v8043))
  t405 = (0xe * extract<7:0>(v8043))
  t406 = (0xf * extract<7:0>(v8043))
  t407 = (0x10 * extract<7:0>(v8043))
  t408 = (0x11 * extract<7:0>(v8043))
  t409 = (0x12 * extract<7:0>(v8043))
  t410 = (0x13 * extract<7:0>(v8043))
  t411 = (0x14 * extract<7:0>(v8043))
  t412 = (0x15 * extract<7:0>(v8043))
  t413 = (0x16 * extract<7:0>(v8043))
  t414 = (0x17 * extract<7:0>(v8043))
  t415 = (0x18 * extract<7:0>(v8043))
  t416 = (0x19 * extract<7:0>(v8043))
  t417 = (0x1a * extract<7:0>(v8043))
  t418 = (0x1b * extract<7:0>(v8043))
  t419 = (0x1c * extract<7:0>(v8043))
  t420 = (0x1d * extract<7:0>(v8043))
  t421 = (0x1e * extract<7:0>(v8043))
  t422 = (0x1f * extract<7:0>(v8043))
  t423 = (0x20 * extract<7:0>(v8043))
  t424 = (0x21 * extract<7:0>(v8043))
  t425 = (0x22 * extract<7:0>(v8043))
  t426 = (0x23 * extract<7:0>(v8043))
  t427 = (0x24 * extract<7:0>(v8043))
  t428 = (0x25 * extract<7:0>(v8043))
  t429 = (0x26 * extract<7:0>(v8043))
  t430 = (0x27 * extract<7:0>(v8043))
  t431 = (0x28 * extract<7:0>(v8043))
  t432 = (0x29 * extract<7:0>(v8043))
  t433 = (0x2a * extract<7:0>(v8043))
  t434 = (0x2b * extract<7:0>(v8043))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b24803: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14085b5b3: mov rbp, rsp
    rbp = v2770;

    // 0x14085b5bd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14085b5c8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14085b5d6: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14085b5e8: mov rdi, rdx
    rdi = v2824;

    // 0x14085b605: mov rdx, rcx
    rdx = v2873;

    // 0x14085b60c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14085b646: or r15, rdx
    r15 = v2875;

    // 0x14085b649: mov rax, r15
    rax = v2961;

    // 0x14085b64c: imul rax, rdi
    rax = v2832;

    // 0x14085b650: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14085b65f: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14085b667: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14085b676: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14085b685: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14085b694: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14085b6a3: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14085b6b2: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14085b6c1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14085b6df: mov rsi, rax
    rsi = v3080;

    // 0x14085b6e2: mov rdi, rax
    rdi = v3080;

    // 0x14085b6e5: xor rsi, rdx
    rsi = v3082;

    // 0x14085b6ec: mov rcx, rsi
    rcx = v3095;

    // 0x14085b6f3: mov rax, rsi
    rax = v3095;

    // 0x14085b70e: mov rsi, rdi
    rsi = v3086;

    // 0x14085b711: mov r8, rdi
    r8 = v3086;

    // 0x14085b714: xor rsi, rdx
    rsi = v3135;

    // 0x14085b71b: mov rcx, rsi
    rcx = v3148;

    // 0x14085b722: mov rdi, rsi
    rdi = v3148;

    // 0x14085b736: mov r11, rdi
    r11 = v3184;

    // 0x14085b746: mov rdi, rcx
    rdi = v3199;

    // 0x14085b75a: mov rdx, r8
    rdx = v3139;

    // 0x14085b75d: xor rdx, rax
    rdx = v3219;

    // 0x14085b764: mov rcx, rdx
    rcx = v3230;

    // 0x14085b76b: mov rsi, rdx
    rsi = v3230;

    // 0x14085b7b5: mov r12, rdx
    r12 = v3330;

    // 0x14085b7c7: or rcx, rdi
    rcx = v3206;

    // 0x14085b7d8: mov rbx, r8
    rbx = v3139;

    // 0x14085b7df: xor r8, rdi
    r8 = v3366;

    // 0x14085b7e6: mov rcx, r8
    rcx = v3388;

    // 0x14085b7ed: mov r9, r8
    r9 = v3388;

    // 0x14085b824: imul rcx, rdi
    rcx = v3466;

    // 0x14085b839: mov r8, rsi
    r8 = v3485;

    // 0x14085b84d: imul rdx, r15
    rdx = v3514;

    // 0x14085b888: mov r13, r12
    r13 = v3338;

    // 0x14085b88b: imul rdx, rdi
    rdx = v3606;

    // 0x14085b89b: imul rcx, r15
    rcx = v3622;

    // 0x14085b8d0: mov rsi, rax
    rsi = v3681;

    // 0x14085b95e: mov rdi, rsi
    rdi = v3910;

    // 0x14085b961: xor rdi, rdx
    rdi = v3917;

    // 0x14085b968: mov rcx, rdi
    rcx = v3928;

    // 0x14085b96f: mov rax, rdi
    rax = v3928;

    // 0x14085b98a: mov r14, rsi
    r14 = v3910;

    // 0x14085b98d: xor r14, rdi
    r14 = v3968;

    // 0x14085b994: mov rcx, r14
    rcx = v3979;

    // 0x14085b99b: mov r8, r14
    r8 = v3979;

    // 0x14085b9b9: mov rdx, rsi
    rdx = v3910;

    // 0x14085b9bc: xor rdx, r14
    rdx = v4026;

    // 0x14085b9c3: mov rcx, rdx
    rcx = v4037;

    // 0x14085b9ca: mov rdi, rdx
    rdi = v4037;

    // 0x14085b9f5: xor rsi, rax
    rsi = v4093;

    // 0x14085b9fc: mov rcx, rsi
    rcx = v4102;

    // 0x14085ba03: mov rdx, rsi
    rdx = v4102;

    // 0x14085ba1a: or rcx, r9
    rcx = v4068;

    // 0x14085ba39: or rax, rcx
    rax = v4140;

    // 0x14085ba49: or r12, qword ptr [rbp - 0x38]
    r12 = v3459;

    // 0x14085ba4d: mov rbx, r13
    rbx = v3608;

    // 0x14085ba58: imul rax, r12
    rax = v4232;

    // 0x14085ba5c: mov r13, qword ptr [rbp - 0x10]
    r13 = v3485;

    // 0x14085ba6d: imul r10, r15
    r10 = v4248;

    // 0x14085ba8c: mov r8, qword ptr [rbp - 0x30]
    r8 = v2820;

    // 0x14085bab7: mov rax, qword ptr [rbp - 0x18]
    rax = v2818;

    // 0x14085babe: imul r9, r12
    r9 = v4331;

    // 0x14085bac2: mov rcx, qword ptr [rbp - 8]
    rcx = v2824;

    // 0x14085baf7: imul rcx, r15
    rcx = v4353;

    // 0x14085bafb: imul r9, r12
    r9 = v4407;

    // 0x14085bb02: imul r8, r15
    r8 = v4425;

    // 0x14085bb06: mov r15, qword ptr [rbp - 0x68]
    r15 = v2987;

    // 0x14085bb19: mov rax, qword ptr [rbp - 0x50]
    rax = v3563;

    // 0x14085bb1d: mov r9, rax
    r9 = v4465;

    // 0x14085bb20: or r9, r8
    r9 = v4463;

    // 0x14085bb23: add rax, r8
    rax = v4463;

    // 0x14085bb26: mov r8, rax
    r8 = v4476;

    // 0x14085bb36: mov r10, r14
    r10 = v4286;

    // 0x14085bb44: mov rbx, rax
    rbx = v4476;

    // 0x14085bb50: mov rbx, r14
    rbx = v4507;

    // 0x14085bb59: mov rax, qword ptr [rbp - 8]
    rax = v4369;

    // 0x14085bb75: or rbx, r11
    rbx = v4572;

    // 0x14085bb8a: mov rax, qword ptr [rbp - 0x40]
    rax = v3608;

    // 0x14085bb91: imul rsi, r12
    rsi = v4635;

    // 0x14085bbaf: mov r8, qword ptr [rbp - 0x30]
    r8 = v2820;

    // 0x14085bbc9: mov rax, qword ptr [rbp - 0x88]
    rax = v3002;

    // 0x14085bbdb: add rsi, rdi
    rsi = v4702;

    // 0x14085bbde: mov r12, qword ptr [rbp - 0x28]
    r12 = v2918;

    // 0x14085bbe2: imul rdx, r12
    rdx = v4665;

    // 0x14085bc13: mov r15, r8
    r15 = v4675;

    // 0x14085bc3a: mov r14, qword ptr [rbp - 0x20]
    r14 = v2873;

    // 0x14085bc3e: imul rdi, r14
    rdi = v4804;

    // 0x14085bc4f: mov rax, qword ptr [rbp - 0x18]
    rax = v2818;

    // 0x14085bc53: mov r8, rax
    r8 = v4846;

    // 0x14085bc5d: mov rcx, r8
    rcx = v4857;

    // 0x14085bc64: mov rbx, r8
    rbx = v4857;

    // 0x14085bc78: mov r11, rax
    r11 = v4846;

    // 0x14085bc82: mov rcx, r11
    rcx = v4897;

    // 0x14085bc89: mov r9, r11
    r9 = v4897;

    // 0x14085bcab: mov r10, rax
    r10 = v4846;

    // 0x14085bcb5: mov rcx, r10
    rcx = v4959;

    // 0x14085bcbc: mov rdi, r10
    rdi = v4959;

    // 0x14085bcda: mov r10, rax
    r10 = v4846;

    // 0x14085bce4: mov rcx, r10
    rcx = v5017;

    // 0x14085bceb: mov r11, r10
    r11 = v5017;

    // 0x14085bd19: imul rdx, r14
    rdx = v4766;

    // 0x14085bd4d: mov rcx, rax
    rcx = v5139;

    // 0x14085bd54: mov r10, rax
    r10 = v5139;

    // 0x14085bd91: mov rbx, r12
    rbx = v4742;

    // 0x14085bda4: sub r8, rdi
    r8 = v5255;

    // 0x14085bda7: imul r8, rax
    r8 = v5257;

    // 0x14085bdab: add r8, rdi
    r8 = v5265;

    // 0x14085bdb8: mov rax, qword ptr [rbp - 0x50]
    rax = v4551;

    // 0x14085bdbc: mov r9, rax
    r9 = v5279;

    // 0x14085bdbf: xor r9, rdi
    r9 = v5277;

    // 0x14085bdc6: mov rcx, r9
    rcx = v5290;

    // 0x14085bdcd: mov rsi, r9
    rsi = v5290;

    // 0x14085bde1: mov r11, rax
    r11 = v5279;

    // 0x14085bde4: xor r11, r10
    r11 = v5319;

    // 0x14085bdeb: mov rcx, r11
    rcx = v5330;

    // 0x14085bdf2: mov rdx, r11
    rdx = v5330;

    // 0x14085be24: mov r9, rax
    r9 = v5279;

    // 0x14085be27: xor r9, rsi
    r9 = v5397;

    // 0x14085be2e: mov rcx, r9
    rcx = v5408;

    // 0x14085be35: mov r10, r9
    r10 = v5408;

    // 0x14085be56: mov rsi, rcx
    rsi = v5457;

    // 0x14085be63: mov r10, rax
    r10 = v5279;

    // 0x14085be66: xor r10, r9
    r10 = v5466;

    // 0x14085be6d: mov rcx, r10
    rcx = v5477;

    // 0x14085be74: mov r11, r10
    r11 = v5477;

    // 0x14085be81: mov r14, rsi
    r14 = v5506;

    // 0x14085bec8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3459;

    // 0x14085becc: mov rax, r12
    rax = v4742;

    // 0x14085bedf: mov r11, qword ptr [rbp - 0x70]
    r11 = v3139;

    // 0x14085bee3: xor r11, r10
    r11 = v5630;

    // 0x14085beea: mov rcx, r11
    rcx = v5641;

    // 0x14085bef1: mov rbx, r11
    rbx = v5641;

    // 0x14085bf1a: mov rcx, rbx
    rcx = v5706;

    // 0x14085bf20: sub rcx, r9
    rcx = v5730;

    // 0x14085bf3a: mov r15, qword ptr [rbp - 0xd8]
    r15 = v2974;

    // 0x14085bf41: mov r10, r15
    r10 = v5758;

    // 0x14085bf44: xor r10, r11
    r10 = t1;

    // 0x14085bf47: imul r10, r11
    r10 = t2;

    // 0x14085bf4b: mov rcx, r10
    rcx = v5769;

    // 0x14085bf4e: shr rcx, 0x3c
    rcx = t3;

    // 0x14085bf52: mov rdi, r10
    rdi = v5769;

    // 0x14085bf55: shr rdi, 0x20
    rdi = t4;

    // 0x14085bf59: shr rdi, cl
    rdi = t5;

    // 0x14085bf5c: xor rdi, r10
    rdi = t6;

    // 0x14085bf69: mov r12, r15
    r12 = v5758;

    // 0x14085bf6c: xor r12, r14
    r12 = t7;

    // 0x14085bf6f: imul r12, r14
    r12 = t8;

    // 0x14085bf73: mov rcx, r12
    rcx = v5816;

    // 0x14085bf76: shr rcx, 0x3c
    rcx = t9;

    // 0x14085bf7a: mov r10, r12
    r10 = v5816;

    // 0x14085bf7d: shr r10, 0x20
    r10 = t10;

    // 0x14085bf81: shr r10, cl
    r10 = t11;

    // 0x14085bf84: imul rdi, r11
    rdi = t12;

    // 0x14085bf88: xor r10, r12
    r10 = t13;

    // 0x14085bf8b: imul r10, r14
    r10 = t14;

    // 0x14085bf8f: xor rdi, r10
    rdi = t15;

    // 0x14085bf9c: mov r14, r15
    r14 = v5758;

    // 0x14085bf9f: xor r14, r11
    r14 = t16;

    // 0x14085bfa2: imul r14, r11
    r14 = t17;

    // 0x14085bfa6: mov rcx, r14
    rcx = v5878;

    // 0x14085bfa9: shr rcx, 0x3c
    rcx = t18;

    // 0x14085bfad: mov r13, r14
    r13 = v5878;

    // 0x14085bfb0: shr r13, 0x20
    r13 = t19;

    // 0x14085bfb4: shr r13, cl
    r13 = t20;

    // 0x14085bfc1: xor rcx, rdi
    rcx = t21;

    // 0x14085bfc4: xor r13, r14
    r13 = t22;

    // 0x14085bfc7: imul r13, r11
    r13 = t23;

    // 0x14085bfcb: xor r13, r10
    r13 = t24;

    // 0x14085bfd8: xor r12, r13
    r12 = t25;

    // 0x14085bfdb: or r12, rcx
    r12 = t26;

    // 0x14085bfe8: mov r11, r15
    r11 = v5758;

    // 0x14085bfeb: xor r11, rdi
    r11 = t27;

    // 0x14085bfee: imul r11, rdi
    r11 = t28;

    // 0x14085bff2: mov rcx, r11
    rcx = v5961;

    // 0x14085bff5: shr rcx, 0x3c
    rcx = t29;

    // 0x14085bff9: mov r14, r11
    r14 = v5961;

    // 0x14085bffc: shr r14, 0x20
    r14 = t30;

    // 0x14085c000: shr r14, cl
    r14 = t31;

    // 0x14085c003: xor r14, r11
    r14 = t32;

    // 0x14085c006: imul r14, rdi
    r14 = t33;

    // 0x14085c00a: xor r14, r10
    r14 = t34;

    // 0x14085c017: xor rcx, r14
    rcx = t35;

    // 0x14085c01a: imul rbx, rdx
    rbx = v5748;

    // 0x14085c01e: mov rax, qword ptr [rbp - 0x20]
    rax = v2873;

    // 0x14085c029: lea r14, [r9 + rbx]
    r14 = v6017;

    // 0x14085c046: imul rdi, rdx
    rdi = v6038;

    // 0x14085c04a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4712;

    // 0x14085c061: or rcx, r12
    rcx = t36;

    // 0x14085c069: sete cl
    rcx = t37;

    // 0x14085c06c: and ecx, eax
    rcx = t38;

    // 0x14085c06e: mov r13, rcx
    r13 = v6117;

    // 0x14085c07f: mov rdx, r15
    rdx = v5758;

    // 0x14085c082: xor rdx, r12
    rdx = t39;

    // 0x14085c085: imul rdx, r12
    rdx = t40;

    // 0x14085c089: mov rcx, rdx
    rcx = v6148;

    // 0x14085c08c: shr rcx, 0x3c
    rcx = t41;

    // 0x14085c090: mov rax, rdx
    rax = v6148;

    // 0x14085c093: shr rax, 0x20
    rax = t42;

    // 0x14085c097: shr rax, cl
    rax = t43;

    // 0x14085c09a: xor rax, rdx
    rax = t44;

    // 0x14085c09d: imul rax, r12
    rax = t45;

    // 0x14085c0a1: xor rax, r10
    rax = t46;

    // 0x14085c0a4: sub rax, r8
    rax = t47;

    // 0x14085c0a7: sub rax, r9
    rax = v6195;

    // 0x14085c0aa: sub rax, rbx
    rax = t48;

    // 0x14085c0ad: sub rax, rdi
    rax = t49;

    // 0x14085c0b0: sub rax, r11
    rax = v6219;

    // 0x14085c0bd: add rcx, rax
    rcx = t50;

    // 0x14085c0cd: add r8, r11
    r8 = v6261;

    // 0x14085c0dd: imul rcx, r13
    rcx = t51;

    // 0x14085c0e1: add rax, rcx
    rax = t52;

    // 0x14085c0f2: mov r13, r15
    r13 = v5758;

    // 0x14085c0f5: and rax, r15
    rax = t53;

    // 0x14085c0f8: add rax, rax
    rax = t54;

    // 0x14085c105: lea rcx, [r15 + r11]
    rcx = t55;

    // 0x14085c109: mov r9, rcx
    r9 = v6331;

    // 0x14085c10c: sub rcx, rax
    rcx = t56;

    // 0x14085c10f: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2805;

    // 0x14085c113: mov r12, qword ptr [rbp - 0x60]
    r12 = v4602;

    // 0x14085c117: sub rbx, r12
    rbx = v6343;

    // 0x14085c12d: mov r8, qword ptr [rbp - 0x28]
    r8 = v5677;

    // 0x14085c131: or r10, r8
    r10 = v6382;

    // 0x14085c134: mov rax, r10
    rax = v6384;

    // 0x14085c137: mov r14, qword ptr [rbp - 0x38]
    r14 = v5612;

    // 0x14085c13b: or rax, r14
    rax = v6393;

    // 0x14085c145: mov rdx, rbx
    rdx = v6347;

    // 0x14085c148: imul rdx, rax
    rdx = v6413;

    // 0x14085c156: and r9, rax
    r9 = t57;

    // 0x14085c159: mov rdi, r15
    rdi = v5758;

    // 0x14085c15c: shr rdi, 0x26
    rdi = t58;

    // 0x14085c160: mov rsi, r15
    rsi = v5758;

    // 0x14085c163: shr rsi, 0x25
    rsi = t59;

    // 0x14085c167: and esi, 0xeb2a61
    rsi = t60;

    // 0x14085c170: adc edi, 0
    rdi = t61;

    // 0x14085c173: and rcx, rax
    rcx = t62;

    // 0x14085c179: sbb edi, esi
    rdi = t63;

    // 0x14085c17b: add edi, 0x759530
    rdi = t64;

    // 0x14085c181: shl rdi, 0x26
    rdi = t65;

    // 0x14085c185: or rdi, rcx
    rdi = t66;

    // 0x14085c188: sub rdi, r12
    rdi = v6511;

    // 0x14085c18b: lea rax, [rdx + r12]
    rax = v6415;

    // 0x14085c18f: sub rdi, rdx
    rdi = t67;

    // 0x14085c192: mov rcx, rbx
    rcx = v6347;

    // 0x14085c195: sub rcx, rdx
    rcx = t68;

    // 0x14085c198: mov r9, qword ptr [rbp - 0x40]
    r9 = v6046;

    // 0x14085c19c: imul rdi, r9
    rdi = v6528;

    // 0x14085c1a0: add rax, rdi
    rax = t69;

    // 0x14085c1a3: sub rcx, rdi
    rcx = t70;

    // 0x14085c1a6: mov r15, qword ptr [rbp - 0x20]
    r15 = v6117;

    // 0x14085c1aa: or r15, qword ptr [rbp - 0x48]
    r15 = v6568;

    // 0x14085c1ae: imul rcx, r15
    rcx = t71;

    // 0x14085c1b6: add rcx, rax
    rcx = t72;

    // 0x14085c1bd: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3139;

    // 0x14085c1c1: mov rax, rcx
    rax = v6611;

    // 0x14085c1c4: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2888;

    // 0x14085c1cb: sub rax, rsi
    rax = t73;

    // 0x14085c1ce: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5237;

    // 0x14085c1d2: imul rax, rdx
    rax = v6617;

    // 0x14085c1d6: add rsi, rax
    rsi = t74;

    // 0x14085c1e7: sub rdi, rsi
    rdi = t75;

    // 0x14085c1fc: sub rdx, rsi
    rdx = t75;

    // 0x14085c1ff: add rsi, rdi
    rsi = v6631;

    // 0x14085c202: sub rdx, rdi
    rdx = v6663;

    // 0x14085c205: add rdi, rax
    rdi = v6627;

    // 0x14085c208: imul rdx, r14
    rdx = v6679;

    // 0x14085c20c: add rsi, rdx
    rsi = t76;

    // 0x14085c20f: add rdi, rdx
    rdi = t77;

    // 0x14085c212: or r15, r9
    r15 = t78;

    // 0x14085c215: neg rdi
    rdi = t79;

    // 0x14085c218: imul rdi, r15
    rdi = t80;

    // 0x14085c21c: add rdi, rsi
    rdi = t81;

    // 0x14085c22d: mov rsi, r13
    rsi = v6312;

    // 0x14085c230: sub rsi, rdx
    rsi = t82;

    // 0x14085c23d: add rax, rsi
    rax = t83;

    // 0x14085c24e: mov r8, qword ptr [rbp - 8]
    r8 = v5579;

    // 0x14085c266: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4199;

    // 0x14085c274: mov rbx, r15
    rbx = v6715;

    // 0x14085c277: or rbx, qword ptr [rbp - 0x78]
    rbx = v6840;

    // 0x14085c27b: or rbx, r14
    rbx = t84;

    // 0x14085c27e: or rbx, rsi
    rbx = t85;

    // 0x14085c281: or rbx, r8
    rbx = v6856;

    // 0x14085c284: imul rax, rbx
    rax = t86;

    // 0x14085c288: add r11, rax
    r11 = t87;

    // 0x14085c295: imul rax, rbx
    rax = t88;

    // 0x14085c2a3: add r9, rax
    r9 = t89;

    // 0x14085c2a6: imul r9, qword ptr [rbp - 0x68]
    r9 = t90;

    // 0x14085c2b5: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3681;

    // 0x14085c2c0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3002;

    // 0x14085c2c7: sub r12, rdx
    r12 = v6904;

    // 0x14085c2cf: sub rcx, rdx
    rcx = v6906;

    // 0x14085c2e0: add rdx, r12
    rdx = v6920;

    // 0x14085c2e3: sub rcx, r12
    rcx = v6924;

    // 0x14085c2eb: add r12, rcx
    r12 = v6954;

    // 0x14085c2ee: add rcx, rdx
    rcx = v6938;

    // 0x14085c2f1: sub rax, r12
    rax = v6934;

    // 0x14085c2f8: mov r8, r14
    r8 = v6393;

    // 0x14085c2fb: add r12, rax
    r12 = v6982;

    // 0x14085c2fe: add rcx, rax
    rcx = v6982;

    // 0x14085c308: add rcx, r12
    rcx = v7012;

    // 0x14085c30b: mov r14, qword ptr [rbp - 0x110]
    r14 = v3015;

    // 0x14085c312: sub r14, r13
    r14 = t91;

    // 0x14085c315: imul r14, rbx
    r14 = t92;

    // 0x14085c319: add r14, r13
    r14 = t93;

    // 0x14085c31c: mov r13, r14
    r13 = v7038;

    // 0x14085c31f: mov r14, qword ptr [rbp - 0x118]
    r14 = v3028;

    // 0x14085c326: mov r12, r14
    r12 = v7048;

    // 0x14085c329: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3139;

    // 0x14085c32d: sub r12, rsi
    r12 = v7050;

    // 0x14085c33e: imul rax, r14
    rax = t94;

    // 0x14085c342: sub rax, rsi
    rax = v7068;

    // 0x14085c349: sub rax, r10
    rax = v7072;

    // 0x14085c34c: sub r12, r10
    r12 = v7054;

    // 0x14085c34f: imul rax, r8
    rax = v7082;

    // 0x14085c353: add rdx, rax
    rdx = v7098;

    // 0x14085c356: sub r12, rax
    r12 = t95;

    // 0x14085c359: imul r12, r15
    r12 = t96;

    // 0x14085c35d: add r12, rdx
    r12 = t97;

    // 0x14085c360: mov rax, qword ptr [rbp - 0xf0]
    rax = v3437;

    // 0x14085c367: or rax, qword ptr [rbp - 0xf8]
    rax = v3290;

    // 0x14085c36e: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3041;

    // 0x14085c375: sub rdx, r14
    rdx = t98;

    // 0x14085c378: or rax, qword ptr [rbp - 0x100]
    rax = v3199;

    // 0x14085c37f: mov rax, qword ptr [rbp - 0x108]
    rax = v2673;

    // 0x14085c386: mov r8, qword ptr [rbp - 0x10]
    r8 = v6291;

    // 0x14085c38d: mov r10, qword ptr [rbp - 0x80]
    r10 = v6592;

    // 0x14085c3bc: mov r12, rax
    r12 = v7156;

    // 0x14085c3c2: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2948;

    // 0x14085c3ce: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6362;

    // 0x14085c3de: or rcx, r15
    rcx = v6715;

    // 0x14085c3e1: imul rcx, rdx
    rcx = t99;

    // 0x14085c3e5: add rcx, r14
    rcx = t100;

    // 0x14085c3fa: imul rax, rbx
    rax = t101;

    // 0x14085c408: add rcx, rax
    rcx = t102;

    // 0x14085c40b: imul rcx, qword ptr [rbp - 0x128]
    rcx = t103;

    // 0x14085c429: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3067;

    // 0x14085c430: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4551;

    // 0x14085c434: sub rdx, rsi
    rdx = v7365;

    // 0x14085c437: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6395;

    // 0x14085c43e: imul rdi, rdx
    rdi = v7369;

    // 0x14085c442: sub rax, rsi
    rax = v7358;

    // 0x14085c445: sub rax, rdi
    rax = t104;

    // 0x14085c452: add rcx, rax
    rcx = t105;

    // 0x14085c455: lea rax, [rdi + rsi]
    rax = v7379;

    // 0x14085c459: sub rdx, rdi
    rdx = t106;

    // 0x14085c45c: mov r10, qword ptr [rbp - 0x40]
    r10 = v6046;

    // 0x14085c460: imul rcx, r10
    rcx = v7401;

    // 0x14085c464: add rax, rcx
    rax = t107;

    // 0x14085c467: sub rdx, rcx
    rdx = t108;

    // 0x14085c46a: imul rdx, qword ptr [rbp - 0x60]
    rdx = t109;

    // 0x14085c46f: add rdx, rax
    rdx = t110;

    // 0x14085c48b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5211;

    // 0x14085c4a0: sub rcx, rax
    rcx = v7480;

    // 0x14085c4a3: mov r8, qword ptr [rbp - 0x28]
    r8 = v5677;

    // 0x14085c4af: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5706;

    // 0x14085c4b6: sub r9, rdx
    r9 = v7498;

    // 0x14085c4c6: add rax, qword ptr [rbp - 0x90]
    rax = v2792;

    // 0x14085c4cd: add rax, rcx
    rax = v7518;

    // 0x14085c4d0: mov r11, qword ptr [rbp - 0x38]
    r11 = v5612;

    // 0x14085c4d4: imul rsi, r11
    rsi = v7510;

    // 0x14085c4d8: add rdx, rsi
    rdx = v7536;

    // 0x14085c4ee: mov r9, qword ptr [rbp - 0x48]
    r9 = v6072;

    // 0x14085c4f6: add rcx, rdx
    rcx = v7558;

    // 0x14085c527: add rcx, rdx
    rcx = v7611;

    // 0x14085c52a: imul rcx, qword ptr [rbp - 0x18]
    rcx = v7613;

    // 0x14085c543: sub rdx, rsi
    rdx = v7625;

    // 0x14085c553: imul rdi, r11
    rdi = v7657;

    // 0x14085c567: imul r8, r10
    r8 = v7679;

    // 0x14085c572: sub rdx, r9
    rdx = v7691;

    // 0x14085c575: mov r10, r9
    r10 = v7699;

    // 0x14085c585: imul r9, qword ptr [rbp - 0x20]
    r9 = t111;

    // 0x14085c58a: add rax, qword ptr [rbp - 0x98]
    rax = v2989;

    // 0x14085c594: add rax, rsi
    rax = v7735;

    // 0x14085c59d: add rax, r10
    rax = v7759;

    // 0x14085c5a0: add rax, r9
    rax = t112;

    // 0x14085c5ad: add rcx, rax
    rcx = t113;

    // 0x14085c5b0: add rcx, qword ptr [rbp - 0x10]
    rcx = t114;

    // 0x14085c5bb: pop rbp
    rbp = v2057;

    // 0x1403b6117: mov rsp, r12
    rsp = v7250;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7171;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6734;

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
    rsi = v6874;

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
    rax = v7016;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7046;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7122;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7306;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7341;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7445;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v7883;

    // 0x1401b0888: mov rdi, rcx
    rdi = v7827;

    // 0x1401b0895: mov rdx, rcx
    rdx = v7827;

    // 0x1401b0898: imul rdx, rax
    rdx = t115;

    // 0x1401b089c: mov rbx, rdx
    rbx = v7957;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t116;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v7957;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t117;

    // 0x1401b08aa: shr rbx, cl
    rbx = t118;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t119;

    // 0x1401b08b0: imul rbx, rax
    rbx = t120;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t121;

    // 0x1401b08c1: imul rax, rbx
    rax = t122;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t123;

    // 0x1401b08d2: xor rcx, rax
    rcx = t124;

    // 0x1401b08df: imul rax, rbx
    rax = t125;

    // 0x1401b08ed: xor r8, rax
    r8 = t126;

    // 0x1401b08fa: imul rax, rbx
    rax = t127;

    // 0x1401b0905: sub r9, rax
    r9 = t128;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t129;
    *(uint8_t*)0x7fff001fee4e = t130;
    *(uint8_t*)0x7fff001fee4d = t131;
    *(uint8_t*)0x7fff001fee4c = t132;
    *(uint8_t*)0x7fff001fee4b = t133;
    *(uint8_t*)0x7fff001fee4a = t134;
    *(uint8_t*)0x7fff001fee49 = t135;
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
    *(uint8_t*)0x7fff001fee77 = t136;
    *(uint8_t*)0x7fff001fee76 = t137;
    *(uint8_t*)0x7fff001fee75 = t138;
    *(uint8_t*)0x7fff001fee74 = t139;
    *(uint8_t*)0x7fff001fee73 = t140;
    *(uint8_t*)0x7fff001fee72 = t141;
    *(uint8_t*)0x7fff001fee71 = t142;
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
    *(uint8_t*)0x7fff001fee97 = t143;
    *(uint8_t*)0x7fff001fee96 = t144;
    *(uint8_t*)0x7fff001fee95 = t145;
    *(uint8_t*)0x7fff001fee94 = t146;
    *(uint8_t*)0x7fff001fee93 = t147;
    *(uint8_t*)0x7fff001fee92 = t148;
    *(uint8_t*)0x7fff001fee91 = t149;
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
    *(uint8_t*)0x7fff001feecf = t150;
    *(uint8_t*)0x7fff001feece = t151;
    *(uint8_t*)0x7fff001feecd = t152;
    *(uint8_t*)0x7fff001feecc = t153;
    *(uint8_t*)0x7fff001feecb = t154;
    *(uint8_t*)0x7fff001feeca = t155;
    *(uint8_t*)0x7fff001feec9 = t156;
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
    *(uint8_t*)0x7fff001fee27 = t157;
    *(uint8_t*)0x7fff001fee26 = t158;
    *(uint8_t*)0x7fff001fee25 = t159;
    *(uint8_t*)0x7fff001fee24 = t160;
    *(uint8_t*)0x7fff001fee23 = t161;
    *(uint8_t*)0x7fff001fee22 = t162;
    *(uint8_t*)0x7fff001fee21 = t163;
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
    *(uint8_t*)0x7fff001fef2f = t164;
    *(uint8_t*)0x7fff001fef2e = t165;
    *(uint8_t*)0x7fff001fef2d = t166;
    *(uint8_t*)0x7fff001fef2c = t167;
    *(uint8_t*)0x7fff001fef2b = t168;
    *(uint8_t*)0x7fff001fef2a = t169;
    *(uint8_t*)0x7fff001fef29 = t170;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t171;
    *(uint8_t*)0x7fff001fef3e = t172;
    *(uint8_t*)0x7fff001fef3d = t173;
    *(uint8_t*)0x7fff001fef3c = t174;
    *(uint8_t*)0x7fff001fef3b = t175;
    *(uint8_t*)0x7fff001fef3a = t176;
    *(uint8_t*)0x7fff001fef39 = t177;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t178;
    *(uint8_t*)0x7fff001fef46 = t179;
    *(uint8_t*)0x7fff001fef45 = t180;
    *(uint8_t*)0x7fff001fef44 = t181;
    *(uint8_t*)0x7fff001fef43 = t182;
    *(uint8_t*)0x7fff001fef42 = t183;
    *(uint8_t*)0x7fff001fef41 = t184;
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
    *(uint8_t*)0x7fff001fef67 = t185;
    *(uint8_t*)0x7fff001fef66 = t186;
    *(uint8_t*)0x7fff001fef65 = t187;
    *(uint8_t*)0x7fff001fef64 = t188;
    *(uint8_t*)0x7fff001fef63 = t189;
    *(uint8_t*)0x7fff001fef62 = t190;
    *(uint8_t*)0x7fff001fef61 = t191;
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
    *(uint8_t*)0x7fff001fef97 = t192;
    *(uint8_t*)0x7fff001fef96 = t193;
    *(uint8_t*)0x7fff001fef95 = t194;
    *(uint8_t*)0x7fff001fef94 = t195;
    *(uint8_t*)0x7fff001fef93 = t196;
    *(uint8_t*)0x7fff001fef92 = t197;
    *(uint8_t*)0x7fff001fef91 = t198;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t199;
    *(uint8_t*)0x7fff001fef9e = t200;
    *(uint8_t*)0x7fff001fef9d = t201;
    *(uint8_t*)0x7fff001fef9c = t202;
    *(uint8_t*)0x7fff001fef9b = t203;
    *(uint8_t*)0x7fff001fef9a = t204;
    *(uint8_t*)0x7fff001fef99 = t205;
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
    *(uint8_t*)0x7fff001fefb7 = t206;
    *(uint8_t*)0x7fff001fefb6 = t207;
    *(uint8_t*)0x7fff001fefb5 = t208;
    *(uint8_t*)0x7fff001fefb4 = t209;
    *(uint8_t*)0x7fff001fefb3 = t210;
    *(uint8_t*)0x7fff001fefb2 = t211;
    *(uint8_t*)0x7fff001fefb1 = t212;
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

    // 0x14038fb2a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b24814: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b24825: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14085b5b2: push rbp
    *(uint8_t*)0x7fff001fee37 = t185;
    *(uint8_t*)0x7fff001fee36 = t186;
    *(uint8_t*)0x7fff001fee35 = t187;
    *(uint8_t*)0x7fff001fee34 = t188;
    *(uint8_t*)0x7fff001fee33 = t189;
    *(uint8_t*)0x7fff001fee32 = t190;
    *(uint8_t*)0x7fff001fee31 = t191;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14085b5c1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x65;
    *(uint8_t*)0x7fff001feda6 = 0xd9;
    *(uint8_t*)0x7fff001feda5 = 0x84;
    *(uint8_t*)0x7fff001feda4 = 0xa2;
    *(uint8_t*)0x7fff001feda3 = 0x2a;
    *(uint8_t*)0x7fff001feda2 = 0x94;
    *(uint8_t*)0x7fff001feda1 = 0x7;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x14085b5cd: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t213;
    *(uint8_t*)0x7fff001fedb6 = t214;
    *(uint8_t*)0x7fff001fedb5 = t215;
    *(uint8_t*)0x7fff001fedb4 = t216;
    *(uint8_t*)0x7fff001fedb3 = t217;
    *(uint8_t*)0x7fff001fedb2 = t218;
    *(uint8_t*)0x7fff001fedb1 = t219;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x14085b5eb: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2824;

    // 0x14085b5ef: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x14085b5ff: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1825d45f06651034;

    // 0x14085b608: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2873;

    // 0x14085b611: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t220;
    *(uint8_t*)0x7fff001fed4e = t221;
    *(uint8_t*)0x7fff001fed4d = t222;
    *(uint8_t*)0x7fff001fed4c = t223;
    *(uint8_t*)0x7fff001fed4b = t224;
    *(uint8_t*)0x7fff001fed4a = t225;
    *(uint8_t*)0x7fff001fed49 = t226;
    *(uint64_t*)0x7fff001fed48 = v2888;

    // 0x14085b624: cmp r14, rax
    *(bytes<0>*)<sym> = 0x467eb854a8ab1272;

    // 0x14085b62a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2918;

    // 0x14085b63b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x467eb854a8ab1271;

    // 0x14085b642: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2948;

    // 0x14085b658: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t227;
    *(uint8_t*)0x7fff001fed5e = t228;
    *(uint8_t*)0x7fff001fed5d = t229;
    *(uint8_t*)0x7fff001fed5c = t230;
    *(uint8_t*)0x7fff001fed5b = t231;
    *(uint8_t*)0x7fff001fed5a = t232;
    *(uint8_t*)0x7fff001fed59 = t233;
    *(uint64_t*)0x7fff001fed58 = v2974;

    // 0x14085b66f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2989;

    // 0x14085b67e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3002;

    // 0x14085b68d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t234;
    *(uint8_t*)0x7fff001fed26 = t235;
    *(uint8_t*)0x7fff001fed25 = t236;
    *(uint8_t*)0x7fff001fed24 = t237;
    *(uint8_t*)0x7fff001fed23 = t238;
    *(uint8_t*)0x7fff001fed22 = t239;
    *(uint8_t*)0x7fff001fed21 = t240;
    *(uint64_t*)0x7fff001fed20 = v3015;

    // 0x14085b69c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t241;
    *(uint8_t*)0x7fff001fed1e = t242;
    *(uint8_t*)0x7fff001fed1d = t243;
    *(uint8_t*)0x7fff001fed1c = t244;
    *(uint8_t*)0x7fff001fed1b = t245;
    *(uint8_t*)0x7fff001fed1a = t246;
    *(uint8_t*)0x7fff001fed19 = t247;
    *(uint64_t*)0x7fff001fed18 = v3028;

    // 0x14085b6ab: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t248;
    *(uint8_t*)0x7fff001fed16 = t249;
    *(uint8_t*)0x7fff001fed15 = t250;
    *(uint8_t*)0x7fff001fed14 = t251;
    *(uint8_t*)0x7fff001fed13 = t252;
    *(uint8_t*)0x7fff001fed12 = t253;
    *(uint8_t*)0x7fff001fed11 = t254;
    *(uint64_t*)0x7fff001fed10 = v3041;

    // 0x14085b6ba: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t255;
    *(uint8_t*)0x7fff001fed0e = t256;
    *(uint8_t*)0x7fff001fed0d = t257;
    *(uint8_t*)0x7fff001fed0c = t258;
    *(uint8_t*)0x7fff001fed0b = t259;
    *(uint8_t*)0x7fff001fed0a = t260;
    *(uint8_t*)0x7fff001fed09 = t261;
    *(uint64_t*)0x7fff001fed08 = v3054;

    // 0x14085b6c9: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t262;
    *(uint8_t*)0x7fff001fed06 = t263;
    *(uint8_t*)0x7fff001fed05 = t264;
    *(uint8_t*)0x7fff001fed04 = t265;
    *(uint8_t*)0x7fff001fed03 = t266;
    *(uint8_t*)0x7fff001fed02 = t267;
    *(uint8_t*)0x7fff001fed01 = t268;
    *(uint64_t*)0x7fff001fed00 = v3067;

    // 0x14085b749: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3199;

    // 0x14085b77f: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3195;

    // 0x14085b790: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3290;

    // 0x14085b7ab: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x14085b7db: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3139;

    // 0x14085b80e: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3437;

    // 0x14085b828: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3459;

    // 0x14085b83c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3485;

    // 0x14085b846: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2987;

    // 0x14085b862: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3563;

    // 0x14085b870: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x8e;
    *(uint8_t*)0x7fff001fee06 = 0x92;
    *(uint8_t*)0x7fff001fee05 = 0x3a;
    *(uint8_t*)0x7fff001fee04 = 0x3;
    *(uint8_t*)0x7fff001fee03 = 0x83;
    *(uint8_t*)0x7fff001fee02 = 0xbe;
    *(uint8_t*)0x7fff001fee01 = 0xd6;
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x14085b8d3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3681;

    // 0x14085b8ea: test eax, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14085b906: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14085b91a: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14085b921: test r14w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14085ba45: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v4199;

    // 0x14085ba50: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3608;

    // 0x14085bad2: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v4369;

    // 0x14085bb4a: cmp ebx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14085bb56: cmp rax, r8
    *(bytes<0>*)<sym> = v4476;

    // 0x14085bb61: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4551;

    // 0x14085bb6b: cmp r11, r10
    *(bytes<0>*)<sym> = v4572;

    // 0x14085bb78: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v4602;

    // 0x14085bb86: mov qword ptr [r8 + rdi], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4602;

    // 0x14085bbd3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4712;

    // 0x14085bd20: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0xcd;
    *(uint8_t*)0x7fff001fed66 = 0x8b;
    *(uint8_t*)0x7fff001fed65 = 0x3d;
    *(uint8_t*)0x7fff001fed64 = 0xdd;
    *(uint8_t*)0x7fff001fed63 = 0x9c;
    *(uint8_t*)0x7fff001fed62 = 0x6e;
    *(uint8_t*)0x7fff001fed61 = 0xc0;
    *(uint64_t*)0x7fff001fed60 = v5086;

    // 0x14085bd5e: mov qword ptr [rdx + r13], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v4836;

    // 0x14085bd76: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf5ca56349d1da54a;

    // 0x14085bd83: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5211;

    // 0x14085bd96: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5237;

    // 0x14085be84: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xd4;
    *(uint8_t*)0x7fff001fed7e = 0xef;
    *(uint8_t*)0x7fff001fed7d = 0xf7;
    *(uint8_t*)0x7fff001fed7c = 0xdc;
    *(uint8_t*)0x7fff001fed7b = 0xdb;
    *(uint8_t*)0x7fff001fed7a = 0xfa;
    *(uint8_t*)0x7fff001fed79 = 0xe6;
    *(uint64_t*)0x7fff001fed78 = v5506;

    // 0x14085bebb: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5579;

    // 0x14085bed1: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5612;

    // 0x14085bf00: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5677;

    // 0x14085bf0f: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x63;
    *(uint8_t*)0x7fff001fed76 = 0x1d;
    *(uint8_t*)0x7fff001fed75 = 0x85;
    *(uint8_t*)0x7fff001fed74 = 0xf5;
    *(uint8_t*)0x7fff001fed73 = 0xa1;
    *(uint8_t*)0x7fff001fed72 = 0xc6;
    *(uint8_t*)0x7fff001fed71 = 0x60;
    *(uint64_t*)0x7fff001fed70 = v5706;

    // 0x14085c042: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6046;

    // 0x14085c053: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6072;

    // 0x14085c06c: and ecx, eax
    *(bytes<0>*)<sym> = t269;

    // 0x14085c071: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t270;
    *(uint8_t*)0x7fff001fee16 = t271;
    *(uint8_t*)0x7fff001fee15 = t272;
    *(uint8_t*)0x7fff001fee14 = t273;
    *(uint8_t*)0x7fff001fee13 = t274;
    *(uint8_t*)0x7fff001fee12 = t275;
    *(uint8_t*)0x7fff001fee11 = t276;
    *(uint64_t*)0x7fff001fee10 = v6117;

    // 0x14085c0e4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t277;
    *(uint8_t*)0x7fff001fee26 = t278;
    *(uint8_t*)0x7fff001fee25 = t279;
    *(uint8_t*)0x7fff001fee24 = t280;
    *(uint8_t*)0x7fff001fee23 = t281;
    *(uint8_t*)0x7fff001fee22 = t282;
    *(uint8_t*)0x7fff001fee21 = t283;
    *(uint64_t*)0x7fff001fee20 = v6291;

    // 0x14085c122: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6362;

    // 0x14085c13e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6395;

    // 0x14085c167: and esi, 0xeb2a61
    *(bytes<0>*)<sym> = t284;

    // 0x14085c16d: cmp r9, r11
    *(bytes<0>*)<sym> = t285;

    // 0x14085c170: adc edi, 0
    *(bytes<0>*)<sym> = t286;

    // 0x14085c176: cmp r9, rcx
    *(bytes<0>*)<sym> = t287;

    // 0x14085c179: sbb edi, esi
    *(bytes<0>*)<sym> = t288;

    // 0x14085c17b: add edi, 0x759530
    *(bytes<0>*)<sym> = t289;

    // 0x14085c1b2: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t290;
    *(uint8_t*)0x7fff001fedd6 = t291;
    *(uint8_t*)0x7fff001fedd5 = t292;
    *(uint8_t*)0x7fff001fedd4 = t293;
    *(uint8_t*)0x7fff001fedd3 = t274;
    *(uint8_t*)0x7fff001fedd2 = t275;
    *(uint8_t*)0x7fff001fedd1 = t276;
    *(uint64_t*)0x7fff001fedd0 = v6570;

    // 0x14085c1b9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t294;
    *(uint8_t*)0x7fff001fedb6 = t295;
    *(uint8_t*)0x7fff001fedb5 = t296;
    *(uint8_t*)0x7fff001fedb4 = t297;
    *(uint8_t*)0x7fff001fedb3 = t298;
    *(uint8_t*)0x7fff001fedb2 = t299;
    *(uint8_t*)0x7fff001fedb1 = t300;
    *(uint64_t*)0x7fff001fedb0 = v6592;

    // 0x14085c242: cmp qword ptr [rbp - 0xb8], 0
    *(bytes<0>*)<sym> = v5506;

    // 0x14085c255: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6790;

    // 0x14085c270: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6827;

    // 0x14085c38a: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = t301;
    *(uint8_t*)0x7fff001fee46 = t302;
    *(uint8_t*)0x7fff001fee45 = t303;
    *(uint8_t*)0x7fff001fee44 = t304;
    *(uint8_t*)0x7fff001fee43 = t305;
    *(uint8_t*)0x7fff001fee42 = t306;
    *(uint8_t*)0x7fff001fee41 = t307;
    *(uint64_t*)0x7fff001fee40 = v7158;

    // 0x14085c391: mov qword ptr [rax + 8], r10
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
    *(uint64_t*)0x7fff001fee48 = v7171;

    // 0x14085c395: mov qword ptr [rax + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t315;
    *(uint8_t*)0x7fff001fee76 = t316;
    *(uint8_t*)0x7fff001fee75 = t317;
    *(uint8_t*)0x7fff001fee74 = t318;
    *(uint8_t*)0x7fff001fee73 = t319;
    *(uint8_t*)0x7fff001fee72 = t320;
    *(uint8_t*)0x7fff001fee71 = t321;
    *(uint64_t*)0x7fff001fee70 = v6734;

    // 0x14085c399: mov qword ptr [rax + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t322;
    *(uint8_t*)0x7fff001feece = t323;
    *(uint8_t*)0x7fff001feecd = t324;
    *(uint8_t*)0x7fff001feecc = t325;
    *(uint8_t*)0x7fff001feecb = t326;
    *(uint8_t*)0x7fff001feeca = t327;
    *(uint8_t*)0x7fff001feec9 = t328;
    *(uint64_t*)0x7fff001feec8 = v6874;

    // 0x14085c3a0: mov qword ptr [rax + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t329;
    *(uint8_t*)0x7fff001feeee = t330;
    *(uint8_t*)0x7fff001feeed = t331;
    *(uint8_t*)0x7fff001feeec = t332;
    *(uint8_t*)0x7fff001feeeb = t333;
    *(uint8_t*)0x7fff001feeea = t334;
    *(uint8_t*)0x7fff001feee9 = t335;
    *(uint64_t*)0x7fff001feee8 = v6898;

    // 0x14085c3a7: mov qword ptr [rax + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7016;

    // 0x14085c3ae: mov qword ptr [rax + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t336;
    *(uint8_t*)0x7fff001fef3e = t337;
    *(uint8_t*)0x7fff001fef3d = t338;
    *(uint8_t*)0x7fff001fef3c = t339;
    *(uint8_t*)0x7fff001fef3b = t340;
    *(uint8_t*)0x7fff001fef3a = t341;
    *(uint8_t*)0x7fff001fef39 = t342;
    *(uint64_t*)0x7fff001fef38 = v7046;

    // 0x14085c3b5: mov qword ptr [rax + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t343;
    *(uint8_t*)0x7fff001fef46 = t344;
    *(uint8_t*)0x7fff001fef45 = t345;
    *(uint8_t*)0x7fff001fef44 = t346;
    *(uint8_t*)0x7fff001fef43 = t347;
    *(uint8_t*)0x7fff001fef42 = t348;
    *(uint8_t*)0x7fff001fef41 = t349;
    *(uint64_t*)0x7fff001fef40 = v7122;

    // 0x14085c3e8: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t350;
    *(uint8_t*)0x7fff001fef66 = t351;
    *(uint8_t*)0x7fff001fef65 = t352;
    *(uint8_t*)0x7fff001fef64 = t353;
    *(uint8_t*)0x7fff001fef63 = t354;
    *(uint8_t*)0x7fff001fef62 = t355;
    *(uint8_t*)0x7fff001fef61 = t356;
    *(uint64_t*)0x7fff001fef60 = v7306;

    // 0x14085c413: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t357;
    *(uint8_t*)0x7fff001fef9e = t358;
    *(uint8_t*)0x7fff001fef9d = t359;
    *(uint8_t*)0x7fff001fef9c = t360;
    *(uint8_t*)0x7fff001fef9b = t361;
    *(uint8_t*)0x7fff001fef9a = t362;
    *(uint8_t*)0x7fff001fef99 = t363;
    *(uint64_t*)0x7fff001fef98 = v7341;

    // 0x14085c472: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t364;
    *(uint8_t*)0x7fff001fefb6 = t365;
    *(uint8_t*)0x7fff001fefb5 = t366;
    *(uint8_t*)0x7fff001fefb4 = t367;
    *(uint8_t*)0x7fff001fefb3 = t368;
    *(uint8_t*)0x7fff001fefb2 = t369;
    *(uint8_t*)0x7fff001fefb1 = t370;
    *(uint64_t*)0x7fff001fefb0 = v7445;

    // 0x14085c4f9: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xfa;
    *(uint8_t*)0x7fff001fefde = 0xc3;
    *(uint8_t*)0x7fff001fefdd = 0xe5;
    *(uint8_t*)0x7fff001fefdc = 0x3d;
    *(uint8_t*)0x7fff001fefdb = 0x23;
    *(uint8_t*)0x7fff001fefda = 0x2b;
    *(uint8_t*)0x7fff001fefd9 = 0x34;
    *(uint64_t*)0x7fff001fefd8 = v7580;

    // 0x1403b611a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x61;
    *(uint64_t*)0x7fff001fee38 = 0x1403b611f;

    // 0x1403b6127: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x61;
    *(uint64_t*)0x7fff001feff8 = 0x1403b612b;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t371;
    *(uint8_t*)0x7fff001feff6 = t372;
    *(uint8_t*)0x7fff001feff5 = t373;
    *(uint8_t*)0x7fff001feff4 = t374;
    *(uint8_t*)0x7fff001feff3 = t375;
    *(uint8_t*)0x7fff001feff2 = t376;
    *(uint8_t*)0x7fff001feff1 = t377;
    *(uint64_t*)0x7fff001feff0 = v7847;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t378;
    *(uint8_t*)0x7fff001fefee = t379;
    *(uint8_t*)0x7fff001fefed = t380;
    *(uint8_t*)0x7fff001fefec = t381;
    *(uint8_t*)0x7fff001fefeb = t382;
    *(uint8_t*)0x7fff001fefea = t383;
    *(uint8_t*)0x7fff001fefe9 = t384;
    *(uint64_t*)0x7fff001fefe8 = v7879;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t385;
    *(uint8_t*)0x7fff001fefe6 = t386;
    *(uint8_t*)0x7fff001fefe5 = t387;
    *(uint8_t*)0x7fff001fefe4 = t388;
    *(uint8_t*)0x7fff001fefe3 = t389;
    *(uint8_t*)0x7fff001fefe2 = t390;
    *(uint8_t*)0x7fff001fefe1 = t391;
    *(uint64_t*)0x7fff001fefe0 = v7877;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x9c571344764d74c4: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t392;
    *(uint8_t*)0xf31931142fbf666e = t392;

    // 0x9c571344764d74c6: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t393;
    *(uint8_t*)0xf31931142fbf666e = t393;

    // 0x9c571344764d74c8: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t394;
    *(uint8_t*)0xf31931142fbf666e = t394;

    // 0x9c571344764d74ca: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t395;
    *(uint8_t*)0xf31931142fbf666e = t395;

    // 0x9c571344764d74cc: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t396;
    *(uint8_t*)0xf31931142fbf666e = t396;

    // 0x9c571344764d74ce: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t397;
    *(uint8_t*)0xf31931142fbf666e = t397;

    // 0x9c571344764d74d0: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t398;
    *(uint8_t*)0xf31931142fbf666e = t398;

    // 0x9c571344764d74d2: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t399;
    *(uint8_t*)0xf31931142fbf666e = t399;

    // 0x9c571344764d74d4: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t400;
    *(uint8_t*)0xf31931142fbf666e = t400;

    // 0x9c571344764d74d6: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t401;
    *(uint8_t*)0xf31931142fbf666e = t401;

    // 0x9c571344764d74d8: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t402;
    *(uint8_t*)0xf31931142fbf666e = t402;

    // 0x9c571344764d74da: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t403;
    *(uint8_t*)0xf31931142fbf666e = t403;

    // 0x9c571344764d74dc: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t404;
    *(uint8_t*)0xf31931142fbf666e = t404;

    // 0x9c571344764d74de: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t405;
    *(uint8_t*)0xf31931142fbf666e = t405;

    // 0x9c571344764d74e0: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t406;
    *(uint8_t*)0xf31931142fbf666e = t406;

    // 0x9c571344764d74e2: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t407;
    *(uint8_t*)0xf31931142fbf666e = t407;

    // 0x9c571344764d74e4: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t408;
    *(uint8_t*)0xf31931142fbf666e = t408;

    // 0x9c571344764d74e6: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t409;
    *(uint8_t*)0xf31931142fbf666e = t409;

    // 0x9c571344764d74e8: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t410;
    *(uint8_t*)0xf31931142fbf666e = t410;

    // 0x9c571344764d74ea: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t411;
    *(uint8_t*)0xf31931142fbf666e = t411;

    // 0x9c571344764d74ec: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t412;
    *(uint8_t*)0xf31931142fbf666e = t412;

    // 0x9c571344764d74ee: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t413;
    *(uint8_t*)0xf31931142fbf666e = t413;

    // 0x9c571344764d74f0: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t414;
    *(uint8_t*)0xf31931142fbf666e = t414;

    // 0x9c571344764d74f2: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t415;
    *(uint8_t*)0xf31931142fbf666e = t415;

    // 0x9c571344764d74f4: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t416;
    *(uint8_t*)0xf31931142fbf666e = t416;

    // 0x9c571344764d74f6: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t417;
    *(uint8_t*)0xf31931142fbf666e = t417;

    // 0x9c571344764d74f8: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t418;
    *(uint8_t*)0xf31931142fbf666e = t418;

    // 0x9c571344764d74fa: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t419;
    *(uint8_t*)0xf31931142fbf666e = t419;

    // 0x9c571344764d74fc: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t420;
    *(uint8_t*)0xf31931142fbf666e = t420;

    // 0x9c571344764d74fe: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t421;
    *(uint8_t*)0xf31931142fbf666e = t421;

    // 0x9c571344764d7500: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t422;
    *(uint8_t*)0xf31931142fbf666e = t422;

    // 0x9c571344764d7502: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t423;
    *(uint8_t*)0xf31931142fbf666e = t423;

    // 0x9c571344764d7504: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t424;
    *(uint8_t*)0xf31931142fbf666e = t424;

    // 0x9c571344764d7506: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t425;
    *(uint8_t*)0xf31931142fbf666e = t425;

    // 0x9c571344764d7508: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t426;
    *(uint8_t*)0xf31931142fbf666e = t426;

    // 0x9c571344764d750a: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t427;
    *(uint8_t*)0xf31931142fbf666e = t427;

    // 0x9c571344764d750c: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t428;
    *(uint8_t*)0xf31931142fbf666e = t428;

    // 0x9c571344764d750e: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t429;
    *(uint8_t*)0xf31931142fbf666e = t429;

    // 0x9c571344764d7510: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t430;
    *(uint8_t*)0xf31931142fbf666e = t430;

    // 0x9c571344764d7512: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t431;
    *(uint8_t*)0xf31931142fbf666e = t431;

    // 0x9c571344764d7514: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t432;
    *(uint8_t*)0xf31931142fbf666e = t432;

    // 0x9c571344764d7516: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t433;
    *(uint8_t*)0xf31931142fbf666e = t433;

    // 0x9c571344764d7518: add byte ptr [rax], al
    *(uint8_t*)0xf31931142fbf666e = t434;
    *(uint8_t*)0xf31931142fbf666e = t434;
```
