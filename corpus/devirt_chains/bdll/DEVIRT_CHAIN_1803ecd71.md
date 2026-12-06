# Devirtualized pseudocode — chain bdll_1803ecd71

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ecd71` |
| seed | `0xf030369f8a5da0a` |
| insns_emulated | `4000` |
| expected_insns | `1752` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9d67787219679581` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1681 |
| raw mem_writes | 5884 |
| stmts after lifting | 3414 |
| constant-only writes before fold | 2026 |
| constant-only writes after fold  | 2026 |
| byte-stores coalesced | 162 |
| stmts killed by DCE | 1315 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.89 |

## Final register state (meta.final_regs)

```
   rax = 0xb9eac30525931914
   rcx = 0xc5b0a714d3deb7f3
   rdx = 0x4
   r12 = 0x0
   r13 = 0x35e3022818320da5
   rsp = 0x7fff001fef48
   rip = 0x9d67787219679583
```

## CSE common sub-expressions

```
    t1 = (v3286 * v3010)
    t2 = zext<?>(v3292)
    t3 = zext<?>(v3295)
    t4 = (v3321 >> 0x18)
    t5 = concat(0x0, (((~(v3363) & ~(v3367)) == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v3371)
    t7 = (v3374 << 0x18)
    t8 = (v3296 | v3384)
    t9 = zext<?>(v3398)
   t10 = (v3415 >> 0x30)
   t11 = zext<?>(v3435)
   t12 = concat(0x0, (((~(v3453) & ~(v3457)) == 1) ? 0x1 : 0x0))
   t13 = concat(0x0, ((v3473 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3477)
   t15 = zext<?>(v3485)
   t16 = zext<?>(v3493)
   t17 = (v3494 << 0x30)
   t18 = (v3391 & v3509)
   t19 = (v3511 - v3518)
   t20 = (v3520 + v3502)
   t21 = zext<?>(v4383)
   t22 = zext<?>(v4386)
   t23 = concat(0x0, (((~(v4423) & ~(v4427)) == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v4433)
   t25 = zext<?>(v4452)
   t26 = (v4442 << 0x18)
   t27 = (v4387 | v4460)
   t28 = zext<?>(v4483)
   t29 = concat(0x0, (((~(v4501) & ~(v4505)) == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, ((v4521 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v4525)
   t32 = zext<?>(v4533)
   t33 = zext<?>(v4541)
   t34 = (v4467 & v4550)
   t35 = (v4542 << 0x30)
   t36 = (v4552 - v4359)
   t37 = (v4566 + v4559)
   t38 = (v4582 * v3023)
   t39 = zext<?>(v4619)
   t40 = zext<?>(v4662)
   t41 = zext<?>(v4670)
   t42 = zext<?>(v4696)
   t43 = zext<?>(v4712)
   t44 = concat(0x0, (((~(v4746) & ~(v4750)) == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v4771)
   t46 = zext<?>(v4782)
   t47 = zext<?>(v4806)
   t48 = zext<?>(v4814)
   t49 = zext<?>(v4822)
   t50 = zext<?>(v4837)
   t51 = zext<?>(v4840)
   t52 = concat(0x0, (((~(v4857) & ~(v4861)) == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4865)
   t54 = concat(extract<63:8>(v4866), ((v4879 == 1) ? 0x1 : 0x0))
   t55 = concat(0x0, ((((~(v4746) & ~(v4750)) == 1) ? 0x1 : 0x0) & ((v4879 == 1) ? 0x1 : 0x0)))
   t56 = concat(0x0, (((((~(v4746) & ~(v4750)) == 1) ? 0x1 : 0x0) & ((v4879 == 1) ? 0x1 : 0x0)) | (((~(v4857) & ~(v4861)) == 1) ? 0x1 : 0x0)))
   t57 = concat(extract<63:8>(v4807), 0x0)
   t58 = concat(extract<63:8>(v4841), extract<7:0>(v4840))
   t59 = concat(extract<63:8>(v4841), (extract<7:0>(v4840) + (((((~(v4746) & ~(v4750)) == 1) ? 0x1 : 0x0) & ((v4879 == 1) ? 0x1 : 0x0)) | (((~(v4857) & ~(v4861)) == 1) ? 0x1 : 0x0))))
   t60 = zext<?>(v4979)
   t61 = zext<?>(v4982)
   t62 = zext<?>(v4990)
   t63 = zext<?>(v5008)
   t64 = (v7012 >> 0x22)
   t65 = (0x8 + v7010)
   t66 = (v7021 & v7023)
   t67 = zext<?>(v7040)
   t68 = (v7041 << 0x22)
   t69 = (v7025 - v7049)
   t70 = (v7064 + v7057)
   t71 = (v7088 - v7080)
   t72 = (v7080 + v7049)
   t73 = (v7162 * v3010)
   t74 = (v7170 ^ v7168)
   t75 = (v7172 * v7168)
   t76 = (v7183 >> 0x3c)
   t77 = (v7192 >> 0x20)
   t78 = (v7194 >> (zext<64>(extract<7:0>(v7185)) & 0x3f))
   t79 = (v7201 ^ v7179)
   t80 = (v7217 ^ v7215)
   t81 = (v7219 * v7215)
   t82 = (v7230 >> 0x3c)
   t83 = (v7239 >> 0x20)
   t84 = (v7241 >> (zext<64>(extract<7:0>(v7232)) & 0x3f))
   t85 = (v7208 * v7168)
   t86 = (v7248 ^ v7226)
   t87 = (v7259 * v7215)
   t88 = (v7266 ^ v7255)
   t89 = (v7279 ^ v7277)
   t90 = (v7292 * v7277)
   t91 = (v7303 >> 0x3c)
   t92 = (v7312 >> 0x20)
   t93 = (v7314 >> (zext<64>(extract<7:0>(v7305)) & 0x3f))
   t94 = (v7328 ^ v7270)
   t95 = (v7321 ^ v7299)
   t96 = (v7337 * v7277)
   t97 = (v7344 ^ v7255)
   t98 = (v7368 ^ v7348)
   t99 = (v7370 | v7330)
  t100 = concat(0x0, ((v7403 == 1) ? 0x1 : 0x0))
  t101 = (v7164 ^ v7407)
  t102 = (v7409 * v7407)
  t103 = (v7420 >> 0x3c)
  t104 = (v7429 >> 0x20)
  t105 = (v7431 >> (zext<64>(extract<7:0>(v7422)) & 0x3f))
  t106 = (v7438 ^ v7416)
  t107 = (v7458 * v7407)
  t108 = (v7465 ^ v7355)
  t109 = concat(0x0, ((v7484 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v7503)
  t111 = (v7154 * v7504)
  t112 = (v7511 + v7383)
  t113 = (v7583 - v7585)
  t114 = (v7642 * v7515)
  t115 = (v7650 + v7383)
  t116 = (v7654 - v7664)
  t117 = (v7587 - v4290)
  t118 = (v7705 + v7697)
  t119 = (v7742 ^ v7738)
  t120 = (v7744 * v7738)
  t121 = (v7755 >> 0x3c)
  t122 = (v7764 >> 0x20)
  t123 = (v7766 >> (zext<64>(extract<7:0>(v7757)) & 0x3f))
  t124 = (v7782 ^ v7780)
  t125 = (v7786 * v7780)
  t126 = (v7797 >> 0x3c)
  t127 = (v7806 >> 0x20)
  t128 = (v7808 >> (zext<64>(extract<7:0>(v7799)) & 0x3f))
  t129 = (v7773 ^ v7751)
  t130 = (v7822 * v7738)
  t131 = (v7815 ^ v7793)
  t132 = (v7833 * v7780)
  t133 = (v7840 ^ v7829)
  t134 = (v7851 ^ v7844)
  t135 = (v7862 ^ v7860)
  t136 = (v7864 * v7860)
  t137 = (v7875 >> 0x3c)
  t138 = (v7884 >> 0x20)
  t139 = (v7886 >> (zext<64>(extract<7:0>(v7877)) & 0x3f))
  t140 = (v7893 ^ v7871)
  t141 = (v7900 * v7860)
  t142 = (v7907 ^ v7829)
  t143 = (v7918 ^ v7911)
  t144 = (v7920 | v7853)
  t145 = concat(0x0, ((v7954 == 1) ? 0x1 : 0x0))
  t146 = (v7960 ^ v7958)
  t147 = (v7962 * v7958)
  t148 = (v7973 >> 0x3c)
  t149 = (v7982 >> 0x20)
  t150 = (v7984 >> (zext<64>(extract<7:0>(v7975)) & 0x3f))
  t151 = (v7991 ^ v7969)
  t152 = (v7998 * v7958)
  t153 = (v8005 ^ v7829)
  t154 = concat(0x0, ((v8031 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v8075)
  t156 = (v8076 | v4142)
  t157 = (v8239 * v8083)
  t158 = (v8241 * v8280)
  t159 = (v8286 + v8282)
  t160 = (v8282 - v8296)
  t161 = (v8496 + v8486)
  t162 = (v8568 + v8518)
  t163 = (v8486 + v8904)
  t164 = (v8942 ^ v8940)
  t165 = (v8944 * v8940)
  t166 = (v8955 >> 0x3c)
  t167 = (v8964 >> 0x20)
  t168 = (v8966 >> (zext<64>(extract<7:0>(v8957)) & 0x3f))
  t169 = (v8980 + v8932)
  t170 = (v8973 ^ v8951)
  t171 = (v8999 * v8940)
  t172 = (v9006 ^ v7255)
  t173 = (v8486 + v9010)
  t174 = (v9064 + v9056)
  t175 = (v8254 + v2792)
  t176 = (v9074 + v8296)
  t177 = (v9106 + v9120)
  t178 = (v9631 * v9633)
  t179 = (v9639 * v9647)
  t180 = (v9666 - v9653)
  t181 = (v9682 + v9674)
  t182 = (v9694 - v9653)
  t183 = (v9702 - v9720)
  t184 = (v9710 + v9720)
  t185 = (v9816 ^ v3075)
  t186 = (v9825 * v9827)
  t187 = (v9829 - v9818)
  t188 = (v9833 * v9647)
  t189 = (v9841 + v9818)
  t190 = -(v9845)
  t191 = (v9827 - v9845)
  t192 = (v9867 - v9863)
  t193 = (v9899 + v9897)
  t194 = (v9913 - v9845)
  t195 = (v9915 - v9863)
  t196 = (v9953 - v9845)
  t197 = (v9960 - v9863)
  t198 = (v10000 + v9992)
  t199 = (v9863 + v9845)
  t200 = zext<?>(v10258)
  t201 = zext<?>(v10263)
  t202 = zext<?>(v10272)
  t203 = zext<?>(v10281)
  t204 = (v10286 * v10282)
  t205 = (v10327 * v10329)
  t206 = (v10331 + v10337)
  t207 = (v10353 + v10337)
  t208 = (v10329 + v10337)
  t209 = (v10288 + v10337)
  t210 = (v10337 + v10256)
  t211 = (v10345 * v8083)
  t212 = (v10355 - v10387)
  t213 = (v10363 - v10387)
  t214 = (v10403 - v10399)
  t215 = (v10371 - v10387)
  t216 = (v10423 - v10399)
  t217 = (v10379 - v10387)
  t218 = (v10473 - v10399)
  t219 = (v10509 + v10387)
  t220 = (v10517 + v10399)
  t221 = (v11270 ^ v3088)
  t222 = (v11285 * v11287)
  t223 = (v11293 * v11301)
  t224 = (v11307 - v11278)
  t225 = (v11329 - v11303)
  t226 = (v11351 - v11303)
  t227 = (v11359 - v11347)
  t228 = (v11379 + v11347)
  t229 = (v11764 + v11762)
  t230 = (v11827 * v11301)
  t231 = (v11837 + v2981)
  t232 = (v11835 * v11849)
  t233 = (v11855 + v11851)
  t234 = (v11851 - v11865)
  t235 = (v11877 + v11869)
  t236 = (v11899 + v11891)
  t237 = (v11901 + 0x2ffe3)
  t238 = (v11929 + v11921)
  t239 = (v11953 + v11951)
  t240 = (v11865 + v11841)
  t241 = (v11999 + v11033)
  t242 = (v12015 + v12007)
  t243 = (v12243 * v12241)
  t244 = (v12249 >> 0x20)
  t245 = (v12258 >> 0x3c)
  t246 = (v12251 >> (zext<64>(extract<7:0>(v12260)) & 0x3f))
  t247 = (v12245 ^ v12267)
  t248 = (v12307 * v12241)
  t249 = (v12314 ^ v12081)
  t250 = (v12369 * v12318)
  t251 = (v12386 ^ v12371)
  t252 = zext<?>(v12397)
  t253 = (v12407 * v12318)
  t254 = (v12413 ^ v12409)
  t255 = (((v12441 | v12445) == 1) ? v12359 : v12431)
  t256 = (((~(v12462) & ~(v12466)) == 1) ? v12415 : v12458)
  t257 = (v12470 * v12318)
  t258 = (v12476 ^ v12081)
  t259 = (v12489 ^ v12472)
  t260 = (v12503 * v12318)
  t261 = (v12509 - v12505)
  t262 = extract<63:56>(v2059)
  t263 = extract<55:48>(v2059)
  t264 = extract<47:40>(v2059)
  t265 = extract<39:32>(v2059)
  t266 = extract<31:24>(v2059)
  t267 = extract<23:16>(v2059)
  t268 = extract<15:8>(v2059)
  t269 = extract<63:56>(v2050)
  t270 = extract<55:48>(v2050)
  t271 = extract<47:40>(v2050)
  t272 = extract<39:32>(v2050)
  t273 = extract<31:24>(v2050)
  t274 = extract<23:16>(v2050)
  t275 = extract<15:8>(v2050)
  t276 = extract<63:56>(v2056)
  t277 = extract<55:48>(v2056)
  t278 = extract<47:40>(v2056)
  t279 = extract<39:32>(v2056)
  t280 = extract<31:24>(v2056)
  t281 = extract<23:16>(v2056)
  t282 = extract<15:8>(v2056)
  t283 = extract<63:56>(v2048)
  t284 = extract<55:48>(v2048)
  t285 = extract<47:40>(v2048)
  t286 = extract<39:32>(v2048)
  t287 = extract<31:24>(v2048)
  t288 = extract<23:16>(v2048)
  t289 = extract<15:8>(v2048)
  t290 = extract<63:56>(v2049)
  t291 = extract<55:48>(v2049)
  t292 = extract<47:40>(v2049)
  t293 = extract<39:32>(v2049)
  t294 = extract<31:24>(v2049)
  t295 = extract<23:16>(v2049)
  t296 = extract<15:8>(v2049)
  t297 = extract<63:56>(v2055)
  t298 = extract<55:48>(v2055)
  t299 = extract<47:40>(v2055)
  t300 = extract<39:32>(v2055)
  t301 = extract<31:24>(v2055)
  t302 = extract<23:16>(v2055)
  t303 = extract<15:8>(v2055)
  t304 = extract<63:56>(v2054)
  t305 = extract<55:48>(v2054)
  t306 = extract<47:40>(v2054)
  t307 = extract<39:32>(v2054)
  t308 = extract<31:24>(v2054)
  t309 = extract<23:16>(v2054)
  t310 = extract<15:8>(v2054)
  t311 = extract<63:56>(v2051)
  t312 = extract<55:48>(v2051)
  t313 = extract<47:40>(v2051)
  t314 = extract<39:32>(v2051)
  t315 = extract<31:24>(v2051)
  t316 = extract<23:16>(v2051)
  t317 = extract<15:8>(v2051)
  t318 = extract<63:56>(v2247)
  t319 = extract<55:48>(v2247)
  t320 = extract<47:40>(v2247)
  t321 = extract<39:32>(v2247)
  t322 = extract<31:24>(v2247)
  t323 = extract<23:16>(v2247)
  t324 = extract<15:8>(v2247)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2053)
  t333 = extract<55:48>(v2053)
  t334 = extract<47:40>(v2053)
  t335 = extract<39:32>(v2053)
  t336 = extract<31:24>(v2053)
  t337 = extract<23:16>(v2053)
  t338 = extract<15:8>(v2053)
  t339 = extract<63:56>(v2057)
  t340 = extract<55:48>(v2057)
  t341 = extract<47:40>(v2057)
  t342 = extract<39:32>(v2057)
  t343 = extract<31:24>(v2057)
  t344 = extract<23:16>(v2057)
  t345 = extract<15:8>(v2057)
  t346 = extract<63:56>(v2805)
  t347 = extract<55:48>(v2805)
  t348 = extract<47:40>(v2805)
  t349 = extract<39:32>(v2805)
  t350 = extract<31:24>(v2805)
  t351 = extract<23:16>(v2805)
  t352 = extract<15:8>(v2805)
  t353 = extract<63:56>(v2912)
  t354 = extract<55:48>(v2912)
  t355 = extract<47:40>(v2912)
  t356 = extract<39:32>(v2912)
  t357 = extract<31:24>(v2912)
  t358 = extract<23:16>(v2912)
  t359 = extract<15:8>(v2912)
  t360 = extract<63:56>(v3010)
  t361 = extract<55:48>(v3010)
  t362 = extract<47:40>(v3010)
  t363 = extract<39:32>(v3010)
  t364 = extract<31:24>(v3010)
  t365 = extract<23:16>(v3010)
  t366 = extract<15:8>(v3010)
  t367 = extract<63:56>(v3023)
  t368 = extract<55:48>(v3023)
  t369 = extract<47:40>(v3023)
  t370 = extract<39:32>(v3023)
  t371 = extract<31:24>(v3023)
  t372 = extract<23:16>(v3023)
  t373 = extract<15:8>(v3023)
  t374 = extract<63:56>(v3036)
  t375 = extract<55:48>(v3036)
  t376 = extract<47:40>(v3036)
  t377 = extract<39:32>(v3036)
  t378 = extract<31:24>(v3036)
  t379 = extract<23:16>(v3036)
  t380 = extract<15:8>(v3036)
  t381 = extract<63:56>(v3049)
  t382 = extract<55:48>(v3049)
  t383 = extract<47:40>(v3049)
  t384 = extract<39:32>(v3049)
  t385 = extract<31:24>(v3049)
  t386 = extract<23:16>(v3049)
  t387 = extract<15:8>(v3049)
  t388 = extract<63:56>(v3062)
  t389 = extract<55:48>(v3062)
  t390 = extract<47:40>(v3062)
  t391 = extract<39:32>(v3062)
  t392 = extract<31:24>(v3062)
  t393 = extract<23:16>(v3062)
  t394 = extract<15:8>(v3062)
  t395 = extract<63:56>(v3088)
  t396 = extract<55:48>(v3088)
  t397 = extract<47:40>(v3088)
  t398 = extract<39:32>(v3088)
  t399 = extract<31:24>(v3088)
  t400 = extract<23:16>(v3088)
  t401 = extract<15:8>(v3088)
  t402 = extract<63:56>(v3101)
  t403 = extract<55:48>(v3101)
  t404 = extract<47:40>(v3101)
  t405 = extract<39:32>(v3101)
  t406 = extract<31:24>(v3101)
  t407 = extract<23:16>(v3101)
  t408 = extract<15:8>(v3101)
  t409 = extract<63:56>(v3127)
  t410 = extract<55:48>(v3127)
  t411 = extract<47:40>(v3127)
  t412 = extract<39:32>(v3127)
  t413 = extract<31:24>(v3127)
  t414 = extract<23:16>(v3127)
  t415 = extract<15:8>(v3127)
  t416 = extract<31:0>(v3288)
  t417 = (v3292 & 0xffffff)
  t418 = extract<63:56>(v3288)
  t419 = extract<55:48>(v3288)
  t420 = extract<47:40>(v3288)
  t421 = extract<39:32>(v3288)
  t422 = extract<31:24>(v3288)
  t423 = extract<23:16>(v3288)
  t424 = extract<15:8>(v3288)
  t425 = extract<63:56>(v3336)
  t426 = extract<55:48>(v3336)
  t427 = extract<47:40>(v3336)
  t428 = extract<39:32>(v3336)
  t429 = extract<31:24>(v3336)
  t430 = extract<23:16>(v3336)
  t431 = extract<15:8>(v3336)
  t432 = -(v3295)
  t433 = extract<31:0>((v3369 + v3336))
  t434 = (v3371 & 0xffffff)
  t435 = extract<63:56>(v3417)
  t436 = extract<55:48>(v3417)
  t437 = extract<47:40>(v3417)
  t438 = extract<39:32>(v3417)
  t439 = extract<31:24>(v3417)
  t440 = extract<23:16>(v3417)
  t441 = extract<15:8>(v3417)
  t442 = extract<31:0>(v3417)
  t443 = -(v3398)
  t444 = (extract<31:0>(v3475) & extract<31:0>(v3369))
  t445 = (v3477 | extract<31:0>(v3459))
  t446 = (v3485 + v3435)
  t447 = extract<31:0>(v4381)
  t448 = (v4383 & 0xffffff)
  t449 = -(v4386)
  t450 = (extract<31:0>(v4431) + extract<31:0>(v4429))
  t451 = (0xffffff & v4433)
  t452 = -(v4452)
  t453 = (v4433 & 0xffffff)
  t454 = (extract<31:0>(v4523) & extract<31:0>(v4429))
  t455 = (v4525 | extract<31:0>(v4507))
  t456 = (v4533 + v4483)
  t457 = extract<31:0>(v4584)
  t458 = (v4619 & 0x7fff)
  t459 = extract<31:0>(v4622)
  t460 = extract<63:56>(v4622)
  t461 = extract<55:48>(v4622)
  t462 = extract<47:40>(v4622)
  t463 = extract<39:32>(v4622)
  t464 = extract<31:24>(v4622)
  t465 = extract<23:16>(v4622)
  t466 = extract<15:8>(v4622)
  t467 = (v4696 >> 0xf)
  t468 = -(extract<15:0>(v4662))
  t469 = (v4712 + extract<31:0>(v4752))
  t470 = (v4771 & 0x7fff)
  t471 = (0x7fff & v4771)
  t472 = (v4771 << 0xf)
  t473 = (v4814 | v4670)
  t474 = extract<31:0>(v4699)
  t475 = (v4837 >> 0x1e)
  t476 = -(extract<15:0>(v4782))
  t477 = (v4865 & 0x7fff)
  t478 = (extract<7:0>(v4840) + (((((~(v4746) & ~(v4750)) == 1) ? 0x1 : 0x0) & ((v4879 == 1) ? 0x1 : 0x0)) | (((~(v4857) & ~(v4861)) == 1) ? 0x1 : 0x0)))
  t479 = zext<?>(v4978)
  t480 = (v4979 << 0x1e)
  t481 = (v4822 & 0x3fffffff)
  t482 = (v4990 + v4982)
  t483 = (v7025 - 0x8)
  t484 = (extract<31:0>(v7014) + zext<?>(v7034))
  t485 = extract<63:56>(v7164)
  t486 = extract<55:48>(v7164)
  t487 = extract<47:40>(v7164)
  t488 = extract<39:32>(v7164)
  t489 = extract<31:24>(v7164)
  t490 = extract<23:16>(v7164)
  t491 = extract<15:8>(v7164)
  t492 = extract<63:56>(v7255)
  t493 = extract<55:48>(v7255)
  t494 = extract<47:40>(v7255)
  t495 = extract<39:32>(v7255)
  t496 = extract<31:24>(v7255)
  t497 = extract<23:16>(v7255)
  t498 = extract<15:8>(v7255)
  t499 = (v7469 - v7476)
  t500 = (extract<31:0>(v7501) & extract<31:0>(v7405))
  t501 = extract<63:56>(v7504)
  t502 = extract<55:48>(v7504)
  t503 = extract<47:40>(v7504)
  t504 = extract<39:32>(v7504)
  t505 = extract<31:24>(v7503)
  t506 = extract<23:16>(v7503)
  t507 = extract<15:8>(v7503)
  t508 = (v8009 - v8016)
  t509 = (extract<31:0>(v8033) & extract<31:0>(v7956))
  t510 = extract<63:56>(v8083)
  t511 = extract<55:48>(v8083)
  t512 = extract<47:40>(v8083)
  t513 = extract<39:32>(v8083)
  t514 = extract<31:24>(v8083)
  t515 = extract<23:16>(v8083)
  t516 = extract<15:8>(v8083)
  t517 = extract<63:56>(v9010)
  t518 = extract<55:48>(v9010)
  t519 = extract<47:40>(v9010)
  t520 = extract<39:32>(v9010)
  t521 = extract<31:24>(v9010)
  t522 = extract<23:16>(v9010)
  t523 = extract<15:8>(v9010)
  t524 = extract<63:56>(v9130)
  t525 = extract<55:48>(v9130)
  t526 = extract<47:40>(v9130)
  t527 = extract<39:32>(v9130)
  t528 = extract<31:24>(v9130)
  t529 = extract<23:16>(v9130)
  t530 = extract<15:8>(v9130)
  t531 = extract<63:56>(v9797)
  t532 = extract<55:48>(v9797)
  t533 = extract<47:40>(v9797)
  t534 = extract<39:32>(v9797)
  t535 = extract<31:24>(v9797)
  t536 = extract<23:16>(v9797)
  t537 = extract<15:8>(v9797)
  t538 = (0x9ccc229d * extract<31:0>(v10256))
  t539 = (v10258 + 0xad2b38cd)
  t540 = (v10263 + 0x8dde4b1c)
  t541 = extract<63:56>(v10613)
  t542 = extract<55:48>(v10613)
  t543 = extract<47:40>(v10613)
  t544 = extract<39:32>(v10613)
  t545 = extract<31:24>(v10613)
  t546 = extract<23:16>(v10613)
  t547 = extract<15:8>(v10613)
  t548 = extract<63:56>(v11033)
  t549 = extract<55:48>(v11033)
  t550 = extract<47:40>(v11033)
  t551 = extract<39:32>(v11033)
  t552 = extract<31:24>(v11033)
  t553 = extract<23:16>(v11033)
  t554 = extract<15:8>(v11033)
  t555 = extract<63:56>(v11046)
  t556 = extract<55:48>(v11046)
  t557 = extract<47:40>(v11046)
  t558 = extract<39:32>(v11046)
  t559 = extract<31:24>(v11046)
  t560 = extract<23:16>(v11046)
  t561 = extract<15:8>(v11046)
  t562 = extract<63:56>(v10059)
  t563 = extract<55:48>(v10059)
  t564 = extract<47:40>(v10059)
  t565 = extract<39:32>(v10059)
  t566 = extract<31:24>(v10059)
  t567 = extract<23:16>(v10059)
  t568 = extract<15:8>(v10059)
  t569 = extract<63:56>(v10549)
  t570 = extract<55:48>(v10549)
  t571 = extract<47:40>(v10549)
  t572 = extract<39:32>(v10549)
  t573 = extract<31:24>(v10549)
  t574 = extract<23:16>(v10549)
  t575 = extract<15:8>(v10549)
  t576 = extract<63:56>(v11128)
  t577 = extract<55:48>(v11128)
  t578 = extract<47:40>(v11128)
  t579 = extract<39:32>(v11128)
  t580 = extract<31:24>(v11128)
  t581 = extract<23:16>(v11128)
  t582 = extract<15:8>(v11128)
  t583 = extract<63:56>(v11395)
  t584 = extract<55:48>(v11395)
  t585 = extract<47:40>(v11395)
  t586 = extract<39:32>(v11395)
  t587 = extract<31:24>(v11395)
  t588 = extract<23:16>(v11395)
  t589 = extract<15:8>(v11395)
  t590 = extract<63:56>(v11321)
  t591 = extract<55:48>(v11321)
  t592 = extract<47:40>(v11321)
  t593 = extract<39:32>(v11321)
  t594 = extract<31:24>(v11321)
  t595 = extract<23:16>(v11321)
  t596 = extract<15:8>(v11321)
  t597 = extract<63:56>(v12075)
  t598 = extract<55:48>(v12075)
  t599 = extract<47:40>(v12075)
  t600 = extract<39:32>(v12075)
  t601 = extract<31:24>(v12075)
  t602 = extract<23:16>(v12075)
  t603 = extract<15:8>(v12075)
  t604 = extract<63:56>(v12089)
  t605 = extract<55:48>(v12089)
  t606 = extract<47:40>(v12089)
  t607 = extract<39:32>(v12089)
  t608 = extract<31:24>(v12089)
  t609 = extract<23:16>(v12089)
  t610 = extract<15:8>(v12089)
  t611 = extract<63:56>(v12095)
  t612 = extract<55:48>(v12095)
  t613 = extract<47:40>(v12095)
  t614 = extract<39:32>(v12095)
  t615 = extract<31:24>(v12095)
  t616 = extract<23:16>(v12095)
  t617 = extract<15:8>(v12095)
  t618 = extract<63:56>(v12053)
  t619 = extract<55:48>(v12053)
  t620 = extract<47:40>(v12053)
  t621 = extract<39:32>(v12053)
  t622 = extract<31:24>(v12053)
  t623 = extract<23:16>(v12053)
  t624 = extract<15:8>(v12053)
  t625 = extract<63:56>(v12087)
  t626 = extract<55:48>(v12087)
  t627 = extract<47:40>(v12087)
  t628 = extract<39:32>(v12087)
  t629 = extract<31:24>(v12087)
  t630 = extract<23:16>(v12087)
  t631 = extract<15:8>(v12087)
  t632 = extract<63:56>(v12237)
  t633 = extract<55:48>(v12237)
  t634 = extract<47:40>(v12237)
  t635 = extract<39:32>(v12237)
  t636 = extract<31:24>(v12237)
  t637 = extract<23:16>(v12237)
  t638 = extract<15:8>(v12237)
  t639 = extract<31:0>(v12388)
  t640 = -(v12359)
  t641 = extract<63:56>(v12359)
  t642 = extract<55:48>(v12359)
  t643 = extract<47:40>(v12359)
  t644 = extract<39:32>(v12359)
  t645 = extract<31:24>(v12359)
  t646 = extract<23:16>(v12359)
  t647 = extract<15:8>(v12359)
  t648 = -(v12424)
  t649 = extract<63:56>(v12081)
  t650 = extract<55:48>(v12081)
  t651 = extract<47:40>(v12081)
  t652 = extract<39:32>(v12081)
  t653 = extract<31:24>(v12081)
  t654 = extract<23:16>(v12081)
  t655 = extract<15:8>(v12081)
  t656 = extract<7:0>(v12505)
  t657 = (0x2 * extract<7:0>(v12505))
  t658 = (0x3 * extract<7:0>(v12505))
  t659 = (0x4 * extract<7:0>(v12505))
  t660 = (0x5 * extract<7:0>(v12505))
  t661 = (0x6 * extract<7:0>(v12505))
  t662 = (0x7 * extract<7:0>(v12505))
  t663 = (0x8 * extract<7:0>(v12505))
  t664 = (0x9 * extract<7:0>(v12505))
  t665 = (0xa * extract<7:0>(v12505))
  t666 = (0xb * extract<7:0>(v12505))
  t667 = (0xc * extract<7:0>(v12505))
  t668 = (0xd * extract<7:0>(v12505))
  t669 = (0xe * extract<7:0>(v12505))
  t670 = (0xf * extract<7:0>(v12505))
  t671 = (0x10 * extract<7:0>(v12505))
  t672 = (0x11 * extract<7:0>(v12505))
  t673 = (0x12 * extract<7:0>(v12505))
  t674 = (0x13 * extract<7:0>(v12505))
  t675 = (0x14 * extract<7:0>(v12505))
  t676 = (0x15 * extract<7:0>(v12505))
  t677 = (0x16 * extract<7:0>(v12505))
  t678 = (0x17 * extract<7:0>(v12505))
  t679 = (0x18 * extract<7:0>(v12505))
  t680 = (0x19 * extract<7:0>(v12505))
  t681 = (0x1a * extract<7:0>(v12505))
  t682 = (0x1b * extract<7:0>(v12505))
  t683 = (0x1c * extract<7:0>(v12505))
  t684 = (0x1d * extract<7:0>(v12505))
  t685 = (0x1e * extract<7:0>(v12505))
  t686 = (0x1f * extract<7:0>(v12505))
  t687 = (0x20 * extract<7:0>(v12505))
  t688 = (0x21 * extract<7:0>(v12505))
  t689 = (0x22 * extract<7:0>(v12505))
  t690 = (0x23 * extract<7:0>(v12505))
  t691 = (0x24 * extract<7:0>(v12505))
  t692 = (0x25 * extract<7:0>(v12505))
  t693 = (0x26 * extract<7:0>(v12505))
  t694 = (0x27 * extract<7:0>(v12505))
  t695 = (0x28 * extract<7:0>(v12505))
  t696 = (0x29 * extract<7:0>(v12505))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801e91bc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ca03b5: mov rbp, rsp
    rbp = v2770;

    // 0x180ca03bf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ca03ca: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180ca03d6: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180ca03de: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180ca041d: mov r8, rsi
    r8 = v2876;

    // 0x180ca0433: mov r11, rsi
    r11 = v2897;

    // 0x180ca043a: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180ca0460: mov rcx, rsi
    rcx = v2942;

    // 0x180ca0463: or rcx, r8
    rcx = v2878;

    // 0x180ca0466: mov r9, r8
    r9 = v2878;

    // 0x180ca0471: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180ca0480: add rax, rcx
    rax = v2994;

    // 0x180ca0483: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x180ca048f: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180ca049e: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180ca04aa: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180ca04b9: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180ca04d7: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180ca04e6: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180ca04f5: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180ca0504: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180ca0552: imul rdx, r11
    rdx = v3183;

    // 0x180ca0579: mov r13, r10
    r13 = v2818;

    // 0x180ca0587: add rax, rsi
    rax = v3251;

    // 0x180ca05ab: imul rcx, r8
    rcx = t1;

    // 0x180ca05af: lea r8d, [rax + rcx]
    r8 = t2;

    // 0x180ca05b3: and r8d, edx
    r8 = t3;

    // 0x180ca05b6: mov r9, rax
    r9 = v3273;

    // 0x180ca05c2: mov rsi, rcx
    rsi = v3288;

    // 0x180ca05c5: mov r14, rcx
    r14 = v3288;

    // 0x180ca05cc: shr rsi, 0x18
    rsi = t4;

    // 0x180ca05d9: seta cl
    rcx = t5;

    // 0x180ca05dc: lea r10d, [rcx + rsi]
    r10 = t6;

    // 0x180ca05e0: add r9d, r10d
    r9 = t6;

    // 0x180ca05e3: mov r11d, r9d
    r11 = t6;

    // 0x180ca05e6: shl r9, 0x18
    r9 = t7;

    // 0x180ca05ea: or r8, r9
    r8 = t8;

    // 0x180ca05ed: and r11d, edx
    r11 = t9;

    // 0x180ca05f0: mov r9, rax
    r9 = v3273;

    // 0x180ca05f7: mov rsi, r14
    rsi = v3323;

    // 0x180ca05fa: shr rsi, 0x30
    rsi = t10;

    // 0x180ca0602: add r9d, esi
    r9 = t11;

    // 0x180ca060b: seta r14b
    r14 = t12;

    // 0x180ca0619: sete r11b
    r11 = t13;

    // 0x180ca061d: and r11d, ecx
    r11 = t14;

    // 0x180ca0620: or r11d, r14d
    r11 = t15;

    // 0x180ca0623: add r11d, r9d
    r11 = t16;

    // 0x180ca0626: shl r11, 0x30
    r11 = t17;

    // 0x180ca0634: and r8, rcx
    r8 = t18;

    // 0x180ca063b: sub r8, rcx
    r8 = t19;

    // 0x180ca063e: add r8, r11
    r8 = t20;

    // 0x180ca064e: mov r14, r15
    r14 = v2820;

    // 0x180ca0675: mov r11, rax
    r11 = v3273;

    // 0x180ca0678: xor r11, r15
    r11 = v3575;

    // 0x180ca067f: mov rcx, r11
    rcx = v3586;

    // 0x180ca0686: mov rbx, r11
    rbx = v3586;

    // 0x180ca06a4: mov r13, rax
    r13 = v3273;

    // 0x180ca06a7: xor r13, r12
    r13 = v3633;

    // 0x180ca06ae: mov rcx, r13
    rcx = v3644;

    // 0x180ca06b5: mov r11, r13
    r11 = v3644;

    // 0x180ca06d7: mov r12, rax
    r12 = v3273;

    // 0x180ca06da: xor r12, r15
    r12 = v3695;

    // 0x180ca06e1: mov rcx, r12
    rcx = v3706;

    // 0x180ca06e8: mov r13, r12
    r13 = v3706;

    // 0x180ca0723: mov r12, rax
    r12 = v3273;

    // 0x180ca0726: xor r12, r15
    r12 = v3778;

    // 0x180ca072d: mov rcx, r12
    rcx = v3789;

    // 0x180ca0734: mov r13, r12
    r13 = v3789;

    // 0x180ca0755: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2878;

    // 0x180ca0764: mov rcx, rax
    rcx = v3273;

    // 0x180ca0767: mov r11, rax
    r11 = v3273;

    // 0x180ca076e: mov rbx, rax
    rbx = v3273;

    // 0x180ca07ec: mov rax, rcx
    rax = v3860;

    // 0x180ca081a: imul r10, rax
    r10 = v3567;

    // 0x180ca0853: mov r15, qword ptr [rbp - 0x20]
    r15 = v2897;

    // 0x180ca0857: imul r11, r15
    r11 = v4180;

    // 0x180ca086b: mov r12, qword ptr [rbp - 0x18]
    r12 = v2818;

    // 0x180ca0878: mov r10, rsi
    r10 = v3845;

    // 0x180ca087f: add r9, rcx
    r9 = v4258;

    // 0x180ca08c3: mov r8, rax
    r8 = v4318;

    // 0x180ca08c9: imul r8, r15
    r8 = v4339;

    // 0x180ca08d0: mov r11, r8
    r11 = v4351;

    // 0x180ca08df: mov rsi, qword ptr [rbp - 8]
    rsi = v3288;

    // 0x180ca08e3: lea r15d, [r9 + rsi]
    r15 = t21;

    // 0x180ca08e7: and r15d, edx
    r15 = t22;

    // 0x180ca08ea: mov r8, r9
    r8 = v4286;

    // 0x180ca08ed: mov r12, r9
    r12 = v4286;

    // 0x180ca08ff: seta sil
    rsi = t23;

    // 0x180ca0903: mov rax, qword ptr [rbp - 0x60]
    rax = v3336;

    // 0x180ca0907: add eax, esi
    rax = t24;

    // 0x180ca0909: add r8d, eax
    r8 = t24;

    // 0x180ca090c: mov r14, rax
    r14 = v4434;

    // 0x180ca090f: and edx, r8d
    rdx = t25;

    // 0x180ca0912: shl r8, 0x18
    r8 = t26;

    // 0x180ca0916: or r15, r8
    r15 = t27;

    // 0x180ca0919: mov rax, r12
    rax = v4396;

    // 0x180ca0920: add eax, dword ptr [rbp - 0x28]
    rax = t28;

    // 0x180ca0928: seta dil
    rdi = t29;

    // 0x180ca0935: sete dl
    rdx = t30;

    // 0x180ca0938: and edx, esi
    rdx = t31;

    // 0x180ca093a: or edx, edi
    rdx = t32;

    // 0x180ca093c: add edx, eax
    rdx = t33;

    // 0x180ca0948: and r15, rax
    r15 = t34;

    // 0x180ca094b: shl rdx, 0x30
    rdx = t35;

    // 0x180ca094f: sub r15, r11
    r15 = t36;

    // 0x180ca0952: add r15, rdx
    r15 = t37;

    // 0x180ca095f: imul rsi, qword ptr [rbp - 0x140]
    rsi = t38;

    // 0x180ca0978: lea r8d, [rcx + rsi]
    r8 = t39;

    // 0x180ca097c: mov rbx, rsi
    rbx = v4584;

    // 0x180ca097f: mov r11d, r8d
    r11 = t39;

    // 0x180ca0982: sub r8d, edx
    r8 = t39;

    // 0x180ca0990: mov r14, r10
    r14 = v4266;

    // 0x180ca099c: and r11d, esi
    r11 = t40;

    // 0x180ca099f: and r8d, esi
    r8 = t41;

    // 0x180ca09af: mov r9d, ebx
    r9 = t42;

    // 0x180ca09b2: mov r15, rbx
    r15 = v4622;

    // 0x180ca09bc: shr r9d, 0xf
    r9 = t43;

    // 0x180ca09c0: add r13d, r9d
    r13 = t43;

    // 0x180ca09ce: seta dl
    rdx = t44;

    // 0x180ca09db: add r13d, edx
    r13 = t45;

    // 0x180ca09de: mov r11d, r13d
    r11 = t45;

    // 0x180ca09e1: and r11d, esi
    r11 = t46;

    // 0x180ca09e4: sub r13d, ebx
    r13 = t45;

    // 0x180ca09e7: sub r13d, edi
    r13 = t45;

    // 0x180ca09ea: and esi, r13d
    rsi = t47;

    // 0x180ca09ed: shl r13d, 0xf
    r13 = t48;

    // 0x180ca09f1: or r13d, r8d
    r13 = t49;

    // 0x180ca09f7: mov r8d, r15d
    r8 = t50;

    // 0x180ca09fa: shr r8d, 0x1e
    r8 = t51;

    // 0x180ca0a05: seta r10b
    r10 = t52;

    // 0x180ca0a09: add r9d, edx
    r9 = t53;

    // 0x180ca0a13: sete r9b
    r9 = t54;

    // 0x180ca0a17: and dl, r9b
    rdx = t55;

    // 0x180ca0a1a: or dl, r10b
    rdx = t56;

    // 0x180ca0a21: seta sil
    rsi = t57;

    // 0x180ca0a3b: add r8b, cl
    r8 = t58;

    // 0x180ca0a3e: add r8b, dl
    r8 = t59;

    // 0x180ca0a41: sub r8b, dil
    r8 = t59;

    // 0x180ca0a44: movzx eax, r8b
    rax = t60;

    // 0x180ca0a48: shl eax, 0x1e
    rax = t61;

    // 0x180ca0a4b: and r13d, 0x3fffffff
    r13 = t62;

    // 0x180ca0a52: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3273;

    // 0x180ca0a59: sub r13d, ecx
    r13 = t62;

    // 0x180ca0a5c: add r13d, eax
    r13 = t63;

    // 0x180ca0a66: mov r14, rcx
    r14 = v4998;

    // 0x180ca0a81: mov rdx, r12
    rdx = v4396;

    // 0x180ca0aa4: mov rsi, rdx
    rsi = v5101;

    // 0x180ca0aae: mov rsi, r12
    rsi = v4396;

    // 0x180ca0afa: mov r9, r14
    r9 = v5029;

    // 0x180ca0b32: mov rax, r14
    rax = v5029;

    // 0x180ca0b87: mov rax, rdx
    rax = v5426;

    // 0x180ca0bc7: mov r14, rbx
    r14 = v5416;

    // 0x180ca0c66: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5396;

    // 0x180ca0c7b: mov rax, qword ptr [rbp - 0x58]
    rax = v5557;

    // 0x180ca0c85: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5470;

    // 0x180ca0cd7: mov r9, qword ptr [rbp - 0x170]
    r9 = v5611;

    // 0x180ca0d2b: mov r15, r11
    r15 = v5797;

    // 0x180ca0d7b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5252;

    // 0x180ca0d85: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5312;

    // 0x180ca0d8f: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5274;

    // 0x180ca0d99: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5426;

    // 0x180ca0dbe: mov r9, qword ptr [rbp - 0x10]
    r9 = v5396;

    // 0x180ca0dc6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5470;

    // 0x180ca0dce: mov r9, qword ptr [rbp - 0x28]
    r9 = v5378;

    // 0x180ca0e14: mov rdi, rsi
    rdi = v6481;

    // 0x180ca0e71: or r13, r10
    r13 = v6651;

    // 0x180ca0e85: or rax, r15
    rax = v6674;

    // 0x180ca0e92: mov rsi, rax
    rsi = v6681;

    // 0x180ca0e95: xor rsi, r8
    rsi = v6688;

    // 0x180ca0e9c: mov rcx, rsi
    rcx = v6699;

    // 0x180ca0ea3: mov rdi, rsi
    rdi = v6699;

    // 0x180ca0eba: mov r10, rax
    r10 = v6681;

    // 0x180ca0ebd: xor r10, r9
    r10 = v6735;

    // 0x180ca0ec4: mov rcx, r10
    rcx = v6746;

    // 0x180ca0ecb: mov rsi, r10
    rsi = v6746;

    // 0x180ca0eed: mov r9, rax
    r9 = v6681;

    // 0x180ca0ef0: xor r9, r8
    r9 = v6797;

    // 0x180ca0ef7: mov rcx, r9
    rcx = v6808;

    // 0x180ca0efe: mov r10, r9
    r10 = v6808;

    // 0x180ca0f39: xor rax, r8
    rax = v6880;

    // 0x180ca0f40: mov rcx, rax
    rcx = v6889;

    // 0x180ca0f47: mov r9, rax
    r9 = v6889;

    // 0x180ca0f72: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4588;

    // 0x180ca0f83: or rax, qword ptr [rbp - 0x40]
    rax = v6986;

    // 0x180ca0f87: imul rax, qword ptr [rbp - 0x98]
    rax = v5357;

    // 0x180ca0f8f: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2805;

    // 0x180ca0f96: mov rcx, rdx
    rcx = v7010;

    // 0x180ca0f99: shr rcx, 0x22
    rcx = t64;

    // 0x180ca0f9d: lea rdi, [rdx + 8]
    rdi = t65;

    // 0x180ca0fab: and rdi, rdx
    rdi = t66;

    // 0x180ca0fb2: adc ecx, 0
    rcx = t67;

    // 0x180ca0fb9: shl rcx, 0x22
    rcx = t68;

    // 0x180ca0fbd: sub rdi, rax
    rdi = t69;

    // 0x180ca0fc0: add rdi, rcx
    rdi = t70;

    // 0x180ca0fc3: imul rdi, qword ptr [rbp - 0x20]
    rdi = v7072;

    // 0x180ca0fcc: mov r8, r12
    r8 = v7084;

    // 0x180ca0fd2: sub r8, rdi
    r8 = t71;

    // 0x180ca0fd5: add rdi, rax
    rdi = t72;

    // 0x180ca0fe6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2818;

    // 0x180ca1012: imul rsi, qword ptr [rbp - 0x138]
    rsi = t73;

    // 0x180ca1024: mov r11, rsi
    r11 = v7164;

    // 0x180ca1027: xor r11, r10
    r11 = t74;

    // 0x180ca102a: imul r11, r10
    r11 = t75;

    // 0x180ca102e: mov rcx, r11
    rcx = v7179;

    // 0x180ca1031: shr rcx, 0x3c
    rcx = t76;

    // 0x180ca1035: mov rdx, r11
    rdx = v7179;

    // 0x180ca1038: shr rdx, 0x20
    rdx = t77;

    // 0x180ca103c: shr rdx, cl
    rdx = t78;

    // 0x180ca103f: xor rdx, r11
    rdx = t79;

    // 0x180ca104c: mov r14, rsi
    r14 = v7164;

    // 0x180ca104f: xor r14, rbx
    r14 = t80;

    // 0x180ca1052: imul r14, rbx
    r14 = t81;

    // 0x180ca1056: mov rcx, r14
    rcx = v7226;

    // 0x180ca1059: shr rcx, 0x3c
    rcx = t82;

    // 0x180ca105d: mov r11, r14
    r11 = v7226;

    // 0x180ca1060: shr r11, 0x20
    r11 = t83;

    // 0x180ca1064: shr r11, cl
    r11 = t84;

    // 0x180ca1067: imul rdx, r10
    rdx = t85;

    // 0x180ca106b: xor r11, r14
    r11 = t86;

    // 0x180ca106e: imul r11, rbx
    r11 = t87;

    // 0x180ca1072: xor r11, rdx
    r11 = t88;

    // 0x180ca107f: mov rbx, rsi
    rbx = v7164;

    // 0x180ca1086: xor rbx, r10
    rbx = t89;

    // 0x180ca1089: imul rbx, r10
    rbx = t90;

    // 0x180ca108d: mov rcx, rbx
    rcx = v7299;

    // 0x180ca1090: shr rcx, 0x3c
    rcx = t91;

    // 0x180ca1094: mov r14, rbx
    r14 = v7299;

    // 0x180ca1097: shr r14, 0x20
    r14 = t92;

    // 0x180ca109b: shr r14, cl
    r14 = t93;

    // 0x180ca10a8: xor rcx, r11
    rcx = t94;

    // 0x180ca10ab: xor r14, rbx
    r14 = t95;

    // 0x180ca10ae: imul r14, r10
    r14 = t96;

    // 0x180ca10b2: xor r14, rdx
    r14 = t97;

    // 0x180ca10b5: mov rax, rdx
    rax = v7255;

    // 0x180ca10c6: xor r10, r14
    r10 = t98;

    // 0x180ca10c9: mov r13, qword ptr [rbp - 0x48]
    r13 = v2878;

    // 0x180ca10d6: or r10, rcx
    r10 = t99;

    // 0x180ca10d9: sete bl
    rbx = t100;

    // 0x180ca10e6: xor rsi, r10
    rsi = t101;

    // 0x180ca10e9: imul rsi, r10
    rsi = t102;

    // 0x180ca10ed: mov rcx, rsi
    rcx = v7416;

    // 0x180ca10f0: shr rcx, 0x3c
    rcx = t103;

    // 0x180ca10f4: mov r14, rsi
    r14 = v7416;

    // 0x180ca10f7: shr r14, 0x20
    r14 = t104;

    // 0x180ca10fb: shr r14, cl
    r14 = t105;

    // 0x180ca10fe: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4351;

    // 0x180ca1105: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4634;

    // 0x180ca1116: xor r14, rsi
    r14 = t106;

    // 0x180ca1119: imul r14, r10
    r14 = t107;

    // 0x180ca111d: xor r14, rax
    r14 = t108;

    // 0x180ca113a: sete cl
    rcx = t109;

    // 0x180ca113d: and ecx, ebx
    rcx = t110;

    // 0x180ca113f: imul r9, rcx
    r9 = t111;

    // 0x180ca1143: mov rax, rcx
    rax = v7504;

    // 0x180ca114a: add r9, r15
    r9 = t112;

    // 0x180ca115b: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3114;

    // 0x180ca117f: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3545;

    // 0x180ca1186: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3036;

    // 0x180ca118a: mov r8, qword ptr [rbp - 0x18]
    r8 = v2818;

    // 0x180ca118e: sub rdi, r8
    rdi = t113;

    // 0x180ca1191: mov r9, r10
    r9 = v7559;

    // 0x180ca11c5: imul rsi, rax
    rsi = t114;

    // 0x180ca11c9: add rsi, r15
    rsi = t115;

    // 0x180ca11cc: mov r15, qword ptr [rbp - 0x20]
    r15 = v2897;

    // 0x180ca11d0: imul rcx, r15
    rcx = v7615;

    // 0x180ca11de: sub rsi, rcx
    rsi = t116;

    // 0x180ca11e1: mov r12, rsi
    r12 = v7687;

    // 0x180ca11e4: sub rdi, qword ptr [rbp - 0xb0]
    rdi = t117;

    // 0x180ca11f5: add rcx, rdi
    rcx = t118;

    // 0x180ca11fc: add rcx, qword ptr [rbp - 0xb8]
    rcx = v4318;

    // 0x180ca1214: mov r11, qword ptr [rbp - 0x128]
    r11 = v3049;

    // 0x180ca121b: mov r8, r11
    r8 = v7740;

    // 0x180ca121e: xor r8, rsi
    r8 = t119;

    // 0x180ca1221: imul r8, rsi
    r8 = t120;

    // 0x180ca1225: mov rcx, r8
    rcx = v7751;

    // 0x180ca1228: shr rcx, 0x3c
    rcx = t121;

    // 0x180ca122c: mov rdi, r8
    rdi = v7751;

    // 0x180ca122f: shr rdi, 0x20
    rdi = t122;

    // 0x180ca1233: shr rdi, cl
    rdi = t123;

    // 0x180ca1240: mov r10, r11
    r10 = v7740;

    // 0x180ca1243: mov r14, r11
    r14 = v7740;

    // 0x180ca1246: xor r10, r9
    r10 = t124;

    // 0x180ca1249: imul r10, r9
    r10 = t125;

    // 0x180ca124d: mov rcx, r10
    rcx = v7793;

    // 0x180ca1250: shr rcx, 0x3c
    rcx = t126;

    // 0x180ca1254: mov r11, r10
    r11 = v7793;

    // 0x180ca1257: shr r11, 0x20
    r11 = t127;

    // 0x180ca125b: shr r11, cl
    r11 = t128;

    // 0x180ca125e: xor rdi, r8
    rdi = t129;

    // 0x180ca1261: imul rdi, rsi
    rdi = t130;

    // 0x180ca1265: xor r11, r10
    r11 = t131;

    // 0x180ca1268: imul r11, r9
    r11 = t132;

    // 0x180ca126c: xor r11, rdi
    r11 = t133;

    // 0x180ca1279: xor r9, r11
    r9 = t134;

    // 0x180ca1286: mov r8, r14
    r8 = v7784;

    // 0x180ca1289: xor r8, rsi
    r8 = t135;

    // 0x180ca128c: imul r8, rsi
    r8 = t136;

    // 0x180ca1290: mov rcx, r8
    rcx = v7871;

    // 0x180ca1293: shr rcx, 0x3c
    rcx = t137;

    // 0x180ca1297: mov r10, r8
    r10 = v7871;

    // 0x180ca129a: shr r10, 0x20
    r10 = t138;

    // 0x180ca129e: shr r10, cl
    r10 = t139;

    // 0x180ca12a1: xor r10, r8
    r10 = t140;

    // 0x180ca12a4: imul r10, rsi
    r10 = t141;

    // 0x180ca12a8: xor r10, rdi
    r10 = t142;

    // 0x180ca12b5: xor rcx, r10
    rcx = t143;

    // 0x180ca12c6: or rcx, r9
    rcx = t144;

    // 0x180ca12c9: sete r8b
    r8 = t145;

    // 0x180ca12d7: mov r10, r14
    r10 = v7784;

    // 0x180ca12da: xor r10, r9
    r10 = t146;

    // 0x180ca12dd: imul r10, r9
    r10 = t147;

    // 0x180ca12e1: mov rcx, r10
    rcx = v7969;

    // 0x180ca12e4: shr rcx, 0x3c
    rcx = t148;

    // 0x180ca12e8: mov r11, r10
    r11 = v7969;

    // 0x180ca12eb: shr r11, 0x20
    r11 = t149;

    // 0x180ca12ef: shr r11, cl
    r11 = t150;

    // 0x180ca12f2: xor r11, r10
    r11 = t151;

    // 0x180ca12f5: imul r11, r9
    r11 = t152;

    // 0x180ca12f9: xor r11, rdi
    r11 = t153;

    // 0x180ca130c: sete r14b
    r14 = t154;

    // 0x180ca131a: mov r10, rbx
    r10 = v7542;

    // 0x180ca131d: xor r10, r9
    r10 = v8035;

    // 0x180ca1324: mov rcx, r10
    rcx = v8046;

    // 0x180ca132b: mov rdi, r10
    rdi = v8046;

    // 0x180ca1335: and r14d, r8d
    r14 = t155;

    // 0x180ca1338: or r14, qword ptr [rbp - 0x40]
    r14 = t156;

    // 0x180ca134d: mov r9, rbx
    r9 = v7542;

    // 0x180ca1350: xor r9, r8
    r9 = v8101;

    // 0x180ca1357: mov rcx, r9
    rcx = v8112;

    // 0x180ca135e: mov r10, r9
    r10 = v8112;

    // 0x180ca137f: mov r8, rbx
    r8 = v7542;

    // 0x180ca1382: mov r12, rbx
    r12 = v7542;

    // 0x180ca1385: xor r8, rsi
    r8 = v7860;

    // 0x180ca138c: mov rcx, r8
    rcx = v8179;

    // 0x180ca1393: mov r10, r8
    r10 = v8179;

    // 0x180ca13c8: mov r8, r14
    r8 = v8083;

    // 0x180ca13cf: imul r13, r14
    r13 = t157;

    // 0x180ca13d5: mov r14, r15
    r14 = v7662;

    // 0x180ca13e9: imul r8, r11
    r8 = t158;

    // 0x180ca13f7: add rsi, r8
    rsi = t159;

    // 0x180ca13fa: imul rsi, rax
    rsi = v8288;

    // 0x180ca140e: mov r10, r12
    r10 = v8170;

    // 0x180ca1411: xor r10, r9
    r10 = v8309;

    // 0x180ca1418: mov rcx, r10
    rcx = v8320;

    // 0x180ca141f: mov r11, r10
    r11 = v8320;

    // 0x180ca1430: mov r9, r15
    r9 = v7662;

    // 0x180ca144d: mov r11, r10
    r11 = v8393;

    // 0x180ca145e: mov r10, r12
    r10 = v8170;

    // 0x180ca1461: xor r10, r9
    r10 = v8399;

    // 0x180ca1468: mov rcx, r10
    rcx = v8410;

    // 0x180ca146f: mov r14, r10
    r14 = v8410;

    // 0x180ca1491: sub r8, rsi
    r8 = t160;

    // 0x180ca14a1: add rdi, r8
    rdi = t161;

    // 0x180ca14a8: mov r10, r8
    r10 = v8486;

    // 0x180ca14ab: sub r10, rdi
    r10 = v8516;

    // 0x180ca14b8: mov r12, qword ptr [rbp - 0x100]
    r12 = v4396;

    // 0x180ca14bf: mov r14, r12
    r14 = v8528;

    // 0x180ca14c2: xor r14, rbx
    r14 = v8526;

    // 0x180ca14c9: mov rcx, r14
    rcx = v8539;

    // 0x180ca14d0: mov r11, r14
    r11 = v8539;

    // 0x180ca14e4: add r9, r10
    r9 = t162;

    // 0x180ca14f8: mov rbx, r12
    rbx = v8528;

    // 0x180ca14fb: xor rbx, r10
    rbx = v8589;

    // 0x180ca1502: mov rcx, rbx
    rcx = v8600;

    // 0x180ca1509: mov r14, rbx
    r14 = v8600;

    // 0x180ca1534: mov r14, r12
    r14 = v8528;

    // 0x180ca1537: xor r14, rbx
    r14 = v8656;

    // 0x180ca153e: mov rcx, r14
    rcx = v8667;

    // 0x180ca1545: mov r15, r14
    r15 = v8667;

    // 0x180ca154c: shr r15, cl
    r15 = v8682;

    // 0x180ca1568: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2878;

    // 0x180ca158a: mov r14, r12
    r14 = v8528;

    // 0x180ca158d: xor r14, rbx
    r14 = v8760;

    // 0x180ca1594: mov rcx, r14
    rcx = v8771;

    // 0x180ca159b: mov r15, r14
    r15 = v8771;

    // 0x180ca15ce: mov r14, r12
    r14 = v8528;

    // 0x180ca15d1: xor r14, rbx
    r14 = v8844;

    // 0x180ca15d8: mov rcx, r14
    rcx = v8855;

    // 0x180ca15df: mov r15, r14
    r15 = v8855;

    // 0x180ca1600: lea r10, [r8 + r15]
    r10 = t163;

    // 0x180ca1604: sub r10, rdi
    r10 = v8922;

    // 0x180ca1607: sub r10, r9
    r10 = v8924;

    // 0x180ca1614: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7164;

    // 0x180ca1618: xor rbx, r11
    rbx = t164;

    // 0x180ca161b: imul rbx, r11
    rbx = t165;

    // 0x180ca161f: mov rcx, rbx
    rcx = v8951;

    // 0x180ca1622: shr rcx, 0x3c
    rcx = t166;

    // 0x180ca1626: mov r14, rbx
    r14 = v8951;

    // 0x180ca1629: shr r14, 0x20
    r14 = t167;

    // 0x180ca162d: shr r14, cl
    r14 = t168;

    // 0x180ca163a: add rcx, r10
    rcx = t169;

    // 0x180ca163d: mov r10, qword ptr [rbp - 0x38]
    r10 = v7504;

    // 0x180ca1644: xor r14, rbx
    r14 = t170;

    // 0x180ca1647: imul r14, r11
    r14 = t171;

    // 0x180ca164b: xor r14, qword ptr [rbp - 0x50]
    r14 = t172;

    // 0x180ca1657: add r8, r14
    r8 = t173;

    // 0x180ca165a: sub r8, rdi
    r8 = v9032;

    // 0x180ca165d: sub r8, r9
    r8 = v9040;

    // 0x180ca1660: sub r8, rcx
    r8 = v9048;

    // 0x180ca166d: add rdx, r8
    rdx = t174;

    // 0x180ca1670: add r13, qword ptr [rbp - 0x160]
    r13 = t175;

    // 0x180ca1677: add r13, rsi
    r13 = t176;

    // 0x180ca167a: add r13, rdi
    r13 = v9082;

    // 0x180ca167d: add r13, r9
    r13 = v9090;

    // 0x180ca1680: add r13, rcx
    r13 = v9098;

    // 0x180ca1687: mov r14, r10
    r14 = v8992;

    // 0x180ca1694: add r13, rcx
    r13 = t177;

    // 0x180ca1697: add r13, rdx
    r13 = v9122;

    // 0x180ca16a1: mov rdx, qword ptr [rbp - 8]
    rdx = v7486;

    // 0x180ca16c9: mov r10, rdx
    r10 = v9149;

    // 0x180ca16e4: mov r9, r8
    r9 = v9251;

    // 0x180ca16eb: or rcx, r9
    rcx = v9261;

    // 0x180ca172e: or rcx, r8
    rcx = v9366;

    // 0x180ca1767: mov r9, r8
    r9 = v9476;

    // 0x180ca176e: or rdx, r9
    rdx = v9486;

    // 0x180ca1771: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5064;

    // 0x180ca1781: mov r11, r9
    r11 = v9502;

    // 0x180ca17af: or rdx, rsi
    rdx = v9588;

    // 0x180ca17b2: sub rdx, rcx
    rdx = v9602;

    // 0x180ca17b5: mov r11, qword ptr [rbp - 0x58]
    r11 = v6986;

    // 0x180ca17bd: add rdx, rcx
    rdx = v9382;

    // 0x180ca17ca: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2912;

    // 0x180ca17d1: imul rcx, rdi
    rcx = t178;

    // 0x180ca17d5: sub rcx, rdx
    rcx = v9635;

    // 0x180ca17d8: mov r9, qword ptr [rbp - 0x10]
    r9 = v8083;

    // 0x180ca17dc: imul rcx, r9
    rcx = t179;

    // 0x180ca17e0: mov r15, rcx
    r15 = v9649;

    // 0x180ca17ed: mov r13, qword ptr [rbp - 0x70]
    r13 = v3545;

    // 0x180ca17f4: sub rcx, rdx
    rcx = v9659;

    // 0x180ca17f7: sub rcx, r15
    rcx = t180;

    // 0x180ca1804: add rsi, rcx
    rsi = t181;

    // 0x180ca1807: mov rcx, rdi
    rcx = v9633;

    // 0x180ca180a: sub rcx, rdx
    rcx = v9692;

    // 0x180ca180d: sub rcx, r15
    rcx = t182;

    // 0x180ca1810: add r15, rdx
    r15 = v9653;

    // 0x180ca1813: mov r8, qword ptr [rbp - 0x40]
    r8 = v8262;

    // 0x180ca1817: imul rsi, r8
    rsi = v9684;

    // 0x180ca181b: sub rcx, rsi
    rcx = t183;

    // 0x180ca181e: add r15, rsi
    r15 = t184;

    // 0x180ca1821: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8439;

    // 0x180ca1825: mov rdx, rdi
    rdx = v9740;

    // 0x180ca1828: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8734;

    // 0x180ca182c: or rdx, rbx
    rdx = v9744;

    // 0x180ca1833: mov r10, r14
    r10 = v9118;

    // 0x180ca1836: or rdx, r14
    rdx = v9118;

    // 0x180ca1839: mov r12, rax
    r12 = v8886;

    // 0x180ca183c: or rdx, rax
    rdx = v8886;

    // 0x180ca184a: add r15, rcx
    r15 = v9732;

    // 0x180ca1854: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3088;

    // 0x180ca185b: xor rdx, qword ptr [rbp - 0x158]
    rdx = t185;

    // 0x180ca186c: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3010;

    // 0x180ca1873: imul rcx, rsi
    rcx = t186;

    // 0x180ca1877: sub rcx, rdx
    rcx = t187;

    // 0x180ca187a: imul rcx, r9
    rcx = t188;

    // 0x180ca187e: add rcx, rdx
    rcx = t189;

    // 0x180ca1881: mov r14, qword ptr [rbp - 8]
    r14 = v7486;

    // 0x180ca1885: sub r14, rcx
    r14 = t190;

    // 0x180ca1888: imul r14, r8
    r14 = v9855;

    // 0x180ca188c: sub rsi, rcx
    rsi = t191;

    // 0x180ca188f: sub rsi, r14
    rsi = t192;

    // 0x180ca1892: mov rdx, rsi
    rdx = v9875;

    // 0x180ca1899: sub rsi, rdx
    rsi = v9875;

    // 0x180ca189c: mov rdi, rsi
    rdi = v9889;

    // 0x180ca18a9: add rsi, rdi
    rsi = t193;

    // 0x180ca18b0: mov rax, qword ptr [rbp - 0x68]
    rax = v7164;

    // 0x180ca18b4: sub rax, rcx
    rax = t194;

    // 0x180ca18b7: sub rax, r14
    rax = t195;

    // 0x180ca18ba: sub rax, rdx
    rax = v9923;

    // 0x180ca18bd: sub rax, rsi
    rax = v9931;

    // 0x180ca18d1: sub rdi, rcx
    rdi = t196;

    // 0x180ca18d4: sub rdi, r14
    rdi = t197;

    // 0x180ca18d7: sub rdi, rdx
    rdi = v9968;

    // 0x180ca18da: sub rdi, rsi
    rdi = v9976;

    // 0x180ca18dd: sub rdi, rax
    rdi = v9984;

    // 0x180ca18ea: add r8, rdi
    r8 = t198;

    // 0x180ca18ed: add r14, rcx
    r14 = t199;

    // 0x180ca18f0: add r14, rdx
    r14 = v10010;

    // 0x180ca18f3: add r14, rsi
    r14 = v10018;

    // 0x180ca18f6: add r14, rax
    r14 = v10026;

    // 0x180ca18fd: mov r9, r10
    r9 = v9764;

    // 0x180ca1904: add r14, r8
    r14 = v10034;

    // 0x180ca1907: mov rax, qword ptr [rbp - 0xc8]
    rax = v6383;

    // 0x180ca190e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6433;

    // 0x180ca1927: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6517;

    // 0x180ca1930: mov rcx, rdx
    rcx = v10109;

    // 0x180ca1937: or rdi, rcx
    rdi = v10083;

    // 0x180ca195b: or rdi, rcx
    rdi = v10166;

    // 0x180ca195e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6570;

    // 0x180ca1969: mov rax, qword ptr [rbp - 0xe0]
    rax = v6481;

    // 0x180ca1970: or rax, rcx
    rax = v10196;

    // 0x180ca198b: or r8, rax
    r8 = v10207;

    // 0x180ca198e: mov rcx, r13
    rcx = v9657;

    // 0x180ca19a4: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4622;

    // 0x180ca19ab: imul ecx, esi
    rcx = t200;

    // 0x180ca19ae: add ecx, eax
    rcx = t201;

    // 0x180ca19b0: add ecx, 0x8dde4b1c
    rcx = t202;

    // 0x180ca19b6: rol ecx, 0x1d
    rcx = t203;

    // 0x180ca19c3: imul rax, rcx
    rax = t204;

    // 0x180ca19c7: mov rbx, rdi
    rbx = v10180;

    // 0x180ca19d0: mov r13, rdi
    r13 = v10180;

    // 0x180ca19d7: imul r8, r11
    r8 = v10302;

    // 0x180ca19e5: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3023;

    // 0x180ca19ec: imul rdi, rdx
    rdi = t205;

    // 0x180ca19f0: mov rcx, rbx
    rcx = v10294;

    // 0x180ca19f6: add rdi, rcx
    rdi = t206;

    // 0x180ca19f9: mov r10, qword ptr [rbp - 0x118]
    r10 = v2805;

    // 0x180ca1a00: add r10, rcx
    r10 = t207;

    // 0x180ca1a03: add rdx, rcx
    rdx = t208;

    // 0x180ca1a06: add rax, rcx
    rax = t209;

    // 0x180ca1a09: add rcx, rsi
    rcx = t210;

    // 0x180ca1a0c: imul rdi, qword ptr [rbp - 0x10]
    rdi = t211;

    // 0x180ca1a11: sub r10, rdi
    r10 = t212;

    // 0x180ca1a14: imul r10, qword ptr [rbp - 0x40]
    r10 = v10391;

    // 0x180ca1a19: sub rdx, rdi
    rdx = t213;

    // 0x180ca1a1c: sub rdx, r10
    rdx = t214;

    // 0x180ca1a24: sub rax, rdi
    rax = t215;

    // 0x180ca1a27: sub rax, r10
    rax = t216;

    // 0x180ca1a2a: sub rax, rdx
    rax = v10431;

    // 0x180ca1a2d: mov rsi, rdx
    rsi = v10419;

    // 0x180ca1a3c: mov rdx, r12
    rdx = v9773;

    // 0x180ca1a3f: or rdx, r9
    rdx = v10046;

    // 0x180ca1a42: sub rcx, rdi
    rcx = t217;

    // 0x180ca1a45: sub rcx, r10
    rcx = t218;

    // 0x180ca1a48: sub rcx, rsi
    rcx = v10481;

    // 0x180ca1a4b: sub rcx, rax
    rcx = v10489;

    // 0x180ca1a55: add r8, rdi
    r8 = t219;

    // 0x180ca1a58: add r8, r10
    r8 = t220;

    // 0x180ca1a5b: add r8, rsi
    r8 = v10525;

    // 0x180ca1a5e: add r8, rax
    r8 = v10533;

    // 0x180ca1a61: add r8, rcx
    r8 = v10541;

    // 0x180ca1a64: mov r11, qword ptr [rbp - 0x60]
    r11 = v4588;

    // 0x180ca1a6c: or r11, qword ptr [rbp - 0x188]
    r11 = v2942;

    // 0x180ca1a73: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4396;

    // 0x180ca1a7a: mov rax, rsi
    rax = v10573;

    // 0x180ca1a92: sub rcx, rsi
    rcx = v10594;

    // 0x180ca1a98: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3036;

    // 0x180ca1a9c: sub rdx, qword ptr [rbp - 0x148]
    rdx = v10611;

    // 0x180ca1aa7: or r11, qword ptr [rbp - 0x48]
    r11 = v9746;

    // 0x180ca1aab: or r11, r9
    r11 = v10046;

    // 0x180ca1aae: or r11, r12
    r11 = v9773;

    // 0x180ca1ab1: mov rdx, rsi
    rdx = v10573;

    // 0x180ca1ab4: mov r9, rsi
    r9 = v10573;

    // 0x180ca1ac2: mov rax, qword ptr [rbp - 0xa8]
    rax = v7668;

    // 0x180ca1ac9: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7719;

    // 0x180ca1ad0: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7927;

    // 0x180ca1aea: mov r15, r9
    r15 = v10655;

    // 0x180ca1b04: mov rdx, r9
    rdx = v10655;

    // 0x180ca1b07: xor rdx, r13
    rdx = v10760;

    // 0x180ca1b0e: mov rcx, rdx
    rcx = v10771;

    // 0x180ca1b15: mov rax, rdx
    rax = v10771;

    // 0x180ca1b29: mov rsi, r9
    rsi = v10655;

    // 0x180ca1b2c: xor rsi, r10
    rsi = v10800;

    // 0x180ca1b33: mov rcx, rsi
    rcx = v10811;

    // 0x180ca1b3a: mov rdi, rsi
    rdi = v10811;

    // 0x180ca1b6c: mov rsi, r9
    rsi = v10655;

    // 0x180ca1b6f: xor rsi, rax
    rsi = v10878;

    // 0x180ca1b76: mov rcx, rsi
    rcx = v10889;

    // 0x180ca1b7d: mov r10, rsi
    r10 = v10889;

    // 0x180ca1ba8: xor r9, rsi
    r9 = v10945;

    // 0x180ca1baf: mov rcx, r9
    rcx = v10954;

    // 0x180ca1bb6: mov r13, r9
    r13 = v10954;

    // 0x180ca1bbd: shr r13, cl
    r13 = v10969;

    // 0x180ca1be1: mov r9, qword ptr [rbp - 0x180]
    r9 = v2673;

    // 0x180ca1be8: mov r13, qword ptr [rbp - 0x90]
    r13 = v9130;

    // 0x180ca1bf2: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9797;

    // 0x180ca1c0e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4588;

    // 0x180ca1c1c: or rax, r11
    rax = v11113;

    // 0x180ca1c1f: imul rax, qword ptr [rbp - 0x78]
    rax = v10613;

    // 0x180ca1c24: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3142;

    // 0x180ca1c2b: add rax, rcx
    rax = v11122;

    // 0x180ca1c35: mov rax, qword ptr [rbp - 0x128]
    rax = v3049;

    // 0x180ca1c3c: sub rax, rcx
    rax = v11147;

    // 0x180ca1c43: add rax, rcx
    rax = v11126;

    // 0x180ca1c57: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3545;

    // 0x180ca1c64: mov rdi, qword ptr [rbp - 8]
    rdi = v7486;

    // 0x180ca1c6b: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3127;

    // 0x180ca1c72: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4396;

    // 0x180ca1c79: sub rsi, rdx
    rsi = v11215;

    // 0x180ca1c80: add rsi, rdx
    rsi = v11217;

    // 0x180ca1c86: sub rdx, rdi
    rdx = v11239;

    // 0x180ca1c89: mov r10, qword ptr [rbp - 0x58]
    r10 = v6986;

    // 0x180ca1c91: add rdx, rdi
    rdx = v11208;

    // 0x180ca1ca1: xor rcx, qword ptr [rbp - 0x150]
    rcx = t221;

    // 0x180ca1cb2: mov r8, qword ptr [rbp - 0x198]
    r8 = v3062;

    // 0x180ca1cb9: imul rax, r8
    rax = t222;

    // 0x180ca1cbd: sub rax, rdx
    rax = v11289;

    // 0x180ca1cc0: mov r15, qword ptr [rbp - 0x10]
    r15 = v8083;

    // 0x180ca1cc4: imul rax, r15
    rax = t223;

    // 0x180ca1cc8: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3075;

    // 0x180ca1ccf: sub rdi, rcx
    rdi = t224;

    // 0x180ca1cd6: add rdi, rcx
    rdi = v11278;

    // 0x180ca1cd9: sub rcx, rdx
    rcx = v11278;

    // 0x180ca1cdc: sub rcx, rax
    rcx = t225;

    // 0x180ca1cdf: mov r14, qword ptr [rbp - 0x40]
    r14 = v8262;

    // 0x180ca1ce3: imul rcx, r14
    rcx = v11337;

    // 0x180ca1ce7: sub r8, rdx
    r8 = v11287;

    // 0x180ca1cea: sub r8, rax
    r8 = t226;

    // 0x180ca1ced: sub r8, rcx
    r8 = t227;

    // 0x180ca1cf8: add rax, rdx
    rax = v11303;

    // 0x180ca1cfb: add rax, rcx
    rax = t228;

    // 0x180ca1cfe: add rax, r8
    rax = v11387;

    // 0x180ca1d0f: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3273;

    // 0x180ca1d18: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3101;

    // 0x180ca1d1f: sub rcx, rax
    rcx = v11429;

    // 0x180ca1d26: add rcx, rax
    rcx = v11427;

    // 0x180ca1d30: mov r12, qword ptr [rbp - 0x28]
    r12 = v10180;

    // 0x180ca1d37: mov r8, r10
    r8 = v11254;

    // 0x180ca1d3a: imul r8, rdi
    r8 = v11464;

    // 0x180ca1d41: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3114;

    // 0x180ca1d48: add rdx, rbx
    rdx = v11478;

    // 0x180ca1d4b: mov rax, rdx
    rax = v11488;

    // 0x180ca1d55: sub rdi, rax
    rdi = v11502;

    // 0x180ca1d5c: mov r11, r14
    r11 = v11345;

    // 0x180ca1d5f: sub rdx, rax
    rdx = v11488;

    // 0x180ca1d62: sub rdx, rdi
    rdx = v11524;

    // 0x180ca1d6a: sub rbx, rax
    rbx = v11478;

    // 0x180ca1d6d: sub rbx, rdx
    rbx = v11544;

    // 0x180ca1d70: sub rbx, rdi
    rbx = v11552;

    // 0x180ca1d73: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7544;

    // 0x180ca1d7a: add rcx, rbx
    rcx = v11560;

    // 0x180ca1d7d: mov r14, qword ptr [rbp - 0x88]
    r14 = v9773;

    // 0x180ca1d88: sub rbx, rcx
    rbx = v11560;

    // 0x180ca1d8b: mov r10, rcx
    r10 = v11580;

    // 0x180ca1d98: add rcx, rbx
    rcx = v11594;

    // 0x180ca1d9b: add rax, r12
    rax = v11462;

    // 0x180ca1da1: add rax, rdi
    rax = v11518;

    // 0x180ca1da4: add rax, rdx
    rax = v11540;

    // 0x180ca1da7: add rax, r10
    rax = v11592;

    // 0x180ca1daa: mov rbx, qword ptr [rbp - 0x38]
    rbx = v9764;

    // 0x180ca1db2: add rax, rcx
    rax = v11646;

    // 0x180ca1dd4: mov r12, qword ptr [rbp - 0x20]
    r12 = v8439;

    // 0x180ca1de6: sub rax, rcx
    rax = v11696;

    // 0x180ca1de9: mov r8, qword ptr [rbp - 0x18]
    r8 = v8734;

    // 0x180ca1df1: add rax, rcx
    rax = v11692;

    // 0x180ca1df4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8904;

    // 0x180ca1dfb: sub rdx, rax
    rdx = v11720;

    // 0x180ca1e0f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9010;

    // 0x180ca1e13: sub rdx, rax
    rdx = v11744;

    // 0x180ca1e16: sub rdx, rcx
    rdx = v11746;

    // 0x180ca1e19: mov rsi, rdx
    rsi = v11754;

    // 0x180ca1e26: add rdx, rsi
    rdx = t229;

    // 0x180ca1e29: add rax, qword ptr [rbp - 0x160]
    rax = v2792;

    // 0x180ca1e30: add rax, rcx
    rax = v11774;

    // 0x180ca1e44: add rcx, rdx
    rcx = v11792;

    // 0x180ca1e60: mov rdi, r15
    rdi = v11301;

    // 0x180ca1e63: imul r10, r15
    r10 = t230;

    // 0x180ca1e67: add r10, qword ptr [rbp - 0x1a8]
    r10 = t231;

    // 0x180ca1e78: imul rdi, rax
    rdi = t232;

    // 0x180ca1e86: add rax, rdi
    rax = t233;

    // 0x180ca1e89: imul rax, r11
    rax = v11857;

    // 0x180ca1e8d: sub rdi, rax
    rdi = t234;

    // 0x180ca1e9a: add rcx, rdi
    rcx = t235;

    // 0x180ca1ea1: sub rdi, rcx
    rdi = v11869;

    // 0x180ca1eae: add rdx, rdi
    rdx = t236;

    // 0x180ca1eb1: add rdx, 0x2ffe3
    rdx = t237;

    // 0x180ca1ebc: sub rdi, rdx
    rdi = v11891;

    // 0x180ca1ec9: add rsi, rdi
    rsi = t238;

    // 0x180ca1ed0: sub rdi, rsi
    rdi = v11921;

    // 0x180ca1ed3: mov r8, rdi
    r8 = v11943;

    // 0x180ca1ee0: add rdi, r8
    rdi = t239;

    // 0x180ca1ee7: add rax, r10
    rax = t240;

    // 0x180ca1eea: add rax, rcx
    rax = v11967;

    // 0x180ca1eed: add rax, rdx
    rax = v11975;

    // 0x180ca1ef0: add rax, rsi
    rax = v11983;

    // 0x180ca1ef3: add rax, rdi
    rax = v11991;

    // 0x180ca1ef6: add rax, r13
    rax = t241;

    // 0x180ca1f03: add rcx, rax
    rcx = t242;

    // 0x180ca1f06: mov r12, r9
    r12 = v11031;

    // 0x180ca1f10: pop rbp
    rbp = v2057;

    // 0x180409e36: mov rsp, r12
    rsp = v12025;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11046;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10059;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10549;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11128;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11161;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11395;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v11321;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v11443;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11650;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11231;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d4e4: mov r14, r8
    r14 = v12059;

    // 0x18006d4e7: mov r12, rdx
    r12 = v12069;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v12067;

    // 0x18006d4f7: mov rdi, r9
    rdi = v12081;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t243;

    // 0x18006d4fe: mov r8, rdi
    r8 = v12245;

    // 0x18006d501: shr r8, 0x20
    r8 = t244;

    // 0x18006d505: mov rcx, rdi
    rcx = v12245;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t245;

    // 0x18006d50c: shr r8, cl
    r8 = t246;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v10682;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v12286;

    // 0x18006d52d: sub rcx, r15
    rcx = v12288;

    // 0x18006d539: xor rdi, r8
    rdi = t247;

    // 0x18006d53c: imul rdi, rdx
    rdi = t248;

    // 0x18006d540: xor rdi, r9
    rdi = t249;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v12284;

    // 0x18006d54f: sub rcx, r12
    rcx = v12338;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v12235;

    // 0x18006d55b: sub rax, r12
    rax = v12286;

    // 0x18006d568: imul rcx, rdi
    rcx = t250;

    // 0x18006d57b: xor r13, rcx
    r13 = t251;

    // 0x18006d57e: mov rbp, rax
    rbp = v12361;

    // 0x18006d581: mov ecx, r13d
    rcx = t252;

    // 0x18006d591: imul rcx, rdi
    rcx = t253;

    // 0x18006d59f: xor rdx, rcx
    rdx = t254;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v12415;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v12422;

    // 0x18006d5a8: add rbp, rax
    rbp = v12361;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = t255;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = t256;

    // 0x18006d5c8: imul rax, rdi
    rax = t257;

    // 0x18006d5db: xor rcx, r9
    rcx = t258;

    // 0x18006d5de: xor rcx, rax
    rcx = t259;

    // 0x18006d5eb: imul rax, rdi
    rax = t260;

    // 0x18006d5f6: sub r8, rax
    r8 = t261;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v12468;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t262;
    *(uint8_t*)0x7fff001fee4e = t263;
    *(uint8_t*)0x7fff001fee4d = t264;
    *(uint8_t*)0x7fff001fee4c = t265;
    *(uint8_t*)0x7fff001fee4b = t266;
    *(uint8_t*)0x7fff001fee4a = t267;
    *(uint8_t*)0x7fff001fee49 = t268;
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
    *(uint8_t*)0x7fff001fee7f = t269;
    *(uint8_t*)0x7fff001fee7e = t270;
    *(uint8_t*)0x7fff001fee7d = t271;
    *(uint8_t*)0x7fff001fee7c = t272;
    *(uint8_t*)0x7fff001fee7b = t273;
    *(uint8_t*)0x7fff001fee7a = t274;
    *(uint8_t*)0x7fff001fee79 = t275;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t276;
    *(uint8_t*)0x7fff001fee26 = t277;
    *(uint8_t*)0x7fff001fee25 = t278;
    *(uint8_t*)0x7fff001fee24 = t279;
    *(uint8_t*)0x7fff001fee23 = t280;
    *(uint8_t*)0x7fff001fee22 = t281;
    *(uint8_t*)0x7fff001fee21 = t282;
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
    *(uint8_t*)0x7fff001feebf = t283;
    *(uint8_t*)0x7fff001feebe = t284;
    *(uint8_t*)0x7fff001feebd = t285;
    *(uint8_t*)0x7fff001feebc = t286;
    *(uint8_t*)0x7fff001feebb = t287;
    *(uint8_t*)0x7fff001feeba = t288;
    *(uint8_t*)0x7fff001feeb9 = t289;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t290;
    *(uint8_t*)0x7fff001feec6 = t291;
    *(uint8_t*)0x7fff001feec5 = t292;
    *(uint8_t*)0x7fff001feec4 = t293;
    *(uint8_t*)0x7fff001feec3 = t294;
    *(uint8_t*)0x7fff001feec2 = t295;
    *(uint8_t*)0x7fff001feec1 = t296;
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
    *(uint8_t*)0x7fff001feee7 = t297;
    *(uint8_t*)0x7fff001feee6 = t298;
    *(uint8_t*)0x7fff001feee5 = t299;
    *(uint8_t*)0x7fff001feee4 = t300;
    *(uint8_t*)0x7fff001feee3 = t301;
    *(uint8_t*)0x7fff001feee2 = t302;
    *(uint8_t*)0x7fff001feee1 = t303;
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
    *(uint8_t*)0x7fff001feeff = t304;
    *(uint8_t*)0x7fff001feefe = t305;
    *(uint8_t*)0x7fff001feefd = t306;
    *(uint8_t*)0x7fff001feefc = t307;
    *(uint8_t*)0x7fff001feefb = t308;
    *(uint8_t*)0x7fff001feefa = t309;
    *(uint8_t*)0x7fff001feef9 = t310;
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
    *(uint8_t*)0x7fff001fef0f = t311;
    *(uint8_t*)0x7fff001fef0e = t312;
    *(uint8_t*)0x7fff001fef0d = t313;
    *(uint8_t*)0x7fff001fef0c = t314;
    *(uint8_t*)0x7fff001fef0b = t315;
    *(uint8_t*)0x7fff001fef0a = t316;
    *(uint8_t*)0x7fff001fef09 = t317;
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
    *(uint8_t*)0x7fff001fef37 = t318;
    *(uint8_t*)0x7fff001fef36 = t319;
    *(uint8_t*)0x7fff001fef35 = t320;
    *(uint8_t*)0x7fff001fef34 = t321;
    *(uint8_t*)0x7fff001fef33 = t322;
    *(uint8_t*)0x7fff001fef32 = t323;
    *(uint8_t*)0x7fff001fef31 = t324;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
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
    *(uint8_t*)0x7fff001fef7f = t332;
    *(uint8_t*)0x7fff001fef7e = t333;
    *(uint8_t*)0x7fff001fef7d = t334;
    *(uint8_t*)0x7fff001fef7c = t335;
    *(uint8_t*)0x7fff001fef7b = t336;
    *(uint8_t*)0x7fff001fef7a = t337;
    *(uint8_t*)0x7fff001fef79 = t338;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t339;
    *(uint8_t*)0x7fff001fefbe = t340;
    *(uint8_t*)0x7fff001fefbd = t341;
    *(uint8_t*)0x7fff001fefbc = t342;
    *(uint8_t*)0x7fff001fefbb = t343;
    *(uint8_t*)0x7fff001fefba = t344;
    *(uint8_t*)0x7fff001fefb9 = t345;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ecd88: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801e91cd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801e91de: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ca03b4: push rbp
    *(uint8_t*)0x7fff001fee37 = t339;
    *(uint8_t*)0x7fff001fee36 = t340;
    *(uint8_t*)0x7fff001fee35 = t341;
    *(uint8_t*)0x7fff001fee34 = t342;
    *(uint8_t*)0x7fff001fee33 = t343;
    *(uint8_t*)0x7fff001fee32 = t344;
    *(uint8_t*)0x7fff001fee31 = t345;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ca03c3: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x5f;
    *(uint8_t*)0x7fff001fecd6 = 0xe6;
    *(uint8_t*)0x7fff001fecd5 = 0x43;
    *(uint8_t*)0x7fff001fecd4 = 0x13;
    *(uint8_t*)0x7fff001fecd3 = 0x72;
    *(uint8_t*)0x7fff001fecd2 = 0xd0;
    *(uint8_t*)0x7fff001fecd1 = 0x34;
    *(uint64_t*)0x7fff001fecd0 = v2792;

    // 0x180ca03cf: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t346;
    *(uint8_t*)0x7fff001fed1e = t347;
    *(uint8_t*)0x7fff001fed1d = t348;
    *(uint8_t*)0x7fff001fed1c = t349;
    *(uint8_t*)0x7fff001fed1b = t350;
    *(uint8_t*)0x7fff001fed1a = t351;
    *(uint8_t*)0x7fff001fed19 = t352;
    *(uint64_t*)0x7fff001fed18 = v2805;

    // 0x180ca0416: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9400c8adc4faa61c;

    // 0x180ca042c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1949b4e0645643de;

    // 0x180ca0436: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2897;

    // 0x180ca043f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t353;
    *(uint8_t*)0x7fff001fed3e = t354;
    *(uint8_t*)0x7fff001fed3d = t355;
    *(uint8_t*)0x7fff001fed3c = t356;
    *(uint8_t*)0x7fff001fed3b = t357;
    *(uint8_t*)0x7fff001fed3a = t358;
    *(uint8_t*)0x7fff001fed39 = t359;
    *(uint64_t*)0x7fff001fed38 = v2912;

    // 0x180ca0452: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1949b4e0645643dd;

    // 0x180ca0459: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v2942;

    // 0x180ca0469: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2878;

    // 0x180ca0476: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x7f;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xb6;
    *(uint64_t*)0x7fff001fec88 = v2981;

    // 0x180ca0488: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t360;
    *(uint8_t*)0x7fff001fecfe = t361;
    *(uint8_t*)0x7fff001fecfd = t362;
    *(uint8_t*)0x7fff001fecfc = t363;
    *(uint8_t*)0x7fff001fecfb = t364;
    *(uint8_t*)0x7fff001fecfa = t365;
    *(uint8_t*)0x7fff001fecf9 = t366;
    *(uint64_t*)0x7fff001fecf8 = v3010;

    // 0x180ca0497: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t367;
    *(uint8_t*)0x7fff001fecf6 = t368;
    *(uint8_t*)0x7fff001fecf5 = t369;
    *(uint8_t*)0x7fff001fecf4 = t370;
    *(uint8_t*)0x7fff001fecf3 = t371;
    *(uint8_t*)0x7fff001fecf2 = t372;
    *(uint8_t*)0x7fff001fecf1 = t373;
    *(uint64_t*)0x7fff001fecf0 = v3023;

    // 0x180ca04a6: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t374;
    *(uint8_t*)0x7fff001fedbe = t375;
    *(uint8_t*)0x7fff001fedbd = t376;
    *(uint8_t*)0x7fff001fedbc = t377;
    *(uint8_t*)0x7fff001fedbb = t378;
    *(uint8_t*)0x7fff001fedba = t379;
    *(uint8_t*)0x7fff001fedb9 = t380;
    *(uint64_t*)0x7fff001fedb8 = v3036;

    // 0x180ca04b2: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t381;
    *(uint8_t*)0x7fff001fed0e = t382;
    *(uint8_t*)0x7fff001fed0d = t383;
    *(uint8_t*)0x7fff001fed0c = t384;
    *(uint8_t*)0x7fff001fed0b = t385;
    *(uint8_t*)0x7fff001fed0a = t386;
    *(uint8_t*)0x7fff001fed09 = t387;
    *(uint64_t*)0x7fff001fed08 = v3049;

    // 0x180ca04c1: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t388;
    *(uint8_t*)0x7fff001fec9e = t389;
    *(uint8_t*)0x7fff001fec9d = t390;
    *(uint8_t*)0x7fff001fec9c = t391;
    *(uint8_t*)0x7fff001fec9b = t392;
    *(uint8_t*)0x7fff001fec9a = t393;
    *(uint8_t*)0x7fff001fec99 = t394;
    *(uint64_t*)0x7fff001fec98 = v3062;

    // 0x180ca04d0: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v3075;

    // 0x180ca04df: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t395;
    *(uint8_t*)0x7fff001fece6 = t396;
    *(uint8_t*)0x7fff001fece5 = t397;
    *(uint8_t*)0x7fff001fece4 = t398;
    *(uint8_t*)0x7fff001fece3 = t399;
    *(uint8_t*)0x7fff001fece2 = t400;
    *(uint8_t*)0x7fff001fece1 = t401;
    *(uint64_t*)0x7fff001fece0 = v3088;

    // 0x180ca04ee: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t402;
    *(uint8_t*)0x7fff001fec96 = t403;
    *(uint8_t*)0x7fff001fec95 = t404;
    *(uint8_t*)0x7fff001fec94 = t405;
    *(uint8_t*)0x7fff001fec93 = t406;
    *(uint8_t*)0x7fff001fec92 = t407;
    *(uint8_t*)0x7fff001fec91 = t408;
    *(uint64_t*)0x7fff001fec90 = v3101;

    // 0x180ca04fd: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3114;

    // 0x180ca050c: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t409;
    *(uint8_t*)0x7fff001feca6 = t410;
    *(uint8_t*)0x7fff001feca5 = t411;
    *(uint8_t*)0x7fff001feca4 = t412;
    *(uint8_t*)0x7fff001feca3 = t413;
    *(uint8_t*)0x7fff001feca2 = t414;
    *(uint8_t*)0x7fff001feca1 = t415;
    *(uint64_t*)0x7fff001feca0 = v3127;

    // 0x180ca0521: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3142;

    // 0x180ca057c: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x180ca05af: lea r8d, [rax + rcx]
    *(bytes<0>*)<sym> = t416;

    // 0x180ca05b3: and r8d, edx
    *(bytes<0>*)<sym> = t417;

    // 0x180ca05c8: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t418;
    *(uint8_t*)0x7fff001fee2e = t419;
    *(uint8_t*)0x7fff001fee2d = t420;
    *(uint8_t*)0x7fff001fee2c = t421;
    *(uint8_t*)0x7fff001fee2b = t422;
    *(uint8_t*)0x7fff001fee2a = t423;
    *(uint8_t*)0x7fff001fee29 = t424;
    *(uint64_t*)0x7fff001fee28 = v3288;

    // 0x180ca05d0: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t425;
    *(uint8_t*)0x7fff001fedd6 = t426;
    *(uint8_t*)0x7fff001fedd5 = t427;
    *(uint8_t*)0x7fff001fedd4 = t428;
    *(uint8_t*)0x7fff001fedd3 = t429;
    *(uint8_t*)0x7fff001fedd2 = t430;
    *(uint8_t*)0x7fff001fedd1 = t431;
    *(uint64_t*)0x7fff001fedd0 = v3336;

    // 0x180ca05d6: cmp edi, r8d
    *(bytes<0>*)<sym> = t432;

    // 0x180ca05dc: lea r10d, [rcx + rsi]
    *(bytes<0>*)<sym> = t433;

    // 0x180ca05ed: and r11d, edx
    *(bytes<0>*)<sym> = t434;

    // 0x180ca05fe: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t435;
    *(uint8_t*)0x7fff001fee0e = t436;
    *(uint8_t*)0x7fff001fee0d = t437;
    *(uint8_t*)0x7fff001fee0c = t438;
    *(uint8_t*)0x7fff001fee0b = t439;
    *(uint8_t*)0x7fff001fee0a = t440;
    *(uint8_t*)0x7fff001fee09 = t441;
    *(uint64_t*)0x7fff001fee08 = v3417;

    // 0x180ca0602: add r9d, esi
    *(bytes<0>*)<sym> = t442;

    // 0x180ca0608: cmp ebx, r11d
    *(bytes<0>*)<sym> = t443;

    // 0x180ca0612: test r10d, 0xffffff
    *(bytes<0>*)<sym> = t434;

    // 0x180ca061d: and r11d, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x180ca0620: or r11d, r14d
    *(bytes<0>*)<sym> = t445;

    // 0x180ca0623: add r11d, r9d
    *(bytes<0>*)<sym> = t446;

    // 0x180ca0693: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x180ca0784: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3273;

    // 0x180ca0795: cmp r12d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca079f: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca07b8: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca07cb: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0816: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4142;

    // 0x180ca084c: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x6b;
    *(uint8_t*)0x7fff001fedc6 = 0xe4;
    *(uint8_t*)0x7fff001fedc5 = 0xa2;
    *(uint8_t*)0x7fff001fedc4 = 0x7;
    *(uint8_t*)0x7fff001fedc3 = 0xe;
    *(uint8_t*)0x7fff001fedc2 = 0xcc;
    *(uint8_t*)0x7fff001fedc1 = 0x2;
    *(uint64_t*)0x7fff001fedc0 = v3545;

    // 0x180ca08a5: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v4290;

    // 0x180ca08bc: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4318;

    // 0x180ca08d3: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v4351;

    // 0x180ca08e3: lea r15d, [r9 + rsi]
    *(bytes<0>*)<sym> = t447;

    // 0x180ca08e7: and r15d, edx
    *(bytes<0>*)<sym> = t448;

    // 0x180ca08fc: cmp eax, r15d
    *(bytes<0>*)<sym> = t449;

    // 0x180ca0907: add eax, esi
    *(bytes<0>*)<sym> = t450;

    // 0x180ca090f: and edx, r8d
    *(bytes<0>*)<sym> = t451;

    // 0x180ca0920: add eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t442;

    // 0x180ca0925: cmp r9d, edx
    *(bytes<0>*)<sym> = t452;

    // 0x180ca092e: test r14d, 0xffffff
    *(bytes<0>*)<sym> = t453;

    // 0x180ca0938: and edx, esi
    *(bytes<0>*)<sym> = t454;

    // 0x180ca093a: or edx, edi
    *(bytes<0>*)<sym> = t455;

    // 0x180ca093c: add edx, eax
    *(bytes<0>*)<sym> = t456;

    // 0x180ca096a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4588;

    // 0x180ca0978: lea r8d, [rcx + rsi]
    *(bytes<0>*)<sym> = t457;

    // 0x180ca0989: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v4634;

    // 0x180ca099c: and r11d, esi
    *(bytes<0>*)<sym> = t458;

    // 0x180ca099f: and r8d, esi
    *(bytes<0>*)<sym> = t458;

    // 0x180ca09af: mov r9d, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x180ca09b5: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = t460;
    *(uint8_t*)0x7fff001fecbe = t461;
    *(uint8_t*)0x7fff001fecbd = t462;
    *(uint8_t*)0x7fff001fecbc = t463;
    *(uint8_t*)0x7fff001fecbb = t464;
    *(uint8_t*)0x7fff001fecba = t465;
    *(uint8_t*)0x7fff001fecb9 = t466;
    *(uint64_t*)0x7fff001fecb8 = v4622;

    // 0x180ca09bc: shr r9d, 0xf
    *(bytes<0>*)<sym> = t467;

    // 0x180ca09ca: cmp di, r11w
    *(bytes<0>*)<sym> = t468;

    // 0x180ca09d3: cmp r8w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca09db: add r13d, edx
    *(bytes<0>*)<sym> = t469;

    // 0x180ca09e1: and r11d, esi
    *(bytes<0>*)<sym> = t470;

    // 0x180ca09ea: and esi, r13d
    *(bytes<0>*)<sym> = t471;

    // 0x180ca09ed: shl r13d, 0xf
    *(bytes<0>*)<sym> = t472;

    // 0x180ca09f1: or r13d, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x180ca09f7: mov r8d, r15d
    *(bytes<0>*)<sym> = t474;

    // 0x180ca09fa: shr r8d, 0x1e
    *(bytes<0>*)<sym> = t475;

    // 0x180ca0a01: cmp r10w, r11w
    *(bytes<0>*)<sym> = t476;

    // 0x180ca0a09: add r9d, edx
    *(bytes<0>*)<sym> = t469;

    // 0x180ca0a0c: test r9d, 0x7fff
    *(bytes<0>*)<sym> = t477;

    // 0x180ca0a1d: cmp si, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0a29: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0a44: movzx eax, r8b
    *(bytes<0>*)<sym> = t478;
    *(bytes<0>*)<sym> = t479;

    // 0x180ca0a48: shl eax, 0x1e
    *(bytes<0>*)<sym> = t480;

    // 0x180ca0a4b: and r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t481;

    // 0x180ca0a5c: add r13d, eax
    *(bytes<0>*)<sym> = t482;

    // 0x180ca0a69: mov dword ptr [rbp - 0xa0], r13d
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x180ca0a84: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4396;

    // 0x180ca0a8f: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v5064;

    // 0x180ca0a98: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0ab9: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0ac5: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0aeb: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v5201;

    // 0x180ca0b16: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v5252;

    // 0x180ca0b25: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v5274;

    // 0x180ca0b39: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5312;

    // 0x180ca0b56: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5357;

    // 0x180ca0b62: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5378;

    // 0x180ca0b69: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5396;

    // 0x180ca0b8a: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v5426;

    // 0x180ca0b94: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5470;

    // 0x180ca0ba5: mov dword ptr [rbp - 0x90], r10d
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180ca0bb2: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180ca0bc3: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5557;

    // 0x180ca0bd0: mov dword ptr [rbp - 0x104], esi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x180ca0bd6: mov dword ptr [rbp - 0x110], r15d
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x180ca0bea: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5611;

    // 0x180ca0c0a: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0c10: mov dword ptr [rbp - 0x88], r15d
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180ca0c23: mov dword ptr [rbp - 8], r15d
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180ca0c3a: mov dword ptr [rbp - 0x10c], eax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x180ca0c47: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180ca0c60: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0c8c: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180ca0ca8: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0cb7: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0cce: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0d1a: cmp esi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0d29: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0d31: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0d6d: cmp esi, edi
    *(bytes<0>*)<sym> = 0xffe;

    // 0x180ca0d75: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0db7: cmp dword ptr [rbp - 0x2c], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0ddc: cmp ebx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0dee: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0dfa: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v6433;

    // 0x180ca0dfe: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6383;

    // 0x180ca0e17: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6481;

    // 0x180ca0e2b: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6517;

    // 0x180ca0e35: mov dword ptr [rbp - 0x2c], ebx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x180ca0e42: cmp edi, edx
    *(bytes<0>*)<sym> = 0x2;

    // 0x180ca0e4a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6570;

    // 0x180ca0e53: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca0e5b: mov dword ptr [rbp - 0xd8], edx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x180ca0f7f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6986;

    // 0x180ca0fae: cmp rdi, 8
    *(bytes<0>*)<sym> = t483;

    // 0x180ca0fb2: adc ecx, 0
    *(bytes<0>*)<sym> = t484;

    // 0x180ca0ff4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7125;

    // 0x180ca1082: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t485;
    *(uint8_t*)0x7fff001fedce = t486;
    *(uint8_t*)0x7fff001fedcd = t487;
    *(uint8_t*)0x7fff001fedcc = t488;
    *(uint8_t*)0x7fff001fedcb = t489;
    *(uint8_t*)0x7fff001fedca = t490;
    *(uint8_t*)0x7fff001fedc9 = t491;
    *(uint64_t*)0x7fff001fedc8 = v7164;

    // 0x180ca10b8: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t492;
    *(uint8_t*)0x7fff001fede6 = t493;
    *(uint8_t*)0x7fff001fede5 = t494;
    *(uint8_t*)0x7fff001fede4 = t495;
    *(uint8_t*)0x7fff001fede3 = t496;
    *(uint8_t*)0x7fff001fede2 = t497;
    *(uint8_t*)0x7fff001fede1 = t498;
    *(uint64_t*)0x7fff001fede0 = v7255;

    // 0x180ca1112: mov dword ptr [r12 + rcx], edx
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint32_t*)0x7fff001ff050 = 0x0;

    // 0x180ca112a: cmp r14, rcx
    *(bytes<0>*)<sym> = t499;

    // 0x180ca1131: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7486;

    // 0x180ca113d: and ecx, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x180ca1146: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t501;
    *(uint8_t*)0x7fff001fedfe = t502;
    *(uint8_t*)0x7fff001fedfd = t503;
    *(uint8_t*)0x7fff001fedfc = t504;
    *(uint8_t*)0x7fff001fedfb = t505;
    *(uint8_t*)0x7fff001fedfa = t506;
    *(uint8_t*)0x7fff001fedf9 = t507;
    *(uint64_t*)0x7fff001fedf8 = v7504;

    // 0x180ca1166: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7544;

    // 0x180ca1171: mov qword ptr [r9 + r10], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7544;

    // 0x180ca11d7: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v7668;

    // 0x180ca1203: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v7719;

    // 0x180ca12bc: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7927;

    // 0x180ca1309: cmp r11, rcx
    *(bytes<0>*)<sym> = t508;

    // 0x180ca1335: and r14d, r8d
    *(bytes<0>*)<sym> = t509;

    // 0x180ca13cb: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t510;
    *(uint8_t*)0x7fff001fee26 = t511;
    *(uint8_t*)0x7fff001fee25 = t512;
    *(uint8_t*)0x7fff001fee24 = t513;
    *(uint8_t*)0x7fff001fee23 = t514;
    *(uint8_t*)0x7fff001fee22 = t515;
    *(uint8_t*)0x7fff001fee21 = t516;
    *(uint64_t*)0x7fff001fee20 = v8083;

    // 0x180ca13db: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8262;

    // 0x180ca1446: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb3f7b60e9d5a1c03;

    // 0x180ca147c: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8439;

    // 0x180ca148a: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0xae;
    *(uint8_t*)0x7fff001fed7e = 0xa4;
    *(uint8_t*)0x7fff001fed7d = 0x70;
    *(uint8_t*)0x7fff001fed7c = 0xcc;
    *(uint8_t*)0x7fff001fed7b = 0xf2;
    *(uint8_t*)0x7fff001fed7a = 0xa5;
    *(uint8_t*)0x7fff001fed79 = 0xea;
    *(uint64_t*)0x7fff001fed78 = v8468;

    // 0x180ca1571: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8734;

    // 0x180ca15be: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xdfa4bc0466105b8b;

    // 0x180ca15f9: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x76;
    *(uint8_t*)0x7fff001fed96 = 0x65;
    *(uint8_t*)0x7fff001fed95 = 0xc3;
    *(uint8_t*)0x7fff001fed94 = 0x88;
    *(uint8_t*)0x7fff001fed93 = 0x6a;
    *(uint8_t*)0x7fff001fed92 = 0xee;
    *(uint8_t*)0x7fff001fed91 = 0xcc;
    *(uint64_t*)0x7fff001fed90 = v8904;

    // 0x180ca164f: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t517;
    *(uint8_t*)0x7fff001fede6 = t518;
    *(uint8_t*)0x7fff001fede5 = t519;
    *(uint8_t*)0x7fff001fede4 = t520;
    *(uint8_t*)0x7fff001fede3 = t521;
    *(uint8_t*)0x7fff001fede2 = t522;
    *(uint8_t*)0x7fff001fede1 = t523;
    *(uint64_t*)0x7fff001fede0 = v9010;

    // 0x180ca169a: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t524;
    *(uint8_t*)0x7fff001feda6 = t525;
    *(uint8_t*)0x7fff001feda5 = t526;
    *(uint8_t*)0x7fff001feda4 = t527;
    *(uint8_t*)0x7fff001feda3 = t528;
    *(uint8_t*)0x7fff001feda2 = t529;
    *(uint8_t*)0x7fff001feda1 = t530;
    *(uint64_t*)0x7fff001feda0 = v9130;

    // 0x180ca16d1: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ca16d8: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ca16f9: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca1713: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca1753: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca175b: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180ca178e: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca182f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9746;

    // 0x180ca183f: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9775;

    // 0x180ca184d: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t531;
    *(uint8_t*)0x7fff001fed46 = t532;
    *(uint8_t*)0x7fff001fed45 = t533;
    *(uint8_t*)0x7fff001fed44 = t534;
    *(uint8_t*)0x7fff001fed43 = t535;
    *(uint8_t*)0x7fff001fed42 = t536;
    *(uint8_t*)0x7fff001fed41 = t537;
    *(uint64_t*)0x7fff001fed40 = v9797;

    // 0x180ca1900: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9764;

    // 0x180ca1921: cmp edi, 0x29
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca193c: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca19ab: imul ecx, esi
    *(bytes<0>*)<sym> = t538;

    // 0x180ca19ae: add ecx, eax
    *(bytes<0>*)<sym> = t539;

    // 0x180ca19b0: add ecx, 0x8dde4b1c
    *(bytes<0>*)<sym> = t540;

    // 0x180ca19d3: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10180;

    // 0x180ca1a35: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9773;

    // 0x180ca1aa3: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t541;
    *(uint8_t*)0x7fff001fedbe = t542;
    *(uint8_t*)0x7fff001fedbd = t543;
    *(uint8_t*)0x7fff001fedbc = t544;
    *(uint8_t*)0x7fff001fedbb = t545;
    *(uint8_t*)0x7fff001fedba = t546;
    *(uint8_t*)0x7fff001fedb9 = t547;
    *(uint64_t*)0x7fff001fedb8 = v10613;

    // 0x180ca1abb: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180ca1ad7: mov qword ptr [rdi + rax], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v10682;

    // 0x180ca1adb: cmp rcx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca1bef: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = t548;
    *(uint8_t*)0x7fff001fee46 = t549;
    *(uint8_t*)0x7fff001fee45 = t550;
    *(uint8_t*)0x7fff001fee44 = t551;
    *(uint8_t*)0x7fff001fee43 = t552;
    *(uint8_t*)0x7fff001fee42 = t553;
    *(uint8_t*)0x7fff001fee41 = t554;
    *(uint64_t*)0x7fff001fee40 = v11033;

    // 0x180ca1bf9: mov qword ptr [r9 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t555;
    *(uint8_t*)0x7fff001fee7e = t556;
    *(uint8_t*)0x7fff001fee7d = t557;
    *(uint8_t*)0x7fff001fee7c = t558;
    *(uint8_t*)0x7fff001fee7b = t559;
    *(uint8_t*)0x7fff001fee7a = t560;
    *(uint8_t*)0x7fff001fee79 = t561;
    *(uint64_t*)0x7fff001fee78 = v11046;

    // 0x180ca1bfd: mov qword ptr [r9 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t562;
    *(uint8_t*)0x7fff001feebe = t563;
    *(uint8_t*)0x7fff001feebd = t564;
    *(uint8_t*)0x7fff001feebc = t565;
    *(uint8_t*)0x7fff001feebb = t566;
    *(uint8_t*)0x7fff001feeba = t567;
    *(uint8_t*)0x7fff001feeb9 = t568;
    *(uint64_t*)0x7fff001feeb8 = v10059;

    // 0x180ca1c01: mov qword ptr [r9 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t569;
    *(uint8_t*)0x7fff001feec6 = t570;
    *(uint8_t*)0x7fff001feec5 = t571;
    *(uint8_t*)0x7fff001feec4 = t572;
    *(uint8_t*)0x7fff001feec3 = t573;
    *(uint8_t*)0x7fff001feec2 = t574;
    *(uint8_t*)0x7fff001feec1 = t575;
    *(uint64_t*)0x7fff001feec0 = v10549;

    // 0x180ca1c2e: mov qword ptr [r9 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t576;
    *(uint8_t*)0x7fff001feee6 = t577;
    *(uint8_t*)0x7fff001feee5 = t578;
    *(uint8_t*)0x7fff001feee4 = t579;
    *(uint8_t*)0x7fff001feee3 = t580;
    *(uint8_t*)0x7fff001feee2 = t581;
    *(uint8_t*)0x7fff001feee1 = t582;
    *(uint64_t*)0x7fff001feee0 = v11128;

    // 0x180ca1c46: mov qword ptr [r9 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v11161;

    // 0x180ca1d01: mov qword ptr [r9 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t583;
    *(uint8_t*)0x7fff001fef0e = t584;
    *(uint8_t*)0x7fff001fef0d = t585;
    *(uint8_t*)0x7fff001fef0c = t586;
    *(uint8_t*)0x7fff001fef0b = t587;
    *(uint8_t*)0x7fff001fef0a = t588;
    *(uint8_t*)0x7fff001fef09 = t589;
    *(uint64_t*)0x7fff001fef08 = v11395;

    // 0x180ca1d08: mov qword ptr [r9 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t590;
    *(uint8_t*)0x7fff001fef3e = t591;
    *(uint8_t*)0x7fff001fef3d = t592;
    *(uint8_t*)0x7fff001fef3c = t593;
    *(uint8_t*)0x7fff001fef3b = t594;
    *(uint8_t*)0x7fff001fef3a = t595;
    *(uint8_t*)0x7fff001fef39 = t596;
    *(uint64_t*)0x7fff001fef38 = v11321;

    // 0x180ca1d29: mov qword ptr [r9 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v11443;

    // 0x180ca1db5: mov qword ptr [r9 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v11650;

    // 0x180ca1dbc: mov qword ptr [r9 + 0x178], rsi
    *(uint64_t*)0x7fff001fefb8 = v11231;

    // 0x180ca1e47: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11804;

    // 0x180409e39: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x9e;
    *(uint64_t*)0x7fff001fee38 = 0x180409e3e;

    // 0x180409e46: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x9e;
    *(uint64_t*)0x7fff001feff8 = 0x180409e4b;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t597;
    *(uint8_t*)0x7fff001feff6 = t598;
    *(uint8_t*)0x7fff001feff5 = t599;
    *(uint8_t*)0x7fff001feff4 = t600;
    *(uint8_t*)0x7fff001feff3 = t601;
    *(uint8_t*)0x7fff001feff2 = t602;
    *(uint8_t*)0x7fff001feff1 = t603;
    *(uint64_t*)0x7fff001feff0 = v12075;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v12079;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v12099;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = t604;
    *(uint8_t*)0x7fff001fefde = t605;
    *(uint8_t*)0x7fff001fefdd = t606;
    *(uint8_t*)0x7fff001fefdc = t607;
    *(uint8_t*)0x7fff001fefdb = t608;
    *(uint8_t*)0x7fff001fefda = t609;
    *(uint8_t*)0x7fff001fefd9 = t610;
    *(uint64_t*)0x7fff001fefd8 = v12089;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t611;
    *(uint8_t*)0x7fff001fefd6 = t612;
    *(uint8_t*)0x7fff001fefd5 = t613;
    *(uint8_t*)0x7fff001fefd4 = t614;
    *(uint8_t*)0x7fff001fefd3 = t615;
    *(uint8_t*)0x7fff001fefd2 = t616;
    *(uint8_t*)0x7fff001fefd1 = t617;
    *(uint64_t*)0x7fff001fefd0 = v12095;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t618;
    *(uint8_t*)0x7fff001fefce = t619;
    *(uint8_t*)0x7fff001fefcd = t620;
    *(uint8_t*)0x7fff001fefcc = t621;
    *(uint8_t*)0x7fff001fefcb = t622;
    *(uint8_t*)0x7fff001fefca = t623;
    *(uint8_t*)0x7fff001fefc9 = t624;
    *(uint64_t*)0x7fff001fefc8 = v12053;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v12109;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t625;
    *(uint8_t*)0x7fff001fefbe = t626;
    *(uint8_t*)0x7fff001fefbd = t627;
    *(uint8_t*)0x7fff001fefbc = t628;
    *(uint8_t*)0x7fff001fefbb = t629;
    *(uint8_t*)0x7fff001fefba = t630;
    *(uint8_t*)0x7fff001fefb9 = t631;
    *(uint64_t*)0x7fff001fefb8 = v12087;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v12235;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v12235;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t632;
    *(uint8_t*)0x7fff001fefb6 = t633;
    *(uint8_t*)0x7fff001fefb5 = t634;
    *(uint8_t*)0x7fff001fefb4 = t635;
    *(uint8_t*)0x7fff001fefb3 = t636;
    *(uint8_t*)0x7fff001fefb2 = t637;
    *(uint8_t*)0x7fff001fefb1 = t638;
    *(uint64_t*)0x7fff001fefb0 = v12237;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v12340;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v12282;

    // 0x18006d581: mov ecx, r13d
    *(bytes<0>*)<sym> = t639;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = t640;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t641;
    *(uint8_t*)0x7fff001fefae = t642;
    *(uint8_t*)0x7fff001fefad = t643;
    *(uint8_t*)0x7fff001fefac = t644;
    *(uint8_t*)0x7fff001fefab = t645;
    *(uint8_t*)0x7fff001fefaa = t646;
    *(uint8_t*)0x7fff001fefa9 = t647;
    *(uint64_t*)0x7fff001fefa8 = v12359;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = t648;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t649;
    *(uint8_t*)0x7fff001fefa6 = t650;
    *(uint8_t*)0x7fff001fefa5 = t651;
    *(uint8_t*)0x7fff001fefa4 = t652;
    *(uint8_t*)0x7fff001fefa3 = t653;
    *(uint8_t*)0x7fff001fefa2 = t654;
    *(uint8_t*)0x7fff001fefa1 = t655;
    *(uint64_t*)0x7fff001fefa0 = v12081;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x9d677872196784fb: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t656;
    *(uint8_t*)0xb9eac30525931914 = t656;

    // 0x9d677872196784fd: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t657;
    *(uint8_t*)0xb9eac30525931914 = t657;

    // 0x9d677872196784ff: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t658;
    *(uint8_t*)0xb9eac30525931914 = t658;

    // 0x9d67787219678501: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t659;
    *(uint8_t*)0xb9eac30525931914 = t659;

    // 0x9d67787219678503: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t660;
    *(uint8_t*)0xb9eac30525931914 = t660;

    // 0x9d67787219678505: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t661;
    *(uint8_t*)0xb9eac30525931914 = t661;

    // 0x9d67787219678507: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t662;
    *(uint8_t*)0xb9eac30525931914 = t662;

    // 0x9d67787219678509: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t663;
    *(uint8_t*)0xb9eac30525931914 = t663;

    // 0x9d6778721967850b: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t664;
    *(uint8_t*)0xb9eac30525931914 = t664;

    // 0x9d6778721967850d: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t665;
    *(uint8_t*)0xb9eac30525931914 = t665;

    // 0x9d6778721967850f: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t666;
    *(uint8_t*)0xb9eac30525931914 = t666;

    // 0x9d67787219678511: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t667;
    *(uint8_t*)0xb9eac30525931914 = t667;

    // 0x9d67787219678513: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t668;
    *(uint8_t*)0xb9eac30525931914 = t668;

    // 0x9d67787219678515: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t669;
    *(uint8_t*)0xb9eac30525931914 = t669;

    // 0x9d67787219678517: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t670;
    *(uint8_t*)0xb9eac30525931914 = t670;

    // 0x9d67787219678519: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t671;
    *(uint8_t*)0xb9eac30525931914 = t671;

    // 0x9d6778721967851b: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t672;
    *(uint8_t*)0xb9eac30525931914 = t672;

    // 0x9d6778721967851d: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t673;
    *(uint8_t*)0xb9eac30525931914 = t673;

    // 0x9d6778721967851f: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t674;
    *(uint8_t*)0xb9eac30525931914 = t674;

    // 0x9d67787219678521: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t675;
    *(uint8_t*)0xb9eac30525931914 = t675;

    // 0x9d67787219678523: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t676;
    *(uint8_t*)0xb9eac30525931914 = t676;

    // 0x9d67787219678525: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t677;
    *(uint8_t*)0xb9eac30525931914 = t677;

    // 0x9d67787219678527: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t678;
    *(uint8_t*)0xb9eac30525931914 = t678;

    // 0x9d67787219678529: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t679;
    *(uint8_t*)0xb9eac30525931914 = t679;

    // 0x9d6778721967852b: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t680;
    *(uint8_t*)0xb9eac30525931914 = t680;

    // 0x9d6778721967852d: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t681;
    *(uint8_t*)0xb9eac30525931914 = t681;

    // 0x9d6778721967852f: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t682;
    *(uint8_t*)0xb9eac30525931914 = t682;

    // 0x9d67787219678531: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t683;
    *(uint8_t*)0xb9eac30525931914 = t683;

    // 0x9d67787219678533: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t684;
    *(uint8_t*)0xb9eac30525931914 = t684;

    // 0x9d67787219678535: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t685;
    *(uint8_t*)0xb9eac30525931914 = t685;

    // 0x9d67787219678537: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t686;
    *(uint8_t*)0xb9eac30525931914 = t686;

    // 0x9d67787219678539: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t687;
    *(uint8_t*)0xb9eac30525931914 = t687;

    // 0x9d6778721967853b: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t688;
    *(uint8_t*)0xb9eac30525931914 = t688;

    // 0x9d6778721967853d: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t689;
    *(uint8_t*)0xb9eac30525931914 = t689;

    // 0x9d6778721967853f: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t690;
    *(uint8_t*)0xb9eac30525931914 = t690;

    // 0x9d67787219678541: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t691;
    *(uint8_t*)0xb9eac30525931914 = t691;

    // 0x9d67787219678543: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t692;
    *(uint8_t*)0xb9eac30525931914 = t692;

    // 0x9d67787219678545: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t693;
    *(uint8_t*)0xb9eac30525931914 = t693;

    // 0x9d67787219678547: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t694;
    *(uint8_t*)0xb9eac30525931914 = t694;

    // 0x9d67787219678549: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t695;
    *(uint8_t*)0xb9eac30525931914 = t695;

    // 0x9d6778721967854b: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t696;
    *(uint8_t*)0xb9eac30525931914 = t696;
```
