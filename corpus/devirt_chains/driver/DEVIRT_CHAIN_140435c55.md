# Devirtualized pseudocode — chain driver_140435c55

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140435c55` |
| seed | `0x724a4daad8b79ef0` |
| insns_emulated | `3527` |
| expected_insns | `858` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x42872164ab55a453` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 818 |
| raw mem_writes | 6288 |
| stmts after lifting | 1976 |
| constant-only writes before fold | 1143 |
| constant-only writes after fold  | 1143 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 560 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x42872164ab558ff5
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x42872164ab55a455
```

## CSE common sub-expressions

```
    t1 = (v2845 - v2843)
    t2 = (v2870 + v2860)
    t3 = (v2885 + v2877)
    t4 = (v2901 + v2847)
    t5 = (v2938 - v2919)
    t6 = (v2959 + v2940)
    t7 = (v2982 + v2860)
    t8 = (v2997 + v2989)
    t9 = (v4669 ^ v4665)
   t10 = (v4671 * v4665)
   t11 = (v4682 >> 0x3c)
   t12 = (v4691 >> 0x20)
   t13 = (v4693 >> (zext<64>(extract<7:0>(v4684)) & 0x3f))
   t14 = (v4709 ^ v4707)
   t15 = (v4711 * v4707)
   t16 = (v4722 >> 0x3c)
   t17 = (v4731 >> 0x20)
   t18 = (v4733 >> (zext<64>(extract<7:0>(v4724)) & 0x3f))
   t19 = (v4700 ^ v4678)
   t20 = (v4747 * v4665)
   t21 = (v4740 ^ v4718)
   t22 = (v4758 * v4707)
   t23 = (v4765 ^ v4754)
   t24 = (v4825 ^ v4818)
   t25 = concat(0x0, ((v4839 == 0) ? 0x1 : 0x0))
   t26 = (v4856 ^ v4854)
   t27 = (v4858 * v4854)
   t28 = (v4869 >> 0x3c)
   t29 = (v4878 >> 0x20)
   t30 = (v4880 >> (zext<64>(extract<7:0>(v4871)) & 0x3f))
   t31 = (v4887 ^ v4865)
   t32 = (v4894 * v4854)
   t33 = (v4901 ^ v4754)
   t34 = (v4912 ^ v4905)
   t35 = concat(0x0, ((v4926 == 0) ? 0x1 : 0x0))
   t36 = (v4921 | v4834)
   t37 = concat(extract<63:8>(v4834), ((v4946 == 1) ? 0x1 : 0x0))
   t38 = (v4952 ^ v4950)
   t39 = (v4956 * v4950)
   t40 = (v4967 >> 0x3c)
   t41 = (v4976 >> 0x20)
   t42 = (v4978 >> (zext<64>(extract<7:0>(v4969)) & 0x3f))
   t43 = concat(extract<63:8>(v4834), (((v4946 == 1) ? 0x1 : 0x0) & 0x1))
   t44 = (v4985 ^ v4963)
   t45 = (v5014 * v4950)
   t46 = (v5021 ^ v4754)
   t47 = concat(0x0, ((v5054 == 0) ? 0x1 : 0x0))
   t48 = concat(0x0, ((v5054 == 1) ? 0x1 : 0x0))
   t49 = (v4954 ^ v5073)
   t50 = (v5075 * v5073)
   t51 = (v5086 >> 0x3c)
   t52 = (v5095 >> 0x20)
   t53 = (v5097 >> (zext<64>(extract<7:0>(v5088)) & 0x3f))
   t54 = zext<?>(v5112)
   t55 = zext<?>(v5115)
   t56 = (v5104 ^ v5082)
   t57 = (v5136 * v5073)
   t58 = (v5143 ^ v4754)
   t59 = (v5165 - v4657)
   t60 = (v5167 - v4814)
   t61 = (v5225 + v5175)
   t62 = (v5227 * v5123)
   t63 = (v4814 + v5380)
   t64 = (v5395 + v4657)
   t65 = (v5405 - v5397)
   t66 = (v5604 - v5380)
   t67 = (v5628 + v5620)
   t68 = (v5397 + v3092)
   t69 = (v5654 + v5646)
   t70 = (v5721 - v5723)
   t71 = (v5713 ^ v3198)
   t72 = (v5754 - v5737)
   t73 = (v5775 - v5737)
   t74 = (v5777 - v5769)
   t75 = -(v5737)
   t76 = (v5795 - v5769)
   t77 = (v5769 + v5737)
   t78 = (v5819 | v4801)
   t79 = (v5785 * v5821)
   t80 = (v5803 - v5828)
   t81 = (v5811 + v5828)
   t82 = (v5869 - v5876)
   t83 = (v5886 + v5878)
   t84 = (v5905 - v5876)
   t85 = (v5907 + v5898)
   t86 = (v5888 * v5821)
   t87 = (v5923 + v5876)
   t88 = (v5915 - v5923)
   t89 = (v5937 + v5929)
   t90 = (v5974 * v5773)
   t91 = concat(extract<63:8>(v5859), 0x1)
   t92 = concat(extract<63:8>(v5859), 0x0)
   t93 = (v6049 * v5773)
   t94 = (v6060 * v6056)
   t95 = (v6062 + v5976)
   t96 = (v6056 * v5972)
   t97 = (v6078 * v5773)
   t98 = (v6074 + v6080)
   t99 = (v6126 - v6119)
  t100 = (v6136 + v6128)
  t101 = (v5747 | v5821)
  t102 = (v6202 * v6138)
  t103 = (v6215 + v2818)
  t104 = (v6222 - v6119)
  t105 = (v6230 - v6209)
  t106 = (v6246 + v6238)
  t107 = (v6209 + v6119)
  t108 = (v6264 + v6256)
  t109 = (v6335 * v6351)
  t110 = (v6333 + v6353)
  t111 = (v6343 - v6353)
  t112 = (v6405 | v6398)
  t113 = (v6414 | v6407)
  t114 = (v6430 * v6423)
  t115 = (v6436 + v6432)
  t116 = (v6438 * v3198)
  t117 = (v6452 + v6450)
  t118 = (v6454 - v6191)
  t119 = (v6470 * v5821)
  t120 = (v6482 * v6084)
  t121 = (v6501 & v6488)
  t122 = (v6484 >> 0x24)
  t123 = zext<?>(v6532)
  t124 = (v6503 + v6450)
  t125 = (v6533 << 0x24)
  t126 = (v6552 + v6560)
  t127 = (v6567 - v6191)
  t128 = (v6585 - v6478)
  t129 = (v6605 + v6191)
  t130 = (v6613 + v6478)
  t131 = (v6629 + v6621)
  t132 = (v6721 * v6351)
  t133 = (v6731 + v6741)
  t134 = (v6795 + v5147)
  t135 = (v6803 * v6351)
  t136 = (v6821 + v6829)
  t137 = (v6963 * v6739)
  t138 = (v6953 - v6971)
  t139 = (v6983 + v6975)
  t140 = (v7005 + v6997)
  t141 = (v7043 + v6971)
  t142 = (v7075 + v7067)
  t143 = (v7077 + v5681)
  t144 = extract<63:56>(v2048)
  t145 = extract<55:48>(v2048)
  t146 = extract<47:40>(v2048)
  t147 = extract<39:32>(v2048)
  t148 = extract<31:24>(v2048)
  t149 = extract<23:16>(v2048)
  t150 = extract<15:8>(v2048)
  t151 = extract<63:56>(v2050)
  t152 = extract<55:48>(v2050)
  t153 = extract<47:40>(v2050)
  t154 = extract<39:32>(v2050)
  t155 = extract<31:24>(v2050)
  t156 = extract<23:16>(v2050)
  t157 = extract<15:8>(v2050)
  t158 = extract<63:56>(v2054)
  t159 = extract<55:48>(v2054)
  t160 = extract<47:40>(v2054)
  t161 = extract<39:32>(v2054)
  t162 = extract<31:24>(v2054)
  t163 = extract<23:16>(v2054)
  t164 = extract<15:8>(v2054)
  t165 = extract<63:56>(v2058)
  t166 = extract<55:48>(v2058)
  t167 = extract<47:40>(v2058)
  t168 = extract<39:32>(v2058)
  t169 = extract<31:24>(v2058)
  t170 = extract<23:16>(v2058)
  t171 = extract<15:8>(v2058)
  t172 = extract<63:56>(v2056)
  t173 = extract<55:48>(v2056)
  t174 = extract<47:40>(v2056)
  t175 = extract<39:32>(v2056)
  t176 = extract<31:24>(v2056)
  t177 = extract<23:16>(v2056)
  t178 = extract<15:8>(v2056)
  t179 = extract<63:56>(v2051)
  t180 = extract<55:48>(v2051)
  t181 = extract<47:40>(v2051)
  t182 = extract<39:32>(v2051)
  t183 = extract<31:24>(v2051)
  t184 = extract<23:16>(v2051)
  t185 = extract<15:8>(v2051)
  t186 = extract<63:56>(v2053)
  t187 = extract<55:48>(v2053)
  t188 = extract<47:40>(v2053)
  t189 = extract<39:32>(v2053)
  t190 = extract<31:24>(v2053)
  t191 = extract<23:16>(v2053)
  t192 = extract<15:8>(v2053)
  t193 = extract<63:56>(v2055)
  t194 = extract<55:48>(v2055)
  t195 = extract<47:40>(v2055)
  t196 = extract<39:32>(v2055)
  t197 = extract<31:24>(v2055)
  t198 = extract<23:16>(v2055)
  t199 = extract<15:8>(v2055)
  t200 = extract<63:56>(v2057)
  t201 = extract<55:48>(v2057)
  t202 = extract<47:40>(v2057)
  t203 = extract<39:32>(v2057)
  t204 = extract<31:24>(v2057)
  t205 = extract<23:16>(v2057)
  t206 = extract<15:8>(v2057)
  t207 = extract<63:56>(v2403)
  t208 = extract<55:48>(v2403)
  t209 = extract<47:40>(v2403)
  t210 = extract<39:32>(v2403)
  t211 = extract<31:24>(v2403)
  t212 = extract<23:16>(v2403)
  t213 = extract<15:8>(v2403)
  t214 = extract<63:56>(v2059)
  t215 = extract<55:48>(v2059)
  t216 = extract<47:40>(v2059)
  t217 = extract<39:32>(v2059)
  t218 = extract<31:24>(v2059)
  t219 = extract<23:16>(v2059)
  t220 = extract<15:8>(v2059)
  t221 = extract<63:56>(v2049)
  t222 = extract<55:48>(v2049)
  t223 = extract<47:40>(v2049)
  t224 = extract<39:32>(v2049)
  t225 = extract<31:24>(v2049)
  t226 = extract<23:16>(v2049)
  t227 = extract<15:8>(v2049)
  t228 = extract<63:56>(v2818)
  t229 = extract<55:48>(v2818)
  t230 = extract<47:40>(v2818)
  t231 = extract<39:32>(v2818)
  t232 = extract<31:24>(v2818)
  t233 = extract<23:16>(v2818)
  t234 = extract<15:8>(v2818)
  t235 = extract<63:56>(v2919)
  t236 = extract<55:48>(v2919)
  t237 = extract<47:40>(v2919)
  t238 = extract<39:32>(v2919)
  t239 = extract<31:24>(v2919)
  t240 = extract<23:16>(v2919)
  t241 = extract<15:8>(v2919)
  t242 = extract<63:56>(v2940)
  t243 = extract<55:48>(v2940)
  t244 = extract<47:40>(v2940)
  t245 = extract<39:32>(v2940)
  t246 = extract<31:24>(v2940)
  t247 = extract<23:16>(v2940)
  t248 = extract<15:8>(v2940)
  t249 = extract<63:56>(v2961)
  t250 = extract<55:48>(v2961)
  t251 = extract<47:40>(v2961)
  t252 = extract<39:32>(v2961)
  t253 = extract<31:24>(v2961)
  t254 = extract<23:16>(v2961)
  t255 = extract<15:8>(v2961)
  t256 = extract<63:56>(v3118)
  t257 = extract<55:48>(v3118)
  t258 = extract<47:40>(v3118)
  t259 = extract<39:32>(v3118)
  t260 = extract<31:24>(v3118)
  t261 = extract<23:16>(v3118)
  t262 = extract<15:8>(v3118)
  t263 = extract<63:56>(v3131)
  t264 = extract<55:48>(v3131)
  t265 = extract<47:40>(v3131)
  t266 = extract<39:32>(v3131)
  t267 = extract<31:24>(v3131)
  t268 = extract<23:16>(v3131)
  t269 = extract<15:8>(v3131)
  t270 = extract<63:56>(v3144)
  t271 = extract<55:48>(v3144)
  t272 = extract<47:40>(v3144)
  t273 = extract<39:32>(v3144)
  t274 = extract<31:24>(v3144)
  t275 = extract<23:16>(v3144)
  t276 = extract<15:8>(v3144)
  t277 = extract<63:56>(v3170)
  t278 = extract<55:48>(v3170)
  t279 = extract<47:40>(v3170)
  t280 = extract<39:32>(v3170)
  t281 = extract<31:24>(v3170)
  t282 = extract<23:16>(v3170)
  t283 = extract<15:8>(v3170)
  t284 = extract<63:56>(v3185)
  t285 = extract<55:48>(v3185)
  t286 = extract<47:40>(v3185)
  t287 = extract<39:32>(v3185)
  t288 = extract<31:24>(v3185)
  t289 = extract<23:16>(v3185)
  t290 = extract<15:8>(v3185)
  t291 = extract<63:56>(v3198)
  t292 = extract<55:48>(v3198)
  t293 = extract<47:40>(v3198)
  t294 = extract<39:32>(v3198)
  t295 = extract<31:24>(v3198)
  t296 = extract<23:16>(v3198)
  t297 = extract<15:8>(v3198)
  t298 = extract<63:56>(v3211)
  t299 = extract<55:48>(v3211)
  t300 = extract<47:40>(v3211)
  t301 = extract<39:32>(v3211)
  t302 = extract<31:24>(v3211)
  t303 = extract<23:16>(v3211)
  t304 = extract<15:8>(v3211)
  t305 = (v5025 - v5032)
  t306 = (((v4946 == 1) ? 0x1 : 0x0) & 0x1)
  t307 = zext<?>(v5111)
  t308 = (extract<31:0>(v5071) & v5112)
  t309 = extract<63:56>(v5116)
  t310 = extract<55:48>(v5116)
  t311 = extract<47:40>(v5116)
  t312 = extract<39:32>(v5116)
  t313 = extract<31:24>(v5115)
  t314 = extract<23:16>(v5115)
  t315 = extract<15:8>(v5115)
  t316 = extract<63:56>(v5147)
  t317 = extract<55:48>(v5147)
  t318 = extract<47:40>(v5147)
  t319 = extract<39:32>(v5147)
  t320 = extract<31:24>(v5147)
  t321 = extract<23:16>(v5147)
  t322 = extract<15:8>(v5147)
  t323 = extract<63:56>(v5681)
  t324 = extract<55:48>(v5681)
  t325 = extract<47:40>(v5681)
  t326 = extract<39:32>(v5681)
  t327 = extract<31:24>(v5681)
  t328 = extract<23:16>(v5681)
  t329 = extract<15:8>(v5681)
  t330 = extract<63:56>(v5859)
  t331 = extract<55:48>(v5859)
  t332 = extract<47:40>(v5859)
  t333 = extract<39:32>(v5859)
  t334 = extract<31:24>(v5859)
  t335 = extract<23:16>(v5859)
  t336 = extract<15:8>(v5859)
  t337 = extract<63:56>(v5951)
  t338 = extract<55:48>(v5951)
  t339 = extract<47:40>(v5951)
  t340 = extract<39:32>(v5951)
  t341 = extract<31:24>(v5951)
  t342 = extract<23:16>(v5951)
  t343 = extract<15:8>(v5951)
  t344 = extract<63:56>(v6098)
  t345 = extract<55:48>(v6098)
  t346 = extract<47:40>(v6098)
  t347 = extract<39:32>(v6098)
  t348 = extract<31:24>(v6098)
  t349 = extract<23:16>(v6098)
  t350 = extract<15:8>(v6098)
  t351 = extract<63:56>(v6278)
  t352 = extract<55:48>(v6278)
  t353 = extract<47:40>(v6278)
  t354 = extract<39:32>(v6278)
  t355 = extract<31:24>(v6278)
  t356 = extract<23:16>(v6278)
  t357 = extract<15:8>(v6278)
  t358 = extract<63:56>(v6377)
  t359 = extract<55:48>(v6377)
  t360 = extract<47:40>(v6377)
  t361 = extract<39:32>(v6377)
  t362 = extract<31:24>(v6377)
  t363 = extract<23:16>(v6377)
  t364 = extract<15:8>(v6377)
  t365 = (extract<31:0>(v6517) + zext<?>(v6526))
  t366 = extract<63:56>(v6446)
  t367 = extract<55:48>(v6446)
  t368 = extract<47:40>(v6446)
  t369 = extract<39:32>(v6446)
  t370 = extract<31:24>(v6446)
  t371 = extract<23:16>(v6446)
  t372 = extract<15:8>(v6446)
  t373 = extract<63:56>(v6639)
  t374 = extract<55:48>(v6639)
  t375 = extract<47:40>(v6639)
  t376 = extract<39:32>(v6639)
  t377 = extract<31:24>(v6639)
  t378 = extract<23:16>(v6639)
  t379 = extract<15:8>(v6639)
  t380 = extract<63:56>(v6745)
  t381 = extract<55:48>(v6745)
  t382 = extract<47:40>(v6745)
  t383 = extract<39:32>(v6745)
  t384 = extract<31:24>(v6745)
  t385 = extract<23:16>(v6745)
  t386 = extract<15:8>(v6745)
  t387 = extract<63:56>(v6833)
  t388 = extract<55:48>(v6833)
  t389 = extract<47:40>(v6833)
  t390 = extract<39:32>(v6833)
  t391 = extract<31:24>(v6833)
  t392 = extract<23:16>(v6833)
  t393 = extract<15:8>(v6833)
  t394 = extract<7:0>(v7151)
  t395 = (0x2 * extract<7:0>(v7151))
  t396 = (0x3 * extract<7:0>(v7151))
  t397 = (0x4 * extract<7:0>(v7151))
  t398 = (0x5 * extract<7:0>(v7151))
  t399 = (0x6 * extract<7:0>(v7151))
  t400 = (0x7 * extract<7:0>(v7151))
  t401 = (0x8 * extract<7:0>(v7151))
  t402 = (0x9 * extract<7:0>(v7151))
  t403 = (0xa * extract<7:0>(v7151))
  t404 = (0xb * extract<7:0>(v7151))
  t405 = (0xc * extract<7:0>(v7151))
  t406 = (0xd * extract<7:0>(v7151))
  t407 = (0xe * extract<7:0>(v7151))
  t408 = (0xf * extract<7:0>(v7151))
  t409 = (0x10 * extract<7:0>(v7151))
  t410 = (0x11 * extract<7:0>(v7151))
  t411 = (0x12 * extract<7:0>(v7151))
  t412 = (0x13 * extract<7:0>(v7151))
  t413 = (0x14 * extract<7:0>(v7151))
  t414 = (0x15 * extract<7:0>(v7151))
  t415 = (0x16 * extract<7:0>(v7151))
  t416 = (0x17 * extract<7:0>(v7151))
  t417 = (0x18 * extract<7:0>(v7151))
  t418 = (0x19 * extract<7:0>(v7151))
  t419 = (0x1a * extract<7:0>(v7151))
  t420 = (0x1b * extract<7:0>(v7151))
  t421 = (0x1c * extract<7:0>(v7151))
  t422 = (0x1d * extract<7:0>(v7151))
  t423 = (0x1e * extract<7:0>(v7151))
  t424 = (0x1f * extract<7:0>(v7151))
  t425 = (0x20 * extract<7:0>(v7151))
  t426 = (0x21 * extract<7:0>(v7151))
  t427 = (0x22 * extract<7:0>(v7151))
  t428 = (0x23 * extract<7:0>(v7151))
  t429 = (0x24 * extract<7:0>(v7151))
  t430 = (0x25 * extract<7:0>(v7151))
  t431 = (0x26 * extract<7:0>(v7151))
  t432 = (0x27 * extract<7:0>(v7151))
  t433 = (0x28 * extract<7:0>(v7151))
  t434 = (0x29 * extract<7:0>(v7151))
  t435 = (0x2a * extract<7:0>(v7151))
  t436 = (0x2b * extract<7:0>(v7151))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14010a0ab: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141238b6a: mov rbp, rsp
    rbp = v2796;

    // 0x141238b74: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141238b7c: mov r8, r12
    r8 = v2673;

    // 0x141238b7f: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v2757;

    // 0x141238ba2: mov rcx, rdx
    rcx = v2818;

    // 0x141238ba5: mov rsi, rdx
    rsi = v2818;

    // 0x141238bac: sub rcx, r14
    rcx = t1;

    // 0x141238bbc: add rdx, rcx
    rdx = t2;

    // 0x141238bc9: add rax, rdx
    rax = t3;

    // 0x141238be4: add rdx, rsi
    rdx = t4;

    // 0x141238bf8: sub rsi, rdx
    rsi = t5;

    // 0x141238c02: mov rdx, qword ptr [r8 + 0x170]
    rdx = v2049;

    // 0x141238c09: add rdx, rsi
    rdx = t6;

    // 0x141238c20: add rdx, rcx
    rdx = t7;

    // 0x141238c2d: add rsi, rdx
    rsi = t8;

    // 0x141238c66: mov rcx, qword ptr [r8 + 0xa8]
    rcx = v2315;

    // 0x141238c87: mov rdi, qword ptr [r8]
    rdi = v2710;

    // 0x141238c8e: mov rdi, r8
    rdi = v2820;

    // 0x141238c98: mov r8, qword ptr [r8 + 8]
    r8 = v2048;

    // 0x141238ca3: mov r8, qword ptr [rdi + 0x30]
    r8 = v2050;

    // 0x141238cae: mov r8, qword ptr [rdi + 0x88]
    r8 = v2058;

    // 0x141238cbc: mov r8, qword ptr [rdi + 0xc0]
    r8 = v2390;

    // 0x141238cc7: mov r9, qword ptr [rdi + 0xe8]
    r9 = v2051;

    // 0x141238cd5: mov rbx, qword ptr [rdi + 0xf0]
    rbx = v2406;

    // 0x141238cdc: mov r9, qword ptr [rdi + 0xf8]
    r9 = v2053;

    // 0x141238cea: mov r9, qword ptr [rdi + 0x150]
    r9 = v2403;

    // 0x141238cf5: mov r9, qword ptr [rdi + 0x158]
    r9 = v2059;

    // 0x141238d00: mov r9, qword ptr [rdi + 0x1a0]
    r9 = v2742;

    // 0x141238d1a: imul rdx, r10
    rdx = v3084;

    // 0x141238d82: imul rsi, r8
    rsi = v3340;

    // 0x141238d94: mov rsi, rbx
    rsi = v3183;

    // 0x141238da5: mov rax, rsi
    rax = v3417;

    // 0x141238dab: mov rcx, rax
    rcx = v3428;

    // 0x141238dbb: mov r15, rax
    r15 = v3437;

    // 0x141238dda: mov r14, rbx
    r14 = v3183;

    // 0x141238e05: mov r15, r11
    r15 = v2822;

    // 0x141238e08: add rax, rcx
    rax = v3433;

    // 0x141238e17: mov rbx, rax
    rbx = v3539;

    // 0x141238e1d: add rbx, rbx
    rbx = v3559;

    // 0x141238e20: lea rcx, [rax + rdi]
    rcx = v3555;

    // 0x141238e24: mov r11, rcx
    r11 = v3574;

    // 0x141238e27: sub rcx, rbx
    rcx = v3574;

    // 0x141238e2d: mov rbx, rax
    rbx = v3539;

    // 0x141238e6e: mov rcx, rbx
    rcx = v3702;

    // 0x141238e78: mov rax, qword ptr [rbp - 0x70]
    rax = v3157;

    // 0x141238e9f: imul rdx, r8
    rdx = v3742;

    // 0x141238ec7: add r13, rsi
    r13 = v3799;

    // 0x141238ed4: mov rsi, r9
    rsi = v3224;

    // 0x141238ede: mov rcx, rsi
    rcx = v3830;

    // 0x141238ee5: mov rdx, rsi
    rdx = v3830;

    // 0x141238ef9: mov rbx, r9
    rbx = v3224;

    // 0x141238f03: mov rcx, rbx
    rcx = v3870;

    // 0x141238f0a: mov r8, rbx
    r8 = v3870;

    // 0x141238f2c: mov rdi, r9
    rdi = v3224;

    // 0x141238f36: mov rcx, rdi
    rcx = v3932;

    // 0x141238f3d: mov rax, rdi
    rax = v3932;

    // 0x141238f5b: mov rdi, r9
    rdi = v3224;

    // 0x141238f65: mov rcx, rdi
    rcx = v3990;

    // 0x141238f6c: mov rbx, rdi
    rbx = v3990;

    // 0x141238fcb: mov rcx, r9
    rcx = v4108;

    // 0x141238fd2: mov rbx, r9
    rbx = v4108;

    // 0x141238ffd: mov r8, rcx
    r8 = v4169;

    // 0x14123900e: mov rax, r14
    rax = v3485;

    // 0x141239011: mov rdx, r14
    rdx = v3485;

    // 0x141239014: xor rdx, rdi
    rdx = v4189;

    // 0x14123901b: mov rcx, rdx
    rcx = v4202;

    // 0x141239022: mov rsi, rdx
    rsi = v4202;

    // 0x141239039: mov rbx, r14
    rbx = v3485;

    // 0x14123903c: xor rbx, r9
    rbx = v4238;

    // 0x141239043: mov rcx, rbx
    rcx = v4249;

    // 0x14123904a: mov rdx, rbx
    rdx = v4249;

    // 0x141239051: shr rdx, cl
    rdx = v4264;

    // 0x14123906c: mov r9, r14
    r9 = v3485;

    // 0x14123906f: xor r9, rdi
    r9 = v4300;

    // 0x141239076: mov rcx, r9
    rcx = v4311;

    // 0x14123907d: mov rbx, r9
    rbx = v4311;

    // 0x141239094: mov rsi, rcx
    rsi = v4342;

    // 0x1412390c0: mov r12, r15
    r12 = v3537;

    // 0x1412390d7: sub rdi, r11
    rdi = v4426;

    // 0x1412390da: imul rdi, rcx
    rdi = v4428;

    // 0x1412390de: mov rcx, rsi
    rcx = v4349;

    // 0x1412390f8: xor r14, rsi
    r14 = v4451;

    // 0x1412390ff: mov rcx, r14
    rcx = v4471;

    // 0x141239106: mov r9, r14
    r9 = v4471;

    // 0x141239140: mov r8, rsi
    r8 = v4551;

    // 0x141239151: xor rax, rsi
    rax = v4571;

    // 0x141239158: mov rcx, rax
    rcx = v4580;

    // 0x14123915f: mov r10, rax
    r10 = v4580;

    // 0x141239173: add rdi, r11
    rdi = v4436;

    // 0x14123918a: add r14, rdi
    r14 = v4627;

    // 0x141239197: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3211;

    // 0x14123919b: mov rdx, rsi
    rdx = v4667;

    // 0x14123919e: xor rdx, rax
    rdx = t9;

    // 0x1412391a1: imul rdx, rax
    rdx = t10;

    // 0x1412391a5: mov rcx, rdx
    rcx = v4678;

    // 0x1412391a8: shr rcx, 0x3c
    rcx = t11;

    // 0x1412391ac: mov r10, rdx
    r10 = v4678;

    // 0x1412391af: shr r10, 0x20
    r10 = t12;

    // 0x1412391b3: shr r10, cl
    r10 = t13;

    // 0x1412391c0: mov r9, rsi
    r9 = v4667;

    // 0x1412391c3: xor r9, rdi
    r9 = t14;

    // 0x1412391c6: imul r9, rdi
    r9 = t15;

    // 0x1412391ca: mov rcx, r9
    rcx = v4718;

    // 0x1412391cd: shr rcx, 0x3c
    rcx = t16;

    // 0x1412391d1: mov rbx, r9
    rbx = v4718;

    // 0x1412391d4: shr rbx, 0x20
    rbx = t17;

    // 0x1412391d8: shr rbx, cl
    rbx = t18;

    // 0x1412391db: xor r10, rdx
    r10 = t19;

    // 0x1412391de: imul r10, rax
    r10 = t20;

    // 0x1412391e2: xor rbx, r9
    rbx = t21;

    // 0x1412391e5: imul rbx, rdi
    rbx = t22;

    // 0x1412391e9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3311;

    // 0x14123920a: imul r15, rax
    r15 = v4793;

    // 0x14123920e: xor rbx, r10
    rbx = t23;

    // 0x14123921d: xor rax, rbx
    rax = t24;

    // 0x141239220: setne cl
    rcx = t25;

    // 0x141239234: mov r9, rsi
    r9 = v4667;

    // 0x141239237: xor r9, rdx
    r9 = t26;

    // 0x14123923a: imul r9, rdx
    r9 = t27;

    // 0x14123923e: mov rcx, r9
    rcx = v4865;

    // 0x141239241: shr rcx, 0x3c
    rcx = t28;

    // 0x141239245: mov rbx, r9
    rbx = v4865;

    // 0x141239248: shr rbx, 0x20
    rbx = t29;

    // 0x14123924c: shr rbx, cl
    rbx = t30;

    // 0x14123924f: xor rbx, r9
    rbx = t31;

    // 0x141239252: imul rbx, rdx
    rbx = t32;

    // 0x141239256: xor rbx, r10
    rbx = t33;

    // 0x141239265: xor rcx, rbx
    rcx = t34;

    // 0x141239268: setne dl
    rdx = t35;

    // 0x141239272: or rcx, rax
    rcx = t36;

    // 0x141239275: sete al
    rax = t37;

    // 0x141239282: mov r9, rsi
    r9 = v4667;

    // 0x141239285: mov r11, rsi
    r11 = v4667;

    // 0x141239288: xor r9, rdx
    r9 = t38;

    // 0x14123928b: imul r9, rdx
    r9 = t39;

    // 0x14123928f: mov rcx, r9
    rcx = v4963;

    // 0x141239292: shr rcx, 0x3c
    rcx = t40;

    // 0x141239296: mov rbx, r9
    rbx = v4963;

    // 0x141239299: shr rbx, 0x20
    rbx = t41;

    // 0x14123929d: shr rbx, cl
    rbx = t42;

    // 0x1412392a0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3388;

    // 0x1412392a4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3502;

    // 0x1412392ac: and al, dil
    rax = t43;

    // 0x1412392af: xor rbx, r9
    rbx = t44;

    // 0x1412392b2: imul rbx, rdx
    rbx = t45;

    // 0x1412392b6: xor rbx, r10
    rbx = t46;

    // 0x1412392ca: setne sil
    rsi = t47;

    // 0x1412392d2: sete dl
    rdx = t48;

    // 0x1412392d5: mov rsi, rdx
    rsi = v5069;

    // 0x1412392e2: xor r11, rdx
    r11 = t49;

    // 0x1412392e5: imul r11, rdx
    r11 = t50;

    // 0x1412392e9: mov rcx, r11
    rcx = v5082;

    // 0x1412392ec: shr rcx, 0x3c
    rcx = t51;

    // 0x1412392f0: mov r8, r11
    r8 = v5082;

    // 0x1412392f3: shr r8, 0x20
    r8 = t52;

    // 0x1412392f7: shr r8, cl
    r8 = t53;

    // 0x1412392fa: movzx eax, al
    rax = t54;

    // 0x1412392fd: and esi, eax
    rsi = t55;

    // 0x1412392ff: mov rdi, rsi
    rdi = v5116;

    // 0x141239306: xor r8, r11
    r8 = t56;

    // 0x141239309: imul r8, rdx
    r8 = t57;

    // 0x14123930d: xor r8, r10
    r8 = t58;

    // 0x141239314: mov rdx, r8
    rdx = v5147;

    // 0x141239317: sub rdx, r14
    rdx = t59;

    // 0x14123931a: sub rdx, r15
    rdx = t60;

    // 0x141239327: mov rax, qword ptr [rbp - 0x48]
    rax = v3226;

    // 0x14123932b: mov rbx, rax
    rbx = v5185;

    // 0x14123932e: xor rbx, r10
    rbx = v5183;

    // 0x141239335: mov rcx, rbx
    rcx = v5196;

    // 0x14123933c: mov rsi, rbx
    rsi = v5196;

    // 0x141239350: add r11, rdx
    r11 = t61;

    // 0x141239364: mov rbx, rax
    rbx = v5185;

    // 0x141239367: xor rbx, rdx
    rbx = v5246;

    // 0x14123936e: mov rcx, rbx
    rcx = v5257;

    // 0x141239375: mov r10, rbx
    r10 = v5257;

    // 0x1412393a0: mov r9, rax
    r9 = v5185;

    // 0x1412393a3: xor rax, rdx
    rax = v5313;

    // 0x1412393aa: mov rcx, rax
    rcx = v5324;

    // 0x1412393b1: mov r10, rax
    r10 = v5324;

    // 0x1412393d2: imul r11, rdi
    r11 = t62;

    // 0x1412393d9: mov r12, qword ptr [rbp - 0x18]
    r12 = v2841;

    // 0x1412393e0: lea r10, [r15 + r11]
    r10 = t63;

    // 0x1412393e4: add r10, r14
    r10 = t64;

    // 0x1412393f1: sub rdi, r10
    rdi = t65;

    // 0x1412393fb: mov r13, rcx
    r13 = v5415;

    // 0x141239415: mov rdx, r9
    rdx = v5315;

    // 0x141239418: xor rdx, r8
    rdx = v5443;

    // 0x14123941f: mov rcx, rdx
    rcx = v5454;

    // 0x141239426: mov rax, rdx
    rax = v5454;

    // 0x14123944f: mov r12, rdx
    r12 = v5525;

    // 0x14123945c: mov rdx, r9
    rdx = v5315;

    // 0x14123945f: xor rdx, rax
    rdx = v5529;

    // 0x141239466: mov rcx, rdx
    rcx = v5540;

    // 0x14123946d: mov r8, rdx
    r8 = v5540;

    // 0x14123948d: sub r8, r11
    r8 = t66;

    // 0x141239490: sub r8, rdi
    r8 = v5612;

    // 0x14123949d: add rax, r8
    rax = t67;

    // 0x1412394a0: add r10, qword ptr [rbp - 0x78]
    r10 = t68;

    // 0x1412394a4: add r10, rdi
    r10 = v5638;

    // 0x1412394b1: add r9, r10
    r9 = t69;

    // 0x1412394b8: mov r10, r12
    r10 = v5571;

    // 0x1412394bf: add r9, rax
    r9 = v5656;

    // 0x1412394d3: mov r15, qword ptr [rbp - 0x80]
    r15 = v3537;

    // 0x1412394e7: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3118;

    // 0x1412394ee: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3185;

    // 0x1412394f5: sub rdx, rcx
    rdx = t70;

    // 0x1412394fd: add rdx, rcx
    rdx = v5723;

    // 0x141239500: mov r11, qword ptr [rbp - 0x50]
    r11 = v4551;

    // 0x141239504: or r11, qword ptr [rbp - 0x58]
    r11 = v4408;

    // 0x141239508: xor rax, qword ptr [rbp - 0x60]
    rax = t71;

    // 0x14123950c: sub rax, rdx
    rax = t72;

    // 0x14123950f: imul rax, r11
    rax = v5761;

    // 0x141239513: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3144;

    // 0x14123951a: mov rsi, rcx
    rsi = v5773;

    // 0x14123951d: sub rsi, rdx
    rsi = t73;

    // 0x141239520: sub rsi, rax
    rsi = t74;

    // 0x141239523: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3239;

    // 0x14123952a: sub rdi, rdx
    rdi = t75;

    // 0x14123952d: sub rdi, rax
    rdi = t76;

    // 0x141239530: add rax, rdx
    rax = t77;

    // 0x141239533: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5116;

    // 0x141239537: or rdx, qword ptr [rbp - 0x38]
    rdx = t78;

    // 0x14123953b: imul rsi, rdx
    rsi = t79;

    // 0x14123953f: sub rdi, rsi
    rdi = t80;

    // 0x141239542: add rax, rsi
    rax = t81;

    // 0x141239545: or r10, r13
    r10 = v5421;

    // 0x14123954c: add rax, rdi
    rax = v5840;

    // 0x14123955c: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3131;

    // 0x141239563: sub rsi, rbx
    rsi = t82;

    // 0x141239570: add rdi, rsi
    rdi = t83;

    // 0x141239580: mov r8, qword ptr [rbp - 0x68]
    r8 = v2818;

    // 0x141239584: sub r8, rbx
    r8 = t84;

    // 0x141239587: add r8, rsi
    r8 = t85;

    // 0x14123958a: imul rdi, rdx
    rdi = t86;

    // 0x14123958e: lea rsi, [rdi + rbx]
    rsi = t87;

    // 0x141239592: sub r8, rdi
    r8 = t88;

    // 0x14123959f: add rdi, r8
    rdi = t89;

    // 0x1412395a6: add rdi, rsi
    rdi = v5927;

    // 0x1412395a9: mov r12, qword ptr [rbp - 0x98]
    r12 = v4527;

    // 0x1412395ca: imul r8, rcx
    r8 = t90;

    // 0x1412395dc: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2820;

    // 0x1412395f1: setne al
    rax = t91;

    // 0x1412395f4: or al, r14b
    rax = t91;

    // 0x1412395f7: and al, bl
    rax = t92;

    // 0x1412395fc: or rax, rdx
    rax = v5821;

    // 0x1412395ff: imul rax, rcx
    rax = t93;

    // 0x14123960d: imul rdi, rax
    rdi = t94;

    // 0x141239611: add rdi, r8
    rdi = t95;

    // 0x141239614: imul rax, rsi
    rax = t96;

    // 0x141239622: imul rsi, rcx
    rsi = t97;

    // 0x141239626: mov r13, rcx
    r13 = v5773;

    // 0x141239629: add rax, rsi
    rax = t98;

    // 0x141239630: add rax, rdi
    rax = v6066;

    // 0x141239648: mov rax, qword ptr [rbp - 0x108]
    rax = v3170;

    // 0x14123964f: sub rax, rsi
    rax = t99;

    // 0x14123965c: add r14, rax
    r14 = t100;

    // 0x14123965f: mov rbx, qword ptr [rbp - 0x118]
    rbx = v2961;

    // 0x141239666: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4169;

    // 0x14123967b: mov rax, qword ptr [rbp - 0x120]
    rax = v2901;

    // 0x141239682: add rax, rbx
    rax = v6163;

    // 0x141239695: imul rax, r11
    rax = v6183;

    // 0x141239699: or r11, rdx
    r11 = t101;

    // 0x14123969c: or r11, rcx
    r11 = v6195;

    // 0x14123969f: imul r11, r14
    r11 = t102;

    // 0x1412396b0: add rdi, qword ptr [rbp - 0x68]
    rdi = t103;

    // 0x1412396b4: sub rdi, rsi
    rdi = t104;

    // 0x1412396b7: sub rdi, r11
    rdi = t105;

    // 0x1412396c4: add r8, rdi
    r8 = t106;

    // 0x1412396c7: add r11, rsi
    r11 = t107;

    // 0x1412396d4: add rsi, r11
    rsi = t108;

    // 0x1412396db: add rsi, r8
    rsi = v6266;

    // 0x1412396f0: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3702;

    // 0x1412396fb: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3485;

    // 0x141239702: sub rdi, rcx
    rdi = v6299;

    // 0x141239705: imul rdi, qword ptr [rbp - 0x38]
    rdi = v6307;

    // 0x14123970a: sub rsi, rcx
    rsi = v6301;

    // 0x14123971b: lea r11, [rdi + rcx]
    r11 = v6315;

    // 0x141239725: mov r9, qword ptr [rbp - 0x10]
    r9 = v5116;

    // 0x141239729: imul rsi, r9
    rsi = t109;

    // 0x14123972d: add r11, rsi
    r11 = t110;

    // 0x141239730: sub r8, rsi
    r8 = t111;

    // 0x141239737: add r8, r11
    r8 = v6357;

    // 0x141239742: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4928;

    // 0x141239749: or rcx, qword ptr [rbp - 0x110]
    rcx = v6396;

    // 0x141239750: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5056;

    // 0x141239754: or rsi, rcx
    rsi = t112;

    // 0x141239757: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4841;

    // 0x14123975e: or rcx, rsi
    rcx = t113;

    // 0x141239761: or rcx, r10
    rcx = v6416;

    // 0x14123976e: imul rdi, rcx
    rdi = t114;

    // 0x14123977c: add rsi, rdi
    rsi = t115;

    // 0x14123977f: imul rsi, qword ptr [rbp - 0x60]
    rsi = t116;

    // 0x141239784: mov r14, qword ptr [rbp - 0x128]
    r14 = v2940;

    // 0x14123978b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3211;

    // 0x14123978f: add rcx, r14
    rcx = t117;

    // 0x141239792: sub rcx, rax
    rcx = t118;

    // 0x141239795: sub rcx, rbx
    rcx = v6462;

    // 0x141239798: imul rcx, rdx
    rcx = t119;

    // 0x1412397a6: imul rdi, r13
    rdi = t120;

    // 0x1412397b4: mov r11, qword ptr [rbp - 0x48]
    r11 = v3226;

    // 0x1412397b8: mov r13, r11
    r13 = v6490;

    // 0x1412397be: lea rdx, [r11 + rdi]
    rdx = v6484;

    // 0x1412397c2: and rdx, r8
    rdx = t121;

    // 0x1412397c9: shr rdi, 0x24
    rdi = t122;

    // 0x1412397d0: adc edi, r11d
    rdi = t123;

    // 0x1412397db: add rdx, r14
    rdx = t124;

    // 0x1412397de: shl rdi, 0x24
    rdi = t125;

    // 0x1412397e2: add rdx, rdi
    rdx = t126;

    // 0x1412397e5: sub rdx, rax
    rdx = t127;

    // 0x1412397e8: mov rsi, rbx
    rsi = v6150;

    // 0x1412397eb: sub rdx, rbx
    rdx = v6575;

    // 0x1412397ee: sub rdx, rcx
    rdx = t128;

    // 0x1412397f5: add rsi, qword ptr [rbp - 0x138]
    rsi = v2919;

    // 0x1412397fc: add rsi, rax
    rsi = t129;

    // 0x1412397ff: add rsi, rcx
    rsi = t130;

    // 0x14123980c: add rax, rsi
    rax = t131;

    // 0x14123980f: add rax, rdx
    rax = v6631;

    // 0x14123982e: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3092;

    // 0x141239832: mov rdx, rdi
    rdx = v6675;

    // 0x14123984c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4169;

    // 0x141239854: add rsi, rax
    rsi = v6667;

    // 0x141239871: mov r10, r9
    r10 = v6351;

    // 0x141239874: imul rax, r9
    rax = t132;

    // 0x141239878: add rdx, rax
    rdx = t133;

    // 0x141239890: mov rdx, rdi
    rdx = v6675;

    // 0x141239893: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3157;

    // 0x1412398aa: add rsi, qword ptr [rbp - 0x20]
    rsi = t134;

    // 0x1412398be: imul rsi, r9
    rsi = t135;

    // 0x1412398c2: add rdx, rsi
    rdx = t136;

    // 0x1412398cd: mov rdx, rdi
    rdx = v6675;

    // 0x14123990e: add rdx, rsi
    rdx = v6895;

    // 0x141239911: imul rdx, qword ptr [rbp - 0x58]
    rdx = v6897;

    // 0x14123992b: sub rsi, rdi
    rsi = v6909;

    // 0x14123993b: imul r8, qword ptr [rbp - 0x38]
    r8 = v6941;

    // 0x141239950: imul r9, r10
    r9 = t137;

    // 0x141239954: sub rsi, r9
    rsi = t138;

    // 0x141239961: add r10, rsi
    r10 = t139;

    // 0x14123996c: sub rsi, r10
    rsi = v6975;

    // 0x141239979: add r11, rsi
    r11 = t140;

    // 0x141239981: add rax, rbx
    rax = v6775;

    // 0x141239987: add rax, rdi
    rax = v7027;

    // 0x14123998d: add rax, r9
    rax = t141;

    // 0x141239990: add rax, r10
    rax = v7051;

    // 0x141239993: add rax, r11
    rax = v7059;

    // 0x1412399a0: add rdx, rax
    rdx = t142;

    // 0x1412399a3: add rdx, qword ptr [rbp - 0x88]
    rdx = t143;

    // 0x1412399b1: pop rbp
    rbp = v2057;

    // 0x14039c8b9: mov rsp, r12
    rsp = v5996;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5859;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5951;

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
    rsi = v6098;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6278;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6377;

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
    rbx = v6446;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6639;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039c8c9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t144;
    *(uint8_t*)0x7fff001fee4e = t145;
    *(uint8_t*)0x7fff001fee4d = t146;
    *(uint8_t*)0x7fff001fee4c = t147;
    *(uint8_t*)0x7fff001fee4b = t148;
    *(uint8_t*)0x7fff001fee4a = t149;
    *(uint8_t*)0x7fff001fee49 = t150;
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
    *(uint8_t*)0x7fff001fee77 = t151;
    *(uint8_t*)0x7fff001fee76 = t152;
    *(uint8_t*)0x7fff001fee75 = t153;
    *(uint8_t*)0x7fff001fee74 = t154;
    *(uint8_t*)0x7fff001fee73 = t155;
    *(uint8_t*)0x7fff001fee72 = t156;
    *(uint8_t*)0x7fff001fee71 = t157;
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
    *(uint8_t*)0x7fff001fee97 = t158;
    *(uint8_t*)0x7fff001fee96 = t159;
    *(uint8_t*)0x7fff001fee95 = t160;
    *(uint8_t*)0x7fff001fee94 = t161;
    *(uint8_t*)0x7fff001fee93 = t162;
    *(uint8_t*)0x7fff001fee92 = t163;
    *(uint8_t*)0x7fff001fee91 = t164;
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
    *(uint8_t*)0x7fff001feecf = t165;
    *(uint8_t*)0x7fff001feece = t166;
    *(uint8_t*)0x7fff001feecd = t167;
    *(uint8_t*)0x7fff001feecc = t168;
    *(uint8_t*)0x7fff001feecb = t169;
    *(uint8_t*)0x7fff001feeca = t170;
    *(uint8_t*)0x7fff001feec9 = t171;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t172;
    *(uint8_t*)0x7fff001fee26 = t173;
    *(uint8_t*)0x7fff001fee25 = t174;
    *(uint8_t*)0x7fff001fee24 = t175;
    *(uint8_t*)0x7fff001fee23 = t176;
    *(uint8_t*)0x7fff001fee22 = t177;
    *(uint8_t*)0x7fff001fee21 = t178;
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
    *(uint8_t*)0x7fff001fef2f = t179;
    *(uint8_t*)0x7fff001fef2e = t180;
    *(uint8_t*)0x7fff001fef2d = t181;
    *(uint8_t*)0x7fff001fef2c = t182;
    *(uint8_t*)0x7fff001fef2b = t183;
    *(uint8_t*)0x7fff001fef2a = t184;
    *(uint8_t*)0x7fff001fef29 = t185;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t186;
    *(uint8_t*)0x7fff001fef3e = t187;
    *(uint8_t*)0x7fff001fef3d = t188;
    *(uint8_t*)0x7fff001fef3c = t189;
    *(uint8_t*)0x7fff001fef3b = t190;
    *(uint8_t*)0x7fff001fef3a = t191;
    *(uint8_t*)0x7fff001fef39 = t192;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t193;
    *(uint8_t*)0x7fff001fef46 = t194;
    *(uint8_t*)0x7fff001fef45 = t195;
    *(uint8_t*)0x7fff001fef44 = t196;
    *(uint8_t*)0x7fff001fef43 = t197;
    *(uint8_t*)0x7fff001fef42 = t198;
    *(uint8_t*)0x7fff001fef41 = t199;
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
    *(uint8_t*)0x7fff001fef67 = t200;
    *(uint8_t*)0x7fff001fef66 = t201;
    *(uint8_t*)0x7fff001fef65 = t202;
    *(uint8_t*)0x7fff001fef64 = t203;
    *(uint8_t*)0x7fff001fef63 = t204;
    *(uint8_t*)0x7fff001fef62 = t205;
    *(uint8_t*)0x7fff001fef61 = t206;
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
    *(uint8_t*)0x7fff001fef97 = t207;
    *(uint8_t*)0x7fff001fef96 = t208;
    *(uint8_t*)0x7fff001fef95 = t209;
    *(uint8_t*)0x7fff001fef94 = t210;
    *(uint8_t*)0x7fff001fef93 = t211;
    *(uint8_t*)0x7fff001fef92 = t212;
    *(uint8_t*)0x7fff001fef91 = t213;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t214;
    *(uint8_t*)0x7fff001fef9e = t215;
    *(uint8_t*)0x7fff001fef9d = t216;
    *(uint8_t*)0x7fff001fef9c = t217;
    *(uint8_t*)0x7fff001fef9b = t218;
    *(uint8_t*)0x7fff001fef9a = t219;
    *(uint8_t*)0x7fff001fef99 = t220;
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
    *(uint8_t*)0x7fff001fefb7 = t221;
    *(uint8_t*)0x7fff001fefb6 = t222;
    *(uint8_t*)0x7fff001fefb5 = t223;
    *(uint8_t*)0x7fff001fefb4 = t224;
    *(uint8_t*)0x7fff001fefb3 = t225;
    *(uint8_t*)0x7fff001fefb2 = t226;
    *(uint8_t*)0x7fff001fefb1 = t227;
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

    // 0x140435c6c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14010a0bc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14010a0ca: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14010a0dc: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14010a0f1: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x141238b69: push rbp
    *(uint8_t*)0x7fff001fee37 = t200;
    *(uint8_t*)0x7fff001fee36 = t201;
    *(uint8_t*)0x7fff001fee35 = t202;
    *(uint8_t*)0x7fff001fee34 = t203;
    *(uint8_t*)0x7fff001fee33 = t204;
    *(uint8_t*)0x7fff001fee32 = t205;
    *(uint8_t*)0x7fff001fee31 = t206;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141238b94: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe3675d7c17c55ea8;

    // 0x141238ba8: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t228;
    *(uint8_t*)0x7fff001fedce = t229;
    *(uint8_t*)0x7fff001fedcd = t230;
    *(uint8_t*)0x7fff001fedcc = t231;
    *(uint8_t*)0x7fff001fedcb = t232;
    *(uint8_t*)0x7fff001fedca = t233;
    *(uint8_t*)0x7fff001fedc9 = t234;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x141238bdd: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x25;
    *(uint8_t*)0x7fff001fed16 = 0xa;
    *(uint8_t*)0x7fff001fed15 = 0xdb;
    *(uint8_t*)0x7fff001fed14 = 0x32;
    *(uint8_t*)0x7fff001fed13 = 0x3c;
    *(uint8_t*)0x7fff001fed12 = 0x2b;
    *(uint8_t*)0x7fff001fed11 = 0x52;
    *(uint64_t*)0x7fff001fed10 = v2901;

    // 0x141238be7: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t235;
    *(uint8_t*)0x7fff001fecfe = t236;
    *(uint8_t*)0x7fff001fecfd = t237;
    *(uint8_t*)0x7fff001fecfc = t238;
    *(uint8_t*)0x7fff001fecfb = t239;
    *(uint8_t*)0x7fff001fecfa = t240;
    *(uint8_t*)0x7fff001fecf9 = t241;
    *(uint64_t*)0x7fff001fecf8 = v2919;

    // 0x141238bfb: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t242;
    *(uint8_t*)0x7fff001fed0e = t243;
    *(uint8_t*)0x7fff001fed0d = t244;
    *(uint8_t*)0x7fff001fed0c = t245;
    *(uint8_t*)0x7fff001fed0b = t246;
    *(uint8_t*)0x7fff001fed0a = t247;
    *(uint8_t*)0x7fff001fed09 = t248;
    *(uint64_t*)0x7fff001fed08 = v2940;

    // 0x141238c0c: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t249;
    *(uint8_t*)0x7fff001fed1e = t250;
    *(uint8_t*)0x7fff001fed1d = t251;
    *(uint8_t*)0x7fff001fed1c = t252;
    *(uint8_t*)0x7fff001fed1b = t253;
    *(uint8_t*)0x7fff001fed1a = t254;
    *(uint8_t*)0x7fff001fed19 = t255;
    *(uint64_t*)0x7fff001fed18 = v2961;

    // 0x141238c3e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x51eeffd6473d14e3;

    // 0x141238c41: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141238c52: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x51eeffd6473d14e4;

    // 0x141238c6d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v3053;

    // 0x141238c8a: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x2c;
    *(uint8_t*)0x7fff001fedbe = 0x2b;
    *(uint8_t*)0x7fff001fedbd = 0x77;
    *(uint8_t*)0x7fff001fedbc = 0xce;
    *(uint8_t*)0x7fff001fedbb = 0x27;
    *(uint8_t*)0x7fff001fedba = 0x84;
    *(uint8_t*)0x7fff001fedb9 = 0x6;
    *(uint64_t*)0x7fff001fedb8 = v3092;

    // 0x141238c91: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2820;

    // 0x141238c9c: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t256;
    *(uint8_t*)0x7fff001fed66 = t257;
    *(uint8_t*)0x7fff001fed65 = t258;
    *(uint8_t*)0x7fff001fed64 = t259;
    *(uint8_t*)0x7fff001fed63 = t260;
    *(uint8_t*)0x7fff001fed62 = t261;
    *(uint8_t*)0x7fff001fed61 = t262;
    *(uint64_t*)0x7fff001fed60 = v3118;

    // 0x141238ca7: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t263;
    *(uint8_t*)0x7fff001fed4e = t264;
    *(uint8_t*)0x7fff001fed4d = t265;
    *(uint8_t*)0x7fff001fed4c = t266;
    *(uint8_t*)0x7fff001fed4b = t267;
    *(uint8_t*)0x7fff001fed4a = t268;
    *(uint8_t*)0x7fff001fed49 = t269;
    *(uint64_t*)0x7fff001fed48 = v3131;

    // 0x141238cb5: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t270;
    *(uint8_t*)0x7fff001fed56 = t271;
    *(uint8_t*)0x7fff001fed55 = t272;
    *(uint8_t*)0x7fff001fed54 = t273;
    *(uint8_t*)0x7fff001fed53 = t274;
    *(uint8_t*)0x7fff001fed52 = t275;
    *(uint8_t*)0x7fff001fed51 = t276;
    *(uint64_t*)0x7fff001fed50 = v3144;

    // 0x141238cc3: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3157;

    // 0x141238cce: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t277;
    *(uint8_t*)0x7fff001fed2e = t278;
    *(uint8_t*)0x7fff001fed2d = t279;
    *(uint8_t*)0x7fff001fed2c = t280;
    *(uint8_t*)0x7fff001fed2b = t281;
    *(uint8_t*)0x7fff001fed2a = t282;
    *(uint8_t*)0x7fff001fed29 = t283;
    *(uint64_t*)0x7fff001fed28 = v3170;

    // 0x141238ce3: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t284;
    *(uint8_t*)0x7fff001fed6e = t285;
    *(uint8_t*)0x7fff001fed6d = t286;
    *(uint8_t*)0x7fff001fed6c = t287;
    *(uint8_t*)0x7fff001fed6b = t288;
    *(uint8_t*)0x7fff001fed6a = t289;
    *(uint8_t*)0x7fff001fed69 = t290;
    *(uint64_t*)0x7fff001fed68 = v3185;

    // 0x141238cf1: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t291;
    *(uint8_t*)0x7fff001fedd6 = t292;
    *(uint8_t*)0x7fff001fedd5 = t293;
    *(uint8_t*)0x7fff001fedd4 = t294;
    *(uint8_t*)0x7fff001fedd3 = t295;
    *(uint8_t*)0x7fff001fedd2 = t296;
    *(uint8_t*)0x7fff001fedd1 = t297;
    *(uint64_t*)0x7fff001fedd0 = v3198;

    // 0x141238cfc: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t298;
    *(uint8_t*)0x7fff001fedf6 = t299;
    *(uint8_t*)0x7fff001fedf5 = t300;
    *(uint8_t*)0x7fff001fedf4 = t301;
    *(uint8_t*)0x7fff001fedf3 = t302;
    *(uint8_t*)0x7fff001fedf2 = t303;
    *(uint8_t*)0x7fff001fedf1 = t304;
    *(uint64_t*)0x7fff001fedf0 = v3211;

    // 0x141238d0b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3226;

    // 0x141238d13: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3239;

    // 0x141238d2d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4bb45e4995689ad;

    // 0x141238d34: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3281;

    // 0x141238d48: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4bb45e4995689ae;

    // 0x141238d86: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3311;

    // 0x141238d8d: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3388;

    // 0x141238df0: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3502;

    // 0x141238df4: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2841;

    // 0x141238e51: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141238e59: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141238e71: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x42;
    *(uint8_t*)0x7fff001fed36 = 0x87;
    *(uint8_t*)0x7fff001fed35 = 0x21;
    *(uint8_t*)0x7fff001fed34 = 0x64;
    *(uint8_t*)0x7fff001fed33 = 0xab;
    *(uint8_t*)0x7fff001fed32 = 0x55;
    *(uint8_t*)0x7fff001fed31 = 0x8f;
    *(uint64_t*)0x7fff001fed30 = v3702;

    // 0x141238f9d: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0xcc;
    *(uint8_t*)0x7fff001fed46 = 0x79;
    *(uint8_t*)0x7fff001fed45 = 0xa3;
    *(uint8_t*)0x7fff001fed44 = 0x85;
    *(uint8_t*)0x7fff001fed43 = 0xe;
    *(uint8_t*)0x7fff001fed42 = 0x6c;
    *(uint8_t*)0x7fff001fed41 = 0x4e;
    *(uint64_t*)0x7fff001fed40 = v4055;

    // 0x141238ff0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x69d38440db262627;

    // 0x141239000: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4169;

    // 0x141239097: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x3a;
    *(uint8_t*)0x7fff001fed8e = 0xf9;
    *(uint8_t*)0x7fff001fed8d = 0x1b;
    *(uint8_t*)0x7fff001fed8c = 0xcf;
    *(uint8_t*)0x7fff001fed8b = 0x28;
    *(uint8_t*)0x7fff001fed8a = 0x8;
    *(uint8_t*)0x7fff001fed89 = 0x7c;
    *(uint64_t*)0x7fff001fed88 = v4342;

    // 0x1412390b5: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0xd;
    *(uint8_t*)0x7fff001fed96 = 0x7f;
    *(uint8_t*)0x7fff001fed95 = 0x2e;
    *(uint8_t*)0x7fff001fed94 = 0x18;
    *(uint8_t*)0x7fff001fed93 = 0x53;
    *(uint8_t*)0x7fff001fed92 = 0xa0;
    *(uint8_t*)0x7fff001fed91 = 0x48;
    *(uint64_t*)0x7fff001fed90 = v4382;

    // 0x1412390c9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4408;

    // 0x1412390f1: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3485;

    // 0x14123912a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x51;
    *(uint8_t*)0x7fff001fed9e = 0xd;
    *(uint8_t*)0x7fff001fed9d = 0x87;
    *(uint8_t*)0x7fff001fed9c = 0x14;
    *(uint8_t*)0x7fff001fed9b = 0x6d;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0x5a;
    *(uint64_t*)0x7fff001fed98 = v4527;

    // 0x141239143: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4551;

    // 0x1412391f2: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x92;
    *(uint8_t*)0x7fff001fedb6 = 0x38;
    *(uint8_t*)0x7fff001fedb5 = 0xda;
    *(uint8_t*)0x7fff001fedb4 = 0xf3;
    *(uint8_t*)0x7fff001fedb3 = 0x75;
    *(uint8_t*)0x7fff001fedb2 = 0x77;
    *(uint8_t*)0x7fff001fedb1 = 0x14;
    *(uint64_t*)0x7fff001fedb0 = v3537;

    // 0x141239206: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4801;

    // 0x141239223: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4841;

    // 0x14123926b: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4928;

    // 0x1412392a8: mov qword ptr [rsi + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x42;
    *(uint8_t*)0x7fff001ff00e = 0x87;
    *(uint8_t*)0x7fff001ff00d = 0x21;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0xab;
    *(uint8_t*)0x7fff001ff00a = 0x55;
    *(uint8_t*)0x7fff001ff009 = 0x8f;
    *(uint64_t*)0x7fff001ff008 = v3811;

    // 0x1412392c7: cmp rbx, rcx
    *(bytes<0>*)<sym> = t305;

    // 0x1412392ce: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5056;

    // 0x1412392fa: movzx eax, al
    *(bytes<0>*)<sym> = t306;
    *(bytes<0>*)<sym> = t307;

    // 0x1412392fd: and esi, eax
    *(bytes<0>*)<sym> = t308;

    // 0x141239302: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t309;
    *(uint8_t*)0x7fff001fee26 = t310;
    *(uint8_t*)0x7fff001fee25 = t311;
    *(uint8_t*)0x7fff001fee24 = t312;
    *(uint8_t*)0x7fff001fee23 = t313;
    *(uint8_t*)0x7fff001fee22 = t314;
    *(uint8_t*)0x7fff001fee21 = t315;
    *(uint64_t*)0x7fff001fee20 = v5116;

    // 0x141239310: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t316;
    *(uint8_t*)0x7fff001fee16 = t317;
    *(uint8_t*)0x7fff001fee15 = t318;
    *(uint8_t*)0x7fff001fee14 = t319;
    *(uint8_t*)0x7fff001fee13 = t320;
    *(uint8_t*)0x7fff001fee12 = t321;
    *(uint8_t*)0x7fff001fee11 = t322;
    *(uint64_t*)0x7fff001fee10 = v5147;

    // 0x1412393fe: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5415;

    // 0x141239449: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x6cc9ba82a141305d;

    // 0x1412394bb: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5571;

    // 0x1412394c2: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t323;
    *(uint8_t*)0x7fff001fedae = t324;
    *(uint8_t*)0x7fff001fedad = t325;
    *(uint8_t*)0x7fff001fedac = t326;
    *(uint8_t*)0x7fff001fedab = t327;
    *(uint8_t*)0x7fff001fedaa = t328;
    *(uint8_t*)0x7fff001feda9 = t329;
    *(uint64_t*)0x7fff001feda8 = v5681;

    // 0x1412395e3: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t323;
    *(uint8_t*)0x7fff001fee46 = t324;
    *(uint8_t*)0x7fff001fee45 = t325;
    *(uint8_t*)0x7fff001fee44 = t326;
    *(uint8_t*)0x7fff001fee43 = t327;
    *(uint8_t*)0x7fff001fee42 = t328;
    *(uint8_t*)0x7fff001fee41 = t329;
    *(uint64_t*)0x7fff001fee40 = v5681;

    // 0x1412395e7: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t330;
    *(uint8_t*)0x7fff001fee4e = t331;
    *(uint8_t*)0x7fff001fee4d = t332;
    *(uint8_t*)0x7fff001fee4c = t333;
    *(uint8_t*)0x7fff001fee4b = t334;
    *(uint8_t*)0x7fff001fee4a = t335;
    *(uint8_t*)0x7fff001fee49 = t336;
    *(uint64_t*)0x7fff001fee48 = v5859;

    // 0x1412395ec: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t337;
    *(uint8_t*)0x7fff001fee76 = t338;
    *(uint8_t*)0x7fff001fee75 = t339;
    *(uint8_t*)0x7fff001fee74 = t340;
    *(uint8_t*)0x7fff001fee73 = t341;
    *(uint8_t*)0x7fff001fee72 = t342;
    *(uint8_t*)0x7fff001fee71 = t343;
    *(uint64_t*)0x7fff001fee70 = v5951;

    // 0x141239633: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t344;
    *(uint8_t*)0x7fff001feece = t345;
    *(uint8_t*)0x7fff001feecd = t346;
    *(uint8_t*)0x7fff001feecc = t347;
    *(uint8_t*)0x7fff001feecb = t348;
    *(uint8_t*)0x7fff001feeca = t349;
    *(uint8_t*)0x7fff001feec9 = t350;
    *(uint64_t*)0x7fff001feec8 = v6098;

    // 0x1412396de: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t351;
    *(uint8_t*)0x7fff001fef2e = t352;
    *(uint8_t*)0x7fff001fef2d = t353;
    *(uint8_t*)0x7fff001fef2c = t354;
    *(uint8_t*)0x7fff001fef2b = t355;
    *(uint8_t*)0x7fff001fef2a = t356;
    *(uint8_t*)0x7fff001fef29 = t357;
    *(uint64_t*)0x7fff001fef28 = v6278;

    // 0x14123973a: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t358;
    *(uint8_t*)0x7fff001fef36 = t359;
    *(uint8_t*)0x7fff001fef35 = t360;
    *(uint8_t*)0x7fff001fef34 = t361;
    *(uint8_t*)0x7fff001fef33 = t362;
    *(uint8_t*)0x7fff001fef32 = t363;
    *(uint8_t*)0x7fff001fef31 = t364;
    *(uint64_t*)0x7fff001fef30 = v6377;

    // 0x1412397cd: cmp rdx, r13
    *(bytes<0>*)<sym> = v6503;

    // 0x1412397d0: adc edi, r11d
    *(bytes<0>*)<sym> = t365;

    // 0x1412397d3: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t366;
    *(uint8_t*)0x7fff001fef96 = t367;
    *(uint8_t*)0x7fff001fef95 = t368;
    *(uint8_t*)0x7fff001fef94 = t369;
    *(uint8_t*)0x7fff001fef93 = t370;
    *(uint8_t*)0x7fff001fef92 = t371;
    *(uint8_t*)0x7fff001fef91 = t372;
    *(uint64_t*)0x7fff001fef90 = v6446;

    // 0x141239812: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t373;
    *(uint8_t*)0x7fff001fefb6 = t374;
    *(uint8_t*)0x7fff001fefb5 = t375;
    *(uint8_t*)0x7fff001fefb4 = t376;
    *(uint8_t*)0x7fff001fefb3 = t377;
    *(uint8_t*)0x7fff001fefb2 = t378;
    *(uint8_t*)0x7fff001fefb1 = t379;
    *(uint64_t*)0x7fff001fefb0 = v6639;

    // 0x14123987b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t380;
    *(uint8_t*)0x7fff001fefde = t381;
    *(uint8_t*)0x7fff001fefdd = t382;
    *(uint8_t*)0x7fff001fefdc = t383;
    *(uint8_t*)0x7fff001fefdb = t384;
    *(uint8_t*)0x7fff001fefda = t385;
    *(uint8_t*)0x7fff001fefd9 = t386;
    *(uint64_t*)0x7fff001fefd8 = v6745;

    // 0x1412398c5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t387;
    *(uint8_t*)0x7fff001fefe6 = t388;
    *(uint8_t*)0x7fff001fefe5 = t389;
    *(uint8_t*)0x7fff001fefe4 = t390;
    *(uint8_t*)0x7fff001fefe3 = t391;
    *(uint8_t*)0x7fff001fefe2 = t392;
    *(uint8_t*)0x7fff001fefe1 = t393;
    *(uint64_t*)0x7fff001fefe0 = v6833;

    // 0x1412398e0: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x45;
    *(uint8_t*)0x7fff001fefe9 = 0x4a;
    *(uint64_t*)0x7fff001fefe8 = v6864;

    // 0x14039c8bc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xc8;
    *(uint64_t*)0x7fff001fee38 = 0x14039c8c1;

    // 0x14039c8c9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xc8;
    *(uint64_t*)0x7fff001feff8 = 0x14039c8cd;

    // 0x42872164ab558ff5: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t394;
    *(uint8_t*)0x42872164ab558ff5 = t394;

    // 0x42872164ab558ff7: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t395;
    *(uint8_t*)0x42872164ab558ff5 = t395;

    // 0x42872164ab558ff9: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t396;
    *(uint8_t*)0x42872164ab558ff5 = t396;

    // 0x42872164ab558ffb: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t397;
    *(uint8_t*)0x42872164ab558ff5 = t397;

    // 0x42872164ab558ffd: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t398;
    *(uint8_t*)0x42872164ab558ff5 = t398;

    // 0x42872164ab558fff: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t399;
    *(uint8_t*)0x42872164ab558ff5 = t399;

    // 0x42872164ab559001: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t400;
    *(uint8_t*)0x42872164ab558ff5 = t400;

    // 0x42872164ab559003: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t401;
    *(uint8_t*)0x42872164ab558ff5 = t401;

    // 0x42872164ab559005: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t402;
    *(uint8_t*)0x42872164ab558ff5 = t402;

    // 0x42872164ab559007: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t403;
    *(uint8_t*)0x42872164ab558ff5 = t403;

    // 0x42872164ab559009: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t404;
    *(uint8_t*)0x42872164ab558ff5 = t404;

    // 0x42872164ab55900b: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t405;
    *(uint8_t*)0x42872164ab558ff5 = t405;

    // 0x42872164ab55900d: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t406;
    *(uint8_t*)0x42872164ab558ff5 = t406;

    // 0x42872164ab55900f: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t407;
    *(uint8_t*)0x42872164ab558ff5 = t407;

    // 0x42872164ab559011: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t408;
    *(uint8_t*)0x42872164ab558ff5 = t408;

    // 0x42872164ab559013: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t409;
    *(uint8_t*)0x42872164ab558ff5 = t409;

    // 0x42872164ab559015: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t410;
    *(uint8_t*)0x42872164ab558ff5 = t410;

    // 0x42872164ab559017: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t411;
    *(uint8_t*)0x42872164ab558ff5 = t411;

    // 0x42872164ab559019: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t412;
    *(uint8_t*)0x42872164ab558ff5 = t412;

    // 0x42872164ab55901b: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t413;
    *(uint8_t*)0x42872164ab558ff5 = t413;

    // 0x42872164ab55901d: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t414;
    *(uint8_t*)0x42872164ab558ff5 = t414;

    // 0x42872164ab55901f: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t415;
    *(uint8_t*)0x42872164ab558ff5 = t415;

    // 0x42872164ab559021: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t416;
    *(uint8_t*)0x42872164ab558ff5 = t416;

    // 0x42872164ab559023: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t417;
    *(uint8_t*)0x42872164ab558ff5 = t417;

    // 0x42872164ab559025: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t418;
    *(uint8_t*)0x42872164ab558ff5 = t418;

    // 0x42872164ab559027: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t419;
    *(uint8_t*)0x42872164ab558ff5 = t419;

    // 0x42872164ab559029: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t420;
    *(uint8_t*)0x42872164ab558ff5 = t420;

    // 0x42872164ab55902b: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t421;
    *(uint8_t*)0x42872164ab558ff5 = t421;

    // 0x42872164ab55902d: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t422;
    *(uint8_t*)0x42872164ab558ff5 = t422;

    // 0x42872164ab55902f: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t423;
    *(uint8_t*)0x42872164ab558ff5 = t423;

    // 0x42872164ab559031: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t424;
    *(uint8_t*)0x42872164ab558ff5 = t424;

    // 0x42872164ab559033: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t425;
    *(uint8_t*)0x42872164ab558ff5 = t425;

    // 0x42872164ab559035: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t426;
    *(uint8_t*)0x42872164ab558ff5 = t426;

    // 0x42872164ab559037: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t427;
    *(uint8_t*)0x42872164ab558ff5 = t427;

    // 0x42872164ab559039: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t428;
    *(uint8_t*)0x42872164ab558ff5 = t428;

    // 0x42872164ab55903b: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t429;
    *(uint8_t*)0x42872164ab558ff5 = t429;

    // 0x42872164ab55903d: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t430;
    *(uint8_t*)0x42872164ab558ff5 = t430;

    // 0x42872164ab55903f: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t431;
    *(uint8_t*)0x42872164ab558ff5 = t431;

    // 0x42872164ab559041: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t432;
    *(uint8_t*)0x42872164ab558ff5 = t432;

    // 0x42872164ab559043: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t433;
    *(uint8_t*)0x42872164ab558ff5 = t433;

    // 0x42872164ab559045: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t434;
    *(uint8_t*)0x42872164ab558ff5 = t434;

    // 0x42872164ab559047: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t435;
    *(uint8_t*)0x42872164ab558ff5 = t435;

    // 0x42872164ab559049: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t436;
    *(uint8_t*)0x42872164ab558ff5 = t436;
```
