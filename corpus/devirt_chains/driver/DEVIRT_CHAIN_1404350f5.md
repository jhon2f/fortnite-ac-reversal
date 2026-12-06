# Devirtualized pseudocode — chain driver_1404350f5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404350f5` |
| seed | `0xd5636aaa930edae4` |
| insns_emulated | `3660` |
| expected_insns | `1014` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1430` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 959 |
| raw mem_writes | 6285 |
| stmts after lifting | 2160 |
| constant-only writes before fold | 1209 |
| constant-only writes after fold  | 1209 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 646 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1432
```

## CSE common sub-expressions

```
    t1 = (v3307 + v3299)
    t2 = (v3299 + v2057)
    t3 = (v4014 & v4010)
    t4 = (v4052 >> 0x1a)
    t5 = (v4054 & v4010)
    t6 = (v4012 >> 0x34)
    t7 = (v4202 & v4200)
    t8 = (v4186 & v4200)
    t9 = (v4229 >> 0x27)
   t10 = (v4231 >> 0x26)
   t11 = zext<?>(v4380)
   t12 = (v4188 & v4397)
   t13 = (v4414 << 0x27)
   t14 = (v4422 | v4399)
   t15 = (v4457 - v4429)
   t16 = (v4449 + v4459)
   t17 = (v4496 + v4459)
   t18 = (v4519 + v4511)
   t19 = (v4531 + v4459)
   t20 = (v4582 + v4574)
   t21 = (v4608 ^ v4604)
   t22 = (v4610 * v4604)
   t23 = (v4621 >> 0x3c)
   t24 = (v4630 >> 0x20)
   t25 = (v4632 >> (zext<64>(extract<7:0>(v4623)) & 0x3f))
   t26 = (v4648 ^ v4646)
   t27 = (v4652 * v4646)
   t28 = (v4663 >> 0x3c)
   t29 = (v4672 >> 0x20)
   t30 = (v4674 >> (zext<64>(extract<7:0>(v4665)) & 0x3f))
   t31 = (v4639 ^ v4617)
   t32 = (v4688 * v4604)
   t33 = (v4681 ^ v4659)
   t34 = (v4699 * v4646)
   t35 = (v4712 ^ v4710)
   t36 = (v4714 * v4710)
   t37 = (v4725 >> 0x3c)
   t38 = (v4734 >> 0x20)
   t39 = (v4736 >> (zext<64>(extract<7:0>(v4727)) & 0x3f))
   t40 = (v4743 ^ v4721)
   t41 = (v4750 * v4710)
   t42 = (v4757 ^ v4706)
   t43 = (v4770 ^ v4768)
   t44 = (v4772 * v4768)
   t45 = (v4783 >> 0x3c)
   t46 = (v4792 >> 0x20)
   t47 = (v4794 >> (zext<64>(extract<7:0>(v4785)) & 0x3f))
   t48 = (v4808 ^ v4761)
   t49 = (v4801 ^ v4779)
   t50 = (v4817 * v4768)
   t51 = (v4824 ^ v4706)
   t52 = (v4835 ^ v4828)
   t53 = (v4695 ^ v4706)
   t54 = (v4862 + v4844)
   t55 = (v4837 | v4810)
   t56 = concat(0x0, ((v4884 == 1) ? 0x1 : 0x0))
   t57 = (v4890 ^ v4888)
   t58 = (v4892 * v4888)
   t59 = (v4903 >> 0x3c)
   t60 = (v4912 >> 0x20)
   t61 = (v4914 >> (zext<64>(extract<7:0>(v4905)) & 0x3f))
   t62 = (v4921 ^ v4899)
   t63 = (v4928 * v4888)
   t64 = (v4935 ^ v4706)
   t65 = concat(0x0, ((v4961 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v5009)
   t67 = (v4864 * v5017)
   t68 = (v5203 - v5179)
   t69 = (v5427 - v5419)
   t70 = (v5437 + v5429)
   t71 = (v5752 - v5451)
   t72 = (v5890 - v5451)
   t73 = (v5948 + v5900)
   t74 = (v6215 - v6207)
   t75 = (v6332 - v5451)
   t76 = (v6371 + v6363)
   t77 = (v6207 + v3409)
   t78 = (v6397 + v6389)
   t79 = (v6432 - v6430)
   t80 = (v6444 * v6434)
   t81 = (v6430 + v6446)
   t82 = -(v6450)
   t83 = (v6434 - v6468)
   t84 = (v6484 - v6468)
   t85 = (v6468 + v6430)
   t86 = -(v6517)
   t87 = (v6709 * v6700)
   t88 = (v6715 - v6711)
   t89 = (v6711 + v3279)
   t90 = (v6733 + v6725)
   t91 = concat(extract<63:8>(v6725), 0x1)
   t92 = concat(extract<63:8>(v6758), 0x1)
   t93 = (v6700 * v3390)
   t94 = zext<?>(v6859)
   t95 = zext<?>(v6867)
   t96 = zext<?>(v6891)
   t97 = (v6906 >> 0x1c)
   t98 = zext<?>(v6933)
   t99 = zext<?>(v6936)
  t100 = concat(0x0, (((~(v6953) & ~(v6957)) == 1) ? 0x1 : 0x0))
  t101 = concat(0x0, (((~(v6970) & ~(v6974)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v6978)
  t103 = zext<?>(v6989)
  t104 = zext<?>(v6997)
  t105 = zext<?>(v7006)
  t106 = zext<?>(v7015)
  t107 = (v7007 << 0x1c)
  t108 = (v6857 >> 0x38)
  t109 = concat(0x0, extract<7:0>(v7044))
  t110 = concat(0x0, (((~(v7062) & ~(v7066)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v7070)
  t112 = concat(extract<63:8>(v7071), ((v7084 == 1) ? 0x1 : 0x0))
  t113 = concat(0x0, ((((~(v6953) & ~(v6957)) == 1) ? 0x1 : 0x0) & ((v7084 == 1) ? 0x1 : 0x0)))
  t114 = concat(0x0, (((((~(v6953) & ~(v6957)) == 1) ? 0x1 : 0x0) & ((v7084 == 1) ? 0x1 : 0x0)) | (((~(v7062) & ~(v7066)) == 1) ? 0x1 : 0x0)))
  t115 = concat(0x7fff001fee, (((~(v7104) & ~(v7108)) == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v7164)
  t117 = zext<?>(v7173)
  t118 = concat(extract<63:8>(v7174), ((v7187 == 1) ? 0x1 : 0x0))
  t119 = concat(0x0, (extract<7:0>(v7044) + (((((~(v6953) & ~(v6957)) == 1) ? 0x1 : 0x0) & ((v7084 == 1) ? 0x1 : 0x0)) | (((~(v7062) & ~(v7066)) == 1) ? 0x1 : 0x0))))
  t120 = concat(0x0, ((((~(v6970) & ~(v6974)) == 1) ? 0x1 : 0x0) & ((v7187 == 1) ? 0x1 : 0x0)))
  t121 = concat(0x0, (((((~(v6970) & ~(v6974)) == 1) ? 0x1 : 0x0) & ((v7187 == 1) ? 0x1 : 0x0)) | (((~(v7104) & ~(v7108)) == 1) ? 0x1 : 0x0)))
  t122 = concat(0x0, ((((((~(v6970) & ~(v6974)) == 1) ? 0x1 : 0x0) & ((v7187 == 1) ? 0x1 : 0x0)) | (((~(v7104) & ~(v7108)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7044)))
  t123 = concat(0x0, ((extract<7:0>(v7044) + (((((~(v6953) & ~(v6957)) == 1) ? 0x1 : 0x0) & ((v7084 == 1) ? 0x1 : 0x0)) | (((~(v7062) & ~(v7066)) == 1) ? 0x1 : 0x0))) - ((((((~(v6970) & ~(v6974)) == 1) ? 0x1 : 0x0) & ((v7187 == 1) ? 0x1 : 0x0)) | (((~(v7104) & ~(v7108)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7044))))
  t124 = (v7237 & v7030)
  t125 = zext<?>(v7247)
  t126 = (v7248 << 0x38)
  t127 = (v7259 - v6849)
  t128 = (v7267 + v7250)
  t129 = -(v7330)
  t130 = (v7332 * v6680)
  t131 = (v7344 - v7330)
  t132 = (v7330 + v7340)
  t133 = (v7346 - v7340)
  t134 = (v7393 - v7291)
  t135 = (v7397 + v7405)
  t136 = (v7407 * v7409)
  t137 = (v7395 + v7411)
  t138 = (v7423 - v7415)
  t139 = (v7425 + v7405)
  t140 = (v7397 - v7411)
  t141 = (v7449 + v7405)
  t142 = (v7425 + v7465)
  t143 = (v7465 + v7449)
  t144 = -(v7411)
  t145 = (v7630 - v7628)
  t146 = (v7640 + v7632)
  t147 = (v7662 - v7654)
  t148 = (v7672 + v7664)
  t149 = (v7694 - v7686)
  t150 = (v7686 + v3409)
  t151 = (v7716 + v7708)
  t152 = (v7747 * v7409)
  t153 = (v7761 + v7757)
  t154 = (v7783 + v7775)
  t155 = (v7805 + v7797)
  t156 = (v7755 * v7819)
  t157 = (v7819 + v7825)
  t158 = (v7855 + v7853)
  t159 = (v7821 + v2805)
  t160 = (v7909 + v6411)
  t161 = (v7925 + v7917)
  t162 = extract<63:56>(v2048)
  t163 = extract<55:48>(v2048)
  t164 = extract<47:40>(v2048)
  t165 = extract<39:32>(v2048)
  t166 = extract<31:24>(v2048)
  t167 = extract<23:16>(v2048)
  t168 = extract<15:8>(v2048)
  t169 = extract<63:56>(v2050)
  t170 = extract<55:48>(v2050)
  t171 = extract<47:40>(v2050)
  t172 = extract<39:32>(v2050)
  t173 = extract<31:24>(v2050)
  t174 = extract<23:16>(v2050)
  t175 = extract<15:8>(v2050)
  t176 = extract<63:56>(v2054)
  t177 = extract<55:48>(v2054)
  t178 = extract<47:40>(v2054)
  t179 = extract<39:32>(v2054)
  t180 = extract<31:24>(v2054)
  t181 = extract<23:16>(v2054)
  t182 = extract<15:8>(v2054)
  t183 = extract<63:56>(v2058)
  t184 = extract<55:48>(v2058)
  t185 = extract<47:40>(v2058)
  t186 = extract<39:32>(v2058)
  t187 = extract<31:24>(v2058)
  t188 = extract<23:16>(v2058)
  t189 = extract<15:8>(v2058)
  t190 = extract<63:56>(v2056)
  t191 = extract<55:48>(v2056)
  t192 = extract<47:40>(v2056)
  t193 = extract<39:32>(v2056)
  t194 = extract<31:24>(v2056)
  t195 = extract<23:16>(v2056)
  t196 = extract<15:8>(v2056)
  t197 = extract<63:56>(v2051)
  t198 = extract<55:48>(v2051)
  t199 = extract<47:40>(v2051)
  t200 = extract<39:32>(v2051)
  t201 = extract<31:24>(v2051)
  t202 = extract<23:16>(v2051)
  t203 = extract<15:8>(v2051)
  t204 = extract<63:56>(v2053)
  t205 = extract<55:48>(v2053)
  t206 = extract<47:40>(v2053)
  t207 = extract<39:32>(v2053)
  t208 = extract<31:24>(v2053)
  t209 = extract<23:16>(v2053)
  t210 = extract<15:8>(v2053)
  t211 = extract<63:56>(v2055)
  t212 = extract<55:48>(v2055)
  t213 = extract<47:40>(v2055)
  t214 = extract<39:32>(v2055)
  t215 = extract<31:24>(v2055)
  t216 = extract<23:16>(v2055)
  t217 = extract<15:8>(v2055)
  t218 = extract<63:56>(v2057)
  t219 = extract<55:48>(v2057)
  t220 = extract<47:40>(v2057)
  t221 = extract<39:32>(v2057)
  t222 = extract<31:24>(v2057)
  t223 = extract<23:16>(v2057)
  t224 = extract<15:8>(v2057)
  t225 = extract<63:56>(v2403)
  t226 = extract<55:48>(v2403)
  t227 = extract<47:40>(v2403)
  t228 = extract<39:32>(v2403)
  t229 = extract<31:24>(v2403)
  t230 = extract<23:16>(v2403)
  t231 = extract<15:8>(v2403)
  t232 = extract<63:56>(v2059)
  t233 = extract<55:48>(v2059)
  t234 = extract<47:40>(v2059)
  t235 = extract<39:32>(v2059)
  t236 = extract<31:24>(v2059)
  t237 = extract<23:16>(v2059)
  t238 = extract<15:8>(v2059)
  t239 = extract<63:56>(v2049)
  t240 = extract<55:48>(v2049)
  t241 = extract<47:40>(v2049)
  t242 = extract<39:32>(v2049)
  t243 = extract<31:24>(v2049)
  t244 = extract<23:16>(v2049)
  t245 = extract<15:8>(v2049)
  t246 = extract<63:56>(v3309)
  t247 = extract<55:48>(v3309)
  t248 = extract<47:40>(v3309)
  t249 = extract<39:32>(v3309)
  t250 = extract<31:24>(v3309)
  t251 = extract<23:16>(v3309)
  t252 = extract<15:8>(v3309)
  t253 = extract<63:56>(v3328)
  t254 = extract<55:48>(v3328)
  t255 = extract<47:40>(v3328)
  t256 = extract<39:32>(v3328)
  t257 = extract<31:24>(v3328)
  t258 = extract<23:16>(v3328)
  t259 = extract<15:8>(v3328)
  t260 = extract<63:56>(v3390)
  t261 = extract<55:48>(v3390)
  t262 = extract<47:40>(v3390)
  t263 = extract<39:32>(v3390)
  t264 = extract<31:24>(v3390)
  t265 = extract<23:16>(v3390)
  t266 = extract<15:8>(v3390)
  t267 = extract<63:56>(v3422)
  t268 = extract<55:48>(v3422)
  t269 = extract<47:40>(v3422)
  t270 = extract<39:32>(v3422)
  t271 = extract<31:24>(v3422)
  t272 = extract<23:16>(v3422)
  t273 = extract<15:8>(v3422)
  t274 = extract<63:56>(v3448)
  t275 = extract<55:48>(v3448)
  t276 = extract<47:40>(v3448)
  t277 = extract<39:32>(v3448)
  t278 = extract<31:24>(v3448)
  t279 = extract<23:16>(v3448)
  t280 = extract<15:8>(v3448)
  t281 = extract<63:56>(v3461)
  t282 = extract<55:48>(v3461)
  t283 = extract<47:40>(v3461)
  t284 = extract<39:32>(v3461)
  t285 = extract<31:24>(v3461)
  t286 = extract<23:16>(v3461)
  t287 = extract<15:8>(v3461)
  t288 = extract<63:56>(v3489)
  t289 = extract<55:48>(v3489)
  t290 = extract<47:40>(v3489)
  t291 = extract<39:32>(v3489)
  t292 = extract<31:24>(v3489)
  t293 = extract<23:16>(v3489)
  t294 = extract<15:8>(v3489)
  t295 = extract<63:56>(v3502)
  t296 = extract<55:48>(v3502)
  t297 = extract<47:40>(v3502)
  t298 = extract<39:32>(v3502)
  t299 = extract<31:24>(v3502)
  t300 = extract<23:16>(v3502)
  t301 = extract<15:8>(v3502)
  t302 = extract<63:56>(v3515)
  t303 = extract<55:48>(v3515)
  t304 = extract<47:40>(v3515)
  t305 = extract<39:32>(v3515)
  t306 = extract<31:24>(v3515)
  t307 = extract<23:16>(v3515)
  t308 = extract<15:8>(v3515)
  t309 = extract<63:56>(v4204)
  t310 = extract<55:48>(v4204)
  t311 = extract<47:40>(v4204)
  t312 = extract<39:32>(v4204)
  t313 = extract<31:24>(v4204)
  t314 = extract<23:16>(v4204)
  t315 = extract<15:8>(v4204)
  t316 = (v4222 - v4204)
  t317 = (extract<31:0>(v4233) + zext<?>(v4374))
  t318 = extract<63:56>(v4429)
  t319 = extract<55:48>(v4429)
  t320 = extract<47:40>(v4429)
  t321 = extract<39:32>(v4429)
  t322 = extract<31:24>(v4429)
  t323 = extract<23:16>(v4429)
  t324 = extract<15:8>(v4429)
  t325 = extract<63:56>(v4844)
  t326 = extract<55:48>(v4844)
  t327 = extract<47:40>(v4844)
  t328 = extract<39:32>(v4844)
  t329 = extract<31:24>(v4844)
  t330 = extract<23:16>(v4844)
  t331 = extract<15:8>(v4844)
  t332 = (v4939 - v4946)
  t333 = (extract<31:0>(v4965) & extract<31:0>(v4886))
  t334 = extract<63:56>(v5010)
  t335 = extract<55:48>(v5010)
  t336 = extract<47:40>(v5010)
  t337 = extract<39:32>(v5010)
  t338 = extract<31:24>(v5009)
  t339 = extract<23:16>(v5009)
  t340 = extract<15:8>(v5009)
  t341 = extract<63:56>(v4596)
  t342 = extract<55:48>(v4596)
  t343 = extract<47:40>(v4596)
  t344 = extract<39:32>(v4596)
  t345 = extract<31:24>(v4596)
  t346 = extract<23:16>(v4596)
  t347 = extract<15:8>(v4596)
  t348 = extract<63:56>(v6411)
  t349 = extract<55:48>(v6411)
  t350 = extract<47:40>(v6411)
  t351 = extract<39:32>(v6411)
  t352 = extract<31:24>(v6411)
  t353 = extract<23:16>(v6411)
  t354 = extract<15:8>(v6411)
  t355 = extract<63:56>(v6680)
  t356 = extract<55:48>(v6680)
  t357 = extract<47:40>(v6680)
  t358 = extract<39:32>(v6680)
  t359 = extract<63:56>(v6758)
  t360 = extract<55:48>(v6758)
  t361 = extract<47:40>(v6758)
  t362 = extract<39:32>(v6758)
  t363 = extract<31:24>(v6758)
  t364 = extract<23:16>(v6758)
  t365 = extract<15:8>(v6758)
  t366 = extract<31:0>(v6857)
  t367 = (v6867 & 0xfffffff)
  t368 = extract<31:0>(v6908)
  t369 = -(v6891)
  t370 = (v6933 + extract<31:0>(v6959))
  t371 = (v6978 & 0xfffffff)
  t372 = (v6978 - v6936)
  t373 = (v6997 - extract<31:0>(v6976))
  t374 = (0xfffffff & v7006)
  t375 = -(v6989)
  t376 = (extract<31:0>(v6908) + extract<31:0>(v6959))
  t377 = (v7070 & 0xfffffff)
  t378 = (v7015 - v6989)
  t379 = extract<63:56>(v7112)
  t380 = extract<55:48>(v7112)
  t381 = extract<47:40>(v7112)
  t382 = extract<39:32>(v7112)
  t383 = extract<31:24>(v7112)
  t384 = extract<23:16>(v7112)
  t385 = extract<15:8>(v7112)
  t386 = extract<63:56>(v6651)
  t387 = extract<55:48>(v6651)
  t388 = extract<47:40>(v6651)
  t389 = extract<39:32>(v6651)
  t390 = extract<31:24>(v6651)
  t391 = extract<23:16>(v6651)
  t392 = extract<15:8>(v6651)
  t393 = extract<63:56>(v7136)
  t394 = extract<55:48>(v7136)
  t395 = extract<47:40>(v7136)
  t396 = extract<39:32>(v7136)
  t397 = extract<31:24>(v7136)
  t398 = extract<23:16>(v7136)
  t399 = extract<15:8>(v7136)
  t400 = (v6936 + extract<31:0>(v6976))
  t401 = -(v7164)
  t402 = (v7173 & 0xfffffff)
  t403 = ((extract<7:0>(v7044) + (((((~(v6953) & ~(v6957)) == 1) ? 0x1 : 0x0) & ((v7084 == 1) ? 0x1 : 0x0)) | (((~(v7062) & ~(v7066)) == 1) ? 0x1 : 0x0))) - ((((((~(v6970) & ~(v6974)) == 1) ? 0x1 : 0x0) & ((v7187 == 1) ? 0x1 : 0x0)) | (((~(v7104) & ~(v7108)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7044)))
  t404 = zext<?>(v7246)
  t405 = extract<63:56>(v7309)
  t406 = extract<55:48>(v7309)
  t407 = extract<47:40>(v7309)
  t408 = extract<39:32>(v7309)
  t409 = extract<31:24>(v7309)
  t410 = extract<23:16>(v7309)
  t411 = extract<15:8>(v7309)
  t412 = extract<63:56>(v7374)
  t413 = extract<55:48>(v7374)
  t414 = extract<47:40>(v7374)
  t415 = extract<39:32>(v7374)
  t416 = extract<31:24>(v7374)
  t417 = extract<23:16>(v7374)
  t418 = extract<15:8>(v7374)
  t419 = extract<63:56>(v7609)
  t420 = extract<55:48>(v7609)
  t421 = extract<47:40>(v7609)
  t422 = extract<39:32>(v7609)
  t423 = extract<31:24>(v7609)
  t424 = extract<23:16>(v7609)
  t425 = extract<15:8>(v7609)
  t426 = extract<63:56>(v7726)
  t427 = extract<55:48>(v7726)
  t428 = extract<47:40>(v7726)
  t429 = extract<39:32>(v7726)
  t430 = extract<31:24>(v7726)
  t431 = extract<23:16>(v7726)
  t432 = extract<15:8>(v7726)
  t433 = extract<7:0>(v7995)
  t434 = (0x2 * extract<7:0>(v7995))
  t435 = (0x3 * extract<7:0>(v7995))
  t436 = (0x4 * extract<7:0>(v7995))
  t437 = (0x5 * extract<7:0>(v7995))
  t438 = (0x6 * extract<7:0>(v7995))
  t439 = (0x7 * extract<7:0>(v7995))
  t440 = (0x8 * extract<7:0>(v7995))
  t441 = (0x9 * extract<7:0>(v7995))
  t442 = (0xa * extract<7:0>(v7995))
  t443 = (0xb * extract<7:0>(v7995))
  t444 = (0xc * extract<7:0>(v7995))
  t445 = (0xd * extract<7:0>(v7995))
  t446 = (0xe * extract<7:0>(v7995))
  t447 = (0xf * extract<7:0>(v7995))
  t448 = (0x10 * extract<7:0>(v7995))
  t449 = (0x11 * extract<7:0>(v7995))
  t450 = (0x12 * extract<7:0>(v7995))
  t451 = (0x13 * extract<7:0>(v7995))
  t452 = (0x14 * extract<7:0>(v7995))
  t453 = (0x15 * extract<7:0>(v7995))
  t454 = (0x16 * extract<7:0>(v7995))
  t455 = (0x17 * extract<7:0>(v7995))
  t456 = (0x18 * extract<7:0>(v7995))
  t457 = (0x19 * extract<7:0>(v7995))
  t458 = (0x1a * extract<7:0>(v7995))
  t459 = (0x1b * extract<7:0>(v7995))
  t460 = (0x1c * extract<7:0>(v7995))
  t461 = (0x1d * extract<7:0>(v7995))
  t462 = (0x1e * extract<7:0>(v7995))
  t463 = (0x1f * extract<7:0>(v7995))
  t464 = (0x20 * extract<7:0>(v7995))
  t465 = (0x21 * extract<7:0>(v7995))
  t466 = (0x22 * extract<7:0>(v7995))
  t467 = (0x23 * extract<7:0>(v7995))
  t468 = (0x24 * extract<7:0>(v7995))
  t469 = (0x25 * extract<7:0>(v7995))
  t470 = (0x26 * extract<7:0>(v7995))
  t471 = (0x27 * extract<7:0>(v7995))
  t472 = (0x28 * extract<7:0>(v7995))
  t473 = (0x29 * extract<7:0>(v7995))
  t474 = (0x2a * extract<7:0>(v7995))
  t475 = (0x2b * extract<7:0>(v7995))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f10d10: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bb733a: mov rbp, rsp
    rbp = v2783;

    // 0x140bb7344: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140bb7350: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x140bb736c: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x140bb73b7: mov rdi, rcx
    rdi = v2909;

    // 0x140bb73ba: mov rbx, rcx
    rbx = v2909;

    // 0x140bb73c4: mov rcx, rdi
    rcx = v2929;

    // 0x140bb73cb: mov rsi, rdi
    rsi = v2929;

    // 0x140bb73df: mov r10, rbx
    r10 = v2920;

    // 0x140bb73e2: mov r15, rbx
    r15 = v2920;

    // 0x140bb73ec: mov rcx, r10
    rcx = v2971;

    // 0x140bb73f3: mov rbx, r10
    rbx = v2971;

    // 0x140bb7435: mov r10, r15
    r10 = v2962;

    // 0x140bb7443: mov rcx, r10
    rcx = v3080;

    // 0x140bb744a: mov rbx, r10
    rbx = v3080;

    // 0x140bb747e: mov r10, r15
    r10 = v2962;

    // 0x140bb7488: mov rcx, r10
    rcx = v3168;

    // 0x140bb748f: mov rbx, r10
    rbx = v3168;

    // 0x140bb74ca: add rax, r8
    rax = v3024;

    // 0x140bb74cd: mov r15, r14
    r15 = v2837;

    // 0x140bb74f2: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140bb74f7: add rdx, rcx
    rdx = t1;

    // 0x140bb7501: add rcx, qword ptr [r12 + 0x120]
    rcx = t2;

    // 0x140bb7538: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140bb7540: add rdx, rcx
    rdx = v3388;

    // 0x140bb754a: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140bb7555: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140bb756a: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140bb7573: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140bb757f: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140bb7587: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140bb7593: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140bb75a2: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140bb75b1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140bb75e2: mov r14, qword ptr [rbp - 0x78]
    r14 = v2805;

    // 0x140bb7644: imul rax, r11
    rax = v3570;

    // 0x140bb767a: add r9, rdx
    r9 = v3726;

    // 0x140bb767d: mov rcx, r8
    rcx = v3543;

    // 0x140bb768e: add rcx, r9
    rcx = v3752;

    // 0x140bb76ca: add rdx, rax
    rdx = v3796;

    // 0x140bb76dd: mov rsi, rdx
    rsi = v3845;

    // 0x140bb76fa: mov rdx, rbx
    rdx = v3474;

    // 0x140bb76fd: mov r9, r11
    r9 = v3708;

    // 0x140bb771e: sub r9, rax
    r9 = v3929;

    // 0x140bb7731: add rdx, rcx
    rdx = v3955;

    // 0x140bb7737: add rsi, rax
    rsi = v3971;

    // 0x140bb773e: add rsi, rdx
    rsi = v3979;

    // 0x140bb774a: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3461;

    // 0x140bb774e: mov rsi, rdi
    rsi = v4012;

    // 0x140bb7751: and rsi, rax
    rsi = t3;

    // 0x140bb7754: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3476;

    // 0x140bb7758: mov rdx, rcx
    rdx = v4023;

    // 0x140bb775e: mov r10, rcx
    r10 = v4023;

    // 0x140bb7761: mov r15, rcx
    r15 = v4023;

    // 0x140bb776b: mov r9, rdi
    r9 = v4012;

    // 0x140bb776e: shr r9, 0x1a
    r9 = t4;

    // 0x140bb7772: and r9, rax
    r9 = t5;

    // 0x140bb777d: shr rdi, 0x34
    rdi = t6;

    // 0x140bb7784: mov rcx, rdx
    rcx = v4027;

    // 0x140bb778f: mov rax, rsi
    rax = v4096;

    // 0x140bb77a1: mov r12, rcx
    r12 = v4109;

    // 0x140bb77a8: add r12, rdx
    r12 = v4092;

    // 0x140bb77ab: mov r8, r12
    r8 = v4133;

    // 0x140bb77ae: add r12, rax
    r12 = v4102;

    // 0x140bb77c1: mov rax, qword ptr [rbp - 0x40]
    rax = v3448;

    // 0x140bb77c5: lea rbx, [r12 + rax]
    rbx = v4167;

    // 0x140bb77cc: add r12, r12
    r12 = v4171;

    // 0x140bb77cf: mov r14, rbx
    r14 = v4169;

    // 0x140bb77d2: sub rbx, r12
    rbx = v4169;

    // 0x140bb77e3: mov r12, rax
    r12 = v4167;

    // 0x140bb77e6: and r12, r9
    r12 = t7;

    // 0x140bb77ed: and r14, r9
    r14 = t8;

    // 0x140bb77f0: mov r13, rax
    r13 = v4167;

    // 0x140bb77f3: mov r9, rax
    r9 = v4167;

    // 0x140bb77f6: shr r13, 0x27
    r13 = t9;

    // 0x140bb77fa: mov r12, r11
    r12 = v4160;

    // 0x140bb782c: shr r9, 0x26
    r9 = t10;

    // 0x140bb783a: adc r12d, r13d
    r12 = t11;

    // 0x140bb783d: add r12d, ecx
    r12 = t11;

    // 0x140bb784a: and rbx, rax
    rbx = t12;

    // 0x140bb7850: sbb r12d, r11d
    r12 = t11;

    // 0x140bb7853: shl r12, 0x27
    r12 = t13;

    // 0x140bb7857: or r12, rbx
    r12 = t14;

    // 0x140bb7864: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2818;

    // 0x140bb787b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2805;

    // 0x140bb787f: sub rcx, r12
    rcx = t15;

    // 0x140bb7882: mov r9, r12
    r9 = v4429;

    // 0x140bb788c: add rax, rcx
    rax = t16;

    // 0x140bb788f: mov r12, qword ptr [rbp - 0x28]
    r12 = v3628;

    // 0x140bb78a4: add rdx, rcx
    rdx = t17;

    // 0x140bb78a7: sub rdx, rax
    rdx = v4503;

    // 0x140bb78b4: add rsi, rdx
    rsi = t18;

    // 0x140bb78c4: add rdx, rcx
    rdx = t19;

    // 0x140bb78c7: sub rdx, rax
    rdx = v4538;

    // 0x140bb78ca: add rax, r9
    rax = v4467;

    // 0x140bb78d2: add rax, rsi
    rax = v4554;

    // 0x140bb78d5: sub rdx, rsi
    rdx = v4546;

    // 0x140bb78e2: add rsi, rdx
    rsi = t20;

    // 0x140bb78ea: add rsi, rax
    rsi = v4566;

    // 0x140bb78f7: mov r9, qword ptr [rbp - 0x90]
    r9 = v3502;

    // 0x140bb78fe: mov rdx, r9
    rdx = v4606;

    // 0x140bb7901: xor rdx, rax
    rdx = t21;

    // 0x140bb7904: imul rdx, rax
    rdx = t22;

    // 0x140bb7908: mov rcx, rdx
    rcx = v4617;

    // 0x140bb790b: shr rcx, 0x3c
    rcx = t23;

    // 0x140bb790f: mov r10, rdx
    r10 = v4617;

    // 0x140bb7912: shr r10, 0x20
    r10 = t24;

    // 0x140bb7916: shr r10, cl
    r10 = t25;

    // 0x140bb7923: mov r8, r9
    r8 = v4606;

    // 0x140bb7926: mov r11, r9
    r11 = v4606;

    // 0x140bb7929: xor r8, rdi
    r8 = t26;

    // 0x140bb792c: imul r8, rdi
    r8 = t27;

    // 0x140bb7930: mov rcx, r8
    rcx = v4659;

    // 0x140bb7933: shr rcx, 0x3c
    rcx = t28;

    // 0x140bb7937: mov r9, r8
    r9 = v4659;

    // 0x140bb793a: shr r9, 0x20
    r9 = t29;

    // 0x140bb793e: shr r9, cl
    r9 = t30;

    // 0x140bb7941: xor r10, rdx
    r10 = t31;

    // 0x140bb7944: imul r10, rax
    r10 = t32;

    // 0x140bb7948: xor r9, r8
    r9 = t33;

    // 0x140bb794b: imul r9, rdi
    r9 = t34;

    // 0x140bb7959: mov rdi, r11
    rdi = v4650;

    // 0x140bb795c: xor rdi, rdx
    rdi = t35;

    // 0x140bb795f: imul rdi, rdx
    rdi = t36;

    // 0x140bb7963: mov rcx, rdi
    rcx = v4721;

    // 0x140bb7966: shr rcx, 0x3c
    rcx = t37;

    // 0x140bb796a: mov rax, rdi
    rax = v4721;

    // 0x140bb796d: shr rax, 0x20
    rax = t38;

    // 0x140bb7971: shr rax, cl
    rax = t39;

    // 0x140bb7974: xor rax, rdi
    rax = t40;

    // 0x140bb7977: imul rax, rdx
    rax = t41;

    // 0x140bb797b: xor rax, r9
    rax = t42;

    // 0x140bb7988: mov rdi, r11
    rdi = v4650;

    // 0x140bb798b: xor rdi, rdx
    rdi = t43;

    // 0x140bb798e: imul rdi, rdx
    rdi = t44;

    // 0x140bb7992: mov rcx, rdi
    rcx = v4779;

    // 0x140bb7995: shr rcx, 0x3c
    rcx = t45;

    // 0x140bb7999: mov r8, rdi
    r8 = v4779;

    // 0x140bb799c: shr r8, 0x20
    r8 = t46;

    // 0x140bb79a0: shr r8, cl
    r8 = t47;

    // 0x140bb79ad: xor rcx, rax
    rcx = t48;

    // 0x140bb79b0: xor r8, rdi
    r8 = t49;

    // 0x140bb79b3: imul r8, rdx
    r8 = t50;

    // 0x140bb79b7: xor r8, r9
    r8 = t51;

    // 0x140bb79c4: xor rax, r8
    rax = t52;

    // 0x140bb79c7: xor r10, r9
    r10 = t53;

    // 0x140bb79db: add rdi, r10
    rdi = t54;

    // 0x140bb79e0: or rax, rcx
    rax = t55;

    // 0x140bb79e3: sete bl
    rbx = t56;

    // 0x140bb79f0: mov rdx, r11
    rdx = v4650;

    // 0x140bb79f3: xor rdx, rax
    rdx = t57;

    // 0x140bb79f6: imul rdx, rax
    rdx = t58;

    // 0x140bb79fa: mov rcx, rdx
    rcx = v4899;

    // 0x140bb79fd: shr rcx, 0x3c
    rcx = t59;

    // 0x140bb7a01: mov r8, rdx
    r8 = v4899;

    // 0x140bb7a04: shr r8, 0x20
    r8 = t60;

    // 0x140bb7a08: shr r8, cl
    r8 = t61;

    // 0x140bb7a0b: xor r8, rdx
    r8 = t62;

    // 0x140bb7a0e: imul r8, rax
    r8 = t63;

    // 0x140bb7a12: xor r8, r9
    r8 = t64;

    // 0x140bb7a24: sete cl
    rcx = t65;

    // 0x140bb7a27: mov r9, rcx
    r9 = v4963;

    // 0x140bb7a34: mov r8, qword ptr [rbp - 0x70]
    r8 = v3476;

    // 0x140bb7a38: mov rdx, r8
    rdx = v4969;

    // 0x140bb7a3b: xor rdx, rax
    rdx = v4967;

    // 0x140bb7a42: mov rcx, rdx
    rcx = v4980;

    // 0x140bb7a49: mov r10, rdx
    r10 = v4980;

    // 0x140bb7a53: and r9d, ebx
    r9 = t66;

    // 0x140bb7a56: mov r11, r9
    r11 = v5010;

    // 0x140bb7a6e: mov rdx, r8
    rdx = v4969;

    // 0x140bb7a71: mov r9, r8
    r9 = v4969;

    // 0x140bb7a74: xor rdx, rax
    rdx = v5041;

    // 0x140bb7a7b: mov rcx, rdx
    rcx = v5054;

    // 0x140bb7a82: mov r8, rdx
    r8 = v5054;

    // 0x140bb7aad: mov r8, r9
    r8 = v5045;

    // 0x140bb7ab0: mov rbx, r9
    rbx = v5045;

    // 0x140bb7ab3: xor r8, rdx
    r8 = v5110;

    // 0x140bb7aba: mov rcx, r8
    rcx = v5123;

    // 0x140bb7ac1: mov r9, r8
    r9 = v5123;

    // 0x140bb7ae2: imul rdi, r11
    rdi = t67;

    // 0x140bb7afa: sub r9, rdi
    r9 = t68;

    // 0x140bb7b0e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3775;

    // 0x140bb7b23: mov r8, rbx
    r8 = v5114;

    // 0x140bb7b26: xor r8, rdx
    r8 = v5232;

    // 0x140bb7b2d: mov rcx, r8
    rcx = v5243;

    // 0x140bb7b34: mov r11, r8
    r11 = v5243;

    // 0x140bb7b48: mov r13, qword ptr [rbp - 0x30]
    r13 = v3991;

    // 0x140bb7b57: mov rdx, r12
    rdx = v4488;

    // 0x140bb7b79: mov r8, rcx
    r8 = v5330;

    // 0x140bb7b8a: mov rdx, rbx
    rdx = v5114;

    // 0x140bb7b8d: xor rdx, rax
    rdx = v5350;

    // 0x140bb7b94: mov rcx, rdx
    rcx = v5361;

    // 0x140bb7b9b: mov rsi, rdx
    rsi = v5361;

    // 0x140bb7bb6: add r9, rdi
    r9 = v5179;

    // 0x140bb7bb9: mov rax, rsi
    rax = v5401;

    // 0x140bb7bbc: sub rax, r9
    rax = t69;

    // 0x140bb7bc9: add rdi, rax
    rdi = t70;

    // 0x140bb7bd0: add rdi, r9
    rdi = v5419;

    // 0x140bb7bf0: mov r9, rax
    r9 = v5463;

    // 0x140bb7bf3: mov rbx, rax
    rbx = v5463;

    // 0x140bb7bfd: mov rcx, r9
    rcx = v5480;

    // 0x140bb7c04: mov rsi, r9
    rsi = v5480;

    // 0x140bb7c18: mov r11, rax
    r11 = v5463;

    // 0x140bb7c22: mov rcx, r11
    rcx = v5520;

    // 0x140bb7c29: mov rax, r11
    rax = v5520;

    // 0x140bb7c5b: mov r9, rbx
    r9 = v5471;

    // 0x140bb7c65: mov rcx, r9
    rcx = v5598;

    // 0x140bb7c6c: mov r10, r9
    r10 = v5598;

    // 0x140bb7c97: mov r10, rbx
    r10 = v5471;

    // 0x140bb7ca8: mov rcx, r10
    rcx = v5676;

    // 0x140bb7caf: mov r11, r10
    r11 = v5676;

    // 0x140bb7cd3: mov r12, r14
    r12 = v4438;

    // 0x140bb7cd9: mov r10, qword ptr [rbp - 0x18]
    r10 = v3609;

    // 0x140bb7cea: sub rsi, rdi
    rsi = t71;

    // 0x140bb7d00: mov r14, rdx
    r14 = v5793;

    // 0x140bb7d11: mov r9, rbx
    r9 = v5471;

    // 0x140bb7d1b: mov rcx, r9
    rcx = v5812;

    // 0x140bb7d22: mov r11, r9
    r11 = v5812;

    // 0x140bb7d2f: mov r13, r14
    r13 = v5841;

    // 0x140bb7d47: mov rdx, r11
    rdx = v5872;

    // 0x140bb7d4a: sub rdx, rdi
    rdx = t72;

    // 0x140bb7d4d: sub rdx, rsi
    rdx = v5892;

    // 0x140bb7d5a: mov r11, r15
    r11 = v5228;

    // 0x140bb7d5d: xor r11, r9
    r11 = v5908;

    // 0x140bb7d64: mov rcx, r11
    rcx = v5919;

    // 0x140bb7d6b: mov r10, r11
    r10 = v5919;

    // 0x140bb7d7f: add rax, rdx
    rax = t73;

    // 0x140bb7d93: mov r11, r15
    r11 = v5228;

    // 0x140bb7d96: xor r11, r9
    r11 = v5969;

    // 0x140bb7d9d: mov rcx, r11
    rcx = v5980;

    // 0x140bb7da4: mov rdx, r11
    rdx = v5980;

    // 0x140bb7dcf: mov r14, r15
    r14 = v5228;

    // 0x140bb7dd6: xor r14, r11
    r14 = v6036;

    // 0x140bb7ddd: mov rcx, r14
    rcx = v6058;

    // 0x140bb7de4: mov r10, r14
    r10 = v6058;

    // 0x140bb7e02: mov r14, r15
    r14 = v5228;

    // 0x140bb7e05: xor r14, r11
    r14 = v6105;

    // 0x140bb7e0c: mov rcx, r14
    rcx = v6116;

    // 0x140bb7e13: mov r15, r14
    r15 = v6116;

    // 0x140bb7e48: mov r15, qword ptr [rbp - 0x50]
    r15 = v3271;

    // 0x140bb7e4f: mov rbx, r12
    rbx = v5739;

    // 0x140bb7e59: add rdx, rdi
    rdx = v5451;

    // 0x140bb7e66: sub r10, rdx
    r10 = t74;

    // 0x140bb7e86: mov r12, r15
    r12 = v6258;

    // 0x140bb7e93: mov r13, qword ptr [rbp - 0x58]
    r13 = v2962;

    // 0x140bb7e9e: mov rcx, r13
    rcx = v6278;

    // 0x140bb7ea5: mov r14, r13
    r14 = v6278;

    // 0x140bb7ec1: sub r14, rdi
    r14 = t75;

    // 0x140bb7ec4: sub r14, rsi
    r14 = v6339;

    // 0x140bb7ec7: sub r14, rax
    r14 = v6347;

    // 0x140bb7eca: sub r14, r10
    r14 = v6355;

    // 0x140bb7ed7: add rax, r14
    rax = t76;

    // 0x140bb7eda: add rdx, qword ptr [rbp - 0x98]
    rdx = t77;

    // 0x140bb7ee1: add rdx, r10
    rdx = v6381;

    // 0x140bb7eee: add rcx, rdx
    rcx = t78;

    // 0x140bb7ef5: add rcx, rax
    rcx = v6399;

    // 0x140bb7efc: mov r11, qword ptr [rbp - 0x48]
    r11 = v3435;

    // 0x140bb7f00: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3422;

    // 0x140bb7f07: sub r10, r11
    r10 = t79;

    // 0x140bb7f0a: mov r15, qword ptr [rbp - 0x10]
    r15 = v5010;

    // 0x140bb7f0e: mov rsi, r15
    rsi = v6442;

    // 0x140bb7f11: imul rsi, r10
    rsi = t80;

    // 0x140bb7f15: lea rdx, [r11 + rsi]
    rdx = t81;

    // 0x140bb7f19: mov r13, qword ptr [rbp - 0x38]
    r13 = v5228;

    // 0x140bb7f1d: sub r13, rdx
    r13 = t82;

    // 0x140bb7f20: mov r14, qword ptr [rbp - 0x40]
    r14 = v5185;

    // 0x140bb7f28: add rsi, r13
    rsi = v6446;

    // 0x140bb7f2b: sub r10, rsi
    r10 = t83;

    // 0x140bb7f32: sub r8, rsi
    r8 = t84;

    // 0x140bb7f35: mov rcx, rbx
    rcx = v6196;

    // 0x140bb7f3b: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3528;

    // 0x140bb7f42: mov rdi, r9
    rdi = v6506;

    // 0x140bb7f48: add rsi, r11
    rsi = t85;

    // 0x140bb7f4b: sub rdi, rsi
    rdi = t86;

    // 0x140bb7f4e: mov rcx, r10
    rcx = v6476;

    // 0x140bb7f51: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5330;

    // 0x140bb7f59: sub r8, rcx
    r8 = v6488;

    // 0x140bb7f5c: mov rax, qword ptr [rbp - 0x20]
    rax = v5762;

    // 0x140bb7f64: sub rdi, rcx
    rdi = v6525;

    // 0x140bb7f67: add rcx, r8
    rcx = v6551;

    // 0x140bb7f6a: sub rdi, r8
    rdi = v6555;

    // 0x140bb7f6d: add r13, rdx
    r13 = v6450;

    // 0x140bb7f70: sub r10, rcx
    r10 = v6476;

    // 0x140bb7f73: add r13, rcx
    r13 = v6579;

    // 0x140bb7f76: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5841;

    // 0x140bb7f7a: mov r8, rcx
    r8 = v6603;

    // 0x140bb7f7d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6225;

    // 0x140bb7f84: or r8, rdx
    r8 = v6607;

    // 0x140bb7f8f: sub rdi, r10
    rdi = v6571;

    // 0x140bb7f92: add r13, r10
    r13 = v6595;

    // 0x140bb7f99: add r13, rdi
    r13 = v6639;

    // 0x140bb7f9c: or rax, r14
    rax = v6462;

    // 0x140bb7f9f: or rax, rsi
    rax = v6535;

    // 0x140bb7fa2: or rax, r15
    rax = v6442;

    // 0x140bb7fa5: or rax, rcx
    rax = v6673;

    // 0x140bb7fac: mov r10, rax
    r10 = v6680;

    // 0x140bb7faf: or r10, rdx
    r10 = v6698;

    // 0x140bb7fb2: mov rsi, rdx
    rsi = v6607;

    // 0x140bb7fb5: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3309;

    // 0x140bb7fbc: imul rcx, r10
    rcx = t87;

    // 0x140bb7fc0: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3328;

    // 0x140bb7fc7: sub rdx, rcx
    rdx = t88;

    // 0x140bb7fca: add rcx, qword ptr [rbp - 0x68]
    rcx = t89;

    // 0x140bb7fd8: add rax, rcx
    rax = t90;

    // 0x140bb7fe3: add rax, rdx
    rax = v6735;

    // 0x140bb7ffa: mov cl, byte ptr [rbp - 2]
    rcx = t91;

    // 0x140bb7fff: mov al, byte ptr [rbp - 1]
    rax = t92;

    // 0x140bb8002: or al, cl
    rax = t92;

    // 0x140bb8004: and al, bl
    rax = t92;

    // 0x140bb8006: or r12, rsi
    r12 = v6707;

    // 0x140bb8010: or rax, r12
    rax = v6828;

    // 0x140bb8013: imul r8, rax
    r8 = v6779;

    // 0x140bb801e: imul r10, qword ptr [rbp - 0xf8]
    r10 = t93;

    // 0x140bb8026: mov r11, r9
    r11 = v6506;

    // 0x140bb802c: mov r15, qword ptr [rbp - 0x90]
    r15 = v3502;

    // 0x140bb8033: or eax, r15d
    rax = t94;

    // 0x140bb8036: lea ebx, [r9 + r15]
    rbx = t95;

    // 0x140bb803a: mov esi, ebx
    rsi = t95;

    // 0x140bb8049: and esi, edx
    rsi = t96;

    // 0x140bb804d: mov rcx, r15
    rcx = v6857;

    // 0x140bb8050: shr rcx, 0x1c
    rcx = t97;

    // 0x140bb8054: mov rax, r9
    rax = v6506;

    // 0x140bb8061: lea edi, [rax + rcx]
    rdi = t98;

    // 0x140bb8064: or eax, ecx
    rax = t99;

    // 0x140bb806c: seta r14b
    r14 = t100;

    // 0x140bb8075: seta r12b
    r12 = t101;

    // 0x140bb8079: add edi, r14d
    rdi = t102;

    // 0x140bb807c: mov esi, edi
    rsi = t102;

    // 0x140bb807e: and esi, edx
    rsi = t103;

    // 0x140bb8080: sub edi, eax
    rdi = t104;

    // 0x140bb8082: sub edi, r12d
    rdi = t105;

    // 0x140bb8085: and edx, edi
    rdx = t106;

    // 0x140bb8087: shl rdi, 0x1c
    rdi = t107;

    // 0x140bb808b: or rbx, rdi
    rbx = v7023;

    // 0x140bb8092: shr r15, 0x38
    r15 = t108;

    // 0x140bb8099: or dil, r15b
    rdi = t109;

    // 0x140bb809f: seta r9b
    r9 = t110;

    // 0x140bb80a3: add ecx, r14d
    rcx = t111;

    // 0x140bb80ac: sete cl
    rcx = t112;

    // 0x140bb80af: and r14b, cl
    r14 = t113;

    // 0x140bb80b2: or r14b, r9b
    r14 = t114;

    // 0x140bb80b7: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2673;

    // 0x140bb80be: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6411;

    // 0x140bb80c9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6758;

    // 0x140bb80d5: mov r13, rcx
    r13 = v7110;

    // 0x140bb80d8: seta cl
    rcx = t115;

    // 0x140bb80db: add eax, r12d
    rax = t116;

    // 0x140bb80de: neg eax
    rax = t117;

    // 0x140bb80e5: sete al
    rax = t118;

    // 0x140bb80e8: add r11b, r15b
    r11 = t109;

    // 0x140bb80eb: add r11b, r14b
    r11 = t119;

    // 0x140bb80ee: and r12b, al
    r12 = t120;

    // 0x140bb80f1: or r12b, cl
    r12 = t121;

    // 0x140bb80f4: add r12b, dil
    r12 = t122;

    // 0x140bb80f7: sub r11b, r12b
    r11 = t123;

    // 0x140bb8104: and rcx, rbx
    rcx = t124;

    // 0x140bb8107: movzx eax, r11b
    rax = t125;

    // 0x140bb810b: shl rax, 0x38
    rax = t126;

    // 0x140bb810f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3369;

    // 0x140bb8116: add rcx, rdi
    rcx = v7239;

    // 0x140bb8119: sub rcx, r10
    rcx = t127;

    // 0x140bb811c: add rcx, rax
    rcx = t128;

    // 0x140bb811f: mov r15, qword ptr [rbp - 0x50]
    r15 = v6314;

    // 0x140bb8131: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3349;

    // 0x140bb813b: add r10, rax
    r10 = v6849;

    // 0x140bb813e: add r10, rcx
    r10 = v7301;

    // 0x140bb8148: mov r8, qword ptr [rbp - 0x70]
    r8 = v3476;

    // 0x140bb814c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4429;

    // 0x140bb8153: sub r8, rcx
    r8 = t129;

    // 0x140bb8156: imul r8, qword ptr [rbp - 0x58]
    r8 = t130;

    // 0x140bb815b: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2839;

    // 0x140bb8162: sub rdx, rcx
    rdx = t131;

    // 0x140bb8165: add rcx, r8
    rcx = t132;

    // 0x140bb8168: sub rdx, r8
    rdx = t133;

    // 0x140bb8170: add rdx, rcx
    rdx = v7354;

    // 0x140bb817a: mov r10, qword ptr [rbp - 0x110]
    r10 = v3515;

    // 0x140bb8181: mov rdx, rsi
    rdx = v7291;

    // 0x140bb8184: sub r10, rsi
    r10 = t134;

    // 0x140bb8191: lea rcx, [r10 + r8]
    rcx = t135;

    // 0x140bb8195: mov r14, qword ptr [rbp - 0x10]
    r14 = v5010;

    // 0x140bb8199: imul rcx, r14
    rcx = t136;

    // 0x140bb819d: add rdx, rcx
    rdx = t137;

    // 0x140bb81a0: mov r9, qword ptr [rbp - 0x118]
    r9 = v3489;

    // 0x140bb81a7: sub r9, rdx
    r9 = t138;

    // 0x140bb81aa: lea rdx, [r9 + r8]
    rdx = t139;

    // 0x140bb81ae: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5185;

    // 0x140bb81b6: sub r10, rcx
    r10 = t140;

    // 0x140bb81b9: sub r10, rdx
    r10 = v7441;

    // 0x140bb81bc: lea rsi, [r10 + r8]
    rsi = t141;

    // 0x140bb81c0: mov r11, qword ptr [rbp - 0x30]
    r11 = v5330;

    // 0x140bb81c8: sub r8, rsi
    r8 = v7405;

    // 0x140bb81cb: add r9, r8
    r9 = t142;

    // 0x140bb81ce: add r8, r10
    r8 = t143;

    // 0x140bb81d1: add rdi, qword ptr [rbp - 0x38]
    rdi = v5228;

    // 0x140bb81d5: sub rdi, rdx
    rdi = v7489;

    // 0x140bb81d8: sub rdi, rcx
    rdi = t144;

    // 0x140bb81db: add rcx, rax
    rcx = v7411;

    // 0x140bb81de: sub r9, rdx
    r9 = v7473;

    // 0x140bb81e1: add rcx, rdx
    rcx = v7513;

    // 0x140bb81e4: mov r10, qword ptr [rbp - 0x20]
    r10 = v5762;

    // 0x140bb81ec: sub rdi, r9
    rdi = v7505;

    // 0x140bb81ef: sub rdi, rsi
    rdi = v7543;

    // 0x140bb81f2: add rcx, rsi
    rcx = v7529;

    // 0x140bb81f5: sub r8, r9
    r8 = v7481;

    // 0x140bb81f8: add rcx, r9
    rcx = v7559;

    // 0x140bb81fb: mov r9, qword ptr [rbp - 0x60]
    r9 = v6609;

    // 0x140bb8203: sub rdi, r8
    rdi = v7551;

    // 0x140bb8206: add rcx, r8
    rcx = v7575;

    // 0x140bb820d: add rcx, rdi
    rcx = v7597;

    // 0x140bb8217: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4844;

    // 0x140bb821e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5401;

    // 0x140bb8225: sub rdx, rcx
    rdx = t145;

    // 0x140bb8232: add rax, rdx
    rax = t146;

    // 0x140bb8239: add rax, rcx
    rax = v7628;

    // 0x140bb823c: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5872;

    // 0x140bb8243: sub rdx, rax
    rdx = t147;

    // 0x140bb8250: add rcx, rdx
    rcx = t148;

    // 0x140bb8258: add rcx, rax
    rcx = v7654;

    // 0x140bb8265: sub rax, rcx
    rax = t149;

    // 0x140bb8270: add rcx, qword ptr [rbp - 0x98]
    rcx = t150;

    // 0x140bb8281: add rdx, rcx
    rdx = t151;

    // 0x140bb8284: add rdx, rax
    rdx = v7718;

    // 0x140bb829f: mov rdx, r14
    rdx = v7409;

    // 0x140bb82a2: imul r8, r14
    r8 = t152;

    // 0x140bb82b0: add rax, r8
    rax = t153;

    // 0x140bb82b7: sub r8, rax
    r8 = v7757;

    // 0x140bb82c4: add rcx, r8
    rcx = t154;

    // 0x140bb82cb: sub r8, rcx
    r8 = v7775;

    // 0x140bb82d8: add rsi, r8
    rsi = t155;

    // 0x140bb82e9: imul rdx, rdi
    rdx = t156;

    // 0x140bb82ed: sub r8, rsi
    r8 = v7797;

    // 0x140bb82f0: add rdi, r8
    rdi = t157;

    // 0x140bb82f7: sub r8, rdi
    r8 = v7825;

    // 0x140bb82fa: mov r9, r8
    r9 = v7845;

    // 0x140bb8307: add r8, r9
    r8 = t158;

    // 0x140bb830e: add rdx, qword ptr [rbp - 0x78]
    rdx = t159;

    // 0x140bb8312: add rdx, rax
    rdx = v7869;

    // 0x140bb8315: add rdx, rcx
    rdx = v7877;

    // 0x140bb8318: add rdx, rsi
    rdx = v7885;

    // 0x140bb831b: add rdx, rdi
    rdx = v7893;

    // 0x140bb831e: add rdx, r8
    rdx = v7901;

    // 0x140bb8321: add rdx, qword ptr [rbp - 0x18]
    rdx = t160;

    // 0x140bb832f: add rax, rdx
    rax = t161;

    // 0x140bb8332: mov r12, r13
    r12 = v7160;

    // 0x140bb833c: pop rbp
    rbp = v2057;

    // 0x14045f9c7: mov rsp, r12
    rsp = v7935;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6651;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7136;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6841;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v7309;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7374;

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
    rdx = v7609;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045f9d7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t162;
    *(uint8_t*)0x7fff001fee4e = t163;
    *(uint8_t*)0x7fff001fee4d = t164;
    *(uint8_t*)0x7fff001fee4c = t165;
    *(uint8_t*)0x7fff001fee4b = t166;
    *(uint8_t*)0x7fff001fee4a = t167;
    *(uint8_t*)0x7fff001fee49 = t168;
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
    *(uint8_t*)0x7fff001fee77 = t169;
    *(uint8_t*)0x7fff001fee76 = t170;
    *(uint8_t*)0x7fff001fee75 = t171;
    *(uint8_t*)0x7fff001fee74 = t172;
    *(uint8_t*)0x7fff001fee73 = t173;
    *(uint8_t*)0x7fff001fee72 = t174;
    *(uint8_t*)0x7fff001fee71 = t175;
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
    *(uint8_t*)0x7fff001fee97 = t176;
    *(uint8_t*)0x7fff001fee96 = t177;
    *(uint8_t*)0x7fff001fee95 = t178;
    *(uint8_t*)0x7fff001fee94 = t179;
    *(uint8_t*)0x7fff001fee93 = t180;
    *(uint8_t*)0x7fff001fee92 = t181;
    *(uint8_t*)0x7fff001fee91 = t182;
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
    *(uint8_t*)0x7fff001feecf = t183;
    *(uint8_t*)0x7fff001feece = t184;
    *(uint8_t*)0x7fff001feecd = t185;
    *(uint8_t*)0x7fff001feecc = t186;
    *(uint8_t*)0x7fff001feecb = t187;
    *(uint8_t*)0x7fff001feeca = t188;
    *(uint8_t*)0x7fff001feec9 = t189;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t190;
    *(uint8_t*)0x7fff001fee26 = t191;
    *(uint8_t*)0x7fff001fee25 = t192;
    *(uint8_t*)0x7fff001fee24 = t193;
    *(uint8_t*)0x7fff001fee23 = t194;
    *(uint8_t*)0x7fff001fee22 = t195;
    *(uint8_t*)0x7fff001fee21 = t196;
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
    *(uint8_t*)0x7fff001fef2f = t197;
    *(uint8_t*)0x7fff001fef2e = t198;
    *(uint8_t*)0x7fff001fef2d = t199;
    *(uint8_t*)0x7fff001fef2c = t200;
    *(uint8_t*)0x7fff001fef2b = t201;
    *(uint8_t*)0x7fff001fef2a = t202;
    *(uint8_t*)0x7fff001fef29 = t203;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t204;
    *(uint8_t*)0x7fff001fef3e = t205;
    *(uint8_t*)0x7fff001fef3d = t206;
    *(uint8_t*)0x7fff001fef3c = t207;
    *(uint8_t*)0x7fff001fef3b = t208;
    *(uint8_t*)0x7fff001fef3a = t209;
    *(uint8_t*)0x7fff001fef39 = t210;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t211;
    *(uint8_t*)0x7fff001fef46 = t212;
    *(uint8_t*)0x7fff001fef45 = t213;
    *(uint8_t*)0x7fff001fef44 = t214;
    *(uint8_t*)0x7fff001fef43 = t215;
    *(uint8_t*)0x7fff001fef42 = t216;
    *(uint8_t*)0x7fff001fef41 = t217;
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
    *(uint8_t*)0x7fff001fef67 = t218;
    *(uint8_t*)0x7fff001fef66 = t219;
    *(uint8_t*)0x7fff001fef65 = t220;
    *(uint8_t*)0x7fff001fef64 = t221;
    *(uint8_t*)0x7fff001fef63 = t222;
    *(uint8_t*)0x7fff001fef62 = t223;
    *(uint8_t*)0x7fff001fef61 = t224;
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
    *(uint8_t*)0x7fff001fef97 = t225;
    *(uint8_t*)0x7fff001fef96 = t226;
    *(uint8_t*)0x7fff001fef95 = t227;
    *(uint8_t*)0x7fff001fef94 = t228;
    *(uint8_t*)0x7fff001fef93 = t229;
    *(uint8_t*)0x7fff001fef92 = t230;
    *(uint8_t*)0x7fff001fef91 = t231;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t232;
    *(uint8_t*)0x7fff001fef9e = t233;
    *(uint8_t*)0x7fff001fef9d = t234;
    *(uint8_t*)0x7fff001fef9c = t235;
    *(uint8_t*)0x7fff001fef9b = t236;
    *(uint8_t*)0x7fff001fef9a = t237;
    *(uint8_t*)0x7fff001fef99 = t238;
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
    *(uint8_t*)0x7fff001fefb7 = t239;
    *(uint8_t*)0x7fff001fefb6 = t240;
    *(uint8_t*)0x7fff001fefb5 = t241;
    *(uint8_t*)0x7fff001fefb4 = t242;
    *(uint8_t*)0x7fff001fefb3 = t243;
    *(uint8_t*)0x7fff001fefb2 = t244;
    *(uint8_t*)0x7fff001fefb1 = t245;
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

    // 0x14043510c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f10d21: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f10d2f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141f10d44: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x82;
    *(uint8_t*)0x7fff001fefe6 = 0xc8;
    *(uint8_t*)0x7fff001fefe5 = 0xa8;
    *(uint8_t*)0x7fff001fefe4 = 0x1b;
    *(uint8_t*)0x7fff001fefe3 = 0xaa;
    *(uint8_t*)0x7fff001fefe2 = 0x61;
    *(uint8_t*)0x7fff001fefe1 = 0x57;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140bb7339: push rbp
    *(uint8_t*)0x7fff001fee37 = t218;
    *(uint8_t*)0x7fff001fee36 = t219;
    *(uint8_t*)0x7fff001fee35 = t220;
    *(uint8_t*)0x7fff001fee34 = t221;
    *(uint8_t*)0x7fff001fee33 = t222;
    *(uint8_t*)0x7fff001fee32 = t223;
    *(uint8_t*)0x7fff001fee31 = t224;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bb734c: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x140bb7365: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa85f8bceea524724;

    // 0x140bb7374: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x56;
    *(uint8_t*)0x7fff001fed16 = 0x6c;
    *(uint8_t*)0x7fff001fed15 = 0x51;
    *(uint8_t*)0x7fff001fed14 = 0x61;
    *(uint8_t*)0x7fff001fed13 = 0x6c;
    *(uint8_t*)0x7fff001fed12 = 0xc9;
    *(uint8_t*)0x7fff001fed11 = 0xe4;
    *(uint64_t*)0x7fff001fed10 = v2839;

    // 0x140bb7385: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x140bb7424: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5678c8c10331172a;

    // 0x140bb7438: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2962;

    // 0x140bb745b: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3007;

    // 0x140bb746e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x635cc4ec38305c0d;

    // 0x140bb749b: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140bb74b2: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa8f7f20159b7ae84;

    // 0x140bb74bd: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x140bb74e1: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3279;

    // 0x140bb74fa: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t246;
    *(uint8_t*)0x7fff001fed4e = t247;
    *(uint8_t*)0x7fff001fed4d = t248;
    *(uint8_t*)0x7fff001fed4c = t249;
    *(uint8_t*)0x7fff001fed4b = t250;
    *(uint8_t*)0x7fff001fed4a = t251;
    *(uint8_t*)0x7fff001fed49 = t252;
    *(uint64_t*)0x7fff001fed48 = v3309;

    // 0x140bb7509: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t253;
    *(uint8_t*)0x7fff001fed46 = t254;
    *(uint8_t*)0x7fff001fed45 = t255;
    *(uint8_t*)0x7fff001fed44 = t256;
    *(uint8_t*)0x7fff001fed43 = t257;
    *(uint8_t*)0x7fff001fed42 = t258;
    *(uint8_t*)0x7fff001fed41 = t259;
    *(uint64_t*)0x7fff001fed40 = v3328;

    // 0x140bb751d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xa9;
    *(uint8_t*)0x7fff001fed2e = 0x29;
    *(uint8_t*)0x7fff001fed2d = 0xaf;
    *(uint8_t*)0x7fff001fed2c = 0x5c;
    *(uint8_t*)0x7fff001fed2b = 0xd4;
    *(uint8_t*)0x7fff001fed2a = 0x75;
    *(uint8_t*)0x7fff001fed29 = 0x36;
    *(uint64_t*)0x7fff001fed28 = v3349;

    // 0x140bb7531: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3369;

    // 0x140bb7543: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t260;
    *(uint8_t*)0x7fff001fed3e = t261;
    *(uint8_t*)0x7fff001fed3d = t262;
    *(uint8_t*)0x7fff001fed3c = t263;
    *(uint8_t*)0x7fff001fed3b = t264;
    *(uint8_t*)0x7fff001fed3a = t265;
    *(uint8_t*)0x7fff001fed39 = t266;
    *(uint64_t*)0x7fff001fed38 = v3390;

    // 0x140bb754e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x5f;
    *(uint8_t*)0x7fff001fed9e = 0xfd;
    *(uint8_t*)0x7fff001fed9d = 0x78;
    *(uint8_t*)0x7fff001fed9c = 0x61;
    *(uint8_t*)0x7fff001fed9b = 0xa6;
    *(uint8_t*)0x7fff001fed9a = 0x8;
    *(uint8_t*)0x7fff001fed99 = 0xfa;
    *(uint64_t*)0x7fff001fed98 = v3409;

    // 0x140bb755a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t267;
    *(uint8_t*)0x7fff001fed5e = t268;
    *(uint8_t*)0x7fff001fed5d = t269;
    *(uint8_t*)0x7fff001fed5c = t270;
    *(uint8_t*)0x7fff001fed5b = t271;
    *(uint8_t*)0x7fff001fed5a = t272;
    *(uint8_t*)0x7fff001fed59 = t273;
    *(uint64_t*)0x7fff001fed58 = v3422;

    // 0x140bb7566: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3435;

    // 0x140bb756f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t274;
    *(uint8_t*)0x7fff001fedf6 = t275;
    *(uint8_t*)0x7fff001fedf5 = t276;
    *(uint8_t*)0x7fff001fedf4 = t277;
    *(uint8_t*)0x7fff001fedf3 = t278;
    *(uint8_t*)0x7fff001fedf2 = t279;
    *(uint8_t*)0x7fff001fedf1 = t280;
    *(uint64_t*)0x7fff001fedf0 = v3448;

    // 0x140bb757b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t281;
    *(uint8_t*)0x7fff001fee16 = t282;
    *(uint8_t*)0x7fff001fee15 = t283;
    *(uint8_t*)0x7fff001fee14 = t284;
    *(uint8_t*)0x7fff001fee13 = t285;
    *(uint8_t*)0x7fff001fee12 = t286;
    *(uint8_t*)0x7fff001fee11 = t287;
    *(uint64_t*)0x7fff001fee10 = v3461;

    // 0x140bb758f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3476;

    // 0x140bb759b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t288;
    *(uint8_t*)0x7fff001fed1e = t289;
    *(uint8_t*)0x7fff001fed1d = t290;
    *(uint8_t*)0x7fff001fed1c = t291;
    *(uint8_t*)0x7fff001fed1b = t292;
    *(uint8_t*)0x7fff001fed1a = t293;
    *(uint8_t*)0x7fff001fed19 = t294;
    *(uint64_t*)0x7fff001fed18 = v3489;

    // 0x140bb75aa: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t295;
    *(uint8_t*)0x7fff001feda6 = t296;
    *(uint8_t*)0x7fff001feda5 = t297;
    *(uint8_t*)0x7fff001feda4 = t298;
    *(uint8_t*)0x7fff001feda3 = t299;
    *(uint8_t*)0x7fff001feda2 = t300;
    *(uint8_t*)0x7fff001feda1 = t301;
    *(uint64_t*)0x7fff001feda0 = v3502;

    // 0x140bb75b9: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t302;
    *(uint8_t*)0x7fff001fed26 = t303;
    *(uint8_t*)0x7fff001fed25 = t304;
    *(uint8_t*)0x7fff001fed24 = t305;
    *(uint8_t*)0x7fff001fed23 = t306;
    *(uint8_t*)0x7fff001fed22 = t307;
    *(uint8_t*)0x7fff001fed21 = t308;
    *(uint64_t*)0x7fff001fed20 = v3515;

    // 0x140bb75c4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3528;

    // 0x140bb75f9: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe88effae25ef0e2d;

    // 0x140bb75fc: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140bb760c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe88effae25ef0e2e;

    // 0x140bb761f: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfb460eaa73921308;

    // 0x140bb7626: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3628;

    // 0x140bb7634: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfb460eaa73921307;

    // 0x140bb763d: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3609;

    // 0x140bb7686: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3271;

    // 0x140bb7691: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3775;

    // 0x140bb76af: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x82;
    *(uint8_t*)0x7fff001fed96 = 0xc8;
    *(uint8_t*)0x7fff001fed95 = 0xa8;
    *(uint8_t*)0x7fff001fed94 = 0x1b;
    *(uint8_t*)0x7fff001fed93 = 0xaa;
    *(uint8_t*)0x7fff001fed92 = 0x61;
    *(uint8_t*)0x7fff001fed91 = 0x57;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x140bb7741: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3991;

    // 0x140bb779a: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x140bb77e9: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t309;
    *(uint8_t*)0x7fff001fee26 = t310;
    *(uint8_t*)0x7fff001fee25 = t311;
    *(uint8_t*)0x7fff001fee24 = t312;
    *(uint8_t*)0x7fff001fee23 = t313;
    *(uint8_t*)0x7fff001fee22 = t314;
    *(uint8_t*)0x7fff001fee21 = t315;
    *(uint64_t*)0x7fff001fee20 = v4204;

    // 0x140bb780b: cmp rdx, r8
    *(bytes<0>*)<sym> = v4092;

    // 0x140bb781b: cmp r11, r8
    *(bytes<0>*)<sym> = v4160;

    // 0x140bb7836: cmp r14, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t316;

    // 0x140bb783a: adc r12d, r13d
    *(bytes<0>*)<sym> = t317;

    // 0x140bb784d: cmp r14, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb7885: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t318;
    *(uint8_t*)0x7fff001fed6e = t319;
    *(uint8_t*)0x7fff001fed6d = t320;
    *(uint8_t*)0x7fff001fed6c = t321;
    *(uint8_t*)0x7fff001fed6b = t322;
    *(uint8_t*)0x7fff001fed6a = t323;
    *(uint8_t*)0x7fff001fed69 = t324;
    *(uint64_t*)0x7fff001fed68 = v4429;

    // 0x140bb79ca: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t325;
    *(uint8_t*)0x7fff001fed76 = t326;
    *(uint8_t*)0x7fff001fed75 = t327;
    *(uint8_t*)0x7fff001fed74 = t328;
    *(uint8_t*)0x7fff001fed73 = t329;
    *(uint8_t*)0x7fff001fed72 = t330;
    *(uint8_t*)0x7fff001fed71 = t331;
    *(uint64_t*)0x7fff001fed70 = v4844;

    // 0x140bb7a21: cmp r8, rax
    *(bytes<0>*)<sym> = t332;

    // 0x140bb7a53: and r9d, ebx
    *(bytes<0>*)<sym> = t333;

    // 0x140bb7a59: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t334;
    *(uint8_t*)0x7fff001fee26 = t335;
    *(uint8_t*)0x7fff001fee25 = t336;
    *(uint8_t*)0x7fff001fee24 = t337;
    *(uint8_t*)0x7fff001fee23 = t338;
    *(uint8_t*)0x7fff001fee22 = t339;
    *(uint8_t*)0x7fff001fee21 = t340;
    *(uint64_t*)0x7fff001fee20 = v5010;

    // 0x140bb7aec: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5185;

    // 0x140bb7b4c: mov qword ptr [rcx + r13], rsi
    *(uint8_t*)0x7fff001ff00f = t341;
    *(uint8_t*)0x7fff001ff00e = t342;
    *(uint8_t*)0x7fff001ff00d = t343;
    *(uint8_t*)0x7fff001ff00c = t344;
    *(uint8_t*)0x7fff001ff00b = t345;
    *(uint8_t*)0x7fff001ff00a = t346;
    *(uint8_t*)0x7fff001ff009 = t347;
    *(uint64_t*)0x7fff001ff008 = v4596;

    // 0x140bb7b69: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4e3c0703b5ed946f;

    // 0x140bb7b7c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5330;

    // 0x140bb7baf: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xd9;
    *(uint8_t*)0x7fff001fed7e = 0x49;
    *(uint8_t*)0x7fff001fed7d = 0x69;
    *(uint8_t*)0x7fff001fed7c = 0x1f;
    *(uint8_t*)0x7fff001fed7b = 0x62;
    *(uint8_t*)0x7fff001fed7a = 0xbf;
    *(uint8_t*)0x7fff001fed79 = 0xc3;
    *(uint64_t*)0x7fff001fed78 = v5401;

    // 0x140bb7c9a: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x5d;
    *(uint8_t*)0x7fff001fed8e = 0xab;
    *(uint8_t*)0x7fff001fed8d = 0x8f;
    *(uint8_t*)0x7fff001fed8c = 0xd6;
    *(uint8_t*)0x7fff001fed8b = 0x64;
    *(uint8_t*)0x7fff001fed8a = 0x5;
    *(uint8_t*)0x7fff001fed89 = 0x64;
    *(uint64_t*)0x7fff001fed88 = v5471;

    // 0x140bb7cf0: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5762;

    // 0x140bb7d03: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140bb7d32: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5841;

    // 0x140bb7d40: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x59;
    *(uint8_t*)0x7fff001fed86 = 0xf7;
    *(uint8_t*)0x7fff001fed85 = 0x13;
    *(uint8_t*)0x7fff001fed84 = 0x5b;
    *(uint8_t*)0x7fff001fed83 = 0xd8;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0xcd;
    *(uint64_t*)0x7fff001fed80 = v5872;

    // 0x140bb7dd2: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5228;

    // 0x140bb7e6d: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6225;

    // 0x140bb7ef8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t348;
    *(uint8_t*)0x7fff001fee1e = t349;
    *(uint8_t*)0x7fff001fee1d = t350;
    *(uint8_t*)0x7fff001fee1c = t351;
    *(uint8_t*)0x7fff001fee1b = t352;
    *(uint8_t*)0x7fff001fee1a = t353;
    *(uint8_t*)0x7fff001fee19 = t354;
    *(uint64_t*)0x7fff001fee18 = v6411;

    // 0x140bb7f87: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6609;

    // 0x140bb7fa8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t355;
    *(uint8_t*)0x7fff001fedde = t356;
    *(uint8_t*)0x7fff001feddd = t357;
    *(uint8_t*)0x7fff001feddc = t358;
    *(uint8_t*)0x7fff001feddb = t338;
    *(uint8_t*)0x7fff001fedda = t339;
    *(uint8_t*)0x7fff001fedd9 = t340;
    *(uint64_t*)0x7fff001fedd8 = v6680;

    // 0x140bb7fdb: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6314;

    // 0x140bb7fe6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t359;
    *(uint8_t*)0x7fff001fedce = t360;
    *(uint8_t*)0x7fff001fedcd = t361;
    *(uint8_t*)0x7fff001fedcc = t362;
    *(uint8_t*)0x7fff001fedcb = t363;
    *(uint8_t*)0x7fff001fedca = t364;
    *(uint8_t*)0x7fff001fedc9 = t365;
    *(uint64_t*)0x7fff001fedc8 = v6758;

    // 0x140bb8009: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6810;

    // 0x140bb8033: or eax, r15d
    *(bytes<0>*)<sym> = t366;

    // 0x140bb8036: lea ebx, [r9 + r15]
    *(bytes<0>*)<sym> = t366;

    // 0x140bb8049: and esi, edx
    *(bytes<0>*)<sym> = t367;

    // 0x140bb8061: lea edi, [rax + rcx]
    *(bytes<0>*)<sym> = t368;

    // 0x140bb8064: or eax, ecx
    *(bytes<0>*)<sym> = t368;

    // 0x140bb8069: cmp r12d, esi
    *(bytes<0>*)<sym> = t369;

    // 0x140bb8073: cmp ebx, esi
    *(bytes<0>*)<sym> = t369;

    // 0x140bb8079: add edi, r14d
    *(bytes<0>*)<sym> = t370;

    // 0x140bb807e: and esi, edx
    *(bytes<0>*)<sym> = t371;

    // 0x140bb8080: sub edi, eax
    *(bytes<0>*)<sym> = t372;

    // 0x140bb8082: sub edi, r12d
    *(bytes<0>*)<sym> = t373;

    // 0x140bb8085: and edx, edi
    *(bytes<0>*)<sym> = t374;

    // 0x140bb809c: cmp r9d, esi
    *(bytes<0>*)<sym> = t375;

    // 0x140bb80a3: add ecx, r14d
    *(bytes<0>*)<sym> = t376;

    // 0x140bb80a6: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t377;

    // 0x140bb80b5: cmp edx, esi
    *(bytes<0>*)<sym> = t378;

    // 0x140bb80c2: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t379;
    *(uint8_t*)0x7fff001fee46 = t380;
    *(uint8_t*)0x7fff001fee45 = t381;
    *(uint8_t*)0x7fff001fee44 = t382;
    *(uint8_t*)0x7fff001fee43 = t383;
    *(uint8_t*)0x7fff001fee42 = t384;
    *(uint8_t*)0x7fff001fee41 = t385;
    *(uint64_t*)0x7fff001fee40 = v7112;

    // 0x140bb80c5: mov qword ptr [rcx + 8], r13
    *(uint8_t*)0x7fff001fee4f = t386;
    *(uint8_t*)0x7fff001fee4e = t387;
    *(uint8_t*)0x7fff001fee4d = t388;
    *(uint8_t*)0x7fff001fee4c = t389;
    *(uint8_t*)0x7fff001fee4b = t390;
    *(uint8_t*)0x7fff001fee4a = t391;
    *(uint8_t*)0x7fff001fee49 = t392;
    *(uint64_t*)0x7fff001fee48 = v6651;

    // 0x140bb80cd: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t393;
    *(uint8_t*)0x7fff001fee76 = t394;
    *(uint8_t*)0x7fff001fee75 = t395;
    *(uint8_t*)0x7fff001fee74 = t396;
    *(uint8_t*)0x7fff001fee73 = t397;
    *(uint8_t*)0x7fff001fee72 = t398;
    *(uint8_t*)0x7fff001fee71 = t399;
    *(uint64_t*)0x7fff001fee70 = v7136;

    // 0x140bb80d1: mov qword ptr [rcx + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6841;

    // 0x140bb80db: add eax, r12d
    *(bytes<0>*)<sym> = t400;

    // 0x140bb80de: neg eax
    *(bytes<0>*)<sym> = t401;

    // 0x140bb80e0: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t402;

    // 0x140bb8107: movzx eax, r11b
    *(bytes<0>*)<sym> = t403;
    *(bytes<0>*)<sym> = t404;

    // 0x140bb8141: mov qword ptr [r13 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t405;
    *(uint8_t*)0x7fff001fef2e = t406;
    *(uint8_t*)0x7fff001fef2d = t407;
    *(uint8_t*)0x7fff001fef2c = t408;
    *(uint8_t*)0x7fff001fef2b = t409;
    *(uint8_t*)0x7fff001fef2a = t410;
    *(uint8_t*)0x7fff001fef29 = t411;
    *(uint64_t*)0x7fff001fef28 = v7309;

    // 0x140bb8173: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t412;
    *(uint8_t*)0x7fff001fef36 = t413;
    *(uint8_t*)0x7fff001fef35 = t414;
    *(uint8_t*)0x7fff001fef34 = t415;
    *(uint8_t*)0x7fff001fef33 = t416;
    *(uint8_t*)0x7fff001fef32 = t417;
    *(uint8_t*)0x7fff001fef31 = t418;
    *(uint64_t*)0x7fff001fef30 = v7374;

    // 0x140bb8210: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t419;
    *(uint8_t*)0x7fff001fefb6 = t420;
    *(uint8_t*)0x7fff001fefb5 = t421;
    *(uint8_t*)0x7fff001fefb4 = t422;
    *(uint8_t*)0x7fff001fefb3 = t423;
    *(uint8_t*)0x7fff001fefb2 = t424;
    *(uint8_t*)0x7fff001fefb1 = t425;
    *(uint64_t*)0x7fff001fefb0 = v7609;

    // 0x140bb8287: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t426;
    *(uint8_t*)0x7fff001fefde = t427;
    *(uint8_t*)0x7fff001fefdd = t428;
    *(uint8_t*)0x7fff001fefdc = t429;
    *(uint8_t*)0x7fff001fefdb = t430;
    *(uint8_t*)0x7fff001fefda = t431;
    *(uint8_t*)0x7fff001fefd9 = t432;
    *(uint64_t*)0x7fff001fefd8 = v7726;

    // 0x14045f9ca: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xf9;
    *(uint64_t*)0x7fff001fee38 = 0x14045f9cf;

    // 0x14045f9d7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xf9;
    *(uint64_t*)0x7fff001feff8 = 0x14045f9db;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;
```
