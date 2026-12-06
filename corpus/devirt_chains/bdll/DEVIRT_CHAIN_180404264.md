# Devirtualized pseudocode — chain bdll_180404264

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180404264` |
| seed | `0x730bfe3baa338e01` |
| insns_emulated | `3591` |
| expected_insns | `856` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd758` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 863 |
| raw mem_writes | 6391 |
| stmts after lifting | 2092 |
| constant-only writes before fold | 1132 |
| constant-only writes after fold  | 1132 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 553 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd75a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3000)
    t2 = (v4093 ^ v4091)
    t3 = (v4095 * v4091)
    t4 = (v4106 >> 0x3c)
    t5 = (v4115 >> 0x20)
    t6 = (v4117 >> (zext<64>(extract<7:0>(v4108)) & 0x3f))
    t7 = (v4124 ^ v4102)
    t8 = (v4140 ^ v4138)
    t9 = (v4142 * v4138)
   t10 = (v4153 >> 0x3c)
   t11 = (v4162 >> 0x20)
   t12 = (v4164 >> (zext<64>(extract<7:0>(v4155)) & 0x3f))
   t13 = (v4131 * v4091)
   t14 = (v4171 ^ v4149)
   t15 = (v4182 * v4138)
   t16 = (v4189 ^ v4178)
   t17 = (v4202 ^ v4200)
   t18 = (v4204 * v4200)
   t19 = (v4215 >> 0x3c)
   t20 = (v4224 >> 0x20)
   t21 = (v4226 >> (zext<64>(extract<7:0>(v4217)) & 0x3f))
   t22 = (v4240 ^ v4193)
   t23 = (v4233 ^ v4211)
   t24 = (v4260 * v4200)
   t25 = (v4267 ^ v4178)
   t26 = (v4278 ^ v4271)
   t27 = (v4302 ^ v4300)
   t28 = (v4304 * v4300)
   t29 = (v4315 >> 0x3c)
   t30 = (v4324 >> 0x20)
   t31 = (v4326 >> (zext<64>(extract<7:0>(v4317)) & 0x3f))
   t32 = (v4333 ^ v4311)
   t33 = (v4340 * v4300)
   t34 = (v4347 ^ v4178)
   t35 = (v4358 ^ v4351)
   t36 = (v4422 | v4242)
   t37 = (v4424 | v4367)
   t38 = concat(0x0, ((v4443 == 1) ? 0x1 : 0x0))
   t39 = (v2807 ^ v4447)
   t40 = (v4449 * v4447)
   t41 = (v4460 >> 0x3c)
   t42 = (v4469 >> 0x20)
   t43 = (v4471 >> (zext<64>(extract<7:0>(v4462)) & 0x3f))
   t44 = zext<?>(v4491)
   t45 = (v4478 ^ v4456)
   t46 = (v4510 * v4447)
   t47 = (v4517 ^ v4178)
   t48 = (v4521 - v4528)
   t49 = (v4544 + v4536)
   t50 = (v4546 * v4492)
   t51 = (v4554 + v4528)
   t52 = (v4764 - v4558)
   t53 = (v4977 - v4558)
   t54 = (v4979 - v4787)
   t55 = (v5037 + v4987)
   t56 = (v5209 + v4558)
   t57 = (v5219 - v5211)
   t58 = (v5421 - v4558)
   t59 = (v5423 - v4787)
   t60 = (v5455 + v5447)
   t61 = (v5211 + v2794)
   t62 = (v5481 + v5473)
   t63 = (v5525 | v4405)
   t64 = (v5577 * v5527)
   t65 = (v5585 - v5601)
   t66 = (v5677 + v5605)
   t67 = zext<?>(v5706)
   t68 = zext<?>(v5714)
   t69 = zext<?>(v5789)
   t70 = zext<?>(v5792)
   t71 = zext<?>(v5800)
   t72 = (v5717 >> 0x1b)
   t73 = zext<?>(v5822)
   t74 = zext<?>(v5825)
   t75 = zext<?>(v5842)
   t76 = zext<?>(v5845)
   t77 = concat(0x0, (((~(v5862) & ~(v5866)) == 1) ? 0x1 : 0x0))
   t78 = concat(0x0, (((~(v5879) & ~(v5883)) == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v5887)
   t80 = zext<?>(v5898)
   t81 = zext<?>(v5906)
   t82 = zext<?>(v5915)
   t83 = zext<?>(v5924)
   t84 = (v5916 << 0x1b)
   t85 = (v5953 >> 0x36)
   t86 = zext<?>(v5964)
   t87 = concat(0x0, (((~(v5981) & ~(v5985)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5989)
   t89 = concat(0x0, ((v6010 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v6014)
   t91 = zext<?>(v6022)
   t92 = concat(0x0, (((~(v6039) & ~(v6043)) == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v6047)
   t94 = zext<?>(v6056)
   t95 = concat(0x0, ((v6077 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v6081)
   t97 = zext<?>(v6089)
   t98 = zext<?>(v6097)
   t99 = zext<?>(v6106)
  t100 = zext<?>(v6115)
  t101 = zext<?>(v6124)
  t102 = (v6133 & v5939)
  t103 = (v6125 << 0x36)
  t104 = (v6135 | v6142)
  t105 = (v6156 * v6158)
  t106 = -(v6160)
  t107 = (v6190 - v6164)
  t108 = (v6202 + v6212)
  t109 = (v6192 - v6212)
  t110 = (v6315 * v6158)
  t111 = (v6336 - v6323)
  t112 = (v6352 + v6344)
  t113 = (v6370 - v6362)
  t114 = (v6372 - v6380)
  t115 = (v6396 + v6380)
  t116 = (v6432 | v6158)
  t117 = (v6450 * v6424)
  t118 = (v6499 * v6158)
  t119 = (v6515 - v6523)
  t120 = (v6547 + v6535)
  t121 = (v6561 | v4280)
  t122 = (v6576 - v6574)
  t123 = (v6563 | v4242)
  t124 = concat(extract<63:8>(v6412), ((v6600 == 0) ? 0x1 : 0x0))
  t125 = concat(extract<63:8>(v6412), (((v6600 == 0) ? 0x1 : 0x0) & 0xe0))
  t126 = zext<?>(v6693)
  t127 = (v6694 | v6545)
  t128 = (v6703 * v6696)
  t129 = (v6705 + v6574)
  t130 = (v6908 * v6158)
  t131 = -(v6916)
  t132 = (v6928 + v6920)
  t133 = (v6920 - v6938)
  t134 = (v6950 + v6942)
  t135 = (v6972 + v6964)
  t136 = (v6994 + v6986)
  t137 = (v7008 + v6916)
  t138 = (v7016 + v6938)
  t139 = (v7056 + v7048)
  t140 = (v7058 + v6602)
  t141 = (v7266 * v7264)
  t142 = (v7272 >> 0x20)
  t143 = (v7281 >> 0x3c)
  t144 = (v7274 >> (zext<64>(extract<7:0>(v7283)) & 0x3f))
  t145 = (v7290 ^ v7268)
  t146 = (v7297 * v7264)
  t147 = (v7304 ^ v7262)
  t148 = (v7315 * v7308)
  t149 = -(v7317)
  t150 = (v7333 * v7308)
  t151 = -(v7335)
  t152 = (v7351 * v7308)
  t153 = -(v7353)
  t154 = (v7369 * v7308)
  t155 = -(v7371)
  t156 = (v7387 * v7308)
  t157 = (v7393 ^ v7262)
  t158 = (v7395 ^ v7389)
  t159 = (v7409 * v7308)
  t160 = (v7415 - v7411)
  t161 = extract<63:56>(v2059)
  t162 = extract<55:48>(v2059)
  t163 = extract<47:40>(v2059)
  t164 = extract<39:32>(v2059)
  t165 = extract<31:24>(v2059)
  t166 = extract<23:16>(v2059)
  t167 = extract<15:8>(v2059)
  t168 = extract<63:56>(v2050)
  t169 = extract<55:48>(v2050)
  t170 = extract<47:40>(v2050)
  t171 = extract<39:32>(v2050)
  t172 = extract<31:24>(v2050)
  t173 = extract<23:16>(v2050)
  t174 = extract<15:8>(v2050)
  t175 = extract<63:56>(v2056)
  t176 = extract<55:48>(v2056)
  t177 = extract<47:40>(v2056)
  t178 = extract<39:32>(v2056)
  t179 = extract<31:24>(v2056)
  t180 = extract<23:16>(v2056)
  t181 = extract<15:8>(v2056)
  t182 = extract<63:56>(v2048)
  t183 = extract<55:48>(v2048)
  t184 = extract<47:40>(v2048)
  t185 = extract<39:32>(v2048)
  t186 = extract<31:24>(v2048)
  t187 = extract<23:16>(v2048)
  t188 = extract<15:8>(v2048)
  t189 = extract<63:56>(v2049)
  t190 = extract<55:48>(v2049)
  t191 = extract<47:40>(v2049)
  t192 = extract<39:32>(v2049)
  t193 = extract<31:24>(v2049)
  t194 = extract<23:16>(v2049)
  t195 = extract<15:8>(v2049)
  t196 = extract<63:56>(v2055)
  t197 = extract<55:48>(v2055)
  t198 = extract<47:40>(v2055)
  t199 = extract<39:32>(v2055)
  t200 = extract<31:24>(v2055)
  t201 = extract<23:16>(v2055)
  t202 = extract<15:8>(v2055)
  t203 = extract<63:56>(v2054)
  t204 = extract<55:48>(v2054)
  t205 = extract<47:40>(v2054)
  t206 = extract<39:32>(v2054)
  t207 = extract<31:24>(v2054)
  t208 = extract<23:16>(v2054)
  t209 = extract<15:8>(v2054)
  t210 = extract<63:56>(v2051)
  t211 = extract<55:48>(v2051)
  t212 = extract<47:40>(v2051)
  t213 = extract<39:32>(v2051)
  t214 = extract<31:24>(v2051)
  t215 = extract<23:16>(v2051)
  t216 = extract<15:8>(v2051)
  t217 = extract<63:56>(v2247)
  t218 = extract<55:48>(v2247)
  t219 = extract<47:40>(v2247)
  t220 = extract<39:32>(v2247)
  t221 = extract<31:24>(v2247)
  t222 = extract<23:16>(v2247)
  t223 = extract<15:8>(v2247)
  t224 = extract<63:56>(v2058)
  t225 = extract<55:48>(v2058)
  t226 = extract<47:40>(v2058)
  t227 = extract<39:32>(v2058)
  t228 = extract<31:24>(v2058)
  t229 = extract<23:16>(v2058)
  t230 = extract<15:8>(v2058)
  t231 = extract<63:56>(v2053)
  t232 = extract<55:48>(v2053)
  t233 = extract<47:40>(v2053)
  t234 = extract<39:32>(v2053)
  t235 = extract<31:24>(v2053)
  t236 = extract<23:16>(v2053)
  t237 = extract<15:8>(v2053)
  t238 = extract<63:56>(v2057)
  t239 = extract<55:48>(v2057)
  t240 = extract<47:40>(v2057)
  t241 = extract<39:32>(v2057)
  t242 = extract<31:24>(v2057)
  t243 = extract<23:16>(v2057)
  t244 = extract<15:8>(v2057)
  t245 = extract<63:56>(v2809)
  t246 = extract<55:48>(v2809)
  t247 = extract<47:40>(v2809)
  t248 = extract<39:32>(v2809)
  t249 = extract<31:24>(v2809)
  t250 = extract<23:16>(v2809)
  t251 = extract<15:8>(v2809)
  t252 = extract<63:56>(v2933)
  t253 = extract<55:48>(v2933)
  t254 = extract<47:40>(v2933)
  t255 = extract<39:32>(v2933)
  t256 = extract<31:24>(v2933)
  t257 = extract<23:16>(v2933)
  t258 = extract<15:8>(v2933)
  t259 = extract<63:56>(v2948)
  t260 = extract<55:48>(v2948)
  t261 = extract<47:40>(v2948)
  t262 = extract<39:32>(v2948)
  t263 = extract<31:24>(v2948)
  t264 = extract<23:16>(v2948)
  t265 = extract<15:8>(v2948)
  t266 = extract<63:56>(v2961)
  t267 = extract<55:48>(v2961)
  t268 = extract<47:40>(v2961)
  t269 = extract<39:32>(v2961)
  t270 = extract<31:24>(v2961)
  t271 = extract<23:16>(v2961)
  t272 = extract<15:8>(v2961)
  t273 = extract<63:56>(v2974)
  t274 = extract<55:48>(v2974)
  t275 = extract<47:40>(v2974)
  t276 = extract<39:32>(v2974)
  t277 = extract<31:24>(v2974)
  t278 = extract<23:16>(v2974)
  t279 = extract<15:8>(v2974)
  t280 = extract<63:56>(v2987)
  t281 = extract<55:48>(v2987)
  t282 = extract<47:40>(v2987)
  t283 = extract<39:32>(v2987)
  t284 = extract<31:24>(v2987)
  t285 = extract<23:16>(v2987)
  t286 = extract<15:8>(v2987)
  t287 = extract<31:0>(v2247)
  t288 = extract<63:56>(v3001)
  t289 = extract<55:48>(v3001)
  t290 = extract<47:40>(v3001)
  t291 = extract<39:32>(v3001)
  t292 = extract<63:56>(v4242)
  t293 = extract<55:48>(v4242)
  t294 = extract<47:40>(v4242)
  t295 = extract<39:32>(v4242)
  t296 = extract<31:24>(v4242)
  t297 = extract<23:16>(v4242)
  t298 = extract<15:8>(v4242)
  t299 = extract<63:56>(v4280)
  t300 = extract<55:48>(v4280)
  t301 = extract<47:40>(v4280)
  t302 = extract<39:32>(v4280)
  t303 = extract<31:24>(v4280)
  t304 = extract<23:16>(v4280)
  t305 = extract<15:8>(v4280)
  t306 = extract<63:56>(v4360)
  t307 = extract<55:48>(v4360)
  t308 = extract<47:40>(v4360)
  t309 = extract<39:32>(v4360)
  t310 = extract<31:24>(v4360)
  t311 = extract<23:16>(v4360)
  t312 = extract<15:8>(v4360)
  t313 = (extract<31:0>(v4445) & 0x1)
  t314 = extract<63:56>(v4492)
  t315 = extract<55:48>(v4492)
  t316 = extract<47:40>(v4492)
  t317 = extract<39:32>(v4492)
  t318 = extract<31:24>(v4491)
  t319 = extract<23:16>(v4491)
  t320 = extract<15:8>(v4491)
  t321 = extract<63:56>(v5506)
  t322 = extract<55:48>(v5506)
  t323 = extract<47:40>(v5506)
  t324 = extract<39:32>(v5506)
  t325 = extract<31:24>(v5506)
  t326 = extract<23:16>(v5506)
  t327 = extract<15:8>(v5506)
  t328 = extract<63:56>(v5527)
  t329 = extract<55:48>(v5527)
  t330 = extract<47:40>(v5527)
  t331 = extract<39:32>(v5527)
  t332 = extract<31:24>(v5527)
  t333 = extract<23:16>(v5527)
  t334 = extract<15:8>(v5527)
  t335 = extract<63:56>(v5681)
  t336 = extract<55:48>(v5681)
  t337 = extract<47:40>(v5681)
  t338 = extract<39:32>(v5681)
  t339 = extract<31:24>(v5681)
  t340 = extract<23:16>(v5681)
  t341 = extract<15:8>(v5681)
  t342 = extract<31:0>(v5704)
  t343 = extract<63:56>(v5754)
  t344 = extract<55:48>(v5754)
  t345 = extract<47:40>(v5754)
  t346 = extract<39:32>(v5754)
  t347 = extract<31:24>(v5754)
  t348 = extract<23:16>(v5754)
  t349 = extract<15:8>(v5754)
  t350 = extract<31:0>(v5717)
  t351 = (v5789 & 0x7ffffff)
  t352 = (v5714 & 0x7ffffff)
  t353 = extract<31:0>(v5815)
  t354 = (v5822 & 0x7ffffff)
  t355 = (v5792 - v5800)
  t356 = -(v5800)
  t357 = (v5842 + extract<31:0>(v5868))
  t358 = (v5887 & 0x7ffffff)
  t359 = (v5887 - v5845)
  t360 = (v5906 - extract<31:0>(v5885))
  t361 = (0x7ffffff & v5915)
  t362 = extract<31:0>(v5955)
  t363 = (v5825 - v5898)
  t364 = extract<31:0>(v5868)
  t365 = (v5989 & 0x7ffffff)
  t366 = (extract<31:0>(v6012) & extract<31:0>(v5868))
  t367 = (v6014 | extract<31:0>(v5987))
  t368 = (v5924 - v5898)
  t369 = (v5845 + extract<31:0>(v5885))
  t370 = -(v6047)
  t371 = (v6056 & 0x7ffffff)
  t372 = (extract<31:0>(v6079) & extract<31:0>(v5885))
  t373 = (v6081 | extract<31:0>(v6045))
  t374 = (v6089 + v5964)
  t375 = (v6106 + v6022)
  t376 = (v6115 - v6097)
  t377 = extract<63:56>(v6247)
  t378 = extract<55:48>(v6247)
  t379 = extract<47:40>(v6247)
  t380 = extract<39:32>(v6247)
  t381 = extract<31:24>(v6247)
  t382 = extract<23:16>(v6247)
  t383 = extract<15:8>(v6247)
  t384 = extract<63:56>(v6602)
  t385 = extract<55:48>(v6602)
  t386 = extract<47:40>(v6602)
  t387 = extract<39:32>(v6602)
  t388 = extract<31:24>(v6602)
  t389 = extract<23:16>(v6602)
  t390 = extract<15:8>(v6602)
  t391 = extract<63:56>(v6617)
  t392 = extract<55:48>(v6617)
  t393 = extract<47:40>(v6617)
  t394 = extract<39:32>(v6617)
  t395 = extract<31:24>(v6617)
  t396 = extract<23:16>(v6617)
  t397 = extract<15:8>(v6617)
  t398 = extract<63:56>(v6630)
  t399 = extract<55:48>(v6630)
  t400 = extract<47:40>(v6630)
  t401 = extract<39:32>(v6630)
  t402 = extract<31:24>(v6630)
  t403 = extract<23:16>(v6630)
  t404 = extract<15:8>(v6630)
  t405 = extract<63:56>(v6412)
  t406 = extract<55:48>(v6412)
  t407 = extract<47:40>(v6412)
  t408 = extract<39:32>(v6412)
  t409 = extract<31:24>(v6412)
  t410 = extract<23:16>(v6412)
  t411 = extract<15:8>(v6412)
  t412 = extract<63:56>(v6461)
  t413 = extract<55:48>(v6461)
  t414 = extract<47:40>(v6461)
  t415 = extract<39:32>(v6461)
  t416 = extract<31:24>(v6461)
  t417 = extract<23:16>(v6461)
  t418 = extract<15:8>(v6461)
  t419 = extract<63:56>(v6559)
  t420 = extract<55:48>(v6559)
  t421 = extract<47:40>(v6559)
  t422 = extract<39:32>(v6559)
  t423 = extract<31:24>(v6559)
  t424 = extract<23:16>(v6559)
  t425 = extract<15:8>(v6559)
  t426 = (((v6600 == 0) ? 0x1 : 0x0) & 0xe0)
  t427 = zext<?>(v6692)
  t428 = extract<63:56>(v6709)
  t429 = extract<55:48>(v6709)
  t430 = extract<47:40>(v6709)
  t431 = extract<39:32>(v6709)
  t432 = extract<31:24>(v6709)
  t433 = extract<23:16>(v6709)
  t434 = extract<15:8>(v6709)
  t435 = extract<63:56>(v7124)
  t436 = extract<55:48>(v7124)
  t437 = extract<47:40>(v7124)
  t438 = extract<39:32>(v7124)
  t439 = extract<31:24>(v7124)
  t440 = extract<23:16>(v7124)
  t441 = extract<15:8>(v7124)
  t442 = extract<63:56>(v7128)
  t443 = extract<55:48>(v7128)
  t444 = extract<47:40>(v7128)
  t445 = extract<39:32>(v7128)
  t446 = extract<31:24>(v7128)
  t447 = extract<23:16>(v7128)
  t448 = extract<15:8>(v7128)
  t449 = extract<63:56>(v7144)
  t450 = extract<55:48>(v7144)
  t451 = extract<47:40>(v7144)
  t452 = extract<39:32>(v7144)
  t453 = extract<31:24>(v7144)
  t454 = extract<23:16>(v7144)
  t455 = extract<15:8>(v7144)
  t456 = extract<63:56>(v7102)
  t457 = extract<55:48>(v7102)
  t458 = extract<47:40>(v7102)
  t459 = extract<39:32>(v7102)
  t460 = extract<31:24>(v7102)
  t461 = extract<23:16>(v7102)
  t462 = extract<15:8>(v7102)
  t463 = extract<63:56>(v7136)
  t464 = extract<55:48>(v7136)
  t465 = extract<47:40>(v7136)
  t466 = extract<39:32>(v7136)
  t467 = extract<31:24>(v7136)
  t468 = extract<23:16>(v7136)
  t469 = extract<15:8>(v7136)
  t470 = extract<7:0>(v7411)
  t471 = (0x2 * extract<7:0>(v7411))
  t472 = (0x3 * extract<7:0>(v7411))
  t473 = (0x4 * extract<7:0>(v7411))
  t474 = (0x5 * extract<7:0>(v7411))
  t475 = (0x6 * extract<7:0>(v7411))
  t476 = (0x7 * extract<7:0>(v7411))
  t477 = (0x8 * extract<7:0>(v7411))
  t478 = (0x9 * extract<7:0>(v7411))
  t479 = (0xa * extract<7:0>(v7411))
  t480 = (0xb * extract<7:0>(v7411))
  t481 = (0xc * extract<7:0>(v7411))
  t482 = (0xd * extract<7:0>(v7411))
  t483 = (0xe * extract<7:0>(v7411))
  t484 = (0xf * extract<7:0>(v7411))
  t485 = (0x10 * extract<7:0>(v7411))
  t486 = (0x11 * extract<7:0>(v7411))
  t487 = (0x12 * extract<7:0>(v7411))
  t488 = (0x13 * extract<7:0>(v7411))
  t489 = (0x14 * extract<7:0>(v7411))
  t490 = (0x15 * extract<7:0>(v7411))
  t491 = (0x16 * extract<7:0>(v7411))
  t492 = (0x17 * extract<7:0>(v7411))
  t493 = (0x18 * extract<7:0>(v7411))
  t494 = (0x19 * extract<7:0>(v7411))
  t495 = (0x1a * extract<7:0>(v7411))
  t496 = (0x1b * extract<7:0>(v7411))
  t497 = (0x1c * extract<7:0>(v7411))
  t498 = (0x1d * extract<7:0>(v7411))
  t499 = (0x1e * extract<7:0>(v7411))
  t500 = (0x1f * extract<7:0>(v7411))
  t501 = (0x20 * extract<7:0>(v7411))
  t502 = (0x21 * extract<7:0>(v7411))
  t503 = (0x22 * extract<7:0>(v7411))
  t504 = (0x23 * extract<7:0>(v7411))
  t505 = (0x24 * extract<7:0>(v7411))
  t506 = (0x25 * extract<7:0>(v7411))
  t507 = (0x26 * extract<7:0>(v7411))
  t508 = (0x27 * extract<7:0>(v7411))
  t509 = (0x28 * extract<7:0>(v7411))
  t510 = (0x29 * extract<7:0>(v7411))
  t511 = (0x2a * extract<7:0>(v7411))
  t512 = (0x2b * extract<7:0>(v7411))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812cf305: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a55545: mov rbp, rsp
    rbp = v2770;

    // 0x180a5554f: mov rsi, r12
    rsi = v2673;

    // 0x180a55552: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180a5555d: mov r12, qword ptr [r12 + 8]
    r12 = v2059;

    // 0x180a55562: mov rax, qword ptr [rsi + 0x38]
    rax = v2050;

    // 0x180a5556a: mov r8, qword ptr [rsi + 0xc0]
    r8 = v2398;

    // 0x180a55571: mov rbx, qword ptr [rsi + 0x198]
    rbx = v2731;

    // 0x180a555b1: mov r10, rcx
    r10 = v2868;

    // 0x180a555b7: mov rdi, r10
    rdi = v2872;

    // 0x180a555ca: mov r14, qword ptr [rsi + 0x50]
    r14 = v2234;

    // 0x180a555ce: imul r9, r13
    r9 = v2892;

    // 0x180a555df: mov rax, qword ptr [rsi + 0x78]
    rax = v2048;

    // 0x180a555ee: mov rdi, qword ptr [rsi + 0x80]
    rdi = v2049;

    // 0x180a555fc: mov rdi, qword ptr [rsi + 0xa0]
    rdi = v2055;

    // 0x180a5560a: mov rax, qword ptr [rsi + 0xb8]
    rax = v2054;

    // 0x180a55615: mov rdi, qword ptr [rsi + 0xc8]
    rdi = v2051;

    // 0x180a55623: mov edi, dword ptr [rsi + 0xf0]
    rdi = t1;

    // 0x180a5563b: mov rax, qword ptr [rsi + 0x170]
    rax = v2411;

    // 0x180a55665: mov rdx, r10
    rdx = v2872;

    // 0x180a55678: imul r9, r13
    r9 = v3076;

    // 0x180a55692: mov r11, rcx
    r11 = v3113;

    // 0x180a556ea: mov rsi, rbx
    rsi = v2824;

    // 0x180a55701: add rdx, r9
    rdx = v3232;

    // 0x180a5574b: add rdx, r9
    rdx = v3316;

    // 0x180a55769: mov rdx, r14
    rdx = v2900;

    // 0x180a5578f: imul rcx, r13
    rcx = v3399;

    // 0x180a557b7: imul r9, r15
    r9 = v3438;

    // 0x180a557bb: mov rdx, r10
    rdx = v2872;

    // 0x180a557db: add rcx, r11
    rcx = v3497;

    // 0x180a557fd: mov rcx, r10
    rcx = v2872;

    // 0x180a5581a: imul r11, r9
    r11 = v3553;

    // 0x180a55851: mov rdi, rsi
    rdi = v3204;

    // 0x180a55868: imul rcx, r9
    rcx = v3672;

    // 0x180a5587c: mov r9, qword ptr [rbp - 0x20]
    r9 = v3162;

    // 0x180a55880: mov r10, r9
    r10 = v3702;

    // 0x180a55883: xor r10, r8
    r10 = v3700;

    // 0x180a5588a: mov rcx, r10
    rcx = v3713;

    // 0x180a55891: mov rax, r10
    rax = v3713;

    // 0x180a558a5: mov rbx, r9
    rbx = v3702;

    // 0x180a558a8: mov rsi, r9
    rsi = v3702;

    // 0x180a558ab: xor rbx, r11
    rbx = v3742;

    // 0x180a558b2: mov rcx, rbx
    rcx = v3755;

    // 0x180a558b9: mov r9, rbx
    r9 = v3755;

    // 0x180a558db: mov r11, rsi
    r11 = v3746;

    // 0x180a558de: xor r11, r10
    r11 = v3806;

    // 0x180a558e5: mov rcx, r11
    rcx = v3817;

    // 0x180a558ec: mov r8, r11
    r8 = v3817;

    // 0x180a5590a: mov r11, rsi
    r11 = v3746;

    // 0x180a5590d: mov r14, rsi
    r14 = v3746;

    // 0x180a55910: xor r11, r10
    r11 = v3864;

    // 0x180a55917: mov rcx, r11
    rcx = v3877;

    // 0x180a5591e: mov rbx, r11
    rbx = v3877;

    // 0x180a55980: xor r14, r11
    r14 = v4003;

    // 0x180a55987: mov rcx, r14
    rcx = v4012;

    // 0x180a5598e: mov r15, r14
    r15 = v4012;

    // 0x180a559c8: mov rbx, r12
    rbx = v2807;

    // 0x180a559cb: xor rbx, r11
    rbx = t2;

    // 0x180a559ce: imul rbx, r11
    rbx = t3;

    // 0x180a559d2: mov rcx, rbx
    rcx = v4102;

    // 0x180a559d5: shr rcx, 0x3c
    rcx = t4;

    // 0x180a559d9: mov r9, rbx
    r9 = v4102;

    // 0x180a559dc: shr r9, 0x20
    r9 = t5;

    // 0x180a559e0: shr r9, cl
    r9 = t6;

    // 0x180a559e3: xor r9, rbx
    r9 = t7;

    // 0x180a559f0: mov r15, r12
    r15 = v2807;

    // 0x180a559f3: xor r15, r14
    r15 = t8;

    // 0x180a559f6: imul r15, r14
    r15 = t9;

    // 0x180a559fa: mov rcx, r15
    rcx = v4149;

    // 0x180a559fd: shr rcx, 0x3c
    rcx = t10;

    // 0x180a55a01: mov rbx, r15
    rbx = v4149;

    // 0x180a55a04: shr rbx, 0x20
    rbx = t11;

    // 0x180a55a08: shr rbx, cl
    rbx = t12;

    // 0x180a55a0b: imul r9, r11
    r9 = t13;

    // 0x180a55a0f: xor rbx, r15
    rbx = t14;

    // 0x180a55a12: imul rbx, r14
    rbx = t15;

    // 0x180a55a16: xor rbx, r9
    rbx = t16;

    // 0x180a55a23: mov r14, r12
    r14 = v2807;

    // 0x180a55a26: xor r14, r11
    r14 = t17;

    // 0x180a55a29: imul r14, r11
    r14 = t18;

    // 0x180a55a2d: mov rcx, r14
    rcx = v4211;

    // 0x180a55a30: shr rcx, 0x3c
    rcx = t19;

    // 0x180a55a34: mov r15, r14
    r15 = v4211;

    // 0x180a55a37: shr r15, 0x20
    r15 = t20;

    // 0x180a55a3b: shr r15, cl
    r15 = t21;

    // 0x180a55a48: xor rax, rbx
    rax = t22;

    // 0x180a55a52: xor r15, r14
    r15 = t23;

    // 0x180a55a55: imul r15, r11
    r15 = t24;

    // 0x180a55a59: xor r15, r9
    r15 = t25;

    // 0x180a55a66: xor rcx, r15
    rcx = t26;

    // 0x180a55a69: mov rsi, rcx
    rsi = v4280;

    // 0x180a55a7d: mov rbx, r12
    rbx = v2807;

    // 0x180a55a80: xor rbx, r11
    rbx = t27;

    // 0x180a55a83: imul rbx, r11
    rbx = t28;

    // 0x180a55a87: mov rcx, rbx
    rcx = v4311;

    // 0x180a55a8a: shr rcx, 0x3c
    rcx = t29;

    // 0x180a55a8e: mov r14, rbx
    r14 = v4311;

    // 0x180a55a91: shr r14, 0x20
    r14 = t30;

    // 0x180a55a95: shr r14, cl
    r14 = t31;

    // 0x180a55a98: xor r14, rbx
    r14 = t32;

    // 0x180a55a9b: imul r14, r11
    r14 = t33;

    // 0x180a55a9f: xor r14, r9
    r14 = t34;

    // 0x180a55aac: xor rcx, r14
    rcx = t35;

    // 0x180a55aaf: mov rbx, rcx
    rbx = v4360;

    // 0x180a55ac0: mov r15, qword ptr [rbp - 0x68]
    r15 = v3204;

    // 0x180a55ad1: sub r11, r8
    r11 = v4395;

    // 0x180a55adb: imul r11, rcx
    r11 = v4397;

    // 0x180a55adf: mov rcx, rsi
    rcx = v4287;

    // 0x180a55ae2: or rcx, rax
    rcx = t36;

    // 0x180a55ae7: or rcx, rbx
    rcx = t37;

    // 0x180a55aea: sete al
    rax = t38;

    // 0x180a55af7: xor r12, rbx
    r12 = t39;

    // 0x180a55afa: imul r12, rbx
    r12 = t40;

    // 0x180a55afe: mov rcx, r12
    rcx = v4456;

    // 0x180a55b01: shr rcx, 0x3c
    rcx = t41;

    // 0x180a55b05: mov r14, r12
    r14 = v4456;

    // 0x180a55b08: shr r14, 0x20
    r14 = t42;

    // 0x180a55b0c: shr r14, cl
    r14 = t43;

    // 0x180a55b1d: and eax, r13d
    rax = t44;

    // 0x180a55b24: xor r14, r12
    r14 = t45;

    // 0x180a55b27: imul r14, rbx
    r14 = t46;

    // 0x180a55b2b: xor r14, r9
    r14 = t47;

    // 0x180a55b2e: add r11, r8
    r11 = v4418;

    // 0x180a55b31: sub r14, r11
    r14 = t48;

    // 0x180a55b3e: add rdx, r14
    rdx = t49;

    // 0x180a55b41: imul rdx, rax
    rdx = t50;

    // 0x180a55b45: add rdx, r11
    rdx = t51;

    // 0x180a55b52: mov r13, qword ptr [rbp - 0x40]
    r13 = v3519;

    // 0x180a55b56: mov r8, r13
    r8 = v4568;

    // 0x180a55b59: xor r8, rax
    r8 = v4566;

    // 0x180a55b60: mov rcx, r8
    rcx = v4579;

    // 0x180a55b67: mov rsi, r8
    rsi = v4579;

    // 0x180a55b7e: mov r10, r13
    r10 = v4568;

    // 0x180a55b81: xor r10, r9
    r10 = v4615;

    // 0x180a55b88: mov rcx, r10
    rcx = v4626;

    // 0x180a55b8f: mov r8, r10
    r8 = v4626;

    // 0x180a55bb1: mov r9, r13
    r9 = v4568;

    // 0x180a55bb4: xor r9, rax
    r9 = v4677;

    // 0x180a55bbb: mov rcx, r9
    rcx = v4688;

    // 0x180a55bc2: mov r10, r9
    r10 = v4688;

    // 0x180a55bf3: mov r9, qword ptr [rbp - 0x18]
    r9 = v3192;

    // 0x180a55c04: sub r12, rdx
    r12 = t52;

    // 0x180a55c0e: imul r12, rdi
    r12 = v4766;

    // 0x180a55c25: mov r8, r13
    r8 = v4568;

    // 0x180a55c28: xor r8, rdi
    r8 = v4807;

    // 0x180a55c2f: mov rcx, r8
    rcx = v4818;

    // 0x180a55c36: mov r9, r8
    r9 = v4818;

    // 0x180a55c5d: mov r9, rdi
    r9 = v4882;

    // 0x180a55c6a: mov r8, r13
    r8 = v4568;

    // 0x180a55c6d: xor r8, rdi
    r8 = v4886;

    // 0x180a55c74: mov rcx, r8
    rcx = v4897;

    // 0x180a55c7b: mov r10, r8
    r10 = v4897;

    // 0x180a55c8b: mov rax, r9
    rax = v4928;

    // 0x180a55ca3: mov rdi, r10
    rdi = v4959;

    // 0x180a55ca6: sub rdi, rdx
    rdi = t53;

    // 0x180a55ca9: sub rdi, r12
    rdi = t54;

    // 0x180a55cb6: mov r11, qword ptr [rbp - 0x78]
    r11 = v3027;

    // 0x180a55cba: mov r10, r11
    r10 = v4997;

    // 0x180a55cbd: xor r10, r9
    r10 = v4995;

    // 0x180a55cc4: mov rcx, r10
    rcx = v5008;

    // 0x180a55ccb: mov r8, r10
    r8 = v5008;

    // 0x180a55cdf: add rsi, rdi
    rsi = t55;

    // 0x180a55cf3: mov r9, r11
    r9 = v4997;

    // 0x180a55cf6: xor r9, rdi
    r9 = v5058;

    // 0x180a55cfd: mov rcx, r9
    rcx = v5069;

    // 0x180a55d04: mov r10, r9
    r10 = v5069;

    // 0x180a55d2f: mov r10, r11
    r10 = v4997;

    // 0x180a55d32: mov r14, r11
    r14 = v4997;

    // 0x180a55d35: xor r10, rdi
    r10 = v5125;

    // 0x180a55d3c: mov rcx, r10
    rcx = v5138;

    // 0x180a55d43: mov r11, r10
    r11 = v5138;

    // 0x180a55d4a: shr r11, cl
    r11 = v5153;

    // 0x180a55d6b: mov r15, qword ptr [rbp - 0x30]
    r15 = v3158;

    // 0x180a55d72: lea rdi, [r12 + rsi]
    rdi = v4787;

    // 0x180a55d76: add rdi, rdx
    rdi = t56;

    // 0x180a55d83: sub r10, rdi
    r10 = t57;

    // 0x180a55da5: mov r11, r14
    r11 = v5129;

    // 0x180a55da8: mov rax, r14
    rax = v5129;

    // 0x180a55dab: xor r11, r9
    r11 = v5255;

    // 0x180a55db2: mov rcx, r11
    rcx = v5268;

    // 0x180a55db9: mov r14, r11
    r14 = v5268;

    // 0x180a55de4: mov r14, r9
    r14 = v5339;

    // 0x180a55df1: mov r11, rax
    r11 = v5259;

    // 0x180a55df4: xor r11, r9
    r11 = v5343;

    // 0x180a55dfb: mov rcx, r11
    rcx = v5354;

    // 0x180a55e02: mov rax, r11
    rax = v5354;

    // 0x180a55e20: mov rcx, rax
    rcx = v5403;

    // 0x180a55e23: sub rcx, rdx
    rcx = t58;

    // 0x180a55e26: sub rcx, r12
    rcx = t59;

    // 0x180a55e29: sub rcx, rsi
    rcx = v5431;

    // 0x180a55e2c: sub rcx, r10
    rcx = v5439;

    // 0x180a55e39: add rax, rcx
    rax = t60;

    // 0x180a55e3c: add rdi, qword ptr [rbp - 0x88]
    rdi = t61;

    // 0x180a55e43: add rdi, r10
    rdi = v5465;

    // 0x180a55e50: add rcx, rdi
    rcx = t62;

    // 0x180a55e5e: add rcx, rax
    rcx = v5483;

    // 0x180a55e68: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4492;

    // 0x180a55e6c: or rdi, qword ptr [rbp - 0x28]
    rdi = t63;

    // 0x180a55e74: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2809;

    // 0x180a55e78: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3042;

    // 0x180a55e7c: sub rcx, rdx
    rcx = v5545;

    // 0x180a55e7f: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4073;

    // 0x180a55e83: mov rax, rsi
    rax = v5557;

    // 0x180a55e8a: mov r8, rcx
    r8 = v5549;

    // 0x180a55e8d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3014;

    // 0x180a55e91: sub rcx, rdx
    rcx = v5567;

    // 0x180a55e94: sub rcx, rax
    rcx = v5569;

    // 0x180a55e97: sub r8, rax
    r8 = v5565;

    // 0x180a55e9a: add rax, rdx
    rax = v5547;

    // 0x180a55e9d: imul rcx, rdi
    rcx = t64;

    // 0x180a55ea1: add rax, rcx
    rax = v5601;

    // 0x180a55ea4: sub r8, rcx
    r8 = t65;

    // 0x180a55ea7: or r14, r13
    r14 = v5229;

    // 0x180a55eb1: mov rcx, r14
    rcx = v5621;

    // 0x180a55eb4: or rcx, qword ptr [rbp - 0x50]
    rcx = v4774;

    // 0x180a55ebc: or rcx, qword ptr [rbp - 0x18]
    rcx = v5641;

    // 0x180a55ec4: imul r8, rcx
    r8 = v5613;

    // 0x180a55ec8: add r8, rax
    r8 = t66;

    // 0x180a55ecf: mov r15, qword ptr [rbp - 0x40]
    r15 = v3519;

    // 0x180a55ed6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2974;

    // 0x180a55eda: or eax, ecx
    rax = t67;

    // 0x180a55edc: lea r10d, [r15 + rcx]
    r10 = t68;

    // 0x180a55ee0: mov rdx, rcx
    rdx = v5704;

    // 0x180a55ee3: mov ebx, r10d
    rbx = t68;

    // 0x180a55ee9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3162;

    // 0x180a55eed: mov r9, rcx
    r9 = v5729;

    // 0x180a55efa: mov rax, qword ptr [rbp - 0x10]
    rax = v2933;

    // 0x180a55efe: sub rax, rcx
    rax = v5752;

    // 0x180a55f05: mov r13, rsi
    r13 = v5557;

    // 0x180a55f0c: sub r9, r13
    r9 = v5733;

    // 0x180a55f14: mov r8d, edx
    r8 = t69;

    // 0x180a55f17: and r8d, esi
    r8 = t70;

    // 0x180a55f1a: and ebx, esi
    rbx = t71;

    // 0x180a55f1f: shr rdx, 0x1b
    rdx = t72;

    // 0x180a55f23: mov r14d, edx
    r14 = t73;

    // 0x180a55f26: and r14d, esi
    r14 = t74;

    // 0x180a55f29: mov rax, r15
    rax = v5700;

    // 0x180a55f30: lea r11d, [rax + rdx]
    r11 = t75;

    // 0x180a55f34: or edx, eax
    rdx = t76;

    // 0x180a55f3b: seta dil
    rdi = t77;

    // 0x180a55f45: seta r12b
    r12 = t78;

    // 0x180a55f49: add r11d, edi
    r11 = t79;

    // 0x180a55f4c: mov ebx, r11d
    rbx = t79;

    // 0x180a55f4f: and ebx, esi
    rbx = t80;

    // 0x180a55f51: sub r11d, edx
    r11 = t81;

    // 0x180a55f54: sub r11d, r12d
    r11 = t82;

    // 0x180a55f57: and esi, r11d
    rsi = t83;

    // 0x180a55f5a: shl r11, 0x1b
    r11 = t84;

    // 0x180a55f5e: or r10, r11
    r10 = v5932;

    // 0x180a55f65: mov r8, qword ptr [rbp - 0x60]
    r8 = v2974;

    // 0x180a55f69: shr r8, 0x36
    r8 = t85;

    // 0x180a55f70: or r11d, r8d
    r11 = t86;

    // 0x180a55f78: seta cl
    rcx = t87;

    // 0x180a55f7b: add eax, edi
    rax = t88;

    // 0x180a55f85: sete r14b
    r14 = t89;

    // 0x180a55f89: and r14d, edi
    r14 = t90;

    // 0x180a55f8c: or r14d, ecx
    r14 = t91;

    // 0x180a55f93: seta al
    rax = t92;

    // 0x180a55f96: add edx, r12d
    rdx = t93;

    // 0x180a55f99: neg edx
    rdx = t94;

    // 0x180a55fa3: sete cl
    rcx = t95;

    // 0x180a55fa6: and ecx, r12d
    rcx = t96;

    // 0x180a55fa9: or ecx, eax
    rcx = t97;

    // 0x180a55fab: add ecx, r11d
    rcx = t98;

    // 0x180a55fae: add r15d, r8d
    r15 = t99;

    // 0x180a55fb1: add r15d, r14d
    r15 = t100;

    // 0x180a55fb4: sub r15d, ecx
    r15 = t101;

    // 0x180a55fc1: and rbx, r10
    rbx = t102;

    // 0x180a55fc4: shl r15, 0x36
    r15 = t103;

    // 0x180a55fc8: or rbx, r15
    rbx = t104;

    // 0x180a55fcb: lea rax, [r9 + rbx]
    rax = v6149;

    // 0x180a55fcf: mov r12, qword ptr [rbp - 0x48]
    r12 = v5527;

    // 0x180a55fd3: imul rax, r12
    rax = t105;

    // 0x180a55fd7: add r13, rax
    r13 = v6160;

    // 0x180a55fda: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3519;

    // 0x180a55fde: add r9, rcx
    r9 = v6172;

    // 0x180a55fe1: sub r9, rax
    r9 = t106;

    // 0x180a55fe4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5754;

    // 0x180a55fe8: sub rdx, r13
    rdx = t107;

    // 0x180a55feb: mov rax, qword ptr [rbp - 0x20]
    rax = v3162;

    // 0x180a55fef: add rax, r13
    rax = v6164;

    // 0x180a55ff2: mov r14, qword ptr [rbp - 0x50]
    r14 = v4774;

    // 0x180a55ff6: imul r9, r14
    r9 = v6182;

    // 0x180a55ffa: add rax, r9
    rax = t108;

    // 0x180a55ffd: sub rdx, r9
    rdx = t109;

    // 0x180a56000: mov r15, qword ptr [rbp - 0x18]
    r15 = v4928;

    // 0x180a56004: mov r11, qword ptr [rbp - 0x90]
    r11 = v5621;

    // 0x180a5600b: or r11, r15
    r11 = v6232;

    // 0x180a56012: add rdx, rax
    rdx = v6216;

    // 0x180a56019: mov r9, qword ptr [rbp - 0xf0]
    r9 = v2948;

    // 0x180a56020: mov rdx, rcx
    rdx = v6172;

    // 0x180a56023: sub r9, rcx
    r9 = v6266;

    // 0x180a56026: mov r8, qword ptr [rbp - 0x70]
    r8 = v4073;

    // 0x180a5602a: mov rcx, r8
    rcx = v6278;

    // 0x180a5603b: mov r13, qword ptr [rbp - 0x68]
    r13 = v3204;

    // 0x180a56042: add rdx, rcx
    rdx = v6282;

    // 0x180a56045: sub rsi, rdx
    rsi = v6290;

    // 0x180a56055: imul rax, r12
    rax = t110;

    // 0x180a56066: sub rsi, rdx
    rsi = v6329;

    // 0x180a56069: sub rsi, rax
    rsi = t111;

    // 0x180a56076: add rdi, rsi
    rdi = t112;

    // 0x180a56079: add rcx, rax
    rcx = v6323;

    // 0x180a5607c: mov rsi, r9
    rsi = v6270;

    // 0x180a5607f: sub rsi, rcx
    rsi = t113;

    // 0x180a56082: imul rdi, r14
    rdi = v6354;

    // 0x180a56086: sub rsi, rdi
    rsi = t114;

    // 0x180a5608d: add rax, rdx
    rax = v6323;

    // 0x180a56090: add rax, rdi
    rax = t115;

    // 0x180a56093: add rax, rsi
    rax = v6404;

    // 0x180a56096: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2961;

    // 0x180a5609d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3042;

    // 0x180a560a1: sub rcx, rsi
    rcx = v6420;

    // 0x180a560a4: mov r10, qword ptr [rbp - 0x28]
    r10 = v5641;

    // 0x180a560a8: or r10, r12
    r10 = t116;

    // 0x180a560ab: mov rdi, r8
    rdi = v6278;

    // 0x180a560ae: or r10, r8
    r10 = v6434;

    // 0x180a560b1: or r10, r15
    r10 = v6443;

    // 0x180a560b4: imul r10, rcx
    r10 = t117;

    // 0x180a560b8: add r10, rsi
    r10 = v6457;

    // 0x180a560bb: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2974;

    // 0x180a560bf: mov r8, qword ptr [rbp - 0x20]
    r8 = v3162;

    // 0x180a560c3: sub rsi, r8
    rsi = v6469;

    // 0x180a560c6: mov rcx, rdi
    rcx = v6441;

    // 0x180a560c9: mov r11, rdi
    r11 = v6441;

    // 0x180a560d0: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5733;

    // 0x180a560d7: sub rdi, rcx
    rdi = v6489;

    // 0x180a560da: add rdi, rbx
    rdi = v6149;

    // 0x180a560dd: add r8, rcx
    r8 = v6485;

    // 0x180a560e0: sub rsi, rcx
    rsi = v6473;

    // 0x180a560e3: imul rdi, r12
    rdi = t118;

    // 0x180a560e7: add r8, rdi
    r8 = v6523;

    // 0x180a560ea: mov rcx, r8
    rcx = v6527;

    // 0x180a560ed: sub rsi, rdi
    rsi = t119;

    // 0x180a560f0: mov r8, qword ptr [rbp - 0x38]
    r8 = v5659;

    // 0x180a560f4: imul rsi, r8
    rsi = v6537;

    // 0x180a560f8: add rsi, rcx
    rsi = t120;

    // 0x180a560fb: mov r9, rsi
    r9 = v6551;

    // 0x180a560fe: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v4360;

    // 0x180a56105: or rbx, qword ptr [rbp - 0xc8]
    rbx = t121;

    // 0x180a56111: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3001;

    // 0x180a56118: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2987;

    // 0x180a5611f: sub rdi, rsi
    rdi = t122;

    // 0x180a56127: or rbx, qword ptr [rbp - 0xd0]
    rbx = t123;

    // 0x180a5612e: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5506;

    // 0x180a56135: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2792;

    // 0x180a56140: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5681;

    // 0x180a56148: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6247;

    // 0x180a56165: setne al
    rax = t124;

    // 0x180a56168: or al, dl
    rax = t124;

    // 0x180a5616a: and al, cl
    rax = t125;

    // 0x180a5616c: movzx eax, al
    rax = t126;

    // 0x180a5616f: or rax, r8
    rax = t127;

    // 0x180a56172: mov rcx, rdi
    rcx = v6578;

    // 0x180a56175: imul rcx, rax
    rcx = t128;

    // 0x180a56179: add rcx, rsi
    rcx = t129;

    // 0x180a56183: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3027;

    // 0x180a56187: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3593;

    // 0x180a5618e: sub rcx, rdx
    rcx = v6728;

    // 0x180a56195: add rcx, rdx
    rcx = v6730;

    // 0x180a5619f: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3959;

    // 0x180a561a6: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4959;

    // 0x180a561c1: add rax, rcx
    rax = v6763;

    // 0x180a561d1: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5229;

    // 0x180a561dc: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5403;

    // 0x180a561e3: sub rdx, rcx
    rdx = v6815;

    // 0x180a561e6: mov rsi, rdx
    rsi = v6823;

    // 0x180a561fd: add rax, rcx
    rax = v6843;

    // 0x180a5620d: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5385;

    // 0x180a56218: add rcx, rdx
    rcx = v6861;

    // 0x180a56248: add rcx, rdx
    rcx = v6906;

    // 0x180a5624b: imul rcx, r12
    rcx = t130;

    // 0x180a5624f: sub rdx, rcx
    rdx = t131;

    // 0x180a5625c: add rsi, rdx
    rsi = t132;

    // 0x180a5625f: imul rsi, qword ptr [rbp - 0x50]
    rsi = v6930;

    // 0x180a56264: sub rdx, rsi
    rdx = t133;

    // 0x180a56271: add rdi, rdx
    rdi = t134;

    // 0x180a56278: sub rdx, rdi
    rdx = v6942;

    // 0x180a56285: add r8, rdx
    r8 = t135;

    // 0x180a5628c: sub rdx, r8
    rdx = v6964;

    // 0x180a56299: add r9, rdx
    r9 = t136;

    // 0x180a562a0: add rax, qword ptr [rbp - 0x110]
    rax = v2900;

    // 0x180a562a7: add rax, rcx
    rax = t137;

    // 0x180a562aa: add rax, rsi
    rax = t138;

    // 0x180a562ad: add rax, rdi
    rax = v7024;

    // 0x180a562b0: add rax, r8
    rax = v7032;

    // 0x180a562b3: add rax, r9
    rax = v7040;

    // 0x180a562c0: add rcx, rax
    rcx = t139;

    // 0x180a562c3: add rcx, r14
    rcx = t140;

    // 0x180a562c6: mov r12, r13
    r12 = v6604;

    // 0x180a562d0: pop rbp
    rbp = v2057;

    // 0x1803eabff: mov rsp, r12
    rsp = v7074;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6617;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6630;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6412;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6461;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6559;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6709;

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
    rax = v6744;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v7118;

    // 0x180185aa0: mov rbx, rcx
    rbx = v7116;

    // 0x180185aad: mov rdx, rcx
    rdx = v7116;

    // 0x180185ab0: imul rdx, rax
    rdx = t141;

    // 0x180185ab4: mov r15, rdx
    r15 = v7268;

    // 0x180185ab7: shr r15, 0x20
    r15 = t142;

    // 0x180185abb: mov rcx, rdx
    rcx = v7268;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t143;

    // 0x180185ac2: shr r15, cl
    r15 = t144;

    // 0x180185ac5: xor r15, rdx
    r15 = t145;

    // 0x180185ac8: imul r15, rax
    r15 = t146;

    // 0x180185acc: xor r15, rbx
    r15 = t147;

    // 0x180185ad9: imul rax, r15
    rax = t148;

    // 0x180185ae4: neg rax
    rax = t149;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t150;

    // 0x180185b00: neg rax
    rax = t151;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t152;

    // 0x180185b1c: neg rax
    rax = t153;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t154;

    // 0x180185b38: neg rax
    rax = t155;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t156;

    // 0x180185b57: xor r8, rbx
    r8 = t157;

    // 0x180185b5a: xor r8, rax
    r8 = t158;

    // 0x180185b67: imul rax, r15
    rax = t159;

    // 0x180185b72: sub r9, rax
    r9 = t160;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t161;
    *(uint8_t*)0x7fff001fee4e = t162;
    *(uint8_t*)0x7fff001fee4d = t163;
    *(uint8_t*)0x7fff001fee4c = t164;
    *(uint8_t*)0x7fff001fee4b = t165;
    *(uint8_t*)0x7fff001fee4a = t166;
    *(uint8_t*)0x7fff001fee49 = t167;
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
    *(uint8_t*)0x7fff001fee7f = t168;
    *(uint8_t*)0x7fff001fee7e = t169;
    *(uint8_t*)0x7fff001fee7d = t170;
    *(uint8_t*)0x7fff001fee7c = t171;
    *(uint8_t*)0x7fff001fee7b = t172;
    *(uint8_t*)0x7fff001fee7a = t173;
    *(uint8_t*)0x7fff001fee79 = t174;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t175;
    *(uint8_t*)0x7fff001fee26 = t176;
    *(uint8_t*)0x7fff001fee25 = t177;
    *(uint8_t*)0x7fff001fee24 = t178;
    *(uint8_t*)0x7fff001fee23 = t179;
    *(uint8_t*)0x7fff001fee22 = t180;
    *(uint8_t*)0x7fff001fee21 = t181;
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
    *(uint8_t*)0x7fff001feebf = t182;
    *(uint8_t*)0x7fff001feebe = t183;
    *(uint8_t*)0x7fff001feebd = t184;
    *(uint8_t*)0x7fff001feebc = t185;
    *(uint8_t*)0x7fff001feebb = t186;
    *(uint8_t*)0x7fff001feeba = t187;
    *(uint8_t*)0x7fff001feeb9 = t188;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t189;
    *(uint8_t*)0x7fff001feec6 = t190;
    *(uint8_t*)0x7fff001feec5 = t191;
    *(uint8_t*)0x7fff001feec4 = t192;
    *(uint8_t*)0x7fff001feec3 = t193;
    *(uint8_t*)0x7fff001feec2 = t194;
    *(uint8_t*)0x7fff001feec1 = t195;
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
    *(uint8_t*)0x7fff001feee7 = t196;
    *(uint8_t*)0x7fff001feee6 = t197;
    *(uint8_t*)0x7fff001feee5 = t198;
    *(uint8_t*)0x7fff001feee4 = t199;
    *(uint8_t*)0x7fff001feee3 = t200;
    *(uint8_t*)0x7fff001feee2 = t201;
    *(uint8_t*)0x7fff001feee1 = t202;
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
    *(uint8_t*)0x7fff001feeff = t203;
    *(uint8_t*)0x7fff001feefe = t204;
    *(uint8_t*)0x7fff001feefd = t205;
    *(uint8_t*)0x7fff001feefc = t206;
    *(uint8_t*)0x7fff001feefb = t207;
    *(uint8_t*)0x7fff001feefa = t208;
    *(uint8_t*)0x7fff001feef9 = t209;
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
    *(uint8_t*)0x7fff001fef0f = t210;
    *(uint8_t*)0x7fff001fef0e = t211;
    *(uint8_t*)0x7fff001fef0d = t212;
    *(uint8_t*)0x7fff001fef0c = t213;
    *(uint8_t*)0x7fff001fef0b = t214;
    *(uint8_t*)0x7fff001fef0a = t215;
    *(uint8_t*)0x7fff001fef09 = t216;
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
    *(uint8_t*)0x7fff001fef37 = t217;
    *(uint8_t*)0x7fff001fef36 = t218;
    *(uint8_t*)0x7fff001fef35 = t219;
    *(uint8_t*)0x7fff001fef34 = t220;
    *(uint8_t*)0x7fff001fef33 = t221;
    *(uint8_t*)0x7fff001fef32 = t222;
    *(uint8_t*)0x7fff001fef31 = t223;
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
    *(uint8_t*)0x7fff001fef67 = t224;
    *(uint8_t*)0x7fff001fef66 = t225;
    *(uint8_t*)0x7fff001fef65 = t226;
    *(uint8_t*)0x7fff001fef64 = t227;
    *(uint8_t*)0x7fff001fef63 = t228;
    *(uint8_t*)0x7fff001fef62 = t229;
    *(uint8_t*)0x7fff001fef61 = t230;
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
    *(uint8_t*)0x7fff001fef7f = t231;
    *(uint8_t*)0x7fff001fef7e = t232;
    *(uint8_t*)0x7fff001fef7d = t233;
    *(uint8_t*)0x7fff001fef7c = t234;
    *(uint8_t*)0x7fff001fef7b = t235;
    *(uint8_t*)0x7fff001fef7a = t236;
    *(uint8_t*)0x7fff001fef79 = t237;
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
    *(uint8_t*)0x7fff001fefbf = t238;
    *(uint8_t*)0x7fff001fefbe = t239;
    *(uint8_t*)0x7fff001fefbd = t240;
    *(uint8_t*)0x7fff001fefbc = t241;
    *(uint8_t*)0x7fff001fefbb = t242;
    *(uint8_t*)0x7fff001fefba = t243;
    *(uint8_t*)0x7fff001fefb9 = t244;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040427b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812cf316: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812cf327: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a55544: push rbp
    *(uint8_t*)0x7fff001fee37 = t238;
    *(uint8_t*)0x7fff001fee36 = t239;
    *(uint8_t*)0x7fff001fee35 = t240;
    *(uint8_t*)0x7fff001fee34 = t241;
    *(uint8_t*)0x7fff001fee33 = t242;
    *(uint8_t*)0x7fff001fee32 = t243;
    *(uint8_t*)0x7fff001fee31 = t244;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a55556: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x88;
    *(uint8_t*)0x7fff001fedae = 0x62;
    *(uint8_t*)0x7fff001fedad = 0x87;
    *(uint8_t*)0x7fff001fedac = 0xc8;
    *(uint8_t*)0x7fff001fedab = 0xf4;
    *(uint8_t*)0x7fff001fedaa = 0xb;
    *(uint8_t*)0x7fff001feda9 = 0xa6;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x180a55566: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t245;
    *(uint8_t*)0x7fff001fedde = t246;
    *(uint8_t*)0x7fff001feddd = t247;
    *(uint8_t*)0x7fff001feddc = t248;
    *(uint8_t*)0x7fff001feddb = t249;
    *(uint8_t*)0x7fff001fedda = t250;
    *(uint8_t*)0x7fff001fedd9 = t251;
    *(uint64_t*)0x7fff001fedd8 = v2809;

    // 0x180a5558f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2e1e7e01c442644f;

    // 0x180a55592: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180a555a3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2e1e7e01c4426450;

    // 0x180a555d8: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x180a555e3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t252;
    *(uint8_t*)0x7fff001fee26 = t253;
    *(uint8_t*)0x7fff001fee25 = t254;
    *(uint8_t*)0x7fff001fee24 = t255;
    *(uint8_t*)0x7fff001fee23 = t256;
    *(uint8_t*)0x7fff001fee22 = t257;
    *(uint8_t*)0x7fff001fee21 = t258;
    *(uint64_t*)0x7fff001fee20 = v2933;

    // 0x180a555f5: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t259;
    *(uint8_t*)0x7fff001fed46 = t260;
    *(uint8_t*)0x7fff001fed45 = t261;
    *(uint8_t*)0x7fff001fed44 = t262;
    *(uint8_t*)0x7fff001fed43 = t263;
    *(uint8_t*)0x7fff001fed42 = t264;
    *(uint8_t*)0x7fff001fed41 = t265;
    *(uint64_t*)0x7fff001fed40 = v2948;

    // 0x180a55603: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t266;
    *(uint8_t*)0x7fff001fed3e = t267;
    *(uint8_t*)0x7fff001fed3d = t268;
    *(uint8_t*)0x7fff001fed3c = t269;
    *(uint8_t*)0x7fff001fed3b = t270;
    *(uint8_t*)0x7fff001fed3a = t271;
    *(uint8_t*)0x7fff001fed39 = t272;
    *(uint64_t*)0x7fff001fed38 = v2961;

    // 0x180a55611: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t273;
    *(uint8_t*)0x7fff001fedd6 = t274;
    *(uint8_t*)0x7fff001fedd5 = t275;
    *(uint8_t*)0x7fff001fedd4 = t276;
    *(uint8_t*)0x7fff001fedd3 = t277;
    *(uint8_t*)0x7fff001fedd2 = t278;
    *(uint8_t*)0x7fff001fedd1 = t279;
    *(uint64_t*)0x7fff001fedd0 = v2974;

    // 0x180a5561c: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t280;
    *(uint8_t*)0x7fff001fed2e = t281;
    *(uint8_t*)0x7fff001fed2d = t282;
    *(uint8_t*)0x7fff001fed2c = t283;
    *(uint8_t*)0x7fff001fed2b = t284;
    *(uint8_t*)0x7fff001fed2a = t285;
    *(uint8_t*)0x7fff001fed29 = t286;
    *(uint64_t*)0x7fff001fed28 = v2987;

    // 0x180a55623: mov edi, dword ptr [rsi + 0xf0]
    *(bytes<0>*)<sym> = t287;

    // 0x180a55629: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t288;
    *(uint8_t*)0x7fff001fed36 = t289;
    *(uint8_t*)0x7fff001fed35 = t290;
    *(uint8_t*)0x7fff001fed34 = t291;
    *(uint8_t*)0x7fff001fed33 = t221;
    *(uint8_t*)0x7fff001fed32 = t222;
    *(uint8_t*)0x7fff001fed31 = t223;
    *(uint64_t*)0x7fff001fed30 = v3001;

    // 0x180a55637: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3014;

    // 0x180a55642: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3027;

    // 0x180a55654: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3042;

    // 0x180a556b1: cmp rbx, r11
    *(bytes<0>*)<sym> = 0xf3ec5f4d13b277fc;

    // 0x180a556c5: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3162;

    // 0x180a556d6: cmp rbx, r11
    *(bytes<0>*)<sym> = 0xdbbea2b04211f50;

    // 0x180a556e7: cmp rbx, r11
    *(bytes<0>*)<sym> = 0xdbbea2b04211f4f;

    // 0x180a556f2: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3158;

    // 0x180a5571c: mov dword ptr [r9 + rdx], ebx
    *(uint8_t*)0x18031da0b = 0x0;
    *(uint8_t*)0x18031da0a = 0x0;
    *(uint8_t*)0x18031da09 = 0x0;
    *(uint8_t*)0x18031da08 = 0x0;
    *(uint32_t*)0x18031da08 = 0x0;

    // 0x180a55741: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v2900;

    // 0x180a55758: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x18031da1f = 0x0;
    *(uint8_t*)0x18031da1e = 0x0;
    *(uint8_t*)0x18031da1d = 0x0;
    *(uint8_t*)0x18031da1c = 0x0;
    *(uint8_t*)0x18031da1b = 0x0;
    *(uint8_t*)0x18031da1a = 0x0;
    *(uint8_t*)0x18031da19 = 0x0;
    *(uint8_t*)0x18031da18 = 0x0;
    *(uint8_t*)0x18031da17 = 0x0;
    *(uint8_t*)0x18031da16 = 0x0;
    *(uint8_t*)0x18031da15 = 0x0;
    *(uint8_t*)0x18031da14 = 0x0;
    *(uint8_t*)0x18031da13 = 0x0;
    *(uint8_t*)0x18031da12 = 0x0;
    *(uint8_t*)0x18031da11 = 0x0;
    *(uint128_t*)0x18031da10 = 0x0;

    // 0x180a557b3: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3192;

    // 0x180a557ec: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3519;

    // 0x180a55829: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3593;

    // 0x180a55840: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3593;

    // 0x180a55854: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x84;
    *(uint8_t*)0x7fff001fedce = 0x4;
    *(uint8_t*)0x7fff001fedcd = 0x3e;
    *(uint8_t*)0x7fff001fedcc = 0x8d;
    *(uint8_t*)0x7fff001fedcb = 0x48;
    *(uint8_t*)0x7fff001fedca = 0x8d;
    *(uint8_t*)0x7fff001fedc9 = 0xec;
    *(uint64_t*)0x7fff001fedc8 = v3204;

    // 0x180a5595a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x29;
    *(uint8_t*)0x7fff001fed56 = 0x1f;
    *(uint8_t*)0x7fff001fed55 = 0x58;
    *(uint8_t*)0x7fff001fed54 = 0xd4;
    *(uint8_t*)0x7fff001fed53 = 0x12;
    *(uint8_t*)0x7fff001fed52 = 0x43;
    *(uint8_t*)0x7fff001fed51 = 0xd6;
    *(uint64_t*)0x7fff001fed50 = v3959;

    // 0x180a559ac: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x69c1a8ca9b8df089;

    // 0x180a559ba: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4073;

    // 0x180a55a4b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t292;
    *(uint8_t*)0x7fff001fed66 = t293;
    *(uint8_t*)0x7fff001fed65 = t294;
    *(uint8_t*)0x7fff001fed64 = t295;
    *(uint8_t*)0x7fff001fed63 = t296;
    *(uint8_t*)0x7fff001fed62 = t297;
    *(uint8_t*)0x7fff001fed61 = t298;
    *(uint64_t*)0x7fff001fed60 = v4242;

    // 0x180a55a6c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t299;
    *(uint8_t*)0x7fff001fed6e = t300;
    *(uint8_t*)0x7fff001fed6d = t301;
    *(uint8_t*)0x7fff001fed6c = t302;
    *(uint8_t*)0x7fff001fed6b = t303;
    *(uint8_t*)0x7fff001fed6a = t304;
    *(uint8_t*)0x7fff001fed69 = t305;
    *(uint64_t*)0x7fff001fed68 = v4280;

    // 0x180a55ab2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t306;
    *(uint8_t*)0x7fff001fed76 = t307;
    *(uint8_t*)0x7fff001fed75 = t308;
    *(uint8_t*)0x7fff001fed74 = t309;
    *(uint8_t*)0x7fff001fed73 = t310;
    *(uint8_t*)0x7fff001fed72 = t311;
    *(uint8_t*)0x7fff001fed71 = t312;
    *(uint64_t*)0x7fff001fed70 = v4360;

    // 0x180a55ad7: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4405;

    // 0x180a55b1d: and eax, r13d
    *(bytes<0>*)<sym> = t313;

    // 0x180a55b20: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t314;
    *(uint8_t*)0x7fff001fedee = t315;
    *(uint8_t*)0x7fff001feded = t316;
    *(uint8_t*)0x7fff001fedec = t317;
    *(uint8_t*)0x7fff001fedeb = t318;
    *(uint8_t*)0x7fff001fedea = t319;
    *(uint8_t*)0x7fff001fede9 = t320;
    *(uint64_t*)0x7fff001fede8 = v4492;

    // 0x180a55c0a: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4774;

    // 0x180a55c56: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6eaf82002ae11fe3;

    // 0x180a55c8e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4928;

    // 0x180a55c9c: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0xb;
    *(uint8_t*)0x7fff001fed7e = 0xcb;
    *(uint8_t*)0x7fff001fed7d = 0xb8;
    *(uint8_t*)0x7fff001fed7c = 0x86;
    *(uint8_t*)0x7fff001fed7b = 0x24;
    *(uint8_t*)0x7fff001fed7a = 0x1;
    *(uint8_t*)0x7fff001fed79 = 0xbb;
    *(uint64_t*)0x7fff001fed78 = v4959;

    // 0x180a55d8e: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5229;

    // 0x180a55ddd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8d82ab75ca50d587;

    // 0x180a55e1c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xd9;
    *(uint8_t*)0x7fff001fee06 = 0x3b;
    *(uint8_t*)0x7fff001fee05 = 0x64;
    *(uint8_t*)0x7fff001fee04 = 0x9e;
    *(uint8_t*)0x7fff001fee03 = 0x83;
    *(uint8_t*)0x7fff001fee02 = 0x49;
    *(uint8_t*)0x7fff001fee01 = 0xe9;
    *(uint64_t*)0x7fff001fee00 = v5403;

    // 0x180a55e57: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5385;

    // 0x180a55e61: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t321;
    *(uint8_t*)0x7fff001fed96 = t322;
    *(uint8_t*)0x7fff001fed95 = t323;
    *(uint8_t*)0x7fff001fed94 = t324;
    *(uint8_t*)0x7fff001fed93 = t325;
    *(uint8_t*)0x7fff001fed92 = t326;
    *(uint8_t*)0x7fff001fed91 = t327;
    *(uint64_t*)0x7fff001fed90 = v5506;

    // 0x180a55e70: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t328;
    *(uint8_t*)0x7fff001fedee = t329;
    *(uint8_t*)0x7fff001feded = t330;
    *(uint8_t*)0x7fff001fedec = t331;
    *(uint8_t*)0x7fff001fedeb = t332;
    *(uint8_t*)0x7fff001fedea = t333;
    *(uint8_t*)0x7fff001fede9 = t334;
    *(uint64_t*)0x7fff001fede8 = v5527;

    // 0x180a55eaa: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5621;

    // 0x180a55eb8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5641;

    // 0x180a55ec0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5659;

    // 0x180a55ecb: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t335;
    *(uint8_t*)0x7fff001fedde = t336;
    *(uint8_t*)0x7fff001feddd = t337;
    *(uint8_t*)0x7fff001feddc = t338;
    *(uint8_t*)0x7fff001feddb = t339;
    *(uint8_t*)0x7fff001fedda = t340;
    *(uint8_t*)0x7fff001fedd9 = t341;
    *(uint64_t*)0x7fff001fedd8 = v5681;

    // 0x180a55eda: or eax, ecx
    *(bytes<0>*)<sym> = t342;

    // 0x180a55edc: lea r10d, [r15 + rcx]
    *(bytes<0>*)<sym> = t342;

    // 0x180a55ef3: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5733;

    // 0x180a55f01: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
    *(uint64_t*)0x7fff001fee20 = v5754;

    // 0x180a55f14: mov r8d, edx
    *(bytes<0>*)<sym> = t350;

    // 0x180a55f17: and r8d, esi
    *(bytes<0>*)<sym> = t351;

    // 0x180a55f1a: and ebx, esi
    *(bytes<0>*)<sym> = t352;

    // 0x180a55f23: mov r14d, edx
    *(bytes<0>*)<sym> = t353;

    // 0x180a55f26: and r14d, esi
    *(bytes<0>*)<sym> = t354;

    // 0x180a55f30: lea r11d, [rax + rdx]
    *(bytes<0>*)<sym> = t353;

    // 0x180a55f34: or edx, eax
    *(bytes<0>*)<sym> = t353;

    // 0x180a55f38: cmp r8d, ebx
    *(bytes<0>*)<sym> = t355;

    // 0x180a55f42: cmp r10d, ebx
    *(bytes<0>*)<sym> = t356;

    // 0x180a55f49: add r11d, edi
    *(bytes<0>*)<sym> = t357;

    // 0x180a55f4f: and ebx, esi
    *(bytes<0>*)<sym> = t358;

    // 0x180a55f51: sub r11d, edx
    *(bytes<0>*)<sym> = t359;

    // 0x180a55f54: sub r11d, r12d
    *(bytes<0>*)<sym> = t360;

    // 0x180a55f57: and esi, r11d
    *(bytes<0>*)<sym> = t361;

    // 0x180a55f70: or r11d, r8d
    *(bytes<0>*)<sym> = t362;

    // 0x180a55f75: cmp r14d, ebx
    *(bytes<0>*)<sym> = t363;

    // 0x180a55f7b: add eax, edi
    *(bytes<0>*)<sym> = t364;

    // 0x180a55f80: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t365;

    // 0x180a55f89: and r14d, edi
    *(bytes<0>*)<sym> = t366;

    // 0x180a55f8c: or r14d, ecx
    *(bytes<0>*)<sym> = t367;

    // 0x180a55f91: cmp esi, ebx
    *(bytes<0>*)<sym> = t368;

    // 0x180a55f96: add edx, r12d
    *(bytes<0>*)<sym> = t369;

    // 0x180a55f99: neg edx
    *(bytes<0>*)<sym> = t370;

    // 0x180a55f9d: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t371;

    // 0x180a55fa6: and ecx, r12d
    *(bytes<0>*)<sym> = t372;

    // 0x180a55fa9: or ecx, eax
    *(bytes<0>*)<sym> = t373;

    // 0x180a55fab: add ecx, r11d
    *(bytes<0>*)<sym> = t374;

    // 0x180a55fae: add r15d, r8d
    *(bytes<0>*)<sym> = t362;

    // 0x180a55fb1: add r15d, r14d
    *(bytes<0>*)<sym> = t375;

    // 0x180a55fb4: sub r15d, ecx
    *(bytes<0>*)<sym> = t376;

    // 0x180a56015: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t377;
    *(uint8_t*)0x7fff001fee26 = t378;
    *(uint8_t*)0x7fff001fee25 = t379;
    *(uint8_t*)0x7fff001fee24 = t380;
    *(uint8_t*)0x7fff001fee23 = t381;
    *(uint8_t*)0x7fff001fee22 = t382;
    *(uint8_t*)0x7fff001fee21 = t383;
    *(uint64_t*)0x7fff001fee20 = v6247;

    // 0x180a5613c: mov qword ptr [r13], r14
    *(uint8_t*)0x7fff001fee47 = t384;
    *(uint8_t*)0x7fff001fee46 = t385;
    *(uint8_t*)0x7fff001fee45 = t386;
    *(uint8_t*)0x7fff001fee44 = t387;
    *(uint8_t*)0x7fff001fee43 = t388;
    *(uint8_t*)0x7fff001fee42 = t389;
    *(uint8_t*)0x7fff001fee41 = t390;
    *(uint64_t*)0x7fff001fee40 = v6602;

    // 0x180a56144: mov qword ptr [r13 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t391;
    *(uint8_t*)0x7fff001fee7e = t392;
    *(uint8_t*)0x7fff001fee7d = t393;
    *(uint8_t*)0x7fff001fee7c = t394;
    *(uint8_t*)0x7fff001fee7b = t395;
    *(uint8_t*)0x7fff001fee7a = t396;
    *(uint8_t*)0x7fff001fee79 = t397;
    *(uint64_t*)0x7fff001fee78 = v6617;

    // 0x180a5614c: mov qword ptr [r13 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t398;
    *(uint8_t*)0x7fff001feebe = t399;
    *(uint8_t*)0x7fff001feebd = t400;
    *(uint8_t*)0x7fff001feebc = t401;
    *(uint8_t*)0x7fff001feebb = t402;
    *(uint8_t*)0x7fff001feeba = t403;
    *(uint8_t*)0x7fff001feeb9 = t404;
    *(uint64_t*)0x7fff001feeb8 = v6630;

    // 0x180a56150: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t405;
    *(uint8_t*)0x7fff001feec6 = t406;
    *(uint8_t*)0x7fff001feec5 = t407;
    *(uint8_t*)0x7fff001feec4 = t408;
    *(uint8_t*)0x7fff001feec3 = t409;
    *(uint8_t*)0x7fff001feec2 = t410;
    *(uint8_t*)0x7fff001feec1 = t411;
    *(uint64_t*)0x7fff001feec0 = v6412;

    // 0x180a56157: mov qword ptr [r13 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t412;
    *(uint8_t*)0x7fff001feee6 = t413;
    *(uint8_t*)0x7fff001feee5 = t414;
    *(uint8_t*)0x7fff001feee4 = t415;
    *(uint8_t*)0x7fff001feee3 = t416;
    *(uint8_t*)0x7fff001feee2 = t417;
    *(uint8_t*)0x7fff001feee1 = t418;
    *(uint64_t*)0x7fff001feee0 = v6461;

    // 0x180a5615e: mov qword ptr [r13 + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t419;
    *(uint8_t*)0x7fff001feefe = t420;
    *(uint8_t*)0x7fff001feefd = t421;
    *(uint8_t*)0x7fff001feefc = t422;
    *(uint8_t*)0x7fff001feefb = t423;
    *(uint8_t*)0x7fff001feefa = t424;
    *(uint8_t*)0x7fff001feef9 = t425;
    *(uint64_t*)0x7fff001feef8 = v6559;

    // 0x180a5616c: movzx eax, al
    *(bytes<0>*)<sym> = t426;
    *(bytes<0>*)<sym> = t427;

    // 0x180a5617c: mov qword ptr [r13 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t428;
    *(uint8_t*)0x7fff001fef0e = t429;
    *(uint8_t*)0x7fff001fef0d = t430;
    *(uint8_t*)0x7fff001fef0c = t431;
    *(uint8_t*)0x7fff001fef0b = t432;
    *(uint8_t*)0x7fff001fef0a = t433;
    *(uint8_t*)0x7fff001fef09 = t434;
    *(uint64_t*)0x7fff001fef08 = v6709;

    // 0x180a56198: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6744;

    // 0x180a5621b: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6875;

    // 0x1803eac02: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xac;
    *(uint64_t*)0x7fff001fee38 = 0x1803eac07;

    // 0x1803eac0f: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xac;
    *(uint64_t*)0x7fff001feff8 = 0x1803eac14;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t435;
    *(uint8_t*)0x7fff001feff6 = t436;
    *(uint8_t*)0x7fff001feff5 = t437;
    *(uint8_t*)0x7fff001feff4 = t438;
    *(uint8_t*)0x7fff001feff3 = t439;
    *(uint8_t*)0x7fff001feff2 = t440;
    *(uint8_t*)0x7fff001feff1 = t441;
    *(uint64_t*)0x7fff001feff0 = v7124;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t442;
    *(uint8_t*)0x7fff001fefee = t443;
    *(uint8_t*)0x7fff001fefed = t444;
    *(uint8_t*)0x7fff001fefec = t445;
    *(uint8_t*)0x7fff001fefeb = t446;
    *(uint8_t*)0x7fff001fefea = t447;
    *(uint8_t*)0x7fff001fefe9 = t448;
    *(uint64_t*)0x7fff001fefe8 = v7128;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7138;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t449;
    *(uint8_t*)0x7fff001fefde = t450;
    *(uint8_t*)0x7fff001fefdd = t451;
    *(uint8_t*)0x7fff001fefdc = t452;
    *(uint8_t*)0x7fff001fefdb = t453;
    *(uint8_t*)0x7fff001fefda = t454;
    *(uint8_t*)0x7fff001fefd9 = t455;
    *(uint64_t*)0x7fff001fefd8 = v7144;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t456;
    *(uint8_t*)0x7fff001fefd6 = t457;
    *(uint8_t*)0x7fff001fefd5 = t458;
    *(uint8_t*)0x7fff001fefd4 = t459;
    *(uint8_t*)0x7fff001fefd3 = t460;
    *(uint8_t*)0x7fff001fefd2 = t461;
    *(uint8_t*)0x7fff001fefd1 = t462;
    *(uint64_t*)0x7fff001fefd0 = v7102;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t463;
    *(uint8_t*)0x7fff001fefce = t464;
    *(uint8_t*)0x7fff001fefcd = t465;
    *(uint8_t*)0x7fff001fefcc = t466;
    *(uint8_t*)0x7fff001fefcb = t467;
    *(uint8_t*)0x7fff001fefca = t468;
    *(uint8_t*)0x7fff001fefc9 = t469;
    *(uint64_t*)0x7fff001fefc8 = v7136;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;
```
