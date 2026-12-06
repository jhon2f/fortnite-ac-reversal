# Devirtualized pseudocode — chain driver_1403d73f7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d73f7` |
| seed | `0x20a622ad7e3ab99e` |
| insns_emulated | `4000` |
| expected_insns | `10736` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142134e14` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3631 |
| raw mem_writes | 2667 |
| stmts after lifting | 6298 |
| constant-only writes before fold | 4085 |
| constant-only writes after fold  | 4085 |
| byte-stores coalesced | 273 |
| stmts killed by DCE | 3218 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xc450147c878c9da0
   rcx = 0x14043b4de
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x5ff26046fc4f164e
   rsp = 0x7fff001fee38
   rip = 0x14043b4de
```

## CSE common sub-expressions

```
    t1 = (v10235 ^ v10231)
    t2 = (v10237 * v10231)
    t3 = (v10248 >> 0x3c)
    t4 = (v10257 >> 0x20)
    t5 = (v10259 >> (zext<64>(extract<7:0>(v10250)) & 0x3f))
    t6 = (v10266 ^ v10244)
    t7 = (v10283 * v10231)
    t8 = (v10296 ^ v10294)
    t9 = (v10298 * v10294)
   t10 = (v10309 >> 0x3c)
   t11 = (v10318 >> 0x20)
   t12 = (v10320 >> (zext<64>(extract<7:0>(v10311)) & 0x3f))
   t13 = (v10327 ^ v10305)
   t14 = (v10334 * v10294)
   t15 = (v10341 ^ v10290)
   t16 = (v10354 ^ v10352)
   t17 = (v10356 * v10352)
   t18 = (v10367 >> 0x3c)
   t19 = (v10376 >> 0x20)
   t20 = (v10378 >> (zext<64>(extract<7:0>(v10369)) & 0x3f))
   t21 = (v10392 ^ v10345)
   t22 = (v10385 ^ v10363)
   t23 = (v10401 * v10352)
   t24 = (v10408 ^ v10290)
   t25 = (v10419 ^ v10412)
   t26 = (v10421 | v10394)
   t27 = concat(0x0, ((v10463 == 1) ? 0x1 : 0x0))
   t28 = (v10469 ^ v10467)
   t29 = (v10471 * v10467)
   t30 = (v10482 >> 0x3c)
   t31 = (v10491 >> 0x20)
   t32 = (v10493 >> (zext<64>(extract<7:0>(v10484)) & 0x3f))
   t33 = (v10500 ^ v10478)
   t34 = (v10514 * v10467)
   t35 = (v10521 ^ v10290)
   t36 = concat(0x0, ((v10547 == 1) ? 0x1 : 0x0))
   t37 = (v10555 ^ v10553)
   t38 = (v10557 * v10553)
   t39 = (v10568 >> 0x3c)
   t40 = (v10577 >> 0x20)
   t41 = (v10579 >> (zext<64>(extract<7:0>(v10570)) & 0x3f))
   t42 = (v10586 ^ v10564)
   t43 = (v10613 * v10553)
   t44 = (v10620 ^ v10290)
   t45 = (v10631 - v8787)
   t46 = (v10639 - v9619)
   t47 = (v10687 + v10679)
   t48 = (v10790 & v10786)
   t49 = (v10799 | v10792)
   t50 = (v10810 * v10808)
   t51 = (v10880 | v10792)
   t52 = (v10895 * v10801)
   t53 = (v10901 * v10891)
   t54 = (v10907 * v10891)
   t55 = (v10909 + v10897)
   t56 = (v10808 * v10882)
   t57 = (v10925 * v10882)
   t58 = (v10933 & v10935)
   t59 = (v10937 + v10937)
   t60 = (v10931 + v10935)
   t61 = (v10952 - v10944)
   t62 = (v10931 >> 0x21)
   t63 = zext<?>(v10984)
   t64 = (v10921 + v10913)
   t65 = (v10927 + v10913)
   t66 = (v10788 + v10913)
   t67 = (v10964 & v11056)
   t68 = (v10954 & v11056)
   t69 = (v10966 >> 0x22)
   t70 = zext<?>(v11094)
   t71 = (v10956 & v11056)
   t72 = zext<?>(v11118)
   t73 = (v11119 << 0x22)
   t74 = (v11127 + v11103)
   t75 = (v11134 + v10913)
   t76 = (v11174 - v11052)
   t77 = (v11158 - v11052)
   t78 = (v10903 + v10812)
   t79 = (v11245 - v11202)
   t80 = (v11237 + v11202)
   t81 = (v11395 + v3070)
   t82 = (v11467 - v11516)
   t83 = (v11491 - v11516)
   t84 = (v11499 + v11516)
   t85 = (v11930 & v11928)
   t86 = (v11941 * v11948)
   t87 = (v12170 * v11928)
   t88 = (v12224 - v12250)
   t89 = (v12240 - v12250)
   t90 = (v12624 - v12626)
   t91 = (v13166 - v13168)
   t92 = (v13331 + v13168)
   t93 = (v14257 ^ v14255)
   t94 = (v14259 * v14255)
   t95 = (v14270 >> 0x3c)
   t96 = (v14279 >> 0x20)
   t97 = (v14281 >> (zext<64>(extract<7:0>(v14272)) & 0x3f))
   t98 = (v14288 ^ v14266)
   t99 = (v14304 ^ v14302)
  t100 = (v14306 * v14302)
  t101 = (v14317 >> 0x3c)
  t102 = (v14326 >> 0x20)
  t103 = (v14328 >> (zext<64>(extract<7:0>(v14319)) & 0x3f))
  t104 = (v14295 * v14255)
  t105 = (v14335 ^ v14313)
  t106 = (v14346 * v14302)
  t107 = (v14353 ^ v14342)
  t108 = (v14366 ^ v14364)
  t109 = (v14370 * v14364)
  t110 = (v14381 >> 0x3c)
  t111 = (v14390 >> 0x20)
  t112 = (v14392 >> (zext<64>(extract<7:0>(v14383)) & 0x3f))
  t113 = (v14406 ^ v14357)
  t114 = (v14399 ^ v14377)
  t115 = (v14415 * v14364)
  t116 = (v14422 ^ v14342)
  t117 = (v14433 ^ v14426)
  t118 = (v14435 | v14408)
  t119 = concat(0x2a9c35ba3e3489, ((v14487 == 1) ? 0x1 : 0x0))
  t120 = (v14493 ^ v14491)
  t121 = (v14506 * v14491)
  t122 = (v14517 >> 0x3c)
  t123 = (v14526 >> 0x20)
  t124 = (v14528 >> (zext<64>(extract<7:0>(v14519)) & 0x3f))
  t125 = (v14535 ^ v14513)
  t126 = (v14542 * v14491)
  t127 = (v14549 ^ v14342)
  t128 = concat(0x0, ((v14582 == 1) ? 0x1 : 0x0))
  t129 = (v14592 ^ v14590)
  t130 = (v14594 * v14590)
  t131 = (v14605 >> 0x3c)
  t132 = (v14614 >> 0x20)
  t133 = (v14616 >> (zext<64>(extract<7:0>(v14607)) & 0x3f))
  t134 = (v14623 ^ v14601)
  t135 = (v14650 * v14590)
  t136 = (v14657 ^ v14342)
  t137 = (v14697 + v14689)
  t138 = (v15916 * v15923)
  t139 = (v16188 * v15546)
  t140 = (v16262 * v16256)
  t141 = (v16322 * v16324)
  t142 = (v16356 * v16324)
  t143 = (v16324 * v16336)
  t144 = (v16444 * v16256)
  t145 = (v16458 * v16256)
  t146 = (v16720 * v16722)
  t147 = (v16872 + v14661)
  t148 = (v19165 * v19152)
  t149 = (v19173 ^ v19171)
  t150 = (v19175 * v19171)
  t151 = (v19186 >> 0x3c)
  t152 = (v19195 >> 0x20)
  t153 = (v19197 >> (zext<64>(extract<7:0>(v19188)) & 0x3f))
  t154 = (v19204 ^ v19182)
  t155 = (v19229 * v19171)
  t156 = (v19242 ^ v19240)
  t157 = (v19244 * v19240)
  t158 = (v19255 >> 0x3c)
  t159 = (v19264 >> 0x20)
  t160 = (v19266 >> (zext<64>(extract<7:0>(v19257)) & 0x3f))
  t161 = (v19273 ^ v19251)
  t162 = (v19280 * v19240)
  t163 = (v19287 ^ v19236)
  t164 = concat(0x0, ((v19353 == 1) ? 0x1 : 0x0))
  t165 = (v19359 ^ v19357)
  t166 = (v19361 * v19357)
  t167 = (v19372 >> 0x3c)
  t168 = (v19381 >> 0x20)
  t169 = (v19383 >> (zext<64>(extract<7:0>(v19374)) & 0x3f))
  t170 = (v19390 ^ v19368)
  t171 = (v19397 * v19357)
  t172 = (v19404 ^ v19236)
  t173 = concat(0x0, ((v19437 == 1) ? 0x1 : 0x0))
  t174 = (v19443 ^ v19441)
  t175 = (v19445 * v19441)
  t176 = (v19456 >> 0x3c)
  t177 = (v19465 >> 0x20)
  t178 = (v19467 >> (zext<64>(extract<7:0>(v19458)) & 0x3f))
  t179 = (v19474 ^ v19452)
  t180 = (v19481 * v19441)
  t181 = (v19488 ^ v19236)
  t182 = concat(0x0, ((v19507 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v19638)
  t184 = (v19167 ^ v19666)
  t185 = (v19668 * v19666)
  t186 = (v19679 >> 0x3c)
  t187 = (v19688 >> 0x20)
  t188 = (v19690 >> (zext<64>(extract<7:0>(v19681)) & 0x3f))
  t189 = (v19697 ^ v19675)
  t190 = (v19704 * v19666)
  t191 = (v19711 ^ v19236)
  t192 = (v19715 - v19722)
  t193 = (v19738 + v19730)
  t194 = zext<?>(v20536)
  t195 = zext<?>(v20541)
  t196 = zext<?>(v20549)
  t197 = zext<?>(v20558)
  t198 = zext<?>(v20570)
  t199 = zext<?>(v20590)
  t200 = zext<?>(v20600)
  t201 = zext<?>(v20603)
  t202 = zext<?>(v20620)
  t203 = (v20637 >> 0x17)
  t204 = zext<?>(v20646)
  t205 = (v20656 >> 0x16)
  t206 = zext<?>(v20696)
  t207 = concat(0x0, (((~(v20713) & ~(v20717)) == 1) ? 0x1 : 0x0))
  t208 = concat(0x0, (((~(v20730) & ~(v20734)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v20738)
  t210 = zext<?>(v20749)
  t211 = zext<?>(v20757)
  t212 = zext<?>(v20766)
  t213 = zext<?>(v20775)
  t214 = (v20767 << 0x17)
  t215 = (v20621 | v20783)
  t216 = (v20534 >> 0x2d)
  t217 = zext<?>(v20815)
  t218 = (v20832 >> 0x2e)
  t219 = concat(0x0, (((~(v20850) & ~(v20854)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v20858)
  t221 = concat(0x0, ((v20879 == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v20883)
  t223 = zext<?>(v20891)
  t224 = concat(0x0, (((~(v20908) & ~(v20912)) == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v20916)
  t226 = zext<?>(v20925)
  t227 = concat(0x0, ((v20946 == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v20950)
  t229 = zext<?>(v20958)
  t230 = zext<?>(v20966)
  t231 = zext<?>(v20975)
  t232 = zext<?>(v20984)
  t233 = zext<?>(v20993)
  t234 = (v21002 & v20790)
  t235 = (v20994 << 0x2e)
  t236 = (v21004 | v21011)
  t237 = (v21025 * v19522)
  t238 = (v21027 - v21018)
  t239 = (v21039 + v21018)
  t240 = zext<?>(v21055)
  t241 = zext<?>(v21063)
  t242 = zext<?>(v21073)
  t243 = zext<?>(v21076)
  t244 = (v21104 >> 0x15)
  t245 = zext<?>(v21124)
  t246 = concat(0x0, (((~(v21141) & ~(v21145)) == 1) ? 0x1 : 0x0))
  t247 = concat(0x0, (((~(v21158) & ~(v21162)) == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v21168)
  t249 = zext<?>(v21171)
  t250 = zext<?>(v21182)
  t251 = zext<?>(v21191)
  t252 = (v21192 << 0x16)
  t253 = (v21064 | v21202)
  t254 = zext<?>(v21218)
  t255 = zext<?>(v21226)
  t256 = (v21245 >> 0x2c)
  t257 = (v21243 >> 0x2b)
  t258 = zext<?>(v21279)
  t259 = concat(0x0, (((~(v21296) & ~(v21300)) == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v21304)
  t261 = concat(0x0, ((v21325 == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v21329)
  t263 = zext<?>(v21337)
  t264 = concat(0x0, (((~(v21354) & ~(v21358)) == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v21362)
  t266 = zext<?>(v21371)
  t267 = concat(0x0, ((v21392 == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v21396)
  t269 = zext<?>(v21404)
  t270 = zext<?>(v21412)
  t271 = zext<?>(v21421)
  t272 = zext<?>(v21430)
  t273 = zext<?>(v21439)
  t274 = (v21440 << 0x2c)
  t275 = (v21209 & v21455)
  t276 = (v21457 - v21043)
  t277 = (v21464 + v21448)
  t278 = (v21499 * v21501)
  t279 = (v21503 - v21043)
  t280 = -(v21043)
  t281 = (v21567 - v21043)
  t282 = (v21703 * v21705)
  t283 = (v21717 * v21713)
  t284 = (v21719 + v21707)
  t285 = (v21731 * v21713)
  t286 = (v21755 * v21705)
  t287 = (v21759 + v21733)
  t288 = (v21775 * v21757)
  t289 = (v21785 + v21777)
  t290 = (v21823 * v21821)
  t291 = (v21825 + v21733)
  t292 = zext<?>(v21839)
  t293 = zext<?>(v21842)
  t294 = zext<?>(v21850)
  t295 = zext<?>(v21859)
  t296 = zext<?>(v21868)
  t297 = zext<?>(v21877)
  t298 = zext<?>(v21886)
  t299 = zext<?>(v21891)
  t300 = zext<?>(v21899)
  t301 = zext<?>(v21909)
  t302 = concat(0x0, (((~(v21926) & ~(v21930)) == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v21961)
  t304 = zext<?>(v21972)
  t305 = zext<?>(v21981)
  t306 = (v21982 << 0x16)
  t307 = (v21900 | v21992)
  t308 = zext<?>(v22008)
  t309 = zext<?>(v22016)
  t310 = zext<?>(v22026)
  t311 = zext<?>(v22034)
  t312 = zext<?>(v22043)
  t313 = concat(0x0, ((v22064 == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v22068)
  t315 = concat(0x0, (((~(v22085) & ~(v22089)) == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v22093)
  t317 = zext<?>(v22101)
  t318 = zext<?>(v22118)
  t319 = zext<?>(v22127)
  t320 = zext<?>(v22136)
  t321 = (v22137 << 0x2c)
  t322 = (v21999 & v22152)
  t323 = (v22154 | v22145)
  t324 = (v22168 * v19535)
  t325 = (v22179 + v21733)
  t326 = (v22195 * v22161)
  t327 = (v22201 + v21829)
  t328 = (v22209 + v21829)
  t329 = (v22299 * v22301)
  t330 = (v22313 * v22309)
  t331 = (v22315 + v22303)
  t332 = (v22327 * v22309)
  t333 = (v22333 * v22301)
  t334 = (v22335 + v22329)
  t335 = (v22434 * v22301)
  t336 = (v22442 * v22440)
  t337 = (v22448 * v22301)
  t338 = (v22436 + v22361)
  t339 = (v22444 + v22361)
  t340 = (v22455 + v22361)
  t341 = extract<63:56>(v2048)
  t342 = extract<55:48>(v2048)
  t343 = extract<47:40>(v2048)
  t344 = extract<39:32>(v2048)
  t345 = extract<31:24>(v2048)
  t346 = extract<23:16>(v2048)
  t347 = extract<15:8>(v2048)
  t348 = extract<63:56>(v2050)
  t349 = extract<55:48>(v2050)
  t350 = extract<47:40>(v2050)
  t351 = extract<39:32>(v2050)
  t352 = extract<31:24>(v2050)
  t353 = extract<23:16>(v2050)
  t354 = extract<15:8>(v2050)
  t355 = extract<63:56>(v2054)
  t356 = extract<55:48>(v2054)
  t357 = extract<47:40>(v2054)
  t358 = extract<39:32>(v2054)
  t359 = extract<31:24>(v2054)
  t360 = extract<23:16>(v2054)
  t361 = extract<15:8>(v2054)
  t362 = extract<63:56>(v2058)
  t363 = extract<55:48>(v2058)
  t364 = extract<47:40>(v2058)
  t365 = extract<39:32>(v2058)
  t366 = extract<31:24>(v2058)
  t367 = extract<23:16>(v2058)
  t368 = extract<15:8>(v2058)
  t369 = extract<63:56>(v2056)
  t370 = extract<55:48>(v2056)
  t371 = extract<47:40>(v2056)
  t372 = extract<39:32>(v2056)
  t373 = extract<31:24>(v2056)
  t374 = extract<23:16>(v2056)
  t375 = extract<15:8>(v2056)
  t376 = extract<63:56>(v2051)
  t377 = extract<55:48>(v2051)
  t378 = extract<47:40>(v2051)
  t379 = extract<39:32>(v2051)
  t380 = extract<31:24>(v2051)
  t381 = extract<23:16>(v2051)
  t382 = extract<15:8>(v2051)
  t383 = extract<63:56>(v2053)
  t384 = extract<55:48>(v2053)
  t385 = extract<47:40>(v2053)
  t386 = extract<39:32>(v2053)
  t387 = extract<31:24>(v2053)
  t388 = extract<23:16>(v2053)
  t389 = extract<15:8>(v2053)
  t390 = extract<63:56>(v2055)
  t391 = extract<55:48>(v2055)
  t392 = extract<47:40>(v2055)
  t393 = extract<39:32>(v2055)
  t394 = extract<31:24>(v2055)
  t395 = extract<23:16>(v2055)
  t396 = extract<15:8>(v2055)
  t397 = extract<63:56>(v2057)
  t398 = extract<55:48>(v2057)
  t399 = extract<47:40>(v2057)
  t400 = extract<39:32>(v2057)
  t401 = extract<31:24>(v2057)
  t402 = extract<23:16>(v2057)
  t403 = extract<15:8>(v2057)
  t404 = extract<63:56>(v2403)
  t405 = extract<55:48>(v2403)
  t406 = extract<47:40>(v2403)
  t407 = extract<39:32>(v2403)
  t408 = extract<31:24>(v2403)
  t409 = extract<23:16>(v2403)
  t410 = extract<15:8>(v2403)
  t411 = extract<63:56>(v2059)
  t412 = extract<55:48>(v2059)
  t413 = extract<47:40>(v2059)
  t414 = extract<39:32>(v2059)
  t415 = extract<31:24>(v2059)
  t416 = extract<23:16>(v2059)
  t417 = extract<15:8>(v2059)
  t418 = extract<63:56>(v2049)
  t419 = extract<55:48>(v2049)
  t420 = extract<47:40>(v2049)
  t421 = extract<39:32>(v2049)
  t422 = extract<31:24>(v2049)
  t423 = extract<23:16>(v2049)
  t424 = extract<15:8>(v2049)
  t425 = extract<63:56>(v3057)
  t426 = extract<55:48>(v3057)
  t427 = extract<47:40>(v3057)
  t428 = extract<39:32>(v3057)
  t429 = extract<31:24>(v3057)
  t430 = extract<23:16>(v3057)
  t431 = extract<15:8>(v3057)
  t432 = extract<63:56>(v3070)
  t433 = extract<55:48>(v3070)
  t434 = extract<47:40>(v3070)
  t435 = extract<39:32>(v3070)
  t436 = extract<31:24>(v3070)
  t437 = extract<23:16>(v3070)
  t438 = extract<15:8>(v3070)
  t439 = extract<63:56>(v3096)
  t440 = extract<55:48>(v3096)
  t441 = extract<47:40>(v3096)
  t442 = extract<39:32>(v3096)
  t443 = extract<31:24>(v3096)
  t444 = extract<23:16>(v3096)
  t445 = extract<15:8>(v3096)
  t446 = extract<63:56>(v3122)
  t447 = extract<55:48>(v3122)
  t448 = extract<47:40>(v3122)
  t449 = extract<39:32>(v3122)
  t450 = extract<31:24>(v3122)
  t451 = extract<23:16>(v3122)
  t452 = extract<15:8>(v3122)
  t453 = extract<63:56>(v3135)
  t454 = extract<55:48>(v3135)
  t455 = extract<47:40>(v3135)
  t456 = extract<39:32>(v3135)
  t457 = extract<31:24>(v3135)
  t458 = extract<23:16>(v3135)
  t459 = extract<15:8>(v3135)
  t460 = extract<63:56>(v3148)
  t461 = extract<55:48>(v3148)
  t462 = extract<47:40>(v3148)
  t463 = extract<39:32>(v3148)
  t464 = extract<31:24>(v3148)
  t465 = extract<23:16>(v3148)
  t466 = extract<15:8>(v3148)
  t467 = extract<63:56>(v3187)
  t468 = extract<55:48>(v3187)
  t469 = extract<47:40>(v3187)
  t470 = extract<39:32>(v3187)
  t471 = extract<31:24>(v3187)
  t472 = extract<23:16>(v3187)
  t473 = extract<15:8>(v3187)
  t474 = (v10525 - v10532)
  t475 = extract<63:56>(v10812)
  t476 = extract<55:48>(v10812)
  t477 = extract<47:40>(v10812)
  t478 = extract<39:32>(v10812)
  t479 = extract<31:24>(v10812)
  t480 = extract<23:16>(v10812)
  t481 = extract<15:8>(v10812)
  t482 = (extract<31:0>(v10968) & 0x3000)
  t483 = (v11065 - v11058)
  t484 = ((0x1800 + extract<31:0>(v11072)) + zext<?>(v11088))
  t485 = (v11065 - v11103)
  t486 = (v11094 - (v10984 + zext<?>(v11112)))
  t487 = extract<63:56>(v11334)
  t488 = extract<55:48>(v11334)
  t489 = extract<47:40>(v11334)
  t490 = extract<39:32>(v11334)
  t491 = extract<31:24>(v11334)
  t492 = extract<23:16>(v11334)
  t493 = extract<15:8>(v11334)
  t494 = extract<63:56>(v12640)
  t495 = extract<55:48>(v12640)
  t496 = extract<47:40>(v12640)
  t497 = extract<39:32>(v12640)
  t498 = extract<31:24>(v12640)
  t499 = extract<23:16>(v12640)
  t500 = extract<15:8>(v12640)
  t501 = extract<63:56>(v13209)
  t502 = extract<55:48>(v13209)
  t503 = extract<47:40>(v13209)
  t504 = extract<39:32>(v13209)
  t505 = extract<31:24>(v13209)
  t506 = extract<23:16>(v13209)
  t507 = extract<15:8>(v13209)
  t508 = extract<63:56>(v11568)
  t509 = extract<55:48>(v11568)
  t510 = extract<47:40>(v11568)
  t511 = extract<39:32>(v11568)
  t512 = extract<31:24>(v11568)
  t513 = extract<23:16>(v11568)
  t514 = extract<15:8>(v11568)
  t515 = extract<63:56>(v12336)
  t516 = extract<55:48>(v12336)
  t517 = extract<47:40>(v12336)
  t518 = extract<39:32>(v12336)
  t519 = extract<31:24>(v12336)
  t520 = extract<23:16>(v12336)
  t521 = extract<15:8>(v12336)
  t522 = extract<63:56>(v13255)
  t523 = extract<55:48>(v13255)
  t524 = extract<47:40>(v13255)
  t525 = extract<39:32>(v13255)
  t526 = extract<31:24>(v13255)
  t527 = extract<23:16>(v13255)
  t528 = extract<15:8>(v13255)
  t529 = extract<63:56>(v13335)
  t530 = extract<55:48>(v13335)
  t531 = extract<47:40>(v13335)
  t532 = extract<39:32>(v13335)
  t533 = extract<31:24>(v13335)
  t534 = extract<23:16>(v13335)
  t535 = extract<15:8>(v13335)
  t536 = extract<63:56>(v13737)
  t537 = extract<55:48>(v13737)
  t538 = extract<47:40>(v13737)
  t539 = extract<39:32>(v13737)
  t540 = extract<31:24>(v13737)
  t541 = extract<23:16>(v13737)
  t542 = extract<15:8>(v13737)
  t543 = extract<63:56>(v14368)
  t544 = extract<55:48>(v14368)
  t545 = extract<47:40>(v14368)
  t546 = extract<39:32>(v14368)
  t547 = extract<31:24>(v14368)
  t548 = extract<23:16>(v14368)
  t549 = extract<15:8>(v14368)
  t550 = (v14560 - v14567)
  t551 = extract<63:56>(v14661)
  t552 = extract<55:48>(v14661)
  t553 = extract<47:40>(v14661)
  t554 = extract<39:32>(v14661)
  t555 = extract<31:24>(v14661)
  t556 = extract<23:16>(v14661)
  t557 = extract<15:8>(v14661)
  t558 = extract<63:56>(v15546)
  t559 = extract<55:48>(v15546)
  t560 = extract<47:40>(v15546)
  t561 = extract<39:32>(v15546)
  t562 = extract<31:24>(v15546)
  t563 = extract<23:16>(v15546)
  t564 = extract<15:8>(v15546)
  t565 = extract<63:56>(v15559)
  t566 = extract<55:48>(v15559)
  t567 = extract<47:40>(v15559)
  t568 = extract<39:32>(v15559)
  t569 = extract<31:24>(v15559)
  t570 = extract<23:16>(v15559)
  t571 = extract<15:8>(v15559)
  t572 = extract<63:56>(v15585)
  t573 = extract<55:48>(v15585)
  t574 = extract<47:40>(v15585)
  t575 = extract<39:32>(v15585)
  t576 = extract<31:24>(v15585)
  t577 = extract<23:16>(v15585)
  t578 = extract<15:8>(v15585)
  t579 = extract<63:56>(v16212)
  t580 = extract<55:48>(v16212)
  t581 = extract<47:40>(v16212)
  t582 = extract<39:32>(v16212)
  t583 = extract<31:24>(v16212)
  t584 = extract<23:16>(v16212)
  t585 = extract<15:8>(v16212)
  t586 = extract<63:56>(v16417)
  t587 = extract<55:48>(v16417)
  t588 = extract<47:40>(v16417)
  t589 = extract<39:32>(v16417)
  t590 = extract<31:24>(v16417)
  t591 = extract<23:16>(v16417)
  t592 = extract<15:8>(v16417)
  t593 = extract<63:56>(v16520)
  t594 = extract<55:48>(v16520)
  t595 = extract<47:40>(v16520)
  t596 = extract<39:32>(v16520)
  t597 = extract<31:24>(v16520)
  t598 = extract<23:16>(v16520)
  t599 = extract<15:8>(v16520)
  t600 = extract<63:56>(v17040)
  t601 = extract<55:48>(v17040)
  t602 = extract<47:40>(v17040)
  t603 = extract<39:32>(v17040)
  t604 = extract<31:24>(v17040)
  t605 = extract<23:16>(v17040)
  t606 = extract<15:8>(v17040)
  t607 = extract<63:56>(v19152)
  t608 = extract<55:48>(v19152)
  t609 = extract<47:40>(v19152)
  t610 = extract<39:32>(v19152)
  t611 = extract<31:24>(v19152)
  t612 = extract<23:16>(v19152)
  t613 = extract<15:8>(v19152)
  t614 = (v19331 - v19338)
  t615 = (v19415 - v19422)
  t616 = (v19492 - v19499)
  t617 = extract<63:56>(v19522)
  t618 = extract<55:48>(v19522)
  t619 = extract<47:40>(v19522)
  t620 = extract<39:32>(v19522)
  t621 = extract<31:24>(v19522)
  t622 = extract<23:16>(v19522)
  t623 = extract<15:8>(v19522)
  t624 = extract<63:56>(v19535)
  t625 = extract<55:48>(v19535)
  t626 = extract<47:40>(v19535)
  t627 = extract<39:32>(v19535)
  t628 = extract<31:24>(v19535)
  t629 = extract<23:16>(v19535)
  t630 = extract<15:8>(v19535)
  t631 = extract<63:56>(v19561)
  t632 = extract<55:48>(v19561)
  t633 = extract<47:40>(v19561)
  t634 = extract<39:32>(v19561)
  t635 = extract<31:24>(v19561)
  t636 = extract<23:16>(v19561)
  t637 = extract<15:8>(v19561)
  t638 = (extract<31:0>(v19636) & extract<31:0>(v19439))
  t639 = extract<31:0>(v20534)
  t640 = (v20536 & 0x400)
  t641 = (v20541 + v20541)
  t642 = extract<31:0>((v20534 + v20539))
  t643 = extract<31:24>((v20534 + v20539))
  t644 = extract<23:16>((v20534 + v20539))
  t645 = extract<15:8>((v20534 + v20539))
  t646 = extract<7:0>((v20534 + v20539))
  t647 = (v20558 - v20549)
  t648 = (v20558 & 0x7fffff)
  t649 = (v20600 & 0x3fffff)
  t650 = extract<31:24>(v20603)
  t651 = extract<23:16>(v20603)
  t652 = extract<15:8>(v20603)
  t653 = (v20570 & 0x7fffff)
  t654 = extract<31:0>((v20639 + v20630))
  t655 = extract<63:56>(v20658)
  t656 = extract<55:48>(v20658)
  t657 = extract<47:40>(v20658)
  t658 = extract<39:32>(v20658)
  t659 = extract<31:24>(v20658)
  t660 = extract<23:16>(v20658)
  t661 = extract<15:8>(v20658)
  t662 = (extract<31:0>(v20658) & 0x1800000)
  t663 = (0x400 - v20590)
  t664 = (v20620 - v20590)
  t665 = (v20646 + extract<31:0>(v20719))
  t666 = (v20738 & 0x7fffff)
  t667 = (v20738 - v20696)
  t668 = (v20757 - extract<31:0>(v20736))
  t669 = (0x7fffff & v20766)
  t670 = (extract<31:0>(v20808) & 0x3)
  t671 = (0x400000 - v20749)
  t672 = (extract<31:0>(v20639) + extract<31:0>(v20719))
  t673 = (v20858 & 0x7fffff)
  t674 = (extract<31:0>(v20881) & extract<31:0>(v20719))
  t675 = (v20883 | extract<31:0>(v20856))
  t676 = (v20775 - v20749)
  t677 = (v20696 + extract<31:0>(v20736))
  t678 = -(v20916)
  t679 = (v20925 & 0x7fffff)
  t680 = (extract<31:0>(v20948) & extract<31:0>(v20736))
  t681 = (v20950 | extract<31:0>(v20914))
  t682 = (v20958 + v20815)
  t683 = (extract<31:0>(v20834) + 0x1)
  t684 = (v20975 + v20891)
  t685 = (v20984 - v20966)
  t686 = (v20558 & 0x3fffff)
  t687 = (v20570 & 0x3fffff)
  t688 = extract<31:0>(v21071)
  t689 = (v21073 & 0x3fffff)
  t690 = extract<31:24>(v21076)
  t691 = extract<23:16>(v21076)
  t692 = extract<15:8>(v21076)
  t693 = extract<7:0>(v21076)
  t694 = extract<63:56>(v21106)
  t695 = extract<55:48>(v21106)
  t696 = extract<47:40>(v21106)
  t697 = extract<39:32>(v21106)
  t698 = extract<31:24>(v21106)
  t699 = extract<23:16>(v21106)
  t700 = extract<15:8>(v21106)
  t701 = (0x3000000 & extract<31:0>(v21106))
  t702 = (v20603 - v21055)
  t703 = (v21063 - v21055)
  t704 = extract<31:0>((v21071 + v21166))
  t705 = (v21168 + extract<31:0>(v21147))
  t706 = (v21171 - v21124)
  t707 = (v21182 - extract<31:0>(v21164))
  t708 = (v21171 & 0x3fffff)
  t709 = (v21191 & 0x3fffff)
  t710 = extract<63:56>(v21254)
  t711 = extract<55:48>(v21254)
  t712 = extract<47:40>(v21254)
  t713 = extract<39:32>(v21254)
  t714 = extract<31:24>(v21254)
  t715 = extract<23:16>(v21254)
  t716 = extract<15:8>(v21254)
  t717 = (0xc & extract<31:0>(v21254))
  t718 = (v21076 - v21218)
  t719 = (0x1800000 + extract<31:0>(v21147))
  t720 = (v21304 & 0x3fffff)
  t721 = (extract<31:0>(v21327) & extract<31:0>(v21147))
  t722 = (v21329 | extract<31:0>(v21302))
  t723 = (v21226 - v21218)
  t724 = (v21124 + extract<31:0>(v21164))
  t725 = -(v21362)
  t726 = (v21371 & 0x3fffff)
  t727 = (extract<31:0>(v21394) & extract<31:0>(v21164))
  t728 = (v21396 | extract<31:0>(v21360))
  t729 = (v21404 + v21279)
  t730 = (0x6 + extract<31:0>(v21247))
  t731 = (v21421 + v21337)
  t732 = (v21430 - v21412)
  t733 = extract<31:0>(v21837)
  t734 = (v21839 & 0x1d1779)
  t735 = (v21842 + v21842)
  t736 = -(v21850)
  t737 = (v21859 + extract<31:0>(v21837))
  t738 = (v21868 + 0x3d1779)
  t739 = extract<31:0>((0x3d1779 + v21837))
  t740 = (v21886 & 0x3fffff)
  t741 = (v21877 & 0x3fffff)
  t742 = (extract<31:0>(v21907) & 0x328311)
  t743 = (v21899 - v21891)
  t744 = (v21891 - v20603)
  t745 = ((extract<31:0>(v21959) + 0x394188) + zext<?>(v21953))
  t746 = (v21961 - v21909)
  t747 = (v21972 - extract<31:0>(v21932))
  t748 = (v21981 & 0x3fffff)
  t749 = (v21961 & 0x3fffff)
  t750 = (extract<31:0>(v22024) & 0x58c8d)
  t751 = (v21909 + extract<31:0>(v21932))
  t752 = -(v22034)
  t753 = (v22043 & 0x3fffff)
  t754 = (extract<31:0>(v22066) & extract<31:0>(v21932))
  t755 = (v22008 - v22016)
  t756 = (extract<31:0>(v22091) | v22068)
  t757 = (v22093 + v22026)
  t758 = (v22016 - v21076)
  t759 = (extract<31:0>(v21247) + zext<?>(v22112))
  t760 = (v22118 - v22101)
  t761 = (v22127 + 0x2c646)
  t762 = extract<63:56>(v21695)
  t763 = extract<55:48>(v21695)
  t764 = extract<47:40>(v21695)
  t765 = extract<39:32>(v21695)
  t766 = extract<31:24>(v21695)
  t767 = extract<23:16>(v21695)
  t768 = extract<15:8>(v21695)
  t769 = extract<63:56>(v22291)
  t770 = extract<55:48>(v22291)
  t771 = extract<47:40>(v22291)
  t772 = extract<39:32>(v22291)
  t773 = extract<31:24>(v22291)
  t774 = extract<23:16>(v22291)
  t775 = extract<15:8>(v22291)
  t776 = extract<63:56>(v22589)
  t777 = extract<55:48>(v22589)
  t778 = extract<47:40>(v22589)
  t779 = extract<39:32>(v22589)
  t780 = extract<31:24>(v22589)
  t781 = extract<23:16>(v22589)
  t782 = extract<15:8>(v22589)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140181797: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405bc615: mov rbp, rsp
    rbp = v2783;

    // 0x1405bc626: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1405bc62e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1405bc63d: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x1405bc655: mov rsi, rax
    rsi = v2842;

    // 0x1405bc666: mov r8, rax
    r8 = v2864;

    // 0x1405bc669: mov r11, rax
    r11 = v2864;

    // 0x1405bc683: mov rax, r8
    rax = v2886;

    // 0x1405bc6b0: mov rdi, rsi
    rdi = v2954;

    // 0x1405bc6b3: mov r14, rsi
    r14 = v2954;

    // 0x1405bc6d7: mov rcx, rdi
    rcx = v2974;

    // 0x1405bc6da: sub rcx, rax
    rcx = v3022;

    // 0x1405bc6e1: add rax, rdx
    rax = v3003;

    // 0x1405bc6e4: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1405bc6ef: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1405bc6fb: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1405bc713: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1405bc722: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1405bc731: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1405bc740: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1405bc74f: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1405bc77c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1405bc78b: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x1405bc7a8: mov rdx, rcx
    rdx = v3213;

    // 0x1405bc7ab: mov r9, rcx
    r9 = v3213;

    // 0x1405bc7ae: xor rdx, rax
    rdx = v3215;

    // 0x1405bc7b5: mov rcx, rdx
    rcx = v3228;

    // 0x1405bc7bc: mov rdi, rdx
    rdi = v3228;

    // 0x1405bc7d0: mov r8, r9
    r8 = v3219;

    // 0x1405bc7d3: mov rbx, r9
    rbx = v3219;

    // 0x1405bc7d6: xor r8, rsi
    r8 = v3257;

    // 0x1405bc7dd: mov rcx, r8
    rcx = v3270;

    // 0x1405bc7e4: mov r9, r8
    r9 = v3270;

    // 0x1405bc809: mov r10, r11
    r10 = v2874;

    // 0x1405bc80c: mov r12, r11
    r12 = v2874;

    // 0x1405bc82d: mov r11, r9
    r11 = v3317;

    // 0x1405bc854: mov rax, rbx
    rax = v3261;

    // 0x1405bc85b: mov r8, rbx
    r8 = v3261;

    // 0x1405bc85e: xor r8, rdi
    r8 = v3406;

    // 0x1405bc865: mov rcx, r8
    rcx = v3430;

    // 0x1405bc86c: mov r9, r8
    r9 = v3430;

    // 0x1405bc873: shr r9, cl
    r9 = v3445;

    // 0x1405bc8aa: xor rax, rdi
    rax = v3513;

    // 0x1405bc8b1: mov rcx, rax
    rcx = v3522;

    // 0x1405bc8b8: mov r9, rax
    r9 = v3522;

    // 0x1405bc8f4: mov rcx, r14
    rcx = v2964;

    // 0x1405bc8fd: mov rdi, rcx
    rdi = v3623;

    // 0x1405bc911: mov r15, qword ptr [rbp - 0x20]
    r15 = v2816;

    // 0x1405bc91b: mov r8, rcx
    r8 = v3656;

    // 0x1405bc92d: mov rcx, rax
    rcx = v3679;

    // 0x1405bc930: or rcx, qword ptr [rbp - 0x30]
    rcx = v3697;

    // 0x1405bc934: mov rax, rcx
    rax = v3699;

    // 0x1405bc937: mov rdx, rcx
    rdx = v3699;

    // 0x1405bc93a: imul rax, r10
    rax = v3355;

    // 0x1405bc93e: mov rcx, rdi
    rcx = v3631;

    // 0x1405bc944: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2928;

    // 0x1405bc964: mov rdi, r13
    rdi = v2831;

    // 0x1405bc96e: mov r8, r12
    r8 = v3332;

    // 0x1405bc988: mov r9, r14
    r9 = v2964;

    // 0x1405bc98b: mov r12, r14
    r12 = v2964;

    // 0x1405bc99b: mov rcx, r9
    rcx = v3827;

    // 0x1405bc9b9: mov rax, rdx
    rax = v3708;

    // 0x1405bc9bc: mov r11, rdx
    r11 = v3708;

    // 0x1405bc9c6: imul rax, r8
    rax = v3785;

    // 0x1405bc9d1: mov r14, rsi
    r14 = v3724;

    // 0x1405bc9fe: lea rdx, [rsi + rcx]
    rdx = v3939;

    // 0x1405bca02: mov r8, rsi
    r8 = v3918;

    // 0x1405bca24: mov rdi, r8
    rdi = v3943;

    // 0x1405bca27: mov r9, r8
    r9 = v3943;

    // 0x1405bca2a: xor rdi, rdx
    rdi = v3971;

    // 0x1405bca31: mov rcx, rdi
    rcx = v3984;

    // 0x1405bca38: mov rsi, rdi
    rsi = v3984;

    // 0x1405bca53: xor r8, rdi
    r8 = v4024;

    // 0x1405bca5a: mov rcx, r8
    rcx = v4033;

    // 0x1405bca61: mov rdx, r8
    rdx = v4033;

    // 0x1405bca82: mov r10, rcx
    r10 = v4082;

    // 0x1405bca96: mov r8, r9
    r8 = v3975;

    // 0x1405bcaa0: xor r8, rdi
    r8 = v4102;

    // 0x1405bcaa7: mov rcx, r8
    rcx = v4124;

    // 0x1405bcaae: mov rsi, r8
    rsi = v4124;

    // 0x1405bcacc: mov r8, r9
    r8 = v3975;

    // 0x1405bcacf: xor r8, rdi
    r8 = v4171;

    // 0x1405bcad6: mov rcx, r8
    rcx = v4182;

    // 0x1405bcadd: mov r9, r8
    r9 = v4182;

    // 0x1405bcb3c: mov rdx, rcx
    rdx = v4313;

    // 0x1405bcb3f: or rdx, r11
    rdx = v3879;

    // 0x1405bcb49: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2874;

    // 0x1405bcb50: imul rcx, rdx
    rcx = v4348;

    // 0x1405bcb64: add r13, rax
    r13 = v4384;

    // 0x1405bcb8d: mov rcx, rax
    rcx = v4417;

    // 0x1405bcb95: mov r11, rcx
    r11 = v4441;

    // 0x1405bcb9b: mov rbx, rdx
    rbx = v4443;

    // 0x1405bcbbb: mov r13, r11
    r13 = v4458;

    // 0x1405bcbcc: mov r11, r9
    r11 = v4432;

    // 0x1405bcca5: add rsi, rdx
    rsi = v4881;

    // 0x1405bce92: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5171;

    // 0x1405bcef5: mov rax, qword ptr [rbp - 0x58]
    rax = v5104;

    // 0x1405bcf1e: mov rax, qword ptr [rbp - 0x68]
    rax = v5450;

    // 0x1405bcf2a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5477;

    // 0x1405bcfbf: mov r15, rax
    r15 = v6042;

    // 0x1405bd034: mov rdx, r15
    rdx = v6049;

    // 0x1405bd10a: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3975;

    // 0x1405bd111: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3261;

    // 0x1405bd126: mov rax, rsi
    rax = v6618;

    // 0x1405bd137: or rax, rcx
    rax = v6624;

    // 0x1405bd141: sub r11, rax
    r11 = v6670;

    // 0x1405bd144: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4328;

    // 0x1405bd14b: imul r11, r12
    r11 = v6672;

    // 0x1405bd156: sub rsi, rax
    rsi = v6686;

    // 0x1405bd15c: mov r15, qword ptr [rbp - 0x18]
    r15 = v2928;

    // 0x1405bd164: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3738;

    // 0x1405bd1a2: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4396;

    // 0x1405bd1ba: mov r10, r9
    r10 = v6790;

    // 0x1405bd1ed: add rax, r11
    rax = v6682;

    // 0x1405bd200: mov r10, rbx
    r10 = v6781;

    // 0x1405bd203: mov r9, r13
    r9 = v6779;

    // 0x1405bd272: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3785;

    // 0x1405bd279: mov r10, r12
    r10 = v6680;

    // 0x1405bd27c: imul rdi, r12
    rdi = v7143;

    // 0x1405bd280: mov r8, qword ptr [rbp - 0x60]
    r8 = v3827;

    // 0x1405bd28e: mov r12, r15
    r12 = v6704;

    // 0x1405bd2d6: mov rax, qword ptr [rbp - 0xd8]
    rax = v3355;

    // 0x1405bd2dd: imul rax, r10
    rax = v7305;

    // 0x1405bd2e1: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3623;

    // 0x1405bd2fb: mov rdx, r10
    rdx = v7145;

    // 0x1405bd2fe: imul rdx, qword ptr [rbp - 0x90]
    rdx = v2886;

    // 0x1405bd306: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2974;

    // 0x1405bd32a: mov r11, qword ptr [rbp - 0x80]
    r11 = v2831;

    // 0x1405bd331: mov r13, qword ptr [rbp - 0x20]
    r13 = v2816;

    // 0x1405bd335: mov rcx, r13
    rcx = v7398;

    // 0x1405bd35e: mov r10, qword ptr [rbp - 0x30]
    r10 = v2842;

    // 0x1405bd374: mov rax, rdx
    rax = v7402;

    // 0x1405bd381: add rax, rcx
    rax = v7463;

    // 0x1405bd384: sub rdx, rcx
    rdx = v7467;

    // 0x1405bd399: mov rsi, rcx
    rsi = v7495;

    // 0x1405bd39c: mov r8, rcx
    r8 = v7495;

    // 0x1405bd3a6: mov rcx, rsi
    rcx = v7510;

    // 0x1405bd3ad: mov rdx, rsi
    rdx = v7510;

    // 0x1405bd3c8: mov rdi, r8
    rdi = v7501;

    // 0x1405bd3d2: mov rcx, rdi
    rcx = v7561;

    // 0x1405bd3d9: mov r9, rdi
    r9 = v7561;

    // 0x1405bd3f7: mov rdi, r8
    rdi = v7501;

    // 0x1405bd3fa: mov r14, r8
    r14 = v7501;

    // 0x1405bd40b: mov rcx, rdi
    rcx = v7632;

    // 0x1405bd412: mov r8, rdi
    r8 = v7632;

    // 0x1405bd45e: mov r15, qword ptr [rbp - 0x28]
    r15 = v2874;

    // 0x1405bd47e: mov r8, r14
    r8 = v7612;

    // 0x1405bd488: mov rcx, r8
    rcx = v7773;

    // 0x1405bd48f: mov r10, r8
    r10 = v7773;

    // 0x1405bd4c8: or rcx, rsi
    rcx = v7852;

    // 0x1405bd4cb: imul rcx, r15
    rcx = v7729;

    // 0x1405bd4e3: add rax, rdx
    rax = v7900;

    // 0x1405bd51f: mov rax, qword ptr [rbp - 0x10]
    rax = v7374;

    // 0x1405bd523: mov rdi, rax
    rdi = v7971;

    // 0x1405bd52d: mov rcx, rdi
    rcx = v7982;

    // 0x1405bd534: mov rdx, rdi
    rdx = v7982;

    // 0x1405bd548: mov r10, rax
    r10 = v7971;

    // 0x1405bd552: mov rcx, r10
    rcx = v8022;

    // 0x1405bd559: mov rbx, r10
    rbx = v8022;

    // 0x1405bd593: mov rdi, rax
    rdi = v7971;

    // 0x1405bd59d: mov rcx, rdi
    rcx = v8107;

    // 0x1405bd5a4: mov r8, rdi
    r8 = v8107;

    // 0x1405bd5d7: mov rdi, rax
    rdi = v7971;

    // 0x1405bd5e1: mov rcx, rdi
    rcx = v8181;

    // 0x1405bd5e8: mov r8, rdi
    r8 = v8181;

    // 0x1405bd61b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7333;

    // 0x1405bd61f: mov r8, rdx
    r8 = v8246;

    // 0x1405bd629: mov rcx, r8
    rcx = v8257;

    // 0x1405bd630: mov rsi, r8
    rsi = v8257;

    // 0x1405bd644: mov rbx, rdx
    rbx = v8246;

    // 0x1405bd647: mov r9, rdx
    r9 = v8246;

    // 0x1405bd651: mov rcx, rbx
    rcx = v8299;

    // 0x1405bd658: mov rdx, rbx
    rdx = v8299;

    // 0x1405bd693: mov rdi, r9
    rdi = v8290;

    // 0x1405bd69d: mov rcx, rdi
    rcx = v8384;

    // 0x1405bd6a4: mov r8, rdi
    r8 = v8384;

    // 0x1405bd6d8: mov rdi, r9
    rdi = v8290;

    // 0x1405bd6e2: mov rcx, rdi
    rcx = v8458;

    // 0x1405bd6e9: mov r8, rdi
    r8 = v8458;

    // 0x1405bd74e: mov rdi, rax
    rdi = v8630;

    // 0x1405bd758: mov rcx, rdi
    rcx = v8643;

    // 0x1405bd75f: mov rdx, rdi
    rdx = v8643;

    // 0x1405bd77a: mov rdi, rax
    rdi = v8630;

    // 0x1405bd784: mov rcx, rdi
    rcx = v8694;

    // 0x1405bd78b: mov r11, rdi
    r11 = v8694;

    // 0x1405bd79f: mov r10, rax
    r10 = v8630;

    // 0x1405bd7a9: mov rcx, r10
    rcx = v8734;

    // 0x1405bd7b0: mov rbx, r10
    rbx = v8734;

    // 0x1405bd7b7: shr rbx, cl
    rbx = v8749;

    // 0x1405bd7ba: mov rcx, r11
    rcx = v8716;

    // 0x1405bd7d9: mov rsi, rcx
    rsi = v8787;

    // 0x1405bd822: mov r10, rax
    r10 = v8630;

    // 0x1405bd82c: mov rcx, r10
    rcx = v8914;

    // 0x1405bd833: mov r14, r10
    r14 = v8914;

    // 0x1405bd844: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4313;

    // 0x1405bd872: mov r10, rax
    r10 = v8630;

    // 0x1405bd87c: mov rcx, r10
    rcx = v9005;

    // 0x1405bd883: mov r14, r10
    r14 = v9005;

    // 0x1405bd8b9: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3738;

    // 0x1405bd8c0: mov r15, rdx
    r15 = v9076;

    // 0x1405bd8c3: xor r15, r14
    r15 = v9074;

    // 0x1405bd8ca: mov rcx, r15
    rcx = v9087;

    // 0x1405bd8d1: mov r10, r15
    r10 = v9087;

    // 0x1405bd8d8: shr r10, cl
    r10 = v9102;

    // 0x1405bd8e5: mov r13, rdx
    r13 = v9076;

    // 0x1405bd8e8: mov r9, rdx
    r9 = v9076;

    // 0x1405bd8eb: xor r13, r12
    r13 = v9116;

    // 0x1405bd8f2: mov rcx, r13
    rcx = v9129;

    // 0x1405bd8f9: mov rdx, r13
    rdx = v9129;

    // 0x1405bd946: mov r8, r9
    r8 = v9120;

    // 0x1405bd949: xor r8, rdi
    r8 = v9234;

    // 0x1405bd950: mov rcx, r8
    rcx = v9245;

    // 0x1405bd957: mov r10, r8
    r10 = v9245;

    // 0x1405bd95e: shr r10, cl
    r10 = v9260;

    // 0x1405bd988: mov r8, r9
    r8 = v9120;

    // 0x1405bd98b: xor r8, rdi
    r8 = v9308;

    // 0x1405bd992: mov rcx, r8
    rcx = v9319;

    // 0x1405bd999: mov r10, r8
    r10 = v9319;

    // 0x1405bd9cc: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3261;

    // 0x1405bd9d0: xor rdi, rdx
    rdi = v9382;

    // 0x1405bd9d7: mov rcx, rdi
    rcx = v9393;

    // 0x1405bd9de: mov r8, rdi
    r8 = v9393;

    // 0x1405bda0a: mov rbx, qword ptr [rbp - 0x88]
    rbx = v8824;

    // 0x1405bda11: sub rbx, r11
    rbx = v9487;

    // 0x1405bda26: mov r10, qword ptr [rbp - 0x58]
    r10 = v8787;

    // 0x1405bda38: mov rcx, r8
    rcx = v9507;

    // 0x1405bda3b: sub rcx, rax
    rcx = v9528;

    // 0x1405bda3e: mov r8, rax
    r8 = v9526;

    // 0x1405bda5c: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7501;

    // 0x1405bda6a: mov rcx, rdi
    rcx = v9572;

    // 0x1405bda71: mov rax, rdi
    rax = v9572;

    // 0x1405bda78: shr rax, cl
    rax = v9587;

    // 0x1405bda86: imul rsi, qword ptr [rbp - 0x98]
    rsi = v9553;

    // 0x1405bda8e: add r9, rsi
    r9 = v9619;

    // 0x1405bda98: mov rcx, rsi
    rcx = v9619;

    // 0x1405bdaaf: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2842;

    // 0x1405bdac1: mov rdi, r10
    rdi = v9505;

    // 0x1405bdac4: sub rax, r8
    rax = v9679;

    // 0x1405bdaca: sub rax, r15
    rax = v9708;

    // 0x1405bdae4: mov r8, qword ptr [rbp - 0x10]
    r8 = v7374;

    // 0x1405bdae8: mov rax, r8
    rax = v9736;

    // 0x1405bdaf2: mov rcx, rax
    rcx = v9747;

    // 0x1405bdaf9: mov rdx, rax
    rdx = v9747;

    // 0x1405bdb10: mov r13, r8
    r13 = v9736;

    // 0x1405bdb1a: mov rcx, r13
    rcx = v9794;

    // 0x1405bdb21: mov rax, r13
    rax = v9794;

    // 0x1405bdb43: mov r12, r8
    r12 = v9736;

    // 0x1405bdb4d: mov rcx, r12
    rcx = v9856;

    // 0x1405bdb54: mov r13, r12
    r13 = v9856;

    // 0x1405bdb82: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7834;

    // 0x1405bdba9: mov r12, r8
    r12 = v9736;

    // 0x1405bdbb3: mov rcx, r12
    rcx = v9983;

    // 0x1405bdbba: mov r13, r12
    r13 = v9983;

    // 0x1405bdbe7: mov rsi, rcx
    rsi = v10057;

    // 0x1405bdbfb: mov rcx, r8
    rcx = v10070;

    // 0x1405bdc02: mov r9, r8
    r9 = v10070;

    // 0x1405bdc23: mov rax, r9
    rax = v10135;

    // 0x1405bdc26: sub rax, qword ptr [rbp - 0x48]
    rax = v10154;

    // 0x1405bdc2e: sub rax, r15
    rax = v10164;

    // 0x1405bdc31: sub rax, r10
    rax = v10172;

    // 0x1405bdc50: sub rbx, rax
    rbx = v9655;

    // 0x1405bdc53: sub rbx, r9
    rbx = v10215;

    // 0x1405bdc60: mov r13, qword ptr [rbp - 0x180]
    r13 = v3135;

    // 0x1405bdc67: mov rax, r13
    rax = v10233;

    // 0x1405bdc6a: xor rax, r14
    rax = t1;

    // 0x1405bdc6d: imul rax, r14
    rax = t2;

    // 0x1405bdc71: mov rcx, rax
    rcx = v10244;

    // 0x1405bdc74: shr rcx, 0x3c
    rcx = t3;

    // 0x1405bdc78: mov rdx, rax
    rdx = v10244;

    // 0x1405bdc7b: shr rdx, 0x20
    rdx = t4;

    // 0x1405bdc7f: shr rdx, cl
    rdx = t5;

    // 0x1405bdc8f: xor rdx, rax
    rdx = t6;

    // 0x1405bdc92: imul rdx, r14
    rdx = t7;

    // 0x1405bdca0: mov r14, r13
    r14 = v10233;

    // 0x1405bdca3: xor r14, rax
    r14 = t8;

    // 0x1405bdca6: imul r14, rax
    r14 = t9;

    // 0x1405bdcaa: mov rcx, r14
    rcx = v10305;

    // 0x1405bdcad: shr rcx, 0x3c
    rcx = t10;

    // 0x1405bdcb1: mov rbx, r14
    rbx = v10305;

    // 0x1405bdcb4: shr rbx, 0x20
    rbx = t11;

    // 0x1405bdcb8: shr rbx, cl
    rbx = t12;

    // 0x1405bdcbb: xor rbx, r14
    rbx = t13;

    // 0x1405bdcbe: imul rbx, rax
    rbx = t14;

    // 0x1405bdcc2: xor rbx, rdx
    rbx = t15;

    // 0x1405bdccf: mov rax, r13
    rax = v10233;

    // 0x1405bdcd2: xor rax, rsi
    rax = t16;

    // 0x1405bdcd5: imul rax, rsi
    rax = t17;

    // 0x1405bdcd9: mov rcx, rax
    rcx = v10363;

    // 0x1405bdcdc: shr rcx, 0x3c
    rcx = t18;

    // 0x1405bdce0: mov r14, rax
    r14 = v10363;

    // 0x1405bdce3: shr r14, 0x20
    r14 = t19;

    // 0x1405bdce7: shr r14, cl
    r14 = t20;

    // 0x1405bdcf4: xor rcx, rbx
    rcx = t21;

    // 0x1405bdcf7: xor r14, rax
    r14 = t22;

    // 0x1405bdcfa: imul r14, rsi
    r14 = t23;

    // 0x1405bdcfe: xor r14, rdx
    r14 = t24;

    // 0x1405bdd0b: xor rax, r14
    rax = t25;

    // 0x1405bdd0e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2928;

    // 0x1405bdd14: mov r12, qword ptr [rbp - 0x80]
    r12 = v2831;

    // 0x1405bdd29: or rax, rcx
    rax = t26;

    // 0x1405bdd2c: sete bl
    rbx = t27;

    // 0x1405bdd39: mov rsi, r13
    rsi = v10233;

    // 0x1405bdd3c: xor rsi, rax
    rsi = t28;

    // 0x1405bdd3f: imul rsi, rax
    rsi = t29;

    // 0x1405bdd43: mov rcx, rsi
    rcx = v10478;

    // 0x1405bdd46: shr rcx, 0x3c
    rcx = t30;

    // 0x1405bdd4a: mov r14, rsi
    r14 = v10478;

    // 0x1405bdd4d: shr r14, 0x20
    r14 = t31;

    // 0x1405bdd51: shr r14, cl
    r14 = t32;

    // 0x1405bdd57: xor r14, rsi
    r14 = t33;

    // 0x1405bdd5a: imul r14, rax
    r14 = t34;

    // 0x1405bdd5e: xor r14, rdx
    r14 = t35;

    // 0x1405bdd70: sete cl
    rcx = t36;

    // 0x1405bdd73: mov rdi, rcx
    rdi = v10549;

    // 0x1405bdd80: mov rsi, r13
    rsi = v10233;

    // 0x1405bdd83: xor rsi, rax
    rsi = t37;

    // 0x1405bdd86: imul rsi, rax
    rsi = t38;

    // 0x1405bdd8a: mov rcx, rsi
    rcx = v10564;

    // 0x1405bdd8d: shr rcx, 0x3c
    rcx = t39;

    // 0x1405bdd91: mov r14, rsi
    r14 = v10564;

    // 0x1405bdd94: shr r14, 0x20
    r14 = t40;

    // 0x1405bdd98: shr r14, cl
    r14 = t41;

    // 0x1405bdda4: xor r14, rsi
    r14 = t42;

    // 0x1405bdda7: imul r14, rax
    r14 = t43;

    // 0x1405bddab: xor r14, rdx
    r14 = t44;

    // 0x1405bddae: sub r14, qword ptr [rbp - 0x48]
    r14 = v10624;

    // 0x1405bddb2: sub r14, qword ptr [rbp - 0x58]
    r14 = t45;

    // 0x1405bddb6: sub r14, qword ptr [rbp - 0x50]
    r14 = t46;

    // 0x1405bddba: sub r14, r15
    r14 = v10647;

    // 0x1405bddbd: sub r14, r10
    r14 = v10655;

    // 0x1405bddc0: sub r14, r9
    r14 = v10663;

    // 0x1405bddc3: sub r14, r8
    r14 = v10671;

    // 0x1405bddd0: add rax, r14
    rax = t47;

    // 0x1405bdde1: add r11, qword ptr [rbp - 0x158]
    r11 = v10705;

    // 0x1405bdde8: add r11, r9
    r11 = v10713;

    // 0x1405bddeb: add r11, r8
    r11 = v10721;

    // 0x1405bddff: add rcx, rax
    rcx = v10739;

    // 0x1405bde16: mov r14, qword ptr [rbp - 0x190]
    r14 = v3057;

    // 0x1405bde1d: mov rsi, r14
    rsi = v10788;

    // 0x1405bde20: and rsi, rcx
    rsi = t48;

    // 0x1405bde26: or rdx, rsi
    rdx = t49;

    // 0x1405bde33: mov rax, rdx
    rax = v10801;

    // 0x1405bde36: imul rax, rdi
    rax = t50;

    // 0x1405bde40: mov rax, qword ptr [rbp - 0x170]
    rax = v9054;

    // 0x1405bde47: or rax, qword ptr [rbp - 0x178]
    rax = v8974;

    // 0x1405bde51: mov r8, qword ptr [rbp - 0x20]
    r8 = v8877;

    // 0x1405bde68: or rcx, rsi
    rcx = t51;

    // 0x1405bde6b: mov rsi, r8
    rsi = v10847;

    // 0x1405bde6e: imul rsi, rdx
    rsi = v10801;

    // 0x1405bde7c: imul r8, rdx
    r8 = t52;

    // 0x1405bde8a: imul r13, rsi
    r13 = t53;

    // 0x1405bde98: imul r10, rsi
    r10 = t54;

    // 0x1405bde9c: add r10, r8
    r10 = t55;

    // 0x1405bde9f: imul rdi, rcx
    rdi = t56;

    // 0x1405bdead: imul rdx, rcx
    rdx = t57;

    // 0x1405bdeb1: mov rax, qword ptr [rbp - 0x198]
    rax = v3096;

    // 0x1405bdeb8: mov rcx, rax
    rcx = v10931;

    // 0x1405bdebb: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v3083;

    // 0x1405bdec2: and rcx, r8
    rcx = t58;

    // 0x1405bdec5: add rcx, rcx
    rcx = t59;

    // 0x1405bdec8: lea r9, [rax + r8]
    r9 = t60;

    // 0x1405bdecc: mov rbx, r9
    rbx = v10952;

    // 0x1405bdecf: sub r9, rcx
    r9 = t61;

    // 0x1405bded2: mov rcx, rax
    rcx = v10931;

    // 0x1405bded5: mov r12, rax
    r12 = v10931;

    // 0x1405bded8: shr rax, 0x21
    rax = t62;

    // 0x1405bdedc: mov rsi, r8
    rsi = v10935;

    // 0x1405bdee3: and eax, r8d
    rax = t63;

    // 0x1405bdee6: add rdi, r10
    rdi = t64;

    // 0x1405bdee9: mov r8, rdi
    r8 = v10992;

    // 0x1405bdef1: add rdx, r10
    rdx = t65;

    // 0x1405bdef4: sub rdx, r8
    rdx = v11006;

    // 0x1405bdefc: add r14, r10
    r14 = t66;

    // 0x1405bdeff: sub r14, r8
    r14 = v11026;

    // 0x1405bdf02: sub r14, rdx
    r14 = v11034;

    // 0x1405bdf05: mov r15, r14
    r15 = v11042;

    // 0x1405bdf08: imul r15, qword ptr [rbp - 0x98]
    r15 = v11050;

    // 0x1405bdf1a: and rcx, r11
    rcx = t67;

    // 0x1405bdf1d: and rbx, r11
    rbx = t68;

    // 0x1405bdf20: shr r12, 0x22
    r12 = t69;

    // 0x1405bdf2b: adc esi, r12d
    rsi = t70;

    // 0x1405bdf2e: and r9, r11
    r9 = t71;

    // 0x1405bdf34: sbb esi, eax
    rsi = t72;

    // 0x1405bdf36: shl rsi, 0x22
    rsi = t73;

    // 0x1405bdf3a: add rsi, r9
    rsi = t74;

    // 0x1405bdf3d: add rsi, r10
    rsi = t75;

    // 0x1405bdf40: sub rdi, r8
    rdi = v10992;

    // 0x1405bdf43: sub rdi, rdx
    rdi = v11150;

    // 0x1405bdf46: sub rsi, r8
    rsi = v11142;

    // 0x1405bdf49: sub rsi, rdx
    rsi = v11166;

    // 0x1405bdf4c: sub rsi, r15
    rsi = t76;

    // 0x1405bdf54: sub rdi, r15
    rdi = t77;

    // 0x1405bdf57: lea rcx, [r15 + rsi]
    rcx = v11052;

    // 0x1405bdf5b: sub rdi, rsi
    rdi = v11194;

    // 0x1405bdf5e: mov rax, qword ptr [rbp - 0x18]
    rax = v10595;

    // 0x1405bdf62: or rax, qword ptr [rbp - 0x160]
    rax = v10441;

    // 0x1405bdf69: add r13, qword ptr [rbp - 0x48]
    r13 = t78;

    // 0x1405bdf6d: add r13, r8
    r13 = v11221;

    // 0x1405bdf70: add r13, rdx
    r13 = v11229;

    // 0x1405bdf73: mov rdx, r14
    rdx = v11042;

    // 0x1405bdf76: sub rdx, rcx
    rdx = t79;

    // 0x1405bdf79: add r13, rcx
    r13 = t80;

    // 0x1405bdf7c: mov rcx, rdx
    rcx = v11247;

    // 0x1405bdf7f: mov r8, qword ptr [rbp - 0x28]
    r8 = v9923;

    // 0x1405bdf87: sub rdi, rcx
    rdi = v11204;

    // 0x1405bdf8a: sub rdx, rcx
    rdx = v11247;

    // 0x1405bdf8d: add r13, rcx
    r13 = v11255;

    // 0x1405bdf90: mov r9, qword ptr [rbp - 0x10]
    r9 = v10099;

    // 0x1405bdf98: sub rdx, rdi
    rdx = v11279;

    // 0x1405bdf9b: add r13, rdi
    r13 = v11287;

    // 0x1405bdfa2: mov r10, rax
    r10 = v11214;

    // 0x1405bdfa9: add r13, rdx
    r13 = v11309;

    // 0x1405bdfb0: mov rbx, qword ptr [rbp - 0x20]
    rbx = v10847;

    // 0x1405bdfb4: mov rsi, rbx
    rsi = v11353;

    // 0x1405bdfb7: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7333;

    // 0x1405bdfbb: imul rsi, rcx
    rsi = v11357;

    // 0x1405bdffd: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3738;

    // 0x1405be016: add rax, rcx
    rax = v11395;

    // 0x1405be019: add rsi, rcx
    rsi = v11395;

    // 0x1405be01c: add rcx, qword ptr [rbp - 0x1a8]
    rcx = t81;

    // 0x1405be023: mov r15, qword ptr [rbp - 0x70]
    r15 = v4313;

    // 0x1405be027: mov r13, r15
    r13 = v11439;

    // 0x1405be02e: sub rsi, r13
    rsi = v11423;

    // 0x1405be036: sub rax, r13
    rax = v11415;

    // 0x1405be039: sub rax, rsi
    rax = v11459;

    // 0x1405be03c: sub rcx, r13
    rcx = v11431;

    // 0x1405be03f: add r13, rdx
    r13 = v11381;

    // 0x1405be042: sub rcx, rsi
    rcx = v11475;

    // 0x1405be045: add r13, rsi
    r13 = v11483;

    // 0x1405be048: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3708;

    // 0x1405be04f: or rdx, r8
    rdx = v11507;

    // 0x1405be052: imul rdx, rcx
    rdx = v11491;

    // 0x1405be056: sub rax, rdx
    rax = t82;

    // 0x1405be059: sub rcx, rdx
    rcx = t83;

    // 0x1405be05c: add r13, rdx
    r13 = t84;

    // 0x1405be063: sub rcx, rax
    rcx = v11528;

    // 0x1405be066: add r13, rax
    r13 = v11536;

    // 0x1405be06d: add r13, rcx
    r13 = v11556;

    // 0x1405be070: mov r8, qword ptr [rbp - 0x68]
    r8 = v6790;

    // 0x1405be0a1: or rcx, rax
    rcx = v11613;

    // 0x1405be0a4: mov rdx, rsi
    rdx = v11615;

    // 0x1405be0b4: mov rdi, r8
    rdi = v11585;

    // 0x1405be0cd: mov r9, qword ptr [rbp - 0xe0]
    r9 = v7912;

    // 0x1405be0d4: mov r10, qword ptr [rbp - 0xd8]
    r10 = v7950;

    // 0x1405be0ec: or rdx, rcx
    rdx = v11699;

    // 0x1405be0f9: mov rax, rdx
    rax = v11706;

    // 0x1405be103: mov rcx, rax
    rcx = v11724;

    // 0x1405be10a: mov rsi, rax
    rsi = v11724;

    // 0x1405be128: mov rcx, rdx
    rcx = v11769;

    // 0x1405be12f: mov rax, rdx
    rax = v11769;

    // 0x1405be189: add rax, r14
    rax = v11822;

    // 0x1405be18c: imul rax, rbx
    rax = v11867;

    // 0x1405be1a6: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v3122;

    // 0x1405be1b4: and rcx, r8
    rcx = t85;

    // 0x1405be1bb: or r9, rcx
    r9 = v11932;

    // 0x1405be1c8: imul r9, rcx
    r9 = t86;

    // 0x1405be1cf: add r9, r14
    r9 = v11950;

    // 0x1405be1d2: mov r10, r9
    r10 = v11962;

    // 0x1405be1db: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9456;

    // 0x1405be1e2: mov rax, rcx
    rax = v11983;

    // 0x1405be1f5: or rdx, rcx
    rdx = v11983;

    // 0x1405be1f8: mov rax, rdx
    rax = v12019;

    // 0x1405be1fb: xor rax, r12
    rax = v11760;

    // 0x1405be202: mov rcx, rax
    rcx = v12035;

    // 0x1405be209: mov rsi, rax
    rsi = v12035;

    // 0x1405be21a: xor rdx, r11
    rdx = v11713;

    // 0x1405be221: mov rcx, rdx
    rcx = v12082;

    // 0x1405be228: mov rax, rdx
    rax = v12082;

    // 0x1405be22f: shr rax, cl
    rax = v12097;

    // 0x1405be257: add rax, r14
    rax = v12140;

    // 0x1405be25a: sub rax, r10
    rax = v12144;

    // 0x1405be274: imul rcx, r8
    rcx = t87;

    // 0x1405be278: add rcx, r14
    rcx = v12172;

    // 0x1405be27b: add r14, r8
    r14 = v11928;

    // 0x1405be27e: mov r12, qword ptr [rbp - 0x38]
    r12 = v9469;

    // 0x1405be286: sub rcx, r10
    rcx = v12176;

    // 0x1405be289: sub r14, r10
    r14 = v12184;

    // 0x1405be290: sub rcx, rax
    rcx = v12198;

    // 0x1405be293: sub r14, rax
    r14 = v12206;

    // 0x1405be296: add rdi, rdx
    rdi = v12214;

    // 0x1405be299: sub r9, rdx
    r9 = v11962;

    // 0x1405be29c: mov r11, qword ptr [rbp - 0x98]
    r11 = v3679;

    // 0x1405be2a3: imul rcx, r11
    rcx = v12216;

    // 0x1405be2a7: add rdi, rcx
    rdi = v12250;

    // 0x1405be2aa: sub r14, rcx
    r14 = t88;

    // 0x1405be2ad: sub r9, rcx
    r9 = t89;

    // 0x1405be2b0: mov rax, r14
    rax = v12262;

    // 0x1405be2b8: add rdi, rax
    rdi = v12254;

    // 0x1405be2bb: sub r9, rax
    r9 = v12270;

    // 0x1405be2be: sub r14, rax
    r14 = v12262;

    // 0x1405be2c1: mov rbx, qword ptr [rbp - 0x10]
    rbx = v10099;

    // 0x1405be2c9: add rdi, r9
    rdi = v12284;

    // 0x1405be2cc: sub r14, r9
    r14 = v12300;

    // 0x1405be2cf: mov r15, qword ptr [rbp - 0x18]
    r15 = v11214;

    // 0x1405be2d7: add r14, rdi
    r14 = v12314;

    // 0x1405be2da: mov rax, qword ptr [rbp - 0x20]
    rax = v10847;

    // 0x1405be2de: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7280;

    // 0x1405be2e5: imul rax, rsi
    rax = v12346;

    // 0x1405be327: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3975;

    // 0x1405be340: add rcx, r8
    rcx = v12384;

    // 0x1405be343: add rax, r8
    rax = v12384;

    // 0x1405be350: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v2818;

    // 0x1405be35b: add r10, r8
    r10 = v12384;

    // 0x1405be35e: add r8, rdx
    r8 = v12384;

    // 0x1405be361: mov rdi, rcx
    rdi = v12404;

    // 0x1405be369: sub rax, rdi
    rax = v12412;

    // 0x1405be36c: mov rsi, r12
    rsi = v12192;

    // 0x1405be373: sub rcx, rdi
    rcx = v12404;

    // 0x1405be376: sub rcx, rax
    rcx = v12464;

    // 0x1405be379: sub r10, rdi
    r10 = v12428;

    // 0x1405be37c: sub r8, rdi
    r8 = v12436;

    // 0x1405be37f: add rdi, r9
    rdi = v12370;

    // 0x1405be382: sub r10, rax
    r10 = v12480;

    // 0x1405be385: sub r8, rax
    r8 = v12488;

    // 0x1405be388: add rdi, rax
    rdi = v12496;

    // 0x1405be38b: imul r10, r11
    r10 = v12504;

    // 0x1405be38f: mov r12, r11
    r12 = v12248;

    // 0x1405be39b: mov rax, r8
    rax = v12534;

    // 0x1405be39e: mov r9, qword ptr [rbp - 0x30]
    r9 = v2842;

    // 0x1405be3a6: sub rcx, rax
    rcx = v12542;

    // 0x1405be3a9: sub r8, rax
    r8 = v12534;

    // 0x1405be3ac: add rdi, rax
    rdi = v12562;

    // 0x1405be3af: mov r10, rbx
    r10 = v12308;

    // 0x1405be3b6: sub r8, rcx
    r8 = v12574;

    // 0x1405be3b9: add rdi, rcx
    rdi = v12592;

    // 0x1405be3c0: add rdi, r8
    rdi = v12612;

    // 0x1405be3c3: mov rax, qword ptr [rbp - 0x118]
    rax = v3200;

    // 0x1405be3ca: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v3148;

    // 0x1405be3d1: sub rax, rcx
    rax = t90;

    // 0x1405be3d8: add rax, rcx
    rax = v12626;

    // 0x1405be3e2: mov rax, qword ptr [rbp - 0x1d0]
    rax = v4251;

    // 0x1405be402: mov r11, qword ptr [rbp - 0x20]
    r11 = v10847;

    // 0x1405be40b: mov rbx, rsi
    rbx = v12458;

    // 0x1405be40e: mov rdx, rcx
    rdx = v12700;

    // 0x1405be411: mov r8, qword ptr [rbp - 0x200]
    r8 = v3161;

    // 0x1405be42a: add rax, r8
    rax = v12711;

    // 0x1405be449: add rsi, r8
    rsi = v12739;

    // 0x1405be450: add rax, rsi
    rax = v12751;

    // 0x1405be453: sub r8, rsi
    r8 = v12739;

    // 0x1405be456: or r15, r9
    r15 = v12560;

    // 0x1405be459: or r15, qword ptr [rbp - 0x28]
    r15 = v9923;

    // 0x1405be45d: or r15, r10
    r15 = v12590;

    // 0x1405be464: add r8, rax
    r8 = v12755;

    // 0x1405be467: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v4458;

    // 0x1405be46e: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v4540;

    // 0x1405be475: add rsi, r9
    rsi = v12806;

    // 0x1405be478: mov rax, qword ptr [rbp - 0x1c8]
    rax = v4443;

    // 0x1405be47f: add rax, rax
    rax = v12816;

    // 0x1405be482: mov rdx, rsi
    rdx = v12808;

    // 0x1405be485: sub rdx, rax
    rdx = v12826;

    // 0x1405be4a7: or rax, rdx
    rax = v12855;

    // 0x1405be4aa: mov r9, r11
    r9 = v12691;

    // 0x1405be4bf: mov rsi, rax
    rsi = v12885;

    // 0x1405be4de: add rax, rsi
    rax = v12908;

    // 0x1405be4ef: add r11, rdx
    r11 = v12900;

    // 0x1405be4f2: mov rdx, qword ptr [rbp - 0x208]
    rdx = v3174;

    // 0x1405be4fd: add r10, r11
    r10 = v12932;

    // 0x1405be500: mov r9, r10
    r9 = v12946;

    // 0x1405be516: add r15, r11
    r15 = v12932;

    // 0x1405be527: add r12, r11
    r12 = v12932;

    // 0x1405be52a: add r11, rdx
    r11 = v12940;

    // 0x1405be52d: sub r15, r9
    r15 = v12966;

    // 0x1405be534: sub r10, r9
    r10 = v12946;

    // 0x1405be537: sub r10, r15
    r10 = v13008;

    // 0x1405be53a: sub r12, r9
    r12 = v12980;

    // 0x1405be53d: sub r11, r9
    r11 = v12988;

    // 0x1405be540: add r9, rax
    r9 = v12918;

    // 0x1405be543: sub r12, r15
    r12 = v13024;

    // 0x1405be546: sub r11, r15
    r11 = v13032;

    // 0x1405be549: add r9, r15
    r9 = v13004;

    // 0x1405be54c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3679;

    // 0x1405be557: sub r11, r12
    r11 = v13056;

    // 0x1405be55a: sub r10, r12
    r10 = v13016;

    // 0x1405be55d: add r9, r12
    r9 = v13074;

    // 0x1405be560: mov rax, r11
    rax = v13078;

    // 0x1405be568: sub r10, rax
    r10 = v13086;

    // 0x1405be56b: sub r11, rax
    r11 = v13078;

    // 0x1405be56e: add r9, rax
    r9 = v13104;

    // 0x1405be576: sub r11, r10
    r11 = v13116;

    // 0x1405be579: add r9, r10
    r9 = v13132;

    // 0x1405be57c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v11214;

    // 0x1405be584: add r9, r11
    r9 = v13154;

    // 0x1405be587: mov rdx, qword ptr [rbp - 0x210]
    rdx = v3187;

    // 0x1405be58e: mov r10, qword ptr [rbp - 0x90]
    r10 = v7501;

    // 0x1405be595: sub rdx, r10
    rdx = t91;

    // 0x1405be59a: mov r11, qword ptr [rbp - 0xc8]
    r11 = v10039;

    // 0x1405be5a8: mov r12, qword ptr [rbp - 0x1c0]
    r12 = v2673;

    // 0x1405be5af: mov r11, qword ptr [rbp - 0x50]
    r11 = v10751;

    // 0x1405be5b7: mov r15, qword ptr [rbp - 0x80]
    r15 = v11334;

    // 0x1405be5d5: mov rdi, qword ptr [rbp - 0x118]
    rdi = v12640;

    // 0x1405be5f7: mov rdi, qword ptr [rbp - 0x108]
    rdi = v7852;

    // 0x1405be60a: mov r9, qword ptr [rbp - 0x28]
    r9 = v9923;

    // 0x1405be613: or rax, rbx
    rax = v13317;

    // 0x1405be616: imul rax, rdx
    rax = v13170;

    // 0x1405be61a: add rax, r10
    rax = t92;

    // 0x1405be63b: mov r8, qword ptr [rbp - 0x88]
    r8 = v8824;

    // 0x1405be642: sub r8, rax
    r8 = v13368;

    // 0x1405be657: add r8, rax
    r8 = v13364;

    // 0x1405be65a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v9507;

    // 0x1405be661: sub rdx, r8
    rdx = v13400;

    // 0x1405be671: mov rdi, rsi
    rdi = v13072;

    // 0x1405be674: imul rax, rsi
    rax = v13412;

    // 0x1405be678: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9679;

    // 0x1405be67f: sub rdx, r8
    rdx = v13426;

    // 0x1405be685: mov rsi, rdx
    rsi = v13436;

    // 0x1405be699: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10135;

    // 0x1405be69d: sub rsi, r8
    rsi = v13460;

    // 0x1405be6a3: sub rsi, rdx
    rsi = v13470;

    // 0x1405be6a6: mov r10, rsi
    r10 = v13478;

    // 0x1405be6c0: add r8, rdx
    r8 = v13506;

    // 0x1405be6d0: mov r8, qword ptr [rbp - 0x10]
    r8 = v10099;

    // 0x1405be6d8: add rax, rsi
    rax = v13524;

    // 0x1405be6ed: imul rax, rcx
    rax = v13557;

    // 0x1405be6fb: imul rdx, rcx
    rdx = v13563;

    // 0x1405be70c: imul rcx, rdi
    rcx = v13571;

    // 0x1405be725: sub rdx, rsi
    rdx = v13583;

    // 0x1405be739: sub rdx, rdi
    rdx = v13605;

    // 0x1405be740: sub rdx, r8
    rdx = v13627;

    // 0x1405be743: mov r9, r8
    r9 = v13635;

    // 0x1405be761: add rax, rsi
    rax = v13671;

    // 0x1405be764: add rax, rdi
    rax = v13679;

    // 0x1405be767: add rax, r9
    rax = v13687;

    // 0x1405be76a: add rax, r8
    rax = v13695;

    // 0x1405be784: pop rbp
    rbp = v2057;

    // 0x140111860: mov rbp, rsp
    rbp = v13742;

    // 0x14011186a: mov rsi, qword ptr [r12 + 0x108]
    rsi = v12796;

    // 0x140111879: mov rbx, qword ptr [r12 + 0x198]
    rbx = v13538;

    // 0x1401118c3: add rdi, rcx
    rdi = v13807;

    // 0x1401118e2: mov rdi, rcx
    rdi = v13860;

    // 0x1401118e5: mov rsi, rcx
    rsi = v13860;

    // 0x1401118e8: xor rdi, rdx
    rdi = v13864;

    // 0x1401118ef: mov rcx, rdi
    rcx = v13877;

    // 0x1401118f6: mov r11, rdi
    r11 = v13877;

    // 0x1401118fd: shr r11, cl
    r11 = v13892;

    // 0x14011190a: mov r9, rsi
    r9 = v13868;

    // 0x14011190d: mov r10, rsi
    r10 = v13868;

    // 0x140111910: xor r9, r8
    r9 = v13906;

    // 0x140111917: mov rcx, r9
    rcx = v13919;

    // 0x14011191e: mov rsi, r9
    rsi = v13919;

    // 0x140111954: mov r8, r10
    r8 = v13910;

    // 0x140111957: xor r8, rdi
    r8 = v13998;

    // 0x14011195e: mov rcx, r8
    rcx = v14009;

    // 0x140111965: mov r9, r8
    r9 = v14009;

    // 0x140111990: mov r9, r10
    r9 = v13910;

    // 0x140111993: mov r11, r10
    r11 = v13910;

    // 0x14011199d: xor r9, rdi
    r9 = v14065;

    // 0x1401119a4: mov rcx, r9
    rcx = v14089;

    // 0x1401119ab: mov r10, r9
    r10 = v14089;

    // 0x1401119df: mov r9, r11
    r9 = v14069;

    // 0x1401119e2: xor r9, r8
    r9 = v14161;

    // 0x1401119e9: mov rcx, r9
    rcx = v14172;

    // 0x1401119f0: mov r10, r9
    r10 = v14172;

    // 0x1401119fd: mov r11, qword ptr [r12 + 0x170]
    r11 = v13335;

    // 0x140111a23: mov r14, rcx
    r14 = v14235;

    // 0x140111a34: mov r8, r11
    r8 = v14208;

    // 0x140111a37: xor r8, rdi
    r8 = t93;

    // 0x140111a3a: imul r8, rdi
    r8 = t94;

    // 0x140111a3e: mov rcx, r8
    rcx = v14266;

    // 0x140111a41: shr rcx, 0x3c
    rcx = t95;

    // 0x140111a45: mov rsi, r8
    rsi = v14266;

    // 0x140111a48: shr rsi, 0x20
    rsi = t96;

    // 0x140111a4c: shr rsi, cl
    rsi = t97;

    // 0x140111a4f: xor rsi, r8
    rsi = t98;

    // 0x140111a5c: mov r10, r11
    r10 = v14208;

    // 0x140111a5f: xor r10, r9
    r10 = t99;

    // 0x140111a62: imul r10, r9
    r10 = t100;

    // 0x140111a66: mov rcx, r10
    rcx = v14313;

    // 0x140111a69: shr rcx, 0x3c
    rcx = t101;

    // 0x140111a6d: mov r8, r10
    r8 = v14313;

    // 0x140111a70: shr r8, 0x20
    r8 = t102;

    // 0x140111a74: shr r8, cl
    r8 = t103;

    // 0x140111a77: imul rsi, rdi
    rsi = t104;

    // 0x140111a7b: xor r8, r10
    r8 = t105;

    // 0x140111a7e: imul r8, r9
    r8 = t106;

    // 0x140111a82: xor r8, rsi
    r8 = t107;

    // 0x140111a8f: mov r9, r11
    r9 = v14208;

    // 0x140111a92: mov r15, r11
    r15 = v14208;

    // 0x140111a95: xor r9, rdi
    r9 = t108;

    // 0x140111a98: imul r9, rdi
    r9 = t109;

    // 0x140111a9c: mov rcx, r9
    rcx = v14377;

    // 0x140111a9f: shr rcx, 0x3c
    rcx = t110;

    // 0x140111aa3: mov r10, r9
    r10 = v14377;

    // 0x140111aa6: shr r10, 0x20
    r10 = t111;

    // 0x140111aaa: shr r10, cl
    r10 = t112;

    // 0x140111ab7: xor rcx, r8
    rcx = t113;

    // 0x140111aba: xor r10, r9
    r10 = t114;

    // 0x140111abd: imul r10, rdi
    r10 = t115;

    // 0x140111ac1: xor r10, rsi
    r10 = t116;

    // 0x140111ace: xor r8, r10
    r8 = t117;

    // 0x140111ad5: mov r11, rbx
    r11 = v13777;

    // 0x140111aec: sub rdi, rdx
    rdi = v14468;

    // 0x140111af3: or r8, rcx
    r8 = t118;

    // 0x140111af6: sete bl
    rbx = t119;

    // 0x140111b03: mov r9, r15
    r9 = v14368;

    // 0x140111b0d: xor r9, r8
    r9 = t120;

    // 0x140111b10: imul r9, r8
    r9 = t121;

    // 0x140111b14: mov rcx, r9
    rcx = v14513;

    // 0x140111b17: shr rcx, 0x3c
    rcx = t122;

    // 0x140111b1b: mov r10, r9
    r10 = v14513;

    // 0x140111b1e: shr r10, 0x20
    r10 = t123;

    // 0x140111b22: shr r10, cl
    r10 = t124;

    // 0x140111b25: xor r10, r9
    r10 = t125;

    // 0x140111b28: imul r10, r8
    r10 = t126;

    // 0x140111b2e: xor r10, rsi
    r10 = t127;

    // 0x140111b41: sete r8b
    r8 = t128;

    // 0x140111b45: mov r10, r8
    r10 = v14584;

    // 0x140111b55: mov r9, r15
    r9 = v14368;

    // 0x140111b58: xor r9, r8
    r9 = t129;

    // 0x140111b5b: imul r9, r8
    r9 = t130;

    // 0x140111b5f: mov rcx, r9
    rcx = v14601;

    // 0x140111b62: shr rcx, 0x3c
    rcx = t131;

    // 0x140111b66: mov rbx, r9
    rbx = v14601;

    // 0x140111b69: shr rbx, 0x20
    rbx = t132;

    // 0x140111b6d: shr rbx, cl
    rbx = t133;

    // 0x140111b70: mov rcx, r10
    rcx = v14586;

    // 0x140111b79: xor rbx, r9
    rbx = t134;

    // 0x140111b7c: imul rbx, r8
    rbx = t135;

    // 0x140111b80: xor rbx, rsi
    rbx = t136;

    // 0x140111b8a: add rdi, rdx
    rdi = v14442;

    // 0x140111b8d: mov rax, rbx
    rax = v14661;

    // 0x140111b90: sub rax, rdi
    rax = v14687;

    // 0x140111b9d: add r14, rax
    r14 = t137;

    // 0x140111bb1: mov r15, r11
    r15 = v14446;

    // 0x140111bb7: add r14, rdi
    r14 = v14679;

    // 0x140111bba: mov r8, qword ptr [r12 + 0xf0]
    r8 = v12616;

    // 0x140111bcc: mov rdi, r8
    rdi = v14733;

    // 0x140111bcf: xor rdi, rsi
    rdi = v14735;

    // 0x140111bd6: mov rcx, rdi
    rcx = v14746;

    // 0x140111bdd: mov rax, rdi
    rax = v14746;

    // 0x140111bf1: mov r11, r8
    r11 = v14733;

    // 0x140111bf4: xor r11, r9
    r11 = v14775;

    // 0x140111bfb: mov rcx, r11
    rcx = v14786;

    // 0x140111c02: mov rbx, r11
    rbx = v14786;

    // 0x140111c34: mov r9, r8
    r9 = v14733;

    // 0x140111c37: xor r9, rdi
    r9 = v14853;

    // 0x140111c3e: mov rcx, r9
    rcx = v14864;

    // 0x140111c45: mov r11, r9
    r11 = v14864;

    // 0x140111c75: sub r9, r14
    r9 = v14929;

    // 0x140111c93: mov rdi, r8
    rdi = v14733;

    // 0x140111c96: xor rdi, rsi
    rdi = v14965;

    // 0x140111c9d: mov rcx, rdi
    rcx = v14976;

    // 0x140111ca4: mov r11, rdi
    r11 = v14976;

    // 0x140111cd4: mov rdi, rdx
    rdi = v15046;

    // 0x140111ce5: mov rsi, r8
    rsi = v14733;

    // 0x140111ce8: xor rsi, rdx
    rsi = v15066;

    // 0x140111cef: mov rcx, rsi
    rcx = v15077;

    // 0x140111cf6: mov r13, rsi
    r13 = v15077;

    // 0x140111d0a: mov rax, r13
    rax = v15117;

    // 0x140111d0d: sub rax, r14
    rax = v15124;

    // 0x140111d10: sub rax, r9
    rax = v15126;

    // 0x140111d13: mov rsi, r9
    rsi = v14952;

    // 0x140111d2b: mov r10, rcx
    r10 = v15165;

    // 0x140111d3f: mov rax, r15
    rax = v14721;

    // 0x140111d53: mov rdi, r8
    rdi = v14733;

    // 0x140111d56: xor rdi, rdx
    rdi = v15207;

    // 0x140111d5d: mov rcx, rdi
    rcx = v15218;

    // 0x140111d64: mov r9, rdi
    r9 = v15218;

    // 0x140111d7f: mov r11, r8
    r11 = v14733;

    // 0x140111d82: xor r11, rdi
    r11 = v15258;

    // 0x140111d89: mov rcx, r11
    rcx = v15269;

    // 0x140111d90: mov rdx, r11
    rdx = v15269;

    // 0x140111dae: mov r11, r8
    r11 = v14733;

    // 0x140111db1: xor r11, rdi
    r11 = v15316;

    // 0x140111db8: mov rcx, r11
    rcx = v15327;

    // 0x140111dbf: mov r15, r11
    r15 = v15327;

    // 0x140111df7: add rdi, r14
    rdi = v14725;

    // 0x140111e04: sub r10, rdi
    r10 = v15411;

    // 0x140111e26: mov r15, r8
    r15 = v14733;

    // 0x140111e29: xor r15, r11
    r15 = v15447;

    // 0x140111e30: mov rcx, r15
    rcx = v15458;

    // 0x140111e37: mov rax, r12
    rax = v13194;

    // 0x140111e3a: mov r12, r15
    r12 = v15458;

    // 0x140111e65: mov r11, qword ptr [rax]
    r11 = v13196;

    // 0x140111e68: mov rcx, qword ptr [rax + 8]
    rcx = v13209;

    // 0x140111e70: mov rcx, qword ptr [rax + 0x30]
    rcx = v11568;

    // 0x140111e7b: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x140111e89: mov rcx, qword ptr [rax + 0xe8]
    rcx = v12336;

    // 0x140111e97: mov rcx, qword ptr [rax + 0x128]
    rcx = v13158;

    // 0x140111eaf: mov rax, qword ptr [rbp - 0x18]
    rax = v13839;

    // 0x140111ed6: mov rsi, qword ptr [rbp - 0x60]
    rsi = v14235;

    // 0x140111eda: mov rcx, rsi
    rcx = v15647;

    // 0x140111ef7: mov r15, r8
    r15 = v14733;

    // 0x140111f04: xor r15, r12
    r15 = v15685;

    // 0x140111f0b: mov rcx, r15
    rcx = v15694;

    // 0x140111f12: mov r8, r15
    r8 = v15694;

    // 0x140111f2f: mov rax, r8
    rax = v15754;

    // 0x140111f32: sub rax, r14
    rax = v15761;

    // 0x140111f35: sub rax, qword ptr [rbp - 0x28]
    rax = v15763;

    // 0x140111f39: sub rax, qword ptr [rbp - 0x30]
    rax = v15771;

    // 0x140111f3d: sub rax, r10
    rax = v15779;

    // 0x140111f51: add rdi, r11
    rdi = v15544;

    // 0x140111f54: add rdi, r10
    rdi = v15816;

    // 0x140111f68: add rax, rcx
    rax = v15834;

    // 0x140111f6f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v14450;

    // 0x140111f73: mov rax, rdi
    rax = v15865;

    // 0x140111f76: mov r15, qword ptr [rbp - 0x50]
    r15 = v14939;

    // 0x140111f7a: or rax, r15
    rax = v15869;

    // 0x140111f81: mov rbx, qword ptr [rbp - 0x20]
    rbx = v15046;

    // 0x140111f85: or rbx, rax
    rbx = v15871;

    // 0x140111f88: mov r9, qword ptr [rbp - 0x58]
    r9 = v14632;

    // 0x140111f8c: or rbx, r9
    rbx = v15898;

    // 0x140111f8f: or rbx, rsi
    rbx = v15647;

    // 0x140111f9f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v15546;

    // 0x140111fa3: imul rax, rcx
    rax = t138;

    // 0x140111fb9: add rcx, rax
    rcx = v15925;

    // 0x140111fdc: mov r12, rsi
    r12 = v15647;

    // 0x140111fe2: sub rdx, rax
    rdx = v15972;

    // 0x140111ff2: or rdi, r9
    rdi = v15898;

    // 0x140111ff9: mov r9, rdi
    r9 = v15998;

    // 0x140111ffc: add r10, rax
    r10 = v15966;

    // 0x140112009: sub rax, r10
    rax = v16019;

    // 0x140112010: sub r13, r10
    r13 = v15117;

    // 0x140112013: sub r13, rax
    r13 = v16033;

    // 0x140112030: add rsi, r10
    rsi = v16011;

    // 0x14011203d: sub rdi, rsi
    rdi = v16084;

    // 0x140112040: sub r8, r10
    r8 = v15754;

    // 0x140112043: sub r8, rax
    r8 = v16094;

    // 0x140112046: sub r8, rdx
    r8 = v16102;

    // 0x140112049: mov rax, qword ptr [rbp - 0x90]
    rax = v15421;

    // 0x140112058: sub r8, rdi
    r8 = v16110;

    // 0x140112068: mov rdx, qword ptr [rbp - 0x68]
    rdx = v15725;

    // 0x140112074: or rdx, rax
    rdx = v16118;

    // 0x140112085: imul rax, qword ptr [rbp - 0x10]
    rax = t139;

    // 0x140112098: add rbx, rax
    rbx = v16190;

    // 0x14011209f: add rbx, rcx
    rbx = v15939;

    // 0x1401120a2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v15471;

    // 0x1401120a6: mov rax, qword ptr [rbp - 0x18]
    rax = v15846;

    // 0x1401120bf: mov r13, r12
    r13 = v15970;

    // 0x1401120c2: mov rcx, r12
    rcx = v15970;

    // 0x1401120c5: mov r12, qword ptr [rbp - 0x98]
    r12 = v15585;

    // 0x1401120da: imul rsi, r12
    rsi = t140;

    // 0x1401120ec: add rsi, r8
    rsi = v16264;

    // 0x1401120ef: mov rdi, rsi
    rdi = v16274;

    // 0x140112100: add rax, r14
    rax = v16288;

    // 0x14011210b: or r9, rcx
    r9 = v16254;

    // 0x14011211c: mov rax, qword ptr [rbp - 0xa0]
    rax = v15559;

    // 0x140112123: imul rcx, rax
    rcx = t141;

    // 0x140112127: mov rbx, r9
    rbx = v16313;

    // 0x140112138: mov rdx, rbx
    rdx = v16332;

    // 0x14011213f: add rdx, rcx
    rdx = v16326;

    // 0x140112150: imul rcx, rax
    rcx = t142;

    // 0x140112154: imul rax, r11
    rax = t143;

    // 0x140112158: add rcx, rbx
    rcx = v16358;

    // 0x14011215b: add rax, rbx
    rax = v16362;

    // 0x14011215e: mov r15, qword ptr [rbp - 0x50]
    r15 = v14939;

    // 0x140112166: add rdx, rcx
    rdx = v16344;

    // 0x140112169: sub rax, rcx
    rax = v16374;

    // 0x14011216c: mov r11, qword ptr [rbp - 8]
    r11 = v16170;

    // 0x140112170: or r11, qword ptr [rbp - 0x20]
    r11 = v15046;

    // 0x140112178: add rax, rdx
    rax = v16388;

    // 0x14011217b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v15471;

    // 0x14011219b: imul rcx, r12
    rcx = t144;

    // 0x14011219f: add rax, rcx
    rax = v16446;

    // 0x1401121ac: imul rcx, r12
    rcx = t145;

    // 0x1401121b0: add rcx, r8
    rcx = v16460;

    // 0x1401121b3: add rax, rdi
    rax = v16450;

    // 0x1401121b6: sub rcx, rdi
    rcx = v16464;

    // 0x1401121b9: sub rsi, rdi
    rsi = v16274;

    // 0x1401121c0: add rax, rcx
    rax = v16472;

    // 0x1401121c3: sub rsi, rcx
    rsi = v16488;

    // 0x1401121ca: add rsi, rax
    rsi = v16500;

    // 0x1401121d4: mov r12, rdx
    r12 = v16425;

    // 0x1401121e1: mov rdx, qword ptr [rbp - 0x80]
    rdx = v15651;

    // 0x1401121e9: add rax, qword ptr [rbp - 0x88]
    rax = v15632;

    // 0x1401121fe: add rcx, qword ptr [rbp - 0x78]
    rcx = v15668;

    // 0x140112202: mov rbx, qword ptr [rbp - 0x58]
    rbx = v14632;

    // 0x140112206: mov rdx, qword ptr [rbp - 0x30]
    rdx = v15871;

    // 0x14011220a: or rdx, rbx
    rdx = v16571;

    // 0x14011220d: or rdx, r11
    rdx = v16406;

    // 0x140112214: add rcx, rax
    rcx = v16549;

    // 0x140112235: mov rdi, rdx
    rdi = v16582;

    // 0x140112238: add rax, qword ptr [rbp - 0xd0]
    rax = v13910;

    // 0x140112251: mov rax, qword ptr [rbp - 0x60]
    rax = v14235;

    // 0x140112263: mov r8, qword ptr [rbp - 0xa8]
    r8 = v15598;

    // 0x140112280: add rdx, rcx
    rdx = v16655;

    // 0x14011229f: add r8, rcx
    r8 = v16679;

    // 0x1401122a6: add r8, rdx
    r8 = v16669;

    // 0x1401122bb: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v14368;

    // 0x1401122c2: imul rax, rcx
    rax = t146;

    // 0x1401122c6: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v15615;

    // 0x1401122cd: sub rcx, rdx
    rcx = v16722;

    // 0x1401122d4: sub rax, rdx
    rax = v16724;

    // 0x1401122d7: add rdx, r9
    rdx = v16738;

    // 0x1401122da: sub rax, r9
    rax = v16742;

    // 0x1401122dd: sub rcx, r9
    rcx = v16730;

    // 0x1401122e4: add rdx, rax
    rdx = v16774;

    // 0x1401122e7: sub rcx, rax
    rcx = v16766;

    // 0x1401122ee: add rcx, rdx
    rcx = v16778;

    // 0x1401122f9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v15544;

    // 0x1401122fd: add r10, rcx
    r10 = v16817;

    // 0x140112300: add r10, qword ptr [rbp - 0x40]
    r10 = v16819;

    // 0x140112304: add r10, qword ptr [rbp - 0x38]
    r10 = v16827;

    // 0x140112315: add rax, qword ptr [rbp - 0x28]
    rax = v16845;

    // 0x14011232b: add rax, qword ptr [rbp - 0xc8]
    rax = t147;

    // 0x140112336: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v15572;

    // 0x140112340: mov rdi, rcx
    rdi = v16888;

    // 0x140112350: add rcx, rax
    rcx = v16900;

    // 0x14011235b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15046;

    // 0x14011235f: or rcx, r15
    rcx = v16382;

    // 0x140112362: mov rdi, qword ptr [rbp - 0x10]
    rdi = v16298;

    // 0x140112366: sub r14, rdi
    r14 = v16248;

    // 0x140112373: add rax, r14
    rax = v16946;

    // 0x14011237a: sub r14, rax
    r14 = v16938;

    // 0x140112387: add rcx, r14
    rcx = v16968;

    // 0x14011238f: add rsi, rdx
    rsi = v16886;

    // 0x140112392: add rsi, rdi
    rsi = v16982;

    // 0x140112395: add rsi, rax
    rsi = v16990;

    // 0x140112398: add rsi, rcx
    rsi = v16998;

    // 0x1401123b3: pop rbp
    rbp = v13737;

    // 0x1421339cd: mov rbp, rsp
    rbp = v17045;

    // 0x1421339d7: mov r13, r12
    r13 = v16539;

    // 0x1421339da: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1421339e6: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1421339ee: mov r8, qword ptr [r12 + 0x198]
    r8 = v16853;

    // 0x142133a0d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v16593;

    // 0x142133a5e: mov r9, r14
    r9 = v17177;

    // 0x142133a6e: mov r11, rsi
    r11 = v17116;

    // 0x142133a71: xor r11, r10
    r11 = v17206;

    // 0x142133a78: mov rcx, r11
    rcx = v17217;

    // 0x142133a7f: mov rax, r11
    rax = v17217;

    // 0x142133aa7: mov r11, rsi
    r11 = v17116;

    // 0x142133aaa: xor r11, r10
    r11 = v17267;

    // 0x142133ab1: mov rcx, r11
    rcx = v17278;

    // 0x142133ab8: mov r9, r11
    r9 = v17278;

    // 0x142133ad6: mov r11, rsi
    r11 = v17116;

    // 0x142133add: xor r11, r10
    r11 = v17325;

    // 0x142133ae4: mov rcx, r11
    rcx = v17347;

    // 0x142133aeb: mov rbx, r11
    rbx = v17347;

    // 0x142133b26: mov r9, rdx
    r9 = v17082;

    // 0x142133b35: or r10, rcx
    r10 = v17378;

    // 0x142133b45: mov r11, rsi
    r11 = v17116;

    // 0x142133b48: xor r11, r10
    r11 = v17466;

    // 0x142133b4f: mov rcx, r11
    rcx = v17477;

    // 0x142133b56: mov r15, r11
    r15 = v17477;

    // 0x142133b91: imul r8, rcx
    r8 = v17248;

    // 0x142133b95: mov rdx, rcx
    rdx = v17538;

    // 0x142133b9f: mov rsi, rax
    rsi = v17580;

    // 0x142133bac: mov r15, qword ptr [rbp - 0x20]
    r15 = v17084;

    // 0x142133bd3: imul r8, rdx
    r8 = v17611;

    // 0x142133bda: mov rdi, rax
    rdi = v17641;

    // 0x142133bf5: mov rax, r14
    rax = v17662;

    // 0x142133bfb: mov rcx, qword ptr [r13 + 0x170]
    rcx = v16798;

    // 0x142133c0c: mov r9, rcx
    r9 = v17680;

    // 0x142133c0f: mov rdx, rcx
    rdx = v17680;

    // 0x142133c12: xor r9, r8
    r9 = v17682;

    // 0x142133c19: mov rcx, r9
    rcx = v17695;

    // 0x142133c27: mov r12, r9
    r12 = v17695;

    // 0x142133c4f: mov r8, rdx
    r8 = v17686;

    // 0x142133c52: xor r8, rax
    r8 = v17756;

    // 0x142133c59: mov rcx, r8
    rcx = v17767;

    // 0x142133c60: mov r9, r8
    r9 = v17767;

    // 0x142133c71: mov rax, qword ptr [rbp - 8]
    rax = v17103;

    // 0x142133cab: mov r9, rdx
    r9 = v17686;

    // 0x142133cae: mov rsi, rdx
    rsi = v17686;

    // 0x142133cb1: xor r9, rax
    r9 = v17875;

    // 0x142133cb8: mov rcx, r9
    rcx = v17888;

    // 0x142133cbf: mov rbx, r9
    rbx = v17888;

    // 0x142133cee: or rcx, r8
    rcx = v17855;

    // 0x142133cfe: mov r9, rdx
    r9 = v17686;

    // 0x142133d01: xor r9, r8
    r9 = v17980;

    // 0x142133d08: mov rcx, r9
    rcx = v17991;

    // 0x142133d0f: mov rbx, r9
    rbx = v17991;

    // 0x142133d46: imul r10, r8
    r10 = v17737;

    // 0x142133d6d: mov r9, r14
    r9 = v17662;

    // 0x142133d7d: mov rax, rsi
    rax = v17879;

    // 0x142133d80: xor rax, rdx
    rax = v18137;

    // 0x142133d87: mov rcx, rax
    rcx = v18148;

    // 0x142133d8e: mov r13, rax
    r13 = v18148;

    // 0x142133db6: mov rdx, rsi
    rdx = v17879;

    // 0x142133db9: xor rdx, rax
    rdx = v18198;

    // 0x142133dc0: mov rcx, rdx
    rcx = v18209;

    // 0x142133dc7: mov r9, rdx
    r9 = v18209;

    // 0x142133df2: mov rax, rsi
    rax = v17879;

    // 0x142133df5: xor rax, rdi
    rax = v18265;

    // 0x142133dfc: mov rcx, rax
    rcx = v18276;

    // 0x142133e03: mov r13, rax
    r13 = v18276;

    // 0x142133e27: or rax, rdx
    rax = v18258;

    // 0x142133e38: mov rdx, rsi
    rdx = v17879;

    // 0x142133e3b: mov rdi, rsi
    rdi = v17879;

    // 0x142133e45: xor rdx, rax
    rdx = v18348;

    // 0x142133e4c: mov rcx, rdx
    rcx = v18372;

    // 0x142133e53: mov rsi, rdx
    rsi = v18372;

    // 0x142133e86: imul r15, rax
    r15 = v18179;

    // 0x142133ea7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v17084;

    // 0x142133ebe: imul rdx, qword ptr [rbp - 0x28]
    rdx = v18510;

    // 0x142133ec9: mov r13, qword ptr [rbp - 0x38]
    r13 = v18105;

    // 0x142133ed1: sub rax, rcx
    rax = v18530;

    // 0x142133ee5: add r10, rcx
    r10 = v18562;

    // 0x142133ee8: mov r11, qword ptr [rbp - 8]
    r11 = v17103;

    // 0x142133ef0: add r10, rdx
    r10 = v18570;

    // 0x142133f35: mov r15, rsi
    r15 = v18491;

    // 0x142133f3b: sub rax, rdx
    rax = v18654;

    // 0x142133f52: add rcx, rdx
    rcx = v18680;

    // 0x142133f66: add rax, rsi
    rax = v18698;

    // 0x142133f7a: mov rdx, rdi
    rdx = v18352;

    // 0x142133f7d: xor rdx, rax
    rdx = v18729;

    // 0x142133f84: mov rcx, rdx
    rcx = v18740;

    // 0x142133f8b: mov rsi, rdx
    rsi = v18740;

    // 0x142133f9f: mov rdi, rsi
    rdi = v18780;

    // 0x142133fc2: mov r11, rax
    r11 = v18802;

    // 0x142133fc5: mov r12, rax
    r12 = v18802;

    // 0x142133fc8: xor r11, rsi
    r11 = v18806;

    // 0x142133fcf: mov rcx, r11
    rcx = v18819;

    // 0x142133fd6: mov rdx, r11
    rdx = v18819;

    // 0x142133fea: mov rbx, r12
    rbx = v18810;

    // 0x142133fed: xor rbx, rax
    rbx = v18848;

    // 0x142133ff4: mov rcx, rbx
    rcx = v18859;

    // 0x142133ffb: mov r14, rbx
    r14 = v18859;

    // 0x142134023: mov r10, rax
    r10 = v18919;

    // 0x14213403e: mov rsi, r12
    rsi = v18810;

    // 0x142134041: xor rsi, rax
    rsi = v18939;

    // 0x142134048: mov rcx, rsi
    rcx = v18961;

    // 0x14213404f: mov rbx, rsi
    rbx = v18961;

    // 0x142134093: mov rbx, r12
    rbx = v18810;

    // 0x142134096: xor rbx, rax
    rbx = v19047;

    // 0x14213409d: mov rcx, rbx
    rcx = v19058;

    // 0x1421340a4: mov r14, rbx
    r14 = v19058;

    // 0x1421340d7: mov rdi, rax
    rdi = v19146;

    // 0x1421340da: mov r10, qword ptr [rbp - 0x90]
    r10 = v17067;

    // 0x1421340e1: mov rax, qword ptr [r10 + 0xe8]
    rax = v16520;

    // 0x1421340f9: imul rdx, rax
    rdx = t148;

    // 0x142134107: mov rsi, rdx
    rsi = v19167;

    // 0x14213410a: xor rsi, rax
    rsi = t149;

    // 0x14213410d: imul rsi, rax
    rsi = t150;

    // 0x142134111: mov rcx, rsi
    rcx = v19182;

    // 0x142134114: shr rcx, 0x3c
    rcx = t151;

    // 0x142134118: mov r12, rsi
    r12 = v19182;

    // 0x14213411b: shr r12, 0x20
    r12 = t152;

    // 0x14213411f: shr r12, cl
    r12 = t153;

    // 0x142134129: xor r12, rsi
    r12 = t154;

    // 0x14213412c: imul r12, rax
    r12 = t155;

    // 0x14213413a: mov rsi, rdx
    rsi = v19167;

    // 0x14213413d: xor rsi, rax
    rsi = t156;

    // 0x142134140: imul rsi, rax
    rsi = t157;

    // 0x142134144: mov rcx, rsi
    rcx = v19251;

    // 0x142134147: shr rcx, 0x3c
    rcx = t158;

    // 0x14213414b: mov rbx, rsi
    rbx = v19251;

    // 0x14213414e: shr rbx, 0x20
    rbx = t159;

    // 0x142134152: shr rbx, cl
    rbx = t160;

    // 0x142134155: xor rbx, rsi
    rbx = t161;

    // 0x142134158: imul rbx, rax
    rbx = t162;

    // 0x14213415c: imul r11, rdi
    r11 = v19003;

    // 0x142134163: mov r15, r13
    r15 = v18538;

    // 0x14213417e: xor rbx, r12
    rbx = t163;

    // 0x142134191: sete r13b
    r13 = t164;

    // 0x14213419f: mov rsi, rdx
    rsi = v19167;

    // 0x1421341a2: xor rsi, rax
    rsi = t165;

    // 0x1421341a5: imul rsi, rax
    rsi = t166;

    // 0x1421341a9: mov rcx, rsi
    rcx = v19368;

    // 0x1421341ac: shr rcx, 0x3c
    rcx = t167;

    // 0x1421341b0: mov rbx, rsi
    rbx = v19368;

    // 0x1421341b3: shr rbx, 0x20
    rbx = t168;

    // 0x1421341b7: shr rbx, cl
    rbx = t169;

    // 0x1421341ba: xor rbx, rsi
    rbx = t170;

    // 0x1421341bd: imul rbx, rax
    rbx = t171;

    // 0x1421341c4: xor rbx, r12
    rbx = t172;

    // 0x1421341d6: sete sil
    rsi = t173;

    // 0x1421341e4: mov rbx, rdx
    rbx = v19167;

    // 0x1421341e7: xor rbx, rax
    rbx = t174;

    // 0x1421341ea: imul rbx, rax
    rbx = t175;

    // 0x1421341ee: mov rcx, rbx
    rcx = v19452;

    // 0x1421341f1: shr rcx, 0x3c
    rcx = t176;

    // 0x1421341f5: mov r14, rbx
    r14 = v19452;

    // 0x1421341f8: shr r14, 0x20
    r14 = t177;

    // 0x1421341fc: shr r14, cl
    r14 = t178;

    // 0x1421341ff: xor r14, rbx
    r14 = t179;

    // 0x142134202: imul r14, rax
    r14 = t180;

    // 0x142134206: xor r14, r12
    r14 = t181;

    // 0x142134216: mov rcx, qword ptr [r10]
    rcx = v16222;

    // 0x142134220: mov rcx, qword ptr [r10 + 8]
    rcx = v16212;

    // 0x142134228: mov rcx, qword ptr [r10 + 0x30]
    rcx = v16417;

    // 0x14213423e: mov rcx, qword ptr [r10 + 0x88]
    rcx = v2058;

    // 0x142134249: mov rax, qword ptr [r10 + 0x128]
    rax = v16701;

    // 0x142134257: mov rbx, qword ptr [rbp - 0x68]
    rbx = v17116;

    // 0x142134262: mov rax, qword ptr [rbp - 0x50]
    rax = v17423;

    // 0x14213426a: mov rax, qword ptr [rbp - 0x48]
    rax = v17809;

    // 0x14213426e: mov rax, qword ptr [rax + rcx]
    rax = v19587;

    // 0x142134276: mov rax, qword ptr [rbp - 0x40]
    rax = v17824;

    // 0x14213427a: mov rax, qword ptr [rax + rcx]
    rax = v19587;

    // 0x142134287: sete al
    rax = t182;

    // 0x14213428a: and eax, esi
    rax = t183;

    // 0x14213428f: mov r14, rax
    r14 = v19646;

    // 0x1421342a0: xor rdx, rax
    rdx = t184;

    // 0x1421342a3: imul rdx, rax
    rdx = t185;

    // 0x1421342a7: mov rcx, rdx
    rcx = v19675;

    // 0x1421342aa: shr rcx, 0x3c
    rcx = t186;

    // 0x1421342ae: mov rsi, rdx
    rsi = v19675;

    // 0x1421342b1: shr rsi, 0x20
    rsi = t187;

    // 0x1421342b5: shr rsi, cl
    rsi = t188;

    // 0x1421342b8: xor rsi, rdx
    rsi = t189;

    // 0x1421342bb: imul rsi, rax
    rsi = t190;

    // 0x1421342bf: xor rsi, r12
    rsi = t191;

    // 0x1421342c2: add r8, r11
    r8 = v19291;

    // 0x1421342c5: sub rsi, r8
    rsi = t192;

    // 0x1421342d2: add rdi, rsi
    rdi = t193;

    // 0x1421342d5: mov r10, qword ptr [rbp - 0x58]
    r10 = v18433;

    // 0x1421342ea: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v17879;

    // 0x1421342f1: xor rdx, rax
    rdx = v19768;

    // 0x1421342f8: mov rcx, rdx
    rcx = v19779;

    // 0x1421342ff: mov rsi, rdx
    rsi = v19779;

    // 0x14213431e: add rdi, r8
    rdi = v19722;

    // 0x142134321: mov rcx, rsi
    rcx = v19819;

    // 0x14213433e: mov rsi, rbx
    rsi = v19587;

    // 0x142134341: xor rsi, rdx
    rsi = v19869;

    // 0x142134348: mov rcx, rsi
    rcx = v19880;

    // 0x14213434f: mov r8, rsi
    r8 = v19880;

    // 0x142134364: mov r9, r8
    r9 = v19920;

    // 0x142134372: mov r14, qword ptr [rbp - 8]
    r14 = v17103;

    // 0x14213437c: lea r12, [rdi + rax]
    r12 = v19841;

    // 0x14213439b: sub r9, rax
    r9 = v19984;

    // 0x14213439e: sub r9, rdx
    r9 = v19992;

    // 0x1421343ab: mov rbx, qword ptr [rbp - 0x50]
    rbx = v19621;

    // 0x1421343af: mov r11, rbx
    r11 = v20010;

    // 0x1421343b2: xor r11, r10
    r11 = v20008;

    // 0x1421343b9: mov rcx, r11
    rcx = v20021;

    // 0x1421343c0: mov rsi, r11
    rsi = v20021;

    // 0x1421343e8: mov r11, rbx
    r11 = v20010;

    // 0x1421343eb: xor r11, r10
    r11 = v20071;

    // 0x1421343f2: mov rcx, r11
    rcx = v20082;

    // 0x1421343f9: mov r9, r11
    r9 = v20082;

    // 0x14213440a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v17538;

    // 0x142134411: mov r15, r14
    r15 = v19944;

    // 0x14213443d: mov r11, rbx
    r11 = v20010;

    // 0x142134440: mov r14, rbx
    r14 = v20010;

    // 0x142134443: xor r11, rsi
    r11 = v20174;

    // 0x14213444a: mov rcx, r11
    rcx = v20187;

    // 0x142134451: mov rbx, r11
    rbx = v20187;

    // 0x142134485: mov rbx, r14
    rbx = v20178;

    // 0x142134488: mov r13, r14
    r13 = v20178;

    // 0x14213448b: xor rbx, r11
    rbx = v20260;

    // 0x142134492: mov rcx, rbx
    rcx = v20273;

    // 0x142134499: mov r14, rbx
    r14 = v20273;

    // 0x1421344cb: mov rbx, r13
    rbx = v20264;

    // 0x1421344ce: xor rbx, r11
    rbx = v20339;

    // 0x1421344d5: mov rcx, rbx
    rcx = v20350;

    // 0x1421344dc: mov r14, rbx
    r14 = v20350;

    // 0x142134501: mov rcx, r14
    rcx = v20415;

    // 0x142134507: sub rcx, rax
    rcx = v20435;

    // 0x14213450a: sub rcx, rdx
    rcx = v20443;

    // 0x14213450d: sub rcx, r8
    rcx = v20451;

    // 0x142134524: add r12, rdx
    r12 = v20477;

    // 0x142134527: add r12, r8
    r12 = v20485;

    // 0x14213453b: add r12, rax
    r12 = v20507;

    // 0x142134545: mov rdx, qword ptr [rbp - 0x60]
    rdx = v19561;

    // 0x142134549: mov eax, edx
    rax = t194;

    // 0x14213454b: mov r13, qword ptr [rbp - 0xd0]
    r13 = v19548;

    // 0x142134552: and eax, r13d
    rax = t195;

    // 0x142134555: add eax, eax
    rax = t196;

    // 0x142134557: lea ecx, [rdx + r13]
    rcx = t197;

    // 0x14213455e: mov r9d, ecx
    r9 = t197;

    // 0x142134561: sub r9d, eax
    r9 = t198;

    // 0x14213456e: and ecx, edi
    rcx = t199;

    // 0x142134575: mov ebx, edx
    rbx = t200;

    // 0x142134577: and ebx, eax
    rbx = t201;

    // 0x14213457c: mov r15d, r9d
    r15 = t198;

    // 0x14213457f: and r15d, edi
    r15 = t202;

    // 0x142134582: mov r12, r13
    r12 = v20539;

    // 0x142134589: mov r11, rdx
    r11 = v20534;

    // 0x14213458c: shr r11, 0x17
    r11 = t203;

    // 0x142134590: lea eax, [r11 + r12]
    rax = t204;

    // 0x142134597: mov r8, rdx
    r8 = v20534;

    // 0x14213459a: shr r8, 0x16
    r8 = t205;

    // 0x1421345a2: mov rbx, r13
    rbx = v20539;

    // 0x1421345b0: and r8d, ebx
    r8 = t206;

    // 0x1421345b7: seta bl
    rbx = t207;

    // 0x1421345c0: seta r10b
    r10 = t208;

    // 0x1421345c4: add eax, ebx
    rax = t209;

    // 0x1421345c6: mov esi, eax
    rsi = t209;

    // 0x1421345c8: and esi, edi
    rsi = t210;

    // 0x1421345ca: sub eax, r8d
    rax = t211;

    // 0x1421345cd: sub eax, r10d
    rax = t212;

    // 0x1421345d0: and edi, eax
    rdi = t213;

    // 0x1421345d2: shl rax, 0x17
    rax = t214;

    // 0x1421345d6: or r15, rax
    r15 = t215;

    // 0x1421345d9: mov rax, r13
    rax = v20539;

    // 0x1421345e0: mov rcx, rdx
    rcx = v20534;

    // 0x1421345e3: shr rdx, 0x2d
    rdx = t216;

    // 0x1421345e7: and edx, eax
    rdx = t217;

    // 0x1421345e9: mov r14, r13
    r14 = v20539;

    // 0x1421345f0: mov rax, rcx
    rax = v20806;

    // 0x1421345f3: shr rax, 0x2e
    rax = t218;

    // 0x1421345fc: seta cl
    rcx = t219;

    // 0x1421345ff: add r11d, ebx
    r11 = t220;

    // 0x14213460c: sete r12b
    r12 = t221;

    // 0x142134610: and r12d, ebx
    r12 = t222;

    // 0x142134613: or r12d, ecx
    r12 = t223;

    // 0x14213461a: seta cl
    rcx = t224;

    // 0x14213461d: add r8d, r10d
    r8 = t225;

    // 0x142134620: neg r8d
    r8 = t226;

    // 0x14213462c: sete sil
    rsi = t227;

    // 0x142134630: and esi, r10d
    rsi = t228;

    // 0x142134633: or esi, ecx
    rsi = t229;

    // 0x142134635: add esi, edx
    rsi = t230;

    // 0x142134637: add eax, r14d
    rax = t231;

    // 0x14213463a: add eax, r12d
    rax = t232;

    // 0x14213463d: sub eax, esi
    rax = t233;

    // 0x142134649: and rcx, r15
    rcx = t234;

    // 0x14213464c: shl rax, 0x2e
    rax = t235;

    // 0x142134650: or rcx, rax
    rcx = t236;

    // 0x14213465d: imul r8, qword ptr [rbp - 0x78]
    r8 = t237;

    // 0x142134662: sub r8, rcx
    r8 = t238;

    // 0x142134665: imul r8, qword ptr [rbp - 0x10]
    r8 = v21031;

    // 0x14213466a: add r8, rcx
    r8 = t239;

    // 0x142134672: mov ebx, dword ptr [rbp - 0x14]
    rbx = t197;

    // 0x142134675: and ebx, ecx
    rbx = t240;

    // 0x142134677: and r9d, ecx
    r9 = t241;

    // 0x14213467a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v20658;

    // 0x14213467e: mov edx, esi
    rdx = t242;

    // 0x142134680: and edx, ecx
    rdx = t243;

    // 0x142134682: mov r14d, edx
    r14 = t243;

    // 0x142134688: mov rdi, r13
    rdi = v20539;

    // 0x14213468f: mov r15, qword ptr [rbp - 0x60]
    r15 = v19561;

    // 0x142134693: mov rax, r15
    rax = v21102;

    // 0x142134696: shr rax, 0x15
    rax = t244;

    // 0x1421346a1: and edi, eax
    rdi = t245;

    // 0x1421346a8: seta cl
    rcx = t246;

    // 0x1421346b0: seta dl
    rdx = t247;

    // 0x1421346b3: mov r11, qword ptr [rbp - 0xb8]
    r11 = v20678;

    // 0x1421346ba: lea r10d, [rsi + r11]
    r10 = t248;

    // 0x1421346be: add r10d, ecx
    r10 = t249;

    // 0x1421346c1: mov esi, r10d
    rsi = t249;

    // 0x1421346c4: sub r10d, edi
    r10 = t250;

    // 0x1421346c7: sub r10d, edx
    r10 = t251;

    // 0x1421346ca: mov ebx, r10d
    rbx = t251;

    // 0x1421346cd: shl r10, 0x16
    r10 = t252;

    // 0x1421346d1: or r9, r10
    r9 = t253;

    // 0x1421346da: and esi, r10d
    rsi = t254;

    // 0x1421346dd: and ebx, r10d
    rbx = t255;

    // 0x1421346e0: mov r12, r13
    r12 = v20539;

    // 0x1421346e7: mov rax, r15
    rax = v21102;

    // 0x1421346ea: mov r10, r15
    r10 = v21102;

    // 0x1421346ed: shr r10, 0x2c
    r10 = t256;

    // 0x1421346f1: shr rax, 0x2b
    rax = t257;

    // 0x142134700: and r13d, eax
    r13 = t258;

    // 0x142134709: seta r15b
    r15 = t259;

    // 0x14213470d: add r11d, ecx
    r11 = t260;

    // 0x14213471a: sete r14b
    r14 = t261;

    // 0x14213471e: and r14d, ecx
    r14 = t262;

    // 0x142134721: or r14d, r15d
    r14 = t263;

    // 0x142134728: seta cl
    rcx = t264;

    // 0x14213472b: add edi, edx
    rdi = t265;

    // 0x14213472d: neg edi
    rdi = t266;

    // 0x142134737: sete sil
    rsi = t267;

    // 0x14213473b: and esi, edx
    rsi = t268;

    // 0x14213473d: or esi, ecx
    rsi = t269;

    // 0x14213473f: add esi, r13d
    rsi = t270;

    // 0x142134742: add r12d, r10d
    r12 = t271;

    // 0x142134745: add r12d, r14d
    r12 = t272;

    // 0x142134748: sub r12d, esi
    r12 = t273;

    // 0x14213474b: shl r12, 0x2c
    r12 = t274;

    // 0x142134759: and r9, rax
    r9 = t275;

    // 0x14213475c: sub r9, r8
    r9 = t276;

    // 0x14213475f: add r9, r12
    r9 = t277;

    // 0x142134762: mov rbx, qword ptr [rbp - 0x80]
    rbx = v19299;

    // 0x14213476a: mov r12, qword ptr [rbp - 0x58]
    r12 = v19750;

    // 0x14213476e: mov rcx, r12
    rcx = v21486;

    // 0x142134771: mov r14, qword ptr [rbp - 0x40]
    r14 = v19646;

    // 0x142134775: or rcx, r14
    rcx = v21490;

    // 0x142134782: mov rdi, qword ptr [rbp - 0x78]
    rdi = v19522;

    // 0x142134786: imul rsi, rdi
    rsi = t278;

    // 0x14213478a: sub rsi, r8
    rsi = t279;

    // 0x14213478d: sub rsi, r9
    rsi = v21507;

    // 0x142134794: mov rcx, qword ptr [rbp - 0x20]
    rcx = v17084;

    // 0x14213479e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v19606;

    // 0x1421347b3: sub rdx, r8
    rdx = t280;

    // 0x1421347b6: mov rcx, rdi
    rcx = v21501;

    // 0x1421347b9: sub rcx, r8
    rcx = t281;

    // 0x1421347bc: sub r15, r8
    r15 = t280;

    // 0x1421347bf: lea rax, [r8 + r9]
    rax = v21043;

    // 0x1421347c3: sub rdx, r9
    rdx = v21559;

    // 0x1421347c6: sub rcx, r9
    rcx = v21569;

    // 0x1421347c9: sub r15, r9
    r15 = v21577;

    // 0x1421347cc: add rax, rsi
    rax = v21585;

    // 0x1421347cf: sub rdx, rsi
    rdx = v21587;

    // 0x1421347d2: sub rcx, rsi
    rcx = v21595;

    // 0x1421347d5: sub r15, rsi
    r15 = v21603;

    // 0x1421347dd: add rax, rdx
    rax = v21611;

    // 0x1421347e0: sub rcx, rdx
    rcx = v21627;

    // 0x1421347e3: sub r15, rdx
    r15 = v21635;

    // 0x1421347eb: add rax, rcx
    rax = v21647;

    // 0x1421347ee: sub r15, rcx
    r15 = v21663;

    // 0x1421347f6: add r15, rax
    r15 = v21675;

    // 0x142134803: mov rsi, qword ptr [rbp - 0x88]
    rsi = v19535;

    // 0x14213480a: imul rax, rsi
    rax = t282;

    // 0x14213480e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v19211;

    // 0x142134812: imul rcx, rsi
    rcx = v21705;

    // 0x142134820: imul rdx, rcx
    rdx = t283;

    // 0x142134824: add rdx, rax
    rdx = t284;

    // 0x142134831: imul rdi, rcx
    rdi = t285;

    // 0x142134835: or r14, rbx
    r14 = v21480;

    // 0x142134846: mov rcx, rsi
    rcx = v21705;

    // 0x142134849: imul rax, rsi
    rax = t286;

    // 0x14213484d: add rax, rdi
    rax = t287;

    // 0x14213485e: imul rsi, rcx
    rsi = t288;

    // 0x142134862: mov r8, rcx
    r8 = v21757;

    // 0x142134865: mov rcx, rdi
    rcx = v21733;

    // 0x142134868: sub rcx, rax
    rcx = v21783;

    // 0x14213486b: add rcx, rsi
    rcx = t289;

    // 0x142134872: add rcx, rax
    rcx = v21771;

    // 0x142134875: add rdx, rcx
    rdx = v21723;

    // 0x142134882: mov rsi, r8
    rsi = v21781;

    // 0x142134885: imul rsi, rbx
    rsi = t290;

    // 0x142134889: add rsi, rdi
    rsi = t291;

    // 0x14213488c: mov r9, qword ptr [rbp - 0x60]
    r9 = v19561;

    // 0x142134890: mov eax, r9d
    rax = t292;

    // 0x142134893: and eax, 0x1d1779
    rax = t293;

    // 0x142134898: add eax, eax
    rax = t294;

    // 0x14213489a: neg eax
    rax = t295;

    // 0x14213489c: add eax, r9d
    rax = t296;

    // 0x14213489f: add eax, 0x3d1779
    rax = t297;

    // 0x1421348a4: lea r14d, [r9 + 0x3d1779]
    r14 = t298;

    // 0x1421348b1: and r14d, r8d
    r14 = t299;

    // 0x1421348b4: and eax, r8d
    rax = t300;

    // 0x1421348b7: mov r8, qword ptr [rbp - 0xc8]
    r8 = v21106;

    // 0x1421348be: and r8d, 0x328311
    r8 = t301;

    // 0x1421348cb: seta r9b
    r9 = t302;

    // 0x1421348d9: mov r12, qword ptr [rbp - 0x100]
    r12 = v18584;

    // 0x1421348e0: mov r11, qword ptr [rbp - 0xf0]
    r11 = v18710;

    // 0x1421348f0: mov r11, qword ptr [rbp - 0x70]
    r11 = v20658;

    // 0x1421348f4: adc r11d, 0x394188
    r11 = t303;

    // 0x1421348fb: mov r14d, r11d
    r14 = t303;

    // 0x1421348fe: sub r14d, r8d
    r14 = t304;

    // 0x142134901: sub r14d, r9d
    r14 = t305;

    // 0x142134904: mov r13d, r14d
    r13 = t305;

    // 0x142134907: shl r14, 0x16
    r14 = t306;

    // 0x14213490b: or rax, r14
    rax = t307;

    // 0x142134914: and r13d, r14d
    r13 = t308;

    // 0x142134917: and r11d, r14d
    r11 = t309;

    // 0x14213491a: mov r12, qword ptr [rbp - 0xc0]
    r12 = v21254;

    // 0x142134921: and r12d, 0x58c8d
    r12 = t310;

    // 0x142134928: add r8d, r9d
    r8 = t311;

    // 0x14213492b: neg r8d
    r8 = t312;

    // 0x142134938: sete r14b
    r14 = t313;

    // 0x14213493c: and r14d, r9d
    r14 = t314;

    // 0x142134945: seta r8b
    r8 = t315;

    // 0x142134949: or r8d, r14d
    r8 = t316;

    // 0x14213494c: add r8d, r12d
    r8 = t317;

    // 0x142134953: adc r10d, 0
    r10 = t318;

    // 0x142134957: sub r10d, r8d
    r10 = t319;

    // 0x14213495a: add r10d, 0x2c646
    r10 = t320;

    // 0x142134961: shl r10, 0x2c
    r10 = t321;

    // 0x14213496f: and rax, r8
    rax = t322;

    // 0x142134972: or rax, r10
    rax = t323;

    // 0x142134978: imul rbx, qword ptr [rbp - 0x88]
    rbx = t324;

    // 0x142134980: sub rbx, rcx
    rbx = v22175;

    // 0x142134983: add rbx, rdi
    rbx = t325;

    // 0x142134990: imul rdi, rax
    rdi = t326;

    // 0x142134994: sub rax, rcx
    rax = v22161;

    // 0x142134997: sub rdi, rcx
    rdi = v22197;

    // 0x14213499a: add rax, rsi
    rax = t327;

    // 0x14213499d: add rdi, rsi
    rdi = t328;

    // 0x1421349a0: mov r13, qword ptr [rbp - 0x30]
    r13 = v19967;

    // 0x1421349a8: add rdx, rax
    rdx = v21813;

    // 0x1421349ab: sub rbx, rax
    rbx = v22187;

    // 0x1421349ae: sub rdi, rax
    rdi = v22225;

    // 0x1421349b1: mov r12, qword ptr [rbp - 0x28]
    r12 = v20124;

    // 0x1421349b9: add rdx, rbx
    rdx = v22239;

    // 0x1421349bc: sub rdi, rbx
    rdi = v22255;

    // 0x1421349bf: mov r14, qword ptr [rbp - 8]
    r14 = v20386;

    // 0x1421349c7: add rdi, rdx
    rdi = v22269;

    // 0x1421349d4: mov r10, qword ptr [rbp - 0xe8]
    r10 = v19152;

    // 0x1421349db: imul rcx, r10
    rcx = t329;

    // 0x1421349df: mov rdx, qword ptr [rbp - 0x10]
    rdx = v19211;

    // 0x1421349e3: imul rdx, r10
    rdx = v22301;

    // 0x1421349f1: imul rax, rdx
    rax = t330;

    // 0x1421349f5: add rax, rcx
    rax = t331;

    // 0x142134a02: imul rcx, rdx
    rcx = t332;

    // 0x142134a10: imul rdx, r10
    rdx = t333;

    // 0x142134a14: add rdx, rcx
    rdx = t334;

    // 0x142134a17: mov rbx, qword ptr [rbp - 0x20]
    rbx = v21737;

    // 0x142134a1f: add rax, rdx
    rax = v22319;

    // 0x142134a22: sub rcx, rdx
    rcx = v22329;

    // 0x142134a25: mov r11, qword ptr [rbp - 0x48]
    r11 = v19606;

    // 0x142134a29: mov rdx, r11
    rdx = v22369;

    // 0x142134a43: or r11, rdx
    r11 = v22420;

    // 0x142134a50: imul r8, r10
    r8 = t335;

    // 0x142134a5e: mov r9, r10
    r9 = v22301;

    // 0x142134a61: imul r9, rsi
    r9 = t336;

    // 0x142134a68: imul rsi, r10
    rsi = t337;

    // 0x142134a6c: add r8, rcx
    r8 = t338;

    // 0x142134a6f: add r9, rcx
    r9 = t339;

    // 0x142134a72: add rsi, rcx
    rsi = t340;

    // 0x142134a83: lea rcx, [r9 + r11]
    rcx = v22467;

    // 0x142134a87: add rdx, r9
    rdx = v22467;

    // 0x142134a8a: mov r11, qword ptr [rbp - 0x58]
    r11 = v19750;

    // 0x142134a92: add rax, r8
    rax = v22353;

    // 0x142134a95: sub rcx, r8
    rcx = v22489;

    // 0x142134a98: sub rsi, r8
    rsi = v22475;

    // 0x142134a9b: sub rdx, r8
    rdx = v22491;

    // 0x142134aa2: add rax, rcx
    rax = v22505;

    // 0x142134aa5: sub rsi, rcx
    rsi = v22521;

    // 0x142134aa8: sub rdx, rcx
    rdx = v22529;

    // 0x142134aaf: add rax, rsi
    rax = v22541;

    // 0x142134ab2: sub rdx, rsi
    rdx = v22557;

    // 0x142134ab9: add rdx, rax
    rdx = v22569;

    // 0x142134abc: mov r10, rbx
    r10 = v22347;

    // 0x142134abf: mov rax, rbx
    rax = v22347;

    // 0x142134ac2: mov r9, qword ptr [rbp - 0x68]
    r9 = v17116;

    // 0x142134ad8: add rcx, qword ptr [rbp - 0x118]
    rcx = v18810;

    // 0x142134afb: add rax, rsi
    rax = v22623;

    // 0x142134b02: mov rbx, r11
    rbx = v22499;

    // 0x142134b05: add rcx, rax
    rcx = v22641;

    // 0x142134b08: sub rsi, rax
    rsi = v22623;

    // 0x142134b27: add r8, rsi
    r8 = v22655;

    // 0x142134b2a: add rax, rsi
    rax = v22655;

    // 0x142134b2d: mov rsi, r12
    rsi = v22263;

    // 0x142134b30: or rsi, r13
    rsi = v22233;

    // 0x142134b37: add rcx, r8
    rcx = v22700;

    // 0x142134b3a: sub rax, r8
    rax = v22683;

    // 0x142134b41: add rax, rcx
    rax = v22704;

    // 0x142134b4e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v19574;

    // 0x142134b59: mov r9, r10
    r9 = v22597;

    // 0x142134b5c: mov r11, r10
    r11 = v22597;

    // 0x142134b5f: or r9, rbx
    r9 = v22645;

    // 0x142134b62: mov r12, rbx
    r12 = v22645;

    // 0x142134b69: mov rbx, rcx
    rbx = v22734;

    // 0x142134b7a: add rcx, r8
    rcx = v22736;

    // 0x142134b99: add r9, r10
    r9 = v22775;

    // 0x142134bae: add r8, r10
    r8 = v22775;

    // 0x142134bb1: add rcx, r9
    rcx = v22793;

    // 0x142134bb4: sub r8, r9
    r8 = v22803;

    // 0x142134bbb: add r8, rcx
    r8 = v22811;

    // 0x142134bcc: mov r9, qword ptr [rbp - 0xa0]
    r9 = v17879;

    // 0x142134bd9: mov r10, qword ptr [rbp - 0x120]
    r10 = v19107;

    // 0x142134be7: mov r10, qword ptr [rbp - 0x90]
    r10 = v17067;

    // 0x142134bee: mov r13, qword ptr [rbp - 0xd8]
    r13 = v20515;

    // 0x142134c18: mov rax, qword ptr [rbp - 0x130]
    rax = v19034;

    // 0x142134c21: mov r8, qword ptr [rbp - 0x148]
    r8 = v17951;

    // 0x142134c28: or r8, qword ptr [rbp - 0x150]
    r8 = v17862;

    // 0x142134c2f: or r8, qword ptr [rbp - 0x140]
    r8 = v18062;

    // 0x142134c36: or r8, rax
    r8 = v22939;

    // 0x142134c39: or r8, r11
    r8 = v22742;

    // 0x142134c3c: mov rdi, r9
    rdi = v22843;

    // 0x142134c4d: mov rax, r8
    rax = v22978;

    // 0x142134c54: add rax, rsi
    rax = v22845;

    // 0x142134c69: add rcx, r8
    rcx = v22998;

    // 0x142134c70: add rax, rcx
    rax = v23016;

    // 0x142134c73: sub r8, rcx
    r8 = v22998;

    // 0x142134c7e: add rcx, qword ptr [rbp - 0x50]
    rcx = v19621;

    // 0x142134c86: add rcx, r8
    rcx = v23028;

    // 0x142134c89: add rdi, r8
    rdi = v23028;

    // 0x142134c8c: mov rdx, rcx
    rdx = v23054;

    // 0x142134c8f: mov r11, qword ptr [rbp - 0x30]
    r11 = v19967;

    // 0x142134c97: add rax, rdx
    rax = v23074;

    // 0x142134c9a: sub rdi, rdx
    rdi = v23062;

    // 0x142134c9d: sub rcx, rdx
    rcx = v23054;

    // 0x142134ca0: mov rdx, rdi
    rdx = v23086;

    // 0x142134ca3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v20124;

    // 0x142134cab: add rax, rdx
    rax = v23106;

    // 0x142134cae: sub rcx, rdx
    rcx = v23094;

    // 0x142134cb5: add rcx, rax
    rcx = v23110;

    // 0x142134cbf: mov rsi, qword ptr [rbp - 0x138]
    rsi = v18780;

    // 0x142134cc6: mov rcx, qword ptr [rbp - 0x110]
    rcx = v19819;

    // 0x142134ce1: lea rcx, [rsi + rax]
    rcx = v23149;

    // 0x142134ce5: mov rdi, qword ptr [rbp - 0x108]
    rdi = v19920;

    // 0x142134cfc: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v20415;

    // 0x142134d0a: sub rdi, rdx
    rdi = v23199;

    // 0x142134d21: add rsi, rax
    rsi = v23229;

    // 0x142134d24: add rsi, rdx
    rsi = v23237;

    // 0x142134d38: add rax, rcx
    rax = v23255;

    // 0x142134d4c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v19211;

    // 0x142134d50: imul rax, rcx
    rax = v23286;

    // 0x142134d5e: imul rdx, rcx
    rdx = v23294;

    // 0x142134d74: sub rdx, rcx
    rdx = v23296;

    // 0x142134d84: imul rsi, qword ptr [rbp - 0x40]
    rsi = 0x0;

    // 0x142134d89: sub rdx, rsi
    rdx = v23314;

    // 0x142134d99: imul rdi, r12
    rdi = 0x0;

    // 0x142134d9d: sub rdx, rdi
    rdx = v23336;

    // 0x142134dad: imul r8, r11
    r8 = 0x0;

    // 0x142134db1: sub rdx, r8
    rdx = v23358;

    // 0x142134dc1: imul r9, rbx
    r9 = 0x0;

    // 0x142134dc5: sub rdx, r9
    rdx = v23380;

    // 0x142134dc8: movabs r11, 0xbcd35e5ff6d83c26
    r11 = 0xbcd35e5ff6d83c26;

    // 0x142134ddc: imul rdx, r14
    rdx = 0x0;

    // 0x142134de7: add rax, rcx
    rax = v23432;

    // 0x142134dea: add rax, rsi
    rax = v23440;

    // 0x142134ded: add rax, rdi
    rax = v23448;

    // 0x142134df0: add rax, r8
    rax = v23456;

    // 0x142134df3: add rax, r9
    rax = v23464;

    // 0x142134df6: add rax, rdx
    rax = v23472;

    // 0x142134e06: add rcx, r13
    rcx = 0x14043b4de;

    // 0x142134e09: mov r12, r10
    r12 = v22865;

    // 0x142134e13: pop rbp
    rbp = v17040;
    rsp = 0x7fff001fee38;

    // 0x1403d73ff: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x74;
    *(uint64_t*)0x7fff001fee38 = 0x1403d7404;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t341;
    *(uint8_t*)0x7fff001fee4e = t342;
    *(uint8_t*)0x7fff001fee4d = t343;
    *(uint8_t*)0x7fff001fee4c = t344;
    *(uint8_t*)0x7fff001fee4b = t345;
    *(uint8_t*)0x7fff001fee4a = t346;
    *(uint8_t*)0x7fff001fee49 = t347;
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
    *(uint8_t*)0x7fff001fee77 = t348;
    *(uint8_t*)0x7fff001fee76 = t349;
    *(uint8_t*)0x7fff001fee75 = t350;
    *(uint8_t*)0x7fff001fee74 = t351;
    *(uint8_t*)0x7fff001fee73 = t352;
    *(uint8_t*)0x7fff001fee72 = t353;
    *(uint8_t*)0x7fff001fee71 = t354;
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
    *(uint8_t*)0x7fff001fee97 = t355;
    *(uint8_t*)0x7fff001fee96 = t356;
    *(uint8_t*)0x7fff001fee95 = t357;
    *(uint8_t*)0x7fff001fee94 = t358;
    *(uint8_t*)0x7fff001fee93 = t359;
    *(uint8_t*)0x7fff001fee92 = t360;
    *(uint8_t*)0x7fff001fee91 = t361;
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
    *(uint8_t*)0x7fff001feecf = t362;
    *(uint8_t*)0x7fff001feece = t363;
    *(uint8_t*)0x7fff001feecd = t364;
    *(uint8_t*)0x7fff001feecc = t365;
    *(uint8_t*)0x7fff001feecb = t366;
    *(uint8_t*)0x7fff001feeca = t367;
    *(uint8_t*)0x7fff001feec9 = t368;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t369;
    *(uint8_t*)0x7fff001fee26 = t370;
    *(uint8_t*)0x7fff001fee25 = t371;
    *(uint8_t*)0x7fff001fee24 = t372;
    *(uint8_t*)0x7fff001fee23 = t373;
    *(uint8_t*)0x7fff001fee22 = t374;
    *(uint8_t*)0x7fff001fee21 = t375;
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
    *(uint8_t*)0x7fff001fef2f = t376;
    *(uint8_t*)0x7fff001fef2e = t377;
    *(uint8_t*)0x7fff001fef2d = t378;
    *(uint8_t*)0x7fff001fef2c = t379;
    *(uint8_t*)0x7fff001fef2b = t380;
    *(uint8_t*)0x7fff001fef2a = t381;
    *(uint8_t*)0x7fff001fef29 = t382;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t383;
    *(uint8_t*)0x7fff001fef3e = t384;
    *(uint8_t*)0x7fff001fef3d = t385;
    *(uint8_t*)0x7fff001fef3c = t386;
    *(uint8_t*)0x7fff001fef3b = t387;
    *(uint8_t*)0x7fff001fef3a = t388;
    *(uint8_t*)0x7fff001fef39 = t389;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t390;
    *(uint8_t*)0x7fff001fef46 = t391;
    *(uint8_t*)0x7fff001fef45 = t392;
    *(uint8_t*)0x7fff001fef44 = t393;
    *(uint8_t*)0x7fff001fef43 = t394;
    *(uint8_t*)0x7fff001fef42 = t395;
    *(uint8_t*)0x7fff001fef41 = t396;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t397;
    *(uint8_t*)0x7fff001fef66 = t398;
    *(uint8_t*)0x7fff001fef65 = t399;
    *(uint8_t*)0x7fff001fef64 = t400;
    *(uint8_t*)0x7fff001fef63 = t401;
    *(uint8_t*)0x7fff001fef62 = t402;
    *(uint8_t*)0x7fff001fef61 = t403;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t404;
    *(uint8_t*)0x7fff001fef96 = t405;
    *(uint8_t*)0x7fff001fef95 = t406;
    *(uint8_t*)0x7fff001fef94 = t407;
    *(uint8_t*)0x7fff001fef93 = t408;
    *(uint8_t*)0x7fff001fef92 = t409;
    *(uint8_t*)0x7fff001fef91 = t410;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t411;
    *(uint8_t*)0x7fff001fef9e = t412;
    *(uint8_t*)0x7fff001fef9d = t413;
    *(uint8_t*)0x7fff001fef9c = t414;
    *(uint8_t*)0x7fff001fef9b = t415;
    *(uint8_t*)0x7fff001fef9a = t416;
    *(uint8_t*)0x7fff001fef99 = t417;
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
    *(uint8_t*)0x7fff001fefb7 = t418;
    *(uint8_t*)0x7fff001fefb6 = t419;
    *(uint8_t*)0x7fff001fefb5 = t420;
    *(uint8_t*)0x7fff001fefb4 = t421;
    *(uint8_t*)0x7fff001fefb3 = t422;
    *(uint8_t*)0x7fff001fefb2 = t423;
    *(uint8_t*)0x7fff001fefb1 = t424;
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

    // 0x1403d740e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401817a8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401817b6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401817cb: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1405bc614: push rbp
    *(uint8_t*)0x7fff001fee37 = t397;
    *(uint8_t*)0x7fff001fee36 = t398;
    *(uint8_t*)0x7fff001fee35 = t399;
    *(uint8_t*)0x7fff001fee34 = t400;
    *(uint8_t*)0x7fff001fee33 = t401;
    *(uint8_t*)0x7fff001fee32 = t402;
    *(uint8_t*)0x7fff001fee31 = t403;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1405bc61f: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xee;
    *(uint64_t*)0x7fff001fec70 = v2673;

    // 0x1405bc636: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v2818;

    // 0x1405bc658: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2842;

    // 0x1405bc67c: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v2886;

    // 0x1405bc697: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x89b5ca9cddd84382;

    // 0x1405bc69e: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2928;

    // 0x1405bc6a9: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2816;

    // 0x1405bc6bc: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2974;

    // 0x1405bc6d0: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3003;

    // 0x1405bc6e8: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v3044;

    // 0x1405bc6f4: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t425;
    *(uint8_t*)0x7fff001feca6 = t426;
    *(uint8_t*)0x7fff001feca5 = t427;
    *(uint8_t*)0x7fff001feca4 = t428;
    *(uint8_t*)0x7fff001feca3 = t429;
    *(uint8_t*)0x7fff001feca2 = t430;
    *(uint8_t*)0x7fff001feca1 = t431;
    *(uint64_t*)0x7fff001feca0 = v3057;

    // 0x1405bc700: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t432;
    *(uint8_t*)0x7fff001fec8e = t433;
    *(uint8_t*)0x7fff001fec8d = t434;
    *(uint8_t*)0x7fff001fec8c = t435;
    *(uint8_t*)0x7fff001fec8b = t436;
    *(uint8_t*)0x7fff001fec8a = t437;
    *(uint8_t*)0x7fff001fec89 = t438;
    *(uint64_t*)0x7fff001fec88 = v3070;

    // 0x1405bc70c: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x60;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x4;
    *(uint64_t*)0x7fff001fec90 = v3083;

    // 0x1405bc71b: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t439;
    *(uint8_t*)0x7fff001fec9e = t440;
    *(uint8_t*)0x7fff001fec9d = t441;
    *(uint8_t*)0x7fff001fec9c = t442;
    *(uint8_t*)0x7fff001fec9b = t443;
    *(uint8_t*)0x7fff001fec9a = t444;
    *(uint8_t*)0x7fff001fec99 = t445;
    *(uint64_t*)0x7fff001fec98 = v3096;

    // 0x1405bc72a: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v3109;

    // 0x1405bc739: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = t446;
    *(uint8_t*)0x7fff001fec4e = t447;
    *(uint8_t*)0x7fff001fec4d = t448;
    *(uint8_t*)0x7fff001fec4c = t449;
    *(uint8_t*)0x7fff001fec4b = t450;
    *(uint8_t*)0x7fff001fec4a = t451;
    *(uint8_t*)0x7fff001fec49 = t452;
    *(uint64_t*)0x7fff001fec48 = v3122;

    // 0x1405bc748: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t453;
    *(uint8_t*)0x7fff001fecb6 = t454;
    *(uint8_t*)0x7fff001fecb5 = t455;
    *(uint8_t*)0x7fff001fecb4 = t456;
    *(uint8_t*)0x7fff001fecb3 = t457;
    *(uint8_t*)0x7fff001fecb2 = t458;
    *(uint8_t*)0x7fff001fecb1 = t459;
    *(uint64_t*)0x7fff001fecb0 = v3135;

    // 0x1405bc757: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = t460;
    *(uint8_t*)0x7fff001fec3e = t461;
    *(uint8_t*)0x7fff001fec3d = t462;
    *(uint8_t*)0x7fff001fec3c = t463;
    *(uint8_t*)0x7fff001fec3b = t464;
    *(uint8_t*)0x7fff001fec3a = t465;
    *(uint8_t*)0x7fff001fec39 = t466;
    *(uint64_t*)0x7fff001fec38 = v3148;

    // 0x1405bc766: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3161;

    // 0x1405bc775: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3174;

    // 0x1405bc784: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t467;
    *(uint8_t*)0x7fff001fec26 = t468;
    *(uint8_t*)0x7fff001fec25 = t469;
    *(uint8_t*)0x7fff001fec24 = t470;
    *(uint8_t*)0x7fff001fec23 = t471;
    *(uint8_t*)0x7fff001fec22 = t472;
    *(uint8_t*)0x7fff001fec21 = t473;
    *(uint64_t*)0x7fff001fec20 = v3187;

    // 0x1405bc793: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v3200;

    // 0x1405bc80f: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2874;

    // 0x1405bc823: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v3355;

    // 0x1405bc83c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bc857: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3261;

    // 0x1405bc880: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3381;

    // 0x1405bc890: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bc8c4: mov dword ptr [rbp - 0x12c], ebx
    *(uint32_t*)0x7fff001fed04 = 0x1;

    // 0x1405bc8e0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bc8e7: mov dword ptr [rbp - 0x128], esi
    *(uint32_t*)0x7fff001fed08 = 0x1;

    // 0x1405bc900: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3623;

    // 0x1405bc91e: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3656;

    // 0x1405bc926: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3679;

    // 0x1405bc953: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3738;

    // 0x1405bc967: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x1405bc981: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v3785;

    // 0x1405bc98e: mov qword ptr [rbp - 0xe8], r14
    *(uint64_t*)0x7fff001fed48 = v2964;

    // 0x1405bc99e: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3827;

    // 0x1405bc9b2: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v3858;

    // 0x1405bc9bf: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3708;

    // 0x1405bca14: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bca85: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x74;
    *(uint8_t*)0x7fff001fec5e = 0xdd;
    *(uint8_t*)0x7fff001fec5d = 0xd;
    *(uint8_t*)0x7fff001fec5c = 0x64;
    *(uint8_t*)0x7fff001fec5b = 0xff;
    *(uint8_t*)0x7fff001fec5a = 0x14;
    *(uint8_t*)0x7fff001fec59 = 0x59;
    *(uint64_t*)0x7fff001fec58 = v4082;

    // 0x1405bca99: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v3975;

    // 0x1405bcaf4: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x30;
    *(uint8_t*)0x7fff001fec56 = 0x8b;
    *(uint8_t*)0x7fff001fec55 = 0x8c;
    *(uint8_t*)0x7fff001fec54 = 0xde;
    *(uint8_t*)0x7fff001fec53 = 0xf1;
    *(uint8_t*)0x7fff001fec52 = 0x21;
    *(uint8_t*)0x7fff001fec51 = 0x88;
    *(uint64_t*)0x7fff001fec50 = v4213;

    // 0x1405bcb12: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x9f;
    *(uint8_t*)0x7fff001fec66 = 0xf7;
    *(uint8_t*)0x7fff001fec65 = 0xb;
    *(uint8_t*)0x7fff001fec64 = 0x29;
    *(uint8_t*)0x7fff001fec63 = 0x7e;
    *(uint8_t*)0x7fff001fec62 = 0x16;
    *(uint8_t*)0x7fff001fec61 = 0x8d;
    *(uint64_t*)0x7fff001fec60 = v4251;

    // 0x1405bcb20: mov dword ptr [rbp - 0x124], ebx
    *(uint32_t*)0x7fff001fed0c = 0x3fffffff;

    // 0x1405bcb38: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4313;

    // 0x1405bcb42: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v4328;

    // 0x1405bcb67: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v4396;

    // 0x1405bcb9e: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4443;

    // 0x1405bcbbe: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4458;

    // 0x1405bcbe6: cmp di, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bcbef: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bcbf7: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4540;

    // 0x1405bcc2c: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bcc37: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bcc48: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bcc54: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bccfe: cmp bx, cx
    *(bytes<0>*)<sym> = 0x3027;

    // 0x1405bcd3b: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x4c36;

    // 0x1405bcd4e: mov dword ptr [rbp - 0x68], edx
    *(uint32_t*)0x7fff001fedc8 = 0x6055027;

    // 0x1405bcd5f: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v5104;

    // 0x1405bcd76: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x2000;

    // 0x1405bcd7d: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v5171;

    // 0x1405bcd86: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x4000;

    // 0x1405bcd9c: cmp cx, r15w
    *(bytes<0>*)<sym> = 0x1813;

    // 0x1405bcdac: cmp ax, r12w
    *(bytes<0>*)<sym> = 0x4c36;

    // 0x1405bce17: and dword ptr [rbp - 0x10], r9d
    *(uint32_t*)0x7fff001fee20 = 0x6f87;

    // 0x1405bce21: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v5450;

    // 0x1405bce2e: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v5477;

    // 0x1405bce41: cmp word ptr [rbp - 0x58], r14w
    *(bytes<0>*)<sym> = 0x4060;

    // 0x1405bce49: mov dword ptr [rbp - 0xa8], edx
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1405bce8b: cmp dx, cx
    *(bytes<0>*)<sym> = 0x33f6;

    // 0x1405bce9c: test r12d, 0x7fff
    *(bytes<0>*)<sym> = 0x4c0a;

    // 0x1405bcead: mov dword ptr [rbp - 0x3c], r10d
    *(uint32_t*)0x7fff001fedf4 = 0x3f;

    // 0x1405bceb1: cmp r10w, cx
    *(bytes<0>*)<sym> = 0xe7ff;

    // 0x1405bceb8: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x67ff;

    // 0x1405bcf22: cmp ax, r14w
    *(bytes<0>*)<sym> = 0x5fc0;

    // 0x1405bcf53: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x3c00;

    // 0x1405bcfc2: test bx, bx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1405bcfd5: cmp word ptr [rbp - 0x3c], cx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1405bcfe2: test si, si
    *(bytes<0>*)<sym> = 0x1;

    // 0x1405bcfec: cmp dx, cx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1405bd011: cmp r11w, dx
    *(bytes<0>*)<sym> = 0x3e1c;

    // 0x1405bd018: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x38;

    // 0x1405bd07e: cmp di, si
    *(bytes<0>*)<sym> = 0xce25;

    // 0x1405bd0a6: cmp si, r8w
    *(bytes<0>*)<sym> = 0xf6d7;

    // 0x1405bd0f4: cmp si, cx
    *(bytes<0>*)<sym> = 0x718;

    // 0x1405bd12d: cmp rcx, rdi
    *(bytes<0>*)<sym> = v6624;

    // 0x1405bd181: cmp r8b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bd18c: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x1f;

    // 0x1405bd1bd: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v6790;

    // 0x1405bd1dd: cmp r8b, r14b
    *(bytes<0>*)<sym> = 0x7;

    // 0x1405bd1e7: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bd235: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bd241: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bd255: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bd25a: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bd2a6: cmp dx, 1
    *(bytes<0>*)<sym> = 0x4cc7;

    // 0x1405bd2bb: cmp cx, 1
    *(bytes<0>*)<sym> = 0x5fd7;

    // 0x1405bd2cb: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v7280;

    // 0x1405bd2d2: mov dword ptr [r8 + rdi], esi
    *(uint32_t*)0x7fff001fece8 = 0xcb8c4cc8;

    // 0x1405bd2f7: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v7333;

    // 0x1405bd31c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7374;

    // 0x1405bd3fd: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v7501;

    // 0x1405bd433: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v7597;

    // 0x1405bd4ad: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdb6ce8d52f498df7;

    // 0x1405bd4ba: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7834;

    // 0x1405bd4c1: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v7852;

    // 0x1405bd4e6: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v7912;

    // 0x1405bd50e: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v7950;

    // 0x1405bd57e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x74fa3107a9413d1e;

    // 0x1405bd5c2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf4268a5d41840255;

    // 0x1405bd606: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8f30e2c8eb82c87e;

    // 0x1405bd67d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x34dc178e60fa33ce;

    // 0x1405bd6c2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb411a4622778a7e;

    // 0x1405bd70b: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x932882c61d97e8b9;

    // 0x1405bd71f: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v8546;

    // 0x1405bd72f: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1405bd734: cmp dl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1405bd7ce: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8787;

    // 0x1405bd7df: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v8824;

    // 0x1405bd802: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bd809: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8877;

    // 0x1405bd81b: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v8630;

    // 0x1405bd85d: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v8974;

    // 0x1405bd8a4: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v9054;

    // 0x1405bd91b: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v9194;

    // 0x1405bd933: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bd975: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bd9b7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bd9fd: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v9456;

    // 0x1405bda06: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v9469;

    // 0x1405bda2d: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v9507;

    // 0x1405bda41: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v9526;

    // 0x1405bda91: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x3b;
    *(uint8_t*)0x7fff001fecce = 0x73;
    *(uint8_t*)0x7fff001feccd = 0xe0;
    *(uint8_t*)0x7fff001feccc = 0x8f;
    *(uint8_t*)0x7fff001feccb = 0xb2;
    *(uint8_t*)0x7fff001fecca = 0x6e;
    *(uint8_t*)0x7fff001fecc9 = 0x6d;
    *(uint64_t*)0x7fff001fecc8 = v9623;

    // 0x1405bda9b: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v9619;

    // 0x1405bdaba: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v9679;

    // 0x1405bdb88: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v9923;

    // 0x1405bdb95: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v9952;

    // 0x1405bdbdd: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v10039;

    // 0x1405bdc0e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v10099;

    // 0x1405bdc1f: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v10135;

    // 0x1405bdc49: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v10202;

    // 0x1405bdd1e: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v10441;

    // 0x1405bdd6d: cmp r14, rax
    *(bytes<0>*)<sym> = t474;

    // 0x1405bdda0: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v10595;

    // 0x1405bde02: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v10751;

    // 0x1405bde3a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t475;
    *(uint8_t*)0x7fff001fedee = t476;
    *(uint8_t*)0x7fff001feded = t477;
    *(uint8_t*)0x7fff001fedec = t478;
    *(uint8_t*)0x7fff001fedeb = t479;
    *(uint8_t*)0x7fff001fedea = t480;
    *(uint8_t*)0x7fff001fede9 = t481;
    *(uint64_t*)0x7fff001fede8 = v10812;

    // 0x1405bde58: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v10847;

    // 0x1405bdee3: and eax, r8d
    *(bytes<0>*)<sym> = t482;

    // 0x1405bdf28: cmp rbx, rcx
    *(bytes<0>*)<sym> = t483;

    // 0x1405bdf2b: adc esi, r12d
    *(bytes<0>*)<sym> = t484;

    // 0x1405bdf31: cmp rbx, r9
    *(bytes<0>*)<sym> = t485;

    // 0x1405bdf34: sbb esi, eax
    *(bytes<0>*)<sym> = t486;

    // 0x1405bdfa5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11214;

    // 0x1405bdfac: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t487;
    *(uint8_t*)0x7fff001fedb6 = t488;
    *(uint8_t*)0x7fff001fedb5 = t489;
    *(uint8_t*)0x7fff001fedb4 = t490;
    *(uint8_t*)0x7fff001fedb3 = t491;
    *(uint8_t*)0x7fff001fedb2 = t492;
    *(uint8_t*)0x7fff001fedb1 = t493;
    *(uint64_t*)0x7fff001fedb0 = v11334;

    // 0x1405be0bd: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1405be0db: mov qword ptr [rax + r9], r10
    *(uint64_t*)0x7fff001fece8 = v11663;

    // 0x1405be0df: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1405be19a: cmp cl, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1405be1eb: cmp rax, rcx
    *(bytes<0>*)<sym> = v11987;

    // 0x1405be3db: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t494;
    *(uint8_t*)0x7fff001fed1e = t495;
    *(uint8_t*)0x7fff001fed1d = t496;
    *(uint8_t*)0x7fff001fed1c = t497;
    *(uint8_t*)0x7fff001fed1b = t498;
    *(uint8_t*)0x7fff001fed1a = t499;
    *(uint8_t*)0x7fff001fed19 = t500;
    *(uint64_t*)0x7fff001fed18 = v12640;

    // 0x1405be48a: cmp r9, rsi
    *(bytes<0>*)<sym> = v12806;

    // 0x1405be49d: cmp rsi, rdx
    *(bytes<0>*)<sym> = v12808;

    // 0x1405be5b3: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fee40 = v13196;

    // 0x1405be5bb: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t501;
    *(uint8_t*)0x7fff001fee4e = t502;
    *(uint8_t*)0x7fff001fee4d = t503;
    *(uint8_t*)0x7fff001fee4c = t504;
    *(uint8_t*)0x7fff001fee4b = t505;
    *(uint8_t*)0x7fff001fee4a = t506;
    *(uint8_t*)0x7fff001fee49 = t507;
    *(uint64_t*)0x7fff001fee48 = v13209;

    // 0x1405be5c0: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t508;
    *(uint8_t*)0x7fff001fee76 = t509;
    *(uint8_t*)0x7fff001fee75 = t510;
    *(uint8_t*)0x7fff001fee74 = t511;
    *(uint8_t*)0x7fff001fee73 = t512;
    *(uint8_t*)0x7fff001fee72 = t513;
    *(uint8_t*)0x7fff001fee71 = t514;
    *(uint64_t*)0x7fff001fee70 = v11568;

    // 0x1405be5c5: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t515;
    *(uint8_t*)0x7fff001fef2e = t516;
    *(uint8_t*)0x7fff001fef2d = t517;
    *(uint8_t*)0x7fff001fef2c = t518;
    *(uint8_t*)0x7fff001fef2b = t519;
    *(uint8_t*)0x7fff001fef2a = t520;
    *(uint8_t*)0x7fff001fef29 = t521;
    *(uint64_t*)0x7fff001fef28 = v12336;

    // 0x1405be5cd: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v12616;

    // 0x1405be5dc: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t522;
    *(uint8_t*)0x7fff001fef46 = t523;
    *(uint8_t*)0x7fff001fef45 = t524;
    *(uint8_t*)0x7fff001fef44 = t525;
    *(uint8_t*)0x7fff001fef43 = t526;
    *(uint8_t*)0x7fff001fef42 = t527;
    *(uint8_t*)0x7fff001fef41 = t528;
    *(uint64_t*)0x7fff001fef40 = v13255;

    // 0x1405be5e4: mov qword ptr [r12 + 0x108], r8
    *(uint64_t*)0x7fff001fef48 = v12796;

    // 0x1405be5ec: mov qword ptr [r12 + 0x128], r9
    *(uint64_t*)0x7fff001fef68 = v13158;

    // 0x1405be61d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t529;
    *(uint8_t*)0x7fff001fefb6 = t530;
    *(uint8_t*)0x7fff001fefb5 = t531;
    *(uint8_t*)0x7fff001fefb4 = t532;
    *(uint8_t*)0x7fff001fefb3 = t533;
    *(uint8_t*)0x7fff001fefb2 = t534;
    *(uint8_t*)0x7fff001fefb1 = t535;
    *(uint64_t*)0x7fff001fefb0 = v13335;

    // 0x1405be6db: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v13538;

    // 0x14011185f: push rbp
    *(uint8_t*)0x7fff001fee37 = t536;
    *(uint8_t*)0x7fff001fee36 = t537;
    *(uint8_t*)0x7fff001fee35 = t538;
    *(uint8_t*)0x7fff001fee34 = t539;
    *(uint8_t*)0x7fff001fee33 = t540;
    *(uint8_t*)0x7fff001fee32 = t541;
    *(uint8_t*)0x7fff001fee31 = t542;
    *(uint64_t*)0x7fff001fee30 = v13737;

    // 0x140111872: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v13764;

    // 0x14011189a: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xfe89f0f2b4496bd6;

    // 0x1401118c6: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v13839;

    // 0x140111939: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v13970;

    // 0x140111996: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v13910;

    // 0x140111a16: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbd495e41721c1edd;

    // 0x140111a26: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v14235;

    // 0x140111ade: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v14450;

    // 0x140111b06: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t543;
    *(uint8_t*)0x7fff001fed76 = t544;
    *(uint8_t*)0x7fff001fed75 = t545;
    *(uint8_t*)0x7fff001fed74 = t546;
    *(uint8_t*)0x7fff001fed73 = t547;
    *(uint8_t*)0x7fff001fed72 = t548;
    *(uint8_t*)0x7fff001fed71 = t549;
    *(uint64_t*)0x7fff001fed70 = v14368;

    // 0x140111b3e: cmp r10, rcx
    *(bytes<0>*)<sym> = t550;

    // 0x140111b75: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v14632;

    // 0x140111b83: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t551;
    *(uint8_t*)0x7fff001fed6e = t552;
    *(uint8_t*)0x7fff001fed6d = t553;
    *(uint8_t*)0x7fff001fed6c = t554;
    *(uint8_t*)0x7fff001fed6b = t555;
    *(uint8_t*)0x7fff001fed6a = t556;
    *(uint8_t*)0x7fff001fed69 = t557;
    *(uint64_t*)0x7fff001fed68 = v14661;

    // 0x140111bae: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf17147afc448aa9c;

    // 0x140111c7b: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v14939;

    // 0x140111cc4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x663ac7e0f19c79f1;

    // 0x140111cd7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v15046;

    // 0x140111d16: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v14952;

    // 0x140111d2e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v15165;

    // 0x140111d3c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcab566a2a34ca114;

    // 0x140111d42: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v14721;

    // 0x140111e0b: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v15421;

    // 0x140111e5e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x24e8468f575d143d;

    // 0x140111e61: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v15471;

    // 0x140111e6c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t558;
    *(uint8_t*)0x7fff001fee26 = t559;
    *(uint8_t*)0x7fff001fee25 = t560;
    *(uint8_t*)0x7fff001fee24 = t561;
    *(uint8_t*)0x7fff001fee23 = t562;
    *(uint8_t*)0x7fff001fee22 = t563;
    *(uint8_t*)0x7fff001fee21 = t564;
    *(uint64_t*)0x7fff001fee20 = v15546;

    // 0x140111e74: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t565;
    *(uint8_t*)0x7fff001fed96 = t566;
    *(uint8_t*)0x7fff001fed95 = t567;
    *(uint8_t*)0x7fff001fed94 = t568;
    *(uint8_t*)0x7fff001fed93 = t569;
    *(uint8_t*)0x7fff001fed92 = t570;
    *(uint8_t*)0x7fff001fed91 = t571;
    *(uint64_t*)0x7fff001fed90 = v15559;

    // 0x140111e82: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v15572;

    // 0x140111e90: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t572;
    *(uint8_t*)0x7fff001fed9e = t573;
    *(uint8_t*)0x7fff001fed9d = t574;
    *(uint8_t*)0x7fff001fed9c = t575;
    *(uint8_t*)0x7fff001fed9b = t576;
    *(uint8_t*)0x7fff001fed9a = t577;
    *(uint8_t*)0x7fff001fed99 = t578;
    *(uint64_t*)0x7fff001fed98 = v15585;

    // 0x140111e9e: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v15598;

    // 0x140111eb7: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v15615;

    // 0x140111ecf: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v15632;

    // 0x140111ee1: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v15651;

    // 0x140111ef3: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v15668;

    // 0x140111f21: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v15725;

    // 0x140111f4d: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v15544;

    // 0x140111f6b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1b = 0x4d;
    *(uint8_t*)0x7fff001fee1a = 0x3;
    *(uint8_t*)0x7fff001fee19 = 0xed;
    *(uint64_t*)0x7fff001fee18 = v15846;

    // 0x140111f7d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v15871;

    // 0x14011202c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v16063;

    // 0x140112054: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v16120;

    // 0x140112070: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v16155;

    // 0x140112077: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v16170;

    // 0x1401120aa: mov qword ptr [rcx], rax
    *(uint64_t*)0x7fff001fee40 = v16222;

    // 0x1401120ad: mov qword ptr [rcx + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t579;
    *(uint8_t*)0x7fff001fee4e = t580;
    *(uint8_t*)0x7fff001fee4d = t581;
    *(uint8_t*)0x7fff001fee4c = t582;
    *(uint8_t*)0x7fff001fee4b = t583;
    *(uint8_t*)0x7fff001fee4a = t584;
    *(uint8_t*)0x7fff001fee49 = t585;
    *(uint64_t*)0x7fff001fee48 = v16212;

    // 0x140112107: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v16298;

    // 0x14011217f: mov qword ptr [rdx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t586;
    *(uint8_t*)0x7fff001fee76 = t587;
    *(uint8_t*)0x7fff001fee75 = t588;
    *(uint8_t*)0x7fff001fee74 = t589;
    *(uint8_t*)0x7fff001fee73 = t590;
    *(uint8_t*)0x7fff001fee72 = t591;
    *(uint8_t*)0x7fff001fee71 = t592;
    *(uint64_t*)0x7fff001fee70 = v16417;

    // 0x1401121cd: mov qword ptr [rdx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t593;
    *(uint8_t*)0x7fff001fef2e = t594;
    *(uint8_t*)0x7fff001fef2d = t595;
    *(uint8_t*)0x7fff001fef2c = t596;
    *(uint8_t*)0x7fff001fef2b = t597;
    *(uint8_t*)0x7fff001fef2a = t598;
    *(uint8_t*)0x7fff001fef29 = t599;
    *(uint64_t*)0x7fff001fef28 = v16520;

    // 0x140112217: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v16593;

    // 0x14011223f: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v16624;

    // 0x1401122a9: mov qword ptr [r12 + 0x128], r8
    *(uint64_t*)0x7fff001fef68 = v16701;

    // 0x1401122f1: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v16798;

    // 0x140112319: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v16853;

    // 0x140112353: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x46;
    *(uint8_t*)0x7fff001fefe1 = 0xd4;
    *(uint64_t*)0x7fff001fefe0 = v16908;

    // 0x1421339cc: push rbp
    *(uint8_t*)0x7fff001fee37 = t600;
    *(uint8_t*)0x7fff001fee36 = t601;
    *(uint8_t*)0x7fff001fee35 = t602;
    *(uint8_t*)0x7fff001fee34 = t603;
    *(uint8_t*)0x7fff001fee33 = t604;
    *(uint8_t*)0x7fff001fee32 = t605;
    *(uint8_t*)0x7fff001fee31 = t606;
    *(uint64_t*)0x7fff001fee30 = v17040;

    // 0x1421339e2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v17069;

    // 0x142133a02: cmp r8, rax
    *(bytes<0>*)<sym> = 0x46edc415aed73706;

    // 0x142133a09: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v17103;

    // 0x142133a22: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v17084;

    // 0x142133a57: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v17082;

    // 0x142133ad9: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17116;

    // 0x142133b0c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v17263;

    // 0x142133b22: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v17423;

    // 0x142133b74: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142133b98: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v17538;

    // 0x142133c20: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v17067;

    // 0x142133c79: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v17809;

    // 0x142133c81: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v17824;

    // 0x142133c9a: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v17862;

    // 0x142133ce5: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v17951;

    // 0x142133d32: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142133d38: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v18062;

    // 0x142133d56: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeb74fb93f8bd8986;

    // 0x142133d5c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v18105;

    // 0x142133e3e: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v17879;

    // 0x142133e71: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142133e7f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v18433;

    // 0x142133ef3: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x3b;
    *(uint8_t*)0x7fff001fed36 = 0x6f;
    *(uint8_t*)0x7fff001fed35 = 0xa5;
    *(uint8_t*)0x7fff001fed34 = 0xce;
    *(uint8_t*)0x7fff001fed33 = 0xd5;
    *(uint8_t*)0x7fff001fed32 = 0x83;
    *(uint8_t*)0x7fff001fed31 = 0x72;
    *(uint64_t*)0x7fff001fed30 = v18584;

    // 0x142133f69: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x1b;
    *(uint8_t*)0x7fff001fed41 = 0xd;
    *(uint64_t*)0x7fff001fed40 = v18710;

    // 0x142133fa2: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x47;
    *(uint8_t*)0x7fff001fecfe = 0xeb;
    *(uint8_t*)0x7fff001fecfd = 0xb1;
    *(uint8_t*)0x7fff001fecfc = 0x85;
    *(uint8_t*)0x7fff001fecfb = 0xf1;
    *(uint8_t*)0x7fff001fecfa = 0x8f;
    *(uint8_t*)0x7fff001fecf9 = 0x66;
    *(uint64_t*)0x7fff001fecf8 = v18780;

    // 0x142134026: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x13;
    *(uint8_t*)0x7fff001fed0e = 0x77;
    *(uint8_t*)0x7fff001fed0d = 0x1;
    *(uint8_t*)0x7fff001fed0c = 0x4a;
    *(uint8_t*)0x7fff001fed0b = 0xcd;
    *(uint8_t*)0x7fff001fed0a = 0x78;
    *(uint8_t*)0x7fff001fed09 = 0xa3;
    *(uint64_t*)0x7fff001fed08 = v18919;

    // 0x142134037: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v18810;

    // 0x142134082: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v19034;

    // 0x1421340c5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x85;
    *(uint8_t*)0x7fff001fed16 = 0x80;
    *(uint8_t*)0x7fff001fed15 = 0xd7;
    *(uint8_t*)0x7fff001fed14 = 0x5a;
    *(uint8_t*)0x7fff001fed13 = 0xf9;
    *(uint8_t*)0x7fff001fed12 = 0xf9;
    *(uint8_t*)0x7fff001fed11 = 0xb8;
    *(uint64_t*)0x7fff001fed10 = v19107;

    // 0x1421340e8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t607;
    *(uint8_t*)0x7fff001fed4e = t608;
    *(uint8_t*)0x7fff001fed4d = t609;
    *(uint8_t*)0x7fff001fed4c = t610;
    *(uint8_t*)0x7fff001fed4b = t611;
    *(uint8_t*)0x7fff001fed4a = t612;
    *(uint8_t*)0x7fff001fed49 = t613;
    *(uint64_t*)0x7fff001fed48 = v19152;

    // 0x142134125: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v19211;

    // 0x142134169: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v19299;

    // 0x14213418e: cmp rbx, rax
    *(bytes<0>*)<sym> = t614;

    // 0x1421341d3: cmp rbx, rax
    *(bytes<0>*)<sym> = t615;

    // 0x142134213: cmp r14, rax
    *(bytes<0>*)<sym> = t616;

    // 0x142134219: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x67;
    *(uint8_t*)0x7fff001fed9e = 0x6f;
    *(uint8_t*)0x7fff001fed9d = 0x16;
    *(uint8_t*)0x7fff001fed9c = 0x62;
    *(uint8_t*)0x7fff001fed9b = 0x4d;
    *(uint8_t*)0x7fff001fed9a = 0x3;
    *(uint8_t*)0x7fff001fed99 = 0xed;
    *(uint64_t*)0x7fff001fed98 = v19509;

    // 0x142134224: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t617;
    *(uint8_t*)0x7fff001fedbe = t618;
    *(uint8_t*)0x7fff001fedbd = t619;
    *(uint8_t*)0x7fff001fedbc = t620;
    *(uint8_t*)0x7fff001fedbb = t621;
    *(uint8_t*)0x7fff001fedba = t622;
    *(uint8_t*)0x7fff001fedb9 = t623;
    *(uint64_t*)0x7fff001fedb8 = v19522;

    // 0x14213422c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t624;
    *(uint8_t*)0x7fff001fedae = t625;
    *(uint8_t*)0x7fff001fedad = t626;
    *(uint8_t*)0x7fff001fedac = t627;
    *(uint8_t*)0x7fff001fedab = t628;
    *(uint8_t*)0x7fff001fedaa = t629;
    *(uint8_t*)0x7fff001feda9 = t630;
    *(uint64_t*)0x7fff001feda8 = v19535;

    // 0x142134237: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v19548;

    // 0x142134245: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t631;
    *(uint8_t*)0x7fff001fedd6 = t632;
    *(uint8_t*)0x7fff001fedd5 = t633;
    *(uint8_t*)0x7fff001fedd4 = t634;
    *(uint8_t*)0x7fff001fedd3 = t635;
    *(uint8_t*)0x7fff001fedd2 = t636;
    *(uint8_t*)0x7fff001fedd1 = t637;
    *(uint64_t*)0x7fff001fedd0 = v19561;

    // 0x142134250: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v19574;

    // 0x142134266: mov qword ptr [rax + rcx], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v19587;

    // 0x142134272: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v19606;

    // 0x14213427e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v19621;

    // 0x14213428a: and eax, esi
    *(bytes<0>*)<sym> = t638;

    // 0x142134292: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19646;

    // 0x1421342dc: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v19750;

    // 0x142134313: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x63;
    *(uint8_t*)0x7fff001fed26 = 0x23;
    *(uint8_t*)0x7fff001fed25 = 0x43;
    *(uint8_t*)0x7fff001fed24 = 0x55;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0x18;
    *(uint8_t*)0x7fff001fed21 = 0x11;
    *(uint64_t*)0x7fff001fed20 = v19819;

    // 0x142134367: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0xbf;
    *(uint8_t*)0x7fff001fed2e = 0xc4;
    *(uint8_t*)0x7fff001fed2d = 0x9e;
    *(uint8_t*)0x7fff001fed2c = 0xa3;
    *(uint8_t*)0x7fff001fed2b = 0xc3;
    *(uint8_t*)0x7fff001fed2a = 0x40;
    *(uint8_t*)0x7fff001fed29 = 0xe4;
    *(uint64_t*)0x7fff001fed28 = v19920;

    // 0x142134390: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v19967;

    // 0x142134414: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v20124;

    // 0x14213442c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x64d686a658d2f269;

    // 0x142134474: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x238ce3faf9846158;

    // 0x1421344ba: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb39adcbd64fa7fd0;

    // 0x1421344ec: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v20386;

    // 0x1421344fa: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x74;
    *(uint8_t*)0x7fff001fed56 = 0x16;
    *(uint8_t*)0x7fff001fed55 = 0x48;
    *(uint8_t*)0x7fff001fed54 = 0x22;
    *(uint8_t*)0x7fff001fed53 = 0x28;
    *(uint8_t*)0x7fff001fed52 = 0xbc;
    *(uint8_t*)0x7fff001fed51 = 0x1;
    *(uint64_t*)0x7fff001fed50 = v20415;

    // 0x14213453e: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x5f;
    *(uint8_t*)0x7fff001fed5e = 0xf2;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x46;
    *(uint8_t*)0x7fff001fed5b = 0xfc;
    *(uint8_t*)0x7fff001fed5a = 0x4f;
    *(uint8_t*)0x7fff001fed59 = 0x16;
    *(uint64_t*)0x7fff001fed58 = v20515;

    // 0x142134549: mov eax, edx
    *(bytes<0>*)<sym> = t639;

    // 0x142134552: and eax, r13d
    *(bytes<0>*)<sym> = t640;

    // 0x142134555: add eax, eax
    *(bytes<0>*)<sym> = t641;

    // 0x142134557: lea ecx, [rdx + r13]
    *(bytes<0>*)<sym> = t642;

    // 0x14213455b: mov dword ptr [rbp - 0x14], ecx
    *(uint8_t*)0x7fff001fee1f = t643;
    *(uint8_t*)0x7fff001fee1e = t644;
    *(uint8_t*)0x7fff001fee1d = t645;
    *(uint8_t*)0x7fff001fee1c = t646;
    *(uint32_t*)0x7fff001fee1c = v20558;

    // 0x142134561: sub r9d, eax
    *(bytes<0>*)<sym> = t647;

    // 0x14213456e: and ecx, edi
    *(bytes<0>*)<sym> = t648;

    // 0x142134575: mov ebx, edx
    *(bytes<0>*)<sym> = t639;

    // 0x142134577: and ebx, eax
    *(bytes<0>*)<sym> = t649;

    // 0x142134579: mov dword ptr [rbp - 0x38], ebx
    *(uint8_t*)0x7fff001fedfb = t650;
    *(uint8_t*)0x7fff001fedfa = t651;
    *(uint8_t*)0x7fff001fedf9 = t652;
    *(uint32_t*)0x7fff001fedf8 = v20603;

    // 0x14213457f: and r15d, edi
    *(bytes<0>*)<sym> = t653;

    // 0x142134590: lea eax, [r11 + r12]
    *(bytes<0>*)<sym> = t654;

    // 0x14213459e: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t655;
    *(uint8_t*)0x7fff001fedc6 = t656;
    *(uint8_t*)0x7fff001fedc5 = t657;
    *(uint8_t*)0x7fff001fedc4 = t658;
    *(uint8_t*)0x7fff001fedc3 = t659;
    *(uint8_t*)0x7fff001fedc2 = t660;
    *(uint8_t*)0x7fff001fedc1 = t661;
    *(uint64_t*)0x7fff001fedc0 = v20658;

    // 0x1421345a9: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x1;
    *(uint8_t*)0x7fff001fed7a = 0x80;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v20678;

    // 0x1421345b0: and r8d, ebx
    *(bytes<0>*)<sym> = t662;

    // 0x1421345b5: cmp esi, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x1421345bd: cmp r15d, ecx
    *(bytes<0>*)<sym> = t664;

    // 0x1421345c4: add eax, ebx
    *(bytes<0>*)<sym> = t665;

    // 0x1421345c8: and esi, edi
    *(bytes<0>*)<sym> = t666;

    // 0x1421345ca: sub eax, r8d
    *(bytes<0>*)<sym> = t667;

    // 0x1421345cd: sub eax, r10d
    *(bytes<0>*)<sym> = t668;

    // 0x1421345d0: and edi, eax
    *(bytes<0>*)<sym> = t669;

    // 0x1421345e7: and edx, eax
    *(bytes<0>*)<sym> = t670;

    // 0x1421345f9: cmp r12d, esi
    *(bytes<0>*)<sym> = t671;

    // 0x1421345ff: add r11d, ebx
    *(bytes<0>*)<sym> = t672;

    // 0x142134605: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t673;

    // 0x142134610: and r12d, ebx
    *(bytes<0>*)<sym> = t674;

    // 0x142134613: or r12d, ecx
    *(bytes<0>*)<sym> = t675;

    // 0x142134618: cmp edi, esi
    *(bytes<0>*)<sym> = t676;

    // 0x14213461d: add r8d, r10d
    *(bytes<0>*)<sym> = t677;

    // 0x142134620: neg r8d
    *(bytes<0>*)<sym> = t678;

    // 0x142134625: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t679;

    // 0x142134630: and esi, r10d
    *(bytes<0>*)<sym> = t680;

    // 0x142134633: or esi, ecx
    *(bytes<0>*)<sym> = t681;

    // 0x142134635: add esi, edx
    *(bytes<0>*)<sym> = t682;

    // 0x142134637: add eax, r14d
    *(bytes<0>*)<sym> = t683;

    // 0x14213463a: add eax, r12d
    *(bytes<0>*)<sym> = t684;

    // 0x14213463d: sub eax, esi
    *(bytes<0>*)<sym> = t685;

    // 0x142134675: and ebx, ecx
    *(bytes<0>*)<sym> = t686;

    // 0x142134677: and r9d, ecx
    *(bytes<0>*)<sym> = t687;

    // 0x14213467e: mov edx, esi
    *(bytes<0>*)<sym> = t688;

    // 0x142134680: and edx, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x142134685: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1f = t690;
    *(uint8_t*)0x7fff001fee1e = t691;
    *(uint8_t*)0x7fff001fee1d = t692;
    *(uint8_t*)0x7fff001fee1c = t693;
    *(uint32_t*)0x7fff001fee1c = v21076;

    // 0x14213469a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t694;
    *(uint8_t*)0x7fff001fed6e = t695;
    *(uint8_t*)0x7fff001fed6d = t696;
    *(uint8_t*)0x7fff001fed6c = t697;
    *(uint8_t*)0x7fff001fed6b = t698;
    *(uint8_t*)0x7fff001fed6a = t699;
    *(uint8_t*)0x7fff001fed69 = t700;
    *(uint64_t*)0x7fff001fed68 = v21106;

    // 0x1421346a1: and edi, eax
    *(bytes<0>*)<sym> = t701;

    // 0x1421346a5: cmp dword ptr [rbp - 0x38], ebx
    *(bytes<0>*)<sym> = t702;

    // 0x1421346ad: cmp r9d, ebx
    *(bytes<0>*)<sym> = t703;

    // 0x1421346ba: lea r10d, [rsi + r11]
    *(bytes<0>*)<sym> = t704;

    // 0x1421346be: add r10d, ecx
    *(bytes<0>*)<sym> = t705;

    // 0x1421346c4: sub r10d, edi
    *(bytes<0>*)<sym> = t706;

    // 0x1421346c7: sub r10d, edx
    *(bytes<0>*)<sym> = t707;

    // 0x1421346da: and esi, r10d
    *(bytes<0>*)<sym> = t708;

    // 0x1421346dd: and ebx, r10d
    *(bytes<0>*)<sym> = t709;

    // 0x1421346f5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t710;
    *(uint8_t*)0x7fff001fed76 = t711;
    *(uint8_t*)0x7fff001fed75 = t712;
    *(uint8_t*)0x7fff001fed74 = t713;
    *(uint8_t*)0x7fff001fed73 = t714;
    *(uint8_t*)0x7fff001fed72 = t715;
    *(uint8_t*)0x7fff001fed71 = t716;
    *(uint64_t*)0x7fff001fed70 = v21254;

    // 0x142134700: and r13d, eax
    *(bytes<0>*)<sym> = t717;

    // 0x142134706: cmp r14d, esi
    *(bytes<0>*)<sym> = t718;

    // 0x14213470d: add r11d, ecx
    *(bytes<0>*)<sym> = t719;

    // 0x142134713: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t720;

    // 0x14213471e: and r14d, ecx
    *(bytes<0>*)<sym> = t721;

    // 0x142134721: or r14d, r15d
    *(bytes<0>*)<sym> = t722;

    // 0x142134726: cmp ebx, esi
    *(bytes<0>*)<sym> = t723;

    // 0x14213472b: add edi, edx
    *(bytes<0>*)<sym> = t724;

    // 0x14213472d: neg edi
    *(bytes<0>*)<sym> = t725;

    // 0x142134731: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t726;

    // 0x14213473b: and esi, edx
    *(bytes<0>*)<sym> = t727;

    // 0x14213473d: or esi, ecx
    *(bytes<0>*)<sym> = t728;

    // 0x14213473f: add esi, r13d
    *(bytes<0>*)<sym> = t729;

    // 0x142134742: add r12d, r10d
    *(bytes<0>*)<sym> = t730;

    // 0x142134745: add r12d, r14d
    *(bytes<0>*)<sym> = t731;

    // 0x142134748: sub r12d, esi
    *(bytes<0>*)<sym> = t732;

    // 0x142134838: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21737;

    // 0x142134890: mov eax, r9d
    *(bytes<0>*)<sym> = t733;

    // 0x142134893: and eax, 0x1d1779
    *(bytes<0>*)<sym> = t734;

    // 0x142134898: add eax, eax
    *(bytes<0>*)<sym> = t735;

    // 0x14213489a: neg eax
    *(bytes<0>*)<sym> = t736;

    // 0x14213489c: add eax, r9d
    *(bytes<0>*)<sym> = t737;

    // 0x14213489f: add eax, 0x3d1779
    *(bytes<0>*)<sym> = t738;

    // 0x1421348a4: lea r14d, [r9 + 0x3d1779]
    *(bytes<0>*)<sym> = t739;

    // 0x1421348b1: and r14d, r8d
    *(bytes<0>*)<sym> = t740;

    // 0x1421348b4: and eax, r8d
    *(bytes<0>*)<sym> = t741;

    // 0x1421348be: and r8d, 0x328311
    *(bytes<0>*)<sym> = t742;

    // 0x1421348c8: cmp eax, r14d
    *(bytes<0>*)<sym> = t743;

    // 0x1421348e7: mov qword ptr [r13 + r12], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x1b;
    *(uint8_t*)0x7fff001fecd9 = 0xd;
    *(uint64_t*)0x7fff001fecd8 = v21938;

    // 0x1421348ec: cmp r14d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t744;

    // 0x1421348f4: adc r11d, 0x394188
    *(bytes<0>*)<sym> = t745;

    // 0x1421348fe: sub r14d, r8d
    *(bytes<0>*)<sym> = t746;

    // 0x142134901: sub r14d, r9d
    *(bytes<0>*)<sym> = t747;

    // 0x142134914: and r13d, r14d
    *(bytes<0>*)<sym> = t748;

    // 0x142134917: and r11d, r14d
    *(bytes<0>*)<sym> = t749;

    // 0x142134921: and r12d, 0x58c8d
    *(bytes<0>*)<sym> = t750;

    // 0x142134928: add r8d, r9d
    *(bytes<0>*)<sym> = t751;

    // 0x14213492b: neg r8d
    *(bytes<0>*)<sym> = t752;

    // 0x142134931: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t753;

    // 0x14213493c: and r14d, r9d
    *(bytes<0>*)<sym> = t754;

    // 0x142134942: cmp r13d, r11d
    *(bytes<0>*)<sym> = t755;

    // 0x142134949: or r8d, r14d
    *(bytes<0>*)<sym> = t756;

    // 0x14213494c: add r8d, r12d
    *(bytes<0>*)<sym> = t757;

    // 0x14213494f: cmp r11d, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t758;

    // 0x142134953: adc r10d, 0
    *(bytes<0>*)<sym> = t759;

    // 0x142134957: sub r10d, r8d
    *(bytes<0>*)<sym> = t760;

    // 0x14213495a: add r10d, 0x2c646
    *(bytes<0>*)<sym> = t761;

    // 0x142134bf5: mov qword ptr [r10], r13
    *(uint8_t*)0x7fff001fee47 = 0x5f;
    *(uint8_t*)0x7fff001fee46 = 0xf2;
    *(uint8_t*)0x7fff001fee45 = 0x60;
    *(uint8_t*)0x7fff001fee44 = 0x46;
    *(uint8_t*)0x7fff001fee43 = 0xfc;
    *(uint8_t*)0x7fff001fee42 = 0x4f;
    *(uint8_t*)0x7fff001fee41 = 0x16;
    *(uint64_t*)0x7fff001fee40 = v22867;

    // 0x142134bf8: mov qword ptr [r10 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t762;
    *(uint8_t*)0x7fff001fee4e = t763;
    *(uint8_t*)0x7fff001fee4d = t764;
    *(uint8_t*)0x7fff001fee4c = t765;
    *(uint8_t*)0x7fff001fee4b = t766;
    *(uint8_t*)0x7fff001fee4a = t767;
    *(uint8_t*)0x7fff001fee49 = t768;
    *(uint64_t*)0x7fff001fee48 = v21695;

    // 0x142134bfc: mov qword ptr [r10 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t769;
    *(uint8_t*)0x7fff001fee76 = t770;
    *(uint8_t*)0x7fff001fee75 = t771;
    *(uint8_t*)0x7fff001fee74 = t772;
    *(uint8_t*)0x7fff001fee73 = t773;
    *(uint8_t*)0x7fff001fee72 = t774;
    *(uint8_t*)0x7fff001fee71 = t775;
    *(uint64_t*)0x7fff001fee70 = v22291;

    // 0x142134c00: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t776;
    *(uint8_t*)0x7fff001fef2e = t777;
    *(uint8_t*)0x7fff001fef2d = t778;
    *(uint8_t*)0x7fff001fef2c = t779;
    *(uint8_t*)0x7fff001fef2b = t780;
    *(uint8_t*)0x7fff001fef2a = t781;
    *(uint8_t*)0x7fff001fef29 = t782;
    *(uint64_t*)0x7fff001fef28 = v22589;

    // 0x142134c07: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v22724;

    // 0x142134c0e: mov qword ptr [r10 + 0x128], r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v22831;

    // 0x142134cb8: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v23130;

    // 0x142134d3b: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xa6;
    *(uint8_t*)0x7fff001fefde = 0x69;
    *(uint8_t*)0x7fff001fefdd = 0x86;
    *(uint8_t*)0x7fff001fefdc = 0x54;
    *(uint8_t*)0x7fff001fefdb = 0x9a;
    *(uint8_t*)0x7fff001fefda = 0x7e;
    *(uint8_t*)0x7fff001fefd9 = 0x5b;
    *(uint64_t*)0x7fff001fefd8 = v23267;
```
