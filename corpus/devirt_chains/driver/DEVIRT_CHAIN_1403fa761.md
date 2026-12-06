# Devirtualized pseudocode — chain driver_1403fa761

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fa761` |
| seed | `0xc8ce7bfee640703f` |
| insns_emulated | `3576` |
| expected_insns | `921` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc255d063594a0a74` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 898 |
| raw mem_writes | 6285 |
| stmts after lifting | 2135 |
| constant-only writes before fold | 1218 |
| constant-only writes after fold  | 1218 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 592 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x590a58b1401dbed
   rdx = 0xc255d0635949f668
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xc255d063594a0a76
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2853)
    t2 = (v2865 + v2855)
    t3 = (v2880 + v2872)
    t4 = (v2958 + v2855)
    t5 = (v2965 - v2890)
    t6 = (v2981 + v2973)
    t7 = (0xfffffffffffffec8 + (v2782 + v2995))
    t8 = -(v2995)
    t9 = (v4320 ^ v4318)
   t10 = (v4322 * v4318)
   t11 = (v4333 >> 0x3c)
   t12 = (v4342 >> 0x20)
   t13 = (v4344 >> (zext<64>(extract<7:0>(v4335)) & 0x3f))
   t14 = (v4351 ^ v4329)
   t15 = (v4366 * v4318)
   t16 = (v4379 ^ v4377)
   t17 = (v4381 * v4377)
   t18 = (v4392 >> 0x3c)
   t19 = (v4401 >> 0x20)
   t20 = (v4403 >> (zext<64>(extract<7:0>(v4394)) & 0x3f))
   t21 = (v4410 ^ v4388)
   t22 = (v4417 * v4377)
   t23 = (v4373 ^ v4424)
   t24 = (v4435 ^ v4428)
   t25 = (v4446 ^ v4444)
   t26 = (v4448 * v4444)
   t27 = (v4459 >> 0x3c)
   t28 = (v4468 >> 0x20)
   t29 = (v4470 >> (zext<64>(extract<7:0>(v4461)) & 0x3f))
   t30 = (v4477 ^ v4455)
   t31 = (v4484 * v4444)
   t32 = (v4491 ^ v4424)
   t33 = (v4504 ^ v4502)
   t34 = (v4506 * v4502)
   t35 = (v4517 >> 0x3c)
   t36 = (v4526 >> 0x20)
   t37 = (v4528 >> (zext<64>(extract<7:0>(v4519)) & 0x3f))
   t38 = (v4542 ^ v4495)
   t39 = (v4544 | v4437)
   t40 = (v4535 ^ v4513)
   t41 = (v4558 * v4502)
   t42 = (v4565 ^ v4424)
   t43 = (v4576 ^ v4569)
   t44 = (v4578 | v4551)
   t45 = concat(0x0, ((v4628 == 1) ? 0x1 : 0x0))
   t46 = (v3075 ^ v4652)
   t47 = (v4654 * v4652)
   t48 = (v4665 >> 0x3c)
   t49 = (v4674 >> 0x20)
   t50 = (v4676 >> (zext<64>(extract<7:0>(v4667)) & 0x3f))
   t51 = (v4683 ^ v4661)
   t52 = (v4690 * v4652)
   t53 = (v4697 ^ v4424)
   t54 = (v4719 - v4358)
   t55 = (v4737 + v4729)
   t56 = (v4751 ^ v4747)
   t57 = (v4753 * v4747)
   t58 = (v4764 >> 0x3c)
   t59 = (v4773 >> 0x20)
   t60 = (v4775 >> (zext<64>(extract<7:0>(v4766)) & 0x3f))
   t61 = (v4791 ^ v4789)
   t62 = (v4793 * v4789)
   t63 = (v4804 >> 0x3c)
   t64 = (v4813 >> 0x20)
   t65 = (v4815 >> (zext<64>(extract<7:0>(v4806)) & 0x3f))
   t66 = (v4782 ^ v4760)
   t67 = (v4829 * v4747)
   t68 = (v4822 ^ v4800)
   t69 = (v4840 * v4789)
   t70 = (v4836 ^ v4847)
   t71 = (v4858 ^ v4851)
   t72 = (v4871 ^ v4867)
   t73 = (v4873 * v4867)
   t74 = (v4884 >> 0x3c)
   t75 = (v4893 >> 0x20)
   t76 = (v4895 >> (zext<64>(extract<7:0>(v4886)) & 0x3f))
   t77 = (v4902 ^ v4880)
   t78 = (v4909 * v4867)
   t79 = (v4916 ^ v4847)
   t80 = (v4927 ^ v4920)
   t81 = (v4929 | v4860)
   t82 = concat(0x0, ((v4993 == 1) ? 0x1 : 0x0))
   t83 = (v5006 ^ v5004)
   t84 = (v5010 * v5004)
   t85 = (v5021 >> 0x3c)
   t86 = (v5030 >> 0x20)
   t87 = (v5032 >> (zext<64>(extract<7:0>(v5023)) & 0x3f))
   t88 = (v5039 ^ v5017)
   t89 = (v5046 * v5004)
   t90 = (v5053 ^ v4847)
   t91 = concat(0x0, ((v5079 == 1) ? 0x1 : 0x0))
   t92 = (v5087 ^ v5085)
   t93 = (v5089 * v5085)
   t94 = (v5100 >> 0x3c)
   t95 = (v5109 >> 0x20)
   t96 = (v5111 >> (zext<64>(extract<7:0>(v5102)) & 0x3f))
   t97 = (v5118 ^ v5096)
   t98 = (v5145 * v5085)
   t99 = (v5152 ^ v4847)
  t100 = (v5174 - v4358)
  t101 = (v5208 + v5200)
  t102 = (v5278 ^ v3131)
  t103 = (v5304 - v5286)
  t104 = (v5346 - v5318)
  t105 = (v5356 + v5318)
  t106 = (v5832 * v5824)
  t107 = (v5817 - v5934)
  t108 = (v5828 - v5934)
  t109 = (v5834 - v5934)
  t110 = (v6035 + v6044)
  t111 = (v6054 + v6046)
  t112 = (v6064 - v6046)
  t113 = (v6074 + v6066)
  t114 = (v6084 + v6056)
  t115 = (v6056 - v6107)
  t116 = (v6123 * v6044)
  t117 = (v6125 - v6107)
  t118 = (v6145 + v6137)
  t119 = (v6121 * v6107)
  t120 = (v6374 - v6389)
  t121 = (v6385 - v6389)
  t122 = (v6381 * v6389)
  t123 = (v6562 - v6564)
  t124 = (v6581 + v6564)
  t125 = (v6609 * v6611)
  t126 = concat(extract<63:8>(v6728), 0x1)
  t127 = concat(extract<63:8>(v6728), 0x0)
  t128 = (v6904 * v6646)
  t129 = (v6929 - v6927)
  t130 = (v6939 + v6931)
  t131 = (v7060 - v7058)
  t132 = -(v7058)
  t133 = (v7098 + v7094)
  t134 = (v7106 - v7094)
  t135 = (v7258 - v7236)
  t136 = (v7278 + v7276)
  t137 = (v7565 * v7563)
  t138 = (v7571 >> 0x20)
  t139 = (v7580 >> 0x3c)
  t140 = (v7573 >> (zext<64>(extract<7:0>(v7582)) & 0x3f))
  t141 = (v7589 ^ v7567)
  t142 = (v7596 * v7563)
  t143 = (v7603 ^ v7507)
  t144 = concat(extract<63:8>(v7501), 0x0)
  t145 = (v7618 * v7607)
  t146 = (v7624 ^ v7507)
  t147 = (v7626 ^ v7620)
  t148 = (v7640 * v7607)
  t149 = (v7646 - v7642)
  t150 = extract<63:56>(v2048)
  t151 = extract<55:48>(v2048)
  t152 = extract<47:40>(v2048)
  t153 = extract<39:32>(v2048)
  t154 = extract<31:24>(v2048)
  t155 = extract<23:16>(v2048)
  t156 = extract<15:8>(v2048)
  t157 = extract<63:56>(v2050)
  t158 = extract<55:48>(v2050)
  t159 = extract<47:40>(v2050)
  t160 = extract<39:32>(v2050)
  t161 = extract<31:24>(v2050)
  t162 = extract<23:16>(v2050)
  t163 = extract<15:8>(v2050)
  t164 = extract<63:56>(v2054)
  t165 = extract<55:48>(v2054)
  t166 = extract<47:40>(v2054)
  t167 = extract<39:32>(v2054)
  t168 = extract<31:24>(v2054)
  t169 = extract<23:16>(v2054)
  t170 = extract<15:8>(v2054)
  t171 = extract<63:56>(v2058)
  t172 = extract<55:48>(v2058)
  t173 = extract<47:40>(v2058)
  t174 = extract<39:32>(v2058)
  t175 = extract<31:24>(v2058)
  t176 = extract<23:16>(v2058)
  t177 = extract<15:8>(v2058)
  t178 = extract<63:56>(v2056)
  t179 = extract<55:48>(v2056)
  t180 = extract<47:40>(v2056)
  t181 = extract<39:32>(v2056)
  t182 = extract<31:24>(v2056)
  t183 = extract<23:16>(v2056)
  t184 = extract<15:8>(v2056)
  t185 = extract<63:56>(v2051)
  t186 = extract<55:48>(v2051)
  t187 = extract<47:40>(v2051)
  t188 = extract<39:32>(v2051)
  t189 = extract<31:24>(v2051)
  t190 = extract<23:16>(v2051)
  t191 = extract<15:8>(v2051)
  t192 = extract<63:56>(v2053)
  t193 = extract<55:48>(v2053)
  t194 = extract<47:40>(v2053)
  t195 = extract<39:32>(v2053)
  t196 = extract<31:24>(v2053)
  t197 = extract<23:16>(v2053)
  t198 = extract<15:8>(v2053)
  t199 = extract<63:56>(v2055)
  t200 = extract<55:48>(v2055)
  t201 = extract<47:40>(v2055)
  t202 = extract<39:32>(v2055)
  t203 = extract<31:24>(v2055)
  t204 = extract<23:16>(v2055)
  t205 = extract<15:8>(v2055)
  t206 = extract<63:56>(v2057)
  t207 = extract<55:48>(v2057)
  t208 = extract<47:40>(v2057)
  t209 = extract<39:32>(v2057)
  t210 = extract<31:24>(v2057)
  t211 = extract<23:16>(v2057)
  t212 = extract<15:8>(v2057)
  t213 = extract<63:56>(v2403)
  t214 = extract<55:48>(v2403)
  t215 = extract<47:40>(v2403)
  t216 = extract<39:32>(v2403)
  t217 = extract<31:24>(v2403)
  t218 = extract<23:16>(v2403)
  t219 = extract<15:8>(v2403)
  t220 = extract<63:56>(v2059)
  t221 = extract<55:48>(v2059)
  t222 = extract<47:40>(v2059)
  t223 = extract<39:32>(v2059)
  t224 = extract<31:24>(v2059)
  t225 = extract<23:16>(v2059)
  t226 = extract<15:8>(v2059)
  t227 = extract<63:56>(v2049)
  t228 = extract<55:48>(v2049)
  t229 = extract<47:40>(v2049)
  t230 = extract<39:32>(v2049)
  t231 = extract<31:24>(v2049)
  t232 = extract<23:16>(v2049)
  t233 = extract<15:8>(v2049)
  t234 = extract<63:56>(v2805)
  t235 = extract<55:48>(v2805)
  t236 = extract<47:40>(v2805)
  t237 = extract<39:32>(v2805)
  t238 = extract<31:24>(v2805)
  t239 = extract<23:16>(v2805)
  t240 = extract<15:8>(v2805)
  t241 = extract<63:56>(v2943)
  t242 = extract<55:48>(v2943)
  t243 = extract<47:40>(v2943)
  t244 = extract<39:32>(v2943)
  t245 = extract<31:24>(v2943)
  t246 = extract<23:16>(v2943)
  t247 = extract<15:8>(v2943)
  t248 = extract<63:56>(v3047)
  t249 = extract<55:48>(v3047)
  t250 = extract<47:40>(v3047)
  t251 = extract<39:32>(v3047)
  t252 = extract<31:24>(v3047)
  t253 = extract<23:16>(v3047)
  t254 = extract<15:8>(v3047)
  t255 = extract<63:56>(v3062)
  t256 = extract<55:48>(v3062)
  t257 = extract<47:40>(v3062)
  t258 = extract<39:32>(v3062)
  t259 = extract<31:24>(v3062)
  t260 = extract<23:16>(v3062)
  t261 = extract<15:8>(v3062)
  t262 = extract<63:56>(v3092)
  t263 = extract<55:48>(v3092)
  t264 = extract<47:40>(v3092)
  t265 = extract<39:32>(v3092)
  t266 = extract<31:24>(v3092)
  t267 = extract<23:16>(v3092)
  t268 = extract<15:8>(v3092)
  t269 = extract<63:56>(v3118)
  t270 = extract<55:48>(v3118)
  t271 = extract<47:40>(v3118)
  t272 = extract<39:32>(v3118)
  t273 = extract<31:24>(v3118)
  t274 = extract<23:16>(v3118)
  t275 = extract<15:8>(v3118)
  t276 = extract<63:56>(v3131)
  t277 = extract<55:48>(v3131)
  t278 = extract<47:40>(v3131)
  t279 = extract<39:32>(v3131)
  t280 = extract<31:24>(v3131)
  t281 = extract<23:16>(v3131)
  t282 = extract<15:8>(v3131)
  t283 = extract<63:56>(v3144)
  t284 = extract<55:48>(v3144)
  t285 = extract<47:40>(v3144)
  t286 = extract<39:32>(v3144)
  t287 = extract<31:24>(v3144)
  t288 = extract<23:16>(v3144)
  t289 = extract<15:8>(v3144)
  t290 = extract<63:56>(v3157)
  t291 = extract<55:48>(v3157)
  t292 = extract<47:40>(v3157)
  t293 = extract<39:32>(v3157)
  t294 = extract<31:24>(v3157)
  t295 = extract<23:16>(v3157)
  t296 = extract<15:8>(v3157)
  t297 = extract<63:56>(v4701)
  t298 = extract<55:48>(v4701)
  t299 = extract<47:40>(v4701)
  t300 = extract<39:32>(v4701)
  t301 = extract<31:24>(v4701)
  t302 = extract<23:16>(v4701)
  t303 = extract<15:8>(v4701)
  t304 = (v5057 - v5064)
  t305 = extract<63:56>(v5156)
  t306 = extract<55:48>(v5156)
  t307 = extract<47:40>(v5156)
  t308 = extract<39:32>(v5156)
  t309 = extract<31:24>(v5156)
  t310 = extract<23:16>(v5156)
  t311 = extract<15:8>(v5156)
  t312 = extract<63:56>(v5286)
  t313 = extract<55:48>(v5286)
  t314 = extract<47:40>(v5286)
  t315 = extract<39:32>(v5286)
  t316 = extract<31:24>(v5286)
  t317 = extract<23:16>(v5286)
  t318 = extract<15:8>(v5286)
  t319 = extract<63:56>(v5360)
  t320 = extract<55:48>(v5360)
  t321 = extract<47:40>(v5360)
  t322 = extract<39:32>(v5360)
  t323 = extract<31:24>(v5360)
  t324 = extract<23:16>(v5360)
  t325 = extract<15:8>(v5360)
  t326 = extract<63:56>(v6014)
  t327 = extract<55:48>(v6014)
  t328 = extract<47:40>(v6014)
  t329 = extract<39:32>(v6014)
  t330 = extract<31:24>(v6014)
  t331 = extract<23:16>(v6014)
  t332 = extract<15:8>(v6014)
  t333 = extract<63:56>(v6088)
  t334 = extract<55:48>(v6088)
  t335 = extract<47:40>(v6088)
  t336 = extract<39:32>(v6088)
  t337 = extract<31:24>(v6088)
  t338 = extract<23:16>(v6088)
  t339 = extract<15:8>(v6088)
  t340 = extract<63:56>(v6691)
  t341 = extract<55:48>(v6691)
  t342 = extract<47:40>(v6691)
  t343 = extract<39:32>(v6691)
  t344 = extract<31:24>(v6691)
  t345 = extract<23:16>(v6691)
  t346 = extract<15:8>(v6691)
  t347 = extract<63:56>(v6195)
  t348 = extract<55:48>(v6195)
  t349 = extract<47:40>(v6195)
  t350 = extract<39:32>(v6195)
  t351 = extract<31:24>(v6195)
  t352 = extract<23:16>(v6195)
  t353 = extract<15:8>(v6195)
  t354 = extract<63:56>(v6728)
  t355 = extract<55:48>(v6728)
  t356 = extract<47:40>(v6728)
  t357 = extract<39:32>(v6728)
  t358 = extract<31:24>(v6728)
  t359 = extract<23:16>(v6728)
  t360 = extract<15:8>(v6728)
  t361 = extract<63:56>(v6474)
  t362 = extract<55:48>(v6474)
  t363 = extract<47:40>(v6474)
  t364 = extract<39:32>(v6474)
  t365 = extract<31:24>(v6474)
  t366 = extract<23:16>(v6474)
  t367 = extract<15:8>(v6474)
  t368 = extract<63:56>(v6585)
  t369 = extract<55:48>(v6585)
  t370 = extract<47:40>(v6585)
  t371 = extract<39:32>(v6585)
  t372 = extract<31:24>(v6585)
  t373 = extract<23:16>(v6585)
  t374 = extract<15:8>(v6585)
  t375 = extract<63:56>(v6638)
  t376 = extract<55:48>(v6638)
  t377 = extract<47:40>(v6638)
  t378 = extract<39:32>(v6638)
  t379 = extract<31:24>(v6638)
  t380 = extract<23:16>(v6638)
  t381 = extract<15:8>(v6638)
  t382 = extract<63:56>(v6621)
  t383 = extract<55:48>(v6621)
  t384 = extract<47:40>(v6621)
  t385 = extract<39:32>(v6621)
  t386 = extract<31:24>(v6621)
  t387 = extract<23:16>(v6621)
  t388 = extract<15:8>(v6621)
  t389 = extract<63:56>(v7134)
  t390 = extract<55:48>(v7134)
  t391 = extract<47:40>(v7134)
  t392 = extract<39:32>(v7134)
  t393 = extract<31:24>(v7134)
  t394 = extract<23:16>(v7134)
  t395 = extract<15:8>(v7134)
  t396 = extract<63:56>(v7471)
  t397 = extract<55:48>(v7471)
  t398 = extract<47:40>(v7471)
  t399 = extract<39:32>(v7471)
  t400 = extract<31:24>(v7471)
  t401 = extract<23:16>(v7471)
  t402 = extract<15:8>(v7471)
  t403 = extract<63:56>(v7501)
  t404 = extract<55:48>(v7501)
  t405 = extract<47:40>(v7501)
  t406 = extract<39:32>(v7501)
  t407 = extract<31:24>(v7501)
  t408 = extract<23:16>(v7501)
  t409 = extract<15:8>(v7501)
  t410 = extract<7:0>(v7642)
  t411 = (0x2 * extract<7:0>(v7642))
  t412 = (0x3 * extract<7:0>(v7642))
  t413 = (0x4 * extract<7:0>(v7642))
  t414 = (0x5 * extract<7:0>(v7642))
  t415 = (0x6 * extract<7:0>(v7642))
  t416 = (0x7 * extract<7:0>(v7642))
  t417 = (0x8 * extract<7:0>(v7642))
  t418 = (0x9 * extract<7:0>(v7642))
  t419 = (0xa * extract<7:0>(v7642))
  t420 = (0xb * extract<7:0>(v7642))
  t421 = (0xc * extract<7:0>(v7642))
  t422 = (0xd * extract<7:0>(v7642))
  t423 = (0xe * extract<7:0>(v7642))
  t424 = (0xf * extract<7:0>(v7642))
  t425 = (0x10 * extract<7:0>(v7642))
  t426 = (0x11 * extract<7:0>(v7642))
  t427 = (0x12 * extract<7:0>(v7642))
  t428 = (0x13 * extract<7:0>(v7642))
  t429 = (0x14 * extract<7:0>(v7642))
  t430 = (0x15 * extract<7:0>(v7642))
  t431 = (0x16 * extract<7:0>(v7642))
  t432 = (0x17 * extract<7:0>(v7642))
  t433 = (0x18 * extract<7:0>(v7642))
  t434 = (0x19 * extract<7:0>(v7642))
  t435 = (0x1a * extract<7:0>(v7642))
  t436 = (0x1b * extract<7:0>(v7642))
  t437 = (0x1c * extract<7:0>(v7642))
  t438 = (0x1d * extract<7:0>(v7642))
  t439 = (0x1e * extract<7:0>(v7642))
  t440 = (0x1f * extract<7:0>(v7642))
  t441 = (0x20 * extract<7:0>(v7642))
  t442 = (0x21 * extract<7:0>(v7642))
  t443 = (0x22 * extract<7:0>(v7642))
  t444 = (0x23 * extract<7:0>(v7642))
  t445 = (0x24 * extract<7:0>(v7642))
  t446 = (0x25 * extract<7:0>(v7642))
  t447 = (0x26 * extract<7:0>(v7642))
  t448 = (0x27 * extract<7:0>(v7642))
  t449 = (0x28 * extract<7:0>(v7642))
  t450 = (0x29 * extract<7:0>(v7642))
  t451 = (0x2a * extract<7:0>(v7642))
  t452 = (0x2b * extract<7:0>(v7642))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f0b6f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407ee88c: mov rbp, rsp
    rbp = v2770;

    // 0x1407ee896: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1407ee8a1: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1407ee8b0: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1407ee8e3: sub rdi, rcx
    rdi = t1;

    // 0x1407ee8f3: add rdx, rdi
    rdx = t2;

    // 0x1407ee900: add rax, rdx
    rax = t3;

    // 0x1407ee903: imul rax, rsi
    rax = v2882;

    // 0x1407ee931: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x1407ee947: add r8, rdi
    r8 = t4;

    // 0x1407ee94a: sub r8, rax
    r8 = t5;

    // 0x1407ee957: add rdi, r8
    rdi = t6;

    // 0x1407ee95e: add rdi, rax
    rdi = v2890;

    // 0x1407ee971: lea r8, [rbp + rdi - 0x138]
    r8 = t7;

    // 0x1407ee97d: neg rdi
    rdi = t8;

    // 0x1407ee988: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1407ee996: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1407ee99f: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x1407ee9a7: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1407ee9af: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x1407ee9be: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1407ee9ca: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1407ee9d6: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x1407ee9e5: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x1407ee9f4: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1407eea00: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x1407eea44: imul rdi, rsi
    rdi = v3211;

    // 0x1407eea76: sub rcx, r10
    rcx = v3262;

    // 0x1407eea8c: add rdi, r10
    rdi = v3307;

    // 0x1407eea93: add rdi, r8
    rdi = v3315;

    // 0x1407eeac4: imul r10, rsi
    r10 = v3374;

    // 0x1407eeaff: add r8, r11
    r8 = v3439;

    // 0x1407eeb1a: mov r10, r15
    r10 = v3060;

    // 0x1407eeb24: mov rcx, r10
    rcx = v3483;

    // 0x1407eeb2b: mov r14, r10
    r14 = v3483;

    // 0x1407eeb3f: mov rbx, r15
    rbx = v3060;

    // 0x1407eeb49: mov rcx, rbx
    rcx = v3523;

    // 0x1407eeb50: mov r8, rbx
    r8 = v3523;

    // 0x1407eeb72: mov r11, r15
    r11 = v3060;

    // 0x1407eeb7c: mov rcx, r11
    rcx = v3585;

    // 0x1407eeb83: mov rdi, r11
    rdi = v3585;

    // 0x1407eeba1: mov r11, r15
    r11 = v3060;

    // 0x1407eebaf: mov rcx, r11
    rcx = v3654;

    // 0x1407eebb6: mov rbx, r11
    rbx = v3654;

    // 0x1407eec0d: mov r11, r15
    r11 = v3060;

    // 0x1407eec17: mov rcx, r11
    rcx = v3774;

    // 0x1407eec1e: mov r14, r11
    r14 = v3774;

    // 0x1407eec5a: mov r14, qword ptr [rbp - 0x48]
    r14 = v3105;

    // 0x1407eec5e: mov r11, r14
    r11 = v3855;

    // 0x1407eec61: xor r11, r10
    r11 = v3853;

    // 0x1407eec68: mov rcx, r11
    rcx = v3866;

    // 0x1407eec6f: mov r8, r11
    r8 = v3866;

    // 0x1407eec79: mov rbx, r14
    rbx = v3855;

    // 0x1407eec7c: mov r12, r14
    r12 = v3855;

    // 0x1407eec89: xor rbx, r14
    rbx = v3899;

    // 0x1407eec90: mov rcx, rbx
    rcx = v3908;

    // 0x1407eec97: mov r15, rbx
    r15 = v3908;

    // 0x1407eecbf: mov r14, rcx
    r14 = v3968;

    // 0x1407eecc9: mov r15, r12
    r15 = v3897;

    // 0x1407eeccc: mov r10, r12
    r10 = v3897;

    // 0x1407eecd9: xor r10, r11
    r10 = v3992;

    // 0x1407eece0: mov rcx, r10
    rcx = v4001;

    // 0x1407eece7: mov rbx, r10
    rbx = v4001;

    // 0x1407eed15: mov r12, qword ptr [rbp - 0x40]
    r12 = v2818;

    // 0x1407eed26: sub r10, rdi
    r10 = v4083;

    // 0x1407eed33: imul r10, rax
    r10 = v4085;

    // 0x1407eed37: mov rcx, r14
    rcx = v3975;

    // 0x1407eed43: mov rsi, r15
    rsi = v3988;

    // 0x1407eed50: xor rsi, r11
    rsi = v4130;

    // 0x1407eed57: mov rcx, rsi
    rcx = v4139;

    // 0x1407eed5e: mov r14, rsi
    r14 = v4139;

    // 0x1407eed9a: mov rsi, r15
    rsi = v3988;

    // 0x1407eeda7: xor rsi, r11
    rsi = v4232;

    // 0x1407eedae: mov rcx, rsi
    rcx = v4241;

    // 0x1407eedb5: mov rbx, rsi
    rbx = v4241;

    // 0x1407eedbc: shr rbx, cl
    rbx = v4256;

    // 0x1407eedc9: add r10, rdi
    r10 = v4106;

    // 0x1407eedea: mov r8, r9
    r8 = v3075;

    // 0x1407eeded: xor r8, rdi
    r8 = t9;

    // 0x1407eedf0: imul r8, rdi
    r8 = t10;

    // 0x1407eedf4: mov rcx, r8
    rcx = v4329;

    // 0x1407eedf7: shr rcx, 0x3c
    rcx = t11;

    // 0x1407eedfb: mov r11, r8
    r11 = v4329;

    // 0x1407eedfe: shr r11, 0x20
    r11 = t12;

    // 0x1407eee02: shr r11, cl
    r11 = t13;

    // 0x1407eee05: add rsi, r10
    rsi = v4288;

    // 0x1407eee08: xor r11, r8
    r11 = t14;

    // 0x1407eee0b: imul r11, rdi
    r11 = t15;

    // 0x1407eee19: mov r10, r9
    r10 = v3075;

    // 0x1407eee1c: xor r10, r8
    r10 = t16;

    // 0x1407eee1f: imul r10, r8
    r10 = t17;

    // 0x1407eee23: mov rcx, r10
    rcx = v4388;

    // 0x1407eee26: shr rcx, 0x3c
    rcx = t18;

    // 0x1407eee2a: mov rdi, r10
    rdi = v4388;

    // 0x1407eee2d: shr rdi, 0x20
    rdi = t19;

    // 0x1407eee31: shr rdi, cl
    rdi = t20;

    // 0x1407eee34: xor rdi, r10
    rdi = t21;

    // 0x1407eee37: imul rdi, r8
    rdi = t22;

    // 0x1407eee3b: xor r11, rdi
    r11 = t23;

    // 0x1407eee48: xor r8, r11
    r8 = t24;

    // 0x1407eee55: mov rbx, r9
    rbx = v3075;

    // 0x1407eee58: xor rbx, r11
    rbx = t25;

    // 0x1407eee5b: imul rbx, r11
    rbx = t26;

    // 0x1407eee5f: mov rcx, rbx
    rcx = v4455;

    // 0x1407eee62: shr rcx, 0x3c
    rcx = t27;

    // 0x1407eee66: mov r10, rbx
    r10 = v4455;

    // 0x1407eee69: shr r10, 0x20
    r10 = t28;

    // 0x1407eee6d: shr r10, cl
    r10 = t29;

    // 0x1407eee70: xor r10, rbx
    r10 = t30;

    // 0x1407eee73: imul r10, r11
    r10 = t31;

    // 0x1407eee77: xor r10, rdi
    r10 = t32;

    // 0x1407eee84: mov rbx, r9
    rbx = v3075;

    // 0x1407eee87: xor rbx, r11
    rbx = t33;

    // 0x1407eee8a: imul rbx, r11
    rbx = t34;

    // 0x1407eee8e: mov rcx, rbx
    rcx = v4513;

    // 0x1407eee91: shr rcx, 0x3c
    rcx = t35;

    // 0x1407eee95: mov r14, rbx
    r14 = v4513;

    // 0x1407eee98: shr r14, 0x20
    r14 = t36;

    // 0x1407eee9c: shr r14, cl
    r14 = t37;

    // 0x1407eeea9: xor rcx, r10
    rcx = t38;

    // 0x1407eeeac: or rcx, r8
    rcx = t39;

    // 0x1407eeeaf: xor r14, rbx
    r14 = t40;

    // 0x1407eeeb2: imul r14, r11
    r14 = t41;

    // 0x1407eeeb6: xor r14, rdi
    r14 = t42;

    // 0x1407eeec3: xor r10, r14
    r10 = t43;

    // 0x1407eeec8: mov r15, r12
    r15 = v4074;

    // 0x1407eeee6: or r10, rcx
    r10 = t44;

    // 0x1407eeeef: sete r12b
    r12 = t45;

    // 0x1407eef04: xor r9, rdx
    r9 = t46;

    // 0x1407eef07: imul r9, rdx
    r9 = t47;

    // 0x1407eef0b: mov rcx, r9
    rcx = v4661;

    // 0x1407eef0e: shr rcx, 0x3c
    rcx = t48;

    // 0x1407eef12: mov r10, r9
    r10 = v4661;

    // 0x1407eef15: shr r10, 0x20
    r10 = t49;

    // 0x1407eef19: shr r10, cl
    r10 = t50;

    // 0x1407eef1c: xor r10, r9
    r10 = t51;

    // 0x1407eef1f: imul r10, rdx
    r10 = t52;

    // 0x1407eef23: xor r10, rdi
    r10 = t53;

    // 0x1407eef2d: mov rcx, r10
    rcx = v4701;

    // 0x1407eef30: sub rcx, rsi
    rcx = t54;

    // 0x1407eef33: sub rcx, r8
    rcx = v4721;

    // 0x1407eef40: add rdx, rcx
    rdx = t55;

    // 0x1407eef4d: mov rax, qword ptr [rbp - 0x70]
    rax = v3144;

    // 0x1407eef51: mov r11, rax
    r11 = v4749;

    // 0x1407eef54: xor r11, r10
    r11 = t56;

    // 0x1407eef57: imul r11, r10
    r11 = t57;

    // 0x1407eef5b: mov rcx, r11
    rcx = v4760;

    // 0x1407eef5e: shr rcx, 0x3c
    rcx = t58;

    // 0x1407eef62: mov rdi, r11
    rdi = v4760;

    // 0x1407eef65: shr rdi, 0x20
    rdi = t59;

    // 0x1407eef69: shr rdi, cl
    rdi = t60;

    // 0x1407eef76: mov r14, rax
    r14 = v4749;

    // 0x1407eef79: xor r14, rbx
    r14 = t61;

    // 0x1407eef7c: imul r14, rbx
    r14 = t62;

    // 0x1407eef80: mov rcx, r14
    rcx = v4800;

    // 0x1407eef83: shr rcx, 0x3c
    rcx = t63;

    // 0x1407eef87: mov r9, r14
    r9 = v4800;

    // 0x1407eef8a: shr r9, 0x20
    r9 = t64;

    // 0x1407eef8e: shr r9, cl
    r9 = t65;

    // 0x1407eef91: xor rdi, r11
    rdi = t66;

    // 0x1407eef94: imul rdi, r10
    rdi = t67;

    // 0x1407eef98: xor r9, r14
    r9 = t68;

    // 0x1407eef9b: imul r9, rbx
    r9 = t69;

    // 0x1407eef9f: xor rdi, r9
    rdi = t70;

    // 0x1407eefac: xor r11, rdi
    r11 = t71;

    // 0x1407eefb9: mov r14, rax
    r14 = v4749;

    // 0x1407eefbc: mov r10, rax
    r10 = v4749;

    // 0x1407eefbf: xor r10, rdi
    r10 = t72;

    // 0x1407eefc2: imul r10, rdi
    r10 = t73;

    // 0x1407eefc6: mov rcx, r10
    rcx = v4880;

    // 0x1407eefc9: shr rcx, 0x3c
    rcx = t74;

    // 0x1407eefcd: mov rbx, r10
    rbx = v4880;

    // 0x1407eefd0: shr rbx, 0x20
    rbx = t75;

    // 0x1407eefd4: shr rbx, cl
    rbx = t76;

    // 0x1407eefd7: xor rbx, r10
    rbx = t77;

    // 0x1407eefda: imul rbx, rdi
    rbx = t78;

    // 0x1407eefde: xor rbx, r9
    rbx = t79;

    // 0x1407eefeb: xor rcx, rbx
    rcx = t80;

    // 0x1407eeff8: mov r12, r15
    r12 = v4587;

    // 0x1407eefff: add rdi, rsi
    rdi = v4358;

    // 0x1407ef01d: or rcx, r11
    rcx = t81;

    // 0x1407ef020: sete bl
    rbx = t82;

    // 0x1407ef030: mov r11, r14
    r11 = v4869;

    // 0x1407ef033: mov r15, r14
    r15 = v4869;

    // 0x1407ef036: xor r11, rax
    r11 = t83;

    // 0x1407ef039: imul r11, rax
    r11 = t84;

    // 0x1407ef03d: mov rcx, r11
    rcx = v5017;

    // 0x1407ef040: shr rcx, 0x3c
    rcx = t85;

    // 0x1407ef044: mov r14, r11
    r14 = v5017;

    // 0x1407ef047: shr r14, 0x20
    r14 = t86;

    // 0x1407ef04b: shr r14, cl
    r14 = t87;

    // 0x1407ef04e: xor r14, r11
    r14 = t88;

    // 0x1407ef051: imul r14, rax
    r14 = t89;

    // 0x1407ef055: xor r14, r9
    r14 = t90;

    // 0x1407ef067: sete cl
    rcx = t91;

    // 0x1407ef06a: mov r14, rcx
    r14 = v5081;

    // 0x1407ef077: mov r11, r15
    r11 = v5008;

    // 0x1407ef07a: xor r11, rax
    r11 = t92;

    // 0x1407ef07d: imul r11, rax
    r11 = t93;

    // 0x1407ef081: mov rcx, r11
    rcx = v5096;

    // 0x1407ef084: shr rcx, 0x3c
    rcx = t94;

    // 0x1407ef088: mov r15, r11
    r15 = v5096;

    // 0x1407ef08b: shr r15, 0x20
    r15 = t95;

    // 0x1407ef08f: shr r15, cl
    r15 = t96;

    // 0x1407ef09c: xor r15, r11
    r15 = t97;

    // 0x1407ef09f: imul r15, rax
    r15 = t98;

    // 0x1407ef0a3: xor r15, r9
    r15 = t99;

    // 0x1407ef0ad: mov rax, r15
    rax = v5156;

    // 0x1407ef0b0: sub rax, rsi
    rax = t100;

    // 0x1407ef0b3: sub rax, r8
    rax = v5176;

    // 0x1407ef0b6: sub rax, rdx
    rax = v5184;

    // 0x1407ef0b9: sub rax, r10
    rax = v5192;

    // 0x1407ef0c6: add rcx, rax
    rcx = t101;

    // 0x1407ef0d0: add rdi, r10
    rdi = v5218;

    // 0x1407ef0e4: add rax, rcx
    rax = v5236;

    // 0x1407ef105: xor rcx, qword ptr [rbp - 0xb0]
    rcx = t102;

    // 0x1407ef113: mov rax, qword ptr [rbp - 0x20]
    rax = v2943;

    // 0x1407ef117: sub rax, rcx
    rax = t103;

    // 0x1407ef122: add rax, rcx
    rax = v5286;

    // 0x1407ef125: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4212;

    // 0x1407ef12c: or rcx, qword ptr [rbp - 0xa0]
    rcx = v4093;

    // 0x1407ef13a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3062;

    // 0x1407ef13e: sub rdx, rax
    rdx = t104;

    // 0x1407ef141: imul rdx, rcx
    rdx = v5348;

    // 0x1407ef145: add rdx, rax
    rdx = t105;

    // 0x1407ef14f: mov r13, qword ptr [rbp - 0x48]
    r13 = v3105;

    // 0x1407ef153: mov r10, r13
    r10 = v5379;

    // 0x1407ef15e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3060;

    // 0x1407ef162: mov r14, rcx
    r14 = v5392;

    // 0x1407ef168: mov rsi, rcx
    rsi = v5392;

    // 0x1407ef16b: mov rdi, rcx
    rdi = v5392;

    // 0x1407ef175: mov r8, r13
    r8 = v5379;

    // 0x1407ef178: mov rcx, r13
    rcx = v5379;

    // 0x1407ef182: mov r13, rdi
    r13 = v5405;

    // 0x1407ef18d: mov rbx, r10
    rbx = v5385;

    // 0x1407ef198: mov rax, rbx
    rax = v5458;

    // 0x1407ef19f: mov rdi, r8
    rdi = v5432;

    // 0x1407ef1a6: mov r15, rdi
    r15 = v5473;

    // 0x1407ef1ad: add r15, r10
    r15 = v5454;

    // 0x1407ef1b0: mov r11, r15
    r11 = v5486;

    // 0x1407ef1b3: add r15, rax
    r15 = v5464;

    // 0x1407ef1c3: add rax, rax
    rax = v5506;

    // 0x1407ef1d0: add r9, r15
    r9 = v5521;

    // 0x1407ef1d7: sub r9, rax
    r9 = v5523;

    // 0x1407ef20b: mov r12, r15
    r12 = v5496;

    // 0x1407ef215: mov rsi, rdx
    rsi = v5591;

    // 0x1407ef287: mov rcx, rsi
    rcx = v5817;

    // 0x1407ef28e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2943;

    // 0x1407ef292: imul rdx, rax
    rdx = t106;

    // 0x1407ef296: mov r12, qword ptr [rbp - 0x40]
    r12 = v2818;

    // 0x1407ef2ae: or r8, qword ptr [rbp - 0x28]
    r8 = v2911;

    // 0x1407ef2b2: mov r10, qword ptr [rbp - 0x78]
    r10 = v5127;

    // 0x1407ef2b6: or r10, qword ptr [rbp - 0x88]
    r10 = v4971;

    // 0x1407ef2bd: mov r11, qword ptr [rbp - 0x60]
    r11 = v4634;

    // 0x1407ef2c1: or r8, r11
    r8 = v5869;

    // 0x1407ef2c4: or r8, r10
    r8 = v5887;

    // 0x1407ef2c7: mov rax, qword ptr [rbp - 0x18]
    rax = v3060;

    // 0x1407ef2ce: imul rax, r8
    rax = v5903;

    // 0x1407ef2d9: mov rax, qword ptr [rbp - 0xc8]
    rax = v5360;

    // 0x1407ef2e0: sub rsi, rax
    rsi = t107;

    // 0x1407ef2e3: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4606;

    // 0x1407ef2eb: sub rcx, rax
    rcx = t108;

    // 0x1407ef2ee: sub rdx, rax
    rdx = t109;

    // 0x1407ef2f1: add rax, rsi
    rax = v5934;

    // 0x1407ef2f4: sub rcx, rsi
    rcx = v5950;

    // 0x1407ef2f7: sub rdx, rsi
    rdx = v5958;

    // 0x1407ef2fe: add rax, rcx
    rax = v5966;

    // 0x1407ef301: sub rdx, rcx
    rdx = v5982;

    // 0x1407ef308: add rdx, rax
    rdx = v5994;

    // 0x1407ef31c: mov r14, r12
    r14 = v5838;

    // 0x1407ef31f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2805;

    // 0x1407ef326: add rax, rsi
    rax = t110;

    // 0x1407ef333: add rcx, rax
    rcx = t111;

    // 0x1407ef336: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3062;

    // 0x1407ef33a: sub rdx, rax
    rdx = t112;

    // 0x1407ef347: add rax, rdx
    rax = t113;

    // 0x1407ef34a: imul rax, r8
    rax = v6076;

    // 0x1407ef34e: add rax, rcx
    rax = t114;

    // 0x1407ef355: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3047;

    // 0x1407ef359: sub rcx, rdx
    rcx = t115;

    // 0x1407ef36e: imul rax, rsi
    rax = t116;

    // 0x1407ef372: sub rax, rdx
    rax = t117;

    // 0x1407ef375: sub rax, rcx
    rax = v6129;

    // 0x1407ef382: add rsi, rax
    rsi = t118;

    // 0x1407ef385: imul r9, rdx
    r9 = t119;

    // 0x1407ef389: lea rax, [rcx + rdx]
    rax = v6107;

    // 0x1407ef38d: sub r9, rcx
    r9 = v6155;

    // 0x1407ef390: mov r12, r11
    r12 = v5885;

    // 0x1407ef397: add rax, rsi
    rax = v6159;

    // 0x1407ef39a: sub r9, rsi
    r9 = v6161;

    // 0x1407ef3a1: add r9, rax
    r9 = v6175;

    // 0x1407ef3a4: mov rdx, r10
    rdx = v5878;

    // 0x1407ef3a7: mov rdi, r10
    rdi = v5878;

    // 0x1407ef3aa: or rdx, r11
    rdx = v5885;

    // 0x1407ef3b7: mov rax, qword ptr [rbp - 0x108]
    rax = v3077;

    // 0x1407ef3c6: mov r13, rdx
    r13 = v6207;

    // 0x1407ef3cd: add rbx, rax
    rbx = v6216;

    // 0x1407ef3da: add r15, r15
    r15 = v6249;

    // 0x1407ef3dd: sub rcx, r15
    rcx = v6247;

    // 0x1407ef3e5: add rax, rcx
    rax = v6272;

    // 0x1407ef3f5: mov r10, rcx
    r10 = v6284;

    // 0x1407ef3ff: mov r11, rax
    r11 = v6274;

    // 0x1407ef42a: or rcx, rax
    rcx = v6344;

    // 0x1407ef43f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3092;

    // 0x1407ef443: sub rcx, rdx
    rcx = t120;

    // 0x1407ef446: mov rax, qword ptr [rbp - 0x50]
    rax = v4606;

    // 0x1407ef44e: sub r10, rdx
    r10 = t121;

    // 0x1407ef451: imul rsi, rdx
    rsi = t122;

    // 0x1407ef455: lea r11, [rcx + rdx]
    r11 = v6389;

    // 0x1407ef459: sub r10, rcx
    r10 = v6405;

    // 0x1407ef45c: sub rsi, rcx
    rsi = v6413;

    // 0x1407ef45f: mov r15, r12
    r15 = v6169;

    // 0x1407ef466: add r11, r10
    r11 = v6417;

    // 0x1407ef469: sub rsi, r10
    rsi = v6427;

    // 0x1407ef46c: mov r12, rdi
    r12 = v6205;

    // 0x1407ef477: add rsi, r11
    rsi = v6441;

    // 0x1407ef487: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3105;

    // 0x1407ef48b: mov rcx, rdx
    rcx = v6491;

    // 0x1407ef49e: imul r11, r8
    r11 = v6505;

    // 0x1407ef4b2: mov r11, rax
    r11 = v6399;

    // 0x1407ef4b5: or r11, r15
    r11 = v6435;

    // 0x1407ef4b8: or r11, qword ptr [rbp - 0xd0]
    r11 = v5328;

    // 0x1407ef4c3: mov r8, qword ptr [rbp - 0x110]
    r8 = v3118;

    // 0x1407ef4ca: mov rax, qword ptr [rbp - 0xd8]
    rax = v5286;

    // 0x1407ef4d1: sub r8, rax
    r8 = t123;

    // 0x1407ef4d4: or r11, r12
    r11 = v6544;

    // 0x1407ef4d7: imul r8, r11
    r8 = v6566;

    // 0x1407ef4db: add r8, rax
    r8 = t124;

    // 0x1407ef4e1: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3131;

    // 0x1407ef4e8: sub rdx, r12
    rdx = v6595;

    // 0x1407ef4eb: imul rdx, r11
    rdx = v6597;

    // 0x1407ef4f9: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2805;

    // 0x1407ef500: imul r14, r11
    r14 = t125;

    // 0x1407ef508: add r14, r11
    r14 = v6611;

    // 0x1407ef50b: mov rax, qword ptr [rbp - 0xe8]
    rax = v4188;

    // 0x1407ef519: add rdx, r12
    rdx = v6605;

    // 0x1407ef51c: mov r10, qword ptr [rbp - 0x70]
    r10 = v3144;

    // 0x1407ef520: mov r11, r10
    r11 = v6646;

    // 0x1407ef523: sub r11, r12
    r11 = v6648;

    // 0x1407ef52a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5849;

    // 0x1407ef53b: mov rax, qword ptr [rbp - 0x80]
    rax = v5248;

    // 0x1407ef53f: mov r13, qword ptr [rbp - 0x68]
    r13 = v2673;

    // 0x1407ef547: mov rax, qword ptr [rbp - 0x20]
    rax = v6014;

    // 0x1407ef553: mov rax, qword ptr [rbp - 0x18]
    rax = v5915;

    // 0x1407ef55b: mov rax, qword ptr [rbp - 0x28]
    rax = v6088;

    // 0x1407ef58d: setne al
    rax = t126;

    // 0x1407ef590: or al, r15b
    rax = t126;

    // 0x1407ef593: and al, cl
    rax = t127;

    // 0x1407ef59f: mov r13, qword ptr [rbp - 0x98]
    r13 = v3835;

    // 0x1407ef5b4: add rcx, rsi
    rcx = v6831;

    // 0x1407ef5b7: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v6833;

    // 0x1407ef5d7: sub rsi, rdi
    rsi = v6845;

    // 0x1407ef5e7: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4606;

    // 0x1407ef602: imul r11, r10
    r11 = t128;

    // 0x1407ef606: add rdx, r12
    rdx = v6593;

    // 0x1407ef617: mov r12, qword ptr [rbp - 0x118]
    r12 = v3719;

    // 0x1407ef61e: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4701;

    // 0x1407ef625: sub r14, r12
    r14 = t129;

    // 0x1407ef632: add rax, r14
    rax = t130;

    // 0x1407ef635: sub r11, rdx
    r11 = v6906;

    // 0x1407ef638: mov r14, qword ptr [rbp - 0x60]
    r14 = v4634;

    // 0x1407ef644: sub r8, rdx
    r8 = v6920;

    // 0x1407ef647: sub r8, r14
    r8 = v6967;

    // 0x1407ef657: sub r11, r14
    r11 = v6949;

    // 0x1407ef65a: add r14, rdx
    r14 = v6910;

    // 0x1407ef65d: mov r9, qword ptr [rbp - 0x88]
    r9 = v4971;

    // 0x1407ef668: sub r11, r15
    r11 = v6993;

    // 0x1407ef66b: add r14, r15
    r14 = v7011;

    // 0x1407ef66e: mov r10, qword ptr [rbp - 0x78]
    r10 = v5127;

    // 0x1407ef676: add r14, r11
    r14 = v7033;

    // 0x1407ef679: mov r15, qword ptr [rbp - 0x68]
    r15 = v2673;

    // 0x1407ef684: mov r8, qword ptr [rbp - 0x58]
    r8 = v3062;

    // 0x1407ef688: mov r11, qword ptr [rbp - 0x128]
    r11 = v3157;

    // 0x1407ef68f: sub r11, r8
    r11 = t131;

    // 0x1407ef692: mov rdx, r11
    rdx = v7062;

    // 0x1407ef699: mov r14, qword ptr [rbp - 0x130]
    r14 = v3170;

    // 0x1407ef6a0: sub r14, r8
    r14 = t132;

    // 0x1407ef6a3: sub r14, rdx
    r14 = v7078;

    // 0x1407ef6a6: imul r14, qword ptr [rbp - 0x38]
    r14 = v7086;

    // 0x1407ef6ab: add r8, rdx
    r8 = v7058;

    // 0x1407ef6ae: sub r11, rdx
    r11 = v7062;

    // 0x1407ef6b1: add r8, r14
    r8 = t133;

    // 0x1407ef6b4: sub r11, r14
    r11 = t134;

    // 0x1407ef6bc: add r11, r8
    r11 = v7114;

    // 0x1407ef6d0: mov r11, qword ptr [rbp - 0x30]
    r11 = v6207;

    // 0x1407ef6e2: add r8, rdx
    r8 = v7161;

    // 0x1407ef704: add r8, rdx
    r8 = v7188;

    // 0x1407ef726: add r8, rdx
    r8 = v7215;

    // 0x1407ef730: add rax, r12
    rax = v6927;

    // 0x1407ef744: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5156;

    // 0x1407ef74b: sub r8, rax
    r8 = t135;

    // 0x1407ef74e: sub r8, rdx
    r8 = v7260;

    // 0x1407ef751: mov r9, r8
    r9 = v7268;

    // 0x1407ef75e: add r8, r9
    r8 = t136;

    // 0x1407ef76c: add rax, rdx
    rax = v7292;

    // 0x1407ef77c: add rdx, r8
    rdx = v7310;

    // 0x1407ef794: sub rsi, rbx
    rsi = v6867;

    // 0x1407ef7a8: add rax, qword ptr [rbp - 0x120]
    rax = v3079;

    // 0x1407ef7b2: add rax, rdi
    rax = v7373;

    // 0x1407ef7b5: add rax, rbx
    rax = v7381;

    // 0x1407ef7b8: add rax, rdx
    rax = v7389;

    // 0x1407ef7cc: mov r12, r15
    r12 = v7045;

    // 0x1407ef7d6: pop rbp
    rbp = v2057;

    // 0x14043411d: mov rsp, r12
    rsp = v7423;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6691;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6195;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6715;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6728;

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
    r9 = v6474;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6527;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6585;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6638;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6621;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7037;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7134;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b682: mov rax, rcx
    rax = v7451;

    // 0x14000b685: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b68f: mov r9, rdx
    r9 = v7507;

    // 0x14000b692: imul r9, r8
    r9 = t137;

    // 0x14000b696: mov r10, r9
    r10 = v7567;

    // 0x14000b699: shr r10, 0x20
    r10 = t138;

    // 0x14000b69d: mov rcx, r9
    rcx = v7567;

    // 0x14000b6a0: shr rcx, 0x3c
    rcx = t139;

    // 0x14000b6a4: shr r10, cl
    r10 = t140;

    // 0x14000b6a7: xor r10, r9
    r10 = t141;

    // 0x14000b6aa: imul r10, r8
    r10 = t142;

    // 0x14000b6ae: xor r10, rdx
    r10 = t143;

    // 0x14000b6b1: mov bl, byte ptr [rax + 8]
    rbx = t144;

    // 0x14000b6b4: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000b6c7: imul rax, r10
    rax = t145;

    // 0x14000b6d5: xor rcx, rdx
    rcx = t146;

    // 0x14000b6d8: xor rcx, rax
    rcx = t147;

    // 0x14000b6e5: imul rax, r10
    rax = t148;

    // 0x14000b6f0: sub rdx, rax
    rdx = t149;

    // 0x14000b6f3: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t150;
    *(uint8_t*)0x7fff001fee4e = t151;
    *(uint8_t*)0x7fff001fee4d = t152;
    *(uint8_t*)0x7fff001fee4c = t153;
    *(uint8_t*)0x7fff001fee4b = t154;
    *(uint8_t*)0x7fff001fee4a = t155;
    *(uint8_t*)0x7fff001fee49 = t156;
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
    *(uint8_t*)0x7fff001fee77 = t157;
    *(uint8_t*)0x7fff001fee76 = t158;
    *(uint8_t*)0x7fff001fee75 = t159;
    *(uint8_t*)0x7fff001fee74 = t160;
    *(uint8_t*)0x7fff001fee73 = t161;
    *(uint8_t*)0x7fff001fee72 = t162;
    *(uint8_t*)0x7fff001fee71 = t163;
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
    *(uint8_t*)0x7fff001fee97 = t164;
    *(uint8_t*)0x7fff001fee96 = t165;
    *(uint8_t*)0x7fff001fee95 = t166;
    *(uint8_t*)0x7fff001fee94 = t167;
    *(uint8_t*)0x7fff001fee93 = t168;
    *(uint8_t*)0x7fff001fee92 = t169;
    *(uint8_t*)0x7fff001fee91 = t170;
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
    *(uint8_t*)0x7fff001feecf = t171;
    *(uint8_t*)0x7fff001feece = t172;
    *(uint8_t*)0x7fff001feecd = t173;
    *(uint8_t*)0x7fff001feecc = t174;
    *(uint8_t*)0x7fff001feecb = t175;
    *(uint8_t*)0x7fff001feeca = t176;
    *(uint8_t*)0x7fff001feec9 = t177;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t178;
    *(uint8_t*)0x7fff001fee26 = t179;
    *(uint8_t*)0x7fff001fee25 = t180;
    *(uint8_t*)0x7fff001fee24 = t181;
    *(uint8_t*)0x7fff001fee23 = t182;
    *(uint8_t*)0x7fff001fee22 = t183;
    *(uint8_t*)0x7fff001fee21 = t184;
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
    *(uint8_t*)0x7fff001fef2f = t185;
    *(uint8_t*)0x7fff001fef2e = t186;
    *(uint8_t*)0x7fff001fef2d = t187;
    *(uint8_t*)0x7fff001fef2c = t188;
    *(uint8_t*)0x7fff001fef2b = t189;
    *(uint8_t*)0x7fff001fef2a = t190;
    *(uint8_t*)0x7fff001fef29 = t191;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t192;
    *(uint8_t*)0x7fff001fef3e = t193;
    *(uint8_t*)0x7fff001fef3d = t194;
    *(uint8_t*)0x7fff001fef3c = t195;
    *(uint8_t*)0x7fff001fef3b = t196;
    *(uint8_t*)0x7fff001fef3a = t197;
    *(uint8_t*)0x7fff001fef39 = t198;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t199;
    *(uint8_t*)0x7fff001fef46 = t200;
    *(uint8_t*)0x7fff001fef45 = t201;
    *(uint8_t*)0x7fff001fef44 = t202;
    *(uint8_t*)0x7fff001fef43 = t203;
    *(uint8_t*)0x7fff001fef42 = t204;
    *(uint8_t*)0x7fff001fef41 = t205;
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
    *(uint8_t*)0x7fff001fef67 = t206;
    *(uint8_t*)0x7fff001fef66 = t207;
    *(uint8_t*)0x7fff001fef65 = t208;
    *(uint8_t*)0x7fff001fef64 = t209;
    *(uint8_t*)0x7fff001fef63 = t210;
    *(uint8_t*)0x7fff001fef62 = t211;
    *(uint8_t*)0x7fff001fef61 = t212;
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
    *(uint8_t*)0x7fff001fef97 = t213;
    *(uint8_t*)0x7fff001fef96 = t214;
    *(uint8_t*)0x7fff001fef95 = t215;
    *(uint8_t*)0x7fff001fef94 = t216;
    *(uint8_t*)0x7fff001fef93 = t217;
    *(uint8_t*)0x7fff001fef92 = t218;
    *(uint8_t*)0x7fff001fef91 = t219;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t220;
    *(uint8_t*)0x7fff001fef9e = t221;
    *(uint8_t*)0x7fff001fef9d = t222;
    *(uint8_t*)0x7fff001fef9c = t223;
    *(uint8_t*)0x7fff001fef9b = t224;
    *(uint8_t*)0x7fff001fef9a = t225;
    *(uint8_t*)0x7fff001fef99 = t226;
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
    *(uint8_t*)0x7fff001fefb7 = t227;
    *(uint8_t*)0x7fff001fefb6 = t228;
    *(uint8_t*)0x7fff001fefb5 = t229;
    *(uint8_t*)0x7fff001fefb4 = t230;
    *(uint8_t*)0x7fff001fefb3 = t231;
    *(uint8_t*)0x7fff001fefb2 = t232;
    *(uint8_t*)0x7fff001fefb1 = t233;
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

    // 0x1403fa778: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f0b80: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f0b91: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407ee88b: push rbp
    *(uint8_t*)0x7fff001fee37 = t206;
    *(uint8_t*)0x7fff001fee36 = t207;
    *(uint8_t*)0x7fff001fee35 = t208;
    *(uint8_t*)0x7fff001fee34 = t209;
    *(uint8_t*)0x7fff001fee33 = t210;
    *(uint8_t*)0x7fff001fee32 = t211;
    *(uint8_t*)0x7fff001fee31 = t212;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407ee89a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xf6;
    *(uint8_t*)0x7fff001fed7e = 0x3f;
    *(uint8_t*)0x7fff001fed7d = 0xa3;
    *(uint8_t*)0x7fff001fed7c = 0xed;
    *(uint8_t*)0x7fff001fed7b = 0x48;
    *(uint8_t*)0x7fff001fed7a = 0x3f;
    *(uint8_t*)0x7fff001fed79 = 0xe2;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1407ee8a9: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t234;
    *(uint8_t*)0x7fff001fed8e = t235;
    *(uint8_t*)0x7fff001fed8d = t236;
    *(uint8_t*)0x7fff001fed8c = t237;
    *(uint8_t*)0x7fff001fed8b = t238;
    *(uint8_t*)0x7fff001fed8a = t239;
    *(uint8_t*)0x7fff001fed89 = t240;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x1407ee8c2: cmp r11, rax
    *(bytes<0>*)<sym> = 0x18ae6456a11f27a5;

    // 0x1407ee8c5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1407ee8d5: cmp r11, rax
    *(bytes<0>*)<sym> = 0x18ae6456a11f27a6;

    // 0x1407ee914: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xcc32de34c85965df;

    // 0x1407ee91b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2911;

    // 0x1407ee92b: cmp r11, r8
    *(bytes<0>*)<sym> = 0xcc32de34c85965e0;

    // 0x1407ee936: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t241;
    *(uint8_t*)0x7fff001fee16 = t242;
    *(uint8_t*)0x7fff001fee15 = t243;
    *(uint8_t*)0x7fff001fee14 = t244;
    *(uint8_t*)0x7fff001fee13 = t245;
    *(uint8_t*)0x7fff001fee12 = t246;
    *(uint8_t*)0x7fff001fee11 = t247;
    *(uint64_t*)0x7fff001fee10 = v2943;

    // 0x1407ee96e: cmp r11, r8
    *(bytes<0>*)<sym> = 0x7bb8f28a6d638996;

    // 0x1407ee984: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1407ee98d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t248;
    *(uint8_t*)0x7fff001fee06 = t249;
    *(uint8_t*)0x7fff001fee05 = t250;
    *(uint8_t*)0x7fff001fee04 = t251;
    *(uint8_t*)0x7fff001fee03 = t252;
    *(uint8_t*)0x7fff001fee02 = t253;
    *(uint8_t*)0x7fff001fee01 = t254;
    *(uint64_t*)0x7fff001fee00 = v3047;

    // 0x1407ee99b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t255;
    *(uint8_t*)0x7fff001fedde = t256;
    *(uint8_t*)0x7fff001feddd = t257;
    *(uint8_t*)0x7fff001feddc = t258;
    *(uint8_t*)0x7fff001feddb = t259;
    *(uint8_t*)0x7fff001fedda = t260;
    *(uint8_t*)0x7fff001fedd9 = t261;
    *(uint64_t*)0x7fff001fedd8 = v3062;

    // 0x1407ee9b7: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3079;

    // 0x1407ee9c6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t262;
    *(uint8_t*)0x7fff001fedfe = t263;
    *(uint8_t*)0x7fff001fedfd = t264;
    *(uint8_t*)0x7fff001fedfc = t265;
    *(uint8_t*)0x7fff001fedfb = t266;
    *(uint8_t*)0x7fff001fedfa = t267;
    *(uint8_t*)0x7fff001fedf9 = t268;
    *(uint64_t*)0x7fff001fedf8 = v3092;

    // 0x1407ee9d2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3105;

    // 0x1407ee9de: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t269;
    *(uint8_t*)0x7fff001fed26 = t270;
    *(uint8_t*)0x7fff001fed25 = t271;
    *(uint8_t*)0x7fff001fed24 = t272;
    *(uint8_t*)0x7fff001fed23 = t273;
    *(uint8_t*)0x7fff001fed22 = t274;
    *(uint8_t*)0x7fff001fed21 = t275;
    *(uint64_t*)0x7fff001fed20 = v3118;

    // 0x1407ee9ed: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t276;
    *(uint8_t*)0x7fff001fed86 = t277;
    *(uint8_t*)0x7fff001fed85 = t278;
    *(uint8_t*)0x7fff001fed84 = t279;
    *(uint8_t*)0x7fff001fed83 = t280;
    *(uint8_t*)0x7fff001fed82 = t281;
    *(uint8_t*)0x7fff001fed81 = t282;
    *(uint64_t*)0x7fff001fed80 = v3131;

    // 0x1407ee9fc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t283;
    *(uint8_t*)0x7fff001fedc6 = t284;
    *(uint8_t*)0x7fff001fedc5 = t285;
    *(uint8_t*)0x7fff001fedc4 = t286;
    *(uint8_t*)0x7fff001fedc3 = t287;
    *(uint8_t*)0x7fff001fedc2 = t288;
    *(uint8_t*)0x7fff001fedc1 = t289;
    *(uint64_t*)0x7fff001fedc0 = v3144;

    // 0x1407eea08: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t290;
    *(uint8_t*)0x7fff001fed0e = t291;
    *(uint8_t*)0x7fff001fed0d = t292;
    *(uint8_t*)0x7fff001fed0c = t293;
    *(uint8_t*)0x7fff001fed0b = t294;
    *(uint8_t*)0x7fff001fed0a = t295;
    *(uint8_t*)0x7fff001fed09 = t296;
    *(uint64_t*)0x7fff001fed08 = v3157;

    // 0x1407eea13: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3170;

    // 0x1407eea6f: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v3077;

    // 0x1407eeab0: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x58;
    *(uint8_t*)0x7fff001fedf6 = 0x4;
    *(uint8_t*)0x7fff001fedf5 = 0xde;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x15;
    *(uint8_t*)0x7fff001fedf2 = 0xb8;
    *(uint8_t*)0x7fff001fedf1 = 0x31;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x1407eeb0c: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb6;
    *(uint64_t*)0x7fff001ff008 = v3451;

    // 0x1407eeba4: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3060;

    // 0x1407eebe7: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0xe7;
    *(uint8_t*)0x7fff001fed1e = 0x10;
    *(uint8_t*)0x7fff001fed1d = 0x19;
    *(uint8_t*)0x7fff001fed1c = 0xc1;
    *(uint8_t*)0x7fff001fed1b = 0xa7;
    *(uint8_t*)0x7fff001fed1a = 0xf0;
    *(uint8_t*)0x7fff001fed19 = 0xae;
    *(uint64_t*)0x7fff001fed18 = v3719;

    // 0x1407eec3c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb97917d33070e74e;

    // 0x1407eec49: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3835;

    // 0x1407eecc2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x97;
    *(uint8_t*)0x7fff001fed36 = 0xaf;
    *(uint8_t*)0x7fff001fed35 = 0x94;
    *(uint8_t*)0x7fff001fed34 = 0x47;
    *(uint8_t*)0x7fff001fed33 = 0xc2;
    *(uint8_t*)0x7fff001fed32 = 0x5a;
    *(uint8_t*)0x7fff001fed31 = 0x77;
    *(uint64_t*)0x7fff001fed30 = v3968;

    // 0x1407eed08: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x30;
    *(uint8_t*)0x7fff001fed3e = 0x91;
    *(uint8_t*)0x7fff001fed3d = 0x4b;
    *(uint8_t*)0x7fff001fed3c = 0x5a;
    *(uint8_t*)0x7fff001fed3b = 0x9e;
    *(uint8_t*)0x7fff001fed3a = 0x8d;
    *(uint8_t*)0x7fff001fed39 = 0xa4;
    *(uint64_t*)0x7fff001fed38 = v4050;

    // 0x1407eed2c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4093;

    // 0x1407eed7f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xd5;
    *(uint8_t*)0x7fff001fed4e = 0x4a;
    *(uint8_t*)0x7fff001fed4d = 0x19;
    *(uint8_t*)0x7fff001fed4c = 0xf7;
    *(uint8_t*)0x7fff001fed4b = 0x74;
    *(uint8_t*)0x7fff001fed4a = 0x23;
    *(uint8_t*)0x7fff001fed49 = 0xa0;
    *(uint64_t*)0x7fff001fed48 = v4188;

    // 0x1407eed93: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4212;

    // 0x1407eeede: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4606;

    // 0x1407eeef6: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4634;

    // 0x1407eef26: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t297;
    *(uint8_t*)0x7fff001fed46 = t298;
    *(uint8_t*)0x7fff001fed45 = t299;
    *(uint8_t*)0x7fff001fed44 = t300;
    *(uint8_t*)0x7fff001fed43 = t301;
    *(uint8_t*)0x7fff001fed42 = t302;
    *(uint8_t*)0x7fff001fed41 = t303;
    *(uint64_t*)0x7fff001fed40 = v4701;

    // 0x1407ef012: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4971;

    // 0x1407ef064: cmp r14, rax
    *(bytes<0>*)<sym> = t304;

    // 0x1407ef098: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5127;

    // 0x1407ef0a6: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t305;
    *(uint8_t*)0x7fff001fed56 = t306;
    *(uint8_t*)0x7fff001fed55 = t307;
    *(uint8_t*)0x7fff001fed54 = t308;
    *(uint8_t*)0x7fff001fed53 = t309;
    *(uint8_t*)0x7fff001fed52 = t310;
    *(uint8_t*)0x7fff001fed51 = t311;
    *(uint64_t*)0x7fff001fed50 = v5156;

    // 0x1407ef0e7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xce;
    *(uint8_t*)0x7fff001fedb6 = 0x57;
    *(uint8_t*)0x7fff001fedb5 = 0xad;
    *(uint8_t*)0x7fff001fedb4 = 0x2c;
    *(uint8_t*)0x7fff001fedb3 = 0x48;
    *(uint8_t*)0x7fff001fedb2 = 0x51;
    *(uint8_t*)0x7fff001fedb1 = 0xa9;
    *(uint64_t*)0x7fff001fedb0 = v5248;

    // 0x1407ef10c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t312;
    *(uint8_t*)0x7fff001fed5e = t313;
    *(uint8_t*)0x7fff001fed5d = t314;
    *(uint8_t*)0x7fff001fed5c = t315;
    *(uint8_t*)0x7fff001fed5b = t316;
    *(uint8_t*)0x7fff001fed5a = t317;
    *(uint8_t*)0x7fff001fed59 = t318;
    *(uint64_t*)0x7fff001fed58 = v5286;

    // 0x1407ef133: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5328;

    // 0x1407ef148: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t319;
    *(uint8_t*)0x7fff001fed6e = t320;
    *(uint8_t*)0x7fff001fed6d = t321;
    *(uint8_t*)0x7fff001fed6c = t322;
    *(uint8_t*)0x7fff001fed6b = t323;
    *(uint8_t*)0x7fff001fed6a = t324;
    *(uint8_t*)0x7fff001fed69 = t325;
    *(uint64_t*)0x7fff001fed68 = v5360;

    // 0x1407ef1d3: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5523;

    // 0x1407ef226: cmp r10, r11
    *(bytes<0>*)<sym> = v5454;

    // 0x1407ef236: cmp rdx, r11
    *(bytes<0>*)<sym> = v5591;

    // 0x1407ef253: cmp rdi, r12
    *(bytes<0>*)<sym> = v5750;

    // 0x1407ef265: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407ef2a3: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5849;

    // 0x1407ef2d5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x60;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x4;
    *(uint64_t*)0x7fff001fee18 = v5915;

    // 0x1407ef30b: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t326;
    *(uint8_t*)0x7fff001fee16 = t327;
    *(uint8_t*)0x7fff001fee15 = t328;
    *(uint8_t*)0x7fff001fee14 = t329;
    *(uint8_t*)0x7fff001fee13 = t330;
    *(uint8_t*)0x7fff001fee12 = t331;
    *(uint8_t*)0x7fff001fee11 = t332;
    *(uint64_t*)0x7fff001fee10 = v6014;

    // 0x1407ef351: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t333;
    *(uint8_t*)0x7fff001fee0e = t334;
    *(uint8_t*)0x7fff001fee0d = t335;
    *(uint8_t*)0x7fff001fee0c = t336;
    *(uint8_t*)0x7fff001fee0b = t337;
    *(uint8_t*)0x7fff001fee0a = t338;
    *(uint8_t*)0x7fff001fee09 = t339;
    *(uint64_t*)0x7fff001fee08 = v6088;

    // 0x1407ef3c9: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6207;

    // 0x1407ef417: cmp r10, r11
    *(bytes<0>*)<sym> = 0xfffffffffc000001;

    // 0x1407ef420: cmp r11, rax
    *(bytes<0>*)<sym> = 0x97ffffff;

    // 0x1407ef46f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6205;

    // 0x1407ef4bf: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6544;

    // 0x1407ef543: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = 0xce;
    *(uint8_t*)0x7fff001fee46 = 0x57;
    *(uint8_t*)0x7fff001fee45 = 0xad;
    *(uint8_t*)0x7fff001fee44 = 0x2c;
    *(uint8_t*)0x7fff001fee43 = 0x48;
    *(uint8_t*)0x7fff001fee42 = 0x51;
    *(uint8_t*)0x7fff001fee41 = 0xa9;
    *(uint64_t*)0x7fff001fee40 = v6676;

    // 0x1407ef54b: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t340;
    *(uint8_t*)0x7fff001fee4e = t341;
    *(uint8_t*)0x7fff001fee4d = t342;
    *(uint8_t*)0x7fff001fee4c = t343;
    *(uint8_t*)0x7fff001fee4b = t344;
    *(uint8_t*)0x7fff001fee4a = t345;
    *(uint8_t*)0x7fff001fee49 = t346;
    *(uint64_t*)0x7fff001fee48 = v6691;

    // 0x1407ef54f: mov qword ptr [r13 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t347;
    *(uint8_t*)0x7fff001fee76 = t348;
    *(uint8_t*)0x7fff001fee75 = t349;
    *(uint8_t*)0x7fff001fee74 = t350;
    *(uint8_t*)0x7fff001fee73 = t351;
    *(uint8_t*)0x7fff001fee72 = t352;
    *(uint8_t*)0x7fff001fee71 = t353;
    *(uint64_t*)0x7fff001fee70 = v6195;

    // 0x1407ef557: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6715;

    // 0x1407ef55f: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t354;
    *(uint8_t*)0x7fff001fee96 = t355;
    *(uint8_t*)0x7fff001fee95 = t356;
    *(uint8_t*)0x7fff001fee94 = t357;
    *(uint8_t*)0x7fff001fee93 = t358;
    *(uint8_t*)0x7fff001fee92 = t359;
    *(uint8_t*)0x7fff001fee91 = t360;
    *(uint64_t*)0x7fff001fee90 = v6728;

    // 0x1407ef563: mov qword ptr [r13 + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6239;

    // 0x1407ef56a: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t361;
    *(uint8_t*)0x7fff001fef2e = t362;
    *(uint8_t*)0x7fff001fef2d = t363;
    *(uint8_t*)0x7fff001fef2c = t364;
    *(uint8_t*)0x7fff001fef2b = t365;
    *(uint8_t*)0x7fff001fef2a = t366;
    *(uint8_t*)0x7fff001fef29 = t367;
    *(uint64_t*)0x7fff001fef28 = v6474;

    // 0x1407ef571: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6527;

    // 0x1407ef578: mov qword ptr [r13 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t368;
    *(uint8_t*)0x7fff001fef3e = t369;
    *(uint8_t*)0x7fff001fef3d = t370;
    *(uint8_t*)0x7fff001fef3c = t371;
    *(uint8_t*)0x7fff001fef3b = t372;
    *(uint8_t*)0x7fff001fef3a = t373;
    *(uint8_t*)0x7fff001fef39 = t374;
    *(uint64_t*)0x7fff001fef38 = v6585;

    // 0x1407ef57f: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t375;
    *(uint8_t*)0x7fff001fef46 = t376;
    *(uint8_t*)0x7fff001fef45 = t377;
    *(uint8_t*)0x7fff001fef44 = t378;
    *(uint8_t*)0x7fff001fef43 = t379;
    *(uint8_t*)0x7fff001fef42 = t380;
    *(uint8_t*)0x7fff001fef41 = t381;
    *(uint64_t*)0x7fff001fef40 = v6638;

    // 0x1407ef586: mov qword ptr [r13 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t382;
    *(uint8_t*)0x7fff001fef66 = t383;
    *(uint8_t*)0x7fff001fef65 = t384;
    *(uint8_t*)0x7fff001fef64 = t385;
    *(uint8_t*)0x7fff001fef63 = t386;
    *(uint8_t*)0x7fff001fef62 = t387;
    *(uint8_t*)0x7fff001fef61 = t388;
    *(uint64_t*)0x7fff001fef60 = v6621;

    // 0x1407ef67d: mov qword ptr [r15 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7037;

    // 0x1407ef6bf: mov qword ptr [r15 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t389;
    *(uint8_t*)0x7fff001fefb6 = t390;
    *(uint8_t*)0x7fff001fefb5 = t391;
    *(uint8_t*)0x7fff001fefb4 = t392;
    *(uint8_t*)0x7fff001fefb3 = t393;
    *(uint8_t*)0x7fff001fefb2 = t394;
    *(uint8_t*)0x7fff001fefb1 = t395;
    *(uint64_t*)0x7fff001fefb0 = v7134;

    // 0x1407ef6e5: mov qword ptr [r15 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = 0x9a;
    *(uint8_t*)0x7fff001fefde = 0xed;
    *(uint8_t*)0x7fff001fefdd = 0xbc;
    *(uint8_t*)0x7fff001fefdc = 0x38;
    *(uint8_t*)0x7fff001fefdb = 0x18;
    *(uint8_t*)0x7fff001fefda = 0x13;
    *(uint8_t*)0x7fff001fefd9 = 0x28;
    *(uint64_t*)0x7fff001fefd8 = v7163;

    // 0x1407ef707: mov qword ptr [r15 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = 0x4a;
    *(uint8_t*)0x7fff001fefe6 = 0xdf;
    *(uint8_t*)0x7fff001fefe5 = 0x4d;
    *(uint8_t*)0x7fff001fefe4 = 0x56;
    *(uint8_t*)0x7fff001fefe3 = 0xe8;
    *(uint8_t*)0x7fff001fefe2 = 0xf3;
    *(uint8_t*)0x7fff001fefe1 = 0x5b;
    *(uint64_t*)0x7fff001fefe0 = v7190;

    // 0x1407ef729: mov qword ptr [r15 + 0x1a8], r8
    *(uint64_t*)0x7fff001fefe8 = v7217;

    // 0x1407ef77f: mov qword ptr [r15 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v7318;

    // 0x140434120: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x41;
    *(uint64_t*)0x7fff001fee38 = 0x140434125;

    // 0x14043412d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x41;
    *(uint64_t*)0x7fff001feff8 = 0x140434131;

    // 0x14000b67c: push rsi
    *(uint8_t*)0x7fff001feff7 = t396;
    *(uint8_t*)0x7fff001feff6 = t397;
    *(uint8_t*)0x7fff001feff5 = t398;
    *(uint8_t*)0x7fff001feff4 = t399;
    *(uint8_t*)0x7fff001feff3 = t400;
    *(uint8_t*)0x7fff001feff2 = t401;
    *(uint8_t*)0x7fff001feff1 = t402;
    *(uint64_t*)0x7fff001feff0 = v7471;

    // 0x14000b67d: push rbx
    *(uint8_t*)0x7fff001fefef = t403;
    *(uint8_t*)0x7fff001fefee = t404;
    *(uint8_t*)0x7fff001fefed = t405;
    *(uint8_t*)0x7fff001fefec = t406;
    *(uint8_t*)0x7fff001fefeb = t407;
    *(uint8_t*)0x7fff001fefea = t408;
    *(uint8_t*)0x7fff001fefe9 = t409;
    *(uint64_t*)0x7fff001fefe8 = v7501;

    // 0x14000b6f3: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xb6;
    *(uint64_t*)0x7fff001fefb8 = 0x14000b6f5;

    // 0xc255d0635949f668: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0xc255d0635949f66a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0xc255d0635949f66c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0xc255d0635949f66e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0xc255d0635949f670: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0xc255d0635949f672: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0xc255d0635949f674: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0xc255d0635949f676: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0xc255d0635949f678: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0xc255d0635949f67a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0xc255d0635949f67c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0xc255d0635949f67e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0xc255d0635949f680: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0xc255d0635949f682: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0xc255d0635949f684: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0xc255d0635949f686: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0xc255d0635949f688: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0xc255d0635949f68a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0xc255d0635949f68c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0xc255d0635949f68e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0xc255d0635949f690: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0xc255d0635949f692: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0xc255d0635949f694: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0xc255d0635949f696: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0xc255d0635949f698: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0xc255d0635949f69a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0xc255d0635949f69c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0xc255d0635949f69e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0xc255d0635949f6a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0xc255d0635949f6a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0xc255d0635949f6a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0xc255d0635949f6a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0xc255d0635949f6a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0xc255d0635949f6aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0xc255d0635949f6ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0xc255d0635949f6ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0xc255d0635949f6b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0xc255d0635949f6b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0xc255d0635949f6b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0xc255d0635949f6b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0xc255d0635949f6b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0xc255d0635949f6ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0xc255d0635949f6bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;
```
