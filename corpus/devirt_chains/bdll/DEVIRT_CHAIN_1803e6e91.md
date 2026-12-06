# Devirtualized pseudocode — chain bdll_1803e6e91

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e6e91` |
| seed | `0x1379f086ffdc9a5d` |
| insns_emulated | `4000` |
| expected_insns | `16404` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180c3fbfc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3466 |
| raw mem_writes | 3290 |
| stmts after lifting | 6756 |
| constant-only writes before fold | 5053 |
| constant-only writes after fold  | 5053 |
| byte-stores coalesced | 362 |
| stmts killed by DCE | 3747 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x1
   rsp = 0x7fff001feac0
   rip = 0x180c3fbff
```

## CSE common sub-expressions

```
    t1 = (v2876 + v2859)
    t2 = (v2891 - v2883)
    t3 = (v2901 + v2893)
    t4 = (v2997 + v2883)
    t5 = concat(0x0, v2471)
    t6 = (v3287 - v2844)
    t7 = (v3562 - v2844)
    t8 = -(v6413)
    t9 = (v6441 + v6413)
   t10 = (v6519 - v6511)
   t11 = (v6521 + v6504)
   t12 = (v6551 + v6543)
   t13 = (v7210 ^ v7208)
   t14 = (v7212 * v7208)
   t15 = (v7223 >> 0x3c)
   t16 = (v7249 >> 0x14)
   t17 = zext<?>(v7260)
   t18 = (v7253 >> (zext<64>(extract<7:0>(v7225)) & 0x3f))
   t19 = (v7272 ^ v7270)
   t20 = (v7274 * v7270)
   t21 = (v7285 >> 0x3c)
   t22 = (v7294 >> 0x14)
   t23 = zext<?>(v7305)
   t24 = (v7298 >> (zext<64>(extract<7:0>(v7287)) & 0x3f))
   t25 = (v7263 ^ v7219)
   t26 = (v7315 * v7208)
   t27 = (v7308 ^ v7281)
   t28 = (v7326 * v7270)
   t29 = (v7350 ^ v7337)
   t30 = (v7352 * v7337)
   t31 = (v7363 >> 0x3c)
   t32 = (v7372 >> 0x14)
   t33 = zext<?>(v7387)
   t34 = (v7380 >> (zext<64>(extract<7:0>(v7365)) & 0x3f))
   t35 = (v7390 ^ v7359)
   t36 = (v7397 * v7337)
   t37 = (v7410 ^ v7408)
   t38 = (v7412 * v7408)
   t39 = (v7423 >> 0x3c)
   t40 = (v7432 >> 0x14)
   t41 = zext<?>(v7443)
   t42 = (v7436 >> (zext<64>(extract<7:0>(v7425)) & 0x3f))
   t43 = (v7446 ^ v7419)
   t44 = (v7333 ^ v7322)
   t45 = (v7404 ^ v7322)
   t46 = (v7453 * v7408)
   t47 = (v7485 ^ v7322)
   t48 = (v7496 ^ v7489)
   t49 = concat(0x0, ((v7510 == 1) ? 0x1 : 0x0))
   t50 = (v7521 ^ v7478)
   t51 = (v7545 ^ v7471)
   t52 = concat(0x0, ((v7559 == 1) ? 0x1 : 0x0))
   t53 = (v7554 | v7505)
   t54 = (v7964 | v7523)
   t55 = concat(0x0, ((v8033 == 0) ? 0x1 : 0x0))
   t56 = concat(0x0, (((v8033 == 0) ? 0x1 : 0x0) | 0x1))
   t57 = concat(0x2094a8, (0x3d & (((v8033 == 0) ? 0x1 : 0x0) | 0x1)))
   t58 = zext<?>(v8052)
   t59 = (v8062 * v8055)
   t60 = (v8068 + v8064)
   t61 = (v8080 * v8055)
   t62 = (v8086 + v8082)
   t63 = zext<?>(v8108)
   t64 = (v8118 * v8111)
   t65 = (v8124 + v8120)
   t66 = (v8078 * v2109)
   t67 = (v8284 + v2048)
   t68 = (v8096 * v2054)
   t69 = (v8134 * 0x600000000400)
   t70 = (v8412 & v8410)
   t71 = (0x10c8 + v8408)
   t72 = (v8432 & v8410)
   t73 = (v8441 >> 0x24)
   t74 = zext<?>(v8469)
   t75 = (v8470 << 0x24)
   t76 = (v8434 - v8205)
   t77 = (v8485 + v8478)
   t78 = (v8205 - v8408)
   t79 = (v8569 + v8548)
   t80 = (v8585 - v8408)
   t81 = (v8509 + v8408)
   t82 = (v8879 - v8872)
   t83 = (v8889 + v8881)
   t84 = (v8899 + v8546)
   t85 = (v8901 + v8872)
   t86 = (v12296 + 0x10cc)
   t87 = (v12298 & v12306)
   t88 = zext<?>(v12325)
   t89 = (v12326 << 0x24)
   t90 = (v12308 - v12160)
   t91 = (v12341 + v12334)
   t92 = (v12927 - v8408)
   t93 = (v12919 + v8548)
   t94 = (v13518 + v12929)
   t95 = (v13501 - v13522)
   t96 = (v13565 + v12929)
   t97 = (v13605 - v13522)
   t98 = (v13621 + v13623)
   t99 = (v13625 + v13522)
  t100 = (v13775 - v13518)
  t101 = (v13785 + v7080)
  t102 = (v13789 + 0xfffffffffffffc90)
  t103 = (v13803 - v13791)
  t104 = (v13851 - v13518)
  t105 = (v13853 + v13863)
  t106 = (v13878 - v13799)
  t107 = (v13894 + v13886)
  t108 = (v13968 + v13966)
  t109 = (v13970 & v13563)
  t110 = zext<?>(v13995)
  t111 = (v13996 << 0x24)
  t112 = (v13978 - v13801)
  t113 = (v14011 + v14004)
  t114 = (v19846 ^ v19842)
  t115 = (v19848 * v19842)
  t116 = (v19859 >> 0x3c)
  t117 = (v19887 >> 0x1e)
  t118 = zext<?>(v19898)
  t119 = (v19891 >> (zext<64>(extract<7:0>(v19861)) & 0x3f))
  t120 = (v19901 ^ v19855)
  t121 = (v19908 * v19842)
  t122 = (v19921 ^ v19919)
  t123 = (v19923 * v19919)
  t124 = (v19934 >> 0x3c)
  t125 = (v19943 >> 0x1e)
  t126 = zext<?>(v19954)
  t127 = (v19947 >> (zext<64>(extract<7:0>(v19936)) & 0x3f))
  t128 = (v19957 ^ v19930)
  t129 = (v19964 * v19919)
  t130 = (v19915 ^ v19971)
  t131 = concat(0x0, ((v20082 == 1) ? 0x1 : 0x0))
  t132 = (v20101 ^ v20099)
  t133 = (v20103 * v20099)
  t134 = (v20114 >> 0x3c)
  t135 = (v20123 >> 0x1e)
  t136 = zext<?>(v20134)
  t137 = (v20127 >> (zext<64>(extract<7:0>(v20116)) & 0x3f))
  t138 = (v20137 ^ v20110)
  t139 = (v20144 * v20099)
  t140 = (v20151 ^ v19971)
  t141 = concat(0x68925ba35569c9, ((v20170 == 1) ? 0x1 : 0x0))
  t142 = (v20180 ^ v20178)
  t143 = (v20182 * v20178)
  t144 = (v20193 >> 0x3c)
  t145 = (v20202 >> 0x1e)
  t146 = zext<?>(v20213)
  t147 = (v20206 >> (zext<64>(extract<7:0>(v20195)) & 0x3f))
  t148 = (v20216 ^ v20189)
  t149 = (v20223 * v20178)
  t150 = zext<?>(v20234)
  t151 = concat(extract<63:8>(v20235), (((v20082 == 1) ? 0x1 : 0x0) & ((v20170 == 1) ? 0x1 : 0x0)))
  t152 = concat(extract<63:8>(v20235), 0x0)
  t153 = (v20230 ^ v19971)
  t154 = concat(0x0, ((v20273 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v20277)
  t156 = (v20289 ^ v20287)
  t157 = (v20291 * v20287)
  t158 = (v20302 >> 0x3c)
  t159 = (v20311 >> 0x1e)
  t160 = zext<?>(v20322)
  t161 = (v20315 >> (zext<64>(extract<7:0>(v20304)) & 0x3f))
  t162 = (v20325 ^ v20298)
  t163 = (v20341 ^ v20339)
  t164 = (v20343 * v20339)
  t165 = (v20354 >> 0x3c)
  t166 = concat(extract<63:8>(v20350), 0x14)
  t167 = (v20363 >> 0x14)
  t168 = zext<?>(v20376)
  t169 = (v20369 >> (zext<64>(extract<7:0>(v20356)) & 0x3f))
  t170 = (v20332 * v20287)
  t171 = (v20386 ^ v19971)
  t172 = (v20379 ^ v20365)
  t173 = (v20408 * v20339)
  t174 = (v20415 ^ v7322)
  t175 = (v20465 + v20390)
  t176 = (v20467 + v20457)
  t177 = (v20498 + v20419)
  t178 = (v20543 + v20535)
  t179 = zext<?>(v20553)
  t180 = concat(extract<63:8>(v20554), (((v7559 == 1) ? 0x1 : 0x0) & ((v7528 == 1) ? 0x1 : 0x0)))
  t181 = concat(extract<63:8>(v20554), 0x0)
  t182 = (v20908 + v8288)
  t183 = (v20930 + v20918)
  t184 = (v20966 * v20968)
  t185 = (v20987 * v20981)
  t186 = (v20989 + v20970)
  t187 = (v20968 * v20985)
  t188 = (v20981 * v20964)
  t189 = (v21016 + v21012)
  t190 = (v22024 + v22034)
  t191 = (v22030 + v22034)
  t192 = zext<?>(v22198)
  t193 = concat(extract<63:8>(v22199), (((v7510 == 1) ? 0x1 : 0x0) & ((v7528 == 1) ? 0x1 : 0x0)))
  t194 = concat(extract<63:8>(v22199), 0x0)
  t195 = zext<?>(v22217)
  t196 = zext<?>(v22269)
  t197 = zext<?>(v22313)
  t198 = concat(extract<63:8>(v22314), (((v20273 == 1) ? 0x1 : 0x0) & ((v20170 == 1) ? 0x1 : 0x0)))
  t199 = concat(extract<63:8>(v22314), 0x0)
  t200 = -(v22486)
  t201 = (v22814 + v22512)
  t202 = (v22820 + v22512)
  t203 = (v22889 + v22887)
  t204 = (v22899 + v22891)
  t205 = (v22901 + v22943)
  t206 = (v22943 + v20419)
  t207 = (v23031 + v23023)
  t208 = extract<63:56>(v2059)
  t209 = extract<55:48>(v2059)
  t210 = extract<47:40>(v2059)
  t211 = extract<39:32>(v2059)
  t212 = extract<31:24>(v2059)
  t213 = extract<23:16>(v2059)
  t214 = extract<15:8>(v2059)
  t215 = extract<63:56>(v2050)
  t216 = extract<55:48>(v2050)
  t217 = extract<47:40>(v2050)
  t218 = extract<39:32>(v2050)
  t219 = extract<31:24>(v2050)
  t220 = extract<23:16>(v2050)
  t221 = extract<15:8>(v2050)
  t222 = extract<63:56>(v2056)
  t223 = extract<55:48>(v2056)
  t224 = extract<47:40>(v2056)
  t225 = extract<39:32>(v2056)
  t226 = extract<31:24>(v2056)
  t227 = extract<23:16>(v2056)
  t228 = extract<15:8>(v2056)
  t229 = extract<63:56>(v2048)
  t230 = extract<55:48>(v2048)
  t231 = extract<47:40>(v2048)
  t232 = extract<39:32>(v2048)
  t233 = extract<31:24>(v2048)
  t234 = extract<23:16>(v2048)
  t235 = extract<15:8>(v2048)
  t236 = extract<63:56>(v2049)
  t237 = extract<55:48>(v2049)
  t238 = extract<47:40>(v2049)
  t239 = extract<39:32>(v2049)
  t240 = extract<31:24>(v2049)
  t241 = extract<23:16>(v2049)
  t242 = extract<15:8>(v2049)
  t243 = extract<63:56>(v2055)
  t244 = extract<55:48>(v2055)
  t245 = extract<47:40>(v2055)
  t246 = extract<39:32>(v2055)
  t247 = extract<31:24>(v2055)
  t248 = extract<23:16>(v2055)
  t249 = extract<15:8>(v2055)
  t250 = extract<63:56>(v2054)
  t251 = extract<55:48>(v2054)
  t252 = extract<47:40>(v2054)
  t253 = extract<39:32>(v2054)
  t254 = extract<31:24>(v2054)
  t255 = extract<23:16>(v2054)
  t256 = extract<15:8>(v2054)
  t257 = extract<63:56>(v2051)
  t258 = extract<55:48>(v2051)
  t259 = extract<47:40>(v2051)
  t260 = extract<39:32>(v2051)
  t261 = extract<31:24>(v2051)
  t262 = extract<23:16>(v2051)
  t263 = extract<15:8>(v2051)
  t264 = extract<63:56>(v2247)
  t265 = extract<55:48>(v2247)
  t266 = extract<47:40>(v2247)
  t267 = extract<39:32>(v2247)
  t268 = extract<31:24>(v2247)
  t269 = extract<23:16>(v2247)
  t270 = extract<15:8>(v2247)
  t271 = extract<63:56>(v2058)
  t272 = extract<55:48>(v2058)
  t273 = extract<47:40>(v2058)
  t274 = extract<39:32>(v2058)
  t275 = extract<31:24>(v2058)
  t276 = extract<23:16>(v2058)
  t277 = extract<15:8>(v2058)
  t278 = extract<63:56>(v2053)
  t279 = extract<55:48>(v2053)
  t280 = extract<47:40>(v2053)
  t281 = extract<39:32>(v2053)
  t282 = extract<31:24>(v2053)
  t283 = extract<23:16>(v2053)
  t284 = extract<15:8>(v2053)
  t285 = extract<63:56>(v2057)
  t286 = extract<55:48>(v2057)
  t287 = extract<47:40>(v2057)
  t288 = extract<39:32>(v2057)
  t289 = extract<31:24>(v2057)
  t290 = extract<23:16>(v2057)
  t291 = extract<15:8>(v2057)
  t292 = extract<63:56>(v2859)
  t293 = extract<55:48>(v2859)
  t294 = extract<47:40>(v2859)
  t295 = extract<39:32>(v2859)
  t296 = extract<31:24>(v2859)
  t297 = extract<23:16>(v2859)
  t298 = extract<15:8>(v2859)
  t299 = extract<63:56>(v2844)
  t300 = extract<55:48>(v2844)
  t301 = extract<47:40>(v2844)
  t302 = extract<39:32>(v2844)
  t303 = extract<31:24>(v2844)
  t304 = extract<23:16>(v2844)
  t305 = extract<15:8>(v2844)
  t306 = extract<63:56>(v3593)
  t307 = extract<55:48>(v3593)
  t308 = extract<47:40>(v3593)
  t309 = extract<39:32>(v3593)
  t310 = extract<31:24>(v3593)
  t311 = extract<23:16>(v3593)
  t312 = extract<15:8>(v3593)
  t313 = extract<63:56>(v3902)
  t314 = extract<55:48>(v3902)
  t315 = extract<47:40>(v3902)
  t316 = extract<39:32>(v3902)
  t317 = extract<31:24>(v3902)
  t318 = extract<23:16>(v3902)
  t319 = extract<15:8>(v3902)
  t320 = extract<63:56>(v6445)
  t321 = extract<55:48>(v6445)
  t322 = extract<47:40>(v6445)
  t323 = extract<39:32>(v6445)
  t324 = extract<31:24>(v6445)
  t325 = extract<23:16>(v6445)
  t326 = extract<15:8>(v6445)
  t327 = extract<63:56>(v7063)
  t328 = extract<55:48>(v7063)
  t329 = extract<47:40>(v7063)
  t330 = extract<39:32>(v7063)
  t331 = extract<31:24>(v7063)
  t332 = extract<23:16>(v7063)
  t333 = extract<15:8>(v7063)
  t334 = extract<31:0>(v7225)
  t335 = extract<31:0>(v7287)
  t336 = extract<63:56>(v7090)
  t337 = extract<55:48>(v7090)
  t338 = extract<47:40>(v7090)
  t339 = extract<39:32>(v7090)
  t340 = extract<31:24>(v7090)
  t341 = extract<23:16>(v7090)
  t342 = extract<15:8>(v7090)
  t343 = extract<31:0>(v7365)
  t344 = extract<31:0>(v7425)
  t345 = extract<63:56>(v7322)
  t346 = extract<55:48>(v7322)
  t347 = extract<47:40>(v7322)
  t348 = extract<39:32>(v7322)
  t349 = extract<31:24>(v7322)
  t350 = extract<23:16>(v7322)
  t351 = extract<15:8>(v7322)
  t352 = ((v7510 == 1) ? 0x1 : 0x0)
  t353 = extract<31:0>(v7512)
  t354 = extract<63:56>(v7523)
  t355 = extract<55:48>(v7523)
  t356 = extract<47:40>(v7523)
  t357 = extract<39:32>(v7523)
  t358 = extract<31:24>(v7523)
  t359 = extract<23:16>(v7523)
  t360 = extract<15:8>(v7523)
  t361 = ((v7528 == 1) ? 0x1 : 0x0)
  t362 = ((v7559 == 1) ? 0x1 : 0x0)
  t363 = extract<31:0>(v7561)
  t364 = (0x3d & (((v8033 == 0) ? 0x1 : 0x0) | 0x1))
  t365 = zext<?>(v8051)
  t366 = (((v8033 == 0) ? 0x1 : 0x0) | 0x1)
  t367 = zext<?>(v8107)
  t368 = extract<63:56>(v8227)
  t369 = extract<55:48>(v8227)
  t370 = extract<47:40>(v8227)
  t371 = extract<39:32>(v8227)
  t372 = extract<31:24>(v8227)
  t373 = extract<23:16>(v8227)
  t374 = extract<15:8>(v8227)
  t375 = extract<63:56>(v8288)
  t376 = extract<55:48>(v8288)
  t377 = extract<47:40>(v8288)
  t378 = extract<39:32>(v8288)
  t379 = extract<31:24>(v8288)
  t380 = extract<23:16>(v8288)
  t381 = extract<15:8>(v8288)
  t382 = extract<63:56>(v8307)
  t383 = extract<55:48>(v8307)
  t384 = extract<47:40>(v8307)
  t385 = extract<39:32>(v8307)
  t386 = extract<31:24>(v8307)
  t387 = extract<23:16>(v8307)
  t388 = extract<15:8>(v8307)
  t389 = extract<63:56>(v8349)
  t390 = extract<55:48>(v8349)
  t391 = extract<47:40>(v8349)
  t392 = extract<39:32>(v8349)
  t393 = extract<31:24>(v8349)
  t394 = extract<23:16>(v8349)
  t395 = extract<15:8>(v8349)
  t396 = extract<63:56>(v8414)
  t397 = extract<55:48>(v8414)
  t398 = extract<47:40>(v8414)
  t399 = extract<39:32>(v8414)
  t400 = extract<31:24>(v8414)
  t401 = extract<23:16>(v8414)
  t402 = extract<15:8>(v8414)
  t403 = extract<63:56>(v8443)
  t404 = extract<55:48>(v8443)
  t405 = extract<47:40>(v8443)
  t406 = extract<39:32>(v8443)
  t407 = extract<31:24>(v8443)
  t408 = extract<23:16>(v8443)
  t409 = extract<15:8>(v8443)
  t410 = (v8434 - v8414)
  t411 = (extract<31:0>(v8443) + zext<?>(v8463))
  t412 = extract<63:56>(v8548)
  t413 = extract<55:48>(v8548)
  t414 = extract<47:40>(v8548)
  t415 = extract<39:32>(v8548)
  t416 = extract<31:24>(v8548)
  t417 = extract<23:16>(v8548)
  t418 = extract<15:8>(v8548)
  t419 = extract<63:56>(v8408)
  t420 = extract<55:48>(v8408)
  t421 = extract<47:40>(v8408)
  t422 = extract<39:32>(v8408)
  t423 = extract<31:24>(v8408)
  t424 = extract<23:16>(v8408)
  t425 = extract<15:8>(v8408)
  t426 = extract<63:56>(v8688)
  t427 = extract<55:48>(v8688)
  t428 = extract<47:40>(v8688)
  t429 = extract<39:32>(v8688)
  t430 = extract<31:24>(v8688)
  t431 = extract<23:16>(v8688)
  t432 = extract<15:8>(v8688)
  t433 = extract<63:56>(v8701)
  t434 = extract<55:48>(v8701)
  t435 = extract<47:40>(v8701)
  t436 = extract<39:32>(v8701)
  t437 = extract<31:24>(v8701)
  t438 = extract<23:16>(v8701)
  t439 = extract<15:8>(v8701)
  t440 = extract<63:56>(v8714)
  t441 = extract<55:48>(v8714)
  t442 = extract<47:40>(v8714)
  t443 = extract<39:32>(v8714)
  t444 = extract<31:24>(v8714)
  t445 = extract<23:16>(v8714)
  t446 = extract<15:8>(v8714)
  t447 = extract<63:56>(v8753)
  t448 = extract<55:48>(v8753)
  t449 = extract<47:40>(v8753)
  t450 = extract<39:32>(v8753)
  t451 = extract<31:24>(v8753)
  t452 = extract<23:16>(v8753)
  t453 = extract<15:8>(v8753)
  t454 = extract<63:56>(v8909)
  t455 = extract<55:48>(v8909)
  t456 = extract<47:40>(v8909)
  t457 = extract<39:32>(v8909)
  t458 = extract<31:24>(v8909)
  t459 = extract<23:16>(v8909)
  t460 = extract<15:8>(v8909)
  t461 = (v12308 - v8414)
  t462 = (extract<31:0>(v12323) + zext<?>(v12317))
  t463 = extract<63:56>(v13663)
  t464 = extract<55:48>(v13663)
  t465 = extract<47:40>(v13663)
  t466 = extract<39:32>(v13663)
  t467 = extract<31:24>(v13663)
  t468 = extract<23:16>(v13663)
  t469 = extract<15:8>(v13663)
  t470 = extract<63:56>(v13932)
  t471 = extract<55:48>(v13932)
  t472 = extract<47:40>(v13932)
  t473 = extract<39:32>(v13932)
  t474 = extract<31:24>(v13932)
  t475 = extract<23:16>(v13932)
  t476 = extract<15:8>(v13932)
  t477 = (v13978 - v13966)
  t478 = (extract<31:0>(v13993) + zext<?>(v13987))
  t479 = extract<63:56>(v14019)
  t480 = extract<55:48>(v14019)
  t481 = extract<47:40>(v14019)
  t482 = extract<39:32>(v14019)
  t483 = extract<31:24>(v14019)
  t484 = extract<23:16>(v14019)
  t485 = extract<15:8>(v14019)
  t486 = extract<31:0>(v19861)
  t487 = extract<31:0>(v19936)
  t488 = (v20060 - v20067)
  t489 = extract<31:0>(v20116)
  t490 = (v20155 - v20162)
  t491 = extract<31:0>(v20195)
  t492 = extract<31:0>(v20086)
  t493 = (v20251 - v20258)
  t494 = extract<31:0>(v20275)
  t495 = ((v20273 == 1) ? 0x1 : 0x0)
  t496 = extract<31:0>(v20304)
  t497 = extract<31:0>(v20356)
  t498 = extract<63:56>(v20390)
  t499 = extract<55:48>(v20390)
  t500 = extract<47:40>(v20390)
  t501 = extract<39:32>(v20390)
  t502 = extract<31:24>(v20390)
  t503 = extract<23:16>(v20390)
  t504 = extract<15:8>(v20390)
  t505 = extract<63:56>(v20419)
  t506 = extract<55:48>(v20419)
  t507 = extract<47:40>(v20419)
  t508 = extract<39:32>(v20419)
  t509 = extract<31:24>(v20419)
  t510 = extract<23:16>(v20419)
  t511 = extract<15:8>(v20419)
  t512 = extract<63:56>(v20893)
  t513 = extract<55:48>(v20893)
  t514 = extract<47:40>(v20893)
  t515 = extract<39:32>(v20893)
  t516 = extract<31:24>(v20893)
  t517 = extract<23:16>(v20893)
  t518 = extract<15:8>(v20893)
  t519 = extract<63:56>(v20938)
  t520 = extract<55:48>(v20938)
  t521 = extract<47:40>(v20938)
  t522 = extract<39:32>(v20938)
  t523 = extract<31:24>(v20938)
  t524 = extract<23:16>(v20938)
  t525 = extract<15:8>(v20938)
  t526 = extract<63:56>(v20993)
  t527 = extract<55:48>(v20993)
  t528 = extract<47:40>(v20993)
  t529 = extract<39:32>(v20993)
  t530 = extract<31:24>(v20993)
  t531 = extract<23:16>(v20993)
  t532 = extract<15:8>(v20993)
  t533 = extract<63:56>(v21020)
  t534 = extract<55:48>(v21020)
  t535 = extract<47:40>(v21020)
  t536 = extract<39:32>(v21020)
  t537 = extract<31:24>(v21020)
  t538 = extract<23:16>(v21020)
  t539 = extract<15:8>(v21020)
  t540 = extract<31:0>(v22210)
  t541 = extract<63:56>(v22666)
  t542 = extract<55:48>(v22666)
  t543 = extract<47:40>(v22666)
  t544 = extract<39:32>(v22666)
  t545 = extract<31:24>(v22666)
  t546 = extract<23:16>(v22666)
  t547 = extract<15:8>(v22666)
  t548 = extract<63:56>(v22679)
  t549 = extract<55:48>(v22679)
  t550 = extract<47:40>(v22679)
  t551 = extract<39:32>(v22679)
  t552 = extract<31:24>(v22679)
  t553 = extract<23:16>(v22679)
  t554 = extract<15:8>(v22679)
  t555 = extract<63:56>(v22692)
  t556 = extract<55:48>(v22692)
  t557 = extract<47:40>(v22692)
  t558 = extract<39:32>(v22692)
  t559 = extract<31:24>(v22692)
  t560 = extract<23:16>(v22692)
  t561 = extract<15:8>(v22692)
  t562 = extract<63:56>(v22078)
  t563 = extract<55:48>(v22078)
  t564 = extract<47:40>(v22078)
  t565 = extract<39:32>(v22078)
  t566 = extract<31:24>(v22078)
  t567 = extract<23:16>(v22078)
  t568 = extract<15:8>(v22078)
  t569 = extract<63:56>(v22716)
  t570 = extract<55:48>(v22716)
  t571 = extract<47:40>(v22716)
  t572 = extract<39:32>(v22716)
  t573 = extract<31:24>(v22716)
  t574 = extract<23:16>(v22716)
  t575 = extract<15:8>(v22716)
  t576 = extract<63:56>(v22740)
  t577 = extract<55:48>(v22740)
  t578 = extract<47:40>(v22740)
  t579 = extract<39:32>(v22740)
  t580 = extract<31:24>(v22740)
  t581 = extract<23:16>(v22740)
  t582 = extract<15:8>(v22740)
  t583 = extract<63:56>(v22868)
  t584 = extract<55:48>(v22868)
  t585 = extract<47:40>(v22868)
  t586 = extract<39:32>(v22868)
  t587 = extract<31:24>(v22868)
  t588 = extract<23:16>(v22868)
  t589 = extract<15:8>(v22868)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800ef8fd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18095cf19: mov rbp, rsp
    rbp = v2809;

    // 0x18095cf23: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18095cf2b: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x18095cf30: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18095cf3c: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18095cf4b: mov r8, qword ptr [r12 + 0x1b0]
    r8 = v2770;

    // 0x18095cf60: add rcx, rax
    rcx = t1;

    // 0x18095cf6a: sub rdx, rcx
    rdx = t2;

    // 0x18095cf77: add rax, rdx
    rax = t3;

    // 0x18095cfc4: imul rax, rsi
    rax = v2903;

    // 0x18095cfc8: add rax, rcx
    rax = t4;

    // 0x18095cfe1: mov cl, byte ptr [r12 + 0xf0]
    rcx = t5;

    // 0x18095d00a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18095d043: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x18095d052: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v2755;

    // 0x18095d076: mov r9, r12
    r9 = v3145;

    // 0x18095d079: xor r9, rdi
    r9 = v3147;

    // 0x18095d080: mov rdx, r9
    rdx = v3158;

    // 0x18095d08a: mov r15, r8
    r15 = v2872;

    // 0x18095d099: mov r8, r9
    r8 = v3158;

    // 0x18095d0b8: mov r10, r12
    r10 = v3145;

    // 0x18095d0bb: xor r10, r9
    r10 = v3232;

    // 0x18095d0c2: mov rdx, r10
    rdx = v3243;

    // 0x18095d0c9: mov rdi, r10
    rdi = v3243;

    // 0x18095d0e2: sub rax, r14
    rax = t6;

    // 0x18095d10b: mov r10, r12
    r10 = v3145;

    // 0x18095d10e: xor r10, r8
    r10 = v3333;

    // 0x18095d115: mov rdx, r10
    rdx = v3344;

    // 0x18095d11c: mov r11, r10
    r11 = v3344;

    // 0x18095d163: mov r9, r12
    r9 = v3145;

    // 0x18095d166: xor r9, r8
    r9 = v3444;

    // 0x18095d16d: mov rdx, r9
    rdx = v3455;

    // 0x18095d174: mov r10, r9
    r10 = v3455;

    // 0x18095d1be: sub rcx, r14
    rcx = t7;

    // 0x18095d1c1: mov r13, r14
    r13 = v2844;

    // 0x18095d1cb: sub rcx, rax
    rcx = v3564;

    // 0x18095d1ce: imul rcx, rsi
    rcx = v3585;

    // 0x18095d1e3: mov r11, qword ptr [rbp - 0x40]
    r11 = v3065;

    // 0x18095d1e7: mov r10, r11
    r10 = v3610;

    // 0x18095d1ea: xor r10, r8
    r10 = v3608;

    // 0x18095d1f1: mov rsi, r10
    rsi = v3621;

    // 0x18095d201: mov r9, r10
    r9 = v3621;

    // 0x18095d21f: mov r10, r11
    r10 = v3610;

    // 0x18095d222: mov rbx, r11
    rbx = v3610;

    // 0x18095d225: xor r10, r8
    r10 = v3682;

    // 0x18095d22c: mov rsi, r10
    rsi = v3695;

    // 0x18095d233: mov r11, r10
    r11 = v3695;

    // 0x18095d261: mov r11, rbx
    r11 = v3686;

    // 0x18095d264: mov r14, rbx
    r14 = v3686;

    // 0x18095d267: xor r11, r10
    r11 = v3756;

    // 0x18095d26e: mov rsi, r11
    rsi = v3769;

    // 0x18095d275: mov rbx, r11
    rbx = v3769;

    // 0x18095d2a3: mov rbx, r14
    rbx = v3760;

    // 0x18095d2a6: mov r15, r14
    r15 = v3760;

    // 0x18095d2a9: xor rbx, r11
    rbx = v3829;

    // 0x18095d2b0: mov rsi, rbx
    rsi = v3842;

    // 0x18095d2b7: mov r14, rbx
    r14 = v3842;

    // 0x18095d2db: add rax, r13
    rax = v3572;

    // 0x18095d2f7: mov r11, r15
    r11 = v3833;

    // 0x18095d2fa: xor r11, r10
    r11 = v3937;

    // 0x18095d301: mov rsi, r11
    rsi = v3948;

    // 0x18095d308: mov r14, r11
    r14 = v3948;

    // 0x18095d336: mov r10, rcx
    r10 = v4013;

    // 0x18095d34a: mov r9, r12
    r9 = v3145;

    // 0x18095d34d: xor r9, rsi
    r9 = v4033;

    // 0x18095d354: mov rdx, r9
    rdx = v4044;

    // 0x18095d35b: mov r11, r9
    r11 = v4044;

    // 0x18095d380: mov r13, qword ptr [rbp - 0x48]
    r13 = v2872;

    // 0x18095d39f: sub rsi, r8
    rsi = v4136;

    // 0x18095d3a6: add rsi, r8
    rsi = v4108;

    // 0x18095d3a9: mov r10, r11
    r10 = v4090;

    // 0x18095d3ac: sub r10, rsi
    r10 = v4158;

    // 0x18095d3b9: mov r9, r12
    r9 = v3145;

    // 0x18095d3bc: xor r9, r8
    r9 = v4168;

    // 0x18095d3c3: mov rdx, r9
    rdx = v4179;

    // 0x18095d3ca: mov rdi, r9
    rdi = v4179;

    // 0x18095d3f0: mov r11, r12
    r11 = v3145;

    // 0x18095d3f3: xor r11, r10
    r11 = v4224;

    // 0x18095d3fa: mov rdx, r11
    rdx = v4235;

    // 0x18095d401: mov rbx, r11
    rbx = v4235;

    // 0x18095d41f: mov r11, r13
    r11 = v4112;

    // 0x18095d427: mov rax, qword ptr [rbp - 0x50]
    rax = v3540;

    // 0x18095d45c: mov r13, r12
    r13 = v3145;

    // 0x18095d45f: mov r9, r12
    r9 = v3145;

    // 0x18095d462: xor r9, r8
    r9 = v4366;

    // 0x18095d469: mov rdx, r9
    rdx = v4379;

    // 0x18095d470: mov r10, r9
    r10 = v4379;

    // 0x18095d4ab: mov r9, r13
    r9 = v4368;

    // 0x18095d4b5: xor r9, rbx
    r9 = v4448;

    // 0x18095d4bc: mov rdx, r9
    rdx = v4470;

    // 0x18095d4c3: mov r10, r9
    r10 = v4470;

    // 0x18095d4ce: shr r10, cl
    r10 = v4487;

    // 0x18095d505: mov r9, r13
    r9 = v4368;

    // 0x18095d508: xor r9, r8
    r9 = v4565;

    // 0x18095d50f: mov rdx, r9
    rdx = v4576;

    // 0x18095d516: mov r10, r9
    r10 = v4576;

    // 0x18095d52e: add r15, rsi
    r15 = v4150;

    // 0x18095d531: sub r10, r15
    r10 = v4620;

    // 0x18095d534: mov r13, r15
    r13 = v4627;

    // 0x18095d552: mov r15, qword ptr [rbp - 0x38]
    r15 = v3130;

    // 0x18095d556: mov rdi, r15
    rdi = v4668;

    // 0x18095d560: mov rdx, rdi
    rdx = v4679;

    // 0x18095d567: mov r8, r11
    r8 = v4292;

    // 0x18095d571: mov r9, rdi
    r9 = v4679;

    // 0x18095d576: shr r9, cl
    r9 = v4711;

    // 0x18095d58f: mov rdi, r15
    rdi = v4668;

    // 0x18095d599: mov rdx, rdi
    rdx = v4753;

    // 0x18095d5a0: mov r10, rdi
    r10 = v4753;

    // 0x18095d5a5: shr r10, cl
    r10 = v4766;

    // 0x18095d5cf: mov r13, r12
    r13 = v4817;

    // 0x18095d5e0: sub rdx, r8
    rdx = v4847;

    // 0x18095d613: mov r11, r15
    r11 = v4668;

    // 0x18095d61d: mov rdx, r11
    rdx = v4922;

    // 0x18095d624: mov rbx, r11
    rbx = v4922;

    // 0x18095d629: shr rbx, cl
    rbx = v4935;

    // 0x18095d65c: mov r11, r15
    r11 = v4668;

    // 0x18095d666: mov rdx, r11
    rdx = v5012;

    // 0x18095d66d: mov r12, r11
    r12 = v5012;

    // 0x18095d672: shr r12, cl
    r12 = v5025;

    // 0x18095d6af: mov rcx, r15
    rcx = v4668;

    // 0x18095d6b9: mov rdx, rcx
    rdx = v5118;

    // 0x18095d6c0: mov rdi, rcx
    rdi = v5118;

    // 0x18095d6c3: mov rsi, rcx
    rsi = v5118;

    // 0x18095d6c8: shr rdi, cl
    rdi = v5131;

    // 0x18095d6e1: mov r9, rdi
    r9 = v5164;

    // 0x18095d6e4: sub r9, qword ptr [rbp - 0x18]
    r9 = v5182;

    // 0x18095d6e8: sub r9, r13
    r9 = v5184;

    // 0x18095d6eb: sub r9, qword ptr [rbp - 0x30]
    r9 = v5192;

    // 0x18095d6f9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3065;

    // 0x18095d6fd: mov r15, rsi
    r15 = v5210;

    // 0x18095d700: xor r15, r10
    r15 = v5208;

    // 0x18095d707: mov rdx, r15
    rdx = v5221;

    // 0x18095d70e: mov r11, r15
    r11 = v5221;

    // 0x18095d713: shr r11, cl
    r11 = v5234;

    // 0x18095d739: mov r10, rsi
    r10 = v5210;

    // 0x18095d73c: xor r10, r9
    r10 = v5275;

    // 0x18095d743: mov rdx, r10
    rdx = v5286;

    // 0x18095d74a: mov r15, r10
    r15 = v5286;

    // 0x18095d74f: shr r15, cl
    r15 = v5299;

    // 0x18095d78d: mov rbx, rsi
    rbx = v5210;

    // 0x18095d790: xor rbx, r10
    rbx = v5380;

    // 0x18095d797: mov rdx, rbx
    rdx = v5391;

    // 0x18095d79e: mov r15, rbx
    r15 = v5391;

    // 0x18095d7a3: shr r15, cl
    r15 = v5404;

    // 0x18095d7d6: mov rbx, rsi
    rbx = v5210;

    // 0x18095d7d9: mov r12, rsi
    r12 = v5210;

    // 0x18095d7dc: xor r12, r10
    r12 = v5470;

    // 0x18095d7e3: mov rdx, r12
    rdx = v5483;

    // 0x18095d7ea: mov r15, r12
    r15 = v5483;

    // 0x18095d7ef: shr r15, cl
    r15 = v5496;

    // 0x18095d7f7: mov cl, byte ptr [rbp - 3]
    rcx = t5;

    // 0x18095d7fa: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3593;

    // 0x18095d801: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3902;

    // 0x18095d83d: mov rdx, rbx
    rdx = v5472;

    // 0x18095d840: xor rdx, rdi
    rdx = v5579;

    // 0x18095d847: mov rsi, rdx
    rsi = v5590;

    // 0x18095d84e: mov r15, rdx
    r15 = v5590;

    // 0x18095d853: shr r15, cl
    r15 = v5603;

    // 0x18095d865: mov rax, r15
    rax = v5634;

    // 0x18095d868: sub rax, qword ptr [rbp - 0x18]
    rax = v5641;

    // 0x18095d86c: sub rax, qword ptr [rbp - 0x78]
    rax = v5643;

    // 0x18095d870: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4870;

    // 0x18095d874: sub rax, rcx
    rax = v5651;

    // 0x18095d877: sub rax, r13
    rax = v5661;

    // 0x18095d887: add r8, qword ptr [rbp - 0x70]
    r8 = v2831;

    // 0x18095d88b: add r8, rcx
    r8 = v5687;

    // 0x18095d88e: add r8, r13
    r8 = v5695;

    // 0x18095d8a9: mov r11, rcx
    r11 = v5723;

    // 0x18095d8b0: add rax, rdx
    rax = v5713;

    // 0x18095d8b7: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3320;

    // 0x18095d8c1: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3523;

    // 0x18095d8cb: mov r13, qword ptr [rbp - 0x68]
    r13 = v2975;

    // 0x18095d8d2: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3415;

    // 0x18095d8e6: mov r12, r13
    r12 = v5779;

    // 0x18095d8eb: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5332;

    // 0x18095d8ef: or rbx, r11
    rbx = v5734;

    // 0x18095d8f2: mov r11, rbx
    r11 = v5821;

    // 0x18095d8f5: or r11, qword ptr [rbp - 0x20]
    r11 = v4857;

    // 0x18095d8f9: mov r13, qword ptr [rbp - 0x80]
    r13 = v4799;

    // 0x18095d8fd: or r11, r13
    r11 = v5837;

    // 0x18095d903: or r11, rax
    r11 = v5846;

    // 0x18095d906: mov rax, qword ptr [rbp - 0xf0]
    rax = v3020;

    // 0x18095d90d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4368;

    // 0x18095d914: sub rax, rdx
    rax = v5855;

    // 0x18095d91b: add r11, rdx
    r11 = v5857;

    // 0x18095d91e: mov rax, qword ptr [rbp - 0x48]
    rax = v2872;

    // 0x18095d927: or rax, r12
    rax = v5810;

    // 0x18095d92d: or rsi, rcx
    rsi = v5770;

    // 0x18095d933: mov rcx, rsi
    rcx = v5911;

    // 0x18095d942: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4353;

    // 0x18095d955: or r9, rcx
    r9 = v5918;

    // 0x18095d958: or r9, rsi
    r9 = v5968;

    // 0x18095d967: or r14, r9
    r14 = v5975;

    // 0x18095d974: imul r8, r14
    r8 = v6012;

    // 0x18095d982: mov rax, r14
    rax = v6005;

    // 0x18095d985: mul rdx
    rax = v6018;

    // 0x18095d988: add rdx, r8
    rdx = v6014;

    // 0x18095d9a8: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x18095d9af: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5747;

    // 0x18095d9bf: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3052;

    // 0x18095d9ca: mov r9, qword ptr [rbp - 0x100]
    r9 = v3039;

    // 0x18095d9d8: add rdx, r9
    rdx = v6096;

    // 0x18095d9db: add rdx, r8
    rdx = v6090;

    // 0x18095d9f8: mov r9, qword ptr [rbp - 0x40]
    r9 = v3065;

    // 0x18095d9fc: sub rdx, r9
    rdx = v6143;

    // 0x18095d9ff: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4118;

    // 0x18095da18: sub rax, rdx
    rax = v6163;

    // 0x18095da1b: mov r11, qword ptr [rbp - 0x50]
    r11 = v4307;

    // 0x18095da23: add rax, rdx
    rax = v6157;

    // 0x18095da2d: mov r8, rax
    r8 = v6191;

    // 0x18095da30: sub r8, r9
    r8 = v6199;

    // 0x18095da33: add r8, qword ptr [rbp - 0x108]
    r8 = v3117;

    // 0x18095da3a: mov r9, rax
    r9 = v6191;

    // 0x18095da3d: mov rcx, r13
    rcx = v5837;

    // 0x18095da44: add rdx, r9
    rdx = v6221;

    // 0x18095da47: sub r8, r9
    r8 = v6209;

    // 0x18095da4a: sub rax, r9
    rax = v6191;

    // 0x18095da4d: mov r13, qword ptr [rbp - 0x20]
    r13 = v4857;

    // 0x18095da55: add rdx, r8
    rdx = v6251;

    // 0x18095da58: sub rax, r8
    rax = v6241;

    // 0x18095da5f: add rax, rdx
    rax = v6255;

    // 0x18095da74: imul r8, r14
    r8 = v6294;

    // 0x18095da82: mov rax, r14
    rax = v6005;

    // 0x18095da85: mul rdx
    rax = v6300;

    // 0x18095da88: add rdx, r8
    rdx = v6296;

    // 0x18095daa5: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3091;

    // 0x18095dab0: mov r9, qword ptr [rbp - 0x118]
    r9 = v3078;

    // 0x18095dabe: add rdx, r9
    rdx = v6345;

    // 0x18095dac1: add rdx, r8
    rdx = v6339;

    // 0x18095dad4: or rdi, qword ptr [rbp - 0x68]
    rdi = v2975;

    // 0x18095dad8: or rdi, r13
    rdi = v6392;

    // 0x18095dadb: or rdi, rbx
    rdi = v6399;

    // 0x18095dade: mov rax, qword ptr [rbp - 0xe0]
    rax = v2844;

    // 0x18095dae5: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3104;

    // 0x18095daec: sub rdx, rax
    rdx = t8;

    // 0x18095daef: or rdi, rcx
    rdi = v6406;

    // 0x18095daf2: mov r14, rcx
    r14 = v6219;

    // 0x18095daf5: or rdi, r11
    rdi = v6425;

    // 0x18095daf8: imul rdi, rdx
    rdi = v6417;

    // 0x18095dafc: add rdi, rax
    rdi = t9;

    // 0x18095db11: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2831;

    // 0x18095db1c: mov r9, r10
    r9 = v6155;

    // 0x18095db1f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4090;

    // 0x18095db26: sub rcx, rax
    rcx = v6482;

    // 0x18095db44: add rax, rdi
    rax = v6466;

    // 0x18095db47: mov r8, qword ptr [rbp - 0x128]
    r8 = v2859;

    // 0x18095db4e: sub r8, rax
    r8 = t10;

    // 0x18095db51: add r8, rsi
    r8 = t11;

    // 0x18095db58: mov r10, r11
    r10 = v6175;

    // 0x18095db5b: sub r8, rdx
    r8 = v6529;

    // 0x18095db68: add rsi, r8
    rsi = t12;

    // 0x18095db6b: add rax, rdx
    rax = v6511;

    // 0x18095db6e: mov rcx, r13
    rcx = v6249;

    // 0x18095db75: add rax, rsi
    rax = v6561;

    // 0x18095db85: mov r11, qword ptr [rbp - 0x38]
    r11 = v5332;

    // 0x18095db8d: add rdx, rax
    rdx = v6575;

    // 0x18095dbaa: mov r13, qword ptr [rbp - 0x30]
    r13 = v5723;

    // 0x18095dbb2: add rsi, rax
    rsi = v6619;

    // 0x18095dbbd: mov rbx, qword ptr [rbp - 0x130]
    rbx = v2846;

    // 0x18095dbe2: sub rax, rdx
    rax = v6676;

    // 0x18095dbe9: add rax, rdx
    rax = v6672;

    // 0x18095dbf6: sub rdx, rax
    rdx = v6698;

    // 0x18095dc03: add rsi, rax
    rsi = v6708;

    // 0x18095dc0a: add rsi, rdx
    rsi = v6710;

    // 0x18095dc26: sub r15, rax
    r15 = v5634;

    // 0x18095dc36: add rax, rdi
    rax = v6466;

    // 0x18095dc4a: add rsi, rdx
    rsi = v6783;

    // 0x18095dc7b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4013;

    // 0x18095dc9e: add rdx, rsi
    rdx = v6857;

    // 0x18095dca5: sub rsi, rdx
    rsi = v6853;

    // 0x18095dcb2: add rdi, rsi
    rdi = v6879;

    // 0x18095dcb9: sub rsi, rdi
    rsi = v6871;

    // 0x18095dcc6: add r8, rsi
    r8 = v6901;

    // 0x18095dccd: sub rsi, r8
    rsi = v6893;

    // 0x18095dcda: add r9, rsi
    r9 = v6923;

    // 0x18095dce1: sub rsi, r9
    rsi = v6915;

    // 0x18095dcee: add r10, rsi
    r10 = v6945;

    // 0x18095dcf5: sub rsi, r10
    rsi = v6937;

    // 0x18095dd02: add r11, rsi
    r11 = v6967;

    // 0x18095dd09: add rax, rbx
    rax = v6652;

    // 0x18095dd0c: add rax, rdx
    rax = v6981;

    // 0x18095dd0f: add rax, rdi
    rax = v6989;

    // 0x18095dd12: add rax, r8
    rax = v6997;

    // 0x18095dd15: add rax, r9
    rax = v7005;

    // 0x18095dd18: add rax, r10
    rax = v7013;

    // 0x18095dd1b: add rax, r11
    rax = v7021;

    // 0x18095dd36: pop rbp
    rbp = v2057;

    // 0x180c3ca43: mov rbp, rsp
    rbp = v7068;

    // 0x180c3ca46: sub rsp, 0x370
    rsp = 0x7fff001feac0;

    // 0x180c3ca4d: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180c3ca52: mov rbx, qword ptr [r12 + 0x198]
    rbx = v6633;

    // 0x180c3ca73: mov rdi, rcx
    rdi = v7122;

    // 0x180c3cace: mov r8, rdx
    r8 = v7090;

    // 0x180c3cad1: xor r8, rdi
    r8 = t13;

    // 0x180c3cad4: imul r8, rdi
    r8 = t14;

    // 0x180c3cad8: mov rax, r8
    rax = v7219;

    // 0x180c3cadb: shr rax, 0x3c
    rax = t15;

    // 0x180c3caea: mov rsi, r8
    rsi = v7219;

    // 0x180c3caf0: shr rsi, cl
    rsi = t16;

    // 0x180c3caf3: mov ecx, eax
    rcx = t17;

    // 0x180c3caf5: shr rsi, cl
    rsi = t18;

    // 0x180c3cb02: mov r11, rdx
    r11 = v7090;

    // 0x180c3cb05: xor r11, r9
    r11 = t19;

    // 0x180c3cb08: imul r11, r9
    r11 = t20;

    // 0x180c3cb0c: mov rax, r11
    rax = v7281;

    // 0x180c3cb0f: shr rax, 0x3c
    rax = t21;

    // 0x180c3cb13: mov r10, r11
    r10 = v7281;

    // 0x180c3cb19: shr r10, cl
    r10 = t22;

    // 0x180c3cb1c: mov ecx, eax
    rcx = t23;

    // 0x180c3cb1e: shr r10, cl
    r10 = t24;

    // 0x180c3cb21: xor rsi, r8
    rsi = t25;

    // 0x180c3cb24: imul rsi, rdi
    rsi = t26;

    // 0x180c3cb28: xor r10, r11
    r10 = t27;

    // 0x180c3cb2b: imul r10, r9
    r10 = t28;

    // 0x180c3cb40: mov r9, rdx
    r9 = v7090;

    // 0x180c3cb43: xor r9, rdi
    r9 = t29;

    // 0x180c3cb46: imul r9, rdi
    r9 = t30;

    // 0x180c3cb4a: mov rax, r9
    rax = v7359;

    // 0x180c3cb4d: shr rax, 0x3c
    rax = t31;

    // 0x180c3cb51: mov r8, r9
    r8 = v7359;

    // 0x180c3cb5b: shr r8, cl
    r8 = t32;

    // 0x180c3cb5e: mov ecx, eax
    rcx = t33;

    // 0x180c3cb60: shr r8, cl
    r8 = t34;

    // 0x180c3cb63: xor r8, r9
    r8 = t35;

    // 0x180c3cb66: imul r8, rdi
    r8 = t36;

    // 0x180c3cb74: mov r9, rdx
    r9 = v7090;

    // 0x180c3cb77: xor r9, rdi
    r9 = t37;

    // 0x180c3cb7a: imul r9, rdi
    r9 = t38;

    // 0x180c3cb7e: mov rax, r9
    rax = v7419;

    // 0x180c3cb81: shr rax, 0x3c
    rax = t39;

    // 0x180c3cb85: mov r11, r9
    r11 = v7419;

    // 0x180c3cb8b: shr r11, cl
    r11 = t40;

    // 0x180c3cb8e: mov ecx, eax
    rcx = t41;

    // 0x180c3cb90: shr r11, cl
    r11 = t42;

    // 0x180c3cb93: xor r11, r9
    r11 = t43;

    // 0x180c3cb9d: xor r10, rsi
    r10 = t44;

    // 0x180c3cba0: xor r8, rsi
    r8 = t45;

    // 0x180c3cba3: imul r11, rdi
    r11 = t46;

    // 0x180c3cba7: xor r11, rsi
    r11 = t47;

    // 0x180c3cbb6: xor r13, r11
    r13 = t48;

    // 0x180c3cbb9: sete al
    rax = t49;

    // 0x180c3cbcc: xor rax, r8
    rax = t50;

    // 0x180c3cbe3: xor r8, r10
    r8 = t51;

    // 0x180c3cbe6: sete al
    rax = t52;

    // 0x180c3cbef: mov r9, qword ptr [r12 + 0x170]
    r9 = v6275;

    // 0x180c3cc01: mov r14, r9
    r14 = v7570;

    // 0x180c3cc04: xor r14, r10
    r14 = v7572;

    // 0x180c3cc0b: mov rax, r14
    rax = v7583;

    // 0x180c3cc21: mov r11, r14
    r11 = v7583;

    // 0x180c3cc3f: mov r14, r9
    r14 = v7570;

    // 0x180c3cc42: xor r14, r10
    r14 = v7655;

    // 0x180c3cc49: mov rax, r14
    rax = v7666;

    // 0x180c3cc50: mov rsi, r14
    rsi = v7666;

    // 0x180c3cc67: mov rdi, qword ptr [rbp - 0x158]
    rdi = v7122;

    // 0x180c3cc99: mov r14, r9
    r14 = v7570;

    // 0x180c3cca3: xor r14, r11
    r14 = v7754;

    // 0x180c3ccaa: mov rax, r14
    rax = v7776;

    // 0x180c3ccb1: mov r15, r14
    r15 = v7776;

    // 0x180c3ccf1: xor r9, r11
    r9 = v7860;

    // 0x180c3ccf8: mov rax, r9
    rax = v7869;

    // 0x180c3ccff: mov r15, r9
    r15 = v7869;

    // 0x180c3cd1b: mov r14, rdi
    r14 = v7712;

    // 0x180c3cd39: or r8, r13
    r8 = t53;

    // 0x180c3cd45: mov rcx, rax
    rcx = v7973;

    // 0x180c3cd48: mov rdx, rax
    rdx = v7973;

    // 0x180c3cd52: or rcx, r9
    rcx = v7980;

    // 0x180c3cd55: mov r11, r9
    r11 = v7980;

    // 0x180c3cd6c: or r8, qword ptr [rbp - 0x10]
    r8 = t54;

    // 0x180c3cd70: setne al
    rax = t55;

    // 0x180c3cd73: or al, bl
    rax = t56;

    // 0x180c3cd75: and r9b, al
    r9 = t57;

    // 0x180c3cd78: movzx edi, r9b
    rdi = t58;

    // 0x180c3cd7c: or rdi, rcx
    rdi = v8053;

    // 0x180c3cd89: imul rcx, rdi
    rcx = t59;

    // 0x180c3cd97: add r8, rcx
    r8 = t60;

    // 0x180c3cd9a: mov rsi, r8
    rsi = v8070;

    // 0x180c3cda7: imul rcx, rdi
    rcx = t61;

    // 0x180c3cdb5: add rdi, rcx
    rdi = t62;

    // 0x180c3cdb8: mov r10, rdi
    r10 = v8088;

    // 0x180c3cdbe: or cl, al
    rcx = t56;

    // 0x180c3cdc0: movzx eax, cl
    rax = t63;

    // 0x180c3cdc3: or rax, rdx
    rax = v8109;

    // 0x180c3cdd0: imul rcx, rax
    rcx = t64;

    // 0x180c3cdde: add rax, rcx
    rax = t65;

    // 0x180c3cde1: mov rdx, rax
    rdx = v8126;

    // 0x180c3cdee: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v7092;

    // 0x180c3ce0f: mov r11, rdi
    r11 = v8159;

    // 0x180c3ce3c: mov rdi, rax
    rdi = v8147;

    // 0x180c3ce4f: mov r13, qword ptr [rbp - 0x2b8]
    r13 = v6062;

    // 0x180c3ce56: imul rsi, qword ptr [r13 + 0x10]
    rsi = t66;

    // 0x180c3ce7f: mov r9, qword ptr [r13 + 0x50]
    r9 = v2234;

    // 0x180c3ce98: add rsi, qword ptr [r13 + 0x78]
    rsi = t67;

    // 0x180c3cea3: imul r10, qword ptr [r13 + 0xb8]
    r10 = t68;

    // 0x180c3cecf: imul rdx, qword ptr [r13 + 0xf8]
    rdx = t69;

    // 0x180c3cefd: mov r15, r14
    r15 = v7929;

    // 0x180c3cf00: mov rsi, qword ptr [r13 + 0x178]
    rsi = v2057;

    // 0x180c3cf11: mov r12, rsi
    r12 = v8408;

    // 0x180c3cf14: and r12, rdx
    r12 = t70;

    // 0x180c3cf1e: lea r10, [rsi + 0x10c8]
    r10 = t71;

    // 0x180c3cf25: and r10, rdx
    r10 = t72;

    // 0x180c3cf28: mov r11, rsi
    r11 = v8408;

    // 0x180c3cf2b: shr r11, 0x24
    r11 = t73;

    // 0x180c3cf39: adc r11d, 0
    r11 = t74;

    // 0x180c3cf3d: shl r11, 0x24
    r11 = t75;

    // 0x180c3cf41: sub r10, rdi
    r10 = t76;

    // 0x180c3cf44: add r10, r11
    r10 = t77;

    // 0x180c3cf55: mov rax, rbx
    rax = v8138;

    // 0x180c3cf74: mov r12, rsi
    r12 = v8408;

    // 0x180c3cf77: sub rdi, rsi
    rdi = t78;

    // 0x180c3cf8b: lea r14, [rbx + rdi]
    r14 = t79;

    // 0x180c3cf93: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v7570;

    // 0x180c3cf9a: add rbx, rdi
    rbx = v8569;

    // 0x180c3cf9d: sub rbx, rsi
    rbx = t80;

    // 0x180c3cfa0: sub rbx, r14
    rbx = v8593;

    // 0x180c3cfa3: add r11, rsi
    r11 = t81;

    // 0x180c3cfad: add r11, r14
    r11 = v8609;

    // 0x180c3cfb4: add r11, rbx
    r11 = v8628;

    // 0x180c3cfc4: sub rbx, rdi
    rbx = v8650;

    // 0x180c3cfd4: mov rdx, qword ptr [r13]
    rdx = v6064;

    // 0x180c3cfdf: mov rdx, qword ptr [r13 + 0x38]
    rdx = v2050;

    // 0x180c3cfea: mov rdx, qword ptr [r13 + 0x80]
    rdx = v2049;

    // 0x180c3cff8: mov rdx, qword ptr [r13 + 0xc8]
    rdx = v2051;

    // 0x180c3d006: mov rdx, qword ptr [r13 + 0x188]
    rdx = v6362;

    // 0x180c3d014: mov rdx, qword ptr [r13 + 0x180]
    rdx = v6349;

    // 0x180c3d022: mov rdx, qword ptr [r13 + 0x190]
    rdx = v6445;

    // 0x180c3d037: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7166;

    // 0x180c3d03f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8364;

    // 0x180c3d052: mov rax, qword ptr [rbp - 0x140]
    rax = v8383;

    // 0x180c3d089: add r14, rdi
    r14 = v8583;

    // 0x180c3d0a4: mov r9, qword ptr [rbp - 0xd0]
    r9 = v7092;

    // 0x180c3d0ae: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8548;

    // 0x180c3d0b2: sub rsi, rcx
    rsi = t82;

    // 0x180c3d0bf: add r8, rsi
    r8 = t83;

    // 0x180c3d0cc: add rax, r12
    rax = t84;

    // 0x180c3d0cf: add rax, rcx
    rax = t85;

    // 0x180c3d0e5: mov rax, rdi
    rax = v8583;

    // 0x180c3d0f9: mov rax, rdi
    rax = v8583;

    // 0x180c3d104: mov rsi, rdi
    rsi = v8583;

    // 0x180c3d11e: add r10, rcx
    r10 = v9021;

    // 0x180c3d121: mov rdi, r15
    rdi = v8406;

    // 0x180c3d154: add rsi, rcx
    rsi = v9107;

    // 0x180c3d157: mov rax, rsi
    rax = v9115;

    // 0x180c3d207: mov rdi, r8
    rdi = v9362;

    // 0x180c3d25b: mov rax, qword ptr [rbp - 0x90]
    rax = v8909;

    // 0x180c3d262: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8928;

    // 0x180c3d2cb: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v8774;

    // 0x180c3d2dd: mov rcx, qword ptr [rbp - 0x220]
    rcx = v8770;

    // 0x180c3d2f5: mov r11, qword ptr [rbp - 0xd0]
    r11 = v7092;

    // 0x180c3d360: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9362;

    // 0x180c3d418: mov rax, qword ptr [rbp - 0xf8]
    rax = v7570;

    // 0x180c3d434: mov rax, qword ptr [rbp - 0x18]
    rax = v8967;

    // 0x180c3d449: add rdx, rax
    rdx = v10196;

    // 0x180c3d44c: mov r8, rdx
    r8 = v10204;

    // 0x180c3d44f: mov rax, qword ptr [rbp - 0x68]
    rax = v8947;

    // 0x180c3d47e: add rsi, rdx
    rsi = v10234;

    // 0x180c3d481: mov rdx, qword ptr [rbp - 0x210]
    rdx = v8776;

    // 0x180c3d48c: mov r10, qword ptr [rbp - 0x10]
    r10 = v9158;

    // 0x180c3d4ac: mov r8, rdx
    r8 = v10259;

    // 0x180c3d4be: mov r9, rsi
    r9 = v10251;

    // 0x180c3d501: mov r15, r10
    r15 = v10414;

    // 0x180c3d5cc: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v10323;

    // 0x180c3d628: mov rax, qword ptr [rbp - 0x48]
    rax = v10414;

    // 0x180c3d70d: mov rax, qword ptr [rbp - 0xf8]
    rax = v7570;

    // 0x180c3d729: mov rax, qword ptr [rbp - 0x18]
    rax = v8967;

    // 0x180c3d73e: add rdx, rax
    rdx = v11268;

    // 0x180c3d741: mov rdi, rdx
    rdi = v11276;

    // 0x180c3d744: mov r15, qword ptr [rbp - 0x178]
    r15 = v8804;

    // 0x180c3d74e: mov rcx, qword ptr [rbp - 0x148]
    rcx = v8791;

    // 0x180c3d757: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9158;

    // 0x180c3d762: mov r9, r15
    r9 = v11286;

    // 0x180c3d77e: mov r15, rcx
    r15 = v11290;

    // 0x180c3d7cd: mov r10, rdx
    r10 = v11434;

    // 0x180c3d8a3: mov rax, qword ptr [rbp - 0x178]
    rax = v8804;

    // 0x180c3d8e5: mov rax, qword ptr [rbp - 0x78]
    rax = v9190;

    // 0x180c3d8f1: mov r15, qword ptr [rbp - 0xe8]
    r15 = v11472;

    // 0x180c3d955: mov rsi, qword ptr [rbp - 0x130]
    rsi = v11782;

    // 0x180c3d95c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11760;

    // 0x180c3d9ce: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v10286;

    // 0x180c3da1b: mov rax, qword ptr [rbp - 0x1a0]
    rax = v11328;

    // 0x180c3da26: mov rax, qword ptr [rbp - 0xf0]
    rax = v8408;

    // 0x180c3da2d: add rax, 0x10cc
    rax = t86;

    // 0x180c3da3d: and rax, rdi
    rax = t87;

    // 0x180c3da47: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8443;

    // 0x180c3da4e: adc ecx, 0
    rcx = t88;

    // 0x180c3da51: shl rcx, 0x24
    rcx = t89;

    // 0x180c3da55: sub rax, r9
    rax = t90;

    // 0x180c3da58: add rax, rcx
    rax = t91;

    // 0x180c3da5b: mov r8, qword ptr [rbp - 0x158]
    r8 = v7122;

    // 0x180c3da66: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v7570;

    // 0x180c3da78: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8967;

    // 0x180c3da86: add rdx, rcx
    rdx = v12399;

    // 0x180c3da89: mov rdi, rdx
    rdi = v12407;

    // 0x180c3da92: mov rcx, qword ptr [rbp - 0x218]
    rcx = v8817;

    // 0x180c3da9b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9158;

    // 0x180c3dad6: mov r10, rsi
    r10 = v12499;

    // 0x180c3dae6: mov r14, rcx
    r14 = v12421;

    // 0x180c3dbc4: mov r15, qword ptr [rbp - 0xd0]
    r15 = v7092;

    // 0x180c3dbe2: mov r13, rsi
    r13 = v12919;

    // 0x180c3dbe5: sub r13, qword ptr [rbp - 0xf0]
    r13 = t92;

    // 0x180c3dbec: mov rax, qword ptr [rbp - 0x228]
    rax = v8269;

    // 0x180c3dbf3: mov r8, rax
    r8 = v12937;

    // 0x180c3dbfa: mov rbx, qword ptr [rbp - 0x80]
    rbx = v9511;

    // 0x180c3dbfe: mov rcx, rbx
    rcx = v12948;

    // 0x180c3dc05: mov rdx, rbx
    rdx = v12948;

    // 0x180c3dc18: mov r9, rax
    r9 = v12937;

    // 0x180c3dc1b: mov r11, rax
    r11 = v12937;

    // 0x180c3dc1e: sub r9, rbx
    r9 = v12978;

    // 0x180c3dc21: mov rax, r9
    rax = v12982;

    // 0x180c3dc8b: or r8, rax
    r8 = v12992;

    // 0x180c3dc98: mov r14, r8
    r14 = v13168;

    // 0x180c3dca2: mov rax, r14
    rax = v13186;

    // 0x180c3dcb2: mov r11, r14
    r11 = v13186;

    // 0x180c3dcd0: mov r15, r8
    r15 = v13168;

    // 0x180c3dcda: mov rax, r15
    rax = v13258;

    // 0x180c3dce1: mov r10, r15
    r10 = v13258;

    // 0x180c3dd0f: mov r15, r8
    r15 = v13168;

    // 0x180c3dd19: mov rax, r15
    rax = v13329;

    // 0x180c3dd20: mov r12, r15
    r12 = v13329;

    // 0x180c3dd5b: mov rax, r8
    rax = v13409;

    // 0x180c3dd62: mov r15, r8
    r15 = v13409;

    // 0x180c3dd96: add rsi, qword ptr [rbp - 0x40]
    rsi = t93;

    // 0x180c3dda8: lea rcx, [rax + r13]
    rcx = t94;

    // 0x180c3ddac: imul rcx, rdx
    rcx = v13520;

    // 0x180c3ddb0: mov r10, rdx
    r10 = v13516;

    // 0x180c3ddba: sub rsi, rcx
    rsi = t95;

    // 0x180c3ddbd: mov r8, qword ptr [rbp - 0x208]
    r8 = v8533;

    // 0x180c3ddc8: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7570;

    // 0x180c3dde4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8967;

    // 0x180c3ddeb: add rdx, r13
    rdx = t96;

    // 0x180c3ddf2: add rdx, rdi
    rdx = v13590;

    // 0x180c3ddf5: sub rdx, rcx
    rdx = t97;

    // 0x180c3ddf8: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v12899;

    // 0x180c3ddff: mov r15, qword ptr [rbp - 0xf0]
    r15 = v8408;

    // 0x180c3de06: add rdi, r15
    rdi = t98;

    // 0x180c3de09: add rdi, rcx
    rdi = t99;

    // 0x180c3de0c: sub rdx, rsi
    rdx = v13613;

    // 0x180c3de0f: add rdi, rsi
    rdi = v13633;

    // 0x180c3de12: mov r11, qword ptr [rbp - 0x158]
    r11 = v7122;

    // 0x180c3de1d: add rdi, rdx
    rdi = v13649;

    // 0x180c3de31: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v7092;

    // 0x180c3de77: add rdx, rcx
    rdx = v13737;

    // 0x180c3de81: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8909;

    // 0x180c3de88: sub rdx, rax
    rdx = t100;

    // 0x180c3de8b: imul rdx, r10
    rdx = v13777;

    // 0x180c3de8f: lea rcx, [rdx + rbp]
    rcx = t101;

    // 0x180c3de93: add rcx, -0x370
    rcx = t102;

    // 0x180c3de9a: mov r12, rdx
    r12 = v13785;

    // 0x180c3dea4: mov rdx, rsi
    rdx = v13801;

    // 0x180c3dea7: sub rdx, rcx
    rdx = t103;

    // 0x180c3deaa: mov rbx, r8
    rbx = v13547;

    // 0x180c3deb1: mov r14, rdx
    r14 = v13805;

    // 0x180c3decf: mov rdx, r15
    rdx = v13623;

    // 0x180c3ded2: sub rdx, rax
    rdx = t104;

    // 0x180c3dee2: add rdx, rax
    rdx = t105;

    // 0x180c3dee5: sub rdx, rbx
    rdx = v13870;

    // 0x180c3dee8: sub rdx, r12
    rdx = t106;

    // 0x180c3def5: add rax, rdx
    rax = t107;

    // 0x180c3def8: sub r14, rbx
    r14 = v13819;

    // 0x180c3defb: add rbx, rcx
    rbx = v13791;

    // 0x180c3df02: sub r14, rax
    r14 = v13904;

    // 0x180c3df05: add rbx, rax
    rbx = v13912;

    // 0x180c3df1f: mov rcx, r15
    rcx = v13623;

    // 0x180c3df22: add rcx, rax
    rcx = t108;

    // 0x180c3df25: and rcx, r9
    rcx = t109;

    // 0x180c3df2b: mov rax, qword ptr [rbp - 0x98]
    rax = v8443;

    // 0x180c3df32: adc eax, 0
    rax = t110;

    // 0x180c3df35: shl rax, 0x24
    rax = t111;

    // 0x180c3df39: sub rcx, rsi
    rcx = t112;

    // 0x180c3df3c: add rcx, rax
    rcx = t113;

    // 0x180c3df46: mov rsi, qword ptr [rbp - 0x140]
    rsi = v8830;

    // 0x180c3df4f: mov rcx, qword ptr [rbp - 0x220]
    rcx = v8770;

    // 0x180c3df58: mov r12, qword ptr [rbp - 0x10]
    r12 = v9158;

    // 0x180c3df6f: mov rsi, qword ptr [rbp - 0x148]
    rsi = v8791;

    // 0x180c3df80: mov r15, rsi
    r15 = v14080;

    // 0x180c3df83: mov r14, qword ptr [rbp - 0x210]
    r14 = v8776;

    // 0x180c3df8a: mov rbx, qword ptr [rbp - 0x178]
    rbx = v8804;

    // 0x180c3dfa6: mov rax, rbx
    rax = v14097;

    // 0x180c3dfad: mov r9, qword ptr [rbp - 0x28]
    r9 = v11303;

    // 0x180c3dfcc: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v8774;

    // 0x180c3dfe7: mov rax, qword ptr [rbp - 0x218]
    rax = v8817;

    // 0x180c3dffc: mov rdx, r12
    rdx = v14051;

    // 0x180c3e02b: mov rax, rdx
    rax = v14321;

    // 0x180c3e02e: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v10323;

    // 0x180c3e063: mov rdx, qword ptr [rbp - 0x140]
    rdx = v8830;

    // 0x180c3e075: mov rax, qword ptr [rbp - 0xf0]
    rax = v14019;

    // 0x180c3e095: mov r13, qword ptr [rbp - 0x18]
    r13 = v14067;

    // 0x180c3e0a1: mov r10, qword ptr [rbp - 0x40]
    r10 = v14132;

    // 0x180c3e0b2: mov r10, qword ptr [rbp - 0x78]
    r10 = v14301;

    // 0x180c3e0c0: mov r10, qword ptr [rbp - 0x28]
    r10 = v14356;

    // 0x180c3e113: mov r10, qword ptr [rbp - 0xa0]
    r10 = v9362;

    // 0x180c3e11a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11434;

    // 0x180c3e125: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10414;

    // 0x180c3e12f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9313;

    // 0x180c3e146: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v11472;

    // 0x180c3e15b: mov rsi, qword ptr [rbp - 0x2a8]
    rsi = v12499;

    // 0x180c3e17d: mov rsi, rcx
    rsi = v14899;

    // 0x180c3e199: mov r8, r13
    r8 = v14540;

    // 0x180c3e1ab: mov rdi, rsi
    rdi = v14901;

    // 0x180c3e1b5: mov r12, qword ptr [rbp - 0x1c8]
    r12 = v10463;

    // 0x180c3e1cc: mov r13, qword ptr [rbp - 0x40]
    r13 = v14558;

    // 0x180c3e1f4: mov r14, r8
    r14 = v15059;

    // 0x180c3e1f7: mov rax, r10
    rax = v14758;

    // 0x180c3e256: mov r14, qword ptr [rbp - 0x78]
    r14 = v14590;

    // 0x180c3e26d: mov r15, qword ptr [rbp - 0x58]
    r15 = v14762;

    // 0x180c3e274: mov r10, qword ptr [rbp - 0x18]
    r10 = v14952;

    // 0x180c3e288: mov rdx, rdi
    rdx = v15142;

    // 0x180c3e28b: mov r12, qword ptr [rbp - 0x10]
    r12 = v15046;

    // 0x180c3e2db: mov r11, qword ptr [rbp - 0x28]
    r11 = v14622;

    // 0x180c3e30b: mov r13, rdx
    r13 = v15264;

    // 0x180c3e317: mov r10, r12
    r10 = v15266;

    // 0x180c3e31c: mov rdx, r8
    rdx = v15287;

    // 0x180c3e323: mov rbx, qword ptr [rbp - 0x88]
    rbx = v15210;

    // 0x180c3e361: mov rax, qword ptr [rbp - 0x188]
    rax = v14652;

    // 0x180c3e392: mov rax, qword ptr [rbp - 0x48]
    rax = v14783;

    // 0x180c3e396: mov r11, qword ptr [rbp - 0xe8]
    r11 = v11472;

    // 0x180c3e3b8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v14952;

    // 0x180c3e3c2: mov r15, r13
    r15 = v15435;

    // 0x180c3e3dc: mov r13, rbx
    r13 = v15470;

    // 0x180c3e3e3: mov rbx, qword ptr [rbp - 0x80]
    rbx = v15369;

    // 0x180c3e3f4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v15595;

    // 0x180c3e434: mov rax, qword ptr [rbp - 0x180]
    rax = v14698;

    // 0x180c3e44c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v14804;

    // 0x180c3e456: mov r11, qword ptr [rbp - 0x188]
    r11 = v14652;

    // 0x180c3e476: mov r10, r15
    r10 = v15668;

    // 0x180c3e47f: mov r15, qword ptr [rbp - 0x10]
    r15 = v15046;

    // 0x180c3e48e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v15287;

    // 0x180c3e49b: mov rbx, qword ptr [rbp - 0x138]
    rbx = v15491;

    // 0x180c3e4a6: mov r12, qword ptr [rbp - 0x198]
    r12 = v15582;

    // 0x180c3e4e7: mov r13, qword ptr [rbp - 0x150]
    r13 = v14984;

    // 0x180c3e507: mov rdi, qword ptr [rbp - 0x88]
    rdi = v15210;

    // 0x180c3e51a: mov r15, qword ptr [rbp - 0x80]
    r15 = v15369;

    // 0x180c3e521: mov r11, rbx
    r11 = v15983;

    // 0x180c3e53a: mov r8, qword ptr [rbp - 0x120]
    r8 = v15837;

    // 0x180c3e590: mov rbx, qword ptr [rbp - 0x180]
    rbx = v14698;

    // 0x180c3e62f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v16293;

    // 0x180c3e661: mov rdi, qword ptr [rbp - 0x140]
    rdi = v8830;

    // 0x180c3e696: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11760;

    // 0x180c3e6ae: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v9747;

    // 0x180c3e6b7: mov rdx, qword ptr [rbp - 0x128]
    rdx = v10772;

    // 0x180c3e6e4: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v10792;

    // 0x180c3e6ee: mov r14, qword ptr [rbp - 0xa0]
    r14 = v15077;

    // 0x180c3e6f5: mov rsi, qword ptr [rbp - 0x30]
    rsi = v14901;

    // 0x180c3e70c: mov r12, r14
    r12 = v16823;

    // 0x180c3e744: mov r14, rsi
    r14 = v16890;

    // 0x180c3e758: mov rcx, qword ptr [rbp - 0x18]
    rcx = v14952;

    // 0x180c3e782: mov r15, qword ptr [rbp - 0x118]
    r15 = v14920;

    // 0x180c3e7ca: mov rcx, qword ptr [rbp - 0x2c8]
    rcx = v11881;

    // 0x180c3e7fb: mov rcx, qword ptr [rbp - 0x170]
    rcx = v9727;

    // 0x180c3e808: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v16641;

    // 0x180c3e823: mov rax, rcx
    rax = v17196;

    // 0x180c3e863: mov rcx, qword ptr [rbp - 0x10]
    rcx = v15046;

    // 0x180c3e88a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v15382;

    // 0x180c3e89d: mov r15, qword ptr [rbp - 0x190]
    r15 = v15909;

    // 0x180c3e8b3: mov r13, qword ptr [rbp - 0x88]
    r13 = v15210;

    // 0x180c3e90f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v16705;

    // 0x180c3e989: mov r9, qword ptr [rbp - 0x80]
    r9 = v15369;

    // 0x180c3e9f2: mov rdx, qword ptr [rbp - 0x130]
    rdx = v11782;

    // 0x180c3e9fb: mov r13, qword ptr [rbp - 0xe8]
    r13 = v16641;

    // 0x180c3ea05: mov rsi, qword ptr [rbp - 0x30]
    rsi = v16890;

    // 0x180c3ea69: mov rax, qword ptr [rbp - 0x2a8]
    rax = v12499;

    // 0x180c3eac8: mov r11, qword ptr [rbp - 0x198]
    r11 = v15582;

    // 0x180c3ead7: mov r8, qword ptr [rbp - 0x128]
    r8 = v16736;

    // 0x180c3eb48: mov rcx, qword ptr [rbp - 0x18]
    rcx = v16943;

    // 0x180c3eb99: mov rdi, qword ptr [rbp - 0x120]
    rdi = v15837;

    // 0x180c3ebfb: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v16897;

    // 0x180c3ec7b: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v16763;

    // 0x180c3ecf5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v18248;

    // 0x180c3ed57: mov r9, qword ptr [rbp - 0xc8]
    r9 = v16293;

    // 0x180c3edad: mov rsi, qword ptr [rbp - 0x30]
    rsi = v16890;

    // 0x180c3ede6: mov r14, qword ptr [rbp - 0x2e8]
    r14 = v12446;

    // 0x180c3ee02: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v13663;

    // 0x180c3ee09: mov r14, qword ptr [rbp - 0x2d0]
    r14 = v13756;

    // 0x180c3eea4: mov rsi, qword ptr [rbp - 0x2e0]
    rsi = v13932;

    // 0x180c3eeab: mov rdi, qword ptr [rbp - 0x2d8]
    rdi = v13951;

    // 0x180c3eece: mov r8, qword ptr [rbp - 0x150]
    r8 = v16603;

    // 0x180c3eeed: mov rdi, r14
    rdi = v19411;

    // 0x180c3eef0: xor rdi, rsi
    rdi = v19484;

    // 0x180c3eef7: mov rax, rdi
    rax = v19495;

    // 0x180c3eefe: mov rdx, rdi
    rdx = v19495;

    // 0x180c3ef24: mov r9, r14
    r9 = v19411;

    // 0x180c3ef27: xor r9, r8
    r9 = v19548;

    // 0x180c3ef2e: mov rax, r9
    rax = v19559;

    // 0x180c3ef35: mov r10, r9
    r10 = v19559;

    // 0x180c3ef7d: mov r8, r14
    r8 = v19411;

    // 0x180c3ef80: xor r8, rsi
    r8 = v19646;

    // 0x180c3ef87: mov rax, r8
    rax = v19668;

    // 0x180c3ef8e: mov r9, r8
    r9 = v19668;

    // 0x180c3efc8: mov r8, r14
    r8 = v19411;

    // 0x180c3efcb: xor r8, rdi
    r8 = v19751;

    // 0x180c3efd2: mov rax, r8
    rax = v19762;

    // 0x180c3efd9: mov r9, r8
    r9 = v19762;

    // 0x180c3f019: mov r14, qword ptr [rbp - 0x310]
    r14 = v7090;

    // 0x180c3f020: mov r8, r14
    r8 = v19844;

    // 0x180c3f023: xor r8, rdi
    r8 = t114;

    // 0x180c3f026: imul r8, rdi
    r8 = t115;

    // 0x180c3f02a: mov rax, r8
    rax = v19855;

    // 0x180c3f02d: shr rax, 0x3c
    rax = t116;

    // 0x180c3f031: mov r10, qword ptr [rbp - 0xd0]
    r10 = v7092;

    // 0x180c3f041: mov rsi, r8
    rsi = v19855;

    // 0x180c3f046: shr rsi, cl
    rsi = t117;

    // 0x180c3f049: mov ecx, eax
    rcx = t118;

    // 0x180c3f04b: shr rsi, cl
    rsi = t119;

    // 0x180c3f04e: xor rsi, r8
    rsi = t120;

    // 0x180c3f051: imul rsi, rdi
    rsi = t121;

    // 0x180c3f05f: mov r8, r14
    r8 = v19844;

    // 0x180c3f062: xor r8, rdi
    r8 = t122;

    // 0x180c3f065: imul r8, rdi
    r8 = t123;

    // 0x180c3f069: mov rax, r8
    rax = v19930;

    // 0x180c3f06c: shr rax, 0x3c
    rax = t124;

    // 0x180c3f070: mov r9, r8
    r9 = v19930;

    // 0x180c3f075: shr r9, cl
    r9 = t125;

    // 0x180c3f078: mov ecx, eax
    rcx = t126;

    // 0x180c3f07a: shr r9, cl
    r9 = t127;

    // 0x180c3f07d: xor r9, r8
    r9 = t128;

    // 0x180c3f080: imul r9, rdi
    r9 = t129;

    // 0x180c3f09c: mov rbx, r11
    rbx = v19975;

    // 0x180c3f09f: imul rbx, rax
    rbx = v19993;

    // 0x180c3f0a3: mov r12, qword ptr [rbp - 0x208]
    r12 = v8533;

    // 0x180c3f0c4: imul rdi, r11
    rdi = v20016;

    // 0x180c3f0e4: xor rsi, r9
    rsi = t130;

    // 0x180c3f0f6: sete al
    rax = t131;

    // 0x180c3f0f9: mov r15, rax
    r15 = v20084;

    // 0x180c3f10a: mov r10, r14
    r10 = v19844;

    // 0x180c3f10d: xor r10, r8
    r10 = t132;

    // 0x180c3f110: imul r10, r8
    r10 = t133;

    // 0x180c3f114: mov rsi, r10
    rsi = v20110;

    // 0x180c3f117: shr rsi, 0x3c
    rsi = t134;

    // 0x180c3f11b: mov r11, r10
    r11 = v20110;

    // 0x180c3f120: shr r11, cl
    r11 = t135;

    // 0x180c3f123: mov ecx, esi
    rcx = t136;

    // 0x180c3f125: shr r11, cl
    r11 = t137;

    // 0x180c3f128: xor r11, r10
    r11 = t138;

    // 0x180c3f12b: imul r11, r8
    r11 = t139;

    // 0x180c3f12f: xor r11, r9
    r11 = t140;

    // 0x180c3f13f: sete r8b
    r8 = t141;

    // 0x180c3f154: mov r10, r14
    r10 = v19844;

    // 0x180c3f157: xor r10, rax
    r10 = t142;

    // 0x180c3f15a: imul r10, rax
    r10 = t143;

    // 0x180c3f15e: mov rsi, r10
    rsi = v20189;

    // 0x180c3f161: shr rsi, 0x3c
    rsi = t144;

    // 0x180c3f165: mov r11, r10
    r11 = v20189;

    // 0x180c3f16a: shr r11, cl
    r11 = t145;

    // 0x180c3f16d: mov ecx, esi
    rcx = t146;

    // 0x180c3f16f: shr r11, cl
    r11 = t147;

    // 0x180c3f172: xor r11, r10
    r11 = t148;

    // 0x180c3f175: imul r11, rax
    r11 = t149;

    // 0x180c3f179: mov eax, r15d
    rax = t150;

    // 0x180c3f17c: and al, r8b
    rax = t151;

    // 0x180c3f17f: and al, r12b
    rax = t152;

    // 0x180c3f182: xor r11, r9
    r11 = t153;

    // 0x180c3f194: sete sil
    rsi = t154;

    // 0x180c3f198: mov r15d, esi
    r15 = t155;

    // 0x180c3f1a8: mov r10, r14
    r10 = v19844;

    // 0x180c3f1ab: xor r10, r8
    r10 = t156;

    // 0x180c3f1ae: imul r10, r8
    r10 = t157;

    // 0x180c3f1b2: mov rsi, r10
    rsi = v20298;

    // 0x180c3f1b5: shr rsi, 0x3c
    rsi = t158;

    // 0x180c3f1b9: mov r11, r10
    r11 = v20298;

    // 0x180c3f1be: shr r11, cl
    r11 = t159;

    // 0x180c3f1c1: mov ecx, esi
    rcx = t160;

    // 0x180c3f1c3: shr r11, cl
    r11 = t161;

    // 0x180c3f1c6: xor r11, r10
    r11 = t162;

    // 0x180c3f1d3: mov rcx, r14
    rcx = v19844;

    // 0x180c3f1d6: xor rcx, rsi
    rcx = t163;

    // 0x180c3f1d9: imul rcx, rsi
    rcx = t164;

    // 0x180c3f1dd: mov rdx, rcx
    rdx = v20350;

    // 0x180c3f1e0: shr rdx, 0x3c
    rdx = t165;

    // 0x180c3f1e4: mov r14, rcx
    r14 = v20350;

    // 0x180c3f1e7: mov r10, rcx
    r10 = v20350;

    // 0x180c3f1ea: mov cl, byte ptr [rbp - 0x5b]
    rcx = t166;

    // 0x180c3f1ed: shr r14, cl
    r14 = t167;

    // 0x180c3f1f0: mov ecx, edx
    rcx = t168;

    // 0x180c3f1f2: shr r14, cl
    r14 = t169;

    // 0x180c3f1f5: imul r11, r8
    r11 = t170;

    // 0x180c3f1f9: xor r11, r9
    r11 = t171;

    // 0x180c3f203: xor r14, r10
    r14 = t172;

    // 0x180c3f206: imul r14, rsi
    r14 = t173;

    // 0x180c3f20a: xor r14, qword ptr [rbp - 0x328]
    r14 = t174;

    // 0x180c3f21f: sub rdi, r13
    rdi = v20018;

    // 0x180c3f22c: add rsi, r11
    rsi = t175;

    // 0x180c3f22f: add rsi, rdi
    rsi = t176;

    // 0x180c3f236: mov rdx, qword ptr [rbp - 0x2b0]
    rdx = v13838;

    // 0x180c3f245: sub rdi, rsi
    rdi = v20457;

    // 0x180c3f264: lea rcx, [rdi + r14]
    rcx = t177;

    // 0x180c3f268: sub rcx, r9
    rcx = v20533;

    // 0x180c3f275: add r10, rcx
    r10 = t178;

    // 0x180c3f278: mov ecx, dword ptr [rbp - 0x1f0]
    rcx = t179;

    // 0x180c3f27e: and cl, byte ptr [rbp - 1]
    rcx = t180;

    // 0x180c3f281: and cl, dl
    rcx = t181;

    // 0x180c3f290: mov r12, rcx
    r12 = v20572;

    // 0x180c3f29b: mov r11, rdi
    r11 = v20498;

    // 0x180c3f29e: sub r11, r15
    r11 = v20598;

    // 0x180c3f2ab: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7570;

    // 0x180c3f2b2: xor rdx, r8
    rdx = v20608;

    // 0x180c3f2b9: mov rax, rdx
    rax = v20619;

    // 0x180c3f2c0: mov r14, rdx
    r14 = v20619;

    // 0x180c3f2f0: sub rdi, r9
    rdi = v20691;

    // 0x180c3f2f3: sub rdi, r10
    rdi = v20699;

    // 0x180c3f2f6: mov r8, qword ptr [rbp - 0x230]
    r8 = v7980;

    // 0x180c3f301: sub rdi, rcx
    rdi = v20707;

    // 0x180c3f318: add rbx, qword ptr [rbp - 0x10]
    rbx = v20739;

    // 0x180c3f31c: add rbx, rsi
    rbx = v20747;

    // 0x180c3f31f: add rbx, r15
    rbx = v20755;

    // 0x180c3f322: add rbx, rcx
    rbx = v20763;

    // 0x180c3f332: mov rcx, qword ptr [rbp - 0x240]
    rcx = v7973;

    // 0x180c3f33d: add rax, rdx
    rax = v20781;

    // 0x180c3f344: mov rax, qword ptr [rbp - 0x50]
    rax = v20032;

    // 0x180c3f348: or rax, r13
    rax = v20516;

    // 0x180c3f34b: mov rdx, rax
    rdx = v20816;

    // 0x180c3f34e: or rdx, r8
    rdx = v20715;

    // 0x180c3f351: mov r8, qword ptr [rbp - 0x30]
    r8 = v20439;

    // 0x180c3f355: or r8, r12
    r8 = v20583;

    // 0x180c3f358: or rdx, rcx
    rdx = v20789;

    // 0x180c3f35b: or rdx, r8
    rdx = v20834;

    // 0x180c3f365: mov rdi, qword ptr [rbp - 0x90]
    rdi = v19975;

    // 0x180c3f36c: mov rcx, rdi
    rcx = v20866;

    // 0x180c3f36f: or rcx, rdx
    rcx = v20868;

    // 0x180c3f37c: imul rdx, rcx
    rdx = v20877;

    // 0x180c3f38d: imul rsi, qword ptr [rbp - 0x300]
    rsi = v8688;

    // 0x180c3f3a6: add rdx, qword ptr [rbp - 0x318]
    rdx = t182;

    // 0x180c3f3ad: imul rdx, rcx
    rdx = v20910;

    // 0x180c3f3d0: add rsi, rdx
    rsi = t183;

    // 0x180c3f3da: or r8, rax
    r8 = v20816;

    // 0x180c3f3eb: mov rsi, qword ptr [rbp - 0x308]
    rsi = v8701;

    // 0x180c3f3f2: imul rcx, rsi
    rcx = t184;

    // 0x180c3f3f6: or r8, rdi
    r8 = v20866;

    // 0x180c3f3f9: imul r8, rsi
    r8 = v20968;

    // 0x180c3f40b: imul rdi, r8
    rdi = t185;

    // 0x180c3f40f: add rdi, rcx
    rdi = t186;

    // 0x180c3f419: imul rsi, rdx
    rsi = t187;

    // 0x180c3f41d: imul r8, rax
    r8 = t188;

    // 0x180c3f421: add r8, rsi
    r8 = t189;

    // 0x180c3f42b: mov rsi, qword ptr [rbp - 0x140]
    rsi = v8830;

    // 0x180c3f434: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v8774;

    // 0x180c3f43d: mov rcx, qword ptr [rbp - 0x238]
    rcx = v9145;

    // 0x180c3f44b: mov r12, rcx
    r12 = v21054;

    // 0x180c3f44e: mov rdx, rsi
    rdx = v21039;

    // 0x180c3f454: mov rcx, rdi
    rcx = v21043;

    // 0x180c3f468: mov r15, qword ptr [rbp - 0x210]
    r15 = v8776;

    // 0x180c3f472: mov r8, qword ptr [rbp - 0x148]
    r8 = v8791;

    // 0x180c3f47c: mov r10, qword ptr [rbp - 0x178]
    r10 = v8804;

    // 0x180c3f496: mov rsi, r9
    rsi = v21158;

    // 0x180c3f499: mov rbx, r9
    rbx = v21158;

    // 0x180c3f49c: sub rsi, rax
    rsi = v21166;

    // 0x180c3f4a3: mov r9, qword ptr [rbp - 0x218]
    r9 = v8817;

    // 0x180c3f4b5: mov r13, rbx
    r13 = v21168;

    // 0x180c3f4b8: sub rsi, rax
    rsi = v21200;

    // 0x180c3f4d5: mov rbx, qword ptr [rbp - 0x220]
    rbx = v8770;

    // 0x180c3f4e0: add rdi, rcx
    rdi = v21265;

    // 0x180c3f4e9: mov r8, r10
    r8 = v21285;

    // 0x180c3f4ec: add r8, rcx
    r8 = v21301;

    // 0x180c3f4ef: sub rdx, rax
    rdx = v21293;

    // 0x180c3f4f5: sub r8, rax
    r8 = v21303;

    // 0x180c3f4fb: add rax, r11
    rax = v21198;

    // 0x180c3f505: mov r14, rdx
    r14 = v21319;

    // 0x180c3f508: sub rdx, rax
    rdx = v21319;

    // 0x180c3f50b: sub r8, rax
    r8 = v21335;

    // 0x180c3f50e: sub rdi, rax
    rdi = v21351;

    // 0x180c3f51e: mov rcx, r8
    rcx = v21371;

    // 0x180c3f521: mov rdx, r8
    rdx = v21371;

    // 0x180c3f535: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v10323;

    // 0x180c3f53e: add rax, rdi
    rax = v21419;

    // 0x180c3f541: sub rax, rsi
    rax = v21451;

    // 0x180c3f544: mov r15, rdi
    r15 = v21419;

    // 0x180c3f547: sub r15, rsi
    r15 = v21467;

    // 0x180c3f55a: mov r9, rax
    r9 = v21459;

    // 0x180c3f55d: sub r9, rsi
    r9 = v21499;

    // 0x180c3f560: mov r10, r9
    r10 = v21501;

    // 0x180c3f571: lea rcx, [rax + rsi]
    rcx = v21459;

    // 0x180c3f57c: mov r9, rcx
    r9 = v21530;

    // 0x180c3f589: mov r12, r13
    r12 = v21202;

    // 0x180c3f599: mov rbx, qword ptr [rbp - 0x20]
    rbx = v21170;

    // 0x180c3f5a0: mov rcx, qword ptr [rbp - 0x128]
    rcx = v21204;

    // 0x180c3f5aa: mov r11, qword ptr [rbp - 0x10]
    r11 = v21223;

    // 0x180c3f5bf: mov r8, qword ptr [rbp - 0x148]
    r8 = v21363;

    // 0x180c3f5d7: mov rdx, rax
    rdx = v21459;

    // 0x180c3f619: mov rcx, r8
    rcx = v21628;

    // 0x180c3f61c: mov r8, qword ptr [rbp - 0x148]
    r8 = v21635;

    // 0x180c3f649: mov rdx, qword ptr [rbp - 0x140]
    rdx = v21077;

    // 0x180c3f658: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v21608;

    // 0x180c3f675: mov rsi, qword ptr [rbp - 0x178]
    rsi = v21540;

    // 0x180c3f6ae: or rax, rsi
    rax = v21913;

    // 0x180c3f6cd: mov rax, qword ptr [rbp - 0x130]
    rax = v21020;

    // 0x180c3f6d4: add rdx, rax
    rdx = t190;

    // 0x180c3f6d7: add rcx, rax
    rcx = t191;

    // 0x180c3f6e2: mov rax, qword ptr [rbp - 0x1b0]
    rax = v20993;

    // 0x180c3f6e9: add rax, rdx
    rax = v22056;

    // 0x180c3f6ec: sub rcx, rdx
    rcx = v22044;

    // 0x180c3f6f7: add rcx, rax
    rcx = v22058;

    // 0x180c3f6fa: mov rax, qword ptr [rbp - 0xf8]
    rax = v7570;

    // 0x180c3f733: mov rax, qword ptr [rbp - 0x200]
    rax = v13516;

    // 0x180c3f742: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v20848;

    // 0x180c3f74d: or r9, rax
    r9 = v22136;

    // 0x180c3f750: or r9, rdx
    r9 = v22123;

    // 0x180c3f753: mov rdx, qword ptr [rbp - 0x330]
    rdx = v8714;

    // 0x180c3f75a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v19411;

    // 0x180c3f761: sub rdx, rdi
    rdx = v22163;

    // 0x180c3f768: add rsi, qword ptr [rbp - 0x2f8]
    rsi = v13737;

    // 0x180c3f776: mov edx, dword ptr [rbp - 0x1ec]
    rdx = t192;

    // 0x180c3f77c: and dl, byte ptr [rbp - 1]
    rdx = t193;

    // 0x180c3f77f: mov rsi, qword ptr [rbp - 0x2b0]
    rsi = v13838;

    // 0x180c3f786: and dl, sil
    rdx = t194;

    // 0x180c3f789: mov ebx, edx
    rbx = t195;

    // 0x180c3f78d: mov r8, qword ptr [rbp - 0x208]
    r8 = v8533;

    // 0x180c3f797: mov r10, qword ptr [rbp - 0x158]
    r10 = v7122;

    // 0x180c3f7ba: mov ebx, dword ptr [rbp - 0x1f0]
    rbx = t196;

    // 0x180c3f7db: mov edx, dword ptr [rbp - 0x34]
    rdx = t197;

    // 0x180c3f7de: and dl, byte ptr [rbp - 0x138]
    rdx = t198;

    // 0x180c3f7e4: and dl, r8b
    rdx = t199;

    // 0x180c3f7ea: mov r8, qword ptr [rbp - 0x78]
    r8 = v20084;

    // 0x180c3f7fa: or r8, rax
    r8 = v22136;

    // 0x180c3f80b: mov rax, r8
    rax = v22362;

    // 0x180c3f81b: add rdx, rsi
    rdx = v22371;

    // 0x180c3f81e: add r9, rdi
    r9 = v22165;

    // 0x180c3f82b: add rax, rsi
    rax = v22400;

    // 0x180c3f838: adc rsi, rdx
    rsi = v22410;

    // 0x180c3f842: mov r8, qword ptr [rbp - 0xf0]
    r8 = v14512;

    // 0x180c3f849: mov r10, qword ptr [rbp - 0x150]
    r10 = v19530;

    // 0x180c3f854: mov rdx, qword ptr [rbp - 0x340]
    rdx = v8740;

    // 0x180c3f85f: mov r8, qword ptr [rbp - 0x348]
    r8 = v8727;

    // 0x180c3f874: add rdx, r8
    rdx = v22441;

    // 0x180c3f877: add rdx, rsi
    rdx = v22435;

    // 0x180c3f87a: mov r10, qword ptr [rbp - 0x18]
    r10 = v20572;

    // 0x180c3f87e: or r10, qword ptr [rbp - 0x98]
    r10 = v20516;

    // 0x180c3f885: mov r11, qword ptr [rbp - 0x350]
    r11 = v8753;

    // 0x180c3f8ac: add rsi, r11
    rsi = v22486;

    // 0x180c3f8af: sub r8, r11
    r8 = t200;

    // 0x180c3f8b2: mov r11, qword ptr [rbp - 0x1d8]
    r11 = v8774;

    // 0x180c3f8b9: mov rax, qword ptr [rbp - 0x220]
    rax = v8770;

    // 0x180c3f8c3: mov r10, qword ptr [rbp - 0x338]
    r10 = v9127;

    // 0x180c3f8ca: mov r14, qword ptr [rbp - 0x238]
    r14 = v21063;

    // 0x180c3f8d5: mov rbx, r11
    rbx = v22524;

    // 0x180c3f8d8: mov r13, r11
    r13 = v22524;

    // 0x180c3f8f2: lea r15, [rbx + r14]
    r15 = v22561;

    // 0x180c3f8f6: mov r12, r15
    r12 = v22563;

    // 0x180c3f932: mov r12, qword ptr [rbp - 0x2b8]
    r12 = v6062;

    // 0x180c3f939: mov rbx, qword ptr [rbp - 0x48]
    rbx = v20795;

    // 0x180c3f941: mov rbx, qword ptr [rbp - 0x368]
    rbx = v8227;

    // 0x180c3f94d: mov rbx, qword ptr [rbp - 0x1d0]
    rbx = v20893;

    // 0x180c3f959: mov rbx, qword ptr [rbp - 0x1c8]
    rbx = v20938;

    // 0x180c3f96d: mov rcx, qword ptr [rbp - 0x360]
    rcx = v8307;

    // 0x180c3f984: mov rcx, qword ptr [rbp - 0x358]
    rcx = v8349;

    // 0x180c3f993: mov rax, qword ptr [rbp - 0xf8]
    rax = v22179;

    // 0x180c3f9a2: mov rax, qword ptr [rbp - 0xd0]
    rax = v22445;

    // 0x180c3f9c0: or r10, r11
    r10 = v22603;

    // 0x180c3f9df: add rax, r8
    rax = t201;

    // 0x180c3f9e2: add rcx, r8
    rcx = t202;

    // 0x180c3f9e5: mov r15, qword ptr [rbp - 0x230]
    r15 = v7980;

    // 0x180c3f9f0: add rsi, rax
    rsi = v22504;

    // 0x180c3f9f3: sub rcx, rax
    rcx = v22832;

    // 0x180c3f9f6: mov r13, qword ptr [rbp - 0x240]
    r13 = v7973;

    // 0x180c3fa01: add rcx, rsi
    rcx = v22846;

    // 0x180c3fa0c: mov r9, qword ptr [rbp - 0x228]
    r9 = v8269;

    // 0x180c3fa13: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v20390;

    // 0x180c3fa1a: add rcx, r9
    rcx = t203;

    // 0x180c3fa27: add rax, rcx
    rax = t204;

    // 0x180c3fa34: mov r14, qword ptr [rbp - 0x90]
    r14 = v19975;

    // 0x180c3fa3b: imul r8, r14
    r8 = v22909;

    // 0x180c3fa3f: mov rcx, r8
    rcx = v22913;

    // 0x180c3fa42: mov rbx, qword ptr [rbp - 0x248]
    rbx = v8675;

    // 0x180c3fa5e: sub r8, rdi
    r8 = v22913;

    // 0x180c3fa61: mov rsi, r8
    rsi = v22943;

    // 0x180c3fa67: add rsi, qword ptr [rbp - 0xa8]
    rsi = v22953;

    // 0x180c3fa6e: add rax, r8
    rax = t205;

    // 0x180c3fa71: mov r11, qword ptr [rbp - 0x30]
    r11 = v20439;

    // 0x180c3fa79: sub rsi, rax
    rsi = v22961;

    // 0x180c3fa89: add r8, qword ptr [rbp - 0x28]
    r8 = t206;

    // 0x180c3fa8d: mov r10, qword ptr [rbp - 0x98]
    r10 = v20516;

    // 0x180c3fa98: sub r8, rax
    r8 = v23001;

    // 0x180c3fa9b: sub r8, rdx
    r8 = v23015;

    // 0x180c3faa8: add rsi, r8
    rsi = t207;

    // 0x180c3faab: add rax, rdi
    rax = v22939;

    // 0x180c3fab3: sub rcx, rax
    rcx = v22921;

    // 0x180c3fab6: sub rcx, rdx
    rcx = v23053;

    // 0x180c3fab9: sub rcx, rsi
    rcx = v23061;

    // 0x180c3facd: sub rcx, rdi
    rcx = v23069;

    // 0x180c3fae7: imul rcx, r14
    rcx = v23109;

    // 0x180c3faee: add rcx, rax
    rcx = v23115;

    // 0x180c3faf1: add rcx, rdx
    rcx = v23123;

    // 0x180c3faf4: add rcx, rsi
    rcx = v23131;

    // 0x180c3faf7: add rcx, rdi
    rcx = v23139;

    // 0x180c3fb0b: mov rcx, r13
    rcx = v22862;

    // 0x180c3fb0e: add rax, r8
    rax = v23157;

    // 0x180c3fb2b: imul r15, r14
    r15 = v23194;

    // 0x180c3fb2f: mov r13, r14
    r13 = v22911;

    // 0x180c3fb3f: imul r14, qword ptr [rbp - 0x50]
    r14 = 0x0;

    // 0x180c3fb44: sub r15, r14
    r15 = v23202;

    // 0x180c3fb54: imul rbx, r11
    rbx = 0x0;

    // 0x180c3fb77: sub r15, rbx
    r15 = v23222;

    // 0x180c3fb87: imul rdx, r10
    rdx = 0x0;

    // 0x180c3fb8b: mov r8, r10
    r8 = v23009;

    // 0x180c3fba6: add r10, r8
    r10 = v23294;

    // 0x180c3fba9: mov rax, qword ptr [rbp - 0x230]
    rax = v7980;

    // 0x180c3fbb4: sub r8, r10
    r8 = v23290;

    // 0x180c3fbc1: add r11, r8
    r11 = v23318;

    // 0x180c3fbc4: add r10, rdi
    r10 = v23246;

    // 0x180c3fbc7: add r10, r9
    r10 = v23288;

    // 0x180c3fbce: add r10, r11
    r10 = v23336;

    // 0x180c3fbd9: mov r11, qword ptr [rbp - 0x248]
    r11 = v8675;

    // 0x180c3fbe0: lea rdi, [r11 + rsi]
    rdi = v23367;

    // 0x180c3fbf1: imul r8, rax
    r8 = 0x0;

    // 0x180c3fbf5: add rsi, r8
    rsi = v23381;

    // 0x180c3fbf8: mov r9, qword ptr [rbp - 0x58]
    r9 = v20673;

    // 0x180c3fbfc: sub r9, rsi
    r9 = v23393;

    // 0x1803e6e99: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x6e;
    *(uint64_t*)0x7fff001fee38 = 0x1803e6e9e;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t208;
    *(uint8_t*)0x7fff001fee4e = t209;
    *(uint8_t*)0x7fff001fee4d = t210;
    *(uint8_t*)0x7fff001fee4c = t211;
    *(uint8_t*)0x7fff001fee4b = t212;
    *(uint8_t*)0x7fff001fee4a = t213;
    *(uint8_t*)0x7fff001fee49 = t214;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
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
    *(uint8_t*)0x7fff001fee7f = t215;
    *(uint8_t*)0x7fff001fee7e = t216;
    *(uint8_t*)0x7fff001fee7d = t217;
    *(uint8_t*)0x7fff001fee7c = t218;
    *(uint8_t*)0x7fff001fee7b = t219;
    *(uint8_t*)0x7fff001fee7a = t220;
    *(uint8_t*)0x7fff001fee79 = t221;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t222;
    *(uint8_t*)0x7fff001fee26 = t223;
    *(uint8_t*)0x7fff001fee25 = t224;
    *(uint8_t*)0x7fff001fee24 = t225;
    *(uint8_t*)0x7fff001fee23 = t226;
    *(uint8_t*)0x7fff001fee22 = t227;
    *(uint8_t*)0x7fff001fee21 = t228;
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
    *(uint8_t*)0x7fff001feebf = t229;
    *(uint8_t*)0x7fff001feebe = t230;
    *(uint8_t*)0x7fff001feebd = t231;
    *(uint8_t*)0x7fff001feebc = t232;
    *(uint8_t*)0x7fff001feebb = t233;
    *(uint8_t*)0x7fff001feeba = t234;
    *(uint8_t*)0x7fff001feeb9 = t235;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t236;
    *(uint8_t*)0x7fff001feec6 = t237;
    *(uint8_t*)0x7fff001feec5 = t238;
    *(uint8_t*)0x7fff001feec4 = t239;
    *(uint8_t*)0x7fff001feec3 = t240;
    *(uint8_t*)0x7fff001feec2 = t241;
    *(uint8_t*)0x7fff001feec1 = t242;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t243;
    *(uint8_t*)0x7fff001feee6 = t244;
    *(uint8_t*)0x7fff001feee5 = t245;
    *(uint8_t*)0x7fff001feee4 = t246;
    *(uint8_t*)0x7fff001feee3 = t247;
    *(uint8_t*)0x7fff001feee2 = t248;
    *(uint8_t*)0x7fff001feee1 = t249;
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
    *(uint8_t*)0x7fff001feeff = t250;
    *(uint8_t*)0x7fff001feefe = t251;
    *(uint8_t*)0x7fff001feefd = t252;
    *(uint8_t*)0x7fff001feefc = t253;
    *(uint8_t*)0x7fff001feefb = t254;
    *(uint8_t*)0x7fff001feefa = t255;
    *(uint8_t*)0x7fff001feef9 = t256;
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
    *(uint8_t*)0x7fff001fef0f = t257;
    *(uint8_t*)0x7fff001fef0e = t258;
    *(uint8_t*)0x7fff001fef0d = t259;
    *(uint8_t*)0x7fff001fef0c = t260;
    *(uint8_t*)0x7fff001fef0b = t261;
    *(uint8_t*)0x7fff001fef0a = t262;
    *(uint8_t*)0x7fff001fef09 = t263;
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
    *(uint8_t*)0x7fff001fef37 = t264;
    *(uint8_t*)0x7fff001fef36 = t265;
    *(uint8_t*)0x7fff001fef35 = t266;
    *(uint8_t*)0x7fff001fef34 = t267;
    *(uint8_t*)0x7fff001fef33 = t268;
    *(uint8_t*)0x7fff001fef32 = t269;
    *(uint8_t*)0x7fff001fef31 = t270;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t271;
    *(uint8_t*)0x7fff001fef66 = t272;
    *(uint8_t*)0x7fff001fef65 = t273;
    *(uint8_t*)0x7fff001fef64 = t274;
    *(uint8_t*)0x7fff001fef63 = t275;
    *(uint8_t*)0x7fff001fef62 = t276;
    *(uint8_t*)0x7fff001fef61 = t277;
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
    *(uint8_t*)0x7fff001fef7f = t278;
    *(uint8_t*)0x7fff001fef7e = t279;
    *(uint8_t*)0x7fff001fef7d = t280;
    *(uint8_t*)0x7fff001fef7c = t281;
    *(uint8_t*)0x7fff001fef7b = t282;
    *(uint8_t*)0x7fff001fef7a = t283;
    *(uint8_t*)0x7fff001fef79 = t284;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t285;
    *(uint8_t*)0x7fff001fefbe = t286;
    *(uint8_t*)0x7fff001fefbd = t287;
    *(uint8_t*)0x7fff001fefbc = t288;
    *(uint8_t*)0x7fff001fefbb = t289;
    *(uint8_t*)0x7fff001fefba = t290;
    *(uint8_t*)0x7fff001fefb9 = t291;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e6ea8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800ef90e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800ef91c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1800ef92e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1800ef940: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1800ef955: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18095cf18: push rbp
    *(uint8_t*)0x7fff001fee37 = t285;
    *(uint8_t*)0x7fff001fee36 = t286;
    *(uint8_t*)0x7fff001fee35 = t287;
    *(uint8_t*)0x7fff001fee34 = t288;
    *(uint8_t*)0x7fff001fee33 = t289;
    *(uint8_t*)0x7fff001fee32 = t290;
    *(uint8_t*)0x7fff001fee31 = t291;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18095cf27: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc3 = 0xe8;
    *(uint8_t*)0x7fff001fedc2 = 0x40;
    *(uint8_t*)0x7fff001fedc1 = 0x8;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x18095cf35: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v2846;

    // 0x18095cf44: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t292;
    *(uint8_t*)0x7fff001fed0e = t293;
    *(uint8_t*)0x7fff001fed0d = t294;
    *(uint8_t*)0x7fff001fed0c = t295;
    *(uint8_t*)0x7fff001fed0b = t296;
    *(uint8_t*)0x7fff001fed0a = t297;
    *(uint8_t*)0x7fff001fed09 = t298;
    *(uint64_t*)0x7fff001fed08 = v2859;

    // 0x18095cf86: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xd977735ba6dab2ca;

    // 0x18095cf8d: mov dword ptr [rbp - 8], edi
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x18095cf9c: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xfce4cb2d5f73e9b8;

    // 0x18095cfa2: mov dword ptr [rbp - 0x24], ebx
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x18095cfaf: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xfce4cb2d5f73e9b7;

    // 0x18095cfba: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v2975;

    // 0x18095cfcb: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x18095cfda: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3020;

    // 0x18095cfe9: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = v2471;
    *(uint8_t*)0x7fff001fee2d = v2471;

    // 0x18095cff4: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3039;

    // 0x18095d003: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3052;

    // 0x18095d012: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3065;

    // 0x18095d01e: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3078;

    // 0x18095d02d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3091;

    // 0x18095d03c: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3104;

    // 0x18095d04b: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3117;

    // 0x18095d05a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3130;

    // 0x18095d08d: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2872;

    // 0x18095d0fa: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3320;

    // 0x18095d14a: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3415;

    // 0x18095d198: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe92c2a9395877b16;

    // 0x18095d19e: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3523;

    // 0x18095d1af: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3540;

    // 0x18095d1c4: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t299;
    *(uint8_t*)0x7fff001fed56 = t300;
    *(uint8_t*)0x7fff001fed55 = t301;
    *(uint8_t*)0x7fff001fed54 = t302;
    *(uint8_t*)0x7fff001fed53 = t303;
    *(uint8_t*)0x7fff001fed52 = t304;
    *(uint8_t*)0x7fff001fed51 = t305;
    *(uint64_t*)0x7fff001fed50 = v2844;

    // 0x18095d1d2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t306;
    *(uint8_t*)0x7fff001fed86 = t307;
    *(uint8_t*)0x7fff001fed85 = t308;
    *(uint8_t*)0x7fff001fed84 = t309;
    *(uint8_t*)0x7fff001fed83 = t310;
    *(uint8_t*)0x7fff001fed82 = t311;
    *(uint8_t*)0x7fff001fed81 = t312;
    *(uint64_t*)0x7fff001fed80 = v3593;

    // 0x18095d2de: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t313;
    *(uint8_t*)0x7fff001fed96 = t314;
    *(uint8_t*)0x7fff001fed95 = t315;
    *(uint8_t*)0x7fff001fed94 = t316;
    *(uint8_t*)0x7fff001fed93 = t317;
    *(uint8_t*)0x7fff001fed92 = t318;
    *(uint8_t*)0x7fff001fed91 = t319;
    *(uint64_t*)0x7fff001fed90 = v3902;

    // 0x18095d329: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5a5e8ba509ba25d;

    // 0x18095d339: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4013;

    // 0x18095d375: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v4090;

    // 0x18095d38e: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4118;

    // 0x18095d424: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x7e;

    // 0x18095d42e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4307;

    // 0x18095d445: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb9edb283d5c95b37;

    // 0x18095d44b: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4353;

    // 0x18095d496: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb1e8cd673e48fc84;

    // 0x18095d4ae: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v4368;

    // 0x18095d4ef: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xedf688726be7a2c7;

    // 0x18095d4f8: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x18095d537: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v4627;

    // 0x18095d5ba: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4799;

    // 0x18095d5d2: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v4817;

    // 0x18095d5e6: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4857;

    // 0x18095d5ee: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4870;

    // 0x18095d602: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x76a60a274b036e24;

    // 0x18095d647: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9db5a2329fda257b;

    // 0x18095d64f: mov dword ptr [rbp - 0x5c], edx
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x18095d699: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x71a03fdc0a60d391;

    // 0x18095d6da: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v5164;

    // 0x18095d764: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5332;

    // 0x18095d77c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x51ee719db3531fba;

    // 0x18095d7c1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6ee339bb20fb382;

    // 0x18095d7c9: mov dword ptr [rbp - 0x54], edx
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x18095d82c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x990a4fa8d4fa7f63;

    // 0x18095d8ac: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5723;

    // 0x18095d8b3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5747;

    // 0x18095d9b3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v6064;

    // 0x18095d9b7: mov qword ptr [r12 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v5871;

    // 0x18095d9de: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v6100;

    // 0x18095d9e6: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v6113;

    // 0x18095da62: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6275;

    // 0x18095dac4: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v6349;

    // 0x18095dacc: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v6362;

    // 0x18095daff: mov qword ptr [r12 + 0x190], rdi
    *(uint8_t*)0x7fff001fefd7 = t320;
    *(uint8_t*)0x7fff001fefd6 = t321;
    *(uint8_t*)0x7fff001fefd5 = t322;
    *(uint8_t*)0x7fff001fefd4 = t323;
    *(uint8_t*)0x7fff001fefd3 = t324;
    *(uint8_t*)0x7fff001fefd2 = t325;
    *(uint8_t*)0x7fff001fefd1 = t326;
    *(uint64_t*)0x7fff001fefd0 = v6445;

    // 0x18095dbb5: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6633;

    // 0x18095dc0d: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6722;

    // 0x18095dc4d: mov qword ptr [r12 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = 0xa8;
    *(uint8_t*)0x7fff001fefee = 0xdc;
    *(uint8_t*)0x7fff001fefed = 0xea;
    *(uint8_t*)0x7fff001fefec = 0xb4;
    *(uint8_t*)0x7fff001fefeb = 0x99;
    *(uint8_t*)0x7fff001fefea = 0xda;
    *(uint8_t*)0x7fff001fefe9 = 0x74;
    *(uint64_t*)0x7fff001fefe8 = v6795;

    // 0x18095dc69: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x8a;
    *(uint8_t*)0x7fff001feff6 = 0x3c;
    *(uint8_t*)0x7fff001feff5 = 0xe;
    *(uint8_t*)0x7fff001feff4 = 0xe5;
    *(uint8_t*)0x7fff001feff3 = 0x8b;
    *(uint8_t*)0x7fff001feff2 = 0x86;
    *(uint8_t*)0x7fff001feff1 = 0xfc;
    *(uint64_t*)0x7fff001feff0 = v6824;

    // 0x180c3ca42: push rbp
    *(uint8_t*)0x7fff001fee37 = t327;
    *(uint8_t*)0x7fff001fee36 = t328;
    *(uint8_t*)0x7fff001fee35 = t329;
    *(uint8_t*)0x7fff001fee34 = t330;
    *(uint8_t*)0x7fff001fee33 = t331;
    *(uint8_t*)0x7fff001fee32 = t332;
    *(uint8_t*)0x7fff001fee31 = t333;
    *(uint64_t*)0x7fff001fee30 = v7063;

    // 0x180c3ca5a: mov qword ptr [rbp - 0x2b8], r12
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x7f;
    *(uint8_t*)0x7fff001feb7c = 0xff;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x1f;
    *(uint8_t*)0x7fff001feb79 = 0xee;
    *(uint64_t*)0x7fff001feb78 = v6062;

    // 0x180c3ca6d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x5090532483f62818;

    // 0x180c3ca76: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7122;

    // 0x180c3caa5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7166;

    // 0x180c3caba: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9eddf325d4bd0375;

    // 0x180c3caf3: mov ecx, eax
    *(bytes<0>*)<sym> = t334;

    // 0x180c3cb1c: mov ecx, eax
    *(bytes<0>*)<sym> = t335;

    // 0x180c3cb39: mov qword ptr [rbp - 0x310], rdx
    *(uint8_t*)0x7fff001feb27 = t336;
    *(uint8_t*)0x7fff001feb26 = t337;
    *(uint8_t*)0x7fff001feb25 = t338;
    *(uint8_t*)0x7fff001feb24 = t339;
    *(uint8_t*)0x7fff001feb23 = t340;
    *(uint8_t*)0x7fff001feb22 = t341;
    *(uint8_t*)0x7fff001feb21 = t342;
    *(uint64_t*)0x7fff001feb20 = v7090;

    // 0x180c3cb57: mov byte ptr [rbp - 0x5b], r14b
    *(uint8_t*)0x7fff001fedd5 = 0x14;

    // 0x180c3cb5e: mov ecx, eax
    *(bytes<0>*)<sym> = t343;

    // 0x180c3cb8e: mov ecx, eax
    *(bytes<0>*)<sym> = t344;

    // 0x180c3cb96: mov qword ptr [rbp - 0x328], rsi
    *(uint8_t*)0x7fff001feb0f = t345;
    *(uint8_t*)0x7fff001feb0e = t346;
    *(uint8_t*)0x7fff001feb0d = t347;
    *(uint8_t*)0x7fff001feb0c = t348;
    *(uint8_t*)0x7fff001feb0b = t349;
    *(uint8_t*)0x7fff001feb0a = t350;
    *(uint8_t*)0x7fff001feb09 = t351;
    *(uint64_t*)0x7fff001feb08 = v7322;

    // 0x180c3cbbc: mov dword ptr [rbp - 0x1ec], eax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = t352;
    *(uint32_t*)0x7fff001fec44 = t353;

    // 0x180c3cbcf: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t354;
    *(uint8_t*)0x7fff001fee26 = t355;
    *(uint8_t*)0x7fff001fee25 = t356;
    *(uint8_t*)0x7fff001fee24 = t357;
    *(uint8_t*)0x7fff001fee23 = t358;
    *(uint8_t*)0x7fff001fee22 = t359;
    *(uint8_t*)0x7fff001fee21 = t360;
    *(uint64_t*)0x7fff001fee20 = v7523;

    // 0x180c3cbd3: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t361;
    *(uint8_t*)0x7fff001fee2f = t361;

    // 0x180c3cbe9: mov dword ptr [rbp - 0x1f0], eax
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = t362;
    *(uint32_t*)0x7fff001fec40 = t363;

    // 0x180c3cc12: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v7092;

    // 0x180c3cc81: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa17e59dbf81b0038;

    // 0x180c3cc88: mov dword ptr [rbp - 0x29c], r10d
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint32_t*)0x7fff001feb94 = 0x0;

    // 0x180c3cc9c: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v7570;

    // 0x180c3ccb8: mov byte ptr [rbp - 0x5a], dl
    *(uint8_t*)0x7fff001fedd6 = 0x84;

    // 0x180c3cccd: mov qword ptr [rbp - 0x320], rsi
    *(uint8_t*)0x7fff001feb17 = 0xd3;
    *(uint8_t*)0x7fff001feb16 = 0x68;
    *(uint8_t*)0x7fff001feb15 = 0x3c;
    *(uint8_t*)0x7fff001feb14 = 0x29;
    *(uint8_t*)0x7fff001feb13 = 0x2;
    *(uint8_t*)0x7fff001feb12 = 0xc1;
    *(uint8_t*)0x7fff001feb11 = 0x7a;
    *(uint64_t*)0x7fff001feb10 = v7706;

    // 0x180c3ccde: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2c366c47bad74248;

    // 0x180c3cce4: mov byte ptr [rbp - 0x5c], dl
    *(uint8_t*)0x7fff001fedd4 = 0x0;

    // 0x180c3cd2d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe692614d50c047de;

    // 0x180c3cd33: mov dword ptr [rbp - 0x298], edx
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint32_t*)0x7fff001feb98 = 0x0;

    // 0x180c3cd4b: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v7973;

    // 0x180c3cd58: mov qword ptr [rbp - 0x230], r9
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v7980;

    // 0x180c3cd78: movzx edi, r9b
    *(bytes<0>*)<sym> = t364;
    *(bytes<0>*)<sym> = t365;

    // 0x180c3cdc0: movzx eax, cl
    *(bytes<0>*)<sym> = t366;
    *(bytes<0>*)<sym> = t367;

    // 0x180c3ce5b: mov qword ptr [rbp - 0x368], rsi
    *(uint8_t*)0x7fff001feacf = t368;
    *(uint8_t*)0x7fff001feace = t369;
    *(uint8_t*)0x7fff001feacd = t370;
    *(uint8_t*)0x7fff001feacc = t371;
    *(uint8_t*)0x7fff001feacb = t372;
    *(uint8_t*)0x7fff001feaca = t373;
    *(uint8_t*)0x7fff001feac9 = t374;
    *(uint64_t*)0x7fff001feac8 = v8227;

    // 0x180c3ce83: mov qword ptr [rbp - 0x228], r9
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x1;
    *(uint8_t*)0x7fff001fec0b = 0x7f;
    *(uint8_t*)0x7fff001fec0a = 0xff;
    *(uint8_t*)0x7fff001fec09 = 0xb6;
    *(uint64_t*)0x7fff001fec08 = v8269;

    // 0x180c3ce9c: mov qword ptr [rbp - 0x318], rsi
    *(uint8_t*)0x7fff001feb1f = t375;
    *(uint8_t*)0x7fff001feb1e = t376;
    *(uint8_t*)0x7fff001feb1d = t377;
    *(uint8_t*)0x7fff001feb1c = t378;
    *(uint8_t*)0x7fff001feb1b = t379;
    *(uint8_t*)0x7fff001feb1a = t380;
    *(uint8_t*)0x7fff001feb19 = t381;
    *(uint64_t*)0x7fff001feb18 = v8288;

    // 0x180c3ceab: mov qword ptr [rbp - 0x360], r10
    *(uint8_t*)0x7fff001fead7 = t382;
    *(uint8_t*)0x7fff001fead6 = t383;
    *(uint8_t*)0x7fff001fead5 = t384;
    *(uint8_t*)0x7fff001fead4 = t385;
    *(uint8_t*)0x7fff001fead3 = t386;
    *(uint8_t*)0x7fff001fead2 = t387;
    *(uint8_t*)0x7fff001fead1 = t388;
    *(uint64_t*)0x7fff001fead0 = v8307;

    // 0x180c3ced7: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = t389;
    *(uint8_t*)0x7fff001feade = t390;
    *(uint8_t*)0x7fff001feadd = t391;
    *(uint8_t*)0x7fff001feadc = t392;
    *(uint8_t*)0x7fff001feadb = t393;
    *(uint8_t*)0x7fff001feada = t394;
    *(uint8_t*)0x7fff001fead9 = t395;
    *(uint64_t*)0x7fff001fead8 = v8349;

    // 0x180c3cee2: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v8364;

    // 0x180c3ceee: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v8383;

    // 0x180c3cf17: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t396;
    *(uint8_t*)0x7fff001fedae = t397;
    *(uint8_t*)0x7fff001fedad = t398;
    *(uint8_t*)0x7fff001fedac = t399;
    *(uint8_t*)0x7fff001fedab = t400;
    *(uint8_t*)0x7fff001fedaa = t401;
    *(uint8_t*)0x7fff001feda9 = t402;
    *(uint64_t*)0x7fff001feda8 = v8414;

    // 0x180c3cf2f: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t403;
    *(uint8_t*)0x7fff001fed9e = t404;
    *(uint8_t*)0x7fff001fed9d = t405;
    *(uint8_t*)0x7fff001fed9c = t406;
    *(uint8_t*)0x7fff001fed9b = t407;
    *(uint8_t*)0x7fff001fed9a = t408;
    *(uint8_t*)0x7fff001fed99 = t409;
    *(uint64_t*)0x7fff001fed98 = v8443;

    // 0x180c3cf36: cmp r10, r12
    *(bytes<0>*)<sym> = t410;

    // 0x180c3cf39: adc r11d, 0
    *(bytes<0>*)<sym> = t411;

    // 0x180c3cf67: cmp rax, rbx
    *(bytes<0>*)<sym> = 0xfb2792fd512aa59e;

    // 0x180c3cf6d: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v8533;

    // 0x180c3cf7a: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t412;
    *(uint8_t*)0x7fff001fedf6 = t413;
    *(uint8_t*)0x7fff001fedf5 = t414;
    *(uint8_t*)0x7fff001fedf4 = t415;
    *(uint8_t*)0x7fff001fedf3 = t416;
    *(uint8_t*)0x7fff001fedf2 = t417;
    *(uint8_t*)0x7fff001fedf1 = t418;
    *(uint64_t*)0x7fff001fedf0 = v8548;

    // 0x180c3cfa6: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t419;
    *(uint8_t*)0x7fff001fed46 = t420;
    *(uint8_t*)0x7fff001fed45 = t421;
    *(uint8_t*)0x7fff001fed44 = t422;
    *(uint8_t*)0x7fff001fed43 = t423;
    *(uint8_t*)0x7fff001fed42 = t424;
    *(uint8_t*)0x7fff001fed41 = t425;
    *(uint64_t*)0x7fff001fed40 = v8408;

    // 0x180c3cfd8: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x3a;
    *(uint8_t*)0x7fff001febee = 0x34;
    *(uint8_t*)0x7fff001febed = 0xe5;
    *(uint8_t*)0x7fff001febec = 0xdb;
    *(uint8_t*)0x7fff001febeb = 0x63;
    *(uint8_t*)0x7fff001febea = 0x89;
    *(uint8_t*)0x7fff001febe9 = 0xfa;
    *(uint64_t*)0x7fff001febe8 = v8675;

    // 0x180c3cfe3: mov qword ptr [rbp - 0x300], rdx
    *(uint8_t*)0x7fff001feb37 = t426;
    *(uint8_t*)0x7fff001feb36 = t427;
    *(uint8_t*)0x7fff001feb35 = t428;
    *(uint8_t*)0x7fff001feb34 = t429;
    *(uint8_t*)0x7fff001feb33 = t430;
    *(uint8_t*)0x7fff001feb32 = t431;
    *(uint8_t*)0x7fff001feb31 = t432;
    *(uint64_t*)0x7fff001feb30 = v8688;

    // 0x180c3cff1: mov qword ptr [rbp - 0x308], rdx
    *(uint8_t*)0x7fff001feb2f = t433;
    *(uint8_t*)0x7fff001feb2e = t434;
    *(uint8_t*)0x7fff001feb2d = t435;
    *(uint8_t*)0x7fff001feb2c = t436;
    *(uint8_t*)0x7fff001feb2b = t437;
    *(uint8_t*)0x7fff001feb2a = t438;
    *(uint8_t*)0x7fff001feb29 = t439;
    *(uint64_t*)0x7fff001feb28 = v8701;

    // 0x180c3cfff: mov qword ptr [rbp - 0x330], rdx
    *(uint8_t*)0x7fff001feb07 = t440;
    *(uint8_t*)0x7fff001feb06 = t441;
    *(uint8_t*)0x7fff001feb05 = t442;
    *(uint8_t*)0x7fff001feb04 = t443;
    *(uint8_t*)0x7fff001feb03 = t444;
    *(uint8_t*)0x7fff001feb02 = t445;
    *(uint8_t*)0x7fff001feb01 = t446;
    *(uint64_t*)0x7fff001feb00 = v8714;

    // 0x180c3d00d: mov qword ptr [rbp - 0x348], rdx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v8727;

    // 0x180c3d01b: mov qword ptr [rbp - 0x340], rdx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v8740;

    // 0x180c3d029: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = t447;
    *(uint8_t*)0x7fff001feae6 = t448;
    *(uint8_t*)0x7fff001feae5 = t449;
    *(uint8_t*)0x7fff001feae4 = t450;
    *(uint8_t*)0x7fff001feae3 = t451;
    *(uint8_t*)0x7fff001feae2 = t452;
    *(uint8_t*)0x7fff001feae1 = t453;
    *(uint64_t*)0x7fff001feae0 = v8753;

    // 0x180c3d04b: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v8776;

    // 0x180c3d05d: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v8791;

    // 0x180c3d068: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v8804;

    // 0x180c3d073: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v8817;

    // 0x180c3d07e: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v8830;

    // 0x180c3d096: mov qword ptr [rax + r11], r14
    *(uint8_t*)0x1157 = 0x0;
    *(uint8_t*)0x1156 = 0x0;
    *(uint8_t*)0x1155 = 0x0;
    *(uint8_t*)0x1154 = 0x0;
    *(uint8_t*)0x1153 = 0x0;
    *(uint8_t*)0x1152 = 0x0;
    *(uint8_t*)0x1151 = 0x0;
    *(uint64_t*)0x1150 = v8847;

    // 0x180c3d0d2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t454;
    *(uint8_t*)0x7fff001feda6 = t455;
    *(uint8_t*)0x7fff001feda5 = t456;
    *(uint8_t*)0x7fff001feda4 = t457;
    *(uint8_t*)0x7fff001feda3 = t458;
    *(uint8_t*)0x7fff001feda2 = t459;
    *(uint8_t*)0x7fff001feda1 = t460;
    *(uint64_t*)0x7fff001feda0 = v8909;

    // 0x180c3d0e1: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v8928;

    // 0x180c3d0f5: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v8947;

    // 0x180c3d10a: cmp r10, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d110: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8967;

    // 0x180c3d144: cmp rsi, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d15e: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v9127;

    // 0x180c3d169: mov qword ptr [rbp - 0x238], rsi
    *(uint64_t*)0x7fff001febf8 = v9145;

    // 0x180c3d17d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v9158;

    // 0x180c3d188: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v9190;

    // 0x180c3d198: mov dword ptr [rbp - 0x138], ecx
    *(uint32_t*)0x7fff001fecf8 = 0x1;

    // 0x180c3d1a2: mov dword ptr [rbp - 0x150], ecx
    *(uint32_t*)0x7fff001fece0 = 0x1;

    // 0x180c3d1d4: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v8774;

    // 0x180c3d1e2: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v9313;

    // 0x180c3d1f0: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x180c3d1f6: mov qword ptr [rbp - 0x220], rbx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v8770;

    // 0x180c3d20a: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v9362;

    // 0x180c3d219: mov dword ptr [rbp - 0x28c], ecx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x180c3d236: cmp r14w, r13w
    *(bytes<0>*)<sym> = 0xffff;

    // 0x180c3d253: cmp r15w, r13w
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180c3d26a: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v9511;

    // 0x180c3d277: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x180c3d27a: cmp r9w, r15w
    *(bytes<0>*)<sym> = 0xb8d;

    // 0x180c3d2a8: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d2d7: mov dword ptr [rbp - 0x294], eax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint32_t*)0x7fff001feb9c = 0x0;

    // 0x180c3d311: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v9727;

    // 0x180c3d31f: mov qword ptr [rbp - 0x1c0], r8
    *(uint64_t*)0x7fff001fec70 = v9747;

    // 0x180c3d33e: cmp word ptr [rbp - 0xbc], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d359: mov dword ptr [rbp - 0x1d0], r12d
    *(uint32_t*)0x7fff001fec60 = 0xdf6b582a;

    // 0x180c3d382: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x5c;

    // 0x180c3d396: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d39f: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x2094a7d6;

    // 0x180c3d3ae: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x5c;

    // 0x180c3d3d9: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x5c;

    // 0x180c3d3e5: cmp r10w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d3f4: cmp dx, r9w
    *(bytes<0>*)<sym> = 0x374;

    // 0x180c3d430: cmp rdx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d4a3: mov qword ptr [rbp - 0x1a8], r8
    *(uint64_t*)0x7fff001fec88 = v10286;

    // 0x180c3d4c6: mov dword ptr [rbp - 0x1f8], eax
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x180c3d504: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v10414;

    // 0x180c3d50a: mov dword ptr [rbp - 0x284], edi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x180c3d510: mov qword ptr [rbp - 0x1b8], r9
    *(uint64_t*)0x7fff001fec78 = v10323;

    // 0x180c3d520: mov qword ptr [rbp - 0x1c8], rdi
    *(uint64_t*)0x7fff001fec68 = v10463;

    // 0x180c3d52a: mov dword ptr [rbp - 0x10c], r10d
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x180c3d538: mov dword ptr [rbp - 0x198], r11d
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x180c3d553: cmp r14w, cx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x180c3d567: mov dword ptr [rbp - 0x20], edi
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180c3d570: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x1;

    // 0x180c3d579: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d588: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180c3d59c: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d5c6: mov dword ptr [rbp - 0x288], eax
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x180c3d5d8: mov dword ptr [rbp - 0x290], edx
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x0;
    *(uint32_t*)0x7fff001feba0 = 0x0;

    // 0x180c3d5eb: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v10772;

    // 0x180c3d5f7: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v10792;

    // 0x180c3d610: mov dword ptr [rbp - 0x28], r14d
    *(uint32_t*)0x7fff001fee08 = 0xbfe;

    // 0x180c3d61d: cmp word ptr [rbp - 0x10c], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d644: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x5c;

    // 0x180c3d668: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x5c;

    // 0x180c3d676: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d683: cmp r15w, word ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d69c: cmp r11d, edx
    *(bytes<0>*)<sym> = 0xffffffa4;

    // 0x180c3d6ca: cmp word ptr [rbp - 0x28], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d6e1: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0xffffffa4;

    // 0x180c3d725: cmp rdx, qword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = v11234;

    // 0x180c3d765: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v11303;

    // 0x180c3d775: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v11328;

    // 0x180c3d78b: mov dword ptr [rbp - 0x118], eax
    *(uint32_t*)0x7fff001fed18 = 0x1;

    // 0x180c3d7d0: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v11434;

    // 0x180c3d7d7: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x180c3d7e0: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v11472;

    // 0x180c3d814: cmp r12w, cx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x180c3d822: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d82c: cmp bx, cx
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180c3d843: mov dword ptr [rbp - 0x200], eax
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x180c3d858: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d883: mov dword ptr [rbp - 0x190], edi
    *(uint32_t*)0x7fff001feca0 = 0xca4;

    // 0x180c3d89f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v11760;

    // 0x180c3d8af: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v11782;

    // 0x180c3d8bb: mov dword ptr [rbp - 0x278], edi
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x180c3d8c7: mov dword ptr [rbp - 0x274], esi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint32_t*)0x7fff001febbc = 0x0;

    // 0x180c3d8d6: cmp word ptr [rbp - 0x6c], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d902: mov qword ptr [rbp - 0x2c8], r15
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0xdf;
    *(uint8_t*)0x7fff001feb6a = 0x6b;
    *(uint8_t*)0x7fff001feb69 = 0x58;
    *(uint64_t*)0x7fff001feb68 = v11881;

    // 0x180c3d919: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x5c;

    // 0x180c3d92d: cmp r15w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d950: cmp eax, edx
    *(bytes<0>*)<sym> = 0x5c;

    // 0x180c3d991: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x5c;

    // 0x180c3d9a6: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d9bb: cmp word ptr [rbp - 0xe0], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3d9f0: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0xffffffa4;

    // 0x180c3da40: cmp rax, qword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t461;

    // 0x180c3da4e: adc ecx, 0
    *(bytes<0>*)<sym> = t462;

    // 0x180c3da74: cmp rdx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3daae: mov qword ptr [rbp - 0x2e8], rdi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v12446;

    // 0x180c3dad9: mov qword ptr [rbp - 0x2a8], rsi
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v12499;

    // 0x180c3dafe: cmp ax, r9w
    *(bytes<0>*)<sym> = 0xf185;

    // 0x180c3db07: cmp bx, r9w
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180c3db34: mov dword ptr [rbp - 0x27c], r11d
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint32_t*)0x7fff001febb4 = 0x0;

    // 0x180c3db52: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0xf35c;

    // 0x180c3db6a: cmp edi, r13d
    *(bytes<0>*)<sym> = 0xfffffd00;

    // 0x180c3db76: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3db8a: cmp esi, edi
    *(bytes<0>*)<sym> = 0xffffffa4;

    // 0x180c3dbb3: mov dword ptr [rbp - 0x280], r12d
    *(uint8_t*)0x7fff001febb3 = 0x47;
    *(uint8_t*)0x7fff001febb2 = 0xca;
    *(uint8_t*)0x7fff001febb1 = 0x4e;
    *(uint8_t*)0x7fff001febb0 = 0x7a;
    *(uint32_t*)0x7fff001febb0 = 0x47ca4e7a;

    // 0x180c3dbce: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v12899;

    // 0x180c3dc27: cmp rax, rdx
    *(bytes<0>*)<sym> = v12992;

    // 0x180c3dc2e: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c3dc44: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x17fffb669;

    // 0x180c3dd25: mov byte ptr [rbp - 0x59], dl
    *(uint8_t*)0x7fff001fedd7 = 0x20;

    // 0x180c3ddb3: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v13516;

    // 0x180c3dde0: cmp rdx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3de20: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t463;
    *(uint8_t*)0x7fff001fec8e = t464;
    *(uint8_t*)0x7fff001fec8d = t465;
    *(uint8_t*)0x7fff001fec8c = t466;
    *(uint8_t*)0x7fff001fec8b = t467;
    *(uint8_t*)0x7fff001fec8a = t468;
    *(uint8_t*)0x7fff001fec89 = t469;
    *(uint64_t*)0x7fff001fec88 = v13663;

    // 0x180c3de3b: mov qword ptr [rbp - 0x2f0], rbx
    *(uint8_t*)0x7fff001feb47 = 0xd9;
    *(uint8_t*)0x7fff001feb46 = 0x8a;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x20;
    *(uint8_t*)0x7fff001feb43 = 0x4;
    *(uint8_t*)0x7fff001feb42 = 0xb4;
    *(uint8_t*)0x7fff001feb41 = 0x4a;
    *(uint64_t*)0x7fff001feb40 = v13686;

    // 0x180c3de70: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v13737;

    // 0x180c3de7a: mov qword ptr [rbp - 0x2d0], rdx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v13756;

    // 0x180c3dec1: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x9eddf325d4bd0376;

    // 0x180c3dec8: mov qword ptr [rbp - 0x2b0], r8
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v13838;

    // 0x180c3df08: mov qword ptr [rbp - 0x2e0], rbx
    *(uint8_t*)0x7fff001feb57 = t470;
    *(uint8_t*)0x7fff001feb56 = t471;
    *(uint8_t*)0x7fff001feb55 = t472;
    *(uint8_t*)0x7fff001feb54 = t473;
    *(uint8_t*)0x7fff001feb53 = t474;
    *(uint8_t*)0x7fff001feb52 = t475;
    *(uint8_t*)0x7fff001feb51 = t476;
    *(uint64_t*)0x7fff001feb50 = v13932;

    // 0x180c3df13: mov qword ptr [rbp - 0x2d8], r14
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v13951;

    // 0x180c3df28: cmp rcx, rax
    *(bytes<0>*)<sym> = t477;

    // 0x180c3df32: adc eax, 0
    *(bytes<0>*)<sym> = t478;

    // 0x180c3df3f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t479;
    *(uint8_t*)0x7fff001fed46 = t480;
    *(uint8_t*)0x7fff001fed45 = t481;
    *(uint8_t*)0x7fff001fed44 = t482;
    *(uint8_t*)0x7fff001fed43 = t483;
    *(uint8_t*)0x7fff001fed42 = t484;
    *(uint8_t*)0x7fff001fed41 = t485;
    *(uint64_t*)0x7fff001fed40 = v14019;

    // 0x180c3df6b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v14067;

    // 0x180c3df99: mov dword ptr [rbp - 0x30], edi
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x180c3dfa0: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v14132;

    // 0x180c3dff5: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v14301;

    // 0x180c3e00e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v14356;

    // 0x180c3e084: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14512;

    // 0x180c3e0a8: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v14558;

    // 0x180c3e0b9: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v14590;

    // 0x180c3e0c7: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v14622;

    // 0x180c3e0cb: and dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x2;

    // 0x180c3e0d4: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v14652;

    // 0x180c3e0e8: mov dword ptr [rbp - 0x120], r15d
    *(uint32_t*)0x7fff001fed10 = 0x1;

    // 0x180c3e0f2: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v14698;

    // 0x180c3e105: mov dword ptr [rbp - 0xb0], esi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x1;
    *(uint32_t*)0x7fff001fed80 = 0x10a;

    // 0x180c3e121: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v14762;

    // 0x180c3e12b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v14783;

    // 0x180c3e138: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v14804;

    // 0x180c3e16a: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v14865;

    // 0x180c3e173: cmp word ptr [rbp - 0x150], ax
    *(bytes<0>*)<sym> = 0xffff;

    // 0x180c3e182: cmp word ptr [rbp - 0x118], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e18f: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v14920;

    // 0x180c3e19c: cmp r8w, ax
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180c3e1a7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v14952;

    // 0x180c3e1ae: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v14901;

    // 0x180c3e1c3: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v14984;

    // 0x180c3e1d6: cmp r13w, bx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x180c3e1dd: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180c3e1e5: cmp r13w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e1ec: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v15046;

    // 0x180c3e1fa: mov dword ptr [rbp - 0x1dc], r9d
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x180c3e204: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v15077;

    // 0x180c3e20e: mov dword ptr [rbp - 0xac], r11d
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x180c3e218: mov dword ptr [rbp - 0x24c], eax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint32_t*)0x7fff001febe4 = 0x0;

    // 0x180c3e23b: mov dword ptr [rbp - 0x250], eax
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x180c3e246: cmp word ptr [rbp - 0x108], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e251: mov dword ptr [rbp - 0x68], esi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180c3e25a: cmp r14w, bx
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180c3e262: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v15210;

    // 0x180c3e293: mov dword ptr [rbp - 0x254], r9d
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint32_t*)0x7fff001febdc = 0x0;

    // 0x180c3e2b2: mov dword ptr [rbp - 0x1e0], ebx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x180c3e2be: mov dword ptr [rbp - 0x1e4], edi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x180c3e2cc: cmp word ptr [rbp - 0x138], di
    *(bytes<0>*)<sym> = 0xffff;

    // 0x180c3e2df: cmp r11w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e2e7: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v15369;

    // 0x180c3e2f2: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v15382;

    // 0x180c3e303: mov dword ptr [rbp - 0x98], esi
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x180c3e31f: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v15287;

    // 0x180c3e32e: mov dword ptr [rbp - 0x258], esi
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x0;
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x180c3e341: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v15491;

    // 0x180c3e34f: mov dword ptr [rbp - 0xb4], eax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x180c3e359: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180c3e368: cmp ax, word ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = 0xffff;

    // 0x180c3e373: mov dword ptr [rbp - 0x78], esi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180c3e378: cmp ax, word ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180c3e383: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v15582;

    // 0x180c3e38e: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v15595;

    // 0x180c3e3b4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v15637;

    // 0x180c3e3ea: mov dword ptr [rbp - 0x25c], r8d
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x180c3e40a: mov dword ptr [rbp - 0x1e8], eax
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x180c3e414: mov dword ptr [rbp - 0x104], eax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x180c3e422: cmp word ptr [rbp - 0x1f8], di
    *(bytes<0>*)<sym> = 0xffff;

    // 0x180c3e42c: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180c3e43b: cmp ax, word ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e445: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v15837;

    // 0x180c3e4ad: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v15755;

    // 0x180c3e4b8: mov dword ptr [rbp - 0x260], r9d
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x180c3e4d6: mov dword ptr [rbp - 0xfc], eax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x180c3e4e1: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180c3e4f1: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v15909;

    // 0x180c3e544: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v16027;

    // 0x180c3e558: mov dword ptr [rbp - 0x188], edx
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x180c3e566: cmp bx, word ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e570: mov dword ptr [rbp - 0x270], edx
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x180c3e580: cmp dword ptr [rbp - 0xb0], ebx
    *(bytes<0>*)<sym> = 0x1;

    // 0x180c3e589: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v16293;

    // 0x180c3e5ca: mov dword ptr [rbp - 0x264], edx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint32_t*)0x7fff001febcc = 0x0;

    // 0x180c3e5db: mov dword ptr [rbp - 0x268], edx
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x180c3e5e8: mov dword ptr [rbp - 0x180], eax
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x180c3e5f7: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180c3e605: mov dword ptr [rbp - 0x26c], eax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint32_t*)0x7fff001febc4 = 0x0;

    // 0x180c3e613: cmp cx, word ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x180c3e61f: mov dword ptr [rbp - 0x164], eax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x180c3e641: mov dword ptr [rbp - 0x160], edi
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x180c3e65a: mov qword ptr [rbp - 0x150], r13
    *(uint64_t*)0x7fff001fece0 = v16603;

    // 0x180c3e67a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v16641;

    // 0x180c3e688: mov dword ptr [rbp - 0x15c], esi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x1;
    *(uint8_t*)0x7fff001fecd4 = 0x71;
    *(uint32_t*)0x7fff001fecd4 = 0x171;

    // 0x180c3e690: mov dword ptr [rbp - 0x168], edx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x1;
    *(uint8_t*)0x7fff001fecc8 = 0x71;
    *(uint32_t*)0x7fff001fecc8 = 0x171;

    // 0x180c3e6aa: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v16705;

    // 0x180c3e6c4: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v16736;

    // 0x180c3e6cf: mov qword ptr [rbp - 0x1c0], rcx
    *(uint64_t*)0x7fff001fec70 = v16763;

    // 0x180c3e6de: mov dword ptr [rbp - 0x1a0], edx
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x180c3e704: cmp word ptr [rbp - 0x28c], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e72e: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x5c;

    // 0x180c3e73d: mov qword ptr [rbp - 0x1b0], rdi
    *(uint64_t*)0x7fff001fec80 = v16897;

    // 0x180c3e747: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v16890;

    // 0x180c3e751: cmp word ptr [rbp - 0x6c], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e75f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v16943;

    // 0x180c3e77c: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x5c;

    // 0x180c3e792: mov byte ptr [rbp - 0x6c], sil
    *(uint8_t*)0x7fff001fedc4 = 0x0;

    // 0x180c3e79c: cmp di, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e7b9: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x5c;

    // 0x180c3e7dd: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x5c;

    // 0x180c3e7f0: cmp r13w, word ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e829: mov byte ptr [rbp - 0xac], bl
    *(uint8_t*)0x7fff001fed84 = 0x0;

    // 0x180c3e838: cmp r13w, word ptr [rbp - 0x1e0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e85d: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xffffffa4;

    // 0x180c3e880: cmp word ptr [rbp - 0x284], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e8ce: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x5c;

    // 0x180c3e8e6: cmp ax, word ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e900: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xffffffa4;

    // 0x180c3e950: mov byte ptr [rbp - 0xb4], al
    *(uint8_t*)0x7fff001fed7c = 0x0;

    // 0x180c3e95c: cmp word ptr [rbp - 0xbc], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e9a2: cmp edx, edi
    *(bytes<0>*)<sym> = 0x5c;

    // 0x180c3e9ba: cmp ax, word ptr [rbp - 0x1e8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3e9db: cmp eax, esi
    *(bytes<0>*)<sym> = 0xffffffa4;

    // 0x180c3ea63: mov byte ptr [rbp - 0xbc], al
    *(uint8_t*)0x7fff001fed74 = 0x0;

    // 0x180c3ea86: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x5c;

    // 0x180c3ea93: cmp bx, word ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3eaa2: cmp bx, word ptr [rbp - 0xfc]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3eac1: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xffffffa4;

    // 0x180c3eb3e: cmp word ptr [rbp - 0x10c], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3eb52: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v18248;

    // 0x180c3ebb5: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x5c;

    // 0x180c3ebc1: mov byte ptr [rbp - 0x10c], cl
    *(uint8_t*)0x7fff001fed24 = 0x0;

    // 0x180c3ebcd: cmp word ptr [rbp - 0xb8], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3ebe7: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xffffffa4;

    // 0x180c3ecee: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3ed75: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x5c;

    // 0x180c3ed80: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v19032;

    // 0x180c3ed8d: cmp cx, word ptr [rbp - 0x188]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3eda8: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x5c;

    // 0x180c3ee10: mov qword ptr [r11 + r8], r14
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v19190;

    // 0x180c3ee77: cmp word ptr [rbp - 0x168], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3eea2: cmp esi, edi
    *(bytes<0>*)<sym> = 0xffffffa4;

    // 0x180c3ef13: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x4f;
    *(uint8_t*)0x7fff001fece2 = 0x17;
    *(uint8_t*)0x7fff001fece1 = 0x11;
    *(uint64_t*)0x7fff001fece0 = v19530;

    // 0x180c3ef66: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180c3ef76: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v19411;

    // 0x180c3efb8: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180c3f049: mov ecx, eax
    *(bytes<0>*)<sym> = t486;

    // 0x180c3f078: mov ecx, eax
    *(bytes<0>*)<sym> = t487;

    // 0x180c3f08b: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19975;

    // 0x180c3f0d8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v20032;

    // 0x180c3f0e0: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v20045;

    // 0x180c3f0f3: cmp rsi, rcx
    *(bytes<0>*)<sym> = t488;

    // 0x180c3f0fc: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v20084;

    // 0x180c3f123: mov ecx, esi
    *(bytes<0>*)<sym> = t489;

    // 0x180c3f13c: cmp r11, rcx
    *(bytes<0>*)<sym> = t490;

    // 0x180c3f16d: mov ecx, esi
    *(bytes<0>*)<sym> = t491;

    // 0x180c3f179: mov eax, r15d
    *(bytes<0>*)<sym> = t492;

    // 0x180c3f191: cmp r11, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x180c3f198: mov r15d, esi
    *(bytes<0>*)<sym> = t494;

    // 0x180c3f19b: mov dword ptr [rbp - 0x34], esi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = t495;
    *(uint32_t*)0x7fff001fedfc = t494;

    // 0x180c3f1c1: mov ecx, esi
    *(bytes<0>*)<sym> = t496;

    // 0x180c3f1f0: mov ecx, edx
    *(bytes<0>*)<sym> = t497;

    // 0x180c3f1fc: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t498;
    *(uint8_t*)0x7fff001fed6e = t499;
    *(uint8_t*)0x7fff001fed6d = t500;
    *(uint8_t*)0x7fff001fed6c = t501;
    *(uint8_t*)0x7fff001fed6b = t502;
    *(uint8_t*)0x7fff001fed6a = t503;
    *(uint8_t*)0x7fff001fed69 = t504;
    *(uint64_t*)0x7fff001fed68 = v20390;

    // 0x180c3f211: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t505;
    *(uint8_t*)0x7fff001fee0e = t506;
    *(uint8_t*)0x7fff001fee0d = t507;
    *(uint8_t*)0x7fff001fee0c = t508;
    *(uint8_t*)0x7fff001fee0b = t509;
    *(uint8_t*)0x7fff001fee0a = t510;
    *(uint8_t*)0x7fff001fee09 = t511;
    *(uint64_t*)0x7fff001fee08 = v20419;

    // 0x180c3f21b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v20439;

    // 0x180c3f25d: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v20516;

    // 0x180c3f278: mov ecx, dword ptr [rbp - 0x1f0]
    *(bytes<0>*)<sym> = t363;

    // 0x180c3f293: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v20572;

    // 0x180c3f2e9: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x32;
    *(uint8_t*)0x7fff001fedde = 0x83;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x58;
    *(uint8_t*)0x7fff001feddb = 0xf6;
    *(uint8_t*)0x7fff001fedda = 0x65;
    *(uint8_t*)0x7fff001fedd9 = 0x53;
    *(uint64_t*)0x7fff001fedd8 = v20673;

    // 0x180c3f340: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xfc;
    *(uint8_t*)0x7fff001fedee = 0x1d;
    *(uint8_t*)0x7fff001feded = 0xe;
    *(uint8_t*)0x7fff001fedec = 0xa2;
    *(uint8_t*)0x7fff001fedeb = 0x8d;
    *(uint8_t*)0x7fff001fedea = 0x11;
    *(uint8_t*)0x7fff001fede9 = 0xa3;
    *(uint64_t*)0x7fff001fede8 = v20795;

    // 0x180c3f35e: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v20848;

    // 0x180c3f395: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = t512;
    *(uint8_t*)0x7fff001fec66 = t513;
    *(uint8_t*)0x7fff001fec65 = t514;
    *(uint8_t*)0x7fff001fec64 = t515;
    *(uint8_t*)0x7fff001fec63 = t516;
    *(uint8_t*)0x7fff001fec62 = t517;
    *(uint8_t*)0x7fff001fec61 = t518;
    *(uint64_t*)0x7fff001fec60 = v20893;

    // 0x180c3f3d3: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t519;
    *(uint8_t*)0x7fff001fec6e = t520;
    *(uint8_t*)0x7fff001fec6d = t521;
    *(uint8_t*)0x7fff001fec6c = t522;
    *(uint8_t*)0x7fff001fec6b = t523;
    *(uint8_t*)0x7fff001fec6a = t524;
    *(uint8_t*)0x7fff001fec69 = t525;
    *(uint64_t*)0x7fff001fec68 = v20938;

    // 0x180c3f412: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t526;
    *(uint8_t*)0x7fff001fec86 = t527;
    *(uint8_t*)0x7fff001fec85 = t528;
    *(uint8_t*)0x7fff001fec84 = t529;
    *(uint8_t*)0x7fff001fec83 = t530;
    *(uint8_t*)0x7fff001fec82 = t531;
    *(uint8_t*)0x7fff001fec81 = t532;
    *(uint64_t*)0x7fff001fec80 = v20993;

    // 0x180c3f424: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t533;
    *(uint8_t*)0x7fff001fed06 = t534;
    *(uint8_t*)0x7fff001fed05 = t535;
    *(uint8_t*)0x7fff001fed04 = t536;
    *(uint8_t*)0x7fff001fed03 = t537;
    *(uint8_t*)0x7fff001fed02 = t538;
    *(uint8_t*)0x7fff001fed01 = t539;
    *(uint64_t*)0x7fff001fed00 = v21020;

    // 0x180c3f45a: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v21077;

    // 0x180c3f464: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v21096;

    // 0x180c3f49f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v21170;

    // 0x180c3f4bb: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v21204;

    // 0x180c3f4c5: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v21223;

    // 0x180c3f511: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v21363;

    // 0x180c3f52a: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v21411;

    // 0x180c3f54f: mov qword ptr [rbp - 0x238], r12
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v21063;

    // 0x180c3f582: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x4f;
    *(uint8_t*)0x7fff001fecba = 0x17;
    *(uint8_t*)0x7fff001fecb9 = 0x11;
    *(uint64_t*)0x7fff001fecb8 = v21540;

    // 0x180c3f5b1: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21590;

    // 0x180c3f5b8: mov qword ptr [rbp - 0x1b8], r14
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v21608;

    // 0x180c3f5cc: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v21635;

    // 0x180c3f5d3: and qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = 0x0;

    // 0x180c3f5e6: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21692;

    // 0x180c3f5ef: cmp qword ptr [rbp - 0x40], r12
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c3f5f9: cmp qword ptr [rbp - 0x218], rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c3f607: cmp rbx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3f610: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x180c3f623: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c3f62c: cmp qword ptr [rbp - 0x68], r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x180c3f637: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3f641: cmp qword ptr [rbp - 0x20], rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3f650: cmp rdx, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = v21857;

    // 0x180c3f65f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3f665: cmp rdi, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3f67f: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x2;

    // 0x180c3f685: cmp rdx, qword ptr [rbp - 0x1d8]
    *(bytes<0>*)<sym> = 0x1;

    // 0x180c3f68f: cmp r8, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v21875;

    // 0x180c3f696: cmp rdi, qword ptr [rbp - 0x210]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3f6a0: cmp r9, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x4f171109;

    // 0x180c3f76f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v22179;

    // 0x180c3f776: mov edx, dword ptr [rbp - 0x1ec]
    *(bytes<0>*)<sym> = t353;

    // 0x180c3f789: mov ebx, edx
    *(bytes<0>*)<sym> = t540;

    // 0x180c3f7ba: mov ebx, dword ptr [rbp - 0x1f0]
    *(bytes<0>*)<sym> = t363;

    // 0x180c3f7db: mov edx, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = t494;

    // 0x180c3f850: mov dword ptr [r8 + rdx], r10d
    *(uint8_t*)0x7fff001fed5b = 0x4f;
    *(uint8_t*)0x7fff001fed5a = 0x17;
    *(uint8_t*)0x7fff001fed59 = 0x11;
    *(uint32_t*)0x7fff001fed58 = 0x4f171108;

    // 0x180c3f86d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v22445;

    // 0x180c3f90c: cmp r15, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3f921: cmp r11, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c3f928: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1;

    // 0x180c3f92f: cmp r13, rbx
    *(bytes<0>*)<sym> = v22540;

    // 0x180c3f93d: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0xfc;
    *(uint8_t*)0x7fff001fee46 = 0x1d;
    *(uint8_t*)0x7fff001fee45 = 0xe;
    *(uint8_t*)0x7fff001fee44 = 0xa2;
    *(uint8_t*)0x7fff001fee43 = 0x8d;
    *(uint8_t*)0x7fff001fee42 = 0x11;
    *(uint8_t*)0x7fff001fee41 = 0xa3;
    *(uint64_t*)0x7fff001fee40 = v22653;

    // 0x180c3f948: mov qword ptr [r12 + 0x10], rbx
    *(uint8_t*)0x7fff001fee57 = t541;
    *(uint8_t*)0x7fff001fee56 = t542;
    *(uint8_t*)0x7fff001fee55 = t543;
    *(uint8_t*)0x7fff001fee54 = t544;
    *(uint8_t*)0x7fff001fee53 = t545;
    *(uint8_t*)0x7fff001fee52 = t546;
    *(uint8_t*)0x7fff001fee51 = t547;
    *(uint64_t*)0x7fff001fee50 = v22666;

    // 0x180c3f954: mov qword ptr [r12 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t548;
    *(uint8_t*)0x7fff001fee7e = t549;
    *(uint8_t*)0x7fff001fee7d = t550;
    *(uint8_t*)0x7fff001fee7c = t551;
    *(uint8_t*)0x7fff001fee7b = t552;
    *(uint8_t*)0x7fff001fee7a = t553;
    *(uint8_t*)0x7fff001fee79 = t554;
    *(uint64_t*)0x7fff001fee78 = v22679;

    // 0x180c3f960: mov qword ptr [r12 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t555;
    *(uint8_t*)0x7fff001feebe = t556;
    *(uint8_t*)0x7fff001feebd = t557;
    *(uint8_t*)0x7fff001feebc = t558;
    *(uint8_t*)0x7fff001feebb = t559;
    *(uint8_t*)0x7fff001feeba = t560;
    *(uint8_t*)0x7fff001feeb9 = t561;
    *(uint64_t*)0x7fff001feeb8 = v22692;

    // 0x180c3f965: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t562;
    *(uint8_t*)0x7fff001feec6 = t563;
    *(uint8_t*)0x7fff001feec5 = t564;
    *(uint8_t*)0x7fff001feec4 = t565;
    *(uint8_t*)0x7fff001feec3 = t566;
    *(uint8_t*)0x7fff001feec2 = t567;
    *(uint8_t*)0x7fff001feec1 = t568;
    *(uint64_t*)0x7fff001feec0 = v22078;

    // 0x180c3f974: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t569;
    *(uint8_t*)0x7fff001feefe = t570;
    *(uint8_t*)0x7fff001feefd = t571;
    *(uint8_t*)0x7fff001feefc = t572;
    *(uint8_t*)0x7fff001feefb = t573;
    *(uint8_t*)0x7fff001feefa = t574;
    *(uint8_t*)0x7fff001feef9 = t575;
    *(uint64_t*)0x7fff001feef8 = v22716;

    // 0x180c3f97c: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v22392;

    // 0x180c3f98b: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t576;
    *(uint8_t*)0x7fff001fef3e = t577;
    *(uint8_t*)0x7fff001fef3d = t578;
    *(uint8_t*)0x7fff001fef3c = t579;
    *(uint8_t*)0x7fff001fef3b = t580;
    *(uint8_t*)0x7fff001fef3a = t581;
    *(uint8_t*)0x7fff001fef39 = t582;
    *(uint64_t*)0x7fff001fef38 = v22740;

    // 0x180c3f99a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v22753;

    // 0x180c3f9a9: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v22766;

    // 0x180c3f9b4: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v22469;

    // 0x180c3fa04: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = t583;
    *(uint8_t*)0x7fff001fefd6 = t584;
    *(uint8_t*)0x7fff001fefd5 = t585;
    *(uint8_t*)0x7fff001fefd4 = t586;
    *(uint8_t*)0x7fff001fefd3 = t587;
    *(uint8_t*)0x7fff001fefd2 = t588;
    *(uint8_t*)0x7fff001fefd1 = t589;
    *(uint64_t*)0x7fff001fefd0 = v22868;

    // 0x180c3fb11: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x9f;
    *(uint8_t*)0x7fff001fefde = 0xf1;
    *(uint8_t*)0x7fff001fefdd = 0xb5;
    *(uint8_t*)0x7fff001fefdc = 0x34;
    *(uint8_t*)0x7fff001fefdb = 0x87;
    *(uint8_t*)0x7fff001fefda = 0xcd;
    *(uint8_t*)0x7fff001fefd9 = 0xa0;
    *(uint64_t*)0x7fff001fefd8 = v23171;

    // 0x180c3fbd1: mov qword ptr [r12 + 0x1a0], r10
    *(uint8_t*)0x7fff001fefe7 = 0x86;
    *(uint8_t*)0x7fff001fefe6 = 0xeb;
    *(uint8_t*)0x7fff001fefe5 = 0x51;
    *(uint8_t*)0x7fff001fefe4 = 0x3e;
    *(uint8_t*)0x7fff001fefe3 = 0xb4;
    *(uint8_t*)0x7fff001fefe2 = 0x3c;
    *(uint8_t*)0x7fff001fefe1 = 0xc6;
    *(uint64_t*)0x7fff001fefe0 = v23348;
```
