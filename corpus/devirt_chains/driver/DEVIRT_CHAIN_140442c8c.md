# Devirtualized pseudocode — chain driver_140442c8c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140442c8c` |
| seed | `0x4c23027b56bc09f` |
| insns_emulated | `4000` |
| expected_insns | `1117` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2542a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1953 |
| raw mem_writes | 6018 |
| stmts after lifting | 4443 |
| constant-only writes before fold | 2902 |
| constant-only writes after fold  | 2902 |
| byte-stores coalesced | 235 |
| stmts killed by DCE | 2241 |
| CSE duplicate RHS avoided | 94 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.41 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2542c
```

## CSE common sub-expressions

```
    t1 = (v5764 - v5757)
    t2 = (v5999 - v5992)
    t3 = (v6001 + v6009)
    t4 = (v6035 - v6025)
    t5 = (v6037 + v6009)
    t6 = (v6033 - v6083)
    t7 = (v6234 - v6236)
    t8 = (v6238 - v5721)
    t9 = (v6254 + v6246)
   t10 = (v6306 + v6090)
   t11 = (v6100 + v6352)
   t12 = (v6900 | v6902)
   t13 = (v6898 + v6902)
   t14 = (v6911 - v6904)
   t15 = (v6977 & v6975)
   t16 = (v6913 & v6975)
   t17 = (v6902 >> 0x29)
   t18 = zext<?>(v7011)
   t19 = zext<?>(v7027)
   t20 = (v6915 & v6975)
   t21 = zext<?>(v7051)
   t22 = (v7052 << 0x29)
   t23 = (v7060 | v7036)
   t24 = (v7848 - v7850)
   t25 = (v7897 - v7850)
   t26 = (v7850 + v7891)
   t27 = (v7899 - v7891)
   t28 = (v7852 - v7891)
   t29 = (v7980 - v7067)
   t30 = (v7973 - v7067)
   t31 = (v7994 - v7990)
   t32 = (v8010 + v8002)
   t33 = (v7990 + v7067)
   t34 = (v7982 - v7990)
   t35 = (v11635 ^ v11633)
   t36 = (v11639 * v11633)
   t37 = (v11650 >> 0x3c)
   t38 = (v11659 >> 0x20)
   t39 = (v11661 >> (zext<64>(extract<7:0>(v11652)) & 0x3f))
   t40 = (v11677 ^ v11675)
   t41 = (v11681 * v11675)
   t42 = (v11692 >> 0x3c)
   t43 = (v11701 >> 0x20)
   t44 = (v11703 >> (zext<64>(extract<7:0>(v11694)) & 0x3f))
   t45 = (v11668 ^ v11646)
   t46 = (v11717 * v11633)
   t47 = (v11710 ^ v11688)
   t48 = (v11728 * v11675)
   t49 = (v11735 ^ v11724)
   t50 = (v11746 ^ v11739)
   t51 = (v11757 ^ v11755)
   t52 = (v11759 * v11755)
   t53 = (v11770 >> 0x3c)
   t54 = (v11779 >> 0x20)
   t55 = (v11781 >> (zext<64>(extract<7:0>(v11772)) & 0x3f))
   t56 = (v11788 ^ v11766)
   t57 = (v11795 * v11755)
   t58 = (v11802 ^ v11724)
   t59 = (v11813 ^ v11806)
   t60 = (v11815 | v11748)
   t61 = concat(0x0, ((v11894 == 1) ? 0x1 : 0x0))
   t62 = concat(0x0, (((v11894 == 1) ? 0x1 : 0x0) & 0x1))
   t63 = (v11907 ^ v11905)
   t64 = (v11922 * v11905)
   t65 = (v11933 >> 0x3c)
   t66 = (v11942 >> 0x20)
   t67 = (v11944 >> (zext<64>(extract<7:0>(v11935)) & 0x3f))
   t68 = (v11951 ^ v11929)
   t69 = (v11958 * v11905)
   t70 = (v11965 ^ v11724)
   t71 = concat(0x0, ((v11991 == 1) ? 0x1 : 0x0))
   t72 = (v12087 ^ v12085)
   t73 = (v12089 * v12085)
   t74 = (v12100 >> 0x3c)
   t75 = (v12109 >> 0x20)
   t76 = (v12111 >> (zext<64>(extract<7:0>(v12102)) & 0x3f))
   t77 = zext<?>(v12126)
   t78 = zext<?>(v12129)
   t79 = (v12118 ^ v12096)
   t80 = (v12148 * v12085)
   t81 = (v12155 ^ v11724)
   t82 = (v12177 - v11852)
   t83 = (v12190 - v11887)
   t84 = (v12259 + v12209)
   t85 = (v12261 * v12130)
   t86 = (v11887 + v12269)
   t87 = (v12273 + v11852)
   t88 = (v12294 - v12286)
   t89 = (v12681 - v12269)
   t90 = (v12705 + v12697)
   t91 = (v12746 + v12273)
   t92 = (v12770 + v12762)
   t93 = (v12805 - v12803)
   t94 = (v12803 + v12852)
   t95 = -(v12856)
   t96 = (v12852 + v12874)
   t97 = -(v12878)
   t98 = (v12894 * v12896)
   t99 = (v12904 - v12856)
  t100 = (v12911 - v12874)
  t101 = (v12919 - v12898)
  t102 = (v12935 + v12927)
  t103 = (v12874 + v12856)
  t104 = (v12886 - v12898)
  t105 = (v12945 + v12898)
  t106 = (v12006 - v13054)
  t107 = (v13066 * v13056)
  t108 = (v13090 - v13054)
  t109 = (v13097 - v13084)
  t110 = (v13113 + v13105)
  t111 = (v13084 + v13054)
  t112 = (v13056 - v13084)
  t113 = (v13214 | v12872)
  t114 = (v13198 | v13216)
  t115 = (v13237 * v13230)
  t116 = (v13243 + v13239)
  t117 = (v13245 * v9476)
  t118 = (v13295 & v13293)
  t119 = (v13283 & v13293)
  t120 = (v13272 >> 0x25)
  t121 = zext<?>(v13327)
  t122 = zext<?>(v13343)
  t123 = zext<?>(v13367)
  t124 = (v13368 << 0x25)
  t125 = -(v13383)
  t126 = (v13407 * v13399)
  t127 = (v13414 + v13383)
  t128 = (v13506 * v13499)
  t129 = (v13514 + v13491)
  t130 = zext<?>(v13548)
  t131 = zext<?>(v13568)
  t132 = (v13576 * v13560)
  t133 = (v13615 + v12159)
  t134 = (v13617 + v13651)
  t135 = (v13659 * v13205)
  t136 = (v13667 - v13677)
  t137 = (v13691 + v13689)
  t138 = (v13701 + v13677)
  t139 = (v13717 + v13709)
  t140 = (v13887 * v13675)
  t141 = (v13877 - v13895)
  t142 = (v13909 + v13907)
  t143 = (v13931 + v13923)
  t144 = (v13961 + v13895)
  t145 = (v13993 + v13985)
  t146 = (v13995 + v12784)
  t147 = (v14177 * v14175)
  t148 = (v14183 >> 0x20)
  t149 = (v14192 >> 0x3c)
  t150 = (v14185 >> (zext<64>(extract<7:0>(v14194)) & 0x3f))
  t151 = (v14201 ^ v14179)
  t152 = (v14210 * v14175)
  t153 = (v14217 ^ v14171)
  t154 = (v14173 << 0x30)
  t155 = (v14228 | v14067)
  t156 = (v14242 * v14221)
  t157 = -(v14244)
  t158 = (v14260 * v14221)
  t159 = (v14266 ^ v14171)
  t160 = (v14268 ^ v14262)
  t161 = (v14282 * v14221)
  t162 = (v14288 - v14284)
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2050)
  t171 = extract<55:48>(v2050)
  t172 = extract<47:40>(v2050)
  t173 = extract<39:32>(v2050)
  t174 = extract<31:24>(v2050)
  t175 = extract<23:16>(v2050)
  t176 = extract<15:8>(v2050)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2058)
  t185 = extract<55:48>(v2058)
  t186 = extract<47:40>(v2058)
  t187 = extract<39:32>(v2058)
  t188 = extract<31:24>(v2058)
  t189 = extract<23:16>(v2058)
  t190 = extract<15:8>(v2058)
  t191 = extract<63:56>(v2056)
  t192 = extract<55:48>(v2056)
  t193 = extract<47:40>(v2056)
  t194 = extract<39:32>(v2056)
  t195 = extract<31:24>(v2056)
  t196 = extract<23:16>(v2056)
  t197 = extract<15:8>(v2056)
  t198 = extract<63:56>(v2051)
  t199 = extract<55:48>(v2051)
  t200 = extract<47:40>(v2051)
  t201 = extract<39:32>(v2051)
  t202 = extract<31:24>(v2051)
  t203 = extract<23:16>(v2051)
  t204 = extract<15:8>(v2051)
  t205 = extract<63:56>(v2053)
  t206 = extract<55:48>(v2053)
  t207 = extract<47:40>(v2053)
  t208 = extract<39:32>(v2053)
  t209 = extract<31:24>(v2053)
  t210 = extract<23:16>(v2053)
  t211 = extract<15:8>(v2053)
  t212 = extract<63:56>(v2055)
  t213 = extract<55:48>(v2055)
  t214 = extract<47:40>(v2055)
  t215 = extract<39:32>(v2055)
  t216 = extract<31:24>(v2055)
  t217 = extract<23:16>(v2055)
  t218 = extract<15:8>(v2055)
  t219 = extract<63:56>(v2057)
  t220 = extract<55:48>(v2057)
  t221 = extract<47:40>(v2057)
  t222 = extract<39:32>(v2057)
  t223 = extract<31:24>(v2057)
  t224 = extract<23:16>(v2057)
  t225 = extract<15:8>(v2057)
  t226 = extract<63:56>(v2403)
  t227 = extract<55:48>(v2403)
  t228 = extract<47:40>(v2403)
  t229 = extract<39:32>(v2403)
  t230 = extract<31:24>(v2403)
  t231 = extract<23:16>(v2403)
  t232 = extract<15:8>(v2403)
  t233 = extract<63:56>(v2059)
  t234 = extract<55:48>(v2059)
  t235 = extract<47:40>(v2059)
  t236 = extract<39:32>(v2059)
  t237 = extract<31:24>(v2059)
  t238 = extract<23:16>(v2059)
  t239 = extract<15:8>(v2059)
  t240 = extract<63:56>(v2049)
  t241 = extract<55:48>(v2049)
  t242 = extract<47:40>(v2049)
  t243 = extract<39:32>(v2049)
  t244 = extract<31:24>(v2049)
  t245 = extract<23:16>(v2049)
  t246 = extract<15:8>(v2049)
  t247 = extract<63:56>(v2805)
  t248 = extract<55:48>(v2805)
  t249 = extract<47:40>(v2805)
  t250 = extract<39:32>(v2805)
  t251 = extract<31:24>(v2805)
  t252 = extract<23:16>(v2805)
  t253 = extract<15:8>(v2805)
  t254 = extract<63:56>(v2818)
  t255 = extract<55:48>(v2818)
  t256 = extract<47:40>(v2818)
  t257 = extract<39:32>(v2818)
  t258 = extract<31:24>(v2818)
  t259 = extract<23:16>(v2818)
  t260 = extract<15:8>(v2818)
  t261 = extract<63:56>(v2831)
  t262 = extract<55:48>(v2831)
  t263 = extract<47:40>(v2831)
  t264 = extract<39:32>(v2831)
  t265 = extract<31:24>(v2831)
  t266 = extract<23:16>(v2831)
  t267 = extract<15:8>(v2831)
  t268 = extract<63:56>(v2935)
  t269 = extract<55:48>(v2935)
  t270 = extract<47:40>(v2935)
  t271 = extract<39:32>(v2935)
  t272 = extract<31:24>(v2935)
  t273 = extract<23:16>(v2935)
  t274 = extract<15:8>(v2935)
  t275 = extract<63:56>(v2954)
  t276 = extract<55:48>(v2954)
  t277 = extract<47:40>(v2954)
  t278 = extract<39:32>(v2954)
  t279 = extract<31:24>(v2954)
  t280 = extract<23:16>(v2954)
  t281 = extract<15:8>(v2954)
  t282 = extract<63:56>(v2980)
  t283 = extract<55:48>(v2980)
  t284 = extract<47:40>(v2980)
  t285 = extract<39:32>(v2980)
  t286 = extract<31:24>(v2980)
  t287 = extract<23:16>(v2980)
  t288 = extract<15:8>(v2980)
  t289 = extract<63:56>(v2993)
  t290 = extract<55:48>(v2993)
  t291 = extract<47:40>(v2993)
  t292 = extract<39:32>(v2993)
  t293 = extract<31:24>(v2993)
  t294 = extract<23:16>(v2993)
  t295 = extract<15:8>(v2993)
  t296 = extract<63:56>(v3006)
  t297 = extract<55:48>(v3006)
  t298 = extract<47:40>(v3006)
  t299 = extract<39:32>(v3006)
  t300 = extract<31:24>(v3006)
  t301 = extract<23:16>(v3006)
  t302 = extract<15:8>(v3006)
  t303 = extract<63:56>(v6356)
  t304 = extract<55:48>(v6356)
  t305 = extract<47:40>(v6356)
  t306 = extract<39:32>(v6356)
  t307 = extract<31:24>(v6356)
  t308 = extract<23:16>(v6356)
  t309 = extract<15:8>(v6356)
  t310 = (0x4d141e | extract<31:0>(v7002))
  t311 = (v6986 - v6979)
  t312 = ((0x4d141e + extract<31:0>(v7002)) + zext<?>(v7021))
  t313 = (v6986 - v7036)
  t314 = (v7027 - (v7011 + zext<?>(v7045)))
  t315 = extract<63:56>(v8179)
  t316 = extract<55:48>(v8179)
  t317 = extract<47:40>(v8179)
  t318 = extract<39:32>(v8179)
  t319 = extract<31:24>(v8179)
  t320 = extract<23:16>(v8179)
  t321 = extract<15:8>(v8179)
  t322 = extract<63:56>(v7969)
  t323 = extract<55:48>(v7969)
  t324 = extract<47:40>(v7969)
  t325 = extract<39:32>(v7969)
  t326 = extract<31:24>(v7969)
  t327 = extract<23:16>(v7969)
  t328 = extract<15:8>(v7969)
  t329 = extract<63:56>(v8054)
  t330 = extract<55:48>(v8054)
  t331 = extract<47:40>(v8054)
  t332 = extract<39:32>(v8054)
  t333 = extract<31:24>(v8054)
  t334 = extract<23:16>(v8054)
  t335 = extract<15:8>(v8054)
  t336 = extract<63:56>(v8569)
  t337 = extract<55:48>(v8569)
  t338 = extract<47:40>(v8569)
  t339 = extract<39:32>(v8569)
  t340 = extract<31:24>(v8569)
  t341 = extract<23:16>(v8569)
  t342 = extract<15:8>(v8569)
  t343 = extract<63:56>(v8601)
  t344 = extract<55:48>(v8601)
  t345 = extract<47:40>(v8601)
  t346 = extract<39:32>(v8601)
  t347 = extract<31:24>(v8601)
  t348 = extract<23:16>(v8601)
  t349 = extract<15:8>(v8601)
  t350 = extract<63:56>(v8599)
  t351 = extract<55:48>(v8599)
  t352 = extract<47:40>(v8599)
  t353 = extract<39:32>(v8599)
  t354 = extract<31:24>(v8599)
  t355 = extract<23:16>(v8599)
  t356 = extract<15:8>(v8599)
  t357 = extract<63:56>(v8739)
  t358 = extract<55:48>(v8739)
  t359 = extract<47:40>(v8739)
  t360 = extract<39:32>(v8739)
  t361 = extract<31:24>(v8739)
  t362 = extract<23:16>(v8739)
  t363 = extract<15:8>(v8739)
  t364 = extract<63:56>(v8733)
  t365 = extract<55:48>(v8733)
  t366 = extract<47:40>(v8733)
  t367 = extract<39:32>(v8733)
  t368 = extract<31:24>(v8733)
  t369 = extract<23:16>(v8733)
  t370 = extract<15:8>(v8733)
  t371 = extract<63:56>(v8583)
  t372 = extract<55:48>(v8583)
  t373 = extract<47:40>(v8583)
  t374 = extract<39:32>(v8583)
  t375 = extract<31:24>(v8583)
  t376 = extract<23:16>(v8583)
  t377 = extract<15:8>(v8583)
  t378 = extract<63:56>(v8585)
  t379 = extract<55:48>(v8585)
  t380 = extract<47:40>(v8585)
  t381 = extract<39:32>(v8585)
  t382 = extract<31:24>(v8585)
  t383 = extract<23:16>(v8585)
  t384 = extract<15:8>(v8585)
  t385 = extract<63:56>(v8591)
  t386 = extract<55:48>(v8591)
  t387 = extract<47:40>(v8591)
  t388 = extract<39:32>(v8591)
  t389 = extract<31:24>(v8591)
  t390 = extract<23:16>(v8591)
  t391 = extract<15:8>(v8591)
  t392 = extract<63:56>(v9087)
  t393 = extract<55:48>(v9087)
  t394 = extract<47:40>(v9087)
  t395 = extract<39:32>(v9087)
  t396 = extract<31:24>(v9087)
  t397 = extract<23:16>(v9087)
  t398 = extract<15:8>(v9087)
  t399 = extract<63:56>(v8736)
  t400 = extract<55:48>(v8736)
  t401 = extract<47:40>(v8736)
  t402 = extract<39:32>(v8736)
  t403 = extract<31:24>(v8736)
  t404 = extract<23:16>(v8736)
  t405 = extract<15:8>(v8736)
  t406 = extract<63:56>(v11679)
  t407 = extract<55:48>(v11679)
  t408 = extract<47:40>(v11679)
  t409 = extract<39:32>(v11679)
  t410 = extract<31:24>(v11679)
  t411 = extract<23:16>(v11679)
  t412 = extract<15:8>(v11679)
  t413 = (v11969 - v11976)
  t414 = extract<63:56>(v12008)
  t415 = extract<55:48>(v12008)
  t416 = extract<47:40>(v12008)
  t417 = extract<39:32>(v12008)
  t418 = extract<31:24>(v12008)
  t419 = extract<23:16>(v12008)
  t420 = extract<15:8>(v12008)
  t421 = extract<63:56>(v12034)
  t422 = extract<55:48>(v12034)
  t423 = extract<47:40>(v12034)
  t424 = extract<39:32>(v12034)
  t425 = extract<31:24>(v12034)
  t426 = extract<23:16>(v12034)
  t427 = extract<15:8>(v12034)
  t428 = (((v11894 == 1) ? 0x1 : 0x0) & 0x1)
  t429 = zext<?>(v12125)
  t430 = (extract<31:0>(v12083) & v12126)
  t431 = extract<63:56>(v12130)
  t432 = extract<55:48>(v12130)
  t433 = extract<47:40>(v12130)
  t434 = extract<39:32>(v12130)
  t435 = extract<31:24>(v12129)
  t436 = extract<23:16>(v12129)
  t437 = extract<15:8>(v12129)
  t438 = extract<63:56>(v12159)
  t439 = extract<55:48>(v12159)
  t440 = extract<47:40>(v12159)
  t441 = extract<39:32>(v12159)
  t442 = extract<31:24>(v12159)
  t443 = extract<23:16>(v12159)
  t444 = extract<15:8>(v12159)
  t445 = extract<63:56>(v12273)
  t446 = extract<55:48>(v12273)
  t447 = extract<47:40>(v12273)
  t448 = extract<39:32>(v12273)
  t449 = extract<31:24>(v12273)
  t450 = extract<23:16>(v12273)
  t451 = extract<15:8>(v12273)
  t452 = extract<63:56>(v12784)
  t453 = extract<55:48>(v12784)
  t454 = extract<47:40>(v12784)
  t455 = extract<39:32>(v12784)
  t456 = extract<31:24>(v12784)
  t457 = extract<23:16>(v12784)
  t458 = extract<15:8>(v12784)
  t459 = extract<63:56>(v12995)
  t460 = extract<55:48>(v12995)
  t461 = extract<47:40>(v12995)
  t462 = extract<39:32>(v12995)
  t463 = extract<31:24>(v12995)
  t464 = extract<23:16>(v12995)
  t465 = extract<15:8>(v12995)
  t466 = extract<63:56>(v13066)
  t467 = extract<55:48>(v13066)
  t468 = extract<47:40>(v13066)
  t469 = extract<39:32>(v13066)
  t470 = extract<63:56>(v13159)
  t471 = extract<55:48>(v13159)
  t472 = extract<47:40>(v13159)
  t473 = extract<39:32>(v13159)
  t474 = extract<31:24>(v13159)
  t475 = extract<23:16>(v13159)
  t476 = extract<15:8>(v13159)
  t477 = extract<63:56>(v13253)
  t478 = extract<55:48>(v13253)
  t479 = extract<47:40>(v13253)
  t480 = extract<39:32>(v13253)
  t481 = extract<31:24>(v13253)
  t482 = extract<23:16>(v13253)
  t483 = extract<15:8>(v13253)
  t484 = extract<31:0>(v13318)
  t485 = (v13304 - v13297)
  t486 = (extract<31:0>(v13318) + zext<?>(v13337))
  t487 = (v13343 - (v13327 + zext<?>(v13361)))
  t488 = extract<63:56>(v13418)
  t489 = extract<55:48>(v13418)
  t490 = extract<47:40>(v13418)
  t491 = extract<39:32>(v13418)
  t492 = extract<31:24>(v13418)
  t493 = extract<23:16>(v13418)
  t494 = extract<15:8>(v13418)
  t495 = extract<63:56>(v13518)
  t496 = extract<55:48>(v13518)
  t497 = extract<47:40>(v13518)
  t498 = extract<39:32>(v13518)
  t499 = extract<31:24>(v13518)
  t500 = extract<23:16>(v13518)
  t501 = extract<15:8>(v13518)
  t502 = (0x69 & v12129)
  t503 = (v13548 & 0x1)
  t504 = extract<63:56>(v13587)
  t505 = extract<55:48>(v13587)
  t506 = extract<47:40>(v13587)
  t507 = extract<39:32>(v13587)
  t508 = extract<31:24>(v13587)
  t509 = extract<23:16>(v13587)
  t510 = extract<15:8>(v13587)
  t511 = extract<63:56>(v13731)
  t512 = extract<55:48>(v13731)
  t513 = extract<47:40>(v13731)
  t514 = extract<39:32>(v13731)
  t515 = extract<31:24>(v13731)
  t516 = extract<23:16>(v13731)
  t517 = extract<15:8>(v13731)
  t518 = extract<63:56>(v14057)
  t519 = extract<55:48>(v14057)
  t520 = extract<47:40>(v14057)
  t521 = extract<39:32>(v14057)
  t522 = extract<31:24>(v14057)
  t523 = extract<23:16>(v14057)
  t524 = extract<15:8>(v14057)
  t525 = extract<63:56>(v14089)
  t526 = extract<55:48>(v14089)
  t527 = extract<47:40>(v14089)
  t528 = extract<39:32>(v14089)
  t529 = extract<31:24>(v14089)
  t530 = extract<23:16>(v14089)
  t531 = extract<15:8>(v14089)
  t532 = extract<63:56>(v14087)
  t533 = extract<55:48>(v14087)
  t534 = extract<47:40>(v14087)
  t535 = extract<39:32>(v14087)
  t536 = extract<31:24>(v14087)
  t537 = extract<23:16>(v14087)
  t538 = extract<15:8>(v14087)
  t539 = extract<7:0>(v14235)
  t540 = (0x2 * extract<7:0>(v14235))
  t541 = (0x3 * extract<7:0>(v14235))
  t542 = (0x4 * extract<7:0>(v14235))
  t543 = (0x5 * extract<7:0>(v14235))
  t544 = (0x6 * extract<7:0>(v14235))
  t545 = (0x7 * extract<7:0>(v14235))
  t546 = (0x8 * extract<7:0>(v14235))
  t547 = (0x9 * extract<7:0>(v14235))
  t548 = (0xa * extract<7:0>(v14235))
  t549 = (0xb * extract<7:0>(v14235))
  t550 = (0xc * extract<7:0>(v14235))
  t551 = (0xd * extract<7:0>(v14235))
  t552 = (0xe * extract<7:0>(v14235))
  t553 = (0xf * extract<7:0>(v14235))
  t554 = (0x10 * extract<7:0>(v14235))
  t555 = (0x11 * extract<7:0>(v14235))
  t556 = (0x12 * extract<7:0>(v14235))
  t557 = (0x13 * extract<7:0>(v14235))
  t558 = (0x14 * extract<7:0>(v14235))
  t559 = (0x15 * extract<7:0>(v14235))
  t560 = (0x16 * extract<7:0>(v14235))
  t561 = (0x17 * extract<7:0>(v14235))
  t562 = (0x18 * extract<7:0>(v14235))
  t563 = (0x19 * extract<7:0>(v14235))
  t564 = (0x1a * extract<7:0>(v14235))
  t565 = (0x1b * extract<7:0>(v14235))
  t566 = (0x1c * extract<7:0>(v14235))
  t567 = (0x1d * extract<7:0>(v14235))
  t568 = (0x1e * extract<7:0>(v14235))
  t569 = (0x1f * extract<7:0>(v14235))
  t570 = (0x20 * extract<7:0>(v14235))
  t571 = (0x21 * extract<7:0>(v14235))
  t572 = (0x22 * extract<7:0>(v14235))
  t573 = (0x23 * extract<7:0>(v14235))
  t574 = (0x24 * extract<7:0>(v14235))
  t575 = (0x25 * extract<7:0>(v14235))
  t576 = (0x26 * extract<7:0>(v14235))
  t577 = (0x27 * extract<7:0>(v14235))
  t578 = (0x28 * extract<7:0>(v14235))
  t579 = (0x29 * extract<7:0>(v14235))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402295fc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d23801: mov rbp, rsp
    rbp = v2770;

    // 0x141d2380b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d23816: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141d2381f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141d23828: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x141d23831: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141d23839: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141d23864: mov rbx, rcx
    rbx = v2879;

    // 0x141d2387b: mov rax, rsi
    rax = v2844;

    // 0x141d2387e: mov r15, rsi
    r15 = v2844;

    // 0x141d23898: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x141d238a8: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141d238b0: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141d238bf: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141d238ce: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141d238dd: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x141d238ec: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141d2398b: mov rdi, rdx
    rdi = v3175;

    // 0x141d239a8: mov rcx, rdi
    rcx = v3183;

    // 0x141d239ab: mov r9, rdi
    r9 = v3183;

    // 0x141d239cd: mov rdx, rsi
    rdx = v2952;

    // 0x141d239d7: mov r11, rsi
    r11 = v2952;

    // 0x141d23a8a: sub rcx, rax
    rcx = v3468;

    // 0x141d23a9a: add rax, r14
    rax = v2892;

    // 0x141d23ada: mov r10, r15
    r10 = v3555;

    // 0x141d23ae0: mov rcx, r10
    rcx = v3559;

    // 0x141d23b04: mov rdi, r14
    rdi = v3506;

    // 0x141d23b07: mov rdx, r14
    rdx = v3506;

    // 0x141d23b11: mov rcx, rdi
    rcx = v3611;

    // 0x141d23b18: mov r14, rdi
    r14 = v3611;

    // 0x141d23b2f: mov rax, rdx
    rax = v3602;

    // 0x141d23b39: mov rcx, rax
    rcx = v3658;

    // 0x141d23b40: mov rdi, rax
    rdi = v3658;

    // 0x141d23b58: mov rax, rdi
    rax = v3698;

    // 0x141d23b65: mov rdi, rdx
    rdi = v3602;

    // 0x141d23b68: mov rsi, rdx
    rsi = v3602;

    // 0x141d23b79: mov rcx, rdi
    rcx = v3735;

    // 0x141d23b80: mov r13, rdi
    r13 = v3735;

    // 0x141d23bb2: mov r8, qword ptr [rbp - 0x20]
    r8 = v3415;

    // 0x141d23bd9: mov rcx, rsi
    rcx = v3859;

    // 0x141d23be0: mov r13, rsi
    r13 = v3859;

    // 0x141d23c13: sub rbx, r9
    rbx = v3938;

    // 0x141d23c27: add rax, r12
    rax = v3956;

    // 0x141d23c38: mov r9, qword ptr [rbp - 0x38]
    r9 = v2846;

    // 0x141d23c3f: mov rax, qword ptr [rbp - 0x50]
    rax = v2844;

    // 0x141d23c46: mov rdx, r15
    rdx = v4000;

    // 0x141d23c59: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2967;

    // 0x141d23c6f: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2952;

    // 0x141d23c76: mov rsi, r13
    rsi = v4054;

    // 0x141d23c8f: sub rdi, rcx
    rdi = v4083;

    // 0x141d23cbf: mov r11, r8
    r11 = v3811;

    // 0x141d23cc9: sub rdi, rcx
    rdi = v4150;

    // 0x141d23ccc: sub rdi, rdx
    rdi = v4158;

    // 0x141d23cdc: mov r10, qword ptr [rbp - 0x30]
    r10 = v3920;

    // 0x141d23ce4: add rsi, r14
    rsi = v4176;

    // 0x141d23cea: add rbx, rcx
    rbx = v4198;

    // 0x141d23ced: add rbx, rdx
    rbx = v4206;

    // 0x141d23cf0: mov r8, qword ptr [rbp - 0x18]
    r8 = v2881;

    // 0x141d23cf8: add rbx, rsi
    rbx = v4214;

    // 0x141d23d08: mov rdx, r15
    rdx = v4000;

    // 0x141d23d27: add rdx, rsi
    rdx = v4238;

    // 0x141d23d4e: add r14, rdx
    r14 = v4279;

    // 0x141d23d5f: mov r10, r8
    r10 = v4222;

    // 0x141d23d65: add r14, r15
    r14 = v4360;

    // 0x141d23d89: mov r8, r9
    r8 = v3989;

    // 0x141d23da0: mov r9, r11
    r9 = v4144;

    // 0x141d23db0: mov r15, r8
    r15 = v4405;

    // 0x141d23db6: sub rcx, rdx
    rcx = v4442;

    // 0x141d23dc9: add rax, rdx
    rax = v4468;

    // 0x141d23ddd: add rcx, rsi
    rcx = v4486;

    // 0x141d23df1: mov r8, qword ptr [rbp - 0x90]
    r8 = v2967;

    // 0x141d23df8: mov r14, r8
    r14 = v4519;

    // 0x141d23dfb: xor r14, rdx
    r14 = v4517;

    // 0x141d23e02: mov rcx, r14
    rcx = v4530;

    // 0x141d23e09: mov rax, r14
    rax = v4530;

    // 0x141d23e1d: mov rdi, r8
    rdi = v4519;

    // 0x141d23e20: xor rdi, rsi
    rdi = v4559;

    // 0x141d23e27: mov rcx, rdi
    rcx = v4570;

    // 0x141d23e2e: mov r12, rdi
    r12 = v4570;

    // 0x141d23e59: mov r11, qword ptr [rbp - 0x48]
    r11 = v4032;

    // 0x141d23e6b: add rsi, r13
    rsi = v4633;

    // 0x141d23e6e: mov rdx, r15
    rdx = v4440;

    // 0x141d23e85: sub r13, rsi
    r13 = v4629;

    // 0x141d23e92: mov r14, r8
    r14 = v4519;

    // 0x141d23e95: xor r14, rsi
    r14 = v4695;

    // 0x141d23e9c: mov rcx, r14
    rcx = v4706;

    // 0x141d23ea3: mov rdi, r14
    rdi = v4706;

    // 0x141d23eb7: add r15, r13
    r15 = v4735;

    // 0x141d23ede: mov rsi, r8
    rsi = v4519;

    // 0x141d23ee1: xor rsi, rax
    rsi = v4780;

    // 0x141d23ee8: mov rcx, rsi
    rcx = v4791;

    // 0x141d23eef: mov rdi, rsi
    rdi = v4791;

    // 0x141d23f10: mov r9, qword ptr [rbp - 0x28]
    r9 = v3968;

    // 0x141d23f22: mov rsi, r11
    rsi = v4627;

    // 0x141d23f40: mov rax, r8
    rax = v4519;

    // 0x141d23f43: xor rax, rdi
    rax = v4883;

    // 0x141d23f4a: mov rcx, rax
    rcx = v4894;

    // 0x141d23f51: mov r14, rax
    r14 = v4894;

    // 0x141d23f65: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3415;

    // 0x141d23f79: mov rax, qword ptr [rbp - 0x10]
    rax = v2892;

    // 0x141d23fa4: mov r8, rcx
    r8 = v4985;

    // 0x141d23fb5: mov rax, r10
    rax = v4977;

    // 0x141d23fb8: xor rax, rdx
    rax = v5005;

    // 0x141d23fbf: mov rcx, rax
    rcx = v5016;

    // 0x141d23fc6: mov r9, rax
    r9 = v5016;

    // 0x141d23fdd: mov rdi, r10
    rdi = v4977;

    // 0x141d23fe0: mov r11, r10
    r11 = v4977;

    // 0x141d23fe3: xor rdi, rax
    rdi = v5052;

    // 0x141d23fea: mov rcx, rdi
    rcx = v5065;

    // 0x141d23ff1: mov r10, rdi
    r10 = v5065;

    // 0x141d2400a: mov r12, qword ptr [rbp - 0x18]
    r12 = v2881;

    // 0x141d24014: sub r13, r15
    r13 = v4687;

    // 0x141d24021: add r14, r13
    r14 = v5132;

    // 0x141d24055: mov rdi, r11
    rdi = v5056;

    // 0x141d24058: mov rax, r11
    rax = v5056;

    // 0x141d2405b: xor rdi, rdx
    rdi = v5195;

    // 0x141d24062: mov rcx, rdi
    rcx = v5208;

    // 0x141d24069: mov r10, rdi
    r10 = v5208;

    // 0x141d240a5: mov rdi, rax
    rdi = v5199;

    // 0x141d240a8: mov rdx, rax
    rdx = v5199;

    // 0x141d240b2: xor rdi, r8
    rdi = v5291;

    // 0x141d240b9: mov rcx, rdi
    rcx = v5315;

    // 0x141d240c0: mov r10, rdi
    r10 = v5315;

    // 0x141d240f5: mov r11, rax
    r11 = v5393;

    // 0x141d24102: xor rdx, rax
    rdx = v5402;

    // 0x141d24109: mov rcx, rdx
    rcx = v5411;

    // 0x141d24110: mov r10, rdx
    r10 = v5411;

    // 0x141d2412b: mov r9, qword ptr [rbp - 0x30]
    r9 = v3920;

    // 0x141d2413c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3602;

    // 0x141d2414a: mov rcx, rdi
    rcx = v5489;

    // 0x141d24151: mov rdx, rdi
    rdx = v5489;

    // 0x141d2416a: sub r13, r14
    r13 = v5124;

    // 0x141d24177: add rax, r13
    rax = v5555;

    // 0x141d24185: add r13, rdx
    r13 = v5529;

    // 0x141d24188: sub r13, rax
    r13 = v5588;

    // 0x141d24198: add rsi, qword ptr [rbp - 0xb8]
    rsi = v2792;

    // 0x141d2419f: add rsi, qword ptr [rbp - 0x60]
    rsi = v5614;

    // 0x141d241a3: add rsi, r15
    rsi = v5622;

    // 0x141d241a6: add rsi, r14
    rsi = v5630;

    // 0x141d241a9: add rsi, rax
    rsi = v5638;

    // 0x141d241c1: add rax, rcx
    rax = v5656;

    // 0x141d241d2: mov r14, qword ptr [rbp - 0x38]
    r14 = v2846;

    // 0x141d2420b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2805;

    // 0x141d2420f: sub rdi, rdx
    rdi = t1;

    // 0x141d2421b: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4962;

    // 0x141d24222: mov rsi, rbx
    rsi = v5791;

    // 0x141d24228: mov rcx, rdi
    rcx = v5766;

    // 0x141d2422b: mov r13, qword ptr [rbp - 0x48]
    r13 = v4032;

    // 0x141d24233: add rdx, rcx
    rdx = v5757;

    // 0x141d24239: mov r12, qword ptr [rbp - 0x58]
    r12 = v4647;

    // 0x141d24241: add rcx, rsi
    rcx = v5828;

    // 0x141d24244: mov r10, rsi
    r10 = v5828;

    // 0x141d24247: sub rdi, rcx
    rdi = v5766;

    // 0x141d2424a: mov rsi, rdi
    rsi = v5842;

    // 0x141d2424d: mov r8, rdi
    r8 = v5842;

    // 0x141d24250: mov rax, qword ptr [rbp - 0x28]
    rax = v4985;

    // 0x141d24261: mov rdi, rbx
    rdi = v5791;

    // 0x141d2426a: sub rdi, rsi
    rdi = v5886;

    // 0x141d2426d: sub rdi, r10
    rdi = v5894;

    // 0x141d24270: add r10, rdx
    r10 = v5810;

    // 0x141d24273: mov rcx, r8
    rcx = v5852;

    // 0x141d24276: sub rcx, rsi
    rcx = v5918;

    // 0x141d24279: add r10, rsi
    r10 = v5910;

    // 0x141d24281: sub rcx, rdi
    rcx = v5920;

    // 0x141d24284: add r10, rdi
    r10 = v5928;

    // 0x141d24287: mov rdx, r11
    rdx = v5400;

    // 0x141d2428a: or rdx, r9
    rdx = v5471;

    // 0x141d24291: mov r11, rdx
    r11 = v5958;

    // 0x141d24294: add r10, rcx
    r10 = v5948;

    // 0x141d242ab: mov r8, qword ptr [rbp - 0x78]
    r8 = v2818;

    // 0x141d242af: sub r8, rcx
    r8 = t2;

    // 0x141d242bc: add r8, rsi
    r8 = t3;

    // 0x141d242bf: mov rdi, r8
    rdi = v6011;

    // 0x141d242c6: add rcx, rdi
    rcx = v5992;

    // 0x141d242c9: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2935;

    // 0x141d242cd: mov rdx, rbx
    rdx = v6033;

    // 0x141d242d0: sub rdx, rcx
    rdx = t4;

    // 0x141d242d3: add rdx, rsi
    rdx = t5;

    // 0x141d242da: add rdi, rdx
    rdi = v6053;

    // 0x141d242dd: sub r8, rdi
    r8 = v6011;

    // 0x141d242e0: mov rdi, r8
    rdi = v6065;

    // 0x141d242e7: mov r13, rax
    r13 = v5854;

    // 0x141d242f7: sub rbx, r9
    rbx = t6;

    // 0x141d2430a: sub r9, rdx
    r9 = v6108;

    // 0x141d2430d: sub r9, rdi
    r9 = v6116;

    // 0x141d2431d: add rdx, rcx
    rdx = v6025;

    // 0x141d24320: sub r8, rdi
    r8 = v6065;

    // 0x141d24323: add rdx, rdi
    rdx = v6142;

    // 0x141d24326: mov r12, qword ptr [rbp - 0x10]
    r12 = v5142;

    // 0x141d2432e: sub r8, rsi
    r8 = v6150;

    // 0x141d24331: add rdx, rsi
    rdx = v6158;

    // 0x141d24341: mov rdx, r11
    rdx = v5969;

    // 0x141d2434c: add rcx, r8
    rcx = v6190;

    // 0x141d24353: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2831;

    // 0x141d24357: mov r11, qword ptr [rbp - 0x50]
    r11 = v2844;

    // 0x141d2435b: sub rcx, r11
    rcx = t7;

    // 0x141d2435e: sub rcx, r15
    rcx = t8;

    // 0x141d2436b: add rax, rcx
    rax = t9;

    // 0x141d2436e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4032;

    // 0x141d24372: mov rcx, rsi
    rcx = v6264;

    // 0x141d24375: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4647;

    // 0x141d24379: or rcx, rdi
    rcx = v6268;

    // 0x141d2437c: or rcx, r12
    rcx = v6166;

    // 0x141d2437f: mov r8, r13
    r8 = v6079;

    // 0x141d24382: or rcx, r13
    rcx = v6079;

    // 0x141d24385: or rcx, rdx
    rcx = v6198;

    // 0x141d2438c: mov r14, rcx
    r14 = v6300;

    // 0x141d24399: add rax, rbx
    rax = t10;

    // 0x141d243ac: or rcx, rdx
    rcx = v6338;

    // 0x141d243af: imul rcx, rax
    rcx = v6308;

    // 0x141d243b3: add r10, rcx
    r10 = t11;

    // 0x141d243ce: mov r13, rsi
    r13 = v6264;

    // 0x141d243d7: or rdx, rdi
    rdx = v6394;

    // 0x141d243da: or rdx, r8
    rdx = v6396;

    // 0x141d243e4: mov rdi, rdx
    rdi = v6403;

    // 0x141d243e7: or rdi, r12
    rdi = v6421;

    // 0x141d243ea: or rdi, qword ptr [rbp - 0x20]
    rdi = v6423;

    // 0x141d243ee: imul rdi, r11
    rdi = v6236;

    // 0x141d24414: mov r10, qword ptr [rbp - 0x88]
    r10 = v3602;

    // 0x141d2441b: mov r8, r10
    r8 = v6468;

    // 0x141d24425: mov rcx, r8
    rcx = v6479;

    // 0x141d2442c: mov rsi, r8
    rsi = v6479;

    // 0x141d2444a: mov rcx, r10
    rcx = v6524;

    // 0x141d24451: mov r9, r10
    r9 = v6524;

    // 0x141d2448a: mov r15, qword ptr [rbp - 0x18]
    r15 = v5738;

    // 0x141d2448e: add r14, r15
    r14 = v6605;

    // 0x141d2449e: mov rax, r11
    rax = v6236;

    // 0x141d244ae: mov rsi, r11
    rsi = v6236;

    // 0x141d244b7: mov r9, rsi
    r9 = v6650;

    // 0x141d244c4: mov rsi, r10
    rsi = v6597;

    // 0x141d244e6: mov r8, r11
    r8 = v6236;

    // 0x141d2452c: mov rax, r11
    rax = v6236;

    // 0x141d24548: add rax, rdx
    rax = v6454;

    // 0x141d24552: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4962;

    // 0x141d24559: mov rcx, r9
    rcx = v6898;

    // 0x141d2455c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2993;

    // 0x141d24563: or rcx, r8
    rcx = t12;

    // 0x141d24566: lea rax, [r9 + r8]
    rax = t13;

    // 0x141d2456a: mov rdx, rax
    rdx = v6911;

    // 0x141d2456d: sub rax, rcx
    rax = t14;

    // 0x141d24570: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2846;

    // 0x141d2457a: mov rsi, r15
    rsi = v6605;

    // 0x141d24580: mov r15, qword ptr [rbp - 0x98]
    r15 = v2954;

    // 0x141d24587: sub r15, rsi
    r15 = v6949;

    // 0x141d2458a: mov rcx, r15
    rcx = v6951;

    // 0x141d24591: add rsi, rcx
    rsi = v6961;

    // 0x141d24594: mov r11, rsi
    r11 = v6965;

    // 0x141d245a1: mov rdi, r8
    rdi = v6902;

    // 0x141d245a4: and rdi, rsi
    rdi = t15;

    // 0x141d245a7: and rdx, rsi
    rdx = t16;

    // 0x141d245aa: mov r13, r9
    r13 = v6898;

    // 0x141d245b1: shr r8, 0x29
    r8 = t17;

    // 0x141d245b8: or ebx, r8d
    rbx = t18;

    // 0x141d245be: adc r13d, r8d
    r13 = t19;

    // 0x141d245c1: and rax, rsi
    rax = t20;

    // 0x141d245c7: sbb r13d, ebx
    r13 = t21;

    // 0x141d245ca: shl r13, 0x29
    r13 = t22;

    // 0x141d245ce: or r13, rax
    r13 = t23;

    // 0x141d245d1: sub r15, rcx
    r15 = v6951;

    // 0x141d245d4: mov rcx, r9
    rcx = v6898;

    // 0x141d24602: mov r10, r13
    r10 = v7067;

    // 0x141d24609: sub r10, r11
    r10 = v7147;

    // 0x141d24611: sub r15, r10
    r15 = v7074;

    // 0x141d24614: mov r9, r15
    r9 = v7172;

    // 0x141d2461c: add r11, r10
    r11 = v7168;

    // 0x141d2461f: add r11, r9
    r11 = v7182;

    // 0x141d24671: sub rdx, qword ptr [rbp - 0x18]
    rdx = v7345;

    // 0x141d2467b: add rdx, rax
    rdx = v7352;

    // 0x141d2467e: sub rdx, r10
    rdx = v7375;

    // 0x141d24681: sub rdx, r9
    rdx = v7383;

    // 0x141d24684: sub r15, r9
    r15 = v7172;

    // 0x141d24687: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5142;

    // 0x141d2468f: add r11, rdx
    r11 = v7409;

    // 0x141d24692: sub r15, rdx
    r15 = v7399;

    // 0x141d2469a: add r15, r11
    r15 = v7413;

    // 0x141d246ae: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2967;

    // 0x141d246b5: mov rax, rcx
    rax = v7454;

    // 0x141d246bc: mov r9, qword ptr [rbp - 0xd8]
    r9 = v6403;

    // 0x141d246c7: mov r8, rcx
    r8 = v7454;

    // 0x141d246e0: add r9, rax
    r9 = v7458;

    // 0x141d246ef: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3183;

    // 0x141d246f6: add rcx, rax
    rcx = v7500;

    // 0x141d246f9: add rcx, rsi
    rcx = v7502;

    // 0x141d24700: mov rdi, rsi
    rdi = v7472;

    // 0x141d24703: sub rdi, rcx
    rdi = v7522;

    // 0x141d24706: add rdi, r8
    rdi = v7496;

    // 0x141d24709: add rsi, rax
    rsi = v7492;

    // 0x141d2470c: add r9, rcx
    r9 = v7518;

    // 0x141d2470f: sub rsi, rcx
    rsi = v7540;

    // 0x141d24735: add r9, rdi
    r9 = v7583;

    // 0x141d2473e: mov rax, qword ptr [rbp - 0x50]
    rax = v2844;

    // 0x141d24747: mov r10, rcx
    r10 = v7575;

    // 0x141d24766: mov r15, qword ptr [rbp - 0x128]
    r15 = v4368;

    // 0x141d2476d: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4498;

    // 0x141d24778: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6650;

    // 0x141d247d0: sub rsi, rdi
    rsi = v7556;

    // 0x141d247d3: add rsi, rax
    rsi = v7805;

    // 0x141d247d6: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5471;

    // 0x141d247de: add rsi, r9
    rsi = v7587;

    // 0x141d247e7: mov r9, qword ptr [rbp - 0x138]
    r9 = v2980;

    // 0x141d247ee: mov r8, qword ptr [rbp - 0x88]
    r8 = v3602;

    // 0x141d247f5: sub r9, r8
    r9 = t24;

    // 0x141d247fb: mov r15, qword ptr [rbp - 0x48]
    r15 = v4032;

    // 0x141d24807: mov r12, qword ptr [rbp - 0x28]
    r12 = v4985;

    // 0x141d2480b: or rax, r12
    rax = v7873;

    // 0x141d2480e: mov rdx, r9
    rdx = v7852;

    // 0x141d24811: imul rdx, rax
    rdx = v7889;

    // 0x141d24815: mov r10, qword ptr [rbp - 0x148]
    r10 = v3006;

    // 0x141d2481c: mov rdi, r10
    rdi = v7895;

    // 0x141d2481f: sub rdi, r8
    rdi = t25;

    // 0x141d24822: add r8, rdx
    r8 = t26;

    // 0x141d24825: sub rdi, rdx
    rdi = t27;

    // 0x141d24828: sub r9, rdx
    r9 = t28;

    // 0x141d2482b: mov rdx, r9
    rdx = v7923;

    // 0x141d2482e: mov r14, qword ptr [rbp - 0x10]
    r14 = v5142;

    // 0x141d24836: add r8, rdi
    r8 = v7907;

    // 0x141d24839: sub rdx, rdi
    rdx = v7931;

    // 0x141d2483c: mov r11, qword ptr [rbp - 0x40]
    r11 = v5969;

    // 0x141d24844: add rdx, r8
    rdx = v7939;

    // 0x141d24847: mov r8, rdx
    r8 = v7961;

    // 0x141d24858: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2993;

    // 0x141d2485f: sub r9, r13
    r9 = t29;

    // 0x141d24862: imul rax, r9
    rax = v7982;

    // 0x141d24866: sub rdx, r13
    rdx = t30;

    // 0x141d24869: sub rdx, rax
    rdx = t31;

    // 0x141d24876: add rdi, rdx
    rdi = t32;

    // 0x141d24879: lea rdx, [rax + r13]
    rdx = t33;

    // 0x141d2487d: sub r9, rax
    r9 = t34;

    // 0x141d24884: add rdx, rdi
    rdx = v8020;

    // 0x141d24887: sub r9, rdi
    r9 = v8022;

    // 0x141d2488e: add r9, rdx
    r9 = v8034;

    // 0x141d24894: mov r13, r12
    r13 = v7880;

    // 0x141d2489a: mov rax, r10
    rax = v7895;

    // 0x141d2489d: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5199;

    // 0x141d248a4: sub rax, rdx
    rax = v8078;

    // 0x141d248a7: or rcx, r11
    rcx = v7955;

    // 0x141d248ae: add rcx, rdx
    rcx = v8080;

    // 0x141d248b1: mov rax, qword ptr [rbp - 0x108]
    rax = v5364;

    // 0x141d248c6: mov r12, qword ptr [rbp - 0x140]
    r12 = v2673;

    // 0x141d248cd: mov r10, qword ptr [rbp - 0x60]
    r10 = v5679;

    // 0x141d248d5: mov rax, qword ptr [rbp - 0xf0]
    rax = v5971;

    // 0x141d248e1: mov rax, qword ptr [rbp - 0x78]
    rax = v6215;

    // 0x141d248ea: mov rax, qword ptr [rbp - 0xe8]
    rax = v6607;

    // 0x141d248f6: mov rax, qword ptr [rbp - 0x80]
    rax = v6356;

    // 0x141d24902: mov rax, qword ptr [rbp - 0xe0]
    rax = v6879;

    // 0x141d24911: mov rax, qword ptr [rbp - 0x98]
    rax = v7433;

    // 0x141d24949: or rax, rbx
    rax = v8271;

    // 0x141d24956: imul rcx, rax
    rcx = v8280;

    // 0x141d24985: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5529;

    // 0x141d24989: sub rsi, rax
    rsi = v8321;

    // 0x141d2499d: add rax, qword ptr [rbp - 0xb8]
    rax = v2792;

    // 0x141d249b1: add rdx, rcx
    rdx = v8355;

    // 0x141d249d2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4647;

    // 0x141d249d6: or rcx, r13
    rcx = v8069;

    // 0x141d249e3: add rax, rdi
    rax = v8407;

    // 0x141d249ea: sub rdi, rcx
    rdi = v8394;

    // 0x141d249ed: mov rdx, rcx
    rdx = v8417;

    // 0x141d249fa: add rax, rdi
    rax = v8431;

    // 0x141d24a01: mov rcx, r15
    rcx = v7862;

    // 0x141d24a12: sub rdi, rax
    rdi = v8421;

    // 0x141d24a15: add rdi, rsi
    rdi = v8447;

    // 0x141d24a1c: add rcx, qword ptr [rbp - 0xb0]
    rcx = v2952;

    // 0x141d24a23: add rcx, rdx
    rcx = v8473;

    // 0x141d24a26: add rcx, rax
    rcx = v8481;

    // 0x141d24a29: add rcx, rdi
    rcx = v8489;

    // 0x141d24a43: pop rbp
    rbp = v2057;

    // 0x140457aef: mov rsp, r12
    rsp = v8125;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8140;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8153;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8166;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8179;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8205;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7831;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7969;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8054;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8101;

    // 0x1401b8e7e: mov rdi, rdx
    rdi = v8605;

    // 0x1401b8e81: mov rsi, rcx
    rsi = v8549;

    // 0x1401b8e8e: mov rdx, r8
    rdx = v8555;

    // 0x1401b8e95: mov rbx, rdx
    rbx = v8679;

    // 0x1401b8e9c: mov rcx, rdx
    rcx = v8679;

    // 0x1401b8ea3: mov r10, rbx
    r10 = v8685;

    // 0x1401b8fa9: pop rbx
    rbx = v8599;

    // 0x1401b8faa: pop rdi
    rdi = v8601;

    // 0x1401b8fab: pop rsi
    rsi = v8569;

    // 0x14038d0ae: pop rax
    rax = v8718;

    // 0x14038d0c9: pop rax
    rax = v8965;

    // 0x14038d18b: pop rbx
    rbx = v8733;

    // 0x14038d18c: pop rax
    rax = v9012;

    // 0x14284f00d: mov rax, qword ptr [r12]
    rax = v9361;

    // 0x141debb2d: mov rbp, rsp
    rbp = v9454;

    // 0x141debb37: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v8999;

    // 0x141debb46: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v9074;

    // 0x141debb4e: mov r14, qword ptr [r12 + 0x198]
    r14 = v9415;

    // 0x141debb6a: mov rax, r8
    rax = v9502;

    // 0x141debbab: mov r9, rdi
    r9 = v9574;

    // 0x141debbc1: mov r11, rdi
    r11 = v9595;

    // 0x141debbdb: mov rax, rdi
    rax = v9616;

    // 0x141debbde: or rax, r9
    rax = v9576;

    // 0x141debbe8: add r10, rax
    r10 = v9642;

    // 0x141debbfc: mov rcx, rdx
    rcx = v9489;

    // 0x141debc12: imul rdx, r11
    rdx = v9698;

    // 0x141debc27: mov rcx, rsi
    rcx = v9476;

    // 0x141debc4f: mov rbx, r9
    rbx = v9576;

    // 0x141debca2: imul rsi, rdx
    rsi = v9892;

    // 0x141debce0: imul rdi, r11
    rdi = v9942;

    // 0x141debcfb: mov rsi, rcx
    rsi = v10016;

    // 0x141debcfe: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v9090;

    // 0x141debd0f: mov rcx, rdx
    rcx = v10026;

    // 0x141debd19: mov r12, rdx
    r12 = v10026;

    // 0x141debd31: mov rax, r10
    rax = v10081;

    // 0x141debd3f: mov rdi, r14
    rdi = v10094;

    // 0x141debd46: add rdi, r9
    rdi = v10077;

    // 0x141debd49: mov r11, rdi
    r11 = v10107;

    // 0x141debd4c: add rdi, rax
    rdi = v10087;

    // 0x141debd90: mov r8, rdi
    r8 = v10117;

    // 0x141debdd8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10026;

    // 0x141debdea: mov rax, rdx
    rax = v10341;

    // 0x141debded: mov r12, rdx
    r12 = v10341;

    // 0x141debe00: mov r10, rcx
    r10 = v10149;

    // 0x141debe71: mov rdx, rax
    rdx = v10602;

    // 0x141debe7e: mov r11, qword ptr [rbp - 0x38]
    r11 = v9491;

    // 0x141debe92: mov rax, qword ptr [rbp - 0x90]
    rax = v9489;

    // 0x141debe9c: mov rsi, rdx
    rsi = v10609;

    // 0x141debeb9: imul rcx, qword ptr [rbp - 0x10]
    rcx = v10655;

    // 0x141debed3: add rdi, rsi
    rdi = v10642;

    // 0x141debedd: mov r13, qword ptr [rbp - 0x70]
    r13 = v9357;

    // 0x141debee1: mov rcx, qword ptr [r13 + 8]
    rcx = v8694;

    // 0x141debeef: mov rsi, rcx
    rsi = v10735;

    // 0x141debef2: mov r10, rcx
    r10 = v10735;

    // 0x141debefc: mov rcx, rsi
    rcx = v10750;

    // 0x141debf03: mov rdi, rsi
    rdi = v10750;

    // 0x141debf17: mov r8, r10
    r8 = v10741;

    // 0x141debf21: mov rcx, r8
    rcx = v10790;

    // 0x141debf28: mov r9, r8
    r9 = v10790;

    // 0x141debf5a: mov rdx, r10
    rdx = v10741;

    // 0x141debf64: mov rcx, rdx
    rcx = v10869;

    // 0x141debf6b: mov r8, rdx
    r8 = v10869;

    // 0x141debf96: mov r8, r10
    r8 = v10741;

    // 0x141debfa7: mov rcx, r8
    rcx = v10947;

    // 0x141debfae: mov r9, r8
    r9 = v10947;

    // 0x141debfe1: mov rdx, r10
    rdx = v10741;

    // 0x141debfeb: mov rcx, rdx
    rcx = v11030;

    // 0x141debff2: mov r8, rdx
    r8 = v11030;

    // 0x141debff9: shr r8, cl
    r8 = v11045;

    // 0x141dec024: mov rdi, r12
    rdi = v10369;

    // 0x141dec027: xor rdi, rdx
    rdi = v11096;

    // 0x141dec02e: mov rcx, rdi
    rcx = v11107;

    // 0x141dec035: mov rax, rdi
    rax = v11107;

    // 0x141dec057: mov rdi, r12
    rdi = v10369;

    // 0x141dec05a: xor rdi, rdx
    rdi = v11158;

    // 0x141dec061: mov rcx, rdi
    rcx = v11169;

    // 0x141dec068: mov rsi, rdi
    rsi = v11169;

    // 0x141dec085: mov r10, qword ptr [rbp - 0x30]
    r10 = v9860;

    // 0x141dec09a: sub r14, r9
    r14 = v11244;

    // 0x141dec09d: mov r8, r9
    r8 = v11143;

    // 0x141dec0ae: imul r14, rdx
    r14 = v11267;

    // 0x141dec0d8: mov rdx, r12
    rdx = v10369;

    // 0x141dec0db: xor rdx, rax
    rdx = v11315;

    // 0x141dec0e2: mov rcx, rdx
    rcx = v11326;

    // 0x141dec0e9: mov r9, rdx
    r9 = v11326;

    // 0x141dec126: mov rdi, r12
    rdi = v10369;

    // 0x141dec129: xor rdi, rdx
    rdi = v11411;

    // 0x141dec130: mov rcx, rdi
    rcx = v11422;

    // 0x141dec137: mov r9, rdi
    r9 = v11422;

    // 0x141dec148: mov rdx, r10
    rdx = v11224;

    // 0x141dec176: mov rbx, rcx
    rbx = v11514;

    // 0x141dec187: mov rdx, r12
    rdx = v10369;

    // 0x141dec18a: xor rdx, rax
    rdx = v11534;

    // 0x141dec191: mov rcx, rdx
    rcx = v11545;

    // 0x141dec198: mov rdi, rdx
    rdi = v11545;

    // 0x141dec1b3: add r8, r14
    r8 = v11275;

    // 0x141dec1b6: mov rax, rdi
    rax = v11585;

    // 0x141dec1c9: mov rax, qword ptr [r13 + 0x158]
    rax = v8736;

    // 0x141dec1da: mov rsi, rax
    rsi = v11631;

    // 0x141dec1dd: mov r10, rax
    r10 = v11631;

    // 0x141dec1e0: xor rsi, rdx
    rsi = t35;

    // 0x141dec1e3: imul rsi, rdx
    rsi = t36;

    // 0x141dec1e7: mov rcx, rsi
    rcx = v11646;

    // 0x141dec1ea: shr rcx, 0x3c
    rcx = t37;

    // 0x141dec1ee: mov rax, rsi
    rax = v11646;

    // 0x141dec1f1: shr rax, 0x20
    rax = t38;

    // 0x141dec1f5: shr rax, cl
    rax = t39;

    // 0x141dec202: mov r9, r10
    r9 = v11637;

    // 0x141dec205: mov r15, r10
    r15 = v11637;

    // 0x141dec208: xor r9, rdi
    r9 = t40;

    // 0x141dec20b: imul r9, rdi
    r9 = t41;

    // 0x141dec20f: mov rcx, r9
    rcx = v11688;

    // 0x141dec212: shr rcx, 0x3c
    rcx = t42;

    // 0x141dec216: mov r10, r9
    r10 = v11688;

    // 0x141dec219: shr r10, 0x20
    r10 = t43;

    // 0x141dec21d: shr r10, cl
    r10 = t44;

    // 0x141dec220: xor rax, rsi
    rax = t45;

    // 0x141dec223: imul rax, rdx
    rax = t46;

    // 0x141dec227: xor r10, r9
    r10 = t47;

    // 0x141dec22a: imul r10, rdi
    r10 = t48;

    // 0x141dec22e: xor r10, rax
    r10 = t49;

    // 0x141dec23b: xor rdx, r10
    rdx = t50;

    // 0x141dec248: mov rdi, r15
    rdi = v11679;

    // 0x141dec24b: xor rdi, rsi
    rdi = t51;

    // 0x141dec24e: imul rdi, rsi
    rdi = t52;

    // 0x141dec252: mov rcx, rdi
    rcx = v11766;

    // 0x141dec255: shr rcx, 0x3c
    rcx = t53;

    // 0x141dec259: mov r9, rdi
    r9 = v11766;

    // 0x141dec25c: shr r9, 0x20
    r9 = t54;

    // 0x141dec260: shr r9, cl
    r9 = t55;

    // 0x141dec263: xor r9, rdi
    r9 = t56;

    // 0x141dec266: imul r9, rsi
    r9 = t57;

    // 0x141dec26a: xor r9, rax
    r9 = t58;

    // 0x141dec277: xor rcx, r9
    rcx = t59;

    // 0x141dec27a: mov r9, r12
    r9 = v11623;

    // 0x141dec28b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9597;

    // 0x141dec292: mov r12, r8
    r12 = v11603;

    // 0x141dec295: add r12, r9
    r12 = v11850;

    // 0x141dec2ad: imul r9, rsi
    r9 = v11862;

    // 0x141dec2b1: mov rbx, r9
    rbx = v11883;

    // 0x141dec2b4: or rcx, rdx
    rcx = t60;

    // 0x141dec2b7: sete sil
    rsi = t61;

    // 0x141dec2bb: and sil, dil
    rsi = t62;

    // 0x141dec2c8: mov rdi, r15
    rdi = v11679;

    // 0x141dec2cb: mov r11, r15
    r11 = v11679;

    // 0x141dec2d5: xor rdi, rdx
    rdi = t63;

    // 0x141dec2d8: imul rdi, rdx
    rdi = t64;

    // 0x141dec2dc: mov rcx, rdi
    rcx = v11929;

    // 0x141dec2df: shr rcx, 0x3c
    rcx = t65;

    // 0x141dec2e3: mov r9, rdi
    r9 = v11929;

    // 0x141dec2e6: shr r9, 0x20
    r9 = t66;

    // 0x141dec2ea: shr r9, cl
    r9 = t67;

    // 0x141dec2ed: xor r9, rdi
    r9 = t68;

    // 0x141dec2f0: imul r9, rdx
    r9 = t69;

    // 0x141dec2f4: xor r9, rax
    r9 = t70;

    // 0x141dec306: mov rdx, qword ptr [r13]
    rdx = v9394;

    // 0x141dec30e: mov r15, qword ptr [r13 + 0x30]
    r15 = v8555;

    // 0x141dec312: mov rdx, qword ptr [r13 + 0x88]
    rdx = v8739;

    // 0x141dec320: mov rdx, qword ptr [r13 + 0xe8]
    rdx = v8579;

    // 0x141dec32e: mov rdx, qword ptr [r13 + 0x150]
    rdx = v9087;

    // 0x141dec33c: mov rdx, qword ptr [r13 + 0x170]
    rdx = v8679;

    // 0x141dec354: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9650;

    // 0x141dec360: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9766;

    // 0x141dec364: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9785;

    // 0x141dec36c: sete dil
    rdi = t71;

    // 0x141dec37a: mov r9, r11
    r9 = v11909;

    // 0x141dec37d: xor r9, rdx
    r9 = t72;

    // 0x141dec380: imul r9, rdx
    r9 = t73;

    // 0x141dec384: mov rcx, r9
    rcx = v12096;

    // 0x141dec387: shr rcx, 0x3c
    rcx = t74;

    // 0x141dec38b: mov r8, r9
    r8 = v12096;

    // 0x141dec38e: shr r8, 0x20
    r8 = t75;

    // 0x141dec392: shr r8, cl
    r8 = t76;

    // 0x141dec395: movzx ecx, sil
    rcx = t77;

    // 0x141dec399: and edi, ecx
    rdi = t78;

    // 0x141dec3a2: xor r8, r9
    r8 = t79;

    // 0x141dec3a5: imul r8, rdx
    r8 = t80;

    // 0x141dec3a9: xor r8, rax
    r8 = t81;

    // 0x141dec3b0: mov rsi, r8
    rsi = v12159;

    // 0x141dec3ba: sub rsi, r12
    rsi = t82;

    // 0x141dec3c4: sub rsi, rbx
    rsi = t83;

    // 0x141dec3d1: mov r8, r10
    r8 = v12081;

    // 0x141dec3d4: mov r9, r10
    r9 = v12081;

    // 0x141dec3d7: xor r9, r11
    r9 = v12217;

    // 0x141dec3de: mov rcx, r9
    rcx = v12230;

    // 0x141dec3e5: mov rdx, r9
    rdx = v12230;

    // 0x141dec3f9: add r10, rsi
    r10 = t84;

    // 0x141dec3fc: imul r10, rdi
    r10 = t85;

    // 0x141dec400: lea rcx, [rbx + r10]
    rcx = t86;

    // 0x141dec40b: add rcx, r12
    rcx = t87;

    // 0x141dec418: sub rbx, rcx
    rbx = t88;

    // 0x141dec42c: mov r11, r8
    r11 = v12219;

    // 0x141dec42f: xor r11, r9
    r11 = v12315;

    // 0x141dec436: mov rcx, r11
    rcx = v12326;

    // 0x141dec43d: mov rsi, r11
    rsi = v12326;

    // 0x141dec45b: mov rax, r8
    rax = v12219;

    // 0x141dec45e: xor rax, r9
    rax = v12373;

    // 0x141dec465: mov rcx, rax
    rcx = v12384;

    // 0x141dec46c: mov r11, rax
    r11 = v12384;

    // 0x141dec49a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9491;

    // 0x141dec49e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9576;

    // 0x141dec4c0: mov r11, r8
    r11 = v12219;

    // 0x141dec4ca: xor r11, rdx
    r11 = v12486;

    // 0x141dec4d1: mov rcx, r11
    rcx = v12508;

    // 0x141dec4d8: mov r9, r11
    r9 = v12508;

    // 0x141dec4e2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9987;

    // 0x141dec4e6: mov r13, qword ptr [rbp - 0x50]
    r13 = v10125;

    // 0x141dec4ea: mov r12, qword ptr [rbp - 0x40]
    r12 = v10714;

    // 0x141dec527: mov rdx, r8
    rdx = v12219;

    // 0x141dec52a: xor rdx, rax
    rdx = v12602;

    // 0x141dec531: mov rcx, rdx
    rcx = v12613;

    // 0x141dec538: mov r8, rdx
    r8 = v12613;

    // 0x141dec550: mov rax, r8
    rax = v12653;

    // 0x141dec561: sub rax, r10
    rax = t89;

    // 0x141dec564: sub rax, rbx
    rax = v12689;

    // 0x141dec571: add rcx, rax
    rcx = t90;

    // 0x141dec574: mov rax, qword ptr [rbp - 0x88]
    rax = v11143;

    // 0x141dec57b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11993;

    // 0x141dec57f: add rax, rdx
    rax = v12717;

    // 0x141dec589: add r14, qword ptr [rbp - 0xc0]
    r14 = v12738;

    // 0x141dec590: add r14, qword ptr [rbp - 0xa8]
    r14 = t91;

    // 0x141dec597: add r14, rbx
    r14 = v12754;

    // 0x141dec5a4: add rbx, r14
    rbx = t92;

    // 0x141dec5ab: add rbx, rcx
    rbx = v12772;

    // 0x141dec5b2: mov rax, qword ptr [rbp - 0x100]
    rax = v10741;

    // 0x141dec5b9: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v12034;

    // 0x141dec5c0: sub rsi, rax
    rsi = t93;

    // 0x141dec5c3: mov r14, qword ptr [rbp - 0x38]
    r14 = v9491;

    // 0x141dec5d0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12064;

    // 0x141dec5d7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11514;

    // 0x141dec5db: or rcx, qword ptr [rbp - 0x80]
    rcx = v11226;

    // 0x141dec5df: imul rcx, rsi
    rcx = v12807;

    // 0x141dec5e3: add rax, rcx
    rax = t94;

    // 0x141dec5e6: sub rdx, rax
    rdx = t95;

    // 0x141dec5e9: mov r13, qword ptr [rbp - 0x68]
    r13 = v11870;

    // 0x141dec5ed: imul rdx, r13
    rdx = v12864;

    // 0x141dec5f1: add rcx, rdx
    rcx = t96;

    // 0x141dec5f4: neg rcx
    rcx = t97;

    // 0x141dec5f7: mov rsi, rcx
    rsi = v12886;

    // 0x141dec5fa: mov r10, qword ptr [rbp - 0xb0]
    r10 = v12130;

    // 0x141dec601: imul rsi, r10
    rsi = t98;

    // 0x141dec612: sub rdi, rax
    rdi = t99;

    // 0x141dec615: sub rdi, rdx
    rdi = t100;

    // 0x141dec618: sub rdi, rsi
    rdi = t101;

    // 0x141dec625: add r8, rdi
    r8 = t102;

    // 0x141dec628: add rdx, rax
    rdx = t103;

    // 0x141dec62b: sub rcx, rsi
    rcx = t104;

    // 0x141dec62e: add rdx, rsi
    rdx = t105;

    // 0x141dec631: mov r9, qword ptr [rbp - 0x18]
    r9 = v12460;

    // 0x141dec639: sub rcx, r8
    rcx = v12953;

    // 0x141dec63c: add rdx, r8
    rdx = v12961;

    // 0x141dec643: add rdx, rcx
    rdx = v12983;

    // 0x141dec646: mov r12, qword ptr [rbp - 0x70]
    r12 = v9357;

    // 0x141dec660: or r8, qword ptr [rbp - 0x60]
    r8 = v9616;

    // 0x141dec664: mov rax, qword ptr [rbp - 0xd0]
    rax = v12008;

    // 0x141dec66b: sub r15, rax
    r15 = t106;

    // 0x141dec66e: mov rsi, r8
    rsi = v13047;

    // 0x141dec671: or rsi, r10
    rsi = v12896;

    // 0x141dec678: imul rsi, r15
    rsi = t107;

    // 0x141dec689: sub rdi, rax
    rdi = t108;

    // 0x141dec68c: sub rdi, rsi
    rdi = t109;

    // 0x141dec699: add r14, rdi
    r14 = t110;

    // 0x141dec69c: lea rdi, [rsi + rax]
    rdi = t111;

    // 0x141dec6a0: sub r15, rsi
    r15 = t112;

    // 0x141dec6a3: mov rsi, r9
    rsi = v12969;

    // 0x141dec6aa: add rdi, r14
    rdi = v13123;

    // 0x141dec6ad: sub r15, r14
    r15 = v13125;

    // 0x141dec6b4: add r15, rdi
    r15 = v13139;

    // 0x141dec6bc: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v11495;

    // 0x141dec6c3: or rcx, qword ptr [rbp - 0x120]
    rcx = v13178;

    // 0x141dec6ca: mov rax, qword ptr [rbp - 0x108]
    rax = v11302;

    // 0x141dec6d4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v11389;

    // 0x141dec6de: mov r9, r10
    r9 = v12896;

    // 0x141dec6e1: or r10, rsi
    r10 = v12896;

    // 0x141dec6e4: mov rsi, r10
    rsi = v13207;

    // 0x141dec6e7: or rsi, r13
    rsi = t113;

    // 0x141dec6ea: or rcx, rsi
    rcx = t114;

    // 0x141dec6ed: or rcx, r11
    rcx = v13223;

    // 0x141dec6fa: imul rdi, rcx
    rdi = t115;

    // 0x141dec708: add r14, rdi
    r14 = t116;

    // 0x141dec70b: imul r14, qword ptr [rbp - 0x128]
    r14 = t117;

    // 0x141dec71b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v12064;

    // 0x141dec71f: mov rdi, rbx
    rdi = v13268;

    // 0x141dec722: mov r13, qword ptr [rbp - 0xd8]
    r13 = v11679;

    // 0x141dec729: or rdi, r13
    rdi = v13272;

    // 0x141dec72c: lea r14, [rbx + r13]
    r14 = v13272;

    // 0x141dec730: mov r15, r14
    r15 = v13281;

    // 0x141dec740: mov rcx, r13
    rcx = v13272;

    // 0x141dec743: and rcx, rdi
    rcx = t118;

    // 0x141dec746: and r15, rdi
    r15 = t119;

    // 0x141dec74d: shr r13, 0x25
    r13 = t120;

    // 0x141dec753: or eax, r13d
    rax = t121;

    // 0x141dec759: adc ebx, r13d
    rbx = t122;

    // 0x141dec762: sbb ebx, eax
    rbx = t123;

    // 0x141dec764: shl rbx, 0x25
    rbx = t124;

    // 0x141dec768: or rbx, r14
    rbx = v13376;

    // 0x141dec76b: or r10, r8
    r10 = v13207;

    // 0x141dec76e: mov rax, qword ptr [rbp - 0xe0]
    rax = v12021;

    // 0x141dec775: sub rax, rbx
    rax = t125;

    // 0x141dec778: or r10, r11
    r10 = v13390;

    // 0x141dec77b: imul r10, rax
    r10 = t126;

    // 0x141dec77f: add r10, rbx
    r10 = t127;

    // 0x141dec794: mov rcx, qword ptr [rbp - 0x118]
    rcx = v10609;

    // 0x141dec79f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10026;

    // 0x141dec7a3: sub rcx, rdi
    rcx = v13439;

    // 0x141dec7a6: mov r8, qword ptr [rbp - 0x80]
    r8 = v11226;

    // 0x141dec7aa: imul rcx, r8
    rcx = v13447;

    // 0x141dec7ae: sub rax, rdi
    rax = v13441;

    // 0x141dec7b4: mov r10, qword ptr [rbp - 0x30]
    r10 = v11514;

    // 0x141dec7bc: add rax, rcx
    rax = v13457;

    // 0x141dec7bf: add rdi, rax
    rdi = v13483;

    // 0x141dec7c2: or rsi, r11
    rsi = v13216;

    // 0x141dec7c8: imul rax, rsi
    rax = t128;

    // 0x141dec7cc: add rax, rdi
    rax = t129;

    // 0x141dec7d7: mov rax, qword ptr [rbp - 0x50]
    rax = v13027;

    // 0x141dec7e1: and eax, dword ptr [rbp - 0x60]
    rax = t130;

    // 0x141dec7e4: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v12047;

    // 0x141dec7eb: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v12219;

    // 0x141dec7f2: sub rcx, rdx
    rcx = v13556;

    // 0x141dec7f5: and eax, 1
    rax = t131;

    // 0x141dec7f8: or eax, r11d
    rax = t131;

    // 0x141dec7fb: imul rax, rcx
    rax = t132;

    // 0x141dec7ff: add rax, rdx
    rax = v13583;

    // 0x141dec822: add rax, qword ptr [rbp - 0x48]
    rax = t133;

    // 0x141dec837: mov rdi, r10
    rdi = v13477;

    // 0x141dec83a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11993;

    // 0x141dec841: sub rsi, rdx
    rsi = v13643;

    // 0x141dec844: add rax, rsi
    rax = t134;

    // 0x141dec84b: mov r10, r9
    r10 = v13205;

    // 0x141dec84e: imul rax, r9
    rax = t135;

    // 0x141dec852: sub rsi, rax
    rsi = t136;

    // 0x141dec855: mov r9, rsi
    r9 = v13681;

    // 0x141dec862: add rsi, r9
    rsi = t137;

    // 0x141dec865: add rdx, rcx
    rdx = v13608;

    // 0x141dec868: add rdx, rax
    rdx = t138;

    // 0x141dec875: add rax, rdx
    rax = t139;

    // 0x141dec87c: add rax, rsi
    rax = v13719;

    // 0x141dec887: mov rax, qword ptr [rbp - 0x110]
    rax = v11585;

    // 0x141dec88e: sub rax, qword ptr [rbp - 0x88]
    rax = v13750;

    // 0x141dec895: mov r9, qword ptr [rbp - 0x90]
    r9 = v9489;

    // 0x141dec89f: mov rcx, rax
    rcx = v13762;

    // 0x141dec8af: mov rdx, qword ptr [rbp - 0x28]
    rdx = v12719;

    // 0x141dec8c3: mov rsi, rdi
    rsi = v13639;

    // 0x141dec8ca: add rcx, rax
    rcx = v13794;

    // 0x141dec8df: mov rdi, r8
    rdi = v13455;

    // 0x141dec8e2: imul rcx, r8
    rcx = v13827;

    // 0x141dec8f0: imul rdi, rax
    rdi = v13835;

    // 0x141dec905: sub rdi, rdx
    rdi = v13837;

    // 0x141dec915: imul rsi, qword ptr [rbp - 0x68]
    rsi = v13865;

    // 0x141dec92a: imul rax, r10
    rax = t140;

    // 0x141dec92e: sub rdi, rax
    rdi = t141;

    // 0x141dec931: mov r10, rdi
    r10 = v13899;

    // 0x141dec93e: add rdi, r10
    rdi = t142;

    // 0x141dec946: sub r10, rdi
    r10 = v13907;

    // 0x141dec953: add r8, r10
    r8 = t143;

    // 0x141dec95d: add rcx, rdx
    rcx = v13945;

    // 0x141dec963: add rcx, rax
    rcx = t144;

    // 0x141dec966: add rcx, rdi
    rcx = v13969;

    // 0x141dec969: add rcx, r8
    rcx = v13977;

    // 0x141dec976: add rax, rcx
    rax = t145;

    // 0x141dec979: add rax, qword ptr [rbp - 0x58]
    rax = t146;

    // 0x141dec984: pop rbp
    rbp = v8591;

    // 0x140403acd: mov rsp, r12
    rsp = v13003;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12995;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13159;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8559;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8561;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8739;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13418;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13518;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8583;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8585;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8587;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8591;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8703;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9087;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8736;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13587;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14043;

    // 0x14014ff7b: mov rax, rcx
    rax = v14037;

    // 0x14014ff88: mov r10, rsi
    r10 = v14171;

    // 0x14014ff8b: imul r10, r8
    r10 = t147;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14179;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t148;

    // 0x14014ff96: mov rcx, r10
    rcx = v14179;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t149;

    // 0x14014ff9d: shr rbx, cl
    rbx = t150;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14093;

    // 0x14014ffa3: xor rbx, r10
    rbx = t151;

    // 0x14014ffa6: imul rbx, r8
    rbx = t152;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t153;

    // 0x14014ffad: shl rax, 0x30
    rax = t154;

    // 0x14014ffb1: or rax, r9
    rax = t155;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t156;

    // 0x14014ffc9: neg rcx
    rcx = t157;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t158;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t159;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t160;

    // 0x14014fff8: imul rdx, rbx
    rdx = t161;

    // 0x140150003: sub r9, rdx
    r9 = t162;

    // 0x140150006: mov rdx, rax
    rdx = v14235;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t163;
    *(uint8_t*)0x7fff001fee4e = t164;
    *(uint8_t*)0x7fff001fee4d = t165;
    *(uint8_t*)0x7fff001fee4c = t166;
    *(uint8_t*)0x7fff001fee4b = t167;
    *(uint8_t*)0x7fff001fee4a = t168;
    *(uint8_t*)0x7fff001fee49 = t169;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t170;
    *(uint8_t*)0x7fff001fee76 = t171;
    *(uint8_t*)0x7fff001fee75 = t172;
    *(uint8_t*)0x7fff001fee74 = t173;
    *(uint8_t*)0x7fff001fee73 = t174;
    *(uint8_t*)0x7fff001fee72 = t175;
    *(uint8_t*)0x7fff001fee71 = t176;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t177;
    *(uint8_t*)0x7fff001fee96 = t178;
    *(uint8_t*)0x7fff001fee95 = t179;
    *(uint8_t*)0x7fff001fee94 = t180;
    *(uint8_t*)0x7fff001fee93 = t181;
    *(uint8_t*)0x7fff001fee92 = t182;
    *(uint8_t*)0x7fff001fee91 = t183;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t184;
    *(uint8_t*)0x7fff001feece = t185;
    *(uint8_t*)0x7fff001feecd = t186;
    *(uint8_t*)0x7fff001feecc = t187;
    *(uint8_t*)0x7fff001feecb = t188;
    *(uint8_t*)0x7fff001feeca = t189;
    *(uint8_t*)0x7fff001feec9 = t190;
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
    *(uint8_t*)0x7fff001fee27 = t191;
    *(uint8_t*)0x7fff001fee26 = t192;
    *(uint8_t*)0x7fff001fee25 = t193;
    *(uint8_t*)0x7fff001fee24 = t194;
    *(uint8_t*)0x7fff001fee23 = t195;
    *(uint8_t*)0x7fff001fee22 = t196;
    *(uint8_t*)0x7fff001fee21 = t197;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t198;
    *(uint8_t*)0x7fff001fef2e = t199;
    *(uint8_t*)0x7fff001fef2d = t200;
    *(uint8_t*)0x7fff001fef2c = t201;
    *(uint8_t*)0x7fff001fef2b = t202;
    *(uint8_t*)0x7fff001fef2a = t203;
    *(uint8_t*)0x7fff001fef29 = t204;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t205;
    *(uint8_t*)0x7fff001fef3e = t206;
    *(uint8_t*)0x7fff001fef3d = t207;
    *(uint8_t*)0x7fff001fef3c = t208;
    *(uint8_t*)0x7fff001fef3b = t209;
    *(uint8_t*)0x7fff001fef3a = t210;
    *(uint8_t*)0x7fff001fef39 = t211;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t212;
    *(uint8_t*)0x7fff001fef46 = t213;
    *(uint8_t*)0x7fff001fef45 = t214;
    *(uint8_t*)0x7fff001fef44 = t215;
    *(uint8_t*)0x7fff001fef43 = t216;
    *(uint8_t*)0x7fff001fef42 = t217;
    *(uint8_t*)0x7fff001fef41 = t218;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t219;
    *(uint8_t*)0x7fff001fef66 = t220;
    *(uint8_t*)0x7fff001fef65 = t221;
    *(uint8_t*)0x7fff001fef64 = t222;
    *(uint8_t*)0x7fff001fef63 = t223;
    *(uint8_t*)0x7fff001fef62 = t224;
    *(uint8_t*)0x7fff001fef61 = t225;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t226;
    *(uint8_t*)0x7fff001fef96 = t227;
    *(uint8_t*)0x7fff001fef95 = t228;
    *(uint8_t*)0x7fff001fef94 = t229;
    *(uint8_t*)0x7fff001fef93 = t230;
    *(uint8_t*)0x7fff001fef92 = t231;
    *(uint8_t*)0x7fff001fef91 = t232;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t233;
    *(uint8_t*)0x7fff001fef9e = t234;
    *(uint8_t*)0x7fff001fef9d = t235;
    *(uint8_t*)0x7fff001fef9c = t236;
    *(uint8_t*)0x7fff001fef9b = t237;
    *(uint8_t*)0x7fff001fef9a = t238;
    *(uint8_t*)0x7fff001fef99 = t239;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t240;
    *(uint8_t*)0x7fff001fefb6 = t241;
    *(uint8_t*)0x7fff001fefb5 = t242;
    *(uint8_t*)0x7fff001fefb4 = t243;
    *(uint8_t*)0x7fff001fefb3 = t244;
    *(uint8_t*)0x7fff001fefb2 = t245;
    *(uint8_t*)0x7fff001fefb1 = t246;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140442ca3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14022960d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14022961e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d23800: push rbp
    *(uint8_t*)0x7fff001fee37 = t219;
    *(uint8_t*)0x7fff001fee36 = t220;
    *(uint8_t*)0x7fff001fee35 = t221;
    *(uint8_t*)0x7fff001fee34 = t222;
    *(uint8_t*)0x7fff001fee33 = t223;
    *(uint8_t*)0x7fff001fee32 = t224;
    *(uint8_t*)0x7fff001fee31 = t225;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d2380f: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x141d2381b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t247;
    *(uint8_t*)0x7fff001fedf6 = t248;
    *(uint8_t*)0x7fff001fedf5 = t249;
    *(uint8_t*)0x7fff001fedf4 = t250;
    *(uint8_t*)0x7fff001fedf3 = t251;
    *(uint8_t*)0x7fff001fedf2 = t252;
    *(uint8_t*)0x7fff001fedf1 = t253;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x141d23824: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t254;
    *(uint8_t*)0x7fff001fedbe = t255;
    *(uint8_t*)0x7fff001fedbd = t256;
    *(uint8_t*)0x7fff001fedbc = t257;
    *(uint8_t*)0x7fff001fedbb = t258;
    *(uint8_t*)0x7fff001fedba = t259;
    *(uint8_t*)0x7fff001fedb9 = t260;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x141d2382d: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t261;
    *(uint8_t*)0x7fff001fedb6 = t262;
    *(uint8_t*)0x7fff001fedb5 = t263;
    *(uint8_t*)0x7fff001fedb4 = t264;
    *(uint8_t*)0x7fff001fedb3 = t265;
    *(uint8_t*)0x7fff001fedb2 = t266;
    *(uint8_t*)0x7fff001fedb1 = t267;
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x141d2384b: cmp r8, rax
    *(bytes<0>*)<sym> = 0xda4f07b014f32b41;

    // 0x141d2385e: cmp r8, rax
    *(bytes<0>*)<sym> = 0xda4f07b014f32b42;

    // 0x141d23881: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2844;

    // 0x141d238a0: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t268;
    *(uint8_t*)0x7fff001fedc6 = t269;
    *(uint8_t*)0x7fff001fedc5 = t270;
    *(uint8_t*)0x7fff001fedc4 = t271;
    *(uint8_t*)0x7fff001fedc3 = t272;
    *(uint8_t*)0x7fff001fedc2 = t273;
    *(uint8_t*)0x7fff001fedc1 = t274;
    *(uint64_t*)0x7fff001fedc0 = v2935;

    // 0x141d238b8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t275;
    *(uint8_t*)0x7fff001fed9e = t276;
    *(uint8_t*)0x7fff001fed9d = t277;
    *(uint8_t*)0x7fff001fed9c = t278;
    *(uint8_t*)0x7fff001fed9b = t279;
    *(uint8_t*)0x7fff001fed9a = t280;
    *(uint8_t*)0x7fff001fed99 = t281;
    *(uint64_t*)0x7fff001fed98 = v2954;

    // 0x141d238c7: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2967;

    // 0x141d238d6: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t282;
    *(uint8_t*)0x7fff001fecfe = t283;
    *(uint8_t*)0x7fff001fecfd = t284;
    *(uint8_t*)0x7fff001fecfc = t285;
    *(uint8_t*)0x7fff001fecfb = t286;
    *(uint8_t*)0x7fff001fecfa = t287;
    *(uint8_t*)0x7fff001fecf9 = t288;
    *(uint64_t*)0x7fff001fecf8 = v2980;

    // 0x141d238e5: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t289;
    *(uint8_t*)0x7fff001fed8e = t290;
    *(uint8_t*)0x7fff001fed8d = t291;
    *(uint8_t*)0x7fff001fed8c = t292;
    *(uint8_t*)0x7fff001fed8b = t293;
    *(uint8_t*)0x7fff001fed8a = t294;
    *(uint8_t*)0x7fff001fed89 = t295;
    *(uint64_t*)0x7fff001fed88 = v2993;

    // 0x141d238f4: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t296;
    *(uint8_t*)0x7fff001fecee = t297;
    *(uint8_t*)0x7fff001feced = t298;
    *(uint8_t*)0x7fff001fecec = t299;
    *(uint8_t*)0x7fff001feceb = t300;
    *(uint8_t*)0x7fff001fecea = t301;
    *(uint8_t*)0x7fff001fece9 = t302;
    *(uint64_t*)0x7fff001fece8 = v3006;

    // 0x141d238fb: mov qword ptr [rdx + r14], r11
    *(uint8_t*)0x7fff001fecdf = t261;
    *(uint8_t*)0x7fff001fecde = t262;
    *(uint8_t*)0x7fff001fecdd = t263;
    *(uint8_t*)0x7fff001fecdc = t264;
    *(uint8_t*)0x7fff001fecdb = t265;
    *(uint8_t*)0x7fff001fecda = t266;
    *(uint8_t*)0x7fff001fecd9 = t267;
    *(uint64_t*)0x7fff001fecd8 = v2831;

    // 0x141d23920: mov qword ptr [rdx + r14], r10
    *(uint8_t*)0x7fff001fecdf = t268;
    *(uint8_t*)0x7fff001fecde = t269;
    *(uint8_t*)0x7fff001fecdd = t270;
    *(uint8_t*)0x7fff001fecdc = t271;
    *(uint8_t*)0x7fff001fecdb = t272;
    *(uint8_t*)0x7fff001fecda = t273;
    *(uint8_t*)0x7fff001fecd9 = t274;
    *(uint64_t*)0x7fff001fecd8 = v2935;

    // 0x141d23945: mov qword ptr [rdx + r14], r9
    *(uint8_t*)0x7fff001fecdf = t289;
    *(uint8_t*)0x7fff001fecde = t290;
    *(uint8_t*)0x7fff001fecdd = t291;
    *(uint8_t*)0x7fff001fecdc = t292;
    *(uint8_t*)0x7fff001fecdb = t293;
    *(uint8_t*)0x7fff001fecda = t294;
    *(uint8_t*)0x7fff001fecd9 = t295;
    *(uint64_t*)0x7fff001fecd8 = v2993;

    // 0x141d2396a: mov qword ptr [rdx + r14], rdi
    *(uint8_t*)0x7fff001fecdf = t282;
    *(uint8_t*)0x7fff001fecde = t283;
    *(uint8_t*)0x7fff001fecdd = t284;
    *(uint8_t*)0x7fff001fecdc = t285;
    *(uint8_t*)0x7fff001fecdb = t286;
    *(uint8_t*)0x7fff001fecda = t287;
    *(uint8_t*)0x7fff001fecd9 = t288;
    *(uint64_t*)0x7fff001fecd8 = v2980;

    // 0x141d239ae: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x9a;
    *(uint8_t*)0x7fff001fed06 = 0x28;
    *(uint8_t*)0x7fff001fed05 = 0x3d;
    *(uint8_t*)0x7fff001fed04 = 0x7c;
    *(uint8_t*)0x7fff001fed03 = 0x81;
    *(uint8_t*)0x7fff001fed02 = 0x9;
    *(uint8_t*)0x7fff001fed01 = 0x82;
    *(uint64_t*)0x7fff001fed00 = v3183;

    // 0x141d239bc: mov qword ptr [rcx + r14], rdx
    *(uint64_t*)0x7fff001fecd8 = v3196;

    // 0x141d239d0: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v2952;

    // 0x141d239f1: mov qword ptr [rdi + r14], r9
    *(uint8_t*)0x7fff001fecdf = 0x9a;
    *(uint8_t*)0x7fff001fecde = 0x28;
    *(uint8_t*)0x7fff001fecdd = 0x3d;
    *(uint8_t*)0x7fff001fecdc = 0x7c;
    *(uint64_t*)0x7fff001fecd8 = v3206;

    // 0x141d23a16: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2881;

    // 0x141d23a29: mov dword ptr [rdi + r14], ecx
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0x68;
    *(uint8_t*)0x7fff001fecd9 = 0x93;
    *(uint32_t*)0x7fff001fecd8 = 0x7f68933b;

    // 0x141d23a2d: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2892;

    // 0x141d23a3b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf9943a4c0e6b26ff;

    // 0x141d23a4e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf9943a4c0e6b2700;

    // 0x141d23a55: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3415;

    // 0x141d23aaf: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2846;

    // 0x141d23ae6: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x141d23b6b: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3602;

    // 0x141d23ba1: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3709;

    // 0x141d23bba: add qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2892;

    // 0x141d23bfe: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcf42e174f3c8abba;

    // 0x141d23c0c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3920;

    // 0x141d23c2a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3968;

    // 0x141d23c6b: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v4032;

    // 0x141d23d68: mov qword ptr [rbp - 0x128], r14
    *(uint64_t*)0x7fff001fed08 = v4368;

    // 0x141d23de0: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v4498;

    // 0x141d23e76: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4647;

    // 0x141d23e7e: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4665;

    // 0x141d23f76: cmp r14, rax
    *(bytes<0>*)<sym> = 0x68b3201c0acbba47;

    // 0x141d23f81: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4962;

    // 0x141d23fa7: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4985;

    // 0x141d24027: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5142;

    // 0x141d24041: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v5175;

    // 0x141d24090: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v5271;

    // 0x141d240ab: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5199;

    // 0x141d240e1: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v5364;

    // 0x141d24124: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v5451;

    // 0x141d24166: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5529;

    // 0x141d24181: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v5400;

    // 0x141d241bd: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5471;

    // 0x141d241c4: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5679;

    // 0x141d24204: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5738;

    // 0x141d24297: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v5971;

    // 0x141d24344: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v5969;

    // 0x141d2434f: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6215;

    // 0x141d243a5: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v6325;

    // 0x141d243b6: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t303;
    *(uint8_t*)0x7fff001fedb6 = t304;
    *(uint8_t*)0x7fff001fedb5 = t305;
    *(uint8_t*)0x7fff001fedb4 = t306;
    *(uint8_t*)0x7fff001fedb3 = t307;
    *(uint8_t*)0x7fff001fedb2 = t308;
    *(uint8_t*)0x7fff001fedb1 = t309;
    *(uint64_t*)0x7fff001fedb0 = v6356;

    // 0x141d243dd: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v6403;

    // 0x141d24469: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v6568;

    // 0x141d24491: mov qword ptr [rbp - 0xe8], r14
    *(uint64_t*)0x7fff001fed48 = v6607;

    // 0x141d244ba: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v6650;

    // 0x141d244cd: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xff586440;

    // 0x141d244ed: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v6740;

    // 0x141d244fe: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xff311311;

    // 0x141d24507: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0xceecef;

    // 0x141d2454b: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v6879;

    // 0x141d245b8: or ebx, r8d
    *(bytes<0>*)<sym> = t310;

    // 0x141d245bb: cmp rdx, rdi
    *(bytes<0>*)<sym> = t311;

    // 0x141d245be: adc r13d, r8d
    *(bytes<0>*)<sym> = t312;

    // 0x141d245c4: cmp rdx, rax
    *(bytes<0>*)<sym> = t313;

    // 0x141d245c7: sbb r13d, ebx
    *(bytes<0>*)<sym> = t314;

    // 0x141d24605: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v6973;

    // 0x141d24633: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x141d24647: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x800000;

    // 0x141d24655: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0xff800000;

    // 0x141d2465d: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x800000;

    // 0x141d2469d: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v7433;

    // 0x141d24756: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x141d24774: mov qword ptr [r8 + r15], rdx
    *(uint64_t*)0x7fff001ff008 = v7660;

    // 0x141d2479b: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x1c00080;

    // 0x141d247a5: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3fff80;

    // 0x141d248d1: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fee40 = v8127;

    // 0x141d248dc: mov qword ptr [r12 + 8], rax
    *(uint64_t*)0x7fff001fee48 = v8140;

    // 0x141d248e5: mov qword ptr [r12 + 0x30], rax
    *(uint64_t*)0x7fff001fee70 = v8153;

    // 0x141d248f1: mov qword ptr [r12 + 0x50], rax
    *(uint64_t*)0x7fff001fee90 = v8166;

    // 0x141d248fa: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t315;
    *(uint8_t*)0x7fff001feece = t316;
    *(uint8_t*)0x7fff001feecd = t317;
    *(uint8_t*)0x7fff001feecc = t318;
    *(uint8_t*)0x7fff001feecb = t319;
    *(uint8_t*)0x7fff001feeca = t320;
    *(uint8_t*)0x7fff001feec9 = t321;
    *(uint64_t*)0x7fff001feec8 = v8179;

    // 0x141d24909: mov qword ptr [r12 + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v8192;

    // 0x141d24918: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fef28 = v8205;

    // 0x141d24920: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v7831;

    // 0x141d24928: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t322;
    *(uint8_t*)0x7fff001fef96 = t323;
    *(uint8_t*)0x7fff001fef95 = t324;
    *(uint8_t*)0x7fff001fef94 = t325;
    *(uint8_t*)0x7fff001fef93 = t326;
    *(uint8_t*)0x7fff001fef92 = t327;
    *(uint8_t*)0x7fff001fef91 = t328;
    *(uint64_t*)0x7fff001fef90 = v7969;

    // 0x141d24930: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t329;
    *(uint8_t*)0x7fff001fef9e = t330;
    *(uint8_t*)0x7fff001fef9d = t331;
    *(uint8_t*)0x7fff001fef9c = t332;
    *(uint8_t*)0x7fff001fef9b = t333;
    *(uint8_t*)0x7fff001fef9a = t334;
    *(uint8_t*)0x7fff001fef99 = t335;
    *(uint64_t*)0x7fff001fef98 = v8054;

    // 0x141d24938: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v8101;

    // 0x141d24967: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8288;

    // 0x141d249b4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8363;

    // 0x1401b8e77: push rsi
    *(uint8_t*)0x7fff001feff7 = t336;
    *(uint8_t*)0x7fff001feff6 = t337;
    *(uint8_t*)0x7fff001feff5 = t338;
    *(uint8_t*)0x7fff001feff4 = t339;
    *(uint8_t*)0x7fff001feff3 = t340;
    *(uint8_t*)0x7fff001feff2 = t341;
    *(uint8_t*)0x7fff001feff1 = t342;
    *(uint64_t*)0x7fff001feff0 = v8569;

    // 0x1401b8e78: push rdi
    *(uint8_t*)0x7fff001fefef = t343;
    *(uint8_t*)0x7fff001fefee = t344;
    *(uint8_t*)0x7fff001fefed = t345;
    *(uint8_t*)0x7fff001fefec = t346;
    *(uint8_t*)0x7fff001fefeb = t347;
    *(uint8_t*)0x7fff001fefea = t348;
    *(uint8_t*)0x7fff001fefe9 = t349;
    *(uint64_t*)0x7fff001fefe8 = v8601;

    // 0x1401b8e79: push rbx
    *(uint8_t*)0x7fff001fefe7 = t350;
    *(uint8_t*)0x7fff001fefe6 = t351;
    *(uint8_t*)0x7fff001fefe5 = t352;
    *(uint8_t*)0x7fff001fefe4 = t353;
    *(uint8_t*)0x7fff001fefe3 = t354;
    *(uint8_t*)0x7fff001fefe2 = t355;
    *(uint8_t*)0x7fff001fefe1 = t356;
    *(uint64_t*)0x7fff001fefe0 = v8599;

    // 0x1401b8ea9: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v8694;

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
    *(uint64_t*)0x7fff001fee70 = v8555;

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
    *(uint64_t*)0x7fff001fee88 = v8559;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint64_t*)0x7fff001fee90 = v8561;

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
    *(uint8_t*)0x7fff001feecf = t357;
    *(uint8_t*)0x7fff001feece = t358;
    *(uint8_t*)0x7fff001feecd = t359;
    *(uint8_t*)0x7fff001feecc = t360;
    *(uint8_t*)0x7fff001feecb = t361;
    *(uint8_t*)0x7fff001feeca = t362;
    *(uint8_t*)0x7fff001feec9 = t363;
    *(uint64_t*)0x7fff001feec8 = v8739;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8718;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v8951;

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
    *(uint64_t*)0x7fff001fee30 = v8965;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v8999;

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
    *(uint64_t*)0x7fff001fee28 = v9012;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t364;
    *(uint8_t*)0x7fff001fee26 = t365;
    *(uint8_t*)0x7fff001fee25 = t366;
    *(uint8_t*)0x7fff001fee24 = t367;
    *(uint8_t*)0x7fff001fee23 = t368;
    *(uint8_t*)0x7fff001fee22 = t369;
    *(uint8_t*)0x7fff001fee21 = t370;
    *(uint64_t*)0x7fff001fee20 = v8733;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v9074;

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
    *(uint64_t*)0x7fff001fef28 = v8579;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v9090;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t371;
    *(uint8_t*)0x7fff001fef3e = t372;
    *(uint8_t*)0x7fff001fef3d = t373;
    *(uint8_t*)0x7fff001fef3c = t374;
    *(uint8_t*)0x7fff001fef3b = t375;
    *(uint8_t*)0x7fff001fef3a = t376;
    *(uint8_t*)0x7fff001fef39 = t377;
    *(uint64_t*)0x7fff001fef38 = v8583;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t378;
    *(uint8_t*)0x7fff001fef46 = t379;
    *(uint8_t*)0x7fff001fef45 = t380;
    *(uint8_t*)0x7fff001fef44 = t381;
    *(uint8_t*)0x7fff001fef43 = t382;
    *(uint8_t*)0x7fff001fef42 = t383;
    *(uint8_t*)0x7fff001fef41 = t384;
    *(uint64_t*)0x7fff001fef40 = v8585;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8587;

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
    *(uint8_t*)0x7fff001fef67 = t385;
    *(uint8_t*)0x7fff001fef66 = t386;
    *(uint8_t*)0x7fff001fef65 = t387;
    *(uint8_t*)0x7fff001fef64 = t388;
    *(uint8_t*)0x7fff001fef63 = t389;
    *(uint8_t*)0x7fff001fef62 = t390;
    *(uint8_t*)0x7fff001fef61 = t391;
    *(uint64_t*)0x7fff001fef60 = v8591;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x6;
    *(uint8_t*)0x7fff001fef69 = 0xcb;
    *(uint64_t*)0x7fff001fef68 = v8703;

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
    *(uint8_t*)0x7fff001fef97 = t392;
    *(uint8_t*)0x7fff001fef96 = t393;
    *(uint8_t*)0x7fff001fef95 = t394;
    *(uint8_t*)0x7fff001fef94 = t395;
    *(uint8_t*)0x7fff001fef93 = t396;
    *(uint8_t*)0x7fff001fef92 = t397;
    *(uint8_t*)0x7fff001fef91 = t398;
    *(uint64_t*)0x7fff001fef90 = v9087;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t399;
    *(uint8_t*)0x7fff001fef9e = t400;
    *(uint8_t*)0x7fff001fef9d = t401;
    *(uint8_t*)0x7fff001fef9c = t402;
    *(uint8_t*)0x7fff001fef9b = t403;
    *(uint8_t*)0x7fff001fef9a = t404;
    *(uint8_t*)0x7fff001fef99 = t405;
    *(uint64_t*)0x7fff001fef98 = v8736;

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
    *(uint64_t*)0x7fff001fefb0 = v8679;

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

    // 0x140457b1a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9361;

    // 0x14284f01e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9394;

    // 0x14284f02f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9415;

    // 0x141debb2c: push rbp
    *(uint8_t*)0x7fff001fee37 = t385;
    *(uint8_t*)0x7fff001fee36 = t386;
    *(uint8_t*)0x7fff001fee35 = t387;
    *(uint8_t*)0x7fff001fee34 = t388;
    *(uint8_t*)0x7fff001fee33 = t389;
    *(uint8_t*)0x7fff001fee32 = t390;
    *(uint8_t*)0x7fff001fee31 = t391;
    *(uint64_t*)0x7fff001fee30 = v8591;

    // 0x141debb3f: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v9476;

    // 0x141debb70: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v9489;

    // 0x141debb91: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe57aa67891756c61;

    // 0x141debb94: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141debba4: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe57aa67891756c62;

    // 0x141debbba: cmp r14, rax
    *(bytes<0>*)<sym> = 0x886653dff6fd004;

    // 0x141debbd0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x886653dff6fd003;

    // 0x141debbd7: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v9616;

    // 0x141debbeb: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v9650;

    // 0x141debc16: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v9597;

    // 0x141debc43: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9766;

    // 0x141debc4b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v9785;

    // 0x141debc52: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v9576;

    // 0x141debc62: cmp r14, rax
    *(bytes<0>*)<sym> = 0x51342259aadd80bd;

    // 0x141debc68: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9830;

    // 0x141debc7b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x51342259aadd80be;

    // 0x141debc81: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v9860;

    // 0x141debcb0: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x9e;
    *(uint8_t*)0x7fff001fedfe = 0x6d;
    *(uint8_t*)0x7fff001fedfd = 0x9b;
    *(uint8_t*)0x7fff001fedfc = 0x8e;
    *(uint8_t*)0x7fff001fedfb = 0x13;
    *(uint8_t*)0x7fff001fedfa = 0xd6;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9491;

    // 0x141debce7: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v9987;

    // 0x141debd06: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10026;

    // 0x141debd15: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v9357;

    // 0x141debd53: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v10125;

    // 0x141debda9: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141debdaf: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x3c8ba93;

    // 0x141debe09: cmp r9, r11
    *(bytes<0>*)<sym> = v10077;

    // 0x141debe0f: cmp rcx, r11
    *(bytes<0>*)<sym> = v10149;

    // 0x141debe2f: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141debe3d: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141debe4b: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xfb9eb1;

    // 0x141debe9f: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0xb4;
    *(uint8_t*)0x7fff001fed1e = 0x73;
    *(uint8_t*)0x7fff001fed1d = 0xee;
    *(uint8_t*)0x7fff001fed1c = 0x7a;
    *(uint8_t*)0x7fff001fed1b = 0xc7;
    *(uint8_t*)0x7fff001fed1a = 0xc8;
    *(uint8_t*)0x7fff001fed19 = 0xba;
    *(uint64_t*)0x7fff001fed18 = v10609;

    // 0x141debed9: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v10714;

    // 0x141debf99: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10741;

    // 0x141dec013: cmp r8, rax
    *(bytes<0>*)<sym> = 0xab8b5e6f6db63c7b;

    // 0x141dec07f: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x68;

    // 0x141dec08c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11226;

    // 0x141dec0a0: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11143;

    // 0x141dec0c7: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11302;

    // 0x141dec10f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11389;

    // 0x141dec15c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbfc30d6cad005860;

    // 0x141dec162: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11495;

    // 0x141dec179: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11514;

    // 0x141dec1ac: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xab;
    *(uint8_t*)0x7fff001fed26 = 0x60;
    *(uint8_t*)0x7fff001fed25 = 0x90;
    *(uint8_t*)0x7fff001fed24 = 0x10;
    *(uint8_t*)0x7fff001fed23 = 0xc0;
    *(uint8_t*)0x7fff001fed22 = 0xa6;
    *(uint8_t*)0x7fff001fed21 = 0x58;
    *(uint64_t*)0x7fff001fed20 = v11585;

    // 0x141dec281: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v11824;

    // 0x141dec2a9: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11870;

    // 0x141dec2ce: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t406;
    *(uint8_t*)0x7fff001fed5e = t407;
    *(uint8_t*)0x7fff001fed5d = t408;
    *(uint8_t*)0x7fff001fed5c = t409;
    *(uint8_t*)0x7fff001fed5b = t410;
    *(uint8_t*)0x7fff001fed5a = t411;
    *(uint8_t*)0x7fff001fed59 = t412;
    *(uint64_t*)0x7fff001fed58 = v11679;

    // 0x141dec303: cmp r9, rcx
    *(bytes<0>*)<sym> = t413;

    // 0x141dec30a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0xa1;
    *(uint8_t*)0x7fff001fee26 = 0x2b;
    *(uint8_t*)0x7fff001fee25 = 0x20;
    *(uint8_t*)0x7fff001fee24 = 0xbf;
    *(uint8_t*)0x7fff001fee23 = 0xfb;
    *(uint8_t*)0x7fff001fee22 = 0x77;
    *(uint8_t*)0x7fff001fee21 = 0xb7;
    *(uint64_t*)0x7fff001fee20 = v11993;

    // 0x141dec319: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t414;
    *(uint8_t*)0x7fff001fed66 = t415;
    *(uint8_t*)0x7fff001fed65 = t416;
    *(uint8_t*)0x7fff001fed64 = t417;
    *(uint8_t*)0x7fff001fed63 = t418;
    *(uint8_t*)0x7fff001fed62 = t419;
    *(uint8_t*)0x7fff001fed61 = t420;
    *(uint64_t*)0x7fff001fed60 = v12008;

    // 0x141dec327: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12021;

    // 0x141dec335: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t421;
    *(uint8_t*)0x7fff001fed7e = t422;
    *(uint8_t*)0x7fff001fed7d = t423;
    *(uint8_t*)0x7fff001fed7c = t424;
    *(uint8_t*)0x7fff001fed7b = t425;
    *(uint8_t*)0x7fff001fed7a = t426;
    *(uint8_t*)0x7fff001fed79 = t427;
    *(uint64_t*)0x7fff001fed78 = v12034;

    // 0x141dec343: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xd9;
    *(uint8_t*)0x7fff001fed4e = 0x6e;
    *(uint8_t*)0x7fff001fed4d = 0x4;
    *(uint8_t*)0x7fff001fed4c = 0xc4;
    *(uint8_t*)0x7fff001fed4b = 0xde;
    *(uint8_t*)0x7fff001fed4a = 0xda;
    *(uint8_t*)0x7fff001fed49 = 0x4d;
    *(uint64_t*)0x7fff001fed48 = v12047;

    // 0x141dec35c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12064;

    // 0x141dec395: movzx ecx, sil
    *(bytes<0>*)<sym> = t428;
    *(bytes<0>*)<sym> = t429;

    // 0x141dec399: and edi, ecx
    *(bytes<0>*)<sym> = t430;

    // 0x141dec39b: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t431;
    *(uint8_t*)0x7fff001fed86 = t432;
    *(uint8_t*)0x7fff001fed85 = t433;
    *(uint8_t*)0x7fff001fed84 = t434;
    *(uint8_t*)0x7fff001fed83 = t435;
    *(uint8_t*)0x7fff001fed82 = t436;
    *(uint8_t*)0x7fff001fed81 = t437;
    *(uint64_t*)0x7fff001fed80 = v12130;

    // 0x141dec3ac: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t438;
    *(uint8_t*)0x7fff001fedee = t439;
    *(uint8_t*)0x7fff001feded = t440;
    *(uint8_t*)0x7fff001fedec = t441;
    *(uint8_t*)0x7fff001fedeb = t442;
    *(uint8_t*)0x7fff001fedea = t443;
    *(uint8_t*)0x7fff001fede9 = t444;
    *(uint64_t*)0x7fff001fede8 = v12159;

    // 0x141dec3b3: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x3e;
    *(uint8_t*)0x7fff001fed9e = 0xf;
    *(uint8_t*)0x7fff001fed9d = 0xb8;
    *(uint8_t*)0x7fff001fed9c = 0x7e;
    *(uint8_t*)0x7fff001fed9b = 0x3f;
    *(uint8_t*)0x7fff001fed9a = 0x43;
    *(uint8_t*)0x7fff001fed99 = 0x28;
    *(uint64_t*)0x7fff001fed98 = v11852;

    // 0x141dec3bd: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x5e;
    *(uint8_t*)0x7fff001fed96 = 0x24;
    *(uint8_t*)0x7fff001fed95 = 0xf7;
    *(uint8_t*)0x7fff001fed94 = 0x60;
    *(uint8_t*)0x7fff001fed93 = 0x88;
    *(uint8_t*)0x7fff001fed92 = 0x99;
    *(uint8_t*)0x7fff001fed91 = 0xe9;
    *(uint64_t*)0x7fff001fed90 = v11887;

    // 0x141dec404: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t445;
    *(uint8_t*)0x7fff001fed8e = t446;
    *(uint8_t*)0x7fff001fed8d = t447;
    *(uint8_t*)0x7fff001fed8c = t448;
    *(uint8_t*)0x7fff001fed8b = t449;
    *(uint8_t*)0x7fff001fed8a = t450;
    *(uint8_t*)0x7fff001fed89 = t451;
    *(uint64_t*)0x7fff001fed88 = v12273;

    // 0x141dec4a8: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12460;

    // 0x141dec4c3: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12219;

    // 0x141dec4ee: mov qword ptr [r13 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12541;

    // 0x141dec50a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfbf65c958e74974;

    // 0x141dec54c: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x92;
    *(uint8_t*)0x7fff001fedf6 = 0x81;
    *(uint8_t*)0x7fff001fedf5 = 0x9d;
    *(uint8_t*)0x7fff001fedf4 = 0x2d;
    *(uint8_t*)0x7fff001fedf3 = 0x43;
    *(uint8_t*)0x7fff001fedf2 = 0x5b;
    *(uint8_t*)0x7fff001fedf1 = 0xfc;
    *(uint64_t*)0x7fff001fedf0 = v12653;

    // 0x141dec582: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xa1;
    *(uint8_t*)0x7fff001fee0e = 0x2b;
    *(uint8_t*)0x7fff001fee0d = 0x20;
    *(uint8_t*)0x7fff001fee0c = 0xbf;
    *(uint8_t*)0x7fff001fee0b = 0xfb;
    *(uint8_t*)0x7fff001fee0a = 0x77;
    *(uint8_t*)0x7fff001fee09 = 0xb7;
    *(uint64_t*)0x7fff001fee08 = v12719;

    // 0x141dec5ae: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t452;
    *(uint8_t*)0x7fff001fedde = t453;
    *(uint8_t*)0x7fff001feddd = t454;
    *(uint8_t*)0x7fff001feddc = t455;
    *(uint8_t*)0x7fff001feddb = t456;
    *(uint8_t*)0x7fff001fedda = t457;
    *(uint8_t*)0x7fff001fedd9 = t458;
    *(uint64_t*)0x7fff001fedd8 = v12784;

    // 0x141dec64a: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t452;
    *(uint8_t*)0x7fff001fee46 = t453;
    *(uint8_t*)0x7fff001fee45 = t454;
    *(uint8_t*)0x7fff001fee44 = t455;
    *(uint8_t*)0x7fff001fee43 = t456;
    *(uint8_t*)0x7fff001fee42 = t457;
    *(uint8_t*)0x7fff001fee41 = t458;
    *(uint64_t*)0x7fff001fee40 = v12784;

    // 0x141dec64e: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t459;
    *(uint8_t*)0x7fff001fee4e = t460;
    *(uint8_t*)0x7fff001fee4d = t461;
    *(uint8_t*)0x7fff001fee4c = t462;
    *(uint8_t*)0x7fff001fee4b = t463;
    *(uint8_t*)0x7fff001fee4a = t464;
    *(uint8_t*)0x7fff001fee49 = t465;
    *(uint64_t*)0x7fff001fee48 = v12995;

    // 0x141dec658: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13027;

    // 0x141dec674: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t466;
    *(uint8_t*)0x7fff001fedd6 = t467;
    *(uint8_t*)0x7fff001fedd5 = t468;
    *(uint8_t*)0x7fff001fedd4 = t469;
    *(uint8_t*)0x7fff001fedd3 = t435;
    *(uint8_t*)0x7fff001fedd2 = t436;
    *(uint8_t*)0x7fff001fedd1 = t437;
    *(uint64_t*)0x7fff001fedd0 = v13066;

    // 0x141dec6b7: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t470;
    *(uint8_t*)0x7fff001fee76 = t471;
    *(uint8_t*)0x7fff001fee75 = t472;
    *(uint8_t*)0x7fff001fee74 = t473;
    *(uint8_t*)0x7fff001fee73 = t474;
    *(uint8_t*)0x7fff001fee72 = t475;
    *(uint8_t*)0x7fff001fee71 = t476;
    *(uint64_t*)0x7fff001fee70 = v13159;

    // 0x141dec713: mov qword ptr [r12 + 0xa8], r14
    *(uint8_t*)0x7fff001feeef = t477;
    *(uint8_t*)0x7fff001feeee = t478;
    *(uint8_t*)0x7fff001feeed = t479;
    *(uint8_t*)0x7fff001feeec = t480;
    *(uint8_t*)0x7fff001feeeb = t481;
    *(uint8_t*)0x7fff001feeea = t482;
    *(uint8_t*)0x7fff001feee9 = t483;
    *(uint64_t*)0x7fff001feee8 = v13253;

    // 0x141dec753: or eax, r13d
    *(bytes<0>*)<sym> = t484;

    // 0x141dec756: cmp r15, rcx
    *(bytes<0>*)<sym> = t485;

    // 0x141dec759: adc ebx, r13d
    *(bytes<0>*)<sym> = t486;

    // 0x141dec75f: cmp r15, r14
    *(bytes<0>*)<sym> = v13304;

    // 0x141dec762: sbb ebx, eax
    *(bytes<0>*)<sym> = t487;

    // 0x141dec782: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t488;
    *(uint8_t*)0x7fff001fef2e = t489;
    *(uint8_t*)0x7fff001fef2d = t490;
    *(uint8_t*)0x7fff001fef2c = t491;
    *(uint8_t*)0x7fff001fef2b = t492;
    *(uint8_t*)0x7fff001fef2a = t493;
    *(uint8_t*)0x7fff001fef29 = t494;
    *(uint64_t*)0x7fff001fef28 = v13418;

    // 0x141dec7cf: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t495;
    *(uint8_t*)0x7fff001fef36 = t496;
    *(uint8_t*)0x7fff001fef35 = t497;
    *(uint8_t*)0x7fff001fef34 = t498;
    *(uint8_t*)0x7fff001fef33 = t499;
    *(uint8_t*)0x7fff001fef32 = t500;
    *(uint8_t*)0x7fff001fef31 = t501;
    *(uint64_t*)0x7fff001fef30 = v13518;

    // 0x141dec7e1: and eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t502;

    // 0x141dec7f5: and eax, 1
    *(bytes<0>*)<sym> = t503;

    // 0x141dec802: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t504;
    *(uint8_t*)0x7fff001fefb6 = t505;
    *(uint8_t*)0x7fff001fefb5 = t506;
    *(uint8_t*)0x7fff001fefb4 = t507;
    *(uint8_t*)0x7fff001fefb3 = t508;
    *(uint8_t*)0x7fff001fefb2 = t509;
    *(uint8_t*)0x7fff001fefb1 = t510;
    *(uint64_t*)0x7fff001fefb0 = v13587;

    // 0x141dec87f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t511;
    *(uint8_t*)0x7fff001fefde = t512;
    *(uint8_t*)0x7fff001fefdd = t513;
    *(uint8_t*)0x7fff001fefdc = t514;
    *(uint8_t*)0x7fff001fefdb = t515;
    *(uint8_t*)0x7fff001fefda = t516;
    *(uint8_t*)0x7fff001fefd9 = t517;
    *(uint64_t*)0x7fff001fefd8 = v13731;

    // 0x141dec8cd: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v13808;

    // 0x140403ad0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x140403ad5;

    // 0x140403add: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x3a;
    *(uint64_t*)0x7fff001feff8 = 0x140403ae1;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf0;
    *(uint64_t*)0x7fff001feff0 = v14049;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t518;
    *(uint8_t*)0x7fff001fefee = t519;
    *(uint8_t*)0x7fff001fefed = t520;
    *(uint8_t*)0x7fff001fefec = t521;
    *(uint8_t*)0x7fff001fefeb = t522;
    *(uint8_t*)0x7fff001fefea = t523;
    *(uint8_t*)0x7fff001fefe9 = t524;
    *(uint64_t*)0x7fff001fefe8 = v14057;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t525;
    *(uint8_t*)0x7fff001fefe6 = t526;
    *(uint8_t*)0x7fff001fefe5 = t527;
    *(uint8_t*)0x7fff001fefe4 = t528;
    *(uint8_t*)0x7fff001fefe3 = t529;
    *(uint8_t*)0x7fff001fefe2 = t530;
    *(uint8_t*)0x7fff001fefe1 = t531;
    *(uint64_t*)0x7fff001fefe0 = v14089;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t532;
    *(uint8_t*)0x7fff001fefde = t533;
    *(uint8_t*)0x7fff001fefdd = t534;
    *(uint8_t*)0x7fff001fefdc = t535;
    *(uint8_t*)0x7fff001fefdb = t536;
    *(uint8_t*)0x7fff001fefda = t537;
    *(uint8_t*)0x7fff001fefd9 = t538;
    *(uint64_t*)0x7fff001fefd8 = v14087;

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
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;
```
