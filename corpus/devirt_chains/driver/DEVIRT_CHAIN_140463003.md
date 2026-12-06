# Devirtualized pseudocode — chain driver_140463003

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140463003` |
| seed | `0x68764844b1e7a3f6` |
| insns_emulated | `3513` |
| expected_insns | `831` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf80689b3eafe195` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 782 |
| raw mem_writes | 6384 |
| stmts after lifting | 2010 |
| constant-only writes before fold | 1185 |
| constant-only writes after fold  | 1185 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 570 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0xaf80689b3eafcd1d
   rcx = 0xffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xaf80689b3eafe197
```

## CSE common sub-expressions

```
    t1 = (v4408 ^ v4406)
    t2 = (v4410 * v4406)
    t3 = (v4421 >> 0x3c)
    t4 = (v4430 >> 0x20)
    t5 = (v4432 >> (zext<64>(extract<7:0>(v4423)) & 0x3f))
    t6 = (v4439 ^ v4417)
    t7 = (v4457 * v4406)
    t8 = (v4470 ^ v4468)
    t9 = (v4472 * v4468)
   t10 = (v4483 >> 0x3c)
   t11 = (v4492 >> 0x20)
   t12 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t13 = (v4501 ^ v4479)
   t14 = (v4508 * v4468)
   t15 = (v4515 ^ v4464)
   t16 = (v4528 ^ v4526)
   t17 = (v4530 * v4526)
   t18 = (v4541 >> 0x3c)
   t19 = (v4550 >> 0x20)
   t20 = (v4552 >> (zext<64>(extract<7:0>(v4543)) & 0x3f))
   t21 = (v4566 ^ v4519)
   t22 = (v4559 ^ v4537)
   t23 = (v4588 * v4526)
   t24 = (v4595 ^ v4464)
   t25 = (v4608 ^ v4606)
   t26 = (v4621 * v4606)
   t27 = (v4632 >> 0x3c)
   t28 = (v4641 >> 0x20)
   t29 = (v4643 >> (zext<64>(extract<7:0>(v4634)) & 0x3f))
   t30 = (v4657 ^ v4599)
   t31 = (v4650 ^ v4628)
   t32 = (v4677 * v4606)
   t33 = (v4684 ^ v4464)
   t34 = (v4695 ^ v4688)
   t35 = (v4761 | v4575)
   t36 = (v4763 | v4704)
   t37 = concat(0x0, ((v4782 == 1) ? 0x1 : 0x0))
   t38 = (v4788 ^ v4786)
   t39 = (v4790 * v4786)
   t40 = (v4801 >> 0x3c)
   t41 = (v4810 >> 0x20)
   t42 = (v4812 >> (zext<64>(extract<7:0>(v4803)) & 0x3f))
   t43 = zext<?>(v4826)
   t44 = (v4819 ^ v4797)
   t45 = (v4834 * v4786)
   t46 = (v4841 ^ v4464)
   t47 = (v4845 - v4865)
   t48 = (v4881 + v4873)
   t49 = (v4883 * v4827)
   t50 = (v4865 + v4895)
   t51 = (v5137 - v5129)
   t52 = (v5348 - v5129)
   t53 = (v5350 - v5160)
   t54 = (v5366 + v5358)
   t55 = (v5380 + v5129)
   t56 = (v5401 - v5393)
   t57 = (v5860 - v5129)
   t58 = (v5862 - v5160)
   t59 = (v5878 - v5696)
   t60 = (v5894 + v5886)
   t61 = (v5904 + v4891)
   t62 = (v5912 + v5380)
   t63 = (v5920 + v5696)
   t64 = (v5936 + v5928)
   t65 = (v4827 | v4744)
   t66 = (v5978 * v5980)
   t67 = (v5986 | v5147)
   t68 = (v6010 | v5988)
   t69 = (v6031 * v5980)
   t70 = (v6039 * v6033)
   t71 = (v6041 + v5982)
   t72 = (v5980 * v6037)
   t73 = (v6033 * v5976)
   t74 = (v6057 + v6053)
   t75 = (v6061 + v6115)
   t76 = (v6124 + v6061)
   t77 = (v6045 + v6138)
   t78 = (v6130 - v6138)
   t79 = (v6187 * v6017)
   t80 = (v6211 * v6017)
   t81 = (v6235 * v6017)
   t82 = (v6024 * v6257)
   t83 = (v6269 - v6265)
   t84 = (v6257 - v6265)
   t85 = (v6265 + v3425)
   t86 = (v6279 - v6295)
   t87 = (v6287 + v6295)
   t88 = (v6327 | v4659)
   t89 = (v6340 - v3598)
   t90 = (v6329 | v4568)
   t91 = concat(extract<63:8>(v6319), ((v6373 == 0) ? 0x1 : 0x0))
   t92 = (v6453 * v5969)
   t93 = (v5969 * v6459)
   t94 = concat(extract<63:8>(v6319), (((v6373 == 0) ? 0x1 : 0x0) & 0x24))
   t95 = (v6505 + v6461)
   t96 = zext<?>(v6547)
   t97 = (v6539 | v6548)
   t98 = (v6550 * v6342)
   t99 = (v6557 + v3598)
  t100 = (v6584 * v6017)
  t101 = (v6619 * v6017)
  t102 = (v6654 * v6017)
  t103 = (v6461 - v6515)
  t104 = (v6845 + v6853)
  t105 = (v6869 + v6861)
  t106 = (v6861 - v6879)
  t107 = (v6883 + v6853)
  t108 = (v6455 + v6816)
  t109 = (v6903 + v6515)
  t110 = (v6919 + v6879)
  t111 = (v6943 + v6935)
  t112 = (v6945 + v5950)
  t113 = extract<63:56>(v2048)
  t114 = extract<55:48>(v2048)
  t115 = extract<47:40>(v2048)
  t116 = extract<39:32>(v2048)
  t117 = extract<31:24>(v2048)
  t118 = extract<23:16>(v2048)
  t119 = extract<15:8>(v2048)
  t120 = extract<63:56>(v2050)
  t121 = extract<55:48>(v2050)
  t122 = extract<47:40>(v2050)
  t123 = extract<39:32>(v2050)
  t124 = extract<31:24>(v2050)
  t125 = extract<23:16>(v2050)
  t126 = extract<15:8>(v2050)
  t127 = extract<63:56>(v2054)
  t128 = extract<55:48>(v2054)
  t129 = extract<47:40>(v2054)
  t130 = extract<39:32>(v2054)
  t131 = extract<31:24>(v2054)
  t132 = extract<23:16>(v2054)
  t133 = extract<15:8>(v2054)
  t134 = extract<63:56>(v2058)
  t135 = extract<55:48>(v2058)
  t136 = extract<47:40>(v2058)
  t137 = extract<39:32>(v2058)
  t138 = extract<31:24>(v2058)
  t139 = extract<23:16>(v2058)
  t140 = extract<15:8>(v2058)
  t141 = extract<63:56>(v2056)
  t142 = extract<55:48>(v2056)
  t143 = extract<47:40>(v2056)
  t144 = extract<39:32>(v2056)
  t145 = extract<31:24>(v2056)
  t146 = extract<23:16>(v2056)
  t147 = extract<15:8>(v2056)
  t148 = extract<63:56>(v2051)
  t149 = extract<55:48>(v2051)
  t150 = extract<47:40>(v2051)
  t151 = extract<39:32>(v2051)
  t152 = extract<31:24>(v2051)
  t153 = extract<23:16>(v2051)
  t154 = extract<15:8>(v2051)
  t155 = extract<63:56>(v2053)
  t156 = extract<55:48>(v2053)
  t157 = extract<47:40>(v2053)
  t158 = extract<39:32>(v2053)
  t159 = extract<31:24>(v2053)
  t160 = extract<23:16>(v2053)
  t161 = extract<15:8>(v2053)
  t162 = extract<63:56>(v2055)
  t163 = extract<55:48>(v2055)
  t164 = extract<47:40>(v2055)
  t165 = extract<39:32>(v2055)
  t166 = extract<31:24>(v2055)
  t167 = extract<23:16>(v2055)
  t168 = extract<15:8>(v2055)
  t169 = extract<63:56>(v2057)
  t170 = extract<55:48>(v2057)
  t171 = extract<47:40>(v2057)
  t172 = extract<39:32>(v2057)
  t173 = extract<31:24>(v2057)
  t174 = extract<23:16>(v2057)
  t175 = extract<15:8>(v2057)
  t176 = extract<63:56>(v2403)
  t177 = extract<55:48>(v2403)
  t178 = extract<47:40>(v2403)
  t179 = extract<39:32>(v2403)
  t180 = extract<31:24>(v2403)
  t181 = extract<23:16>(v2403)
  t182 = extract<15:8>(v2403)
  t183 = extract<63:56>(v2059)
  t184 = extract<55:48>(v2059)
  t185 = extract<47:40>(v2059)
  t186 = extract<39:32>(v2059)
  t187 = extract<31:24>(v2059)
  t188 = extract<23:16>(v2059)
  t189 = extract<15:8>(v2059)
  t190 = extract<63:56>(v2049)
  t191 = extract<55:48>(v2049)
  t192 = extract<47:40>(v2049)
  t193 = extract<39:32>(v2049)
  t194 = extract<31:24>(v2049)
  t195 = extract<23:16>(v2049)
  t196 = extract<15:8>(v2049)
  t197 = extract<63:56>(v3492)
  t198 = extract<55:48>(v3492)
  t199 = extract<47:40>(v3492)
  t200 = extract<39:32>(v3492)
  t201 = extract<31:24>(v3492)
  t202 = extract<23:16>(v3492)
  t203 = extract<15:8>(v3492)
  t204 = extract<63:56>(v3518)
  t205 = extract<55:48>(v3518)
  t206 = extract<47:40>(v3518)
  t207 = extract<39:32>(v3518)
  t208 = extract<31:24>(v3518)
  t209 = extract<23:16>(v3518)
  t210 = extract<15:8>(v3518)
  t211 = extract<63:56>(v3546)
  t212 = extract<55:48>(v3546)
  t213 = extract<47:40>(v3546)
  t214 = extract<39:32>(v3546)
  t215 = extract<31:24>(v3546)
  t216 = extract<23:16>(v3546)
  t217 = extract<15:8>(v3546)
  t218 = extract<63:56>(v3559)
  t219 = extract<55:48>(v3559)
  t220 = extract<47:40>(v3559)
  t221 = extract<39:32>(v3559)
  t222 = extract<31:24>(v3559)
  t223 = extract<23:16>(v3559)
  t224 = extract<15:8>(v3559)
  t225 = extract<63:56>(v3572)
  t226 = extract<55:48>(v3572)
  t227 = extract<47:40>(v3572)
  t228 = extract<39:32>(v3572)
  t229 = extract<31:24>(v3572)
  t230 = extract<23:16>(v3572)
  t231 = extract<15:8>(v3572)
  t232 = extract<63:56>(v3585)
  t233 = extract<55:48>(v3585)
  t234 = extract<47:40>(v3585)
  t235 = extract<39:32>(v3585)
  t236 = extract<31:24>(v3585)
  t237 = extract<23:16>(v3585)
  t238 = extract<15:8>(v3585)
  t239 = extract<63:56>(v4568)
  t240 = extract<55:48>(v4568)
  t241 = extract<47:40>(v4568)
  t242 = extract<39:32>(v4568)
  t243 = extract<31:24>(v4568)
  t244 = extract<23:16>(v4568)
  t245 = extract<15:8>(v4568)
  t246 = extract<63:56>(v3531)
  t247 = extract<55:48>(v3531)
  t248 = extract<47:40>(v3531)
  t249 = extract<39:32>(v3531)
  t250 = extract<31:24>(v3531)
  t251 = extract<23:16>(v3531)
  t252 = extract<15:8>(v3531)
  t253 = extract<63:56>(v4659)
  t254 = extract<55:48>(v4659)
  t255 = extract<47:40>(v4659)
  t256 = extract<39:32>(v4659)
  t257 = extract<31:24>(v4659)
  t258 = extract<23:16>(v4659)
  t259 = extract<15:8>(v4659)
  t260 = extract<63:56>(v4697)
  t261 = extract<55:48>(v4697)
  t262 = extract<47:40>(v4697)
  t263 = extract<39:32>(v4697)
  t264 = extract<31:24>(v4697)
  t265 = extract<23:16>(v4697)
  t266 = extract<15:8>(v4697)
  t267 = (extract<31:0>(v4784) & 0x1)
  t268 = extract<63:56>(v4891)
  t269 = extract<55:48>(v4891)
  t270 = extract<47:40>(v4891)
  t271 = extract<39:32>(v4891)
  t272 = extract<31:24>(v4891)
  t273 = extract<23:16>(v4891)
  t274 = extract<15:8>(v4891)
  t275 = extract<63:56>(v5380)
  t276 = extract<55:48>(v5380)
  t277 = extract<47:40>(v5380)
  t278 = extract<39:32>(v5380)
  t279 = extract<31:24>(v5380)
  t280 = extract<23:16>(v5380)
  t281 = extract<15:8>(v5380)
  t282 = extract<63:56>(v5950)
  t283 = extract<55:48>(v5950)
  t284 = extract<47:40>(v5950)
  t285 = extract<39:32>(v5950)
  t286 = extract<31:24>(v5950)
  t287 = extract<23:16>(v5950)
  t288 = extract<15:8>(v5950)
  t289 = extract<63:56>(v6342)
  t290 = extract<55:48>(v6342)
  t291 = extract<47:40>(v6342)
  t292 = extract<39:32>(v6342)
  t293 = extract<31:24>(v6342)
  t294 = extract<23:16>(v6342)
  t295 = extract<15:8>(v6342)
  t296 = extract<63:56>(v6383)
  t297 = extract<55:48>(v6383)
  t298 = extract<47:40>(v6383)
  t299 = extract<39:32>(v6383)
  t300 = extract<31:24>(v6383)
  t301 = extract<23:16>(v6383)
  t302 = extract<15:8>(v6383)
  t303 = extract<63:56>(v6175)
  t304 = extract<55:48>(v6175)
  t305 = extract<47:40>(v6175)
  t306 = extract<39:32>(v6175)
  t307 = extract<31:24>(v6175)
  t308 = extract<23:16>(v6175)
  t309 = extract<15:8>(v6175)
  t310 = extract<63:56>(v6199)
  t311 = extract<55:48>(v6199)
  t312 = extract<47:40>(v6199)
  t313 = extract<39:32>(v6199)
  t314 = extract<31:24>(v6199)
  t315 = extract<23:16>(v6199)
  t316 = extract<15:8>(v6199)
  t317 = extract<63:56>(v6223)
  t318 = extract<55:48>(v6223)
  t319 = extract<47:40>(v6223)
  t320 = extract<39:32>(v6223)
  t321 = extract<31:24>(v6223)
  t322 = extract<23:16>(v6223)
  t323 = extract<15:8>(v6223)
  t324 = extract<63:56>(v6247)
  t325 = extract<55:48>(v6247)
  t326 = extract<47:40>(v6247)
  t327 = extract<39:32>(v6247)
  t328 = extract<31:24>(v6247)
  t329 = extract<23:16>(v6247)
  t330 = extract<15:8>(v6247)
  t331 = extract<63:56>(v6319)
  t332 = extract<55:48>(v6319)
  t333 = extract<47:40>(v6319)
  t334 = extract<39:32>(v6319)
  t335 = extract<31:24>(v6319)
  t336 = extract<23:16>(v6319)
  t337 = extract<15:8>(v6319)
  t338 = (((v6373 == 0) ? 0x1 : 0x0) & 0x24)
  t339 = zext<?>(v6546)
  t340 = extract<63:56>(v6561)
  t341 = extract<55:48>(v6561)
  t342 = extract<47:40>(v6561)
  t343 = extract<39:32>(v6561)
  t344 = extract<31:24>(v6561)
  t345 = extract<23:16>(v6561)
  t346 = extract<15:8>(v6561)
  t347 = extract<63:56>(v6596)
  t348 = extract<55:48>(v6596)
  t349 = extract<47:40>(v6596)
  t350 = extract<39:32>(v6596)
  t351 = extract<31:24>(v6596)
  t352 = extract<23:16>(v6596)
  t353 = extract<15:8>(v6596)
  t354 = extract<63:56>(v6631)
  t355 = extract<55:48>(v6631)
  t356 = extract<47:40>(v6631)
  t357 = extract<39:32>(v6631)
  t358 = extract<31:24>(v6631)
  t359 = extract<23:16>(v6631)
  t360 = extract<15:8>(v6631)
  t361 = extract<63:56>(v6666)
  t362 = extract<55:48>(v6666)
  t363 = extract<47:40>(v6666)
  t364 = extract<39:32>(v6666)
  t365 = extract<31:24>(v6666)
  t366 = extract<23:16>(v6666)
  t367 = extract<15:8>(v6666)
  t368 = extract<7:0>(v7021)
  t369 = (0x2 * extract<7:0>(v7021))
  t370 = (0x3 * extract<7:0>(v7021))
  t371 = (0x4 * extract<7:0>(v7021))
  t372 = (0x5 * extract<7:0>(v7021))
  t373 = (0x6 * extract<7:0>(v7021))
  t374 = (0x7 * extract<7:0>(v7021))
  t375 = (0x8 * extract<7:0>(v7021))
  t376 = (0x9 * extract<7:0>(v7021))
  t377 = (0xa * extract<7:0>(v7021))
  t378 = (0xb * extract<7:0>(v7021))
  t379 = (0xc * extract<7:0>(v7021))
  t380 = (0xd * extract<7:0>(v7021))
  t381 = (0xe * extract<7:0>(v7021))
  t382 = (0xf * extract<7:0>(v7021))
  t383 = (0x10 * extract<7:0>(v7021))
  t384 = (0x11 * extract<7:0>(v7021))
  t385 = (0x12 * extract<7:0>(v7021))
  t386 = (0x13 * extract<7:0>(v7021))
  t387 = (0x14 * extract<7:0>(v7021))
  t388 = (0x15 * extract<7:0>(v7021))
  t389 = (0x16 * extract<7:0>(v7021))
  t390 = (0x17 * extract<7:0>(v7021))
  t391 = (0x18 * extract<7:0>(v7021))
  t392 = (0x19 * extract<7:0>(v7021))
  t393 = (0x1a * extract<7:0>(v7021))
  t394 = (0x1b * extract<7:0>(v7021))
  t395 = (0x1c * extract<7:0>(v7021))
  t396 = (0x1d * extract<7:0>(v7021))
  t397 = (0x1e * extract<7:0>(v7021))
  t398 = (0x1f * extract<7:0>(v7021))
  t399 = (0x20 * extract<7:0>(v7021))
  t400 = (0x21 * extract<7:0>(v7021))
  t401 = (0x22 * extract<7:0>(v7021))
  t402 = (0x23 * extract<7:0>(v7021))
  t403 = (0x24 * extract<7:0>(v7021))
  t404 = (0x25 * extract<7:0>(v7021))
  t405 = (0x26 * extract<7:0>(v7021))
  t406 = (0x27 * extract<7:0>(v7021))
  t407 = (0x28 * extract<7:0>(v7021))
  t408 = (0x29 * extract<7:0>(v7021))
  t409 = (0x2a * extract<7:0>(v7021))
  t410 = (0x2b * extract<7:0>(v7021))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400ddd73: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14099c349: mov rbp, rsp
    rbp = v2783;

    // 0x14099c353: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14099c35b: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x14099c363: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x14099c3a6: mov rcx, rdi
    rcx = v2805;

    // 0x14099c3c4: imul rdi, rax
    rdi = v2908;

    // 0x14099c3fe: imul r8, rax
    r8 = v2977;

    // 0x14099c410: mov rcx, r9
    rcx = v2807;

    // 0x14099c413: mov r15, r9
    r15 = v2807;

    // 0x14099c42b: mov rbx, r10
    rbx = v3026;

    // 0x14099c439: add rbx, r14
    rbx = v3064;

    // 0x14099c443: mov rax, r11
    rax = v3076;

    // 0x14099c44a: add rax, rbx
    rax = v3068;

    // 0x14099c45b: add r12, r12
    r12 = v3110;

    // 0x14099c468: lea rsi, [rax + r8]
    rsi = v3125;

    // 0x14099c473: mov rdi, rsi
    rdi = v3127;

    // 0x14099c476: sub rsi, r12
    rsi = v3127;

    // 0x14099c487: add r15, r9
    r15 = v3150;

    // 0x14099c499: add r9, r10
    r9 = v3166;

    // 0x14099c49c: add r9, r15
    r9 = v3158;

    // 0x14099c4a3: add r11, r9
    r11 = v3192;

    // 0x14099c4d0: mov r12, r15
    r12 = v3233;

    // 0x14099c553: mov rsi, r12
    rsi = v3444;

    // 0x14099c556: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3463;

    // 0x14099c55e: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x14099c562: mov r11, qword ptr [rax]
    r11 = v2710;

    // 0x14099c56c: mov rdi, qword ptr [rax + 8]
    rdi = v2048;

    // 0x14099c57f: mov rdi, qword ptr [rax + 0x50]
    rdi = v2054;

    // 0x14099c58a: mov rbx, qword ptr [rax + 0x88]
    rbx = v2058;

    // 0x14099c591: mov r8, qword ptr [rax + 0xc0]
    r8 = v2390;

    // 0x14099c59f: mov rdi, qword ptr [rax + 0x100]
    rdi = v2055;

    // 0x14099c5aa: mov r8, qword ptr [rax + 0x120]
    r8 = v2057;

    // 0x14099c5b8: mov r8, qword ptr [rax + 0x150]
    r8 = v2403;

    // 0x14099c5c6: mov r8, qword ptr [rax + 0x158]
    r8 = v2059;

    // 0x14099c5d4: mov r8, qword ptr [rax + 0x198]
    r8 = v2729;

    // 0x14099c5fa: mov r8, qword ptr [rbp - 0x28]
    r8 = v2879;

    // 0x14099c5fe: mov rsi, r8
    rsi = v3633;

    // 0x14099c611: mov r14, qword ptr [rbp - 0x20]
    r14 = v2851;

    // 0x14099c615: imul rdi, r14
    rdi = v3647;

    // 0x14099c619: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2805;

    // 0x14099c645: mov rsi, r8
    rsi = v3633;

    // 0x14099c658: imul rdi, r14
    rdi = v3715;

    // 0x14099c67d: mov rdx, r8
    rdx = v3633;

    // 0x14099c690: imul rsi, r14
    rsi = v3768;

    // 0x14099c6ab: mov rdx, r8
    rdx = v3633;

    // 0x14099c6be: imul rsi, r14
    rsi = v3828;

    // 0x14099c6d9: mov rdx, r8
    rdx = v3633;

    // 0x14099c6ec: imul rsi, r14
    rsi = v3888;

    // 0x14099c707: mov rdx, r8
    rdx = v3633;

    // 0x14099c71a: imul rsi, r14
    rsi = v3948;

    // 0x14099c735: mov rsi, r8
    rsi = v3633;

    // 0x14099c74b: imul rdx, r14
    rdx = v4008;

    // 0x14099c763: mov rsi, r9
    rsi = v3745;

    // 0x14099c766: xor rsi, rax
    rsi = v4047;

    // 0x14099c76d: mov rcx, rsi
    rcx = v4058;

    // 0x14099c774: mov rdx, rsi
    rdx = v4058;

    // 0x14099c788: mov r8, r9
    r8 = v3745;

    // 0x14099c78b: mov r10, r9
    r10 = v3745;

    // 0x14099c78e: xor r8, rdi
    r8 = v4087;

    // 0x14099c795: mov rcx, r8
    rcx = v4100;

    // 0x14099c79c: mov r9, r8
    r9 = v4100;

    // 0x14099c7ce: mov rdi, r10
    rdi = v4091;

    // 0x14099c7d1: xor rdi, rsi
    rdi = v4168;

    // 0x14099c7d8: mov rcx, rdi
    rcx = v4179;

    // 0x14099c7df: mov r8, rdi
    r8 = v4179;

    // 0x14099c80a: mov r8, r10
    r8 = v4091;

    // 0x14099c814: xor r8, rsi
    r8 = v4235;

    // 0x14099c81b: mov rcx, r8
    rcx = v4257;

    // 0x14099c822: mov r9, r8
    r9 = v4257;

    // 0x14099c856: mov r8, r10
    r8 = v4091;

    // 0x14099c859: xor r8, rdi
    r8 = v4329;

    // 0x14099c860: mov rcx, r8
    rcx = v4340;

    // 0x14099c867: mov r10, r8
    r10 = v4340;

    // 0x14099c899: mov r8, rbx
    r8 = v3531;

    // 0x14099c89c: xor r8, rdi
    r8 = t1;

    // 0x14099c89f: imul r8, rdi
    r8 = t2;

    // 0x14099c8a3: mov rcx, r8
    rcx = v4417;

    // 0x14099c8a6: shr rcx, 0x3c
    rcx = t3;

    // 0x14099c8aa: mov rdx, r8
    rdx = v4417;

    // 0x14099c8ad: shr rdx, 0x20
    rdx = t4;

    // 0x14099c8b1: shr rdx, cl
    rdx = t5;

    // 0x14099c8bb: xor rdx, r8
    rdx = t6;

    // 0x14099c8be: imul rdx, rdi
    rdx = t7;

    // 0x14099c8cc: mov rdi, rbx
    rdi = v3531;

    // 0x14099c8cf: xor rdi, rax
    rdi = t8;

    // 0x14099c8d2: imul rdi, rax
    rdi = t9;

    // 0x14099c8d6: mov rcx, rdi
    rcx = v4479;

    // 0x14099c8d9: shr rcx, 0x3c
    rcx = t10;

    // 0x14099c8dd: mov rsi, rdi
    rsi = v4479;

    // 0x14099c8e0: shr rsi, 0x20
    rsi = t11;

    // 0x14099c8e4: shr rsi, cl
    rsi = t12;

    // 0x14099c8e7: xor rsi, rdi
    rsi = t13;

    // 0x14099c8ea: imul rsi, rax
    rsi = t14;

    // 0x14099c8ee: xor rsi, rdx
    rsi = t15;

    // 0x14099c8fb: mov r8, rbx
    r8 = v3531;

    // 0x14099c8fe: xor r8, rdi
    r8 = t16;

    // 0x14099c901: imul r8, rdi
    r8 = t17;

    // 0x14099c905: mov rcx, r8
    rcx = v4537;

    // 0x14099c908: shr rcx, 0x3c
    rcx = t18;

    // 0x14099c90c: mov rax, r8
    rax = v4537;

    // 0x14099c90f: shr rax, 0x20
    rax = t19;

    // 0x14099c913: shr rax, cl
    rax = t20;

    // 0x14099c920: xor rcx, rsi
    rcx = t21;

    // 0x14099c923: mov r10, rcx
    r10 = v4568;

    // 0x14099c92d: xor rax, r8
    rax = t22;

    // 0x14099c930: imul rax, rdi
    rax = t23;

    // 0x14099c934: xor rax, rdx
    rax = t24;

    // 0x14099c941: mov rdi, rbx
    rdi = v3531;

    // 0x14099c94b: xor rdi, rsi
    rdi = t25;

    // 0x14099c94e: imul rdi, rsi
    rdi = t26;

    // 0x14099c952: mov rcx, rdi
    rcx = v4628;

    // 0x14099c955: shr rcx, 0x3c
    rcx = t27;

    // 0x14099c959: mov r8, rdi
    r8 = v4628;

    // 0x14099c95c: shr r8, 0x20
    r8 = t28;

    // 0x14099c960: shr r8, cl
    r8 = t29;

    // 0x14099c96d: xor rcx, rax
    rcx = t30;

    // 0x14099c977: xor r8, rdi
    r8 = t31;

    // 0x14099c97a: imul r8, rsi
    r8 = t32;

    // 0x14099c97e: xor r8, rdx
    r8 = t33;

    // 0x14099c98b: xor rax, r8
    rax = t34;

    // 0x14099c98e: mov rsi, rax
    rsi = v4697;

    // 0x14099c9a8: sub r9, r15
    r9 = v4726;

    // 0x14099c9bc: imul r9, rax
    r9 = v4736;

    // 0x14099c9c0: mov rax, rcx
    rax = v4659;

    // 0x14099c9c3: or rax, r10
    rax = t35;

    // 0x14099c9c9: or rax, rsi
    rax = t36;

    // 0x14099c9cc: sete r12b
    r12 = t37;

    // 0x14099c9da: mov rdi, rbx
    rdi = v3531;

    // 0x14099c9dd: xor rdi, rax
    rdi = t38;

    // 0x14099c9e0: imul rdi, rax
    rdi = t39;

    // 0x14099c9e4: mov rcx, rdi
    rcx = v4797;

    // 0x14099c9e7: shr rcx, 0x3c
    rcx = t40;

    // 0x14099c9eb: mov r8, rdi
    r8 = v4797;

    // 0x14099c9ee: shr r8, 0x20
    r8 = t41;

    // 0x14099c9f2: shr r8, cl
    r8 = t42;

    // 0x14099c9f5: and r12d, r14d
    r12 = t43;

    // 0x14099c9f8: xor r8, rdi
    r8 = t44;

    // 0x14099c9fb: imul r8, rax
    r8 = t45;

    // 0x14099c9ff: xor r8, rdx
    r8 = t46;

    // 0x14099ca02: lea rax, [r15 + r11]
    rax = v3479;

    // 0x14099ca0a: add r15, r9
    r15 = v4757;

    // 0x14099ca0d: sub r8, r15
    r8 = t47;

    // 0x14099ca1a: add rax, r8
    rax = t48;

    // 0x14099ca1d: imul rax, r12
    rax = t49;

    // 0x14099ca21: mov r14, rax
    r14 = v4891;

    // 0x14099ca49: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2807;

    // 0x14099ca4d: mov r8, rsi
    r8 = v4933;

    // 0x14099ca50: xor r8, rdi
    r8 = v4931;

    // 0x14099ca57: mov rcx, r8
    rcx = v4944;

    // 0x14099ca5e: mov rdx, r8
    rdx = v4944;

    // 0x14099ca75: mov rbx, rsi
    rbx = v4933;

    // 0x14099ca78: mov r10, rsi
    r10 = v4933;

    // 0x14099ca7b: xor rbx, r11
    rbx = v4980;

    // 0x14099ca82: mov rcx, rbx
    rcx = v4993;

    // 0x14099ca89: mov r8, rbx
    r8 = v4993;

    // 0x14099caab: mov r11, rsi
    r11 = v4933;

    // 0x14099caae: xor r11, rdi
    r11 = v5044;

    // 0x14099cab5: mov rcx, r11
    rcx = v5055;

    // 0x14099cabc: mov rbx, r11
    rbx = v5055;

    // 0x14099caf0: add r15, r14
    r15 = t50;

    // 0x14099cafd: sub r13, r15
    r13 = t51;

    // 0x14099cb08: imul r13, rsi
    r13 = v5139;

    // 0x14099cb1d: mov r11, r10
    r11 = v4984;

    // 0x14099cb20: xor r11, r8
    r11 = v5173;

    // 0x14099cb27: mov rcx, r11
    rcx = v5184;

    // 0x14099cb2e: mov r14, r11
    r14 = v5184;

    // 0x14099cb57: mov r11, rcx
    r11 = v5255;

    // 0x14099cb64: mov r8, r10
    r8 = v4984;

    // 0x14099cb67: xor r8, rax
    r8 = v5259;

    // 0x14099cb6e: mov rcx, r8
    rcx = v5270;

    // 0x14099cb75: mov rsi, r8
    rsi = v5270;

    // 0x14099cb9b: mov rax, rsi
    rax = v5330;

    // 0x14099cb9e: sub rax, r15
    rax = t52;

    // 0x14099cba1: sub rax, r13
    rax = t53;

    // 0x14099cbae: add rdi, rax
    rdi = t54;

    // 0x14099cbb5: lea rax, [rdi + r13]
    rax = v5160;

    // 0x14099cbc0: add rax, r15
    rax = t55;

    // 0x14099cbcd: sub r8, rax
    r8 = t56;

    // 0x14099cbda: mov r14, qword ptr [rbp - 0x68]
    r14 = v3505;

    // 0x14099cbde: mov rdx, r14
    rdx = v5413;

    // 0x14099cbe8: mov rcx, rdx
    rcx = v5424;

    // 0x14099cbef: mov r11, rdx
    r11 = v5424;

    // 0x14099cc06: mov rdx, r14
    rdx = v5413;

    // 0x14099cc10: mov rcx, rdx
    rcx = v5471;

    // 0x14099cc17: mov rsi, rdx
    rsi = v5471;

    // 0x14099cc39: mov rdx, r14
    rdx = v5413;

    // 0x14099cc43: mov rcx, rdx
    rcx = v5533;

    // 0x14099cc4a: mov r10, rdx
    r10 = v5533;

    // 0x14099cc85: mov r10, r14
    r10 = v5413;

    // 0x14099cc8f: mov rcx, r10
    rcx = v5616;

    // 0x14099cc96: mov r11, r10
    r11 = v5616;

    // 0x14099ccb7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2937;

    // 0x14099ccc7: imul r8, rdx
    r8 = v5403;

    // 0x14099ccda: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3788;

    // 0x14099ccf0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3848;

    // 0x14099cd06: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3908;

    // 0x14099cd1f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3968;

    // 0x14099cd2e: mov r10, rdx
    r10 = v5782;

    // 0x14099cd42: mov rcx, r14
    rcx = v5795;

    // 0x14099cd49: mov r11, r14
    r11 = v5795;

    // 0x14099cd64: mov rax, r11
    rax = v5842;

    // 0x14099cd67: sub rax, r15
    rax = t57;

    // 0x14099cd6a: sub rax, r13
    rax = t58;

    // 0x14099cd6d: sub rax, rdi
    rax = v5870;

    // 0x14099cd70: sub rax, r8
    rax = t59;

    // 0x14099cd7d: add rdx, rax
    rdx = t60;

    // 0x14099cd84: add r9, qword ptr [rbp - 0xa0]
    r9 = t61;

    // 0x14099cd8b: add r9, qword ptr [rbp - 0x90]
    r9 = t62;

    // 0x14099cd92: add r9, r8
    r9 = t63;

    // 0x14099cd9f: add rax, r9
    rax = t64;

    // 0x14099cda6: add rax, rdx
    rax = v5938;

    // 0x14099cdad: or r12, qword ptr [rbp - 0xa8]
    r12 = t65;

    // 0x14099cdc2: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3492;

    // 0x14099cdc9: imul rdi, rcx
    rdi = t66;

    // 0x14099cdcd: mov rsi, r12
    rsi = v5969;

    // 0x14099cdd0: or rsi, qword ptr [rbp - 0x20]
    rsi = t67;

    // 0x14099cdd4: mov r13, qword ptr [rbp - 0x80]
    r13 = v5683;

    // 0x14099cdd8: mov rax, r13
    rax = v5995;

    // 0x14099cddb: or rax, r10
    rax = v5997;

    // 0x14099cdde: mov r11, r10
    r11 = v5824;

    // 0x14099cde1: mov r8, qword ptr [rbp - 0x18]
    r8 = v5301;

    // 0x14099cde5: or rax, r8
    rax = v5999;

    // 0x14099cde8: or rax, rsi
    rax = t68;

    // 0x14099cdeb: or rsi, r8
    rsi = v5988;

    // 0x14099cdee: mov r8, rsi
    r8 = v6024;

    // 0x14099cdf1: imul r8, rcx
    r8 = t69;

    // 0x14099ce03: imul rbx, r8
    rbx = t70;

    // 0x14099ce07: add rbx, rdi
    rbx = t71;

    // 0x14099ce0a: imul rcx, r9
    rcx = t72;

    // 0x14099ce0e: imul r8, rdx
    r8 = t73;

    // 0x14099ce12: add r8, rcx
    r8 = t74;

    // 0x14099ce26: mov r14, qword ptr [rbp - 0x50]
    r14 = v2809;

    // 0x14099ce3c: or rdi, rdx
    rdi = v6097;

    // 0x14099ce3f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3283;

    // 0x14099ce4a: or rcx, rdi
    rcx = v6099;

    // 0x14099ce5b: lea rdx, [r8 + rcx]
    rdx = t75;

    // 0x14099ce5f: add rdi, r8
    rdi = t76;

    // 0x14099ce62: imul rdx, r13
    rdx = v6128;

    // 0x14099ce66: mov r10, r13
    r10 = v5995;

    // 0x14099ce69: add rbx, rdx
    rbx = t77;

    // 0x14099ce6c: sub rdi, rdx
    rdi = t78;

    // 0x14099ce7a: add rdi, rbx
    rdi = v6144;

    // 0x14099ce7d: mov r9, qword ptr [rbp - 0x68]
    r9 = v3505;

    // 0x14099ce81: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5752;

    // 0x14099ce88: sub r9, rcx
    r9 = v6183;

    // 0x14099ce8b: imul r9, rax
    r9 = t79;

    // 0x14099ce8f: add r9, rcx
    r9 = v6195;

    // 0x14099ce92: mov r13, qword ptr [rbp - 0xf8]
    r13 = v3518;

    // 0x14099ce99: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5769;

    // 0x14099ce9d: sub r13, rcx
    r13 = v6207;

    // 0x14099cea0: imul r13, rax
    r13 = t80;

    // 0x14099cea4: add r13, rcx
    r13 = v6219;

    // 0x14099cea7: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3531;

    // 0x14099ceae: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5735;

    // 0x14099ceb2: sub rcx, rdx
    rcx = v6231;

    // 0x14099ceb5: imul rcx, rax
    rcx = t81;

    // 0x14099ceb9: add rcx, rdx
    rcx = v6243;

    // 0x14099cebc: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3404;

    // 0x14099cec3: add rdx, qword ptr [rbp - 0x60]
    rdx = v6255;

    // 0x14099cec7: imul rsi, rdx
    rsi = t82;

    // 0x14099cecb: mov r8, qword ptr [rbp - 0x110]
    r8 = v3444;

    // 0x14099ced2: sub r8, rsi
    r8 = t83;

    // 0x14099ced5: sub rdx, rsi
    rdx = t84;

    // 0x14099ced8: add rsi, qword ptr [rbp - 0x118]
    rsi = t85;

    // 0x14099cedf: imul r8, r10
    r8 = v6271;

    // 0x14099cee3: sub rdx, r8
    rdx = t86;

    // 0x14099cee6: add rsi, r8
    rsi = t87;

    // 0x14099ceed: add rsi, rdx
    rsi = v6307;

    // 0x14099cef0: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4697;

    // 0x14099cef7: or rdx, qword ptr [rbp - 0xc8]
    rdx = t88;

    // 0x14099cf03: mov r8, qword ptr [rbp - 0x58]
    r8 = v3546;

    // 0x14099cf07: sub r8, qword ptr [rbp - 0x78]
    r8 = t89;

    // 0x14099cf12: or rdx, qword ptr [rbp - 0xd0]
    rdx = t90;

    // 0x14099cf23: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4028;

    // 0x14099cf2e: mov r15, qword ptr [rbp - 0x70]
    r15 = v2673;

    // 0x14099cf32: mov r8, qword ptr [rbp - 0x10]
    r8 = v5950;

    // 0x14099cf53: setne sil
    rsi = t91;

    // 0x14099cf61: imul rdi, r12
    rdi = t92;

    // 0x14099cf6f: imul r12, rcx
    r12 = t93;

    // 0x14099cf73: or sil, byte ptr [rbp - 1]
    rsi = t91;

    // 0x14099cf77: and sil, bl
    rsi = t94;

    // 0x14099cf7a: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3479;

    // 0x14099cf81: sub r13, r11
    r13 = v6479;

    // 0x14099cf91: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5147;

    // 0x14099cf95: imul r9, rbx
    r9 = v6491;

    // 0x14099cfa3: add r8, r12
    r8 = t95;

    // 0x14099cfa6: imul r8, rbx
    r8 = v6507;

    // 0x14099cfaa: mov r14, r10
    r14 = v6142;

    // 0x14099cfb0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5301;

    // 0x14099cfb4: or rbx, rdx
    rbx = v6521;

    // 0x14099cfb7: mov r10, qword ptr [rbp - 0x88]
    r10 = v6006;

    // 0x14099cfbe: or rbx, r10
    rbx = v6530;

    // 0x14099cfc1: movzx esi, sil
    rsi = t96;

    // 0x14099cfc5: or rbx, rsi
    rbx = t97;

    // 0x14099cfc8: imul rbx, qword ptr [rbp - 0x58]
    rbx = t98;

    // 0x14099cfcd: add rbx, qword ptr [rbp - 0x78]
    rbx = t99;

    // 0x14099cfd8: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3559;

    // 0x14099cfdf: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4091;

    // 0x14099cfe6: sub rsi, rcx
    rsi = v6580;

    // 0x14099cfe9: imul rsi, rax
    rsi = t100;

    // 0x14099cfed: add rsi, rcx
    rsi = v6592;

    // 0x14099cff7: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3572;

    // 0x14099cffe: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3681;

    // 0x14099d005: sub rsi, rcx
    rsi = v6615;

    // 0x14099d008: imul rsi, rax
    rsi = t101;

    // 0x14099d00c: add rsi, rcx
    rsi = v6627;

    // 0x14099d016: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3585;

    // 0x14099d01d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5718;

    // 0x14099d021: sub rsi, rcx
    rsi = v6650;

    // 0x14099d024: imul rsi, rax
    rsi = t102;

    // 0x14099d028: add rsi, rcx
    rsi = v6662;

    // 0x14099d032: add r11, r9
    r11 = v6501;

    // 0x14099d035: mov rsi, r13
    rsi = v6481;

    // 0x14099d053: mov rcx, rdx
    rcx = v6528;

    // 0x14099d05a: add r11, rax
    r11 = v6685;

    // 0x14099d05d: sub rsi, rax
    rsi = v6721;

    // 0x14099d071: add rax, r11
    rax = v6735;

    // 0x14099d0a7: mov r9, qword ptr [rbp - 0x148]
    r9 = v3533;

    // 0x14099d0bc: sub r12, r8
    r12 = t103;

    // 0x14099d0c9: lea rdx, [r12 + rax]
    rdx = t104;

    // 0x14099d0d1: sub r12, rdx
    r12 = v6845;

    // 0x14099d0de: add rsi, r12
    rsi = t105;

    // 0x14099d0e1: imul rsi, r14
    rsi = v6871;

    // 0x14099d0e5: sub r12, rsi
    r12 = t106;

    // 0x14099d0e8: add r12, rax
    r12 = t107;

    // 0x14099d0ef: add rdi, r9
    rdi = t108;

    // 0x14099d0f2: add rdi, r8
    rdi = t109;

    // 0x14099d0f5: add rdi, rdx
    rdi = v6911;

    // 0x14099d0f8: add rdi, rsi
    rdi = t110;

    // 0x14099d0fb: add rdi, r12
    rdi = v6927;

    // 0x14099d108: add rax, rdi
    rax = t111;

    // 0x14099d10b: add rax, qword ptr [rbp - 0x10]
    rax = t112;

    // 0x14099d10f: mov r12, r15
    r12 = v6381;

    // 0x14099d119: pop rbp
    rbp = v2057;

    // 0x1404972c0: mov rsp, r12
    rsp = v6961;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6175;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6199;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6223;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6247;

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
    rax = v6319;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6561;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6596;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6631;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6666;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404972d0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t113;
    *(uint8_t*)0x7fff001fee4e = t114;
    *(uint8_t*)0x7fff001fee4d = t115;
    *(uint8_t*)0x7fff001fee4c = t116;
    *(uint8_t*)0x7fff001fee4b = t117;
    *(uint8_t*)0x7fff001fee4a = t118;
    *(uint8_t*)0x7fff001fee49 = t119;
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
    *(uint8_t*)0x7fff001fee77 = t120;
    *(uint8_t*)0x7fff001fee76 = t121;
    *(uint8_t*)0x7fff001fee75 = t122;
    *(uint8_t*)0x7fff001fee74 = t123;
    *(uint8_t*)0x7fff001fee73 = t124;
    *(uint8_t*)0x7fff001fee72 = t125;
    *(uint8_t*)0x7fff001fee71 = t126;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t127;
    *(uint8_t*)0x7fff001fee96 = t128;
    *(uint8_t*)0x7fff001fee95 = t129;
    *(uint8_t*)0x7fff001fee94 = t130;
    *(uint8_t*)0x7fff001fee93 = t131;
    *(uint8_t*)0x7fff001fee92 = t132;
    *(uint8_t*)0x7fff001fee91 = t133;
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
    *(uint8_t*)0x7fff001feecf = t134;
    *(uint8_t*)0x7fff001feece = t135;
    *(uint8_t*)0x7fff001feecd = t136;
    *(uint8_t*)0x7fff001feecc = t137;
    *(uint8_t*)0x7fff001feecb = t138;
    *(uint8_t*)0x7fff001feeca = t139;
    *(uint8_t*)0x7fff001feec9 = t140;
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
    *(uint8_t*)0x7fff001fee27 = t141;
    *(uint8_t*)0x7fff001fee26 = t142;
    *(uint8_t*)0x7fff001fee25 = t143;
    *(uint8_t*)0x7fff001fee24 = t144;
    *(uint8_t*)0x7fff001fee23 = t145;
    *(uint8_t*)0x7fff001fee22 = t146;
    *(uint8_t*)0x7fff001fee21 = t147;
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
    *(uint8_t*)0x7fff001fef2f = t148;
    *(uint8_t*)0x7fff001fef2e = t149;
    *(uint8_t*)0x7fff001fef2d = t150;
    *(uint8_t*)0x7fff001fef2c = t151;
    *(uint8_t*)0x7fff001fef2b = t152;
    *(uint8_t*)0x7fff001fef2a = t153;
    *(uint8_t*)0x7fff001fef29 = t154;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t155;
    *(uint8_t*)0x7fff001fef3e = t156;
    *(uint8_t*)0x7fff001fef3d = t157;
    *(uint8_t*)0x7fff001fef3c = t158;
    *(uint8_t*)0x7fff001fef3b = t159;
    *(uint8_t*)0x7fff001fef3a = t160;
    *(uint8_t*)0x7fff001fef39 = t161;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t162;
    *(uint8_t*)0x7fff001fef46 = t163;
    *(uint8_t*)0x7fff001fef45 = t164;
    *(uint8_t*)0x7fff001fef44 = t165;
    *(uint8_t*)0x7fff001fef43 = t166;
    *(uint8_t*)0x7fff001fef42 = t167;
    *(uint8_t*)0x7fff001fef41 = t168;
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
    *(uint8_t*)0x7fff001fef67 = t169;
    *(uint8_t*)0x7fff001fef66 = t170;
    *(uint8_t*)0x7fff001fef65 = t171;
    *(uint8_t*)0x7fff001fef64 = t172;
    *(uint8_t*)0x7fff001fef63 = t173;
    *(uint8_t*)0x7fff001fef62 = t174;
    *(uint8_t*)0x7fff001fef61 = t175;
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
    *(uint8_t*)0x7fff001fef97 = t176;
    *(uint8_t*)0x7fff001fef96 = t177;
    *(uint8_t*)0x7fff001fef95 = t178;
    *(uint8_t*)0x7fff001fef94 = t179;
    *(uint8_t*)0x7fff001fef93 = t180;
    *(uint8_t*)0x7fff001fef92 = t181;
    *(uint8_t*)0x7fff001fef91 = t182;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t183;
    *(uint8_t*)0x7fff001fef9e = t184;
    *(uint8_t*)0x7fff001fef9d = t185;
    *(uint8_t*)0x7fff001fef9c = t186;
    *(uint8_t*)0x7fff001fef9b = t187;
    *(uint8_t*)0x7fff001fef9a = t188;
    *(uint8_t*)0x7fff001fef99 = t189;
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
    *(uint8_t*)0x7fff001fefb7 = t190;
    *(uint8_t*)0x7fff001fefb6 = t191;
    *(uint8_t*)0x7fff001fefb5 = t192;
    *(uint8_t*)0x7fff001fefb4 = t193;
    *(uint8_t*)0x7fff001fefb3 = t194;
    *(uint8_t*)0x7fff001fefb2 = t195;
    *(uint8_t*)0x7fff001fefb1 = t196;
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

    // 0x14046301a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400ddd84: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400ddd92: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400ddda7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14099c348: push rbp
    *(uint8_t*)0x7fff001fee37 = t169;
    *(uint8_t*)0x7fff001fee36 = t170;
    *(uint8_t*)0x7fff001fee35 = t171;
    *(uint8_t*)0x7fff001fee34 = t172;
    *(uint8_t*)0x7fff001fee33 = t173;
    *(uint8_t*)0x7fff001fee32 = t174;
    *(uint8_t*)0x7fff001fee31 = t175;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14099c382: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb3582d59097fa615;

    // 0x14099c385: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14099c395: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb3582d59097fa616;

    // 0x14099c39b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2851;

    // 0x14099c3a9: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x14099c3b0: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2879;

    // 0x14099c3d4: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xb9acd58d1cfc812;

    // 0x14099c3da: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2937;

    // 0x14099c420: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x14099c44d: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x14099c46c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3089;

    // 0x14099c4d9: cmp r14, rbx
    *(bytes<0>*)<sym> = v3064;

    // 0x14099c4df: cmp r15, rbx
    *(bytes<0>*)<sym> = v3233;

    // 0x14099c4e5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3283;

    // 0x14099c504: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14099c50d: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14099c52e: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x3f;
    *(uint8_t*)0x7fff001fed2e = 0xcb;
    *(uint8_t*)0x7fff001fed2d = 0xb1;
    *(uint8_t*)0x7fff001fed2c = 0x21;
    *(uint8_t*)0x7fff001fed2b = 0x7c;
    *(uint8_t*)0x7fff001fed2a = 0xee;
    *(uint8_t*)0x7fff001fed29 = 0x65;
    *(uint64_t*)0x7fff001fed28 = v3404;

    // 0x14099c542: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xc0;
    *(uint8_t*)0x7fff001fed1e = 0x34;
    *(uint8_t*)0x7fff001fed1d = 0x4e;
    *(uint8_t*)0x7fff001fed1c = 0xde;
    *(uint8_t*)0x7fff001fed1b = 0x83;
    *(uint8_t*)0x7fff001fed1a = 0x11;
    *(uint8_t*)0x7fff001fed19 = 0x9a;
    *(uint64_t*)0x7fff001fed18 = v3425;

    // 0x14099c54c: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0xef;
    *(uint8_t*)0x7fff001fed26 = 0x4c;
    *(uint8_t*)0x7fff001fed25 = 0x19;
    *(uint8_t*)0x7fff001fed24 = 0xbc;
    *(uint8_t*)0x7fff001fed23 = 0xbb;
    *(uint8_t*)0x7fff001fed22 = 0x9e;
    *(uint8_t*)0x7fff001fed21 = 0x32;
    *(uint64_t*)0x7fff001fed20 = v3444;

    // 0x14099c565: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x96;
    *(uint8_t*)0x7fff001fed5e = 0x68;
    *(uint8_t*)0x7fff001fed5d = 0x4e;
    *(uint8_t*)0x7fff001fed5c = 0x3d;
    *(uint8_t*)0x7fff001fed5b = 0xbd;
    *(uint8_t*)0x7fff001fed5a = 0xe9;
    *(uint8_t*)0x7fff001fed59 = 0x6a;
    *(uint64_t*)0x7fff001fed58 = v3479;

    // 0x14099c570: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t197;
    *(uint8_t*)0x7fff001fed56 = t198;
    *(uint8_t*)0x7fff001fed55 = t199;
    *(uint8_t*)0x7fff001fed54 = t200;
    *(uint8_t*)0x7fff001fed53 = t201;
    *(uint8_t*)0x7fff001fed52 = t202;
    *(uint8_t*)0x7fff001fed51 = t203;
    *(uint64_t*)0x7fff001fed50 = v3492;

    // 0x14099c57b: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v3505;

    // 0x14099c583: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t204;
    *(uint8_t*)0x7fff001fed3e = t205;
    *(uint8_t*)0x7fff001fed3d = t206;
    *(uint8_t*)0x7fff001fed3c = t207;
    *(uint8_t*)0x7fff001fed3b = t208;
    *(uint8_t*)0x7fff001fed3a = t209;
    *(uint8_t*)0x7fff001fed39 = t210;
    *(uint64_t*)0x7fff001fed38 = v3518;

    // 0x14099c598: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v3533;

    // 0x14099c5a6: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t211;
    *(uint8_t*)0x7fff001fedde = t212;
    *(uint8_t*)0x7fff001feddd = t213;
    *(uint8_t*)0x7fff001feddc = t214;
    *(uint8_t*)0x7fff001feddb = t215;
    *(uint8_t*)0x7fff001fedda = t216;
    *(uint8_t*)0x7fff001fedd9 = t217;
    *(uint64_t*)0x7fff001fedd8 = v3546;

    // 0x14099c5b1: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t218;
    *(uint8_t*)0x7fff001fed06 = t219;
    *(uint8_t*)0x7fff001fed05 = t220;
    *(uint8_t*)0x7fff001fed04 = t221;
    *(uint8_t*)0x7fff001fed03 = t222;
    *(uint8_t*)0x7fff001fed02 = t223;
    *(uint8_t*)0x7fff001fed01 = t224;
    *(uint64_t*)0x7fff001fed00 = v3559;

    // 0x14099c5bf: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t225;
    *(uint8_t*)0x7fff001fecfe = t226;
    *(uint8_t*)0x7fff001fecfd = t227;
    *(uint8_t*)0x7fff001fecfc = t228;
    *(uint8_t*)0x7fff001fecfb = t229;
    *(uint8_t*)0x7fff001fecfa = t230;
    *(uint8_t*)0x7fff001fecf9 = t231;
    *(uint64_t*)0x7fff001fecf8 = v3572;

    // 0x14099c5cd: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t232;
    *(uint8_t*)0x7fff001fecf6 = t233;
    *(uint8_t*)0x7fff001fecf5 = t234;
    *(uint8_t*)0x7fff001fecf4 = t235;
    *(uint8_t*)0x7fff001fecf3 = t236;
    *(uint8_t*)0x7fff001fecf2 = t237;
    *(uint8_t*)0x7fff001fecf1 = t238;
    *(uint64_t*)0x7fff001fecf0 = v3585;

    // 0x14099c5db: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x8c;
    *(uint8_t*)0x7fff001fedbe = 0x97;
    *(uint8_t*)0x7fff001fedbd = 0x2;
    *(uint8_t*)0x7fff001fedbc = 0xbd;
    *(uint8_t*)0x7fff001fedbb = 0xc1;
    *(uint8_t*)0x7fff001fedba = 0xb;
    *(uint8_t*)0x7fff001fedb9 = 0xea;
    *(uint64_t*)0x7fff001fedb8 = v3598;

    // 0x14099c5e9: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0xaf;
    *(uint8_t*)0x7fff001ff00e = 0x80;
    *(uint8_t*)0x7fff001ff00d = 0x68;
    *(uint8_t*)0x7fff001ff00c = 0x9b;
    *(uint8_t*)0x7fff001ff00b = 0x3e;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v3469;

    // 0x14099c631: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3681;

    // 0x14099c69a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3788;

    // 0x14099c6c8: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3848;

    // 0x14099c6f6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3908;

    // 0x14099c724: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3968;

    // 0x14099c752: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x74;
    *(uint8_t*)0x7fff001fed4e = 0x66;
    *(uint8_t*)0x7fff001fed4d = 0x99;
    *(uint8_t*)0x7fff001fed4c = 0x55;
    *(uint8_t*)0x7fff001fed4b = 0x5f;
    *(uint8_t*)0x7fff001fed4a = 0x6e;
    *(uint8_t*)0x7fff001fed49 = 0xc8;
    *(uint64_t*)0x7fff001fed48 = v4028;

    // 0x14099c80d: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4091;

    // 0x14099c888: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa8cd6b44dcc9e457;

    // 0x14099c926: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t239;
    *(uint8_t*)0x7fff001fed66 = t240;
    *(uint8_t*)0x7fff001fed65 = t241;
    *(uint8_t*)0x7fff001fed64 = t242;
    *(uint8_t*)0x7fff001fed63 = t243;
    *(uint8_t*)0x7fff001fed62 = t244;
    *(uint8_t*)0x7fff001fed61 = t245;
    *(uint64_t*)0x7fff001fed60 = v4568;

    // 0x14099c944: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t246;
    *(uint8_t*)0x7fff001fed86 = t247;
    *(uint8_t*)0x7fff001fed85 = t248;
    *(uint8_t*)0x7fff001fed84 = t249;
    *(uint8_t*)0x7fff001fed83 = t250;
    *(uint8_t*)0x7fff001fed82 = t251;
    *(uint8_t*)0x7fff001fed81 = t252;
    *(uint64_t*)0x7fff001fed80 = v3531;

    // 0x14099c970: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t253;
    *(uint8_t*)0x7fff001fed6e = t254;
    *(uint8_t*)0x7fff001fed6d = t255;
    *(uint8_t*)0x7fff001fed6c = t256;
    *(uint8_t*)0x7fff001fed6b = t257;
    *(uint8_t*)0x7fff001fed6a = t258;
    *(uint8_t*)0x7fff001fed69 = t259;
    *(uint64_t*)0x7fff001fed68 = v4659;

    // 0x14099c991: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t260;
    *(uint8_t*)0x7fff001fed76 = t261;
    *(uint8_t*)0x7fff001fed75 = t262;
    *(uint8_t*)0x7fff001fed74 = t263;
    *(uint8_t*)0x7fff001fed73 = t264;
    *(uint8_t*)0x7fff001fed72 = t265;
    *(uint8_t*)0x7fff001fed71 = t266;
    *(uint64_t*)0x7fff001fed70 = v4697;

    // 0x14099c9b5: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4744;

    // 0x14099c9f5: and r12d, r14d
    *(bytes<0>*)<sym> = t267;

    // 0x14099ca06: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x96;
    *(uint8_t*)0x7fff001fee0e = 0x68;
    *(uint8_t*)0x7fff001fee0d = 0x4e;
    *(uint8_t*)0x7fff001fee0c = 0x3d;
    *(uint8_t*)0x7fff001fee0b = 0xbd;
    *(uint8_t*)0x7fff001fee0a = 0xe9;
    *(uint8_t*)0x7fff001fee09 = 0x6a;
    *(uint64_t*)0x7fff001fee08 = v4852;

    // 0x14099ca24: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t268;
    *(uint8_t*)0x7fff001fed96 = t269;
    *(uint8_t*)0x7fff001fed95 = t270;
    *(uint8_t*)0x7fff001fed94 = t271;
    *(uint8_t*)0x7fff001fed93 = t272;
    *(uint8_t*)0x7fff001fed92 = t273;
    *(uint8_t*)0x7fff001fed91 = t274;
    *(uint64_t*)0x7fff001fed90 = v4891;

    // 0x14099ca35: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5a8b43ed2c1b80b8;

    // 0x14099ca38: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0xdf;
    *(uint8_t*)0x7fff001fede6 = 0x96;
    *(uint8_t*)0x7fff001fede5 = 0x45;
    *(uint8_t*)0x7fff001fede4 = 0x14;
    *(uint8_t*)0x7fff001fede3 = 0xb0;
    *(uint8_t*)0x7fff001fede2 = 0xd3;
    *(uint8_t*)0x7fff001fede1 = 0x43;
    *(uint64_t*)0x7fff001fede0 = v2809;

    // 0x14099cb04: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5147;

    // 0x14099cb51: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfd437682545a31fb;

    // 0x14099cb86: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5301;

    // 0x14099cb94: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xbe;
    *(uint8_t*)0x7fff001fed7e = 0x97;
    *(uint8_t*)0x7fff001fed7d = 0x8c;
    *(uint8_t*)0x7fff001fed7c = 0x1f;
    *(uint8_t*)0x7fff001fed7b = 0xa8;
    *(uint8_t*)0x7fff001fed7a = 0xb;
    *(uint8_t*)0x7fff001fed79 = 0xa0;
    *(uint64_t*)0x7fff001fed78 = v5330;

    // 0x14099cbb9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t275;
    *(uint8_t*)0x7fff001feda6 = t276;
    *(uint8_t*)0x7fff001feda5 = t277;
    *(uint8_t*)0x7fff001feda4 = t278;
    *(uint8_t*)0x7fff001feda3 = t279;
    *(uint8_t*)0x7fff001feda2 = t280;
    *(uint8_t*)0x7fff001feda1 = t281;
    *(uint64_t*)0x7fff001feda0 = v5380;

    // 0x14099ccc3: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5683;

    // 0x14099cce2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5718;

    // 0x14099ccf8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5735;

    // 0x14099cd0e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5752;

    // 0x14099cd27: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5769;

    // 0x14099cd60: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x64;
    *(uint8_t*)0x7fff001fee06 = 0x61;
    *(uint8_t*)0x7fff001fee05 = 0x27;
    *(uint8_t*)0x7fff001fee04 = 0xcc;
    *(uint8_t*)0x7fff001fee03 = 0x79;
    *(uint8_t*)0x7fff001fee02 = 0x89;
    *(uint8_t*)0x7fff001fee01 = 0xa4;
    *(uint64_t*)0x7fff001fee00 = v5842;

    // 0x14099cda9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
    *(uint64_t*)0x7fff001fee20 = v5950;

    // 0x14099ce73: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6006;

    // 0x14099cf0b: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t289;
    *(uint8_t*)0x7fff001fedde = t290;
    *(uint8_t*)0x7fff001feddd = t291;
    *(uint8_t*)0x7fff001feddc = t292;
    *(uint8_t*)0x7fff001feddb = t293;
    *(uint8_t*)0x7fff001fedda = t294;
    *(uint8_t*)0x7fff001fedd9 = t295;
    *(uint64_t*)0x7fff001fedd8 = v6342;

    // 0x14099cf36: mov qword ptr [r15], r8
    *(uint8_t*)0x7fff001fee47 = t296;
    *(uint8_t*)0x7fff001fee46 = t297;
    *(uint8_t*)0x7fff001fee45 = t298;
    *(uint8_t*)0x7fff001fee44 = t299;
    *(uint8_t*)0x7fff001fee43 = t300;
    *(uint8_t*)0x7fff001fee42 = t301;
    *(uint8_t*)0x7fff001fee41 = t302;
    *(uint64_t*)0x7fff001fee40 = v6383;

    // 0x14099cf39: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t303;
    *(uint8_t*)0x7fff001fee4e = t304;
    *(uint8_t*)0x7fff001fee4d = t305;
    *(uint8_t*)0x7fff001fee4c = t306;
    *(uint8_t*)0x7fff001fee4b = t307;
    *(uint8_t*)0x7fff001fee4a = t308;
    *(uint8_t*)0x7fff001fee49 = t309;
    *(uint64_t*)0x7fff001fee48 = v6175;

    // 0x14099cf3d: mov qword ptr [r15 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t310;
    *(uint8_t*)0x7fff001fee8e = t311;
    *(uint8_t*)0x7fff001fee8d = t312;
    *(uint8_t*)0x7fff001fee8c = t313;
    *(uint8_t*)0x7fff001fee8b = t314;
    *(uint8_t*)0x7fff001fee8a = t315;
    *(uint8_t*)0x7fff001fee89 = t316;
    *(uint64_t*)0x7fff001fee88 = v6199;

    // 0x14099cf41: mov qword ptr [r15 + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t317;
    *(uint8_t*)0x7fff001fee96 = t318;
    *(uint8_t*)0x7fff001fee95 = t319;
    *(uint8_t*)0x7fff001fee94 = t320;
    *(uint8_t*)0x7fff001fee93 = t321;
    *(uint8_t*)0x7fff001fee92 = t322;
    *(uint8_t*)0x7fff001fee91 = t323;
    *(uint64_t*)0x7fff001fee90 = v6223;

    // 0x14099cf45: mov qword ptr [r15 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t324;
    *(uint8_t*)0x7fff001feece = t325;
    *(uint8_t*)0x7fff001feecd = t326;
    *(uint8_t*)0x7fff001feecc = t327;
    *(uint8_t*)0x7fff001feecb = t328;
    *(uint8_t*)0x7fff001feeca = t329;
    *(uint8_t*)0x7fff001feec9 = t330;
    *(uint64_t*)0x7fff001feec8 = v6247;

    // 0x14099cf4c: mov qword ptr [r15 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t331;
    *(uint8_t*)0x7fff001fef36 = t332;
    *(uint8_t*)0x7fff001fef35 = t333;
    *(uint8_t*)0x7fff001fef34 = t334;
    *(uint8_t*)0x7fff001fef33 = t335;
    *(uint8_t*)0x7fff001fef32 = t336;
    *(uint8_t*)0x7fff001fef31 = t337;
    *(uint64_t*)0x7fff001fef30 = v6319;

    // 0x14099cfc1: movzx esi, sil
    *(bytes<0>*)<sym> = t338;
    *(bytes<0>*)<sym> = t339;

    // 0x14099cfd1: mov qword ptr [r15 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t340;
    *(uint8_t*)0x7fff001fef46 = t341;
    *(uint8_t*)0x7fff001fef45 = t342;
    *(uint8_t*)0x7fff001fef44 = t343;
    *(uint8_t*)0x7fff001fef43 = t344;
    *(uint8_t*)0x7fff001fef42 = t345;
    *(uint8_t*)0x7fff001fef41 = t346;
    *(uint64_t*)0x7fff001fef40 = v6561;

    // 0x14099cff0: mov qword ptr [r15 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t347;
    *(uint8_t*)0x7fff001fef66 = t348;
    *(uint8_t*)0x7fff001fef65 = t349;
    *(uint8_t*)0x7fff001fef64 = t350;
    *(uint8_t*)0x7fff001fef63 = t351;
    *(uint8_t*)0x7fff001fef62 = t352;
    *(uint8_t*)0x7fff001fef61 = t353;
    *(uint64_t*)0x7fff001fef60 = v6596;

    // 0x14099d00f: mov qword ptr [r15 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t354;
    *(uint8_t*)0x7fff001fef96 = t355;
    *(uint8_t*)0x7fff001fef95 = t356;
    *(uint8_t*)0x7fff001fef94 = t357;
    *(uint8_t*)0x7fff001fef93 = t358;
    *(uint8_t*)0x7fff001fef92 = t359;
    *(uint8_t*)0x7fff001fef91 = t360;
    *(uint64_t*)0x7fff001fef90 = v6631;

    // 0x14099d02b: mov qword ptr [r15 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t361;
    *(uint8_t*)0x7fff001fef9e = t362;
    *(uint8_t*)0x7fff001fef9d = t363;
    *(uint8_t*)0x7fff001fef9c = t364;
    *(uint8_t*)0x7fff001fef9b = t365;
    *(uint8_t*)0x7fff001fef9a = t366;
    *(uint8_t*)0x7fff001fef99 = t367;
    *(uint64_t*)0x7fff001fef98 = v6666;

    // 0x14099d074: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x5b;
    *(uint8_t*)0x7fff001fefde = 0xfa;
    *(uint8_t*)0x7fff001fefdd = 0xdb;
    *(uint8_t*)0x7fff001fefdc = 0xf2;
    *(uint8_t*)0x7fff001fefdb = 0xe7;
    *(uint8_t*)0x7fff001fefda = 0xd6;
    *(uint8_t*)0x7fff001fefd9 = 0x39;
    *(uint64_t*)0x7fff001fefd8 = v6765;

    // 0x14099d096: mov qword ptr [r15 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xbf;
    *(uint8_t*)0x7fff001fefe6 = 0xb9;
    *(uint8_t*)0x7fff001fefe5 = 0xcf;
    *(uint8_t*)0x7fff001fefe4 = 0xde;
    *(uint8_t*)0x7fff001fefe3 = 0x84;
    *(uint8_t*)0x7fff001fefe2 = 0xd1;
    *(uint8_t*)0x7fff001fefe1 = 0x8a;
    *(uint64_t*)0x7fff001fefe0 = v6795;

    // 0x14099d0b5: mov qword ptr [r15 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3e;
    *(uint8_t*)0x7fff001fefe9 = 0x88;
    *(uint64_t*)0x7fff001fefe8 = v6826;

    // 0x1404972c3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x72;
    *(uint64_t*)0x7fff001fee38 = 0x1404972c8;

    // 0x1404972d0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x72;
    *(uint64_t*)0x7fff001feff8 = 0x1404972d4;

    // 0xaf80689b3eafcd1d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t368;
    *(uint8_t*)0xaf80689b3eafcd1d = t368;

    // 0xaf80689b3eafcd1f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t369;
    *(uint8_t*)0xaf80689b3eafcd1d = t369;

    // 0xaf80689b3eafcd21: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t370;
    *(uint8_t*)0xaf80689b3eafcd1d = t370;

    // 0xaf80689b3eafcd23: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t371;
    *(uint8_t*)0xaf80689b3eafcd1d = t371;

    // 0xaf80689b3eafcd25: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t372;
    *(uint8_t*)0xaf80689b3eafcd1d = t372;

    // 0xaf80689b3eafcd27: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t373;
    *(uint8_t*)0xaf80689b3eafcd1d = t373;

    // 0xaf80689b3eafcd29: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t374;
    *(uint8_t*)0xaf80689b3eafcd1d = t374;

    // 0xaf80689b3eafcd2b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t375;
    *(uint8_t*)0xaf80689b3eafcd1d = t375;

    // 0xaf80689b3eafcd2d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t376;
    *(uint8_t*)0xaf80689b3eafcd1d = t376;

    // 0xaf80689b3eafcd2f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t377;
    *(uint8_t*)0xaf80689b3eafcd1d = t377;

    // 0xaf80689b3eafcd31: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t378;
    *(uint8_t*)0xaf80689b3eafcd1d = t378;

    // 0xaf80689b3eafcd33: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t379;
    *(uint8_t*)0xaf80689b3eafcd1d = t379;

    // 0xaf80689b3eafcd35: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t380;
    *(uint8_t*)0xaf80689b3eafcd1d = t380;

    // 0xaf80689b3eafcd37: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t381;
    *(uint8_t*)0xaf80689b3eafcd1d = t381;

    // 0xaf80689b3eafcd39: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t382;
    *(uint8_t*)0xaf80689b3eafcd1d = t382;

    // 0xaf80689b3eafcd3b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t383;
    *(uint8_t*)0xaf80689b3eafcd1d = t383;

    // 0xaf80689b3eafcd3d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t384;
    *(uint8_t*)0xaf80689b3eafcd1d = t384;

    // 0xaf80689b3eafcd3f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t385;
    *(uint8_t*)0xaf80689b3eafcd1d = t385;

    // 0xaf80689b3eafcd41: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t386;
    *(uint8_t*)0xaf80689b3eafcd1d = t386;

    // 0xaf80689b3eafcd43: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t387;
    *(uint8_t*)0xaf80689b3eafcd1d = t387;

    // 0xaf80689b3eafcd45: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t388;
    *(uint8_t*)0xaf80689b3eafcd1d = t388;

    // 0xaf80689b3eafcd47: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t389;
    *(uint8_t*)0xaf80689b3eafcd1d = t389;

    // 0xaf80689b3eafcd49: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t390;
    *(uint8_t*)0xaf80689b3eafcd1d = t390;

    // 0xaf80689b3eafcd4b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t391;
    *(uint8_t*)0xaf80689b3eafcd1d = t391;

    // 0xaf80689b3eafcd4d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t392;
    *(uint8_t*)0xaf80689b3eafcd1d = t392;

    // 0xaf80689b3eafcd4f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t393;
    *(uint8_t*)0xaf80689b3eafcd1d = t393;

    // 0xaf80689b3eafcd51: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t394;
    *(uint8_t*)0xaf80689b3eafcd1d = t394;

    // 0xaf80689b3eafcd53: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t395;
    *(uint8_t*)0xaf80689b3eafcd1d = t395;

    // 0xaf80689b3eafcd55: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t396;
    *(uint8_t*)0xaf80689b3eafcd1d = t396;

    // 0xaf80689b3eafcd57: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t397;
    *(uint8_t*)0xaf80689b3eafcd1d = t397;

    // 0xaf80689b3eafcd59: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t398;
    *(uint8_t*)0xaf80689b3eafcd1d = t398;

    // 0xaf80689b3eafcd5b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t399;
    *(uint8_t*)0xaf80689b3eafcd1d = t399;

    // 0xaf80689b3eafcd5d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t400;
    *(uint8_t*)0xaf80689b3eafcd1d = t400;

    // 0xaf80689b3eafcd5f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t401;
    *(uint8_t*)0xaf80689b3eafcd1d = t401;

    // 0xaf80689b3eafcd61: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t402;
    *(uint8_t*)0xaf80689b3eafcd1d = t402;

    // 0xaf80689b3eafcd63: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t403;
    *(uint8_t*)0xaf80689b3eafcd1d = t403;

    // 0xaf80689b3eafcd65: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t404;
    *(uint8_t*)0xaf80689b3eafcd1d = t404;

    // 0xaf80689b3eafcd67: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t405;
    *(uint8_t*)0xaf80689b3eafcd1d = t405;

    // 0xaf80689b3eafcd69: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t406;
    *(uint8_t*)0xaf80689b3eafcd1d = t406;

    // 0xaf80689b3eafcd6b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t407;
    *(uint8_t*)0xaf80689b3eafcd1d = t407;

    // 0xaf80689b3eafcd6d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t408;
    *(uint8_t*)0xaf80689b3eafcd1d = t408;

    // 0xaf80689b3eafcd6f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t409;
    *(uint8_t*)0xaf80689b3eafcd1d = t409;

    // 0xaf80689b3eafcd71: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t410;
    *(uint8_t*)0xaf80689b3eafcd1d = t410;
```
