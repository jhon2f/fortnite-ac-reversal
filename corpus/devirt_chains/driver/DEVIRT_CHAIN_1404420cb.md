# Devirtualized pseudocode — chain driver_1404420cb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404420cb` |
| seed | `0x4ae3a515c739d589` |
| insns_emulated | `4000` |
| expected_insns | `1014` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd254cc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1891 |
| raw mem_writes | 6044 |
| stmts after lifting | 4245 |
| constant-only writes before fold | 2594 |
| constant-only writes after fold  | 2594 |
| byte-stores coalesced | 221 |
| stmts killed by DCE | 1938 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.65 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd254ce
```

## CSE common sub-expressions

```
    t1 = (v3307 + v3299)
    t2 = (v3299 + v2057)
    t3 = (v3388 + v3369)
    t4 = (v4014 & v4010)
    t5 = (v4052 >> 0x1a)
    t6 = (v4054 & v4010)
    t7 = (v4012 >> 0x34)
    t8 = (v4202 & v4200)
    t9 = (v4186 & v4200)
   t10 = (v4229 >> 0x27)
   t11 = (v4231 >> 0x26)
   t12 = zext<?>(v4380)
   t13 = (v4188 & v4397)
   t14 = (v4414 << 0x27)
   t15 = (v4422 | v4399)
   t16 = (v4457 - v4429)
   t17 = (v4449 + v4459)
   t18 = (v4496 + v4459)
   t19 = (v4503 - v4490)
   t20 = (v4519 + v4511)
   t21 = (v4531 + v4459)
   t22 = (v4538 - v4490)
   t23 = (v4490 + v4467)
   t24 = (v4582 + v4574)
   t25 = (v4608 ^ v4604)
   t26 = (v4610 * v4604)
   t27 = (v4621 >> 0x3c)
   t28 = (v4630 >> 0x20)
   t29 = (v4632 >> (zext<64>(extract<7:0>(v4623)) & 0x3f))
   t30 = (v4648 ^ v4646)
   t31 = (v4652 * v4646)
   t32 = (v4663 >> 0x3c)
   t33 = (v4672 >> 0x20)
   t34 = (v4674 >> (zext<64>(extract<7:0>(v4665)) & 0x3f))
   t35 = (v4639 ^ v4617)
   t36 = (v4688 * v4604)
   t37 = (v4681 ^ v4659)
   t38 = (v4699 * v4646)
   t39 = (v4712 ^ v4710)
   t40 = (v4714 * v4710)
   t41 = (v4725 >> 0x3c)
   t42 = (v4734 >> 0x20)
   t43 = (v4736 >> (zext<64>(extract<7:0>(v4727)) & 0x3f))
   t44 = (v4743 ^ v4721)
   t45 = (v4750 * v4710)
   t46 = (v4757 ^ v4706)
   t47 = (v4770 ^ v4768)
   t48 = (v4772 * v4768)
   t49 = (v4783 >> 0x3c)
   t50 = (v4792 >> 0x20)
   t51 = (v4794 >> (zext<64>(extract<7:0>(v4785)) & 0x3f))
   t52 = (v4808 ^ v4761)
   t53 = (v4801 ^ v4779)
   t54 = (v4817 * v4768)
   t55 = (v4824 ^ v4706)
   t56 = (v4835 ^ v4828)
   t57 = (v4695 ^ v4706)
   t58 = (v4862 + v4844)
   t59 = (v4837 | v4810)
   t60 = concat(0x0, ((v4884 == 1) ? 0x1 : 0x0))
   t61 = (v4890 ^ v4888)
   t62 = (v4892 * v4888)
   t63 = (v4903 >> 0x3c)
   t64 = (v4912 >> 0x20)
   t65 = (v4914 >> (zext<64>(extract<7:0>(v4905)) & 0x3f))
   t66 = (v4921 ^ v4899)
   t67 = (v4928 * v4888)
   t68 = (v4935 ^ v4706)
   t69 = concat(0x0, ((v4961 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v5009)
   t71 = (v4864 * v5017)
   t72 = (v5203 - v5179)
   t73 = (v5213 + v5179)
   t74 = (v5427 - v5419)
   t75 = (v5437 + v5429)
   t76 = (v5752 - v5451)
   t77 = (v5890 - v5451)
   t78 = (v5948 + v5900)
   t79 = (v6215 - v6207)
   t80 = (v6332 - v5451)
   t81 = (v6371 + v6363)
   t82 = (v6207 + v3409)
   t83 = (v6397 + v6389)
   t84 = (v6432 - v6430)
   t85 = (v6444 * v6434)
   t86 = (v6430 + v6446)
   t87 = -(v6450)
   t88 = (v6446 + v6464)
   t89 = (v6434 - v6468)
   t90 = (v6484 - v6468)
   t91 = (v6468 + v6430)
   t92 = -(v6517)
   t93 = (v6464 + v6450)
   t94 = (v6666 | v6442)
   t95 = (v6709 * v6700)
   t96 = (v6715 - v6711)
   t97 = (v6711 + v3279)
   t98 = (v6733 + v6725)
   t99 = concat(extract<63:8>(v6725), 0x1)
  t100 = concat(extract<63:8>(v6758), 0x1)
  t101 = (v6700 * v3390)
  t102 = zext<?>(v6859)
  t103 = zext<?>(v6867)
  t104 = zext<?>(v6891)
  t105 = (v6906 >> 0x1c)
  t106 = zext<?>(v6933)
  t107 = zext<?>(v6936)
  t108 = concat(0x0, (((~(v6953) & ~(v6957)) == 1) ? 0x1 : 0x0))
  t109 = concat(0x0, (((~(v6970) & ~(v6974)) == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v6978)
  t111 = zext<?>(v6989)
  t112 = zext<?>(v6997)
  t113 = zext<?>(v7006)
  t114 = zext<?>(v7015)
  t115 = (v7007 << 0x1c)
  t116 = (v6857 >> 0x38)
  t117 = concat(0x0, extract<7:0>(v7044))
  t118 = concat(0x0, (((~(v7062) & ~(v7066)) == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v7070)
  t120 = concat(extract<63:8>(v7071), ((v7084 == 1) ? 0x1 : 0x0))
  t121 = concat(0x0, ((((~(v6953) & ~(v6957)) == 1) ? 0x1 : 0x0) & ((v7084 == 1) ? 0x1 : 0x0)))
  t122 = concat(0x0, (((((~(v6953) & ~(v6957)) == 1) ? 0x1 : 0x0) & ((v7084 == 1) ? 0x1 : 0x0)) | (((~(v7062) & ~(v7066)) == 1) ? 0x1 : 0x0)))
  t123 = concat(0x7fff001fee, (((~(v7104) & ~(v7108)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v7164)
  t125 = zext<?>(v7173)
  t126 = concat(extract<63:8>(v7174), ((v7187 == 1) ? 0x1 : 0x0))
  t127 = concat(0x0, (extract<7:0>(v7044) + (((((~(v6953) & ~(v6957)) == 1) ? 0x1 : 0x0) & ((v7084 == 1) ? 0x1 : 0x0)) | (((~(v7062) & ~(v7066)) == 1) ? 0x1 : 0x0))))
  t128 = concat(0x0, ((((~(v6970) & ~(v6974)) == 1) ? 0x1 : 0x0) & ((v7187 == 1) ? 0x1 : 0x0)))
  t129 = concat(0x0, (((((~(v6970) & ~(v6974)) == 1) ? 0x1 : 0x0) & ((v7187 == 1) ? 0x1 : 0x0)) | (((~(v7104) & ~(v7108)) == 1) ? 0x1 : 0x0)))
  t130 = concat(0x0, ((((((~(v6970) & ~(v6974)) == 1) ? 0x1 : 0x0) & ((v7187 == 1) ? 0x1 : 0x0)) | (((~(v7104) & ~(v7108)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7044)))
  t131 = concat(0x0, ((extract<7:0>(v7044) + (((((~(v6953) & ~(v6957)) == 1) ? 0x1 : 0x0) & ((v7084 == 1) ? 0x1 : 0x0)) | (((~(v7062) & ~(v7066)) == 1) ? 0x1 : 0x0))) - ((((((~(v6970) & ~(v6974)) == 1) ? 0x1 : 0x0) & ((v7187 == 1) ? 0x1 : 0x0)) | (((~(v7104) & ~(v7108)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7044))))
  t132 = (v7237 & v7030)
  t133 = zext<?>(v7247)
  t134 = (v7248 << 0x38)
  t135 = (v7239 + v7257)
  t136 = (v7259 - v6849)
  t137 = (v7267 + v7250)
  t138 = (v6849 + v7293)
  t139 = -(v7330)
  t140 = (v7332 * v6680)
  t141 = (v7344 - v7330)
  t142 = (v7330 + v7340)
  t143 = (v7346 - v7340)
  t144 = (v7393 - v7291)
  t145 = (v7397 + v7405)
  t146 = (v7407 * v7409)
  t147 = (v7395 + v7411)
  t148 = (v7423 - v7415)
  t149 = (v7425 + v7405)
  t150 = (v7397 - v7411)
  t151 = (v7441 - v7437)
  t152 = (v7449 + v7405)
  t153 = (v7425 + v7465)
  t154 = (v7465 + v7449)
  t155 = (v7489 - v7437)
  t156 = (v7497 - v7411)
  t157 = (v7411 + v7293)
  t158 = (v7473 - v7437)
  t159 = (v7513 + v7437)
  t160 = (v7630 - v7628)
  t161 = (v7640 + v7632)
  t162 = (v7662 - v7654)
  t163 = (v7672 + v7664)
  t164 = (v7694 - v7686)
  t165 = (v7686 + v3409)
  t166 = (v7716 + v7708)
  t167 = (v7747 * v7409)
  t168 = (v7761 + v7757)
  t169 = (v7757 - v7771)
  t170 = (v7783 + v7775)
  t171 = (v7805 + v7797)
  t172 = (v7755 * v7819)
  t173 = (v7819 + v7825)
  t174 = (v7855 + v7853)
  t175 = (v7821 + v2805)
  t176 = (v7869 + v7771)
  t177 = (v7909 + v6411)
  t178 = (v7925 + v7917)
  t179 = (v8019 * v8101)
  t180 = (v8107 >> 0x20)
  t181 = (v8116 >> 0x3c)
  t182 = (v8125 >> (zext<64>(extract<7:0>(v8118)) & 0x3f))
  t183 = concat(extract<63:8>(v8508), 0x1)
  t184 = (v9108 + v9089)
  t185 = (v9161 - v9159)
  t186 = (v9163 - v9131)
  t187 = (v9184 - v9182)
  t188 = (v9200 + v9192)
  t189 = zext<?>(v9210)
  t190 = concat(extract<63:8>(v9211), 0x1)
  t191 = (v9182 + v9159)
  t192 = (v9226 + v9131)
  t193 = (v9234 + v9222)
  t194 = (v12271 * v12273)
  t195 = (v12275 + v12307)
  t196 = (v12333 * v12273)
  t197 = (v12335 + v12307)
  t198 = (v12307 + v12273)
  t199 = (v12375 - v12409)
  t200 = (v12383 - v12409)
  t201 = (v12393 - v12409)
  t202 = (v12587 - v12585)
  t203 = (v12706 * v12708)
  t204 = (v12716 * v12714)
  t205 = (v12632 & v12722)
  t206 = (v12621 >> 0x28)
  t207 = zext<?>(v12756)
  t208 = zext<?>(v12772)
  t209 = zext<?>(v12796)
  t210 = (v12797 << 0x28)
  t211 = (v12819 * v12812)
  t212 = (v12812 + v12718)
  t213 = (v12821 + v12718)
  t214 = (v12827 - v12835)
  t215 = (v12861 * v12708)
  t216 = (v12867 * v12708)
  t217 = (v12710 + v12853)
  t218 = (v12863 - v12853)
  t219 = (v12874 - v12853)
  t220 = concat(extract<63:8>(v13054), 0x1)
  t221 = (v13683 * v13681)
  t222 = (v13689 >> 0x20)
  t223 = (v13698 >> 0x3c)
  t224 = (v13691 >> (zext<64>(extract<7:0>(v13700)) & 0x3f))
  t225 = (v13707 ^ v13685)
  t226 = (v13716 * v13681)
  t227 = (v13723 ^ v13677)
  t228 = (v13748 * v13727)
  t229 = -(v13750)
  t230 = (v13766 * v13727)
  t231 = (v13772 ^ v13677)
  t232 = (v13774 ^ v13768)
  t233 = (v13788 * v13727)
  t234 = (v13794 - v13790)
  t235 = extract<63:56>(v2048)
  t236 = extract<55:48>(v2048)
  t237 = extract<47:40>(v2048)
  t238 = extract<39:32>(v2048)
  t239 = extract<31:24>(v2048)
  t240 = extract<23:16>(v2048)
  t241 = extract<15:8>(v2048)
  t242 = extract<63:56>(v2050)
  t243 = extract<55:48>(v2050)
  t244 = extract<47:40>(v2050)
  t245 = extract<39:32>(v2050)
  t246 = extract<31:24>(v2050)
  t247 = extract<23:16>(v2050)
  t248 = extract<15:8>(v2050)
  t249 = extract<63:56>(v2054)
  t250 = extract<55:48>(v2054)
  t251 = extract<47:40>(v2054)
  t252 = extract<39:32>(v2054)
  t253 = extract<31:24>(v2054)
  t254 = extract<23:16>(v2054)
  t255 = extract<15:8>(v2054)
  t256 = extract<63:56>(v2058)
  t257 = extract<55:48>(v2058)
  t258 = extract<47:40>(v2058)
  t259 = extract<39:32>(v2058)
  t260 = extract<31:24>(v2058)
  t261 = extract<23:16>(v2058)
  t262 = extract<15:8>(v2058)
  t263 = extract<63:56>(v2056)
  t264 = extract<55:48>(v2056)
  t265 = extract<47:40>(v2056)
  t266 = extract<39:32>(v2056)
  t267 = extract<31:24>(v2056)
  t268 = extract<23:16>(v2056)
  t269 = extract<15:8>(v2056)
  t270 = extract<63:56>(v2051)
  t271 = extract<55:48>(v2051)
  t272 = extract<47:40>(v2051)
  t273 = extract<39:32>(v2051)
  t274 = extract<31:24>(v2051)
  t275 = extract<23:16>(v2051)
  t276 = extract<15:8>(v2051)
  t277 = extract<63:56>(v2053)
  t278 = extract<55:48>(v2053)
  t279 = extract<47:40>(v2053)
  t280 = extract<39:32>(v2053)
  t281 = extract<31:24>(v2053)
  t282 = extract<23:16>(v2053)
  t283 = extract<15:8>(v2053)
  t284 = extract<63:56>(v2055)
  t285 = extract<55:48>(v2055)
  t286 = extract<47:40>(v2055)
  t287 = extract<39:32>(v2055)
  t288 = extract<31:24>(v2055)
  t289 = extract<23:16>(v2055)
  t290 = extract<15:8>(v2055)
  t291 = extract<63:56>(v2057)
  t292 = extract<55:48>(v2057)
  t293 = extract<47:40>(v2057)
  t294 = extract<39:32>(v2057)
  t295 = extract<31:24>(v2057)
  t296 = extract<23:16>(v2057)
  t297 = extract<15:8>(v2057)
  t298 = extract<63:56>(v2403)
  t299 = extract<55:48>(v2403)
  t300 = extract<47:40>(v2403)
  t301 = extract<39:32>(v2403)
  t302 = extract<31:24>(v2403)
  t303 = extract<23:16>(v2403)
  t304 = extract<15:8>(v2403)
  t305 = extract<63:56>(v2059)
  t306 = extract<55:48>(v2059)
  t307 = extract<47:40>(v2059)
  t308 = extract<39:32>(v2059)
  t309 = extract<31:24>(v2059)
  t310 = extract<23:16>(v2059)
  t311 = extract<15:8>(v2059)
  t312 = extract<63:56>(v2049)
  t313 = extract<55:48>(v2049)
  t314 = extract<47:40>(v2049)
  t315 = extract<39:32>(v2049)
  t316 = extract<31:24>(v2049)
  t317 = extract<23:16>(v2049)
  t318 = extract<15:8>(v2049)
  t319 = extract<63:56>(v3309)
  t320 = extract<55:48>(v3309)
  t321 = extract<47:40>(v3309)
  t322 = extract<39:32>(v3309)
  t323 = extract<31:24>(v3309)
  t324 = extract<23:16>(v3309)
  t325 = extract<15:8>(v3309)
  t326 = extract<63:56>(v3328)
  t327 = extract<55:48>(v3328)
  t328 = extract<47:40>(v3328)
  t329 = extract<39:32>(v3328)
  t330 = extract<31:24>(v3328)
  t331 = extract<23:16>(v3328)
  t332 = extract<15:8>(v3328)
  t333 = extract<63:56>(v3390)
  t334 = extract<55:48>(v3390)
  t335 = extract<47:40>(v3390)
  t336 = extract<39:32>(v3390)
  t337 = extract<31:24>(v3390)
  t338 = extract<23:16>(v3390)
  t339 = extract<15:8>(v3390)
  t340 = extract<63:56>(v3422)
  t341 = extract<55:48>(v3422)
  t342 = extract<47:40>(v3422)
  t343 = extract<39:32>(v3422)
  t344 = extract<31:24>(v3422)
  t345 = extract<23:16>(v3422)
  t346 = extract<15:8>(v3422)
  t347 = extract<63:56>(v3448)
  t348 = extract<55:48>(v3448)
  t349 = extract<47:40>(v3448)
  t350 = extract<39:32>(v3448)
  t351 = extract<31:24>(v3448)
  t352 = extract<23:16>(v3448)
  t353 = extract<15:8>(v3448)
  t354 = extract<63:56>(v3461)
  t355 = extract<55:48>(v3461)
  t356 = extract<47:40>(v3461)
  t357 = extract<39:32>(v3461)
  t358 = extract<31:24>(v3461)
  t359 = extract<23:16>(v3461)
  t360 = extract<15:8>(v3461)
  t361 = extract<63:56>(v3489)
  t362 = extract<55:48>(v3489)
  t363 = extract<47:40>(v3489)
  t364 = extract<39:32>(v3489)
  t365 = extract<31:24>(v3489)
  t366 = extract<23:16>(v3489)
  t367 = extract<15:8>(v3489)
  t368 = extract<63:56>(v3502)
  t369 = extract<55:48>(v3502)
  t370 = extract<47:40>(v3502)
  t371 = extract<39:32>(v3502)
  t372 = extract<31:24>(v3502)
  t373 = extract<23:16>(v3502)
  t374 = extract<15:8>(v3502)
  t375 = extract<63:56>(v3515)
  t376 = extract<55:48>(v3515)
  t377 = extract<47:40>(v3515)
  t378 = extract<39:32>(v3515)
  t379 = extract<31:24>(v3515)
  t380 = extract<23:16>(v3515)
  t381 = extract<15:8>(v3515)
  t382 = extract<63:56>(v4204)
  t383 = extract<55:48>(v4204)
  t384 = extract<47:40>(v4204)
  t385 = extract<39:32>(v4204)
  t386 = extract<31:24>(v4204)
  t387 = extract<23:16>(v4204)
  t388 = extract<15:8>(v4204)
  t389 = (v4222 - v4204)
  t390 = (extract<31:0>(v4233) + zext<?>(v4374))
  t391 = extract<63:56>(v4429)
  t392 = extract<55:48>(v4429)
  t393 = extract<47:40>(v4429)
  t394 = extract<39:32>(v4429)
  t395 = extract<31:24>(v4429)
  t396 = extract<23:16>(v4429)
  t397 = extract<15:8>(v4429)
  t398 = extract<63:56>(v4844)
  t399 = extract<55:48>(v4844)
  t400 = extract<47:40>(v4844)
  t401 = extract<39:32>(v4844)
  t402 = extract<31:24>(v4844)
  t403 = extract<23:16>(v4844)
  t404 = extract<15:8>(v4844)
  t405 = (v4939 - v4946)
  t406 = (extract<31:0>(v4965) & extract<31:0>(v4886))
  t407 = extract<63:56>(v5010)
  t408 = extract<55:48>(v5010)
  t409 = extract<47:40>(v5010)
  t410 = extract<39:32>(v5010)
  t411 = extract<31:24>(v5009)
  t412 = extract<23:16>(v5009)
  t413 = extract<15:8>(v5009)
  t414 = extract<63:56>(v4596)
  t415 = extract<55:48>(v4596)
  t416 = extract<47:40>(v4596)
  t417 = extract<39:32>(v4596)
  t418 = extract<31:24>(v4596)
  t419 = extract<23:16>(v4596)
  t420 = extract<15:8>(v4596)
  t421 = extract<63:56>(v6411)
  t422 = extract<55:48>(v6411)
  t423 = extract<47:40>(v6411)
  t424 = extract<39:32>(v6411)
  t425 = extract<31:24>(v6411)
  t426 = extract<23:16>(v6411)
  t427 = extract<15:8>(v6411)
  t428 = extract<63:56>(v6680)
  t429 = extract<55:48>(v6680)
  t430 = extract<47:40>(v6680)
  t431 = extract<39:32>(v6680)
  t432 = extract<31:24>(v6680)
  t433 = extract<23:16>(v6680)
  t434 = extract<15:8>(v6680)
  t435 = extract<63:56>(v6758)
  t436 = extract<55:48>(v6758)
  t437 = extract<47:40>(v6758)
  t438 = extract<39:32>(v6758)
  t439 = extract<31:24>(v6758)
  t440 = extract<23:16>(v6758)
  t441 = extract<15:8>(v6758)
  t442 = extract<31:0>(v6857)
  t443 = (v6867 & 0xfffffff)
  t444 = extract<31:0>(v6908)
  t445 = -(v6891)
  t446 = (v6933 + extract<31:0>(v6959))
  t447 = (v6978 & 0xfffffff)
  t448 = (v6978 - v6936)
  t449 = (v6997 - extract<31:0>(v6976))
  t450 = (0xfffffff & v7006)
  t451 = -(v6989)
  t452 = (extract<31:0>(v6908) + extract<31:0>(v6959))
  t453 = (v7070 & 0xfffffff)
  t454 = (v7015 - v6989)
  t455 = extract<63:56>(v7112)
  t456 = extract<55:48>(v7112)
  t457 = extract<47:40>(v7112)
  t458 = extract<39:32>(v7112)
  t459 = extract<31:24>(v7112)
  t460 = extract<23:16>(v7112)
  t461 = extract<15:8>(v7112)
  t462 = extract<63:56>(v6651)
  t463 = extract<55:48>(v6651)
  t464 = extract<47:40>(v6651)
  t465 = extract<39:32>(v6651)
  t466 = extract<31:24>(v6651)
  t467 = extract<23:16>(v6651)
  t468 = extract<15:8>(v6651)
  t469 = extract<63:56>(v7136)
  t470 = extract<55:48>(v7136)
  t471 = extract<47:40>(v7136)
  t472 = extract<39:32>(v7136)
  t473 = extract<31:24>(v7136)
  t474 = extract<23:16>(v7136)
  t475 = extract<15:8>(v7136)
  t476 = (v6936 + extract<31:0>(v6976))
  t477 = -(v7164)
  t478 = (v7173 & 0xfffffff)
  t479 = ((extract<7:0>(v7044) + (((((~(v6953) & ~(v6957)) == 1) ? 0x1 : 0x0) & ((v7084 == 1) ? 0x1 : 0x0)) | (((~(v7062) & ~(v7066)) == 1) ? 0x1 : 0x0))) - ((((((~(v6970) & ~(v6974)) == 1) ? 0x1 : 0x0) & ((v7187 == 1) ? 0x1 : 0x0)) | (((~(v7104) & ~(v7108)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7044)))
  t480 = zext<?>(v7246)
  t481 = extract<63:56>(v7309)
  t482 = extract<55:48>(v7309)
  t483 = extract<47:40>(v7309)
  t484 = extract<39:32>(v7309)
  t485 = extract<31:24>(v7309)
  t486 = extract<23:16>(v7309)
  t487 = extract<15:8>(v7309)
  t488 = extract<63:56>(v7374)
  t489 = extract<55:48>(v7374)
  t490 = extract<47:40>(v7374)
  t491 = extract<39:32>(v7374)
  t492 = extract<31:24>(v7374)
  t493 = extract<23:16>(v7374)
  t494 = extract<15:8>(v7374)
  t495 = extract<63:56>(v7609)
  t496 = extract<55:48>(v7609)
  t497 = extract<47:40>(v7609)
  t498 = extract<39:32>(v7609)
  t499 = extract<31:24>(v7609)
  t500 = extract<23:16>(v7609)
  t501 = extract<15:8>(v7609)
  t502 = extract<63:56>(v7726)
  t503 = extract<55:48>(v7726)
  t504 = extract<47:40>(v7726)
  t505 = extract<39:32>(v7726)
  t506 = extract<31:24>(v7726)
  t507 = extract<23:16>(v7726)
  t508 = extract<15:8>(v7726)
  t509 = extract<63:56>(v7975)
  t510 = extract<55:48>(v7975)
  t511 = extract<47:40>(v7975)
  t512 = extract<39:32>(v7975)
  t513 = extract<31:24>(v7975)
  t514 = extract<23:16>(v7975)
  t515 = extract<15:8>(v7975)
  t516 = extract<63:56>(v7983)
  t517 = extract<55:48>(v7983)
  t518 = extract<47:40>(v7983)
  t519 = extract<39:32>(v7983)
  t520 = extract<31:24>(v7983)
  t521 = extract<23:16>(v7983)
  t522 = extract<15:8>(v7983)
  t523 = extract<63:56>(v8015)
  t524 = extract<55:48>(v8015)
  t525 = extract<47:40>(v8015)
  t526 = extract<39:32>(v8015)
  t527 = extract<31:24>(v8015)
  t528 = extract<23:16>(v8015)
  t529 = extract<15:8>(v8015)
  t530 = extract<63:56>(v8013)
  t531 = extract<55:48>(v8013)
  t532 = extract<47:40>(v8013)
  t533 = extract<39:32>(v8013)
  t534 = extract<31:24>(v8013)
  t535 = extract<23:16>(v8013)
  t536 = extract<15:8>(v8013)
  t537 = extract<63:56>(v8118)
  t538 = extract<55:48>(v8118)
  t539 = extract<47:40>(v8118)
  t540 = extract<39:32>(v8118)
  t541 = extract<31:24>(v8118)
  t542 = extract<23:16>(v8118)
  t543 = extract<15:8>(v8118)
  t544 = extract<63:56>(v7969)
  t545 = extract<55:48>(v7969)
  t546 = extract<47:40>(v7969)
  t547 = extract<39:32>(v7969)
  t548 = extract<31:24>(v7969)
  t549 = extract<23:16>(v7969)
  t550 = extract<15:8>(v7969)
  t551 = extract<63:56>(v8160)
  t552 = extract<55:48>(v8160)
  t553 = extract<47:40>(v8160)
  t554 = extract<39:32>(v8160)
  t555 = extract<31:24>(v8160)
  t556 = extract<23:16>(v8160)
  t557 = extract<15:8>(v8160)
  t558 = extract<63:56>(v8157)
  t559 = extract<55:48>(v8157)
  t560 = extract<47:40>(v8157)
  t561 = extract<39:32>(v8157)
  t562 = extract<31:24>(v8157)
  t563 = extract<23:16>(v8157)
  t564 = extract<15:8>(v8157)
  t565 = extract<63:56>(v8151)
  t566 = extract<55:48>(v8151)
  t567 = extract<47:40>(v8151)
  t568 = extract<39:32>(v8151)
  t569 = extract<31:24>(v8151)
  t570 = extract<23:16>(v8151)
  t571 = extract<15:8>(v8151)
  t572 = extract<63:56>(v7993)
  t573 = extract<55:48>(v7993)
  t574 = extract<47:40>(v7993)
  t575 = extract<39:32>(v7993)
  t576 = extract<31:24>(v7993)
  t577 = extract<23:16>(v7993)
  t578 = extract<15:8>(v7993)
  t579 = extract<63:56>(v7997)
  t580 = extract<55:48>(v7997)
  t581 = extract<47:40>(v7997)
  t582 = extract<39:32>(v7997)
  t583 = extract<31:24>(v7997)
  t584 = extract<23:16>(v7997)
  t585 = extract<15:8>(v7997)
  t586 = extract<63:56>(v7999)
  t587 = extract<55:48>(v7999)
  t588 = extract<47:40>(v7999)
  t589 = extract<39:32>(v7999)
  t590 = extract<31:24>(v7999)
  t591 = extract<23:16>(v7999)
  t592 = extract<15:8>(v7999)
  t593 = extract<63:56>(v8005)
  t594 = extract<55:48>(v8005)
  t595 = extract<47:40>(v8005)
  t596 = extract<39:32>(v8005)
  t597 = extract<31:24>(v8005)
  t598 = extract<23:16>(v8005)
  t599 = extract<15:8>(v8005)
  t600 = extract<63:56>(v8508)
  t601 = extract<55:48>(v8508)
  t602 = extract<47:40>(v8508)
  t603 = extract<39:32>(v8508)
  t604 = extract<31:24>(v8508)
  t605 = extract<23:16>(v8508)
  t606 = extract<15:8>(v8508)
  t607 = extract<63:56>(v8154)
  t608 = extract<55:48>(v8154)
  t609 = extract<47:40>(v8154)
  t610 = extract<39:32>(v8154)
  t611 = extract<31:24>(v8154)
  t612 = extract<23:16>(v8154)
  t613 = extract<15:8>(v8154)
  t614 = extract<63:56>(v8103)
  t615 = extract<55:48>(v8103)
  t616 = extract<47:40>(v8103)
  t617 = extract<39:32>(v8103)
  t618 = extract<31:24>(v8103)
  t619 = extract<23:16>(v8103)
  t620 = extract<15:8>(v8103)
  t621 = extract<63:56>(v9110)
  t622 = extract<55:48>(v9110)
  t623 = extract<47:40>(v9110)
  t624 = extract<39:32>(v9110)
  t625 = extract<31:24>(v9110)
  t626 = extract<23:16>(v9110)
  t627 = extract<15:8>(v9110)
  t628 = extract<63:56>(v9159)
  t629 = extract<55:48>(v9159)
  t630 = extract<47:40>(v9159)
  t631 = extract<39:32>(v9159)
  t632 = extract<31:24>(v9159)
  t633 = extract<23:16>(v9159)
  t634 = extract<15:8>(v9159)
  t635 = extract<31:0>(v8950)
  t636 = extract<63:56>(v9242)
  t637 = extract<55:48>(v9242)
  t638 = extract<47:40>(v9242)
  t639 = extract<39:32>(v9242)
  t640 = extract<31:24>(v9242)
  t641 = extract<23:16>(v9242)
  t642 = extract<15:8>(v9242)
  t643 = extract<63:56>(v10193)
  t644 = extract<55:48>(v10193)
  t645 = extract<47:40>(v10193)
  t646 = extract<39:32>(v10193)
  t647 = extract<31:24>(v10193)
  t648 = extract<23:16>(v10193)
  t649 = extract<15:8>(v10193)
  t650 = extract<63:56>(v10206)
  t651 = extract<55:48>(v10206)
  t652 = extract<47:40>(v10206)
  t653 = extract<39:32>(v10206)
  t654 = extract<31:24>(v10206)
  t655 = extract<23:16>(v10206)
  t656 = extract<15:8>(v10206)
  t657 = extract<63:56>(v10221)
  t658 = extract<55:48>(v10221)
  t659 = extract<47:40>(v10221)
  t660 = extract<39:32>(v10221)
  t661 = extract<31:24>(v10221)
  t662 = extract<23:16>(v10221)
  t663 = extract<15:8>(v10221)
  t664 = extract<63:56>(v10234)
  t665 = extract<55:48>(v10234)
  t666 = extract<47:40>(v10234)
  t667 = extract<39:32>(v10234)
  t668 = extract<31:24>(v10234)
  t669 = extract<23:16>(v10234)
  t670 = extract<15:8>(v10234)
  t671 = extract<63:56>(v10247)
  t672 = extract<55:48>(v10247)
  t673 = extract<47:40>(v10247)
  t674 = extract<39:32>(v10247)
  t675 = extract<31:24>(v10247)
  t676 = extract<23:16>(v10247)
  t677 = extract<15:8>(v10247)
  t678 = extract<63:56>(v12687)
  t679 = extract<55:48>(v12687)
  t680 = extract<47:40>(v12687)
  t681 = extract<39:32>(v12687)
  t682 = extract<31:24>(v12687)
  t683 = extract<23:16>(v12687)
  t684 = extract<15:8>(v12687)
  t685 = extract<31:0>(v12740)
  t686 = (extract<31:0>(v12740) + zext<?>(v12766))
  t687 = (v12772 - (v12756 + zext<?>(v12790)))
  t688 = extract<63:56>(v13054)
  t689 = extract<55:48>(v13054)
  t690 = extract<47:40>(v13054)
  t691 = extract<39:32>(v13054)
  t692 = extract<31:24>(v13054)
  t693 = extract<23:16>(v13054)
  t694 = extract<15:8>(v13054)
  t695 = extract<63:56>(v12928)
  t696 = extract<55:48>(v12928)
  t697 = extract<47:40>(v12928)
  t698 = extract<39:32>(v12928)
  t699 = extract<31:24>(v12928)
  t700 = extract<23:16>(v12928)
  t701 = extract<15:8>(v12928)
  t702 = extract<63:56>(v13118)
  t703 = extract<55:48>(v13118)
  t704 = extract<47:40>(v13118)
  t705 = extract<39:32>(v13118)
  t706 = extract<31:24>(v13118)
  t707 = extract<23:16>(v13118)
  t708 = extract<15:8>(v13118)
  t709 = extract<63:56>(v13555)
  t710 = extract<55:48>(v13555)
  t711 = extract<47:40>(v13555)
  t712 = extract<39:32>(v13555)
  t713 = extract<31:24>(v13555)
  t714 = extract<23:16>(v13555)
  t715 = extract<15:8>(v13555)
  t716 = extract<63:56>(v13563)
  t717 = extract<55:48>(v13563)
  t718 = extract<47:40>(v13563)
  t719 = extract<39:32>(v13563)
  t720 = extract<31:24>(v13563)
  t721 = extract<23:16>(v13563)
  t722 = extract<15:8>(v13563)
  t723 = extract<63:56>(v13595)
  t724 = extract<55:48>(v13595)
  t725 = extract<47:40>(v13595)
  t726 = extract<39:32>(v13595)
  t727 = extract<31:24>(v13595)
  t728 = extract<23:16>(v13595)
  t729 = extract<15:8>(v13595)
  t730 = extract<63:56>(v13593)
  t731 = extract<55:48>(v13593)
  t732 = extract<47:40>(v13593)
  t733 = extract<39:32>(v13593)
  t734 = extract<31:24>(v13593)
  t735 = extract<23:16>(v13593)
  t736 = extract<15:8>(v13593)
  t737 = extract<7:0>(v13741)
  t738 = (0x2 * extract<7:0>(v13741))
  t739 = (0x3 * extract<7:0>(v13741))
  t740 = (0x4 * extract<7:0>(v13741))
  t741 = (0x5 * extract<7:0>(v13741))
  t742 = (0x6 * extract<7:0>(v13741))
  t743 = (0x7 * extract<7:0>(v13741))
  t744 = (0x8 * extract<7:0>(v13741))
  t745 = (0x9 * extract<7:0>(v13741))
  t746 = (0xa * extract<7:0>(v13741))
  t747 = (0xb * extract<7:0>(v13741))
  t748 = (0xc * extract<7:0>(v13741))
  t749 = (0xd * extract<7:0>(v13741))
  t750 = (0xe * extract<7:0>(v13741))
  t751 = (0xf * extract<7:0>(v13741))
  t752 = (0x10 * extract<7:0>(v13741))
  t753 = (0x11 * extract<7:0>(v13741))
  t754 = (0x12 * extract<7:0>(v13741))
  t755 = (0x13 * extract<7:0>(v13741))
  t756 = (0x14 * extract<7:0>(v13741))
  t757 = (0x15 * extract<7:0>(v13741))
  t758 = (0x16 * extract<7:0>(v13741))
  t759 = (0x17 * extract<7:0>(v13741))
  t760 = (0x18 * extract<7:0>(v13741))
  t761 = (0x19 * extract<7:0>(v13741))
  t762 = (0x1a * extract<7:0>(v13741))
  t763 = (0x1b * extract<7:0>(v13741))
  t764 = (0x1c * extract<7:0>(v13741))
  t765 = (0x1d * extract<7:0>(v13741))
  t766 = (0x1e * extract<7:0>(v13741))
  t767 = (0x1f * extract<7:0>(v13741))
  t768 = (0x20 * extract<7:0>(v13741))
  t769 = (0x21 * extract<7:0>(v13741))
  t770 = (0x22 * extract<7:0>(v13741))
  t771 = (0x23 * extract<7:0>(v13741))
  t772 = (0x24 * extract<7:0>(v13741))
  t773 = (0x25 * extract<7:0>(v13741))
  t774 = (0x26 * extract<7:0>(v13741))
  t775 = (0x27 * extract<7:0>(v13741))
  t776 = (0x28 * extract<7:0>(v13741))
  t777 = (0x29 * extract<7:0>(v13741))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14003a7f9: mov rax, qword ptr [r12]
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
    rdx = t3;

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

    // 0x140bb7677: sub r9, rax
    r9 = v3718;

    // 0x140bb767a: add r9, rdx
    r9 = v3726;

    // 0x140bb767d: mov rcx, r8
    rcx = v3543;

    // 0x140bb7683: add rcx, rax
    rcx = v3744;

    // 0x140bb768e: add rcx, r9
    rcx = v3752;

    // 0x140bb76c6: imul rdx, rsi
    rdx = v3833;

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
    rsi = t4;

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
    r9 = t5;

    // 0x140bb7772: and r9, rax
    r9 = t6;

    // 0x140bb777d: shr rdi, 0x34
    rdi = t7;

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
    r12 = t8;

    // 0x140bb77ed: and r14, r9
    r14 = t9;

    // 0x140bb77f0: mov r13, rax
    r13 = v4167;

    // 0x140bb77f3: mov r9, rax
    r9 = v4167;

    // 0x140bb77f6: shr r13, 0x27
    r13 = t10;

    // 0x140bb77fa: mov r12, r11
    r12 = v4160;

    // 0x140bb782c: shr r9, 0x26
    r9 = t11;

    // 0x140bb783a: adc r12d, r13d
    r12 = t12;

    // 0x140bb783d: add r12d, ecx
    r12 = t12;

    // 0x140bb784a: and rbx, rax
    rbx = t13;

    // 0x140bb7850: sbb r12d, r11d
    r12 = t12;

    // 0x140bb7853: shl r12, 0x27
    r12 = t14;

    // 0x140bb7857: or r12, rbx
    r12 = t15;

    // 0x140bb7864: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2818;

    // 0x140bb787b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2805;

    // 0x140bb787f: sub rcx, r12
    rcx = t16;

    // 0x140bb7882: mov r9, r12
    r9 = v4429;

    // 0x140bb788c: add rax, rcx
    rax = t17;

    // 0x140bb788f: mov r12, qword ptr [rbp - 0x28]
    r12 = v3628;

    // 0x140bb7893: imul rax, r12
    rax = v4480;

    // 0x140bb78a4: add rdx, rcx
    rdx = t18;

    // 0x140bb78a7: sub rdx, rax
    rdx = t19;

    // 0x140bb78b4: add rsi, rdx
    rsi = t20;

    // 0x140bb78c4: add rdx, rcx
    rdx = t21;

    // 0x140bb78c7: sub rdx, rax
    rdx = t22;

    // 0x140bb78ca: add rax, r9
    rax = t23;

    // 0x140bb78d2: add rax, rsi
    rax = v4554;

    // 0x140bb78d5: sub rdx, rsi
    rdx = v4546;

    // 0x140bb78e2: add rsi, rdx
    rsi = t24;

    // 0x140bb78ea: add rsi, rax
    rsi = v4566;

    // 0x140bb78f7: mov r9, qword ptr [rbp - 0x90]
    r9 = v3502;

    // 0x140bb78fe: mov rdx, r9
    rdx = v4606;

    // 0x140bb7901: xor rdx, rax
    rdx = t25;

    // 0x140bb7904: imul rdx, rax
    rdx = t26;

    // 0x140bb7908: mov rcx, rdx
    rcx = v4617;

    // 0x140bb790b: shr rcx, 0x3c
    rcx = t27;

    // 0x140bb790f: mov r10, rdx
    r10 = v4617;

    // 0x140bb7912: shr r10, 0x20
    r10 = t28;

    // 0x140bb7916: shr r10, cl
    r10 = t29;

    // 0x140bb7923: mov r8, r9
    r8 = v4606;

    // 0x140bb7926: mov r11, r9
    r11 = v4606;

    // 0x140bb7929: xor r8, rdi
    r8 = t30;

    // 0x140bb792c: imul r8, rdi
    r8 = t31;

    // 0x140bb7930: mov rcx, r8
    rcx = v4659;

    // 0x140bb7933: shr rcx, 0x3c
    rcx = t32;

    // 0x140bb7937: mov r9, r8
    r9 = v4659;

    // 0x140bb793a: shr r9, 0x20
    r9 = t33;

    // 0x140bb793e: shr r9, cl
    r9 = t34;

    // 0x140bb7941: xor r10, rdx
    r10 = t35;

    // 0x140bb7944: imul r10, rax
    r10 = t36;

    // 0x140bb7948: xor r9, r8
    r9 = t37;

    // 0x140bb794b: imul r9, rdi
    r9 = t38;

    // 0x140bb7959: mov rdi, r11
    rdi = v4650;

    // 0x140bb795c: xor rdi, rdx
    rdi = t39;

    // 0x140bb795f: imul rdi, rdx
    rdi = t40;

    // 0x140bb7963: mov rcx, rdi
    rcx = v4721;

    // 0x140bb7966: shr rcx, 0x3c
    rcx = t41;

    // 0x140bb796a: mov rax, rdi
    rax = v4721;

    // 0x140bb796d: shr rax, 0x20
    rax = t42;

    // 0x140bb7971: shr rax, cl
    rax = t43;

    // 0x140bb7974: xor rax, rdi
    rax = t44;

    // 0x140bb7977: imul rax, rdx
    rax = t45;

    // 0x140bb797b: xor rax, r9
    rax = t46;

    // 0x140bb7988: mov rdi, r11
    rdi = v4650;

    // 0x140bb798b: xor rdi, rdx
    rdi = t47;

    // 0x140bb798e: imul rdi, rdx
    rdi = t48;

    // 0x140bb7992: mov rcx, rdi
    rcx = v4779;

    // 0x140bb7995: shr rcx, 0x3c
    rcx = t49;

    // 0x140bb7999: mov r8, rdi
    r8 = v4779;

    // 0x140bb799c: shr r8, 0x20
    r8 = t50;

    // 0x140bb79a0: shr r8, cl
    r8 = t51;

    // 0x140bb79ad: xor rcx, rax
    rcx = t52;

    // 0x140bb79b0: xor r8, rdi
    r8 = t53;

    // 0x140bb79b3: imul r8, rdx
    r8 = t54;

    // 0x140bb79b7: xor r8, r9
    r8 = t55;

    // 0x140bb79c4: xor rax, r8
    rax = t56;

    // 0x140bb79c7: xor r10, r9
    r10 = t57;

    // 0x140bb79db: add rdi, r10
    rdi = t58;

    // 0x140bb79e0: or rax, rcx
    rax = t59;

    // 0x140bb79e3: sete bl
    rbx = t60;

    // 0x140bb79f0: mov rdx, r11
    rdx = v4650;

    // 0x140bb79f3: xor rdx, rax
    rdx = t61;

    // 0x140bb79f6: imul rdx, rax
    rdx = t62;

    // 0x140bb79fa: mov rcx, rdx
    rcx = v4899;

    // 0x140bb79fd: shr rcx, 0x3c
    rcx = t63;

    // 0x140bb7a01: mov r8, rdx
    r8 = v4899;

    // 0x140bb7a04: shr r8, 0x20
    r8 = t64;

    // 0x140bb7a08: shr r8, cl
    r8 = t65;

    // 0x140bb7a0b: xor r8, rdx
    r8 = t66;

    // 0x140bb7a0e: imul r8, rax
    r8 = t67;

    // 0x140bb7a12: xor r8, r9
    r8 = t68;

    // 0x140bb7a24: sete cl
    rcx = t69;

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
    r9 = t70;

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
    rdi = t71;

    // 0x140bb7afa: sub r9, rdi
    r9 = t72;

    // 0x140bb7afd: imul r9, rdx
    r9 = v5205;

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
    r9 = t73;

    // 0x140bb7bb9: mov rax, rsi
    rax = v5401;

    // 0x140bb7bbc: sub rax, r9
    rax = t74;

    // 0x140bb7bc9: add rdi, rax
    rdi = t75;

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
    rsi = t76;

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
    rdx = t77;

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
    rax = t78;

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
    r10 = t79;

    // 0x140bb7e86: mov r12, r15
    r12 = v6258;

    // 0x140bb7e93: mov r13, qword ptr [rbp - 0x58]
    r13 = v2962;

    // 0x140bb7e9e: mov rcx, r13
    rcx = v6278;

    // 0x140bb7ea5: mov r14, r13
    r14 = v6278;

    // 0x140bb7ec1: sub r14, rdi
    r14 = t80;

    // 0x140bb7ec4: sub r14, rsi
    r14 = v6339;

    // 0x140bb7ec7: sub r14, rax
    r14 = v6347;

    // 0x140bb7eca: sub r14, r10
    r14 = v6355;

    // 0x140bb7ed7: add rax, r14
    rax = t81;

    // 0x140bb7eda: add rdx, qword ptr [rbp - 0x98]
    rdx = t82;

    // 0x140bb7ee1: add rdx, r10
    rdx = v6381;

    // 0x140bb7eee: add rcx, rdx
    rcx = t83;

    // 0x140bb7ef5: add rcx, rax
    rcx = v6399;

    // 0x140bb7efc: mov r11, qword ptr [rbp - 0x48]
    r11 = v3435;

    // 0x140bb7f00: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3422;

    // 0x140bb7f07: sub r10, r11
    r10 = t84;

    // 0x140bb7f0a: mov r15, qword ptr [rbp - 0x10]
    r15 = v5010;

    // 0x140bb7f0e: mov rsi, r15
    rsi = v6442;

    // 0x140bb7f11: imul rsi, r10
    rsi = t85;

    // 0x140bb7f15: lea rdx, [r11 + rsi]
    rdx = t86;

    // 0x140bb7f19: mov r13, qword ptr [rbp - 0x38]
    r13 = v5228;

    // 0x140bb7f1d: sub r13, rdx
    r13 = t87;

    // 0x140bb7f20: mov r14, qword ptr [rbp - 0x40]
    r14 = v5185;

    // 0x140bb7f24: imul r13, r14
    r13 = v6454;

    // 0x140bb7f28: add rsi, r13
    rsi = t88;

    // 0x140bb7f2b: sub r10, rsi
    r10 = t89;

    // 0x140bb7f32: sub r8, rsi
    r8 = t90;

    // 0x140bb7f35: mov rcx, rbx
    rcx = v6196;

    // 0x140bb7f3b: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3528;

    // 0x140bb7f42: mov rdi, r9
    rdi = v6506;

    // 0x140bb7f48: add rsi, r11
    rsi = t91;

    // 0x140bb7f4b: sub rdi, rsi
    rdi = t92;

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
    r13 = t93;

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
    rax = v6659;

    // 0x140bb7fa2: or rax, r15
    rax = t94;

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
    rcx = t95;

    // 0x140bb7fc0: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3328;

    // 0x140bb7fc7: sub rdx, rcx
    rdx = t96;

    // 0x140bb7fca: add rcx, qword ptr [rbp - 0x68]
    rcx = t97;

    // 0x140bb7fd8: add rax, rcx
    rax = t98;

    // 0x140bb7fe3: add rax, rdx
    rax = v6735;

    // 0x140bb7ffa: mov cl, byte ptr [rbp - 2]
    rcx = t99;

    // 0x140bb7fff: mov al, byte ptr [rbp - 1]
    rax = t100;

    // 0x140bb8002: or al, cl
    rax = t100;

    // 0x140bb8004: and al, bl
    rax = t100;

    // 0x140bb8006: or r12, rsi
    r12 = v6707;

    // 0x140bb8010: or rax, r12
    rax = v6828;

    // 0x140bb8013: imul r8, rax
    r8 = v6779;

    // 0x140bb801e: imul r10, qword ptr [rbp - 0xf8]
    r10 = t101;

    // 0x140bb8026: mov r11, r9
    r11 = v6506;

    // 0x140bb802c: mov r15, qword ptr [rbp - 0x90]
    r15 = v3502;

    // 0x140bb8033: or eax, r15d
    rax = t102;

    // 0x140bb8036: lea ebx, [r9 + r15]
    rbx = t103;

    // 0x140bb803a: mov esi, ebx
    rsi = t103;

    // 0x140bb8049: and esi, edx
    rsi = t104;

    // 0x140bb804d: mov rcx, r15
    rcx = v6857;

    // 0x140bb8050: shr rcx, 0x1c
    rcx = t105;

    // 0x140bb8054: mov rax, r9
    rax = v6506;

    // 0x140bb8061: lea edi, [rax + rcx]
    rdi = t106;

    // 0x140bb8064: or eax, ecx
    rax = t107;

    // 0x140bb806c: seta r14b
    r14 = t108;

    // 0x140bb8075: seta r12b
    r12 = t109;

    // 0x140bb8079: add edi, r14d
    rdi = t110;

    // 0x140bb807c: mov esi, edi
    rsi = t110;

    // 0x140bb807e: and esi, edx
    rsi = t111;

    // 0x140bb8080: sub edi, eax
    rdi = t112;

    // 0x140bb8082: sub edi, r12d
    rdi = t113;

    // 0x140bb8085: and edx, edi
    rdx = t114;

    // 0x140bb8087: shl rdi, 0x1c
    rdi = t115;

    // 0x140bb808b: or rbx, rdi
    rbx = v7023;

    // 0x140bb8092: shr r15, 0x38
    r15 = t116;

    // 0x140bb8099: or dil, r15b
    rdi = t117;

    // 0x140bb809f: seta r9b
    r9 = t118;

    // 0x140bb80a3: add ecx, r14d
    rcx = t119;

    // 0x140bb80ac: sete cl
    rcx = t120;

    // 0x140bb80af: and r14b, cl
    r14 = t121;

    // 0x140bb80b2: or r14b, r9b
    r14 = t122;

    // 0x140bb80b7: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2673;

    // 0x140bb80be: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6411;

    // 0x140bb80c9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6758;

    // 0x140bb80d5: mov r13, rcx
    r13 = v7110;

    // 0x140bb80d8: seta cl
    rcx = t123;

    // 0x140bb80db: add eax, r12d
    rax = t124;

    // 0x140bb80de: neg eax
    rax = t125;

    // 0x140bb80e5: sete al
    rax = t126;

    // 0x140bb80e8: add r11b, r15b
    r11 = t117;

    // 0x140bb80eb: add r11b, r14b
    r11 = t127;

    // 0x140bb80ee: and r12b, al
    r12 = t128;

    // 0x140bb80f1: or r12b, cl
    r12 = t129;

    // 0x140bb80f4: add r12b, dil
    r12 = t130;

    // 0x140bb80f7: sub r11b, r12b
    r11 = t131;

    // 0x140bb8104: and rcx, rbx
    rcx = t132;

    // 0x140bb8107: movzx eax, r11b
    rax = t133;

    // 0x140bb810b: shl rax, 0x38
    rax = t134;

    // 0x140bb810f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3369;

    // 0x140bb8116: add rcx, rdi
    rcx = t135;

    // 0x140bb8119: sub rcx, r10
    rcx = t136;

    // 0x140bb811c: add rcx, rax
    rcx = t137;

    // 0x140bb811f: mov r15, qword ptr [rbp - 0x50]
    r15 = v6314;

    // 0x140bb8131: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3349;

    // 0x140bb813b: add r10, rax
    r10 = t138;

    // 0x140bb813e: add r10, rcx
    r10 = v7301;

    // 0x140bb8148: mov r8, qword ptr [rbp - 0x70]
    r8 = v3476;

    // 0x140bb814c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4429;

    // 0x140bb8153: sub r8, rcx
    r8 = t139;

    // 0x140bb8156: imul r8, qword ptr [rbp - 0x58]
    r8 = t140;

    // 0x140bb815b: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2839;

    // 0x140bb8162: sub rdx, rcx
    rdx = t141;

    // 0x140bb8165: add rcx, r8
    rcx = t142;

    // 0x140bb8168: sub rdx, r8
    rdx = t143;

    // 0x140bb8170: add rdx, rcx
    rdx = v7354;

    // 0x140bb817a: mov r10, qword ptr [rbp - 0x110]
    r10 = v3515;

    // 0x140bb8181: mov rdx, rsi
    rdx = v7291;

    // 0x140bb8184: sub r10, rsi
    r10 = t144;

    // 0x140bb8191: lea rcx, [r10 + r8]
    rcx = t145;

    // 0x140bb8195: mov r14, qword ptr [rbp - 0x10]
    r14 = v5010;

    // 0x140bb8199: imul rcx, r14
    rcx = t146;

    // 0x140bb819d: add rdx, rcx
    rdx = t147;

    // 0x140bb81a0: mov r9, qword ptr [rbp - 0x118]
    r9 = v3489;

    // 0x140bb81a7: sub r9, rdx
    r9 = t148;

    // 0x140bb81aa: lea rdx, [r9 + r8]
    rdx = t149;

    // 0x140bb81ae: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5185;

    // 0x140bb81b2: imul rdx, rbx
    rdx = v7433;

    // 0x140bb81b6: sub r10, rcx
    r10 = t150;

    // 0x140bb81b9: sub r10, rdx
    r10 = t151;

    // 0x140bb81bc: lea rsi, [r10 + r8]
    rsi = t152;

    // 0x140bb81c0: mov r11, qword ptr [rbp - 0x30]
    r11 = v5330;

    // 0x140bb81c8: sub r8, rsi
    r8 = v7405;

    // 0x140bb81cb: add r9, r8
    r9 = t153;

    // 0x140bb81ce: add r8, r10
    r8 = t154;

    // 0x140bb81d1: add rdi, qword ptr [rbp - 0x38]
    rdi = v7257;

    // 0x140bb81d5: sub rdi, rdx
    rdi = t155;

    // 0x140bb81d8: sub rdi, rcx
    rdi = t156;

    // 0x140bb81db: add rcx, rax
    rcx = t157;

    // 0x140bb81de: sub r9, rdx
    r9 = t158;

    // 0x140bb81e1: add rcx, rdx
    rcx = t159;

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
    rdx = t160;

    // 0x140bb8232: add rax, rdx
    rax = t161;

    // 0x140bb8239: add rax, rcx
    rax = v7628;

    // 0x140bb823c: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5872;

    // 0x140bb8243: sub rdx, rax
    rdx = t162;

    // 0x140bb8250: add rcx, rdx
    rcx = t163;

    // 0x140bb8258: add rcx, rax
    rcx = v7654;

    // 0x140bb8265: sub rax, rcx
    rax = t164;

    // 0x140bb8270: add rcx, qword ptr [rbp - 0x98]
    rcx = t165;

    // 0x140bb8281: add rdx, rcx
    rdx = t166;

    // 0x140bb8284: add rdx, rax
    rdx = v7718;

    // 0x140bb829f: mov rdx, r14
    rdx = v7409;

    // 0x140bb82a2: imul r8, r14
    r8 = t167;

    // 0x140bb82b0: add rax, r8
    rax = t168;

    // 0x140bb82b3: imul rax, rbx
    rax = v7763;

    // 0x140bb82b7: sub r8, rax
    r8 = t169;

    // 0x140bb82c4: add rcx, r8
    rcx = t170;

    // 0x140bb82cb: sub r8, rcx
    r8 = v7775;

    // 0x140bb82d8: add rsi, r8
    rsi = t171;

    // 0x140bb82e9: imul rdx, rdi
    rdx = t172;

    // 0x140bb82ed: sub r8, rsi
    r8 = v7797;

    // 0x140bb82f0: add rdi, r8
    rdi = t173;

    // 0x140bb82f7: sub r8, rdi
    r8 = v7825;

    // 0x140bb82fa: mov r9, r8
    r9 = v7845;

    // 0x140bb8307: add r8, r9
    r8 = t174;

    // 0x140bb830e: add rdx, qword ptr [rbp - 0x78]
    rdx = t175;

    // 0x140bb8312: add rdx, rax
    rdx = t176;

    // 0x140bb8315: add rdx, rcx
    rdx = v7877;

    // 0x140bb8318: add rdx, rsi
    rdx = v7885;

    // 0x140bb831b: add rdx, rdi
    rdx = v7893;

    // 0x140bb831e: add rdx, r8
    rdx = v7901;

    // 0x140bb8321: add rdx, qword ptr [rbp - 0x18]
    rdx = t177;

    // 0x140bb832f: add rax, rdx
    rax = t178;

    // 0x140bb8332: mov r12, r13
    r12 = v7160;

    // 0x140bb833c: pop rbp
    rbp = v2057;

    // 0x1403a6e43: mov rsp, r12
    rsp = v7935;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6651;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7136;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6841;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7309;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7374;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7609;

    // 0x14023dc24: mov rdi, rdx
    rdi = v8019;

    // 0x14023dc27: mov rsi, rcx
    rsi = v7963;

    // 0x14023dc34: imul rdx, rax
    rdx = t179;

    // 0x14023dc38: mov rbx, rdx
    rbx = v8103;

    // 0x14023dc3b: shr rbx, 0x20
    rbx = t180;

    // 0x14023dc3f: mov rcx, rdx
    rcx = v8103;

    // 0x14023dc42: shr rcx, 0x3c
    rcx = t181;

    // 0x14023dc46: mov r14, rbx
    r14 = v8109;

    // 0x14023dc49: shr r14, cl
    r14 = t182;

    // 0x14023dd10: pop rbx
    rbx = v8013;

    // 0x14023dd11: pop rdi
    rdi = v8015;

    // 0x14023dd12: pop rsi
    rsi = v7983;

    // 0x14023dd13: pop r14
    r14 = v7975;

    // 0x14038d0ae: pop rax
    rax = v8101;

    // 0x14038d0c9: pop rax
    rax = v8386;

    // 0x14038d18b: pop rbx
    rbx = v8151;

    // 0x14038d18c: pop rax
    rax = v8433;

    // 0x1426ae283: mov rax, qword ptr [r12]
    rax = v8782;

    // 0x142993edf: mov rbp, rsp
    rbp = v8875;

    // 0x142993ee9: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v8495;

    // 0x142993ef1: mov r14, qword ptr [r12 + 0x198]
    r14 = v8836;

    // 0x142993f0d: mov rcx, rax
    rcx = v8910;

    // 0x142993f30: setb bl
    rbx = t183;

    // 0x142993f5d: mov r11, r8
    r11 = v8992;

    // 0x142993f76: mov r10, rdi
    r10 = v8973;

    // 0x142993f83: mov rdi, rsi
    rdi = v8897;

    // 0x142993f8d: add r15, rcx
    r15 = v9027;

    // 0x142993fb9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v8160;

    // 0x142993fbe: add rcx, rdx
    rcx = t184;

    // 0x142993fe8: mov r9, rsi
    r9 = v9155;

    // 0x142993feb: mov r8, qword ptr [r12 + 0x120]
    r8 = v8005;

    // 0x142993ff3: mov rdx, rax
    rdx = v8910;

    // 0x142993ff6: sub rdx, r8
    rdx = t185;

    // 0x142993ffd: mov r15, qword ptr [r12 + 0x88]
    r15 = v8157;

    // 0x142994005: sub rdx, rcx
    rdx = t186;

    // 0x142994008: sub rdx, r15
    rdx = t187;

    // 0x142994015: add rsi, rdx
    rsi = t188;

    // 0x142994018: mov edx, ebx
    rdx = t189;

    // 0x14299401a: or dl, r9b
    rdx = t190;

    // 0x142994020: imul rsi, rdx
    rsi = v9202;

    // 0x142994024: add r15, r8
    r15 = t191;

    // 0x142994027: add r15, rcx
    r15 = t192;

    // 0x14299402a: add r15, rsi
    r15 = t193;

    // 0x142994031: mov rcx, rdi
    rcx = v9035;

    // 0x142994064: imul rsi, r11
    rsi = v9290;

    // 0x142994080: add rbx, rsi
    rbx = v9315;

    // 0x1429940ad: imul rsi, r11
    rsi = v9388;

    // 0x1429940bb: mov rdi, rsi
    rdi = v9411;

    // 0x1429940be: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v8420;

    // 0x1429940ea: sub rax, rdx
    rax = v9462;

    // 0x1429940fd: add rdi, rdx
    rdi = v9488;

    // 0x142994108: add rdi, rsi
    rdi = v9496;

    // 0x14299410f: mov rsi, r12
    rsi = v8778;

    // 0x142994147: mov rdx, rcx
    rdx = v9590;

    // 0x14299414a: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v8511;

    // 0x142994156: mov r8, rcx
    r8 = v9600;

    // 0x142994180: imul rdx, r11
    rdx = v9598;

    // 0x14299418f: mov r11, r15
    r11 = v9697;

    // 0x1429941ab: mov r14, rdx
    r14 = v9733;

    // 0x1429941f3: mov r13, r14
    r13 = v9746;

    // 0x14299424c: mov rax, qword ptr [rbp - 0x70]
    rax = v9600;

    // 0x142994264: mov rcx, rsi
    rcx = v9763;

    // 0x1429942ad: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8778;

    // 0x1429942b8: mov rax, qword ptr [rsi]
    rax = v8815;

    // 0x1429942bf: mov rax, qword ptr [rsi + 8]
    rax = v8118;

    // 0x1429942ca: mov rax, qword ptr [rsi + 0x30]
    rax = v7969;

    // 0x1429942d2: mov rax, qword ptr [rsi + 0x48]
    rax = v7973;

    // 0x1429942d6: mov rdi, qword ptr [rsi + 0xe8]
    rdi = v7993;

    // 0x1429942e4: mov rdi, qword ptr [rsi + 0x158]
    rdi = v8154;

    // 0x1429942f2: mov rdi, qword ptr [rsi + 0x170]
    rdi = v8103;

    // 0x14299430a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9048;

    // 0x142994327: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9242;

    // 0x14299435d: mov rcx, rdx
    rcx = v10340;

    // 0x14299438c: mov rdi, rax
    rdi = v10219;

    // 0x142994396: mov rcx, rdi
    rcx = v10419;

    // 0x14299439d: mov r9, rdi
    r9 = v10419;

    // 0x1429943a7: add r8, rdx
    r8 = v10396;

    // 0x1429943b1: mov r11, r9
    r11 = v10463;

    // 0x1429943be: mov rdi, rax
    rdi = v10219;

    // 0x1429943c8: mov rcx, rdi
    rcx = v10480;

    // 0x1429943cf: mov rdx, rdi
    rdx = v10480;

    // 0x1429943e6: mov r10, rax
    r10 = v10219;

    // 0x1429943f0: mov rcx, r10
    rcx = v10527;

    // 0x1429943f7: mov rdi, r10
    rdi = v10527;

    // 0x142994419: mov r9, rax
    r9 = v10219;

    // 0x142994423: mov rcx, r9
    rcx = v10589;

    // 0x14299442a: mov r10, r9
    r10 = v10589;

    // 0x142994486: mov rcx, rax
    rcx = v10707;

    // 0x14299448d: mov r9, rax
    r9 = v10707;

    // 0x1429944b0: mov rax, qword ptr [rbp - 0x50]
    rax = v9640;

    // 0x1429944b4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9667;

    // 0x1429944bf: mov r9, rcx
    r9 = v10777;

    // 0x1429944cc: mov rdx, r11
    rdx = v10775;

    // 0x1429944cf: xor rdx, rax
    rdx = v10781;

    // 0x1429944d6: mov rcx, rdx
    rcx = v10792;

    // 0x1429944dd: mov rdi, rdx
    rdi = v10792;

    // 0x1429944ea: mov r10, r9
    r10 = v10821;

    // 0x142994502: mov rsi, r11
    rsi = v10775;

    // 0x142994505: xor rsi, rdx
    rsi = v10852;

    // 0x14299450c: mov rcx, rsi
    rcx = v10863;

    // 0x142994513: mov rax, rsi
    rax = v10863;

    // 0x14299451a: shr rax, cl
    rax = v10878;

    // 0x14299453e: mov rdi, r11
    rdi = v10775;

    // 0x142994541: mov rbx, r11
    rbx = v10775;

    // 0x142994544: xor rdi, rsi
    rdi = v10919;

    // 0x14299454b: mov rcx, rdi
    rcx = v10932;

    // 0x142994552: mov r9, rdi
    r9 = v10932;

    // 0x142994577: mov r12, qword ptr [rbp - 0x98]
    r12 = v8899;

    // 0x14299458a: mov r11, qword ptr [rbp - 0x40]
    r11 = v8994;

    // 0x14299459f: sub rsi, r15
    rsi = v11029;

    // 0x1429945a2: imul rsi, rcx
    rsi = v11031;

    // 0x1429945bd: mov r9, rbx
    r9 = v10923;

    // 0x1429945c0: xor r9, rdi
    r9 = v11063;

    // 0x1429945c7: mov rcx, r9
    rcx = v11074;

    // 0x1429945ce: mov r10, r9
    r10 = v11074;

    // 0x1429945df: mov rdi, r11
    rdi = v11009;

    // 0x142994601: mov r10, rcx
    r10 = v11157;

    // 0x142994612: mov r9, rbx
    r9 = v10923;

    // 0x142994615: mov r13, rbx
    r13 = v10923;

    // 0x142994618: xor r9, rdi
    r9 = v11163;

    // 0x14299461f: mov rcx, r9
    rcx = v11176;

    // 0x142994626: mov rbx, r9
    rbx = v11176;

    // 0x142994630: mov rcx, r10
    rcx = v11159;

    // 0x14299464a: add rsi, r15
    rsi = v11039;

    // 0x14299464d: mov rax, rbx
    rax = v11236;

    // 0x142994664: add r10, rsi
    r10 = v11254;

    // 0x142994671: mov rax, r13
    rax = v11167;

    // 0x142994674: xor rax, rdi
    rax = v11294;

    // 0x14299467b: mov rcx, rax
    rcx = v11305;

    // 0x142994682: mov rsi, rax
    rsi = v11305;

    // 0x142994699: mov rbx, r13
    rbx = v11167;

    // 0x14299469c: xor rbx, r9
    rbx = v11341;

    // 0x1429946a3: mov rcx, rbx
    rcx = v11352;

    // 0x1429946aa: mov rax, rbx
    rax = v11352;

    // 0x1429946cc: mov r9, r13
    r9 = v11167;

    // 0x1429946cf: xor r9, rdi
    r9 = v11403;

    // 0x1429946d6: mov rcx, r9
    rcx = v11414;

    // 0x1429946dd: mov rbx, r9
    rbx = v11414;

    // 0x14299470e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9019;

    // 0x142994743: mov r9, r13
    r9 = v11167;

    // 0x142994746: mov rsi, r13
    rsi = v11167;

    // 0x142994750: xor r9, rdi
    r9 = v11537;

    // 0x142994757: mov rcx, r9
    rcx = v11561;

    // 0x14299475e: mov r15, r9
    r15 = v11561;

    // 0x142994772: mov r13, qword ptr [rbp - 0x38]
    r13 = v9519;

    // 0x1429947a7: mov rdi, rdx
    rdi = v11656;

    // 0x1429947b8: xor rsi, r8
    rsi = v11676;

    // 0x1429947bf: mov rcx, rsi
    rcx = v11685;

    // 0x1429947c6: mov rdx, rsi
    rdx = v11685;

    // 0x1429947e1: mov rcx, rdx
    rcx = v11725;

    // 0x1429947e7: sub rcx, r11
    rcx = v11745;

    // 0x142994801: mov r14, qword ptr [rbp - 0x70]
    r14 = v9600;

    // 0x142994805: mov rbx, r14
    rbx = v11773;

    // 0x14299480f: mov rcx, rbx
    rcx = v11784;

    // 0x142994816: mov r8, rbx
    r8 = v11784;

    // 0x14299481d: shr r8, cl
    r8 = v11799;

    // 0x14299482d: mov r15, r14
    r15 = v11773;

    // 0x142994837: mov rcx, r15
    rcx = v11831;

    // 0x14299483e: mov r13, r15
    r13 = v11831;

    // 0x142994860: mov rbx, r14
    rbx = v11773;

    // 0x14299486a: mov rcx, rbx
    rcx = v11893;

    // 0x142994871: mov r15, rbx
    r15 = v11893;

    // 0x1429948a3: mov r9, r12
    r9 = v10992;

    // 0x1429948a9: mov rax, qword ptr [rbp - 0x30]
    rax = v9157;

    // 0x1429948b4: add rsi, r10
    rsi = v11286;

    // 0x1429948e4: mov rax, r14
    rax = v11773;

    // 0x1429948ee: mov rcx, rax
    rcx = v12039;

    // 0x1429948f5: mov r12, rax
    r12 = v12039;

    // 0x142994924: mov rdi, rcx
    rdi = v12102;

    // 0x142994938: mov rcx, r14
    rcx = v12120;

    // 0x14299493f: mov r15, r14
    r15 = v12120;

    // 0x142994956: sub r15, r11
    r15 = v12167;

    // 0x142994959: sub r15, rdx
    r15 = v12175;

    // 0x14299495c: sub r15, rbx
    r15 = v12183;

    // 0x142994970: add rsi, rbx
    rsi = v12209;

    // 0x142994977: mov r15, rdi
    r15 = v12109;

    // 0x14299498e: add rsi, rax
    rsi = v12244;

    // 0x14299499f: mov r8, qword ptr [rbp - 0xd8]
    r8 = v10193;

    // 0x1429949a6: imul rax, r8
    rax = t194;

    // 0x1429949aa: mov rcx, r9
    rcx = v11962;

    // 0x1429949b3: mov r14, qword ptr [rbp - 0xe0]
    r14 = v10264;

    // 0x1429949ba: mov rdx, r14
    rdx = v12296;

    // 0x1429949c0: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9089;

    // 0x1429949c7: add rax, rdi
    rax = t195;

    // 0x1429949d8: lea rsi, [rdi + rdx]
    rsi = v12307;

    // 0x1429949dc: add rcx, rdi
    rcx = v12307;

    // 0x1429949e9: imul rdx, r8
    rdx = t196;

    // 0x1429949ed: add rdx, rdi
    rdx = t197;

    // 0x1429949f0: add rdi, r8
    rdi = t198;

    // 0x1429949f8: sub rsi, rax
    rsi = v12323;

    // 0x1429949fb: sub rcx, rax
    rcx = v12325;

    // 0x1429949fe: sub rdx, rax
    rdx = v12339;

    // 0x142994a01: sub rdi, rax
    rdi = v12347;

    // 0x142994a04: mov r8, qword ptr [rbp - 0x110]
    r8 = v9110;

    // 0x142994a0b: sub r8, rax
    r8 = v12391;

    // 0x142994a0e: add rax, qword ptr [rbp - 0x68]
    rax = v9069;

    // 0x142994a12: imul rsi, qword ptr [rbp - 0x10]
    rsi = v12359;

    // 0x142994a1a: sub rdx, rsi
    rdx = t199;

    // 0x142994a1d: sub rdi, rsi
    rdi = t200;

    // 0x142994a20: sub r8, rsi
    r8 = t201;

    // 0x142994a2b: sub rdx, rcx
    rdx = v12421;

    // 0x142994a2e: sub rdi, rcx
    rdi = v12429;

    // 0x142994a31: sub r8, rcx
    r8 = v12437;

    // 0x142994a34: add rax, rcx
    rax = v12445;

    // 0x142994a37: mov r11, qword ptr [rbp - 0x28]
    r11 = v11500;

    // 0x142994a3f: sub rdi, rdx
    rdi = v12465;

    // 0x142994a42: mov rcx, r8
    rcx = v12473;

    // 0x142994a45: sub rcx, rdx
    rcx = v12503;

    // 0x142994a48: add rax, rdx
    rax = v12481;

    // 0x142994a4b: mov rdx, rdi
    rdx = v12495;

    // 0x142994a4e: mov r9, qword ptr [rbp - 0x20]
    r9 = v11656;

    // 0x142994a56: sub rcx, rdx
    rcx = v12505;

    // 0x142994a59: add rax, rdx
    rax = v12513;

    // 0x142994a69: or r15, qword ptr [rbp - 0x38]
    r15 = v11995;

    // 0x142994a71: add rdx, rcx
    rdx = v12562;

    // 0x142994a78: mov r10, qword ptr [rbp - 0x80]
    r10 = v9159;

    // 0x142994a7c: mov r8, qword ptr [rbp - 0x18]
    r8 = v10206;

    // 0x142994a80: sub r8, r10
    r8 = t202;

    // 0x142994a8b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11139;

    // 0x142994a9d: mov rcx, r14
    rcx = v12296;

    // 0x142994aa0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10234;

    // 0x142994aa7: or rcx, rdx
    rcx = v12621;

    // 0x142994aaa: lea r13, [r14 + rdx]
    r13 = v12621;

    // 0x142994aae: mov rdi, r13
    rdi = v12630;

    // 0x142994aba: mov rbx, r15
    rbx = v12555;

    // 0x142994abd: or rbx, r9
    rbx = v12523;

    // 0x142994ac4: or r9, r11
    r9 = v12489;

    // 0x142994ac7: or r9, rbx
    r9 = v12658;

    // 0x142994aca: mov rax, r8
    rax = v12589;

    // 0x142994ad1: add rax, r10
    rax = v12585;

    // 0x142994ae2: mov r11, qword ptr [rbp - 0xf0]
    r11 = v10221;

    // 0x142994ae9: imul r12, r11
    r12 = t203;

    // 0x142994af7: mov r8, r11
    r8 = v12708;

    // 0x142994afa: imul r8, rsi
    r8 = t204;

    // 0x142994b08: mov rcx, r14
    rcx = v12296;

    // 0x142994b0e: and rdi, r10
    rdi = t205;

    // 0x142994b11: shr rdx, 0x28
    rdx = t206;

    // 0x142994b1c: or eax, edx
    rax = t207;

    // 0x142994b21: adc r14d, edx
    r14 = t208;

    // 0x142994b2a: sbb r14d, eax
    r14 = t209;

    // 0x142994b2d: shl r14, 0x28
    r14 = t210;

    // 0x142994b31: or r14, r13
    r14 = v12805;

    // 0x142994b3e: imul rax, r14
    rax = t211;

    // 0x142994b42: lea rdx, [r14 + r8]
    rdx = t212;

    // 0x142994b46: add rax, r8
    rax = t213;

    // 0x142994b49: imul rdx, qword ptr [rbp - 0x10]
    rdx = v12825;

    // 0x142994b4e: sub rax, rdx
    rax = t214;

    // 0x142994b51: mov r14, qword ptr [rbp - 0x40]
    r14 = v11207;

    // 0x142994b59: add rax, rdx
    rax = v12835;

    // 0x142994b66: imul rcx, r11
    rcx = t215;

    // 0x142994b6d: imul rsi, r11
    rsi = t216;

    // 0x142994b71: add r12, rax
    r12 = t217;

    // 0x142994b74: sub rcx, rax
    rcx = t218;

    // 0x142994b77: sub rsi, rax
    rsi = t219;

    // 0x142994b7a: mov r8, qword ptr [rbp - 0x28]
    r8 = v11500;

    // 0x142994b82: add r12, rcx
    r12 = v12878;

    // 0x142994b85: sub rsi, rcx
    rsi = v12894;

    // 0x142994b8c: add rsi, r12
    rsi = v12908;

    // 0x142994b8f: mov r11, qword ptr [rbp - 0x20]
    r11 = v11656;

    // 0x142994b93: mov rax, r11
    rax = v12936;

    // 0x142994b96: mov r10, qword ptr [rbp - 0x70]
    r10 = v9600;

    // 0x142994bba: add rcx, r10
    rcx = v12940;

    // 0x142994bcb: add rdx, rcx
    rdx = v12958;

    // 0x142994bce: mov r10, qword ptr [rbp - 0x80]
    r10 = v9159;

    // 0x142994bd2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v11167;

    // 0x142994bd9: sub r10, rdi
    r10 = v12994;

    // 0x142994be4: mov rax, qword ptr [rbp - 0xa8]
    rax = v11632;

    // 0x142994bf2: mov r12, qword ptr [rbp - 0x78]
    r12 = v8778;

    // 0x142994bf6: mov r13, qword ptr [rbp - 0x30]
    r13 = v12252;

    // 0x142994bfe: mov rax, qword ptr [rbp - 0x68]
    rax = v12566;

    // 0x142994c07: mov rax, qword ptr [rbp - 0x18]
    rax = v12687;

    // 0x142994c20: setne al
    rax = t220;

    // 0x142994c23: or al, cl
    rax = t220;

    // 0x142994c25: and al, bl
    rax = t220;

    // 0x142994c2a: or rax, r15
    rax = v13105;

    // 0x142994c2d: imul rax, r10
    rax = v12998;

    // 0x142994c31: add rax, rdi
    rax = v13114;

    // 0x142994c3c: mov rax, qword ptr [rbp - 0x100]
    rax = v10247;

    // 0x142994c43: sub rax, rdi
    rax = v13137;

    // 0x142994c4a: add rax, rdi
    rax = v12996;

    // 0x142994c55: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10654;

    // 0x142994c59: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v11236;

    // 0x142994c74: add rax, rcx
    rax = v13170;

    // 0x142994c88: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v11725;

    // 0x142994c92: sub rdx, rcx
    rdx = v13220;

    // 0x142994c95: mov rsi, rdx
    rsi = v13228;

    // 0x142994ca9: add rax, rcx
    rax = v13248;

    // 0x142994cbd: add rcx, rdx
    rcx = v13266;

    // 0x142994cd2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10821;

    // 0x142994cf2: add rcx, rdx
    rcx = v13311;

    // 0x142994cf5: imul rcx, qword ptr [rbp - 0x10]
    rcx = v13313;

    // 0x142994d15: sub rdx, rsi
    rdx = v13325;

    // 0x142994d29: sub rdx, rdi
    rdx = v13355;

    // 0x142994d3d: sub rdx, r8
    rdx = v13377;

    // 0x142994d52: sub rdx, r10
    rdx = v13399;

    // 0x142994d6a: add rax, qword ptr [rbp - 0x88]
    rax = v8897;

    // 0x142994d74: add rax, rsi
    rax = v13451;

    // 0x142994d77: add rax, rdi
    rax = v13459;

    // 0x142994d7a: add rax, r8
    rax = v13467;

    // 0x142994d7d: add rax, r10
    rax = v13475;

    // 0x142994d80: add rax, r11
    rax = v13483;

    // 0x142994d9a: pop rbp
    rbp = v8005;

    // 0x1403c5e5a: mov rsp, r12
    rsp = v13026;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13041;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13054;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7973;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8160;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8157;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12928;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12986;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7997;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7999;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8001;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13118;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8007;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8508;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8154;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13151;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13549;

    // 0x14014ff7b: mov rax, rcx
    rax = v13543;

    // 0x14014ff88: mov r10, rsi
    r10 = v13677;

    // 0x14014ff8b: imul r10, r8
    r10 = t221;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13685;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t222;

    // 0x14014ff96: mov rcx, r10
    rcx = v13685;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t223;

    // 0x14014ff9d: shr rbx, cl
    rbx = t224;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13599;

    // 0x14014ffa3: xor rbx, r10
    rbx = t225;

    // 0x14014ffa6: imul rbx, r8
    rbx = t226;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t227;

    // 0x14014ffb1: or rax, r9
    rax = v13573;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t228;

    // 0x14014ffc9: neg rcx
    rcx = t229;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t230;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t231;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t232;

    // 0x14014fff8: imul rdx, rbx
    rdx = t233;

    // 0x140150003: sub r9, rdx
    r9 = t234;

    // 0x140150006: mov rdx, rax
    rdx = v13741;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t235;
    *(uint8_t*)0x7fff001fee4e = t236;
    *(uint8_t*)0x7fff001fee4d = t237;
    *(uint8_t*)0x7fff001fee4c = t238;
    *(uint8_t*)0x7fff001fee4b = t239;
    *(uint8_t*)0x7fff001fee4a = t240;
    *(uint8_t*)0x7fff001fee49 = t241;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t242;
    *(uint8_t*)0x7fff001fee76 = t243;
    *(uint8_t*)0x7fff001fee75 = t244;
    *(uint8_t*)0x7fff001fee74 = t245;
    *(uint8_t*)0x7fff001fee73 = t246;
    *(uint8_t*)0x7fff001fee72 = t247;
    *(uint8_t*)0x7fff001fee71 = t248;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t249;
    *(uint8_t*)0x7fff001fee96 = t250;
    *(uint8_t*)0x7fff001fee95 = t251;
    *(uint8_t*)0x7fff001fee94 = t252;
    *(uint8_t*)0x7fff001fee93 = t253;
    *(uint8_t*)0x7fff001fee92 = t254;
    *(uint8_t*)0x7fff001fee91 = t255;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t256;
    *(uint8_t*)0x7fff001feece = t257;
    *(uint8_t*)0x7fff001feecd = t258;
    *(uint8_t*)0x7fff001feecc = t259;
    *(uint8_t*)0x7fff001feecb = t260;
    *(uint8_t*)0x7fff001feeca = t261;
    *(uint8_t*)0x7fff001feec9 = t262;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t263;
    *(uint8_t*)0x7fff001fee26 = t264;
    *(uint8_t*)0x7fff001fee25 = t265;
    *(uint8_t*)0x7fff001fee24 = t266;
    *(uint8_t*)0x7fff001fee23 = t267;
    *(uint8_t*)0x7fff001fee22 = t268;
    *(uint8_t*)0x7fff001fee21 = t269;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t270;
    *(uint8_t*)0x7fff001fef2e = t271;
    *(uint8_t*)0x7fff001fef2d = t272;
    *(uint8_t*)0x7fff001fef2c = t273;
    *(uint8_t*)0x7fff001fef2b = t274;
    *(uint8_t*)0x7fff001fef2a = t275;
    *(uint8_t*)0x7fff001fef29 = t276;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t277;
    *(uint8_t*)0x7fff001fef3e = t278;
    *(uint8_t*)0x7fff001fef3d = t279;
    *(uint8_t*)0x7fff001fef3c = t280;
    *(uint8_t*)0x7fff001fef3b = t281;
    *(uint8_t*)0x7fff001fef3a = t282;
    *(uint8_t*)0x7fff001fef39 = t283;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t284;
    *(uint8_t*)0x7fff001fef46 = t285;
    *(uint8_t*)0x7fff001fef45 = t286;
    *(uint8_t*)0x7fff001fef44 = t287;
    *(uint8_t*)0x7fff001fef43 = t288;
    *(uint8_t*)0x7fff001fef42 = t289;
    *(uint8_t*)0x7fff001fef41 = t290;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t291;
    *(uint8_t*)0x7fff001fef66 = t292;
    *(uint8_t*)0x7fff001fef65 = t293;
    *(uint8_t*)0x7fff001fef64 = t294;
    *(uint8_t*)0x7fff001fef63 = t295;
    *(uint8_t*)0x7fff001fef62 = t296;
    *(uint8_t*)0x7fff001fef61 = t297;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t298;
    *(uint8_t*)0x7fff001fef96 = t299;
    *(uint8_t*)0x7fff001fef95 = t300;
    *(uint8_t*)0x7fff001fef94 = t301;
    *(uint8_t*)0x7fff001fef93 = t302;
    *(uint8_t*)0x7fff001fef92 = t303;
    *(uint8_t*)0x7fff001fef91 = t304;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t305;
    *(uint8_t*)0x7fff001fef9e = t306;
    *(uint8_t*)0x7fff001fef9d = t307;
    *(uint8_t*)0x7fff001fef9c = t308;
    *(uint8_t*)0x7fff001fef9b = t309;
    *(uint8_t*)0x7fff001fef9a = t310;
    *(uint8_t*)0x7fff001fef99 = t311;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t312;
    *(uint8_t*)0x7fff001fefb6 = t313;
    *(uint8_t*)0x7fff001fefb5 = t314;
    *(uint8_t*)0x7fff001fefb4 = t315;
    *(uint8_t*)0x7fff001fefb3 = t316;
    *(uint8_t*)0x7fff001fefb2 = t317;
    *(uint8_t*)0x7fff001fefb1 = t318;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1404420e2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14003a80a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14003a818: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14003a82d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140bb7339: push rbp
    *(uint8_t*)0x7fff001fee37 = t291;
    *(uint8_t*)0x7fff001fee36 = t292;
    *(uint8_t*)0x7fff001fee35 = t293;
    *(uint8_t*)0x7fff001fee34 = t294;
    *(uint8_t*)0x7fff001fee33 = t295;
    *(uint8_t*)0x7fff001fee32 = t296;
    *(uint8_t*)0x7fff001fee31 = t297;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bb734c: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x140bb7365: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb5918f25164fb4ec;

    // 0x140bb7374: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v2839;

    // 0x140bb7385: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x140bb7424: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7c9f822779610b45;

    // 0x140bb7438: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2962;

    // 0x140bb745b: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3007;

    // 0x140bb746e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc13097310187b391;

    // 0x140bb749b: mov dword ptr [rbp - 0x80], edx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140bb74b2: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd32fd50844053cf3;

    // 0x140bb74bd: mov dword ptr [rbp - 0x7c], ecx
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x140bb74e1: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3279;

    // 0x140bb74fa: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t319;
    *(uint8_t*)0x7fff001fed4e = t320;
    *(uint8_t*)0x7fff001fed4d = t321;
    *(uint8_t*)0x7fff001fed4c = t322;
    *(uint8_t*)0x7fff001fed4b = t323;
    *(uint8_t*)0x7fff001fed4a = t324;
    *(uint8_t*)0x7fff001fed49 = t325;
    *(uint64_t*)0x7fff001fed48 = v3309;

    // 0x140bb7509: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t326;
    *(uint8_t*)0x7fff001fed46 = t327;
    *(uint8_t*)0x7fff001fed45 = t328;
    *(uint8_t*)0x7fff001fed44 = t329;
    *(uint8_t*)0x7fff001fed43 = t330;
    *(uint8_t*)0x7fff001fed42 = t331;
    *(uint8_t*)0x7fff001fed41 = t332;
    *(uint64_t*)0x7fff001fed40 = v3328;

    // 0x140bb751d: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v3349;

    // 0x140bb7531: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3369;

    // 0x140bb7543: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t333;
    *(uint8_t*)0x7fff001fed3e = t334;
    *(uint8_t*)0x7fff001fed3d = t335;
    *(uint8_t*)0x7fff001fed3c = t336;
    *(uint8_t*)0x7fff001fed3b = t337;
    *(uint8_t*)0x7fff001fed3a = t338;
    *(uint8_t*)0x7fff001fed39 = t339;
    *(uint64_t*)0x7fff001fed38 = v3390;

    // 0x140bb754e: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3409;

    // 0x140bb755a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t340;
    *(uint8_t*)0x7fff001fed5e = t341;
    *(uint8_t*)0x7fff001fed5d = t342;
    *(uint8_t*)0x7fff001fed5c = t343;
    *(uint8_t*)0x7fff001fed5b = t344;
    *(uint8_t*)0x7fff001fed5a = t345;
    *(uint8_t*)0x7fff001fed59 = t346;
    *(uint64_t*)0x7fff001fed58 = v3422;

    // 0x140bb7566: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3435;

    // 0x140bb756f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t347;
    *(uint8_t*)0x7fff001fedf6 = t348;
    *(uint8_t*)0x7fff001fedf5 = t349;
    *(uint8_t*)0x7fff001fedf4 = t350;
    *(uint8_t*)0x7fff001fedf3 = t351;
    *(uint8_t*)0x7fff001fedf2 = t352;
    *(uint8_t*)0x7fff001fedf1 = t353;
    *(uint64_t*)0x7fff001fedf0 = v3448;

    // 0x140bb757b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t354;
    *(uint8_t*)0x7fff001fee16 = t355;
    *(uint8_t*)0x7fff001fee15 = t356;
    *(uint8_t*)0x7fff001fee14 = t357;
    *(uint8_t*)0x7fff001fee13 = t358;
    *(uint8_t*)0x7fff001fee12 = t359;
    *(uint8_t*)0x7fff001fee11 = t360;
    *(uint64_t*)0x7fff001fee10 = v3461;

    // 0x140bb758f: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3476;

    // 0x140bb759b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t361;
    *(uint8_t*)0x7fff001fed1e = t362;
    *(uint8_t*)0x7fff001fed1d = t363;
    *(uint8_t*)0x7fff001fed1c = t364;
    *(uint8_t*)0x7fff001fed1b = t365;
    *(uint8_t*)0x7fff001fed1a = t366;
    *(uint8_t*)0x7fff001fed19 = t367;
    *(uint64_t*)0x7fff001fed18 = v3489;

    // 0x140bb75aa: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t368;
    *(uint8_t*)0x7fff001feda6 = t369;
    *(uint8_t*)0x7fff001feda5 = t370;
    *(uint8_t*)0x7fff001feda4 = t371;
    *(uint8_t*)0x7fff001feda3 = t372;
    *(uint8_t*)0x7fff001feda2 = t373;
    *(uint8_t*)0x7fff001feda1 = t374;
    *(uint64_t*)0x7fff001feda0 = v3502;

    // 0x140bb75b9: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t375;
    *(uint8_t*)0x7fff001fed26 = t376;
    *(uint8_t*)0x7fff001fed25 = t377;
    *(uint8_t*)0x7fff001fed24 = t378;
    *(uint8_t*)0x7fff001fed23 = t379;
    *(uint8_t*)0x7fff001fed22 = t380;
    *(uint8_t*)0x7fff001fed21 = t381;
    *(uint64_t*)0x7fff001fed20 = v3515;

    // 0x140bb75c4: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3528;

    // 0x140bb75f9: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf5c1030451ec7bf5;

    // 0x140bb760c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf5c1030451ec7bf6;

    // 0x140bb761f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x87812009f8f80d0;

    // 0x140bb7626: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3628;

    // 0x140bb7634: cmp r13, rax
    *(bytes<0>*)<sym> = 0x87812009f8f80cf;

    // 0x140bb763d: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3609;

    // 0x140bb7686: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3271;

    // 0x140bb7691: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3775;

    // 0x140bb76af: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x140bb7741: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3991;

    // 0x140bb779a: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x140bb77e9: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t382;
    *(uint8_t*)0x7fff001fee26 = t383;
    *(uint8_t*)0x7fff001fee25 = t384;
    *(uint8_t*)0x7fff001fee24 = t385;
    *(uint8_t*)0x7fff001fee23 = t386;
    *(uint8_t*)0x7fff001fee22 = t387;
    *(uint8_t*)0x7fff001fee21 = t388;
    *(uint64_t*)0x7fff001fee20 = v4204;

    // 0x140bb780b: cmp rdx, r8
    *(bytes<0>*)<sym> = v4092;

    // 0x140bb781b: cmp r11, r8
    *(bytes<0>*)<sym> = v4160;

    // 0x140bb7836: cmp r14, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t389;

    // 0x140bb783a: adc r12d, r13d
    *(bytes<0>*)<sym> = t390;

    // 0x140bb784d: cmp r14, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb7885: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t391;
    *(uint8_t*)0x7fff001fed6e = t392;
    *(uint8_t*)0x7fff001fed6d = t393;
    *(uint8_t*)0x7fff001fed6c = t394;
    *(uint8_t*)0x7fff001fed6b = t395;
    *(uint8_t*)0x7fff001fed6a = t396;
    *(uint8_t*)0x7fff001fed69 = t397;
    *(uint64_t*)0x7fff001fed68 = v4429;

    // 0x140bb79ca: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t398;
    *(uint8_t*)0x7fff001fed76 = t399;
    *(uint8_t*)0x7fff001fed75 = t400;
    *(uint8_t*)0x7fff001fed74 = t401;
    *(uint8_t*)0x7fff001fed73 = t402;
    *(uint8_t*)0x7fff001fed72 = t403;
    *(uint8_t*)0x7fff001fed71 = t404;
    *(uint64_t*)0x7fff001fed70 = v4844;

    // 0x140bb7a21: cmp r8, rax
    *(bytes<0>*)<sym> = t405;

    // 0x140bb7a53: and r9d, ebx
    *(bytes<0>*)<sym> = t406;

    // 0x140bb7a59: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t407;
    *(uint8_t*)0x7fff001fee26 = t408;
    *(uint8_t*)0x7fff001fee25 = t409;
    *(uint8_t*)0x7fff001fee24 = t410;
    *(uint8_t*)0x7fff001fee23 = t411;
    *(uint8_t*)0x7fff001fee22 = t412;
    *(uint8_t*)0x7fff001fee21 = t413;
    *(uint64_t*)0x7fff001fee20 = v5010;

    // 0x140bb7aec: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5185;

    // 0x140bb7b4c: mov qword ptr [rcx + r13], rsi
    *(uint8_t*)0x7fff001ff00f = t414;
    *(uint8_t*)0x7fff001ff00e = t415;
    *(uint8_t*)0x7fff001ff00d = t416;
    *(uint8_t*)0x7fff001ff00c = t417;
    *(uint8_t*)0x7fff001ff00b = t418;
    *(uint8_t*)0x7fff001ff00a = t419;
    *(uint8_t*)0x7fff001ff009 = t420;
    *(uint64_t*)0x7fff001ff008 = v4596;

    // 0x140bb7b69: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4e3c0703b5ed946f;

    // 0x140bb7b7c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5330;

    // 0x140bb7baf: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v5401;

    // 0x140bb7c9a: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v5471;

    // 0x140bb7cf0: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5762;

    // 0x140bb7d32: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v5841;

    // 0x140bb7d40: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v5872;

    // 0x140bb7dd2: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v5228;

    // 0x140bb7e6d: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v6225;

    // 0x140bb7ef8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t421;
    *(uint8_t*)0x7fff001fee1e = t422;
    *(uint8_t*)0x7fff001fee1d = t423;
    *(uint8_t*)0x7fff001fee1c = t424;
    *(uint8_t*)0x7fff001fee1b = t425;
    *(uint8_t*)0x7fff001fee1a = t426;
    *(uint8_t*)0x7fff001fee19 = t427;
    *(uint64_t*)0x7fff001fee18 = v6411;

    // 0x140bb7f87: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v6609;

    // 0x140bb7fa8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t428;
    *(uint8_t*)0x7fff001fedde = t429;
    *(uint8_t*)0x7fff001feddd = t430;
    *(uint8_t*)0x7fff001feddc = t431;
    *(uint8_t*)0x7fff001feddb = t432;
    *(uint8_t*)0x7fff001fedda = t433;
    *(uint8_t*)0x7fff001fedd9 = t434;
    *(uint64_t*)0x7fff001fedd8 = v6680;

    // 0x140bb7fdb: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v6314;

    // 0x140bb7fe6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t435;
    *(uint8_t*)0x7fff001fedce = t436;
    *(uint8_t*)0x7fff001fedcd = t437;
    *(uint8_t*)0x7fff001fedcc = t438;
    *(uint8_t*)0x7fff001fedcb = t439;
    *(uint8_t*)0x7fff001fedca = t440;
    *(uint8_t*)0x7fff001fedc9 = t441;
    *(uint64_t*)0x7fff001fedc8 = v6758;

    // 0x140bb8009: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v6810;

    // 0x140bb8033: or eax, r15d
    *(bytes<0>*)<sym> = t442;

    // 0x140bb8036: lea ebx, [r9 + r15]
    *(bytes<0>*)<sym> = t442;

    // 0x140bb8049: and esi, edx
    *(bytes<0>*)<sym> = t443;

    // 0x140bb8061: lea edi, [rax + rcx]
    *(bytes<0>*)<sym> = t444;

    // 0x140bb8064: or eax, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x140bb8069: cmp r12d, esi
    *(bytes<0>*)<sym> = t445;

    // 0x140bb8073: cmp ebx, esi
    *(bytes<0>*)<sym> = t445;

    // 0x140bb8079: add edi, r14d
    *(bytes<0>*)<sym> = t446;

    // 0x140bb807e: and esi, edx
    *(bytes<0>*)<sym> = t447;

    // 0x140bb8080: sub edi, eax
    *(bytes<0>*)<sym> = t448;

    // 0x140bb8082: sub edi, r12d
    *(bytes<0>*)<sym> = t449;

    // 0x140bb8085: and edx, edi
    *(bytes<0>*)<sym> = t450;

    // 0x140bb809c: cmp r9d, esi
    *(bytes<0>*)<sym> = t451;

    // 0x140bb80a3: add ecx, r14d
    *(bytes<0>*)<sym> = t452;

    // 0x140bb80a6: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t453;

    // 0x140bb80b5: cmp edx, esi
    *(bytes<0>*)<sym> = t454;

    // 0x140bb80c2: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t455;
    *(uint8_t*)0x7fff001fee46 = t456;
    *(uint8_t*)0x7fff001fee45 = t457;
    *(uint8_t*)0x7fff001fee44 = t458;
    *(uint8_t*)0x7fff001fee43 = t459;
    *(uint8_t*)0x7fff001fee42 = t460;
    *(uint8_t*)0x7fff001fee41 = t461;
    *(uint64_t*)0x7fff001fee40 = v7112;

    // 0x140bb80c5: mov qword ptr [rcx + 8], r13
    *(uint8_t*)0x7fff001fee4f = t462;
    *(uint8_t*)0x7fff001fee4e = t463;
    *(uint8_t*)0x7fff001fee4d = t464;
    *(uint8_t*)0x7fff001fee4c = t465;
    *(uint8_t*)0x7fff001fee4b = t466;
    *(uint8_t*)0x7fff001fee4a = t467;
    *(uint8_t*)0x7fff001fee49 = t468;
    *(uint64_t*)0x7fff001fee48 = v6651;

    // 0x140bb80cd: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t469;
    *(uint8_t*)0x7fff001fee76 = t470;
    *(uint8_t*)0x7fff001fee75 = t471;
    *(uint8_t*)0x7fff001fee74 = t472;
    *(uint8_t*)0x7fff001fee73 = t473;
    *(uint8_t*)0x7fff001fee72 = t474;
    *(uint8_t*)0x7fff001fee71 = t475;
    *(uint64_t*)0x7fff001fee70 = v7136;

    // 0x140bb80d1: mov qword ptr [rcx + 0x48], r8
    *(uint64_t*)0x7fff001fee88 = v6841;

    // 0x140bb80db: add eax, r12d
    *(bytes<0>*)<sym> = t476;

    // 0x140bb80de: neg eax
    *(bytes<0>*)<sym> = t477;

    // 0x140bb80e0: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t478;

    // 0x140bb8107: movzx eax, r11b
    *(bytes<0>*)<sym> = t479;
    *(bytes<0>*)<sym> = t480;

    // 0x140bb8141: mov qword ptr [r13 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t481;
    *(uint8_t*)0x7fff001fef2e = t482;
    *(uint8_t*)0x7fff001fef2d = t483;
    *(uint8_t*)0x7fff001fef2c = t484;
    *(uint8_t*)0x7fff001fef2b = t485;
    *(uint8_t*)0x7fff001fef2a = t486;
    *(uint8_t*)0x7fff001fef29 = t487;
    *(uint64_t*)0x7fff001fef28 = v7309;

    // 0x140bb8173: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t488;
    *(uint8_t*)0x7fff001fef36 = t489;
    *(uint8_t*)0x7fff001fef35 = t490;
    *(uint8_t*)0x7fff001fef34 = t491;
    *(uint8_t*)0x7fff001fef33 = t492;
    *(uint8_t*)0x7fff001fef32 = t493;
    *(uint8_t*)0x7fff001fef31 = t494;
    *(uint64_t*)0x7fff001fef30 = v7374;

    // 0x140bb8210: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t495;
    *(uint8_t*)0x7fff001fefb6 = t496;
    *(uint8_t*)0x7fff001fefb5 = t497;
    *(uint8_t*)0x7fff001fefb4 = t498;
    *(uint8_t*)0x7fff001fefb3 = t499;
    *(uint8_t*)0x7fff001fefb2 = t500;
    *(uint8_t*)0x7fff001fefb1 = t501;
    *(uint64_t*)0x7fff001fefb0 = v7609;

    // 0x140bb8287: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t502;
    *(uint8_t*)0x7fff001fefde = t503;
    *(uint8_t*)0x7fff001fefdd = t504;
    *(uint8_t*)0x7fff001fefdc = t505;
    *(uint8_t*)0x7fff001fefdb = t506;
    *(uint8_t*)0x7fff001fefda = t507;
    *(uint8_t*)0x7fff001fefd9 = t508;
    *(uint64_t*)0x7fff001fefd8 = v7726;

    // 0x14023dc1b: push r14
    *(uint8_t*)0x7fff001feff7 = t509;
    *(uint8_t*)0x7fff001feff6 = t510;
    *(uint8_t*)0x7fff001feff5 = t511;
    *(uint8_t*)0x7fff001feff4 = t512;
    *(uint8_t*)0x7fff001feff3 = t513;
    *(uint8_t*)0x7fff001feff2 = t514;
    *(uint8_t*)0x7fff001feff1 = t515;
    *(uint64_t*)0x7fff001feff0 = v7975;

    // 0x14023dc1d: push rsi
    *(uint8_t*)0x7fff001fefef = t516;
    *(uint8_t*)0x7fff001fefee = t517;
    *(uint8_t*)0x7fff001fefed = t518;
    *(uint8_t*)0x7fff001fefec = t519;
    *(uint8_t*)0x7fff001fefeb = t520;
    *(uint8_t*)0x7fff001fefea = t521;
    *(uint8_t*)0x7fff001fefe9 = t522;
    *(uint64_t*)0x7fff001fefe8 = v7983;

    // 0x14023dc1e: push rdi
    *(uint8_t*)0x7fff001fefe7 = t523;
    *(uint8_t*)0x7fff001fefe6 = t524;
    *(uint8_t*)0x7fff001fefe5 = t525;
    *(uint8_t*)0x7fff001fefe4 = t526;
    *(uint8_t*)0x7fff001fefe3 = t527;
    *(uint8_t*)0x7fff001fefe2 = t528;
    *(uint8_t*)0x7fff001fefe1 = t529;
    *(uint64_t*)0x7fff001fefe0 = v8015;

    // 0x14023dc1f: push rbx
    *(uint8_t*)0x7fff001fefdf = t530;
    *(uint8_t*)0x7fff001fefde = t531;
    *(uint8_t*)0x7fff001fefdd = t532;
    *(uint8_t*)0x7fff001fefdc = t533;
    *(uint8_t*)0x7fff001fefdb = t534;
    *(uint8_t*)0x7fff001fefda = t535;
    *(uint8_t*)0x7fff001fefd9 = t536;
    *(uint64_t*)0x7fff001fefd8 = v8013;

    // 0x14023dc4c: test rsi, rsi
    *(bytes<0>*)<sym> = v8099;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t537;
    *(uint8_t*)0x7fff001fee4e = t538;
    *(uint8_t*)0x7fff001fee4d = t539;
    *(uint8_t*)0x7fff001fee4c = t540;
    *(uint8_t*)0x7fff001fee4b = t541;
    *(uint8_t*)0x7fff001fee4a = t542;
    *(uint8_t*)0x7fff001fee49 = t543;
    *(uint64_t*)0x7fff001fee48 = v8118;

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
    *(uint8_t*)0x7fff001fee77 = t544;
    *(uint8_t*)0x7fff001fee76 = t545;
    *(uint8_t*)0x7fff001fee75 = t546;
    *(uint8_t*)0x7fff001fee74 = t547;
    *(uint8_t*)0x7fff001fee73 = t548;
    *(uint8_t*)0x7fff001fee72 = t549;
    *(uint8_t*)0x7fff001fee71 = t550;
    *(uint64_t*)0x7fff001fee70 = v7969;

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
    *(uint64_t*)0x7fff001fee88 = v7973;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t551;
    *(uint8_t*)0x7fff001fee96 = t552;
    *(uint8_t*)0x7fff001fee95 = t553;
    *(uint8_t*)0x7fff001fee94 = t554;
    *(uint8_t*)0x7fff001fee93 = t555;
    *(uint8_t*)0x7fff001fee92 = t556;
    *(uint8_t*)0x7fff001fee91 = t557;
    *(uint64_t*)0x7fff001fee90 = v8160;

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
    *(uint8_t*)0x7fff001feecf = t558;
    *(uint8_t*)0x7fff001feece = t559;
    *(uint8_t*)0x7fff001feecd = t560;
    *(uint8_t*)0x7fff001feecc = t561;
    *(uint8_t*)0x7fff001feecb = t562;
    *(uint8_t*)0x7fff001feeca = t563;
    *(uint8_t*)0x7fff001feec9 = t564;
    *(uint64_t*)0x7fff001feec8 = v8157;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8101;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v8372;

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
    *(uint64_t*)0x7fff001fee30 = v8386;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8420;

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
    *(uint8_t*)0x7fff001fee2d = 0xaf;
    *(uint8_t*)0x7fff001fee2c = 0xd7;
    *(uint8_t*)0x7fff001fee2b = 0xed;
    *(uint8_t*)0x7fff001fee2a = 0x55;
    *(uint8_t*)0x7fff001fee29 = 0x8c;
    *(uint64_t*)0x7fff001fee28 = v8433;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t565;
    *(uint8_t*)0x7fff001fee26 = t566;
    *(uint8_t*)0x7fff001fee25 = t567;
    *(uint8_t*)0x7fff001fee24 = t568;
    *(uint8_t*)0x7fff001fee23 = t569;
    *(uint8_t*)0x7fff001fee22 = t570;
    *(uint8_t*)0x7fff001fee21 = t571;
    *(uint64_t*)0x7fff001fee20 = v8151;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v8495;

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
    *(uint8_t*)0x7fff001fef2f = t572;
    *(uint8_t*)0x7fff001fef2e = t573;
    *(uint8_t*)0x7fff001fef2d = t574;
    *(uint8_t*)0x7fff001fef2c = t575;
    *(uint8_t*)0x7fff001fef2b = t576;
    *(uint8_t*)0x7fff001fef2a = t577;
    *(uint8_t*)0x7fff001fef29 = t578;
    *(uint64_t*)0x7fff001fef28 = v7993;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v8511;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t579;
    *(uint8_t*)0x7fff001fef3e = t580;
    *(uint8_t*)0x7fff001fef3d = t581;
    *(uint8_t*)0x7fff001fef3c = t582;
    *(uint8_t*)0x7fff001fef3b = t583;
    *(uint8_t*)0x7fff001fef3a = t584;
    *(uint8_t*)0x7fff001fef39 = t585;
    *(uint64_t*)0x7fff001fef38 = v7997;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t586;
    *(uint8_t*)0x7fff001fef46 = t587;
    *(uint8_t*)0x7fff001fef45 = t588;
    *(uint8_t*)0x7fff001fef44 = t589;
    *(uint8_t*)0x7fff001fef43 = t590;
    *(uint8_t*)0x7fff001fef42 = t591;
    *(uint8_t*)0x7fff001fef41 = t592;
    *(uint64_t*)0x7fff001fef40 = v7999;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8001;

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
    *(uint8_t*)0x7fff001fef67 = t593;
    *(uint8_t*)0x7fff001fef66 = t594;
    *(uint8_t*)0x7fff001fef65 = t595;
    *(uint8_t*)0x7fff001fef64 = t596;
    *(uint8_t*)0x7fff001fef63 = t597;
    *(uint8_t*)0x7fff001fef62 = t598;
    *(uint8_t*)0x7fff001fef61 = t599;
    *(uint64_t*)0x7fff001fef60 = v8005;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8007;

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
    *(uint8_t*)0x7fff001fef97 = t600;
    *(uint8_t*)0x7fff001fef96 = t601;
    *(uint8_t*)0x7fff001fef95 = t602;
    *(uint8_t*)0x7fff001fef94 = t603;
    *(uint8_t*)0x7fff001fef93 = t604;
    *(uint8_t*)0x7fff001fef92 = t605;
    *(uint8_t*)0x7fff001fef91 = t606;
    *(uint64_t*)0x7fff001fef90 = v8508;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t607;
    *(uint8_t*)0x7fff001fef9e = t608;
    *(uint8_t*)0x7fff001fef9d = t609;
    *(uint8_t*)0x7fff001fef9c = t610;
    *(uint8_t*)0x7fff001fef9b = t611;
    *(uint8_t*)0x7fff001fef9a = t612;
    *(uint8_t*)0x7fff001fef99 = t613;
    *(uint64_t*)0x7fff001fef98 = v8154;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t614;
    *(uint8_t*)0x7fff001fefb6 = t615;
    *(uint8_t*)0x7fff001fefb5 = t616;
    *(uint8_t*)0x7fff001fefb4 = t617;
    *(uint8_t*)0x7fff001fefb3 = t618;
    *(uint8_t*)0x7fff001fefb2 = t619;
    *(uint8_t*)0x7fff001fefb1 = t620;
    *(uint64_t*)0x7fff001fefb0 = v8103;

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

    // 0x1403a6e6e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8782;

    // 0x1426ae294: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8815;

    // 0x1426ae2a5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8836;

    // 0x142993ede: push rbp
    *(uint8_t*)0x7fff001fee37 = t593;
    *(uint8_t*)0x7fff001fee36 = t594;
    *(uint8_t*)0x7fff001fee35 = t595;
    *(uint8_t*)0x7fff001fee34 = t596;
    *(uint8_t*)0x7fff001fee33 = t597;
    *(uint8_t*)0x7fff001fee32 = t598;
    *(uint8_t*)0x7fff001fee31 = t599;
    *(uint64_t*)0x7fff001fee30 = v8005;

    // 0x142993f2d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xece120194c6bcbf1;

    // 0x142993f33: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x142993f42: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xece120194c6bcbf2;

    // 0x142993f56: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd875030d9a8fa08;

    // 0x142993f6a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd875030d9a8fa07;

    // 0x142993f70: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142993f86: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v8897;

    // 0x142993f90: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v9048;

    // 0x142993fa1: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v9069;

    // 0x142993fb2: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xea;
    *(uint8_t*)0x7fff001fed2e = 0x66;
    *(uint8_t*)0x7fff001fed2d = 0xf4;
    *(uint8_t*)0x7fff001fed2c = 0x26;
    *(uint8_t*)0x7fff001fed2b = 0x37;
    *(uint8_t*)0x7fff001fed2a = 0x56;
    *(uint8_t*)0x7fff001fed29 = 0xd4;
    *(uint64_t*)0x7fff001fed28 = v9089;

    // 0x142993fc1: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t621;
    *(uint8_t*)0x7fff001fed26 = t622;
    *(uint8_t*)0x7fff001fed25 = t623;
    *(uint8_t*)0x7fff001fed24 = t624;
    *(uint8_t*)0x7fff001fed23 = t625;
    *(uint8_t*)0x7fff001fed22 = t626;
    *(uint8_t*)0x7fff001fed21 = t627;
    *(uint64_t*)0x7fff001fed20 = v9110;

    // 0x142993fe1: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xca26714b5b5f6994;

    // 0x142993ff9: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t628;
    *(uint8_t*)0x7fff001fedb6 = t629;
    *(uint8_t*)0x7fff001fedb5 = t630;
    *(uint8_t*)0x7fff001fedb4 = t631;
    *(uint8_t*)0x7fff001fedb3 = t632;
    *(uint8_t*)0x7fff001fedb2 = t633;
    *(uint8_t*)0x7fff001fedb1 = t634;
    *(uint64_t*)0x7fff001fedb0 = v9159;

    // 0x142994018: mov edx, ebx
    *(bytes<0>*)<sym> = t635;

    // 0x14299402d: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t636;
    *(uint8_t*)0x7fff001fee0e = t637;
    *(uint8_t*)0x7fff001fee0d = t638;
    *(uint8_t*)0x7fff001fee0c = t639;
    *(uint8_t*)0x7fff001fee0b = t640;
    *(uint8_t*)0x7fff001fee0a = t641;
    *(uint8_t*)0x7fff001fee09 = t642;
    *(uint64_t*)0x7fff001fee08 = v9242;

    // 0x142994078: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v9019;

    // 0x1429940b1: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v8994;

    // 0x142994100: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v9157;

    // 0x14299410b: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v9519;

    // 0x142994112: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v8778;

    // 0x142994120: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x8a;
    *(uint8_t*)0x7fff001fed9e = 0x95;
    *(uint8_t*)0x7fff001fed9d = 0x3;
    *(uint8_t*)0x7fff001fed9c = 0x1c;
    *(uint8_t*)0x7fff001fed9b = 0xe;
    *(uint8_t*)0x7fff001fed9a = 0xe8;
    *(uint8_t*)0x7fff001fed99 = 0xb0;
    *(uint64_t*)0x7fff001fed98 = v8899;

    // 0x142994159: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xff;
    *(uint8_t*)0x7fff001fedc6 = 0x51;
    *(uint8_t*)0x7fff001fedc5 = 0xaf;
    *(uint8_t*)0x7fff001fedc4 = 0xd7;
    *(uint8_t*)0x7fff001fedc3 = 0xed;
    *(uint8_t*)0x7fff001fedc2 = 0x55;
    *(uint8_t*)0x7fff001fedc1 = 0x8c;
    *(uint64_t*)0x7fff001fedc0 = v9600;

    // 0x142994171: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x33;
    *(uint8_t*)0x7fff001fede1 = 0x7b;
    *(uint64_t*)0x7fff001fede0 = v9640;

    // 0x14299417c: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v9667;

    // 0x142994184: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v9682;

    // 0x14299419d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9710;

    // 0x142994200: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x49b224;

    // 0x142994210: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xffb0ffe8;

    // 0x142994217: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x27a36c;

    // 0x14299426d: cmp qword ptr [rbp - 0x58], r11
    *(bytes<0>*)<sym> = 0x1ccb5d40000000;

    // 0x142994274: cmp rsi, r11
    *(bytes<0>*)<sym> = 0xeb3c64a0000000;

    // 0x142994292: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0xffffc000;

    // 0x1429942a9: cmp r13d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x104684b;

    // 0x1429942bb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xa2;
    *(uint8_t*)0x7fff001fedde = 0xe7;
    *(uint8_t*)0x7fff001feddd = 0x8b;
    *(uint8_t*)0x7fff001feddc = 0x68;
    *(uint8_t*)0x7fff001feddb = 0x65;
    *(uint8_t*)0x7fff001fedda = 0x7a;
    *(uint8_t*)0x7fff001fedd9 = 0x6c;
    *(uint64_t*)0x7fff001fedd8 = v10180;

    // 0x1429942c3: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t643;
    *(uint8_t*)0x7fff001fed5e = t644;
    *(uint8_t*)0x7fff001fed5d = t645;
    *(uint8_t*)0x7fff001fed5c = t646;
    *(uint8_t*)0x7fff001fed5b = t647;
    *(uint8_t*)0x7fff001fed5a = t648;
    *(uint8_t*)0x7fff001fed59 = t649;
    *(uint64_t*)0x7fff001fed58 = v10193;

    // 0x1429942ce: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t650;
    *(uint8_t*)0x7fff001fee1e = t651;
    *(uint8_t*)0x7fff001fee1d = t652;
    *(uint8_t*)0x7fff001fee1c = t653;
    *(uint8_t*)0x7fff001fee1b = t654;
    *(uint8_t*)0x7fff001fee1a = t655;
    *(uint8_t*)0x7fff001fee19 = t656;
    *(uint64_t*)0x7fff001fee18 = v10206;

    // 0x1429942dd: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t657;
    *(uint8_t*)0x7fff001fed46 = t658;
    *(uint8_t*)0x7fff001fed45 = t659;
    *(uint8_t*)0x7fff001fed44 = t660;
    *(uint8_t*)0x7fff001fed43 = t661;
    *(uint8_t*)0x7fff001fed42 = t662;
    *(uint8_t*)0x7fff001fed41 = t663;
    *(uint64_t*)0x7fff001fed40 = v10221;

    // 0x1429942eb: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t664;
    *(uint8_t*)0x7fff001fed4e = t665;
    *(uint8_t*)0x7fff001fed4d = t666;
    *(uint8_t*)0x7fff001fed4c = t667;
    *(uint8_t*)0x7fff001fed4b = t668;
    *(uint8_t*)0x7fff001fed4a = t669;
    *(uint8_t*)0x7fff001fed49 = t670;
    *(uint64_t*)0x7fff001fed48 = v10234;

    // 0x1429942f9: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t671;
    *(uint8_t*)0x7fff001fed36 = t672;
    *(uint8_t*)0x7fff001fed35 = t673;
    *(uint8_t*)0x7fff001fed34 = t674;
    *(uint8_t*)0x7fff001fed33 = t675;
    *(uint8_t*)0x7fff001fed32 = t676;
    *(uint8_t*)0x7fff001fed31 = t677;
    *(uint64_t*)0x7fff001fed30 = v10247;

    // 0x142994312: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10264;

    // 0x14299432b: movups xmmword ptr [rsi + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14299434b: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x60;
    *(uint8_t*)0x7fff001fed3e = 0xc2;
    *(uint8_t*)0x7fff001fed3d = 0x9b;
    *(uint8_t*)0x7fff001fed3c = 0xb4;
    *(uint8_t*)0x7fff001fed3b = 0xde;
    *(uint8_t*)0x7fff001fed3a = 0xc0;
    *(uint8_t*)0x7fff001fed39 = 0x3b;
    *(uint64_t*)0x7fff001fed38 = v10340;

    // 0x14299445b: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x58;
    *(uint8_t*)0x7fff001fedd6 = 0x9;
    *(uint8_t*)0x7fff001fedd5 = 0x50;
    *(uint8_t*)0x7fff001fedd4 = 0x42;
    *(uint8_t*)0x7fff001fedd3 = 0x61;
    *(uint8_t*)0x7fff001fedd2 = 0x2f;
    *(uint8_t*)0x7fff001fedd1 = 0x5b;
    *(uint64_t*)0x7fff001fedd0 = v10654;

    // 0x1429944ad: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc0987a8843c71e05;

    // 0x1429944ed: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10821;

    // 0x142994591: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11011;

    // 0x1429945a9: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0x6b;
    *(uint8_t*)0x7fff001fed6d = 0x3a;
    *(uint8_t*)0x7fff001fed6c = 0xdf;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xbe;
    *(uint64_t*)0x7fff001fed68 = v11043;

    // 0x1429945f7: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x5a;
    *(uint8_t*)0x7fff001fed86 = 0xdb;
    *(uint8_t*)0x7fff001fed85 = 0x50;
    *(uint8_t*)0x7fff001fed84 = 0xc3;
    *(uint8_t*)0x7fff001fed83 = 0x9e;
    *(uint8_t*)0x7fff001fed82 = 0xcc;
    *(uint8_t*)0x7fff001fed81 = 0xd0;
    *(uint64_t*)0x7fff001fed80 = v11139;

    // 0x142994635: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11207;

    // 0x142994643: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x20;
    *(uint8_t*)0x7fff001fed66 = 0xe1;
    *(uint8_t*)0x7fff001fed65 = 0x52;
    *(uint8_t*)0x7fff001fed64 = 0x61;
    *(uint8_t*)0x7fff001fed63 = 0x54;
    *(uint8_t*)0x7fff001fed62 = 0x2a;
    *(uint8_t*)0x7fff001fed61 = 0x18;
    *(uint64_t*)0x7fff001fed60 = v11236;

    // 0x142994724: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11500;

    // 0x14299472f: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0xeb;
    *(uint8_t*)0x7fff001fed76 = 0xfe;
    *(uint8_t*)0x7fff001fed75 = 0xdf;
    *(uint8_t*)0x7fff001fed74 = 0xa7;
    *(uint8_t*)0x7fff001fed73 = 0xc7;
    *(uint8_t*)0x7fff001fed72 = 0x5b;
    *(uint8_t*)0x7fff001fed71 = 0xf9;
    *(uint64_t*)0x7fff001fed70 = v11517;

    // 0x142994749: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11167;

    // 0x142994776: mov qword ptr [rcx + r13], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10448;

    // 0x142994793: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x7c;
    *(uint8_t*)0x7fff001fed8e = 0xdb;
    *(uint8_t*)0x7fff001fed8d = 0xda;
    *(uint8_t*)0x7fff001fed8c = 0x16;
    *(uint8_t*)0x7fff001fed8b = 0x68;
    *(uint8_t*)0x7fff001fed8a = 0x75;
    *(uint8_t*)0x7fff001fed89 = 0x2d;
    *(uint64_t*)0x7fff001fed88 = v11632;

    // 0x1429947aa: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11656;

    // 0x1429947da: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x5b;
    *(uint8_t*)0x7fff001fed7e = 0x24;
    *(uint8_t*)0x7fff001fed7d = 0xe1;
    *(uint8_t*)0x7fff001fed7c = 0x24;
    *(uint8_t*)0x7fff001fed7b = 0xa4;
    *(uint8_t*)0x7fff001fed7a = 0xd2;
    *(uint8_t*)0x7fff001fed79 = 0xfb;
    *(uint64_t*)0x7fff001fed78 = v11725;

    // 0x1429948c8: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11995;

    // 0x142994913: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb3702edf63ecdc48;

    // 0x14299497a: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12109;

    // 0x142994991: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x66;
    *(uint8_t*)0x7fff001fee06 = 0xf3;
    *(uint8_t*)0x7fff001fee05 = 0xb4;
    *(uint8_t*)0x7fff001fee04 = 0xba;
    *(uint8_t*)0x7fff001fee03 = 0x64;
    *(uint8_t*)0x7fff001fee02 = 0x32;
    *(uint8_t*)0x7fff001fee01 = 0xe5;
    *(uint64_t*)0x7fff001fee00 = v12252;

    // 0x142994a74: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12566;

    // 0x142994ad4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t678;
    *(uint8_t*)0x7fff001fee1e = t679;
    *(uint8_t*)0x7fff001fee1d = t680;
    *(uint8_t*)0x7fff001fee1c = t681;
    *(uint8_t*)0x7fff001fee1b = t682;
    *(uint8_t*)0x7fff001fee1a = t683;
    *(uint8_t*)0x7fff001fee19 = t684;
    *(uint64_t*)0x7fff001fee18 = v12687;

    // 0x142994b1c: or eax, edx
    *(bytes<0>*)<sym> = t685;

    // 0x142994b1e: cmp rdi, rcx
    *(bytes<0>*)<sym> = v12733;

    // 0x142994b21: adc r14d, edx
    *(bytes<0>*)<sym> = t686;

    // 0x142994b27: cmp rdi, r13
    *(bytes<0>*)<sym> = v12733;

    // 0x142994b2a: sbb r14d, eax
    *(bytes<0>*)<sym> = t687;

    // 0x142994bfa: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = 0x66;
    *(uint8_t*)0x7fff001fee46 = 0xf3;
    *(uint8_t*)0x7fff001fee45 = 0xb4;
    *(uint8_t*)0x7fff001fee44 = 0xba;
    *(uint8_t*)0x7fff001fee43 = 0x64;
    *(uint8_t*)0x7fff001fee42 = 0x32;
    *(uint8_t*)0x7fff001fee41 = 0xe5;
    *(uint64_t*)0x7fff001fee40 = v13028;

    // 0x142994c02: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v13041;

    // 0x142994c0b: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t688;
    *(uint8_t*)0x7fff001fee76 = t689;
    *(uint8_t*)0x7fff001fee75 = t690;
    *(uint8_t*)0x7fff001fee74 = t691;
    *(uint8_t*)0x7fff001fee73 = t692;
    *(uint8_t*)0x7fff001fee72 = t693;
    *(uint8_t*)0x7fff001fee71 = t694;
    *(uint64_t*)0x7fff001fee70 = v13054;

    // 0x142994c10: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t695;
    *(uint8_t*)0x7fff001fef2e = t696;
    *(uint8_t*)0x7fff001fef2d = t697;
    *(uint8_t*)0x7fff001fef2c = t698;
    *(uint8_t*)0x7fff001fef2b = t699;
    *(uint8_t*)0x7fff001fef2a = t700;
    *(uint8_t*)0x7fff001fef29 = t701;
    *(uint64_t*)0x7fff001fef28 = v12928;

    // 0x142994c18: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0xff;
    *(uint8_t*)0x7fff001fef36 = 0x51;
    *(uint8_t*)0x7fff001fef35 = 0xaf;
    *(uint8_t*)0x7fff001fef34 = 0xd7;
    *(uint8_t*)0x7fff001fef33 = 0xed;
    *(uint8_t*)0x7fff001fef32 = 0x55;
    *(uint8_t*)0x7fff001fef31 = 0x8c;
    *(uint64_t*)0x7fff001fef30 = v12986;

    // 0x142994c34: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t702;
    *(uint8_t*)0x7fff001fef66 = t703;
    *(uint8_t*)0x7fff001fef65 = t704;
    *(uint8_t*)0x7fff001fef64 = t705;
    *(uint8_t*)0x7fff001fef63 = t706;
    *(uint8_t*)0x7fff001fef62 = t707;
    *(uint8_t*)0x7fff001fef61 = t708;
    *(uint64_t*)0x7fff001fef60 = v13118;

    // 0x142994c4d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13151;

    // 0x142994cc0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v13278;

    // 0x1403c5e5d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x5e;
    *(uint64_t*)0x7fff001fee38 = 0x1403c5e62;

    // 0x1403c5e6a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x5e;
    *(uint64_t*)0x7fff001feff8 = 0x1403c5e6e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t709;
    *(uint8_t*)0x7fff001feff6 = t710;
    *(uint8_t*)0x7fff001feff5 = t711;
    *(uint8_t*)0x7fff001feff4 = t712;
    *(uint8_t*)0x7fff001feff3 = t713;
    *(uint8_t*)0x7fff001feff2 = t714;
    *(uint8_t*)0x7fff001feff1 = t715;
    *(uint64_t*)0x7fff001feff0 = v13555;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t716;
    *(uint8_t*)0x7fff001fefee = t717;
    *(uint8_t*)0x7fff001fefed = t718;
    *(uint8_t*)0x7fff001fefec = t719;
    *(uint8_t*)0x7fff001fefeb = t720;
    *(uint8_t*)0x7fff001fefea = t721;
    *(uint8_t*)0x7fff001fefe9 = t722;
    *(uint64_t*)0x7fff001fefe8 = v13563;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t723;
    *(uint8_t*)0x7fff001fefe6 = t724;
    *(uint8_t*)0x7fff001fefe5 = t725;
    *(uint8_t*)0x7fff001fefe4 = t726;
    *(uint8_t*)0x7fff001fefe3 = t727;
    *(uint8_t*)0x7fff001fefe2 = t728;
    *(uint8_t*)0x7fff001fefe1 = t729;
    *(uint64_t*)0x7fff001fefe0 = v13595;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t730;
    *(uint8_t*)0x7fff001fefde = t731;
    *(uint8_t*)0x7fff001fefdd = t732;
    *(uint8_t*)0x7fff001fefdc = t733;
    *(uint8_t*)0x7fff001fefdb = t734;
    *(uint8_t*)0x7fff001fefda = t735;
    *(uint8_t*)0x7fff001fefd9 = t736;
    *(uint64_t*)0x7fff001fefd8 = v13593;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;
```
