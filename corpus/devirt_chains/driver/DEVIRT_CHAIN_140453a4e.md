# Devirtualized pseudocode — chain driver_140453a4e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140453a4e` |
| seed | `0x82381ca0b64aa983` |
| insns_emulated | `4000` |
| expected_insns | `10164` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142951836` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3646 |
| raw mem_writes | 2301 |
| stmts after lifting | 5947 |
| constant-only writes before fold | 4352 |
| constant-only writes after fold  | 4352 |
| byte-stores coalesced | 213 |
| stmts killed by DCE | 3094 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x90542706c2015a60
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feaa0
   rip = 0x14295183a
```

## CSE common sub-expressions

```
    t1 = (v3024 - v3357)
    t2 = (v3468 - v3466)
    t3 = (v3470 + v3459)
    t4 = (v3486 + v3478)
    t5 = concat(extract<63:8>(v2054), 0x0)
    t6 = concat(extract<63:8>(v2054), 0x1)
    t7 = (v11812 - v11806)
    t8 = (v11806 + v11704)
    t9 = (v11933 * v11956)
   t10 = (v11966 - 0x1)
   t11 = (v11958 >> 0x2a)
   t12 = (v11964 & v11982)
   t13 = concat(0x0, (((~(v12000) & ~(v12004)) == 1) ? 0x1 : 0x0))
   t14 = (v11968 & v11982)
   t15 = zext<?>(v12023)
   t16 = zext<?>(v12026)
   t17 = (v12044 + v11956)
   t18 = (v12046 + v12037)
   t19 = (v12024 << 0x2a)
   t20 = (v12062 | v11984)
   t21 = zext<?>(v12076)
   t22 = zext<?>(v12084)
   t23 = zext<?>(v12092)
   t24 = (v12054 >> 0x3f)
   t25 = zext<?>(v12107)
   t26 = concat(extract<63:8>(v12108), (extract<7:0>(v12100) & extract<7:0>(v12092)))
   t27 = (v12119 ^ v12117)
   t28 = (v12121 * v12117)
   t29 = (v12132 >> 0x3c)
   t30 = (v12141 >> 0x20)
   t31 = (v12143 >> (zext<64>(extract<7:0>(v12134)) & 0x3f))
   t32 = concat(extract<63:8>(v12108), ((extract<7:0>(v12100) & extract<7:0>(v12092)) ^ extract<7:0>(v12092)))
   t33 = (v12150 ^ v12128)
   t34 = (v12164 * v12117)
   t35 = (v12177 ^ v12175)
   t36 = (v12179 * v12175)
   t37 = (v12190 >> 0x3c)
   t38 = (v12199 >> 0x20)
   t39 = (v12201 >> (zext<64>(extract<7:0>(v12192)) & 0x3f))
   t40 = (v12208 ^ v12186)
   t41 = (v12215 * v12175)
   t42 = (v12222 ^ v12171)
   t43 = (v12233 ^ v12226)
   t44 = (v12244 ^ v12242)
   t45 = (v12246 * v12242)
   t46 = (v12257 >> 0x3c)
   t47 = (v12266 >> 0x20)
   t48 = (v12268 >> (zext<64>(extract<7:0>(v12259)) & 0x3f))
   t49 = (v12275 ^ v12253)
   t50 = (v12282 * v12242)
   t51 = (v12289 ^ v12171)
   t52 = (v12300 ^ v12293)
   t53 = (v12069 ^ v12309)
   t54 = (v12311 * v12309)
   t55 = (v12322 >> 0x3c)
   t56 = (v12331 >> 0x20)
   t57 = (v12333 >> (zext<64>(extract<7:0>(v12324)) & 0x3f))
   t58 = (v12302 | v12235)
   t59 = (v12340 ^ v12318)
   t60 = (v12354 * v12309)
   t61 = (v12361 ^ v12171)
   t62 = (v12372 ^ v12365)
   t63 = (v12374 | v12347)
   t64 = concat(extract<63:8>(v12347), ((v12386 == 0) ? 0x1 : 0x0))
   t65 = concat(extract<63:8>(v12108), ~(((extract<7:0>(v12100) & extract<7:0>(v12092)) ^ extract<7:0>(v12092))))
   t66 = concat(extract<63:8>(v12347), (((v12386 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12100) & extract<7:0>(v12092)) ^ extract<7:0>(v12092)))))
   t67 = concat(extract<63:8>(v12100), (extract<7:0>(v12100) & (((v12386 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12100) & extract<7:0>(v12092)) ^ extract<7:0>(v12092))))))
   t68 = concat(extract<63:8>(v12100), ((extract<7:0>(v12100) & (((v12386 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12100) & extract<7:0>(v12092)) ^ extract<7:0>(v12092))))) ^ (((v12386 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12100) & extract<7:0>(v12092)) ^ extract<7:0>(v12092))))))
   t69 = zext<?>(v12443)
   t70 = (v11914 * v12444)
   t71 = (v12411 + v12457)
   t72 = (v12461 - v11862)
   t73 = (v12477 + v12469)
   t74 = concat(extract<63:8>(v13858), 0x0)
   t75 = (v13914 ^ v13910)
   t76 = (v13916 * v13910)
   t77 = (v13927 >> 0x3c)
   t78 = (v13936 >> 0x20)
   t79 = (v13938 >> (zext<64>(extract<7:0>(v13929)) & 0x3f))
   t80 = (v13945 ^ v13923)
   t81 = (v13962 * v13910)
   t82 = (v13975 ^ v13973)
   t83 = (v13977 * v13973)
   t84 = (v13988 >> 0x3c)
   t85 = (v13997 >> 0x20)
   t86 = (v13999 >> (zext<64>(extract<7:0>(v13990)) & 0x3f))
   t87 = (v14006 ^ v13984)
   t88 = (v14013 * v13973)
   t89 = (v13969 ^ v14020)
   t90 = concat(0x634bccec55295, ((v14083 == 1) ? 0x1 : 0x0))
   t91 = (v14093 ^ v14091)
   t92 = (v14095 * v14091)
   t93 = (v14106 >> 0x3c)
   t94 = (v14115 >> 0x20)
   t95 = (v14117 >> (zext<64>(extract<7:0>(v14108)) & 0x3f))
   t96 = (v14124 ^ v14102)
   t97 = (v14131 * v14091)
   t98 = (v14138 ^ v14020)
   t99 = concat(0x0, ((v14164 == 1) ? 0x1 : 0x0))
  t100 = (v14181 ^ v14179)
  t101 = (v14183 * v14179)
  t102 = (v14194 >> 0x3c)
  t103 = (v14203 >> 0x20)
  t104 = (v14205 >> (zext<64>(extract<7:0>(v14196)) & 0x3f))
  t105 = (v14212 ^ v14190)
  t106 = (v14219 * v14179)
  t107 = zext<?>(v14230)
  t108 = concat(extract<63:8>(v14231), (((v14083 == 1) ? 0x1 : 0x0) & ((v14164 == 1) ? 0x1 : 0x0)))
  t109 = concat(extract<63:8>(v14231), 0x0)
  t110 = (v14226 ^ v14020)
  t111 = concat(0x0, ((v14269 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v14273)
  t113 = (v13912 ^ v14283)
  t114 = (v14285 * v14283)
  t115 = (v14296 >> 0x3c)
  t116 = (v14305 >> 0x20)
  t117 = (v14307 >> (zext<64>(extract<7:0>(v14298)) & 0x3f))
  t118 = (v14314 ^ v14292)
  t119 = (v14321 * v14283)
  t120 = (v14328 ^ v14020)
  t121 = (v14392 + v14384)
  t122 = (v14502 * v14504)
  t123 = (v14581 * v14504)
  t124 = (v14601 * v2972)
  t125 = zext<?>(v14607)
  t126 = zext<?>(v14610)
  t127 = zext<?>(v14618)
  t128 = zext<?>(v14629)
  t129 = zext<?>(v14634)
  t130 = zext<?>(v14642)
  t131 = zext<?>(v14651)
  t132 = zext<?>(v14660)
  t133 = zext<?>(v14669)
  t134 = (v14677 >> 0x17)
  t135 = (v14686 >> 0x16)
  t136 = zext<?>(v14695)
  t137 = concat(0x0, ((v14712 == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, (((~(v14729) & ~(v14733)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v14737)
  t140 = zext<?>(v14748)
  t141 = zext<?>(v14753)
  t142 = zext<?>(v14761)
  t143 = zext<?>(v14770)
  t144 = zext<?>(v14779)
  t145 = (v14771 << 0x17)
  t146 = (v14670 | v14787)
  t147 = (v14814 >> 0x2e)
  t148 = (v14801 >> 0x2d)
  t149 = zext<?>(v14830)
  t150 = concat(0x0, ((v14850 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v14854)
  t152 = concat(0x0, ((v14871 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v14879)
  t154 = zext<?>(v14887)
  t155 = zext<?>(v14896)
  t156 = concat(0x0, ((v14917 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v14921)
  t158 = concat(0x0, (((~(v14938) & ~(v14942)) == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v14946)
  t160 = zext<?>(v14954)
  t161 = zext<?>(v14962)
  t162 = zext<?>(v14971)
  t163 = (v14794 & v14980)
  t164 = zext<?>(v14989)
  t165 = (v14990 << 0x2e)
  t166 = (v14982 | v14998)
  t167 = (v15031 * v2805)
  t168 = (v14597 + v15012)
  t169 = zext<?>(v22697)
  t170 = concat(extract<63:8>(v22698), (((v14269 == 1) ? 0x1 : 0x0) & ((v14083 == 1) ? 0x1 : 0x0)))
  t171 = concat(extract<63:8>(v22698), 0x0)
  t172 = concat(extract<63:8>(v22949), ~(v12442))
  t173 = concat(extract<63:8>(v22949), (~(v12442) | 0x1))
  t174 = zext<?>(v22961)
  t175 = zext<?>(v22966)
  t176 = (v22981 * v22974)
  t177 = (v22987 + v22983)
  t178 = (v22989 * v2946)
  t179 = (v23022 * v23018)
  t180 = (v23018 * v23028)
  t181 = (v23034 * v23028)
  t182 = (v23036 + v23024)
  t183 = (v23028 + v23040)
  t184 = (v23048 + 0x1)
  t185 = (v23030 + v23016)
  t186 = (v23093 * v23016)
  t187 = (v23095 * v23101)
  t188 = (v23103 + v23085)
  t189 = (v23107 + v23101)
  t190 = (v23115 + 0x1)
  t191 = (v23097 + v23085)
  t192 = (v23288 * v23290)
  t193 = (v23314 * v23290)
  t194 = (v23455 * v22974)
  t195 = (v23461 + v23457)
  t196 = (v23463 * v3037)
  t197 = (v23486 * v22974)
  t198 = (v23492 + v23488)
  t199 = (v23494 * v3050)
  t200 = extract<63:56>(v2048)
  t201 = extract<55:48>(v2048)
  t202 = extract<47:40>(v2048)
  t203 = extract<39:32>(v2048)
  t204 = extract<31:24>(v2048)
  t205 = extract<23:16>(v2048)
  t206 = extract<15:8>(v2048)
  t207 = extract<63:56>(v2050)
  t208 = extract<55:48>(v2050)
  t209 = extract<47:40>(v2050)
  t210 = extract<39:32>(v2050)
  t211 = extract<31:24>(v2050)
  t212 = extract<23:16>(v2050)
  t213 = extract<15:8>(v2050)
  t214 = extract<63:56>(v2054)
  t215 = extract<55:48>(v2054)
  t216 = extract<47:40>(v2054)
  t217 = extract<39:32>(v2054)
  t218 = extract<31:24>(v2054)
  t219 = extract<23:16>(v2054)
  t220 = extract<15:8>(v2054)
  t221 = extract<63:56>(v2058)
  t222 = extract<55:48>(v2058)
  t223 = extract<47:40>(v2058)
  t224 = extract<39:32>(v2058)
  t225 = extract<31:24>(v2058)
  t226 = extract<23:16>(v2058)
  t227 = extract<15:8>(v2058)
  t228 = extract<63:56>(v2056)
  t229 = extract<55:48>(v2056)
  t230 = extract<47:40>(v2056)
  t231 = extract<39:32>(v2056)
  t232 = extract<31:24>(v2056)
  t233 = extract<23:16>(v2056)
  t234 = extract<15:8>(v2056)
  t235 = extract<63:56>(v2051)
  t236 = extract<55:48>(v2051)
  t237 = extract<47:40>(v2051)
  t238 = extract<39:32>(v2051)
  t239 = extract<31:24>(v2051)
  t240 = extract<23:16>(v2051)
  t241 = extract<15:8>(v2051)
  t242 = extract<63:56>(v2053)
  t243 = extract<55:48>(v2053)
  t244 = extract<47:40>(v2053)
  t245 = extract<39:32>(v2053)
  t246 = extract<31:24>(v2053)
  t247 = extract<23:16>(v2053)
  t248 = extract<15:8>(v2053)
  t249 = extract<63:56>(v2055)
  t250 = extract<55:48>(v2055)
  t251 = extract<47:40>(v2055)
  t252 = extract<39:32>(v2055)
  t253 = extract<31:24>(v2055)
  t254 = extract<23:16>(v2055)
  t255 = extract<15:8>(v2055)
  t256 = extract<63:56>(v2057)
  t257 = extract<55:48>(v2057)
  t258 = extract<47:40>(v2057)
  t259 = extract<39:32>(v2057)
  t260 = extract<31:24>(v2057)
  t261 = extract<23:16>(v2057)
  t262 = extract<15:8>(v2057)
  t263 = extract<63:56>(v2403)
  t264 = extract<55:48>(v2403)
  t265 = extract<47:40>(v2403)
  t266 = extract<39:32>(v2403)
  t267 = extract<31:24>(v2403)
  t268 = extract<23:16>(v2403)
  t269 = extract<15:8>(v2403)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2049)
  t278 = extract<55:48>(v2049)
  t279 = extract<47:40>(v2049)
  t280 = extract<39:32>(v2049)
  t281 = extract<31:24>(v2049)
  t282 = extract<23:16>(v2049)
  t283 = extract<15:8>(v2049)
  t284 = extract<63:56>(v2805)
  t285 = extract<55:48>(v2805)
  t286 = extract<47:40>(v2805)
  t287 = extract<39:32>(v2805)
  t288 = extract<31:24>(v2805)
  t289 = extract<23:16>(v2805)
  t290 = extract<15:8>(v2805)
  t291 = extract<63:56>(v2959)
  t292 = extract<55:48>(v2959)
  t293 = extract<47:40>(v2959)
  t294 = extract<39:32>(v2959)
  t295 = extract<31:24>(v2959)
  t296 = extract<23:16>(v2959)
  t297 = extract<15:8>(v2959)
  t298 = extract<63:56>(v2972)
  t299 = extract<55:48>(v2972)
  t300 = extract<47:40>(v2972)
  t301 = extract<39:32>(v2972)
  t302 = extract<31:24>(v2972)
  t303 = extract<23:16>(v2972)
  t304 = extract<15:8>(v2972)
  t305 = extract<63:56>(v2998)
  t306 = extract<55:48>(v2998)
  t307 = extract<47:40>(v2998)
  t308 = extract<39:32>(v2998)
  t309 = extract<31:24>(v2998)
  t310 = extract<23:16>(v2998)
  t311 = extract<15:8>(v2998)
  t312 = extract<63:56>(v3024)
  t313 = extract<55:48>(v3024)
  t314 = extract<47:40>(v3024)
  t315 = extract<39:32>(v3024)
  t316 = extract<31:24>(v3024)
  t317 = extract<23:16>(v3024)
  t318 = extract<15:8>(v3024)
  t319 = extract<63:56>(v3037)
  t320 = extract<55:48>(v3037)
  t321 = extract<47:40>(v3037)
  t322 = extract<39:32>(v3037)
  t323 = extract<31:24>(v3037)
  t324 = extract<23:16>(v3037)
  t325 = extract<15:8>(v3037)
  t326 = extract<63:56>(v3050)
  t327 = extract<55:48>(v3050)
  t328 = extract<47:40>(v3050)
  t329 = extract<39:32>(v3050)
  t330 = extract<31:24>(v3050)
  t331 = extract<23:16>(v3050)
  t332 = extract<15:8>(v3050)
  t333 = extract<63:56>(v3063)
  t334 = extract<55:48>(v3063)
  t335 = extract<47:40>(v3063)
  t336 = extract<39:32>(v3063)
  t337 = extract<31:24>(v3063)
  t338 = extract<23:16>(v3063)
  t339 = extract<15:8>(v3063)
  t340 = extract<63:56>(v3076)
  t341 = extract<55:48>(v3076)
  t342 = extract<47:40>(v3076)
  t343 = extract<39:32>(v3076)
  t344 = extract<31:24>(v3076)
  t345 = extract<23:16>(v3076)
  t346 = extract<15:8>(v3076)
  t347 = extract<63:56>(v3115)
  t348 = extract<55:48>(v3115)
  t349 = extract<47:40>(v3115)
  t350 = extract<39:32>(v3115)
  t351 = extract<31:24>(v3115)
  t352 = extract<23:16>(v3115)
  t353 = extract<15:8>(v3115)
  t354 = extract<63:56>(v3488)
  t355 = extract<55:48>(v3488)
  t356 = extract<47:40>(v3488)
  t357 = extract<39:32>(v3488)
  t358 = extract<31:24>(v3488)
  t359 = extract<23:16>(v3488)
  t360 = extract<15:8>(v3488)
  t361 = extract<63:56>(v11841)
  t362 = extract<55:48>(v11841)
  t363 = extract<47:40>(v11841)
  t364 = extract<39:32>(v11841)
  t365 = extract<31:24>(v11841)
  t366 = extract<23:16>(v11841)
  t367 = extract<15:8>(v11841)
  t368 = -(v11984)
  t369 = (v12008 - v11984)
  t370 = extract<31:0>((v12006 + v11975))
  t371 = ((extract<31:0>(v12006) + extract<31:0>(v11975)) + zext<?>(v12017))
  t372 = (v12026 - 0x1)
  t373 = (v12076 >> 0x15)
  t374 = (v12084 & 0x1)
  t375 = extract<31:0>(v12100)
  t376 = ((extract<7:0>(v12100) & (((v12386 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12100) & extract<7:0>(v12092)) ^ extract<7:0>(v12092))))) ^ (((v12386 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12100) & extract<7:0>(v12092)) ^ extract<7:0>(v12092)))))
  t377 = zext<?>(v12442)
  t378 = extract<63:56>(v12444)
  t379 = extract<55:48>(v12444)
  t380 = extract<47:40>(v12444)
  t381 = extract<39:32>(v12444)
  t382 = extract<31:24>(v12443)
  t383 = extract<23:16>(v12443)
  t384 = extract<15:8>(v12443)
  t385 = (v14068 - v14075)
  t386 = ((v14083 == 1) ? 0x1 : 0x0)
  t387 = (v14142 - v14149)
  t388 = extract<31:0>(v14085)
  t389 = (v14247 - v14254)
  t390 = extract<31:0>(v14271)
  t391 = ((v14269 == 1) ? 0x1 : 0x0)
  t392 = extract<63:56>(v14332)
  t393 = extract<55:48>(v14332)
  t394 = extract<47:40>(v14332)
  t395 = extract<39:32>(v14332)
  t396 = extract<31:24>(v14332)
  t397 = extract<23:16>(v14332)
  t398 = extract<15:8>(v14332)
  t399 = extract<31:0>(v14603)
  t400 = (v14607 & 0x3551d0)
  t401 = (v14610 + v14610)
  t402 = extract<31:0>((v14603 + v14627))
  t403 = (v14629 & 0x7fffff)
  t404 = -(v14618)
  t405 = (v14642 + extract<31:0>(v14603))
  t406 = (v14651 + 0x7551d0)
  t407 = (v14660 & 0x7fffff)
  t408 = (extract<31:0>(v14688) & 0x5ea871)
  t409 = (v14634 - 0x7551d0)
  t410 = (v14669 - v14634)
  t411 = (extract<31:0>(v14679) + extract<31:0>(v14718))
  t412 = extract<31:0>((v14738 + v14746))
  t413 = (v14748 & 0x7fffff)
  t414 = (v14748 - v14695)
  t415 = (v14761 - extract<31:0>(v14735))
  t416 = (0x7fffff & v14770)
  t417 = extract<63:56>(v14603)
  t418 = extract<55:48>(v14603)
  t419 = extract<47:40>(v14603)
  t420 = extract<39:32>(v14603)
  t421 = extract<31:24>(v14603)
  t422 = extract<23:16>(v14603)
  t423 = extract<15:8>(v14603)
  t424 = (extract<31:0>(v14823) & 0xe168)
  t425 = (v14737 & 0x7fffff)
  t426 = (extract<31:0>(v14852) & extract<31:0>(v14718))
  t427 = (v14753 - 0x2f5438)
  t428 = (extract<31:0>(v14877) | v14854)
  t429 = (v14695 + extract<31:0>(v14735))
  t430 = -(v14887)
  t431 = (v14896 & 0x7fffff)
  t432 = (extract<31:0>(v14919) & extract<31:0>(v14735))
  t433 = (v14779 - v14753)
  t434 = (extract<31:0>(v14944) | v14921)
  t435 = (v14946 | v14830)
  t436 = (v14879 + extract<31:0>(v14816))
  t437 = (v14962 - v14954)
  t438 = (v14971 + 0x270b4)
  t439 = extract<63:56>(v15005)
  t440 = extract<55:48>(v15005)
  t441 = extract<47:40>(v15005)
  t442 = extract<39:32>(v15005)
  t443 = extract<31:24>(v15005)
  t444 = extract<23:16>(v15005)
  t445 = extract<15:8>(v15005)
  t446 = extract<63:56>(v15167)
  t447 = extract<55:48>(v15167)
  t448 = extract<47:40>(v15167)
  t449 = extract<39:32>(v15167)
  t450 = extract<31:24>(v15167)
  t451 = extract<23:16>(v15167)
  t452 = extract<15:8>(v15167)
  t453 = (~(v12442) | 0x1)
  t454 = zext<?>(v22960)
  t455 = (0x1 & v22961)
  t456 = extract<63:56>(v22997)
  t457 = extract<55:48>(v22997)
  t458 = extract<47:40>(v22997)
  t459 = extract<39:32>(v22997)
  t460 = extract<31:24>(v22997)
  t461 = extract<23:16>(v22997)
  t462 = extract<15:8>(v22997)
  t463 = extract<63:56>(v23162)
  t464 = extract<55:48>(v23162)
  t465 = extract<47:40>(v23162)
  t466 = extract<39:32>(v23162)
  t467 = extract<31:24>(v23162)
  t468 = extract<23:16>(v23162)
  t469 = extract<15:8>(v23162)
  t470 = extract<63:56>(v23336)
  t471 = extract<55:48>(v23336)
  t472 = extract<47:40>(v23336)
  t473 = extract<39:32>(v23336)
  t474 = extract<31:24>(v23336)
  t475 = extract<23:16>(v23336)
  t476 = extract<15:8>(v23336)
  t477 = extract<63:56>(v23471)
  t478 = extract<55:48>(v23471)
  t479 = extract<47:40>(v23471)
  t480 = extract<39:32>(v23471)
  t481 = extract<31:24>(v23471)
  t482 = extract<23:16>(v23471)
  t483 = extract<15:8>(v23471)
  t484 = extract<63:56>(v23502)
  t485 = extract<55:48>(v23502)
  t486 = extract<47:40>(v23502)
  t487 = extract<39:32>(v23502)
  t488 = extract<31:24>(v23502)
  t489 = extract<23:16>(v23502)
  t490 = extract<15:8>(v23502)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141bdfd0c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14294da62: mov rbp, rsp
    rbp = v2770;

    // 0x14294da65: sub rsp, 0x390
    rsp = 0x7fff001feaa0;

    // 0x14294da6c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14294da77: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14294da8c: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x14294dac8: mov r10, rsi
    r10 = v2873;

    // 0x14294dacb: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14294dada: mov rcx, rdx
    rcx = v2879;

    // 0x14294dadd: mov rdi, rdx
    rdi = v2879;

    // 0x14294dae3: mov rdx, rcx
    rdx = v2885;

    // 0x14294db06: add rax, rsi
    rax = v2930;

    // 0x14294db15: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14294db21: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x14294db30: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14294db3f: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14294db4e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14294db5d: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x14294db6c: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14294db7b: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14294db8a: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14294db99: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14294dbc6: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14294dbfd: movdqu xmm0, xmmword ptr [rdx + rax]
    zmm0 = 0x0;

    // 0x14294dc0f: mov rdx, rcx
    rdx = v2885;

    // 0x14294dc30: add rax, rsi
    rax = v3191;

    // 0x14294dc41: mov rax, rdi
    rax = v2883;

    // 0x14294dc44: sub rax, rsi
    rax = v3222;

    // 0x14294dc4b: movdqu xmm1, xmmword ptr [rax + rsi]
    zmm1 = 0x0;

    // 0x14294dc78: add rdx, rax
    rdx = v3280;

    // 0x14294dc89: mov rcx, rsi
    rcx = v3220;

    // 0x14294dca4: or rsi, rdx
    rsi = v3320;

    // 0x14294dca7: sub r8, rsi
    r8 = t1;

    // 0x14294dcaa: mov r11, rsi
    r11 = v3357;

    // 0x14294dce3: mov rdx, rcx
    rdx = v3442;

    // 0x14294dd01: mov rcx, r9
    rcx = v2972;

    // 0x14294dd04: sub rcx, rsi
    rcx = t2;

    // 0x14294dd07: add rcx, rax
    rcx = t3;

    // 0x14294dd14: add rax, rcx
    rax = t4;

    // 0x14294dd1b: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x14294dd20: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x14294dd28: sub rdi, r8
    rdi = v3511;

    // 0x14294dd38: mov rcx, rax
    rcx = v3542;

    // 0x14294dd3b: mov rbx, rax
    rbx = v3542;

    // 0x14294dd4b: mov r10, rdx
    r10 = v3566;

    // 0x14294dd57: mov rcx, r11
    rcx = v3577;

    // 0x14294dd6a: mov rcx, rdi
    rcx = v3599;

    // 0x14294dd81: mov rax, rdx
    rax = v3566;

    // 0x14294dd8c: mov r13, r11
    r13 = v3577;

    // 0x14294dd93: mov rsi, rdi
    rsi = v3599;

    // 0x14294ddb2: seta r14b
    r14 = t5;

    // 0x14294ddd0: mov rcx, rbx
    rcx = v3546;

    // 0x14294dddf: mov r10, r11
    r10 = v3577;

    // 0x14294de0d: sete r14b
    r14 = t6;

    // 0x14294de11: and r14b, r12b
    r14 = t5;

    // 0x14294de14: or r14b, sil
    r14 = t5;

    // 0x14294de17: add r14b, dil
    r14 = t5;

    // 0x14294de64: mov r9, rbx
    r9 = v3546;

    // 0x14294defb: mov rbx, rsi
    rbx = v4299;

    // 0x14294defe: mov rax, r9
    rax = v4049;

    // 0x14294df05: mov rdi, r11
    rdi = v3577;

    // 0x14294df08: mov rcx, r11
    rcx = v3577;

    // 0x14294df29: mov rax, r9
    rax = v4049;

    // 0x14294df2c: mov r11, r9
    r11 = v4049;

    // 0x14294df33: mov rsi, rdi
    rsi = v4317;

    // 0x14294df36: mov r12, rdi
    r12 = v4317;

    // 0x14294df7a: mov rcx, r9
    rcx = v4049;

    // 0x14294df81: mov r15, rdi
    r15 = v4317;

    // 0x14294dfcf: mov r14, rbx
    r14 = v4646;

    // 0x14294dfd2: mov rax, qword ptr [rbp - 0xa0]
    rax = v3581;

    // 0x14294dfdb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3548;

    // 0x14294dffd: mov rax, rsi
    rax = v4703;

    // 0x14294e01d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3633;

    // 0x14294e026: mov rdi, rdx
    rdi = v4757;

    // 0x14294e09d: mov rsi, r14
    rsi = v4949;

    // 0x14294e0a0: xor rsi, rdx
    rsi = v4956;

    // 0x14294e0a7: mov rcx, rsi
    rcx = v4967;

    // 0x14294e0ae: mov rax, rsi
    rax = v4967;

    // 0x14294e0c2: mov r8, r14
    r8 = v4949;

    // 0x14294e0c5: xor r8, rdi
    r8 = v4996;

    // 0x14294e0cc: mov rcx, r8
    rcx = v5007;

    // 0x14294e0d3: mov r9, r8
    r9 = v5007;

    // 0x14294e0da: shr r9, cl
    r9 = v5022;

    // 0x14294e116: mov rdx, r14
    rdx = v4949;

    // 0x14294e119: xor rdx, rax
    rdx = v5091;

    // 0x14294e120: mov rcx, rdx
    rcx = v5113;

    // 0x14294e127: mov rsi, rdx
    rsi = v5113;

    // 0x14294e168: mov rdx, r14
    rdx = v4949;

    // 0x14294e16b: xor rdx, rax
    rdx = v5197;

    // 0x14294e172: mov rcx, rdx
    rcx = v5208;

    // 0x14294e179: mov rsi, rdx
    rsi = v5208;

    // 0x14294e1b1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3599;

    // 0x14294e1bb: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3566;

    // 0x14294e1c3: mov r8, rcx
    r8 = v5299;

    // 0x14294e1c6: mov r15, r11
    r15 = v4380;

    // 0x14294e1db: mov r11, rdi
    r11 = v5318;

    // 0x14294e1e1: mov rbx, r12
    rbx = v4391;

    // 0x14294e1f2: mov r12, r8
    r12 = v5330;

    // 0x14294e260: mov r8, qword ptr [rbp - 0x50]
    r8 = v3288;

    // 0x14294e2a0: mov r13, qword ptr [rbp - 0x48]
    r13 = v4380;

    // 0x14294e2a4: mov rax, r13
    rax = v5669;

    // 0x14294e2b2: mov rax, r11
    rax = v5363;

    // 0x14294e2b9: mov r8, rbx
    r8 = v5372;

    // 0x14294e2bc: mov rdx, rbx
    rdx = v5372;

    // 0x14294e2ca: mov rdx, r12
    rdx = v5392;

    // 0x14294e2f0: mov rsi, r13
    rsi = v5669;

    // 0x14294e2fb: mov rdi, r11
    rdi = v5363;

    // 0x14294e2fe: mov rbx, r11
    rbx = v5363;

    // 0x14294e305: mov rcx, r8
    rcx = v5700;

    // 0x14294e313: mov r10, r12
    r10 = v5392;

    // 0x14294e328: mov rax, qword ptr [rbp - 0x20]
    rax = v3357;

    // 0x14294e32c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3385;

    // 0x14294e330: add rax, rsi
    rax = v5869;

    // 0x14294e362: mov rdx, r13
    rdx = v5669;

    // 0x14294e371: mov r9, r8
    r9 = v5700;

    // 0x14294e37f: mov r9, r12
    r9 = v5392;

    // 0x14294e409: mov r12, r8
    r12 = v5700;

    // 0x14294e421: mov r9, qword ptr [rbp - 0x18]
    r9 = v3527;

    // 0x14294e4b6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5563;

    // 0x14294e58a: mov rax, rsi
    rax = v6846;

    // 0x14294e591: or r15, rax
    r15 = v6850;

    // 0x14294e5e6: or r15, r9
    r15 = v6984;

    // 0x14294e647: or r15, rax
    r15 = v7150;

    // 0x14294e653: mov rax, rdi
    rax = v7183;

    // 0x14294e667: or r15, rax
    r15 = v7187;

    // 0x14294e672: mov r10, r12
    r10 = v6227;

    // 0x14294e6c6: or r15, r9
    r15 = v7320;

    // 0x14294e719: or r15, rax
    r15 = v7453;

    // 0x14294e71c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3566;

    // 0x14294e720: mov rax, rbx
    rax = v7476;

    // 0x14294e727: mov r12, qword ptr [rbp - 0x40]
    r12 = v3599;

    // 0x14294e72b: mov r11, r12
    r11 = v7487;

    // 0x14294e73b: mov rax, rdx
    rax = v7508;

    // 0x14294e74f: or r15, rax
    r15 = v7512;

    // 0x14294e752: mov rax, r13
    rax = v5669;

    // 0x14294e764: mov rax, r10
    rax = v7221;

    // 0x14294e775: mov rsi, r13
    rsi = v5669;

    // 0x14294e778: mov rax, r13
    rax = v5669;

    // 0x14294e786: mov rsi, rbx
    rsi = v7476;

    // 0x14294e794: mov r13, r10
    r13 = v7221;

    // 0x14294e797: mov rdi, r10
    rdi = v7221;

    // 0x14294e7a2: mov rcx, r12
    rcx = v7487;

    // 0x14294e7a5: mov r10, r12
    r10 = v7487;

    // 0x14294e7ec: or r15, r9
    r15 = v7739;

    // 0x14294e800: mov r9, rbx
    r9 = v7476;

    // 0x14294e812: mov r14, r10
    r14 = v7654;

    // 0x14294e860: or r15, rcx
    r15 = v7926;

    // 0x14294e874: mov rcx, r8
    rcx = v7975;

    // 0x14294e888: or r15, rcx
    r15 = v7979;

    // 0x14294e8db: or r15, rdx
    r15 = v8111;

    // 0x14294e93f: or r15, rcx
    r15 = v8277;

    // 0x14294e94c: mov rsi, r15
    rsi = v8293;

    // 0x14294e94f: xor rsi, rdx
    rsi = v8300;

    // 0x14294e956: mov rcx, rsi
    rcx = v8311;

    // 0x14294e95d: mov r8, rsi
    r8 = v8311;

    // 0x14294e96e: mov r9, r8
    r9 = v8347;

    // 0x14294e97f: mov rdx, r15
    rdx = v8293;

    // 0x14294e982: xor rdx, r8
    rdx = v8364;

    // 0x14294e989: mov rcx, rdx
    rcx = v8375;

    // 0x14294e990: mov rsi, rdx
    rsi = v8375;

    // 0x14294ea64: mov r8, qword ptr [rbp - 0x50]
    r8 = v5563;

    // 0x14294ea6e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6262;

    // 0x14294ea9b: mov rax, r8
    rax = v8740;

    // 0x14294eb3f: mov r8, qword ptr [rbp - 0x138]
    r8 = v5704;

    // 0x14294eb46: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5673;

    // 0x14294eb63: mov rcx, r8
    rcx = v9089;

    // 0x14294eb6d: mov rsi, rcx
    rsi = v9138;

    // 0x14294eb8b: mov r8, qword ptr [rbp - 0x28]
    r8 = v5787;

    // 0x14294eb95: mov rax, qword ptr [rbp - 0x130]
    rax = v5818;

    // 0x14294ec03: mov rsi, qword ptr [rbp - 0x120]
    rsi = v7564;

    // 0x14294ec0a: mov rax, qword ptr [rbp - 0x128]
    rax = v7537;

    // 0x14294ec27: mov rax, rsi
    rax = v9386;

    // 0x14294ec30: mov rdx, rax
    rdx = v9435;

    // 0x14294ec4c: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7594;

    // 0x14294ec58: mov rdi, rsi
    rdi = v9488;

    // 0x14294ecbf: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3566;

    // 0x14294ecc8: mov r12, r10
    r12 = v7654;

    // 0x14294ecd6: mov rax, rdx
    rax = v9713;

    // 0x14294ecdd: or r14, rax
    r14 = v9717;

    // 0x14294ece0: mov r10, qword ptr [rbp - 0x48]
    r10 = v4380;

    // 0x14294ecea: mov r8, qword ptr [rbp - 0x38]
    r8 = v7221;

    // 0x14294ecfa: mov rdi, r10
    rdi = v9731;

    // 0x14294ed09: mov rdi, r8
    rdi = v9742;

    // 0x14294ed50: or r14, rdx
    r14 = v9896;

    // 0x14294ed5d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3566;

    // 0x14294ed65: mov r10, r8
    r10 = v9742;

    // 0x14294ed6c: mov r8, qword ptr [rbp - 0x40]
    r8 = v3599;

    // 0x14294ed70: mov rcx, r8
    rcx = v9953;

    // 0x14294edc9: or r14, rax
    r14 = v10091;

    // 0x14294edd6: mov rcx, r9
    rcx = v10115;

    // 0x14294edea: or r14, rcx
    r14 = v10119;

    // 0x14294ee1c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9770;

    // 0x14294ee38: or r14, rax
    r14 = v10251;

    // 0x14294ee3d: mov r9, rcx
    r9 = v10214;

    // 0x14294ee8b: or r14, rax
    r14 = v10389;

    // 0x14294ee8e: mov rsi, r8
    rsi = v9953;

    // 0x14294ee91: mov rax, r8
    rax = v9953;

    // 0x14294ee98: mov r9, qword ptr [rbp - 0x10]
    r9 = v3566;

    // 0x14294ee9c: mov rdx, r9
    rdx = v10423;

    // 0x14294eeab: mov rax, r8
    rax = v10444;

    // 0x14294eebf: or r14, rax
    r14 = v10448;

    // 0x14294eec2: mov rcx, rsi
    rcx = v10412;

    // 0x14294eec5: mov r10, rsi
    r10 = v10412;

    // 0x14294eecc: mov r12, qword ptr [rbp - 0x38]
    r12 = v7221;

    // 0x14294eee3: mov r11, qword ptr [rbp - 0x48]
    r11 = v4380;

    // 0x14294eee7: mov rcx, r11
    rcx = v10524;

    // 0x14294ef29: or r14, rdx
    r14 = v10618;

    // 0x14294ef88: or r14, rax
    r14 = v10779;

    // 0x14294ef8b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5563;

    // 0x14294ef94: mov r9, qword ptr [rbp - 0x18]
    r9 = v6262;

    // 0x14294efa3: mov rax, rdi
    rax = v10823;

    // 0x14294efb7: or r14, rax
    r14 = v10827;

    // 0x14294efc1: mov r8, rsi
    r8 = v10793;

    // 0x14294f009: or r14, rsi
    r14 = v10970;

    // 0x14294f05f: or r14, rax
    r14 = v11125;

    // 0x14294f06c: mov rdx, r14
    rdx = v11141;

    // 0x14294f06f: xor rdx, rax
    rdx = v11148;

    // 0x14294f076: mov rcx, rdx
    rcx = v11159;

    // 0x14294f07d: mov rsi, rdx
    rsi = v11159;

    // 0x14294f08a: mov r8, rsi
    r8 = v11188;

    // 0x14294f097: mov rsi, r14
    rsi = v11141;

    // 0x14294f09a: xor rsi, rdx
    rsi = v11197;

    // 0x14294f0a1: mov rcx, rsi
    rcx = v11208;

    // 0x14294f0a8: mov rdi, rsi
    rdi = v11208;

    // 0x14294f0d9: mov rdi, rax
    rdi = v11286;

    // 0x14294f0ea: mov rdx, r15
    rdx = v8293;

    // 0x14294f0ed: xor rdx, rax
    rdx = v11301;

    // 0x14294f0f4: mov rcx, rdx
    rcx = v11312;

    // 0x14294f0fb: mov rsi, rdx
    rsi = v11312;

    // 0x14294f10c: mov r10, qword ptr [rbp - 0x68]
    r10 = v8347;

    // 0x14294f13e: mov rdx, r14
    rdx = v11141;

    // 0x14294f141: xor rdx, rax
    rdx = v11399;

    // 0x14294f148: mov rcx, rdx
    rcx = v11410;

    // 0x14294f14f: mov rsi, rdx
    rsi = v11410;

    // 0x14294f160: mov r9, r8
    r9 = v11237;

    // 0x14294f196: mov rdx, r14
    rdx = v11141;

    // 0x14294f199: xor rdx, rax
    rdx = v11508;

    // 0x14294f1a0: mov rcx, rdx
    rcx = v11519;

    // 0x14294f1a7: mov rsi, rdx
    rsi = v11519;

    // 0x14294f1e7: mov rdx, r15
    rdx = v8293;

    // 0x14294f1ea: xor rdx, rax
    rdx = v11604;

    // 0x14294f1f1: mov rcx, rdx
    rcx = v11615;

    // 0x14294f1f8: mov rsi, rdx
    rsi = v11615;

    // 0x14294f22d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2877;

    // 0x14294f234: mov rsi, rdx
    rsi = v11700;

    // 0x14294f24f: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2831;

    // 0x14294f280: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3488;

    // 0x14294f284: imul rsi, rcx
    rsi = v11804;

    // 0x14294f296: sub rax, rsi
    rax = t7;

    // 0x14294f299: mov rdi, rax
    rdi = v11831;

    // 0x14294f29c: add rsi, r11
    rsi = t8;

    // 0x14294f2a3: mov rax, r11
    rax = v11704;

    // 0x14294f2a6: imul r12, rcx
    r12 = v11746;

    // 0x14294f2b7: mov rsi, rax
    rsi = v11860;

    // 0x14294f2f7: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v2959;

    // 0x14294f2fe: imul rdx, rdi
    rdx = t9;

    // 0x14294f302: mov r9, qword ptr [rbp - 0x18]
    r9 = v6262;

    // 0x14294f306: lea rcx, [r9 + rdx]
    rcx = v11958;

    // 0x14294f30a: lea rsi, [r9 + rdx]
    rsi = v11958;

    // 0x14294f30e: dec rsi
    rsi = t10;

    // 0x14294f311: shr rdx, 0x2a
    rdx = t11;

    // 0x14294f31f: and rcx, r8
    rcx = t12;

    // 0x14294f327: seta al
    rax = t13;

    // 0x14294f32a: and rsi, r8
    rsi = t14;

    // 0x14294f330: lea r8d, [rax + rdx]
    r8 = t15;

    // 0x14294f334: adc eax, edx
    rax = t16;

    // 0x14294f34d: add r10, rdi
    r10 = t17;

    // 0x14294f350: add r10, rdx
    r10 = t18;

    // 0x14294f353: shl r8, 0x2a
    r8 = t19;

    // 0x14294f357: or r8, rcx
    r8 = t20;

    // 0x14294f35a: dec eax
    rax = t21;

    // 0x14294f35c: shr eax, 0x15
    rax = t22;

    // 0x14294f35f: and eax, 1
    rax = t23;

    // 0x14294f362: shr r10, 0x3f
    r10 = t24;

    // 0x14294f366: mov ebx, r10d
    rbx = t25;

    // 0x14294f369: and bl, al
    rbx = t26;

    // 0x14294f375: mov rsi, r8
    rsi = v12069;

    // 0x14294f378: xor rsi, r9
    rsi = t27;

    // 0x14294f37b: imul rsi, r9
    rsi = t28;

    // 0x14294f37f: mov rcx, rsi
    rcx = v12128;

    // 0x14294f382: shr rcx, 0x3c
    rcx = t29;

    // 0x14294f386: mov rdx, rsi
    rdx = v12128;

    // 0x14294f389: shr rdx, 0x20
    rdx = t30;

    // 0x14294f38d: shr rdx, cl
    rdx = t31;

    // 0x14294f390: xor bl, al
    rbx = t32;

    // 0x14294f392: xor rdx, rsi
    rdx = t33;

    // 0x14294f395: imul rdx, r9
    rdx = t34;

    // 0x14294f3a3: mov r9, r8
    r9 = v12069;

    // 0x14294f3a6: xor r9, rax
    r9 = t35;

    // 0x14294f3a9: imul r9, rax
    r9 = t36;

    // 0x14294f3ad: mov rcx, r9
    rcx = v12186;

    // 0x14294f3b0: shr rcx, 0x3c
    rcx = t37;

    // 0x14294f3b4: mov rsi, r9
    rsi = v12186;

    // 0x14294f3b7: shr rsi, 0x20
    rsi = t38;

    // 0x14294f3bb: shr rsi, cl
    rsi = t39;

    // 0x14294f3be: xor rsi, r9
    rsi = t40;

    // 0x14294f3c1: imul rsi, rax
    rsi = t41;

    // 0x14294f3c5: xor rsi, rdx
    rsi = t42;

    // 0x14294f3d2: xor r9, rsi
    r9 = t43;

    // 0x14294f3df: mov rdi, r8
    rdi = v12069;

    // 0x14294f3e2: xor rdi, rax
    rdi = t44;

    // 0x14294f3e5: imul rdi, rax
    rdi = t45;

    // 0x14294f3e9: mov rcx, rdi
    rcx = v12253;

    // 0x14294f3ec: shr rcx, 0x3c
    rcx = t46;

    // 0x14294f3f0: mov rsi, rdi
    rsi = v12253;

    // 0x14294f3f3: shr rsi, 0x20
    rsi = t47;

    // 0x14294f3f7: shr rsi, cl
    rsi = t48;

    // 0x14294f3fa: xor rsi, rdi
    rsi = t49;

    // 0x14294f3fd: imul rsi, rax
    rsi = t50;

    // 0x14294f401: xor rsi, rdx
    rsi = t51;

    // 0x14294f40e: xor rax, rsi
    rax = t52;

    // 0x14294f41b: xor r8, rsi
    r8 = t53;

    // 0x14294f41e: imul r8, rsi
    r8 = t54;

    // 0x14294f422: mov rcx, r8
    rcx = v12318;

    // 0x14294f425: shr rcx, 0x3c
    rcx = t55;

    // 0x14294f429: mov rdi, r8
    rdi = v12318;

    // 0x14294f42c: shr rdi, 0x20
    rdi = t56;

    // 0x14294f430: shr rdi, cl
    rdi = t57;

    // 0x14294f433: or rax, r9
    rax = t58;

    // 0x14294f436: xor rdi, r8
    rdi = t59;

    // 0x14294f439: imul rdi, rsi
    rdi = t60;

    // 0x14294f43d: xor rdi, rdx
    rdi = t61;

    // 0x14294f44a: xor rcx, rdi
    rcx = t62;

    // 0x14294f44d: or rcx, rax
    rcx = t63;

    // 0x14294f450: setne al
    rax = t64;

    // 0x14294f45d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v11841;

    // 0x14294f461: mov rsi, qword ptr [rbp - 0x38]
    rsi = v11941;

    // 0x14294f475: not bl
    rbx = t65;

    // 0x14294f477: and al, bl
    rax = t66;

    // 0x14294f479: and r10b, al
    r10 = t67;

    // 0x14294f47c: xor r10b, al
    r10 = t68;

    // 0x14294f47f: movzx eax, r10b
    rax = t69;

    // 0x14294f487: imul r13, rax
    r13 = t70;

    // 0x14294f48b: add r11, r13
    r11 = t71;

    // 0x14294f48e: sub r11, r12
    r11 = t72;

    // 0x14294f49b: add rax, r11
    rax = t73;

    // 0x14294f49e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11812;

    // 0x14294f4ae: sub rcx, rax
    rcx = v12489;

    // 0x14294f4b1: mov rbx, rcx
    rbx = v12518;

    // 0x14294f4be: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2831;

    // 0x14294f4cf: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2877;

    // 0x14294f4e9: mov r10, rax
    r10 = v12561;

    // 0x14294f50a: mov r9, rcx
    r9 = v12582;

    // 0x14294f517: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v3011;

    // 0x14294f51e: mov rsi, rdi
    rsi = v12594;

    // 0x14294f521: xor rsi, rdx
    rsi = v12592;

    // 0x14294f528: mov rcx, rsi
    rcx = v12605;

    // 0x14294f52f: mov r8, rsi
    r8 = v12605;

    // 0x14294f54a: mov r9, r8
    r9 = v12660;

    // 0x14294f557: mov rsi, rdi
    rsi = v12594;

    // 0x14294f55a: mov r11, rdi
    r11 = v12594;

    // 0x14294f55d: xor rsi, rdx
    rsi = v12666;

    // 0x14294f564: mov rcx, rsi
    rcx = v12679;

    // 0x14294f56b: mov rax, rsi
    rax = v12679;

    // 0x14294f582: xor rdi, rsi
    rdi = v12715;

    // 0x14294f589: mov rcx, rdi
    rcx = v12724;

    // 0x14294f590: mov r8, rdi
    r8 = v12724;

    // 0x14294f5a5: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3442;

    // 0x14294f5ff: mov rdi, r11
    rdi = v12670;

    // 0x14294f602: xor rdi, rsi
    rdi = v12861;

    // 0x14294f609: mov rcx, rdi
    rcx = v12872;

    // 0x14294f610: mov r8, rdi
    r8 = v12872;

    // 0x14294f63e: mov r9, rsi
    r9 = v12946;

    // 0x14294f64f: mov rdi, r11
    rdi = v12670;

    // 0x14294f652: xor rdi, rsi
    rdi = v12961;

    // 0x14294f659: mov rcx, rdi
    rcx = v12972;

    // 0x14294f660: mov r8, rdi
    r8 = v12972;

    // 0x14294f6a6: xor r15, rax
    r15 = v13066;

    // 0x14294f6ad: mov rcx, r15
    rcx = v13075;

    // 0x14294f6b4: mov rsi, r15
    rsi = v13075;

    // 0x14294f6bb: shr rsi, cl
    rsi = v13090;

    // 0x14294f6cb: mov r9, qword ptr [rbp - 0x60]
    r9 = v4949;

    // 0x14294f6cf: xor r9, r8
    r9 = v13111;

    // 0x14294f6d6: mov rcx, r9
    rcx = v13122;

    // 0x14294f6dd: mov rdi, r9
    rdi = v13122;

    // 0x14294f6e4: shr rdi, cl
    rdi = v13137;

    // 0x14294f717: xor r14, r8
    r14 = v13203;

    // 0x14294f71e: mov rcx, r14
    rcx = v13212;

    // 0x14294f725: mov r9, r14
    r9 = v13212;

    // 0x14294f75d: mov rcx, r9
    rcx = v13273;

    // 0x14294f760: sub rcx, rdx
    rcx = v13316;

    // 0x14294f77f: mov rax, qword ptr [rbp - 0x18]
    rax = v6262;

    // 0x14294f783: mov r8, rax
    r8 = v13342;

    // 0x14294f786: xor r8, rsi
    r8 = v13340;

    // 0x14294f78d: mov rcx, r8
    rcx = v13353;

    // 0x14294f794: mov rdi, r8
    rdi = v13353;

    // 0x14294f79e: add r12, rdx
    r12 = v13312;

    // 0x14294f7b2: mov r8, rax
    r8 = v13342;

    // 0x14294f7b5: xor r8, rdx
    r8 = v13401;

    // 0x14294f7bc: mov rcx, r8
    rcx = v13412;

    // 0x14294f7c3: mov rsi, r8
    rsi = v13412;

    // 0x14294f7ca: shr rsi, cl
    rsi = v13427;

    // 0x14294f7e4: mov r9, rcx
    r9 = v13461;

    // 0x14294f7f8: mov rdi, rax
    rdi = v13342;

    // 0x14294f7fb: xor rdi, rdx
    rdi = v13481;

    // 0x14294f802: mov rcx, rdi
    rcx = v13492;

    // 0x14294f809: mov r8, rdi
    r8 = v13492;

    // 0x14294f840: mov r10, qword ptr [rbp - 0x80]
    r10 = v2875;

    // 0x14294f84b: mov rcx, r12
    rcx = v13382;

    // 0x14294f855: mov r11, rcx
    r11 = v13604;

    // 0x14294f858: mov rcx, r9
    rcx = v13468;

    // 0x14294f86b: mov r8, rax
    r8 = v13342;

    // 0x14294f86e: xor r8, rdi
    r8 = v13621;

    // 0x14294f875: mov rcx, r8
    rcx = v13632;

    // 0x14294f87c: mov r9, r8
    r9 = v13632;

    // 0x14294f890: mov rdx, r10
    rdx = v13574;

    // 0x14294f8b8: mov r8, rdi
    r8 = v13714;

    // 0x14294f8c9: xor rax, rdi
    rax = v13734;

    // 0x14294f8d0: mov rcx, rax
    rcx = v13743;

    // 0x14294f8d7: mov r9, rax
    r9 = v13743;

    // 0x14294f8f2: mov rcx, r9
    rcx = v13783;

    // 0x14294f8f5: sub rcx, r12
    rcx = v13801;

    // 0x14294f8fc: sub rcx, r11
    rcx = v13803;

    // 0x14294f910: mov rcx, qword ptr [rbp - 0x208]
    rcx = v2792;

    // 0x14294f917: lea rsi, [r12 + rcx]
    rsi = v13844;

    // 0x14294f91f: add rsi, r10
    rsi = v13846;

    // 0x14294f922: mov rcx, qword ptr [rbp - 0x38]
    rcx = v12444;

    // 0x14294f926: and cl, dl
    rcx = t74;

    // 0x14294f928: add r10, r12
    r10 = v13382;

    // 0x14294f935: sub r8, r10
    r8 = v13875;

    // 0x14294f946: add r10, r8
    r10 = v13898;

    // 0x14294f953: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3076;

    // 0x14294f95a: mov r14, rdx
    r14 = v13912;

    // 0x14294f95d: xor r14, rbx
    r14 = t75;

    // 0x14294f960: imul r14, rbx
    r14 = t76;

    // 0x14294f964: mov rcx, r14
    rcx = v13923;

    // 0x14294f967: shr rcx, 0x3c
    rcx = t77;

    // 0x14294f96b: mov r11, r14
    r11 = v13923;

    // 0x14294f96e: shr r11, 0x20
    r11 = t78;

    // 0x14294f972: shr r11, cl
    r11 = t79;

    // 0x14294f97f: sub r9, r10
    r9 = v13952;

    // 0x14294f982: xor r11, r14
    r11 = t80;

    // 0x14294f985: imul r11, rbx
    r11 = t81;

    // 0x14294f993: mov r14, rdx
    r14 = v13912;

    // 0x14294f996: xor r14, rbx
    r14 = t82;

    // 0x14294f999: imul r14, rbx
    r14 = t83;

    // 0x14294f99d: mov rcx, r14
    rcx = v13984;

    // 0x14294f9a0: shr rcx, 0x3c
    rcx = t84;

    // 0x14294f9a4: mov r10, r14
    r10 = v13984;

    // 0x14294f9a7: shr r10, 0x20
    r10 = t85;

    // 0x14294f9ab: shr r10, cl
    r10 = t86;

    // 0x14294f9ae: xor r10, r14
    r10 = t87;

    // 0x14294f9b1: imul r10, rbx
    r10 = t88;

    // 0x14294f9b5: add rsi, r8
    rsi = v13850;

    // 0x14294f9bb: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3442;

    // 0x14294f9d0: add rsi, r9
    rsi = v14024;

    // 0x14294f9d3: xor r11, r10
    r11 = t89;

    // 0x14294f9e3: sete r15b
    r15 = t90;

    // 0x14294f9f5: mov rbx, rdx
    rbx = v13912;

    // 0x14294f9f8: xor rbx, r11
    rbx = t91;

    // 0x14294f9fb: imul rbx, r11
    rbx = t92;

    // 0x14294f9ff: mov rcx, rbx
    rcx = v14102;

    // 0x14294fa02: shr rcx, 0x3c
    rcx = t93;

    // 0x14294fa06: mov r14, rbx
    r14 = v14102;

    // 0x14294fa09: shr r14, 0x20
    r14 = t94;

    // 0x14294fa0d: shr r14, cl
    r14 = t95;

    // 0x14294fa10: xor r14, rbx
    r14 = t96;

    // 0x14294fa13: imul r14, r11
    r14 = t97;

    // 0x14294fa17: xor r14, r10
    r14 = t98;

    // 0x14294fa2a: sete r11b
    r11 = t99;

    // 0x14294fa3c: mov rbx, rdx
    rbx = v13912;

    // 0x14294fa3f: xor rbx, rax
    rbx = t100;

    // 0x14294fa42: imul rbx, rax
    rbx = t101;

    // 0x14294fa46: mov rcx, rbx
    rcx = v14190;

    // 0x14294fa49: shr rcx, 0x3c
    rcx = t102;

    // 0x14294fa4d: mov r14, rbx
    r14 = v14190;

    // 0x14294fa50: shr r14, 0x20
    r14 = t103;

    // 0x14294fa54: shr r14, cl
    r14 = t104;

    // 0x14294fa57: xor r14, rbx
    r14 = t105;

    // 0x14294fa5a: imul r14, rax
    r14 = t106;

    // 0x14294fa5e: mov ebx, r15d
    rbx = t107;

    // 0x14294fa61: and bl, r11b
    rbx = t108;

    // 0x14294fa64: and bl, r13b
    rbx = t109;

    // 0x14294fa67: xor r14, r10
    r14 = t110;

    // 0x14294fa79: sete al
    rax = t111;

    // 0x14294fa7c: mov r13d, eax
    r13 = t112;

    // 0x14294fa8f: xor rdx, r11
    rdx = t113;

    // 0x14294fa92: imul rdx, r11
    rdx = t114;

    // 0x14294fa96: mov rcx, rdx
    rcx = v14292;

    // 0x14294fa99: shr rcx, 0x3c
    rcx = t115;

    // 0x14294fa9d: mov r14, rdx
    r14 = v14292;

    // 0x14294faa0: shr r14, 0x20
    r14 = t116;

    // 0x14294faa4: shr r14, cl
    r14 = t117;

    // 0x14294faa7: xor r14, rdx
    r14 = t118;

    // 0x14294faaa: imul r14, r11
    r14 = t119;

    // 0x14294faae: xor r14, r10
    r14 = t120;

    // 0x14294fab8: mov rcx, r14
    rcx = v14332;

    // 0x14294fabb: sub rcx, r12
    rcx = v14350;

    // 0x14294fabe: sub rcx, qword ptr [rbp - 0x60]
    rcx = v14352;

    // 0x14294fac2: sub rcx, rdi
    rcx = v14360;

    // 0x14294fac5: sub rcx, r8
    rcx = v14368;

    // 0x14294fac8: sub rcx, r9
    rcx = v14376;

    // 0x14294fad5: add rax, rcx
    rax = t121;

    // 0x14294fae6: add rax, rsi
    rax = v14060;

    // 0x14294faf0: mov rax, qword ptr [rbp - 0x110]
    rax = v5264;

    // 0x14294faf7: or rax, qword ptr [rbp - 0x118]
    rax = v5173;

    // 0x14294fafe: or rax, qword ptr [rbp - 0xa0]
    rax = v5067;

    // 0x14294fb05: or rax, qword ptr [rbp - 0x108]
    rax = v8424;

    // 0x14294fb0c: mov rcx, qword ptr [rbp - 0x228]
    rcx = v11671;

    // 0x14294fb13: or rcx, qword ptr [rbp - 0x240]
    rcx = v11370;

    // 0x14294fb1a: or rcx, rax
    rcx = v14461;

    // 0x14294fb1d: or rcx, qword ptr [rbp - 0x248]
    rcx = v11268;

    // 0x14294fb24: or rcx, qword ptr [rbp - 0x230]
    rcx = v11575;

    // 0x14294fb2b: mov rdx, rcx
    rdx = v14491;

    // 0x14294fb3c: mov r8, qword ptr [rbp - 0x30]
    r8 = v2805;

    // 0x14294fb40: imul rsi, r8
    rsi = t122;

    // 0x14294fb44: mov rax, qword ptr [rbp - 0xa8]
    rax = v13885;

    // 0x14294fb4b: or rax, qword ptr [rbp - 0x78]
    rax = v13714;

    // 0x14294fb4f: mov rcx, rax
    rcx = v14512;

    // 0x14294fb65: or rdx, qword ptr [rbp - 0x238]
    rdx = v11479;

    // 0x14294fb74: or rdi, rcx
    rdi = v14519;

    // 0x14294fb94: add r13, rsi
    r13 = v14506;

    // 0x14294fb97: imul rdx, r8
    rdx = t123;

    // 0x14294fba5: imul rax, qword ptr [rbp - 0xf8]
    rax = t124;

    // 0x14294fbad: mov esi, eax
    rsi = t125;

    // 0x14294fbaf: and esi, 0x3551d0
    rsi = t126;

    // 0x14294fbb5: add esi, esi
    rsi = t127;

    // 0x14294fbbd: lea r10d, [rax + r9]
    r10 = t128;

    // 0x14294fbc6: and r10d, ebx
    r10 = t129;

    // 0x14294fbc9: neg esi
    rsi = t130;

    // 0x14294fbcb: add esi, eax
    rsi = t131;

    // 0x14294fbcd: add esi, 0x7551d0
    rsi = t132;

    // 0x14294fbd3: and esi, ebx
    rsi = t133;

    // 0x14294fbd5: mov r11, rax
    r11 = v14603;

    // 0x14294fbd8: shr r11, 0x17
    r11 = t134;

    // 0x14294fbdc: mov r8, rax
    r8 = v14603;

    // 0x14294fbdf: shr r8, 0x16
    r8 = t135;

    // 0x14294fbe3: and r8d, 0x5ea871
    r8 = t136;

    // 0x14294fbf0: setb r14b
    r14 = t137;

    // 0x14294fbfa: seta r9b
    r9 = t138;

    // 0x14294fbfe: add r11d, r14d
    r11 = t139;

    // 0x14294fc06: lea r15d, [r11 + rcx]
    r15 = t140;

    // 0x14294fc0a: mov r10d, r15d
    r10 = t140;

    // 0x14294fc0d: and r10d, ebx
    r10 = t141;

    // 0x14294fc10: sub r15d, r8d
    r15 = t142;

    // 0x14294fc13: sub r15d, r9d
    r15 = t143;

    // 0x14294fc16: and ebx, r15d
    rbx = t144;

    // 0x14294fc19: shl r15, 0x17
    r15 = t145;

    // 0x14294fc1d: or rsi, r15
    rsi = t146;

    // 0x14294fc20: mov r12, rax
    r12 = v14603;

    // 0x14294fc2a: mov r15, rax
    r15 = v14603;

    // 0x14294fc2d: shr r15, 0x2e
    r15 = t147;

    // 0x14294fc31: shr r12, 0x2d
    r12 = t148;

    // 0x14294fc35: and r12d, 0xe168
    r12 = t149;

    // 0x14294fc45: sete al
    rax = t150;

    // 0x14294fc48: and eax, r14d
    rax = t151;

    // 0x14294fc51: setb r11b
    r11 = t152;

    // 0x14294fc55: or r11d, eax
    r11 = t153;

    // 0x14294fc58: add r8d, r9d
    r8 = t154;

    // 0x14294fc5b: neg r8d
    r8 = t155;

    // 0x14294fc67: sete al
    rax = t156;

    // 0x14294fc6a: and eax, r9d
    rax = t157;

    // 0x14294fc72: seta cl
    rcx = t158;

    // 0x14294fc75: or ecx, eax
    rcx = t159;

    // 0x14294fc77: or ecx, r12d
    rcx = t160;

    // 0x14294fc7a: add r11d, r15d
    r11 = t161;

    // 0x14294fc7d: sub r11d, ecx
    r11 = t162;

    // 0x14294fc8a: and rsi, rax
    rsi = t163;

    // 0x14294fc8d: add r11d, 0x270b4
    r11 = t164;

    // 0x14294fc94: shl r11, 0x2e
    r11 = t165;

    // 0x14294fc98: or rsi, r11
    rsi = t166;

    // 0x14294fc9b: mov rax, rsi
    rax = v15005;

    // 0x14294fcbd: imul rsi, qword ptr [rbp - 0x30]
    rsi = t167;

    // 0x14294fcc2: add rdx, rax
    rdx = t168;

    // 0x14294fcc5: add rdx, rdi
    rdx = v15037;

    // 0x14294fcc8: add rsi, rdi
    rsi = v15033;

    // 0x14294fcd0: add r13, rdx
    r13 = v14589;

    // 0x14294fcd3: sub rsi, rdx
    rsi = v15053;

    // 0x14294fcff: mov r8, rdx
    r8 = v15121;

    // 0x14294fd02: xor r8, rax
    r8 = v15123;

    // 0x14294fd09: mov rcx, r8
    rcx = v15134;

    // 0x14294fd10: mov rdi, r8
    rdi = v15134;

    // 0x14294fd1f: add rsi, r13
    rsi = v15065;

    // 0x14294fd3a: mov r9, rdx
    r9 = v15121;

    // 0x14294fd3d: xor r9, r8
    r9 = v15197;

    // 0x14294fd44: mov rcx, r9
    rcx = v15208;

    // 0x14294fd4b: mov rax, r9
    rax = v15208;

    // 0x14294fd69: mov r10, rdx
    r10 = v15121;

    // 0x14294fd6c: xor r10, r9
    r10 = v15255;

    // 0x14294fd73: mov rcx, r10
    rcx = v15266;

    // 0x14294fd7a: mov r8, r10
    r8 = v15266;

    // 0x14294fda5: xor rdx, rdi
    rdx = v15322;

    // 0x14294fdac: mov rcx, rdx
    rcx = v15331;

    // 0x14294fdb3: mov r9, rdx
    r9 = v15331;

    // 0x14294fdca: or rcx, r11
    rcx = v15297;

    // 0x14294fde4: or rax, rcx
    rax = v15369;

    // 0x14294fdea: mov rax, qword ptr [rbp - 0x288]
    rax = v6971;

    // 0x14294fdfa: mov rcx, qword ptr [rbp - 0x280]
    rcx = v7137;

    // 0x14294fe15: mov r9, rdi
    r9 = v15452;

    // 0x14294fe18: xor r9, rax
    r9 = v15454;

    // 0x14294fe1f: mov rcx, r9
    rcx = v15465;

    // 0x14294fe26: mov r8, r9
    r8 = v15465;

    // 0x14294fe3d: mov r11, rdi
    r11 = v15452;

    // 0x14294fe40: xor r11, r10
    r11 = v15501;

    // 0x14294fe47: mov rcx, r11
    rcx = v15512;

    // 0x14294fe4e: mov r9, r11
    r9 = v15512;

    // 0x14294fe70: mov r10, rdi
    r10 = v15452;

    // 0x14294fe73: xor r10, rax
    r10 = v15563;

    // 0x14294fe7a: mov rcx, r10
    rcx = v15574;

    // 0x14294fe81: mov r11, r10
    r11 = v15574;

    // 0x14294feaf: or r9, rcx
    r9 = v15605;

    // 0x14294febc: xor rdi, r10
    rdi = v15646;

    // 0x14294fec3: mov rcx, rdi
    rcx = v15655;

    // 0x14294feca: mov r11, rdi
    r11 = v15655;

    // 0x14294feef: or rcx, r9
    rcx = v15639;

    // 0x14294ff24: mov r10, rdi
    r10 = v15782;

    // 0x14294ff27: xor r10, r9
    r10 = v15784;

    // 0x14294ff2e: mov rcx, r10
    rcx = v15795;

    // 0x14294ff35: mov r8, r10
    r8 = v15795;

    // 0x14294ff3c: shr r8, cl
    r8 = v15810;

    // 0x14294ff55: mov r10, rdi
    r10 = v15782;

    // 0x14294ff58: xor r10, r9
    r10 = v15845;

    // 0x14294ff5f: mov rcx, r10
    rcx = v15856;

    // 0x14294ff66: mov r11, r10
    r11 = v15856;

    // 0x14294ff91: mov r11, rdi
    r11 = v15782;

    // 0x14294ff94: xor r11, r10
    r11 = v15912;

    // 0x14294ff9b: mov rcx, r11
    rcx = v15923;

    // 0x14294ffa2: mov rbx, r11
    rbx = v15923;

    // 0x14294ffcd: xor rdi, r11
    rdi = v15979;

    // 0x14294ffd4: mov rcx, rdi
    rcx = v15988;

    // 0x14294ffdb: mov rbx, rdi
    rbx = v15988;

    // 0x14294ffe5: or r10, r9
    r10 = v15905;

    // 0x142950001: or rcx, r10
    rcx = v16017;

    // 0x142950007: mov rcx, qword ptr [rbp - 0x258]
    rcx = v10957;

    // 0x142950017: mov rsi, qword ptr [rbp - 0x250]
    rsi = v11112;

    // 0x14295003c: mov r10, rdi
    r10 = v16116;

    // 0x14295003f: xor r10, r9
    r10 = v16118;

    // 0x142950046: mov rcx, r10
    rcx = v16129;

    // 0x14295004d: mov r8, r10
    r8 = v16129;

    // 0x14295006d: mov r11, rdi
    r11 = v16116;

    // 0x142950070: xor r11, r9
    r11 = v16184;

    // 0x142950077: mov rcx, r11
    rcx = v16195;

    // 0x14295007e: mov r10, r11
    r10 = v16195;

    // 0x14295009c: mov rbx, rdi
    rbx = v16116;

    // 0x14295009f: xor rbx, r11
    rbx = v16242;

    // 0x1429500a6: mov rcx, rbx
    rcx = v16253;

    // 0x1429500ad: mov r9, rbx
    r9 = v16253;

    // 0x1429500d8: xor rdi, r10
    rdi = v16309;

    // 0x1429500df: mov rcx, rdi
    rcx = v16318;

    // 0x1429500e6: mov r11, rdi
    r11 = v16318;

    // 0x1429500fd: or rcx, r14
    rcx = v16284;

    // 0x142950119: or rdi, rcx
    rdi = v16356;

    // 0x142950144: mov rbx, qword ptr [rbp - 0x300]
    rbx = v5765;

    // 0x14295014b: mov r9, rbx
    r9 = v16441;

    // 0x14295014e: xor r9, rdi
    r9 = v16439;

    // 0x142950155: mov rcx, r9
    rcx = v16452;

    // 0x14295015c: mov rdx, r9
    rdx = v16452;

    // 0x142950163: shr rdx, cl
    rdx = v16467;

    // 0x142950173: mov r11, rbx
    r11 = v16441;

    // 0x142950176: xor r11, r10
    r11 = v16488;

    // 0x14295017d: mov rcx, r11
    rcx = v16499;

    // 0x142950184: mov r9, r11
    r9 = v16499;

    // 0x1429501a6: mov r10, rbx
    r10 = v16441;

    // 0x1429501a9: xor r10, rdi
    r10 = v16550;

    // 0x1429501b0: mov rcx, r10
    rcx = v16561;

    // 0x1429501b7: mov r11, r10
    r11 = v16561;

    // 0x1429501e5: or rdi, rcx
    rdi = v16592;

    // 0x1429501f2: mov r11, rbx
    r11 = v16441;

    // 0x1429501f5: xor r11, r9
    r11 = v16633;

    // 0x1429501fc: mov rcx, r11
    rcx = v16644;

    // 0x142950203: mov r10, r11
    r10 = v16644;

    // 0x142950224: or rcx, rdi
    rcx = v16626;

    // 0x14295022a: mov rcx, qword ptr [rbp - 0x2c0]
    rcx = v8098;

    // 0x14295023a: mov rdi, qword ptr [rbp - 0x2b0]
    rdi = v8264;

    // 0x14295024e: mov r10, rdi
    r10 = v16749;

    // 0x14295025b: xor r10, r14
    r10 = v16753;

    // 0x142950262: mov rcx, r10
    rcx = v16762;

    // 0x142950269: mov r9, r10
    r9 = v16762;

    // 0x142950280: mov rbx, rdi
    rbx = v16749;

    // 0x142950283: xor rbx, r11
    rbx = v16798;

    // 0x14295028a: mov rcx, rbx
    rcx = v16809;

    // 0x142950291: mov r10, rbx
    r10 = v16809;

    // 0x1429502b3: mov rbx, rdi
    rbx = v16749;

    // 0x1429502b6: xor rbx, r11
    rbx = v16860;

    // 0x1429502bd: mov rcx, rbx
    rcx = v16871;

    // 0x1429502c4: mov r14, rbx
    r14 = v16871;

    // 0x1429502f2: or r10, rcx
    r10 = v16902;

    // 0x1429502ff: xor rdi, r11
    rdi = v16943;

    // 0x142950306: mov rcx, rdi
    rcx = v16952;

    // 0x14295030d: mov rbx, rdi
    rbx = v16952;

    // 0x142950332: or rcx, r10
    rcx = v16936;

    // 0x14295034d: mov rbx, qword ptr [rbp - 0x2a0]
    rbx = v8796;

    // 0x142950354: mov r9, rbx
    r9 = v17051;

    // 0x142950357: xor r9, rdi
    r9 = v17049;

    // 0x14295035e: mov rcx, r9
    rcx = v17062;

    // 0x142950365: mov rdx, r9
    rdx = v17062;

    // 0x14295037c: mov r11, rbx
    r11 = v17051;

    // 0x14295037f: xor r11, r10
    r11 = v17098;

    // 0x142950386: mov rcx, r11
    rcx = v17109;

    // 0x14295038d: mov r9, r11
    r9 = v17109;

    // 0x1429503af: mov r10, rbx
    r10 = v17051;

    // 0x1429503b2: xor r10, rdi
    r10 = v17160;

    // 0x1429503b9: mov rcx, r10
    rcx = v17171;

    // 0x1429503c0: mov r11, r10
    r11 = v17171;

    // 0x1429503ee: or rdi, rcx
    rdi = v17202;

    // 0x1429503fb: mov r11, rbx
    r11 = v17051;

    // 0x1429503fe: xor r11, r9
    r11 = v17243;

    // 0x142950405: mov rcx, r11
    rcx = v17254;

    // 0x14295040c: mov r10, r11
    r10 = v17254;

    // 0x14295042f: or rcx, rdi
    rcx = v17236;

    // 0x14295043e: mov rcx, qword ptr [rbp - 0x270]
    rcx = v9883;

    // 0x14295044e: mov rdx, qword ptr [rbp - 0x268]
    rdx = v10078;

    // 0x14295046a: mov r11, rdx
    r11 = v17388;

    // 0x14295046d: xor r11, r10
    r11 = v17390;

    // 0x142950474: mov rcx, r11
    rcx = v17401;

    // 0x14295047b: mov r9, r11
    r9 = v17401;

    // 0x14295048f: mov r14, rdx
    r14 = v17388;

    // 0x142950492: xor r14, rbx
    r14 = v17430;

    // 0x142950499: mov rcx, r14
    rcx = v17441;

    // 0x1429504a0: mov rdi, r14
    rdi = v17441;

    // 0x1429504d2: mov r11, rdx
    r11 = v17388;

    // 0x1429504d5: xor r11, r9
    r11 = v17508;

    // 0x1429504dc: mov rcx, r11
    rcx = v17519;

    // 0x1429504e3: mov rbx, r11
    rbx = v17519;

    // 0x142950504: or r9, r10
    r9 = v17501;

    // 0x142950511: xor rdx, r10
    rdx = v17582;

    // 0x142950518: mov rcx, rdx
    rcx = v17591;

    // 0x14295051f: mov r11, rdx
    r11 = v17591;

    // 0x142950542: or rcx, r9
    rcx = v17575;

    // 0x142950549: mov rcx, qword ptr [rbp - 0x2d8]
    rcx = v7726;

    // 0x142950559: mov rdx, qword ptr [rbp - 0x2d0]
    rdx = v7913;

    // 0x14295057b: mov r11, rdx
    r11 = v17717;

    // 0x14295057e: xor r11, r9
    r11 = v17719;

    // 0x142950585: mov rcx, r11
    rcx = v17730;

    // 0x14295058c: mov r10, r11
    r10 = v17730;

    // 0x1429505aa: mov r11, rdx
    r11 = v17717;

    // 0x1429505ad: xor r11, r9
    r11 = v17778;

    // 0x1429505b4: mov rcx, r11
    rcx = v17789;

    // 0x1429505bb: mov rdi, r11
    rdi = v17789;

    // 0x1429505e6: mov r11, rdx
    r11 = v17717;

    // 0x1429505e9: xor r11, r10
    r11 = v17845;

    // 0x1429505f0: mov rcx, r11
    rcx = v17856;

    // 0x1429505f7: mov rbx, r11
    rbx = v17856;

    // 0x142950622: xor rdx, r11
    rdx = v17912;

    // 0x142950629: mov rcx, rdx
    rcx = v17921;

    // 0x142950630: mov rbx, rdx
    rbx = v17921;

    // 0x14295063a: or r10, r9
    r10 = v17838;

    // 0x142950656: or rcx, r10
    rcx = v17950;

    // 0x142950689: mov r11, rdx
    r11 = v18048;

    // 0x14295068c: xor r11, r10
    r11 = v18050;

    // 0x142950693: mov rcx, r11
    rcx = v18061;

    // 0x14295069a: mov r9, r11
    r9 = v18061;

    // 0x1429506a1: shr r9, cl
    r9 = v18076;

    // 0x1429506bc: mov r11, rdx
    r11 = v18048;

    // 0x1429506bf: xor r11, r10
    r11 = v18115;

    // 0x1429506c6: mov rcx, r11
    rcx = v18126;

    // 0x1429506cd: mov rdi, r11
    rdi = v18126;

    // 0x1429506d4: shr rdi, cl
    rdi = v18141;

    // 0x1429506eb: mov rbx, rdx
    rbx = v18048;

    // 0x1429506ee: xor rbx, r11
    rbx = v18173;

    // 0x1429506f5: mov rcx, rbx
    rcx = v18184;

    // 0x1429506fc: mov r10, rbx
    r10 = v18184;

    // 0x142950727: xor rdx, r9
    rdx = v18240;

    // 0x14295072e: mov rcx, rdx
    rcx = v18249;

    // 0x142950735: mov r11, rdx
    r11 = v18249;

    // 0x14295074c: or rcx, r14
    rcx = v18215;

    // 0x142950768: or rdx, rcx
    rdx = v18287;

    // 0x14295077f: mov rsi, qword ptr [rbp - 0x150]
    rsi = v4009;

    // 0x142950786: mov r10, rsi
    r10 = v18354;

    // 0x142950789: xor r10, r9
    r10 = v18352;

    // 0x142950790: mov rcx, r10
    rcx = v18365;

    // 0x142950797: mov rdx, r10
    rdx = v18365;

    // 0x1429507ab: and r12, rcx
    r12 = v18394;

    // 0x1429507c2: mov r10, rsi
    r10 = v18354;

    // 0x1429507c5: xor r10, rdi
    r10 = v18421;

    // 0x1429507cc: mov rcx, r10
    rcx = v18432;

    // 0x1429507d3: mov r9, r10
    r9 = v18432;

    // 0x1429507f1: mov r11, rsi
    r11 = v18354;

    // 0x1429507f4: xor r11, r10
    r11 = v18479;

    // 0x1429507fb: mov rcx, r11
    rcx = v18490;

    // 0x142950802: mov rdi, r11
    rdi = v18490;

    // 0x14295082d: xor rsi, r9
    rsi = v18546;

    // 0x142950834: mov rcx, rsi
    rcx = v18555;

    // 0x14295083b: mov r10, rsi
    r10 = v18555;

    // 0x142950852: or rcx, rbx
    rcx = v18521;

    // 0x14295086e: or rdx, rcx
    rdx = v18593;

    // 0x142950885: and r12, rcx
    r12 = v18658;

    // 0x14295088b: mov rcx, qword ptr [rbp - 0x2a8]
    rcx = v10605;

    // 0x14295089b: mov rdx, qword ptr [rbp - 0x298]
    rdx = v10766;

    // 0x1429508b7: mov r10, rdx
    r10 = v18714;

    // 0x1429508ba: xor r10, r9
    r10 = v18716;

    // 0x1429508c1: mov rcx, r10
    rcx = v18727;

    // 0x1429508c8: mov rdi, r10
    rdi = v18727;

    // 0x1429508dc: mov rbx, rdx
    rbx = v18714;

    // 0x1429508df: xor rbx, r11
    rbx = v18756;

    // 0x1429508e6: mov rcx, rbx
    rcx = v18767;

    // 0x1429508ed: mov r14, rbx
    r14 = v18767;

    // 0x14295091f: mov r11, rdx
    r11 = v18714;

    // 0x142950922: xor r11, r9
    r11 = v18834;

    // 0x142950929: mov rcx, r11
    rcx = v18845;

    // 0x142950930: mov rbx, r11
    rbx = v18845;

    // 0x142950951: or r9, r10
    r9 = v18827;

    // 0x14295095e: xor rdx, r10
    rdx = v18908;

    // 0x142950965: mov rcx, rdx
    rcx = v18917;

    // 0x14295096c: mov r11, rdx
    r11 = v18917;

    // 0x14295098f: or rcx, r9
    rcx = v18901;

    // 0x1429509a7: and r12, rdx
    r12 = v19006;

    // 0x1429509bb: mov rdi, rcx
    rdi = v19022;

    // 0x1429509c5: mov rcx, qword ptr [rbp - 0x338]
    rcx = v7307;

    // 0x1429509d5: mov rsi, qword ptr [rbp - 0x320]
    rsi = v7440;

    // 0x1429509f4: mov r9, r8
    r9 = v19103;

    // 0x1429509f7: xor r9, r11
    r9 = v19105;

    // 0x1429509fe: mov rcx, r9
    rcx = v19116;

    // 0x142950a05: mov r10, r9
    r10 = v19116;

    // 0x142950a1c: mov r15, r8
    r15 = v19103;

    // 0x142950a1f: xor r15, r14
    r15 = v19152;

    // 0x142950a26: mov rcx, r15
    rcx = v19163;

    // 0x142950a2d: mov r9, r15
    r9 = v19163;

    // 0x142950a4f: mov r14, r8
    r14 = v19103;

    // 0x142950a52: xor r14, r11
    r14 = v19214;

    // 0x142950a59: mov rcx, r14
    rcx = v19225;

    // 0x142950a60: mov r15, r14
    r15 = v19225;

    // 0x142950a8e: or r10, rcx
    r10 = v19256;

    // 0x142950a9b: xor r8, r11
    r8 = v19297;

    // 0x142950aa2: mov rcx, r8
    rcx = v19306;

    // 0x142950aa9: mov r14, r8
    r14 = v19306;

    // 0x142950aca: mov r8, r12
    r8 = v19015;

    // 0x142950ad7: and r8, r13
    r8 = v19364;

    // 0x142950ae2: or rcx, r10
    rcx = v19290;

    // 0x142950b1e: mov r15, r10
    r15 = v19453;

    // 0x142950b21: xor r15, rbx
    r15 = v19455;

    // 0x142950b28: mov rcx, r15
    rcx = v19466;

    // 0x142950b2f: mov r14, r15
    r14 = v19466;

    // 0x142950b54: mov r15, r10
    r15 = v19453;

    // 0x142950b57: xor r15, rbx
    r15 = v19523;

    // 0x142950b5e: mov rcx, r15
    rcx = v19534;

    // 0x142950b65: mov r11, r15
    r11 = v19534;

    // 0x142950b86: mov r14, r10
    r14 = v19453;

    // 0x142950b89: xor r14, rax
    r14 = v15563;

    // 0x142950b90: mov rcx, r14
    rcx = v19599;

    // 0x142950b97: mov r15, r14
    r15 = v19599;

    // 0x142950bc2: xor r10, r14
    r10 = v19655;

    // 0x142950bc9: mov rcx, r10
    rcx = v19664;

    // 0x142950bd0: mov r15, r10
    r15 = v19664;

    // 0x142950bda: or rax, rbx
    rax = v19583;

    // 0x142950bfc: or rcx, rax
    rcx = v19693;

    // 0x142950c43: mov rbx, rax
    rbx = v19822;

    // 0x142950c46: xor rbx, r11
    rbx = v19824;

    // 0x142950c4d: mov rcx, rbx
    rcx = v19835;

    // 0x142950c54: mov r10, rbx
    r10 = v19835;

    // 0x142950c68: mov r15, rax
    r15 = v19822;

    // 0x142950c6b: xor r15, r14
    r15 = v19864;

    // 0x142950c72: mov rcx, r15
    rcx = v19875;

    // 0x142950c79: mov r12, r15
    r12 = v19875;

    // 0x142950cab: mov r14, rax
    r14 = v19822;

    // 0x142950cae: xor r14, r11
    r14 = v19942;

    // 0x142950cb5: mov rcx, r14
    rcx = v19953;

    // 0x142950cbc: mov r15, r14
    r15 = v19953;

    // 0x142950cdd: or r11, rbx
    r11 = v19935;

    // 0x142950cea: xor rax, rbx
    rax = v20016;

    // 0x142950cf1: mov rcx, rax
    rcx = v20025;

    // 0x142950cf8: mov r14, rax
    r14 = v20025;

    // 0x142950d1b: or rax, r11
    rax = v20009;

    // 0x142950d21: mov rax, qword ptr [rbp - 0x310]
    rax = v10238;

    // 0x142950d31: mov rcx, qword ptr [rbp - 0x308]
    rcx = v10376;

    // 0x142950d53: mov r14, rax
    r14 = v20144;

    // 0x142950d56: xor r14, r11
    r14 = v20146;

    // 0x142950d5d: mov rcx, r14
    rcx = v20157;

    // 0x142950d64: mov r10, r14
    r10 = v20157;

    // 0x142950d87: mov r14, rax
    r14 = v20144;

    // 0x142950d8a: xor r14, r11
    r14 = v20214;

    // 0x142950d91: mov rcx, r14
    rcx = v20225;

    // 0x142950d98: mov rbx, r14
    rbx = v20225;

    // 0x142950db6: mov r15, rax
    r15 = v20144;

    // 0x142950db9: xor r15, r14
    r15 = v20272;

    // 0x142950dc0: mov rcx, r15
    rcx = v20283;

    // 0x142950dc7: mov r11, r15
    r11 = v20283;

    // 0x142950dce: shr r11, cl
    r11 = v20298;

    // 0x142950df2: xor rax, rbx
    rax = v20339;

    // 0x142950df9: mov rcx, rax
    rcx = v20348;

    // 0x142950e00: mov r14, rax
    r14 = v20348;

    // 0x142950e17: or rcx, r12
    rcx = v20314;

    // 0x142950e3c: or rax, rcx
    rax = v20386;

    // 0x142950e7a: mov r14, rax
    r14 = v20507;

    // 0x142950e7d: xor r14, r11
    r14 = v20509;

    // 0x142950e84: mov rcx, r14
    rcx = v20520;

    // 0x142950e8b: mov rbx, r14
    rbx = v20520;

    // 0x142950e92: shr rbx, cl
    rbx = v20535;

    // 0x142950ea9: mov r14, rax
    r14 = v20507;

    // 0x142950eac: xor r14, r11
    r14 = v20568;

    // 0x142950eb3: mov rcx, r14
    rcx = v20579;

    // 0x142950eba: mov r10, r14
    r10 = v20579;

    // 0x142950ee5: mov r14, rax
    r14 = v20507;

    // 0x142950ee8: xor r14, rbx
    r14 = v20635;

    // 0x142950eef: mov rcx, r14
    rcx = v20646;

    // 0x142950ef6: mov r15, r14
    r15 = v20646;

    // 0x142950f21: xor rax, r14
    rax = v20702;

    // 0x142950f28: mov rcx, rax
    rcx = v20711;

    // 0x142950f2f: mov r15, rax
    r15 = v20711;

    // 0x142950f39: or rbx, r11
    rbx = v20628;

    // 0x142950f5e: or rax, rbx
    rax = v20740;

    // 0x142950f6f: and rax, r9
    rax = v20805;

    // 0x142950fa6: mov r14, r9
    r14 = v20863;

    // 0x142950fa9: xor r14, rbx
    r14 = v20865;

    // 0x142950fb0: mov rcx, r14
    rcx = v20876;

    // 0x142950fb7: mov r10, r14
    r10 = v20876;

    // 0x142950fd5: mov rbx, r9
    rbx = v20863;

    // 0x142950fd8: xor rbx, r11
    rbx = v20924;

    // 0x142950fdf: mov rcx, rbx
    rcx = v20935;

    // 0x142950fe6: mov r14, rbx
    r14 = v20935;

    // 0x142951011: mov r14, r9
    r14 = v20863;

    // 0x142951014: xor r14, rbx
    r14 = v20991;

    // 0x14295101b: mov rcx, r14
    rcx = v21002;

    // 0x142951022: mov r15, r14
    r15 = v21002;

    // 0x14295104d: xor r9, r14
    r9 = v21058;

    // 0x142951054: mov rcx, r9
    rcx = v21067;

    // 0x14295105b: mov r15, r9
    r15 = v21067;

    // 0x142951065: or rbx, r11
    rbx = v20984;

    // 0x14295108b: or rcx, rbx
    rcx = v21096;

    // 0x14295109c: and rax, rcx
    rax = v21165;

    // 0x1429510d6: mov rbx, r9
    rbx = v21231;

    // 0x1429510d9: xor rbx, r11
    rbx = v21233;

    // 0x1429510e0: mov rcx, rbx
    rcx = v21244;

    // 0x1429510e7: mov r10, rbx
    r10 = v21244;

    // 0x1429510ee: shr r10, cl
    r10 = v21259;

    // 0x1429510fb: mov r15, r9
    r15 = v21231;

    // 0x1429510fe: xor r15, r14
    r15 = v21273;

    // 0x142951105: mov rcx, r15
    rcx = v21284;

    // 0x14295110c: mov r12, r15
    r12 = v21284;

    // 0x14295113e: mov r14, r9
    r14 = v21231;

    // 0x142951141: xor r14, r11
    r14 = v21351;

    // 0x142951148: mov rcx, r14
    rcx = v21362;

    // 0x14295114f: mov r15, r14
    r15 = v21362;

    // 0x142951170: or r11, rbx
    r11 = v21344;

    // 0x14295117d: xor r9, rbx
    r9 = v21425;

    // 0x142951184: mov rcx, r9
    rcx = v21434;

    // 0x14295118b: mov r14, r9
    r14 = v21434;

    // 0x1429511b8: or rcx, r11
    rcx = v21418;

    // 0x1429511c9: and r9, rax
    r9 = v21525;

    // 0x1429511ff: mov r14, rax
    r14 = v21591;

    // 0x142951202: xor r14, rbx
    r14 = v21593;

    // 0x142951209: mov rcx, r14
    rcx = v21604;

    // 0x142951210: mov r11, r14
    r11 = v21604;

    // 0x142951224: mov r12, rax
    r12 = v21591;

    // 0x142951227: xor r12, r15
    r12 = v21633;

    // 0x14295122e: mov rcx, r12
    rcx = v21644;

    // 0x142951235: mov r10, r12
    r10 = v21644;

    // 0x142951267: mov r14, rax
    r14 = v21591;

    // 0x14295126a: xor r14, r11
    r14 = v21711;

    // 0x142951271: mov rcx, r14
    rcx = v21722;

    // 0x142951278: mov r15, r14
    r15 = v21722;

    // 0x142951299: or r11, rbx
    r11 = v21704;

    // 0x1429512a6: xor rax, rbx
    rax = v21785;

    // 0x1429512ad: mov rcx, rax
    rcx = v21794;

    // 0x1429512b4: mov r14, rax
    r14 = v21794;

    // 0x1429512e0: or rcx, r11
    rcx = v21778;

    // 0x1429512f0: and r10, r9
    r10 = v21885;

    // 0x1429512f3: mov rcx, rax
    rcx = v21883;

    // 0x142951308: mov r11, r10
    r11 = v21903;

    // 0x14295130b: and r11, r13
    r11 = v19364;

    // 0x142951318: mov rcx, qword ptr [rbp - 0x30]
    rcx = v19044;

    // 0x142951325: mov rdx, rcx
    rdx = v21960;

    // 0x142951333: mov rbx, rcx
    rbx = v21988;

    // 0x142951336: mov rdi, rcx
    rdi = v21988;

    // 0x142951340: and rbx, r13
    rbx = v19364;

    // 0x14295134a: and rdx, r13
    rdx = v19364;

    // 0x14295139a: mov rax, rcx
    rax = v22007;

    // 0x1429513a0: mov rbx, rax
    rbx = v22129;

    // 0x1429513b9: mov r14, qword ptr [rbp - 0x40]
    r14 = v12946;

    // 0x1429513ca: mov rax, rcx
    rax = v22007;

    // 0x1429513ec: mov r12, rax
    r12 = v22180;

    // 0x1429513ef: add r12, qword ptr [rbp - 0x58]
    r12 = v22222;

    // 0x1429513f3: mov r10, r9
    r10 = v22214;

    // 0x1429513f6: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2818;

    // 0x1429513fd: adc r10, r11
    r10 = v22232;

    // 0x14295140c: add rbx, r12
    rbx = v22134;

    // 0x14295140f: adc rdi, r10
    rdi = v22148;

    // 0x14295143c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v11286;

    // 0x142951460: mov rax, rcx
    rax = v22007;

    // 0x142951466: mov r14, rax
    r14 = v22357;

    // 0x142951473: sub r14, r12
    r14 = v22362;

    // 0x142951476: sbb r8, r10
    r8 = v22376;

    // 0x14295147d: imul r8, rsi
    r8 = v22392;

    // 0x142951481: imul r14, rsi
    r14 = v22384;

    // 0x142951495: mov rax, qword ptr [rbp - 0x58]
    rax = v2913;

    // 0x1429514aa: mov r15, rax
    r15 = v22445;

    // 0x1429514ad: add rdx, r13
    rdx = v22439;

    // 0x1429514b4: add rcx, rdx
    rcx = v22452;

    // 0x1429514b7: mov r11, qword ptr [rbp - 0x30]
    r11 = v22180;

    // 0x1429514bb: sub r11, r12
    r11 = v22472;

    // 0x1429514be: sbb r9, r10
    r9 = v22214;

    // 0x1429514c1: add r15, r11
    r15 = v22474;

    // 0x1429514c8: adc rcx, r9
    rcx = v22482;

    // 0x1429514d1: mov rax, qword ptr [rbp - 0x10]
    rax = v13576;

    // 0x1429514dd: add rbx, r15
    rbx = v22419;

    // 0x1429514e0: adc rdi, rcx
    rdi = v22427;

    // 0x1429514e3: mov rax, qword ptr [rbp - 0x38]
    rax = v12444;

    // 0x1429514e7: mov esi, eax
    rsi = t69;

    // 0x1429514f6: mov rax, qword ptr [rbp - 0x58]
    rax = v2913;

    // 0x14295150b: mov r13, rax
    r13 = v22580;

    // 0x14295150e: add rdx, r12
    rdx = v22574;

    // 0x142951519: add r10, rdx
    r10 = v22587;

    // 0x142951523: add r13, r11
    r13 = v22474;

    // 0x142951526: adc r10, r9
    r10 = v22482;

    // 0x14295152f: sub r13, r15
    r13 = v22641;

    // 0x142951532: sbb r10, rcx
    r10 = v22649;

    // 0x142951539: imul r13, rsi
    r13 = 0x0;

    // 0x14295153d: add rbx, r13
    rbx = v22543;

    // 0x142951540: adc rdi, r10
    rdi = v22551;

    // 0x142951543: mov eax, dword ptr [rbp - 0x194]
    rax = t169;

    // 0x142951549: and al, byte ptr [rbp - 1]
    rax = t170;

    // 0x14295154c: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3442;

    // 0x142951553: and al, dl
    rax = t171;

    // 0x142951558: mov rsi, qword ptr [rbp - 0x18]
    rsi = v14166;

    // 0x142951576: mov rax, qword ptr [rbp - 0x58]
    rax = v2913;

    // 0x14295158b: add rdx, r12
    rdx = v22758;

    // 0x14295158e: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2818;

    // 0x142951599: add r11, rdx
    r11 = v22769;

    // 0x14295159c: add rax, qword ptr [rbp - 0x30]
    rax = v22474;

    // 0x1429515a0: adc r11, r9
    r11 = v22482;

    // 0x1429515a9: sub rax, r15
    rax = v22807;

    // 0x1429515ac: sbb r11, rcx
    r11 = v22815;

    // 0x1429515af: sub rax, r13
    rax = v22823;

    // 0x1429515b2: sbb r11, r10
    r11 = v22831;

    // 0x1429515b5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v22736;

    // 0x1429515c1: add rax, rbx
    rax = v22681;

    // 0x1429515cb: adc r11, rdi
    r11 = v22689;

    // 0x1429515d5: mov rcx, qword ptr [rbp - 0x2e8]
    rcx = v13690;

    // 0x1429515e3: mov r15, qword ptr [rbp - 0x60]
    r15 = v14404;

    // 0x1429515e7: mov rax, r15
    rax = v22912;

    // 0x1429515ea: mov r14, qword ptr [rbp - 0x68]
    r14 = v14043;

    // 0x1429515ee: or rax, r14
    rax = v22916;

    // 0x1429515f8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11877;

    // 0x1429515fc: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12770;

    // 0x14295160f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v12444;

    // 0x142951613: not sil
    rsi = t172;

    // 0x142951616: or sil, bl
    rsi = t173;

    // 0x142951619: movzx esi, sil
    rsi = t174;

    // 0x142951620: and ecx, esi
    rcx = t175;

    // 0x142951622: or rcx, rax
    rcx = v22967;

    // 0x14295162f: imul rsi, rcx
    rsi = t176;

    // 0x14295163d: add rdi, rsi
    rdi = t177;

    // 0x142951640: imul rdi, qword ptr [rbp - 0x350]
    rdi = t178;

    // 0x14295164c: mov r11, qword ptr [rbp - 0x70]
    r11 = v11786;

    // 0x142951650: mov rdi, r11
    rdi = v23012;

    // 0x142951653: mov r10, qword ptr [rbp - 0x1f0]
    r10 = v2959;

    // 0x14295165a: imul rdi, r10
    rdi = v23016;

    // 0x142951668: imul r8, rdi
    r8 = t179;

    // 0x142951676: imul rdi, rsi
    rdi = t180;

    // 0x14295167a: mov r9, r10
    r9 = v23016;

    // 0x14295167d: imul r9, rsi
    r9 = t181;

    // 0x142951681: add r9, r8
    r9 = t182;

    // 0x142951684: add rsi, r9
    rsi = t183;

    // 0x142951687: inc rsi
    rsi = t184;

    // 0x14295168a: add rdi, r10
    rdi = t185;

    // 0x14295168d: mov r12, qword ptr [rbp - 0x10]
    r12 = v13576;

    // 0x142951695: add rdi, rsi
    rdi = v23063;

    // 0x142951698: sub r8, rsi
    r8 = v23024;

    // 0x1429516a5: mov rsi, r10
    rsi = v23016;

    // 0x1429516a8: imul rbx, r10
    rbx = t186;

    // 0x1429516ac: movabs r9, 0xdc450b4bca5bf09a
    r9 = 0xdc450b4bca5bf09a;

    // 0x1429516b6: imul rsi, r9
    rsi = t187;

    // 0x1429516ba: add rsi, r8
    rsi = t188;

    // 0x1429516bd: add rsi, r9
    rsi = t189;

    // 0x1429516c0: inc rsi
    rsi = t190;

    // 0x1429516c3: add rbx, r8
    rbx = t191;

    // 0x1429516ce: add rdi, rsi
    rdi = v23077;

    // 0x1429516d1: sub rbx, rsi
    rbx = v23130;

    // 0x1429516d8: add rbx, rdi
    rbx = v23142;

    // 0x1429516fb: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2972;

    // 0x142951702: add rdx, rdi
    rdx = v23193;

    // 0x142951705: mov r10, qword ptr [rbp - 0xd8]
    r10 = v14559;

    // 0x142951710: sub rdi, rdx
    rdi = v23189;

    // 0x142951713: mov r8, qword ptr [rbp - 0x108]
    r8 = v15005;

    // 0x14295171a: add r8, rdi
    r8 = v23217;

    // 0x14295171d: add rdi, qword ptr [rbp - 0x110]
    rdi = v14603;

    // 0x142951724: add rdx, rsi
    rdx = v23183;

    // 0x14295172b: sub rdi, r8
    rdi = v23227;

    // 0x14295172e: add rdx, r8
    rdx = v23243;

    // 0x142951735: add rdx, rdi
    rdx = v23263;

    // 0x14295174d: mov r8, qword ptr [rbp - 0x358]
    r8 = v2998;

    // 0x142951754: imul rsi, r8
    rsi = t192;

    // 0x14295176a: add rdi, rsi
    rdi = v23292;

    // 0x142951777: imul rsi, r8
    rsi = t193;

    // 0x14295177f: add r10, rsi
    r10 = v23316;

    // 0x142951786: add r10, rdi
    r10 = v23306;

    // 0x14295179a: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2831;

    // 0x1429517a4: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v3011;

    // 0x1429517d7: or rdx, r15
    rdx = v23407;

    // 0x1429517de: imul rsi, rdx
    rsi = v23378;

    // 0x1429517e2: add rdi, rsi
    rdi = 0x0;

    // 0x1429517f3: imul rdx, rcx
    rdx = t194;

    // 0x142951801: add rsi, rdx
    rsi = t195;

    // 0x142951804: imul rsi, qword ptr [rbp - 0x360]
    rsi = t196;

    // 0x14295181d: imul rdx, rcx
    rdx = t197;

    // 0x14295182b: add rcx, rdx
    rcx = t198;

    // 0x14295182e: imul rcx, qword ptr [rbp - 0x368]
    rcx = t199;

    // 0x140453a56: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x140453a5b;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t200;
    *(uint8_t*)0x7fff001fee4e = t201;
    *(uint8_t*)0x7fff001fee4d = t202;
    *(uint8_t*)0x7fff001fee4c = t203;
    *(uint8_t*)0x7fff001fee4b = t204;
    *(uint8_t*)0x7fff001fee4a = t205;
    *(uint8_t*)0x7fff001fee49 = t206;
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
    *(uint8_t*)0x7fff001fee77 = t207;
    *(uint8_t*)0x7fff001fee76 = t208;
    *(uint8_t*)0x7fff001fee75 = t209;
    *(uint8_t*)0x7fff001fee74 = t210;
    *(uint8_t*)0x7fff001fee73 = t211;
    *(uint8_t*)0x7fff001fee72 = t212;
    *(uint8_t*)0x7fff001fee71 = t213;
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
    *(uint8_t*)0x7fff001fee97 = t214;
    *(uint8_t*)0x7fff001fee96 = t215;
    *(uint8_t*)0x7fff001fee95 = t216;
    *(uint8_t*)0x7fff001fee94 = t217;
    *(uint8_t*)0x7fff001fee93 = t218;
    *(uint8_t*)0x7fff001fee92 = t219;
    *(uint8_t*)0x7fff001fee91 = t220;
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
    *(uint8_t*)0x7fff001feecf = t221;
    *(uint8_t*)0x7fff001feece = t222;
    *(uint8_t*)0x7fff001feecd = t223;
    *(uint8_t*)0x7fff001feecc = t224;
    *(uint8_t*)0x7fff001feecb = t225;
    *(uint8_t*)0x7fff001feeca = t226;
    *(uint8_t*)0x7fff001feec9 = t227;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t228;
    *(uint8_t*)0x7fff001fee26 = t229;
    *(uint8_t*)0x7fff001fee25 = t230;
    *(uint8_t*)0x7fff001fee24 = t231;
    *(uint8_t*)0x7fff001fee23 = t232;
    *(uint8_t*)0x7fff001fee22 = t233;
    *(uint8_t*)0x7fff001fee21 = t234;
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
    *(uint8_t*)0x7fff001fef2f = t235;
    *(uint8_t*)0x7fff001fef2e = t236;
    *(uint8_t*)0x7fff001fef2d = t237;
    *(uint8_t*)0x7fff001fef2c = t238;
    *(uint8_t*)0x7fff001fef2b = t239;
    *(uint8_t*)0x7fff001fef2a = t240;
    *(uint8_t*)0x7fff001fef29 = t241;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t242;
    *(uint8_t*)0x7fff001fef3e = t243;
    *(uint8_t*)0x7fff001fef3d = t244;
    *(uint8_t*)0x7fff001fef3c = t245;
    *(uint8_t*)0x7fff001fef3b = t246;
    *(uint8_t*)0x7fff001fef3a = t247;
    *(uint8_t*)0x7fff001fef39 = t248;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t249;
    *(uint8_t*)0x7fff001fef46 = t250;
    *(uint8_t*)0x7fff001fef45 = t251;
    *(uint8_t*)0x7fff001fef44 = t252;
    *(uint8_t*)0x7fff001fef43 = t253;
    *(uint8_t*)0x7fff001fef42 = t254;
    *(uint8_t*)0x7fff001fef41 = t255;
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
    *(uint8_t*)0x7fff001fef67 = t256;
    *(uint8_t*)0x7fff001fef66 = t257;
    *(uint8_t*)0x7fff001fef65 = t258;
    *(uint8_t*)0x7fff001fef64 = t259;
    *(uint8_t*)0x7fff001fef63 = t260;
    *(uint8_t*)0x7fff001fef62 = t261;
    *(uint8_t*)0x7fff001fef61 = t262;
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
    *(uint8_t*)0x7fff001fef97 = t263;
    *(uint8_t*)0x7fff001fef96 = t264;
    *(uint8_t*)0x7fff001fef95 = t265;
    *(uint8_t*)0x7fff001fef94 = t266;
    *(uint8_t*)0x7fff001fef93 = t267;
    *(uint8_t*)0x7fff001fef92 = t268;
    *(uint8_t*)0x7fff001fef91 = t269;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t270;
    *(uint8_t*)0x7fff001fef9e = t271;
    *(uint8_t*)0x7fff001fef9d = t272;
    *(uint8_t*)0x7fff001fef9c = t273;
    *(uint8_t*)0x7fff001fef9b = t274;
    *(uint8_t*)0x7fff001fef9a = t275;
    *(uint8_t*)0x7fff001fef99 = t276;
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
    *(uint8_t*)0x7fff001fefb7 = t277;
    *(uint8_t*)0x7fff001fefb6 = t278;
    *(uint8_t*)0x7fff001fefb5 = t279;
    *(uint8_t*)0x7fff001fefb4 = t280;
    *(uint8_t*)0x7fff001fefb3 = t281;
    *(uint8_t*)0x7fff001fefb2 = t282;
    *(uint8_t*)0x7fff001fefb1 = t283;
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

    // 0x140453a65: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141bdfd1d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x28;
    *(uint8_t*)0x7fff001fee46 = 0x56;
    *(uint8_t*)0x7fff001fee45 = 0xf2;
    *(uint8_t*)0x7fff001fee44 = 0xe6;
    *(uint8_t*)0x7fff001fee43 = 0x69;
    *(uint8_t*)0x7fff001fee42 = 0x48;
    *(uint8_t*)0x7fff001fee41 = 0x32;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141bdfd2e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x22;
    *(uint8_t*)0x7fff001fefde = 0xa7;
    *(uint8_t*)0x7fff001fefdd = 0xed;
    *(uint8_t*)0x7fff001fefdc = 0xc9;
    *(uint8_t*)0x7fff001fefdb = 0x92;
    *(uint8_t*)0x7fff001fefda = 0xd9;
    *(uint8_t*)0x7fff001fefd9 = 0x8d;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14294da61: push rbp
    *(uint8_t*)0x7fff001fee37 = t256;
    *(uint8_t*)0x7fff001fee36 = t257;
    *(uint8_t*)0x7fff001fee35 = t258;
    *(uint8_t*)0x7fff001fee34 = t259;
    *(uint8_t*)0x7fff001fee33 = t260;
    *(uint8_t*)0x7fff001fee32 = t261;
    *(uint8_t*)0x7fff001fee31 = t262;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14294da70: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x28;
    *(uint8_t*)0x7fff001fec2e = 0x56;
    *(uint8_t*)0x7fff001fec2d = 0xf2;
    *(uint8_t*)0x7fff001fec2c = 0xe6;
    *(uint8_t*)0x7fff001fec2b = 0x69;
    *(uint8_t*)0x7fff001fec2a = 0x48;
    *(uint8_t*)0x7fff001fec29 = 0x32;
    *(uint64_t*)0x7fff001fec28 = v2792;

    // 0x14294da7c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t284;
    *(uint8_t*)0x7fff001fee06 = t285;
    *(uint8_t*)0x7fff001fee05 = t286;
    *(uint8_t*)0x7fff001fee04 = t287;
    *(uint8_t*)0x7fff001fee03 = t288;
    *(uint8_t*)0x7fff001fee02 = t289;
    *(uint8_t*)0x7fff001fee01 = t290;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x14294da85: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x14294daab: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa32626d8839b6aab;

    // 0x14294dac1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa32626d8839b6aac;

    // 0x14294dafb: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2913;

    // 0x14294db0e: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x60;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x4;
    *(uint64_t*)0x7fff001feae0 = v2946;

    // 0x14294db1a: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = t291;
    *(uint8_t*)0x7fff001fec46 = t292;
    *(uint8_t*)0x7fff001fec45 = t293;
    *(uint8_t*)0x7fff001fec44 = t294;
    *(uint8_t*)0x7fff001fec43 = t295;
    *(uint8_t*)0x7fff001fec42 = t296;
    *(uint8_t*)0x7fff001fec41 = t297;
    *(uint64_t*)0x7fff001fec40 = v2959;

    // 0x14294db29: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t298;
    *(uint8_t*)0x7fff001fed3e = t299;
    *(uint8_t*)0x7fff001fed3d = t300;
    *(uint8_t*)0x7fff001fed3c = t301;
    *(uint8_t*)0x7fff001fed3b = t302;
    *(uint8_t*)0x7fff001fed3a = t303;
    *(uint8_t*)0x7fff001fed39 = t304;
    *(uint64_t*)0x7fff001fed38 = v2972;

    // 0x14294db38: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x1;
    *(uint8_t*)0x7fff001fec23 = 0x40;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x3d;
    *(uint64_t*)0x7fff001fec20 = v2985;

    // 0x14294db47: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = t305;
    *(uint8_t*)0x7fff001feade = t306;
    *(uint8_t*)0x7fff001feadd = t307;
    *(uint8_t*)0x7fff001feadc = t308;
    *(uint8_t*)0x7fff001feadb = t309;
    *(uint8_t*)0x7fff001feada = t310;
    *(uint8_t*)0x7fff001fead9 = t311;
    *(uint64_t*)0x7fff001fead8 = v2998;

    // 0x14294db56: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3011;

    // 0x14294db65: mov qword ptr [rbp - 0x380], r8
    *(uint8_t*)0x7fff001feab7 = t312;
    *(uint8_t*)0x7fff001feab6 = t313;
    *(uint8_t*)0x7fff001feab5 = t314;
    *(uint8_t*)0x7fff001feab4 = t315;
    *(uint8_t*)0x7fff001feab3 = t316;
    *(uint8_t*)0x7fff001feab2 = t317;
    *(uint8_t*)0x7fff001feab1 = t318;
    *(uint64_t*)0x7fff001feab0 = v3024;

    // 0x14294db74: mov qword ptr [rbp - 0x360], rdx
    *(uint8_t*)0x7fff001fead7 = t319;
    *(uint8_t*)0x7fff001fead6 = t320;
    *(uint8_t*)0x7fff001fead5 = t321;
    *(uint8_t*)0x7fff001fead4 = t322;
    *(uint8_t*)0x7fff001fead3 = t323;
    *(uint8_t*)0x7fff001fead2 = t324;
    *(uint8_t*)0x7fff001fead1 = t325;
    *(uint64_t*)0x7fff001fead0 = v3037;

    // 0x14294db83: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = t326;
    *(uint8_t*)0x7fff001feace = t327;
    *(uint8_t*)0x7fff001feacd = t328;
    *(uint8_t*)0x7fff001feacc = t329;
    *(uint8_t*)0x7fff001feacb = t330;
    *(uint8_t*)0x7fff001feaca = t331;
    *(uint8_t*)0x7fff001feac9 = t332;
    *(uint64_t*)0x7fff001feac8 = v3050;

    // 0x14294db92: mov qword ptr [rbp - 0x370], rdx
    *(uint8_t*)0x7fff001feac7 = t333;
    *(uint8_t*)0x7fff001feac6 = t334;
    *(uint8_t*)0x7fff001feac5 = t335;
    *(uint8_t*)0x7fff001feac4 = t336;
    *(uint8_t*)0x7fff001feac3 = t337;
    *(uint8_t*)0x7fff001feac2 = t338;
    *(uint8_t*)0x7fff001feac1 = t339;
    *(uint64_t*)0x7fff001feac0 = v3063;

    // 0x14294dba1: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t340;
    *(uint8_t*)0x7fff001fed5e = t341;
    *(uint8_t*)0x7fff001fed5d = t342;
    *(uint8_t*)0x7fff001fed5c = t343;
    *(uint8_t*)0x7fff001fed5b = t344;
    *(uint8_t*)0x7fff001fed5a = t345;
    *(uint8_t*)0x7fff001fed59 = t346;
    *(uint64_t*)0x7fff001fed58 = v3076;

    // 0x14294dbb0: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3089;

    // 0x14294dbbf: mov qword ptr [rbp - 0x378], rdx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v3102;

    // 0x14294dbce: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t347;
    *(uint8_t*)0x7fff001fecbe = t348;
    *(uint8_t*)0x7fff001fecbd = t349;
    *(uint8_t*)0x7fff001fecbc = t350;
    *(uint8_t*)0x7fff001fecbb = t351;
    *(uint8_t*)0x7fff001fecba = t352;
    *(uint8_t*)0x7fff001fecb9 = t353;
    *(uint64_t*)0x7fff001fecb8 = v3115;

    // 0x14294dbdd: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3128;

    // 0x14294dbec: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3141;

    // 0x14294dc29: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v2877;

    // 0x14294dc71: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v2875;

    // 0x14294dc7b: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3288;

    // 0x14294dc9a: cmp rdx, rcx
    *(bytes<0>*)<sym> = v3320;

    // 0x14294dcad: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3357;

    // 0x14294dcb5: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3385;

    // 0x14294dcc3: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x33cd04b166a8e7af;

    // 0x14294dcc6: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x14294dcd6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x33cd04b166a8e7b0;

    // 0x14294dcd9: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x22;
    *(uint8_t*)0x7fff001fed86 = 0xa7;
    *(uint8_t*)0x7fff001fed85 = 0xed;
    *(uint8_t*)0x7fff001fed84 = 0xc9;
    *(uint8_t*)0x7fff001fed83 = 0x92;
    *(uint8_t*)0x7fff001fed82 = 0xd9;
    *(uint8_t*)0x7fff001fed81 = 0x8d;
    *(uint64_t*)0x7fff001fed80 = v2831;

    // 0x14294dce6: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3442;

    // 0x14294dd17: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t354;
    *(uint8_t*)0x7fff001fedbe = t355;
    *(uint8_t*)0x7fff001fedbd = t356;
    *(uint8_t*)0x7fff001fedbc = t357;
    *(uint8_t*)0x7fff001fedbb = t358;
    *(uint8_t*)0x7fff001fedba = t359;
    *(uint8_t*)0x7fff001fedb9 = t360;
    *(uint64_t*)0x7fff001fedb8 = v3488;

    // 0x14294dd2f: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3527;

    // 0x14294dd42: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3548;

    // 0x14294dd5e: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3581;

    // 0x14294dd7d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3633;

    // 0x14294dd84: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3566;

    // 0x14294dd96: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3599;

    // 0x14294dd9e: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294dda0: mov qword ptr [rbp - 0x388], r12
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x7f;
    *(uint8_t*)0x7fff001feaac = 0xff;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x1f;
    *(uint8_t*)0x7fff001feaa9 = 0xee;
    *(uint64_t*)0x7fff001feaa8 = v2673;

    // 0x14294ddaf: cmp cl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ddd7: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3788;

    // 0x14294ddf4: cmp sil, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ddfb: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294de06: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294de4b: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v4009;

    // 0x14294de6b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294de7c: cmp cl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294deb5: cmp r12b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294dec1: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294decf: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294dee9: mov dword ptr [rbp - 0x158], eax
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x14294df3d: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294df47: mov dword ptr [rbp - 0x170], r14d
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x14294df4e: cmp cl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294df63: mov dword ptr [rbp - 0x168], ecx
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x14294df92: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294df98: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294dfa2: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294dfbd: mov dword ptr [rbp - 0x1dc], eax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x14294e007: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e010: mov dword ptr [rbp - 0x160], r8d
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x14294e017: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e030: mov dword ptr [rbp - 0x1d8], edx
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x14294e04c: cmp sil, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e057: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e065: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e07f: mov dword ptr [rbp - 0x1d4], eax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x14294e0fb: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5067;

    // 0x14294e105: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x14294e112: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4949;

    // 0x14294e13b: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0xf7;
    *(uint8_t*)0x7fff001fed4e = 0x54;
    *(uint8_t*)0x7fff001fed4d = 0x4d;
    *(uint8_t*)0x7fff001fed4c = 0xf5;
    *(uint8_t*)0x7fff001fed4b = 0xb6;
    *(uint8_t*)0x7fff001fed4a = 0x30;
    *(uint8_t*)0x7fff001fed49 = 0xa1;
    *(uint64_t*)0x7fff001fed48 = v5054;

    // 0x14294e14f: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v5173;

    // 0x14294e15a: mov byte ptr [rbp - 4], dil
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14294e19d: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v5264;

    // 0x14294e1a7: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14294e1c9: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4380;

    // 0x14294e1d3: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x14294e1e9: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x14294e1fc: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e202: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e238: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x14294e24f: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e269: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5563;

    // 0x14294e26d: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e27b: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e2ab: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v5673;

    // 0x14294e2c3: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v5704;

    // 0x14294e2e6: mov qword ptr [rbp - 0x300], rsi
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v5765;

    // 0x14294e2f7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5787;

    // 0x14294e30c: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v5818;

    // 0x14294e31c: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x14294e322: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e333: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e349: mov dword ptr [rbp - 0x1bc], edx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x14294e369: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5957;

    // 0x14294e378: mov qword ptr [rbp - 0x148], r9
    *(uint64_t*)0x7fff001fece8 = v5984;

    // 0x14294e386: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e39b: cmp r10b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e3a5: test r10b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e3c3: mov dword ptr [rbp - 0x1b8], edx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x14294e41a: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e429: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e464: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e479: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e482: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e49f: mov dword ptr [rbp - 0x1d0], eax
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x14294e4e3: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e4ed: mov dword ptr [rbp - 0x190], r9d
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x14294e4f4: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e509: mov dword ptr [rbp - 0x18c], r10d
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x14294e531: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e543: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e54b: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e566: mov dword ptr [rbp - 0x188], eax
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x14294e59c: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v6262;

    // 0x14294e5ac: mov qword ptr [rbp - 0x290], rsi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v6908;

    // 0x14294e5b3: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e5ba: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e5ce: mov qword ptr [rbp - 0x288], r9
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v6971;

    // 0x14294e5fa: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e60c: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e614: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e62f: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v7137;

    // 0x14294e687: mov qword ptr [rbp - 0x348], rdi
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v7242;

    // 0x14294e68e: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e694: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e6ae: mov qword ptr [rbp - 0x338], r9
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v7307;

    // 0x14294e6ce: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e6de: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e6e4: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e701: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v7440;

    // 0x14294e759: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v7537;

    // 0x14294e76b: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v7564;

    // 0x14294e77f: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v7594;

    // 0x14294e79a: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v7221;

    // 0x14294e7af: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v7663;

    // 0x14294e7b6: cmp r14b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e7bd: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e7d4: mov qword ptr [rbp - 0x2d8], r9
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v7726;

    // 0x14294e7f9: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v7777;

    // 0x14294e80b: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v7804;

    // 0x14294e819: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e820: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e82c: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e848: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v7913;

    // 0x14294e89f: mov qword ptr [rbp - 0x2c8], r8
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v8035;

    // 0x14294e8a6: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e8ad: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e8c3: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v8098;

    // 0x14294e8f6: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e8fd: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e90b: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e927: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v8264;

    // 0x14294e971: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v8347;

    // 0x14294e9b1: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v8424;

    // 0x14294e9c0: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint32_t*)0x7fff001feda4 = 0x1;

    // 0x14294e9ef: cmp cl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294e9f6: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ea2b: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ea32: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ea40: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ea8e: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v8796;

    // 0x14294eaaa: mov dword ptr [rbp - 0x184], edx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x14294eab0: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294eab7: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ead6: mov dword ptr [rbp - 0x180], edx
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x14294eaf2: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294eb05: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294eb0f: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294eb33: mov dword ptr [rbp - 0x17c], ecx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x14294eb6b: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294eb76: mov dword ptr [rbp - 0x1cc], edx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x14294eb7c: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294eba4: mov dword ptr [rbp - 0x1c8], r9d
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x14294ebbb: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ebc0: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ebce: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ebf7: mov dword ptr [rbp - 0x1c4], ecx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x14294ec2e: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ec39: mov dword ptr [rbp - 0x1b4], ecx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x14294ec3f: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ec63: mov dword ptr [rbp - 0x1b0], esi
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x14294ec7c: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ec82: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ec8d: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ecb3: mov dword ptr [rbp - 0x1a0], eax
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x14294ed01: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v9770;

    // 0x14294ed14: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ed1d: mov qword ptr [rbp - 0x278], rdx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v9820;

    // 0x14294ed24: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ed45: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v9883;

    // 0x14294ed59: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v9917;

    // 0x14294ed77: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ed8c: cmp r12b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ed95: test r12b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294edbe: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v10078;

    // 0x14294edf7: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ee02: mov qword ptr [rbp - 0x318], r9
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v10175;

    // 0x14294ee09: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ee2d: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v10238;

    // 0x14294ee46: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ee53: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ee5e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ee73: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v10376;

    // 0x14294eeef: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294eefa: mov qword ptr [rbp - 0x2b8], r8
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v10544;

    // 0x14294ef01: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ef1e: mov qword ptr [rbp - 0x2a8], rdx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v10605;

    // 0x14294ef3b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ef4b: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ef5a: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294ef7d: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v10766;

    // 0x14294efd1: mov qword ptr [rbp - 0x260], rdi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v10885;

    // 0x14294efd8: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294efde: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294effe: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v10957;

    // 0x14294f01a: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294f028: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294f030: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294f047: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v11112;

    // 0x14294f0cf: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v11268;

    // 0x14294f0dc: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11286;

    // 0x14294f122: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v11370;

    // 0x14294f12e: mov dword ptr [rbp - 0x19c], eax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint32_t*)0x7fff001fec94 = 0x1;

    // 0x14294f163: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v11237;

    // 0x14294f179: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v11479;

    // 0x14294f186: mov dword ptr [rbp - 0x1a8], eax
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x1;
    *(uint32_t*)0x7fff001fec88 = 0x1;

    // 0x14294f1ca: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v11575;

    // 0x14294f1d7: mov dword ptr [rbp - 0x1ac], eax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint32_t*)0x7fff001fec84 = 0x1;

    // 0x14294f21b: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v11671;

    // 0x14294f227: mov dword ptr [rbp - 0x1a4], eax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint32_t*)0x7fff001fec8c = 0x1;

    // 0x14294f241: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v11706;

    // 0x14294f27c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11786;

    // 0x14294f292: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11812;

    // 0x14294f29f: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t361;
    *(uint8_t*)0x7fff001fedbe = t362;
    *(uint8_t*)0x7fff001fedbd = t363;
    *(uint8_t*)0x7fff001fedbc = t364;
    *(uint8_t*)0x7fff001fedbb = t365;
    *(uint8_t*)0x7fff001fedba = t366;
    *(uint8_t*)0x7fff001fedb9 = t367;
    *(uint64_t*)0x7fff001fedb8 = v11841;

    // 0x14294f2bd: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v11877;

    // 0x14294f2f3: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v11941;

    // 0x14294f324: cmp r9, rcx
    *(bytes<0>*)<sym> = t368;

    // 0x14294f32d: cmp rsi, rcx
    *(bytes<0>*)<sym> = t369;

    // 0x14294f330: lea r8d, [rax + rdx]
    *(bytes<0>*)<sym> = t370;

    // 0x14294f334: adc eax, edx
    *(bytes<0>*)<sym> = t371;

    // 0x14294f35a: dec eax
    *(bytes<0>*)<sym> = t372;

    // 0x14294f35c: shr eax, 0x15
    *(bytes<0>*)<sym> = t373;

    // 0x14294f35f: and eax, 1
    *(bytes<0>*)<sym> = t374;

    // 0x14294f366: mov ebx, r10d
    *(bytes<0>*)<sym> = t375;

    // 0x14294f46a: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v12396;

    // 0x14294f47f: movzx eax, r10b
    *(bytes<0>*)<sym> = t376;
    *(bytes<0>*)<sym> = t377;

    // 0x14294f483: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t378;
    *(uint8_t*)0x7fff001fedfe = t379;
    *(uint8_t*)0x7fff001fedfd = t380;
    *(uint8_t*)0x7fff001fedfc = t381;
    *(uint8_t*)0x7fff001fedfb = t382;
    *(uint8_t*)0x7fff001fedfa = t383;
    *(uint8_t*)0x7fff001fedf9 = t384;
    *(uint64_t*)0x7fff001fedf8 = v12444;

    // 0x14294f4aa: add qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v11877;

    // 0x14294f53c: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x4e;
    *(uint8_t*)0x7fff001fed06 = 0xb8;
    *(uint8_t*)0x7fff001fed05 = 0xc3;
    *(uint8_t*)0x7fff001fed04 = 0x8c;
    *(uint8_t*)0x7fff001fed03 = 0x65;
    *(uint8_t*)0x7fff001fed02 = 0xe5;
    *(uint8_t*)0x7fff001fed01 = 0x9b;
    *(uint64_t*)0x7fff001fed00 = v12634;

    // 0x14294f5b0: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v12770;

    // 0x14294f5b8: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12785;

    // 0x14294f5c2: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x9f;
    *(uint8_t*)0x7fff001fecee = 0xd0;
    *(uint8_t*)0x7fff001feced = 0x3f;
    *(uint8_t*)0x7fff001fecec = 0x1c;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x5b;
    *(uint8_t*)0x7fff001fece9 = 0xa3;
    *(uint64_t*)0x7fff001fece8 = v12800;

    // 0x14294f5e6: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xed;
    *(uint8_t*)0x7fff001fecf6 = 0x8e;
    *(uint8_t*)0x7fff001fecf5 = 0x11;
    *(uint8_t*)0x7fff001fecf4 = 0x9c;
    *(uint8_t*)0x7fff001fecf3 = 0xdd;
    *(uint8_t*)0x7fff001fecf2 = 0x8b;
    *(uint8_t*)0x7fff001fecf1 = 0x11;
    *(uint64_t*)0x7fff001fecf0 = v12837;

    // 0x14294f5f1: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14294f633: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x3b;
    *(uint8_t*)0x7fff001fecfe = 0xb4;
    *(uint8_t*)0x7fff001fecfd = 0x96;
    *(uint8_t*)0x7fff001fecfc = 0x2;
    *(uint8_t*)0x7fff001fecfb = 0xc8;
    *(uint8_t*)0x7fff001fecfa = 0xe5;
    *(uint8_t*)0x7fff001fecf9 = 0x9f;
    *(uint64_t*)0x7fff001fecf8 = v12928;

    // 0x14294f641: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v12946;

    // 0x14294f689: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x6;
    *(uint8_t*)0x7fff001fed6e = 0x5;
    *(uint8_t*)0x7fff001fed6d = 0xc7;
    *(uint8_t*)0x7fff001fed6c = 0x46;
    *(uint8_t*)0x7fff001fed6b = 0x3c;
    *(uint8_t*)0x7fff001fed6a = 0x82;
    *(uint8_t*)0x7fff001fed69 = 0x91;
    *(uint64_t*)0x7fff001fed68 = v13037;

    // 0x14294f696: mov dword ptr [rbp - 0x198], ecx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x14294f745: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x6d;
    *(uint8_t*)0x7fff001fed7e = 0xf6;
    *(uint8_t*)0x7fff001fed7d = 0xc4;
    *(uint8_t*)0x7fff001fed7c = 0xd;
    *(uint8_t*)0x7fff001fed7b = 0x18;
    *(uint8_t*)0x7fff001fed7a = 0x1c;
    *(uint8_t*)0x7fff001fed79 = 0x79;
    *(uint64_t*)0x7fff001fed78 = v13273;

    // 0x14294f752: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13294;

    // 0x14294f7e7: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x2b;
    *(uint8_t*)0x7fff001feb46 = 0x83;
    *(uint8_t*)0x7fff001feb45 = 0xb2;
    *(uint8_t*)0x7fff001feb44 = 0x44;
    *(uint8_t*)0x7fff001feb43 = 0xea;
    *(uint8_t*)0x7fff001feb42 = 0x99;
    *(uint8_t*)0x7fff001feb41 = 0xaf;
    *(uint64_t*)0x7fff001feb40 = v13461;

    // 0x14294f82a: mov qword ptr [rbp - 0x2f8], rdi
    *(uint8_t*)0x7fff001feb3f = 0x82;
    *(uint8_t*)0x7fff001feb3e = 0x99;
    *(uint8_t*)0x7fff001feb3d = 0x87;
    *(uint8_t*)0x7fff001feb3c = 0x5d;
    *(uint8_t*)0x7fff001feb3b = 0x20;
    *(uint8_t*)0x7fff001feb3a = 0x77;
    *(uint8_t*)0x7fff001feb39 = 0x9e;
    *(uint64_t*)0x7fff001feb38 = v13541;

    // 0x14294f847: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13576;

    // 0x14294f8a3: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x18;
    *(uint8_t*)0x7fff001feb4e = 0x5c;
    *(uint8_t*)0x7fff001feb4d = 0x29;
    *(uint8_t*)0x7fff001feb4c = 0xca;
    *(uint8_t*)0x7fff001feb4b = 0xa0;
    *(uint8_t*)0x7fff001feb4a = 0x75;
    *(uint8_t*)0x7fff001feb49 = 0xe;
    *(uint64_t*)0x7fff001feb48 = v13690;

    // 0x14294f8bb: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13714;

    // 0x14294f8eb: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x38;
    *(uint8_t*)0x7fff001fed16 = 0x75;
    *(uint8_t*)0x7fff001fed15 = 0x54;
    *(uint8_t*)0x7fff001fed14 = 0x60;
    *(uint8_t*)0x7fff001fed13 = 0x21;
    *(uint8_t*)0x7fff001fed12 = 0x42;
    *(uint8_t*)0x7fff001fed11 = 0xd0;
    *(uint64_t*)0x7fff001fed10 = v13783;

    // 0x14294f8f8: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v13608;

    // 0x14294f93b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13885;

    // 0x14294f9c8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14043;

    // 0x14294f9e0: cmp r11, rcx
    *(bytes<0>*)<sym> = t385;

    // 0x14294f9e7: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t386;
    *(uint8_t*)0x7fff001fee2f = t386;

    // 0x14294fa27: cmp r14, rcx
    *(bytes<0>*)<sym> = t387;

    // 0x14294fa2e: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v14166;

    // 0x14294fa5e: mov ebx, r15d
    *(bytes<0>*)<sym> = t388;

    // 0x14294fa76: cmp r14, rcx
    *(bytes<0>*)<sym> = t389;

    // 0x14294fa7c: mov r13d, eax
    *(bytes<0>*)<sym> = t390;

    // 0x14294fa7f: mov dword ptr [rbp - 0x194], eax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = t391;
    *(uint32_t*)0x7fff001fec9c = t390;

    // 0x14294fab1: mov qword ptr [rbp - 0x328], r14
    *(uint8_t*)0x7fff001feb0f = t392;
    *(uint8_t*)0x7fff001feb0e = t393;
    *(uint8_t*)0x7fff001feb0d = t394;
    *(uint8_t*)0x7fff001feb0c = t395;
    *(uint8_t*)0x7fff001feb0b = t396;
    *(uint8_t*)0x7fff001feb0a = t397;
    *(uint8_t*)0x7fff001feb09 = t398;
    *(uint64_t*)0x7fff001feb08 = v14332;

    // 0x14294fade: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14404;

    // 0x14294fae9: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x28;
    *(uint8_t*)0x7fff001feb06 = 0x56;
    *(uint8_t*)0x7fff001feb05 = 0xf2;
    *(uint8_t*)0x7fff001feb04 = 0xe6;
    *(uint8_t*)0x7fff001feb03 = 0x69;
    *(uint8_t*)0x7fff001feb02 = 0x48;
    *(uint8_t*)0x7fff001feb01 = 0x32;
    *(uint64_t*)0x7fff001feb00 = v14426;

    // 0x14294fb52: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v14512;

    // 0x14294fb77: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v14559;

    // 0x14294fbad: mov esi, eax
    *(bytes<0>*)<sym> = t399;

    // 0x14294fbaf: and esi, 0x3551d0
    *(bytes<0>*)<sym> = t400;

    // 0x14294fbb5: add esi, esi
    *(bytes<0>*)<sym> = t401;

    // 0x14294fbbd: lea r10d, [rax + r9]
    *(bytes<0>*)<sym> = t402;

    // 0x14294fbc6: and r10d, ebx
    *(bytes<0>*)<sym> = t403;

    // 0x14294fbc9: neg esi
    *(bytes<0>*)<sym> = t404;

    // 0x14294fbcb: add esi, eax
    *(bytes<0>*)<sym> = t405;

    // 0x14294fbcd: add esi, 0x7551d0
    *(bytes<0>*)<sym> = t406;

    // 0x14294fbd3: and esi, ebx
    *(bytes<0>*)<sym> = t407;

    // 0x14294fbe3: and r8d, 0x5ea871
    *(bytes<0>*)<sym> = t408;

    // 0x14294fbed: cmp r10d, r9d
    *(bytes<0>*)<sym> = t409;

    // 0x14294fbf7: cmp esi, r10d
    *(bytes<0>*)<sym> = t410;

    // 0x14294fbfe: add r11d, r14d
    *(bytes<0>*)<sym> = t411;

    // 0x14294fc06: lea r15d, [r11 + rcx]
    *(bytes<0>*)<sym> = t412;

    // 0x14294fc0d: and r10d, ebx
    *(bytes<0>*)<sym> = t413;

    // 0x14294fc10: sub r15d, r8d
    *(bytes<0>*)<sym> = t414;

    // 0x14294fc13: sub r15d, r9d
    *(bytes<0>*)<sym> = t415;

    // 0x14294fc16: and ebx, r15d
    *(bytes<0>*)<sym> = t416;

    // 0x14294fc23: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t417;
    *(uint8_t*)0x7fff001fed26 = t418;
    *(uint8_t*)0x7fff001fed25 = t419;
    *(uint8_t*)0x7fff001fed24 = t420;
    *(uint8_t*)0x7fff001fed23 = t421;
    *(uint8_t*)0x7fff001fed22 = t422;
    *(uint8_t*)0x7fff001fed21 = t423;
    *(uint64_t*)0x7fff001fed20 = v14603;

    // 0x14294fc35: and r12d, 0xe168
    *(bytes<0>*)<sym> = t424;

    // 0x14294fc3e: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t425;

    // 0x14294fc48: and eax, r14d
    *(bytes<0>*)<sym> = t426;

    // 0x14294fc4e: cmp r10d, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x14294fc55: or r11d, eax
    *(bytes<0>*)<sym> = t428;

    // 0x14294fc58: add r8d, r9d
    *(bytes<0>*)<sym> = t429;

    // 0x14294fc5b: neg r8d
    *(bytes<0>*)<sym> = t430;

    // 0x14294fc60: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t431;

    // 0x14294fc6a: and eax, r9d
    *(bytes<0>*)<sym> = t432;

    // 0x14294fc6f: cmp ebx, r10d
    *(bytes<0>*)<sym> = t433;

    // 0x14294fc75: or ecx, eax
    *(bytes<0>*)<sym> = t434;

    // 0x14294fc77: or ecx, r12d
    *(bytes<0>*)<sym> = t435;

    // 0x14294fc7a: add r11d, r15d
    *(bytes<0>*)<sym> = t436;

    // 0x14294fc7d: sub r11d, ecx
    *(bytes<0>*)<sym> = t437;

    // 0x14294fc8d: add r11d, 0x270b4
    *(bytes<0>*)<sym> = t438;

    // 0x14294fc9e: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t439;
    *(uint8_t*)0x7fff001fed2e = t440;
    *(uint8_t*)0x7fff001fed2d = t441;
    *(uint8_t*)0x7fff001fed2c = t442;
    *(uint8_t*)0x7fff001fed2b = t443;
    *(uint8_t*)0x7fff001fed2a = t444;
    *(uint8_t*)0x7fff001fed29 = t445;
    *(uint64_t*)0x7fff001fed28 = v15005;

    // 0x14294fd22: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t446;
    *(uint8_t*)0x7fff001fed1e = t447;
    *(uint8_t*)0x7fff001fed1d = t448;
    *(uint8_t*)0x7fff001fed1c = t449;
    *(uint8_t*)0x7fff001fed1b = t450;
    *(uint8_t*)0x7fff001fed1a = t451;
    *(uint8_t*)0x7fff001fed19 = t452;
    *(uint64_t*)0x7fff001fed18 = v15167;

    // 0x1429509b4: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0xff;
    *(uint8_t*)0x7fff001fece6 = 0xff;
    *(uint8_t*)0x7fff001fece5 = 0xff;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0xff;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xff;
    *(uint64_t*)0x7fff001fece0 = v19015;

    // 0x1429509c1: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v19044;

    // 0x142950bf6: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = 0xff;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xff;
    *(uint8_t*)0x7fff001feda8 = 0xff;
    *(uint32_t*)0x7fff001feda8 = 0xffffffff;

    // 0x142950c07: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x142950e33: mov dword ptr [rbp - 0x94], esi
    *(uint8_t*)0x7fff001fed9f = 0xff;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0xff;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint32_t*)0x7fff001fed9c = 0xffffffff;

    // 0x142950f55: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0xff;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xff;
    *(uint8_t*)0x7fff001feda0 = 0xff;
    *(uint32_t*)0x7fff001feda0 = 0xffffffff;

    // 0x142951081: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint64_t*)0x7fff001fecd8 = v21130;

    // 0x1429511ae: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0xff;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xff;
    *(uint64_t*)0x7fff001fecd0 = v21490;

    // 0x1429512d7: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0xff;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xff;
    *(uint64_t*)0x7fff001fecc0 = v21850;

    // 0x142951301: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint64_t*)0x7fff001fecc8 = v21913;

    // 0x142951311: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x1;

    // 0x142951322: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x1;

    // 0x142951351: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295135e: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429513d0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v22180;

    // 0x142951400: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v22169;

    // 0x142951479: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v22340;

    // 0x1429514c4: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v22474;

    // 0x14295151f: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v22607;

    // 0x142951543: mov eax, dword ptr [rbp - 0x194]
    *(bytes<0>*)<sym> = t390;

    // 0x142951568: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22736;

    // 0x1429515c4: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xcc;
    *(uint8_t*)0x7fff001fed66 = 0x86;
    *(uint8_t*)0x7fff001fed65 = 0xc1;
    *(uint8_t*)0x7fff001fed64 = 0xcb;
    *(uint8_t*)0x7fff001fed63 = 0x21;
    *(uint8_t*)0x7fff001fed62 = 0x7c;
    *(uint8_t*)0x7fff001fed61 = 0xe;
    *(uint64_t*)0x7fff001fed60 = v22865;

    // 0x1429515ce: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x9c;
    *(uint8_t*)0x7fff001fed56 = 0x67;
    *(uint8_t*)0x7fff001fed55 = 0x96;
    *(uint8_t*)0x7fff001fed54 = 0xed;
    *(uint8_t*)0x7fff001fed53 = 0x57;
    *(uint8_t*)0x7fff001fed52 = 0xfd;
    *(uint8_t*)0x7fff001fed51 = 0x41;
    *(uint64_t*)0x7fff001fed50 = v22884;

    // 0x142951619: movzx esi, sil
    *(bytes<0>*)<sym> = t453;
    *(bytes<0>*)<sym> = t454;

    // 0x142951620: and ecx, esi
    *(bytes<0>*)<sym> = t455;

    // 0x142951648: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t456;
    *(uint8_t*)0x7fff001fedfe = t457;
    *(uint8_t*)0x7fff001fedfd = t458;
    *(uint8_t*)0x7fff001fedfc = t459;
    *(uint8_t*)0x7fff001fedfb = t460;
    *(uint8_t*)0x7fff001fedfa = t461;
    *(uint8_t*)0x7fff001fedf9 = t462;
    *(uint64_t*)0x7fff001fedf8 = v22997;

    // 0x1429516db: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t463;
    *(uint8_t*)0x7fff001fee16 = t464;
    *(uint8_t*)0x7fff001fee15 = t465;
    *(uint8_t*)0x7fff001fee14 = t466;
    *(uint8_t*)0x7fff001fee13 = t467;
    *(uint8_t*)0x7fff001fee12 = t468;
    *(uint8_t*)0x7fff001fee11 = t469;
    *(uint64_t*)0x7fff001fee10 = v23162;

    // 0x142951738: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v23267;

    // 0x142951789: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t470;
    *(uint8_t*)0x7fff001fed5e = t471;
    *(uint8_t*)0x7fff001fed5d = t472;
    *(uint8_t*)0x7fff001fed5c = t473;
    *(uint8_t*)0x7fff001fed5b = t474;
    *(uint8_t*)0x7fff001fed5a = t475;
    *(uint8_t*)0x7fff001fed59 = t476;
    *(uint64_t*)0x7fff001fed58 = v23336;

    // 0x1429517da: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v23414;

    // 0x1429517e5: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v23436;

    // 0x14295180c: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t477;
    *(uint8_t*)0x7fff001fed46 = t478;
    *(uint8_t*)0x7fff001fed45 = t479;
    *(uint8_t*)0x7fff001fed44 = t480;
    *(uint8_t*)0x7fff001fed43 = t481;
    *(uint8_t*)0x7fff001fed42 = t482;
    *(uint8_t*)0x7fff001fed41 = t483;
    *(uint64_t*)0x7fff001fed40 = v23471;

    // 0x142951836: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t484;
    *(uint8_t*)0x7fff001fee0e = t485;
    *(uint8_t*)0x7fff001fee0d = t486;
    *(uint8_t*)0x7fff001fee0c = t487;
    *(uint8_t*)0x7fff001fee0b = t488;
    *(uint8_t*)0x7fff001fee0a = t489;
    *(uint8_t*)0x7fff001fee09 = t490;
    *(uint64_t*)0x7fff001fee08 = v23502;
```
